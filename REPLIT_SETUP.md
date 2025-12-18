# 📚 EBook QR Scanner - Replit Setup Guide

## Quick Setup (5 minutes)

### Step 1: Create Replit Project
1. Go to https://replit.com
2. Click "Create" 
3. Choose "Python"
4. Name it: `ebook-qr-scanner`

### Step 2: Upload Files to Replit
1. Click "Upload file" (or drag & drop)
2. Upload these files:
   - `app.py` (main Flask app)
   - `requirements.txt` (dependencies)
   - `Oyster Mushroom recipe book_20250909_201355_0000.pdf` (your ebook)

### Step 3: Run the Server
1. Click the "Run" button (green button at top)
2. Wait for it to start
3. You'll see a URL like: `https://ebook-qr-scanner.replit.dev`

### Step 4: Get Your QR Code
1. Open the web preview (it shows the webpage)
2. You'll see the QR code
3. Download/screenshot it
4. Share with your friend!

### Step 5: Share with Friend
Your friend can:
- 📱 Scan the QR code with any camera
- 🌐 Visit: `https://ebook-qr-scanner.replit.dev/ebook`
- Works from anywhere in the world! 🌍

---

## How Replit Works

✅ **Pros:**
- FREE forever (no credit card needed)
- Automatic public URL
- Works from anywhere
- Always online (keeps running)

⚠️ **Notes:**
- Free tier: Project sleeps after 1 hour of inactivity (will wake up when accessed)
- If you want it always-on, upgrade to Replit Pro ($7/month)

---

## File Descriptions

**app.py** - The Flask web server that:
- Displays the ebook scanner page
- Generates QR codes
- Serves your PDF

**requirements.txt** - Python libraries needed:
- Flask (web framework)
- qrcode (QR generation)
- Pillow (image processing)

**PDF File** - Your ebook document

---

## Troubleshooting

### "PDF not found" error
- Make sure you uploaded the PDF file with the exact same name
- File must be in the root directory

### QR code not working
- Check that the public URL is correct
- QR code is dynamically generated from the URL

### Can't access from phone
- Make sure both devices have internet
- Share the full URL with your friend
- No need to be on same WiFi!

---

## Next Steps

After it works on Replit, you can:
1. Use custom domain name
2. Upgrade to Replit Pro for always-on
3. Add more features (file upload, multiple books, etc.)

**Questions?** Open Replit support or let me know! 🚀
