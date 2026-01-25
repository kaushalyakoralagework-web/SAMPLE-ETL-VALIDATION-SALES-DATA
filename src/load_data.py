import pandas as pd

def loading_sales_data(filepath: str)->pd.DataFrame:
    """
    Loading the data from CSV file
    """
    try:
        df = pd.read_csv(filepath, encoding='latin1')
        print(f"Loaded {len(df)}  records from {filepath}")
        return df

    except Exception as e:
        raise RuntimeError(f"failed to load the data {e} ")
