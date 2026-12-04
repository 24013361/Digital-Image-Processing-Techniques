# Edge Detection Using OpenCV

## Aim

To implement edge detection using opencv in Python and compare the resulting images.

## Software Used

- Python 3.x
- Jupyter Notebook / VS Code
- OpenCV, NumPy and Matplotlib

## Algorithm

### Step 1:

Read the image and convert it to grayscale.

### Step 2:

Compute Sobel gradients and their magnitude.

### Step 3:

Apply Prewitt and Roberts kernels and compute gradient magnitudes.

### Step 4:

Apply the Laplacian and Canny (100, 200) detectors.

### Step 5:

Compare all five edge detectors.

## Program

**Developed by:** Deepak Kumar V

**Register No:** 24013361

- [Python program](EX6.py)
- [Jupyter Notebook](EX6.ipynb)

### Complete Python Program

```python
from pathlib import Path
BASE = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
OUTPUT = BASE / "outputs"
OUTPUT.mkdir(exist_ok=True)


import cv2
import numpy as np
import matplotlib.pyplot as plt

print("Libraries imported successfully!")

image = cv2.imread(str(BASE / "images" / "luffy.jpeg"))

if image is None:
    raise FileNotFoundError(
        "Image not found! Check the filename and folder."
    )

print("Image loaded successfully!")
print("Image dimensions:", image.shape)

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

plt.figure(figsize=(10, 4))

plt.subplot(1, 2, 1)
plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
plt.title("Original Luffy Image")
plt.axis("off")

plt.subplot(1, 2, 2)
plt.imshow(gray, cmap="gray")
plt.title("Grayscale Image")
plt.axis("off")

plt.tight_layout()
plt.savefig(OUTPUT / "grayscale.png", dpi=160)
plt.close()

sobel_x = cv2.Sobel(
    gray, cv2.CV_64F, 1, 0, ksize=3
)

sobel_y = cv2.Sobel(
    gray, cv2.CV_64F, 0, 1, ksize=3
)

sobel = cv2.magnitude(sobel_x, sobel_y)
sobel = cv2.convertScaleAbs(sobel)

plt.imshow(sobel, cmap="gray")
plt.title("Sobel Edge Detector")
plt.axis("off")
plt.savefig(OUTPUT / "sobel.png", dpi=160)
plt.close()

prewitt_x = np.array([
    [-1, 0, 1],
    [-1, 0, 1],
    [-1, 0, 1]
], dtype=np.float32)

prewitt_y = np.array([
    [-1, -1, -1],
    [ 0,  0,  0],
    [ 1,  1,  1]
], dtype=np.float32)

px = cv2.filter2D(
    gray, cv2.CV_32F, prewitt_x
)

py = cv2.filter2D(
    gray, cv2.CV_32F, prewitt_y
)

prewitt = cv2.magnitude(px, py)
prewitt = cv2.convertScaleAbs(prewitt)

plt.imshow(prewitt, cmap="gray")
plt.title("Prewitt Edge Detector")
plt.axis("off")
plt.savefig(OUTPUT / "prewitt.png", dpi=160)
plt.close()

roberts_x = np.array([
    [1, 0],
    [0, -1]
], dtype=np.float32)

roberts_y = np.array([
    [0, 1],
    [-1, 0]
], dtype=np.float32)

rx = cv2.filter2D(
    gray, cv2.CV_32F, roberts_x
)

ry = cv2.filter2D(
    gray, cv2.CV_32F, roberts_y
)

roberts = cv2.magnitude(rx, ry)
roberts = cv2.convertScaleAbs(roberts)

plt.imshow(roberts, cmap="gray")
plt.title("Roberts Edge Detector")
plt.axis("off")
plt.savefig(OUTPUT / "roberts.png", dpi=160)
plt.close()

laplacian = cv2.Laplacian(
    gray, cv2.CV_64F
)

laplacian = cv2.convertScaleAbs(laplacian)

plt.imshow(laplacian, cmap="gray")
plt.title("Laplacian Edge Detector")
plt.axis("off")
plt.savefig(OUTPUT / "laplacian.png", dpi=160)
plt.close()

canny = cv2.Canny(
    gray, 100, 200
)

plt.imshow(canny, cmap="gray")
plt.title("Canny Edge Detector")
plt.axis("off")
plt.savefig(OUTPUT / "canny.png", dpi=160)
plt.close()

plt.figure(figsize=(12, 9))

results = [
    ("Original Grayscale Image", gray),
    ("Sobel Operator", sobel),
    ("Prewitt Operator", prewitt),
    ("Roberts Operator", roberts),
    ("Laplacian Operator", laplacian),
    ("Canny Edge Detector", canny)
]

for i, (title, result) in enumerate(results, 1):
    plt.subplot(2, 3, i)
    plt.imshow(result, cmap="gray")
    plt.title(title)
    plt.axis("off")

plt.tight_layout()
plt.savefig(OUTPUT / "comparison.png", dpi=160)
plt.close()
```

## Input Image

![Input](images/luffy.jpeg)

## Output

### Grayscale

![grayscale](outputs/grayscale.png)

### Sobel

![sobel](outputs/sobel.png)

### Prewitt

![prewitt](outputs/prewitt.png)

### Roberts

![roberts](outputs/roberts.png)

### Laplacian

![laplacian](outputs/laplacian.png)

### Canny

![canny](outputs/canny.png)

### Comparison

![comparison](outputs/comparison.png)

## Installation and Execution

```bash
python -m pip install -r requirements.txt
python EX6.py
```

The script saves output figures automatically.

## Result

The program executed successfully and generated the output figures shown above.

