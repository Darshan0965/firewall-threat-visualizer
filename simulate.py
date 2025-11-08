import pandas as pd
import random

def generate_demo_traffic():
    data = []
    for _ in range(100):
        size = random.choice([60, 64, 1500, 2000])
        src = random.choice(["192.168.1.2", "10.0.0.5", "172.16.0.1"])
        dst = random.choice(["8.8.8.8", "10.0.0.1", "192.168.1.100"])
        data.append([size, src, dst])
    df = pd.DataFrame(data, columns=["frame.len", "ip.src", "ip.dst"])
    df.to_csv("sample_traffic.csv", index=False)
    print("✅ Simulated traffic saved to sample_traffic.csv")

if __name__ == "__main__":
    generate_demo_traffic()