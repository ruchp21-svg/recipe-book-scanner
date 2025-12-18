import cv2
from pyzbar import pyzbar
import argparse

def scan_from_camera():
    """Scan QR codes from camera"""
    cap = cv2.VideoCapture(0)
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
            
        codes = pyzbar.decode(frame)
        
        for code in codes:
            data = code.data.decode('utf-8')
            print(f"QR Code found: {data}")
            
            # Draw rectangle around QR code
            points = code.polygon
            if len(points) == 4:
                pts = [(point.x, point.y) for point in points]
                cv2.polylines(frame, [cv2.array(pts, dtype=cv2.int32)], True, (0, 255, 0), 2)
        
        cv2.imshow('QR Scanner - Press q to quit', frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()

def scan_from_file(image_path):
    """Scan QR codes from image file"""
    image = cv2.imread(image_path)
    codes = pyzbar.decode(image)
    
    if codes:
        for code in codes:
            data = code.data.decode('utf-8')
            print(f"QR Code found: {data}")
    else:
        print("No QR codes found in image")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", help="Path to image file")
    args = parser.parse_args()
    
    if args.file:
        scan_from_file(args.file)
    else:
        print("Starting camera scanner...")
        scan_from_camera()