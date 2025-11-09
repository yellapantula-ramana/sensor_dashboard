from flask import Flask, jsonify, render_template
from collector import get_sensor_data

app = Flask(__name__)

@app.route("/")
def index():
    """Render the dashboard UI."""
    return render_template("index.html")

@app.route("/data")
def data():
    """Return simulated sensor data as JSON."""
    return jsonify(get_sensor_data())

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
