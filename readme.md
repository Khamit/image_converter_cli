# Image Converter CLI (Pillow-based)

Lightweight batch image converter using Python Pillow.

---

## Features

- Batch conversion: WEBP, JPEG, PNG
- Conversion modes: WEBP↔JPEG, WEBP↔PNG, PNG↔JPEG
- Progress bar & performance analytics
- Input/output folder separation

---

## Project Structure
```bash
├── input/
├── output/
├── web_converter_en.py
├── webp_converter_ru.py
└── README.md

```


---

## Installation

```bash
git clone https://github.com/Khamit/image_converter_cli.git
cd image_converter_cli
python3 -m venv venv
source venv/bin/activate  # or venv\Scripts\activate
pip install pillow
```

## Usage
Place images in input/
Run: python web_converter_en.py (or _ru.py)
Select conversion mode (1-6)
Batch conversion runs automatically
Results saved to output/ with progress bar & analytics.

## Example Output
```bash
Total: 200 | Success: 198 | Failed: 2
Time: 3.42 sec | Speed: 58.48 files/sec
```

## Notes
JPEG lacks transparency support
Quality=95 for JPEG
Folders auto-created if missing