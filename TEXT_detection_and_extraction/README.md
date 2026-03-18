# Image Text Extraction (Polygon ROI + OCR)

An interactive OpenCV tool that lets you manually draw a polygon region of interest (ROI) on an image and extract text from it using EasyOCR or Pytesseract.

---

## How It Works

1. An image is loaded and displayed in an OpenCV window.
2. You **click points** on the image to define a freeform polygon around the text area.
3. Press **`f`** to close the polygon.
4. Press **`s`** to crop the selected region (using masking) and run OCR on it.
5. Extracted text is printed to the console.

---

## Requirements

- Python 3.7+
- [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) installed on your system (needed if using Pytesseract)

---

## Installation

```bash
pip install opencv-python numpy easyocr pytesseract
```

For Tesseract (system-level install):

- **Ubuntu/Debian:** `sudo apt install tesseract-ocr`
- **macOS:** `brew install tesseract`
- **Windows:** Download the installer from [UB-Mannheim/tesseract](https://github.com/UB-Mannheim/tesseract/wiki)

---

## Usage

1. Set the image path in the script:

```python
image_path = "image1.jpg"
```

2. Run the script:

```bash
python image_text_extraction.py
```

3. Use the keyboard and mouse controls below.

---

## Controls

| Key / Action | Description |
|---|---|
| **Left Click** | Add a polygon point |
| **`f`** | Close the polygon (connect last point to first) |
| **`s`** | Crop the selected region and extract text |
| **`r`** | Reset all points and start over |
| **`x`** | Exit the application |

---

## OCR Engines

The script supports two OCR backends. EasyOCR is active by default; Pytesseract is included as commented-out code.

**EasyOCR (default):**
```python
reader = easyocr.Reader(["en"], gpu=False)
result = reader.readtext(cropped)
```
Set `gpu=True` to use GPU acceleration if available.

**Pytesseract (alternative):** Uncomment the following lines in the script to switch:
```python
# cv2.destroyAllWindows()
# text = pytesseract.image_to_string(cropped, lang="eng")
# print(text)
```

---

## Project Structure

```
.
├── image_text_extraction.py   # Main script
└── image1.jpg                 # Input image (provide your own)
```

---

## Notes

- The image is resized to **920×920** on load. Adjust this in the script if needed.
- EasyOCR works best on clean, high-contrast text. Pre-processing the cropped region (e.g. grayscale, thresholding) can improve accuracy on noisy images.
- The polygon mask ensures only the selected area is passed to the OCR engine, ignoring surrounding content.
