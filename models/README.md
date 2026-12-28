# Energy models

EnergyPlus 22.2 input files used in class, based on the DOE commercial reference buildings for climate zone 2B (Phoenix).

| File | What it is |
|---|---|
| [`small-office_post-1980.idf`](small-office_post-1980.idf) | Small office, 1980–2004 construction. Called `RefBldgSmallOfficePost1980…idf` in the slides. |
| [`small-office_template-vav.idf`](small-office_template-vav.idf) | The same building with a packaged VAV system from HVAC templates |
| [`large-office_new-2004.idf`](large-office_new-2004.idf) | Large office, new construction |
| [`schedule_from_file_example.csv`](schedule_from_file_example.csv) | Example for `Schedule:File` |
| [`weather/2B_USA_AZ_PHOENIX.epw`](weather/2B_USA_AZ_PHOENIX.epw) | Phoenix weather file |

To run a model, open it in EP-Launch with the weather file and click **Simulate**. Files with HVAC templates must be run through
EP-Launch, which expands the templates first.
