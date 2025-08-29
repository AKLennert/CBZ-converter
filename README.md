# CBZ to PDF Converter

A simple GUI application to convert CBZ (Comic Book Zip) files to PDF format using Python. Built with Tkinter for the interface, Pillow for image processing, and img2pdf for PDF creation.

## Features
- Select multiple CBZ files for batch conversion
- Choose output directory for PDF files
- Progress bar and status updates during conversion
- Handles images with transparency
- Easy-to-use graphical interface

## Requirements
- Python 3.7+
- [Pillow](https://python-pillow.org/)
- [img2pdf](https://github.com/josch/img2pdf)

## Installation
1. Clone or download this repository.
2. Install dependencies:
   ```bash
   pip install pillow img2pdf
   ```

## Usage
1. Run the application:
   ```bash
   python cbz-converter.py
   ```
2. Use the GUI to:
   - Select one or more CBZ files
   - Choose an output directory
   - Click "Convert" to start the conversion
3. Converted PDF files will be saved in the selected output directory.

## How It Works
- Extracts images from CBZ (ZIP) archives
- Converts images to PDF-compatible format (RGB JPEG)
- Combines images into a single PDF per CBZ file
- Cleans up temporary files after conversion

## Troubleshooting
- Make sure your CBZ files contain supported image formats (JPG, JPEG, PNG)
- If you encounter errors, check that all dependencies are installed and you have permission to read/write in the selected directories

## License
MIT License

---
Copyright © 2025 Mystical Scrolls. All rights reserved.
