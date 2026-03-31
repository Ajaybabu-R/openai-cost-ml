import pandas as pd

def load_data(file_path: str) -> pd.DataFrame:
    """
    Load raw cost data
    """
    df = pd.read_csv(file_path)
    return df