from datetime import datetime
from flask import Flask, request, jsonify
from congestion_tax_calculator import get_tax

app = Flask(__name__)


def parse_date(value: str) -> datetime:
    return datetime.fromisoformat(value)

@app.route("/toll", methods=["POST"])
def toll():
    data = request.get_json()

    vehicle_name = data.get("vehicle")
    dates_raw = data.get("dates")

    if not vehicle_name or not dates_raw:
        return jsonify({"error": "vehicle and dates are required"}), 400

    try:
        dates = sorted(parse_date(d) for d in dates_raw) # Catches empty list and invalid date formats
    except Exception as e:
        return jsonify({"error": str(e)}), 400

    tax = get_tax(vehicle_name, dates)

    return jsonify({"tax": tax})


if __name__ == "__main__":
    app.run(port=5000)