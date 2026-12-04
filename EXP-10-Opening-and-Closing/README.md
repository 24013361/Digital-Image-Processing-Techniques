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

## Reference

[Reference repository](https://github.com/swedha333/OPENING--AND-CLOSING)
