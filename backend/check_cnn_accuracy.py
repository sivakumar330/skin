import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from config import CLASSES

IMG_SIZE = 224
BATCH_SIZE = 32

# Load trained CNN model
model = tf.keras.models.load_model("model/skin_model.h5")

datagen = ImageDataGenerator(rescale=1./255)

test_data = datagen.flow_from_directory(
    "dataset",
    target_size=(IMG_SIZE, IMG_SIZE),
    batch_size=BATCH_SIZE,
    class_mode="categorical",
    shuffle=False,
    classes=CLASSES
)

print("🔢 Total test images:", test_data.samples)

loss, accuracy = model.evaluate(test_data, verbose=1)

print("✅ CNN Accuracy:", round(accuracy * 100, 2), "%")
