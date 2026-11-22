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
    """Adds a standard body paragraph in Normal style with Arial 11 pt, justified."""
    p = doc.add_paragraph(style='Normal')
    set_para_format(p, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before_pt=space_before_pt, space_after_pt=space_after_pt, line_spacing=line_spacing)
    if text:
        r = p.add_run(text)
        set_run_font(r, font_name="Arial", size_pt=11, bold=bold, italic=italic)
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
    
    add_body_p(doc, "The report is systematically structured into five core chapters covering introductory context, organizational administration, detailed operational activities, reflective learning outcomes, and constructive recommendations. Throughout the eight-week rotation, the trainee was placed across key operational divisions at PPAPP headquarters in Seberang Jaya as well as regional branch libraries. Core duties encompassed bibliographic record creation and copy cataloguing in the Koha Integrated Library System (ILS) following MARC21 and Resource Description and Access (RDA) standards, subject classification using the Dewey Decimal Classification (DDC 23rd edition), physical end-processing with RFID security tagging, computer hardware diagnostics, T568B network cabling, circulation counter management, reference desk advisory, and school reading outreach. Furthermore, the trainee planned and executed a value-added digital project comprising an interactive 360-degree virtual tour of the PPAPP branch library network.")
    
    add_body_p(doc, "The findings of this report demonstrate that the practical application of library informatics principles significantly enhances theoretical comprehension while cultivating advanced technical, analytical, and interpersonal skills. A detailed comparative analysis contrasts academic library operations at UiTM PTAR with public library paradigms at PPAPP, emphasizing distinctions in patron demographics, collection development language quotas, classification hierarchies, and community service models. Operational challenges including cataloguing system adjustments, batch processing logistics, and patron dispute de-escalation are evaluated alongside actionable problem-solving strategies. Finally, constructive recommendations are formulated for both PPAPP and the UiTM faculty to strengthen future industrial training governance, digital collection workflows, and public workstation performance.")
    
    add_page_break(doc)
    
    # --- ABSTRAK (BAHASA MELAYU) ---
    p_absm_h = doc.add_paragraph()
    set_para_format(p_absm_h, align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=18, space_after_pt=16, line_spacing=1.15)
    r = p_absm_h.add_run("ABSTRAK")
    set_run_font(r, font_name="Arial", size_pt=14, bold=True)
    
    add_body_p(doc, "Laporan latihan industri ini membentangkan huraian menyeluruh mengenai tugasan praktikal, aliran kerja operasi dan kecekapan profesional yang diperoleh sepanjang lapan minggu penempatan di Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP). Latihan ini dijalankan dari 27 Julai 2026 hingga 18 September 2026 bagi memenuhi keperluan kursus IML310 (Library Fieldworks) yang membawa empat jam kredit dalam kurikulum Diploma Pengurusan Maklumat (CDIM144) di Universiti Teknologi MARA (UiTM) Cawangan Kedah, Kampus Sungai Petani. Pelatih yang berkhidmat sebagai Pembantu Pustakawan Kanan di Perpustakaan Tun Abdul Razak (PTAR) UiTM Cawangan Pulau Pinang dengan pengalaman selama lapan belas tahun telah memanfaatkan latihan ini untuk mendalami pentadbiran perpustakaan awam negeri, program literasi komuniti dan teknologi maklumat perpustakaan terkini.")
    
    add_body_p(doc, "Laporan ini distrukturkan secara sistematik kepada lima bab utama yang merangkumi pengenalan program, maklumat organisasi, huraian aktiviti latihan, hasil pembelajaran serta cadangan penambahbaikan. Sepanjang lapan minggu latihan, pelatih telah ditempatkan di pelbagai bahagian di ibu pejabat PPAPP Seberang Jaya dan cawangan rangkaian. Tugasan utama merangkumi pengkatalogan salinan dalam Sistem Pengurusan Perpustakaan Bersepadu Koha mengikut piawaian MARC21 dan RDA, pengkelasan bahan menggunakan Dewey Decimal Classification (DDC), pemprosesan fizikal buku berserta tag keselamatan RFID, penyelenggaraan perkakasan komputer, pemasangan kabel rangkaian T568B, pengurusan kaunter sirkulasi, khidmat rujukan serta program outreach membaca di sekolah rendah. Pelatih turut menghasilkan projek khas lawatan maya 360 darjah bagi rangkaian perpustakaan cawangan PPAPP.")
    
    add_body_p(doc, "Hasil latihan ini membuktikan bahawa integrasi antara teori akademik dan amalan praktikal berupaya memantapkan kemahiran teknikal, keupayaan analitikal serta etika kerja profesional. Analisis perbandingan antara perpustakaan akademik di UiTM PTAR dan perpustakaan awam di PPAPP mengetengahkan perbezaan dari segi demografi pengguna, kuota bahasa perolehan bahan, sistem pengkelasan dan pendekatan khidmat masyarakat. Cabaran operasi seperti peralihan sistem pengkelasan, pengurusan kelompok bahan dan penyelesaian aduan denda lewat turut dihuraikan bersama strategi penyelesaian yang berkesan. Akhir sekali, cadangan konstruktif dikemukakan kepada pihak PPAPP dan Fakulti Pengurusan Maklumat UiTM demi memperkukuh tadbir urus latihan industri serta kelancaran teknologi maklumat perpustakaan masa hadapan.")
    
    add_page_break(doc)
    
    # --- ACKNOWLEDGEMENT ---
    p_ack_h = doc.add_paragraph()
    set_para_format(p_ack_h, align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=18, space_after_pt=16, line_spacing=1.15)
    r = p_ack_h.add_run("ACKNOWLEDGEMENT")
    set_run_font(r, font_name="Arial", size_pt=14, bold=True)
    
    add_body_p(doc, "In the name of Allah, the Most Gracious, the Most Merciful. All praise is due to Allah S.W.T., the Lord of all creation, for bestowing the strength, health, patience, and perseverance required to successfully complete this eight-week industrial training attachment and compile this final report. His divine guidance and blessings have been the ultimate source of motivation throughout this educational journey.")
    
    add_body_p(doc, "First and foremost, I wish to record my profound gratitude and sincere appreciation to my academic supervisor, Dr. Noryana binti Ahmad Khusaini, for her invaluable guidance, intellectual mentorship, and continuous encouragement. Her insightful feedback, constructive reviews, and rigorous academic standards have significantly enriched both my fieldwork experience and the quality of this report. Sincere appreciation is also conveyed to Puan Anis Faradella binti Abdul Malik, Faculty Industrial Training Coordinator at the College of Computing, Informatics and Mathematics, UiTM Kedah Branch, for her seamless coordination, prompt administrative assistance, and professional stewardship of the IML310 course.")
    
    add_body_p(doc, "I extend my deepest gratitude to the leadership and management of Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP) for granting approval and providing exceptional institutional support during my placement. In particular, I wish to express my utmost respect to Puan Norlina binti Hj. Ahmad, Director of PPAPP, for fostering an inspiring, progressive, and welcoming organisational climate across all library divisions. Special thanks and sincere appreciation are accorded to my overall host supervisor, Puan Norma binti Abdullah @ Omar, Librarian in the Management Services Division, for her dedicated mentorship, continuous oversight, and invaluable arrangements that enabled a well-rounded rotational schedule across technical, IT, and frontline departments.")
    
    add_body_p(doc, "Heartfelt appreciation is extended to the divisional mentors and unit supervisors whose technical expertise and patient guidance enriched my daily training. Special gratitude is accorded to Puan Hasliza binti Abd Majid and Encik Parmeswaran A/L Balasubramaniam in the Technical and Documentation Unit for their comprehensive coaching in Koha cataloguing, MARC21 standards, and physical book processing; Puan Asmah binti Ahmad and Encik Mohd Hafizal bin Khalid in the Information Technology Division for their hands-on instruction in hardware diagnostics, disk imaging, and network cabling; Puan Hajar binti Zakaria in the Library Network Division for her insights into branch deployments and community engagement; and Encik Zambri for his practical orientation on library logistics.")
    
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
        ("PPAPP", "Perbadanan Perpustakaan Awam Pulau Pinang (Penang Public Library Corporation)"),
        ("PTAR", "Perpustakaan Tun Abdul Razak (UiTM Institutional Academic Library System)"),
        ("RDA", "Resource Description and Access (Modern international cataloguing standard)"),
        ("RFID", "Radio Frequency Identification (Wireless data collection and security technology)"),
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
    
    add_heading_1(doc, "CHAPTER 1: INTRODUCTION")
    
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
        ("Execute Library ICT and Network Infrastructure Maintenance", "Performing diagnostics, hardware upgrades, system disk imaging via Acronis True Image, and TIA/EIA-568B RJ45 network cabling termination to ensure stable administrative and public computing operations."),
        ("Manage Frontline Circulation and Reference Operations", "Executing patron registration, loan, return, and overdue fine collection within official Client Charter benchmarks, while providing WebOPAC user guidance and assisting historical research in the Malaysiana archive."),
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
    
    add_heading_1(doc, "CHAPTER 2: ORGANIZATIONAL INFORMATION")
    
    add_body_p(doc, "This chapter gives a detailed overview of the host organisation where the industrial training was completed, namely Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP). The discussion begins with an institutional history and corporate profile, followed by the vision, mission, and official quality standards. It subsequently details the administrative governance structure, departmental functions related to information management, the branch library network, and concludes with the student’s assigned schedule and key supervisory personnel.")
    
    add_heading_2(doc, "2.1 Overview of the Organization")
    add_body_p(doc, "Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP), known in English as the Penang Public Library Corporation, is a state statutory body established to deliver free public library services, digital literacy opportunities, and community reading programmes across the state of Penang. Operating under the administrative purview of the Penang State Government, PPAPP manages a comprehensive network comprising a central headquarters, regional branches, and mobile library units serving diverse urban, suburban, and rural populations.")
    
    add_body_p(doc, "The historical lineage of public library service in Penang dates back to 1816 with the establishment of the Prince of Wales Island Library along Farquhar Street in George Town, representing one of the earliest subscription library institutions in Southeast Asia. The institution subsequently evolved into the Penang Library. In 1973, the Penang State Legislative Assembly enacted the Penang Public Library Corporation Enactment 1973, formally establishing PPAPP as a state statutory body funded by public revenue to provide unrestricted library access to all citizens. In 1988, headquarters operations were relocated from the island to Seberang Jaya on the mainland, occupying a purpose-built complex designed to facilitate centralised acquisition, technical processing, and regional logistics across all five administrative districts.")
    
    # Table 2.1 Corporate Information Summary
    add_table_title(doc, 1, "PPAPP Corporate Information Summary")
    t_corp_data = [
        ("Corporate Attribute", "Organizational Details & Specifications"),
        ("Official Name", "Perbadanan Perpustakaan Awam Pulau Pinang (Penang Public Library Corporation)"),
        ("Acronym", "PPAPP"),
        ("Legal Status", "State Statutory Body (Badan Berkanun Negeri) under Enactment No. 4 of 1973"),
        ("Headquarters Address", "JKR 2118, Jalan Perpustakaan, Seberang Jaya, 13700 Perai, Pulau Pinang"),
        ("Operating Hours", "Tuesday to Sunday: 9:45 AM - 6:00 PM (Closed on Mondays and Public Holidays)"),
        ("Official Web Portal", "https://www.penanglib.gov.my"),
        ("Automated Library System", "Koha Integrated Library System (Koha ILS) with WebOPAC"),
        ("Core Governance", "Board of Directors chaired by the Penang State Financial Officer")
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
    add_body_p(doc, "The executive administration of PPAPP is headed by the Director (Pengarah), Puan Norlina binti Hj. Ahmad (Gred S12), who reports directly to the Board of Directors and the State Secretary of Penang. The Director oversees all strategic planning, budget allocation, personnel management, and public service operations across headquarters and the branch library network.")
    
    add_body_p(doc, "The administrative architecture of PPAPP is structured into three primary operating divisions, each headed by a senior professional officer: Bahagian Khidmat Pengurusan (Management Services Division), Bahagian Pembangunan Sumber Maklumat (Information Resource Development Division), and Bahagian Perkhidmatan Perpustakaan dan Rangkaian (Library Services and Network Division). Figure 2.5 illustrates the complete organizational hierarchy of PPAPP, meticulously reconstructed in high-resolution vector format to accurately display the administrative relationships of all 40 verified personnel across divisions.")
    
    # Figure 2.5 Reconstructed Org Chart
    fig_org = REPO_ROOT / "media" / "report-figures" / "ppapp-org-chart.png"
    if fig_org.exists():
        add_centered_image(doc, fig_org, width_inches=5.8)
        add_figure_caption(doc, 6, "Official Reconstructed Organizational Chart of PPAPP")
        
    add_heading_2(doc, "2.3 Departmental Structure and Functions Related to Information Management")
    add_body_p(doc, "Information management at PPAPP represents an integrated operational pipeline connecting acquisition, bibliographic processing, digital systems, circulation, and outreach. The distinct functional roles of the operating divisions are detailed as follows:")
    
    add_heading_3(doc, "2.3.1 Bahagian Khidmat Pengurusan – Administrative and Financial Functions")
    add_body_p(doc, "This division manages corporate administration, human resources, financial accounting, building maintenance, and public relations. It coordinates staff recruitment, professional development, institutional tenders, and ensures that the physical premises comply with occupational safety and quality audit regulations.")
    
    add_heading_3(doc, "2.3.2 Unit Teknologi Maklumat (BTM) – Library Systems and Digital Access")
    add_body_p(doc, "Operating under the Management Services Division, the IT Division (Bahagian Teknologi Maklumat) maintains the core information and communications technology infrastructure. Headed by Assistant IT Officer Puan Asmah binti Ahmad (Gred FA6), BTM administers the Koha ILS server database, manages the local area network (LAN) and enterprise Wi-Fi, performs regular automated backups, troubleshoots staff workstations, and supports digital access channels including the WebOPAC, the eLib mobile lending platform, and national u-Pustaka services.")
    
    add_heading_3(doc, "2.3.3 Bahagian Pembangunan Sumber Maklumat – Collection Development and Technical Services")
    add_body_p(doc, "This division oversees collection development, acquisition budgeting, and technical processing. It operates the Unit Pendokumentasian dan Teknikal, where newly acquired books, serials, and multimedia are accessioned, catalogued using MARC21 and RDA standards, classified under the Dewey Decimal Classification, and physically processed with ownership stamps, RFID security tags, and spine labels before dispatch to public shelves or branch crates.")
    
    add_heading_3(doc, "2.3.4 Bahagian Perkhidmatan Perpustakaan dan Maklumat – User Services and Reference")
    add_body_p(doc, "This division manages frontline public services at headquarters, including the Circulation Unit (Unit Sirkulasi), the Information and Reference Counter on Level 2, and the specialized Malaysiana Collection. It oversees membership registration, borrowing transactions, interlibrary loans, research assistance, and daily stack maintenance.")
    
    add_heading_3(doc, "2.3.5 Bahagian Rangkaian Perpustakaan – Outreach and Network Services")
    add_body_p(doc, "This division coordinates the administration and logistics of PPAPP's extensive branch network across Penang's five administrative districts. It manages scheduled stock rotation via delivery vans, operates the Mobile Library Bus and MOBBY Children's Van, and conducts literacy carnivals in rural schools and community centres.")
    
    # Table 2.2 Departmental Structure & Functions (Senior Table 1 style)
    add_table_title(doc, 2, "Departmental Structure and Functions Related to Information Management")
    t_dept_data = [
        ("Division / Unit", "Main Functions (Library Management Perspective)"),
        ("Unit Pendokumentasian dan Teknikal (BPSM)", "Monitors acquisition intake, executes original and copy cataloguing in Koha ILS using MARC21/RDA, assigns DDC numbers and Sears subject headings, executes physical end-processing (stamping, 2.5 cm labeling, RFID tagging), and coordinates transit crates for branches."),
        ("Bahagian Teknologi Maklumat (BTM)", "Maintains server infrastructure, database integrity, Koha ILS administration, automated system backups via Acronis, hardware diagnostics, network cabling (TIA/EIA-568B), and public digital services (WebOPAC, eLib, u-Pustaka, eBayar)."),
        ("Unit Sirkulasi & Kaunter Perkhidmatan (BPPR)", "Executes book loans, returns, and renewals within 3-minute Client Charter KPI; registers new members (10-minute KPI); empties 24-hour drive-through drop boxes; collects overdue fines; and provides WebOPAC search guidance."),
        ("Unit Rujukan dan Koleksi Malaysiana (BPPR)", "Provides Level 2 research advisory; manages closed-access historical, government, and local heritage archives; facilitates legal document consultation; enforces Malaysian Copyright Act 1987 compliance; and conducts shelf-reading."),
        ("Bahagian Rangkaian Perpustakaan & Bergerak", "Coordinates regional service delivery across 7 district branches, deploys the Mobile Library Bus and MOBBY Van to rural communities, and conducts literacy outreach and reading carnivals in schools.")
    ]
    t_dept = doc.add_table(rows=len(t_dept_data), cols=2)
    style_table(t_dept, col_widths=[2.4, 4.3], header_bg="F2F2F2")
    for r_idx, r_data in enumerate(t_dept_data):
        t_dept.rows[r_idx].cells[0].paragraphs[0].text = r_data[0]
        t_dept.rows[r_idx].cells[1].paragraphs[0].text = r_data[1]
    style_table(t_dept, col_widths=[2.4, 4.3], header_bg="F2F2F2")
    
    add_heading_2(doc, "2.4 Student’s Assigned Departments and Units")
    add_body_p(doc, "To achieve comprehensive exposure to all aspects of state public library administration, the trainee was placed on a structured eight-week rotational schedule designed by host supervisor Puan Norma binti Abdullah @ Omar. Table 2.3 outlines the weekly distribution of departments, operational focus, and learning scopes.")
    
    # Table 2.3 8-Week Rotational Schedule (Senior Table 2 style)
    add_table_title(doc, 3, "Eight-Week Industrial Training Rotational Schedule")
    t_rot_data = [
        ("Week", "Main Department(s)", "General Focus of Activities"),
        ("Week 1\n(27 - 31 July)", "Unit Pendokumentasian dan Teknikal (BPSM)", "Orientation to public library technical workflows; copy cataloguing in Koha ILS (MARC21/RDA); DDC classification; physical end-processing (ownership stamping, RFID strip embedding, spine labeling); packing transit crates for regional branches."),
        ("Week 2\n(3 - 7 Aug)", "Bahagian Teknologi Maklumat (BTM)", "Workstation hardware diagnostics; internal dust cleaning; RAM (8GB DDR4) and PSU upgrades; system disk imaging via Acronis/Ventoy; TIA/EIA-568B RJ45 network cabling and crimping; Koha server logs and digital portal verification."),
        ("Week 3\n(10 - 14 Aug)", "Unit Sirkulasi (BPPR)", "Public counter loan/return operations adhering to 3-minute KPI; new member registration; 24-hour drive-through drop box clearing; overdue fine receipting; touchscreen WebOPAC assistance; new arrival display setup."),
        ("Week 4\n(18 - 22 Aug)", "Bahagian Rangkaian Perpustakaan", "Regional branch deployments (Penanti, Bertam, Pekan Bagan Ajam); community collection analysis matching the 45:35:10:10 multilingual quota; branch transit distribution; rural reading service models."),
        ("Weeks 3-4\n(Inter-unit)", "Program Galakan Membaca & Outreach", "Primary school outreach deployments; puppet storytelling sessions at SK Permatang Pasir; encyclopedia treasure hunt and 50+ new member registrations at SK Macang Bubok reading carnival."),
        ("Week 5\n(24 - 28 Aug)", "Bahagian Perkhidmatan Perpustakaan (HQ)", "Level 2 Reference Desk inquiries; assisting academic researchers in the closed Malaysiana archive; ensuring Copyright Act 1987 compliance during copying; systematic shelf-reading across Level 1 and 2 stacks."),
        ("Week 6\n(1 - 4 Sept)", "Program Galakan Membaca (Merdeka)", "National Day (Hari Kebangsaan) exhibition setup in main lobby; curating historical hero showcases; conducting children’s Merdeka colouring contests and patriotic secondary school history quizzes."),
        ("Weeks 7-8\n(7 - 18 Sept)", "Unit Projek Khas & ICT", "Special Project: Planning and producing an interactive 360-degree virtual tour of the PPAPP branch network; eye-level panoramic photography; equirectangular stitching; hotspot linking; final presentation to senior management.")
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
        ("Puan Norma binti Abdullah @ Omar", "Pustakawan, Gred S9, Bahagian Khidmat Pengurusan", "Overall Host Supervisor (Pembimbing Industri) and UiTM Liaison; designed the rotational schedule and verified weekly progress."),
        ("Puan Hasliza binti Abd Majid", "Pembantu Pustakawan, Gred S3 (TBK2), Unit Teknikal", "Divisional Mentor for Koha cataloguing, MARC21 bibliographic tagging, and DDC subject classification."),
        ("Encik Parmeswaran A/L Balasubramaniam", "Pembantu Pustakawan, Gred S1, Unit Teknikal", "Supervisor for physical book end-processing, property stamping, RFID security tagging, and plastic jacketing."),
        ("Puan Asmah binti Ahmad", "Penolong Pegawai Teknologi Maklumat, Gred FA6, BTM", "Supervisor for IT diagnostics, hardware maintenance, T568B network cabling, and server infrastructure."),
        ("Encik Mohd Hafizal bin Khalid", "Pembantu Pustakawan, Gred S1, BTM", "Mentor for Koha system administration, database backups, and digital services (WebOPAC, eLib, u-Pustaka)."),
        ("Puan Hajar binti Zakaria", "Pembantu Pustakawan, Gred S1, Bahagian Rangkaian", "Mentor for regional branch deployments, rural library operations, and community reading outreach."),
        ("Dr. Noryana binti Ahmad Khusaini", "Penyelia Fakulti (Faculty Supervisor), KPPIM UiTM", "Academic supervisor; provided curriculum governance, progress monitoring, and final report evaluation."),
        ("Puan Anis Faradella binti Abdul Malik", "Koordinator Latihan Industri, KPPIM UiTM", "Faculty placement coordinator; oversaw placement documentation, ethics compliance, and coursework moderation.")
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
    """Builds Chapter 3: Industrial Training Activities matching senior exemplar."""
    print("Building Chapter 3: Industrial Training Activities...")
    
    add_heading_1(doc, "CHAPTER 3: INDUSTRIAL TRAINING ACTIVITIES")
    
    # Introductory overview paragraph (Senior report signature feature)
    add_body_p(doc, "This chapter outlines the comprehensive activities, practical tasks, and professional responsibilities undertaken during the eight-week industrial training at Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP). The training provided extensive hands-on experience in public library operations, enabling the practical application of classroom theories in a real-world statutory library environment. By actively engaging in technical cataloguing, ICT infrastructure maintenance, frontline circulation, regional branch logistics, reference assistance, community reading outreach, and a specialized virtual tour project, the trainee developed a robust understanding of modern library and information management practices.")
    
    add_heading_2(doc, "3.1 Overview of Industrial Training Activities")
    add_body_p(doc, "The industrial training commenced on Monday, 27 July 2026 and concluded on Friday, 18 September 2026. The trainee adhered strictly to the standard operational working hours from 8:00 AM to 5:00 PM, Monday through Friday, recording daily attendance in the official departmental register. Over the eight-week period, the trainee rotated systematically through six functional divisions, operating under the direct supervision of experienced divisional mentors.")
    
    # Figure 3.1 Training Schedule
    fig_sched = REPO_ROOT / "media" / "report-figures" / "training-schedule.jpeg"
    if fig_sched.exists():
        add_centered_image(doc, fig_sched, width_inches=5.2)
        add_figure_caption(doc, 7, "Approved Eight-Week Departmental Rotational Schedule at PPAPP Headquarters")
        
    add_heading_2(doc, "3.2 Detailed Description of Tasks, Projects, and Activities")
    add_body_p(doc, "The following subsections provide a detailed chronological and departmental account of all operational tasks, special projects, and outreach activities executed throughout the eight-week placement.")
    
    add_heading_3(doc, "3.2.1 Week 1: Unit Pendokumentasian dan Teknikal (27th July – 31st July 2026)")
    add_body_p(doc, "During the first week, the trainee was assigned to the Unit Pendokumentasian dan Teknikal within the Information Resource Development Division under the supervision of senior cataloguer Puan Hasliza binti Abd Majid. The unit is responsible for cataloguing, classifying, and physically processing all newly acquired library materials before they are distributed to public shelves or branch libraries.")
    
    add_body_p(doc, "The primary technical task involved creating and editing bibliographic records in the Koha Integrated Library System (Koha ILS) using standard MARC21 and Resource Description and Access (RDA) formats. Under mentorship, the trainee processed five newly acquired book titles comprising seventy-six physical copies across various disciplines. The workflow required verifying bibliographic elements across standardized MARC21 tags:")
    
    marc_points = [
        ("Tag 020 (ISBN)", "Inputting and validating the 13-digit International Standard Book Number without hyphens to maintain database search accuracy."),
        ("Tag 100 (Main Entry - Personal Name)", "Formulating author access points in inverted order (Surname, Forename) in accordance with RDA authorized access conventions."),
        ("Tag 245 (Title Statement)", "Recording the title proper in subfield $a, other title information in $b, and the statement of responsibility in $c, verifying capitalization against the title page."),
        ("Tag 264 (Production, Publication, Distribution)", "Inputting publication place ($a), publisher name ($b), and copyright year ($c), adhering to modern RDA practice replacing obsolete AACR2 tag 260."),
        ("Tags 336, 337, 338 (RDA Content, Media, Carrier)", "Specifying content type ($a text $2 rdacontent), media type ($a unmediated $2 rdamedia), and carrier type ($a volume $2 rdacarrier)."),
        ("Tag 650 (Subject Added Entry - Topical Term)", "Assigning controlled subject headings derived from the Sears List of Subject Headings to ensure optimal discovery in WebOPAC."),
        ("Tag 942 / 952 (Koha Item Holdings)", "Generating item holding records specifying item type, shelving location, permanent home branch, and unique barcode numbers.")
    ]
    for tag_name, tag_desc in marc_points:
        p_marc = doc.add_paragraph(style='Normal')
        set_para_format(p_marc, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before_pt=2, space_after_pt=3, line_spacing=1.3)
        r_b = p_marc.add_run(f"• {tag_name}: ")
        set_run_font(r_b, font_name="Arial", size_pt=10.5, bold=True)
        r_d = p_marc.add_run(tag_desc)
        set_run_font(r_d, font_name="Arial", size_pt=10.5, bold=False)
        
    # Figure 3.2 Koha Cataloguing Screenshot
    fig_koha = REPO_ROOT / "media" / "report-figures" / "koha-cataloguing-interface.png"
    if fig_koha.exists():
        add_centered_image(doc, fig_koha, width_inches=5.2)
        add_figure_caption(doc, 8, "Koha ILS Bibliographic Cataloguing Interface (MARC21 Record Entry)")
        
    add_body_p(doc, "Following bibliographic creation, the trainee performed Dewey Decimal Classification (DDC 23rd edition) to assign accurate class numbers, consulting official DDC schedules and verifying relative index numbers against existing Koha shelf-lists to avoid call number collisions.")
    
    add_body_p(doc, "Physical end-processing was supervised by Encik Parmeswaran A/L Balasubramaniam. The trainee processed all seventy-six physical volumes through five meticulous physical stages: (1) applying ownership ink stamps to the title page verso and designated secret security pages; (2) printing and affixing call number labels exactly 2.5 cm from the bottom of the spine; (3) affixing matching barcode labels on the lower back cover; (4) inserting electromagnetic RFID theft-detection strips deep within the spine cavity; and (5) wrapping high-cost items (exceeding RM100.00) in clear polypropylene film. Completed items were sorted into colour-coded delivery crates for branch transit under the direction of Encik Zambri.")
    
    add_heading_3(doc, "3.2.2 Week 2: Bahagian Teknologi Maklumat (3rd August – 7th August 2026)")
    add_body_p(doc, "In Week 2, the trainee was attached to the Information Technology Division (Bahagian Teknologi Maklumat - BTM) under the mentorship of Assistant IT Officer Puan Asmah binti Ahmad and Encik Mohd Hafizal bin Khalid. This placement provided extensive exposure to library systems administration, hardware diagnostics, and network infrastructure maintenance.")
    
    add_body_p(doc, "The week began with preventative hardware maintenance on public access and staff workstations. The trainee dismantled computer casings, utilized an industrial electric air blower and anti-static brushes to eliminate accumulated dust, replaced faulty power supply units (PSUs), and installed 8 GB DDR4 RAM upgrades to accelerate system response times. Workstations were subjected to power-on self-test (POST) diagnostics to verify BIOS recognition and memory timing stability.")
    
    add_body_p(doc, "In system recovery procedures, the trainee executed disk imaging using Acronis True Image booted from a multi-ISO Ventoy UEFI USB drive. Master disk images containing Windows 11 Enterprise, Koha client configurations, and cybersecurity software were deployed to newly configured administrative workstations, reducing setup duration from three hours per terminal to approximately twelve minutes.")
    
    add_body_p(doc, "Network infrastructure maintenance involved fabricating and terminating Category 6 (Cat6) unshielded twisted pair (UTP) network cables for the Level 2 administrative office. The trainee stripped outer jackets, arranged eight copper conductors in accordance with the TIA/EIA-568B standard (White-Orange, Orange, White-Green, Blue, White-Blue, Green, White-Brown, Brown), inserted conductors into modular RJ45 connectors, and crimped them with ratcheting hand tools. Every cable was verified using an RJ45 master-remote continuity tester to ensure zero pin-out transpositions.")
    
    add_body_p(doc, "The trainee also assisted in monitoring Koha ILS server access logs, verifying database indexing services, and conducting compatibility tests on digital access platforms including the WebOPAC portal, the eLib mobile lending app, and national u-Pustaka services across desktop and mobile browsers.")
    
    add_heading_3(doc, "3.2.3 Week 3: Unit Sirkulasi (10th August – 14th August 2026)")
    add_body_p(doc, "Week 3 focused on frontline public services within the Circulation Unit (Unit Sirkulasi) on the ground floor of headquarters, supervised by Encik Mohd Hafiz and Puan Siti Hajar. Frontline circulation requires strict adherence to PPAPP’s Client Charter, which mandates processing borrowing and returning transactions within three minutes per patron and registering new memberships within ten minutes.")
    
    add_body_p(doc, "The trainee operated circulation counters using handheld laser barcode scanners and RFID reader pads integrated with the Koha circulation module. Daily routines included scanning membership cards, charging and discharging books, processing loan renewals, and inspecting returned items for physical damage. Before public opening hours at 9:45 AM, the trainee cleared the outside 24-hour drive-through book drop box, scanning all returned volumes to update system status and prevent unwarranted overdue penalties.")
    
    add_body_p(doc, "Overdue fine administration involved checking system fine calculations, collecting payments, issuing official computerized receipts, and explaining borrowing policies to patrons. In addition, the trainee provided direct patron advisory at the dedicated WebOPAC touchscreen kiosks, guiding students, senior citizens, and parents in conducting keyword, title, and author searches, and physically escorting patrons to stack aisles to locate required items.")
    
    add_heading_3(doc, "3.2.4 Week 4: Bahagian Rangkaian Perpustakaan (18th August – 22nd August 2026)")
    add_body_p(doc, "In Week 4, the trainee joined the Library Network Division (Bahagian Rangkaian Perpustakaan) under the supervision of Puan Hajar binti Zakaria, travelling to various community branch libraries across mainland Penang, including Perpustakaan Cawangan Penanti, Bertam, and Pekan Bagan Ajam.")
    
    add_body_p(doc, "Branch deployments highlighted the unique operational dynamics of community libraries. The trainee assisted branch staff in opening routines, shelving, counter duties, and inventory intake. Special attention was given to analyzing local collection profiles, observing how branch acquisitions reflect the surrounding community demographics through PPAPP’s mandatory multilingual ratio (45% Malay, 35% English, 10% Chinese, and 10% Tamil). The trainee also participated in sorting transit boxes delivered from headquarters, updating item status codes from 'In Transit' to 'Available on Shelf' in Koha.")
    
    add_heading_3(doc, "3.2.5 Weeks 3-4: School Reading Outreach & Community Carnivals")
    add_body_p(doc, "Concurrently during Weeks 3 and 4, the trainee participated in active community outreach deployments organized by the Reading Promotion Unit, bringing library services directly to primary school students:")
    
    add_body_p(doc, "Outreach at SK Permatang Pasir: The outreach team deployed library vehicles to conduct reading promotion sessions for over forty primary pupils. The trainee organized an interactive hand-puppet storytelling session, conducted reference book exploration games, and demonstrated how teachers could access thousands of digital storybooks via the state eLib mobile application.")
    
    add_body_p(doc, "Reading Carnival at SK Macang Bubok: On 19 August 2026, the trainee participated in a regional reading carnival involving three neighbouring primary schools. The trainee designed and conducted an encyclopedia treasure hunt game, challenging pupils to locate geographical and scientific facts using reference volumes. During this single event, the team registered over fifty new primary school students for free Koha library memberships, issuing official membership cards on-site.")
    
    add_heading_3(doc, "3.2.6 Week 5: Bahagian Perkhidmatan Perpustakaan - Headquarters Operations (24th August – 28th August 2026)")
    add_body_p(doc, "In Week 5, the trainee returned to headquarters to operate on Level 2 within the Information and Reference Counter and the closed-access Malaysiana Collection. This placement demanded advanced reference interview techniques and careful archival handling.")
    
    add_body_p(doc, "The trainee handled complex reference inquiries from university researchers, local historians, and school educators. Queries involved retrieving historical Penang government gazettes, colonial annual reports, historical state maps, and microfilms. When researchers requested photocopies of rare materials, the trainee enforced strict compliance with the Malaysian Copyright Act 1987, ensuring that reproduction did not exceed allowable scholarly limits and that fragile bindings were protected from mechanical stress.")
    
    add_body_p(doc, "Daily stack maintenance on Level 1 and Level 2 included systematic shelf-reading. The trainee verified call numbers from left to right across bays, identifying misshelved books, righting tilted volumes, and flagging damaged items for repair in the technical unit.")
    
    add_heading_3(doc, "3.2.7 Week 6: Program Galakan Membaca & Sambutan Hari Kebangsaan (1st September – 4th September 2026)")
    add_body_p(doc, "Week 6 coincided with Malaysia's 69th National Day (Hari Kebangsaan) celebrations. The trainee worked alongside the Reading Promotion Unit to design and curate patriotic exhibitions and community programmes in the main lobby.")
    
    add_body_p(doc, "The team curated a historical exhibition showcasing rare photographs of national independence leaders, colonial newspaper headlines from August 1957, and biographical literature on Penang historical figures. In addition, the trainee coordinated a children’s Merdeka colouring contest and a secondary school patriotic history quiz, managing registration, judging logistics, and distributing commemorative book prizes.")
    
    add_heading_3(doc, "3.2.8 Weeks 7-8: Special Project - 360-Degree Virtual Tour of PPAPP Branch Network (7th September – 18th September 2026)")
    add_body_p(doc, "During the final two weeks of the attachment, the trainee conceptualized, captured, and assembled a comprehensive 360-Degree Virtual Tour of the PPAPP branch library network. The project was designed as a value-added digital asset to enhance public outreach, allowing prospective visitors, students, and tourists to explore library interiors remotely.")
    
    add_body_p(doc, "Phase 1: Planning and Field Photography: The trainee collaborated with BTM to review architectural floor plans across key facilities (Seberang Jaya headquarters, Bertam branch, Penanti branch, and Bagan Ajam branch). Utilizing a specialized 360-degree dual-fisheye camera mounted on a weighted levelling tripod, panoramic photographs were captured at eye level (1.5 metres). Shooting schedules were conducted during low-traffic morning hours to prevent public privacy violations.")
    
    add_body_p(doc, "Phase 2: Digital Stitching and Interactive Hotspot Authoring: Raw equirectangular images were stitched, color-corrected, and imported into virtual tour authoring software. The trainee constructed a unified navigation hierarchy featuring interactive directional arrows, informational hotspots detailing section functions (e.g., Children's Section, Multimedia Lab, Malaysiana Room), and an interactive floor map.")
    
    add_body_p(doc, "Phase 3: Deployment and Promotional Portal: The completed virtual tour was packaged for web hosting and tested across desktop and mobile devices. To facilitate public access, the trainee produced a promotional portal card featuring a high-resolution QR code, presented in Figure 3.3. The project was formally presented to Director Puan Norlina, Host Supervisor Puan Norma, and IT Head Puan Asmah, receiving high commendation for enhancing PPAPP’s digital presence.")
    
    # Figure 3.3 Virtual Tour QR Code Portal
    fig_qr = REPO_ROOT / "media" / "report-figures" / "ppapp_virtual_tour_card.png"
    if fig_qr.exists():
        add_centered_image(doc, fig_qr, width_inches=4.2)
        add_figure_caption(doc, 9, "Interactive QR Code Access to PPAPP 360° Virtual Tour Prototype")
        
    add_heading_2(doc, "3.3 Skills, Knowledge, and Competencies Applied or Developed")
    add_body_p(doc, "The diverse range of activities undertaken during the eight-week industrial training provided a comprehensive platform to develop, apply, and refine specialized competencies in library and information science. These competencies are categorized and analyzed as follows:")
    
    add_heading_3(doc, "3.3.1 Technical Competencies in Library and Information Management")
    add_body_p(doc, "Technical proficiency forms the core of professional library practice. The trainee demonstrated mastery in bibliographic control using the Koha ILS, applying MARC21 standards, RDA guidelines, and Sears subject headings to produce error-free bibliographic records. The practical application of Dewey Decimal Classification reinforced skills in content analysis and number building. In addition, physical processing proficiencies—including RFID strip insertion, spine label alignment, and polypropylene jacketing—instilled an acute appreciation for physical preservation standards.")
    
    add_heading_3(doc, "3.3.2 Development of Digital, Information, and Organisational Skills")
    add_body_p(doc, "Engaging with BTM enabled the acquisition of robust ICT skills, including PC hardware diagnostics, modular power supply replacement, and BIOS optimization. The execution of disk imaging using Acronis and Ventoy provided practical insight into automated system deployment, while precision TIA/EIA-568B network cabling demonstrated the physical infrastructure supporting modern library networks. The successful completion of the 360-degree virtual tour enhanced digital media capture, equirectangular stitching, and interactive web authoring skills.")
    
    add_heading_3(doc, "3.3.3 Soft Skills and Professional Behaviour")
    add_body_p(doc, "Frontline counter duties and community reading outreach provided extensive opportunities to hone interpersonal communication, active listening, and public relations. Serving diverse demographics—from young children to senior citizens—demanded empathy, patience, and clarity. When managing overdue fine disputes or long borrowing lines, the trainee maintained professional poise, de-escalating frustration through transparent explanations and courteous service.")
    
    add_heading_3(doc, "3.3.4 Professional Values and Ethical Awareness")
    add_body_p(doc, "Operating within a public institution reinforced vital ethical responsibilities, including user privacy under Malaysian data protection principles, equitable access to information regardless of socio-economic background, and strict adherence to intellectual property regulations under the Malaysian Copyright Act 1987 during reference reproduction.")
    
    add_heading_3(doc, "3.3.5 Holistic Professional Development")
    add_body_p(doc, "Rotating across disparate units fostered organizational versatility, enabling the trainee to comprehend the interdependence of library departments. Acquisition directly feeds cataloguing, cataloguing enables circulation discovery, IT infrastructure sustains counter speed, and outreach ensures that community members actively utilize library resources.")
    
    add_heading_3(doc, "3.3.6 Overall Reflection on Competency Development")
    add_body_p(doc, "The eight-week attachment at PPAPP provided a transformative learning experience. Integrating the trainee’s 18 years of academic library background with state public library workflows created a rich comparative understanding of information management, solidifying professional readiness to contribute effectively to Malaysia’s evolving information landscape.")
    
    add_page_break(doc)


print("Chapter 3 builder appended.")

# ---------------------------------------------------------------------------
# Chapter 4: Learning Outcomes and Achievements
# ---------------------------------------------------------------------------

def build_chapter_4(doc):
    """Builds Chapter 4: Learning Outcomes and Achievements matching senior exemplar."""
    print("Building Chapter 4: Learning Outcomes and Achievements...")
    
    add_heading_1(doc, "CHAPTER 4: LEARNING OUTCOMES AND ACHIEVEMENTS")
    
    # Introductory overview paragraph (Senior report signature feature)
    add_body_p(doc, "This chapter discusses what was learnt, personal growth experienced, and the professional accomplishments achieved during the eight-week industrial training at Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP). The discussion connects the activities, tasks, and responsibilities detailed in Chapter 3 with the theoretical knowledge, practical skills, and professional values gained throughout the placement. It demonstrates how engagement in technical cataloguing, ICT maintenance, frontline circulation, reference inquiries, community outreach, and the virtual tour project contributed to comprehensive professional development. In addition, this chapter provides an analytical comparative matrix between academic and public library paradigms, highlights major accomplishments, and evaluates operational challenges overcome.")
    
    add_heading_2(doc, "4.1 Reflection on Learning Outcomes")
    add_body_p(doc, "The industrial training program is structured to fulfill the Course Learning Outcomes (CLOs) of IML310, linking psychomotor execution (CLO1), cognitive process explanation (CLO2), problem-solving proposals (CLO3), and affective workplace interaction (CLO4). Table 4.1 synthesizes the operational activities executed across departments with their direct learning outcomes.")
    
    # Table 4.1 Learning Outcomes by Department (Senior Table 3 style)
    add_table_title(doc, 5, "Summary of Learning Outcomes by Department – PPAPP Industrial Training")
    t_lo_data = [
        ("Week / Department", "Key Tasks and Activities", "Main Learning Outcomes (Knowledge, Skills, Attitude)"),
        ("Week 1:\nUnit Pendokumentasian dan Teknikal", "Creating and editing MARC21/RDA bibliographic records in Koha ILS; assigning DDC 23rd edition class numbers; Sears subject indexing; ownership stamping, 2.5 cm labeling, RFID theft strip insertion, and polypropylene jacketing.", "Deepened mastery of bibliographic metadata standards; recognized the necessity of zero-error data input for OPAC discoverability; acquired manual dexterity and speed in physical preservation; cultivated high attention to detail."),
        ("Week 2:\nBahagian Teknologi Maklumat (BTM)", "Performing workstation dust blow-out, 8GB DDR4 RAM and PSU upgrades; deploying disk images using Acronis via Ventoy UEFI USB; fabricating TIA/EIA-568B Cat6 RJ45 cables; monitoring Koha server access logs.", "Gained practical troubleshooting capability in PC hardware diagnostics; mastered rapid automated OS deployment; developed precision in network cable crimping and continuity testing; appreciated the foundational role of ICT in modern libraries."),
        ("Week 3:\nUnit Sirkulasi (Circulation)", "Managing loan, return, and renewal transactions within 3-minute KPI; clearing 24-hour drive-through drop boxes; collecting overdue fines; assisting patrons on touchscreen WebOPAC kiosks; arranging new book displays.", "Honed frontline customer service and de-escalation skills; increased confidence when communicating with diverse patrons; developed speed in barcode/RFID scanning; understood the critical interdependence between circulation and cataloguing."),
        ("Week 4:\nBahagian Rangkaian Perpustakaan", "Deploying to regional community branches (Penanti, Bertam, Bagan Ajam); analyzing localized collection profiles matching the 45:35:10:10 language quota; processing branch transit crates.", "Gained insights into community-specific information needs; observed how regional branches reduce economic barriers for rural families; appreciated supply chain logistics in multi-branch public library networks."),
        ("Weeks 3-4:\nProgram Galakan Membaca (Outreach)", "Conducting puppet storytelling at SK Permatang Pasir; organizing encyclopedia treasure hunt games and registering 50+ new student memberships at SK Macang Bubok reading carnival.", "Developed public speaking and group facilitation abilities; learned creative approaches to engage young children; recognized the social responsibility of public libraries in fostering early literacy."),
        ("Week 5:\nBahagian Perkhidmatan Perpustakaan (HQ)", "Staffing the Level 2 Reference Desk; retrieving rare historical materials from the closed Malaysiana archive; enforcing Copyright Act 1987 compliance during copying; systematic stack shelf-reading.", "Mastered reference interview techniques for academic and historical inquiries; developed respect for archival handling and cultural preservation; understood legal copyright boundaries; acquired discipline in shelf-reading."),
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
        ("Primary User Demographics", "Homogeneous scholarly community consisting of undergraduate and postgraduate students, faculty lecturers, academic researchers, and university staff.", "Highly heterogeneous general public spanning infants, primary/secondary school pupils, college students, working adults, homemakers, and retirees."),
        ("Classification Scheme", "Library of Congress Classification (LCC): Alphanumeric notation providing highly granular subject differentiation suited for specialized academic research.", "Dewey Decimal Classification (DDC): Decimal numeric notation optimized for intuitive public self-service, open browsing, and broad disciplinary grouping."),
        ("Collection Development Mandate", "Curriculum-aligned academic monographs, peer-reviewed journals, reference treatises, course reserves, and subscribed electronic scholarly databases.", "Popular multilingual reading materials governed by strict state language quotas (45% Malay, 35% English, 10% Chinese, 10% Tamil), lifelong learning guides, and local history."),
        ("Circulation & Access Policy", "Restricted institutional borrowing based on university identification; structured loan quotas aligned with academic standing (undergraduate, postgrad, faculty).", "Open public borrowing for all registered citizens upon presentation of MyKad; standard loan quota of 10 books for 21 days with 24/7 drive-through drop-box access."),
        ("Information Literacy & Outreach", "Specialized academic information literacy classes, EndNote citation workshops, research consultation, and faculty liaison services.", "Community literacy carnivals, school puppet storytelling, mobile library bus deployments, school holiday competitions, and national day cultural exhibitions."),
        ("Special Archival Focus", "University institutional repository, faculty publications, theses, dissertations, and historical institutional archives.", "Preservation of local state heritage in the Malaysiana archive, state government gazettes, historical colonial newspapers, and community oral histories.")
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
        ("Fabricated and verified 5 Cat6 TIA/EIA-568B network cable drops for the Level 2 office with 100% pinout continuity.", "Network cabling termination, physical layer troubleshooting, ratcheting crimper operation, and cable tester verification."),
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
    
    add_heading_1(doc, "CHAPTER 5: RECOMMENDATIONS AND CONCLUSION")
    
    # Introductory overview paragraph (Senior report signature feature)
    add_body_p(doc, "This chapter offers constructive recommendations aimed at improving the industrial training programme for future cohorts, while proposing actionable enhancements for the host organisation to strengthen its information management practices. The discussion synthesizes operational observations drawn from daily routines, specialised project deliverables, and inter-divisional collaboration. The chapter concludes with a summative reflection on the key findings, insights, and transformative value of the eight-week industrial training experience at Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP).")
    
    add_heading_2(doc, "5.1 Suggestions for Improvements in the Industrial Training Programme")
    add_body_p(doc, "Continuous enhancement of academic curricula depends upon periodic feedback from practical fieldwork attachments. To ensure that the Diploma in Library Informatics (CDIM144) programme maintains high alignment with industry demands, the following suggestions are presented for consideration by the Faculty of Information Management:")
    
    add_heading_3(doc, "5.1.1 Extended Training Period (8 to 10–12 Weeks)")
    add_body_p(doc, "The current eight-week duration provides adequate initial orientation but proves constrained when trainees attempt to execute comprehensive, value-added digital projects alongside multi-departmental rotations. Extending the attachment period to ten or twelve weeks would enable students to complete full project lifecycles—from requirements analysis to live system deployment—while allocating dedicated time to master complex cataloguing standards and branch operations without scheduling friction.")
    
    add_heading_3(doc, "5.1.2 Strengthening University-Industry Communication (Pre-placement Koha ILS Lab Simulations)")
    add_body_p(doc, "While students receive sound theoretical grounding in cataloguing principles, direct hands-on exposure to live Integrated Library Systems (ILS) remains limited prior to placement. Establishing simulated Koha ILS laboratory practicums during campus semesters—focusing on practical MARC21 data entry (tags 264, 336-338, 952), DDC classification, and patron circulation modules—would significantly reduce the on-site onboarding learning curve, enabling students to perform productive technical work immediately upon arrival.")
    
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
    add_body_p(doc, "While PPAPP’s Koha ILS operates reliably for physical monograph management, digital resources and electronic storybooks from the eLib platform are currently catalogued through separate workflows. Conducting specialized internal workshops on entering electronic resource records into Koha—utilizing MARC21 tag 856 for direct electronic hyperlinks and 336-338 for electronic carrier types—would unify discovery, enabling patrons to search physical and digital collections through a single WebOPAC interface.")
    
    add_heading_3(doc, "5.2.2 Improving Preservation and Access to Local Heritage (Koleksi Malaysiana Digitization)")
    add_body_p(doc, "The Level 2 Malaysiana Collection houses invaluable historical documents, state government publications, and colonial newspapers. To safeguard fragile paper bindings from handling deterioration while widening public research access, PPAPP should establish a structured digital preservation project. High-resolution overhead scanning combined with Optical Character Recognition (OCR) would allow researchers to search historical texts full-text online while preserving original physical archives in climate-controlled storage.")
    
    add_heading_3(doc, "5.2.3 Modernising Event Management and Public ICT Workstations")
    add_body_p(doc, "In Week 2, the trainee observed that several older public desktop computers in the multimedia corner exhibited sluggish boot times and browser latency during peak hours. Progressively replacing legacy mechanical hard disk drives with fast 512 GB Solid-State Drives (SSDs) and upgrading memory to 8 GB DDR4 would dramatically accelerate system responsiveness, enhancing user satisfaction for students and job-seekers conducting online research.")
    
    add_heading_3(doc, "5.2.4 Summary of Organizational Recommendations")
    add_body_p(doc, "Table 5.2 summarizes the proposed organizational enhancements for PPAPP across technological, preservation, and service domains.")
    
    # Table 5.2 Summary of Organizational Recommendations
    add_table_title(doc, 10, "Summary of Recommendations for PPAPP Operational Enhancement")
    t_rec_data = [
        ("No.", "Operational Domain", "Concrete Strategic Proposal", "Anticipated Organizational Impact"),
        ("1", "Digital Metadata & ILS", "Integrate eLib digital monographs into the central Koha database using MARC21 856 electronic location tags.", "Creates a unified single-search discovery platform across physical books and digital e-books in WebOPAC."),
        ("2", "Archival Preservation", "Initiate a systematic digital preservation project for rare Malaysiana historical materials and colonial gazettes.", "Protects delicate paper heritage from physical handling while expanding remote scholarly research access."),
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
    
    app_items = [
        ("APPENDIX A", "Official Placement and Acceptance Letters", "Contains official correspondence between Universiti Teknologi MARA (UiTM) Cawangan Kedah and Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP), including the formal placement application letter, student letter of undertaking, and institutional acceptance confirmation."),
        ("APPENDIX B", "Weekly Industrial Training Logbook Records", "Presents the compiled eight-week summary logs reflecting forty working days of daily tasks, divisional rotations, supervisor sign-offs, and attendance sheets verified throughout the internship."),
        ("APPENDIX C", "Sample MARC21 Bibliographic and Holdings Records in Koha ILS", "Documents sample MARC21 cataloguing records created by the trainee in the Koha ILS, illustrating specific tagging structures across fields 020, 100, 245, 264, 336-338, 650, 942, and 952."),
        ("APPENDIX D", "Photographic Documentation of Technical and Community Activities", "Compiles comprehensive photographic records capturing daily tasks across technical book processing, PC hardware maintenance, T568B network cabling, circulation counter services, and school reading carnivals."),
        ("APPENDIX E", "Project Portfolio: PPAPP Branch Network 360-Degree Virtual Tour", "Presents the architectural storyboard, panoramic capture nodes, equirectangular stitching workflow, and promotional portal QR code for the completed 360-degree virtual tour prototype.")
    ]
    
    for app_code, app_title, app_desc in app_items:
        add_heading_2(doc, f"{app_code}: {app_title}")
        add_body_p(doc, app_desc)
        
        # In Appendix E, embed the QR Code Card
        if app_code == "APPENDIX E":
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
    
    # 4. Build Document Structure
    build_section_0(doc, sectPrs[0])
    build_section_1(doc, sectPrs[1])
    build_chapter_1(doc)
    build_chapter_2(doc)
    build_chapter_3(doc)
    build_chapter_4(doc)
    build_chapter_5(doc)
    build_references_and_appendices(doc, sectPrs[2])
    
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
