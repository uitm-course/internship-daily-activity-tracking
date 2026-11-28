from pathlib import Path
import re

REPO_ROOT = Path(__file__).resolve().parents[1]

# 1. Update data/report_chapters/chapter-1-introduction.md
ch1_path = REPO_ROOT / 'data' / 'report_chapters' / 'chapter-1-introduction.md'
with open(ch1_path, 'r', encoding='utf-8') as f:
    ch1 = f.read()

ch1 = ch1.replace(
    'locating historical papers in the Malaysiana room.',
    'guiding readers to useful reference materials.'
)
with open(ch1_path, 'w', encoding='utf-8') as f:
    f.write(ch1)
print("Updated chapter-1-introduction.md")

# 2. Update data/report_chapters/chapter-3-training-activities.md
ch3_path = REPO_ROOT / 'data' / 'report_chapters' / 'chapter-3-training-activities.md'
with open(ch3_path, 'r', encoding='utf-8') as f:
    ch3 = f.read()

ch3 = ch3.replace(
    'guiding patrons through specialized Malaysiana archives and retrieving government gazettes.',
    'guiding patrons through reference books and retrieving government gazettes.'
)
with open(ch3_path, 'w', encoding='utf-8') as f:
    f.write(ch3)
print("Updated chapter-3-training-activities.md")

# 3. Update scripts/report/generate_complete_report_markdown.py
gen_path = REPO_ROOT / 'scripts' / 'report' / 'generate_complete_report_markdown.py'
with open(gen_path, 'r', encoding='utf-8') as f:
    gen = f.read()

# Update Acknowledgements
gen = gen.replace(
    'local history research in the Malaysiana archive room.',
    'reference advisory at the customer service desk.'
)

# Add translations in english_translate_data
archive_cleanups = '''
    # 6. Remove all references to Malaysiana archive / archive room
    if 't_rot_data' in data_vars:
        data_vars['t_rot_data'] = [
            (row[0], row[1], row[2].replace('assisting academic researchers in the closed Malaysiana archive;', 'assisting academic researchers at the Level 2 Reference Desk;'))
            for row in data_vars['t_rot_data']
        ]
    if 't_lo_data' in data_vars:
        data_vars['t_lo_data'] = [
            (row[0], row[1].replace('retrieving rare historical materials from the closed Malaysiana archive;', 'retrieving specialized reference publications and government gazettes;'), row[2])
            for row in data_vars['t_lo_data']
        ]
    if 't_comp_data' in data_vars:
        data_vars['t_comp_data'] = [
            (row[0], row[1], row[2].replace('Preservation of local state heritage in the Malaysiana archive, state government gazettes, historical colonial newspapers, and community oral', 'Preservation of local state heritage, state government publications, historical local newspapers and community literacy collections'))
            for row in data_vars['t_comp_data']
        ]
    if 't_e_data' in data_vars:
        data_vars['t_e_data'] = [
            (row[0], row[1].replace('Malaysiana Local History Archive and Study Hall.', 'Reference Section and Study Hall.'))
            for row in data_vars['t_e_data']
        ]
'''

idx = gen.find('return data_vars')
gen = gen[:idx] + archive_cleanups + gen[idx:]

with open(gen_path, 'w', encoding='utf-8') as f:
    f.write(gen)
print("Updated generate_complete_report_markdown.py")
