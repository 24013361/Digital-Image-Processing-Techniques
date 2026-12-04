import cv2
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Set input and output paths
BASE = Path(__file__).resolve().parent
IMAGE = BASE / "images" / "flower.jpg"
OUTPUT = BASE / "outputs"

OUTPUT.mkdir(exist_ok=True)

print("Libraries imported successfully")

# Read input image
image = cv2.imread(str(IMAGE))

if image is None:
    raise FileNotFoundError("Image not found. Check the filename.")

image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

height, width = image.shape[:2]

print("Image loaded successfully")
print("Image dimensions:", width, "x", height)

# 1. Image Translation

translation_matrix = np.float32([
    [1, 0, 50],
    [0, 1, 80]
])

translated = cv2.warpAffine(
    image,
    translation_matrix,
    (width, height)
)

plt.figure(figsize=(10, 5))

plt.subplot(1, 2, 1)
plt.imshow(image)
plt.title("Original Image")
plt.axis("off")

plt.subplot(1, 2, 2)
plt.imshow(translated)
plt.title("Translated Image")
plt.axis("off")

plt.tight_layout()
plt.savefig(OUTPUT / "translation.png", dpi=300)
plt.show()

# 2. Image Scaling

downscaled = cv2.resize(
    image, None, fx=0.5, fy=0.5
)

upscaled = cv2.resize(
    image, None, fx=2, fy=2
)

plt.figure(figsize=(12, 5))

plt.subplot(1, 3, 1)
plt.imshow(image)
plt.title("Original Image")
plt.axis("off")

plt.subplot(1, 3, 2)
plt.imshow(downscaled)
plt.title("Downscaled Image (0.5x)")
plt.axis("off")

plt.subplot(1, 3, 3)
plt.imshow(upscaled)
plt.title("Upscaled Image (2x)")
plt.axis("off")

plt.tight_layout()
plt.savefig(OUTPUT / "scaling.png", dpi=300)
plt.show()

# 3. Image Shearing

horizontal_matrix = np.float32([
    [1, 0.3, 0],
    [0, 1, 0]
])

vertical_matrix = np.float32([
    [1, 0, 0],
    [0.3, 1, 0]
])

horizontal_shear = cv2.warpAffine(
    image, horizontal_matrix, (width, height)
)

vertical_shear = cv2.warpAffine(
    image, vertical_matrix, (width, height)
)

plt.figure(figsize=(12, 5))

plt.subplot(1, 3, 1)
plt.imshow(image)
plt.title("Original Image")
plt.axis("off")

plt.subplot(1, 3, 2)
plt.imshow(horizontal_shear)
plt.title("Horizontal Shearing")
plt.axis("off")

plt.subplot(1, 3, 3)
plt.imshow(vertical_shear)
plt.title("Vertical Shearing")
plt.axis("off")

plt.tight_layout()
plt.savefig(OUTPUT / "shearing.png", dpi=300)
plt.show()

# 4. Image Reflection

horizontal_flip = cv2.flip(image, 1)
vertical_flip = cv2.flip(image, 0)
both_flip = cv2.flip(image, -1)

plt.figure(figsize=(12, 7))

plt.subplot(2, 2, 1)
plt.imshow(image)
plt.title("Original Image")
plt.axis("off")

plt.subplot(2, 2, 2)
plt.imshow(horizontal_flip)
plt.title("Horizontal Reflection")
plt.axis("off")

plt.subplot(2, 2, 3)
plt.imshow(vertical_flip)
plt.title("Vertical Reflection")
plt.axis("off")

plt.subplot(2, 2, 4)
plt.imshow(both_flip)
plt.title("Both Axes Reflection")
plt.axis("off")

plt.tight_layout()
plt.savefig(OUTPUT / "reflection.png", dpi=300)
plt.show()

# 5. Image Rotation

center = (width // 2, height // 2)

rotation_matrix_45 = cv2.getRotationMatrix2D(
    center, 45, 1
)

rotation_matrix_90 = cv2.getRotationMatrix2D(
    center, 90, 1
)

rotated_45 = cv2.warpAffine(
    image, rotation_matrix_45, (width, height)
)

rotated_90 = cv2.warpAffine(
    image, rotation_matrix_90, (width, height)
)

plt.figure(figsize=(12, 5))

plt.subplot(1, 3, 1)
plt.imshow(image)
plt.title("Original Image")
plt.axis("off")

plt.subplot(1, 3, 2)
plt.imshow(rotated_45)
plt.title("Rotated Image (45 Degrees)")
plt.axis("off")

plt.subplot(1, 3, 3)
plt.imshow(rotated_90)
plt.title("Rotated Image (90 Degrees)")
plt.axis("off")

plt.tight_layout()
plt.savefig(OUTPUT / "rotation.png", dpi=300)
plt.show()

print("Experiment completed successfully!")
print("All five output figures saved in the outputs folder.")