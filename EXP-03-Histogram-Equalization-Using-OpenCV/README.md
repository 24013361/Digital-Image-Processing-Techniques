# Histogram Equalization Using OpenCV (Grayscale & Color Images)

---

## Aim

To write a Python program using OpenCV to perform histogram equalization on both grayscale and color images to enhance image contrast and improve pixel intensity distribution.

The program performs the following operations:

- Read and display a grayscale image
- Plot histogram of the grayscale image
- Apply histogram equalization on grayscale image
- Read and display a color image
- Plot histogram of B, G, R channels
- Convert image to HSV color space
- Apply histogram equalization on the Value (V) channel
- Convert the enhanced image back to BGR format
- Display original and enhanced images with histograms
- Automatically save all output figures

---

## Software Used

- Python 3.x
- Visual Studio Code
- Jupyter Notebook
- OpenCV (`cv2`)
- NumPy
- Matplotlib

---

## Algorithm

### Step 1:

Import the required libraries: OpenCV, NumPy, Matplotlib and Pathlib.

### Step 2:

Read the image `butterfly.jpg` from the images folder in grayscale format.

### Step 3:

Display the grayscale image and plot its histogram.

### Step 4:

Apply histogram equalization using `cv2.equalizeHist()` to enhance contrast.

### Step 5:

Display the original grayscale image, its histogram, enhanced image, and its histogram using a 2 × 2 grid.

### Step 6:

Read the same image in color format.

### Step 7:

Split the image into B, G, R channels and plot their histograms.

### Step 8:

Convert the image from BGR to HSV color space.

### Step 9:

Apply histogram equalization on the V (Value) channel.

### Step 10:

Merge the channels and convert the image back to BGR format.

### Step 11:

Display the original color image, histogram, enhanced image, and enhanced histogram using a 2 × 2 grid.

### Step 12:

Save all four output figures in the outputs folder using `plt.savefig()`.

---

## Program

### Developed By:

**Name:** Deepak Kumar V

**Register No:** 212224240029

### Source Code

- [Python Program](EX3.py)
- [Jupyter Notebook](EX3.ipynb)

---

## Input Image

![alt text](images/butterfly.jpg)

---

## Output

### 1. Original Grayscale Image and Histogram

![alt text](outputs/6.png)

- Original grayscale image is displayed.
- Histogram of the original grayscale image is plotted.

### 2. Grayscale Histogram Equalization

![alt text](outputs/4.png)

- Original grayscale image is displayed.
- Histogram of the original grayscale image is plotted.
- Enhanced image after histogram equalization is displayed.
- Histogram of the enhanced grayscale image is plotted for comparison.

### 3. BGR Color Histogram

![alt text](outputs/3.png)

- The color image is separated into Blue, Green and Red channels.
- Histograms of all three color channels are plotted.

### 4. Color Image Histogram Equalization

![alt text](outputs/2.png)
![alt text](outputs/1.png)

- Original color image is displayed.
- Histogram of B, G, R channels is plotted.
- Enhanced image after HSV-based equalization is displayed.
- Histogram of the enhanced image is plotted for comparison.

---

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## How to Run

Execute the Python program:

```bash
python EX3.py
```

All four output images will be automatically saved in the `outputs` folder.

---

## Result

Thus, histogram equalization is performed on both grayscale and color images using Python and OpenCV. The original and enhanced images are compared using histograms to demonstrate contrast enhancement and improved pixel intensity distribution.

---