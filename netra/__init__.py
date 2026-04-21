"""
Netra: Mata Digital untuk Pemrosesan Citra
------------------------------------------
Netra adalah library Python modern untuk pemrosesan citra yang bersih dan modular.
"""

__version__ = "0.1.0"

from .core import io, geometry, enhancement, filters, vision
from .plugins import face_detection

class Netra:
    """
    Façade class for accessing Netra library features with a clean, static API.
    """
    
    # --- 1. I/O Operations ---
    @staticmethod
    def load(path):
        """Loads an image from a file path."""
        return io.load(path)

    @staticmethod
    def save(path, img):
        """Saves an image to a file path."""
        return io.save(path, img)

    @staticmethod
    def from_url(url):
        """Loads an image from a URL."""
        return io.from_url(url)

    @staticmethod
    def get_info(img):
        """Returns image metadata (width, height, channels, dtype)."""
        return io.get_info(img)

    # --- 2. Geometric Manipulations ---
    @staticmethod
    def smart_resize(img, width=None, height=None):
        """Resizes preserving aspect ratio."""
        return geometry.smart_resize(img, width, height)

    @staticmethod
    def center_crop(img, size=(224, 224)):
        """Performs a center crop suitable for Deep Learning."""
        return geometry.center_crop(img, size)

    @staticmethod
    def auto_rotate(img):
        """Straightens skewed images automatically."""
        return geometry.auto_rotate(img)

    # --- 3. Enhancement & Filters ---
    @staticmethod
    def clean_image(img):
        """Pipeline: Grayscale -> Blur -> Otsu Thresholding."""
        return enhancement.clean_image(img)

    @staticmethod
    def adjust_lighting(img, intensity=1.0):
        """Simulates lighting changes (day/night)."""
        return enhancement.adjust_lighting(img, intensity)

    @staticmethod
    def enhance_contrast(img):
        """Enhances image contrast using CLAHE."""
        return enhancement.enhance_contrast(img)

    @staticmethod
    def to_sepia(img):
        """Applies a vintage sepia filter."""
        return enhancement.to_sepia(img)

    @staticmethod
    def flip(img, mode="horizontal"):
        """Flips the image ('horizontal', 'vertical', 'both')."""
        return geometry.flip(img, mode)

    @staticmethod
    def add_noise(img, noise_type="salt_and_pepper", amount=0.004):
        """Injects noise (e.g., salt & pepper) into the image."""
        return filters.add_noise(img, noise_type, amount)

    @staticmethod
    def blur(img, ksize=(5, 5)):
        """Applies Gaussian Blur."""
        return filters.blur(img, ksize)

    @staticmethod
    def to_sketch(img):
        """Converts image to a pencil sketch."""
        return filters.to_sketch(img)

    @staticmethod
    def to_cartoon(img):
        """Converts image to a cartoon effect."""
        return filters.to_cartoon(img)

    # --- 4. Computer Vision Analysis ---
    @staticmethod
    def isolate_color(img, color_name="green"):
        """Isolates a named color (green, blue, red, yellow)."""
        return vision.isolate_color(img, color_name)

    @staticmethod
    def find_shapes(img):
        """Detects basic geometric shapes (Triangle, Square, Circle)."""
        return vision.find_shapes(img)

    @staticmethod
    def watermark(img, text, position=(50, 50), font_scale=1, color=(255, 255, 255), thickness=2):
        """Adds a text watermark to the image."""
        return vision.watermark(img, text, position, font_scale, color, thickness)

    # --- 5. Plugins ---
    @staticmethod
    def detect_faces(img, scale_factor=1.1, min_neighbors=5):
        """Detects faces using Haar Cascade (requires internet or cv2 data)."""
        return face_detection.detect_faces(img, scale_factor, min_neighbors)

    @staticmethod
    def draw_faces(img, faces):
        """Draws bounding boxes around detected faces."""
        return face_detection.draw_faces(img, faces)

__all__ = ["Netra", "io", "geometry", "enhancement", "filters", "vision", "face_detection"]
