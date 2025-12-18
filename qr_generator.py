import qrcode
import os
from datetime import datetime

class QRCodeGenerator:
    def __init__(self):
        self.output_dir = "qr_codes"
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
    
    def generate_qr(self, data, filename=None, size=10, border=2):
        """
        Generate a QR code from data
        
        Args:
            data: The content to encode (file path, URL, etc.)
            filename: Output filename (optional, auto-generated if not provided)
            size: Size of each box in pixels
            border: Border size in boxes
        """
        try:
            # Create QR code
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_L,
                box_size=size,
                border=border,
            )
            qr.add_data(data)
            qr.make(fit=True)
            
            # Create image
            img = qr.make_image(fill_color="black", back_color="white")
            
            # Generate filename if not provided
            if not filename:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"qr_code_{timestamp}.png"
            
            # Ensure .png extension
            if not filename.endswith('.png'):
                filename += '.png'
            
            # Full path
            filepath = os.path.join(self.output_dir, filename)
            
            # Save image
            img.save(filepath)
            
            print(f"✅ QR Code Generated Successfully!")
            print(f"📁 Saved to: {filepath}")
            print(f"📄 Encoded data: {data}")
            print(f"📊 Size: {img.size}")
            
            return filepath
        
        except Exception as e:
            print(f"❌ Error generating QR code: {e}")
            return None
    
    def generate_for_ebook(self, ebook_path):
        """Generate a QR code specifically for an ebook file"""
        if not os.path.exists(ebook_path):
            print(f"❌ Error: File not found: {ebook_path}")
            return None
        
        filename = os.path.basename(ebook_path)
        print(f"\n📚 Generating QR code for: {filename}")
        
        qr_filename = f"qr_{os.path.splitext(filename)[0]}.png"
        return self.generate_qr(ebook_path, qr_filename)

def main():
    print("=" * 50)
    print("🔳 QR Code Generator")
    print("=" * 50)
    
    generator = QRCodeGenerator()
    
    print("\nOptions:")
    print("1. Generate QR code for Ebook File")
    print("2. Generate QR code for URL")
    print("3. Generate QR code for Custom Text")
    
    choice = input("\nSelect option (1-3): ").strip()
    
    if choice == "1":
        ebook_path = input("Enter ebook file path: ").strip().strip('"')
        generator.generate_for_ebook(ebook_path)
    
    elif choice == "2":
        url = input("Enter URL: ").strip()
        if url.startswith(('http://', 'https://', 'www.')):
            generator.generate_qr(url)
        else:
            print("❌ Invalid URL format")
    
    elif choice == "3":
        text = input("Enter text to encode: ").strip()
        filename = input("Enter filename (optional, press Enter to skip): ").strip()
        generator.generate_qr(text, filename if filename else None)
    
    else:
        print("❌ Invalid option")
    
    # Show all generated QR codes
    print("\n" + "=" * 50)
    print("📋 All Generated QR Codes:")
    print("=" * 50)
    if os.path.exists(generator.output_dir):
        files = os.listdir(generator.output_dir)
        if files:
            for i, f in enumerate(files, 1):
                filepath = os.path.join(generator.output_dir, f)
                print(f"{i}. {f} ({os.path.getsize(filepath)} bytes)")
        else:
            print("No QR codes generated yet")

if __name__ == "__main__":
    main()
