from flask import Flask, send_file, render_template_string, request
import os
import qrcode
from io import BytesIO

app = Flask(__name__)

# Configure your ebook file
EBOOK_FILE = "Oyster Mushroom recipe book_20250909_201355_0000.pdf"
EBOOK_PATH = os.path.join(os.getcwd(), EBOOK_FILE)

# For Replit - will be set after deployment
PUBLIC_URL = os.environ.get('REPLIT_URL', 'http://localhost:5000')

@app.route('/')
def home():
    """Home page with link to ebook"""
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>📚 EBook Scanner</title>
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <style>
            body {{
                font-family: Arial, sans-serif;
                display: flex;
                justify-content: center;
                align-items: center;
                min-height: 100vh;
                margin: 0;
                padding: 20px;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            }}
            .container {{
                background: white;
                padding: 40px;
                border-radius: 10px;
                box-shadow: 0 10px 25px rgba(0,0,0,0.2);
                text-align: center;
                max-width: 600px;
                width: 100%;
            }}
            h1 {{ color: #333; margin: 0 0 20px 0; }}
            .qr-section {{
                margin: 20px 0;
                padding: 20px;
                background: #f9f9f9;
                border-radius: 8px;
            }}
            .qr-code {{ margin: 15px 0; }}
            .qr-code img {{ max-width: 280px; border: 2px solid #667eea; padding: 10px; }}
            .qr-label {{ font-size: 14px; color: #666; font-weight: bold; }}
            .ebook-link {{
                display: inline-block;
                margin-top: 30px;
                padding: 15px 40px;
                background: #667eea;
                color: white;
                text-decoration: none;
                border-radius: 5px;
                font-size: 18px;
                transition: background 0.3s;
            }}
            .ebook-link:hover {{ background: #764ba2; }}
            .info {{ color: #666; margin-top: 20px; font-size: 14px; }}
            .server-info {{ background: #e8f4f8; padding: 15px; border-radius: 5px; margin-top: 20px; border-left: 4px solid #667eea; }}
            .server-info p {{ margin: 8px 0; color: #333; font-size: 14px; }}
            .server-info strong {{ color: #667eea; }}
            .url {{ background: white; padding: 8px; border-radius: 4px; word-break: break-all; font-family: monospace; font-size: 12px; margin: 8px 0; }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>📚 EBook Scanner</h1>
            
            <div class="qr-section">
                <div class="qr-label">🌍 Scan from Anywhere</div>
                <div class="qr-code">
                    <img src="/qr" alt="QR Code">
                </div>
            </div>
            
            <a href="/ebook" class="ebook-link">📖 Open EBook</a>
            
            <div class="server-info">
                <p><strong>✅ Works worldwide!</strong></p>
                <p>Scan the QR code with any camera or QR scanner app</p>
            </div>
        </div>
    </body>
    </html>
    """
    return render_template_string(html)

@app.route('/qr')
def generate_qr():
    """Generate QR code pointing to this server"""
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=2,
    )
    qr.add_data(f'{PUBLIC_URL}/ebook')
    qr.make(fit=True)
    
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Save to bytes
    img_io = BytesIO()
    img.save(img_io, 'PNG')
    img_io.seek(0)
    
    return send_file(img_io, mimetype='image/png')

@app.route('/ebook')
def serve_ebook():
    """Serve the ebook PDF"""
    if os.path.exists(EBOOK_PATH):
        return send_file(EBOOK_PATH, as_attachment=False, mimetype='application/pdf')
    else:
        return f"""
        <html>
        <head><title>Error</title></head>
        <body style="font-family: Arial; text-align: center; padding: 50px;">
            <h1>❌ EBook Not Found</h1>
            <p>File: {EBOOK_FILE}</p>
            <p>Please upload the PDF file to the project</p>
        </body>
        </html>
        """, 404

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
