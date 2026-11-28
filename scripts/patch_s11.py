import re

with open('scripts/build_and_audit_senior_report.py', 'r', encoding='utf-8') as f:
    text = f.read()

text = re.sub(r'at the main HQ building of "\s*"Penang Public Library Corporation \(PPAPP\)', 'at the main HQ building of PPAPP', text)

with open('scripts/build_and_audit_senior_report.py', 'w', encoding='utf-8') as f:
    f.write(text)

print("Updated Section 1.1 successfully.")
