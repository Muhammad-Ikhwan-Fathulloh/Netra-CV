import cv2
import numpy as np
import requests
from io import BytesIO
from PIL import Image

def load(path):
    """Loads an image from a file path."""
    return cv2.imread(path)

def save(path, img):
    """Saves an image to a file path."""
    return cv2.imwrite(path, img)

def from_url(url):
    """Loads an image from a URL."""
    response = requests.get(url)
    img_array = np.array(Image.open(BytesIO(response.content)))
    return cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)

def get_info(img):
    """Returns basic information about the image."""
    if img is None:
        return None
    h, w = img.shape[:2]
    channels = img.shape[2] if len(img.shape) > 2 else 1
    return {
        "width": w,
        "height": h,
        "channels": channels,
        "dtype": str(img.dtype)
    }
