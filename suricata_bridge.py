import json
import pandas as pd

def parse_suricata_alerts():
    with open("suricata_alerts.json") as f:
        alerts = json.load(f)
    alert_data = []
    for entry in alerts:
        if entry.get("event_type") == "alert":
            alert_data.append({
                "src_ip": entry.get("src_ip"),
                "dest_ip": entry.get("dest_ip"),
                "alert": entry["alert"]["signature"]
            })
    pd.DataFrame(alert_data).to_csv("suricata_parsed.csv", index=False)
    print("✅ Suricata alerts parsed")

if __name__ == "__main__":
    parse_suricata_alerts()