from sklearn.linear_model import LinearRegression
import numpy as np

def forecast_temperature(df):
    df['day'] = np.arange(len(df))
    
    X = df[['day']]
    y = df['temperature']
    
    model = LinearRegression()
    model.fit(X, y)
    
    future_days = np.array([[len(df)+i] for i in range(30)])
    predictions = model.predict(future_days)
    
    print("Forecast Complete")