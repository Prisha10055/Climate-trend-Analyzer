import pandas as pd
import os

def load_data(path):
    # Get absolute path
    base_dir = os.path.dirname(os.path.dirname(__file__))
    full_path = os.path.join(base_dir, path)
    
    df = pd.read_csv(full_path)
    print("Data Loaded Successfully")
    return df