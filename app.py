
from flask import Flask, render_template, jsonify
from monitoring import get_server_stats

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("dashboard.html")


@app.route("/api/stats")
def stats():
    data = get_server_stats()

    usage = {
        "CPU": data["cpu"],
        "RAM": data["ram"],
        "Disk": data["disk"]
    }

    alerts = []

    for name, value in usage.items():
        if value >= 80:
            alerts.append(
                f"Warning! {name} usage is high: {value}%"
            )

    if any(value >= 95 for value in usage.values()):
        health = "Critical"
    elif alerts:
        health = "Warning"
    else:
        health = "Healthy"

    return jsonify({
        **data,
        "health": health,
        "alerts": alerts
    })


if __name__ == "__main__":
    import os

app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))

