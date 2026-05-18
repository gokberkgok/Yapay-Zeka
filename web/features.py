from __future__ import annotations
import pandas as pd
CURRENT_YEAR = 2024
def add_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["milage"] = (
        df["milage"]
        .astype(str)
        .str.replace(" mi.", "", regex=False)
        .str.replace(",", "", regex=False)
    )
    df["milage"] = pd.to_numeric(df["milage"], errors="coerce")
    df["model_year"] = pd.to_numeric(df["model_year"], errors="coerce")
    df["car_age"] = CURRENT_YEAR - df["model_year"]
    return df.drop(columns=["model_year"])
