# Threat Intelligence & Real-Time Anomaly Detection

## Overview
This project detects anomalous network traffic using Autoencoders and Isolation Forests, 
enriched with threat intelligence (AbuseIPDB, OTX), and sends alerts via Flask Webhook.

## Features
- Log ingestion (Zeek/Suricata CSV format)
- Feature extraction & preprocessing
- Anomaly detection using Isolation Forest & Autoencoder
- Threat intelligence enrichment with AbuseIPDB & OTX APIs
- Flask-based alert system with webhook integration
- Trend visualization

## File Structure
```
threat-anomaly-detector/
│── data/                      # sample Zeek/Suricata logs
│── models/                    # trained models
│── src/
│   ├── preprocess.py
│   ├── train.py
│   ├── detect.py
│   ├── threat_intel.py
│   ├── alert.py
│   └── visualize.py
│── app.py                     # Flask alert receiver
│── requirements.txt
│── README.md
```

## Usage
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Train models:
   ```bash
   python src/train.py
   ```

3. Run detection:
   ```bash
   python src/detect.py
   ```

4. Start alert receiver:
   ```bash
   python app.py
   ```

## Notes
- Replace API keys in `src/threat_intel.py` with your AbuseIPDB/OTX keys.
- Extendable with dashboards for SOC integration.
