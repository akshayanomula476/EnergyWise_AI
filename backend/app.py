
from flask import Flask, request, jsonify
from flask_cors import CORS
from math import isfinite
from database import save_record, get_records
import traceback

app = Flask(__name__)
CORS(app)


def get_suggestion(units):
    if units < 50:
        return "Good energy usage! Continue saving electricity."
    elif units < 150:
        return "Moderate usage. Switch off unused appliances."
    else:
        return "High usage. Reduce unnecessary electricity consumption."


@app.route("/")
def home():
    return jsonify({"message": "EnergyWise AI Backend Running"})


@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json(silent=True) or {}

    appliance = str(data.get("appliance", "Other")).strip()

    try:
        units = float(data.get("units"))
        rate = float(data.get("rate"))
    except (TypeError, ValueError):
        return jsonify({"error": "Enter valid numbers"}), 400

    if not appliance or not isfinite(units) or not isfinite(rate) or units < 0 or rate < 0:
        return jsonify({"error": "Enter valid non-negative values"}), 400

    bill = round(units * rate, 2)
    suggestion = get_suggestion(units)

    try:
        save_record(appliance, units, rate, bill)

    except Exception as e:
        error_details = traceback.format_exc()

        with open("error_log.txt", "w", encoding="utf-8") as file:
            file.write(error_details)

        print("DATABASE ERROR:", str(e))

        return jsonify({
            "error": "Database save failed. Check error_log.txt"
        }), 500

    return jsonify({
        "appliance": appliance,
        "units": units,
        "rate": rate,
        "bill": bill,
        "suggestion": suggestion
    })


@app.route("/records", methods=["GET"])
def records():
    try:
        return jsonify(get_records())

    except Exception:
        app.logger.exception("Supabase read failed")
        return jsonify({"error": "Could not load records"}), 500


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
