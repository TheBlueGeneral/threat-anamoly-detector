import pandas as pd
import matplotlib.pyplot as plt

def plot_anomalies(timestamps, preds):
    plt.figure(figsize=(10,5))
    plt.plot(timestamps, preds, 'ro-', label="Anomaly")
    plt.title("Anomaly Trends Over Time")
    plt.xlabel("Time")
    plt.ylabel("Anomaly (1=Yes, 0=No)")
    plt.legend()
    plt.show()
