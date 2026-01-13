import tensorflow as tf
import numpy as np
import cv2
import base64

# -------------------------------
# PREPROCESS IMAGE
# -------------------------------
def preprocess_image(img):
    img = cv2.resize(img, (224, 224))
    img = img / 255.0
    img = np.expand_dims(img, axis=0)
    return img

# -------------------------------
# GENERATE GRAD-CAM + GRS
# -------------------------------
def generate_gradcam_with_grs(model, img, last_conv_layer_name="Conv_1"):
    img_array = preprocess_image(img)

    grad_model = tf.keras.models.Model(
        [model.inputs],
        [model.get_layer(last_conv_layer_name).output, model.output]
    )

    with tf.GradientTape() as tape:
        conv_outputs, predictions = grad_model(img_array)
        loss = predictions[:, tf.argmax(predictions[0])]

    grads = tape.gradient(loss, conv_outputs)
    pooled_grads = tf.reduce_mean(grads, axis=(0, 1, 2))

    conv_outputs = conv_outputs[0]
    heatmap = conv_outputs @ pooled_grads[..., tf.newaxis]
    heatmap = tf.squeeze(heatmap)

    heatmap = np.maximum(heatmap, 0)
    heatmap /= np.max(heatmap) + 1e-8

    # -------------------------------
    # 🔥 GRS CALCULATION (NOVEL PART)
    # -------------------------------
    threshold = 0.6
    high_activation_pixels = np.sum(heatmap > threshold)
    total_pixels = heatmap.shape[0] * heatmap.shape[1]

    grs = high_activation_pixels / total_pixels

    # -------------------------------
    # OVERLAY HEATMAP
    # -------------------------------
    heatmap_resized = cv2.resize(heatmap, (img.shape[1], img.shape[0]))
    heatmap_colored = cv2.applyColorMap(
        np.uint8(255 * heatmap_resized), cv2.COLORMAP_JET
    )

    overlay = cv2.addWeighted(img, 0.6, heatmap_colored, 0.4, 0)

    # Convert to base64
    _, buffer = cv2.imencode(".jpg", overlay)
    gradcam_base64 = base64.b64encode(buffer).decode("utf-8")

    return gradcam_base64, float(grs)
