
from flask import Flask, render_template, request
import joblib
import pandas as pd
from pathlib import Path


# --------------------------------
# 1. Initialize Flask application
# --------------------------------

app = Flask(__name__)


# --------------------------------
# 2. Locate project directories
# --------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "saved_models" / "customer_churn_model.pkl"


# --------------------------------
# 3. Load saved ML model artifacts
# --------------------------------

model_artifacts = joblib.load(MODEL_PATH)

preprocessor = model_artifacts["preprocessor"]
model = model_artifacts["model"]
threshold = float(model_artifacts["threshold"])
feature_names = model_artifacts["feature_names"]


# --------------------------------
# 4. Define input feature order
# --------------------------------

FEATURE_COLUMNS = [
    "gender",
    "SeniorCitizen",
    "Partner",
    "Dependents",
    "tenure",
    "PhoneService",
    "MultipleLines",
    "InternetService",
    "OnlineSecurity",
    "OnlineBackup",
    "DeviceProtection",
    "TechSupport",
    "StreamingTV",
    "StreamingMovies",
    "Contract",
    "PaperlessBilling",
    "PaymentMethod",
    "MonthlyCharges",
    "TotalCharges"
]


# --------------------------------
# 5. Dashboard route
# --------------------------------

@app.route("/")
def dashboard():
    return render_template("dashboard.html")


# --------------------------------
# 6. Customer churn prediction route
# --------------------------------

@app.route("/predict", methods=["GET", "POST"])
def predict():

    if request.method == "GET":
        return render_template("predict.html")

    try:

        customer_data = {

            "gender": request.form["gender"],

            "SeniorCitizen": int(
                request.form["SeniorCitizen"]
            ),

            "Partner": request.form["Partner"],

            "Dependents": request.form["Dependents"],

            "tenure": int(
                request.form["tenure"]
            ),

            "PhoneService": request.form["PhoneService"],

            "MultipleLines": request.form["MultipleLines"],

            "InternetService": request.form["InternetService"],

            "OnlineSecurity": request.form["OnlineSecurity"],

            "OnlineBackup": request.form["OnlineBackup"],

            "DeviceProtection": request.form["DeviceProtection"],

            "TechSupport": request.form["TechSupport"],

            "StreamingTV": request.form["StreamingTV"],

            "StreamingMovies": request.form["StreamingMovies"],

            "Contract": request.form["Contract"],

            "PaperlessBilling": request.form["PaperlessBilling"],

            "PaymentMethod": request.form["PaymentMethod"],

            "MonthlyCharges": float(
                request.form["MonthlyCharges"]
            ),

            "TotalCharges": float(
                request.form["TotalCharges"]
            )
        }

        customer_df = pd.DataFrame(
            [customer_data],
            columns=FEATURE_COLUMNS
        )

        processed_customer = preprocessor.transform(
            customer_df
        )

        churn_probability = model.predict_proba(
            processed_customer
        )[0][1]

        if churn_probability >= threshold:
            prediction = "Likely to Churn"
            prediction_status = "churn"
        else:
            prediction = "Likely to Stay"
            prediction_status = "stay"

        churn_percentage = round(
            churn_probability * 100, 2
        )

        return render_template(
            "result.html",
            prediction=prediction,
            prediction_status=prediction_status,
            churn_probability=churn_percentage,
            threshold=threshold * 100,
            customer_data=customer_data
        )

    except (ValueError, KeyError):

        return render_template(
            "predict.html",
            error="Please enter valid values for all customer fields."
        )


# --------------------------------
# 7. Churn analytics route
# --------------------------------

@app.route("/analytics")
def analytics():
    return render_template("analytics.html")


# --------------------------------
# 8. Model performance route
# --------------------------------

@app.route("/model")
def model_performance():
    return render_template("model.html")


# --------------------------------
# 9. Run Flask application
# --------------------------------

if __name__ == "__main__":

    print("Starting ChurnIQ...")
    print("Model loaded successfully!")
    print("Decision Threshold:", threshold)

    app.run(debug=True)
