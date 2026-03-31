import pandas as pd
from sklearn.ensemble import IsolationForest

def detect_anomalies(df: pd.DataFrame) -> pd.DataFrame:
    """
    Detect anomalies in cost data
    """
    df_model = df.copy()

    X = df_model[["cost"]]

    model = IsolationForest(contamination=0.1, random_state=42)
    df_model["anomaly"] = model.fit_predict(X)

    df_model["anomaly_flag"] = df_model["anomaly"].apply(lambda x: 1 if x == -1 else 0)

    return df_model