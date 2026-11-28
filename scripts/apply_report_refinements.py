import re
from pathlib import Path

# =========================================================================
# 1. Update scripts/build_and_audit_senior_report.py
# =========================================================================
builder_path = Path('scripts/build_and_audit_senior_report.py')
text = builder_path.read_text(encoding='utf-8')

# A. Remove Keywords line
old_kw = 'md.append("**Keywords:** *Library Fieldworks, IML310, PPAPP, Koha ILS, MARC21, Public Librarianship, Virtual Tour 360, UiTM Kedah.*  \\n")\n'
if old_kw in text:
    text = text.replace(old_kw, '')
    print("Removed Keywords line from builder script.")
else:
    # Try more flexible regex if exact string differs slightly
    text = re.sub(r'md\.append\("\*\*Keywords:\*\*.*?\n"\)\n?', '', text)
    print("Removed Keywords line via regex.")

# B. Remove T568B from abbreviations list
old_abbr = '("T568B", "TIA/EIA-568-B Commercial Building Telecommunications Cabling Standard"),\n'
if old_abbr in text:
    text = text.replace(old_abbr, '')
    print("Removed T568B from abbreviations in builder script.")
else:
    text = re.sub(r'\s*\("T568B",\s*"[^"]*"\),\n?', '\n', text)
    print("Removed T568B from abbreviations via regex.")

# C. Rewrite Abstract second paragraph to remove colons, semicolons, and TIA/EIA-568B
old_abs_p2 = (
    'md.append(\n'
    '        "The report systematically details hands-on competencies acquired across four operating divisions: copy cataloguing and physical end-processing "\n'
    '        "in Koha ILS using MARC21 and Dewey Decimal Classification (DDC); computer hardware diagnostics, disk imaging, and TIA/EIA-568B RJ45 network cabling "\n'
    '        "in the Information Technology Division; frontline circulation counter workflows adhering to strict Client Charter KPIs; reference advisory "\n'
    '        "in the Malaysiana heritage collection; rural reading deployments via mobile buses; and the leadership of a value-added special project creating "\n'
    '        "an interactive 360-degree virtual tour of the PPAPP branch network. Critical comparative reflections evaluate differences between academic "\n'
    '        "and public library paradigms, culminating in actionable recommendations for university laboratory simulation and statutory library modernisation.\\n"\n'
    '    )'
)

new_abs_p2 = (
    'md.append(\n'
    '        "The report systematically details practical competencies acquired across four operating divisions. Trainees were executing copy cataloguing and physical "\n'
    '        "end-processing in Koha ILS using MARC21 and Dewey Decimal Classification. In the Information Technology Division, duties included computer hardware "\n'
    '        "diagnostics, disk imaging and RJ45 network cabling. Trainees also managed frontline circulation counter workflows adhering to strict Client Charter service "\n'
    '        "standards and provided reference advisory in the Malaysiana heritage collection. Furthermore, field deployments included rural reading outreach via mobile "\n'
    '        "buses and the leadership of a special project creating an interactive 360-degree virtual tour of the PPAPP branch network. Critical comparative reflections "\n'
    '        "evaluate differences between academic and public library paradigms, culminating in actionable recommendations for university laboratory simulation and "\n'
    '        "statutory library modernisation.\\n"\n'
    '    )'
)

if old_abs_p2 in text:
    text = text.replace(old_abs_p2, new_abs_p2)
    print("Replaced Abstract second paragraph with colon/semicolon-free version.")
else:
    print("Warning: old_abs_p2 exact match not found, checking...")

# D. Declaration title without colon
old_dec = 'titled **IML310: Library Fieldworks - Industrial Training Final Report**'
new_dec = 'titled **IML310 - Library Fieldworks - Industrial Training Final Report**'
text = text.replace(old_dec, new_dec)

# E. Global replacements for TIA and 568B
replacements = [
    ("ANSI/TIA-568B RJ45 network cabling and crimping", "RJ45 network cabling and crimping"),
    ("ANSI/TIA-568B RJ45 network cabling and Fluke continuity testing", "RJ45 network cabling and Fluke continuity testing"),
    ("Mentor for TIA-568B Cabling & Switch Port Auditing", "Mentor for RJ45 Network Cabling and Switch Port Auditing"),
    ("arranging eight copper wires in ANSI/TIA-568B order, crimping RJ45 plugs using ratcheting crimpers", "arranging eight copper wires for RJ45 network cabling, crimping RJ45 plugs using ratcheting crimpers"),
    ("ANSI/TIA-568B RJ45 cabling and testing", "RJ45 network cabling and testing"),
    ("building thirty network patch cables with TIA-568B colour standards was showing me that", "building thirty patch cables for RJ45 network cabling was showing me that"),
    ("crimping network cables using TIA-568B standards and assembling interactive", "crimping cables for RJ45 network cabling and assembling interactive"),
    ("TIA/EIA-568B RJ45 network cabling", "RJ45 network cabling"),
    ("Cat6 RJ45 T568B cabling", "Cat6 RJ45 network cabling"),
    ("TIA/EIA-568B", "RJ45 network cabling"),
    ("ANSI/TIA-568B", "RJ45 network cabling"),
]

for old_s, new_s in replacements:
    if old_s in text:
        text = text.replace(old_s, new_s)
        print(f"Replaced '{old_s}' -> '{new_s}'")

builder_path.write_text(text, encoding='utf-8')
print("Saved updated scripts/build_and_audit_senior_report.py.")

# =========================================================================
# 2. Update scripts/report/build_senior_exemplar_report.py
# =========================================================================
docx_builder_path = Path('scripts/report/build_senior_exemplar_report.py')
dtext = docx_builder_path.read_text(encoding='utf-8')

d_replacements = [
    ("T568B network cabling", "RJ45 network cabling"),
    ("pemasangan kabel rangkaian T568B", "pemasangan kabel rangkaian RJ45"),
    ("TIA/EIA-568B RJ45 network cabling", "RJ45 network cabling"),
    ("network cabling (TIA/EIA-568B)", "RJ45 network cabling"),
    ("TIA/EIA-568B Cat6 RJ45 cables", "Cat6 RJ45 network cables"),
    ("Cat6 TIA/EIA-568B network cable drops", "Cat6 RJ45 network cable drops"),
    ("TIA/EIA-568B colour sequence", "RJ45 network cabling colour sequence"),
    ("TIA/EIA-568B", "RJ45 network cabling"),
    ("T568B", "RJ45 network cabling"),
]

for old_s, new_s in d_replacements:
    if old_s in dtext:
        dtext = dtext.replace(old_s, new_s)
        print(f"Docx builder: Replaced '{old_s}' -> '{new_s}'")

docx_builder_path.write_text(dtext, encoding='utf-8')
print("Saved updated scripts/report/build_senior_exemplar_report.py.")
