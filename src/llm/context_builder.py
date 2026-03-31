import pandas as pd

def build_context(df: pd.DataFrame):
    """
    Build context for LLM ensuring correct service comparison
    """
    insights = []

    df = df.sort_values(by=["service", "date"])

    for service in df["service"].unique():
        service_df = df[df["service"] == service].reset_index(drop=True)

        for i in range(1, len(service_df)):
            curr = service_df.iloc[i]
            prev = service_df.iloc[i - 1]

            if curr["anomaly_flag"] == 1:
                change = ((curr["cost"] - prev["cost"]) / prev["cost"]) * 100

                text = f"""
                Service: {curr['service']}
                Current Cost: {curr['cost']}
                Previous Cost: {prev['cost']}
                Change: {change:.2f}%
                """

                insights.append(text)

    return insights