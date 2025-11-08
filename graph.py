import pandas as pd
import matplotlib.pyplot as plt
import base64
from io import BytesIO

def generate_bar_chart():
    try:
        df = pd.read_csv("results.csv")
        counts = df["anomaly"].value_counts()
        plt.bar(counts.index.astype(str), counts.values)
        plt.xlabel("Anomaly")
        plt.ylabel("Count")
        plt.title("Anomaly Distribution")
        buf = BytesIO()
        plt.savefig(buf, format="png")
        plt.close()
        return base64.b64encode(buf.getvalue()).decode("utf-8")
    except:
        return None