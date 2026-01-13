from flask import Flask, request, jsonify
from flask_cors import CORS
import tensorflow as tf
import numpy as np
import cv2
import base64
from PIL import Image
import joblib

# ===============================
# APP SETUP
# ===============================
app = Flask(__name__)
CORS(app)

# ===============================
# LOAD CONFIG
# ===============================
from config import CLASSES, MEDICINE_DB

# ===============================
# LOAD MODELS
# ===============================

# CNN FEATURE EXTRACTOR
cnn_model = tf.keras.applications.MobileNetV2(
    weights="imagenet",
    include_top=False,
    pooling="avg",
    input_shape=(224, 224, 3)
)

# ML CLASSIFIER
ml_model = joblib.load("model/skin_ml_model.pkl")

# ===============================
# IMAGE PREPROCESS
# ===============================
def preprocess_image_pil(img):
    img = img.resize((224, 224))
    img = np.array(img) / 255.0
    img = np.expand_dims(img, axis=0)
    return img

def preprocess_image_cv(img):
    img = cv2.resize(img, (224, 224))
    img = img / 255.0
    img = np.expand_dims(img, axis=0)
    return img

# ===============================
# 🔥 GRAD-CAM + GRS
# ===============================
def generate_gradcam_with_grs(model, img_bgr, last_conv_layer="Conv_1"):
    img_rgb = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)
    img_array = preprocess_image_cv(img_rgb)

    grad_model = tf.keras.models.Model(
        [model.inputs],
        [model.get_layer(last_conv_layer).output, model.output]
    )

    with tf.GradientTape() as tape:
        conv_outputs, predictions = grad_model(img_array)
        loss = tf.reduce_max(predictions)

    grads = tape.gradient(loss, conv_outputs)
    pooled_grads = tf.reduce_mean(grads, axis=(0, 1, 2))

    conv_outputs = conv_outputs[0]
    heatmap = conv_outputs @ pooled_grads[..., tf.newaxis]
    heatmap = tf.squeeze(heatmap)

    heatmap = np.maximum(heatmap, 0)
    heatmap /= np.max(heatmap) + 1e-8

    # ===============================
    # 🔥 GRS CALCULATION (NOVELTY)
    # ===============================
    activation_threshold = 0.6
    high_activation_pixels = np.sum(heatmap > activation_threshold)
    total_pixels = heatmap.shape[0] * heatmap.shape[1]
    grs = high_activation_pixels / total_pixels

    # ===============================
    # OVERLAY HEATMAP
    # ===============================
    heatmap_resized = cv2.resize(heatmap, (img_bgr.shape[1], img_bgr.shape[0]))
    heatmap_colored = cv2.applyColorMap(
        np.uint8(255 * heatmap_resized), cv2.COLORMAP_JET
    )

    overlay = cv2.addWeighted(img_bgr, 0.6, heatmap_colored, 0.4, 0)

    # Encode base64
    _, buffer = cv2.imencode(".jpg", overlay)
    gradcam_base64 = base64.b64encode(buffer).decode("utf-8")

    return gradcam_base64, float(grs)

# ===============================
# ROUTES
# ===============================

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "status": "OK",
        "message": "Skin AI Analyzer with Explainable AI (Grad-CAM + GRS)"
    })

# ===============================
# 🔥 ANALYZE ROUTE
# ===============================
@app.route("/analyze", methods=["POST"])
def analyze():
    if "image" not in request.files:
        return jsonify({"error": "No image uploaded"}), 400

    file = request.files["image"]

    # Read image
    image_bytes = np.frombuffer(file.read(), np.uint8)
    img_bgr = cv2.imdecode(image_bytes, cv2.IMREAD_COLOR)

    if img_bgr is None:
        return jsonify({"error": "Invalid image"}), 400

    # PIL image for CNN → ML
    pil_img = Image.fromarray(cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB))
    processed = preprocess_image_pil(pil_img)

    # ===============================
    # CNN → FEATURE EXTRACTION
    # ===============================
    features = cnn_model.predict(processed)

    # ===============================
    # ML → FINAL PREDICTION
    # ===============================
    probs = ml_model.predict_proba(features)[0]
    idx = int(np.argmax(probs))

    disease = CLASSES[idx]
    confidence = float(probs[idx] * 100)

    # ===============================
    # 🔥 GRAD-CAM + GRS
    # ===============================
    gradcam_img, grs = generate_gradcam_with_grs(cnn_model, img_bgr)

    # ===============================
    # DECISION LOGIC (RESEARCH NOVELTY)
    # ===============================
    if grs < 0.15 or confidence < 40:
        reliability = "Low"
        referral = True
    else:
        reliability = "High"
        referral = False

    severity = (
        "High" if confidence > 80 else
        "Medium" if confidence > 60 else
        "Low"
    )

    data = MEDICINE_DB.get(
        disease,
        {
            "medicine": ["Consult dermatologist"],
            "doctor": "Dermatologist",
            "precautions": ["Follow medical advice"]
        }
    )

    return jsonify({
        "disease": disease,
        "confidence": round(confidence, 2),
        "severity": severity,
        "medicine": data["medicine"],
        "doctor": data["doctor"],
        "precautions": data["precautions"],
        "gradcam": f"data:image/jpeg;base64,{gradcam_img}",
        "grs": round(grs, 4),
        "reliability": reliability,
        "doctor_referral": referral,
        "disclaimer": "Educational use only. Consult a dermatologist."
    })

# ===============================
# HEALTH CHECK
# ===============================
@app.route("/healthz")
def healthz():
    return "OK", 200

# ===============================
# RUN SERVER
# ===============================
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
