import matplotlib.pyplot as plt
from PIL import Image

img = Image.open("output_gradcam.jpg")

plt.imshow(img)
plt.axis("off")
plt.show()
