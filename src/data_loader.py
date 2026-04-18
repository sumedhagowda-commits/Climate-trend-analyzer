import pandas as pd

def load_data(path):
    df = pd.read_csv(path, parse_dates=['date'])
    print("Data Loaded Successfully")
    return df