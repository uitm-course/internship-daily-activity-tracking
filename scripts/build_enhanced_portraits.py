#!/usr/bin/env python3
"""
build_enhanced_portraits.py
Extracts, enhances, and normalizes portraits for PPAPP Master Organizational Chart.
Produces standardized 600x800 px 3:4 aspect ratio portrait cards with neutral backdrops,
and pairs them with metadata for the vector chart reconstruction.
"""

import os
import sys
import glob
from PIL import Image, ImageOps, ImageFilter, ImageEnhance

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STAFF_IMG_DIR = os.path.join(BASE_DIR, "staff_data", "staff_images")
OUTPUT_DIR = os.path.join(BASE_DIR, "progress", "logbook-images", "Day-01", "enhanced_portraits")

os.makedirs(OUTPUT_DIR, exist_ok=True)

# Key personnel mapping: ID -> (Display Name, Official Filename Substring, Role, Grade)
KEY_STAFF = [
    # Top Leadership
    ("dir_norlina", "NORLINA BINTI HJ. AHMAD", "PENGARAH", "GRED S54 / S12", "Bahagian Khidmat Pengurusan"),
    
    # Bahagian Khidmat Pengurusan
    ("kp_norma", "NORMA BINTI ABDULLAH _ OMAR", "KETUA BAHAGIAN / PUSTAKAWAN", "GRED S48 / S9", "Bahagian Khidmat Pengurusan"),
    ("kp_hidayah", "NURUL HIDAYAH BINTI YUSOF", "PENOLONG AKAUNTAN", "GRED W29 / W5", "Unit Kewangan"),
    ("kp_najihah", "NOOR NAJIHAH BINTI HARUN", "PENOLONG AKAUNTAN", "GRED W32 / W6", "Unit Kewangan"),
    ("kp_maizol", "MAIZOL BINTI ABDULLAH", "PEMBANTU AKAUNTAN", "GRED W19 / W2", "Unit Kewangan"),
    ("kp_norahanin", "NORAHANIN BINTI HUSSAIN", "PEMBANTU TADBIR (P/O)", "GRED N22 / N2", "Unit Pentadbiran & Sumber Manusia"),
    ("kp_syazwany", "NUR SYAZWANY BINTI MAHAYADDIN", "PEMBANTU TADBIR (P/O)", "GRED N22 / N2", "Unit Pentadbiran & Sumber Manusia"),
    
    # Bahagian Pengurusan dan Pembangunan Koleksi
    ("bppk_syariful", "SYARIFUL NAHAR BIN MAT SAAD", "KETUA BAHAGIAN / PUSTAKAWAN", "GRED S44 / S10", "Bahagian Pengurusan Dan Pembangunan Koleksi"),
    ("bppk_hayati", "NOR HAYATI BINTI YUSOF", "PENOLONG PUSTAKAWAN", "GRED S29 / S6", "Bahagian Pengurusan Dan Pembangunan Koleksi"),
    ("bppk_hazrawaty", "HAZRAWATY BINTI MUSTAPHA", "PENOLONG PUSTAKAWAN KANAN", "GRED S29 / S6", "Unit Perolehan Koleksi"),
    ("bppk_zira", "ZIRA MAZLINNA BINTI ZAHARI", "PEMBANTU PUSTAKAWAN", "GRED S22 / S2", "Unit Perolehan Koleksi"),
    ("bppk_faizah", "FAIZAH BINTI CHE DON", "PEMBANTU PUSTAKAWAN", "GRED S22 / S2", "Unit Perolehan Koleksi"),
    ("bppk_hasliza", "HASLIZA BINTI ABD MAJID", "PEMBANTU PUSTAKAWAN", "GRED S26 / S3", "Unit Pendokumentasian Dan Teknikal"),
    ("bppk_parmeswaran", "PARMESWARAN A_L BALASUBRAMANIAM", "PEMBANTU PUSTAKAWAN", "GRED S19 / S1", "Unit Pendokumentasian Dan Teknikal"),
    
    # Bahagian Perancangan dan Pembangunan
    ("bpp_azizah", "AZIZAH BINTI ZAINON", "KETUA BAHAGIAN / PUSTAKAWAN", "GRED S44 / S10", "Bahagian Perancangan Dan Pembangunan"),
    ("bpp_zarimi", "ZARIMI BIN KAMIS", "PEMBANTU PUSTAKAWAN", "GRED S22 / S2", "Bahagian Perancangan Dan Pembangunan"),
    ("bpp_norashikin", "NORASHIKIN BINTI AHMAD SOID", "PEMBANTU PUSTAKAWAN", "GRED S19 / S1", "Bahagian Perancangan Dan Pembangunan"),
    
    # Bahagian Teknologi Maklumat
    ("btm_asmah", "ASMAH BINTI AHMAD", "KETUA BAHAGIAN / PEN. PEGAWAI TM", "GRED FA32 / FA6", "Bahagian Teknologi Maklumat"),
    ("btm_hairul", "HAIRUL FIKRI BIN OMAR", "PENOLONG PEGAWAI TM", "GRED FA29 / FA5", "Bahagian Teknologi Maklumat"),
    ("btm_johari", "JOHARI BIN SALLEH", "PENOLONG PEGAWAI TM", "GRED FA29 / FA5", "Bahagian Teknologi Maklumat"),
    ("btm_fadly", "MOHD FADLY BIN MOHD ISMAIL", "JURUTEKNIK KOMPUTER", "GRED FT22 / FT2", "Bahagian Teknologi Maklumat"),
    ("btm_iftarsani", "ZAIRUL IFTARSANI BIN ZULKIFLE", "JURUTEKNIK KOMPUTER", "GRED FT19 / FT1", "Bahagian Teknologi Maklumat"),
    ("btm_irwani", "IRWANI BINTI ISMAIL", "PEMBANTU PUSTAKAWAN", "GRED S19 / S1", "Bahagian Teknologi Maklumat"),
    
    # Bahagian Perkhidmatan dan Perpustakaan Maklumat
    ("bppm_azariah", "AZARIAH BINTI AHMAD", "KETUA BAHAGIAN / PEN. PUSTAKAWAN", "GRED S29 / S6", "Bahagian Perkhidmatan Dan Perpustakaan Maklumat"),
    ("bppm_ummil", "UMMIL KHAIRIAH BINTI AZHAR", "PENOLONG PUSTAKAWAN", "GRED S29 / S6", "Bahagian Perkhidmatan Dan Perpustakaan Maklumat"),
    ("bppm_badrol", "BADROL HISHAM BIN BONYAAMIN", "PEMBANTU PUSTAKAWAN", "GRED S22 / S2", "Unit Sirkulasi"),
    ("bppm_rizzad", "RAJA IZZAD IZZUDDIN BIN RAJA ASAHAR NAZAR SHAH", "PEMBANTU PUSTAKAWAN", "GRED S26 / S3", "Unit Sirkulasi"),
    ("bppm_mirwazi", "MOHD MIRWAZI ASSUAD BIN KAMARUDDIN", "PEMBANTU PUSTAKAWAN", "GRED S22 / S2", "Unit Sirkulasi"),
    ("bppm_sabariah", "SABARIAH BINTI AYUB", "PEMBANTU PUSTAKAWAN", "GRED S26 / S3", "Unit Rujukan"),
    ("bppm_manja", "MANJA BINTI AWANG", "PEMBANTU PUSTAKAWAN", "GRED S22 / S2", "Unit Gerakan Literasi"),
    ("bppm_syarifah", "SYARIFAH BINTI YUSSOF", "PEMBANTU PUSTAKAWAN", "GRED S22 / S2", "Unit Gerakan Literasi"),
    
    # Bahagian Rangkaian Perpustakaan
    ("brp_zaini", "AHMAD ZAINI EFFANDY BIN MAT YUSOP", "KETUA BAHAGIAN / PEN. PUSTAKAWAN", "GRED S29 / S6", "Bahagian Rangkaian Perpustakaan"),
    ("brp_amirul", "AMIRUL BIN AHMAD", "PEMBANTU PUSTAKAWAN", "GRED S22 / S2", "Bahagian Rangkaian Perpustakaan"),
    ("brp_rossilawati", "ROSSILAWATI BINTI ABD. RAHIM", "PEMBANTU PUSTAKAWAN", "GRED S22 / S2", "Bahagian Rangkaian Perpustakaan"),
    ("brp_rufida", "RUFIDA BINTI MAHMUD", "PEMBANTU PUSTAKAWAN", "GRED S19 / S1", "Bahagian Rangkaian Perpustakaan"),
    ("brp_sohaime", "SOHAIME BIN ABU HASSAN", "PEMBANTU PUSTAKAWAN", "GRED S26 / S3", "PPAPP @ Daerah Timur Laut")
]

def find_source_image(name_pattern):
    """Finds matching source PNG in staff_data/staff_images."""
    candidates = glob.glob(os.path.join(STAFF_IMG_DIR, f"*{name_pattern}*_full.png"))
    if candidates:
        return candidates[0]
    # Try searching by splitting words
    words = name_pattern.replace("_", " ").replace("@", " ").split()
    first_last = f"*{words[0]}*{words[-1]}*_full.png"
    matches = glob.glob(os.path.join(STAFF_IMG_DIR, first_last))
    if matches:
        return matches[0]
    return None

def process_portrait(src_path, out_path, target_size=(600, 800)):
    """
    Standardizes portrait to 3:4 aspect ratio (600x800).
    Centers face/torso, applies subtle soft-light background gradient,
    subtle contrast and unsharp mask enhancement.
    """
    im = Image.open(src_path).convert("RGBA")
    
    # Target canvas
    tw, th = target_size
    
    # Calculate scale to fit width or height properly with headroom
    iw, ih = im.size
    scale = min((tw * 0.96) / iw, (th * 0.96) / ih)
    nw, nh = int(iw * scale), int(ih * scale)
    
    resized = im.resize((nw, nh), Image.Resampling.LANCZOS)
    
    # Create clean background canvas: neutral soft gradient
    bg = Image.new("RGBA", (tw, th), (242, 245, 249, 255))
    
    # Paste centered horizontally, anchored towards the upper-center
    pos_x = (tw - nw) // 2
    pos_y = int((th - nh) * 0.45) # slightly higher than middle
    
    bg.paste(resized, (pos_x, pos_y), mask=resized)
    
    # Enhance slightly: +5% contrast, mild unsharp mask
    enhancer = ImageEnhance.Contrast(bg.convert("RGB"))
    enhanced = enhancer.enhance(1.05)
    
    # Mild unsharp mask for crisp presentation
    crisp = enhanced.filter(ImageFilter.UnsharpMask(radius=1.2, percent=115, threshold=3))
    
    # Save as high-quality PNG
    crisp.save(out_path, format="PNG", optimize=True)
    return True

def main():
    print(f"Processing {len(KEY_STAFF)} key staff portraits...")
    success_count = 0
    missing = []
    
    manifest = []
    
    for staff_id, name_key, title, grade, dept in KEY_STAFF:
        src = find_source_image(name_key)
        out_fname = f"{staff_id}.png"
        out_path = os.path.join(OUTPUT_DIR, out_fname)
        
        display_name = name_key.replace("A_L", "A/L").replace("A_P", "A/P").replace("_", "@").title()
        # Clean title casing for Malay names
        display_name = display_name.replace("Bin ", "bin ").replace("Binti ", "binti ").replace("Hj. ", "Hj. ").replace("A/l", "A/L").replace("A/p", "A/P").replace("A@L", "A/L")
        
        if src and os.path.exists(src):
            process_portrait(src, out_path)
            success_count += 1
            manifest.append({
                "id": staff_id,
                "name": display_name,
                "role": title,
                "grade": grade,
                "department": dept,
                "image_filename": out_fname,
                "image_rel_path": f"enhanced_portraits/{out_fname}"
            })
            print(f"  [OK] {staff_id:18} -> {display_name}")
        else:
            missing.append((staff_id, name_key))
            print(f"  [MISSING] {staff_id:18} -> {name_key}")
            
    print(f"\nCompleted: {success_count}/{len(KEY_STAFF)} portraits generated in:")
    print(f"  {OUTPUT_DIR}")
    
    manifest_path = os.path.join(OUTPUT_DIR, "manifest.json")
    import json
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print(f"Manifest written to: {manifest_path}")

    if missing:
        print(f"Missing ({len(missing)}):", missing)

if __name__ == "__main__":
    main()
