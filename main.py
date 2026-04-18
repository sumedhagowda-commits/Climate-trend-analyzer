import sys
import os
sys.path.append(os.path.abspath(os.path.dirname(__file__)))
from src.data_loader import load_data
from src.preprocess import clean_data
from src.eda import perform_eda
from src.features import add_features
from src.trend import analyze_trend
from src.anomaly import detect_anomalies
from src.visualize import plot_all

def main():
    df = load_data("data/climate_data.csv")
    
    df = clean_data(df)
    perform_eda(df)
    
    df = add_features(df)
    analyze_trend(df)
    
    df = detect_anomalies(df)
    plot_all(df)

if __name__ == "__main__":
    main()