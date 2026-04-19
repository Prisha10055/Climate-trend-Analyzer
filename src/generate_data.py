import pandas as pd
import numpy as np

dates = pd.date_range(start="2020-01-01", periods=365)

data = {
    "date": dates,
    "temperature": np.random.normal(30, 5, 365),
    "rainfall": np.random.normal(100, 20, 365),
    "humidity": np.random.normal(60, 10, 365)
}

df = pd.DataFrame(data)
df.to_csv("data/climate_data.csv", index=False)

print("Dataset created successfully!")