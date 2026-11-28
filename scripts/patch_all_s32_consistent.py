import sys
from pathlib import Path

sys.path.insert(0, str(Path(".").resolve()))

p = Path("scripts/build_and_audit_senior_report.py")
text = p.read_text(encoding="utf-8")

# Import the section snippets
from scripts.consistent_s32_snippets import (
    SECTION_321,
    SECTION_322,
    SECTION_323,
    SECTION_324,
    SECTION_325,
    SECTION_326,
    SECTION_327,
    SECTION_328
)

full_new_s32 = f"""{SECTION_321}

{SECTION_322}

{SECTION_323}

{SECTION_324}

{SECTION_325}

{SECTION_326}

{SECTION_327}

{SECTION_328}"""

# Find start of 3.2.1 and end of 3.2.8 in text
start_marker = "    # 3.2.1 Week 1"
end_marker = '    md.append("## 3.3 Skills, Knowledge, and Competencies Applied or Developed\\n")'

start_pos = text.find(start_marker)
end_pos = text.find(end_marker)

if start_pos == -1 or end_pos == -1:
    print(f"Error finding markers: start_pos={start_pos}, end_pos={end_pos}")
    exit(1)

text_before = text[:start_pos]
text_after = text[end_pos:]

new_text = text_before + full_new_s32 + "\n\n" + text_after
p.write_text(new_text, encoding="utf-8")
print("Successfully replaced Section 3.2 in build_and_audit_senior_report.py!")
