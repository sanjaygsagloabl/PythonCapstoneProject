
import pandas as pd

def clean_data(path):
    df = pd.read_excel(path)
    numeric_cols = df.select_dtypes(include='number').columns
    categorical_cols = df.select_dtypes(include='object').columns
    df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].median())
    df[categorical_cols] = df[categorical_cols].fillna("Unknown")
    severity_map = {"INFO": 0, "WARN": 1, "ERROR": 2}
    df["severity"] = df["severity"].map(severity_map)
    df = pd.get_dummies(df, columns=["connector_type", "source_system", "destination_system"], drop_first=True)
    return df
