import matplotlib.pyplot as plt
import os

def analyze_trend(df):
    os.makedirs("outputs/plots", exist_ok=True)

    # Temperature Trend
    yearly_temp = df.groupby('year')['temperature'].mean()

    plt.figure()
    yearly_temp.plot(title="Yearly Temperature Trend")
    plt.xlabel("Year")
    plt.ylabel("Temperature")
    plt.savefig("outputs/plots/temp_trend.png")
    plt.close()

    # Rainfall Trend 🔥
    yearly_rain = df.groupby('year')['rainfall'].mean()

    plt.figure()
    yearly_rain.plot(title="Yearly Rainfall Trend")
    plt.xlabel("Year")
    plt.ylabel("Rainfall")
    plt.savefig("outputs/plots/rainfall_trend.png")
    plt.close()