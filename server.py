from flask import Flask, render_template, jsonify, request
import pandas as pd
import joblib
from pathlib import Path

app = Flask(__name__)


# HOME PAGE
@app.route("/")
def home():
    return render_template("index.html")


# DASHBOARD STATISTICS
@app.route("/api/dashboard")
def dashboard():

    df = pd.read_csv("delivery_report.csv")

    df["Delivery_Status"] = (
        df["Delivery_Status"].fillna("Pending").str.strip()
    )

    total_matched = int(df["Matched_Quantity"].sum())

    delivered = int(
        df.loc[
            df["Delivery_Status"] == "Delivered",
            "Matched_Quantity"
        ].sum()
    )

    accepted = int(
        df.loc[
            df["Delivery_Status"] == "Accepted",
            "Matched_Quantity"
        ].sum()
    )

    pending = int(
        df.loc[
            df["Delivery_Status"] == "Pending",
            "Matched_Quantity"
        ].sum()
    )

    completion = (
        round((delivered / total_matched) * 100, 2)
        if total_matched > 0 else 0
    )

    return jsonify({
        "total_matched": total_matched,
        "delivered": delivered,
        "accepted": accepted,
        "pending": pending,
        "completion": completion
    })


# DELIVERY TABLE
@app.route("/api/deliveries")
def deliveries():

    df = pd.read_csv("delivery_report.csv")

    df["Delivery_Status"] = (
        df["Delivery_Status"].fillna("Pending").str.strip()
    )

    records = df[
        [
            "Organisation",
            "Food_Item",
            "Matched_Quantity",
            "Delivery_Status"
        ]
    ].to_dict(orient="records")

    return jsonify(records)


# AI DEMAND FORECASTING
@app.route("/api/predict-demand", methods=["POST"])
def predict_demand():

    try:

        model_path = Path("food_demand_model.pkl")

        if not model_path.exists():
            return jsonify({
                "error": "food_demand_model.pkl was not found."
            }), 500

        data = request.get_json(silent=True) or {}

        required = [
            "Day",
            "Food_Item",
            "Student_Count",
            "Weather",
            "Event"
        ]

        missing = [
            key for key in required
            if data.get(key) in (None, "")
        ]

        if missing:
            return jsonify({
                "error": "Please fill in: " + ", ".join(missing)
            }), 400

        try:
            student_count = int(data["Student_Count"])

            if student_count <= 0:
                raise ValueError

        except (TypeError, ValueError):
            return jsonify({
                "error": "Student count must be a positive whole number."
            }), 400

        # Load trained Random Forest model
        model = joblib.load(model_path)

        # Prepare input data
        input_data = pd.DataFrame([{
            "Day": str(data["Day"]).strip(),
            "Food_Item": str(data["Food_Item"]).strip(),
            "Student_Count": student_count,
            "Weather": str(data["Weather"]).strip(),
            "Event": str(data["Event"]).strip()
        }])

        # Predict demand
        prediction = float(model.predict(input_data)[0])

        predicted_demand = max(0, round(prediction))

        return jsonify({
            "predicted_demand": predicted_demand,
            "unit": "portions"
        })

    except Exception as error:

        return jsonify({
            "error": "Prediction failed: " + str(error)
        }), 500


if __name__ == "__main__":
    app.run(debug=True)