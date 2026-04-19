plt.figure(figsize=(12,6))
plt.plot(df['date'], df['temperature'], linestyle='-', marker='o')

plt.title("Temperature Trend Over Time", fontsize=14)
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.grid(True)

plt.tight_layout()