import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

# Load our dataset
data = pd.read_csv("dataset.csv")

# Separate symptoms and faults
X = data.drop("fault", axis=1)
y = data["fault"]

# Create the machine learning model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# Train the model
model.fit(X, y)

# Save the trained model
joblib.dump(model, "model.pkl")

print("Model trained successfully!")
print("Model saved as model.pkl")
