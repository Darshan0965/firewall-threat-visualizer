import zipfile
from pathlib import Path

def bundle_outputs():
    files = ["results.csv", "results.xlsx", "results.pdf", "live_feed.csv"]
    with zipfile.ZipFile("report_bundle.zip", "w") as zipf:
        for f in files:
            if Path(f).exists():
                zipf.write(f, arcname=Path(f).name)
    print("✅ Bundled into report_bundle.zip")

if __name__ == "__main__":
    bundle_outputs()