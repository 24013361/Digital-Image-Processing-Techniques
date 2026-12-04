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

## Reference

[Reference repository](https://github.com/michaelmahesh/erosion-and-dilation)
