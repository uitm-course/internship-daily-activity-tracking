"""
scripts/test_markdown_to_docx.py
================================
Tests parsing report/IML310-INTERN-REPORT.md directly into docx
using the exact senior exemplar styles.
"""

import re
import copy
from pathlib import Path
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

import sys
sys.path.insert(0, ".")
from scripts.report.build_senior_exemplar_report import (
    REPO_ROOT, TEMPLATE_PATH,
    set_run_font, set_para_format, add_body_p,
    add_heading_1, add_heading_2, add_heading_3,
    add_page_break, add_centered_image, add_figure_caption,
    add_table_title, populate_and_style_table, style_table,
    build_section_0, build_section_1
)

OUTPUT_TEST = REPO_ROOT / "report" / "IML310-INTERN-REPORT-TEST.docx"

def parse_and_render_markdown_body(doc, md_text, base_dir):
    # Find start of Chapter 1
    ch1_pos = md_text.find("# 1.0 INTRODUCTION")
    if ch1_pos == -1:
        raise ValueError("Could not find '# 1.0 INTRODUCTION' in markdown!")
    
    body_md = md_text[ch1_pos:]
    
    # Split into sections by major headings or paragraphs
    # We iterate line by line with a small state machine
    lines = body_md.splitlines()
    i = 0
    n = len(lines)
    
    table_regex = re.compile(r"^### Table (\d+): (.+)$")
    img_regex = re.compile(r"^!\[Figure (\d+): ([^\]]+)\]\(([^)]+)\)$")
    cap_regex = re.compile(r"^\*Figure (\d+): (.+)\*$")
    
    while i < n:
        line = lines[i].strip()
        if not line:
            i += 1
            continue
            
        # Major chapter break (# 1.0, # 2.0, # 3.0, etc.)
        if line.startswith("# ") and not line.startswith("### "):
            title = line[2:].strip()
            # Add page break before all major chapters and appendices
            add_page_break(doc)
            add_heading_1(doc, title)
            i += 1
            continue
            
        if line.startswith("## "):
            title = line[3:].strip()
            add_heading_2(doc, title)
            i += 1
            continue
            
        # Check Table
        tbl_m = table_regex.match(line)
        if tbl_m:
            tbl_num = int(tbl_m.group(1))
            tbl_title = tbl_m.group(2).strip()
            add_table_title(doc, tbl_num, tbl_title)
            i += 1
            # Gather table lines
            tbl_lines = []
            while i < n and (lines[i].strip().startswith("|") or not lines[i].strip()):
                if lines[i].strip().startswith("|"):
                    tbl_lines.append(lines[i].strip())
                i += 1
            # Parse table data
            data = []
            for tl in tbl_lines:
                if re.match(r"^\|[\s\-:]+(\|[\s\-:]+)+\|$", tl):
                    continue
                cells = [c.strip().replace("<br>", "\n") for c in tl.split("|")[1:-1]]
                data.append(cells)
            if data:
                # Column widths based on number of columns
                num_cols = len(data[0])
                widths = None
                if num_cols == 2:
                    widths = [2.2, 4.3]
                elif num_cols == 3:
                    widths = [1.3, 2.3, 2.9]
                elif num_cols == 4:
                    widths = [1.2, 1.8, 1.9, 1.6]
                populate_and_style_table(doc, data, col_widths=widths)
            continue
            
        # Check Image
        img_m = img_regex.match(line)
        if img_m:
            fig_num = int(img_m.group(1))
            fig_title = img_m.group(2).strip()
            img_rel_path = img_m.group(3).strip()
            img_path = (base_dir / img_rel_path).resolve()
            if img_path.exists():
                add_centered_image(doc, img_path, width_inches=5.2)
            else:
                print(f"Warning: Image not found: {img_path}")
            i += 1
            continue
            
        # Check Caption
        cap_m = cap_regex.match(line)
        if cap_m:
            fig_num = int(cap_m.group(1))
            fig_title = cap_m.group(2).strip()
            add_figure_caption(doc, fig_num, fig_title)
            i += 1
            continue
            
        if line.startswith("### "):
            title = line[4:].strip()
            add_heading_3(doc, title)
            i += 1
            continue
            
        if line == "---":
            # Markdown divider / page break
            i += 1
            continue
            
        # Bullet list item
        if line.startswith("- ") or line.startswith("* "):
            bullet_text = "• " + line[2:].strip()
            add_body_p(doc, bullet_text, space_before_pt=0, space_after_pt=3)
            i += 1
            continue
            
        # Normal body paragraph - gather multi-line if any
        para_lines = [line]
        i += 1
        while i < n and lines[i].strip() and not lines[i].strip().startswith(("#", "!", "|", "*Figure", "---", "- ")):
            para_lines.append(lines[i].strip())
            i += 1
        para_text = " ".join(para_lines)
        add_body_p(doc, para_text)

def main():
    print(f"Loading template: {TEMPLATE_PATH.name}...")
    doc = docx.Document(TEMPLATE_PATH)
    body = doc._body._element
    sectPrs = [copy.deepcopy(s) for s in body.xpath('.//w:sectPr')]
    
    for child in list(body):
        body.remove(child)
    body.append(sectPrs[2])
    
    print("Building Section 0 and Section 1...")
    build_section_0(doc, sectPrs[0])
    build_section_1(doc, sectPrs[1])
    
    print("Building Body from report/IML310-INTERN-REPORT.md...")
    md_path = REPO_ROOT / "report" / "IML310-INTERN-REPORT.md"
    md_text = md_path.read_text(encoding="utf-8")
    parse_and_render_markdown_body(doc, md_text, md_path.parent)
    
    print(f"Saving test docx to: {OUTPUT_TEST}...")
    doc.save(str(OUTPUT_TEST))
    print(f"Saved! Size: {OUTPUT_TEST.stat().st_size:,} bytes.")

if __name__ == "__main__":
    main()
