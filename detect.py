import pandas as pd
from sklearn.ensemble import IsolationForest

# Load simulated traffic
df = pd.read_csv("sample_traffic.csv")

# Select numeric features for anomaly detection
features = df[["frame.len"]]

# Apply Isolation Forest
model = IsolationForest(contamination=0.1, random_state=42)
df["anomaly"] = model.fit_predict(features)

# Save to results.csv
df.to_csv("results.csv", index=False)
print("✅ Anomaly detection complete. Saved to results.csv")