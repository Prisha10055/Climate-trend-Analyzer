import matplotlib.pyplot as plt
import os

def perform_eda(df):
    # Create folders safely
    os.makedirs("outputs/graphs", exist_ok=True)

    # ---------- TEMPERATURE ----------
    plt.figure(figsize=(12,6))
    plt.plot(df['date'], df['temperature'], marker='o')
    plt.title("Temperature Trend Over Time")
    plt.xlabel("Date")
    plt.ylabel("Temperature (°C)")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("outputs/graphs/temp_trend.png")
    plt.show()
    plt.close()

    # ---------- RAINFALL ----------
    plt.figure(figsize=(12,6))
    plt.plot(df['date'], df['rainfall'], marker='o')
    plt.title("Rainfall Trend Over Time")
    plt.xlabel("Date")
    plt.ylabel("Rainfall (mm)")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("outputs/graphs/rainfall_trend.png")
    plt.show()
    plt.close()

    # ---------- HUMIDITY ----------
    plt.figure(figsize=(12,6))
    plt.plot(df['date'], df['humidity'], marker='o')
    plt.title("Humidity Trend Over Time")
    plt.xlabel("Date")
    plt.ylabel("Humidity (%)")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("outputs/graphs/humidity_trend.png")
    plt.show()
    plt.close()



    print("EDA graphs saved successfully!")