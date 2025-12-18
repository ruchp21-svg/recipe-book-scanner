import cv2
import os
import webbrowser
import subprocess
import sys
from pathlib import Path

class EbookQROpener:
    def __init__(self):
        self.qr_detector = cv2.QRCodeDetector()
        self.ebook_extensions = ['.pdf', '.epub', '.mobi', '.txt', '.html']
    
    def is_ebook_path(self, data):
        """Check if QR data is a file path to an ebook"""
        # Check if it's a local file path
        if os.path.exists(data):
            _, ext = os.path.splitext(data)
            return ext.lower() in self.ebook_extensions
        return False
    
    def open_ebook(self, data):
        """Open ebook from file path or URL"""
        print(f"\n📖 Opening: {data}")
        
        # Check if it's a URL
        if data.startswith(('http://', 'https://', 'www.')):
            print("🌐 Opening in browser...")
            webbrowser.open(data)
            return True
        
        # Check if it's a file path
        if os.path.exists(data):
            _, ext = os.path.splitext(data)
            if ext.lower() in self.ebook_extensions:
                print(f"📁 Opening file: {data}")
                try:
                    if sys.platform == 'win32':
                        os.startfile(data)
                    elif sys.platform == 'darwin':  # macOS
                        subprocess.Popen(['open', data])
                    else:  # Linux
                        subprocess.Popen(['xdg-open', data])
                    return True
                except Exception as e:
                    print(f"Error opening file: {e}")
                    return False
        else:
            # Try to find the file (might be relative path)
            if os.path.exists(os.path.expanduser(data)):
                return self.open_ebook(os.path.expanduser(data))
            
            print(f"❌ File not found: {data}")
            return False
        
        return False
    
    def scan_from_camera(self):
        """Scan QR codes from camera and open ebooks"""
        cap = cv2.VideoCapture(0)
        
        if not cap.isOpened():
            print("❌ Error: Could not access camera")
            return
        
        print("\n📱 Camera Scanner Active")
        print("Press 'q' to quit")
        print("-" * 50)
        
        detected_codes = set()
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            try:
                # Resize frame for faster processing
                frame = cv2.resize(frame, (640, 480))
                
                # Detect QR codes
                decoded_info, points, _ = self.qr_detector.detectAndDecode(frame)
                
                if decoded_info:
                    # Draw rectangle around QR code
                    if points is not None:
                        points = points[0].astype(int)
                        cv2.polylines(frame, [points], True, (0, 255, 0), 2)
                    
                    # Display info on frame
                    cv2.putText(frame, "QR Code Detected!", (10, 30),
                               cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                    cv2.putText(frame, decoded_info[:50], (10, 60),
                               cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
                    
                    # Open if it's a new code
                    if decoded_info not in detected_codes:
                        detected_codes.add(decoded_info)
                        print(f"\n✓ QR Code Scanned: {decoded_info}")
                        self.open_ebook(decoded_info)
                
                cv2.imshow('EBook QR Scanner - Press q to quit', frame)
                
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break
            
            except cv2.error as e:
                print(f"OpenCV error (continuing): {str(e)[:50]}")
                continue
        
        cap.release()
        cv2.destroyAllWindows()
    
    def scan_from_file(self, image_path):
        """Scan QR codes from an image file"""
        if not os.path.exists(image_path):
            print(f"❌ Error: File not found: {image_path}")
            return
        
        print(f"\n📷 Scanning image: {image_path}")
        image = cv2.imread(image_path)
        
        # Detect QR codes
        decoded_info, points, _ = self.qr_detector.detectAndDecode(image)
        
        if decoded_info:
            print(f"✓ QR Code Found: {decoded_info}")
            self.open_ebook(decoded_info)
        else:
            print("❌ No QR codes found in image")

def main():
    print("=" * 50)
    print("📚 EBook QR Code Scanner & Opener")
    print("=" * 50)
    
    opener = EbookQROpener()
    
    print("\nOptions:")
    print("1. Scan from Camera")
    print("2. Scan from Image File")
    print("3. Open Ebook Directly")
    
    choice = input("\nSelect option (1-3): ").strip()
    
    if choice == "1":
        opener.scan_from_camera()
    
    elif choice == "2":
        image_path = input("Enter image path: ").strip().strip('"')
        opener.scan_from_file(image_path)
    
    elif choice == "3":
        ebook_path = input("Enter ebook file path or URL: ").strip().strip('"')
        opener.open_ebook(ebook_path)
    
    else:
        print("Invalid option")

if __name__ == "__main__":
    main()
