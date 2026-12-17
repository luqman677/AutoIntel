import joblib
import pandas as pd

# Load our trained model
model = joblib.load("model.pkl")

# Enter car symptoms
symptoms = pd.DataFrame([{
    "hard_start": 1,
    "rough_idle": 1,
    "poor_acceleration": 1,
    "high_fuel_consumption": 1,
    "overheating": 0,
    "engine_noise": 0,
    "battery_warning": 0,
    "black_smoke": 0
}])

# Predict the fault
prediction = model.predict(symptoms)

print("Possible fault:", prediction[0])
