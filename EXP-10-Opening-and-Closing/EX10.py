from pathlib import Path
BASE = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
OUTPUT = BASE / "outputs"
OUTPUT.mkdir(exist_ok=True)


import cv2
import numpy as np
import matplotlib.pyplot as plt

image = np.zeros((400, 600), dtype=np.uint8)

cv2.circle(image, (150, 150), 65, 255, -1)
cv2.circle(image, (300, 150), 65, 255, -1)
cv2.circle(image, (450, 150), 65, 255, -1)

cv2.circle(image, (150, 150), 15, 0, -1)
cv2.circle(image, (300, 150), 15, 0, -1)
cv2.circle(image, (450, 150), 15, 0, -1)

cv2.circle(image, (150, 150), 5, 255, -1)

np.random.seed(10)

for i in range(300):
    x = np.random.randint(0, 600)
    y = np.random.randint(0, 400)
    image[y, x] = 255

cv2.imwrite(str(BASE / "images" / "generated_input.png"), image)

plt.figure(figsize=(10, 5))
plt.imshow(image, cmap='gray')
plt.title("Original Coins Image")
plt.axis("off")
plt.savefig(OUTPUT / "original.png", dpi=160)
plt.close()

kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))

opening = cv2.morphologyEx(image, cv2.MORPH_OPEN, kernel)

plt.figure(figsize=(10, 5))
plt.imshow(opening, cmap='gray')
plt.title("Opening Operation")
plt.axis("off")
plt.savefig(OUTPUT / "opening.png", dpi=160)
plt.close()

closing = cv2.morphologyEx(image, cv2.MORPH_CLOSE, kernel)

plt.figure(figsize=(10, 5))
plt.imshow(closing, cmap='gray')
plt.title("Closing Operation")
plt.axis("off")
plt.savefig(OUTPUT / "closing.png", dpi=160)
plt.close()

plt.figure(figsize=(15, 5))

plt.subplot(1, 3, 1)
plt.imshow(image, cmap='gray')
plt.title("Original Image")
plt.axis("off")

plt.subplot(1, 3, 2)
plt.imshow(opening, cmap='gray')
plt.title("Opening")
plt.axis("off")

plt.subplot(1, 3, 3)
plt.imshow(closing, cmap='gray')
plt.title("Closing")
plt.axis("off")

plt.savefig(OUTPUT / "comparison.png", dpi=160)
plt.close()


