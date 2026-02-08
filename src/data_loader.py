# Handles raw data ingestion, missing value imputation for 'LineOfCode', and sanitization of negative 'NoOfImage' counts.
import sqlite3
import pandas as pd
import os

def load_and_clean_data(relative_path):
    # convert relative path to absolute path 
    base_path = os.path.dirname(os.path.abspath(__file__))
    absolute_db_path = os.path.normpath(os.path.join(base_path, relative_path))
    print(f"Loading database from: {absolute_db_path}")

    if not os.path.exists(absolute_db_path):
        raise FileNotFoundError(f"File not found at {absolute_db_path}")

    # connect and query the database
    conn = sqlite3.connect(absolute_db_path)
    df = pd.read_sql_query("SELECT * from phishing_data", conn)
    conn.close()

    # clean the data
    df['NoOfImage'] = df['NoOfImage'].clip(lower=0)
    df['LineOfCode'] = df['LineOfCode'].fillna(df['LineOfCode'].median())
    
    return df