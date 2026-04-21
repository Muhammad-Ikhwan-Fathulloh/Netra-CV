import cv2

def detect_faces(img, scale_factor=1.1, min_neighbors=5):
    """Detects faces in an image using Haar Cascade."""
    # Load pre-trained Haar Cascade classifier
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    
    if len(img.shape) == 3:
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    else:
        gray = img
        
    faces = face_cascade.detectMultiScale(gray, scale_factor, min_neighbors)
    return faces

def draw_faces(img, faces):
    """Draws rectangles around detected faces."""
    out = img.copy()
    for (x, y, w, h) in faces:
        cv2.rectangle(out, (x, y), (x + w, y + h), (255, 0, 0), 2)
    return out
