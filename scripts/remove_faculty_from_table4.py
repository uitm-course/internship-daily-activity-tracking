from pathlib import Path
import re

# 1. Update scripts/build_and_audit_senior_report.py
builder_path = Path('scripts/build_and_audit_senior_report.py')
text = builder_path.read_text(encoding='utf-8')

# Remove lines for Dr. Noryana and Puan Anis Faradella from t4_rows
old_t4_end = '''        ["Puan Sabrina", "Pembantu Perpustakaan, Cawangan Daerah Timur Laut (Georgetown)", "Mentor for Heritage Branch Operations (Week 6)"],
        ["Dr. Noryana binti Ahmad Khusaini", "Pensyarah Kanan, KPPIM UiTM Cawangan Kedah", "Faculty Supervisor (Academic Assessment & Supervision)"],
        ["Puan Anis Faradella binti Abdul Malik", "Pensyarah, KPPIM UiTM Cawangan Kedah", "Faculty Industrial Training Coordinator"]
    ]'''

new_t4_end = '''        ["Puan Sabrina", "Pembantu Perpustakaan, Cawangan Daerah Timur Laut (Georgetown)", "Mentor for Heritage Branch Operations (Week 6)"]
    ]'''

if old_t4_end in text:
    text = text.replace(old_t4_end, new_t4_end)
    builder_path.write_text(text, encoding='utf-8')
    print("Successfully removed faculty members from scripts/build_and_audit_senior_report.py")
else:
    print("Error: old_t4_end not matched in scripts/build_and_audit_senior_report.py!")
    exit(1)

# 2. Update scripts/report/build_senior_exemplar_report.py
docx_builder_path = Path('scripts/report/build_senior_exemplar_report.py')
docx_text = docx_builder_path.read_text(encoding='utf-8')

old_legacy_t4 = '''        ("Branch Library Officers", "Pembantu Pustakawan, Gred S1, Bahagian Rangkaian", "Mentors for Regional Branch Operations and Community Outreach"),
        ("Dr. Noryana binti Ahmad Khusaini", "Penyelia Fakulti (Faculty Supervisor), KPPIM UiTM", "Academic supervisor; provided curriculum governance, progress monitoring, and final report evaluation."),
        ("Puan Anis Faradella binti Abdul Malik", "Koordinator Latihan Industri, KPPIM UiTM", "Faculty placement coordinator; oversaw placement documentation, ethics compliance, and coursework moderation.")
    ]'''

new_legacy_t4 = '''        ("Branch Library Officers", "Pembantu Pustakawan, Gred S1, Bahagian Rangkaian", "Mentors for Regional Branch Operations and Community Outreach")
    ]'''

if old_legacy_t4 in docx_text:
    docx_text = docx_text.replace(old_legacy_t4, new_legacy_t4)
    docx_builder_path.write_text(docx_text, encoding='utf-8')
    print("Successfully removed faculty members from scripts/report/build_senior_exemplar_report.py")
else:
    print("Warning: old_legacy_t4 not found in docx builder, skipping legacy update.")
