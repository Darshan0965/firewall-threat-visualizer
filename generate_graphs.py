import pandas as pd
import matplotlib.pyplot as plt

# Load the CSV
df = pd.read_csv("results.csv")

# Rename columns if needed (optional safety)
df.columns = [col.strip().lower().replace(".", "_") for col in df.columns]

# 📊 1. Anomaly Frequency
plt.figure(figsize=(6, 4))
df["anomaly"].value_counts().plot(kind="bar", color="orange")
plt.title("Anomaly Frequency")
plt.xlabel("Anomaly Type")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("anomaly_frequency.png")
plt.close()

# 📊 2. Source IP Activity
plt.figure(figsize=(6, 4))
df["ip_src"].value_counts().head(10).plot(kind="bar", color="skyblue")
plt.title("Top 10 Source IPs")
plt.xlabel("Source IP")
plt.ylabel("Packet Count")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("source_ip_activity.png")
plt.close()

# 📊 3. Packet Size Distribution
if "frame_len" in df.columns:
    plt.figure(figsize=(6, 4))
    plt.hist(df["frame_len"], bins=20, color="green", edgecolor="black")
    plt.title("Packet Size Distribution")
    plt.xlabel("Frame Length")
    plt.ylabel("Frequency")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("packet_size_distribution.png")
    plt.close()
else:
    print("⚠️ 'frame_len' column not found. Skipping packet size chart.")

print("✅ Graphs generated successfully.")