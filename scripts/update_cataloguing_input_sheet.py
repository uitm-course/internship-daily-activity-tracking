from pathlib import Path

p = Path('scripts/build_and_audit_senior_report.py')
text = p.read_text(encoding='utf-8')

old_str = 'recording quality data on the green Helaian Input Pengkatalogan (Form BPPK.BRG.01/5).'
new_str = 'recording quality data on the Cataloguing Input Sheet (Form BPPK.BRG.01/5).'

if old_str in text:
    text = text.replace(old_str, new_str)
    p.write_text(text, encoding='utf-8')
    print("Successfully replaced green Helaian Input Pengkatalogan with Cataloguing Input Sheet.")
else:
    print("Error: old_str not found in scripts/build_and_audit_senior_report.py!")
    exit(1)
