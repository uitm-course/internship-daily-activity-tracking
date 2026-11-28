import re
from pathlib import Path

# 1. Update scripts/build_and_audit_senior_report.py
builder_path = Path('scripts/build_and_audit_senior_report.py')
text = builder_path.read_text(encoding='utf-8')

text = text.replace('UiTM college library', 'UiTM university library')
text = text.replace('college library lessons', 'university library lessons')

builder_path.write_text(text, encoding='utf-8')
print("Updated scripts/build_and_audit_senior_report.py")

# 2. Update scripts/report/build_senior_exemplar_report.py
docx_builder_path = Path('scripts/report/build_senior_exemplar_report.py')
dtext = docx_builder_path.read_text(encoding='utf-8')

dtext = dtext.replace('UiTM college library', 'UiTM university library')
dtext = dtext.replace('college library lessons', 'university library lessons')

docx_builder_path.write_text(dtext, encoding='utf-8')
print("Updated scripts/report/build_senior_exemplar_report.py")
