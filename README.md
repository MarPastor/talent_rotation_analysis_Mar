# 📊 Do Not Rotate Talent - project

This is `hastael{commit}`. With the goal of reducing employee turnover and improving job satisfaction, ABC Corporation has hired us to conduct a data analysis project. Our mission is to identify key factors that influence job satisfaction and, ultimately, employee retention.

In this project, we will present the results of our exploratory data analysis and interpret the findings to provide ABC Corporation with valuable insights that will inform their strategic decisions.

---

## 🧠 Phase 1: Exploratory Data Analysis
In this phase, we performance the exploration of the CSV file provided by the HR Department of ABC Corporation. We will use EDA for exploring, analyze and cleaning the data. 

This is done using the pandas and numpy libraries for reading dataframes, and the seaborn and matplotlib libraries for generating initial visualizations.

---

## 📚 Phase 2: Data transformation
This will include data cleaning, normalization, data type conversion, and the application of specific business rules. The transformations will be performed using Python functions that will be applied to the extracted data. 

This phase concludes with the generation of a new CSV file containing the cleaned data, which will then be shared with the HR department of ABD Corporation.

---

## 🔎 Phase 3: Data Visualization
The objective of this phase is to provide ABC Corporation with a detailed report on the company's overall situation, using data visualizations created in Python. This report will facilitate a deeper understanding of the current situation and serve as the basis for informed decision-making. The visualizations will help highlight trends, areas for improvement, and strengths within the company. 

We will present the results of these visualizations, along with recommendations for improvements to the company, focusing on understanding employee turnover and suggesting ways to prevent it.

---

## 📈 Phase 4: Database design and data insertion (structure)
In this phase we will create and insert the clean data in a database. We are focusing on its architecture and structure, defining what the final database will look like. 

The main aspects of this project phase are:

- 1. Database Structure Design: design the database structure. Including identifying the necessary tables and their relationships, as well as defining primary and foreign keys.

- 2. Database Creation: create the database using the developed ETL process and MySQL.

- 3. Data Insertion: insert the ABC Corporation employee's data into the database.

---

## ⚙️ ETL process:
During the project, we will create a process that will perform data extraction, transformation, and loading (ETL). The objective is to automate the insertion of data into the relational database and ensure that the information is consistently updated from the company. It also involves automating the data transformation process before it is inserted into the database. 

The steps that we will follow in this phase are:

- 1. Data Extraction: develop a function to extract data from the data sources provided (in this case CSV format). We can consider that these sources can include spreadsheets, CSV files, external databases, or any other relevant data format. The goal is to obtain fresh and relevant data that will be loaded into the database.

- 2. Data Transformation: develop several functions to apply all the necessary transformations to ensure data integrity and quality.

- 3. Database Creation: create a function with the code to create the database designed in phase 2.

- 4. Data Loading: after creating the tables, develop functions that allow the insertion of the transformed data into the database. This will ensure that the database is always up to date with the latest information.

---

## 💡 Technologies Used

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)![Pandas](https://img.shields.io/badge/pandas-%23150458.svg?style=for-the-badge&logo=pandas&logoColor=white)![Jupyter Notebook](https://img.shields.io/badge/jupyter-%23FA0F00.svg?style=for-the-badge&logo=jupyter&logoColor=white)![Visual Studio Code](https://img.shields.io/badge/Visual%20Studio%20Code-0078d7.svg?style=for-the-badge&logo=visual-studio-code&logoColor=white)![MySQL](https://img.shields.io/badge/mysql-4479A1.svg?style=for-the-badge&logo=mysql&logoColor=white)![Canva](https://img.shields.io/badge/Canva-%2300C4CC.svg?style=for-the-badge&logo=Canva&logoColor=white)

---

## 📁 Repository structure

```
project-da-promo-54-modulo-3-team-3
│
├── README.md
│
├── data/
│   ├── hr_raw_data.csv
│   └── hr_data_clean.csv
│
├── notebook/
│   ├── .gitignore
│   ├── 01_EDA.ipynb
│   ├── 02_data_visualization.py
│   ├── 03_database_design_insertion.ipynb
│   ├── 04_SQL_queries.ipynb
│   └── project_process_basecode.ipynb
│       └── src
│           ├── __pycache__
│           ├── __init__.py
│           ├── .env
│           ├── db_functions.py
│           ├── EDA_functions.py
│           ├── requirements.txt
│           ├── support_querys_creation_db.py
│           └── visual_functions.py
│               └── CSV_SQL_queries
│
├── presentation/
│   └── Transformando el Talento (spanish).pdf
│
└── screenshots/
```
---

## 📝 Instructions for use and Environment Setup

This project requires Python 3.8 or higher. To install all necessary dependencies and run the script, follow these steps:

1. Clone the repository: 

- git clone https://github.com/MartaMorell/project-da-promo-54-modulo-3-team-3.git
- cd .\notebook\src\

2. Create a virtual environment (recommended)

- python -m venv venv
#### On Windows
- venv\Scripts\activate
#### On macOS/Linux
- source venv/bin/activate

3. Install dependencies

- pip install -r requirements.txt

4. Run the main script:

In the folder [notebook](https://github.com/MartaMorell/project-da-promo-54-modulo-3-team-3/tree/main/notebook) run the main file using Visual Studio Code: `01_EDA.ipynb`.

5. Follow the instructions in the file to run the code and to extract the data from the CSV files, perform the EDA and create a new CSV files with the final data.

6. Follow the instructions in the file `02_data_visualization.ipynb` to performance functions for data visualizations.

7. Open the file `03_database_design_insertion.py` and run the for for performance the ETL for the data base creation and insertion of the data using the clean Dataframe.

---

## ✍️ Authors

- [Alejandra Martin - Development Team](https://github.com/al3msvll)
- [Julia Becaria Coquet - Development Team](https://github.com/juliabeco)
- [Mar Pastor - Development Team](https://github.com/MarPastor)
- [Marta Morell - Scrum Master](https://github.com/martamorell)

---

## ✅ Project status

Finished.

---

## 📷 Screenshots

The graphs showing the results of the database queries are located here [screenshots](https://github.com/MartaMorell/project-da-promo-54-modulo-3-team-3/tree/main/screenshots).

- Example of a barplot:

![Example_01](screenshots/38_categorical_barplot.png)

- Example of pie graphic

![Example_02](screenshots/08_interactive_pie_chart.png)

- Example of multiple histogram:

![Example_03](screenshots/03_histogram.png)

- Example of scatterplot:

![Example_04](screenshots/11_scatter_plot.png)

- Example of boxplot:

![Example_05](screenshots/05_boxplots.png)

- Example of violinplot:

![Example_06](screenshots/20_violinplot.png)

- Example of mosaic:

![Example_07](screenshots/39_mosaic.png)

- Example of treemap:

![Example_08](screenshots/40_treemap.png)

- Example of catplot:

![Example_09](screenshots/SQLquery_18_catplot.png)

---

## 📦 Scr folder

In the folder [Scr](https://github.com/MartaMorell/project-da-promo-54-modulo-3-team-3/tree/main/notebook/src) the following files are located, related to the ETL process:

- `db_functions.py` contains functions to extract data from the data sources provided and several functions to apply all the necessary transformations.

- `EDA_functions.py` contains functions with the code to create the database designed.

- `support_querys_creation_db.py` contains functions that allow the insertion of the transformed data into the database.

- `visual_functions.py` contains functions that allow visualization of the database.

---