# %%
# Import the necessary libraries
# methods and functions from the src files

import pandas as pd
from src import support_querys_creation_db as query
from src import db_functions as db
from src.support_querys_creation_db import query_creation_db

from dotenv import load_dotenv
import os
# %%
# save the password for the connection
load_dotenv(dotenv_path="src/.env")

password = os.getenv("DB_PASSWORD")
# %%
db.creation_db_tables(query.query_creation_db, password) # creation db
# %%
db.creation_db_tables(query.query_creation_table_employees, password, 'db_abc')
# %%
db.creation_db_tables(query.query_creation_table_work_conditions, password, 'db_abc')
# %%
db.creation_db_tables(query.query_creation_table_work_timeline, password, 'db_abc')
# %%
db.creation_db_tables(query.query_creation_table_employee_satisfaction, password, 'db_abc')
# %%
df = pd.read_csv('../data/hr_data_clean.csv') # load the CSV file
df
# %%
# Insert data in employees table
data_table_employees = list(set(zip(
    df['employeenumber'].values,
    df['age'].values,
    df['education'].values,
    df['educationfield'].values,
    df['gender'].values,
    df['maritalstatus'].values
)))
data_table_employees = db.convert_tuple_for_mysql(data_table_employees)

db.insert_data(query.query_insert_employees, 'AlumnaAdalab', 'db_abc', data_table_employees)
# %%
# inserta data in work_conditions table
data_table_work_conditions = list(set(zip(
    df['businesstravel'].values,
    df['department'].values,
    df['distancefromhome'].values,
    df['jobrole'].values,
    df['overtime'].values,
    df['standardhours'].values,
    df['stockoptionlevel'].values,
    df['salary'].values,
    df['remotework'].values,
    df['percentsalaryhike'].values,
    df['employeenumber']
)))
data_table_work_conditions = db.convert_tuple_for_mysql(data_table_work_conditions)

db.insert_data(query.query_insert_work_conditions, 'AlumnaAdalab', 'db_abc', data_table_work_conditions)
# %%
# Insert data in work line table
data_table_work_timeline = list(set(zip(
    df['totalworkingyears'].values,
    df['trainingtimeslastyear'].values,
    df['yearsatcompany'].values,
    df['yearssincelastpromotion'].values,
    df['yearswithcurrmanager'].values,
    df['numcompaniesworked'].values,
    df['yearsincurrentrole'].values,
    df['joblevel'].values,
    df['employeenumber']
)))
data_table_work_timeline = db.convert_tuple_for_mysql(data_table_work_timeline)

db.insert_data(query.query_insert_work_timeline, 'AlumnaAdalab', 'db_abc', data_table_work_timeline)
# %%
# inserta data in employee satisfaction table
data_table_satisfaction = list(set(zip(
    df['attrition'].values,
    df['environmentsatisfaction'].values,
    df['jobinvolvement'].values,
    df['performancerating'].values,
    df['relationshipsatisfaction'].values,
    df['worklifebalance'].values,
    df['employeenumber']
)))
data_table_satisfaction = db.convert_tuple_for_mysql(data_table_satisfaction)

db.insert_data(query.query_insert_employee_satisfaction, 'AlumnaAdalab', 'db_abc', data_table_satisfaction)
# %%