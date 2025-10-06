# %%
import mysql.connector
import numpy as np
import pandas as pd
# %%
def creation_db_tables(query, password, db_name=None):
    """
    Creates a connection to the MySQL database and executes a query to create a table.

    Args:
    - query (str): SQL query to create the table in the database.
    - password (str): Password for accessing the database.
    - db_name (str): Name of the database to connect to.

    Returns:
    - None
    """
    if db_name is not None:
        cnx = mysql.connector.connect(
            host = "localhost",
            user = "root", 
            password = password, 
            )

        mycursor = cnx.cursor()

        try:
            mycursor.execute(query)
            print(mycursor)

        except mysql.connector.Error as err:
            print(err)
            print("Error Code:", err.errno)
            print("SQLSTATE", err.sqlstate)
            print("Message", err.msg)
    
    else:
        cnx = mysql.connector.connect(
            host = "localhost",
            user = "root", 
            password = password, 
            database = db_name)

        mycursor = cnx.cursor()

        try:
            mycursor.execute(query)
            print(mycursor)

        except mysql.connector.Error as err:
            print(err)
            print("Error Code:", err.errno)
            print("SQLSTATE", err.sqlstate)
            print("Message", err.msg)
# %%
def insert_data(query, password, db_name, list_tuples):
    """
    Inserts data into a database using a query. 

    Args:
    - query (str): SQL query with placeholders for data insertion. 
    - password (str): Password for connecting to the database. 
    - db_name (str): Name of the database to connect to. 

    Returns:
    - None: This function does not return any value, but it inserts the data into the database.

    This function connects to a MySQL database using the given credentials, executes the query with the provided list of tuples, and commits the changes to the database. In case of an error, it prints the error details.
    """

    cnx = mysql.connector.connect(
        host = "localhost",
        user = "root", 
        password = password, 
        database = db_name)

    mycursor = cnx.cursor()

    try:
        mycursor.executemany(query, list_tuples)
        cnx.commit()
        print(mycursor.rowcount, "record(s) inserted.")
        cnx.close()

    except mysql.connector.Error as err:
        print(err)
        print("Error Code:", err.errno)
        print("SQLSTATE", err.sqlstate)
        print("Message", err.msg)
        cnx.close()
# %%
def convert_tuple_for_mysql(data_list):
    """
    Converts the elements of a tuple to native Python data types compatible with MySQL.

    Args:
    - data_list (list): list of tuples to be insert in the database.

    Returns:
    - list of tuples with data types compatible with MySQL.
    """
    sanitized_list = []
    for data_tuple in data_list:
        sanitized = []
        for item in data_tuple:
            if isinstance(item, (np.integer, np.int64, np.int32)):
                sanitized.append(int(item))
            elif isinstance(item, (np.floating, np.float64, np.float32)):
                sanitized.append(float(item))
            elif isinstance(item, (np.bool_)):
                sanitized.append(bool(item))
            elif pd.isna(item):  # NaN → None
                sanitized.append(None)
            else:
                sanitized.append(item)
        sanitized_list.append(tuple(sanitized))
    return sanitized_list
# %%


