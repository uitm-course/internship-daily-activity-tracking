import re
from pathlib import Path

builder_path = Path('scripts/build_and_audit_senior_report.py')
text = builder_path.read_text(encoding='utf-8')

# 1. Section 1.1: change to PPAPP
text = text.replace(
    'at the main HQ building of Penang Public Library Corporation (PPAPP) in Seberang Jaya.',
    'at the main HQ building of PPAPP in Seberang Jaya.'
)

# 2. Section 1.2: mention Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP)
old_s12 = 'while working at Penang Public Library for eight full weeks'
new_s12 = 'while working at Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP) for eight full weeks'
if old_s12 in text:
    text = text.replace(old_s12, new_s12)
    print("Updated Section 1.2 to mention Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP)")
else:
    print("Warning: old_s12 not found")

# 3. For all paragraphs after section 1.2: replace Penang Public Library Corporation and Penang Public Library with PPAPP
# Let's find index of section 1.2
s12_idx = text.find('## 1.2 Purpose and Objectives of the Report')
pre_s12 = text[:s12_idx]
post_s12 = text[s12_idx:]

# In post_s12:
# Replace "Penang Public Library Corporation" with "PPAPP"
post_s12 = post_s12.replace('Penang Public Library Corporation', 'PPAPP')

# Replace remaining "Penang Public Library" with "PPAPP" (avoiding Table 1 corporate official name if present)
# Let's see if Table 1 has it:
# ["Official Name", "Perbadanan Perpustakaan Awam Pulau Pinang (Penang Public Library Corporation)"] -> keep official English legal translation in Table 1 if appropriate, or replace
post_s12 = post_s12.replace('Penang Public Library, called PPAPP for short,', 'PPAPP')
post_s12 = post_s12.replace('working at Penang Public Library', 'working at PPAPP')
post_s12 = post_s12.replace('belongs to Penang Public Library', 'belongs to PPAPP')

text = pre_s12 + post_s12

builder_path.write_text(text, encoding='utf-8')
print("Saved updated scripts/build_and_audit_senior_report.py")

# Also update docx builder if needed
docx_builder_path = Path('scripts/report/build_senior_exemplar_report.py')
dtext = docx_builder_path.read_text(encoding='utf-8')
dtext = dtext.replace('belongs to Penang Public Library.', 'belongs to PPAPP.')
dtext = dtext.replace('The highest governing authority of Penang Public Library Corporation is', 'The highest governing authority of PPAPP is')
docx_builder_path.write_text(dtext, encoding='utf-8')
print("Saved updated scripts/report/build_senior_exemplar_report.py")
