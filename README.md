# corner-palette

Extracts the four corner pixels of an image into a stretched horizontal palette bar.

## Overview

`corner-palette` loads a source image, reads the exact RGB values of its four corners (Top-Left, Top-Right, Bottom-Left, Bottom-Right), constructs a 4-pixel color array, and stretches it horizontally using nearest-neighbor interpolation to generate a clean visual color palette bar.

Designed to run completely headlessly with zero GUI dependencies.

## Requirements

- Python 3.7+
- OpenCV
- NumPy

## Installation & Running

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the script:
   ```bash
   python main.py
   ```

If no `input.png` is present in the working directory, the script automatically generates a synthetic multi-colored test image and outputs the resulting palette bar as `palette.png`.