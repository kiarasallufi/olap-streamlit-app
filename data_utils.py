import pandas as pd

def load_data():
    df = pd.read_csv("data/global_retail_sales.csv")
    return df