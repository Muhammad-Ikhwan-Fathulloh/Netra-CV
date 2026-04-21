import asyncio
import time
from netra import Netra
import numpy as np
import cv2

async def process_image_async(name, path):
    """Simulate async image processing."""
    print(f"Async processing started for {name}...")
    # Simulate non-blocking I/O or heavy computation
    await asyncio.sleep(0.1) 
    
    img = Netra.load(path)
    if img is not None:
        # Preprocessing pipeline
        cleaned = Netra.clean_image(img)
        resized = Netra.smart_resize(cleaned, width=100)
        Netra.save(f"async_result_{name}.jpg", resized)
        print(f"Finished {name}.")
    else:
        print(f"Failed to load {name}.")

async def main():
    # Setup dummy images
    img_data = np.zeros((300, 300, 3), dtype=np.uint8) + 128
    cv2.imwrite("dummy1.jpg", img_data)
    cv2.imwrite("dummy2.jpg", img_data)
    cv2.imwrite("dummy3.jpg", img_data)

    tasks = [
        process_image_async("Image 1", "dummy1.jpg"),
        process_image_async("Image 2", "dummy2.jpg"),
        process_image_async("Image 3", "dummy3.jpg")
    ]
    
    start_time = time.perf_counter()
    await asyncio.gather(*tasks)
    end_time = time.perf_counter()
    
    print(f"\nBatch processing finished in {end_time - start_time:.4f} seconds.")

if __name__ == "__main__":
    asyncio.run(main())
