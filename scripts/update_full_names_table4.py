from pathlib import Path

builder_path = Path('scripts/build_and_audit_senior_report.py')
text = builder_path.read_text(encoding='utf-8')

# 1. Update Table 4 rows
old_dayah_row = '["Puan Dayah", "Pegawai Promosi, Unit Promosi", "Mentor for Merdeka Outreach & UiTM Permatang Pauh Carnival (Week 5)"]'
new_dayah_row = '["Puan Noor Hidayah binti Yusoff", "Pembantu Pustakawan, Unit Promosi", "Mentor for Merdeka Outreach & UiTM Permatang Pauh Carnival (Week 5)"]'

old_sabrina_row = '["Puan Sabrina", "Pembantu Perpustakaan, Cawangan Daerah Timur Laut (Georgetown)", "Mentor for Heritage Branch Operations (Week 6)"]'
new_sabrina_row = '["Puan Sabrina binti Abdul Rashid", "Penolong Pustakawan, Cawangan Daerah Timur Laut (Georgetown)", "Mentor for Heritage Branch Operations (Week 6)"]'

old_fadly_row = '["Encik Mohd Fadly", "Pegawai Teknologi Maklumat, Bahagian Teknologi Maklumat (BTM)", "Mentor for Server Infrastructure & IT Orientation (Week 2)"]'
new_fadly_row = '["Encik Mohd Fadly bin Mohd Ismail", "Pegawai Teknologi Maklumat, Bahagian Teknologi Maklumat (BTM)", "Mentor for Server Infrastructure & IT Orientation (Week 2)"]'

if old_dayah_row in text:
    text = text.replace(old_dayah_row, new_dayah_row)
    print("Replaced Puan Dayah row in Table 4.")
else:
    print("Warning: old_dayah_row not found!")

if old_sabrina_row in text:
    text = text.replace(old_sabrina_row, new_sabrina_row)
    print("Replaced Puan Sabrina row in Table 4.")
else:
    print("Warning: old_sabrina_row not found!")

if old_fadly_row in text:
    text = text.replace(old_fadly_row, new_fadly_row)
    print("Replaced Encik Mohd Fadly row in Table 4.")
else:
    print("Warning: old_fadly_row not found!")

# 2. Also update occurrences in body narrative
old_dayah_narrative = 'Promotional Officer Puan Dayah'
new_dayah_narrative = 'Promotional Officer Puan Noor Hidayah binti Yusoff'
if old_dayah_narrative in text:
    text = text.replace(old_dayah_narrative, new_dayah_narrative)
    print("Replaced Puan Dayah in body narrative.")

old_sabrina_narrative = 'assisting Puan Sabrina at Perpustakaan Cawangan Daerah Timur Laut'
new_sabrina_narrative = 'assisting Puan Sabrina binti Abdul Rashid at Perpustakaan Cawangan Daerah Timur Laut'
if old_sabrina_narrative in text:
    text = text.replace(old_sabrina_narrative, new_sabrina_narrative)
    print("Replaced Puan Sabrina in body narrative.")

builder_path.write_text(text, encoding='utf-8')
print("Finished updating full names in scripts/build_and_audit_senior_report.py")
