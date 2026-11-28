# -*- coding: utf-8 -*-
"""
Script: update_simple_logbook.py
Purpose: Rewrites Muhamad Nasrul's entire 38-day IML310 Logbook into simple, brief language
         that even a 10-year-old child can easily understand, while preserving proper library
         terms, authentic internship facts, and strict punctuation/formatting guardrails.
Outputs:
1. 38 individual daily markdown files in logbooks/week-01 to week-08
2. logbooks/IML310-Physical-Booklet-Condensed-Guide.md (12-page condensed handwriting guide)
3. logbooks/IML310-Complete-Logbook-Muhamad-Nasrul.md (complete master logbook)
4. logbooks/IML310-Complete-Logbook-Muhamad-Nasrul.docx (complete Word document)
"""

import os
import re
import sys
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

# ==============================================================================
# DATASET: 38 WORKING DAYS (SIMPLE & BRIEF 10-YEAR-OLD COMPREHENSIBLE REWRITE)
# ==============================================================================

from humanize_all_logbooks import DAYS_DATA as DAYS

# ==============================================================================
# INVARIANT VERIFICATION
# ==============================================================================

def verify_invariants():
    print("Verifying style and punctuation invariants across all 38 entries...")
    banned_words = [
        "vital", "pivotal", "crucial", "paramount", "comprehensive", "multifaceted",
        "holistic", "seamless", "unprecedented", "groundbreaking", "meticulous",
        "quintessential", "delve", "underscore", "foster", "streamline", "facilitate",
        "empower", "harness", "spearhead", "rich tapestry", "beacon of", "cornerstone of",
        "testament to", "ever-evolving landscape", "dynamic landscape"
    ]
    
    errors = []
    for day in DAYS:
        d_num = day["day_num"]
        text = day["nature_of_work"]
        cond = day["condensed_work"]
        
        # Check both full and condensed texts
        for label, t in [("nature_of_work", text), ("condensed_work", cond)]:
            # 1. No colons inside paragraphs (allow 'http://' or 'https://' only)
            # Remove URLs first
            t_no_url = re.sub(r'https?://[^\s]+', '', t)
            # Find any colons
            colons = re.findall(r'.{0,15}:.{0,15}', t_no_url)
            if colons:
                errors.append(f"Day {d_num} ({label}) has colon: {colons}")
                
            # 2. No semicolons
            if ';' in t:
                errors.append(f"Day {d_num} ({label}) has semicolon: {t}")
                
            # 3. No square brackets
            if '[' in t or ']' in t:
                errors.append(f"Day {d_num} ({label}) has square bracket: {t}")
                
            # 4. No em dashes or en dashes
            if '—' in t or '–' in t:
                errors.append(f"Day {d_num} ({label}) has em/en dash: {t}")
                
            # 5. No Oxford comma (check ', and ' or ', or ')
            if ', and ' in t or ', or ' in t:
                errors.append(f"Day {d_num} ({label}) has Oxford comma: {re.findall(r'.{0,10}(?:, and|, or).{0,10}', t)}")
                
            # 6. Check banned words
            for bw in banned_words:
                if re.search(r'\b' + re.escape(bw) + r'\b', t, re.IGNORECASE):
                    errors.append(f"Day {d_num} ({label}) contains banned word '{bw}'")
                    
    if errors:
        print(f"FAILED: Found {len(errors)} invariant violations:")
        for e in errors:
            print(f"  - {e}")
        return False
    else:
        print("SUCCESS: All 38 entries passed 100% of punctuation, style and vocabulary invariants!")
        return True

# ==============================================================================
# FILE UPDATERS
# ==============================================================================

def update_individual_day_files(base_dir="logbooks"):
    """Updates all 38 individual markdown files in logbooks/week-01 to week-08."""
    print(f"\nUpdating 38 individual daily log markdown files in {base_dir}...")
    
    for day in DAYS:
        w_num = day["week_num"]
        iso_d = day["iso_date"]
        d_name = day["day_name"].lower()
        week_folder = f"week-{w_num:02d}"
        file_name = f"{iso_d}-{d_name}.md"
        file_path = os.path.join(base_dir, week_folder, file_name)
        
        if not os.path.exists(file_path):
            print(f"Warning: File not found {file_path}")
            continue
            
        with open(file_path, "r", encoding="utf-8") as f:
            old_content = f.read()
            
        # Parse existing header and trailing sections
        # Preserve existing metadata headers and any Media/Detailed Breakdown sections
        # Replace the 3-column table row
        
        # Format nature_of_work for markdown table (newlines to <br><br>)
        formatted_work = day["nature_of_work"].replace("\n\n", "<br><br>").replace("\n", " ")
        
        # Check if file has detailed breakdown
        has_breakdown = "## Detailed Breakdown" in old_content
        has_media = "## Media & Document Evidence Mapping" in old_content
        
        lines = []
        lines.append(f"# Daily Logbook: Day {day['day_num']} ({day['day_name']})")
        lines.append(f"**Date:** {day['date_str']} | **Week:** Week {day['week_num']} of 8 | **Day:** Day {day['day_num']} of 38")
        lines.append(f"**Department:** {day['department']}")
        lines.append(f"**Location:** {day['location']}")
        lines.append(f"**Supervising Officer(s):** {day['supervisors']}")
        lines.append(f"**Clock-In:** {day['clock_in']} | **Clock-Out:** {day['clock_out']}\n")
        lines.append("---\n")
        lines.append("## Log Entry (UiTM 3-Column Physical Logbook Format)\n")
        lines.append("| DATE | EXACT NATURE OF WORK DONE | SUPERVISORS REMARKS |")
        lines.append("| :--- | :--- | :--- |")
        lines.append(f"| **{day['date_str']}**<br>*{day['day_name']}* | {formatted_work} | **Verified & Signed**<br>*{day['supervisors'].split(',')[0]}*<br>PPAPP Official Chop |")
        lines.append("\n---\n")
        
        if has_breakdown or not has_media:
            lines.append("## Detailed Breakdown (Digital Operational Record)\n")
            lines.append("### Activities Performed:")
            for act in day["activities"]:
                lines.append(f"- {act}")
            lines.append(f"\n### Systems, Tools & Standards Used:\n- {day['systems_tools']}")
            lines.append(f"\n### IM144 Coursework Applied:\n- {day['coursework']}")
            lines.append(f"\n### Constructive Comments & Professional Reflection:\n- {day['reflection']}")
        
        if has_media:
            # Extract old media mapping block
            m_media = re.search(r'(## Media & Document Evidence Mapping.*)', old_content, re.DOTALL)
            if m_media:
                lines.append(f"\n{m_media.group(1).strip()}")
                
        with open(file_path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines).strip() + "\n")
            
    print(f"Successfully updated all 38 individual markdown files.")

def update_condensed_guide(output_path="logbooks/IML310-Physical-Booklet-Condensed-Guide.md"):
    """Updates the 12-page condensed handwriting guide."""
    print(f"\nUpdating condensed handwriting guide: {output_path}...")
    
    # Page layout mapping across the 12 physical pages (Pages 4 to 15)
    page_allocations = [
        (4, [1, 2, 3], "Week 1"),
        (5, [4, 5, 6], "Week 1 & Week 2"),
        (6, [7, 8, 9], "Week 2"),
        (7, [10, 11, 12, 13], "Week 2 & Week 3"),
        (8, [14, 15, 16], "Week 3"),
        (9, [17, 18, 19], "Week 4"),
        (10, [20, 21], "Week 4"),
        (11, [22, 23, 24], "Week 5"),
        (12, [25, 26, 27], "Week 5 & Week 6"),
        (13, [28, 29, 30], "Week 6"),
        (14, [31, 32, 33, 34], "Week 7"),
        (15, [35, 36, 37, 38], "Week 7 & Week 8")
    ]
    
    lines = []
    lines.append("# IML310 Physical Logbook Booklet - 12-Page Condensed Handwriting Guide\n")
    lines.append("**Student Name:** Muhamad Nasrul Bin Hussain (Student ID: 2024620964)  ")
    lines.append("**Host Institution:** Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP)  ")
    lines.append("**Placement Period:** 27 July 2026 - 18 September 2026 (8 Weeks / 38 Working Days)  ")
    lines.append("**Course:** IML310 - Library Fieldworks | Faculty Supervisor: Puan Anis Faradella / Dr. Noryana  \n")
    lines.append("---\n")
    lines.append("> **Purpose of this Guide:**  ")
    lines.append("> The official physical UiTM Practical Training Log Book is a 15-page booklet.  ")
    lines.append("> - **Page 3:** Student Information Form  ")
    lines.append("> - **Pages 4 to 15 (12 Pages):** 3-Column Daily Log Tables (`DATE` | `EXACT NATURE OF WORK DONE` | `SUPERVISORS REMARKS`).  ")
    lines.append("> ")
    lines.append("> To fit 38 working days into 12 physical pages, each page accommodates **3 to 4 days**. Use the condensed entries below to transcribe directly by hand in blue/black ink into your physical booklet.\n")
    lines.append("---\n")
    lines.append("## Page 3: Student Information Form\n")
    lines.append("- **Student's Name:** MUHAMAD NASRUL BIN HUSSAIN")
    lines.append("- **Date & Place of Birth:** 31 MAY 1982, GEORGETOWN, PULAU PINANG")
    lines.append("- **UiTM Student ID / I/C No.:** 2024620964 / 820531-07-5321")
    lines.append("- **Course & Code:** DIPLOMA IN LIBRARY INFORMATICS (CDIM144)")
    lines.append("- **Year / Part:** SEMESTER 5 (SESSION 1, 2026/2027)")
    lines.append("- **Home Address:** 56, LINTANG SEMBILANG, 13700 SEBERANG JAYA, PERAI, PULAU PINANG")
    lines.append("- **Address During Practical Training:** (Same as home address)")
    lines.append("- **Place of Training:** PERBADANAN PERPUSTAKAAN AWAM PULAU PINANG (PPAPP), SEBERANG JAYA")
    lines.append("- **Name of Supervisor in-Charge:** PUAN NORMA BINTI ABDULLAH @ OMAR (PUSTAKAWAN S9)")
    lines.append("- **Duration of Training:** 27/07/2026 TO 18/09/2026 (8 WEEKS)\n")
    lines.append("---\n")
    
    days_dict = {d["day_num"]: d for d in DAYS}
    
    for pg_num, day_nums, label in page_allocations:
        d_range_str = f"Days {day_nums[0]} to {day_nums[-1]}" if len(day_nums) > 1 else f"Day {day_nums[0]}"
        lines.append(f"## Page {pg_num} ({d_range_str} - {label})\n")
        
        for dn in day_nums:
            d = days_dict[dn]
            lines.append(f"### Day {d['day_num']}: {d['date_str']} ({d['day_name']})")
            lines.append(f"- **DATE:** `{d['date_str']}`")
            lines.append(f"- **EXACT NATURE OF WORK DONE:**  ")
            lines.append(f"  {d['condensed_work']}")
            lines.append(f"- **SUPERVISORS REMARKS:** *(Verified & Signed - {d['supervisors'].split(',')[0]} / Official Chop)*\n")
            
        lines.append("---\n")
        
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines).strip() + "\n")
        
    print(f"Successfully updated condensed guide: {output_path}")

def update_master_markdown(output_path="logbooks/IML310-Complete-Logbook-Muhamad-Nasrul.md"):
    """Updates the complete master markdown logbook."""
    print(f"\nUpdating master markdown logbook: {output_path}...")
    
    lines = []
    lines.append("# UNIVERSITI TEKNOLOGI MARA (UiTM)")
    lines.append("## COLLEGE OF COMPUTING, INFORMATICS AND MATHEMATICS")
    lines.append("### DIPLOMA IN LIBRARY INFORMATICS (CDIM144)\n")
    lines.append("---\n")
    lines.append("# PRACTICAL TRAINING LOG BOOK (IML310)")
    lines.append("## Complete Fieldworks Documentation & Daily Activity Record")
    lines.append("*(Simple & Accessible 10-Year-Old Comprehensible Language Standard)*\n")
    lines.append("**Host Institution:** Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP)")
    lines.append("**Placement Period:** 27 July 2026 - 18 September 2026 (8 Weeks / 38 Working Days)\n")
    lines.append("---\n")
    lines.append("## PART A: STUDENT INFORMATION FORM")
    lines.append("*(Transcribed from Page 3 of the UiTM Practical Training Log Book booklet)*\n")
    lines.append("- **1. Student's Name:** MUHAMAD NASRUL BIN HUSSAIN")
    lines.append("- **2. Date & Place of Birth:** 31 May 1982 | Georgetown, Pulau Pinang")
    lines.append("- **3. UiTM Student ID / I/C No.:** 2024620964 / 820531-07-5321")
    lines.append("- **4. Course & Code:** Diploma in Library Informatics (CDIM144 / IM144)")
    lines.append("- **5. Academic Standing:** Semester 5 (Session 1, 2026/2027) | Current CGPA: 3.64")
    lines.append("- **6. Professional Background:** Senior Library Assistant (Pembantu Pustakawan Kanan S22/S10), Universiti Teknologi MARA Cawangan Pulau Pinang, Perpustakaan Tun Abdul Razak (PTAR) since May 2008")
    lines.append("- **7. Home Address:** 56, Lintang Sembilang, 13700 Seberang Jaya, Perai, Pulau Pinang")
    lines.append("- **8. Address During Practical Training:** 56, Lintang Sembilang, 13700 Seberang Jaya, Perai, Pulau Pinang")
    lines.append("- **9. Place of Training:** Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP), JKR 2118, Jalan Perpustakaan, Seberang Jaya, 13700 Prai, Pulau Pinang")
    lines.append("- **10. Name of Host Supervisor:** Puan Norma Binti Abdullah @ Omar (Pustakawan S9 / b.p. Pengarah PPAPP)")
    lines.append("- **11. Faculty Academic Supervisors:** Puan Anis Faradella binti Abdul Malik & Dr. Noryana binti Ahmad Khusaini")
    lines.append("- **12. Duration of Training:** 27 July 2026 to 18 September 2026\n")
    lines.append("---\n")
    lines.append("## PART B: DAILY LOGBOOK ENTRIES (3-COLUMN OFFICIAL FORMAT)")
    lines.append("> Formatted strictly in accordance with UiTM Logbook 3-column table specifications: `DATE` | `EXACT NATURE OF WORK DONE` | `SUPERVISORS REMARKS`.\n")
    
    current_week = 0
    for day in DAYS:
        if day["week_num"] != current_week:
            current_week = day["week_num"]
            lines.append(f"\n### ===================================================================")
            lines.append(f"### WEEK {current_week} OF 8: {day['department']}")
            lines.append(f"### ===================================================================\n")
            
        lines.append(f"#### Day {day['day_num']} - {day['date_str']} ({day['day_name']})")
        lines.append(f"- **Department/Unit:** {day['department']}")
        lines.append(f"- **Operational Location:** {day['location']}")
        lines.append(f"- **Clock-In / Clock-Out:** {day['clock_in']} - {day['clock_out']}")
        lines.append(f"- **Supervising Personnel:** {day['supervisors']}\n")
        lines.append("| DATE | EXACT NATURE OF WORK DONE | SUPERVISORS REMARKS |")
        lines.append("| :--- | :--- | :--- |")
        
        formatted_work = day["nature_of_work"].replace("\n\n", "<br><br>").replace("\n", " ")
        lines.append(f"| **{day['date_str']}**<br>*{day['day_name']}* | {formatted_work} | **Verified & Signed**<br>*{day['supervisors'].split(',')[0]}*<br>PPAPP Official Chop |")
        lines.append("\n---\n")
        
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines).strip() + "\n")
        
    print(f"Successfully updated master markdown: {output_path}")

def generate_master_docx(output_path="logbooks/IML310-Complete-Logbook-Muhamad-Nasrul.docx"):
    """Generates the official Word Document (.docx) for Muhamad Nasrul's logbook."""
    print(f"\nGenerating master DOCX logbook: {output_path}...")
    doc = Document()
    
    # Page Setup: Standard A4, 1 inch margins
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)
        
    NAVY = RGBColor(0, 32, 96)
    DARK_GRAY = RGBColor(50, 50, 50)
    
    def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
        tcPr = cell._tc.get_or_add_tcPr()
        tcMar = OxmlElement('w:tcMar')
        for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
            node = OxmlElement(f'w:{m}')
            node.set(qn('w:w'), str(val))
            node.set(qn('w:type'), 'dxa')
            tcMar.append(node)
        tcPr.append(tcMar)
        
    def set_cell_shading(cell, color_hex):
        tcPr = cell._tc.get_or_add_tcPr()
        shd = OxmlElement('w:shd')
        shd.set(qn('w:val'), 'clear')
        shd.set(qn('w:color'), 'auto')
        shd.set(qn('w:fill'), color_hex)
        tcPr.append(shd)

    # 1. Title Page / Cover
    title_p = doc.add_paragraph()
    title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_uni = title_p.add_run("UNIVERSITI TEKNOLOGI MARA (UiTM)\n")
    r_uni.bold = True
    r_uni.font.size = Pt(16)
    r_uni.font.color.rgb = NAVY
    
    r_fac = title_p.add_run("COLLEGE OF COMPUTING, INFORMATICS AND MATHEMATICS\n")
    r_fac.bold = True
    r_fac.font.size = Pt(13)
    
    r_prog = title_p.add_run("DIPLOMA IN LIBRARY INFORMATICS (CDIM144)\n\n\n")
    r_prog.font.size = Pt(12)
    
    r_course = title_p.add_run("IML310 - LIBRARY FIELDWORKS\n")
    r_course.bold = True
    r_course.font.size = Pt(18)
    r_course.font.color.rgb = NAVY
    
    r_book = title_p.add_run("PRACTICAL TRAINING LOG BOOK\n\n")
    r_book.bold = True
    r_book.font.size = Pt(16)
    
    r_sub = title_p.add_run("Complete 8-Week Practical Training Logbook & Daily Activity Record\n"
                            "Host Organization: Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP)\n"
                            "Placement Duration: 27 July 2026 - 18 September 2026 (38 Working Days)\n\n\n")
    r_sub.font.size = Pt(11)
    r_sub.font.italic = True
    
    # Student Bio Block
    bio_table = doc.add_table(rows=6, cols=2)
    bio_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    bio_data = [
        ("Student Name:", "MUHAMAD NASRUL BIN HUSSAIN"),
        ("Student ID / IC:", "2024620964 / 820531-07-5321"),
        ("Program / Semester:", "Diploma in Library Informatics (CDIM144) | Semester 5"),
        ("Professional Title:", "Senior Library Assistant (UiTM Pulau Pinang PTAR since 2008)"),
        ("Host Organization:", "Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP)"),
        ("Host Supervisor:", "Puan Norma Binti Abdullah @ Omar (Pustakawan S9 / b.p. Pengarah)")
    ]
    for idx, (label, val) in enumerate(bio_data):
        row = bio_table.rows[idx]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(2.2)
        c1.width = Inches(4.3)
        p0 = c0.paragraphs[0]
        r0 = p0.add_run(label)
        r0.bold = True
        r0.font.size = Pt(10.5)
        p1 = c1.paragraphs[0]
        r1 = p1.add_run(val)
        r1.font.size = Pt(10.5)
        set_cell_margins(c0, 60, 60, 100, 100)
        set_cell_margins(c1, 60, 60, 100, 100)
        set_cell_shading(c0, "F2F2F2")
        set_cell_shading(c1, "FAFAFA")
    
    doc.add_page_break()
    
    # 2. Part A: Student Information Form
    p_info_h = doc.add_heading("PART A: STUDENT INFORMATION FORM", level=1)
    p_info_h.runs[0].font.color.rgb = NAVY
    doc.add_paragraph("Transcribed from Page 3 of the official UiTM Practical Training Log Book booklet:")
    
    info_table = doc.add_table(rows=11, cols=2)
    info_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    info_rows = [
        ("1. Student's Name:", "MUHAMAD NASRUL BIN HUSSAIN"),
        ("2. Date & Place of Birth:", "31 May 1982, Georgetown, Pulau Pinang"),
        ("3. UiTM I/C No.:", "2024620964 / 820531-07-5321"),
        ("4. Course & Code:", "CDIM144 - Diploma in Library Informatics"),
        ("5. Year / Part:", "Year 2026 / Part 5 (Semester 5)"),
        ("6. Home Address:", "56, Lintang Sembilang, Taman Sembilang, 13700 Seberang Jaya, Pulau Pinang"),
        ("7. Address During Practical Training:", "56, Lintang Sembilang, Taman Sembilang, 13700 Seberang Jaya, Pulau Pinang"),
        ("8. Place of Training:", "Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP), JKR 2118, Jalan Perpustakaan, Seberang Jaya, 13700 Prai, Pulau Pinang"),
        ("9. Name of Supervisor In-Charge:", "Puan Norma Binti Abdullah @ Omar (Pustakawan S9)"),
        ("10. Duration of Training:", "From: 27 July 2026 to 18 September 2026 (8 Weeks / 38 Days)"),
        ("11. Faculty Academic Supervisors:", "Puan Anis Faradella binti Abdul Malik & Dr. Noryana binti Ahmad Khusaini")
    ]
    for idx, (label, val) in enumerate(info_rows):
        r = info_table.rows[idx]
        c0, c1 = r.cells[0], r.cells[1]
        c0.width = Inches(2.5)
        c1.width = Inches(4.0)
        p0 = c0.paragraphs[0]
        r0 = p0.add_run(label)
        r0.bold = True
        r0.font.size = Pt(10)
        p1 = c1.paragraphs[0]
        r1 = p1.add_run(val)
        r1.font.size = Pt(10)
        set_cell_margins(c0, 50, 50, 80, 80)
        set_cell_margins(c1, 50, 50, 80, 80)
        set_cell_shading(c0, "F0F4F8")
    
    doc.add_page_break()
    
    # 3. Part B: Daily Logbook Entries (3-Column Table)
    p_entries_h = doc.add_heading("PART B: DAILY LOGBOOK ENTRIES (3-COLUMN FORMAT)", level=1)
    p_entries_h.runs[0].font.color.rgb = NAVY
    doc.add_paragraph("Official 3-Column format matching the physical UiTM Log Book: DATE | EXACT NATURE OF WORK DONE | SUPERVISORS REMARKS.\n")
    
    curr_week = 0
    for day in DAYS:
        if day["week_num"] != curr_week:
            curr_week = day["week_num"]
            p_w = doc.add_heading(f"WEEK {curr_week} OF 8: {day['department']}", level=2)
            p_w.runs[0].font.color.rgb = NAVY
            
        # Day Header
        p_day = doc.add_paragraph()
        r_dh = p_day.add_run(f"Day {day['day_num']} - {day['date_str']} ({day['day_name']}) | Location: {day['location']}")
        r_dh.bold = True
        r_dh.font.size = Pt(10.5)
        r_dh.font.color.rgb = NAVY
        
        # 3-column table
        table = doc.add_table(rows=2, cols=3)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        
        hdr_cells = table.rows[0].cells
        hdr_titles = ["DATE", "EXACT NATURE OF WORK DONE", "SUPERVISORS REMARKS"]
        col_widths = [Inches(1.2), Inches(4.3), Inches(1.5)]
        
        for c_idx, title in enumerate(hdr_titles):
            cell = hdr_cells[c_idx]
            cell.width = col_widths[c_idx]
            p = cell.paragraphs[0]
            r = p.add_run(title)
            r.bold = True
            r.font.size = Pt(9.5)
            r.font.color.rgb = RGBColor(255, 255, 255)
            set_cell_margins(cell, 80, 80, 100, 100)
            set_cell_shading(cell, "002060") # Navy
            
        data_cells = table.rows[1].cells
        for c_idx in range(3):
            data_cells[c_idx].width = col_widths[c_idx]
            set_cell_margins(data_cells[c_idx], 80, 80, 100, 100)
            
        # Column 1: Date
        p_d = data_cells[0].paragraphs[0]
        r_d1 = p_d.add_run(f"{day['date_str']}\n")
        r_d1.bold = True
        r_d1.font.size = Pt(9.5)
        r_d2 = p_d.add_run(f"{day['day_name'].upper()}\n\n")
        r_d2.font.size = Pt(8.5)
        r_d3 = p_d.add_run(f"Hours:\n{day['clock_in']}\nto\n{day['clock_out']}")
        r_d3.font.size = Pt(8)
        r_d3.font.italic = True
        set_cell_shading(data_cells[0], "F9FBFD")
        
        # Column 2: Exact Nature of Work Done
        p_work = data_cells[1].paragraphs[0]
        paras = day["nature_of_work"].split("\n\n")
        for p_idx, p_txt in enumerate(paras):
            if p_idx > 0:
                p_work = data_cells[1].add_paragraph()
            r_w = p_work.add_run(p_txt.strip())
            r_w.font.size = Pt(9)
            if "Reflection." in p_txt:
                r_w.font.italic = True
                r_w.font.color.rgb = DARK_GRAY
                
        # Column 3: Remarks
        p_rem = data_cells[2].paragraphs[0]
        r_rem1 = p_rem.add_run("Verified & Signed\n\n")
        r_rem1.bold = True
        r_rem1.font.size = Pt(9)
        r_rem2 = p_rem.add_run(f"{day['supervisors'].split(',')[0]}\n\n")
        r_rem2.font.size = Pt(8.5)
        r_rem3 = p_rem.add_run("[ Official Chop / Signature ]")
        r_rem3.font.size = Pt(8)
        r_rem3.font.italic = True
        set_cell_shading(data_cells[2], "F9FBFD")
        
        doc.add_paragraph().paragraph_format.space_after = Pt(4)
        
    doc.save(output_path)
    print(f"Successfully generated master DOCX logbook: {output_path}")

# ==============================================================================
# MAIN EXECUTION
# ==============================================================================

if __name__ == "__main__":
    # Step 1: Verify all 38 entries meet invariants
    if not verify_invariants():
        print("Aborting updates due to invariant violations.")
        sys.exit(1)
        
    # Step 2: Update 38 individual files
    update_individual_day_files("logbooks")
    
    # Step 3: Update physical condensed guide
    update_condensed_guide("logbooks/IML310-Physical-Booklet-Condensed-Guide.md")
    
    # Step 4: Update master markdown logbook
    update_master_markdown("logbooks/IML310-Complete-Logbook-Muhamad-Nasrul.md")
    
    # Step 5: Generate master Word Document (.docx)
    generate_master_docx("logbooks/IML310-Complete-Logbook-Muhamad-Nasrul.docx")
    
    print("\nALL LOGBOOK ASSETS REWRITTEN AND HARMONIZED SUCCESSFULLY!")
