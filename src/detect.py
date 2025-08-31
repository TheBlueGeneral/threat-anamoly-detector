import joblib
import numpy as np
from tensorflow.keras.models import load_model
from preprocess import load_logs, extract_features
from alert import send_alert
from threat_intel import enrich_ip

def detect_anomalies(log_file):
    df = load_logs(log_file)
    X = extract_features(df)

    # Isolation Forest
    clf = joblib.load("models/isolation_forest.pkl")
    preds_if = clf.predict(X)

    # Autoencoder
    autoencoder = load_model("models/autoencoder.h5")
    recon = autoencoder.predict(X)
    mse = np.mean(np.power(X - recon, 2), axis=1)
    preds_ae = (mse > mse.mean() + 2*mse.std()).astype(int)

    for i, row in df.iterrows():
        if preds_if[i] == 1 or preds_ae[i] == 1:
            ip = row.get("id.orig_h", "unknown")
            intel = enrich_ip(ip)
            send_alert(ip, intel, row.to_dict())

if __name__ == "__main__":
    detect_anomalies("data/sample_logs.csv")
