import os

def reset_system():
    for f in ["results.csv", "results.xlsx", "results.pdf", "report_bundle.zip", "live_feed.csv"]:
        if os.path.exists(f):
            os.remove(f)
            print(f"🧹 Deleted {f}")
    print("✅ System reset complete")

if __name__ == "__main__":
    reset_system()