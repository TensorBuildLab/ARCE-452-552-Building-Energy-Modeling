"""EnergyPlus 22.2 in Python: load, run, read a variable, set a control.
Small office (post-1980), Phoenix. Python raises the cooling setpoint by 2 K
when the outdoor air is hotter than 35 degC.
Change the folder and the file names below, then run:  python energyplus_python_demo.py"""
import sys

# 1. Load: the folder where EnergyPlus is installed
sys.path.insert(0, 'C:/EnergyPlusV22-2-0')        # Windows
# sys.path.insert(0, '/usr/local/EnergyPlus-22-2-0')  # Linux, Colab
from pyenergyplus.api import EnergyPlusAPI

api = EnergyPlusAPI()


class Model:
    weather_file = '2B_USA_AZ_PHOENIX.epw'
    filename_to_run = 'small-office_post-1980.idf'
    result_folder = 'out'

    def __init__(self):
        self.got_handles = False
        self.log = []                             # one row per hour

    def callback_function(self, state_argument):
        ex = api.exchange
        if not ex.api_data_fully_ready(state_argument):
            return                                # too early: the data do not exist yet
        # Step 1. Get the handles, only once
        if not self.got_handles:
            self.oa_temp_handle = ex.get_variable_handle(
                state_argument, 'SITE OUTDOOR AIR DRYBULB TEMPERATURE', 'ENVIRONMENT')
            self.handle_clgsetp = ex.get_actuator_handle(
                state_argument, 'Schedule:Compact', 'Schedule Value', 'CLGSETP_SCH')
            if -1 in (self.oa_temp_handle, self.handle_clgsetp):
                sys.exit('A handle is -1: check the names')
            self.got_handles = True
        # Step 2. Read a variable, decide, set the control
        oa_temp = ex.get_variable_value(state_argument, self.oa_temp_handle)
        ex.reset_actuator(state_argument, self.handle_clgsetp)      # back to the schedule (from the next time step)
        if ex.warmup_flag(state_argument):
            return
        # Clock time: standard time (0 to 23) + 1 hour in the summer time of the model
        hour = ex.hour(state_argument) + ex.daylight_savings_time_indicator(state_argument)
        weekday = ex.day_of_week(state_argument) in (2, 3, 4, 5, 6)     # 1 = Sunday
        occupied = weekday and ex.holiday_index(state_argument) == 0 and 6 <= hour < 22
        if oa_temp > 35 and occupied:
            clg_spt = 26.0                        # degC, the schedule says 24.0
            ex.set_actuator_value(state_argument, self.handle_clgsetp, clg_spt)
        self.log.append((ex.month(state_argument), ex.day_of_month(state_argument), hour, oa_temp))


g = Model()
state = api.state_manager.new_state()
# The variable must be requested before the run starts
api.exchange.request_variable(state, 'SITE OUTDOOR AIR DRYBULB TEMPERATURE', 'ENVIRONMENT')
api.runtime.callback_begin_zone_timestep_after_init_heat_balance(state, g.callback_function)
code = api.runtime.run_energyplus(state, ['-w', g.weather_file, '-d', g.result_folder, g.filename_to_run])
print('exit code', code, '(0 = success)')
print('hours logged:', len(g.log), ' hottest hour:', max(g.log, key=lambda r: r[3]))
