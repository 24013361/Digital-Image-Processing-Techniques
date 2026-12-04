# Erosion and Dilation Using OpenCV

## Aim

To implement erosion and dilation using opencv in Python and compare the resulting images.

## Software Used

- Python 3.x
- Jupyter Notebook / VS Code
- OpenCV, NumPy and Matplotlib

## Algorithm

### Step 1:

Create a black image and draw the text DEEPAK_KUMAR.

### Step 2:

Create a 5×5 rectangular structuring element.

### Step 3:

Apply erosion once to the entire image.

### Step 4:

Apply dilation twice to the selected region [90:190, 180:420] and copy it back.

### Step 5:

Compare original, erosion and partial dilation.

## Program

**Developed by:** Deepak Kumar V

**Register No:** 24013361

- [Python program](EX9.py)
- [Jupyter Notebook](EX9.ipynb)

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

image = np.zeros((300, 600), dtype=np.uint8)

print("Blank image created successfully")

cv2.putText(
    image,
    "DEEPAK_KUMAR",
    (50, 160),
    cv2.FONT_HERSHEY_SIMPLEX,
    1.5,
    255,
    4
)

cv2.imwrite(str(BASE / "images" / "generated_input.png"), image)

plt.figure(figsize=(8, 4))
plt.imshow(image, cmap="gray")
plt.title("Original Image")
plt.axis("off")
plt.savefig(OUTPUT / "original.png", dpi=160)
plt.close()

kernel = cv2.getStructuringElement(
    cv2.MORPH_RECT,
    (5, 5)
)

print("Structuring element:")
print(kernel)

erosion = cv2.erode(
    image,
    kernel,
    iterations=1
)

plt.figure(figsize=(10, 4))

plt.subplot(1, 2, 1)
plt.imshow(image, cmap="gray")
plt.title("Original Image")
plt.axis("off")

plt.subplot(1, 2, 2)
plt.imshow(erosion, cmap="gray")
plt.title("Eroded Image")
plt.axis("off")

plt.tight_layout()
plt.savefig(OUTPUT / "erosion.png", dpi=160)
plt.close()

# Create a copy of the original image
partial_dilation = image.copy()

# Select the region to be dilated
roi = image[90:190, 180:420]

# Create kernel
kernel = cv2.getStructuringElement(
    cv2.MORPH_RECT, (5, 5)
)

# Apply dilation only to selected region
dilated_roi = cv2.dilate(roi, kernel, iterations=2)

# Place dilated region back into the original image
partial_dilation[90:190, 180:420] = dilated_roi

# Display results
plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.imshow(image, cmap="gray")
plt.title("Original Image")
plt.axis("off")

plt.subplot(1, 2, 2)
plt.imshow(partial_dilation, cmap="gray")
plt.title("Partial Dilation")
plt.axis("off")

plt.tight_layout()
plt.savefig(OUTPUT / "partial_dilation.png", dpi=160)
plt.close()

plt.figure(figsize=(12, 4))

plt.subplot(1, 3, 1)
plt.imshow(image, cmap="gray")
plt.title("Original Image")
plt.axis("off")

plt.subplot(1, 3, 2)
plt.imshow(erosion, cmap="gray")
plt.title("Erosion")
plt.axis("off")

plt.subplot(1, 3, 3)
plt.imshow(partial_dilation, cmap="gray")
plt.title("Partial Dilation")
plt.axis("off")

plt.tight_layout()
plt.savefig(OUTPUT / "comparison.png", dpi=160)
plt.close()
```

## Input Image

![Input](images/generated_input.png)

## Output

### Original

![original](outputs/original.png)

### Erosion

![erosion](outputs/erosion.png)

### Partial Dilation

![partial_dilation](outputs/partial_dilation.png)

### Comparison

![comparison](outputs/comparison.png)

## Installation and Execution

```bash
python -m pip install -r requirements.txt
python EX9.py
```

The script saves output figures automatically.

## Result

The program executed successfully and generated the output figures shown above.

