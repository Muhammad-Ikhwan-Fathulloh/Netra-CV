import pytest
import numpy as np
import cv2
import os
from netra import Netra

@pytest.fixture
def sample_image():
    img = np.zeros((100, 100, 3), dtype=np.uint8)
    cv2.rectangle(img, (20, 20), (80, 80), (255, 255, 255), -1)
    path = "test_img.jpg"
    cv2.imwrite(path, img)
    yield path
    if os.path.exists(path):
        os.remove(path)

def test_load_save(sample_image):
    img = Netra.load(sample_image)
    assert img is not None
    assert img.shape == (100, 100, 3)
    
    info = Netra.get_info(img)
    assert info["width"] == 100
    assert info["height"] == 100

def test_resize(sample_image):
    img = Netra.load(sample_image)
    resized = Netra.smart_resize(img, width=50)
    assert resized.shape[1] == 50
    assert resized.shape[0] == 50 # Square input

def test_clean_image(sample_image):
    img = Netra.load(sample_image)
    cleaned = Netra.clean_image(img)
    assert len(cleaned.shape) == 2 # Binary/Gray
    assert cleaned.max() == 255

def test_isolate_color():
    img = np.zeros((100, 100, 3), dtype=np.uint8)
    img[20:40, 20:40] = [0, 255, 0] # Green
    
    isolated = Netra.isolate_color(img, "green")
    assert isolated[30, 30, 1] == 255
    assert isolated[0, 0, 1] == 0

def test_find_shapes():
    img = np.zeros((100, 100, 3), dtype=np.uint8)
    cv2.rectangle(img, (20, 20), (80, 80), (255, 255, 255), -1)
    
    shapes = Netra.find_shapes(img)
    assert len(shapes) > 0
    assert any(name == "Persegi" for name, cnt in shapes)
