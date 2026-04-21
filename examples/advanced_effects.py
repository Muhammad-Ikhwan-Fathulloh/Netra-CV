from netra import Netra
import cv2
import numpy as np

# Create a sample image for demo
def create_sample():
    img = np.zeros((400, 400, 3), dtype=np.uint8)
    # Background gradient
    for y in range(400):
        img[y, :] = (100, 100, int(y * 255 / 400))
    # Some shapes
    cv2.circle(img, (200, 200), 100, (255, 255, 255), -1)
    cv2.putText(img, "NETRA", (130, 215), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 0), 3)
    cv2.imwrite("complex_sample.jpg", img)
    return "complex_sample.jpg"

print("--- Netra Advanced Effects Demo ---")

path = create_sample()
img = Netra.load(path)

# 1. Contrast Enhancement
enhanced = Netra.enhance_contrast(img)
print("Contrast enhanced using CLAHE.")

# 2. Pencil Sketch Effect
sketch = Netra.to_sketch(img)
print("Pencil sketch generated.")

# 3. Cartoon Effect
cartoon = Netra.to_cartoon(img)
print("Cartoon effect applied.")

# 4. Sepia Filter
sepia = Netra.to_sepia(img)
print("Vintage sepia filter applied.")

# 5. Flip and Mirror
flipped = Netra.flip(img, mode="both")
print("Image flipped both horizontally and vertically.")

# 6. Watermark
watermarked = Netra.watermark(img, "Copyright Netra-CV", position=(100, 380), font_scale=0.8, color=(200, 200, 200))
print("Watermark added.")

# Save results
Netra.save("effect_enhanced.jpg", enhanced)
Netra.save("effect_sketch.jpg", sketch)
Netra.save("effect_cartoon.jpg", cartoon)
Netra.save("effect_sepia.jpg", sepia)
Netra.save("effect_flipped.jpg", flipped)
Netra.save("effect_watermarked.jpg", watermarked)

print("\nAll advanced effects saved. Check effect_*.jpg files.")
