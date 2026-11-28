from pathlib import Path

# 1. Update scripts/build_and_audit_senior_report.py
builder_path = Path('scripts/build_and_audit_senior_report.py')
text = builder_path.read_text(encoding='utf-8')

# Insert PC after OPAC
old_opac = '("OPAC", "Online Public Access Catalogue"),'
new_opac = '''("OPAC", "Online Public Access Catalogue"),
        ("PC", "Personal Computer (Desktop Workstation)"),'''

if old_opac in text:
    text = text.replace(old_opac, new_opac)
    print("Added PC to build_and_audit_senior_report.py")
else:
    print("Warning: old_opac not found in build_and_audit_senior_report.py")

# Insert SLSH after RFID
old_rfid = '("RFID", "Radio-Frequency Identification (Library Security and Tracking)"),'
new_rfid = '''("RFID", "Radio-Frequency Identification (Library Security and Tracking)"),
        ("SLSH", "Sears List of Subject Headings"),'''

if old_rfid in text:
    text = text.replace(old_rfid, new_rfid)
    print("Added SLSH to build_and_audit_senior_report.py")
else:
    print("Warning: old_rfid not found in build_and_audit_senior_report.py")

builder_path.write_text(text, encoding='utf-8')

# 2. Update scripts/report/build_senior_exemplar_report.py
docx_builder_path = Path('scripts/report/build_senior_exemplar_report.py')
dtext = docx_builder_path.read_text(encoding='utf-8')

old_d_opac = '("OPAC", "Online Public Access Catalogue (Public computerized bibliographic search portal)"),'
new_d_opac = '''("OPAC", "Online Public Access Catalogue (Public computerized bibliographic search portal)"),
        ("PC", "Personal Computer (Desktop Workstation)"),'''

if old_d_opac in dtext:
    dtext = dtext.replace(old_d_opac, new_d_opac)
    print("Added PC to build_senior_exemplar_report.py")
else:
    print("Warning: old_d_opac not found in build_senior_exemplar_report.py")

old_d_rfid = '("RFID", "Radio Frequency Identification (Wireless data collection and security technology)"),'
new_d_rfid = '''("RFID", "Radio Frequency Identification (Wireless data collection and security technology)"),
        ("SLSH", "Sears List of Subject Headings (Standardized Subject Cataloguing System)"),'''

if old_d_rfid in dtext:
    dtext = dtext.replace(old_d_rfid, new_d_rfid)
    print("Added SLSH to build_senior_exemplar_report.py")
else:
    print("Warning: old_d_rfid not found in build_senior_exemplar_report.py")

docx_builder_path.write_text(dtext, encoding='utf-8')
print("Successfully updated both builder scripts with PC and SLSH!")
