def analyze_trend(df):
    trend = df['temperature'].rolling(window=30).mean()
    print("Trend Calculated")