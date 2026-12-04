# EXP-11 — Huffman Coding for Image Compression

**Name:** Deepak Kumar V  
**Register Number:** 24013361

## Aim
To implement Huffman coding for lossless compression and reconstruction of a grayscale image using Python and OpenCV.

## Software Required
- Python 3
- OpenCV, NumPy and Matplotlib
- Jupyter Notebook or VS Code

## Algorithm
1. Load the input image in grayscale and flatten its pixels.
2. Calculate pixel intensity frequencies and display the histogram.
3. Create leaf nodes and insert them into a minimum heap.
4. Repeatedly merge the two least frequent nodes to construct the Huffman tree.
5. Traverse the tree to assign binary codes to pixel intensities.
6. Encode the pixels and pack the resulting bits into bytes.
7. Unpack the bits, decode the symbols and reconstruct the image.
8. Compare the images and calculate compression statistics.

## Input Image
![Luffy](images/luffy.jpeg)

## Program
```python
import cv2
import numpy as np
import matplotlib.pyplot as plt
import heapq
from collections import Counter

img = cv2.imread("images/luffy.jpeg", 0)

if img is None:
    raise FileNotFoundError("Image not found")

plt.figure(figsize=(6, 6))
plt.imshow(img, cmap="gray", vmin=0, vmax=255)
plt.title("Original Grayscale Image")
plt.axis("off")
plt.savefig("outputs/01-original.png", dpi=150, bbox_inches="tight")

plt.close()

print("Image Dimensions:", img.shape)
print("Total Pixels:", img.size)

pixels = img.flatten()

frequency = Counter(pixels)

plt.figure(figsize=(10, 4))
plt.bar(frequency.keys(), frequency.values(), color="gray")
plt.title("Pixel Intensity Histogram")
plt.xlabel("Pixel Intensity")
plt.ylabel("Frequency")
plt.xlim(0, 255)
plt.savefig("outputs/02-histogram.png", dpi=150, bbox_inches="tight")

plt.close()

print("Unique Pixel Intensities:", len(frequency))

class Node:
    def __init__(self, pixel, freq):
        self.pixel = pixel
        self.freq = freq
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.freq < other.freq

heap = []

for pixel, freq in frequency.items():
    heapq.heappush(heap, Node(pixel, freq))

while len(heap) > 1:
    left = heapq.heappop(heap)
    right = heapq.heappop(heap)

    merged = Node(None, left.freq + right.freq)

    merged.left = left
    merged.right = right

    heapq.heappush(heap, merged)

root = heap[0]

print("Huffman Tree Constructed Successfully")

codes = {}

def generate_codes(node, code=""):
    if node is None:
        return

    if node.pixel is not None:
        codes[node.pixel] = code or "0"
        return

    generate_codes(node.left, code + "0")
    generate_codes(node.right, code + "1")

generate_codes(root)

print("Pixel\tFrequency\tHuffman Code")
print("-" * 45)

for pixel in sorted(codes):
    print(f"{pixel}\t{frequency[pixel]}\t\t{codes[pixel]}")

encoded_image = "".join(codes[pixel] for pixel in pixels)

compressed_data = np.packbits(
    np.fromiter(encoded_image, dtype=np.uint8)
)

print("Image Encoded Successfully")

print("First 100 Encoded Bits:")
print(encoded_image[:100])

print("Total Encoded Bits:", len(encoded_image))
print("Packed Data Size:", compressed_data.nbytes, "bytes")

reverse_codes = {code: pixel for pixel, code in codes.items()}

decoded_pixels = []
current_code = ""

unpacked_bits = np.unpackbits(compressed_data)[:len(encoded_image)]

for value in unpacked_bits:
    bit = str(value)
    current_code += bit

    if current_code in reverse_codes:
        decoded_pixels.append(reverse_codes[current_code])
        current_code = ""

decoded_image = np.array(
    decoded_pixels, dtype=np.uint8
).reshape(img.shape)

plt.figure(figsize=(6, 6))
plt.imshow(decoded_image, cmap="gray", vmin=0, vmax=255)
plt.title("Reconstructed Image")
plt.axis("off")
plt.savefig("outputs/03-reconstructed.png", dpi=150, bbox_inches="tight")

plt.close()

difference = cv2.absdiff(img, decoded_image)

plt.figure(figsize=(15, 5))

plt.subplot(1, 3, 1)
plt.imshow(img, cmap="gray", vmin=0, vmax=255)
plt.title("Original Image")
plt.axis("off")

plt.subplot(1, 3, 2)
plt.imshow(decoded_image, cmap="gray", vmin=0, vmax=255)
plt.title("Reconstructed Image")
plt.axis("off")

plt.subplot(1, 3, 3)
plt.imshow(difference, cmap="gray", vmin=0, vmax=255)
plt.title("Difference Image")
plt.axis("off")

plt.tight_layout()
plt.savefig("outputs/04-comparison.png", dpi=150, bbox_inches="tight")

plt.close()

print("Images are Identical:",
      np.array_equal(img, decoded_image))

print("Number of Different Pixels:",
      np.count_nonzero(difference))

print("Mean Squared Error:",
      np.mean(difference.astype(float) ** 2))

original_bits = img.size * 8
compressed_bits = len(encoded_image)

compression_ratio = original_bits / compressed_bits

compression_percentage = (
    (original_bits - compressed_bits) / original_bits
) * 100

print("Original Size:", original_bits, "bits")
print("Compressed Size:", compressed_bits, "bits")
print("Compression Ratio:", round(compression_ratio, 2), ": 1")
print("Compression Percentage:",
      round(compression_percentage, 2), "%")

plt.figure(figsize=(7, 5))

plt.bar(
    ["Original Image", "Compressed Image"],
    [original_bits, compressed_bits],
    color=["steelblue", "seagreen"]
)

plt.title("Huffman Compression Performance")
plt.ylabel("Size in Bits")
plt.savefig("outputs/05-compression.png", dpi=150, bbox_inches="tight")

plt.close()
```

## Output

### Original Grayscale Image
![Original Grayscale Image](outputs/01-original.png)

### Pixel Intensity Histogram
![Pixel Intensity Histogram](outputs/02-histogram.png)

### Reconstructed Image
![Reconstructed Image](outputs/03-reconstructed.png)

### Image Comparison
![Image Comparison](outputs/04-comparison.png)

### Compression Performance
![Compression Performance](outputs/05-compression.png)

### Execution Results
```text
Images are Identical: True
Number of Different Pixels: 0
Mean Squared Error: 0.0
Original Size: 2446840 bits
Compressed Size: 2256913 bits
Compression Ratio: 1.08 : 1
Compression Percentage: 7.76 %
```

## Result
Huffman coding successfully compressed and reconstructed the grayscale image without any pixel loss. The reconstructed image was identical to the grayscale input, with zero differing pixels and zero mean squared error.

Compression statistics compare raw grayscale pixels with encoded payload bits, excluding code table, dimensions and padding overhead. This is an in-memory demonstration, not a standalone compressed file format.

## How to Run
```bash
python -m pip install -r requirements.txt
python EX11.py
```
Alternatively, open EX11.ipynb and run all cells from this experiment folder.
