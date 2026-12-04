# Opening and Closing Using OpenCV

## Aim

To implement opening and closing using opencv in Python and compare the resulting images.

## Software Used

- Python 3.x
- Jupyter Notebook / VS Code
- OpenCV, NumPy and Matplotlib

## Algorithm

### Step 1:

Generate a binary image with three circles, holes and reproducible random white noise.

### Step 2:

Create a 7×7 elliptical structuring element.

### Step 3:

Apply morphological opening to remove small foreground noise.

### Step 4:

Apply morphological closing to fill small gaps.

### Step 5:

Compare the original and processed images.

## Program

**Developed by:** Deepak Kumar V

**Register No:** 24013361

- [Python program](EX10.py)
- [Jupyter Notebook](EX10.ipynb)

### Complete Python Program

```python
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
```

## Input Image

![Input](images/generated_input.png)

## Output

### Original

![original](outputs/original.png)

### Opening

![opening](outputs/opening.png)

### Closing

![closing](outputs/closing.png)

### Comparison

![comparison](outputs/comparison.png)

## Installation and Execution

```bash
python -m pip install -r requirements.txt
python EX10.py
```

The script saves output figures automatically.

## Result

The program executed successfully and generated the output figures shown above.

