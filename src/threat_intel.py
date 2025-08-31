import requests

ABUSEIPDB_KEY = "YOUR_API_KEY"
OTX_KEY = "YOUR_API_KEY"

def enrich_ip(ip):
    intel = {}
    try:
        resp = requests.get(f"https://api.abuseipdb.com/api/v2/check?ipAddress={ip}",
                            headers={"Key": ABUSEIPDB_KEY, "Accept": "application/json"})
        intel["abuse_score"] = resp.json().get("data", {}).get("abuseConfidenceScore", "N/A")
    except:
        intel["abuse_score"] = "API error"

    intel["otx"] = "Known malicious" if intel["abuse_score"] != "N/A" else "Clean"
    return intel
