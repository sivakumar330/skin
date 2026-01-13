import numpy as np
import joblib
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.utils.class_weight import compute_class_weight
from config import CLASSES   # 🔥 IMPORTANT

# ==============================
# Load features & labels
# ==============================
X = np.load("ml_features.npy")
y = np.load("ml_labels.npy")

print("Features shape:", X.shape)
print("Labels shape:", y.shape)

# ==============================
# Handle class imbalance
# ==============================
class_weights = compute_class_weight(
    class_weight="balanced",
    classes=np.unique(y),
    y=y
)

class_weight_dict = {
    cls: weight for cls, weight in zip(np.unique(y), class_weights)
}

print("Class weights:", class_weight_dict)

# ==============================
# ML Pipeline (BEST PRACTICE)
# ==============================
model = Pipeline([
    ("scaler", StandardScaler()),   # 🔥 MUST for SVM
    ("svm", SVC(
        kernel="rbf",
        probability=True,
        C=5,               # slightly lower = stable
        gamma="scale",
        class_weight=class_weight_dict
    ))
])

# ==============================
# Train model
# ==============================
model.fit(X, y)

# ==============================
# Save model + classes
# ==============================
joblib.dump(model, "model/skin_ml_model.pkl")
joblib.dump(CLASSES, "model/classes.pkl")   # 🔥 VERY IMPORTANT

print("✅ ML model trained & saved successfully")
