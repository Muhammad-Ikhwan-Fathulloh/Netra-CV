import cv2
import numpy as np

def add_noise(img, noise_type="salt_and_pepper", amount=0.004):
    """Adds noise to the image."""
    if noise_type == "salt_and_pepper":
        s_vs_p = 0.5
        out = np.copy(img)
        # Salt mode
        num_salt = np.ceil(amount * img.size * s_vs_p)
        coords = [np.random.randint(0, i - 1, int(num_salt)) for i in img.shape]
        out[tuple(coords)] = 255
        # Pepper mode
        num_pepper = np.ceil(amount * img.size * (1. - s_vs_p))
        coords = [np.random.randint(0, i - 1, int(num_pepper)) for i in img.shape]
        out[tuple(coords)] = 0
        return out
    return img

def to_sketch(img):
    """Converts the image into a pencil sketch."""
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    inverted = cv2.bitwise_not(gray)
    blurred = cv2.GaussianBlur(inverted, (21, 21), 0)
    inverted_blurred = cv2.bitwise_not(blurred)
    return cv2.divide(gray, inverted_blurred, scale=256.0)

def to_cartoon(img):
    """Converts the image into a cartoon-like style."""
    color = cv2.bilateralFilter(img, 9, 300, 300)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blur = cv2.medianBlur(gray, 7)
    edges = cv2.adaptiveThreshold(blur, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 9, 2)
    edges = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
    return cv2.bitwise_and(color, edges)

def blur(img, ksize=(5, 5)):
    """Apply Gaussian Blur."""
    return cv2.GaussianBlur(img, ksize, 0)

def edge_detect(img, low=50, high=150):
    """Canny edge detection."""
    return cv2.Canny(img, low, high)
