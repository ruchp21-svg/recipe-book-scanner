import PyPDF2
import os
import cv2
import webbrowser
import re

# Try to import pyzbar, fall back to manual QR handling if not available
PYZBAR_AVAILABLE = False
try:
    from pyzbar import pyzbar
    PYZBAR_AVAILABLE = True
except Exception:
    print("Note: pyzbar not available. Using OpenCV QR detector only.")

class EBookScanner:
    def __init__(self, pdf_path):
        self.pdf_path = pdf_path
        
    def extract_text(self):
        """Extract all text from the PDF"""
        with open(self.pdf_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            text = ""
            for page in reader.pages:
                text += page.extract_text() + "\n"
        return text
    
    def search_text(self, query):
        """Search for specific text in the PDF"""
        text = self.extract_text()
        lines = text.split('\n')
        results = []
        for i, line in enumerate(lines):
            if query.lower() in line.lower():
                results.append(f"Line {i+1}: {line.strip()}")
        return results
    
    def get_info(self):
        """Get PDF metadata"""
        with open(self.pdf_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            info = reader.metadata
            return {
                'pages': len(reader.pages),
                'title': info.get('/Title', 'Unknown'),
                'author': info.get('/Author', 'Unknown')
            }
    
    def scan_qr_from_camera(self):
        """Scan QR codes from camera in real-time"""
        cap = cv2.VideoCapture(0)
        found_codes = []
        
        if not PYZBAR_AVAILABLE:
            print("\n⚠️  OpenCV QR Detector (limited)")
            qr_detector = cv2.QRCodeDetector()
        else:
            print("\n📱 QR Code Scanner Active")
        
        print("Press 'q' to quit, 's' to save code")
        print("-" * 40)
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            if PYZBAR_AVAILABLE:
                codes = pyzbar.decode(frame)
                for code in codes:
                    data = code.data.decode('utf-8')
                    found_codes.append(data)
                    
                    points = code.polygon
                    if len(points) == 4:
                        pts = [(point.x, point.y) for point in points]
                        cv2.polylines(frame, [cv2.array(pts, dtype=cv2.int32)], True, (0, 255, 0), 2)
                    
                    cv2.putText(frame, f"QR: {data[:40]}...", (10, 30),
                               cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
                    print(f"✓ QR Code detected: {data}")
            else:
                # Use OpenCV QR detector
                decoded_info, points, straight_qr = qr_detector.detectAndDecode(frame)
                if decoded_info:
                    found_codes.append(decoded_info)
                    if points is not None:
                        points = points[0].astype(int)
                        cv2.polylines(frame, [points], True, (0, 255, 0), 2)
                    
                    cv2.putText(frame, f"QR: {decoded_info[:40]}...", (10, 30),
                               cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
                    print(f"✓ QR Code detected: {decoded_info}")
            
            cv2.imshow('EBook QR Scanner - Press q to quit', frame)
            
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                break
            elif key == ord('s') and found_codes:
                self.process_qr_code(found_codes[-1])
        
        cap.release()
        cv2.destroyAllWindows()
        return found_codes
    
    def scan_qr_from_file(self, image_path):
        """Scan QR codes from an image file"""
        if not os.path.exists(image_path):
            print(f"Error: File not found: {image_path}")
            return None
        
        image = cv2.imread(image_path)
        found_codes = []
        
        if PYZBAR_AVAILABLE:
            codes = pyzbar.decode(image)
            if codes:
                for code in codes:
                    data = code.data.decode('utf-8')
                    print(f"✓ QR Code found: {data}")
                    found_codes.append(data)
                    self.process_qr_code(data)
            else:
                print("No QR codes found in image")
        else:
            # Use OpenCV QR detector
            qr_detector = cv2.QRCodeDetector()
            decoded_info, points, straight_qr = qr_detector.detectAndDecode(image)
            if decoded_info:
                print(f"✓ QR Code found: {decoded_info}")
                found_codes.append(decoded_info)
                self.process_qr_code(decoded_info)
            else:
                print("No QR codes found in image")
        
        return found_codes if found_codes else None
    
    def process_qr_code(self, qr_data):
        """Process QR code data - can be URL, text, etc."""
        print(f"\n📌 Processing QR Code Data:")
        print(f"Content: {qr_data}")
        
        # Check if it's a URL
        if qr_data.startswith(('http://', 'https://', 'www.')):
            response = input("Open in browser? (y/n): ").lower()
            if response == 'y':
                webbrowser.open(qr_data)
                print("✓ Opened in browser")
        
        # Search in PDF
        search_response = input("Search this text in PDF? (y/n): ").lower()
        if search_response == 'y':
            results = self.search_text(qr_data)
            if results:
                print(f"\nFound {len(results)} matches:")
                for result in results[:5]:  # Show first 5 results
                    print(f"  {result}")
            else:
                print("No matches found in PDF")

if __name__ == "__main__":
    import sys
    
    print("=" * 50)
    print("📚 EBook QR Code Scanner")
    print("=" * 50)
    
    pdf_file = "Oyster Mushroom recipe book_20250909_201355_0000.pdf"
    
    if not os.path.exists(pdf_file):
        pdf_file = input("Enter PDF file path: ").strip('"')
    
    if os.path.exists(pdf_file):
        scanner = EBookScanner(pdf_file)
        
        # Get book info
        info = scanner.get_info()
        print(f"\n📖 Book: {info['title']}")
        print(f"   Pages: {info['pages']}")
        print(f"   Author: {info['author']}")
        
        print("\n\nOptions:")
        print("1. Scan QR codes from camera")
        print("2. Scan QR codes from image file")
        print("3. Search in PDF")
        
        choice = input("\nSelect option (1-3): ").strip()
        
        if choice == "1":
            scanner.scan_qr_from_camera()
        elif choice == "2":
            image_path = input("Enter image path: ").strip('"')
            scanner.scan_qr_from_file(image_path)
        elif choice == "3":
            search_term = input("Enter search term: ")
            results = scanner.search_text(search_term)
            if results:
                print(f"\nFound {len(results)} matches:")
                for result in results[:10]:
                    print(f"  {result}")
            else:
                print("No matches found")
    else:
        print(f"Error: PDF file not found: {pdf_file}")
    
    if results:
        print(f"\nFound {len(results)} matches:")
        for result in results[:10]:  # Show first 10 results
            print(result)
    else:
        print("No matches found.")