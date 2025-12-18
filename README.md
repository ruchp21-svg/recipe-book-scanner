# 📚 EBook QR Code Scanner

A Python-based QR code scanner that opens ebooks. Generate QR codes, scan them from any device, and instantly open your PDF ebook!

## Features

✨ **QR Code Generation**
- Generate QR codes for your ebook files
- QR codes can be printed or shared digitally

📱 **QR Code Scanning**
- Scan QR codes using camera or image files
- Works with OpenCV QR detection

🌐 **Web Server**
- Flask-based web interface
- Serve ebooks globally
- Access from any device on the network

📖 **EBook Support**
- Support for PDF files
- Easy to extend for other formats (EPUB, MOBI, etc.)

## Quick Start

### Installation

```bash
pip install -r requirements.txt
```

### Generate QR Code

```bash
python qr_generator.py
```

Options:
1. Generate QR code for Ebook File
2. Generate QR code for URL
3. Generate QR code for Custom Text

### Run Web Server

```bash
python app.py
```

Then:
- Open: `http://localhost:5000`
- Share the QR code with anyone
- They can scan and open your ebook!

### Scan QR Codes

```bash
python ebook_qr_opener.py
```

Options:
1. Scan from Camera - Scan QR codes in real-time
2. Scan from Image File - Scan from saved images
3. Open Ebook Directly - Open ebook by path

### Cloud Deployment

Deploy to Railway, Render, or PythonAnywhere for free:
1. Upload `app.py`, `requirements.txt`, and your PDF
2. Get a public URL
3. Share QR code with anyone in the world!

See [REPLIT_SETUP.md](REPLIT_SETUP.md) for detailed cloud deployment instructions.

## Files

- **app.py** - Flask web server for hosting ebooks
- **qr_generator.py** - Generate QR codes from ebooks/URLs
- **ebook_qr_opener.py** - Scan and open ebooks from QR codes
- **ebook_scanner.py** - PDF text extraction and search
- **qr_scanner.py** - Command-line QR scanner
- **simple_qr_scanner.py** - Simple QR code scanner
- **requirements.txt** - Python dependencies

## Usage Examples

### Generate QR Code for Your Ebook
```bash
python qr_generator.py
# Select option 1
# Enter your PDF path
# QR code saved to qr_codes/ folder
```

### Start Web Server
```bash
python app.py
# Server runs on http://localhost:5000
# Open in browser to see QR code
```

### Scan with Camera
```bash
python ebook_qr_opener.py
# Select option 1
# Point camera at QR code
# Ebook opens automatically!
```

## Deployment

### Free Hosting Options

1. **Railway.app** (Recommended)
   - $5/month free credit
   - Easy GitHub integration
   - Custom domains available

2. **PythonAnywhere**
   - Free tier with limitations
   - No credit card needed
   - Good for learning

3. **Render.com**
   - Free tier available
   - Auto-deploys from GitHub
   - Good uptime

## Requirements

- Python 3.10+
- Flask
- OpenCV
- qrcode with PIL
- PyPDF2 (for PDF text extraction)

## License

MIT License - Feel free to use and modify!

## Author

Created for easy ebook sharing and QR code scanning.

## Contributing

Feel free to fork and submit pull requests!
