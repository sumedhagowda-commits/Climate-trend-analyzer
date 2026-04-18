import matplotlib.pyplot as plt
import os

def plot_all(df):
    os.makedirs("outputs/plots", exist_ok=True)

    # Temperature over time
    plt.figure()
    plt.plot(df['date'], df['temperature'])
    plt.title("Temperature Over Time")
    plt.savefig("outputs/plots/temp_over_time.png")
    plt.close()

    # Monthly Seasonality
    monthly_avg = df.groupby('month')['temperature'].mean()

    plt.figure()
    monthly_avg.plot(kind='bar')
    plt.title("Average Monthly Temperature (Seasonality)")
    plt.xlabel("Month")
    plt.ylabel("Temperature")
    plt.savefig("outputs/plots/monthly_temp.png")
    plt.close()

    # Anomaly Visualization
    plt.figure()

    normal = df[df['anomaly'] == 1]
    anomalies = df[df['anomaly'] == -1]

    plt.plot(normal['date'], normal['temperature'], label='Normal')
    plt.scatter(anomalies['date'], anomalies['temperature'], color='red', label='Anomaly')

    plt.title("Temperature Anomalies Detection")
    plt.legend()

    plt.savefig("outputs/plots/anomalies.png")
    plt.close()