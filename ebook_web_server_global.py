from flask import Flask, send_file, render_template_string
import os
import qrcode
import socket
from io import BytesIO
from pyngrok import ngrok

app = Flask(__name__)

# Configure your ebook file
EBOOK_FILE = "Oyster Mushroom recipe book_20250909_201355_0000.pdf"
EBOOK_PATH = os.path.join(os.getcwd(), EBOOK_FILE)

# Global variable to store public URL
PUBLIC_URL = None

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
LOCAL_SERVER_URL = f"http://{LOCAL_IP}:5000"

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
                max-width: 600px;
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
                <div class="qr-label">🌍 Scan Anywhere (Works Worldwide!)</div>
                <div class="qr-code" id="public-qr">
                    <img src="/qr?type=public" alt="Public QR Code">
                </div>
                {f'<div class="url">🔗 {PUBLIC_URL}/ebook</div>' if PUBLIC_URL else '<div class="url">Loading public URL...</div>'}
            </div>

            <div class="qr-section">
                <div class="qr-label">🏠 Scan on Home Network Only</div>
                <div class="qr-code">
                    <img src="/qr?type=local" alt="Local QR Code">
                </div>
                <div class="url">🔗 {LOCAL_SERVER_URL}/ebook</div>
            </div>
            
            <a href="/ebook" class="ebook-link">📖 Open EBook</a>
            
            <div class="server-info">
                <p><strong>📱 How to use:</strong></p>
                <p>✅ Share the top QR code with anyone worldwide</p>
                <p>✅ Works offline after first load</p>
                <p>✅ Use bottom QR code only on your WiFi</p>
            </div>
        </div>
    </body>
    </html>
    """
    return render_template_string(html)

@app.route('/qr')
def generate_qr():
    """Generate QR code pointing to this server"""
    qr_type = request.args.get('type', 'public')
    
    if qr_type == 'public' and PUBLIC_URL:
        url_to_encode = f'{PUBLIC_URL}/ebook'
    else:
        url_to_encode = f'{LOCAL_SERVER_URL}/ebook'
    
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=2,
    )
    qr.add_data(url_to_encode)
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

def generate_qr_code_files():
    """Generate and save QR codes for both local and public URLs"""
    # Create qr_codes directory if it doesn't exist
    if not os.path.exists('qr_codes'):
        os.makedirs('qr_codes')
    
    # Public QR code
    if PUBLIC_URL:
        qr_public = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=2,
        )
        qr_public.add_data(f'{PUBLIC_URL}/ebook')
        qr_public.make(fit=True)
        
        img_public = qr_public.make_image(fill_color="black", back_color="white")
        filepath_public = 'qr_codes/qr_ebook_public_worldwide.png'
        img_public.save(filepath_public)
        
        print(f"✅ Public QR Code saved to: {filepath_public}")
        print(f"🌍 Worldwide URL: {PUBLIC_URL}/ebook")
    
    # Local QR code
    qr_local = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=2,
    )
    qr_local.add_data(f'{LOCAL_SERVER_URL}/ebook')
    qr_local.make(fit=True)
    
    img_local = qr_local.make_image(fill_color="black", back_color="white")
    filepath_local = 'qr_codes/qr_ebook_local_network.png'
    img_local.save(filepath_local)
    
    print(f"✅ Local QR Code saved to: {filepath_local}")
    print(f"🏠 Local URL: {LOCAL_SERVER_URL}/ebook")

if __name__ == '__main__':
    print("=" * 70)
    print("📚 EBook Server with Global Access (Using ngrok)")
    print("=" * 70)
    
    print("\n🚀 Setting up global access...")
    try:
        # Create ngrok tunnel
        public_url = ngrok.connect(5000)
        PUBLIC_URL = public_url.public_url
        
        print(f"✅ Global URL created: {PUBLIC_URL}")
        
    except Exception as e:
        print(f"⚠️  Warning: Could not create global access: {e}")
        print("   Server will still work on local network")
        PUBLIC_URL = None
    
    # Generate QR codes
    generate_qr_code_files()
    
    print("\n" + "=" * 70)
    print("📚 EBook Server Started")
    print("=" * 70)
    
    if PUBLIC_URL:
        print(f"\n🌍 WORLDWIDE ACCESS (Share with anyone):")
        print(f"   URL: {PUBLIC_URL}")
        print(f"   QR Code: qr_codes/qr_ebook_public_worldwide.png")
        print(f"   ✅ Your friend far away can scan and access!")
    
    print(f"\n🏠 LOCAL NETWORK ACCESS:")
    print(f"   URL: {LOCAL_SERVER_URL}")
    print(f"   QR Code: qr_codes/qr_ebook_local_network.png")
    print(f"   ✅ Works on your WiFi")
    
    print(f"\n📖 EBook available at:")
    if PUBLIC_URL:
        print(f"   {PUBLIC_URL}/ebook")
    print(f"   {LOCAL_SERVER_URL}/ebook")
    
    print(f"\n🌐 Web Interface:")
    if PUBLIC_URL:
        print(f"   {PUBLIC_URL}")
    print(f"   {LOCAL_SERVER_URL}")
    
    print("\n⚠️  Keep this server running while scanning")
    print("Press Ctrl+C to stop\n")
    print("=" * 70)
    
    # Import request after app creation
    from flask import request
    
    # Run on all network interfaces
    app.run(debug=False, host='0.0.0.0', port=5000)
