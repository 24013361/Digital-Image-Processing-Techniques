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

## Reference

[Reference repository](https://github.com/michaelmahesh/edge-detection-opencv)
