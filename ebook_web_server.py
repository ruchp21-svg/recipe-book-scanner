from flask import Flask, send_file, render_template_string
import os
import qrcode
import socket
from io import BytesIO

app = Flask(__name__)

# Configure your ebook file
EBOOK_FILE = "Oyster Mushroom recipe book_20250909_201355_0000.pdf"
EBOOK_PATH = os.path.join(os.getcwd(), EBOOK_FILE)

# Get local IP address
def get_local_ip():
    """Get the local IP address of this machine"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "localhost"

LOCAL_IP = get_local_ip()
SERVER_URL = f"http://{LOCAL_IP}:5000"

@app.route('/')
def home():
    """Home page with link to ebook"""
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>📚 EBook Scanner</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
                margin: 0;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            }}
            .container {{
                background: white;
                padding: 40px;
                border-radius: 10px;
                box-shadow: 0 10px 25px rgba(0,0,0,0.2);
                text-align: center;
                max-width: 500px;
            }}
            h1 {{ color: #333; margin: 0 0 20px 0; }}
            .qr-code {{ margin: 20px 0; }}
            .qr-code img {{ max-width: 300px; border: 2px solid #667eea; padding: 10px; }}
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
            .server-info {{ background: #f0f0f0; padding: 15px; border-radius: 5px; margin-top: 20px; }}
            .server-info p {{ margin: 5px 0; color: #333; }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>📚 EBook Scanner</h1>
            <div class="qr-code">
                <img src="/qr" alt="QR Code">
            </div>
            <p>Scan this QR code with any scanner</p>
            <a href="/ebook" class="ebook-link">📖 Open EBook</a>
            <p class="info">Works with Google Lens, iPhone Camera, Android Camera, or any QR scanner</p>
            <div class="server-info">
                <p><strong>Server URL:</strong></p>
                <p>{SERVER_URL}</p>
                <p style="font-size: 12px;">Accessible from any device on your network!</p>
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
    qr.add_data(f'{SERVER_URL}/ebook')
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
        return f"❌ Error: EBook file not found: {EBOOK_PATH}", 404

def generate_qr_code_file():
    """Generate and save QR code as image file"""
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=2,
    )
    qr.add_data(f'{SERVER_URL}/ebook')
    qr.make(fit=True)
    
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Create qr_codes directory if it doesn't exist
    if not os.path.exists('qr_codes'):
        os.makedirs('qr_codes')
    
    filepath = 'qr_codes/qr_ebook_universal.png'
    img.save(filepath)
    
    print(f"✅ QR Code saved to: {filepath}")
    print(f"🌐 Scanned QR code will open: {SERVER_URL}/ebook")
    return filepath

if __name__ == '__main__':
    # Generate QR code file
    generate_qr_code_file()
    
    print("=" * 60)
    print("📚 EBook Server Started")
    print("=" * 60)
    print(f"🌐 Server running at: {SERVER_URL}")
    print(f"📖 EBook available at: {SERVER_URL}/ebook")
    print(f"🔳 QR Code available at: {SERVER_URL}/qr")
    print("\n✨ Access from your phone/tablet:")
    print(f"   Open browser and go to: {SERVER_URL}")
    print(f"   OR scan the QR code with any scanner")
    print("\n📱 Scan the QR code with:")
    print("   • Google Lens (Android)")
    print("   • iPhone Camera app")
    print("   • Google Authenticator")
    print("   • WeChat, WhatsApp, etc.")
    print("\n⚠️  Keep this server running while scanning")
    print("Press Ctrl+C to stop\n")
    print("=" * 60)
    
    # Run on all network interfaces
    app.run(debug=False, host='0.0.0.0', port=5000)
