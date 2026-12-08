import os
import cv2
import numpy as np

def generate_synthetic_image(path: str = "input.png"):
    """Generates a simple 100x100 synthetic test image with distinct corners."""
    img = np.zeros((100, 100, 3), dtype=np.uint8)
    
    # Top-Left: Blue
    img[0:50, 0:50] = [255, 0, 0]
    # Top-Right: Green
    img[0:50, 50:100] = [0, 255, 0]
    # Bottom-Left: Red
    img[50:100, 0:50] = [0, 0, 255]
    # Bottom-Right: Yellow
    img[50:100, 50:100] = [0, 255, 255]
    
    cv2.imwrite(path, img)
    return path

def main():
    input_path = "input.png"
    output_path = "palette.png"
    
    # Ensure input image exists (generate synthetic one if missing)
    if not os.path.exists(input_path):
        generate_synthetic_image(input_path)
        print(f"Generated synthetic test image at '{input_path}'.")

    # Load the static color image
    img = cv2.imread(input_path)
    if img is None:
        raise ValueError(f"Failed to load image from '{input_path}'")

    height, width, _ = img.shape

    # Extract the four corner pixels (Top-Left, Top-Right, Bottom-Left, Bottom-Right)
    # Note: OpenCV loads images as BGR
    tl = img[0, 0]
    tr = img[0, width - 1]
    bl = img[height - 1, 0]
    br = img[height - 1, width - 1]

    # Combine into a 1x4 pixel palette strip
    palette_1x4 = np.array([[tl, tr, bl, br]], dtype=np.uint8)

    # Stretch horizontally to fill a separate output (e.g., 400x100 pixels)
    palette_stretched = cv2.resize(palette_1x4, (400, 100), interpolation=cv2.INTER_NEAREST)

    # Save the resulting palette bar
    cv2.imwrite(output_path, palette_stretched)
    print(f"Palette bar successfully saved to '{output_path}'.")

if __name__ == "__main__":
    main()