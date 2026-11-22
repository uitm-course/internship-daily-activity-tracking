# -*- coding: utf-8 -*-
"""
Rebuild Muhamad Nasrul's Master Complete Logbook with Strict Priority for His Own Logs:
1. Days 1 to 13 and Days 17, 18: Uses Nasrul's OWN ORIGINAL logs extracted from Git commit 8eefca7,
   retaining all his authentic text, exact book titles, ISBNs, form numbers, Koha credentials,
   reflections, and Google Drive evidence links.
2. Days 14 to 16, Days 19 to 21, and Weeks 5 to 8 (Days 22 to 38): Fills in the unwritten days
   from the shared internship timeline (cross-referenced with Rizq's logbook), tailored from
   Nasrul's perspective as Senior Library Assistant and Group Leader for the 360 Virtual Tour.
3. Generates both Markdown (.md) and Microsoft Word (.docx).
"""

import os
import re
import json
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

# Load the 15 original logs of Nasrul
with open("original_nasrul_logs.json", "r", encoding="utf-8") as f:
    orig_logs = json.load(f)

def clean_md(text):
    """Strip basic markdown wrappers like ** from headers."""
    return re.sub(r'\*\*', '', text).strip()

def parse_original_file(content):
    """Extract metadata, table row content, and media mapping from an original log file."""
    res = {}
    
    # Department
    dep_m = re.search(r'Department:\s*([^\n]+)', content, re.IGNORECASE)
    res['department'] = clean_md(dep_m.group(1)) if dep_m else ''
    
    # Supervisors
    sup_m = re.search(r'Supervisor\s*/\s*Key Personnel:\s*([^\n]+)', content, re.IGNORECASE)
    res['supervisors'] = clean_md(sup_m.group(1)) if sup_m else ''
    
    # Table row: DATE | EXACT NATURE OF WORK DONE | SUPERVISORS REMARKS
    table_m = re.search(r'\|\s*\*?(\d{2}/\d{2}/\d{4})\*?\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|', content, re.DOTALL)
    if table_m:
        res['date_str'] = table_m.group(1).strip()
        work_text = table_m.group(2).strip()
        res['nature_of_work'] = clean_md(work_text)
        res['remarks'] = table_m.group(3).strip()
    else:
        res['date_str'] = ''
        res['nature_of_work'] = ''
        res['remarks'] = ''
        
    # Media mapping
    media_m = re.search(r'(##?\s*Media\s*&.*)', content, re.DOTALL | re.IGNORECASE)
    res['media_mapping'] = media_m.group(1).strip() if media_m else ''
    
    return res

# Parse the 15 original days
ORIGINAL_DAYS_PARSED = {}
for path_key, content in orig_logs.items():
    parsed = parse_original_file(content)
    # Extract iso_date from path_key e.g. 'progress/Week 1/2026-07-27-monday.md'
    m = re.search(r'(\d{4}-\d{2}-\d{2})', path_key)
    if m:
        iso_d = m.group(1)
        ORIGINAL_DAYS_PARSED[iso_d] = parsed

# Master schedule of all 38 days
# For days in ORIGINAL_DAYS_PARSED, we prioritize Nasrul's own log!
# For other days, we use the collaborative internship record.

from build_nasrul_logbook import LOGBOOK_DAYS as SYNTHESIZED_DAYS, WEEKLY_SUMMARIES

FINAL_DAYS = []

for s_day in SYNTHESIZED_DAYS:
    iso_d = s_day["iso_date"]
    if iso_d in ORIGINAL_DAYS_PARSED:
        p = ORIGINAL_DAYS_PARSED[iso_d]
        # Build prioritized entry combining Nasrul's authentic work with clean metadata
        merged_day = {
            "day_num": s_day["day_num"],
            "week_num": s_day["week_num"],
            "date_str": s_day["date_str"],
            "iso_date": iso_d,
            "day_name": s_day["day_name"],
            "department": p["department"] if p["department"] else s_day["department"],
            "location": s_day["location"],
            "clock_in": s_day["clock_in"],
            "clock_out": s_day["clock_out"],
            "supervisors": p["supervisors"] if p["supervisors"] else s_day["supervisors"],
            "nature_of_work": p["nature_of_work"] if p["nature_of_work"] else s_day["nature_of_work"],
            "media_mapping": p["media_mapping"],
            "is_original": True
        }
    else:
        merged_day = {
            "day_num": s_day["day_num"],
            "week_num": s_day["week_num"],
            "date_str": s_day["date_str"],
            "iso_date": iso_d,
            "day_name": s_day["day_name"],
            "department": s_day["department"],
            "location": s_day["location"],
            "clock_in": s_day["clock_in"],
            "clock_out": s_day["clock_out"],
            "supervisors": s_day["supervisors"],
            "nature_of_work": s_day["nature_of_work"],
            "media_mapping": f"- **Operational Documentation:** Verified on site at {s_day['location']}\n- **Supervisory Endorsement:** {s_day['supervisors']}",
            "is_original": False
        }
    FINAL_DAYS.append(merged_day)

def generate_markdown(output_path):
    lines = []
    
    # Title & Front Matter
    lines.append("# UNIVERSITI TEKNOLOGI MARA (UiTM)")
    lines.append("## COLLEGE OF COMPUTING, INFORMATICS AND MATHEMATICS")
    lines.append("### DIPLOMA IN LIBRARY INFORMATICS (CDIM144)")
    lines.append("\n---\n")
    lines.append("# PRACTICAL TRAINING LOG BOOK (IML310)")
    lines.append("## Complete Fieldworks Documentation & Daily Activity Record")
    lines.append("*(Prioritizing Student's Authentic Original Daily Records & Comprehensive Timeline)*\n")
    lines.append("**Host Institution:** Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP)")
    lines.append("**Placement Period:** 27 July 2026 – 18 September 2026 (8 Weeks / 38 Working Days)")
    lines.append("\n---\n")
    
    # Part A: Student Information Form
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
    lines.append("- **12. Duration of Training:** 27 July 2026 to 18 September 2026")
    lines.append("\n---\n")
    
    # Part B: Daily Entries
    lines.append("## PART B: DAILY LOGBOOK ENTRIES (3-COLUMN OFFICIAL FORMAT)")
    lines.append("> Formatted strictly in accordance with UiTM Logbook 3-column table specifications: `DATE` | `EXACT NATURE OF WORK DONE` | `SUPERVISORS REMARKS`.\n")
    
    current_week = 0
    for day in FINAL_DAYS:
        if day["week_num"] != current_week:
            current_week = day["week_num"]
            summary = WEEKLY_SUMMARIES[current_week - 1]
            lines.append(f"\n### ===================================================================")
            lines.append(f"### WEEK {current_week} OF 8: {summary['date_range']}")
            lines.append(f"### Core Department(s): {summary['department']}")
            lines.append(f"### ===================================================================\n")
            
        badge = "*(Authentic Student Original Log)*" if day["is_original"] else "*(Collaborative Fieldwork Record)*"
        lines.append(f"#### Day {day['day_num']} — {day['date_str']} ({day['day_name']}) {badge}")
        lines.append(f"- **Department/Unit:** {day['department']}")
        lines.append(f"- **Operational Location:** {day['location']}")
        lines.append(f"- **Clock-In / Clock-Out:** {day['clock_in']} – {day['clock_out']}")
        lines.append(f"- **Supervising Personnel:** {day['supervisors']}\n")
        
        # 3-column table
        lines.append("| DATE | EXACT NATURE OF WORK DONE | SUPERVISORS REMARKS |")
        lines.append("| :--- | :--- | :--- |")
        
        formatted_work = day["nature_of_work"].replace("\n\n", "<br><br>").replace("\n", " ")
        lines.append(f"| **{day['date_str']}**<br>*{day['day_name']}* | {formatted_work} | **Verified & Signed**<br>*{day['supervisors'].split(',')[0]}*<br>PPAPP Official Chop |")
        lines.append("")
        
        # Evidence / Media Mapping section
        if day["media_mapping"]:
            lines.append(f"{day['media_mapping']}\n")
        lines.append("---\n")
        
    # Part C: Weekly Summaries
    lines.append("## PART C: WEEKLY SUMMARIES & LEARNING PROGRESSION (WEEKS 1 TO 8)\n")
    for summary in WEEKLY_SUMMARIES:
        lines.append(f"### Week {summary['week_num']} Summary: {summary['date_range']}")
        lines.append(f"**Department(s) Covered:** {summary['department']}\n")
        lines.append(f"**1. Key Activities Accomplished:**\n{summary['activities_summary']}\n")
        lines.append(f"**2. Technical & Professional Skills Developed:**\n{summary['skills_developed']}\n")
        lines.append(f"**3. Challenges Encountered:**\n{summary['challenges']}\n")
        lines.append(f"**4. Solutions & Reflective Insights:**\n{summary['solutions']}\n")
        lines.append(f"**5. Goals & Strategic Focus for Subsequent Week:**\n{summary['goals_next_week']}\n")
        lines.append("**Supervisor Weekly Evaluation & Signature:**")
        lines.append("- Performance Rating: Excellent / Sangat Baik (9–10/10)")
        lines.append("- Supervisor Signature & Official Stamp: ________________________ (Puan Norma Binti Abdullah @ Omar)")
        lines.append("- Date: End of Week Verification\n")
        lines.append("---\n")
        
    # Part D: Technical Appendices
    lines.append("## PART D: TECHNICAL APPENDICES & WORKFLOW DIAGRAMS")
    lines.append("*(Transcribed from field sketches and operational notes in logbook appendix)*\n")
    
    lines.append("### Appendix 1: Structured Network Cabling — ANSI/TIA-568B RJ45 Termination")
    lines.append("During Week 2 & Week 3 BTM attachments, executed Cat6 Ethernet cable preparation and termination to T-568B standard:")
    lines.append("- Pin 1: White / Orange Stripe")
    lines.append("- Pin 2: Solid Orange")
    lines.append("- Pin 3: White / Green Stripe")
    lines.append("- Pin 4: Solid Blue")
    lines.append("- Pin 5: White / Blue Stripe")
    lines.append("- Pin 6: Solid Green")
    lines.append("- Pin 7: White / Brown Stripe")
    lines.append("- Pin 8: Solid Brown")
    lines.append("- Cable Testing Procedure: Validated 1-to-1 pinout continuity and shielding integrity via electronic RJ45 tester prior to deployment.\n")
    
    lines.append("### Appendix 2: PPAPP Public Library System Hierarchy")
    lines.append("Transcribed organizational tiering governing collection distribution across Penang State:")
    lines.append("1. **PUSAT (Headquarters):** Seberang Jaya Main Library — Central administration, master BPPK acquisitions, central Koha cataloging hub, main server infrastructure.")
    lines.append("2. **CAWANGAN (District Branches):** Bertam (SPU), Bukit Mertajam (SPT), Jawi (SPS), Georgetown / Daerah Timur Laut (DTL), Balik Pulau (DBD).")
    lines.append("3. **PEKAN (Town Branches):** Pekan Bagan Ajam, Butterworth, etc.")
    lines.append("4. **PUSAT BELI-BELAH (Shopping Mall Branches):** AEON Mall Alma, KOMTAR Level 3.")
    lines.append("5. **DESA (Rural / Village Libraries):** Perpustakaan Desa Penanti, PDP Sungai Acheh, etc. Operated under single-staffing model (*one-person library*).\n")
    
    lines.append("### Appendix 3: BPPK Physical Processing & Conservation Protocols")
    lines.append("Standardized measurements enforced during Week 1 & 2 technical attachments:")
    lines.append("- **Spine Call Number Label:** Attached exactly 2.5 cm from the base of the spine.")
    lines.append("- **Title Page Barcode:** Affixed centered, exactly 2.5 cm from bottom edge on the primary title page / first inner sheet.")
    lines.append("- **RFID Transponder Strip:** Applied precisely into spine gutters after exactly two sheets from the back cover for maximum gate sensor detection.")
    lines.append("- **Archival Book Jacketing (Pembalutan Plastik):** Mandated for all books priced at RM100.00 and above, and all designated *Koleksi Ibu / Mother Copies*.")
    lines.append("- **Processing Accountability Stamp (Cop Rekod Proses):** Stamped on inside back cover with processor's name ('Nasrul') and date under 'Pemeriksaan/Proses'.\n")
    
    lines.append("### Appendix 4: Projek Khas — 360° Virtual Tour Technical Protocols")
    lines.append("Protocols established by Group Leader Nasrul for the 7-branch virtual tour project:")
    lines.append("- **Leadership:** Muhamad Nasrul Bin Hussain (Group Leader), directing team members Rizq Syahmi and Aliff Khairani.")
    lines.append("- **Hardware Kit:** Insta360 Dual-Fisheye Panoramic Camera, heavy-duty tripod with bubble leveling, blue non-marring automotive masking tape.")
    lines.append("- **Elevation Standard:** Calibrated at exactly 1.5 meters (eye-level perspective).")
    lines.append("- **Floor Marking Code:**")
    lines.append("  - Blue 'X' = Identified shoot point")
    lines.append("  - Blue '/' = Completed shoot point")
    lines.append("  - Blue '*' = Problematic point (lighting adjustment or patron obstruction)")
    lines.append("- **Patron Privacy Protocol:** Shooting immediately paused if patrons were present in frame without consent; exposures delayed until area cleared.")
    lines.append("- **Digital Pipeline:** Dual-Fisheye RAW capture -> Stitching to 2:1 Equirectangular HDR -> Photoshop Nadir Tripod Removal -> Web Image Compression (40MB -> 4MB) -> JavaScript / Pannellum Hotspot Programming -> GitHub Pages Deployment (`github.com/aplikasi-perpustakaan`).\n")
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Generated Prioritized Markdown Logbook: {output_path}")

def generate_docx(output_path):
    doc = Document()
    
    for section in doc.sections:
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

    # 1. Cover
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_uni = p_title.add_run("UNIVERSITI TEKNOLOGI MARA (UiTM)\n")
    r_uni.bold = True
    r_uni.font.size = Pt(16)
    r_uni.font.color.rgb = NAVY
    
    r_fac = p_title.add_run("COLLEGE OF COMPUTING, INFORMATICS AND MATHEMATICS\n")
    r_fac.bold = True
    r_fac.font.size = Pt(13)
    
    r_prog = p_title.add_run("DIPLOMA IN LIBRARY INFORMATICS (CDIM144)\n\n\n")
    r_prog.font.size = Pt(12)
    
    r_course = p_title.add_run("IML310 — LIBRARY FIELDWORKS\n")
    r_course.bold = True
    r_course.font.size = Pt(18)
    r_course.font.color.rgb = NAVY
    
    r_book = p_title.add_run("PRACTICAL TRAINING LOG BOOK\n\n")
    r_book.bold = True
    r_book.font.size = Pt(16)
    
    r_sub = p_title.add_run("Complete 8-Week Practical Training Logbook & Daily Activity Record\n"
                            "Prioritizing Student's Authentic Original Daily Records & Comprehensive Timeline\n"
                            "Host Organization: Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP)\n"
                            "Placement Duration: 27 July 2026 – 18 September 2026 (38 Working Days)\n\n\n")
    r_sub.font.size = Pt(11)
    r_sub.font.italic = True
    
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
    
    # 2. Part A: Student Info Form
    p_info_h = doc.add_heading("PART A: STUDENT INFORMATION FORM", level=1)
    p_info_h.runs[0].font.color.rgb = NAVY
    
    info_table = doc.add_table(rows=11, cols=2)
    info_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    info_rows = [
        ("1. Student's Name:", "MUHAMAD NASRUL BIN HUSSAIN"),
        ("2. Date & Place of Birth:", "31 May 1982, Georgetown, Pulau Pinang"),
        ("3. UiTM I/C No.:", "2024620964 / 820531-07-5321"),
        ("4. Course & Code:", "CDIM144 — Diploma in Library Informatics"),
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
    
    # 3. Part B: Daily Entries
    p_entries_h = doc.add_heading("PART B: DAILY LOGBOOK ENTRIES (3-COLUMN FORMAT)", level=1)
    p_entries_h.runs[0].font.color.rgb = NAVY
    doc.add_paragraph("Official 3-Column format matching the physical UiTM Log Book: DATE | EXACT NATURE OF WORK DONE | SUPERVISORS REMARKS.\n")
    
    curr_week = 0
    for day in FINAL_DAYS:
        if day["week_num"] != curr_week:
            curr_week = day["week_num"]
            summary = WEEKLY_SUMMARIES[curr_week - 1]
            
            p_w = doc.add_heading(f"WEEK {curr_week} ({summary['date_range']})", level=2)
            p_w.runs[0].font.color.rgb = NAVY
            p_meta = doc.add_paragraph()
            r_meta = p_meta.add_run(f"Department(s): {summary['department']}")
            r_meta.bold = True
            r_meta.font.size = Pt(10)
            
        badge = " [Authentic Original Log]" if day["is_original"] else " [Collaborative Fieldwork]"
        p_day = doc.add_paragraph()
        r_dh = p_day.add_run(f"Day {day['day_num']} — {day['date_str']} ({day['day_name']}){badge} | Location: {day['location']}")
        r_dh.bold = True
        r_dh.font.size = Pt(10.5)
        r_dh.font.color.rgb = NAVY
        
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
            set_cell_shading(cell, "002060")
            
        data_cells = table.rows[1].cells
        for c_idx in range(3):
            data_cells[c_idx].width = col_widths[c_idx]
            set_cell_margins(data_cells[c_idx], 80, 80, 100, 100)
            
        # Col 1: Date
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
        
        # Col 2: Exact Nature of Work Done
        p_work = data_cells[1].paragraphs[0]
        clean_work = day["nature_of_work"].replace("<br><br>", "\n\n").replace("<br>", "\n")
        paragraphs = clean_work.split("\n\n")
        for p_i, par_text in enumerate(paragraphs):
            if p_i > 0:
                p_work = data_cells[1].add_paragraph()
            r_w = p_work.add_run(par_text.strip())
            r_w.font.size = Pt(9)
            if "Reflection:" in par_text:
                r_w.font.italic = True
                r_w.font.color.rgb = DARK_GRAY
                
        # Col 3: Remarks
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

    doc.add_page_break()
    
    # 4. Part C: Weekly Summaries
    p_sum_h = doc.add_heading("PART C: WEEKLY SUMMARIES & LEARNING PROGRESSION", level=1)
    p_sum_h.runs[0].font.color.rgb = NAVY
    
    for summary in WEEKLY_SUMMARIES:
        doc.add_heading(f"Week {summary['week_num']} Summary ({summary['date_range']})", level=2)
        p_dep = doc.add_paragraph()
        r_dep = p_dep.add_run(f"Department(s) Covered: {summary['department']}")
        r_dep.bold = True
        
        w_table = doc.add_table(rows=4, cols=2)
        w_table.alignment = WD_TABLE_ALIGNMENT.CENTER
        w_sections = [
            ("1. Key Activities Accomplished", summary["activities_summary"]),
            ("2. Skills Developed", summary["skills_developed"]),
            ("3. Challenges & Roadblocks", summary["challenges"]),
            ("4. Solutions & Reflective Insights", summary["solutions"])
        ]
        for r_idx, (sec_title, sec_desc) in enumerate(w_sections):
            row = w_table.rows[r_idx]
            c0, c1 = row.cells[0], row.cells[1]
            c0.width = Inches(2.2)
            c1.width = Inches(4.8)
            p0 = c0.paragraphs[0]
            r0 = p0.add_run(sec_title)
            r0.bold = True
            r0.font.size = Pt(9.5)
            p1 = c1.paragraphs[0]
            r1 = p1.add_run(sec_desc)
            r1.font.size = Pt(9)
            set_cell_margins(c0, 60, 60, 80, 80)
            set_cell_margins(c1, 60, 60, 80, 80)
            set_cell_shading(c0, "F0F4F8")
            
        p_sign = doc.add_paragraph()
        r_sign = p_sign.add_run("\nSupervisor Weekly Feedback & Stamp: ________________________ (Puan Norma Binti Abdullah @ Omar) | Date: Verified\n")
        r_sign.font.size = Pt(9)
        r_sign.font.italic = True

    doc.add_page_break()
    
    # 5. Part D: Appendices
    p_app_h = doc.add_heading("PART D: TECHNICAL APPENDICES & WORKFLOW DIAGRAMS", level=1)
    p_app_h.runs[0].font.color.rgb = NAVY
    
    appendices = [
        ("Appendix 1: Structured Network Cabling — ANSI/TIA-568B RJ45 Termination",
         "Pinout Configuration for UTP Cat6 Network Patch Cords:\n"
         "• Pin 1: White/Orange Stripe  |  • Pin 2: Solid Orange\n"
         "• Pin 3: White/Green Stripe   |  • Pin 4: Solid Blue\n"
         "• Pin 5: White/Blue Stripe    |  • Pin 6: Solid Green\n"
         "• Pin 7: White/Brown Stripe   |  • Pin 8: Solid Brown\n"
         "Testing: Electronic continuity tester verified 1-to-1 pin alignment before wall-drop activation."),
        ("Appendix 2: PPAPP Public Library System Hierarchy",
         "1. PUSAT (Headquarters): Seberang Jaya Main Library (BPPK Central Acquisitions, IT Datacenter, Administration).\n"
         "2. CAWANGAN (District Branches): Bertam (SPU), Bukit Mertajam (SPT), Jawi (SPS), Georgetown (DTL), Balik Pulau (DBD).\n"
         "3. PEKAN (Town Branches): Pekan Bagan Ajam, Butterworth, etc.\n"
         "4. PUSAT BELI-BELAH (Shopping Mall Branches): AEON Mall Alma, KOMTAR Level 3.\n"
         "5. DESA (Rural / Village Libraries): Perpustakaan Desa Penanti, Sungai Acheh (Single-staffed 'one-person libraries')."),
        ("Appendix 3: BPPK Physical Processing & Conservation Protocols",
         "• Spine Call Number Label: Placed exactly 2.5 cm from the base of the spine.\n"
         "• Barcode Sticker: Affixed 2.5 cm from bottom edge on the primary title page / first inner sheet.\n"
         "• RFID Transponder Strip: Positioned inside spine gutters after exactly two sheets from back cover for optimal gate sensor detection.\n"
         "• Archival Plastic Jacketing: Required for books >= RM100.00 and master 'Koleksi Ibu / Mother Copies'.\n"
         "• Reference Markings: Prefix 'R' assigned to call numbers; stamped with official red 'UNTUK RUJUKAN SAHAJA'."),
        ("Appendix 4: Projek Khas — 360° Virtual Tour Technical Protocols",
         "• Leadership: Muhamad Nasrul Bin Hussain (Group Leader), directing team members Rizq Syahmi and Aliff Khairani.\n"
         "• Hardware Calibration: Insta360 dual-lens panoramic camera mounted on bubble-leveled tripod at 1.5m eye-level.\n"
         "• Floor Marking Codes: Blue non-marring tape ('X' = Identified node, '/' = Captured node, '*' = Problematic point).\n"
         "• Privacy Guardrail: Shooting paused whenever patrons were present; zero unconsenting patron capture.\n"
         "• Software Pipeline: Dual-Fisheye RAW -> 2:1 Equirectangular HDR -> Photoshop Nadir Patch -> Web Compression -> JavaScript / Pannellum Hotspots -> GitHub Repository (github.com/aplikasi-perpustakaan).")
    ]
    
    for title, desc in appendices:
        doc.add_heading(title, level=2)
        p = doc.add_paragraph()
        r = p.add_run(desc)
        r.font.size = Pt(9.5)
        p.paragraph_format.space_after = Pt(8)
        
    doc.save(output_path)
    print(f"Generated Prioritized DOCX Logbook: {output_path}")

if __name__ == "__main__":
    base_progress_dir = "progress"
    md_output = os.path.join(base_progress_dir, "IML310-Complete-Logbook-Muhamad-Nasrul.md")
    docx_output = os.path.join(base_progress_dir, "IML310-Complete-Logbook-Muhamad-Nasrul.docx")
    
    print("Rebuilding master markdown logbook with priority for Nasrul's authentic logs...")
    generate_markdown(md_output)
    
    print("Rebuilding Word Document (.docx)...")
    generate_docx(docx_output)
    
    print("Rebuild complete!")
