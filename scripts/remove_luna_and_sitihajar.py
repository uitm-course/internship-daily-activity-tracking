from pathlib import Path

# 1. Update scripts/consistent_s32_snippets.py
p_snip = Path("scripts/consistent_s32_snippets.py")
snip_text = p_snip.read_text(encoding="utf-8")

old_snip_p2 = '''        "On Thursday, 13 August 2026, I was receiving new delivery crates from the cataloguing unit, curating attractive new arrival displays on wooden racks with Unit Promosi, "
        "and collaborating with Encik Hairul Fikri bin Omar in BTM on building a prototype for the Luna Dashboard to display real-time circulation figures. "'''

new_snip_p2 = '''        "On Thursday, 13 August 2026, I was receiving new delivery crates sent down from the technical unit, verifying barcode accession numbers in Koha and attaching "
        "protective plastic covers to books, before arranging fresh fiction and non-fiction titles on display stands near the main entrance to attract visiting readers. "'''

old_snip_learn = '''        "active listening habits, whilst testing the Luna Dashboard prototype demonstrated how live circulation figures help supervisors make better daily planning decisions. "'''

new_snip_learn = '''        "active listening habits, whilst curating fresh book displays demonstrated how attractive presentations encourage readers to explore new knowledge. "'''

if old_snip_p2 in snip_text:
    snip_text = snip_text.replace(old_snip_p2, new_snip_p2)
    print("Updated Week 3 paragraph 2 in consistent_s32_snippets.py")
else:
    print("Warning: old_snip_p2 not found")

if old_snip_learn in snip_text:
    snip_text = snip_text.replace(old_snip_learn, new_snip_learn)
    print("Updated Week 3 learning in consistent_s32_snippets.py")
else:
    print("Warning: old_snip_learn not found")

p_snip.write_text(snip_text, encoding="utf-8")

# 2. Update scripts/build_and_audit_senior_report.py
p_build = Path("scripts/build_and_audit_senior_report.py")
build_text = p_build.read_text(encoding="utf-8")

# Remove "Luna Dashboard",
build_text = build_text.replace('    "Luna Dashboard",\n', '')

# Remove Puan Siti Hajar from Acknowledgement
old_ack = 'Puan Manja binti Awang and Encik Muhammad Hazwanuddin bin Abdul Halem (Bahagian Rangkaian Perpustakaan), and Puan Siti Hajar (Unit Rujukan).'
new_ack = 'and Puan Manja binti Awang and Encik Muhammad Hazwanuddin bin Abdul Halem (Bahagian Rangkaian Perpustakaan).'
if old_ack in build_text:
    build_text = build_text.replace(old_ack, new_ack)
    print("Updated Acknowledgement in build script")
else:
    print("Warning: old_ack not found")

# Update Table 4 (Encik Hairul Fikri role)
old_t4_hairul = '["Encik Hairul Fikri bin Omar", "Penolong Pegawai Teknologi Maklumat, Gred FA6 (TBK1), Bahagian Teknologi Maklumat", "Mentor for Hardware Maintenance, Luna Dashboard & Cabling (Week 2, Week 3)"],'
new_t4_hairul = '["Encik Hairul Fikri bin Omar", "Penolong Pegawai Teknologi Maklumat, Gred FA6 (TBK1), Bahagian Teknologi Maklumat", "Mentor for Hardware Maintenance & Structured Cabling (Week 2)"],'
if old_t4_hairul in build_text:
    build_text = build_text.replace(old_t4_hairul, new_t4_hairul)
    print("Updated Table 4 in build script")
else:
    print("Warning: old_t4_hairul not found")

# Update Table 5 (Luna Dashboard)
old_t5 = 'prototyping Luna Dashboard, weekend counter shifts.'
new_t5 = 'curating fresh entrance displays, weekend counter shifts.'
if old_t5 in build_text:
    build_text = build_text.replace(old_t5, new_t5)
    print("Updated Table 5 in build script")
else:
    print("Warning: old_t5 not found")

# Update Table B.1 (Puan Siti Hajar)
old_tb1 = '"Puan Siti Hajar & Puan Norma Binti Abdullah @ Omar<br>[Verified & Endorsed]"'
new_tb1 = '"Puan Nuraisyah Hajjar binti Ismail & Puan Norma Binti Abdullah @ Omar<br>[Verified & Endorsed]"'
if old_tb1 in build_text:
    build_text = build_text.replace(old_tb1, new_tb1)
    print("Updated Table B.1 in build script")
else:
    print("Warning: old_tb1 not found")

p_build.write_text(build_text, encoding="utf-8")
print("Saved scripts/build_and_audit_senior_report.py.")
