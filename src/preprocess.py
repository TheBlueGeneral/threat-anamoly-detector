import pandas as pd

def load_logs(file_path: str):
    """Load UNSW-NB15 or Zeek/Suricata logs"""
    df = pd.read_csv(file_path)

    # For UNSW-NB15 dataset, select key numeric features
    if "dur" in df.columns:  # UNSW dataset
        features = df[["dur", "sbytes", "dbytes", "spkts", "dpkts"]]
        df = df.rename(columns={"srcip": "id.orig_h"})  # unify naming
    else:  # fallback for Zeek logs
        features = df[["duration", "orig_bytes", "resp_bytes", "orig_pkts", "resp_pkts"]]

    return df, features.fillna(0)

def extract_features(df: pd.DataFrame):
    """Convert logs into numerical features for ML"""
    features = pd.DataFrame()
    features["duration"] = df.get("duration", 0)	
    features["orig_bytes"] = df.get("orig_bytes", 0)
    features["resp_bytes"] = df.get("resp_bytes", 0)
    features["orig_pkts"] = df.get("orig_pkts", 0)
    features["resp_pkts"] = df.get("resp_pkts", 0)
    return features.fillna(0)
