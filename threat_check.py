import pandas as pd
import random
import os

def mock_threat_score(ip):
    return random.randint(0, 100)

def enrich_with_threat_score():
    if os.path.getsize("results.csv") == 0:
        print("⚠️ Error: results.csv is empty. Run convert.py first.")
        return
    df = pd.read_csv("results.csv")
    df["threat_score"] = df["ip.src"].apply(mock_threat_score)
    df.to_csv("results.csv", index=False)
    print("✅ Mock threat scores added")

if __name__ == "__main__":
    enrich_with_threat_score()