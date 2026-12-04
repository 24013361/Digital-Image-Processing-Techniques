import cv2
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Set input and output paths
BASE = Path(__file__).resolve().parent
IMAGE = BASE / "images" / "butterfly.jpg"
OUTPUT = BASE / "outputs"

OUTPUT.mkdir(exist_ok=True)

print("Libraries imported successfully")

# 1. Read grayscale image
gray = cv2.imread(str(IMAGE), 0)

if gray is None:
    raise FileNotFoundError("Image not found. Check the filename.")

print("Grayscale image loaded successfully")

# 2. Original grayscale image and histogram
plt.figure(figsize=(10, 4))

plt.subplot(1, 2, 1)
plt.imshow(gray, cmap="gray")
plt.title("Original Grayscale Image")
plt.axis("off")

plt.subplot(1, 2, 2)
plt.hist(gray.ravel(), 256, [0, 256])
plt.title("Original Grayscale Histogram")

plt.tight_layout()
plt.savefig(OUTPUT / "original_grayscale.png", dpi=300)
plt.show()

# 3. Grayscale histogram equalization
equalized = cv2.equalizeHist(gray)

plt.figure(figsize=(12, 8))

plt.subplot(2, 2, 1)
plt.imshow(gray, cmap="gray")
plt.title("Original Grayscale Image")
plt.axis("off")

plt.subplot(2, 2, 2)
plt.hist(gray.ravel(), 256, [0, 256])
plt.title("Original Histogram")

plt.subplot(2, 2, 3)
plt.imshow(equalized, cmap="gray")
plt.title("Equalized Grayscale Image")
plt.axis("off")

plt.subplot(2, 2, 4)
plt.hist(equalized.ravel(), 256, [0, 256])
plt.title("Equalized Histogram")

plt.tight_layout()
plt.savefig(OUTPUT / "grayscale_equalization.png", dpi=300)
plt.show()

# 4. Read color image
color = cv2.imread(str(IMAGE))

if color is None:
    raise FileNotFoundError("Image not found.")

print("Color image loaded successfully")

# 5. BGR histogram
b, g, r = cv2.split(color)

plt.figure(figsize=(10, 5))

plt.hist(b.ravel(), 256, [0, 256], color="blue", label="Blue")
plt.hist(g.ravel(), 256, [0, 256], color="green", label="Green")
plt.hist(r.ravel(), 256, [0, 256], color="red", label="Red")

plt.title("BGR Color Histogram")
plt.xlabel("Pixel Intensity")
plt.ylabel("Number of Pixels")
plt.legend()

plt.tight_layout()
plt.savefig(OUTPUT / "bgr_histogram.png", dpi=300)
plt.show()

# 6. Convert BGR to HSV
hsv = cv2.cvtColor(color, cv2.COLOR_BGR2HSV)

h, s, v = cv2.split(hsv)

print("Image converted to HSV color space")

# 7. Equalize Value channel
v_equalized = cv2.equalizeHist(v)

hsv_equalized = cv2.merge((h, s, v_equalized))

enhanced_color = cv2.cvtColor(
    hsv_equalized,
    cv2.COLOR_HSV2BGR
)

print("Color histogram equalization completed")

# 8. Display color equalization results
plt.figure(figsize=(12, 8))

plt.subplot(2, 2, 1)
plt.imshow(cv2.cvtColor(color, cv2.COLOR_BGR2RGB))
plt.title("Original Color Image")
plt.axis("off")

plt.subplot(2, 2, 2)

plt.hist(b.ravel(), 256, [0, 256], color="blue", label="Blue")
plt.hist(g.ravel(), 256, [0, 256], color="green", label="Green")
plt.hist(r.ravel(), 256, [0, 256], color="red", label="Red")
plt.title("Original Color Histogram")
plt.legend()

plt.subplot(2, 2, 3)
plt.imshow(cv2.cvtColor(enhanced_color, cv2.COLOR_BGR2RGB))
plt.title("Enhanced Color Image")
plt.axis("off")

plt.subplot(2, 2, 4)

b2, g2, r2 = cv2.split(enhanced_color)

plt.hist(b2.ravel(), 256, [0, 256], color="blue", label="Blue")
plt.hist(g2.ravel(), 256, [0, 256], color="green", label="Green")
plt.hist(r2.ravel(), 256, [0, 256], color="red", label="Red")
plt.title("Enhanced Color Histogram")
plt.legend()

plt.tight_layout()
plt.savefig(OUTPUT / "color_equalization.png", dpi=300)
plt.show()

print("Experiment completed successfully!")
print("All four output figures saved in the outputs folder.")