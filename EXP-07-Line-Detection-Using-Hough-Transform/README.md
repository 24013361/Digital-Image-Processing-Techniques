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

## Reference

[Reference repository](https://github.com/michaelmahesh/Detect-the-lines-using-Hough-Transform)
