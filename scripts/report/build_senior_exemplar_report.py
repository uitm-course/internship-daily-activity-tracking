"""
build_senior_exemplar_report.py
================================
Builds the complete IML310 Industrial Training Report by cloning the exact format,
styles, typography (Arial 11 pt, 1.5 line spacing, 1.0 in margins), section structure,
and heading hierarchy of 'references/exemplars/IML310-Senior-Example-Report.docx',
populated with Muhamad Nasrul Bin Hussain's authentic PPAPP fieldworks content.
"""

import os
import sys
import re
import copy
import shutil
import subprocess
from pathlib import Path

import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

REPO_ROOT = Path(__file__).resolve().parents[2]
TEMPLATE_PATH = REPO_ROOT / "references" / "exemplars" / "IML310-Senior-Example-Report.docx"
OUTPUT_PATH = REPO_ROOT / "report" / "IML310-INTERN-REPORT.docx"
BACKUP_PATH = REPO_ROOT / "report" / "IML310-INTERN-REPORT.docx.bak"

# ---------------------------------------------------------------------------
# XML Helper Functions
# ---------------------------------------------------------------------------

def set_run_font(run, font_name="Arial", size_pt=11, bold=None, italic=None, color_rgb=None):
    """Explicitly enforces Arial font properties on a run."""
    run.font.name = font_name
    if size_pt is not None:
        run.font.size = Pt(size_pt)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic
    if color_rgb is not None:
        run.font.color.rgb = color_rgb
    
    rPr = run._r.get_or_add_rPr()
    rFonts_list = rPr.xpath('./w:rFonts')
    if not rFonts_list:
        rf = OxmlElement('w:rFonts')
        rPr.append(rf)
    else:
        rf = rFonts_list[0]
    rf.set(qn('w:ascii'), font_name)
    rf.set(qn('w:hAnsi'), font_name)
    rf.set(qn('w:cs'), font_name)


def set_para_format(p, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before_pt=0, space_after_pt=6, line_spacing=1.5):
    """Sets paragraph alignment, spacing, and line spacing."""
    p.alignment = align
    pf = p.paragraph_format
    pf.space_before = Pt(space_before_pt)
    pf.space_after = Pt(space_after_pt)
    pf.line_spacing = line_spacing


def add_body_p(doc, text="", space_before_pt=0, space_after_pt=6, line_spacing=1.5, bold=False, italic=False):
    """Adds a standard body paragraph in Normal style with Arial 11 pt, justified, supporting markdown **bold** and *italic* runs."""
    p = doc.add_paragraph(style='Normal')
    set_para_format(p, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before_pt=space_before_pt, space_after_pt=space_after_pt, line_spacing=line_spacing)
    if not text:
        return p

    if ('**' not in text and '*' not in text) or (bold or italic):
        r = p.add_run(text)
        set_run_font(r, font_name="Arial", size_pt=11, bold=bold, italic=italic)
        return p

    # Parse markdown **bold** and *italic* tokens
    tokens = re.split(r'(\*\*[^*]+?\*\*|\*[^*]+?\*)', text)
    for token in tokens:
        if not token:
            continue
        if token.startswith('**') and token.endswith('**') and len(token) > 4:
            clean_text = token[2:-2]
            r = p.add_run(clean_text)
            set_run_font(r, font_name="Arial", size_pt=11, bold=True, italic=False)
        elif token.startswith('*') and token.endswith('*') and len(token) > 2:
            clean_text = token[1:-1]
            r = p.add_run(clean_text)
            set_run_font(r, font_name="Arial", size_pt=11, bold=False, italic=True)
        else:
            r = p.add_run(token)
            set_run_font(r, font_name="Arial", size_pt=11, bold=False, italic=False)
    return p


def add_heading_1(doc, text):
    """Heading 1: CHAPTER X: TITLE (Centered, Bold, Arial 14pt, All Caps)."""
    p = doc.add_paragraph(style='Heading 1')
    set_para_format(p, align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=14, space_after_pt=8, line_spacing=1.15)
    r = p.add_run(text.upper())
    set_run_font(r, font_name="Arial", size_pt=14, bold=True)
    return p


def add_heading_2(doc, text):
    """Heading 2: X.Y Subtitle (Left, Bold, Arial 12pt)."""
    p = doc.add_paragraph(style='Heading 2')
    set_para_format(p, align=WD_ALIGN_PARAGRAPH.LEFT, space_before_pt=10, space_after_pt=4, line_spacing=1.15)
    r = p.add_run(text)
    set_run_font(r, font_name="Arial", size_pt=12, bold=True)
    return p


def add_heading_3(doc, text):
    """Heading 3: X.Y.Z Sub-subheading (Left, Bold, Arial 11pt)."""
    p = doc.add_paragraph(style='Heading 3')
    set_para_format(p, align=WD_ALIGN_PARAGRAPH.LEFT, space_before_pt=6, space_after_pt=3, line_spacing=1.15)
    r = p.add_run(text)
    set_run_font(r, font_name="Arial", size_pt=11, bold=True)
    return p

def add_heading_4(doc, text):
    """Heading 4: Sub-sub-subheading / Weekly Learning Reflection (Left, Bold Italic, Arial 11pt)."""
    p = doc.add_paragraph(style='Normal')
    set_para_format(p, align=WD_ALIGN_PARAGRAPH.LEFT, space_before_pt=8, space_after_pt=3, line_spacing=1.15)
    r = p.add_run(text)
    set_run_font(r, font_name="Arial", size_pt=11, bold=True, italic=True)
    return p


def add_page_break(doc):
    """Inserts an explicit page break paragraph."""
    p = doc.add_paragraph()
    set_para_format(p, align=WD_ALIGN_PARAGRAPH.LEFT, space_before_pt=0, space_after_pt=0, line_spacing=1.0)
    run = p.add_run()
    br = OxmlElement('w:br')
    br.set(qn('w:type'), 'page')
    run._r.append(br)
    return p


def add_centered_image(doc, img_path, width_inches=5.5):
    """Adds a centered picture to the document."""
    p = doc.add_paragraph()
    set_para_format(p, align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=10, space_after_pt=4, line_spacing=1.0)
    r = p.add_run()
    r.add_picture(str(img_path), width=Inches(width_inches))
    return p


def add_figure_caption(doc, figure_num, title):
    """Adds a centered figure caption with SEQ Figure field for automated TOF."""
    p = doc.add_paragraph(style='Normal')
    set_para_format(p, align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=4, space_after_pt=12, line_spacing=1.15)
    
    p_elem = p._element
    # Label "Figure "
    r1 = OxmlElement('w:r')
    t1 = OxmlElement('w:t')
    t1.set(qn('xml:space'), 'preserve')
    t1.text = "Figure "
    r1.append(t1)
    p_elem.append(r1)
    
    # SEQ Figure \* ARABIC
    rb = OxmlElement('w:r')
    fb = OxmlElement('w:fldChar')
    fb.set(qn('w:fldCharType'), 'begin')
    rb.append(fb)
    p_elem.append(rb)
    
    ri = OxmlElement('w:r')
    instr = OxmlElement('w:instrText')
    instr.set(qn('xml:space'), 'preserve')
    instr.text = " SEQ Figure \\* ARABIC "
    ri.append(instr)
    p_elem.append(ri)
    
    rs = OxmlElement('w:r')
    fs = OxmlElement('w:fldChar')
    fs.set(qn('w:fldCharType'), 'separate')
    rs.append(fs)
    p_elem.append(rs)
    
    rt = OxmlElement('w:r')
    t_val = OxmlElement('w:t')
    t_val.text = str(figure_num)
    rt.append(t_val)
    p_elem.append(rt)
    
    re = OxmlElement('w:r')
    fe = OxmlElement('w:fldChar')
    fe.set(qn('w:fldCharType'), 'end')
    re.append(fe)
    p_elem.append(re)
    
    # Title
    r2 = OxmlElement('w:r')
    t2 = OxmlElement('w:t')
    t2.text = f": {title}"
    r2.append(t2)
    p_elem.append(r2)
    
    # Ensure Arial 10pt Italic on all runs
    for r in p.runs:
        set_run_font(r, font_name="Arial", size_pt=10, bold=False, italic=True)
    return p


def add_table_title(doc, table_num, title):
    """Adds a table title with SEQ Table field for automated LOT."""
    p = doc.add_paragraph(style='Normal')
    set_para_format(p, align=WD_ALIGN_PARAGRAPH.LEFT, space_before_pt=12, space_after_pt=4, line_spacing=1.15)
    
    p_elem = p._element
    # Label "Table "
    r1 = OxmlElement('w:r')
    t1 = OxmlElement('w:t')
    t1.set(qn('xml:space'), 'preserve')
    t1.text = "Table "
    r1.append(t1)
    p_elem.append(r1)
    
    # SEQ Table \* ARABIC
    rb = OxmlElement('w:r')
    fb = OxmlElement('w:fldChar')
    fb.set(qn('w:fldCharType'), 'begin')
    rb.append(fb)
    p_elem.append(rb)
    
    ri = OxmlElement('w:r')
    instr = OxmlElement('w:instrText')
    instr.set(qn('xml:space'), 'preserve')
    instr.text = " SEQ Table \\* ARABIC "
    ri.append(instr)
    p_elem.append(ri)
    
    rs = OxmlElement('w:r')
    fs = OxmlElement('w:fldChar')
    fs.set(qn('w:fldCharType'), 'separate')
    rs.append(fs)
    p_elem.append(rs)
    
    rt = OxmlElement('w:r')
    t_val = OxmlElement('w:t')
    t_val.text = str(table_num)
    rt.append(t_val)
    p_elem.append(rt)
    
    re = OxmlElement('w:r')
    fe = OxmlElement('w:fldChar')
    fe.set(qn('w:fldCharType'), 'end')
    re.append(fe)
    p_elem.append(re)
    
    # Title
    r2 = OxmlElement('w:r')
    t2 = OxmlElement('w:t')
    t2.text = f": {title}"
    r2.append(t2)
    p_elem.append(r2)
    
    # Ensure Arial 10.5pt Bold
    for r in p.runs:
        set_run_font(r, font_name="Arial", size_pt=10.5, bold=True, italic=False)
    return p


def style_table(table, col_widths=None, header_bg="F2F2F2"):
    """Applies Table Grid formatting, light gray header shading, cell padding, and Arial font."""
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = 'Table Grid'
    
    # Repeat header row & cantSplit on all rows
    for i, row in enumerate(table.rows):
        trPr = row._tr.get_or_add_trPr()
        trPr.append(OxmlElement('w:cantSplit'))
        if i == 0:
            trPr.append(OxmlElement('w:tblHeader'))
            
        for j, cell in enumerate(row.cells):
            tcPr = cell._tc.get_or_add_tcPr()
            
            # Header cell background
            if i == 0 and header_bg:
                shd = OxmlElement('w:shd')
                shd.set(qn('w:val'), 'clear')
                shd.set(qn('w:color'), 'auto')
                shd.set(qn('w:fill'), header_bg)
                tcPr.append(shd)
                
            # Cell margins / padding
            tcMar = OxmlElement('w:tcMar')
            for m, val in [('top', '120'), ('bottom', '120'), ('left', '160'), ('right', '160')]:
                node = OxmlElement(f'w:{m}')
                node.set(qn('w:w'), val)
                node.set(qn('w:type'), 'dxa')
                tcMar.append(node)
            tcPr.append(tcMar)
            
            # Paragraph formatting inside cell
            for p in cell.paragraphs:
                p.paragraph_format.space_before = Pt(2)
                p.paragraph_format.space_after = Pt(2)
                p.paragraph_format.line_spacing = 1.15
                if i == 0:
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    for r in p.runs:
                        set_run_font(r, font_name="Arial", size_pt=10.5, bold=True)
                else:
                    for r in p.runs:
                        set_run_font(r, font_name="Arial", size_pt=10, bold=(j == 0))
                        
    # Apply column widths if specified
    if col_widths:
        for row in table.rows:
            for j, w in enumerate(col_widths):
                if j < len(row.cells):
                    row.cells[j].width = Inches(w)


def populate_and_style_table(doc, data, col_widths=None, header_bg="F2F2F2", bold_first_col=True, font_size_pt=9.5):
    """Creates, populates, and applies standard senior exemplar formatting to a table."""
    table = doc.add_table(rows=len(data), cols=len(data[0]))
    for r_idx, row_data in enumerate(data):
        for c_idx, val in enumerate(row_data):
            cell = table.rows[r_idx].cells[c_idx]
            cell.paragraphs[0].text = val
            
    style_table(table, col_widths=col_widths, header_bg=header_bg)
    
    for i, row in enumerate(table.rows):
        for j, cell in enumerate(row.cells):
            p = cell.paragraphs[0]
            if i == 0:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for r in p.runs:
                    set_run_font(r, font_name="Arial", size_pt=10, bold=True)
            else:
                val = p.text.strip()
                if j == 0 and len(val) <= 12:
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                else:
                    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                for r in p.runs:
                    set_run_font(r, font_name="Arial", size_pt=font_size_pt, bold=(bold_first_col and j == 0))
    return table


def add_field(p, field_code):
    """Inserts a dynamic Word field into a paragraph."""
    p_elem = p._element
    rb = OxmlElement('w:r')
    fb = OxmlElement('w:fldChar')
    fb.set(qn('w:fldCharType'), 'begin')
    rb.append(fb)
    p_elem.append(rb)
    
    ri = OxmlElement('w:r')
    instr = OxmlElement('w:instrText')
    instr.set(qn('xml:space'), 'preserve')
    instr.text = f" {field_code} "
    ri.append(instr)
    p_elem.append(ri)
    
    rs = OxmlElement('w:r')
    fs = OxmlElement('w:fldChar')
    fs.set(qn('w:fldCharType'), 'separate')
    rs.append(fs)
    p_elem.append(rs)
    
    re = OxmlElement('w:r')
    fe = OxmlElement('w:fldChar')
    fe.set(qn('w:fldCharType'), 'end')
    re.append(fe)
    p_elem.append(re)


print("XML Helpers defined successfully.")

# ---------------------------------------------------------------------------
# Section 0: Title Pages
# ---------------------------------------------------------------------------

def build_section_0(doc, sectPr_0):
    """Builds Title Page 1 and Title Page 2 matching senior exemplar."""
    print("Building Section 0: Title Pages...")
    
    # --- Title Page 1 ---
    uitm_logo = REPO_ROOT / "media" / "branding" / "uitm_logo_extracted.png"
    if uitm_logo.exists():
        p_logo = doc.add_paragraph()
        set_para_format(p_logo, align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=0, space_after_pt=12, line_spacing=1.0)
        r_logo = p_logo.add_run()
        r_logo.add_picture(str(uitm_logo), width=Inches(2.3))
    
    p_inst = doc.add_paragraph()
    set_para_format(p_inst, align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=0, space_after_pt=2, line_spacing=1.15)
    r = p_inst.add_run("UNIVERSITI TEKNOLOGI MARA (UiTM) KEDAH,\nKAMPUS SUNGAI PETANI")
    set_run_font(r, font_name="Arial", size_pt=12, bold=True)
    
    p_fac = doc.add_paragraph()
    set_para_format(p_fac, align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=8, space_after_pt=2, line_spacing=1.15)
    r = p_fac.add_run("FACULTY OF INFORMATION SCIENCE\nDIPLOMA IN LIBRARY INFORMATICS [CDIM144]")
    set_run_font(r, font_name="Arial", size_pt=11.5, bold=True)
    
    p_course = doc.add_paragraph()
    set_para_format(p_course, align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=28, space_after_pt=2, line_spacing=1.15)
    r = p_course.add_run("IML 310: LIBRARY FIELDWORKS")
    set_run_font(r, font_name="Arial", size_pt=13, bold=True)
    
    p_rep = doc.add_paragraph()
    set_para_format(p_rep, align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=4, space_after_pt=28, line_spacing=1.15)
    r = p_rep.add_run("INDUSTRIAL TRAINING REPORT")
    set_run_font(r, font_name="Arial", size_pt=14, bold=True)
    
    p_prepby = doc.add_paragraph()
    set_para_format(p_prepby, align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=0, space_after_pt=6, line_spacing=1.15)
    r = p_prepby.add_run("PREPARED BY:")
    set_run_font(r, font_name="Arial", size_pt=11, bold=True)
    
    # Table for Name and Student ID
    t_student = doc.add_table(rows=2, cols=2)
    t_student.alignment = WD_TABLE_ALIGNMENT.CENTER
    t_student.style = 'Table Grid'
    style_table(t_student, col_widths=[3.2, 2.5], header_bg=None)
    
    t_student.rows[0].cells[0].paragraphs[0].text = "NAME"
    t_student.rows[0].cells[1].paragraphs[0].text = "STUDENT ID"
    t_student.rows[1].cells[0].paragraphs[0].text = "MUHAMAD NASRUL BIN HUSSAIN"
    t_student.rows[1].cells[1].paragraphs[0].text = "2024620964"
    
    for row in t_student.rows:
        for cell in row.cells:
            cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
            for r in cell.paragraphs[0].runs:
                set_run_font(r, font_name="Arial", size_pt=10.5, bold=True)
                
    p_grp = doc.add_paragraph()
    set_para_format(p_grp, align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=16, space_after_pt=16, line_spacing=1.15)
    r = p_grp.add_run("GROUP: KCDIM1445E")
    set_run_font(r, font_name="Arial", size_pt=11, bold=True)
    
    p_prepfor = doc.add_paragraph()
    set_para_format(p_prepfor, align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=10, space_after_pt=4, line_spacing=1.15)
    r = p_prepfor.add_run("PREPARED FOR: DR. NORYANA BINTI AHMAD KHUSAINI")
    set_run_font(r, font_name="Arial", size_pt=11, bold=True)
    
    p_date = doc.add_paragraph()
    set_para_format(p_date, align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=6, space_after_pt=0, line_spacing=1.15)
    r = p_date.add_run("SUBMISSION DATE: WEEK 12/13 (26 NOVEMBER 2026)")
    set_run_font(r, font_name="Arial", size_pt=11, bold=True)
    
    add_page_break(doc)
    
    # --- Title Page 2 ---
    p_t2_1 = doc.add_paragraph()
    set_para_format(p_t2_1, align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=72, space_after_pt=6, line_spacing=1.2)
    r = p_t2_1.add_run("INDUSTRIAL TRAINING REPORT")
    set_run_font(r, font_name="Arial", size_pt=16, bold=True)
    
    p_t2_2 = doc.add_paragraph()
    set_para_format(p_t2_2, align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=0, space_after_pt=48, line_spacing=1.2)
    r = p_t2_2.add_run("(PERBADANAN PERPUSTAKAAN AWAM PULAU PINANG)")
    set_run_font(r, font_name="Arial", size_pt=13, bold=True)
    
    p_t2_name = doc.add_paragraph()
    set_para_format(p_t2_name, align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=0, space_after_pt=4, line_spacing=1.2)
    r = p_t2_name.add_run("MUHAMAD NASRUL BIN HUSSAIN")
    set_run_font(r, font_name="Arial", size_pt=13, bold=True)
    
    p_t2_id = doc.add_paragraph()
    set_para_format(p_t2_id, align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=0, space_after_pt=4, line_spacing=1.2)
    r = p_t2_id.add_run("2024620964")
    set_run_font(r, font_name="Arial", size_pt=12, bold=True)
    
    p_t2_grp = doc.add_paragraph()
    set_para_format(p_t2_grp, align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=0, space_after_pt=72, line_spacing=1.2)
    r = p_t2_grp.add_run("KCDIM1445E")
    set_run_font(r, font_name="Arial", size_pt=12, bold=True)
    
    p_t2_prog = doc.add_paragraph()
    set_para_format(p_t2_prog, align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=0, space_after_pt=4, line_spacing=1.2)
    r = p_t2_prog.add_run("DIPLOMA IN LIBRARY INFORMATICS\nSCHOOL OF INFORMATION SCIENCE\nFACULTY OF INFORMATION MANAGEMENT\nUNIVERSITI TEKNOLOGI MARA\nSESSION 1, 2026/2027")
    set_run_font(r, font_name="Arial", size_pt=11.5, bold=True)
    
    p_last_0 = doc.add_paragraph()
    set_para_format(p_last_0, align=WD_ALIGN_PARAGRAPH.LEFT, space_before_pt=0, space_after_pt=0, line_spacing=1.0)
    p_last_0._p.get_or_add_pPr().append(sectPr_0)


# ---------------------------------------------------------------------------
# Section 1: Front Matter
# ---------------------------------------------------------------------------

def build_section_1(doc, sectPr_1):
    """Builds Front Matter (Declaration, Abstract, Malay Abstrak, Acknowledgement, TOC, LOT, TOF, Abbreviations)."""
    print("Building Section 1: Front Matter...")
    
    # --- DECLARATION ---
    p_dec_h = doc.add_paragraph()
    set_para_format(p_dec_h, align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=18, space_after_pt=16, line_spacing=1.15)
    r = p_dec_h.add_run("DECLARATION")
    set_run_font(r, font_name="Arial", size_pt=14, bold=True)
    
    add_body_p(doc, "I affirm that the content presented herein is entirely my own original work, conducted in accordance with the academic integrity regulations of Universiti Teknologi MARA (UiTM). This report has not been submitted previously in substance or in whole for any diploma, degree, or other academic qualification at this or any other tertiary institution. Where information, procedures, and institutional policies have been derived from secondary sources, manuals, corporate documents, or published scholarly literature, full and explicit acknowledgement has been rendered in accordance with the referencing conventions of the American Psychological Association (APA 7th edition).")
    
    add_body_p(doc, "With this declaration, I confirm that all operational observations, cataloguing workflows, information technology maintenance records, and project deliverables documented in this report represent authentic fieldwork executed during my eight-week attachment at Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP).", space_before_pt=6)
    
    p_sign = doc.add_paragraph()
    set_para_format(p_sign, align=WD_ALIGN_PARAGRAPH.LEFT, space_before_pt=24, space_after_pt=4, line_spacing=1.15)
    r = p_sign.add_run("Signed by:\n\n_________________________________\n")
    set_run_font(r, font_name="Arial", size_pt=11, bold=True)
    
    meta_text = (
        "Student’s Name    : Muhamad Nasrul Bin Hussain\n"
        "Student’s ID      : 2024620964\n"
        "Program           : Diploma in Library Informatics (CDIM144)\n"
        "Faculty           : College of Computing, Informatics and Mathematics\n"
        "Host Institution  : Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP)\n"
        "Title of Report   : Industrial Training Final Report (IML310)\n"
        "Date              : 26 November 2026"
    )
    p_meta = doc.add_paragraph()
    set_para_format(p_meta, align=WD_ALIGN_PARAGRAPH.LEFT, space_before_pt=4, space_after_pt=12, line_spacing=1.3)
    r = p_meta.add_run(meta_text)
    set_run_font(r, font_name="Arial", size_pt=10.5, bold=False)
    
    add_page_break(doc)
    
    # --- ABSTRACT ---
    p_abs_h = doc.add_paragraph()
    set_para_format(p_abs_h, align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=18, space_after_pt=16, line_spacing=1.15)
    r = p_abs_h.add_run("ABSTRACT")
    set_run_font(r, font_name="Arial", size_pt=14, bold=True)
    
    add_body_p(doc, "This industrial training report provides a comprehensive examination of practical tasks, operational workflows, and professional competencies acquired during an eight-week fieldwork placement at Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP). The training was undertaken between 27 July 2026 and 18 September 2026 to fulfill the core requirements of course code IML310 (Library Fieldworks), which carries four credit hours within the curriculum of the Diploma in Library Informatics (CDIM144) at Universiti Teknologi MARA (UiTM) Kedah Branch, Sungai Petani Campus. The trainee, who serves professionally as a Senior Library Assistant at Perpustakaan Tun Abdul Razak (PTAR) UiTM Pulau Pinang with eighteen years of academic library experience, utilized this placement to gain comprehensive exposure to state public library administration, community literacy engagement, and modern public library information technologies.")
    
    add_body_p(doc, "The report is systematically structured into five core chapters covering introductory context, organizational administration, detailed operational activities, reflective learning outcomes, and constructive recommendations. Throughout the eight-week rotation, the trainee was placed across key operational divisions at PPAPP headquarters in Seberang Jaya as well as regional branch libraries. Core duties encompassed bibliographic record creation and copy cataloguing in the Koha Integrated Library System (ILS) following MARC21 and Resource Description and Access (RDA) standards, subject classification using the Dewey Decimal Classification (DDC 23rd edition), physical end-processing with RFID security tagging, computer hardware diagnostics, RJ45 network cabling, circulation counter management, reference desk advisory, and school reading outreach. Furthermore, the trainee planned and executed a value-added digital project comprising an interactive 360-degree virtual tour of the PPAPP branch library network.")
    
    add_body_p(doc, "The findings of this report demonstrate that the practical application of library informatics principles significantly enhances theoretical comprehension while cultivating advanced technical, analytical, and interpersonal skills. A detailed comparative analysis contrasts academic library operations at UiTM PTAR with public library paradigms at PPAPP, emphasizing distinctions in patron demographics, collection development language quotas, classification hierarchies, and community service models. Operational challenges including cataloguing system adjustments, batch processing logistics, and patron dispute de-escalation are evaluated alongside actionable problem-solving strategies. Finally, constructive recommendations are formulated for both PPAPP and the UiTM faculty to strengthen future industrial training governance, digital collection workflows, and public workstation performance.")
    
    add_page_break(doc)
    
    # --- ABSTRAK (BAHASA MELAYU) ---
    p_absm_h = doc.add_paragraph()
    set_para_format(p_absm_h, align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=18, space_after_pt=16, line_spacing=1.15)
    r = p_absm_h.add_run("ABSTRAK")
    set_run_font(r, font_name="Arial", size_pt=14, bold=True)
    
    add_body_p(doc, "Laporan latihan industri ini membentangkan huraian menyeluruh mengenai tugasan praktikal, aliran kerja operasi dan kecekapan profesional yang diperoleh sepanjang lapan minggu penempatan di Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP). Latihan ini dijalankan dari 27 Julai 2026 hingga 18 September 2026 bagi memenuhi keperluan kursus IML310 (Library Fieldworks) yang membawa empat jam kredit dalam kurikulum Diploma Pengurusan Maklumat (CDIM144) di Universiti Teknologi MARA (UiTM) Cawangan Kedah, Kampus Sungai Petani. Pelatih yang berkhidmat sebagai Pembantu Pustakawan Kanan di Perpustakaan Tun Abdul Razak (PTAR) UiTM Cawangan Pulau Pinang dengan pengalaman selama lapan belas tahun telah memanfaatkan latihan ini untuk mendalami pentadbiran perpustakaan awam negeri, program literasi komuniti dan teknologi maklumat perpustakaan terkini.")
    
    add_body_p(doc, "Laporan ini distrukturkan secara sistematik kepada lima bab utama yang merangkumi pengenalan program, maklumat organisasi, huraian aktiviti latihan, hasil pembelajaran serta cadangan penambahbaikan. Sepanjang lapan minggu latihan, pelatih telah ditempatkan di pelbagai bahagian di ibu pejabat PPAPP Seberang Jaya dan cawangan rangkaian. Tugasan utama merangkumi pengkatalogan salinan dalam Sistem Pengurusan Perpustakaan Bersepadu Koha mengikut piawaian MARC21 dan RDA, pengkelasan bahan menggunakan Dewey Decimal Classification (DDC), pemprosesan fizikal buku berserta tag keselamatan RFID, penyelenggaraan perkakasan komputer, pemasangan kabel rangkaian RJ45, pengurusan kaunter sirkulasi, khidmat rujukan serta program outreach membaca di sekolah rendah. Pelatih turut menghasilkan projek khas lawatan maya 360 darjah bagi rangkaian perpustakaan cawangan PPAPP.")
    
    add_body_p(doc, "Hasil latihan ini membuktikan bahawa integrasi antara teori akademik dan amalan praktikal berupaya memantapkan kemahiran teknikal, keupayaan analitikal serta etika kerja profesional. Analisis perbandingan antara perpustakaan akademik di UiTM PTAR dan perpustakaan awam di PPAPP mengetengahkan perbezaan dari segi demografi pengguna, kuota bahasa perolehan bahan, sistem pengkelasan dan pendekatan khidmat masyarakat. Cabaran operasi seperti peralihan sistem pengkelasan, pengurusan kelompok bahan dan penyelesaian aduan denda lewat turut dihuraikan bersama strategi penyelesaian yang berkesan. Akhir sekali, cadangan konstruktif dikemukakan kepada pihak PPAPP dan Fakulti Pengurusan Maklumat UiTM demi memperkukuh tadbir urus latihan industri serta kelancaran teknologi maklumat perpustakaan masa hadapan.")
    
    add_page_break(doc)
    
    # --- ACKNOWLEDGEMENT ---
    p_ack_h = doc.add_paragraph()
    set_para_format(p_ack_h, align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=18, space_after_pt=16, line_spacing=1.15)
    r = p_ack_h.add_run("ACKNOWLEDGEMENT")
    set_run_font(r, font_name="Arial", size_pt=14, bold=True)
    
    add_body_p(doc, "In the name of Allah, the Most Gracious, the Most Merciful. All praise is due to Allah S.W.T., the Lord of all creation, for bestowing the strength, health, patience, and perseverance required to successfully complete this eight-week industrial training attachment and compile this final report. His divine guidance and blessings have been the ultimate source of motivation throughout this educational journey.")
    
    add_body_p(doc, "First and foremost, I wish to record my profound gratitude and sincere appreciation to my academic supervisor, Dr. Noryana binti Ahmad Khusaini, for her invaluable guidance, intellectual mentorship, and continuous encouragement. Her insightful feedback, constructive reviews, and rigorous academic standards have significantly enriched both my fieldwork experience and the quality of this report. Sincere appreciation is also conveyed to Puan Anis Faradella binti Abdul Malik, Faculty Industrial Training Coordinator at the College of Computing, Informatics and Mathematics, UiTM Kedah Branch, for her seamless coordination, prompt administrative assistance, and professional stewardship of the IML310 course.")
    
    add_body_p(doc, "I extend my deepest gratitude to the leadership and management of Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP) for granting approval and providing exceptional institutional support during my placement. In particular, I wish to express my utmost respect to Puan Norlina binti Hj. Ahmad, Director of PPAPP, for fostering an inspiring, progressive, and welcoming organisational climate across all library divisions. Special thanks and sincere appreciation are accorded to my overall host supervisor, Cik Norma binti Abdullah @ Omar, Librarian in the Management Services Division, for her dedicated mentorship, continuous oversight, and invaluable arrangements that enabled a well-rounded rotational schedule across technical, IT, and frontline departments.")
    
    add_body_p(doc, "Heartfelt appreciation is extended to the divisional mentors and unit supervisors whose technical expertise and patient guidance enriched my daily training. Special gratitude is accorded to Puan Hasliza binti Abd Majid and Encik Parmeswaran A/L Balasubramaniam in the Technical and Documentation Unit for their comprehensive coaching in Koha cataloguing, MARC21 standards, and physical book processing; Puan Asmah binti Ahmad and Encik Hairul Fikri bin Omar in the Information Technology Division for their hands-on instruction in hardware diagnostics, disk imaging, and network cabling; Puan Hajar binti Zakaria in the Library Network Division for her insights into branch deployments and community engagement; and Encik Zambri for his practical orientation on library logistics.")
    
    add_body_p(doc, "I also wish to thank my fellow colleagues and friends at Perpustakaan Tun Abdul Razak (PTAR), UiTM Pulau Pinang, for their unwavering moral support, encouragement, and collaborative spirit throughout my diploma studies. Finally, my deepest love, gratitude, and devotion go to my beloved family, whose prayers, patience, sacrifices, and unconditional love provided the foundation for my perseverance and personal growth.")
    
    add_page_break(doc)
    
    # --- TABLE OF CONTENTS ---
    p_toc_h = doc.add_paragraph()
    set_para_format(p_toc_h, align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=18, space_after_pt=16, line_spacing=1.15)
    r = p_toc_h.add_run("TABLE OF CONTENTS")
    set_run_font(r, font_name="Arial", size_pt=14, bold=True)
    
    p_toc = doc.add_paragraph()
    set_para_format(p_toc, align=WD_ALIGN_PARAGRAPH.LEFT, space_before_pt=0, space_after_pt=6, line_spacing=1.15)
    add_field(p_toc, 'TOC \\o "1-3" \\h \\z \\u')
    
    add_page_break(doc)
    
    # --- LIST OF TABLES ---
    p_lot_h = doc.add_paragraph()
    set_para_format(p_lot_h, align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=18, space_after_pt=16, line_spacing=1.15)
    r = p_lot_h.add_run("LIST OF TABLES")
    set_run_font(r, font_name="Arial", size_pt=14, bold=True)
    
    p_lot = doc.add_paragraph()
    set_para_format(p_lot, align=WD_ALIGN_PARAGRAPH.LEFT, space_before_pt=0, space_after_pt=6, line_spacing=1.15)
    add_field(p_lot, 'TOC \\h \\z \\c "Table"')
    
    add_page_break(doc)
    
    # --- LIST OF FIGURES ---
    p_tof_h = doc.add_paragraph()
    set_para_format(p_tof_h, align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=18, space_after_pt=16, line_spacing=1.15)
    r = p_tof_h.add_run("LIST OF FIGURES")
    set_run_font(r, font_name="Arial", size_pt=14, bold=True)
    
    p_tof = doc.add_paragraph()
    set_para_format(p_tof, align=WD_ALIGN_PARAGRAPH.LEFT, space_before_pt=0, space_after_pt=6, line_spacing=1.15)
    add_field(p_tof, 'TOC \\h \\z \\c "Figure"')
    
    add_page_break(doc)
    
    # --- LIST OF ABBREVIATIONS ---
    p_abbr_h = doc.add_paragraph()
    set_para_format(p_abbr_h, align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=18, space_after_pt=16, line_spacing=1.15)
    r = p_abbr_h.add_run("LIST OF ABBREVIATIONS")
    set_run_font(r, font_name="Arial", size_pt=14, bold=True)
    
    add_body_p(doc, "The following list defines the official abbreviations, acronyms, and technical terminology utilized throughout this industrial training report:")
    
    abbreviations_data = [
        ("Acronym / Abbreviation", "Complete Formal Nomenclature & Functional Context"),
        ("AACR2", "Anglo-American Cataloguing Rules, Second Edition (Historical descriptive standard)"),
        ("BKP", "Bahagian Khidmat Pengurusan (Management Services Division, PPAPP)"),
        ("BPSM", "Bahagian Pembangunan Sumber Maklumat (Information Resource Development Division)"),
        ("BPPR", "Bahagian Perkhidmatan Perpustakaan dan Rangkaian (Library Services & Network Division)"),
        ("BTM", "Bahagian Teknologi Maklumat (Information Technology Division, PPAPP)"),
        ("DDC", "Dewey Decimal Classification (23rd Edition decimal classification system)"),
        ("ILS / ILMS", "Integrated Library System / Integrated Library Management System"),
        ("IM144 / CDIM144", "Diploma in Library Informatics (UiTM Academic Programme Code)"),
        ("IML310", "Library Fieldworks / Industrial Training (UiTM 4-Credit Practical Course Code)"),
        ("LCC", "Library of Congress Classification (Alphanumeric classification used in academic libraries)"),
        ("LCSH", "Library of Congress Subject Headings (Standardized controlled vocabulary)"),
        ("MARC21", "Machine-Readable Cataloging Format for the 21st Century (Bibliographic data standard)"),
        ("MOBBY", "Mobile Library Van / Perpustakaan Bergerak Mini (PPAPP Children Outreach Unit)"),
        ("MQA", "Malaysian Qualifications Agency (National higher education quality assurance body)"),
        ("OPAC", "Online Public Access Catalogue (Public computerized bibliographic search portal)"),
        ("PC", "Personal Computer (Desktop Workstation)"),
        ("PPAPP", "Perbadanan Perpustakaan Awam Pulau Pinang (Penang Public Library Corporation)"),
        ("PTAR", "Perpustakaan Tun Abdul Razak (UiTM Institutional Academic Library System)"),
        ("RDA", "Resource Description and Access (Modern international cataloguing standard)"),
        ("RFID", "Radio Frequency Identification (Wireless data collection and security technology)"),
        ("SLSH", "Sears List of Subject Headings (Standardized Subject Cataloguing System)"),
        ("UiTM", "Universiti Teknologi MARA (Host University)"),
        ("WebOPAC", "Web-based Online Public Access Catalogue (Internet-accessible library search engine)")
    ]
    
    t_abbr = doc.add_table(rows=len(abbreviations_data), cols=2)
    style_table(t_abbr, col_widths=[2.0, 4.5], header_bg="F2F2F2")
    for r_idx, row_data in enumerate(abbreviations_data):
        row = t_abbr.rows[r_idx]
        row.cells[0].paragraphs[0].text = row_data[0]
        row.cells[1].paragraphs[0].text = row_data[1]
        
    for r_idx, row in enumerate(t_abbr.rows):
        for c_idx, cell in enumerate(row.cells):
            p = cell.paragraphs[0]
            if r_idx == 0:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for r in p.runs:
                    set_run_font(r, font_name="Arial", size_pt=10.5, bold=True)
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                for r in p.runs:
                    set_run_font(r, font_name="Arial", size_pt=10, bold=(c_idx == 0))
                    
    p_last_1 = doc.add_paragraph()
    set_para_format(p_last_1, align=WD_ALIGN_PARAGRAPH.LEFT, space_before_pt=0, space_after_pt=0, line_spacing=1.0)
    p_last_1._p.get_or_add_pPr().append(sectPr_1)


print("Front matter builder appended.")

# ---------------------------------------------------------------------------
# Chapter 1: Introduction
# ---------------------------------------------------------------------------

def build_chapter_1(doc):
    """Builds Chapter 1: Introduction matching senior exemplar."""
    print("Building Chapter 1: Introduction...")
    
    add_heading_1(doc, "1.0 INTRODUCTION")
    
    # Introductory overview paragraph (Senior report signature feature)
    add_body_p(doc, "This chapter covers the background of the industrial training programme, the purpose and objectives of the report, and the importance of industrial training for students pursuing the Diploma in Library Informatics. The chapter concludes by outlining the systematic organisation of the report, setting the stage for the subsequent operational and analytical discussions.")
    
    add_heading_2(doc, "1.1 Background of the Industrial Training Programme")
    add_body_p(doc, "Industrial training represents a mandatory practical component within higher education, serving to immerse students in professional work environments to acquire experiential competencies. Under course code IML310, titled Library Fieldworks, this practical attachment carries four credit hours governed by the curriculum standards of the Malaysian Qualifications Agency (MQA, 2013) and the official faculty student guide (Universiti Teknologi MARA [UiTM], 2025). Within this academic framework, each credit hour demands two weeks of full-time supervised industrial placement, culminating in an eight-week fieldwork requirement.")
    
    add_body_p(doc, "The student completed this eight-week industrial attachment from 27 July 2026 to 18 September 2026 at the headquarters of Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP), situated at JKR 2118, Jalan Perpustakaan, Seberang Jaya, 13700 Perai, Pulau Pinang. While possessing eighteen years of professional service as a Senior Library Assistant (Pembantu Pustakawan Kanan) at Perpustakaan Tun Abdul Razak (PTAR), Universiti Teknologi MARA Pulau Pinang Branch since May 2008, undertaking fieldwork in a state public library system provided unique exposure to broad community demographics, state administrative procedures, public library collection development quotas, and regional branch operations.")
    
    # Embed Figure 1.1
    fig_1_1 = REPO_ROOT / "media" / "report-figures" / "reporting-for-duty.jpg"
    if fig_1_1.exists():
        add_centered_image(doc, fig_1_1, width_inches=5.2)
        add_figure_caption(doc, 1, "Official Placement and Reporting for Duty at PPAPP Headquarters")
        
    add_heading_2(doc, "1.2 Purpose and Objectives of the Report")
    add_body_p(doc, "This report provides a comprehensive, academically rigorous record of the tasks executed, operational workflows analysed, and professional competencies developed during the eight-week attachment at PPAPP under the supervision of institutional mentors. Primary documentation derives from daily logbooks, supervisory evaluations, and direct project deliverables across technical, technological, and customer service divisions.")
    
    add_body_p(doc, "The precise operational objectives governing the industrial training and documented in this report are outlined as follows:")
    
    obj_points = [
        ("Apply Cataloguing and Classification Standards", "Demonstrating mastery in bibliographic record creation and copy cataloguing using the Koha Integrated Library System (ILS), adhering strictly to MARC21, Resource Description and Access (RDA), Sears List of Subject Headings, and Dewey Decimal Classification (DDC 23rd edition) standards."),
        ("Execute Library ICT and Network Infrastructure Maintenance", "Performing diagnostics, hardware upgrades, system disk imaging via Acronis True Image, and RJ45 network cabling termination to ensure stable administrative and public computing operations."),
        ("Manage Frontline Circulation and Reference Operations", "Executing patron registration, loan, return, and overdue fine collection within official Client Charter benchmarks, while providing WebOPAC user guidance and assisting patron inquiries at the Level 2 Reference Desk."),
        ("Support Regional Branch Operations and Outreach Programmes", "Participating in community library deployments across mainland Penang and conducting primary school reading carnivals to foster early childhood literacy."),
        ("Deliver a Value-Added Digital Media Project", "Planning, capturing, and producing an interactive 360-degree virtual tour of the PPAPP branch library network to modernize online public accessibility.")
    ]
    for title, desc in obj_points:
        p_obj = doc.add_paragraph(style='Normal')
        set_para_format(p_obj, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before_pt=3, space_after_pt=4, line_spacing=1.3)
        r_b = p_obj.add_run(f"• {title}: ")
        set_run_font(r_b, font_name="Arial", size_pt=11, bold=True)
        r_d = p_obj.add_run(desc)
        set_run_font(r_d, font_name="Arial", size_pt=11, bold=False)
        
    add_heading_2(doc, "1.3 Significance of Industrial Training for Students of the Diploma in Library Informatics")
    add_body_p(doc, "Industrial training constitutes a vital bridge between theoretical classroom instruction and the practical realities of information agency management. For students in the Diploma in Library Informatics (CDIM144), practical exposure transforms abstract concepts into tangible professional skills.")
    
    add_heading_3(doc, "1.3.1 Bridging the Gap Between Theory and Practice")
    add_body_p(doc, "Classroom lectures provide foundational principles regarding cataloguing standards, classification notation, and information retrieval systems (Sinnasamy & Edzan, 2015). However, encountering physical books with complex publisher variations, torn barcodes, or non-standard title pages requires practical judgment. Working directly with PPAPP cataloguers demonstrated how theoretical rules are adapted to serve diverse public patrons without compromising data integrity.")
    
    add_heading_3(doc, "1.3.2 Acquisition of Technical and Practical Skills")
    add_body_p(doc, "Fieldwork equips trainees with specialised technical proficiencies that cannot be replicated in a simulated environment. Over the eight weeks, the trainee gained hands-on experience in Koha ILS holdings administration, RFID theft strip insertion, polypropylene book jacketing, PC power supply troubleshooting, and precision Ethernet cable crimping using industrial tools.")
    
    add_heading_3(doc, "1.3.3 Enhancement of Academic Achievement")
    add_body_p(doc, "Direct operational engagement clarifies academic coursework by connecting theoretical models to real-world performance metrics. Understanding how bibliographic records directly impact public WebOPAC search retrieval reinforces metadata accuracy, motivating higher academic dedication in advanced library informatics subjects.")
    
    add_heading_3(doc, "1.3.4 Development of Professional Work Ethics")
    add_body_p(doc, "Operating within a statutory state body cultivates punctuality, public accountability, interpersonal tact, and collaborative teamwork. Frontline counter duties during peak weekend borrowing hours taught patience, active listening, and calm de-escalation when managing patron inquiries or overdue fines.")
    
    add_heading_3(doc, "1.3.5 Preparing for Employment and Career Progression")
    add_body_p(doc, "For pre-service students, fieldwork provides crucial workplace socialization and professional networking. For in-service professionals like the trainee, the attachment broadens perspectives beyond university libraries, developing managerial readiness to lead modern, community-oriented information services.")
    
    add_heading_2(doc, "1.4 Organisation of the Report")
    add_body_p(doc, "This report is systematically divided into five main chapters, followed by references and appendices, in strict accordance with the guidelines of the Faculty of Information Management and the APA 7th edition manual:")
    
    ch_list = [
        ("Chapter 1: Introduction", "Covers the background of the industrial training programme, objectives of the report, significance of practical training, and structural organization."),
        ("Chapter 2: Organisational Information", "Examines the history, vision, mission, quality policies, organizational structure, divisional functions, branch networks, and supervisory personnel of PPAPP."),
        ("Chapter 3: Industrial Training Activities", "Provides a comprehensive, week-by-week account of tasks executed across technical, ICT, circulation, branch network, reference, and special project units, followed by a detailed analysis of competencies developed."),
        ("Chapter 4: Learning Outcomes and Achievements", "Synthesizes theoretical applications, personal and technical skills enhancement, comparative insights between academic and public libraries, and operational challenges overcome."),
        ("Chapter 5: Recommendations and Conclusion", "Offers actionable suggestions for the enhancement of the industrial training curriculum and host library operations, concluding with a summative reflection on professional growth."),
        ("References & Appendices", "Presents complete APA 7th edition bibliographic entries and supplementary documentation including placement forms, logbook summaries, MARC21 sample records, and project portfolios.")
    ]
    for c_title, c_desc in ch_list:
        p_ch = doc.add_paragraph(style='Normal')
        set_para_format(p_ch, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before_pt=2, space_after_pt=3, line_spacing=1.3)
        r_b = p_ch.add_run(f"• {c_title}: ")
        set_run_font(r_b, font_name="Arial", size_pt=11, bold=True)
        r_d = p_ch.add_run(c_desc)
        set_run_font(r_d, font_name="Arial", size_pt=11, bold=False)
        
    add_page_break(doc)


# ---------------------------------------------------------------------------
# Chapter 2: Organizational Information
# ---------------------------------------------------------------------------

def build_chapter_2(doc):
    """Builds Chapter 2: Organizational Information matching senior exemplar."""
    print("Building Chapter 2: Organizational Information...")
    
    add_heading_1(doc, "2.0 ORGANIZATIONAL INFORMATION")
    
    add_body_p(doc, "This chapter gives a detailed overview of the host organisation where the industrial training was completed, namely Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP). The discussion begins with an institutional history and corporate profile, followed by the vision, mission, and official quality standards. It subsequently details the administrative governance structure, departmental functions related to information management, the branch library network, and concludes with the student’s assigned schedule and key supervisory personnel.")
    
    add_heading_2(doc, "2.1 Overview of the Organization")
    add_body_p(doc, "Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP), known in English as the Penang Public Library Corporation, is a state statutory body established to deliver free public library services, digital literacy opportunities, and community reading programmes across the state of Penang. Operating under the administrative purview of the Penang State Government, PPAPP manages a comprehensive network comprising a central headquarters, regional branches, and mobile library units serving diverse urban, suburban, and rural populations.")
    
    add_body_p(doc, "The historical lineage of public library service in Penang dates back to October 1816 with the founding of the Prince of Wales Island Library (opened January 1817; early site unconfirmed due to wartime record losses), representing Malaysia's earliest colonial subscription library. The institution subsequently evolved into the Penang Library, operating inside the Victorian Penang Town Hall (1883–1905) and inside the upper wing of the Supreme Court building facing Farquhar Street and Light Street (1905–1972). In 1972, the Penang State Legislative Assembly passed the Penang Public Library Corporation Enactment 1972 (Enactment No. 2 of 1972), formally launching PPAPP in January 1973 as a state statutory body based at Dewan Sri Pinang until the 1990s. In the 1990s, headquarters operations were relocated from the island to Seberang Jaya on the mainland, occupying a purpose-built complex designed to facilitate centralised acquisition, technical processing, and regional logistics across all five administrative districts.")
    
    # Table 2.1 Corporate Information Summary
    add_table_title(doc, 1, "PPAPP Corporate Information Summary")
    t_corp_data = [
        ("Corporate Attribute", "Organizational Details & Specifications"),
        ("Official Name", "Perbadanan Perpustakaan Awam Pulau Pinang (Penang Public Library Corporation)"),
        ("Acronym", "PPAPP"),
        ("Legal Status", "State Statutory Body (Badan Berkanun Negeri) under Enactment No. 4 of 1973"),
        ("Headquarters Address", "JKR 2118, Jalan Perpustakaan, Seberang Jaya, 13700 Perai, Pulau Pinang"),
        ("Operating Hours", "Tuesday to Sunday: 9.30 AM - 6.00 PM (Closed on Mondays and Public Holidays)"),
        ("Official Web Portal", "https://www.penanglib.gov.my"),
        ("Automated Library System", "Koha Integrated Library System (Koha ILS) with WebOPAC"),
        ("Core Governance", "Board of Directors chaired by YB Dato' Dr. Mohamad bin Abdul Hamid (Deputy Chief Minister I of Penang)")
    ]
    t_corp = doc.add_table(rows=len(t_corp_data), cols=2)
    style_table(t_corp, col_widths=[2.4, 4.3], header_bg="F2F2F2")
    for r_idx, r_data in enumerate(t_corp_data):
        t_corp.rows[r_idx].cells[0].paragraphs[0].text = r_data[0]
        t_corp.rows[r_idx].cells[1].paragraphs[0].text = r_data[1]
    style_table(t_corp, col_widths=[2.4, 4.3], header_bg="F2F2F2")
    
    # Figure 2.1 Front of Library
    fig_front = REPO_ROOT / "media" / "report-figures" / "figure-1-1.jpg"
    if fig_front.exists():
        add_centered_image(doc, fig_front, width_inches=5.2)
        add_figure_caption(doc, 2, "The Front Facade and Main Entrance of PPAPP Headquarters in Seberang Jaya")
        
    add_body_p(doc, "PPAPP operates in strategic alignment with the Penang2030 vision, a comprehensive state development roadmap championing a family-focused, green, and smart state. Within this overarching framework, the corporation aligns its strategic goals through its formal Vision and Mission statements:")
    
    add_body_p(doc, "Vision: To be the premier catalyst for building a knowledgeable, progressive, and cultured reading society in Penang through state-of-the-art information infrastructure and inclusive learning services by 2030.", bold=False, italic=True)
    add_body_p(doc, "Mission: To acquire, preserve, and provide equitable access to comprehensive multilingual collections, deliver modern library technologies, and organize high-impact community literacy programmes that empower citizens of all ages.", bold=False, italic=True)
    
    # Figure 2.2 Vision & Mission
    fig_vm = REPO_ROOT / "media" / "report-figures" / "ppapp-visi-misi.jpg"
    if fig_vm.exists():
        add_centered_image(doc, fig_vm, width_inches=4.8)
        add_figure_caption(doc, 3, "PPAPP Official Vision and Mission Charter (Penang2030 Alignment)")
        
    add_body_p(doc, "To guarantee professional standards across all public touchpoints, PPAPP enforces a Client Charter (Piagam Pelanggan) and an institutional Quality Policy (Dasar & Objektif Kualiti), officially revised and approved on 30 January 2023. These standards establish rigorous quantitative performance benchmarks for daily library routines, as depicted in Figures 2.3 and 2.4.")
    
    # Figure 2.3 Client Charter
    fig_cc = REPO_ROOT / "media" / "report-figures" / "ppapp-piagam-pelanggan.jpg"
    if fig_cc.exists():
        add_centered_image(doc, fig_cc, width_inches=4.8)
        add_figure_caption(doc, 4, "PPAPP Official Client Charter (Piagam Pelanggan)")
        
    # Figure 2.4 Quality Policy
    fig_qp = REPO_ROOT / "media" / "report-figures" / "ppapp-dasar-objektif-kualiti.jpg"
    if fig_qp.exists():
        add_centered_image(doc, fig_qp, width_inches=4.8)
        add_figure_caption(doc, 5, "PPAPP Quality Policy and Operational Objectives (Dasar & Objektif Kualiti)")
        
    add_heading_2(doc, "2.2 Organisational Structure")
    add_body_p(doc, "The highest governing authority of PPAPP is resting with its Board of Directors, chaired by YB Dato' Dr. Mohamad bin Abdul Hamid who is guiding state policy directions and strategic community planning. The executive administration of PPAPP is headed by the Director (Pengarah), Puan Norlina binti Ahmad (Gred S12), who reports directly to the Board of Directors and oversees all strategic planning, budget allocation, personnel management, and public service operations across headquarters and the branch library network.")
    
    add_body_p(doc, "The administrative architecture of PPAPP is structured into three primary operating divisions: Bahagian Khidmat Pengurusan (BKP), Bahagian Pembangunan Sumber Maklumat (BPSM), and Bahagian Perkhidmatan Perpustakaan dan Rangkaian (BPPR). Figure 4 illustrates the complete official organizational hierarchy of PPAPP.")
    
    # Figure 4 Official Org Chart
    fig_org = REPO_ROOT / "media" / "report-figures" / "PPAPP_Organization_Chart_Combined.jpg"
    if fig_org.exists():
        add_centered_image(doc, fig_org, width_inches=5.8)
        add_figure_caption(doc, 4, "Official Organizational Chart of PPAPP (Chaired by YB Dato' Dr. Mohamad bin Abdul Hamid)")
        
    add_heading_2(doc, "2.3 Departmental Structure and Functions Related to Information Management")
    add_body_p(doc, "Information management at PPAPP represents an integrated operational pipeline connecting acquisition, bibliographic processing, digital systems, circulation, and outreach. The distinct functional roles of the operating divisions are detailed as follows:")
    
    add_heading_3(doc, "2.3.1 Bahagian Khidmat Pengurusan – Administrative and Financial Functions")
    add_body_p(doc, "This division manages corporate administration, human resources, financial accounting, building maintenance, and public relations. It coordinates staff recruitment, professional development, institutional tenders, and ensures that the physical premises comply with occupational safety and quality audit regulations.")
    
    add_heading_3(doc, "2.3.2 Unit Teknologi Maklumat (BTM) – Library Systems and Digital Access")
    add_body_p(doc, "Operating under the Management Services Division, the IT Division (Bahagian Teknologi Maklumat) maintains the core information and communications technology infrastructure. Headed by Assistant IT Officer Puan Asmah binti Ahmad (Gred FA6), BTM administers the Koha ILS server database, manages the local area network (LAN) and enterprise Wi-Fi, performs regular automated backups, troubleshoots staff workstations, and supports digital access channels including the WebOPAC, the eLib mobile lending platform, and national u-Pustaka services.")
    
    add_heading_3(doc, "2.3.3 Bahagian Pembangunan Sumber Maklumat – Collection Development and Technical Services")
    add_body_p(doc, "This division oversees collection development, acquisition budgeting, and technical processing. It operates the Unit Pendokumentasian dan Teknikal, where newly acquired books, serials, and multimedia are accessioned, catalogued using MARC21 and RDA standards, classified under the Dewey Decimal Classification, and physically processed with ownership stamps, RFID security tags, and spine labels before dispatch to public shelves or branch crates.")
    
    add_heading_3(doc, "2.3.4 Bahagian Perkhidmatan Perpustakaan dan Maklumat – User Services and Reference")
    add_body_p(doc, "This division manages frontline public services at headquarters, including the Circulation Unit (Unit Sirkulasi), the Information and Reference Counter on Level 2, and central reference collections. It oversees membership registration, borrowing transactions, interlibrary loans, research assistance, and daily stack maintenance.")
    
    add_heading_3(doc, "2.3.5 Bahagian Rangkaian Perpustakaan – Outreach and Network Services")
    add_body_p(doc, "This division coordinates the administration and logistics of PPAPP's extensive branch network across Penang's five administrative districts. It manages scheduled stock rotation via delivery vans, operates the Mobile Library Bus and MOBBY Children's Van, and conducts literacy carnivals in rural schools and community centres.")
    
    # Table 2.2 Departmental Structure & Functions (Senior Table 1 style)
    add_table_title(doc, 2, "Departmental Structure and Functions Related to Information Management")
    t_dept_data = [
        ("Division / Unit", "Main Functions (Library Management Perspective)"),
        ("Unit Pendokumentasian dan Teknikal (BPSM)", "Monitors acquisition intake, executes original and copy cataloguing in Koha ILS using MARC21/RDA, assigns DDC numbers and Sears subject headings, executes physical end-processing (stamping, 2.5 cm labeling, RFID tagging), and coordinates transit crates for branches."),
        ("Bahagian Teknologi Maklumat (BTM)", "Maintains server infrastructure, database integrity, Koha ILS administration, automated system backups via Acronis, hardware diagnostics, RJ45 network cabling, and public digital services (WebOPAC, eLib, u-Pustaka, eBayar)."),
        ("Unit Sirkulasi & Kaunter Perkhidmatan (BPPR)", "Executes book loans, returns, and renewals within 3-minute Client Charter KPI; registers new members (10-minute KPI); empties 24-hour drive-through drop boxes; collects overdue fines; and provides WebOPAC search guidance."),
        ("Unit Rujukan dan Dokumentasi (BPPR)", "Provides Level 2 research advisory; manages reference and government publications; facilitates legal document consultation; enforces Malaysian Copyright Act 1987 compliance; and conducts shelf-reading."),
        ("Bahagian Rangkaian Perpustakaan & Bergerak", "Coordinates regional service delivery across 7 district branches, deploys the Mobile Library Bus and MOBBY Van to rural communities, and conducts literacy outreach and reading carnivals in schools.")
    ]
    t_dept = doc.add_table(rows=len(t_dept_data), cols=2)
    style_table(t_dept, col_widths=[2.4, 4.3], header_bg="F2F2F2")
    for r_idx, r_data in enumerate(t_dept_data):
        t_dept.rows[r_idx].cells[0].paragraphs[0].text = r_data[0]
        t_dept.rows[r_idx].cells[1].paragraphs[0].text = r_data[1]
    style_table(t_dept, col_widths=[2.4, 4.3], header_bg="F2F2F2")
    
    add_heading_2(doc, "2.4 Student’s Assigned Departments and Units")
    add_body_p(doc, "To achieve comprehensive exposure to all aspects of state public library administration, the trainee was placed on a structured eight-week rotational schedule designed by host supervisor Cik Norma binti Abdullah @ Omar. Table 2.3 outlines the weekly distribution of departments, operational focus, and learning scopes.")
    
    # Table 2.3 8-Week Rotational Schedule (Senior Table 2 style)
    add_table_title(doc, 3, "Eight-Week Industrial Training Rotational Schedule")
    t_rot_data = [
        ("Week", "Main Department(s)", "General Focus of Activities"),
        ("Week 1\n(27 – 31 July 2026)", "Unit Pendokumentasian dan Teknikal (BPSM)", "Orientation to public library technical workflows; copy cataloguing in Koha ILS (MARC21/RDA); DDC classification; physical end-processing (ownership stamping, RFID strip embedding, spine labeling); packing transit crates for regional branches."),
        ("Week 2\n(3 – 7 Aug 2026)", "Bahagian Teknologi Maklumat (BTM)", "Workstation hardware diagnostics; internal dust cleaning; RAM (8GB DDR4) and PSU upgrades; system disk imaging via Acronis/Ventoy; RJ45 network cabling and crimping."),
        ("Week 3\n(10 – 15 Aug 2026)", "Unit Sirkulasi (BPPR)", "Public counter loan/return operations adhering to 3-minute KPI; new member registration; 24-hour drive-through drop box clearing; overdue fine receipting; touchscreen WebOPAC assistance; new arrival display setup; weekend children's literacy activities."),
        ("Week 4\n(18 – 22 Aug 2026)", "Bahagian Rangkaian Perpustakaan & Bergerak", "Regional branch deployments (Penanti, Bertam, Pekan Bagan Ajam); community collection analysis matching the 45:35:10:10 multilingual quota; branch transit distribution; rural reading service models; mobile library outreach."),
        ("Weeks 3-4\n(Inter-unit)", "Program Galakan Membaca & Outreach", "Primary school outreach deployments; puppet storytelling sessions at SK Permatang Pasir; encyclopedia treasure hunt and 50+ new member registrations at SK Macang Bubok reading carnival."),
        ("Week 5\n(26 – 30 Aug 2026)", "Bahagian Perkhidmatan Perpustakaan (HQ & Cawangan)", "Multi-sensory room equipment support; mobile library loans; Level 2 Reference Desk inquiries; assisting academic researchers at the Level 2 Reference Desk; National Day exhibition preparation and airport promotional showcase."),
        ("Week 6\n(31 Aug – 5 Sept 2026)", "Program Galakan Membaca & Cawangan", "National Day (Hari Kebangsaan) celebration booth at Padang Kota Lama; curating historical hero showcases; conducting Tadika KEMAS storytelling; school delegation briefing; branch collection re-shelving."),
        ("Weeks 7-8\n(8 – 18 Sept 2026)", "Unit Projek Khas & ICT", "Special Project: Planning and producing an interactive 360-degree virtual tour of the PPAPP branch network; eye-level panoramic photography across 7 branches; 10-hour coding sprint at BDL on Malaysia Day; equirectangular stitching; hotspot linking; final presentation to BTM IT officers.")
    ]
    t_rot = doc.add_table(rows=len(t_rot_data), cols=3)
    style_table(t_rot, col_widths=[1.1, 2.2, 3.4], header_bg="F2F2F2")
    for r_idx, r_data in enumerate(t_rot_data):
        t_rot.rows[r_idx].cells[0].paragraphs[0].text = r_data[0]
        t_rot.rows[r_idx].cells[1].paragraphs[0].text = r_data[1]
        t_rot.rows[r_idx].cells[2].paragraphs[0].text = r_data[2]
    style_table(t_rot, col_widths=[1.1, 2.2, 3.4], header_bg="F2F2F2")
    
    # Table 2.4 Supervisory Team
    add_table_title(doc, 4, "Key PPAPP Supervisory and Mentoring Personnel")
    t_sup_data = [
        ("Name", "Official Designation & Department", "Supervisory & Mentoring Role"),
        ("Puan Norlina binti Hj. Ahmad", "Pengarah (Director), Gred S12, Pejabat Pengarah", "Head of Host Organization; executive oversight of training governance and institutional policies."),
        ("Cik Norma binti Abdullah @ Omar", "Pustakawan, Gred S9, Bahagian Khidmat Pengurusan", "Overall Host Supervisor (Pembimbing Industri) and UiTM Liaison; designed the rotational schedule and verified weekly progress."),
        ("Puan Hasliza binti Abd Majid", "Pembantu Pustakawan, Gred S3 (TBK2), Unit Teknikal", "Divisional Mentor for Koha cataloguing, MARC21 bibliographic tagging, and DDC subject classification."),
        ("Encik Parmeswaran A/L Balasubramaniam", "Pembantu Pustakawan, Gred S1, Unit Teknikal", "Supervisor for physical book end-processing, property stamping, RFID security tagging, and plastic jacketing."),
        ("Puan Asmah binti Ahmad", "Penolong Pegawai Teknologi Maklumat, Gred FA6, BTM", "Supervisor for IT diagnostics, hardware maintenance, RJ45 network cabling, and server infrastructure."),
        ("Encik Hairul Fikri bin Omar", "Penolong Pegawai Teknologi Maklumat, Gred FA5, BTM", "Mentor for Koha Systems Administration and Server Maintenance"),
        ("Branch Library Officers", "Pembantu Pustakawan, Gred S1, Bahagian Rangkaian", "Mentors for Regional Branch Operations and Community Outreach")
    ]
    t_sup = doc.add_table(rows=len(t_sup_data), cols=3)
    style_table(t_sup, col_widths=[1.8, 2.5, 2.4], header_bg="F2F2F2")
    for r_idx, r_data in enumerate(t_sup_data):
        t_sup.rows[r_idx].cells[0].paragraphs[0].text = r_data[0]
        t_sup.rows[r_idx].cells[1].paragraphs[0].text = r_data[1]
        t_sup.rows[r_idx].cells[2].paragraphs[0].text = r_data[2]
    style_table(t_sup, col_widths=[1.8, 2.5, 2.4], header_bg="F2F2F2")
    
    add_page_break(doc)


print("Chapter 1 and Chapter 2 builders appended.")

# ---------------------------------------------------------------------------
# Chapter 3: Industrial Training Activities
# ---------------------------------------------------------------------------

def build_chapter_3(doc):
    """Builds Chapter 3: Industrial Training Activities matching senior exemplar and user's exact hierarchy."""
    print("Building Chapter 3: Industrial Training Activities...")
    
    add_heading_1(doc, "3.0 INDUSTRIAL TRAINING ACTIVITIES")
    
    # Introductory overview paragraph (Senior report signature feature)
    add_body_p(doc, "This chapter outlines the comprehensive activities, practical tasks, and professional responsibilities undertaken during the eight-week industrial training at Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP). The training provided extensive hands-on experience in public library operations, enabling the practical application of classroom theories in a real-world statutory library environment. By actively engaging in technical cataloguing, ICT infrastructure maintenance, frontline circulation, regional branch logistics, reference assistance, community reading outreach, and a specialized virtual tour project, the trainee developed a robust understanding of modern library and information management practices.")
    
    # 3.1 Overview
    add_heading_2(doc, "3.1 Overview of Training Schedule and Department Rotations")
    add_body_p(doc, "The industrial training commenced on Monday, 27 July 2026 and concluded on Friday, 18 September 2026. The trainee adhered strictly to the standard operational working hours from 8.00 in the morning until 5.00 in the evening, Monday through Friday, recording daily arrival and departure times in the official departmental register. Over the eight-week period, the trainee rotated systematically through six functional divisions, operating under the direct supervision of experienced divisional mentors.")
    
    # Figure 7: Training Schedule Image
    fig_sched = REPO_ROOT / "media" / "report-figures" / "training-schedule.jpeg"
    if fig_sched.exists():
        add_centered_image(doc, fig_sched, width_inches=5.2)
        add_figure_caption(doc, 7, "Approved Eight-Week Departmental Rotational Schedule at PPAPP Headquarters")

    # 3.2 Unit Pendokumentasian dan Teknikal (Week 1)
    add_heading_2(doc, "3.2 Unit Pendokumentasian dan Teknikal (Week 1)")
    add_body_p(doc, "In Week 1, I worked in the Technical Room under the Information Resource Development Division to prepare new books before they went onto the public shelves. My first week was busy and highly engaging. Senior cataloguing staff showed me how new books are checked, stamped, labelled and placed into the computer system.")
    
    # 3.2.1
    add_heading_3(doc, "3.2.1 Bibliographic Record Creation in Koha ILS")
    add_body_p(doc, "Supervised by Puan Hasliza binti Abd Majid, I typed computer records in the Koha library system for five brand new book titles with 76 physical copies. Typing book details required careful eyes and sustained concentration. We followed standard MARC21 and RDA rules so that every detail about the book was saved correctly.")
    
    add_body_p(doc, "Identifiers and Access Points. I typed the 13-digit ISBN number in tag 020, the main author name in tag 100 and other helper authors or editors in tag 700. Author names were checked carefully against authority records. Saving author names correctly helps readers search for their favorite writers in the online catalogue.")
    
    add_body_p(doc, "Title and Publication Statement. I typed the exact book title and writer credit in tag 245, followed by publisher name, town and printing year in tag 264. Book titles were typed without spelling mistakes. This updated tag 264 replaced the older AACR2 tag 260 that libraries used in the past.")
    
    add_body_p(doc, "RDA Content, Media and Carrier Types. We typed code 336 for text content, code 337 for unmediated paper media and code 338 for book carrier format so the computer knows it is a paper book. Format codes were saved properly. These codes help library search screens show whether an item is a paper book, a computer file or a video disc.")
    
    # Figure 8: Koha Cataloguing Screenshot
    fig_koha = REPO_ROOT / "media" / "report-figures" / "koha-cataloguing-interface.png"
    if fig_koha.exists():
        add_centered_image(doc, fig_koha, width_inches=5.2)
        add_figure_caption(doc, 8, "Koha ILS Bibliographic Cataloguing Interface (MARC21 Record Entry)")

    # 3.2.2
    add_heading_3(doc, "3.2.2 Subject Indexing and Classification")
    add_body_p(doc, "We picked subject words from the Sears List of Subject Headings and saved them into MARC21 tag 650 so people can search by topic like science or history. Subject words matched book stories well. Then I used Dewey Decimal Classification number tables to give each book a call number sticker, checking Koha shelves so two different books never got the exact same number.")

    # 3.2.3
    add_heading_3(doc, "3.2.3 Holdings Creation and Barcode Generation")
    add_body_p(doc, "After typing the book information, I made 76 copy records in Koha using code 942 for book type and code 952 for barcode numbers, shelf locations and home branch names. Every book got its own barcode sticker. I also took sharp digital photos of the front covers and uploaded them into Koha so children can see pictures of the book covers on the search screen.")

    # 3.2.4
    add_heading_3(doc, "3.2.4 Physical End-Processing")
    add_body_p(doc, "Under the kind guidance of Encik Parmeswaran A/L Balasubramaniam, I prepared all 76 physical books by hand so they would stay strong and safe from thieves. Hand processing required patient work. Each step was done carefully to protect the pages from tearing when hundreds of readers borrow them over several years.")
    
    add_body_p(doc, "Ownership Stamping. We stamped the official PPAPP ink stamp onto the title page and on a secret page inside the book to prove the book belongs to PPAPP. Stamping required steady hands. Putting ink stamps in secret spots stops dishonest people from stealing books or tearing out pages.")
    
    add_body_p(doc, "Labeling and Security Tagging. We pasted call number stickers on the book spines and stuck barcode labels exactly 2.5 cm from the bottom edge of the back cover, hiding thin RFID security strips inside the spine gap. Barcode scanners read the numbers instantly. If someone tries to walk out of the door without borrowing the book, the security gates ring loudly.")
    
    add_body_p(doc, "Preservation Jacketing. Expensive books that cost more than RM100.00 were wrapped with clear plastic covers using scissors and tape to keep them safe from dirty fingers. Clear plastic covers looked very tidy. Wrapping keeps the cover pictures bright and stops rain or spilled juice from ruining expensive library books.")

    # 3.2.5
    add_heading_3(doc, "3.2.5 Branch Transit and Distribution")
    add_body_p(doc, "When all 76 books were ready, I sorted them into wooden boxes for different town branches, scanned them in Koha to show they were travelling and packed them into heavy crates. Carrying heavy boxes took teamwork. Encik Zambri explained how delivery vans drive along fixed roads every week to drop off new books at library branches across Penang.")

    # 3.2.6 (NEW: What I Have Learned)
    add_heading_3(doc, "3.2.6 What I Have Learned Through Technical and Cataloguing Activities")
    add_body_p(doc, "Working in the technical unit taught me that meticulous bibliographic record entry is directly determining whether readers can discover books on public search screens. A single typographical slip in an author access point or call number can make a physical volume invisible to patrons. Precision in MARC21 coding is essential.")
    add_body_p(doc, "I also gained a clear practical appreciation of Resource Description and Access (RDA) compared to older AACR2 rules, noticing how eliminating Latin abbreviations like 'et al.' or 's.l.' makes information transparent for school pupils. Modern standards help young readers understand catalogue records without confusion. Furthermore, executing physical processing by hand showed me that book preservation begins the moment new items enter the library. Embedding RFID strips inside spine cavities and wrapping valuable books in polypropylene film protects public investments against long-term physical deterioration.")

    # 3.3 Bahagian Teknologi Maklumat (Week 2)
    add_heading_2(doc, "3.3 Bahagian Teknologi Maklumat (Week 2)")
    add_body_p(doc, "In Week 2, I worked in the computer room with Assistant IT Officer Puan Asmah binti Ahmad to learn how library computers, wires and websites are kept running smoothly. Fixing computers was very interesting. I learned what to do when desktop PCs become slow, screen displays freeze or internet cables stop working.")

    # 3.3.1
    add_heading_3(doc, "3.3.1 PC Hardware Maintenance and Diagnostics")
    add_body_p(doc, "I cleaned dusty desktop computers used by library staff and visitors, blowing out thick gray dust from inside metal cases using an electric air blower and soft brush. Cleaning dust kept PCs cool. I also put in bigger 8 GB memory sticks and replaced broken power supply boxes so the computers turned on quickly without shutting down.")

    # 3.3.2
    add_heading_3(doc, "3.3.2 System Image Backup and Recovery")
    add_body_p(doc, "To fix broken computers fast without reinstalling Windows for hours, I copied complete backup files onto an external SSD drive using Acronis True Image software booted from a Ventoy USB stick. Backup software worked like magic. Copying the ready-made backup file fixed a broken computer in just ten minutes instead of wasting half a day installing software by hand.")

    # 3.3.3
    add_heading_3(doc, "3.3.3 Network Infrastructure: RJ45 Cabling and Testing")
    add_body_p(doc, "I made five brand new blue internet cables for second-floor staff desks because the old wires had broken plastic clips. Making cables took good concentration. I untwisted the eight colorful tiny wires, put them in the RJ45 network cabling color order, squeezed them into clear RJ45 plugs with metal crimper pliers and tested them on a cable tester with blinking green lights.")

    # 3.3.4

    # 3.3.5 (NEW: What I Have Learned)
    add_heading_3(doc, "3.3.5 What I Have Learned Through Information Technology Activities")
    add_body_p(doc, "My time with the IT division revealed that modern public libraries are completely reliant upon resilient hardware and network infrastructure to deliver seamless community services. Without stable local networks and well-maintained workstations, frontline borrowing counters and catalogue lookup screens instantly grind to a halt. IT reliability is the library lifeline.")
    add_body_p(doc, "I learned that preventative hardware maintenance, such as regular dust extraction and power supply diagnostics, significantly extends computer lifespans while averting unexpected service disruptions. In addition, mastering disk imaging with Acronis and Ventoy demonstrated how automated systems administration saves hundreds of productive staff hours. Terminating Cat6 network cables taught me that even physical wiring requires exact engineering precision to prevent data packet collisions across the library network.")

    # 3.4 Unit Sirkulasi (Week 3)
    add_heading_2(doc, "3.4 Unit Sirkulasi (Week 3)")
    add_body_p(doc, "Week 3 was spent at the front borrowing desk on the ground floor of Seberang Jaya library under the guidance of Cik Ummil Khairiah binti Azhar and Encik Yusri. Counter work kept us busy. Working at the front counter gave me the chance to talk to real visitors, stamp due dates and help people borrow books.")

    # 3.4.1
    add_heading_3(doc, "3.4.1 Public Counter Operations")
    add_body_p(doc, "I entered patron IDs in Koha and scanned book barcodes using laser barcode guns to borrow, return and renew books within the three-minute quality rule. Scanning books was very fast. I also checked identity cards, registered new borrower accounts for school children and reminded parents that they could borrow 5 books for 21 days.")

    # 3.4.2
    add_heading_3(doc, "3.4.2 Overdue and Fine Management")
    add_body_p(doc, "Every morning before the main doors opened at 9.30 AM, I emptied books dropped into the outside drive-through return box and scanned them into Koha. Sorting returned books took good speed. When visitors returned overdue books, I counted their small late fines, collected cash, printed official receipts and stacked books neatly onto rolling trolleys.")

    # 3.4.3
    add_heading_3(doc, "3.4.3 OPAC Assistance and User Advisory")
    add_body_p(doc, "I helped library visitors, especially elderly people and primary school kids, use the touchscreen computers to find books by typing author names and book titles. Visitors smiled and said thank you. Once the computer screen showed the correct shelf number, I walked with visitors to the second-floor shelves to help them pick the exact storybook they wanted.")

    # 3.4.4
    add_heading_3(doc, "3.4.4 New Book Intake and Display Preparation")
    add_body_p(doc, "When fresh boxes of books arrived from the technical room, I scanned them into Koha to show they were ready for readers, stuck date-due slips in the back and arranged them on front display stands. Front display stands looked colorful and neat. Putting attractive covers right near the entrance made visitors stop and pick up exciting new books to take home.")

    # 3.4.5 (NEW: What I Have Learned)
    add_heading_3(doc, "3.4.5 What I Have Learned Through Frontline Circulation Activities")
    add_body_p(doc, "Operating at the circulation counter taught me that frontline librarianship demands a delicate balance between transaction speed and courteous customer service. While PPAPP Client Charter mandates finishing borrowing transactions within three minutes, patrons remember the warmth, smile and patience of the library staff far longer than pure efficiency. Friendly customer service builds community trust.")
    add_body_p(doc, "I also learned effective conflict de-escalation strategies when collecting overdue fines from unhappy patrons, realizing that transparently showing computer loan dates and explaining library regulations calmly dissolves tension quickly. Furthermore, assisting seniors and schoolchildren at the WebOPAC touchscreen kiosks taught me that user guidance is most effective when librarians step out from behind the counter to guide patrons directly to physical stack aisles.")

    # 3.5 Bahagian Rangkaian Perpustakaan (Week 4)
    add_heading_2(doc, "3.5 Bahagian Rangkaian Perpustakaan (Week 4)")
    add_body_p(doc, "In Week 4, I travelled with the library network team to visit small neighborhood library branches across mainland Penang, including Penanti, AEON Mall Alma, Digital Tasek Gelugor, Pekan Bagan Ajam and Bertam. Riding in the van was exciting. Seeing different branches showed me how a central library supports small neighborhood reading rooms in different towns.")

    # 3.5.1
    add_heading_3(doc, "3.5.1 Branch Library Deployments")
    add_body_p(doc, "At small town libraries like Penanti, Pekan Bagan Ajam and Bertam, I helped branch workers open doors in the morning, answer visitor questions and arrange books neatly on the metal shelves. Morning routines were finished quickly. These visits showed me that even a tiny library with just two workers can provide warm and helpful service to local kampung families.")

    # 3.5.2
    add_heading_3(doc, "3.5.2 Community Branch Service Models")
    add_body_p(doc, "I noticed that small town branches buy books that match what local kampung families like to read most, such as Malay novels, colorful picture books, recipe books and school exam revision guides. Books matched what village people wanted. These cozy branches save families time and bus money because they do not have to travel all the way to Seberang Jaya to borrow books.")

    # 3.5.3 (NEW: What I Have Learned)
    add_heading_3(doc, "3.5.3 What I Have Learned Through Regional Branch Operations")
    add_body_p(doc, "Observing regional branch operations demonstrated how community libraries serve as irreplaceable cultural and educational lifelines for suburban and rural communities. Branch libraries bridge the physical divide by bringing quality reading resources right into neighborhoods, saving families from travelling long distances to headquarters. Community libraries bring education to doorsteps.")
    add_body_p(doc, "I learned that managing a small branch library requires versatile staff members who can handle opening routines, circulation, reader advisory, shelf tidying and facility maintenance simultaneously with limited staffing. In addition, I saw how collection acquisition ratios (45% Malay, 35% English, 10% Chinese and 10% Tamil) must be thoughtfully adapted to reflect the exact demographic profile and literacy needs of each neighborhood.")

    # 3.6 Library Outreach and Community Programmes (Weeks 3-4)
    add_heading_2(doc, "3.6 Library Outreach and Community Programmes (Weeks 3-4)")
    add_body_p(doc, "During Weeks 3 and 4, I joined two school reading visits where library vans drove out to primary schools to get young boys and girls excited about reading books. School visits were noisy and happy. Meeting cheerful pupils in their school halls was one of the most enjoyable parts of my entire eight-week industrial training.")

    # 3.6.1
    add_heading_3(doc, "3.6.1 Primary School Storytelling and Puppet Outreach Sessions")
    add_body_p(doc, "At SK Permatang Pasir, our outreach team set up colorful exhibition tables, held fun hand-puppet storytelling shows for more than 40 young pupils and showed older students how to find facts in reference books. Pupils laughed and clapped their hands enthusiastically. We also demonstrated to primary teachers how to download free children e-books on their smartphones using the state eLib application.")

    # 3.6.2
    add_heading_3(doc, "3.6.2 Regional Reading Carnival and On-Site Registration")
    add_body_p(doc, "On 19 August 2026, our team joined a major regional reading carnival at SK Macang Bubok involving three cluster primary schools, where I conducted an interactive treasure hunt game using large print encyclopedias. Searching for answers in reference books was thrilling for pupils. During the carnival, our team successfully registered over 50 new primary pupils for free Koha library memberships, printing official membership cards on the spot.")

    # 3.6.3 (NEW: What I Have Learned)
    add_heading_3(doc, "3.6.3 What I Have Learned Through Community Outreach Activities")
    add_body_p(doc, "Participating in school reading outreach taught me that public libraries cannot remain passive institutions waiting for readers to visit; they must actively venture into the community to ignite an early passion for reading. Stepping out into school halls brings books directly to young minds who might never visit a physical library otherwise. Outreach actively creates new readers.")
    add_body_p(doc, "I learned that using creative engagement tools, such as hand puppets and expressive vocal storytelling, breaks down reading intimidation and makes literature immensely fun for young children. Furthermore, running the encyclopedia treasure hunt revealed that gamifying information retrieval teaches children research skills naturally while building their confidence to explore reference collections independently.")

    # 3.7 Bahagian Perkhidmatan Perpustakaan - Headquarters Operations (Week 5)
    add_heading_2(doc, "3.7 Bahagian Perkhidmatan Perpustakaan - Headquarters Operations (Week 5)")
    add_body_p(doc, "In Week 5, I worked upstairs at the Level 2 Reference Desk and open quiet study halls in Seberang Jaya to help visitors search for difficult facts. The reference floor was quiet. Working on the reference floor helped me understand how university students, school teachers and writers find historical papers and old records.")

    # 3.7.1
    add_heading_3(doc, "3.7.1 Reference Desk Inquiries and Research Help")
    add_body_p(doc, "I helped university students and local researchers find specialized reference publications at the Level 2 Reference Desk, including official government gazettes, historical records, and local publications. Reference books were handled gently. Whenever researchers requested photocopies of reference pages, I followed the Malaysian Copyright Act 1987 rules so that no delicate volumes were damaged by photocopying machines.")

    # 3.7.2
    add_heading_3(doc, "3.7.2 Stack Maintenance and Shelf-Reading")
    add_body_p(doc, "Every morning I checked the book shelves on Level 1 and Level 2, reading the number stickers from left to right to put wrongly placed books back into their correct order. Shelf checking kept all books tidy. When I spotted books with torn covers or loose pages, I wrote down their titles and sent them to the technical room for tape repair.")

    # 3.7.3 (NEW: What I Have Learned)
    add_heading_3(doc, "3.7.3 What I Have Learned Through Reference and Stack Maintenance Activities")
    add_body_p(doc, "Working at the Level 2 Reference Desk taught me that conducting an effective reference interview is essential for identifying a researcher's true information need. Patrons often ask broad or vague questions initially, requiring librarians to ask thoughtful, open-ended questions to pinpoint the exact historical gazette, government report or map required. Thoughtful questioning uncovers genuine research goals.")
    add_body_p(doc, "I also developed a deep respect for collection care and intellectual property compliance under the Malaysian Copyright Act 1987, ensuring reference volumes are preserved physically while protecting legal publication rights. In addition, daily stack shelf-reading reinforced the fundamental library truth that a misplaced book on the shelf is practically a lost book, proving that systematic shelf tidiness is the foundation of user discovery.")

    # 3.8 Program Galakan Membaca & Sambutan Hari Kebangsaan (Week 6)
    add_heading_2(doc, "3.8 Program Galakan Membaca & Sambutan Hari Kebangsaan (Week 6)")
    add_body_p(doc, "Week 6 happened during Malaysia National Day Merdeka celebrations, so I helped the Reading Promotion Unit decorate the library and run fun holiday events for visiting children. Flying Malaysian flags looked beautiful everywhere. Many families brought their children to the library during the school holidays to see the patriotic exhibitions and join fun games.")

    # 3.8.1
    add_heading_3(doc, "3.8.1 Historical Exhibition Design and Merdeka Displays")
    add_body_p(doc, "We set up glass display cases in the main lobby showing black-and-white photos of independence heroes, old newspaper clippings and written stories about how Malaysia became an independent nation in 1957. Old photos looked proud and inspiring. Many visiting parents and children stopped to read about the brave leaders who built our country.")

    # 3.8.2
    add_heading_3(doc, "3.8.2 Community Engagement: Merdeka Colouring Contest and History Quiz")
    add_body_p(doc, "I helped run a Merdeka coloring contest for small children and a Malaysian history quiz for secondary school students during the school holidays, giving away cute pin badges and free storybooks to winners. Children colored their flag pictures happily. Helping run these contests taught me how to speak clearly to big groups of excited children.")

    # 3.8.3 (NEW: What I Have Learned)
    add_heading_3(doc, "3.8.3 What I Have Learned Through National Day Reading Promotion Activities")
    add_body_p(doc, "Coordinating National Day celebrations showed me that public libraries are vital cultural institutions that foster civic pride, historical consciousness and community unity. Designing thematic exhibitions connects historical archives with public audiences, transforming dusty historical records into vibrant visual learning experiences. Cultural exhibitions make history accessible to families.")
    add_body_p(doc, "I also acquired practical event management skills, discovering that running children's coloring contests and quizzes during peak school holiday periods requires meticulous logistical planning, clear stage announcements and calm crowd management. Collaborating closely with colleagues from different units reinforced the value of inter-departmental teamwork in delivering successful large-scale community events.")

    # 3.9 Special Project: 360-Degree Virtual Tour of PPAPP Branch Network (Weeks 7-8)
    add_heading_2(doc, "3.9 Special Project: 360-Degree Virtual Tour of PPAPP Branch Network (Weeks 7-8)")
    add_body_p(doc, "During the last two weeks of my attachment, I worked with the IT unit to make a 360-degree round photo tour of library branches so people can look inside library rooms on the internet. Making virtual tours was super fun. The goal was to let children and parents see the nice reading rooms before they visit in person.")

    # 3.9.1
    add_heading_3(doc, "3.9.1 Planning and Panoramic Photography")
    add_body_p(doc, "After studying building floor drawings with IT staff, I stood in the middle of rooms with a special round camera on a tall metal tripod to take 360-degree panoramic photos of doors, counters, reading rooms, computer labs and children play areas. The camera took wide round pictures. We took photos when fewer people were around so that no visitor faces appeared in public photos on the web.")

    # 3.9.2
    add_heading_3(doc, "3.9.2 Tour Assembly and Presentation")
    add_body_p(doc, "I loaded the round photos into virtual tour software on the computer, adding clickable arrow buttons, room name tags and drop-down menus so online viewers can walk through library rooms with mouse clicks. Moving through rooms on screen felt realistic. On Malaysia Day (Wednesday 16 September 2026), our student team conducted an intensive ten-hour coding sprint at Butterworth Digital Library from 10.00 AM to 8.00 PM, clearing all image-stitching backlogs, removing tripod nadir shadows and configuring JavaScript navigation arrows across all branch tours. On Friday 18 September 2026, because supervisor Cik Norma was away on other official commitments, our team delivered the official Final Project Presentation of the PPAPP 360-Degree Virtual Tour System at 10.30 AM before all Information Technology Division officers and Encik Syariful Nahar from collection management, demonstrating live navigation across seven branches directly on our laptops and smartphones, receiving warm commendations and formally handing over the GitHub repository (github.com/aplikasi-perpustakaan).")
    
    # Figure 9: Virtual Tour QR Code Portal
    fig_qr = REPO_ROOT / "media" / "report-figures" / "ppapp_virtual_tour_card.png"
    if fig_qr.exists():
        add_centered_image(doc, fig_qr, width_inches=4.2)
        add_figure_caption(doc, 9, "Interactive QR Code Access to PPAPP 360° Virtual Tour Prototype")

    # 3.9.3 (NEW: What I Have Learned)
    add_heading_3(doc, "3.9.3 What I Have Learned Through the 360-Degree Virtual Tour Project")
    add_body_p(doc, "Leading the 360-degree virtual tour project taught me how immersive digital technology can revolutionize library promotion and remote accessibility. Prospective visitors, remote school students and researchers can now explore library spaces, browse room layouts and locate facilities online before ever stepping through the physical doors. Digital tours eliminate spatial barriers.")
    add_body_p(doc, "I gained practical mastery of panoramic photography and image stitching, while learning crucial ethical considerations regarding patron privacy when shooting in public facilities. Furthermore, presenting the completed interactive virtual tour to Director Puan Norlina and senior supervisors enhanced my executive presentation skills, demonstrating how trainees can contribute lasting digital innovations to their host organization.")

    # 3.10 Summary of Competencies Applied
    add_heading_2(doc, "3.10 Summary of Competencies Applied")
    add_body_p(doc, "During my eight weeks of training, I combined university library lessons with practical computer and customer service skills, including typing MARC21 book records, arranging DDC numbers, cleaning computer parts, making internet cables, helping counter visitors and building a 360-degree virtual tour. My practical skills grew bigger every week. Learning these skills alongside my 18 years of university library work prepared me to be a better library helper in the future.")
    
    add_page_break(doc)


print("Chapter 3 builder appended.")

# ---------------------------------------------------------------------------
# Chapter 4: Learning Outcomes and Achievements
# ---------------------------------------------------------------------------

def build_chapter_4(doc):
    """Builds Chapter 4: Learning Outcomes and Achievements matching senior exemplar."""
    print("Building Chapter 4: Learning Outcomes and Achievements...")
    
    add_heading_1(doc, "4.0 LEARNING OUTCOMES AND ACHIEVEMENTS")
    
    # Introductory overview paragraph (Senior report signature feature)
    add_body_p(doc, "This chapter discusses what was learnt, personal growth experienced, and the professional accomplishments achieved during the eight-week industrial training at Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP). The discussion connects the activities, tasks, and responsibilities detailed in Chapter 3 with the theoretical knowledge, practical skills, and professional values gained throughout the placement. It demonstrates how engagement in technical cataloguing, ICT maintenance, frontline circulation, reference inquiries, community outreach, and the virtual tour project contributed to comprehensive professional development. In addition, this chapter provides an analytical comparative matrix between academic and public library paradigms, highlights major accomplishments, and evaluates operational challenges overcome.")
    
    add_heading_2(doc, "4.1 Reflection on Learning Outcomes")
    add_body_p(doc, "The industrial training program is structured to fulfill the Course Learning Outcomes (CLOs) of IML310, linking psychomotor execution (CLO1), cognitive process explanation (CLO2), problem-solving proposals (CLO3), and affective workplace interaction (CLO4). Table 4.1 synthesizes the operational activities executed across departments with their direct learning outcomes.")
    
    # Table 4.1 Learning Outcomes by Department (Senior Table 3 style)
    add_table_title(doc, 5, "Summary of Learning Outcomes by Department – PPAPP Industrial Training")
    t_lo_data = [
        ("Week / Department", "Key Tasks and Activities", "Main Learning Outcomes (Knowledge, Skills, Attitude)"),
        ("Week 1:\nUnit Pendokumentasian dan Teknikal", "Creating and editing MARC21/RDA bibliographic records in Koha ILS; assigning DDC 23rd edition class numbers; Sears subject indexing; ownership stamping, 2.5 cm labeling, RFID theft strip insertion, and polypropylene jacketing.", "Deepened mastery of bibliographic metadata standards; recognized the necessity of zero-error data input for OPAC discoverability; acquired manual dexterity and speed in physical preservation; cultivated high attention to detail."),
        ("Week 2:\nBahagian Teknologi Maklumat (BTM)", "Performing workstation dust blow-out, 8GB DDR4 RAM and PSU upgrades; deploying disk images using Acronis via Ventoy UEFI USB; fabricating Cat6 RJ45 network cables.", "Gained practical troubleshooting capability in PC hardware diagnostics; mastered rapid automated OS deployment; developed precision in network cable crimping and continuity testing; appreciated the foundational role of ICT in modern libraries."),
        ("Week 3:\nUnit Sirkulasi (Circulation)", "Managing loan, return, and renewal transactions within 3-minute KPI; clearing 24-hour drive-through drop boxes; collecting overdue fines; assisting patrons on touchscreen WebOPAC kiosks; arranging new book displays.", "Honed frontline customer service and de-escalation skills; increased confidence when communicating with diverse patrons; developed speed in barcode/RFID scanning; understood the critical interdependence between circulation and cataloguing."),
        ("Week 4:\nBahagian Rangkaian Perpustakaan", "Deploying to regional community branches (Penanti, Bertam, Bagan Ajam); analyzing localized collection profiles matching the 45:35:10:10 language quota; processing branch transit crates.", "Gained insights into community-specific information needs; observed how regional branches reduce economic barriers for rural families; appreciated supply chain logistics in multi-branch public library networks."),
        ("Weeks 3-4:\nProgram Galakan Membaca (Outreach)", "Conducting puppet storytelling at SK Permatang Pasir; organizing encyclopedia treasure hunt games and registering 50+ new student memberships at SK Macang Bubok reading carnival.", "Developed public speaking and group facilitation abilities; learned creative approaches to engage young children; recognized the social responsibility of public libraries in fostering early literacy."),
        ("Week 5:\nBahagian Perkhidmatan Perpustakaan (HQ)", "Staffing the Level 2 Reference Desk; retrieving specialized reference publications and government gazettes; enforcing Copyright Act 1987 compliance during copying; systematic stack shelf-reading.", "Mastered reference interview techniques for academic and research inquiries; developed respect for collection preservation and copyright boundaries; acquired discipline in shelf-reading."),
        ("Week 6:\nProgram Galakan Membaca (Merdeka)", "Curating the National Day historical exhibition in the lobby; displaying independence hero biographies; coordinating children’s colouring contests and secondary school Merdeka history quizzes.", "Enhanced event management, exhibition curation, and community engagement skills; strengthened teamwork under holiday crowd pressures; demonstrated pride in national historical heritage."),
        ("Weeks 7-8:\nUnit Projek Khas & ICT", "Planning, capturing, and producing the 360-degree virtual tour of the PPAPP branch network; dual-fisheye panoramic photography on levelling tripod; equirectangular stitching; hotspot linking; QR portal production.", "Mastered immersive digital media capture and web authoring; demonstrated project management, initiative, and technical creativity; produced a lasting institutional asset promoting public library accessibility.")
    ]
    t_lo = doc.add_table(rows=len(t_lo_data), cols=3)
    style_table(t_lo, col_widths=[1.5, 2.5, 2.7], header_bg="F2F2F2")
    for r_idx, r_data in enumerate(t_lo_data):
        t_lo.rows[r_idx].cells[0].paragraphs[0].text = r_data[0]
        t_lo.rows[r_idx].cells[1].paragraphs[0].text = r_data[1]
        t_lo.rows[r_idx].cells[2].paragraphs[0].text = r_data[2]
    style_table(t_lo, col_widths=[1.5, 2.5, 2.7], header_bg="F2F2F2")
    
    add_heading_2(doc, "4.2 Personal Growth, Skills Enhancement and Professional Development")
    add_body_p(doc, "The eight-week attachment facilitated profound personal, technical, and professional growth, enabling the trainee to evolve from a routine operator into an analytical, adaptable information professional.")
    
    add_heading_3(doc, "4.2.1 Personal Growth")
    add_body_p(doc, "Working across dynamic public library environments expanded the trainee’s adaptability, emotional intelligence, and resilience. Interacting daily with public patrons of varying ages and backgrounds developed heightened empathy and cultural sensitivity. The experience instilled greater confidence in presenting ideas to executive management and handling unexpected operational pressures with composure.")
    
    add_heading_3(doc, "4.2.2 Skills Enhancement")
    add_body_p(doc, "Technical proficiencies in Koha ILS, MARC21 tagging, DDC classification, hardware diagnostics, and network termination were significantly sharpened. Simultaneously, soft skills including public speaking, team coordination, conflict resolution, and instructional guidance were systematically honed during outreach carnivals and frontline service shifts.")
    
    add_heading_3(doc, "4.2.3 Professional Development")
    add_body_p(doc, "The most impactful dimension of professional development was the opportunity to compare academic library systems with state public library administration. Having served for eighteen years at UiTM PTAR, the trainee possessed deep institutional familiarity with university library operations. Operating within PPAPP highlighted striking systemic divergences across user demographics, classification paradigms, collection policies, and community engagement models, as systematically analyzed in Table 4.2.")
    
    # Table 4.2 Comparative Matrix
    add_table_title(doc, 6, "Comparative Operational Matrix: Academic Library (UiTM PTAR) vs. State Public Library (PPAPP)")
    t_comp_data = [
        ("Operational Dimension", "Academic Library (UiTM PTAR)", "State Public Library (PPAPP)"),
        ("Primary User Demographics", "Homogeneous scholarly community consisting of undergraduate and postgraduate students, faculty lecturers, academic researchers, and university staff.", "Highly heterogeneous general public spanning infants, primary/secondary school pupils, university students, working adults, homemakers, and retirees."),
        ("Classification Scheme", "Library of Congress Classification (LCC): Alphanumeric notation providing highly granular subject differentiation suited for specialized academic research.", "Dewey Decimal Classification (DDC): Decimal numeric notation optimized for intuitive public self-service, open browsing, and broad disciplinary grouping."),
        ("Collection Development Mandate", "Curriculum-aligned academic monographs, peer-reviewed journals, reference treatises, course reserves, and subscribed electronic scholarly databases.", "Popular multilingual reading materials governed by strict state language quotas (45% Malay, 35% English, 10% Chinese, 10% Tamil), lifelong learning guides, and local history."),
        ("Circulation & Access Policy", "Restricted institutional borrowing based on university identification; structured loan quotas aligned with academic standing (undergraduate, postgrad, faculty).", "Open public borrowing for all registered citizens upon presentation of MyKad; standard loan quota of 5 books for 21 days with 24/7 drive-through drop-box access."),
        ("Information Literacy & Outreach", "Specialized academic information literacy classes, EndNote citation workshops, research consultation, and faculty liaison services.", "Community literacy carnivals, school puppet storytelling, mobile library bus deployments, school holiday competitions, and national day cultural exhibitions."),
        ("Special Archival Focus", "University institutional repository, faculty publications, theses, dissertations, and historical institutional archives.", "Preservation of local state heritage, state government publications, historical local newspapers and community literacy collections.")
    ]
    t_comp = doc.add_table(rows=len(t_comp_data), cols=3)
    style_table(t_comp, col_widths=[1.5, 2.6, 2.6], header_bg="F2F2F2")
    for r_idx, r_data in enumerate(t_comp_data):
        t_comp.rows[r_idx].cells[0].paragraphs[0].text = r_data[0]
        t_comp.rows[r_idx].cells[1].paragraphs[0].text = r_data[1]
        t_comp.rows[r_idx].cells[2].paragraphs[0].text = r_data[2]
    style_table(t_comp, col_widths=[1.5, 2.6, 2.6], header_bg="F2F2F2")
    
    add_heading_2(doc, "4.3 Successful Projects, Accomplishments and Challenges Overcome")
    add_body_p(doc, "During the eight-week tenure, the trainee successfully delivered special projects, completed substantial operational quotas, and navigated real-world workplace challenges.")
    
    add_heading_3(doc, "4.3.1 Successful Projects")
    add_body_p(doc, "The crowning achievement of the attachment was the production and deployment of the 360-Degree Virtual Tour of the PPAPP Branch Network. This initiative directly addressed the need for modern digital promotional media, offering prospective patrons an immersive digital walkthrough of library facilities. The project received formal commendation from Director Puan Norlina and the BTM unit for its technical execution and practical utility.")
    
    add_heading_3(doc, "4.3.2 Accomplishments")
    add_body_p(doc, "Beyond routine duties, the trainee achieved several measurable accomplishments that enhanced departmental efficiency and patron satisfaction, as detailed in Table 4.3.")
    
    # Table 4.3 Examples of Accomplishments (Senior Table 4 style)
    add_table_title(doc, 7, "Examples of Accomplishments and Related Competencies Developed")
    t_acc_data = [
        ("Accomplishment", "Related Competencies Developed"),
        ("Processed 5 new book titles comprising 76 physical copies into Koha ILS with zero MARC21 cataloguing errors.", "Cataloguing accuracy, adherence to RDA/MARC21 metadata standards, DDC classification proficiency, and physical processing efficiency."),
        ("Executed rapid preventative maintenance and Acronis disk imaging on 8 administrative workstations.", "Hardware diagnostics, modular component replacement, UEFI Ventoy deployment, and systems recovery management."),
        ("Fabricated and verified 5 Cat6 RJ45 network cable drops for the Level 2 office with 100% pinout continuity.", "Network cabling termination, physical layer troubleshooting, ratcheting crimper operation, and cable tester verification."),
        ("Successfully registered 50+ new student memberships during the SK Macang Bubok reading carnival on-site.", "Public engagement, rapid Koha membership data entry, community mobilization, and promotion of children's literacy."),
        ("Maintained 100% compliance with PPAPP's 3-minute circulation counter transaction KPI during busy weekend shifts.", "Fast barcode and RFID reader scanning, customer service poise, transaction accuracy, and time management."),
        ("Designed and launched the interactive 360-degree virtual tour prototype and promotional QR access portal.", "Panoramic dual-fisheye photography, equirectangular stitching, interactive hotspot authoring, and project presentation.")
    ]
    t_acc = doc.add_table(rows=len(t_acc_data), cols=2)
    style_table(t_acc, col_widths=[3.2, 3.5], header_bg="F2F2F2")
    for r_idx, r_data in enumerate(t_acc_data):
        t_acc.rows[r_idx].cells[0].paragraphs[0].text = r_data[0]
        t_acc.rows[r_idx].cells[1].paragraphs[0].text = r_data[1]
    style_table(t_acc, col_widths=[3.2, 3.5], header_bg="F2F2F2")
    
    add_heading_3(doc, "4.3.3 Challenges Overcome")
    add_body_p(doc, "Encountering operational challenges is an inevitable facet of professional practice. Table 4.4 details four major challenges faced during the internship, their operational impact, and the coping strategies utilized to resolve them successfully.")
    
    # Table 4.4 Major Challenges & Coping Strategies (Senior Table 5 style)
    add_table_title(doc, 8, "Major Challenges and Coping Strategies")
    t_chal_data = [
        ("Challenge", "Impact", "Strategy Used to Overcome"),
        ("Cognitive transition from Library of Congress Classification (LCC) to Dewey Decimal Classification (DDC).", "Initial deceleration in assigning call numbers due to 18 years of prior habituation to academic LCC alphanumeric schedules.", "Consulted official DDC 23rd edition schedules and Relative Index alongside mentor Puan Hasliza; created a quick-reference desk cheat-sheet for common public library disciplines; verified numbers against Koha shelf-lists."),
        ("High-volume physical end-processing of 76 books with multiple physical processing requirements.", "Risk of processing bottlenecks, uneven label alignment, or transit dispatch delays.", "Implemented a streamlined assembly-line workflow: completed all property stamping sequentially, followed by spine label pasting at 2.5 cm, RFID strip insertion, and clear jacketing in grouped batches by branch destination."),
        ("Patron frustration regarding overdue fines during busy weekend circulation counter shifts.", "Potential escalation into interpersonal conflict, slowing counter transaction queues and violating the 3-minute Client Charter target.", "Maintained calm, empathetic communication; actively listened without interruption; clearly showed borrow/return transaction logs on the Koha screen; explained that 24/7 drive-through drop boxes prevent fines."),
        ("Conducting 360-degree panoramic photography in busy public areas without capturing patron faces.", "Risk of infringing public privacy regulations or having tourists and patrons obstruct panoramic camera sightlines.", "Coordinated with BTM to conduct shooting during low-traffic morning hours (8:00 AM - 9:30 AM) prior to public opening; utilized physical stanchions to temporarily isolate shooting zones.")
    ]
    t_chal = doc.add_table(rows=len(t_chal_data), cols=3)
    style_table(t_chal, col_widths=[1.8, 2.0, 2.9], header_bg="F2F2F2")
    for r_idx, r_data in enumerate(t_chal_data):
        t_chal.rows[r_idx].cells[0].paragraphs[0].text = r_data[0]
        t_chal.rows[r_idx].cells[1].paragraphs[0].text = r_data[1]
        t_chal.rows[r_idx].cells[2].paragraphs[0].text = r_data[2]
    style_table(t_chal, col_widths=[1.8, 2.0, 2.9], header_bg="F2F2F2")
    
    add_page_break(doc)


# ---------------------------------------------------------------------------
# Chapter 5: Recommendations and Conclusion
# ---------------------------------------------------------------------------

def build_chapter_5(doc):
    """Builds Chapter 5: Recommendations and Conclusion matching senior exemplar."""
    print("Building Chapter 5: Recommendations and Conclusion...")
    
    add_heading_1(doc, "5.0 RECOMMENDATIONS AND CONCLUSION")
    
    # Introductory overview paragraph (Senior report signature feature)
    add_body_p(doc, "This chapter offers constructive recommendations aimed at improving the industrial training programme for future cohorts, while proposing actionable enhancements for the host organisation to strengthen its information management practices. The discussion synthesizes operational observations drawn from daily routines, specialised project deliverables, and inter-divisional collaboration. The chapter concludes with a summative reflection on the key findings, insights, and transformative value of the eight-week industrial training experience at Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP).")
    
    add_heading_2(doc, "5.1 Suggestions for Improvements in the Industrial Training Programme")
    add_body_p(doc, "Continuous enhancement of academic curricula depends upon periodic feedback from practical fieldwork attachments. To ensure that the Diploma in Library Informatics (CDIM144) programme maintains high alignment with industry demands, the following suggestions are presented for consideration by the Faculty of Information Management:")
    
    add_heading_3(doc, "5.1.1 Extended Training Period (8 to 10–12 Weeks)")
    add_body_p(doc, "The current eight-week duration provides adequate initial orientation but proves constrained when trainees attempt to execute comprehensive, value-added digital projects alongside multi-departmental rotations. Extending the attachment period to ten or twelve weeks would enable students to complete full project lifecycles - from requirements analysis to live system deployment - while allocating dedicated time to master complex cataloguing standards and branch operations without scheduling friction.")
    
    add_heading_3(doc, "5.1.2 Strengthening University-Industry Communication (Pre-placement Koha ILS Lab Simulations)")
    add_body_p(doc, "While students receive sound theoretical grounding in cataloguing principles, direct hands-on exposure to live Integrated Library Systems (ILS) remains limited prior to placement. Establishing simulated Koha ILS laboratory practicums during campus semesters - focusing on practical MARC21 data entry (tags 264, 336-338, 952), DDC classification, and patron circulation modules - would significantly reduce the on-site onboarding learning curve, enabling students to perform productive technical work immediately upon arrival.")
    
    add_heading_3(doc, "5.1.3 Financial Support and Student Welfare")
    add_body_p(doc, "Industrial training imposes financial burdens on students, including transportation across regional branches, professional workplace attire, and daily subsistence. While statutory bodies may operate under fixed allowance caps, the university should collaborate with industry partners to advocate for standardized student stipends or travel subsidy schemes, ensuring equitable access and well-being for all trainees regardless of socio-economic status.")
    
    add_heading_3(doc, "5.1.4 Summary of Suggestions")
    add_body_p(doc, "Table 5.1 summarizes the suggested improvements for the industrial training programme, detailing the specific areas of enhancement, concrete proposals, and anticipated benefits.")
    
    # Table 5.1 Summary of Suggested Improvements (Senior Table 6 style)
    add_table_title(doc, 9, "Summary of Suggested Improvements to the Industrial Training Programme")
    t_sug_data = [
        ("No.", "Area of Improvement", "Main Suggestion", "Expected Benefits"),
        ("1", "Training Duration", "Extend the industrial training attachment period from 8 weeks to 10–12 weeks.", "Compensates for initial onboarding time; enables trainees to master complex bibliographic cataloguing and execute end-to-end digital media projects without rushing rotational duties."),
        ("2", "Pre-Placement Technical Preparation", "Introduce dedicated Koha ILS and MARC21/RDA hands-on laboratory simulation modules within campus coursework prior to semester 5.", "Bridges classroom theory with industry software; familiarizes students with Koha data entry tags and DDC tables; eliminates beginner cataloguing anxiety on day one."),
        ("3", "University-Industry Communication", "Provide host organizations with a detailed student competency profile (technical proficiencies, completed courses, and career goals) prior to reporting date.", "Enables host supervisors to design customized rotational schedules tailored to student capabilities; optimizes project allocation matching institutional needs."),
        ("4", "Student Welfare and Transport Support", "Establish formal transport subsidy frameworks or regional carpooling support for multi-branch public library deployments.", "Alleviates travel cost burdens when visiting distant rural branches; ensures student safety, punctuality, and morale throughout the fieldworks period.")
    ]
    t_sug = doc.add_table(rows=len(t_sug_data), cols=4)
    style_table(t_sug, col_widths=[0.5, 1.8, 2.4, 2.0], header_bg="F2F2F2")
    for r_idx, r_data in enumerate(t_sug_data):
        t_sug.rows[r_idx].cells[0].paragraphs[0].text = r_data[0]
        t_sug.rows[r_idx].cells[1].paragraphs[0].text = r_data[1]
        t_sug.rows[r_idx].cells[2].paragraphs[0].text = r_data[2]
        t_sug.rows[r_idx].cells[3].paragraphs[0].text = r_data[3]
    style_table(t_sug, col_widths=[0.5, 1.8, 2.4, 2.0], header_bg="F2F2F2")
    
    add_heading_2(doc, "5.2 Recommendations for the Organisation to Enhance Information Management Practices")
    add_body_p(doc, "Based on operational observations made during the eight-week attachment, the trainee respectfully submits three constructive recommendations to support PPAPP's ongoing pursuit of excellence in public information delivery:")
    
    add_heading_3(doc, "5.2.1 Strengthening Data Integrity and Utilisation of the Koha System")
    add_body_p(doc, "While PPAPP’s Koha ILS operates reliably for physical monograph management, digital resources and electronic storybooks from the eLib platform are currently catalogued through separate workflows. Conducting specialized internal workshops on entering electronic resource records into Koha - utilizing MARC21 tag 856 for direct electronic hyperlinks and 336-338 for electronic carrier types - would unify discovery, enabling patrons to search physical and digital collections through a single WebOPAC interface.")
    
    add_heading_3(doc, "5.2.2 Improving Digital Preservation and Access to Reference Heritage Collections")
    add_body_p(doc, "The Level 2 Reference Collection houses invaluable historical documents, state government publications, and local reference records. To safeguard fragile paper bindings from handling deterioration while widening public research access, PPAPP should establish a structured digital preservation project. High-resolution overhead scanning combined with Optical Character Recognition (OCR) would allow researchers to search historical texts full-text online while preserving original physical volumes in climate-controlled storage.")
    
    add_heading_3(doc, "5.2.3 Modernising Event Management and Public ICT Workstations")
    add_body_p(doc, "In Week 2, the trainee observed that several older public desktop computers in the multimedia corner exhibited sluggish boot times and browser latency during peak hours. Progressively replacing legacy mechanical hard disk drives with fast 512 GB Solid-State Drives (SSDs) and upgrading memory to 8 GB DDR4 would dramatically accelerate system responsiveness, enhancing user satisfaction for students and job-seekers conducting online research.")
    
    add_heading_3(doc, "5.2.4 Summary of Organizational Recommendations")
    add_body_p(doc, "Table 5.2 summarizes the proposed organizational enhancements for PPAPP across technological, preservation, and service domains.")
    
    # Table 5.2 Summary of Organizational Recommendations
    add_table_title(doc, 10, "Summary of Recommendations for PPAPP Operational Enhancement")
    t_rec_data = [
        ("No.", "Operational Domain", "Concrete Strategic Proposal", "Anticipated Organizational Impact"),
        ("1", "Digital Metadata & ILS", "Integrate eLib digital monographs into the central Koha database using MARC21 856 electronic location tags.", "Creates a unified single-search discovery platform across physical books and digital e-books in WebOPAC."),
        ("2", "Reference & Heritage Preservation", "Initiate a systematic digital preservation project for rare reference materials, government gazettes, and local historical documents.", "Protects delicate paper heritage from physical handling while expanding remote scholarly research access."),
        ("3", "Public ICT Infrastructure", "Upgrade legacy mechanical HDDs to high-speed Solid-State Drives (SSDs) across all public browsing terminals.", "Eliminates boot-up delays, accelerates web page loading, and modernizes the digital experience for library visitors."),
        ("4", "Intern Onboarding Protocol", "Provide incoming industrial trainees with a standardized Day-One Orientation Kit (staff directory, floor plans, quality KPIs).", "Accelerates trainee acclimatization, clarifies institutional expectations, and boosts initial task productivity.")
    ]
    t_rec = doc.add_table(rows=len(t_rec_data), cols=4)
    style_table(t_rec, col_widths=[0.5, 1.8, 2.4, 2.0], header_bg="F2F2F2")
    for r_idx, r_data in enumerate(t_rec_data):
        t_rec.rows[r_idx].cells[0].paragraphs[0].text = r_data[0]
        t_rec.rows[r_idx].cells[1].paragraphs[0].text = r_data[1]
        t_rec.rows[r_idx].cells[2].paragraphs[0].text = r_data[2]
        t_rec.rows[r_idx].cells[3].paragraphs[0].text = r_data[3]
    style_table(t_rec, col_widths=[0.5, 1.8, 2.4, 2.0], header_bg="F2F2F2")
    
    add_heading_2(doc, "5.3 Summary of Key Findings and Insights from the Industrial Training Experience")
    add_body_p(doc, "In conclusion, the eight-week industrial training attachment at Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP) from 27 July to 18 September 2026 has been a deeply enriching, transformative milestone in the trainee’s educational and professional trajectory. The experience successfully bridged theoretical concepts taught within UiTM’s Diploma in Library Informatics curriculum with the operational complexities of a state statutory public library corporation.")
    
    add_body_p(doc, "Operating across diverse divisions demonstrated that modern public librarianship extends far beyond traditional book custodial functions. It encompasses sophisticated database administration, robust network infrastructure, strategic community literacy outreach, and proactive digital media curation. The unique opportunity to synthesize eighteen years of prior academic library practice at UiTM PTAR with public library paradigms cultivated a versatile, well-rounded perspective on information management.")
    
    add_body_p(doc, "The recommendations formulated in this report are submitted with profound respect and constructive intent, aiming to support the ongoing development of the IML310 training curriculum and PPAPP's continued leadership in public information provision. The trainee expresses sincere gratitude to the faculty lecturers of UiTM Cawangan Kedah and the management and staff of PPAPP for their patient mentorship, unwavering support, and professional camaraderie, which ensured the triumphant completion of this industrial training journey.")
    
    add_page_break(doc)


# ---------------------------------------------------------------------------
# References & Appendices
# ---------------------------------------------------------------------------

def build_references_and_appendices(doc, sectPr_2):
    """Builds References and Appendices sections matching senior exemplar."""
    print("Building References and Appendices...")
    
    # --- REFERENCES ---
    add_heading_1(doc, "REFERENCES")
    
    ref_entries = [
        "American Psychological Association. (2020). Publication manual of the American Psychological Association (7th ed.). https://doi.org/10.1037/0000165-000",
        "Dewey, M. (2011). Dewey decimal classification and relative index (23rd ed.). OCLC Online Computer Library Center.",
        "Koha Community. (2025). Koha 24.11 manual: Cataloging and circulation documentation. Koha Community. https://koha-community.org/manual/",
        "Library of Congress. (2024). MARC 21 format for bibliographic data. Library of Congress Network Development and MARC Standards Office. https://www.loc.gov/marc/bibliographic/",
        "Malaysian Qualifications Agency. (2013). Programme standards: Information science. Malaysian Qualifications Agency. https://www2.mqa.gov.my/qad/garispanduan/2013/2013%2012%2017%20PS_Info%20Sci_BI.pdf",
        "Perbadanan Perpustakaan Awam Pulau Pinang. (1973). Penang Public Library Corporation Enactment 1973 (Enactment No. 4 of 1973). Penang State Government.",
        "Perbadanan Perpustakaan Awam Pulau Pinang. (2023, January 30). Dasar Kualiti dan Piagam Pelanggan Perbadanan Perpustakaan Awam Pulau Pinang [Quality Policy and Client Charter]. PPAPP Corporate Portal. https://www.penanglib.gov.my",
        "Perbadanan Perpustakaan Awam Pulau Pinang. (2025). Laporan tahunan 2024: Transformasi perkhidmatan perpustakaan ke arah Penang2030. Jabatan Penerbitan Korporat PPAPP.",
        "Sinnasamy, J., & Edzan, N. N. (2015). Bridging the gap between theory and practice: Industrial training in library and information science education in Malaysia. Malaysian Journal of Library & Information Science, 20(2), 45-58.",
        "Universiti Teknologi MARA. (2025). Student guide: IML310 library fieldworks (Version 1). College of Computing, Informatics and Mathematics, Universiti Teknologi MARA."
    ]
    
    for ref in ref_entries:
        p_ref = doc.add_paragraph(style='Normal')
        set_para_format(p_ref, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before_pt=3, space_after_pt=6, line_spacing=1.3)
        # Hanging indent: 0.5 inches
        p_ref.paragraph_format.left_indent = Inches(0.5)
        p_ref.paragraph_format.first_line_indent = Inches(-0.5)
        r = p_ref.add_run(ref)
        set_run_font(r, font_name="Arial", size_pt=10.5, bold=False)
        
    add_page_break(doc)
    
    # --- APPENDICES ---
    add_heading_1(doc, "APPENDICES")
    
    add_body_p(doc, "This section compiles official administrative correspondence, sample technical records, photographic documentation, and portfolio deliverables supporting the industrial training report:")
    
    # APPENDIX A
    add_heading_2(doc, "APPENDIX A: Official Placement and Acceptance Letters")
    add_body_p(doc, "Contains official correspondence between Universiti Teknologi MARA (UiTM) Cawangan Kedah and Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP), including the formal placement application letter, student letter of undertaking, and institutional acceptance confirmation.")
    
    t_a_data = [
        ("Document Title", "Issuing Authority", "Official Purpose"),
        ("Surat Permohonan Latihan Industri (UiTM/KCD/IM144/IML310)", "UiTM Faculty of Information Science", "Official university request asking PPAPP to accept trainee for eight weeks of practical training."),
        ("Surat Penerimaan dan Penempatan Pelajar", "PPAPP Human Resource Division", "Official government letter confirming trainee acceptance and assignment to headquarters in Seberang Jaya."),
        ("Student Letter of Undertaking (Surat Aku Janji)", "Muhamad Nasrul Bin Hussain", "Signed student pledge agreeing to follow all library safety rules, working hours and confidentiality guidelines.")
    ]
    populate_and_style_table(doc, t_a_data, col_widths=[2.5, 2.0, 2.2])

    # APPENDIX B
    add_heading_2(doc, "APPENDIX B: Weekly Industrial Training Logbook Records")
    add_body_p(doc, "Presents the compiled eight-week summary logs reflecting thirty-eight official working days of daily tasks, divisional rotations, supervisor sign-offs, and attendance sheets verified throughout the internship, augmented by the intensive project coding sprint on Malaysia Day.")
    
    p_tb1 = doc.add_paragraph(style='Normal')
    set_para_format(p_tb1, align=WD_ALIGN_PARAGRAPH.LEFT, space_before_pt=8, space_after_pt=4, line_spacing=1.15)
    r_tb1 = p_tb1.add_run("Table B.1: Eight-Week Practical Training Logbook Summary & Divisional Verification Matrix")
    set_run_font(r_tb1, font_name="Arial", size_pt=10, bold=True)
    
    t_b1_data = [
        ("Week & Dates", "Days & Hours", "Assigned Division / Unit & Operational Tasks", "Supervising Officer & Endorsement Status"),
        ("Week 1\n(27 – 31 July 2026)", "5 Days\n(40.0 Hours)", "Unit Pendokumentasian & Teknikal (BPSM): Copy cataloguing in Koha ILS (MARC21/RDA), DDC 23rd edition classification, physical end-processing (stamping, 2.5 cm labeling, RFID strips), packing transit crates for regional branches.", "Puan Hazrawaty Binti Mustapha & Cik Norma Binti Abdullah @ Omar\n[Verified & Endorsed]"),
        ("Week 2\n(3 – 7 Aug 2026)", "5 Days\n(40.0 Hours)", "Bahagian Teknologi Maklumat (BTM): Workstation hardware diagnostics, 8GB DDR4 RAM and PSU upgrades, RJ45 network cabling, Acronis system backup.", "Encik Hairul Fikri Bin Omar (Penolong Pegawai TM FA5)\n[Verified & Endorsed]"),
        ("Week 3\n(10 – 15 Aug 2026)", "6 Days\n(48.0 Hours)", "Unit Sirkulasi (BPPR): Frontline counter loans/returns within 3-minute KPI, new member registration, drive-through drop box clearing, overdue fine receipting, WebOPAC assistance, weekend children's workshop.", "Cik Ummil Khairiah Binti Azhar & Cik Norma Binti Abdullah @ Omar\n[Verified & Endorsed]"),
        ("Week 4\n(18 – 22 Aug 2026)", "5 Days\n(40.0 Hours)", "Bahagian Rangkaian Perpustakaan & Bergerak: Regional branch deployment (Penanti, Bertam, Bagan Ajam), mobile library bus and MOBBY van outreach, community literacy programs.", "Cik Norma Binti Abdullah @ Omar\n[Branch Endorsements Verified & Signed]"),
        ("Week 5\n(26 – 30 Aug 2026)", "5 Days\n(40.0 Hours)", "Perpustakaan Kanak-Kanak & Cawangan: Multi-sensory equipment support, mobile library loan services, National Day exhibition preparation, airport promotional showcase.", "Cik Norma Binti Abdullah @ Omar\n[Weekly Entries Verified & Signed]"),
        ("Week 6\n(31 Aug – 5 Sept 2026)", "4 Days\n(32.0 Hours)", "Program Galakan Membaca & Cawangan: National Day celebration booth at Padang Kota Lama, Tadika KEMAS educational visit, school literacy briefing, branch collection re-shelving.", "Cik Norma Binti Abdullah @ Omar\n[Weekly Entries Verified & Signed]"),
        ("Week 7\n(8 – 12 Sept 2026)", "5 Days\n(40.0 Hours)", "Projek Khas: Lawatan Maya 360°: Special Project fieldwork: 360° panoramic photography across Bertam, Teluk Bahang, Bukit Mertajam, and Bagan Serai / Seberang Jaya branch libraries.", "Cik Norma Binti Abdullah @ Omar\n[Fieldwork Logs Verified & Signed]"),
        ("Week 8\n(15 – 18 Sept 2026)", "4 Days + Sprint\n(34.0 Hours)", "Unit Projek Khas & BTM: HQ virtual photography, 10-hour intensive coding sprint at Butterworth Digital Library (16 Sept Malaysia Day), technical documentation, final presentation to BTM IT Division officers and Encik Syariful Nahar.", "Encik Hairul Fikri Bin Omar & Cik Norma Binti Abdullah @ Omar\n[Completed & Formally Endorsed]"),
        ("Total Summary", "38 Official Days\n(+1 Sprint / 314 Hrs)", "Comprehensive 8-week multi-divisional industrial training rotation fulfilling all IM144 course learning outcomes.", "All Logbook Entries Certified Complete")
    ]
    populate_and_style_table(doc, t_b1_data, col_widths=[1.3, 1.1, 2.7, 1.6], font_size_pt=9.0)

    p_tb2 = doc.add_paragraph(style='Normal')
    set_para_format(p_tb2, align=WD_ALIGN_PARAGRAPH.LEFT, space_before_pt=8, space_after_pt=4, line_spacing=1.15)
    r_tb2 = p_tb2.add_run("Table B.2: Inventory of Digitized Physical Logbook Facsimile Archive (media/scanned_logbook/)")
    set_run_font(r_tb2, font_name="Arial", size_pt=10, bold=True)

    t_b2_data = [
        ("Archive Filename", "Logbook Section / Page Description", "Internship Date / Week", "Scan Resolution"),
        ("COVER.jpg", "Universiti Teknologi MARA Practical Training Log Book official front cover", "Pre-training Registration", "803 × 1146 px"),
        ("INSTRUCTIONS.jpg", "Official instructions and student responsibilities for logbook", "Course Guideline Compliance", "803 × 1146 px"),
        ("STUDENT_INFO.jpg", "Student particulars, placement details, and supervisor verification", "Student Record Verification", "803 × 1146 px"),
        ("DAY01.jpg – DAY05.jpg", "Daily log sheets for Week 1 (Orientation, Acquisitions & Koha Cataloguing)", "27 – 31 July 2026 (Week 1)", "803 × 1146 px (Sequential)"),
        ("DAY06.jpg – DAY10.jpg", "Daily log sheets for Week 2 (BTM IT Hardware Diagnostics & Cabling)", "3 – 7 Aug 2026 (Week 2)", "803 × 1146 px (Sequential)"),
        ("DAY11.jpg – DAY16.jpg", "Daily log sheets for Week 3 (Circulation Front Desk & Weekend Program)", "10 – 15 Aug 2026 (Week 3)", "803 × 1146 px (Sequential)"),
        ("DAY17.jpg – DAY20.jpg", "Daily log sheets for Week 4 (Mobile Library Outreach & Digital Library)", "18 – 21 Aug 2026 (Week 4)", "803 × 1146 px (Sequential)"),
        ("BLANK_PAGE.jpg", "Batch separator sheet between flatbed scan and high-res ADF scan session", "Scanning Batch Separator", "803 × 1146 px"),
        ("DAY21.jpg", "Daily log sheet for Week 4 (Regional Branch Weekend Patron Service)", "22 Aug 2026 (Week 4)", "2409 × 3437 px (High-Res)"),
        ("DAY22.jpg – DAY26.jpg", "Daily log sheets for Week 5 (Multi-Sensory Unit, Mobile & Merdeka Eve)", "26 – 30 Aug 2026 (Week 5)", "2409 × 3437 px (High-Res)"),
        ("DAY27.jpg – DAY30.jpg", "Daily log sheets for Week 6 (Merdeka Padang Kota Lama & School Visits)", "31 Aug – 5 Sept 2026 (Week 6)", "2409 × 3437 px (High-Res)"),
        ("DAY31.jpg – DAY35.jpg", "Daily log sheets for Week 7 (Projek Khas: 360° Panoramic Shoot Across Branches)", "8 – 12 Sept 2026 (Week 7)", "2409 × 3437 px (High-Res)"),
        ("DAY36.jpg", "Daily log sheet for Week 8 (HQ Virtual Photography & Database Linking)", "15 Sept 2026 (Week 8)", "2409 × 3437 px (High-Res)"),
        ("DAY36_SPRINT_2026-09-16.jpg", "Special Project Sprint log sheet (Butterworth Digital Library 10-Hr Sprint)", "16 Sept 2026 (Malaysia Day)", "2409 × 3437 px (High-Res)"),
        ("DAY37.jpg", "Daily log sheet for Week 8 (Technical Documentation & System Rehearsal)", "17 Sept 2026 (Week 8)", "2409 × 3437 px (High-Res)"),
        ("DAY38.jpg", "Daily log sheet for Week 8 (Final Presentation to BTM Officers & Handover)", "18 Sept 2026 (Week 8)", "2409 × 3437 px (High-Res)")
    ]
    populate_and_style_table(doc, t_b2_data, col_widths=[1.5, 2.7, 1.4, 1.1], font_size_pt=9.0)

    p_cert = doc.add_paragraph(style='Normal')
    set_para_format(p_cert, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before_pt=8, space_after_pt=12, line_spacing=1.15)
    r_cert = p_cert.add_run(
        "Certification Statement: The original 15-page physical UiTM Practical Training Log Book containing all handwritten daily activity entries, "
        "divisional supervisor remarks, and official institutional stamps is officially retained and submitted alongside this report in accordance "
        "with UiTM College of Computing, Informatics and Mathematics regulations."
    )
    set_run_font(r_cert, font_name="Arial", size_pt=10, italic=True)

    # APPENDIX C
    add_heading_2(doc, "APPENDIX C: Sample MARC21 Bibliographic and Holdings Records in Koha ILS")
    add_body_p(doc, "During Week 1 in the Technical Room, I catalogued newly acquired books into the Koha library system. Below are the five primary book titles catalogued across seventy-six physical item copies, followed by the standard MARC21 tag layout used.")

    t_c1_data = [
        ("No.", "Book Title", "Author", "DDC Call No.", "Copies"),
        ("1", "101 Tentang Bangsa Melayu", "Izzuddin Al Jitrawiy", "305.89923 IZZ", "31"),
        ("2", "Bad Badger: A Love Story", "Maryrose Wood", "K WOO", "6"),
        ("3", "Guru Teknikal Berkualiti", "Nur Shahirah Sini Mohd et al.", "607.1 NUR", "9"),
        ("4", "Penubuhan Kerajaan di Malaysia", "Muhammad Fathi Yusof", "320.09595 MUH", "18"),
        ("5", "Topeng Berdarah", "Saidee Nor Azam", "F SAI", "12")
    ]
    populate_and_style_table(doc, t_c1_data, col_widths=[0.5, 2.6, 1.8, 1.2, 0.6], bold_first_col=False)

    p_mc = doc.add_paragraph(style='Normal')
    set_para_format(p_mc, align=WD_ALIGN_PARAGRAPH.LEFT, space_before_pt=8, space_after_pt=4, line_spacing=1.15)
    r_mc = p_mc.add_run("Standard MARC21 Fields Used in PPAPP Koha Cataloguing Module:")
    set_run_font(r_mc, font_name="Arial", size_pt=10, bold=True)

    t_c2_data = [
        ("MARC Tag", "Field Name in Koha", "Purpose & Example in Library Catalog"),
        ("020", "ISBN Number", "Records the 13-digit barcode number printed on book back covers (e.g. 978-967-12345-6-7)."),
        ("040", "Cataloguing Source", "Identifies the creating library agency code (e.g. PPAPP)."),
        ("082", "Dewey Decimal Number", "Records the DDC classification call number (e.g. 305.89923 for Malay culture)."),
        ("100", "Author Name", "Records the primary creator name in inverted format ($a Lastname, Firstname)."),
        ("245", "Title & Responsibility", "Records book title ($a), subtitle ($b) and author credit statement ($c)."),
        ("264", "Publication Details", "Records place of publishing ($a), publisher house ($b) and year printed ($c)."),
        ("300", "Physical Description", "Records total page count ($a), illustrations ($b) and book height in cm ($c)."),
        ("336-338", "RDA Content & Carrier", "Defines modern RDA media formats (text, unmediated, volume)."),
        ("650", "Subject Headings", "Standardized topical index words from Sears and LCSH lists for easy OPAC search."),
        ("942", "Koha Item Category", "Controls Koha item circulation rules ($c BK for general circulating books)."),
        ("952", "Item Holdings Record", "Records individual branch code ($a, $b), call number ($o) and barcode ($p).")
    ]
    populate_and_style_table(doc, t_c2_data, col_widths=[1.1, 2.2, 3.4])

    # APPENDIX D
    add_heading_2(doc, "APPENDIX D: Photographic Documentation of Technical and Community Activities")
    add_body_p(doc, "Compiles comprehensive photographic records capturing daily tasks across technical book processing, PC hardware maintenance, RJ45 network cabling, circulation counter services, and school reading carnivals.")

    t_d_data = [
        ("Activity Domain", "Tasks Documented in Photos", "Key Skills Demonstrated"),
        ("Week 1: Cataloguing", "Koha ILS catalog entry screens, book property stamping, spine sticker placement and polypropylene book covering.", "Accurate bibliographic data entry, physical preservation and RFID tag application."),
        ("Week 2: IT Hardware", "Desktop PC chassis opening, dust cleaning, RAM memory upgrades, power supply testing and disk cloning.", "Computer diagnostic troubleshooting, hardware maintenance and UEFI backup imaging."),
        ("Week 2: Networking", "RJ45 network cabling colour sequence wire arrangement, RJ45 modular jack crimping and LAN cable tester verification.", "Structured network cabling, cable assembly and physical LAN troubleshooting."),
        ("Week 3: Front Desk", "Patron registration counter, barcode scanning with hand-held laser scanners, borrower card printing and fine handling.", "Courteous customer care, patron advisory and automated circulation operations."),
        ("Week 4: Branch Network", "Branch visits to Penanti and Bertam libraries, delivery crates inspection, shelf-reading and mobile library van setup.", "Multi-branch logistics, rural library support and mobile outreach services."),
        ("Week 6: Merdeka Exhibit", "Assembly of Merdeka National Day historical photo panels, exhibition poster mounting and storytelling assistance for pupils.", "Display curation, community literacy engagement and public event coordination.")
    ]
    populate_and_style_table(doc, t_d_data, col_widths=[1.8, 2.6, 2.3])

    # APPENDIX E
    add_heading_2(doc, "APPENDIX E: Project Portfolio: PPAPP Branch Network 360-Degree Virtual Tour")
    add_body_p(doc, "In Weeks 7 and 8, I planned and produced an interactive 360-degree virtual tour prototype for PPAPP branches. This project allows children, families, students and researchers to walk through library rooms online from their mobile phones or computers before visiting in person.")

    t_e_data = [
        ("Project Element", "Technical Description and Workflow"),
        ("Primary Objective", "Create an engaging online virtual exploration tool so patrons can preview branch reading rooms, children sections and study spaces."),
        ("Equipment Used", "Dual-lens 360-degree panoramic camera, eye-level tripod mount, smartphone remote trigger and micro-SD high-speed storage."),
        ("Software Workflow", "Equirectangular panoramic photo stitching, exposure balancing, HTML5 interactive hotspot authoring and WebVR viewer embedding."),
        ("Key Scenes Captured", "Main Entrance Foyer, Customer Service Lending Desk, Children Discovery Room, Cyber Cafe PC Lab, Reference Section and Study Hall."),
        ("Final Handover Deliverable", "Packaged web bundle containing HTML, JavaScript assets, equirectangular 360 images, interactive hotspots and QR code poster for branch promotion.")
    ]
    populate_and_style_table(doc, t_e_data, col_widths=[2.2, 4.5])

    fig_qr = REPO_ROOT / "media" / "report-figures" / "ppapp_virtual_tour_card.png"
    if fig_qr.exists():
        add_centered_image(doc, fig_qr, width_inches=3.8)
        p_cap = doc.add_paragraph(style='Normal')
        set_para_format(p_cap, align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=4, space_after_pt=12, line_spacing=1.15)
        r_cap = p_cap.add_run("Promotional Virtual Tour Access Portal (Scan with Mobile Camera to Launch Prototype)")
        set_run_font(r_cap, font_name="Arial", size_pt=10, bold=True)
                
    # Finalize Section 2: sectPr_2 is already attached to body from the start
    pass


# ---------------------------------------------------------------------------
# Master Build Orchestrator
# ---------------------------------------------------------------------------

def parse_and_render_markdown_body(doc, md_text, base_dir):
    """Parses report/IML310-INTERN-REPORT.md and populates docx elements matching senior exemplar."""
    ch1_pos = md_text.find("# 1.0 INTRODUCTION")
    if ch1_pos == -1:
        raise ValueError("Could not find '# 1.0 INTRODUCTION' in markdown!")
    
    body_md = md_text[ch1_pos:]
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
            
        if line.startswith("#### "):
            title = line[5:].strip()
            add_heading_4(doc, title)
            i += 1
            continue

        if line.startswith("### "):
            title = line[4:].strip()
            add_heading_3(doc, title)
            i += 1
            continue
            
        if line == "---":
            i += 1
            continue
            
        # Bullet list item
        if line.startswith("- ") or line.startswith("* "):
            bullet_text = "• " + line[2:].strip()
            add_body_p(doc, bullet_text, space_before_pt=0, space_after_pt=3)
            i += 1
            continue
            
        # Normal body paragraph
        para_lines = [line]
        i += 1
        while i < n and lines[i].strip() and not lines[i].strip().startswith(("#", "!", "|", "*Figure", "---", "- ")):
            para_lines.append(lines[i].strip())
            i += 1
        para_text = " ".join(para_lines)
        add_body_p(doc, para_text)


def main():
    print("=" * 70)
    print(" REBUILDING IML310 FINAL REPORT USING SENIOR EXEMPLAR FORMAT")
    print("=" * 70)
    
    # 1. Backup existing master report
    if OUTPUT_PATH.exists():
        shutil.copy2(OUTPUT_PATH, BACKUP_PATH)
        print(f"Backed up existing master report to: {BACKUP_PATH.name}")
        
    # 2. Load Senior Exemplar as base template
    print(f"Loading template: {TEMPLATE_PATH.name}...")
    doc = docx.Document(TEMPLATE_PATH)
    
    body = doc._body._element
    sectPrs = [copy.deepcopy(s) for s in body.xpath('.//w:sectPr')]
    print(f"Extracted {len(sectPrs)} sectPr elements from template.")
    
    # 3. Clear body children while preserving sectPrs
    for child in list(body):
        body.remove(child)
    # Immediately re-attach sectPrs[2] to body so doc.sections is never empty for add_table!
    body.append(sectPrs[2])
    print("Cleared template body and preserved sectPrs[2] on body.")
    
    # 4. Build Document Structure from authentic single master markdown
    build_section_0(doc, sectPrs[0])
    build_section_1(doc, sectPrs[1])
    
    md_path = REPO_ROOT / "report" / "IML310-INTERN-REPORT.md"
    print(f"Rendering body chapters directly from: {md_path.name}...")
    md_text = md_path.read_text(encoding="utf-8")
    parse_and_render_markdown_body(doc, md_text, md_path.parent)
    
    # 5. Save reconstructed document
    print(f"\nSaving rebuilt report to: {OUTPUT_PATH}...")
    doc.save(str(OUTPUT_PATH))
    print(f"Report saved successfully ({OUTPUT_PATH.stat().st_size:,} bytes).")
    
    # 6. Refresh Word COM fields
    print("\nLaunching Word COM to update TOC, TOF, LOT, and Page Numbers...")
    subprocess.run(["taskkill", "/F", "/IM", "WINWORD.EXE"], capture_output=True)
    
    import win32com.client
    word = win32com.client.DispatchEx("Word.Application")
    word.Visible = False
    word.DisplayAlerts = 0
    
    try:
        wdoc = word.Documents.Open(str(OUTPUT_PATH.resolve()))
        print("  Updating Fields...")
        wdoc.Fields.Update()
        
        print("  Updating Tables of Contents...")
        for i in range(1, wdoc.TablesOfContents.Count + 1):
            wdoc.TablesOfContents(i).Update()
            
        print("  Updating Tables of Figures...")
        for i in range(1, wdoc.TablesOfFigures.Count + 1):
            wdoc.TablesOfFigures(i).Update()
            
        wdoc.Fields.Update()
        wdoc.Save()
        
        pages = wdoc.ComputeStatistics(2) # wdStatisticPages
        words = wdoc.ComputeStatistics(0) # wdStatisticWords
        paras = wdoc.ComputeStatistics(4) # wdStatisticParagraphs
        print(f"\nDocument Statistics:")
        print(f"  Pages: {pages}")
        print(f"  Words: {words}")
        print(f"  Paragraphs: {paras}")
        print(f"  Tables: {wdoc.Tables.Count}")
        print(f"  TOC count: {wdoc.TablesOfContents.Count}")
        print(f"  TOF count: {wdoc.TablesOfFigures.Count}")
        
        wdoc.Close(False)
    finally:
        word.Quit()
        
    print("\n" + "=" * 70)
    print(" IML310 REPORT REDO COMPLETED SUCCESSFULLY!")
    print(f" Master File: {OUTPUT_PATH}")
    print("=" * 70)

if __name__ == "__main__":
    main()
