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

## Reference

[Reference repository](https://github.com/michaelmahesh/image-thresholding-opencv)
