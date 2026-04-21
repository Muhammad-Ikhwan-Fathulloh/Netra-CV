import cv2
import numpy as np

def smart_resize(img, width=None, height=None):
    """Resize image preserving aspect ratio."""
    (h, w) = img.shape[:2]
    if width is None and height is None:
        return img
    
    if width is None:
        r = height / float(h)
        dim = (int(w * r), height)
    else:
        r = width / float(w)
        dim = (width, int(h * r))
    
    return cv2.resize(img, dim, interpolation=cv2.INTER_AREA)

def center_crop(img, size=(224, 224)):
    """Center crop image for Deep Learning requirements."""
    h, w = img.shape[:2]
    target_w, target_h = size
    
    if target_w > w or target_h > h:
        # Resize if target is larger than source
        img = smart_resize(img, width=target_w) if w < h else smart_resize(img, height=target_h)
        h, w = img.shape[:2]

    start_x = w // 2 - target_w // 2
    start_y = h // 2 - target_h // 2
    return img[start_y:start_y + target_h, start_x:start_x + target_w]

def auto_rotate(img):
    """Automatically straightens image skew using Hough Lines."""
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 50, 150, apertureSize=3)
    lines = cv2.HoughLinesP(edges, 1, np.pi / 180, 100, minLineLength=100, maxLineGap=10)
    
    angle = 0
    if lines is not None:
        angles = []
        for line in lines:
            x1, y1, x2, y2 = line[0]
            angles.append(np.arctan2(y2 - y1, x2 - x1) * 180.0 / np.pi)
        angle = np.median(angles)
    
    (h, w) = img.shape[:2]
    center = (w // 2, h // 2)
    M = cv2.getRotationMatrix2D(center, angle, 1.0)
    return cv2.warpAffine(img, M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)

def flip(img, mode="horizontal"):
    """Flips the image. mode can be 'horizontal' (1), 'vertical' (0), or 'both' (-1)."""
    flip_code = 1
    if mode == "vertical":
        flip_code = 0
    elif mode == "both":
        flip_code = -1
    return cv2.flip(img, flip_code)
