from flask import Flask, render_template, request, redirect, jsonify
import pandas as pd
import os

app = Flask(__name__)

# 🔐 User credentials
credentials = {
    "admin": "admin123",
    "analyst": "analyst123",
    "guest": "guest123"
}

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        if username in credentials and credentials[username] == password:
            return redirect(f"/dashboard?user={username}")
        else:
            return "<h3 style='color:red;'>Invalid credentials. Try again.</h3>"
    return render_template("index.html")

@app.route("/dashboard")
def dashboard():
    user = request.args.get("user")
    if not user or user not in credentials:
        user = "guest"
    try:
        df = pd.read_csv("results.csv")
        df.columns = [col.strip().lower().replace(".", "_") for col in df.columns]
        data = df.to_dict(orient="records")
    except:
        data = []
    return render_template("dashboard.html", username=user, table_data=data)

@app.route("/chart-data")
def chart_data():
    try:
        df = pd.read_csv("results.csv")
        df.columns = [col.strip().lower().replace(".", "_") for col in df.columns]
        anomaly_counts = df['anomaly'].value_counts().to_dict()
        source_ips = df['ip_src'].value_counts().head(10).to_dict()
        return jsonify({
            "anomalies": anomaly_counts,
            "sources": source_ips
        })
    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)