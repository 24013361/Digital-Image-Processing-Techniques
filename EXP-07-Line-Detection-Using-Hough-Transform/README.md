# Line Detection Using Hough Transform

## Aim

To implement line detection using hough transform in Python and compare the resulting images.

## Software Used

- Python 3.x
- Jupyter Notebook / VS Code
- OpenCV, NumPy and Matplotlib

## Algorithm

### Step 1:

Read the road image and convert it to grayscale.

### Step 2:

Threshold at 150 and apply a trapezoidal region-of-interest mask.

### Step 3:

Apply Canny edge detection and Gaussian blur.

### Step 4:

Detect line segments using probabilistic Hough transform.

### Step 5:

Filter segments by slope and position, fit left and right lane lines, and overlay them on the original.

## Program

**Developed by:** Deepak Kumar V

**Register No:** 24013361

- [Python program](EX7.py)
- [Jupyter Notebook](EX7.ipynb)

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

image = cv2.imread(str(BASE / "images" / "road.jpg"))

if image is None:
    raise FileNotFoundError("Image not found! Check the filename.")

print("Image loaded successfully!")
print("Image dimensions:", image.shape)

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

plt.figure(figsize=(10,5))

plt.subplot(1,2,1)
plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
plt.title("Original Image")
plt.axis("off")

plt.subplot(1,2,2)
plt.imshow(gray, cmap="gray")
plt.title("Grayscale Image")
plt.axis("off")

plt.tight_layout()
plt.savefig(OUTPUT / "grayscale.png", dpi=160)
plt.close()

_, threshold = cv2.threshold(
    gray, 150, 255, cv2.THRESH_BINARY
)

plt.figure(figsize=(8,5))
plt.imshow(threshold, cmap="gray")
plt.title("Thresholded Image")
plt.axis("off")
plt.savefig(OUTPUT / "threshold.png", dpi=160)
plt.close()

height, width = gray.shape

mask = np.zeros_like(gray)

polygon = np.array([[
    (0, height),
    (width, height),
    (int(width * 0.60), int(height * 0.55)),
    (int(width * 0.40), int(height * 0.55))
]], dtype=np.int32)

cv2.fillPoly(mask, polygon, 255)

roi = cv2.bitwise_and(threshold, mask)

plt.figure(figsize=(8,5))
plt.imshow(roi, cmap="gray")
plt.title("ROI Masked Image")
plt.axis("off")
plt.savefig(OUTPUT / "roi.png", dpi=160)
plt.close()

edges = cv2.Canny(roi, 50, 150)

plt.figure(figsize=(8,5))
plt.imshow(edges, cmap="gray")
plt.title("Canny Edge Detection")
plt.axis("off")
plt.savefig(OUTPUT / "canny.png", dpi=160)
plt.close()

blur = cv2.GaussianBlur(edges, (5,5), 0)

plt.figure(figsize=(8,5))
plt.imshow(blur, cmap="gray")
plt.title("Gaussian Blurred Image")
plt.axis("off")
plt.savefig(OUTPUT / "gaussian.png", dpi=160)
plt.close()

lines = cv2.HoughLinesP(
    blur,
    rho=1,
    theta=np.pi/180,
    threshold=50,
    minLineLength=40,
    maxLineGap=100
)

line_image = np.zeros_like(image)

if lines is not None:
    lines = np.asarray(lines).reshape(-1, 1, 4)

    for line in lines:
        x1, y1, x2, y2 = line[0]

        cv2.line(
            line_image,
            (int(x1), int(y1)),
            (int(x2), int(y2)),
            (0, 255, 0),
            3
        )

plt.figure(figsize=(10,5))
plt.imshow(cv2.cvtColor(line_image, cv2.COLOR_BGR2RGB))
plt.title("Detected Lines")
plt.axis("off")
plt.savefig(OUTPUT / "detected_lines.png", dpi=160)
plt.close()

left_points = []
right_points = []

if lines is not None:
    for line in lines:
        x1, y1, x2, y2 = line[0]

        if x2 == x1:
            continue

        slope = (y2-y1)/(x2-x1)
        midpoint = (x1+x2)/2

        if abs(slope) < 0.4:
            continue

        if midpoint < width/2 and slope < 0:
            left_points.extend([(x1,y1),(x2,y2)])

        elif midpoint >= width/2 and slope > 0:
            right_points.extend([(x1,y1),(x2,y2)])


def draw_lane(points, color=(0,255,0)):
    if len(points) < 2:
        return

    points = np.array(points)

    x = points[:,0]
    y = points[:,1]

    m, b = np.polyfit(y,x,1)

    y1 = height
    y2 = int(height*0.55)

    x1 = int(m*y1+b)
    x2 = int(m*y2+b)

    cv2.line(
        result,
        (x1,y1),
        (x2,y2),
        color,
        8
    )


result = image.copy()

draw_lane(left_points)
draw_lane(right_points)

plt.figure(figsize=(12,6))
plt.imshow(cv2.cvtColor(result, cv2.COLOR_BGR2RGB))
plt.title("Final Lane Detection Output")
plt.axis("off")
plt.savefig(OUTPUT / "lane_detection.png", dpi=160)
plt.close()

plt.figure(figsize=(15,6))

plt.subplot(1,2,1)
plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
plt.title("Original Image")
plt.axis("off")

plt.subplot(1,2,2)
plt.imshow(cv2.cvtColor(result, cv2.COLOR_BGR2RGB))
plt.title("Final Lane Detection")
plt.axis("off")

plt.tight_layout()
plt.savefig(OUTPUT / "comparison.png", dpi=160)
plt.close()
```

## Input Image

![Input](images/road.jpg)

## Output

### Grayscale

![grayscale](outputs/grayscale.png)

### Threshold

![threshold](outputs/threshold.png)

### Roi

![roi](outputs/roi.png)

### Canny

![canny](outputs/canny.png)

### Gaussian

![gaussian](outputs/gaussian.png)

### Detected Lines

![detected_lines](outputs/detected_lines.png)

### Lane Detection

![lane_detection](outputs/lane_detection.png)

### Comparison

![comparison](outputs/comparison.png)

## Installation and Execution

```bash
python -m pip install -r requirements.txt
python EX7.py
```

The script saves output figures automatically.

## Result

The program executed successfully and generated the output figures shown above.

