with open('scripts/build_and_audit_senior_report.py', 'r', encoding='utf-8') as f:
    text = f.read()

text = text.replace('        md.append("---\\n")\n\n    # Table of Contents', '    md.append("---\\n")\n\n    # Table of Contents')

with open('scripts/build_and_audit_senior_report.py', 'w', encoding='utf-8') as f:
    f.write(text)

print("Indentation fixed.")
