# QR Code Generator

This tiny project generates a static QR code image for a given URL using Python.

Files
- `generate_qr.py` – script that generates a QR code image (`my_static_qr.png`).

Quickstart
1. Create and activate a Python virtual environment (recommended):

```powershell
python -m venv .venv; .\.venv\Scripts\Activate
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Run the script:

```powershell
python generate_qr.py
```

This will create `my_static_qr.png` in the project folder.

Notes
- Edit `generate_qr.py` and replace the `url` variable with your desired URL.
- The script uses the `qrcode` package with Pillow for image generation.
