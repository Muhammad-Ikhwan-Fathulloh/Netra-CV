import cv2
import base64
import numpy as np

def image_to_base64(img, format=".jpg"):
    """Encodes an OpenCV image to a base64 string."""
    _, buffer = cv2.imencode(format, img)
    return base64.b64encode(buffer).decode('utf-8')

def base64_to_image(base64_string):
    """Decodes a base64 string back to an OpenCV image."""
    img_data = base64.b64decode(base64_string)
    nparr = np.frombuffer(img_data, np.uint8)
    return cv2.imdecode(nparr, cv2.IMREAD_COLOR)

def validate_image(img):
    """Checks if the input is a valid numpy array image."""
    return isinstance(img, np.ndarray) and len(img.shape) >= 2
