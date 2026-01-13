import numpy as np
import joblib
from sklearn.metrics import accuracy_score, classification_report

# Load features
X = np.load("ml_features.npy")
y = np.load("ml_labels.npy")

print("Total available samples:", len(X))

# 🔥 Select exactly 15000 samples for testing
X_test = X[:15000]
y_test = y[:15000]

# Load trained ML model
model = joblib.load("model/skin_ml_model.pkl")

# Predict
y_pred = model.predict(X_test)

# Accuracy
acc = accuracy_score(y_test, y_pred)

print("🔢 Total test images:", len(X_test))
print("✅ ML Model Accuracy:", round(acc * 100, 2), "%")

print("\nClassification Report:\n")
print(classification_report(y_test, y_pred))
