from pathlib import Path

# 1. Update scripts/build_and_audit_senior_report.py
builder_path = Path('scripts/build_and_audit_senior_report.py')
text = builder_path.read_text(encoding='utf-8')

old_str = 'PPAPP, called PPAPP for short,'
new_str = 'Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP)'

if old_str in text:
    text = text.replace(old_str, new_str)
    print("Replaced in scripts/build_and_audit_senior_report.py")
else:
    print("Warning: old_str not found in scripts/build_and_audit_senior_report.py")

builder_path.write_text(text, encoding='utf-8')

# 2. Update scripts/report/build_senior_exemplar_report.py
docx_builder_path = Path('scripts/report/build_senior_exemplar_report.py')
dtext = docx_builder_path.read_text(encoding='utf-8')

if old_str in dtext:
    dtext = dtext.replace(old_str, new_str)
    print("Replaced in scripts/report/build_senior_exemplar_report.py")

docx_builder_path.write_text(dtext, encoding='utf-8')
print("Successfully updated scripts.")
