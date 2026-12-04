# Geometric Transformations Using OpenCV

---

## Aim

To write a Python program using OpenCV to perform various geometric transformations on an image.

The program performs the following operations:

- Image Translation
- Image Scaling (Resizing)
- Image Shearing
- Image Reflection (Flipping)
- Image Rotation
- Automatic saving of output figures

---

## Software Used

- Python 3.x
- Jupyter Notebook / VS Code
- OpenCV (`cv2`)
- NumPy
- Matplotlib

---

## Algorithm

### Step 1:

Import the required libraries: OpenCV, NumPy, Matplotlib and Pathlib.

### Step 2:

Read the input image `flower.jpg` in color mode from the images folder.

Convert the image from BGR to RGB format and obtain its height and width.

### Step 3: Image Translation

- Create a translation matrix to shift the image.
- Move the image 50 pixels to the right and 80 pixels down.
- Apply transformation using `cv2.warpAffine()`.
- Display the original and translated images.

### Step 4: Image Scaling

- Resize the image to 0.5× (downscale).
- Resize the image to 2× (upscale).
- Use `cv2.resize()`.
- Display the original, downscaled and upscaled images.

### Step 5: Image Shearing

- Create a horizontal shearing matrix with a shear factor of 0.3.
- Create a vertical shearing matrix with a shear factor of 0.3.
- Apply transformations using `cv2.warpAffine()`.
- Display the original and sheared images.

### Step 6: Image Reflection

Perform flipping using `cv2.flip()`:

- Horizontal reflection using flip code 1.
- Vertical reflection using flip code 0.
- Both-axis reflection using flip code -1.
- Display all reflected images.

### Step 7: Image Rotation

- Calculate the center of the image.
- Create rotation matrices for 45° and 90° rotations.
- Use `cv2.getRotationMatrix2D()` and `cv2.warpAffine()`.
- Display the original and rotated images.

### Step 8:

Save all five output figures in the outputs folder using `plt.savefig()`.

---

## Program

### Developed By:

**Name:** Deepak Kumar V

**Register No:** 212224240029

### Source Code

- [Python Program](EX4.py)
- [Jupyter Notebook](EX4.ipynb)

---

## Input Image

![Original Flower Image](images/flower.jpg)

---

## Output

### 1. Image Translation

![Image Translation](outputs/translation.png)

- Original image is displayed.
- Image translated 50 pixels right and 80 pixels down is displayed.

### 2. Image Scaling

![Image Scaling](outputs/scaling.png)

- Original image is displayed.
- Downscaled image (0.5×) is displayed.
- Upscaled image (2×) is displayed.

### 3. Image Shearing

![Image Shearing](outputs/shearing.png)

- Original image is displayed.
- Horizontally sheared image is displayed.
- Vertically sheared image is displayed.

### 4. Image Reflection

![Image Reflection](outputs/reflection.png)

- Original image is displayed.
- Horizontally flipped image is displayed.
- Vertically flipped image is displayed.
- Both-axis flipped image is displayed.

### 5. Image Rotation

![Image Rotation](outputs/rotation.png)

- Original image is displayed.
- 45° rotated image is displayed.
- 90° rotated image is displayed.

---

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## How to Run

Execute the Python program:

```bash
python EX4.py
```

All five output images will be automatically saved in the `outputs` folder.

---

## Result

Thus, various geometric transformations such as translation, scaling, shearing, reflection and rotation are performed using Python and OpenCV. These transformations demonstrate how images can be spatially manipulated for different image processing and computer vision applications.

---