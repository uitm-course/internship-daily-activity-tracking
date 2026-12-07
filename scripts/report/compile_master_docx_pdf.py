"""
compile_master_docx_pdf.py
==========================
Compiles the audited master report `report/IML310-INTERN-REPORT.md` directly into:
  - `report/IML310-INTERN-REPORT.docx`
  - `report/IML310-INTERN-REPORT.pdf` (via Microsoft Word COM)

Uses `references/exemplars/IML310-Senior-Example-Report.docx` for A4 page setup,
1.0-inch margins, section breaks (Title Pages / Roman Front Matter / Arabic Body),
and UiTM typography (Arial 11 pt body & tables, 1.5 line spacing, light-gray shaded headers,
dynamic Word TOC / LOT / TOF SEQ fields).
"""

import copy
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

import docx
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

REPO_ROOT = Path(__file__).resolve().parents[2]
MD_PATH = REPO_ROOT / "report" / "IML310-INTERN-REPORT.md"
TEMPLATE_PATH = REPO_ROOT / "references" / "exemplars" / "IML310-Senior-Example-Report.docx"
DOCX_OUT = REPO_ROOT / "report" / "IML310-INTERN-REPORT.docx"
DOCX_BAK = REPO_ROOT / "report" / "IML310-INTERN-REPORT.docx.bak"
DOCX_COPY = REPO_ROOT / "report" / "output" / "IML310-INTERN-REPORT.docx"
PDF_OUT = REPO_ROOT / "report" / "IML310-INTERN-REPORT.pdf"


def set_run_font(run, font_name="Arial", size_pt=11, bold=None, italic=None, color_rgb=None):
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
    rFonts_list = rPr.xpath("./w:rFonts")
    rf = rFonts_list[0] if rFonts_list else OxmlElement("w:rFonts")
    if not rFonts_list:
        rPr.append(rf)
    rf.set(qn("w:ascii"), font_name)
    rf.set(qn("w:hAnsi"), font_name)
    rf.set(qn("w:cs"), font_name)


def set_para_format(
    p,
    align=WD_ALIGN_PARAGRAPH.JUSTIFY,
    space_before_pt=0,
    space_after_pt=6,
    line_spacing=1.5,
    keep_with_next=False,
    left_indent_in=0.0,
):
    p.alignment = align
    pf = p.paragraph_format
    pf.space_before = Pt(space_before_pt)
    pf.space_after = Pt(space_after_pt)
    pf.line_spacing = line_spacing
    pf.keep_with_next = keep_with_next
    if left_indent_in:
        pf.left_indent = Inches(left_indent_in)


def split_md_table_row(tl: str):
    """Split a markdown table row on '|' outside inline backtick spans."""
    masked = re.sub(r"`([^`]+)`", lambda m: "`" + m.group(1).replace("|", "\uE002") + "`", tl.strip())
    cells = [c.strip().replace("\uE002", "|") for c in masked.split("|")[1:-1]]
    return cells


def normalize_inline_md(text: str) -> str:
    """Clean markdown-only escapes and links for Word run parsing."""
    s = text.replace(r"\*", "\uE001")
    # Convert markdown links [label](url) -> label (url) unless label already contains url or url is internal anchor
    def _rep_link(m):
        lbl, href = m.group(1), m.group(2)
        if href.startswith("#") or href in lbl:
            return lbl
        if href.startswith("http"):
            return f"{lbl} ({href})"
        return lbl

    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", _rep_link, s)
    # Strip backticks around inline code cleanly
    s = re.sub(r"`([^`]+)`", r"\1", s)
    return s


def add_formatted_runs(p, text: str, font_name="Arial", size_pt=11, base_bold=False, base_italic=False):
    """Parse **bold** and *italic* tokens cleanly into styled Word runs."""
    clean = normalize_inline_md(text)
    if not clean:
        return
    if ("**" not in clean and "*" not in clean) or (base_bold and base_italic):
        r = p.add_run(clean.replace("\uE001", "*"))
        set_run_font(r, font_name=font_name, size_pt=size_pt, bold=base_bold, italic=base_italic)
        return

    tokens = re.split(r"(\*\*\*[^*]+?\*\*\*|\*\*[^*]+?\*\*|\*[^*\n]+?\*)", clean)
    for tok in tokens:
        if not tok:
            continue
        if tok.startswith("***") and tok.endswith("***") and len(tok) > 6:
            r = p.add_run(tok[3:-3].replace("\uE001", "*"))
            set_run_font(r, font_name=font_name, size_pt=size_pt, bold=True, italic=True)
        elif tok.startswith("**") and tok.endswith("**") and len(tok) > 4:
            r = p.add_run(tok[2:-2].replace("\uE001", "*"))
            set_run_font(r, font_name=font_name, size_pt=size_pt, bold=True, italic=base_italic)
        elif tok.startswith("*") and tok.endswith("*") and len(tok) > 2:
            r = p.add_run(tok[1:-1].replace("\uE001", "*"))
            set_run_font(r, font_name=font_name, size_pt=size_pt, bold=base_bold, italic=True)
        else:
            r = p.add_run(tok.replace("\uE001", "*"))
            set_run_font(r, font_name=font_name, size_pt=size_pt, bold=base_bold, italic=base_italic)


def add_body_p(
    doc,
    text="",
    space_before_pt=0,
    space_after_pt=6,
    line_spacing=1.5,
    bold=False,
    italic=False,
    align=WD_ALIGN_PARAGRAPH.JUSTIFY,
    left_indent_in=0.0,
    size_pt=11,
    font_name="Arial",
):
    p = doc.add_paragraph(style="Normal")
    set_para_format(
        p,
        align=align,
        space_before_pt=space_before_pt,
        space_after_pt=space_after_pt,
        line_spacing=line_spacing,
        left_indent_in=left_indent_in,
    )
    if text:
        add_formatted_runs(p, text, font_name=font_name, size_pt=size_pt, base_bold=bold, base_italic=italic)
    return p


def add_heading_1(doc, text, page_break_before=True):
    p = doc.add_paragraph(style="Heading 1")
    set_para_format(p, align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=12, space_after_pt=10, line_spacing=1.15, keep_with_next=True)
    p.paragraph_format.page_break_before = page_break_before
    r = p.add_run(normalize_inline_md(text).upper())
    set_run_font(r, font_name="Arial", size_pt=14, bold=True)
    return p


def add_heading_2(doc, text, page_break_before=False):
    p = doc.add_paragraph(style="Heading 2")
    set_para_format(p, align=WD_ALIGN_PARAGRAPH.LEFT, space_before_pt=12, space_after_pt=4, line_spacing=1.15, keep_with_next=True)
    p.paragraph_format.page_break_before = page_break_before
    r = p.add_run(normalize_inline_md(text))
    set_run_font(r, font_name="Arial", size_pt=12, bold=True)
    return p


def add_heading_3(doc, text):
    p = doc.add_paragraph(style="Heading 3")
    set_para_format(p, align=WD_ALIGN_PARAGRAPH.LEFT, space_before_pt=8, space_after_pt=3, line_spacing=1.15, keep_with_next=True)
    r = p.add_run(normalize_inline_md(text))
    set_run_font(r, font_name="Arial", size_pt=11, bold=True)
    return p


def add_heading_4(doc, text):
    p = doc.add_paragraph(style="Normal")
    set_para_format(p, align=WD_ALIGN_PARAGRAPH.LEFT, space_before_pt=8, space_after_pt=3, line_spacing=1.15, keep_with_next=True)
    r = p.add_run(normalize_inline_md(text))
    set_run_font(r, font_name="Arial", size_pt=11, bold=True, italic=True)
    return p


def add_prelim_heading(doc, text, page_break_before=True):
    p = doc.add_paragraph(style="Normal")
    set_para_format(p, align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=12, space_after_pt=12, line_spacing=1.15, keep_with_next=True)
    p.paragraph_format.page_break_before = page_break_before
    r = p.add_run(text.upper())
    set_run_font(r, font_name="Arial", size_pt=14, bold=True)
    return p


def add_page_break(doc):
    p = doc.add_paragraph()
    set_para_format(p, align=WD_ALIGN_PARAGRAPH.LEFT, space_before_pt=0, space_after_pt=0, line_spacing=1.0)
    run = p.add_run()
    br = OxmlElement("w:br")
    br.set(qn("w:type"), "page")
    run._r.append(br)
    return p


def add_field(p, field_code: str):
    p_elem = p._element
    for ftype, txt in [("begin", None), (None, f" {field_code} "), ("separate", None), ("end", None)]:
        r = OxmlElement("w:r")
        if ftype is not None:
            fc = OxmlElement("w:fldChar")
            fc.set(qn("w:fldCharType"), ftype)
            r.append(fc)
        else:
            instr = OxmlElement("w:instrText")
            instr.set(qn("xml:space"), "preserve")
            instr.text = txt
            r.append(instr)
        p_elem.append(r)


def add_seq_caption(doc, label: str, num_val: str, title: str, align, size_pt: float, bold: bool, italic: bool):
    p = doc.add_paragraph(style="Normal")
    space_before = 4 if label == "Figure" else 12
    space_after = 10 if label == "Figure" else 4
    set_para_format(p, align=align, space_before_pt=space_before, space_after_pt=space_after, line_spacing=1.15, keep_with_next=(label == "Table"))

    p_elem = p._element
    r1 = OxmlElement("w:r")
    t1 = OxmlElement("w:t")
    t1.set(qn("xml:space"), "preserve")
    t1.text = f"{label} "
    r1.append(t1)
    p_elem.append(r1)

    for ftype, instr_txt, disp_txt in [
        ("begin", None, None),
        (None, f" SEQ {label} \\* ARABIC ", None),
        ("separate", None, None),
        (None, None, str(num_val)),
        ("end", None, None),
    ]:
        r = OxmlElement("w:r")
        if ftype:
            fc = OxmlElement("w:fldChar")
            fc.set(qn("w:fldCharType"), ftype)
            r.append(fc)
        elif instr_txt:
            instr = OxmlElement("w:instrText")
            instr.set(qn("xml:space"), "preserve")
            instr.text = instr_txt
            r.append(instr)
        else:
            tv = OxmlElement("w:t")
            tv.text = disp_txt
            r.append(tv)
        p_elem.append(r)

    r2 = OxmlElement("w:r")
    t2 = OxmlElement("w:t")
    t2.set(qn("xml:space"), "preserve")
    t2.text = f": {normalize_inline_md(title)}"
    r2.append(t2)
    p_elem.append(r2)

    for r in p.runs:
        set_run_font(r, font_name="Arial", size_pt=size_pt, bold=bold, italic=italic)
    return p


def add_centered_image(doc, img_path: Path, width_inches: float = 5.3):
    from PIL import Image
    with Image.open(img_path) as im:
        iw, ih = im.size
    # Prevent very tall portrait cards from overflowing page height
    aspect = ih / float(iw or 1)
    max_h = 6.2
    w_in = width_inches
    if w_in * aspect > max_h:
        w_in = round(max_h / aspect, 2)

    p = doc.add_paragraph()
    set_para_format(p, align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=8, space_after_pt=4, line_spacing=1.0, keep_with_next=True)
    r = p.add_run()
    r.add_picture(str(img_path), width=Inches(w_in))
    return p


def populate_and_style_table(doc, data, col_widths=None, header_bg="F2F2F2", bold_first_col=True, font_size_pt=11):
    """Creates and formats a Word table with Arial 11 pt, light-gray header shading, and clean markdown parsing."""
    ncols = max(len(r) for r in data)
    table = doc.add_table(rows=len(data), cols=ncols)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Table Grid"
    table.autofit = False

    for i, row_data in enumerate(data):
        row = table.rows[i]
        trPr = row._tr.get_or_add_trPr()
        trPr.append(OxmlElement("w:cantSplit"))
        if i == 0:
            trPr.append(OxmlElement("w:tblHeader"))

        for j in range(ncols):
            val = row_data[j] if j < len(row_data) else ""
            cell = row.cells[j]
            tcPr = cell._tc.get_or_add_tcPr()

            if i == 0 and header_bg:
                shd = OxmlElement("w:shd")
                shd.set(qn("w:val"), "clear")
                shd.set(qn("w:color"), "auto")
                shd.set(qn("w:fill"), header_bg)
                tcPr.append(shd)

            tcMar = OxmlElement("w:tcMar")
            for m, mval in [("top", "100"), ("bottom", "100"), ("left", "130"), ("right", "130")]:
                node = OxmlElement(f"w:{m}")
                node.set(qn("w:w"), mval)
                node.set(qn("w:type"), "dxa")
                tcMar.append(node)
            tcPr.append(tcMar)

            if col_widths and j < len(col_widths):
                cell.width = Inches(col_widths[j])

            p = cell.paragraphs[0]
            p.text = ""
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.15

            clean_val = val.replace("<br>", "\n")
            if i == 0:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                add_formatted_runs(p, clean_val, font_name="Arial", size_pt=font_size_pt, base_bold=True)
            else:
                plain_chk = normalize_inline_md(clean_val).strip()
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER if (j == 0 and len(plain_chk) <= 12 and "\n" not in plain_chk) else WD_ALIGN_PARAGRAPH.LEFT
                add_formatted_runs(
                    p,
                    clean_val,
                    font_name="Arial",
                    size_pt=font_size_pt,
                    base_bold=(bold_first_col and j == 0 and "**" not in clean_val),
                )
    return table


def pick_col_widths(header_row):
    ncols = len(header_row)
    h_join = " ".join(c.upper() for c in header_row)
    if ncols == 2:
        return [1.95, 4.30]
    if ncols == 3:
        if "EXACT NATURE OF WORK DONE" in h_join:
            return [1.05, 3.85, 1.35]
        return [1.45, 2.35, 2.45]
    if ncols == 4:
        if "WEEK" in h_join:
            return [1.10, 1.05, 2.60, 1.50]
        return [1.10, 1.15, 2.45, 1.55]
    if ncols == 5:
        return [0.95, 1.15, 1.55, 1.25, 1.35]
    return [6.25 / ncols] * ncols


def extract_md_section(md_text: str, start_heading: str, end_heading: str) -> str:
    s = md_text.find(start_heading)
    if s == -1:
        raise ValueError(f"Missing heading: {start_heading}")
    s_nl = md_text.find("\n", s)
    e = md_text.find(end_heading, s_nl)
    if e == -1:
        raise ValueError(f"Missing end heading: {end_heading}")
    return md_text[s_nl + 1 : e].strip()


def build_section_0(doc, sectPr_0):
    print("Building Section 0: Cover & Title Pages...")
    uitm_logo = REPO_ROOT / "media" / "branding" / "uitm_logo_extracted.png"
    if uitm_logo.exists():
        p_logo = doc.add_paragraph()
        set_para_format(p_logo, align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=0, space_after_pt=12, line_spacing=1.0)
        p_logo.add_run().add_picture(str(uitm_logo), width=Inches(2.3))

    for txt, sz, sb, sa in [
        ("UNIVERSITI TEKNOLOGI MARA\nKEDAH BRANCH\nSUNGAI PETANI CAMPUS\nFACULTY OF INFORMATION SCIENCE", 12, 0, 4),
        ("DIPLOMA IN LIBRARY INFORMATICS (CDIM144)", 11.5, 4, 2),
        ("IML 310: LIBRARY FIELDWORKS", 13, 22, 2),
        ("INDUSTRIAL TRAINING FINAL REPORT", 14, 4, 22),
        ("PREPARED BY:", 11, 0, 6),
    ]:
        p = doc.add_paragraph()
        set_para_format(p, align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=sb, space_after_pt=sa, line_spacing=1.15)
        set_run_font(p.add_run(txt), font_name="Arial", size_pt=sz, bold=True)

    populate_and_style_table(
        doc,
        [["NAME", "STUDENT ID"], ["MUHAMAD NASRUL BIN HUSSAIN", "2024620964"]],
        col_widths=[3.4, 2.3],
        header_bg=None,
        bold_first_col=True,
        font_size_pt=11,
    )
    # Center align data row too
    for cell in doc.tables[-1].rows[1].cells:
        cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

    for txt, sb, sa in [
        ("GROUP: KCDIM1445E", 16, 12),
        ("HOST INSTITUTION: PERBADANAN PERPUSTAKAAN AWAM PULAU PINANG (PPAPP)", 4, 8),
        ("FACULTY SUPERVISOR: DR. NORYANA BINTI AHMAD KHUSAINI", 6, 4),
        ("FACULTY COORDINATOR: PUAN ANIS FARADELLA BINTI ABDUL MALIK", 2, 4),
        ("INDUSTRY SUPERVISOR: CIK NORMA BINTI ABDULLAH @ OMAR", 2, 6),
        ("SUBMISSION DATE: WEEK 13/14 (6 DECEMBER 2026)", 8, 0),
    ]:
        p = doc.add_paragraph()
        set_para_format(p, align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=sb, space_after_pt=sa, line_spacing=1.15)
        set_run_font(p.add_run(txt), font_name="Arial", size_pt=11, bold=True)

    add_page_break(doc)

    # Title Page 2
    for txt, sz, sb, sa in [
        ("INDUSTRIAL TRAINING FINAL REPORT", 16, 72, 6),
        ("PERBADANAN PERPUSTAKAAN AWAM PULAU PINANG (PPAPP)\n27 JULY 2026 – 18 SEPTEMBER 2026", 12.5, 0, 48),
        ("MUHAMAD NASRUL BIN HUSSAIN", 13, 0, 4),
        ("2024620964", 12, 0, 4),
        ("KCDIM1445E", 12, 0, 60),
        ("DIPLOMA IN LIBRARY INFORMATICS\nFACULTY OF INFORMATION SCIENCE\nUNIVERSITI TEKNOLOGI MARA\nKEDAH BRANCH, SUNGAI PETANI CAMPUS\nSESSION 1, 2026/2027", 11.5, 0, 4),
    ]:
        p = doc.add_paragraph()
        set_para_format(p, align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=sb, space_after_pt=sa, line_spacing=1.2)
        set_run_font(p.add_run(txt), font_name="Arial", size_pt=sz, bold=True)

    p_sec0 = doc.add_paragraph()
    set_para_format(p_sec0, align=WD_ALIGN_PARAGRAPH.LEFT, space_before_pt=0, space_after_pt=0, line_spacing=1.0)
    p_sec0._p.get_or_add_pPr().append(sectPr_0)


def render_md_paragraphs(doc, block_text: str):
    lines = block_text.splitlines()
    i = 0
    n = len(lines)
    while i < n:
        ln = lines[i].strip()
        if not ln or ln == "---":
            i += 1
            continue
        if ln.startswith("|"):
            tbl_lines = []
            while i < n and lines[i].strip().startswith("|"):
                tbl_lines.append(lines[i].strip())
                i += 1
            data = []
            for tl in tbl_lines:
                if re.match(r"^\|[\s\-:]+(\|[\s\-:]+)+\|$", tl):
                    continue
                data.append(split_md_table_row(tl))
            if data:
                populate_and_style_table(doc, data, col_widths=pick_col_widths(data[0]), font_size_pt=11)
            continue
        # Handle soft line breaks (trailing two spaces) as individual lines or joined paragraph
        if lines[i].endswith("  ") or ln.startswith("**Candidate"):
            add_body_p(doc, ln, align=WD_ALIGN_PARAGRAPH.LEFT, space_after_pt=3, line_spacing=1.25)
            i += 1
            continue
        para_lines = [ln]
        i += 1
        while i < n and lines[i].strip() and not lines[i].strip().startswith(("|", "---", "**Candidate")):
            para_lines.append(lines[i].strip())
            if lines[i].endswith("  "):
                i += 1
                break
            i += 1
        add_body_p(doc, " ".join(para_lines))


def build_section_1(doc, md_text: str, sectPr_1):
    print("Building Section 1: Audited Front Matter from Markdown...")

    # Declaration of Authenticity
    add_prelim_heading(doc, "DECLARATION OF AUTHENTICITY", page_break_before=False)
    dec_block = extract_md_section(md_text, "## DECLARATION OF AUTHENTICITY", "## ACKNOWLEDGEMENTS")
    render_md_paragraphs(doc, dec_block)

    # Acknowledgements
    add_prelim_heading(doc, "ACKNOWLEDGEMENTS", page_break_before=True)
    ack_block = extract_md_section(md_text, "## ACKNOWLEDGEMENTS", "## ABSTRACT")
    render_md_paragraphs(doc, ack_block)

    # Abstract
    add_prelim_heading(doc, "ABSTRACT", page_break_before=True)
    abs_block = extract_md_section(md_text, "## ABSTRACT", "## TABLE OF CONTENTS")
    render_md_paragraphs(doc, abs_block)

    # Table of Contents
    add_prelim_heading(doc, "TABLE OF CONTENTS", page_break_before=True)
    p_toc = doc.add_paragraph()
    set_para_format(p_toc, align=WD_ALIGN_PARAGRAPH.LEFT, space_before_pt=0, space_after_pt=6, line_spacing=1.15)
    add_field(p_toc, 'TOC \\o "1-3" \\h \\z \\u')

    # List of Tables
    add_prelim_heading(doc, "LIST OF TABLES", page_break_before=True)
    p_lot = doc.add_paragraph()
    set_para_format(p_lot, align=WD_ALIGN_PARAGRAPH.LEFT, space_before_pt=0, space_after_pt=6, line_spacing=1.15)
    add_field(p_lot, 'TOC \\h \\z \\c "Table"')

    # List of Figures
    add_prelim_heading(doc, "LIST OF FIGURES", page_break_before=True)
    p_lof = doc.add_paragraph()
    set_para_format(p_lof, align=WD_ALIGN_PARAGRAPH.LEFT, space_before_pt=0, space_after_pt=6, line_spacing=1.15)
    add_field(p_lof, 'TOC \\h \\z \\c "Figure"')

    # List of Abbreviations
    add_prelim_heading(doc, "LIST OF ABBREVIATIONS", page_break_before=True)
    abbr_block = extract_md_section(md_text, "## LIST OF ABBREVIATIONS", "# 1.0 INTRODUCTION")
    render_md_paragraphs(doc, abbr_block)

    p_sec1 = doc.add_paragraph()
    set_para_format(p_sec1, align=WD_ALIGN_PARAGRAPH.LEFT, space_before_pt=0, space_after_pt=0, line_spacing=1.0)
    p_sec1._p.get_or_add_pPr().append(sectPr_1)


def parse_and_render_markdown_body(doc, md_text: str, base_dir: Path):
    print("Rendering Body Chapters, References & Appendices A-E from Markdown...")
    ch1_pos = md_text.find("# 1.0 INTRODUCTION")
    if ch1_pos == -1:
        raise ValueError("Missing '# 1.0 INTRODUCTION' in markdown")

    lines = md_text[ch1_pos:].splitlines()
    i = 0
    n = len(lines)

    table_num_re = re.compile(r"^### Table (\d+): (.+)$")
    table_alpha_re = re.compile(r"^### (Table [BC]\.\d+: .+)$")
    img_re = re.compile(r"^!\[([^\]]*)\]\(([^)]+)\)$")
    fig_cap_re = re.compile(r"^\*Figure (\d+): (.+)\*$")
    plate_cap_re = re.compile(r"^\*(Plate D\.\d+: .+)\*$")

    first_h1 = True
    while i < n:
        raw_line = lines[i]
        line = raw_line.strip()
        if not line or line == "---":
            i += 1
            continue

        # Fenced code block (e.g. Appendix C.1 cataloguing manual)
        if line.startswith("```"):
            i += 1
            code_lines = []
            while i < n and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i].rstrip())
                i += 1
            if i < n:
                i += 1
            for cl in code_lines:
                p = doc.add_paragraph(style="Normal")
                set_para_format(p, align=WD_ALIGN_PARAGRAPH.LEFT, space_before_pt=0, space_after_pt=1, line_spacing=1.1, left_indent_in=0.2)
                set_run_font(p.add_run(cl if cl else " "), font_name="Consolas", size_pt=9.5)
            continue

        # Level 1 Heading (# 1.0 INTRODUCTION, ..., # REFERENCES, # APPENDICES)
        if line.startswith("# ") and not line.startswith("## "):
            title = line[2:].strip()
            # sectPr_1 already creates a section page break before Chapter 1!
            add_heading_1(doc, title, page_break_before=not first_h1)
            first_h1 = False
            i += 1
            continue

        # Level 2 Heading (## ...)
        if line.startswith("## ") and not line.startswith("### "):
            title = line[3:].strip()
            is_app_sub = title.upper().startswith("APPENDIX ")
            add_heading_2(doc, title, page_break_before=is_app_sub)
            i += 1
            continue

        # Numbered Body Table caption (### Table 1..7) -> SEQ Table field for LOT
        t_m = table_num_re.match(line)
        if t_m:
            add_seq_caption(doc, "Table", t_m.group(1), t_m.group(2).strip(), WD_ALIGN_PARAGRAPH.LEFT, 11, True, False)
            i += 1
            continue

        # Appendix Named Table (### Table B.1, B.2, C.1, C.2) -> Heading 3
        ta_m = table_alpha_re.match(line)
        if ta_m:
            add_heading_3(doc, ta_m.group(1).strip())
            i += 1
            continue

        # Level 4 Heading (#### ...)
        if line.startswith("#### "):
            add_heading_4(doc, line[5:].strip())
            i += 1
            continue

        # Level 3 Heading (### ...)
        if line.startswith("### "):
            add_heading_3(doc, line[4:].strip())
            i += 1
            continue

        # Markdown Pipe Table
        if line.startswith("|"):
            tbl_lines = []
            while i < n and lines[i].strip().startswith("|"):
                tbl_lines.append(lines[i].strip())
                i += 1
            data = []
            for tl in tbl_lines:
                if re.match(r"^\|[\s\-:]+(\|[\s\-:]+)+\|$", tl):
                    continue
                data.append(split_md_table_row(tl))
            if data:
                populate_and_style_table(doc, data, col_widths=pick_col_widths(data[0]), font_size_pt=11)
            continue

        # Image (![alt](path))
        im_m = img_re.match(line)
        if im_m:
            rel_path = im_m.group(2).strip()
            img_path = (base_dir / rel_path).resolve()
            if img_path.exists():
                w_in = 3.6 if img_path.name == "ppapp_virtual_tour_card.png" else 5.3
                add_centered_image(doc, img_path, width_inches=w_in)
            else:
                print(f"  [WARN] Image not found: {img_path}")
            i += 1
            continue

        # Body Figure Caption (*Figure N: ...*) -> SEQ Figure field for LOF
        fc_m = fig_cap_re.match(line)
        if fc_m:
            add_seq_caption(doc, "Figure", fc_m.group(1), fc_m.group(2).strip(), WD_ALIGN_PARAGRAPH.CENTER, 10, False, True)
            i += 1
            continue

        # Appendix D Plate Caption (*Plate D.N: ...*) -> Centered italic with bold runs
        pc_m = plate_cap_re.match(line)
        if pc_m:
            add_body_p(doc, pc_m.group(1).strip(), align=WD_ALIGN_PARAGRAPH.CENTER, space_before_pt=2, space_after_pt=10, line_spacing=1.15, italic=False, size_pt=10)
            # Apply italic across all runs of the Plate caption
            for r in doc.paragraphs[-1].runs:
                r.italic = True
            i += 1
            continue

        # Blockquote (> ...)
        if line.startswith("> "):
            q_lines = []
            while i < n and lines[i].strip().startswith(">"):
                q_lines.append(lines[i].strip()[1:].strip())
                i += 1
            add_body_p(doc, " ".join(q_lines), space_before_pt=2, space_after_pt=6, line_spacing=1.3, left_indent_in=0.25)
            continue

        # Bullet list (- or * ...)
        if line.startswith("- ") or line.startswith("* "):
            add_body_p(doc, "• " + line[2:].strip(), space_before_pt=0, space_after_pt=3, line_spacing=1.35, left_indent_in=0.2)
            i += 1
            continue

        # Numbered list (1. ...)
        if re.match(r"^\d+\.\s+", line):
            add_body_p(doc, line, space_before_pt=0, space_after_pt=3, line_spacing=1.35, left_indent_in=0.2)
            i += 1
            continue

        # Normal paragraph
        para_lines = [line]
        i += 1
        while i < n:
            nxt = lines[i].strip()
            if not nxt or nxt == "---" or nxt.startswith(("#", "|", "!", "```", "> ", "- ", "* ")) or fig_cap_re.match(nxt) or plate_cap_re.match(nxt) or re.match(r"^\d+\.\s+", nxt):
                break
            para_lines.append(nxt)
            i += 1
        add_body_p(doc, " ".join(para_lines))


def update_word_and_export_pdf(docx_path: Path, pdf_path: Path):
    import win32com.client

    subprocess.run(["taskkill", "/F", "/IM", "WINWORD.EXE"], capture_output=True)
    time.sleep(0.6)
    lock_file = docx_path.parent / f"~${docx_path.name[2:]}"
    if lock_file.exists():
        try:
            lock_file.unlink()
        except Exception:
            pass

    word = win32com.client.DispatchEx("Word.Application")
    word.Visible = False
    word.DisplayAlerts = 0

    try:
        wdoc = word.Documents.Open(str(docx_path.resolve()))
        print("Updating Word fields, TOC, LOT & LOF...")
        wdoc.Fields.Update()
        for idx in range(1, wdoc.TablesOfContents.Count + 1):
            wdoc.TablesOfContents(idx).Update()
        for idx in range(1, wdoc.TablesOfFigures.Count + 1):
            wdoc.TablesOfFigures(idx).Update()
        wdoc.Fields.Update()
        wdoc.Save()

        print(f"Exporting PDF: {pdf_path}...")
        wdoc.SaveAs(str(pdf_path.resolve()), FileFormat=17)  # 17 = wdFormatPDF

        pages = wdoc.ComputeStatistics(2)
        words = wdoc.ComputeStatistics(0)
        tables_cnt = wdoc.Tables.Count
        toc_cnt = wdoc.TablesOfContents.Count
        tof_cnt = wdoc.TablesOfFigures.Count
        toc_preview = wdoc.TablesOfContents(1).Range.Text[:600] if toc_cnt >= 1 else ""
        tof_texts = [(wdoc.TablesOfFigures(k).Caption, wdoc.TablesOfFigures(k).Range.Text.count("\r")) for k in range(1, tof_cnt + 1)]
        wdoc.Close(False)
        return {
            "pages": pages,
            "words": words,
            "tables": tables_cnt,
            "toc_cnt": toc_cnt,
            "tof_cnt": tof_cnt,
            "tof_items": tof_texts,
            "toc_preview": toc_preview,
        }
    finally:
        try:
            word.Quit()
        except Exception:
            pass


def main():
    print("=" * 70)
    print(" COMPILING MASTER DOCX & PDF FROM AUDITED IML310-INTERN-REPORT.md")
    print("=" * 70)

    subprocess.run(["taskkill", "/F", "/IM", "WINWORD.EXE"], capture_output=True)
    time.sleep(0.4)
    stale_lock = DOCX_OUT.parent / "~$L310-INTERN-REPORT.docx"
    if stale_lock.exists():
        try:
            stale_lock.unlink()
        except Exception:
            pass

    if DOCX_OUT.exists():
        shutil.copy2(DOCX_OUT, DOCX_BAK)
        print(f"Backed up previous DOCX -> {DOCX_BAK.name}")

    md_text = MD_PATH.read_text(encoding="utf-8")
    doc = docx.Document(TEMPLATE_PATH)
    body = doc._body._element
    sectPrs = [copy.deepcopy(s) for s in body.xpath(".//w:sectPr")]
    for child in list(body):
        body.remove(child)
    body.append(sectPrs[2])

    build_section_0(doc, sectPrs[0])
    build_section_1(doc, md_text, sectPrs[1])
    parse_and_render_markdown_body(doc, md_text, MD_PATH.parent)

    DOCX_OUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(DOCX_OUT))
    print(f"Saved initial DOCX: {DOCX_OUT} ({DOCX_OUT.stat().st_size:,} bytes)")

    stats = update_word_and_export_pdf(DOCX_OUT, PDF_OUT)
    subprocess.run(["taskkill", "/F", "/IM", "WINWORD.EXE"], capture_output=True)
    time.sleep(1.0)
    DOCX_COPY.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(DOCX_OUT, DOCX_COPY)

    print("\n--- WORD & PDF BUILD SUMMARY ---")
    print(f"DOCX: {DOCX_OUT} ({DOCX_OUT.stat().st_size:,} bytes)")
    print(f"PDF : {PDF_OUT} ({PDF_OUT.stat().st_size:,} bytes)")
    print(f"Stats: Pages={stats['pages']} | Words={stats['words']} | Tables={stats['tables']} | TOC={stats['toc_cnt']} | TOF/LOT={stats['tof_items']}")
    print("TOC Preview:\n" + stats["toc_preview"])


if __name__ == "__main__":
    main()
