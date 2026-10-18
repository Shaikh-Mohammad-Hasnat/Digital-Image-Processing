# Digital Image Processing

Classic image-processing operations from my DIP coursework, written with NumPy and OpenCV to see how each one actually works.

![DIP demo](docs/dip_demo.png)

The same operations on a sample image (a land-cover map from my GIS project).

## What's inside

| Folder | Topic |
|---|---|
| `edge_detection/` | **Sobel**, **Prewitt** and **Laplacian** filters. Each builds the kernel by hand and convolves it with `cv2.filter2D`. The x and y responses are combined for Sobel and Prewitt. |
| `point_operations/` | **Log transform** (`s = c·log(1 + r)`) to expand dark pixel values. |
| `sharpening/` | **Second-order-derivative sharpening**. `sec_ord_der.py` computes the Laplacian with explicit pixel loops, with no library convolution. `test_img.png` is a sample input. |
| `format_loss/` | **PNG vs JPEG**. Converts a PNG to JPEG and displays `|original − JPEG|` amplified 20×, which shows where lossy compression changed pixels. Put your own `img.png` next to the script. |

## Run it

```bash
pip install opencv-python numpy pillow
python edge_detection/Sobel.py
```

Most scripts open an image and show the result in an OpenCV window. Edit the filename inside the script to point at your own image.

## Related
Real-time versions (webcam apps, motion detection, gesture control): [OpenCV-Vision-Lab](https://github.com/Shaikh-Mohammad-Hasnat/OpenCV-Vision-Lab).

## Author
Shaikh Mohammad Hasnat, [GitHub](https://github.com/Shaikh-Mohammad-Hasnat), [LinkedIn](https://www.linkedin.com/in/shaikh-mohammad-hasnat-698a08335)
