# Image Enhancement Filters Using OpenCV

## Aim

To implement image enhancement filters using opencv in Python and compare the resulting images.

## Software Used

- Python 3.x
- Jupyter Notebook / VS Code
- OpenCV, NumPy and Matplotlib

## Algorithm

### Step 1:

Read the color image and convert it to RGB for display.

### Step 2:

Apply 5×5 averaging, normalized 3×3 weighted averaging, Gaussian and median filters.

### Step 3:

Apply the sharpening kernel and compute the grayscale Laplacian.

### Step 4:

Compare each result with the original.

## Program

**Developed by:** Deepak Kumar V

**Register No:** 24013361

- [Python program](EX5.py)
- [Jupyter Notebook](EX5.ipynb)

## Input Image

![Input](images/cat.jpg)

## Output

### Original

![original](outputs/original.png)

### Averaging

![averaging](outputs/averaging.png)

### Weighted Averaging

![weighted_averaging](outputs/weighted_averaging.png)

### Gaussian

![gaussian](outputs/gaussian.png)

### Median

![median](outputs/median.png)

### Laplacian Sharpening

![laplacian_sharpening](outputs/laplacian_sharpening.png)

### Laplacian Operator

![laplacian_operator](outputs/laplacian_operator.png)

## Installation and Execution

```bash
python -m pip install -r requirements.txt
python EX5.py
```

The script saves output figures automatically.

## Result

The program executed successfully and generated the output figures shown above.

## Reference

[Reference repository](https://github.com/michaelmahesh/image-enhancement-filters-opencv)
