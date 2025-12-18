"""
Alternative: Use a simple Flask server without ngrok
For worldwide access, share the SERVER URL directly or use alternatives like:
1. Expose your IP via port forwarding
2. Use services like Replit, Heroku, or Railway
3. Use QR code + deep linking
"""

import requests
import qrcode
import os

def create_shareable_qr_with_deeplink():
    """
    For worldwide access without being on same network,
    users have several options:
    """
    
    print("=" * 70)
    print("📚 EBook - Global Access Solutions")
    print("=" * 70)
    
    print("\n🌍 OPTION 1: Share Your Server URL Directly")
    print("-" * 70)
    print("""
To make your server accessible worldwide, you need to:

1. Find your PUBLIC IP ADDRESS (not 10.201.85.22):
   - Visit: https://www.whatsmyipaddress.com
   - Or run: ipconfig /all | findstr IPv4
   
2. Set up PORT FORWARDING on your router:
   - Log into your router (usually 192.168.1.1 or 192.168.0.1)
   - Find Port Forwarding settings
   - Forward external port 5000 → internal IP 10.201.85.22:5000
   
3. Give your friend your PUBLIC IP:
   - Format: http://YOUR_PUBLIC_IP:5000/ebook
   
4. Generate QR code with that URL
    """)
    
    print("\n🌍 OPTION 2: Use a Cloud Service (EASIEST)")
    print("-" * 70)
    print("""
Deploy to free services:

A) REPLIT (Easiest - Free hosting)
   - Go to https://replit.com
   - Create new project
   - Copy paste the Flask code
   - Click "Run" - gets a public URL
   - Share the URL as QR code
   
B) RAILWAY (2 GB free/month)
   - Go to https://railway.app
   - Connect GitHub repo
   - Auto-deploy gets public URL
   
C) HEROKU (Free tier limited)
   - Go to https://www.heroku.com
   - Deploy Flask app
   - Gets public URL like: https://myapp-abc123.herokuapp.com
    """)
    
    print("\n✅ OPTION 3: Ask Friend to Use Your WiFi")
    print("-" * 70)
    print("""
Simplest solution:
- Friend connects to your WiFi network
- Scans QR code that points to: http://10.201.85.22:5000
- Works perfectly!
    """)
    
    print("\n🔧 FOR NOW - Use Option 1:")
    print("-" * 70)
    
    # Get public IP
    try:
        response = requests.get('https://api.ipify.org?format=json', timeout=5)
        public_ip = response.json()['ip']
        print(f"✅ Your PUBLIC IP: {public_ip}")
        
        server_url = f"http://{public_ip}:5000/ebook"
        print(f"📖 Share this URL with your friend: {server_url}")
        
        # Create QR code
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=2,
        )
        qr.add_data(server_url)
        qr.make(fit=True)
        
        img = qr.make_image(fill_color="black", back_color="white")
        
        if not os.path.exists('qr_codes'):
            os.makedirs('qr_codes')
        
        filepath = 'qr_codes/qr_global_access.png'
        img.save(filepath)
        
        print(f"\n✅ QR Code created: {filepath}")
        print(f"   (After setting up port forwarding on your router)")
        
    except Exception as e:
        print(f"⚠️  Could not get public IP: {e}")
        print("   Make sure you have internet connection")
        print("   Then visit https://www.whatsmyipaddress.com to find your public IP")

if __name__ == "__main__":
    create_shareable_qr_with_deeplink()
    
    print("\n" + "=" * 70)
    print("RECOMMENDED: Use Replit for easy worldwide access!")
    print("https://replit.com - 100% free, no configuration needed")
    print("=" * 70)
