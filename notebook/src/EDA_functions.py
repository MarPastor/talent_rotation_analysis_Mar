# %%
# Import libraries
# -----------------------------------------------------------------------

# Data handling
# -----------------------------------------------------------------------
import pandas as pd
import numpy as np
import re

# Visualization tools
# -----------------------------------------------------------------------
import matplotlib.pyplot as plt
import seaborn as sns

from scipy.stats import chi2_contingency, fisher_exact

# Data preprocessing and modeling for missing values
# -----------------------------------------------------------------------
import word2number
from word2number import w2n
from sklearn.impute import SimpleImputer 
from sklearn.experimental import enable_iterative_imputer # Necessary for use 'IterativeImputer'
from sklearn.impute import IterativeImputer 
from sklearn.impute import KNNImputer 
from scipy import stats
from sklearn.ensemble import RandomForestRegressor
from pandas.api.types import is_numeric_dtype

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from statsmodels.graphics.mosaicplot import mosaic

# Configurations
# -----------------------------------------------------------------------
pd.set_option('display.max_columns', None) 
pd.set_option('display.float_format', '{:.2f}'.format)

# General style
sns.set(style="whitegrid")
plt.rcParams["figure.figsize"] = (10, 6)
from IPython.display import display

import warnings
import matplotlib
matplotlib.rcParams.update({'figure.max_open_warning': 0})
warnings.simplefilter(action='ignore', category=FutureWarning)
warnings.filterwarnings('ignore')
warnings.filterwarnings('ignore', category=UserWarning)
# %%
# 1. open CSV file
def load_data(file_path, delimiter=',', index_col=None): 
   """ 
   Load a CSV file into Pandas Dataframe.

   Args:
   - file_path (str): Path to the CSV file.
   - delimiter (str): Delimiter used in the CSV file (default is ',').
   - index_col (str or int, optional): Column to use as the row labels of the DataFrame.
   
   Returns:
   - DataFrame: Dataframe containing the CSV data.
   """
   try:
        df = pd.read_csv(file_path, delimiter=delimiter, index_col=index_col)
        print('CSV file loaded successfully.')
        return pd.read_csv(file_path, delimiter=delimiter, index_col=index_col)
   except FileNotFoundError:
       print(f'Error: File not found at {file_path}. Please check the path.')
   except Exception as e:
       print(f'An error occurred: {e}')

# 2. Shows info dataframe ✔️
def display_data(df, num_rows=5): 
    """ 
    Display a summary of the information contained in the DataFrame.
    
    Args: 
    - df (DataFrame): The Sataframe to summarize.
    - num_rows (int, optional): Number of rows to display for head, tail, and sample (default is 5).

    Returns:
    - Numbers of rows and columns.
    - Dataframe information of values.
    - The first rows, random rows and last rows of the Dataframe.
    - Metrics of Numerical data.
    - Metrics of categorical data.
    """

    print(f"Dataframe shape \nRows: {df.shape[0]} \nColumns: {df.shape[1]}")
    print("***" * 50)
    print("\nDataframe info:")
    display(df.info())
    print("***" * 50)
    print("\nFirst {} rows of the Dataframe:".format(num_rows))
    display(df.head(num_rows))
    print("\nLast {} rows of the Dataframe:".format(num_rows))
    display(df.tail(num_rows))
    print("Dataframe random sample: ")
    display(df.sample(n=num_rows))
    print("\nDataframe columns:", df.columns.tolist())
    print("***" * 50)
    print("\nDataframe description (all):")
    display(df.describe(include='all').T)
    print("***" * 50)
    print("\nDataframe description (categorical):")
    display(df.describe(include=['object']).T)
    print("***" * 50)

# 3. shows categorical metrics columns ✔️
def display_categorical_summary(df):
    """ 
    Display the value counts for each categorical column in the dataframe.

    Args:
    - df (pd.DataFrame): The dataframe to analyze.

    Returns: 
    - Dataframes with the metrics for the categoricals columns.
    """

    summaries = {}
    for col in df.select_dtypes(include='O').columns:
        counts = df[col].value_counts().reset_index()
        summaries[col] = counts
        print(f"\n📊 Categories for column: {col}")
        print(counts.to_string(index=False))
        print('—' * 60)
    return summaries

# 4. shows metrics numerical columns ✔️
def display_metrics(df):
    """
    Display summary statistics for numerical columns in a DataFrame.

    Args:
    - df (pd.DataFrame): The input DataFrame.

    Returns:
    - DataFrame: A DataFrame containing the summary statistics.
    """
    
    if df.empty:
        print("⚠️ The DataFrame is empty.")
        return None

    numerical_df = df.select_dtypes(include=['number'])

    if numerical_df.empty:
        print("⚠️ No numerical columns found.")
        return None

    summary = numerical_df.describe().T
    summary['missing_values'] = numerical_df.isnull().sum()

    print("\n📈 Summary statistics for numerical columns:")
    print(summary.to_string())
    print('—' * 60)

    return summary

# 5. unify name of the columns (lowercase and no space)
def convert_column_lowercase(df):
    """
    Returns a DataFrame with the name of all columns unified in lowercase.

    Args: 
    - df (DataFrame): the Dataframe to modify.

    Returns: 
    - DataFrame with the name of the all columns unified in lowercase.
    """

    df.columns = [col.lower() for col in df.columns]
    print("\nDataframe columns:", df.columns.tolist())
    
    return df

# 6. replace underscore for space in dataframe values
def replace_underscores(df):
    """
    Replace all occurrences of '_' with blank spaces in a Pandas DataFrame.

    Args:
    - df (pd.DataFrame): The input DataFrame.

    Returns:
    - DataFrame: A new DataFrame with the replacements applied.
    """
    
    return df.replace({'_':' '}, regex=True)

# 7. title capitalize all values in the dataframe (unify)
def capitalize_dataframe(df):
    """
    Capitalizes all string values in a Pandas DataFrame.

    Args:
    - df (pd.DataFrame): The input DataFrame.

    Returns:
    - DataFrame: A new DataFrame with all string values capitalized.
    """
    
    return df.applymap(lambda x: x.title() if isinstance(x, str) else x)

# 8. check nulls ✔️
def null_summary(df):
    """
    Returns a DataFrame summarizing the number and percentage of null values in each column.

    Args: 
    - df (DataFrame): the Dataframe to analyze.

    Returns: 
    - DataFrame with the name of the columns, the total and the percentage of nulls.
    """

    n_null = df.isnull().sum()
    percent_null = (n_null / len(df) * 100).round(2)

    df_null = (
        pd.DataFrame({"columns": df.columns, 
                      "total_nulls": n_null.values, 
                      "%_nulls": percent_null.values})
        .query("total_nulls > 0")
        .sort_values(by="%_nulls", ascending=False)
        .reset_index(drop=True)
    )

    print(f"Columns with missing values:\n {df_null}")
    
    return df_null

# 9. check duplicated
def check_duplicates_in_column(df, column_name):
    """
    Checks for duplicated values in a specified column of a DataFrame
    and returns the duplicated values.

    Args:
    - df (pd.DataFrame): The DataFrame to check.
    - column_name (str): The column to check for duplicates.

    Returns:
    - Series: A Series containing the duplicated values.
    """

    if column_name not in df.columns:
        raise ValueError(f"Column '{column_name}' does not exist in the DataFrame.")
    
    # Find duplicated values
    duplicated_values = df[column_name][df[column_name].duplicated()].unique()
    
    if len(duplicated_values) > 0:
        print(f"Duplicated values in column '{column_name}': {duplicated_values}")
        print('***' * 50)
        print("Total duplicated: ", df['employeenumber'].duplicated().sum())
    else:
        print(f"No duplicated values found in column '{column_name}'.")
    
    return duplicated_values

# 10. detect and drop duplicated values in an specific column, 
# and keeps the original 
def drop_duplicates_in_column(df, column_name, keep='first'):
    """
    Detects and drops duplicate values in a specified column of a DataFrame.

    Args:
    - df (pd.DataFrame): The input DataFrame.
    - column_name (str): The column to check for duplicates.
    - keep (str): Determines which duplicates to keep ('first', 'last', or False to drop all duplicates).

    Returns:
    - DataFrame: A DataFrame with duplicates removed.
    """

    if column_name not in df.columns:
        raise ValueError(f"Column '{column_name}' does not exist in the DataFrame.")
    
    # Detect duplicates
    duplicates = df.duplicated(subset=[column_name], keep=keep)
    print(f"Duplicate rows based on column '{column_name}':\n", df[duplicates])
    print('***' * 50)
    print("Total duplicated: ", df[column_name].duplicated().sum())
    
    # Drop duplicates
    df_cleaned = df.drop_duplicates(subset=[column_name], keep=keep)

    return df_cleaned
# %%
# DATA TRANSFORMATION ---------------------------------------------------------------

# 11. clean 'age' column (could be for any column) ✔️
def clean_age_column(df, col="age"):
    """
    Clean and convert the specified column in the Dataframe from strings representing numbers in words (e.g., "twenty-five") to numeric values.

    Args: 
    - df (DataFrame): the Dataframe to modify.

    Returns: 
    - DataFrame with all the age unified in numeric.
    """    

    df[col] = df[col].apply(
        lambda x: w2n.word_to_num(x) if isinstance(x, str) and x.replace("-", " ").isalpha() else x
    )
    
    # Force to integers if everything is numeric
    df[col] = pd.to_numeric(df[col], errors="coerce").astype("Int64")
    
    return df

# 12. replace 'education' values from numeric to categorical ✔️
def replace_numeric_with_education(df, column_name):
    """
    Replace numeric values in a column with corresponding education levels.

    Args:
    - df (pd.DataFrame): The DataFrame containing the column to modify.
    - column_name (str): The name of the column to replace values in.

    Returns:
    - DataFrame: The modified DataFrame with replaced values.
    """

    # Define the mapping of numeric values to education levels
    education_mapping = {
        1: "Less than High School",
        2: "High School Graduate",
        3: "Some College",
        4: "Bachelor's Degree",
        5: "Postgraduate"
    }
    
    # Replace numeric values with education levels
    df[column_name] = df[column_name].map(education_mapping)
    
    return df

# 13. unify values in 'gender' column ✔️
def unify_gender_column(df, column_name):
    """
    Unifies the gender column in a DataFrame to 'Male' and 'Female'.
    
    Args:
    - df (pd.DataFrame): The DataFrame containing the gender column.
    - column_name (str): The name of the gender column to unify.
    
    Returns:
    - DataFrame: The DataFrame with the unified gender column.
    """
    
    # Define a mapping for unification
    gender_mapping = {
        0: 'Male', 1: 'Female',  # Numerical values
        '0': 'Male', '1': 'Female',  # Stringified numbers
        'male': 'Male', 'Male': 'Male',  # Case-insensitive male
        'female': 'Female', 'Female': 'Female'  # Case-insensitive female
    }
    
    # Apply the mapping to the column
    df[column_name] = df[column_name].map(gender_mapping)
    
    return df

# 14. convert to from object to float, 
# cleaning and transformation of values with ',' separator for '.' separator in different columns ✔️
def convert_to_float(df, column_name):
    """
    Remove dollar signs from the specified columns and handle ',' as decimal separator. Convert to numeric.

    Args:
    - df (pd.DataFrame): The DataFrame containing the column.
    - column_name (str): The name of the column to unify.

    Returns:
    - Dataframe with the data unified with '.' for decimals separator.
    """

    if isinstance(column_name, str):
        column_name = [column_name]
        
    for c in column_name:
        # Convert to string and remove dollar signs
        s = df[c].astype(str).str.replace('$', '', regex=False)
        # Replace comma with dot
        s = s.str.replace(',', '.', regex=False)
        # Convert to float
        df[c] = pd.to_numeric(s, errors='coerce')

    return df

# 15. detects columns wiht and specific condition: ✔️
def inspect_column(df, column_name, condition=lambda x: x < 0, show_rows=20):
    """
    Inspects a specific column in a DataFrame:
    - Identifies values that meet a given condition (default: negative values).
    
    Args:
    - df (pd.DataFrame): pandas DataFrame.
    - column_name (str): column name to inspect.
    - condition: function to apply to each value (default: x < 0)
    - show_rows: number of rows to display (default: 20)

    Returns:
    - Prints descriptive statistics.
    - Displays the first few problematic rows.
    - Counts how many rows meet the condition.
    - Reports null values across all columns.
    """

    print(f'📊 Descriptive statistics for "{column_name}":')
    print(df[column_name].describe())
    print('***' * 20)

    # Filter rows where the condition is True
    invalid_values = df[df[column_name].apply(condition)]
    print(f'🔍 Rows with invalid values in "{column_name}"":')
    invalid_values.head(show_rows)
    print('***' * 20)

    print(f'📌 Count of invalid rows: {invalid_values.shape[0]}')
    print('***' * 20)

    # Check for nulls in the entire DataFrame
    print('🧼 Null values per column:')
    print(df.isnull().sum())

# 16. convert to positive values any column ✔️
def covert_negative_to_positive(df, column_name):
    """
    Converts all negative values in a DataFrame to positive values in a specific column.

    Args:
    - df (pd.DataFrame): Input DataFrame.
    - column_name (str): The name of the column to convert.

    Returns:
    - DataFrame: DataFrame with negative values converted to positive in the specific columns.
    """

    df[column_name] = df[column_name].abs()
    
    return df

# 17. correct mispelling in an specific column (could be for any column) ✔️
def correct_spelling(df, column_name):
    """
    Normalizes case and corrects misspellings in a categorical column.

    Args:
    - df (pd.DataFrame): The DataFrame to modify.
    - column_name (str): The name of the column to correct.

    Returns:
    - DataFrame: The modified DataFrame with unified and corrected categories.
    """

    df = df.copy()

    df[column_name] = df[column_name].apply(
        lambda x: x.lower() if isinstance(x, str) else x
    )

    df[column_name] = df[column_name].apply(
        lambda x: re.sub(r'\bmarreid\b', 'married', x) if isinstance(x, str) else x
    )

    df[column_name] = df[column_name].apply(
        lambda x: x.capitalize() if isinstance(x, str) else x
    )

    return df

# 18. unify values for 'Yes' and 'No' in any column: ✔️
def unify_yes_no(df, column_name):
    """
    Unifies values in a column to 'Yes' or 'No', handling mixed types and preserving NaNs.

    Args:
    - df (pd.DataFrame): The DataFrame to modify.
    - column_name (str): The name of the column to process.

    Returns:
    - DataFrame: The modified DataFrame.
    """

    df = df.copy()

    def normalize(value):
        if pd.isna(value):
            return value  # Preserve NaN
        if str(value).strip().lower() in ['1', 'true', 'yes']:
            return 'Yes'
        if str(value).strip().lower() in ['0', 'false', 'no']:
            return 'No'
        return value  # Leave other values untouched

    df[column_name] = df[column_name].apply(normalize)
    
    return df

# 19. convert from float to int any column ✔️
def convert_floats_to_int(df, columns_name):
    """
    Converts float values to integers in specified columns of a DataFrame.

    Args:
    - df (pd.DataFrame): The input DataFrame.
    - columns_name (list): List of column names to convert.

    Returns:
    - DataFrame: DataFrame with specified columns converted to integers.
    """
    for column in columns_name:
        if column in df.columns:
            df[column] = df[column].astype(float).round().astype('Int64')
    
    return df

# 20. extract values for 'roledepartament' column: ✔️
def extract_role_and_drop(df, source_column, new_column):
    """
    Extracts the role from a column formatted as 'Role - Department',
    stores it in a new column, and drops the original column.

    Args:
    - df (pd.DataFrame): The DataFrame to modify.
    - source_column (str): The column containing combined role and department.
    - new_column (str): The name of the new column to store the role.

    Returns:
    - DataFrame: The modified DataFrame.
    """
    df = df.copy()

    # Extract the role
    df[new_column] = df[source_column].str.split(' - ').str[0]

    # Drops de original column
    df.drop(columns=[source_column], inplace=True)

    return df

# 21. impute nulls values for mean, median or mode depending of the type of values: ✔️
def impute_mean_median_mode(df, col, threshold=0.5):
    """
    Impute null values in a column based on its distribution symmetry.
    
    - If numeric and symmetric (|skew| < threshold): use rounded mean
    - If numeric and asymmetric: use rounded median
    - If categorical: use mode

    Args: 
    - df (pd.DataFrame): The DataFrame to modify.
    - col (str): The column to impute the null values.
    - threshold (float): The limit that determines whether the distribution is symmetric (default is 0.5)
    
    Returns:
    - DataFrame with a new column named '<col>_imputed' without overwriting the original.
    """

    if col not in df.columns:
        print(f"❌ The column '{col}' does not exist in the DataFrame.")
        return df

    new_col = col + "_imputed"

    if is_numeric_dtype(df[col]):
        series = df[col]
        skew_value = series.skew(skipna=True)

        if abs(skew_value) < threshold:
            fill_value = round(series.mean())
            metodo = "mean"
            distribucion = "Symmetric"
        else:
            fill_value = round(series.median())
            metodo = "median"
            distribucion = "Asymmetric"

        print(f"📊 {distribucion} distribution (skew={skew_value:.3f}). Imputed using {metodo} → {fill_value}.")
    else:
        fill_value = df[col].mode(dropna=True)[0]
        metodo = "mode"
        print(f"🔠 Categorical column. Imputed using mode: '{fill_value}'.")

    # Attribute without modifying the original type
    df[new_col] = df[col].fillna(fill_value)
    print(f"✅ New column created: '{new_col}'")

    return df

# 22. function to impute nulls for a new category in object values: ✔️
def impute_nulls_categorical(df, columns=None):
    """
    Replaces missing values in specified categorical columns with 'Unknown'.
    
    Args:
    - df (pd.DataFrame): The input DataFrame.
    - columns (list, optional): List of column names to process. (Default = None, all object and category columns are processed)
        
    Returns:
    - DataFrame: The DataFrame with missing values replaced.
    """

    if columns is None:
        columns = df.select_dtypes(include=['object', 'category']).columns
    
    df[columns] = df[columns].fillna('Unknown')
    
    return df

# 23. function to impute numerical nulls for stadistics values: ✔️
def RFR_impute(df, col_to_impute, feature_cols):
    """
    Impute missing values in a specified column using RandomForestRegressor.

    Args:
    - df (pd.DataFrame): The DataFrame containing the data.
    - col_to_impute (str): The name of the column to impute.
    - feature_cols (list): List of feature columns to use for prediction.
    
    Returns:
    - DataFrame: The DataFrame with the imputed column as integer.
    """

    df_RF = df[[col_to_impute] + feature_cols]

    # Categorical encoding
    df_encoded = pd.get_dummies(
        df_RF,
        columns=[col for col in feature_cols if df[col].dtype == 'object'],
        drop_first=True
    )

    # Define the IterativeImputer with RandomForestRegressor
    imputer_iter = IterativeImputer(
        estimator=RandomForestRegressor(n_estimators=50, random_state=42),
        max_iter=10,
        random_state=42
    )

    df_imputed_array = imputer_iter.fit_transform(df_encoded)
    df_imputed = pd.DataFrame(df_imputed_array, columns=df_encoded.columns)

    new_col = col_to_impute + "_imputed"
    df[new_col] = df_imputed[col_to_impute].round().astype(int)

    return df

# 24. round decimals
def round_dataframe(df):
    """
    Rounds all numeric values in a DataFrame to 2 decimal places.
    
    Args:
    - df (pd.DataFrame): The input DataFrame.
        
    Returns:
    - DataFrame: A new DataFrame with rounded values.
    """
    return df.round(2)

# 25. calculate years in current role with 2 columns: ✔️
def update_years_in_current_role(df, col_company='yearsatcompany', col_promotion='yearssincelastpromotion', target_col='yearsincurrentrole'):
    """
    Updates or creates 'yearsincurrentrole' by subtracting years since last promotion from years at company.
    Only fills missing values in the target column.

    Args:
    - df (pd.DataFrame): The input DataFrame.
    - col_company (str): Column name for years at company.
    - col_promotion (str): Column name for years since last promotion.
    - target_col (str): Name of the column to update or create.

    Returns:
    - DataFrame: DataFrame with updated 'yearsincurrentrole' column.
    """
    
    if col_company in df.columns and col_promotion in df.columns:
        # Calculate the difference
        calculated = df[col_company] - df[col_promotion]

        # Clean: remove negatives or invalid values
        calculated_clean = calculated.apply(lambda x: x if pd.notnull(x) and x >= 0 else None)

        # If target column exists, only fill missing values
        if target_col in df.columns:
            df[target_col] = df[target_col].combine_first(calculated_clean)
        else:
            df[target_col] = calculated_clean
    else:
        print(f"Column(s) missing: {col_company}, {col_promotion}")

    return df

# 26. drop columns: ✔️
def drop_columns(df, columns_name):
    """
    Drops specified columns from a DataFrame.

    Args:
    - df (pd.DataFrame): The DataFrame to modify.
    - columns_name (list or str): Column name(s) to drop.

    Returns:
    - DataFrame: A new DataFrame with the specified columns removed.
    """

    if isinstance(columns_name, str):
        columns_name = [columns_name]  # Convert single column name to a list

    existing_cols = [col for col in columns_name if col in df.columns]

    return df.drop(columns=existing_cols, axis=1)

# 27. simplify columns name after imputing values and drop columns to avoid duplication:
def simplify_column_names(df):
    """
    Renames columns by removing everything after the first underscore.

    Args:
    - df (pd.DataFrame): The input DataFrame.

    Returns:
    - DataFrame: DataFrame with simplified column names.
    """

    new_columns = {col: col.split('_')[0] for col in df.columns}
    df = df.rename(columns=new_columns)
    
    return df

# 28. function to divide a value in two digits and keep the first ✔️
def extract_first_digit(df, col):
    """
    Replace each two-digit integer value in the specified column with its first digit. 

    Args:
    - df (pd.DataFrame): The DataFrame containing the column. 
    - col (str): The name of the column to transform. 

    Returns:
    - DataFrame: The DataFrame with the modified column.
    """

    if col not in df.columns:
        print(f"❌ The column '{col}' does not exist in the DataFrame.")
        return df

    def transform(value):
        if pd.isna(value):
            return value
        try:
            valor_int = int(value)
            if 10 <= valor_int <= 99:
                return valor_int // 10
            else:
                return valor_int
        except:
            return value  # If it cannot be converted, leave it as is.

    df[col] = df[col].apply(transform)
    print(f"✅ The column '{col}' It was transformed. The first digit was extract where possible.")

    return df

# 29. save clean dataframe ✔️
def save_dataframe_to_csv(df, file_path, include_index=False):
    """
    Saves a Pandas DataFrame to a CSV file.

    Args:
    - dataframe (pd.DataFrame): The DataFrame to save.
    - file_path (str): The path (including filename) where the CSV will be saved.
    - include_index (bool): Whether to include the DataFrame's index in the CSV (default is False).
    """
    
    try:
        df.to_csv(file_path, index=include_index)
        print(f"DataFrame successfully saved to {file_path}")
    except Exception as e:
        print(f"An error occurred while saving the DataFrame: {e}")
# %%
# ----------------------- ETL ----------------------------
def ETL_load_db(file_path, delimiter, index_col):
    # Data handling
    import pandas as pd
    import numpy as np
    import re
    # Visualization tools
    import matplotlib.pyplot as plt
    import seaborn as sns
    from scipy.stats import chi2_contingency, fisher_exact
    # Data preprocessing and modeling for missing values
    import word2number
    from word2number import w2n
    from sklearn.impute import SimpleImputer 
    from sklearn.experimental import enable_iterative_imputer
    from sklearn.impute import IterativeImputer 
    from sklearn.impute import KNNImputer 
    from scipy import stats
    from sklearn.ensemble import RandomForestRegressor
    from pandas.api.types import is_numeric_dtype
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.model_selection import train_test_split
    from statsmodels.graphics.mosaicplot import mosaic
    # Configurations
    # pd.set_option('display.max_columns', None) 
    pd.set_option('display.float_format', '{:.2f}'.format)
    # General style
    sns.set(style="whitegrid")
    plt.rcParams["figure.figsize"] = (10, 6)
    # Warnings
    import warnings
    import matplotlib
    matplotlib.rcParams.update({'figure.max_open_warning': 0})
    warnings.simplefilter(action='ignore', category=FutureWarning)
    warnings.filterwarnings('ignore')
    warnings.filterwarnings('ignore', category=UserWarning)
    # Functions
    df = load_data(file_path, delimiter=',', index_col=index_col)
    return df
# %%
def ETL_visual_df(df):
    cat_summary = display_categorical_summary(df)
    num_summary = display_metrics(df)
    return df, cat_summary, num_summary
# %%
def ETL_unify_df(df):
    df = convert_column_lowercase(df)
    print("✅ Column names converted to lowercase.")

    df = replace_underscores(df)
    print("✅ Underscores replaced with spaces.")

    df = capitalize_dataframe(df)
    print("✅ String values capitalized.")

    return df
# %%
def ETL_duplicated_df(df,column_name): # revisar si puede revisar todo el data frame
    check_duplicates_in_column(df, column_name)
    df = drop_duplicates_in_column(df, column_name, keep='first') # como escoger cual dato?    
    return df
# %%
def ETL_round_simplify_df(df):
    df = round_dataframe(df)
    df = simplify_column_names(df)
    return df
# %%