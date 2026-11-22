#!/usr/bin/env python3
"""
create_portrait_comparison.py
Creates a side-by-side comparison figure showing:
Left: Raw Blurry / Glared Crop from Physical Wall Board Photo
Right: Enhanced, Normalized Restored Portrait
"""

import os
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_BOARD = os.path.join(BASE_DIR, "progress", "logbook-images", "Day-01", "PPAPP_Organization_Chart_Combined_4K.jpg")
ENHANCED_DIR = os.path.join(BASE_DIR, "progress", "logbook-images", "Day-01", "enhanced_portraits")
OUT_PATH = os.path.join(BASE_DIR, "progress", "logbook-images", "Day-01", "portrait_enhancement_comparison.png")

def make_comparison():
    board = Image.open(SRC_BOARD)
    bw, bh = board.size
    
    # Crop the top Director card area from physical board
    # In 3840x2472, Director is top center (~ x: 1720..2120, y: 320..820)
    crop_x1 = int(bw * 0.44)
    crop_y1 = int(bh * 0.13)
    crop_x2 = int(bw * 0.56)
    crop_y2 = int(bh * 0.33)
    
    raw_crop = board.crop((crop_x1, crop_y1, crop_x2, crop_y2)).resize((600, 800), Image.Resampling.LANCZOS)
    
    # Restored Director portrait
    restored_path = os.path.join(ENHANCED_DIR, "dir_norlina.png")
    restored = Image.open(restored_path).resize((600, 800), Image.Resampling.LANCZOS)
    
    # Create side by side canvas
    cw = 1350
    ch = 950
    comp = Image.new("RGB", (cw, ch), (248, 250, 252))
    draw = ImageDraw.Draw(comp)
    
    # Paste images
    comp.paste(raw_crop, (50, 90))
    comp.paste(restored, (700, 90))
    
    # Borders
    draw.rectangle([48, 88, 652, 892], outline=(200, 50, 50), width=3)
    draw.rectangle([698, 88, 1302, 892], outline=(20, 140, 60), width=3)
    
    # Labels
    try:
        font_title = ImageFont.truetype("arialbd.ttf", 26)
        font_sub = ImageFont.truetype("arial.ttf", 18)
    except:
        font_title = font_sub = ImageFont.load_default()
        
    draw.text((50, 25), "EVALUATION: PHYSICAL BOARD CAPTURE VS. RESTORED PORTRAIT", fill=(15, 23, 42), font=font_title)
    draw.text((50, 55), "PPAPP Organization Chart — Executive Director Card (Puan Norlina binti Hj. Ahmad)", fill=(71, 85, 105), font=font_sub)
    
    # Left Box Label
    draw.rectangle([50, 895, 650, 935], fill=(239, 68, 68))
    draw.text((65, 905), "[BEFORE] Raw Lobby Board Photo (Severe Glare, Aliasing)", fill=(255, 255, 255), font=font_sub)
    
    # Right Box Label
    draw.rectangle([700, 895, 1300, 935], fill=(16, 185, 129))
    draw.text((715, 905), "[AFTER] Restored & Normalized Studio Portrait (Crisp Vector Match)", fill=(255, 255, 255), font=font_sub)
    
    comp.save(OUT_PATH, format="PNG", optimize=True)
    print(f"Saved comparison to: {OUT_PATH}")

if __name__ == "__main__":
    make_comparison()
