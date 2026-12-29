# Building Energy Modeling

**ARCE 452/552 · 3 units · University of Arizona · Department of Civil & Architectural Engineering & Mechanics**<br>
Instructor: Dr. Liang Zhang

[![Teaching materials: CC BY-NC-SA 4.0](https://img.shields.io/badge/teaching%20materials-CC%20BY--NC--SA%204.0-0C234B)](LICENSE.md)
[![Code: MIT](https://img.shields.io/badge/code-MIT-0C234B)](LICENSE.md)

How do we predict the energy a building will use, before it is built or while it is running? This course teaches three ways:
**physics-based** models with EnergyPlus and OpenStudio, **data-driven** models with Python, and **grey-box** models that
combine the two.

This repository holds the slides, handouts, notebooks and example models. Announcements, due dates, submissions and grades
are on **[D2L](https://d2l.arizona.edu)**. If the two differ, D2L is right.

**Jump to:** [Syllabus summary](syllabus/README.md) · [Schedule](#schedule) · [Slides](slides/) · [Homework](homework/) ·
[Projects](projects/) · [Notebooks](notebooks/) · [Energy models](models/)

## Start here

1. Read the [syllabus summary](syllabus/README.md).
2. Install the software by following [Homework 1](homework/Homework-1_Software-Installation.pdf). Use the versions it lists.
3. Before each class, check the schedule below and open the slides for that week.

To download everything at once, choose **Code → Download ZIP** at the top of this page.

## Schedule

| Week | Topic | Slides | Assignments |
|---|---|---|---|
| 1 | Introduction to building energy modeling | [1 Introduction and types of BEM](slides/Section-01_Introduction-and-BEM-Types.pdf) | [Homework 1](homework/Homework-1_Software-Installation.pdf) assigned |
| 2 | Heat balance method, Part I | [2a](slides/Section-02a_Heat-Balance-Method_Part-1.pdf) | |
| 3 | Heat balance method, Part II | [2b](slides/Section-02b_Heat-Balance-Method_Part-2.pdf), [2c](slides/Section-02c_Other-Heat-Balances.pdf) | Homework 1 due · [Homework 2](homework/Homework-2_Heat-Balance.pdf) assigned |
| 4 | Introduction to EnergyPlus | [3](slides/Section-03_Introduction-to-EnergyPlus.pdf) | [Project 1](projects/README.md#project-1-energyplus-model-of-iunit) assigned |
| 5 | Thermal load settings in EnergyPlus (lecture and lab) | 4, on D2L | Homework 2 due |
| 6 | HVAC system modeling and model calibration (lecture and lab) | 5 and 6, on D2L | |
| 7 | Spring break, no class | | |
| 8 | Project 1 presentations | | Project 1 due |
| 9 | Python basics (lecture and lab) | 7, on D2L | Homework 3 assigned |
| 10 | Python for data science (lecture and lab) | 8, on D2L · [8.5 EnergyPlus in Python](slides/Section-08.5_EnergyPlus-in-Python.pdf) · [pandas exercise](notebooks/README.md) | |
| 11 | Regression: building energy prediction (lecture and lab) | [9](slides/Section-09_Data-Driven-Modeling.pdf) · [demo](notebooks/Demo_Energy-Forecasting.ipynb) | Homework 3 due |
| 12 | Classification: fault detection and diagnostics (lecture and lab) | [9](slides/Section-09_Data-Driven-Modeling.pdf) · [demo](notebooks/Demo_FDD-Classification.ipynb) | [Project 2](projects/Project-2_Open-Ended.pdf) assigned |
| 13 | Applications of data-driven modeling (lecture and lab) | [9](slides/Section-09_Data-Driven-Modeling.pdf) | Homework 4 assigned |
| 14 | Grey-box modeling, Part I (lecture and lab) | [10](slides/Section-10_Grey-Box-Modeling.pdf) | |
| 15 | Grey-box modeling, Part II; advanced topics | [10](slides/Section-10_Grey-Box-Modeling.pdf) · 11, on D2L | Homework 4 due |
| 16 | Project 2 presentations | | Project 2 due |

Slides marked "on D2L" use material from other publishers that cannot be reposted here.

## Useful links

- **EnergyPlus:** [downloads](https://energyplus.net/downloads) · [searchable documentation](https://bigladdersoftware.com/epx/docs/) · [questions and answers (Unmet Hours)](https://unmethours.com/)
- **OpenStudio:** [openstudio.net](https://openstudio.net/) · [OpenStudio Application releases](https://github.com/openstudiocoalition/OpenStudioApplication/releases)
- **Example buildings:** [DOE reference buildings](https://www.energy.gov/eere/buildings/commercial-reference-buildings) · [prototype building models](https://www.energycodes.gov/prototype-building-models)
- **Weather files:** [Climate.OneBuilding.Org](https://climate.onebuilding.org/)
- **Python:** [MIT 6.0001](https://ocw.mit.edu/courses/6-0001-introduction-to-computer-science-and-programming-in-python-fall-2016/) · [NumPy for beginners](https://numpy.org/doc/stable/user/absolute_beginners.html) · [10 minutes to pandas](https://pandas.pydata.org/docs/user_guide/10min.html) · [scikit-learn](https://scikit-learn.org/stable/)

## Found a mistake?

Open an [issue](https://github.com/TensorBuildLab/ARCE-452-552-Building-Energy-Modeling/issues) with the file name and slide
number. Issues are public, so please do not post grades, homework answers or personal information.

## License

Teaching materials are [CC BY-NC-SA 4.0](LICENSE.md) and code is [MIT](LICENSE.md). Third-party figures keep their own
copyright; see [NOTICE.md](NOTICE.md).
