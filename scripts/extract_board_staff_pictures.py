#!/usr/bin/env python3
"""
scripts/extract_board_staff_pictures.py
Extracts ALL staff pictures from PPAPP_Organization_Chart_Combined.jpg into a dedicated folder:
progress/logbook-images/Day-01/extracted_staff_pictures/

Each extracted picture:
- Crops ONLY the staff picture/photograph (excluding text plate, borders, and connectors).
- Is saved in high resolution.
- Is named as the staff's full name (sanitized for Windows filesystem).
- Generates an extraction manifest.json with coordinates and roles.
"""

import os
import sys
import json
import cv2
import numpy as np

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMAGE_PATH = os.path.join(BASE_DIR, "progress", "logbook-images", "Day-01", "PPAPP_Organization_Chart_Combined.jpg")
OUT_DIR = os.path.join(BASE_DIR, "progress", "logbook-images", "Day-01", "extracted_staff_pictures")

os.makedirs(OUT_DIR, exist_ok=True)

# Definitive catalog of staff cards present on the physical board
# Defined with center coordinates (X, Y) and bounding box dimensions (W, H)
# on PPAPP_Organization_Chart_Combined.jpg (9600 x 6180)
BOARD_STAFF_CARDS = [
    # --- Top Directorate ---
    {
        "name": "YAB CHOW KON YEOW",
        "role": "PENGERUSI LEMBAGA PENGARAH PPAPP",
        "department": "Pengurusan Tertinggi",
        "face_center": (4928, 1065),
        "card_box": (4760, 850, 340, 420), # (x, y, w, h) of photo
    },
    {
        "name": "YB HENG LEE LEE",
        "role": "TIMBALAN PENGERUSI LEMBAGA PENGARAH PPAPP",
        "department": "Pengurusan Tertinggi",
        "face_center": (4907, 1527),
        "card_box": (4740, 1310, 340, 430),
    },
    {
        "name": "PUAN NORLINA BINTI AHMAD",
        "role": "PENGARAH",
        "department": "Pengurusan Tertinggi",
        "face_center": (4888, 1956),
        "card_box": (4730, 1740, 340, 440),
    },

    # --- Column 1: Bahagian Khidmat Pengurusan ---
    {
        "name": "NORMA BINTI ABDULLAH @ OMAR",
        "role": "KETUA BAHAGIAN / PEN. PUSTAKAWAN KANAN",
        "department": "Bahagian Khidmat Pengurusan",
        "face_center": (876, 2690),
        "card_box": (720, 2480, 330, 420),
    },
    {
        "name": "MURNIWATI BINTI ROSLANI",
        "role": "PENOLONG PEGAWAI TADBIR",
        "department": "Unit Pentadbiran & Sumber Manusia",
        "face_center": (610, 4557),
        "card_box": (460, 4350, 320, 410),
    },
    {
        "name": "NOOR NAJIHAH BINTI HARUN",
        "role": "PENOLONG AKAUNTAN",
        "department": "Unit Kewangan",
        "face_center": (994, 4543),
        "card_box": (840, 4330, 320, 410),
    },
    {
        "name": "NURUL HIDAYAH BINTI YUSOF",
        "role": "PENOLONG AKAUNTAN",
        "department": "Unit Kewangan",
        "face_center": (1420, 4544),
        "card_box": (1260, 4330, 330, 410),
    },
    {
        "name": "NORAHANIN BINTI HUSSAIN",
        "role": "PEMBANTU TADBIR (P/O) KANAN",
        "department": "Unit Pentadbiran & Sumber Manusia",
        "face_center": (624, 5390),
        "card_box": (470, 5170, 320, 410),
    },
    {
        "name": "NUR SYAZWANY BINTI MAHAYADDIN",
        "role": "PEMBANTU TADBIR (P/O)",
        "department": "Unit Pentadbiran & Sumber Manusia",
        "face_center": (1020, 5390),
        "card_box": (860, 5170, 320, 410),
    },
    {
        "name": "MAIZOL BINTI ABDULLAH",
        "role": "PEMBANTU AKAUNTAN",
        "department": "Unit Kewangan",
        "face_center": (1420, 5390),
        "card_box": (1260, 5170, 320, 410),
    },

    # --- Column 2: Bahagian Pengurusan dan Pembangunan Koleksi ---
    {
        "name": "SYARIFUL NAHAR BIN MAT SAAD",
        "role": "KETUA BAHAGIAN / PUSTAKAWAN KANAN",
        "department": "Bahagian Pengurusan dan Pembangunan Koleksi",
        "face_center": (2178, 2682),
        "card_box": (2020, 2470, 330, 420),
    },
    {
        "name": "NOR HAYATI BINTI YUSOF",
        "role": "PENOLONG PUSTAKAWAN KANAN",
        "department": "Bahagian Pengurusan dan Pembangunan Koleksi",
        "face_center": (2180, 3915),
        "card_box": (2020, 3700, 330, 410),
    },
    {
        "name": "HAZRAWATY BINTI MUSTAPHA",
        "role": "PENOLONG PUSTAKAWAN KANAN (PEROLEHAN)",
        "department": "Unit Perolehan Koleksi",
        "face_center": (2607, 3915),
        "card_box": (2450, 3700, 330, 410),
    },
    {
        "name": "ZIRA MAZLINNA BINTI ZAHARI",
        "role": "PEMBANTU PUSTAKAWAN",
        "department": "Unit Perolehan Koleksi",
        "face_center": (2020, 4550),
        "card_box": (1860, 4340, 320, 410),
    },
    {
        "name": "FAIZAH BINTI CHE DON",
        "role": "PEMBANTU PUSTAKAWAN",
        "department": "Unit Perolehan Koleksi",
        "face_center": (2450, 4550),
        "card_box": (2290, 4340, 320, 410),
    },
    {
        "name": "HASLIZA BINTI ABD MAJID",
        "role": "PEMBANTU PUSTAKAWAN KANAN (TEKNIKAL)",
        "department": "Unit Pendokumentasian dan Teknikal",
        "face_center": (2613, 5364),
        "card_box": (2460, 5160, 330, 410),
    },
    {
        "name": "PARMESWARAN A_L BALASUBRAMANIAM",
        "role": "PEMBANTU PUSTAKAWAN",
        "department": "Unit Pendokumentasian dan Teknikal",
        "face_center": (2020, 5364),
        "card_box": (1860, 5160, 320, 410),
    },

    # --- Column 3: Bahagian Perancangan dan Pembangunan ---
    {
        "name": "AZIZAH BINTI ZAINON",
        "role": "KETUA BAHAGIAN / PUSTAKAWAN KANAN",
        "department": "Bahagian Perancangan dan Pembangunan",
        "face_center": (3436, 2686),
        "card_box": (3280, 2470, 330, 420),
    },
    {
        "name": "AKMAL BIN JAFFRI",
        "role": "PENOLONG PUSTAKAWAN",
        "department": "Bahagian Perancangan dan Pembangunan",
        "face_center": (3437, 4527),
        "card_box": (3280, 4320, 330, 410),
    },
    {
        "name": "ZARIMI BIN KAMIS",
        "role": "PEMBANTU PUSTAKAWAN",
        "department": "Bahagian Perancangan dan Pembangunan",
        "face_center": (3280, 5350),
        "card_box": (3120, 5150, 320, 410),
    },
    {
        "name": "NORASHIKIN BINTI AHMAD SOID",
        "role": "PEMBANTU PUSTAKAWAN",
        "department": "Bahagian Perancangan dan Pembangunan",
        "face_center": (3680, 5350),
        "card_box": (3520, 5150, 320, 410),
    },

    # --- Column 4: Bahagian Teknologi Maklumat ---
    {
        "name": "ASMAH BINTI AHMAD",
        "role": "KETUA BAHAGIAN / PEN. PEGAWAI TEKNOLOGI MAKLUMAT",
        "department": "Bahagian Teknologi Maklumat",
        "face_center": (4161, 4519),
        "card_box": (4000, 4310, 330, 420),
    },
    {
        "name": "JOHARI BIN SALLEH",
        "role": "PENOLONG PEGAWAI TEKNOLOGI MAKLUMAT",
        "department": "Bahagian Teknologi Maklumat",
        "face_center": (4559, 4516),
        "card_box": (4400, 4310, 330, 420),
    },
    {
        "name": "HAIRUL FIKRI BIN OMAR",
        "role": "PENOLONG PEGAWAI TEKNOLOGI MAKLUMAT",
        "department": "Bahagian Teknologi Maklumat",
        "face_center": (4161, 5330),
        "card_box": (4000, 5130, 330, 410),
    },
    {
        "name": "MOHD FADLY BIN MOHD ISMAIL",
        "role": "JURUTEKNIK KOMPUTER",
        "department": "Bahagian Teknologi Maklumat",
        "face_center": (4559, 5330),
        "card_box": (4400, 5130, 330, 410),
    },
    {
        "name": "ZAIRUL IFTARSANI BIN ZULKIFLE",
        "role": "JURUTEKNIK KOMPUTER",
        "department": "Bahagian Teknologi Maklumat",
        "face_center": (4360, 5700),
        "card_box": (4200, 5500, 330, 410),
    },

    # --- Column 5: Bahagian Perkhidmatan dan Perpustakaan Maklumat ---
    {
        "name": "AZARIAH BINTI AHMAD",
        "role": "KETUA BAHAGIAN / PEN. PUSTAKAWAN KANAN",
        "department": "Bahagian Perkhidmatan dan Perpustakaan Maklumat",
        "face_center": (5480, 3902),
        "card_box": (5320, 3690, 330, 420),
    },
    {
        "name": "UMMIL KHAIRIAH BINTI AZHAR",
        "role": "PENOLONG PUSTAKAWAN KANAN",
        "department": "Bahagian Perkhidmatan dan Perpustakaan Maklumat",
        "face_center": (6131, 3883),
        "card_box": (5970, 3670, 330, 420),
    },
    {
        "name": "NUR FATIN INSYIRAH BINTI ZULKEFLY",
        "role": "PENOLONG PUSTAKAWAN",
        "department": "Bahagian Perkhidmatan dan Perpustakaan Maklumat",
        "face_center": (5289, 4499),
        "card_box": (5130, 4290, 330, 410),
    },
    {
        "name": "SABARIAH BINTI AYUB",
        "role": "PEMBANTU PUSTAKAWAN (RUJUKAN)",
        "department": "Unit Perkhidmatan Perpustakaan - Rujukan",
        "face_center": (5697, 4516),
        "card_box": (5540, 4300, 330, 410),
    },
    {
        "name": "BADROL HISHAM BIN BONYAAMIN",
        "role": "PEMBANTU PUSTAKAWAN (SIRKULASI)",
        "department": "Unit Perkhidmatan Perpustakaan - Sirkulasi",
        "face_center": (6144, 4962),
        "card_box": (5980, 4750, 330, 410),
    },
    {
        "name": "RAJA IZZAD IZZUDDIN BIN RAJA ASAHAR NAZAR SHAH",
        "role": "PEMBANTU PUSTAKAWAN",
        "department": "Unit Perkhidmatan Perpustakaan - Sirkulasi",
        "face_center": (5701, 5334),
        "card_box": (5540, 5120, 330, 410),
    },
    {
        "name": "MANJA BINTI AWANG",
        "role": "PEMBANTU PUSTAKAWAN KANAN",
        "department": "Unit Gerakan Literasi",
        "face_center": (1961, 5368),
        "card_box": (1800, 5160, 330, 410),
    },

    # --- Column 6: Bahagian Rangkaian Perpustakaan ---
    {
        "name": "AHMAD ZAINI EFFANDY BIN MAT YUSOP",
        "role": "KETUA BAHAGIAN / PEN. PUSTAKAWAN KANAN",
        "department": "Bahagian Rangkaian Perpustakaan",
        "face_center": (7551, 3880),
        "card_box": (7390, 3670, 330, 420),
    },
    {
        "name": "SABRINA BINTI ABDUL RASHID",
        "role": "PENOLONG PUSTAKAWAN KANAN (TIMUR LAUT)",
        "department": "PPAPP @ Daerah Timur Laut",
        "face_center": (6577, 4490),
        "card_box": (6420, 4280, 330, 410),
    },
    {
        "name": "KALAIVEHNI A_P MOGAN",
        "role": "PENOLONG PUSTAKAWAN (SEBERANG PERAI SELATAN)",
        "department": "PPAPP @ Daerah Seberang Perai Selatan",
        "face_center": (6919, 4487),
        "card_box": (6760, 4280, 330, 410),
    },
    {
        "name": "NURAISYAH HAJJAR BINTI ISMAIL",
        "role": "PENOLONG PUSTAKAWAN",
        "department": "Bahagian Rangkaian Perpustakaan",
        "face_center": (7307, 4492),
        "card_box": (7150, 4280, 330, 410),
    },
    {
        "name": "MOHD SYAHRIL BIN ALAIDIN",
        "role": "PENOLONG PUSTAKAWAN (BARAT DAYA)",
        "department": "PPAPP @ Daerah Barat Daya",
        "face_center": (7665, 4487),
        "card_box": (7500, 4280, 330, 410),
    },
    {
        "name": "AMIRUL BIN AHMAD",
        "role": "PEMBANTU PUSTAKAWAN",
        "department": "Bahagian Rangkaian Perpustakaan",
        "face_center": (8114, 5308),
        "card_box": (7950, 5100, 330, 410),
    },
    {
        "name": "SOHAIME BIN ABU HASSAN",
        "role": "PEMBANTU PUSTAKAWAN KANAN (TIMUR LAUT)",
        "department": "PPAPP @ Daerah Timur Laut",
        "face_center": (8511, 5313),
        "card_box": (8350, 5100, 330, 410),
    }
]

def sanitize_filename(name):
    # Windows filename sanitizer
    invalid = '<>:"/\\|?*'
    clean = name
    for c in invalid:
        clean = clean.replace(c, " ")
    return " ".join(clean.split())

def main():
    print(f"Loading {IMAGE_PATH}...")
    if not os.path.exists(IMAGE_PATH):
        print(f"Error: {IMAGE_PATH} not found.")
        sys.exit(1)
        
    img = cv2.imread(IMAGE_PATH)
    h, w, _ = img.shape
    print(f"Loaded board image: {w}x{h} px")
    
    extracted_manifest = []
    
    print(f"\nExtracting {len(BOARD_STAFF_CARDS)} staff pictures...")
    for idx, card in enumerate(BOARD_STAFF_CARDS):
        name = card["name"]
        role = card["role"]
        dept = card["department"]
        bx, by, bw, bh = card["card_box"]
        
        # Clamp to bounds
        x1 = max(0, bx)
        y1 = max(0, by)
        x2 = min(w, bx + bw)
        y2 = min(h, by + bh)
        
        # Extract the picture ONLY
        pic = img[y1:y2, x1:x2]
        
        clean_name = sanitize_filename(name)
        out_filename = f"{clean_name}.jpg"
        out_path = os.path.join(OUT_DIR, out_filename)
        
        cv2.imwrite(out_path, pic, [cv2.IMWRITE_JPEG_QUALITY, 95])
        
        extracted_manifest.append({
            "index": idx + 1,
            "name": name,
            "filename": out_filename,
            "filepath": out_path,
            "role": role,
            "department": dept,
            "coordinates": {
                "x": x1,
                "y": y1,
                "width": x2 - x1,
                "height": y2 - y1
            }
        })
        print(f"  [{idx+1:02d}/{len(BOARD_STAFF_CARDS):02d}] Extracted: {out_filename} ({x2-x1}x{y2-y1} px)")

    # Save extraction manifest
    manifest_path = os.path.join(OUT_DIR, "extracted_manifest.json")
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(extracted_manifest, f, indent=2, ensure_ascii=False)
        
    print(f"\nSuccessfully extracted all {len(extracted_manifest)} staff pictures into:")
    print(f"  {OUT_DIR}")
    print(f"Manifest saved to: {manifest_path}")

if __name__ == "__main__":
    main()
