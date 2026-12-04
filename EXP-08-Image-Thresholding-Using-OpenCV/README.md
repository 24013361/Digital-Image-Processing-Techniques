# Image Thresholding Using OpenCV

## Aim

To implement image thresholding using opencv in Python and compare the resulting images.

## Software Used

- Python 3.x
- Jupyter Notebook / VS Code
- OpenCV, NumPy and Matplotlib

## Algorithm

### Step 1:

Read the coin image and convert it to grayscale.

### Step 2:

Apply global binary thresholding at 127.

### Step 3:

Apply Gaussian adaptive thresholding with block size 11 and C=2.

### Step 4:

Apply Otsu thresholding and compare the three methods.

## Program

**Developed by:** Deepak Kumar V

**Register No:** 24013361

- [Python program](EX8.py)
- [Jupyter Notebook](EX8.ipynb)

### Complete Python Program

```python
from pathlib import Path
BASE = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
OUTPUT = BASE / "outputs"
OUTPUT.mkdir(exist_ok=True)


import cv2
import numpy as np
import matplotlib.pyplot as plt

print("Libraries imported successfully")

image = cv2.imread(str(BASE / "images" / "coin.jpg"))

if image is None:
    raise FileNotFoundError("Image not found. Check the filename.")

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

print("Image loaded successfully")

ret, global_threshold = cv2.threshold(
    gray, 127, 255, cv2.THRESH_BINARY
)

adaptive_threshold = cv2.adaptiveThreshold(
    gray,
    255,
    cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
    cv2.THRESH_BINARY,
    11,
    2
)

ret, otsu_threshold = cv2.threshold(
    gray,
    0,
    255,
    cv2.THRESH_BINARY + cv2.THRESH_OTSU
)

print("Otsu threshold value:", ret)

plt.figure(figsize=(12, 8))

plt.subplot(2, 2, 1)
plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
plt.title("Original Image")
plt.axis("off")

plt.subplot(2, 2, 2)
plt.imshow(global_threshold, cmap="gray")
plt.title("Global Thresholding")
plt.axis("off")

plt.subplot(2, 2, 3)
plt.imshow(adaptive_threshold, cmap="gray")
plt.title("Adaptive Thresholding")
plt.axis("off")

plt.subplot(2, 2, 4)
plt.imshow(otsu_threshold, cmap="gray")
plt.title("Otsu's Thresholding")
plt.axis("off")

plt.tight_layout()
plt.savefig(OUTPUT / "thresholding_comparison.png", dpi=160)
plt.close()
```

## Input Image

![Input](images/coin.jpg)

## Output

### Thresholding Comparison

![thresholding_comparison](outputs/thresholding_comparison.png)

## Installation and Execution

```bash
python -m pip install -r requirements.txt
python EX8.py
```

The script saves output figures automatically.

## Result

The program executed successfully and generated the output figures shown above.

