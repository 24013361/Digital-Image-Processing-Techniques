from pathlib import Path
BASE = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
OUTPUT = BASE / "outputs"
OUTPUT.mkdir(exist_ok=True)


import cv2
import numpy as np
import matplotlib.pyplot as plt

print("Libraries imported successfully")

image = cv2.imread(str(BASE / "images" / "cat.jpg"))

if image is None:
    raise FileNotFoundError("Image not found. Check the filename.")

image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

print("Image loaded successfully")

averaging = cv2.blur(image, (5, 5))

kernel = np.array([
    [1, 2, 1],
    [2, 4, 2],
    [1, 2, 1]
], dtype=np.float32)

kernel = kernel / np.sum(kernel)

weighted = cv2.filter2D(image, -1, kernel)

gaussian = cv2.GaussianBlur(image, (5, 5), 0)

median = cv2.medianBlur(image, 5)

laplacian_kernel = np.array([
    [0, -1, 0],
    [-1, 5, -1],
    [0, -1, 0]
])

laplacian_sharpen = cv2.filter2D(
    image, -1, laplacian_kernel
)

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

laplacian = cv2.Laplacian(
    gray, cv2.CV_64F
)

laplacian_output = cv2.convertScaleAbs(laplacian)

images = [
    ("Original Image", image_rgb),
    ("Averaging Filter", cv2.cvtColor(averaging, cv2.COLOR_BGR2RGB)),
    ("Weighted Averaging Filter", cv2.cvtColor(weighted, cv2.COLOR_BGR2RGB)),
    ("Gaussian Filter", cv2.cvtColor(gaussian, cv2.COLOR_BGR2RGB)),
    ("Median Filter", cv2.cvtColor(median, cv2.COLOR_BGR2RGB)),
    ("Laplacian Sharpening", cv2.cvtColor(laplacian_sharpen, cv2.COLOR_BGR2RGB)),
    ("Laplacian Operator", laplacian_output)
]

for filename, (title, result) in zip(['original', 'averaging', 'weighted_averaging', 'gaussian', 'median', 'laplacian_sharpening', 'laplacian_operator'], images):
    plt.figure(figsize=(10, 4))

    plt.subplot(1, 2, 1)
    plt.imshow(image_rgb)
    plt.title("Original Image")
    plt.axis("off")

    plt.subplot(1, 2, 2)
    if len(result.shape) == 2:
        plt.imshow(result, cmap="gray")
    else:
        plt.imshow(result)

    plt.title(title)
    plt.axis("off")

    plt.tight_layout()
    plt.savefig(OUTPUT / (filename + ".png"), dpi=160)
    plt.close()


