import re

with open('scripts/build_and_audit_senior_report.py', 'r', encoding='utf-8') as f:
    text = f.read()

text = re.sub(r'with TIA-568B "\s*"colour standards', 'for RJ45 network cabling "\n        "colour standards', text)

with open('scripts/build_and_audit_senior_report.py', 'w', encoding='utf-8') as f:
    f.write(text)

print("Cleaned last TIA occurrence.")
