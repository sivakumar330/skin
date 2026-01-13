import os
import numpy as np
from PIL import Image
import tensorflow as tf
import joblib
from sklearn.metrics import accuracy_score, classification_report
from config import CLASSES, MEDICINE_DB

# Load models
cnn = tf.keras.applications.MobileNetV2(
    weights="imagenet",
    include_top=False,
    pooling="avg",
    input_shape=(224, 224, 3)
)

svm = joblib.load("model/skin_ml_model.pkl")

CLASSES = [
    "Eczema", "Melanoma", "Atopic Dermatitis",
    "Basal Cell Carcinoma (BCC)", "Melanocytic Nevi (NV)",
    "Benign Keratosis-like Lesions (BKL)", "Psoriasis",
    "Seborrheic Keratoses", "Tinea Ringworm Candidiasis",
    "Warts Molluscum Viral Infections", "actinic keratosis",
    "dermatofibroma", "nevus", "pigmented benign keratosis",
    "squamous cell carcinoma", "vascular lesion"
]

y_true = []
y_pred = []

def preprocess(img_path):
    img = Image.open(img_path).convert("RGB")
    img = img.resize((224, 224))
    img = np.array(img) / 255.0
    return np.expand_dims(img, axis=0)

for label_idx, label in enumerate(CLASSES):
    folder = f"test_dataset/{label}"
    if not os.path.exists(folder):
        continue

    for img_name in os.listdir(folder):
        img_path = os.path.join(folder, img_name)
        img = preprocess(img_path)

        features = cnn.predict(img, verbose=0)
        pred = svm.predict(features)[0]

        y_true.append(label_idx)
        y_pred.append(pred)

# Evaluation
print("Accuracy:", accuracy_score(y_true, y_pred))
print(classification_report(y_true, y_pred, target_names=CLASSES))
