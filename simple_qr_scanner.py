import tkinter as tk
from tkinter import filedialog, messagebox
import webbrowser

def select_and_process_image():
    """Simple file selector for QR code images"""
    root = tk.Tk()
    root.withdraw()
    
    file_path = filedialog.askopenfilename(
        title="Select QR Code Image",
        filetypes=[("Image files", "*.png *.jpg *.jpeg *.gif *.bmp")]
    )
    
    if file_path:
        messagebox.showinfo("Selected", f"Selected: {file_path}\n\nTo scan QR codes, install:\npip install opencv-python pyzbar\n\nThen run: python qr_scanner.py --file \"{file_path}\"")
    
    root.destroy()

if __name__ == "__main__":
    print("QR Code Scanner")
    print("1. Install dependencies: pip install opencv-python pyzbar")
    print("2. For camera: python qr_scanner.py")
    print("3. For file: python qr_scanner.py --file image.jpg")
    print("\nOpening file selector...")
    
    select_and_process_image()