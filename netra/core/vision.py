import cv2
import numpy as np

def isolate_color(img, color_name="green"):
    """Isolates specific colors using HSV mapping."""
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    
    # Define color ranges
    colors = {
        "green": ([35, 43, 46], [77, 255, 255]),
        "blue": ([100, 43, 46], [124, 255, 255]),
        "red": ([0, 43, 46], [10, 255, 255]), # Red (lower)
        "red2": ([170, 43, 46], [180, 255, 255]), # Red (upper wrap)
        "yellow": ([20, 100, 100], [30, 255, 255]),
    }
    
    if color_name.lower() == "red":
        lower1, upper1 = colors["red"]
        lower2, upper2 = colors["red2"]
        mask1 = cv2.inRange(hsv, np.array(lower1), np.array(upper1))
        mask2 = cv2.inRange(hsv, np.array(lower2), np.array(upper2))
        mask = cv2.bitwise_or(mask1, mask2)
    else:
        lower, upper = colors.get(color_name.lower(), ([0,0,0], [255,255,255]))
        mask = cv2.inRange(hsv, np.array(lower), np.array(upper))
        
    return cv2.bitwise_and(img, img, mask=mask)

def find_shapes(img):
    """Detects basic shapes: Triangle, Square, Circle."""
    if len(img.shape) == 3:
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    else:
        gray = img
        
    _, thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
    contours, _ = cv2.findContours(thresh, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
    
    results = []
    for cnt in contours:
        # Approximate the contour
        peri = cv2.arcLength(cnt, True)
        approx = cv2.approxPolyDP(cnt, 0.04 * peri, True)
        
        # Determine shape name
        if len(approx) == 3:
            shape = "Segitiga"
        elif len(approx) == 4:
            # Check for square vs rectangle
            (x, y, w, h) = cv2.boundingRect(approx)
            ar = w / float(h)
            shape = "Persegi" if ar >= 0.95 and ar <= 1.05 else "Persegi Panjang"
        elif len(approx) == 5:
            shape = "Pentarogon"
        else:
            shape = "Lingkaran"
            
        results.append((shape, cnt))
        
    return results

def watermark(img, text, position=(50, 50), font_scale=1, color=(255, 255, 255), thickness=2):
    """Adds a text watermark to the image."""
    out = img.copy()
    cv2.putText(out, text, position, cv2.FONT_HERSHEY_SIMPLEX, font_scale, color, thickness, cv2.LINE_AA)
    return out
