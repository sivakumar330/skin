


import tensorflow as tf
from gradcam import save_gradcam

model = tf.keras.models.load_model("model/skin_model.h5")

save_gradcam(
   img_path="test_dataset/actinic keratosis/actinic keratosis (1).jpg",   # ensure this file exists
    model=model,
    last_conv_layer="Conv_1",
    output_path="output_gradcam.jpg"
)
