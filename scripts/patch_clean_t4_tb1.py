from pathlib import Path

p = Path("scripts/build_and_audit_senior_report.py")
text = p.read_text(encoding="utf-8")

# Fix t4_rows
target_malformed_t4 = '''        ["Puan Manja binti Awang",
    "Puan Manja",
    "Kak Manja",
    "Encik Muhammad Hazwanuddin bin Abdul Halem",
    "Encik Muhammad Hazwanuddin",
    "Encik Hazwan",
    "Puan Roshita binti Ibrahim",
    "Puan Roshita", "Pembantu Perpustakaan Kanan, Gred S3, Bahagian Rangkaian Perpustakaan", "Mentor for Regional Branch Operations (Penanti, Bertam, Bagan Ajam) (Week 4)"],'''

clean_t4_rows = '''        ["Puan Manja binti Awang", "Pembantu Perpustakaan, Gred S2, PPAPP @ Pekan Bagan Ajam", "Branch Supervisor for Coastal Operations (Week 4)"],
        ["Encik Muhammad Hazwanuddin bin Abdul Halem", "Pembantu Perpustakaan, Gred S1, PPAPP @ Bertam (Daerah SPU)", "Branch Supervisor for District Operations (Week 4)"],'''

if target_malformed_t4 in text:
    text = text.replace(target_malformed_t4, clean_t4_rows)
    print("Cleaned t4_rows successfully.")
else:
    print("Error: target_malformed_t4 not found")

# Fix Table B.1
target_tb1 = '''        ["Week 4<br>(18 – 22 Aug 2026)", "5 Days<br>(40.0 Hours)", "Bahagian Rangkaian Perpustakaan & Bergerak: Regional branch deployment (Penanti, Bertam, Bagan Ajam), community collection analysis (45:35:10:10 quota), transit crate distribution, mobile reading bus deployment.", "Encik Mohd Hafiz & Puan Norma Binti Abdullah @ Omar<br>[Verified & Endorsed]"],'''

clean_tb1 = '''        ["Week 4<br>(18 – 22 Aug 2026)", "5 Days<br>(40.0 Hours)", "Bahagian Rangkaian Perpustakaan: Regional branch deployment (Penanti, AEON Alma, PDTG, Bagan Ajam, Bertam) & Outreach at SK Macang Bubok", "Puan Norma Binti Abdullah @ Omar & Puan Manja binti Awang<br>[Verified & Endorsed]"],'''

if target_tb1 in text:
    text = text.replace(target_tb1, clean_tb1)
    print("Cleaned Table B.1 successfully.")
else:
    print("Error: target_tb1 not found")

p.write_text(text, encoding="utf-8")
print("Done!")
