import pandas as pd

def clean_cost_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean and standardize cost data
    """
    df.columns = df.columns.str.lower()

    rename_map = {
        "servicename": "service",
        "resourcename": "resource",
        "cost": "cost",
        "date": "date"
    }

    df = df.rename(columns=rename_map)

    df["date"] = pd.to_datetime(df["date"])

    df = df.dropna(subset=["date", "service", "cost"])

    return df


def aggregate_cost(df: pd.DataFrame) -> pd.DataFrame:
    """
    Aggregate cost per day per service
    """
    df_grouped = df.groupby(["date", "service"])["cost"].sum().reset_index()
    return df_grouped