import glob
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]

# 1. Update data/report_chapters/
for f in sorted((REPO_ROOT / 'data' / 'report_chapters').glob('*.md')):
    with open(f, 'r', encoding='utf-8') as fp:
        c = fp.read()
    c_new = re.sub(r'\bHeadquarters\b', 'HQ', c)
    c_new = re.sub(r'\bheadquarters\b', 'HQ', c_new)
    if c_new != c:
        with open(f, 'w', encoding='utf-8') as fp:
            fp.write(c_new)
        print(f'Updated {f.name}')

# 2. Update scripts/report/generate_complete_report_markdown.py
gen_path = REPO_ROOT / 'scripts' / 'report' / 'generate_complete_report_markdown.py'
with open(gen_path, 'r', encoding='utf-8') as fp:
    gen = fp.read()

# Add HQ to abbreviations
if '("HQ",' not in gen:
    gen = gen.replace(
        '("DDC",',
        '("HQ", "Headquarters (The main central library building in Seberang Jaya where the directors and top offices are located)"),\n        ("DDC",'
    )

# Replace headquarters strings
gen = re.sub(r'PPAPP Headquarters', 'PPAPP HQ', gen)
gen = re.sub(r'Headquarters Address', 'HQ Address', gen)
gen = re.sub(r'Headquarters / State Public Library', 'PPAPP HQ (State Public Library)', gen)
gen = re.sub(r'Headquarters Operations', 'HQ Operations', gen)
gen = re.sub(r'headquarters operations', 'HQ operations', gen)
gen = re.sub(r'headquarters building', 'HQ building', gen)
gen = re.sub(r'headquarters and', 'HQ and', gen)
gen = re.sub(r'at headquarters', 'at HQ', gen)
gen = re.sub(r'from headquarters', 'from HQ', gen)
gen = re.sub(r'the headquarters', 'the HQ', gen)
gen = re.sub(r'main headquarters', 'main HQ', gen)

with open(gen_path, 'w', encoding='utf-8') as fp:
    fp.write(gen)
print('Updated generate_complete_report_markdown.py')
