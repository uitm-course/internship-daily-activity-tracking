import re
from pathlib import Path

builder_path = Path('scripts/build_and_audit_senior_report.py')
text = builder_path.read_text(encoding='utf-8')

old_func = '''def make_md_table(rows):
    if not rows:
        return ""
    col_count = len(rows[0])
    lines = []
    header = "| " + " | ".join(str(c).replace("\\n", "<br>") for c in rows[0]) + " |"
    sep = "| " + " | ".join(["---"] * col_count) + " |"
    lines.append(header)
    lines.append(sep)
    for r in rows[1:]:
        row_str = "| " + " | ".join(str(c).replace("\\n", "<br>") for c in r) + " |"
        lines.append(row_str)
    return "\\n".join(lines)'''

new_func = '''def clean_table_cell(cell):
    c = str(cell).replace("\\n", "<br>")
    # Clean time patterns like 05:53 AM -> 5.53 AM, 08:30 -> 8.30
    c = re.sub(r'(\\d{1,2}):(\\d{2})\\s*(AM|PM)', r'\\1.\\2 \\3', c)
    c = re.sub(r'(\\d{1,2}):(\\d{2})', r'\\1.\\2', c)
    # Clean ratios like 45:35:10:10 -> 45/35/10/10
    c = c.replace('45:35:10:10', '45/35/10/10')
    # Replace semicolons with commas
    c = c.replace(';', ',')
    # Replace colons outside URLs
    parts = re.split(r'(https?://\\S+)', c)
    cleaned_parts = []
    for p in parts:
        if p.startswith('http://') or p.startswith('https://'):
            cleaned_parts.append(p)
        else:
            p_clean = re.sub(r'\\s*:\\s*', ' - ', p)
            p_clean = p_clean.replace(':', ' - ')
            cleaned_parts.append(p_clean)
    return ''.join(cleaned_parts)

def make_md_table(rows):
    if not rows:
        return ""
    col_count = len(rows[0])
    lines = []
    header = "| " + " | ".join(clean_table_cell(c) for c in rows[0]) + " |"
    sep = "| " + " | ".join(["---"] * col_count) + " |"
    lines.append(header)
    lines.append(sep)
    for r in rows[1:]:
        row_str = "| " + " | ".join(clean_table_cell(c) for c in r) + " |"
        lines.append(row_str)
    return "\\n".join(lines)'''

if old_func in text:
    text = text.replace(old_func, new_func)
    print("Replaced make_md_table with cell cleaning function.")
else:
    print("Error: old_func not found!")
    exit(1)

builder_path.write_text(text, encoding='utf-8')
print("Saved scripts/build_and_audit_senior_report.py successfully.")
