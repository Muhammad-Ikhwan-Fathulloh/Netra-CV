from netra import Netra
import cv2
import numpy as np

# Create a sample image (circle and square)
def create_sample():
    img = np.zeros((400, 400, 3), dtype=np.uint8) + 255
    cv2.rectangle(img, (50, 50), (150, 150), (0, 255, 0), -1) # Green square
    cv2.circle(img, (300, 300), 50, (255, 0, 0), -1) # Blue circle
    cv2.imwrite("sample.jpg", img)
    return "sample.jpg"

print("--- Netra Basic Usage Demo ---")

# 1. Create and Load
path = create_sample()
img = Netra.load(path)
print(f"Loaded image info: {Netra.get_info(img)}")

# 2. Geometry
resized = Netra.smart_resize(img, width=200)
print(f"Resized shape: {resized.shape}")

# 3. Enhancement
cleaned = Netra.clean_image(img)
print("Image cleaned (Grayscale + Blur + Otsu)")

# 4. Augmentation
noisy = Netra.add_noise(img)
mirrored = Netra.flip(img, mode="horizontal")
print("Noise added and image flipped.")

# 5. Vision
shapes = Netra.find_shapes(img)
for name, cnt in shapes:
    print(f"Detected Shape: {name}")

# 6. Colors & Watermark
only_green = Netra.isolate_color(img, "green")
marked = Netra.watermark(img, "NETRA Sample")
print("Green color isolated and watermark added.")

# Save results
Netra.save("sample_cleaned.jpg", cleaned)
Netra.save("sample_noisy.jpg", noisy)
Netra.save("sample_green.jpg", only_green)
Netra.save("sample_marked.jpg", marked)

print("\nProcessing complete. Check sample_*.jpg files.")
