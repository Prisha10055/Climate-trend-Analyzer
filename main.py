from src.data_loader import load_data
from src.preprocess import clean_data
from src.eda import perform_eda
from src.trend_analysis import analyze_trend
from src.anomaly_detection import detect_anomalies
from src.forecast import forecast_temperature

def main():
    df = load_data("data/climate_data.csv")
    
    df = clean_data(df)
    
    perform_eda(df)
    
    analyze_trend(df)
    
    detect_anomalies(df)
    
    forecast_temperature(df)

if __name__ == "__main__":
    main()