# image_processing.py
# This file contains simple image processing functions:
# - make_pencil_sketch: converts a photo to pencil sketch using OpenCV
# - cartoonify_image: an extra effect that creates a cartoon-like image

import os
import cv2        # OpenCV library for image processing
import numpy as np

# Ensure output directories exist (defensive programming)
os.makedirs("inputs", exist_ok=True)
os.makedirs("outputs", exist_ok=True)

def make_pencil_sketch(input_path, output_name=None):
    """
    Convert the image at input_path to a pencil sketch and save it.
    Returns the path of the saved sketch or None on error.
    """

    # Read the image using OpenCV (reads in BGR color order)
    image = cv2.imread(input_path)

    # If image failed to load, return None so caller can handle the error
    if image is None:
        return None

    # Convert to grayscale (single channel)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Invert the grayscale image (255 - pixel)
    inverted = 255 - gray

    # Apply Gaussian blur to the inverted image to create smooth shading
    # Kernel size (21,21) is relatively large; change for different effects
    blurred = cv2.GaussianBlur(inverted, (21, 21), sigmaX=0, sigmaY=0)

    # Blend the grayscale image with the blurred inverted image using color dodge
    # color_dodge = divide(gray, 255 - blurred, scale=256)
    sketch = cv2.divide(gray, 255 - blurred, scale=256.0)

    # Build output filename if not provided
    base = os.path.splitext(os.path.basename(input_path))[0]
    if output_name:
        sketch_filename = output_name
    else:
        sketch_filename = f"{base}_sketch.png"

    sketch_path = os.path.join("outputs", sketch_filename)

    # Save resulting sketch as PNG
    cv2.imwrite(sketch_path, sketch)

    # Return path to saved file
    return sketch_path


def cartoonify_image(input_path, output_name=None):
    """
    Create a simple cartoon-like stylized image.
    Steps:
      1. Bilateral filter to smooth colors while keeping edges
      2. Edge detection and threshold to create black outlines
      3. Combine color smoothing with edges
    """

    image = cv2.imread(input_path)

    if image is None:
        return None

    # Resize to a reasonable width if the image is very large (optional)
    max_width = 800
    h, w = image.shape[:2]
    if w > max_width:
        scale = max_width / w
        image = cv2.resize(image, (int(w * scale), int(h * scale)))

    # 1. Apply bilateral filter several times to smooth colors
    color = image.copy()
    for _ in range(5):
        # bilateralFilter keeps edges while smoothing colors
        color = cv2.bilateralFilter(color, d=9, sigmaColor=75, sigmaSpace=75)

    # 2. Convert original image to grayscale and apply median blur
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    gray = cv2.medianBlur(gray, 7)

    # 3. Detect edges using adaptive thresholding
    edges = cv2.adaptiveThreshold(gray, 255,
                                  cv2.ADAPTIVE_THRESH_MEAN_C,
                                  cv2.THRESH_BINARY,
                                  blockSize=9,
                                  C=2)

    # 4. Convert edges to color and combine with color image
    edges_colored = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
    cartoon = cv2.bitwise_and(color, edges_colored)

    # Build output filename
    base = os.path.splitext(os.path.basename(input_path))[0]
    if output_name:
        cartoon_filename = output_name
    else:
        cartoon_filename = f"{base}_cartoon.png"

    cartoon_path = os.path.join("outputs", cartoon_filename)

    # Save the cartoonified image
    cv2.imwrite(cartoon_path, cartoon)

    # Return path to saved file
    return cartoon_path
