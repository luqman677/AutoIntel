from flask import Flask, render_template, request
import pandas as pd
import joblib

app = Flask(__name__)

# Load trained AI model
model = joblib.load("model.pkl")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():

    symptoms = pd.DataFrame([{
        "hard_start": int("hard_start" in request.form),
        "rough_idle": int("rough_idle" in request.form),
        "poor_acceleration": int("poor_acceleration" in request.form),
        "high_fuel_consumption": int("high_fuel_consumption" in request.form),
        "overheating": int("overheating" in request.form),
        "engine_noise": int("engine_noise" in request.form),
        "battery_warning": int("battery_warning" in request.form),
        "black_smoke": int("black_smoke" in request.form)
    }])

    prediction = model.predict(symptoms)[0]

    return render_template(
        "index.html",
        prediction=prediction
    )

if __name__ == "__main__":
    app.run(debug=False)
