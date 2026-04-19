def detect_anomalies(df):
    mean = df['temperature'].mean()
    std = df['temperature'].std()
    
    df['anomaly'] = df['temperature'].apply(
        lambda x: 1 if abs(x - mean) > 2 * std else 0
    )
    
    print("Anomalies Detected")