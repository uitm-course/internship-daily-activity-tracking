import re
from pathlib import Path

# 1. Update scripts/build_and_audit_senior_report.py
builder_path = Path('scripts/build_and_audit_senior_report.py')
text = builder_path.read_text(encoding='utf-8')

# Replace em dashes in TOC and Headings
text = text.replace(' — ', ' - ')
# Replace em dashes in Table C.1
text = text.replace('Southeast Asia—History', 'Southeast Asia - History')
text = text.replace('Architecture—Malaysia—Penang', 'Architecture - Malaysia - Penang')
text = text.replace('Computer science—Examinations', 'Computer science - Examinations')

builder_path.write_text(text, encoding='utf-8')
print("Updated scripts/build_and_audit_senior_report.py")

# 2. Update scripts/report/build_senior_exemplar_report.py
docx_builder_path = Path('scripts/report/build_senior_exemplar_report.py')
dtext = docx_builder_path.read_text(encoding='utf-8')

dtext = dtext.replace(' — ', ' - ')
dtext = dtext.replace('—', ' - ')

docx_builder_path.write_text(dtext, encoding='utf-8')
print("Updated scripts/report/build_senior_exemplar_report.py")
