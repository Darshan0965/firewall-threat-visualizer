import pandas as pd
import time

def replay_traffic():
    df = pd.read_csv("sample_traffic.csv")
    for _, row in df.iterrows():
        print(f"Packet: {row['ip.src']} → {row['ip.dst']} | Size: {row['frame.len']}")
        time.sleep(0.1)

if __name__ == "_main_":
    replay_traffic()