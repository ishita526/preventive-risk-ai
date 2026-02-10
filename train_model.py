import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier

# Load dataset
data = pd.read_csv("diabetes.csv")

# Separate target
X = data.drop("diabetes", axis=1)
y = data["diabetes"]

# One-hot encode categorical features
X_encoded = pd.get_dummies(X, columns=["gender", "smoking_history"])

# Train model
model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)
model.fit(X_encoded, y)

# Save model AND feature columns
joblib.dump(model, "model.pkl")
joblib.dump(X_encoded.columns.tolist(), "model_features.pkl")

print("✅ Model trained and features saved")
