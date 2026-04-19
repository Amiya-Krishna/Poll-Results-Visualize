import pandas as pd

def clean_data(df):
    if df is None:
        return None

    # remove duplicates
    df = df.drop_duplicates()

    # convert numeric safely
    if "Satisfaction" in df.columns:
        df["Satisfaction"] = pd.to_numeric(df["Satisfaction"], errors="coerce")

    # remove missing values
    df = df.dropna()

    return df