import requests

WEBHOOK_URL = "http://localhost:5000/alert"

def send_alert(ip, intel, log_data):
    payload = {
        "ip": ip,
        "intel": intel,
        "log": log_data
    }
    requests.post(WEBHOOK_URL, json=payload)
