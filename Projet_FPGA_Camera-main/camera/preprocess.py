import cv2
import numpy as np

def preprocess(frame):
    """Fast preprocessing optimized for shape detection"""
    
    # Resize for speed
    frame = cv2.resize(frame, (640, 480))
    
    # Convert to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # Light gaussian blur (less blur = faster, clearer edges)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    
    # Otsu's adaptive thresholding - simple and fast
    _, otsu = cv2.threshold(
        blurred,
        0,
        255,
        cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU
    )
    
    # Morphological operations to clean and enhance
    kernel_small = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
    kernel_large = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    
    # Remove small noise with opening
    cleaned = cv2.morphologyEx(
        otsu,
        cv2.MORPH_OPEN,
        kernel_small,
        iterations=1
    )
    
    # Enhance object shapes with closing
    cleaned = cv2.morphologyEx(
        cleaned,
        cv2.MORPH_CLOSE,
        kernel_large,
        iterations=2
    )
    
    # Dilate slightly to enhance contour clarity
    cleaned = cv2.dilate(cleaned, kernel_small, iterations=1)

    return gray, blurred, otsu, cleaned, cleaned