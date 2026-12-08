"""Build the IML310 Individual Presentation PowerPoint deck (.pptx).

Generates a 15-slide widescreen (16:9) deck aligned with the UiTM IML310 CLO3
Individual Presentation rubric, embedding authentic PPAPP photographs and
full slide-by-slide speaker notes.
"""

from pathlib import Path
from typing import Iterable, Optional, Tuple

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

REPO_ROOT = Path(__file__).resolve().parent.parent
FIGURES_DIR = REPO_ROOT / "media" / "report-figures"
OUTPUT_PPTX = REPO_ROOT / "presentation" / "IML310-Presentation-Deck.pptx"

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)

# Color Palette: Executive Navy, Crisp Light Surface, Royal Blue, Gold, Issue/Solution Accents
NAVY = RGBColor(15, 31, 61)        # #0F1F3D
NAVY_MID = RGBColor(28, 48, 88)    # #1C3058
ROYAL_BLUE = RGBColor(37, 99, 235) # #2563EB
GOLD = RGBColor(201, 168, 76)      # #C9A84C
BG_LIGHT = RGBColor(246, 248, 251) # #F6F8FB
WHITE = RGBColor(255, 255, 255)
INK = RGBColor(30, 41, 59)         # #1E293B
MUTED = RGBColor(100, 116, 139)    # #64748B
BORDER = RGBColor(203, 213, 225)   # #CBD5E1

ISSUE_BG = RGBColor(254, 242, 242)     # #FEF2F2
ISSUE_ACCENT = RGBColor(185, 28, 28)   # #B91C1C
SOL_BG = RGBColor(236, 253, 245)       # #ECFDF5
SOL_ACCENT = RGBColor(4, 120, 87)      # #047857
GOLD_BG = RGBColor(254, 249, 231)      # #FEF9E7

FONT_HEAD = "Segoe UI"
FONT_BODY = "Calibri"


def set_slide_bg(slide, color: RGBColor) -> None:
    """Apply a solid background fill to a slide."""
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def set_notes(slide, text: str) -> None:
    """Populate PowerPoint speaker notes for Presenter View."""
    notes_slide = slide.notes_slide
    notes_slide.notes_text_frame.text = text.strip()


def add_rect(
    slide,
    left: float,
    top: float,
    width: float,
    height: float,
    fill_color: RGBColor,
    line_color: Optional[RGBColor] = None,
    rounded: bool = False,
    line_width_pt: float = 1.0,
):
    """Add a rectangle or rounded rectangle shape."""
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shape = slide.shapes.add_shape(shape_type, Inches(left), Inches(top), Inches(width), Inches(height))
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if line_color is not None:
        shape.line.color.rgb = line_color
        shape.line.width = Pt(line_width_pt)
    else:
        shape.line.fill.background()
    if rounded and hasattr(shape, "adjustments") and len(shape.adjustments) > 0:
        shape.adjustments[0] = 0.04
    return shape


def add_textbox(
    slide,
    left: float,
    top: float,
    width: float,
    height: float,
    text: str,
    font_size: int = 16,
    bold: bool = False,
    italic: bool = False,
    color: RGBColor = INK,
    font_name: str = FONT_BODY,
    align: PP_ALIGN = PP_ALIGN.LEFT,
    valign: MSO_ANCHOR = MSO_ANCHOR.TOP,
):
    """Add a single-style text box with clean margins."""
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = valign
    tf.margin_left = Inches(0.06)
    tf.margin_right = Inches(0.06)
    tf.margin_top = Inches(0.04)
    tf.margin_bottom = Inches(0.04)
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.name = font_name
    run.font.size = Pt(font_size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    return tb


def add_bullets(
    slide,
    left: float,
    top: float,
    width: float,
    height: float,
    items: Iterable[Tuple[str, str]],
    font_size: int = 15,
    color: RGBColor = INK,
    space_after: int = 8,
):
    """Add structured bold-lead bullet items inside a text box."""
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.08)
    tf.margin_right = Inches(0.08)
    tf.margin_top = Inches(0.05)
    tf.margin_bottom = Inches(0.05)

    for idx, (lead, body) in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        p.line_spacing = 1.15
        if lead:
            r1 = p.add_run()
            r1.text = f"• {lead} "
            r1.font.name = FONT_BODY
            r1.font.size = Pt(font_size)
            r1.font.bold = True
            r1.font.color.rgb = NAVY
            r2 = p.add_run()
            r2.text = body
            r2.font.name = FONT_BODY
            r2.font.size = Pt(font_size)
            r2.font.color.rgb = color
        else:
            r1 = p.add_run()
            r1.text = f"• {body}"
            r1.font.name = FONT_BODY
            r1.font.size = Pt(font_size)
            r1.font.color.rgb = color
    return tb


def add_picture_fit(
    slide,
    image_name: str,
    box_left: float,
    box_top: float,
    box_width: float,
    box_height: float,
    caption: Optional[str] = None,
) -> None:
    """Place an image inside a bounding box while preserving its exact aspect ratio."""
    img_path = FIGURES_DIR / image_name
    if not img_path.exists():
        raise FileNotFoundError(f"Missing image asset: {img_path}")

    with Image.open(img_path) as im:
        px_w, px_h = im.size

    cap_reserve = 0.34 if caption else 0.0
    avail_h = max(0.5, box_height - cap_reserve)
    img_ratio = px_w / px_h
    box_ratio = box_width / avail_h

    if img_ratio > box_ratio:
        draw_w = box_width
        draw_h = box_width / img_ratio
    else:
        draw_h = avail_h
        draw_w = avail_h * img_ratio

    draw_left = box_left + (box_width - draw_w) / 2.0
    draw_top = box_top + (avail_h - draw_h) / 2.0

    # Subtle white frame behind photo
    add_rect(
        slide,
        draw_left - 0.04,
        draw_top - 0.04,
        draw_w + 0.08,
        draw_h + 0.08,
        WHITE,
        line_color=BORDER,
        rounded=False,
        line_width_pt=1.0,
    )
    slide.shapes.add_picture(
        str(img_path),
        Inches(draw_left),
        Inches(draw_top),
        width=Inches(draw_w),
        height=Inches(draw_h),
    )
    if caption:
        add_textbox(
            slide,
            box_left,
            draw_top + draw_h + 0.06,
            box_width,
            0.30,
            caption,
            font_size=11,
            italic=True,
            color=MUTED,
            align=PP_ALIGN.CENTER,
        )


def add_chrome(slide, title: str, badge: str, slide_num: int, total_slides: int = 15) -> None:
    """Apply consistent header bar, section rubric badge, and footer."""
    set_slide_bg(slide, BG_LIGHT)
    add_rect(slide, 0, 0, 13.333, 1.02, NAVY)
    add_rect(slide, 0, 1.02, 13.333, 0.05, GOLD)
    add_textbox(
        slide,
        0.55,
        0.16,
        9.25,
        0.72,
        title,
        font_size=21,
        bold=True,
        color=WHITE,
        font_name=FONT_HEAD,
        valign=MSO_ANCHOR.MIDDLE,
    )
    # Rubric badge pill on top right
    add_rect(slide, 9.95, 0.25, 2.95, 0.50, NAVY_MID, line_color=GOLD, rounded=True, line_width_pt=1.2)
    add_textbox(
        slide,
        9.95,
        0.25,
        2.95,
        0.50,
        badge,
        font_size=12,
        bold=True,
        color=GOLD,
        align=PP_ALIGN.CENTER,
        valign=MSO_ANCHOR.MIDDLE,
    )
    # Footer
    add_rect(slide, 0, 7.12, 13.333, 0.38, WHITE, line_color=BORDER, line_width_pt=0.75)
    add_textbox(
        slide,
        0.55,
        7.14,
        9.5,
        0.32,
        "IML310 Library Fieldworks  |  Muhamad Nasrul Bin Hussain (2024620964)  |  UiTM Kedah — PPAPP",
        font_size=11,
        color=MUTED,
        valign=MSO_ANCHOR.MIDDLE,
    )
    add_textbox(
        slide,
        11.8,
        7.14,
        1.05,
        0.32,
        f"{slide_num} / {total_slides}",
        font_size=11,
        bold=True,
        color=NAVY,
        align=PP_ALIGN.RIGHT,
        valign=MSO_ANCHOR.MIDDLE,
    )


def build_deck() -> None:
    """Construct all 15 slides and save to presentation/IML310-Presentation-Deck.pptx."""
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    blank = prs.slide_layouts[6]

    # ------------------------------------------------------------------
    # SLIDE 1: TITLE SLIDE
    # ------------------------------------------------------------------
    s1 = prs.slides.add_slide(blank)
    set_slide_bg(s1, NAVY)
    add_rect(s1, 0, 0, 0.26, 7.5, GOLD)
    add_rect(s1, 0.26, 0, 13.073, 0.10, ROYAL_BLUE)
    add_textbox(
        s1,
        0.85,
        0.65,
        8.2,
        0.45,
        "UNIVERSITI TEKNOLOGI MARA (UiTM) CAWANGAN KEDAH  |  FACULTY OF INFORMATION SCIENCE",
        font_size=13,
        bold=True,
        color=GOLD,
        font_name=FONT_HEAD,
    )
    add_textbox(
        s1,
        0.85,
        1.25,
        8.0,
        1.5,
        "IML310: LIBRARY FIELDWORKS\nINDIVIDUAL PRESENTATION",
        font_size=38,
        bold=True,
        color=WHITE,
        font_name=FONT_HEAD,
    )
    add_textbox(
        s1,
        0.85,
        2.85,
        8.0,
        0.85,
        "Operational Exposure, 360° Virtual Tour Innovation & Best-Practice Solutions\nat Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP)",
        font_size=19,
        color=RGBColor(219, 234, 254),
    )
    add_rect(s1, 0.85, 3.95, 7.8, 2.75, NAVY_MID, line_color=ROYAL_BLUE, rounded=True, line_width_pt=1.2)
    add_bullets(
        s1,
        1.05,
        4.10,
        7.4,
        2.5,
        [
            ("Presenter:", "Muhamad Nasrul Bin Hussain (ID: 2024620964  |  KCDIM1445E)"),
            ("Program:", "Diploma in Library Informatics (CDIM144) — Semester 5"),
            ("Placement:", "PPAPP Headquarters & Branches (27 July – 18 September 2026 | 8 Weeks)"),
            ("Host Supervisor:", "Cik Norma binti Abdullah @ Omar (Pustakawan, Gred S9)"),
            ("Faculty Supervision:", "Dr. Noryana binti Ahmad Khusaini  |  Puan Anis Faradella binti Abdul Malik"),
        ],
        font_size=14,
        color=WHITE,
        space_after=7,
    )
    # Fix bold lead color on dark background
    for p in s1.shapes[-1].text_frame.paragraphs:
        p.runs[0].font.color.rgb = GOLD

    add_picture_fit(
        s1,
        "figure-1-1.jpg",
        9.0,
        1.45,
        3.8,
        3.6,
        caption="PPAPP Headquarters, Seberang Jaya",
    )
    # Re-color caption on dark slide
    s1.shapes[-1].text_frame.paragraphs[0].runs[0].font.color.rgb = RGBColor(203, 213, 225)
    add_textbox(
        s1,
        9.0,
        5.55,
        3.8,
        0.95,
        "CLO3 Assessment Focus\nProposing Best Practices in\nLibrary Management Issues",
        font_size=14,
        bold=True,
        color=GOLD,
        align=PP_ALIGN.CENTER,
    )
    set_notes(
        s1,
        "0:00-0:30 | Assalamualaikum and good morning/afternoon to Faculty Supervisor Dr. Noryana binti Ahmad Khusaini, "
        "Faculty Coordinator Puan Anis Faradella binti Abdul Malik, and panel evaluators. I am Muhamad Nasrul Bin Hussain "
        "(2024620964, KCDIM1445E). Today I will present my 8-week IML310 industrial training at Perbadanan Perpustakaan "
        "Awam Pulau Pinang (PPAPP), highlighting our 422-node 360-degree Virtual Tour and practical best-practice solutions "
        "for four real library management issues."
    )

    # ------------------------------------------------------------------
    # SLIDE 2: ROADMAP & PROFESSIONAL CONTEXT
    # ------------------------------------------------------------------
    s2 = prs.slides.add_slide(blank)
    add_chrome(s2, "Presentation Roadmap & Practitioner Context", "CLO3 Alignment", 2)

    add_rect(s2, 0.55, 1.35, 5.8, 5.45, WHITE, line_color=BORDER, rounded=True)
    add_rect(s2, 0.55, 1.35, 5.8, 0.55, ROYAL_BLUE)
    add_textbox(s2, 0.75, 1.40, 5.4, 0.45, "Bridging UiTM PTAR & Public Librarianship", font_size=16, bold=True, color=WHITE, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(
        s2,
        0.75,
        2.05,
        5.4,
        4.5,
        [
            ("Academic Roots:", "18 years as Senior Library Assistant at UiTM PTAR Pulau Pinang (since May 2008)."),
            ("Core Shift:", "Transitioning from LCC academic workflows to DDC public library service across all age groups."),
            ("Statewide Scope:", "Rotated through 6 PPAPP divisions, HQ counters, rural/mall branches & mobile outreach."),
            ("Value-Added Impact:", "Combined cataloging discipline with IT and web architecture to build a lasting 360° tour."),
        ],
        font_size=15,
        space_after=14,
    )

    add_rect(s2, 6.65, 1.35, 6.13, 5.45, WHITE, line_color=BORDER, rounded=True)
    add_rect(s2, 6.65, 1.35, 6.13, 0.55, NAVY)
    add_textbox(s2, 6.85, 1.40, 5.7, 0.45, "CLO3 Assessment Structure & Time Allocation (~17 Min)", font_size=17, bold=True, color=WHITE, valign=MSO_ANCHOR.MIDDLE)

    pillars = [
        ("10%", "Background of Organization (Slides 3–4)", "200-year heritage, Enactment 1972, 6 divisions & Client Charter KPIs.", ROYAL_BLUE),
        ("10%", "Tasks & Special Project (Slides 5–7)", "8-week rotation outputs & 422-node 360° Virtual Tour.", ROYAL_BLUE),
        ("50%", "Issues in Library Management (Slides 8–12)", "4 observed operational issues paired with best-practice solutions.", ISSUE_ACCENT),
        ("10%", "Conclusion & Recommendations (Slides 13–14)", "Actionable roadmap for PPAPP & UiTM CDIM144.", SOL_ACCENT),
        ("20%", "Question & Answer Defense (Slide 15)", "Evidence-based defense of technical & policy proposals.", GOLD),
    ]
    y = 2.08
    for pct, head, desc, accent in pillars:
        add_rect(s2, 6.85, y, 0.85, 0.78, accent, rounded=True)
        add_textbox(s2, 6.85, y, 0.85, 0.78, pct, font_size=18, bold=True, color=WHITE, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_textbox(s2, 7.85, y + 0.02, 4.75, 0.34, head, font_size=15, bold=True, color=NAVY)
        add_textbox(s2, 7.85, y + 0.36, 4.75, 0.40, desc, font_size=13, color=MUTED)
        y += 0.92

    set_notes(
        s2,
        "0:30-1:15 | Frame your background: 18 years at UiTM PTAR Pulau Pinang gave strong academic library grounding "
        "(Koha, LCC), while PPAPP expanded your experience into statutory public librarianship, outreach, and branch networks. "
        "Note the CLO3 weighting: 50% of this presentation focuses on Issues in Library Management and Best Practices."
    )

    # ------------------------------------------------------------------
    # SLIDE 3: ORGANIZATION BACKGROUND — HERITAGE & KPIS (10%)
    # ------------------------------------------------------------------
    s3 = prs.slides.add_slide(blank)
    add_chrome(s3, "Organization Background: PPAPP Heritage & Mandate", "Organization (10%)", 3)

    add_rect(s3, 0.55, 1.28, 7.1, 3.72, WHITE, line_color=BORDER, rounded=True)
    add_textbox(s3, 0.75, 1.38, 6.7, 0.36, "Two Centuries of Public Library Heritage in Penang", font_size=17, bold=True, color=NAVY)
    add_bullets(
        s3,
        0.75,
        1.78,
        6.7,
        3.12,
        [
            ("1816 Origins:", "Prince of Wales Island Library, Penang Town Hall & Dewan Sri Pinang."),
            ("Statutory Mandate:", "Established via Penang Enactment No. 2 of 1972 (Jan 1973)."),
            ("Headquarters:", "Seberang Jaya HQ (Tue–Sun, 9.30 AM – 6.00 PM; closed Mon/PH)."),
            ("Core Systems:", "Koha ILS & WebOPAC, eLib, u-Pustaka, eBayar, Mobile Bus & MOBBY."),
            ("Vision Alignment:", "Penang2030 — clean, green, smart & family-oriented knowledge hub."),
        ],
        font_size=14,
        space_after=5,
    )

    # KPI highlight cards at bottom left
    add_rect(s3, 0.55, 5.18, 3.45, 1.62, NAVY, rounded=True)
    add_textbox(s3, 0.55, 5.28, 3.45, 0.68, "3 Minutes", font_size=30, bold=True, color=GOLD, align=PP_ALIGN.CENTER)
    add_textbox(s3, 0.70, 5.98, 3.15, 0.65, "Client Charter KPI\nBook Borrowing Turnaround", font_size=14, color=WHITE, align=PP_ALIGN.CENTER)

    add_rect(s3, 4.20, 5.18, 3.45, 1.62, ROYAL_BLUE, rounded=True)
    add_textbox(s3, 4.20, 5.28, 3.45, 0.68, "10 Minutes", font_size=30, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    add_textbox(s3, 4.35, 5.98, 3.15, 0.65, "Client Charter KPI\nNew Member Registration", font_size=14, color=WHITE, align=PP_ALIGN.CENTER)

    add_picture_fit(
        s3,
        "figure-1-1.jpg",
        7.90,
        1.32,
        4.88,
        5.48,
        caption="PPAPP Headquarters Complex, JKR 2118, Seberang Jaya",
    )
    set_notes(
        s3,
        "1:15-2:15 | Highlight PPAPP's 200-year lineage (1816 Farquhar Street -> Town Hall -> Enactment No. 2 of 1972 -> "
        "Jan 1973 statutory body). Mention Penang2030 alignment, Koha ILS/WebOPAC + u-Pustaka services, and the 2023 Client "
        "Charter KPIs: 10-minute registration and 3-minute borrowing."
    )

    # ------------------------------------------------------------------
    # SLIDE 4: ORGANIZATIONAL STRUCTURE & 6 DIVISIONS (10%)
    # ------------------------------------------------------------------
    s4 = prs.slides.add_slide(blank)
    add_chrome(s4, "Governance & Six Operating Divisions", "Organization (10%)", 4)

    add_rect(s4, 0.55, 1.30, 5.45, 1.15, NAVY_MID, rounded=True)
    add_bullets(
        s4,
        0.72,
        1.38,
        5.15,
        1.0,
        [
            ("Board Chairman:", "YB Dato' Dr. Mohamad bin Abdul Hamid (DCM I)"),
            ("Director:", "Puan Norlina binti Ahmad (Pengarah, Gred S12)"),
        ],
        font_size=14,
        color=WHITE,
        space_after=6,
    )
    for p in s4.shapes[-1].text_frame.paragraphs:
        p.runs[0].font.color.rgb = GOLD

    add_rect(s4, 0.55, 2.60, 5.45, 4.25, WHITE, line_color=BORDER, rounded=True)
    add_textbox(s4, 0.75, 2.70, 5.1, 0.38, "Six Integrated Information Management Divisions", font_size=16, bold=True, color=NAVY)
    add_bullets(
        s4,
        0.72,
        3.12,
        5.15,
        3.65,
        [
            ("BKP:", "HR, finance, procurement & facility management (Cik Norma)."),
            ("BPPK:", "Acquisition, Koha MARC21/DDC cataloging & prep (En. Syariful Nahar)."),
            ("BPP:", "Research, strategic planning, MS ISO & outreach (Pn. Azizah)."),
            ("BTM:", "Servers, workstation maintenance, cabling & Koha IT (Pn. Asmah)."),
            ("BPPM:", "Circulation, reference archives & literacy outreach (Pn. Azariah)."),
            ("Rangkaian:", "5-district branch network & mobile libraries (En. Ahmad Zaini)."),
        ],
        font_size=13,
        space_after=8,
    )

    add_picture_fit(
        s4,
        "PPAPP_Organization_Chart_Combined.jpg",
        6.20,
        1.30,
        6.58,
        5.55,
        caption="Official PPAPP Organizational Chart across Six Divisions",
    )
    set_notes(
        s4,
        "2:15-3:15 | Explain PPAPP governance under Board Chairman YB Dato' Dr. Mohamad bin Abdul Hamid and Director "
        "Puan Norlina binti Ahmad, flowing into six divisions: BKP, BPPK, BPP, BTM, BPPM, and Bahagian Rangkaian "
        "Perpustakaan serving all 5 Penang districts."
    )

    # ------------------------------------------------------------------
    # SLIDE 5: 8-WEEK ROTATIONAL SCHEDULE (10%)
    # ------------------------------------------------------------------
    s5 = prs.slides.add_slide(blank)
    add_chrome(s5, "Eight-Week Rotational Journey (27 July – 18 Sept 2026)", "Tasks & Project (10%)", 5)

    weeks = [
        ("Week 1", "BKP & BPPK", "Onboarding, 1,300-vol QA (BPPK.BRG.01/5), Koha cataloging, RFID & dispatch."),
        ("Week 2", "BTM (IT)", "Server EMS, Board AV standby, Win 11/Acronis imaging, SSD/RAM & Cat6 cabling."),
        ("Week 3", "BPPM (HQ)", "DDC 600 shelf-reading, 3-min loans, Book Drop, 72-reel microfilm & craft workshops."),
        ("Week 4", "Rangkaian", "Penanti, AEON Mall BM, Digital Tasek Gelugor, Bagan Ajam, Bertam & SK Macang Bubok."),
        ("Week 5", "Literasi & Promosi", "PPKI inclusive Lego/Snoezelen, AI Merdeka props, #QuranHour & UiTM Permatang Pauh."),
        ("Week 6", "Outreach & Cawangan", "69th National Day Padang Kota Lama, KOMTAR Pickatale iMac & Daerah Timur Laut."),
        ("Week 7", "Projek Khas", "360° framework design, tripod/blue-tape protocol & 6 branch panoramic shoots."),
        ("Week 8", "Projek Khas & BTM", "Seberang Jaya HQ (151 nodes), Malaysia Day sprint, live demo & GitHub handover."),
    ]

    for idx, (wk, dept, summary) in enumerate(weeks):
        col = idx % 4
        row = idx // 4
        x = 0.55 + col * 3.12
        y = 1.38 + row * 2.75
        card_top_color = GOLD if idx >= 6 else (ROYAL_BLUE if idx % 2 == 1 else NAVY)
        add_rect(s5, x, y, 2.95, 2.52, WHITE, line_color=BORDER, rounded=True)
        add_rect(s5, x, y, 2.95, 0.50, card_top_color)
        add_textbox(s5, x + 0.12, y + 0.06, 2.70, 0.38, f"{wk}  |  {dept}", font_size=14, bold=True, color=WHITE if card_top_color != GOLD else NAVY, valign=MSO_ANCHOR.MIDDLE)
        add_textbox(s5, x + 0.14, y + 0.62, 2.68, 1.75, summary, font_size=13, color=INK)

    set_notes(
        s5,
        "3:15-4:15 | Walk briskly through the 8-week rotation designed by Cik Norma binti Abdullah @ Omar: "
        "Weeks 1-2 covered back-office BPPK acquisition/cataloging and BTM IT infrastructure; Weeks 3-6 covered HQ "
        "circulation/reference, regional branches, PPKI inclusive literacy, and 69th National Day outreach; Weeks 7-8 "
        "focused on leading the 360-degree Virtual Tour project and handing over the GitHub repo to BTM."
    )

    # ------------------------------------------------------------------
    # SLIDE 6: CORE DEPARTMENTAL TASKS & OUTPUTS (10%)
    # ------------------------------------------------------------------
    s6 = prs.slides.add_slide(blank)
    add_chrome(s6, "Core Departmental Deliverables & Operational Metrics", "Tasks & Project (10%)", 6)

    # 3 Columns: Text top + Photo bottom
    cols = [
        (
            "BPPK: Acquisition & Cataloging",
            [
                ("1,300 Volumes:", "Physical QA via Form BPPK.BRG.01/5."),
                ("76 Copies:", "Koha MARC21/RDA copy cataloging & DDC."),
                ("End-Processing:", "RFID strips, 2.5cm labels & dispatch."),
            ],
            "koha-cataloguing-interface.png",
            "Koha ILS bibliographic & item processing",
        ),
        (
            "BTM: IT, Hardware & Security",
            [
                ("Hardware:", "4GB RAM & ADATA SU650 SSD retrofits."),
                ("OS & Cabling:", "Win 11 Pro, Acronis PE & Cat6 T568B."),
                ("Audits:", "Server EMS, AV standby & PC Audit Toolkit."),
            ],
            "day09-hardware-acronis-imaging.jpg",
            "Workstation SSD/RAM upgrade & Acronis imaging",
        ),
        (
            "BPPM & State Outreach",
            [
                ("Circulation:", "3-min loans, Book Drop & CK 741.5 quotas."),
                ("Reference:", "72-reel microfilm audit & BRG.02/5 clippings."),
                ("Community:", "195 SK Permatang Pasir pupils & Padang Kota."),
            ],
            "day27-padang-kota-merdeka-outreach.jpg",
            "69th National Day Pavilion, Padang Kota Lama",
        ),
    ]

    for idx, (head, bullets, img, cap) in enumerate(cols):
        x = 0.55 + idx * 4.18
        add_rect(s6, x, 1.32, 3.92, 2.55, WHITE, line_color=BORDER, rounded=True)
        add_rect(s6, x, 1.32, 3.92, 0.45, NAVY)
        add_textbox(s6, x + 0.12, 1.35, 3.70, 0.40, head, font_size=15, bold=True, color=WHITE, valign=MSO_ANCHOR.MIDDLE)
        add_bullets(s6, x + 0.10, 1.85, 3.72, 1.95, bullets, font_size=13, space_after=8)
        add_picture_fit(s6, img, x, 4.02, 3.92, 2.82, caption=cap)

    set_notes(
        s6,
        "4:15-5:30 | Emphasize measurable outputs rather than generic duties: 1,300 volumes QA-checked and 76 copies "
        "cataloged in Koha at BPPK; SSD/RAM upgrades, Acronis bare-metal imaging, Cat6 crimping and PC Audit Toolkit "
        "security audits in BTM; 72-reel microfilm audit, 3-minute circulation KPI, and 195-pupil outreach plus Padang "
        "Kota Lama National Day pavilion in BPPM/BPP."
    )

    # ------------------------------------------------------------------
    # SLIDE 7: SPECIAL PROJECT — 360° VIRTUAL TOUR (10%)
    # ------------------------------------------------------------------
    s7 = prs.slides.add_slide(blank)
    add_chrome(s7, "Special Project: PPAPP 360-Degree Virtual Tour", "Tasks & Project (10%)", 7)

    # Stat strip
    stats = [
        ("422", "Interactive Scene Nodes"),
        ("594", "Custom Info Markers"),
        ("7", "Mapped Penang Locations"),
        ("0", "Build Bundlers Required"),
    ]
    for idx, (num, lbl) in enumerate(stats):
        x = 0.55 + idx * 1.92
        add_rect(s7, x, 1.30, 1.78, 1.08, NAVY if idx % 2 == 0 else ROYAL_BLUE, rounded=True)
        add_textbox(s7, x, 1.36, 1.78, 0.55, num, font_size=26, bold=True, color=GOLD if idx % 2 == 0 else WHITE, align=PP_ALIGN.CENTER)
        add_textbox(s7, x + 0.08, 1.92, 1.62, 0.40, lbl, font_size=11, color=WHITE, align=PP_ALIGN.CENTER)

    add_rect(s7, 0.55, 2.55, 7.55, 4.32, WHITE, line_color=BORDER, rounded=True)
    add_textbox(s7, 0.75, 2.66, 7.15, 0.38, "Architecture, Field Protocol & Sustainable Handover", font_size=17, bold=True, color=NAVY)
    add_bullets(
        s7,
        0.75,
        3.10,
        7.15,
        3.65,
        [
            ("Web Architecture:", "Photo Sphere Viewer v5 + Three.js ES Modules, native HTML5/CSS3 (<custom-marker>)."),
            ("Zero-Friction Hosting:", "No Node/Webpack build step — runs on GitHub Pages, Apache, or Windows IIS."),
            ("Privacy Floor Grid:", "Blue tape protocol (X planned, / cleared, * skipped for occupied seats)."),
            ("Coverage (422 Nodes):", "Seberang Jaya HQ (151), DTL (101), Bertam (72), Jawi (57), BM (19), KOMTAR (12), AEON (10)."),
            ("Team & Handover:", "Led by Nasrul (Web Architect) with Rizq & Aliff; handed over via GitHub to En. Zairul (BTM)."),
        ],
        font_size=14,
        space_after=9,
    )

    add_picture_fit(s7, "projek-khas-equipment-rig-workflow.jpg", 8.32, 1.30, 4.46, 2.68, caption="HUAWEI CV60 rig & blue tape mapping workflow")
    add_picture_fit(s7, "ppapp_virtual_tour_card.png", 8.32, 4.12, 4.46, 2.75, caption="QR access card — Live on GitHub Pages")

    set_notes(
        s7,
        "5:30-6:45 | Highlight your role as Group Leader & Web Architect with Rizq Syahmi and Muhammad Aliff. Explain why "
        "we chose Photo Sphere Viewer v5 + Three.js ES Modules without heavy bundlers (easy maintenance by BTM on IIS/Apache/"
        "GitHub Pages). Mention 422 nodes (5376x2688 panoramas), 594 markers, 7 branches, the asterisk privacy rule, and "
        "Day 38 live demo + GitHub handover to Encik Zairul Iftarsani."
    )

    # ------------------------------------------------------------------
    # SLIDE 8: ISSUES IN LIBRARY MANAGEMENT — TRANSITION (50% CORE)
    # ------------------------------------------------------------------
    s8 = prs.slides.add_slide(blank)
    set_slide_bg(s8, NAVY)
    add_rect(s8, 0, 0, 13.333, 0.12, GOLD)
    add_rect(s8, 0.70, 0.72, 3.6, 0.44, ROYAL_BLUE, rounded=True)
    add_textbox(s8, 0.70, 0.72, 3.6, 0.44, "CLO3 CORE FOCUS  |  50% OF GRADE", font_size=13, bold=True, color=WHITE, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_textbox(
        s8,
        0.70,
        1.28,
        11.9,
        0.75,
        "Issues in Library Management & Proposed Best Practices",
        font_size=30,
        bold=True,
        color=WHITE,
        font_name=FONT_HEAD,
    )
    add_textbox(
        s8,
        0.70,
        2.12,
        11.5,
        0.55,
        "Critical analysis of four real operational challenges observed across PPAPP headquarters and regional branches",
        font_size=17,
        color=RGBColor(203, 213, 225),
    )

    issues_overview = [
        ("Issue 1  |  Technical Services", "Cataloging Notation Shift &\nEnd-Processing Bottlenecks", "LCC-to-DDC mapping risk + solo sequential RFID/barcode delays across 1,300+ volumes."),
        ("Issue 2  |  ICT & Security", "Legacy Workstation Latency &\nEndpoint Security Gaps", "Mechanical HDD lag threatening 3-min KPI + disabled Windows Defender alerts."),
        ("Issue 3  |  Reference & Archives", "Heritage Physical Wear vs.\nRemote Access Barriers", "Rare Penang monographs, clippings & 72 microfilm reels limited to physical retrieval."),
        ("Issue 4  |  Outreach & Policy", "Spatial Discovery, Outreach Prep &\nIntern Payment Boundaries", "Unseen branch layouts, manual carnival design & cash/DuitNow QR counter friction."),
    ]
    for idx, (tag, title, desc) in enumerate(issues_overview):
        col = idx % 2
        row = idx // 2
        x = 0.70 + col * 6.08
        y = 3.05 + row * 1.95
        add_rect(s8, x, y, 5.85, 1.72, NAVY_MID, line_color=GOLD, rounded=True, line_width_pt=1.2)
        add_textbox(s8, x + 0.22, y + 0.14, 5.4, 0.30, tag, font_size=12, bold=True, color=GOLD)
        add_textbox(s8, x + 0.22, y + 0.44, 5.4, 0.62, title, font_size=17, bold=True, color=WHITE)
        add_textbox(s8, x + 0.22, y + 1.10, 5.4, 0.52, desc, font_size=13, color=RGBColor(219, 234, 254))

    set_notes(
        s8,
        "6:45-7:30 | Transition clearly into the 50% core section of the CLO3 rubric. Emphasize that these four issues are "
        "grounded in direct field observation at PPAPP, and each will be paired with a practical, standards-driven best "
        "practice solution."
    )

    # Helper for Issues Slides (9-12)
    def build_issue_slide(
        slide_num: int,
        title: str,
        issue_head: str,
        issue_bullets: Iterable[Tuple[str, str]],
        sol_head: str,
        sol_bullets: Iterable[Tuple[str, str]],
        img_name: str,
        img_cap: str,
        impact_banner: str,
        notes: str,
    ) -> None:
        sl = prs.slides.add_slide(blank)
        add_chrome(sl, title, "Issues & Best Practices (50%)", slide_num)

        # Left column: Issue card (top) + Best Practice card (bottom)
        add_rect(sl, 0.55, 1.30, 7.65, 2.38, ISSUE_BG, line_color=ISSUE_ACCENT, rounded=True, line_width_pt=1.2)
        add_rect(sl, 0.55, 1.30, 7.65, 0.44, ISSUE_ACCENT)
        add_textbox(sl, 0.75, 1.32, 7.25, 0.40, f"OBSERVED ISSUE: {issue_head}", font_size=15, bold=True, color=WHITE, valign=MSO_ANCHOR.MIDDLE)
        add_bullets(sl, 0.72, 1.82, 7.30, 1.78, issue_bullets, font_size=14, space_after=7)

        add_rect(sl, 0.55, 3.82, 7.65, 2.48, SOL_BG, line_color=SOL_ACCENT, rounded=True, line_width_pt=1.2)
        add_rect(sl, 0.55, 3.82, 7.65, 0.44, SOL_ACCENT)
        add_textbox(sl, 0.75, 3.84, 7.25, 0.40, f"PROPOSED BEST PRACTICE: {sol_head}", font_size=15, bold=True, color=WHITE, valign=MSO_ANCHOR.MIDDLE)
        add_bullets(sl, 0.72, 4.34, 7.30, 1.88, sol_bullets, font_size=14, space_after=7)

        # Bottom impact strip
        add_rect(sl, 0.55, 6.44, 7.65, 0.52, GOLD_BG, line_color=GOLD, rounded=True, line_width_pt=1.0)
        add_textbox(sl, 0.72, 6.48, 7.35, 0.44, impact_banner, font_size=13, bold=True, color=NAVY, valign=MSO_ANCHOR.MIDDLE)

        # Right column: Evidence photo
        add_picture_fit(sl, img_name, 8.42, 1.30, 4.36, 5.66, caption=img_cap)
        set_notes(sl, notes)

    # SLIDE 9: ISSUE 1
    build_issue_slide(
        9,
        "Issue 1: Cataloging Notation Shift & Processing Bottlenecks",
        "LCC-to-DDC Adaptation & Sequential Batch Delays",
        [
            ("Notation Gap:", "Graduates trained in academic LCC face unfamiliar DDC 23rd ed. mapping for comics & juvenile series."),
            ("Discovery Risk:", "Inaccurate tag 090 Cutter numbers or access points cause 'invisible books' in Koha WebOPAC."),
            ("Physical Stall:", "Solo end-processing (RFID + barcode + jacket + 2.5cm label) delays 1,300+ volume dispatches."),
        ],
        "Dual Authority Control & Cellular Assembly Workflow",
        [
            ("Authority Checklist:", "Enforce Panduan Mengkatalog manual + tag 090 verification prior to barcode printing."),
            ("Station Splitting:", "Divide RFID, barcoding, wrapping & branch pigeonhole sorting into parallel stations."),
            ("Pre-Deployment Lab:", "Embed hands-on Koha MARC21 & DDC 23rd ed. labs in UiTM CDIM144 before placement."),
        ],
        "physical-end-processing-rfid-labeling.jpg",
        "BPPK sequential RFID, barcoding & spine labeling station",
        "Outcome: Zero metadata errors across 76 Koha copies & smooth dispatch across 1,300 inspected volumes.",
        "7:30-9:30 | Detail Issue 1: Transitioning from 18 years of LCC at PTAR to DDC 23rd ed. at PPAPP (comics, juvenile "
        "collections), plus solo sequential end-processing delays across 1,300 volumes. Best practices: standardized local "
        "cataloging checklist + tag 090 Cutter check + cellular assembly-line task division under Encik Parmeswaran + pre-deployment Koha labs.",
    )

    # SLIDE 10: ISSUE 2
    build_issue_slide(
        10,
        "Issue 2: Legacy Workstation Latency & Security Gaps",
        "Mechanical HDD Bottlenecks & Disabled Endpoint Protection",
        [
            ("Hardware Lag:", "Legacy Dell OptiPlex & Acer Veriton HDD towers slow down Koha circulation & public OPAC."),
            ("KPI Threat:", "Boot and browser delays jeopardize PPAPP's 3-minute loan & 10-minute registration targets."),
            ("Security Exposure:", "Counter audits detected terminals with disabled Windows Defender alerts."),
        ],
        "SSD/RAM Lifecycle Retrofits & Monthly Audits",
        [
            ("Targeted Retrofits:", "Upgrade HDDs to 240GB/480GB SATA SSDs + 4–8GB DDR4 RAM at ~15–20% of new-PC cost."),
            ("Golden Imaging:", "Standardize deployment using Acronis PE bare-metal recovery images & Win 11 Pro hardening."),
            ("Routine Audits:", "Institutionalize monthly PPAPP PC Audit Toolkit sweeps logged under MS ISO quality records."),
        ],
        "day09-cabling-security-audit.jpg",
        "BTM security audit & Cat6 continuity verification",
        "Outcome: Extends hardware lifespan on tight public budgets while protecting counter terminals & patron data.",
        "9:30-11:30 | Detail Issue 2: Observed HDD slowness on legacy Dell/Acer PCs and disabled Windows Defender alerts during "
        "Week 2 BTM audits. Best practices: targeted ADATA SU650 SSD + RAM retrofits instead of expensive full PC replacement, "
        "Acronis PE golden images, and monthly MS ISO-tracked PC Audit Toolkit checks.",
    )

    # SLIDE 11: ISSUE 3
    build_issue_slide(
        11,
        "Issue 3: Heritage Collection Wear vs. Remote Discovery",
        "Physical Handling Degradation & Location-Bound Access",
        [
            ("Fragile Holdings:", "Rare Penang monographs, Berita Harian clippings (BRG.02/3 & 02/5) & 72 microfilm reels."),
            ("Wear & Tear:", "Repeated manual retrieval stresses fragile bindings and acid-prone newsprint."),
            ("Access Barrier:", "Statewide researchers outside Seberang Jaya cannot inspect holdings remotely."),
        ],
        "Planetary Digitization & WebOPAC Tag 856 Linking",
        [
            ("Non-Destructive Scan:", "Use Level 2 CopiBook planetary scanner (no spine crushing) following IFLA/OAIS standards."),
            ("Metadata Indexing:", "Apply Dublin Core / MARC21 tag 856 links to connect surrogates directly in Koha WebOPAC."),
            ("Copyright Tiers:", "Open remote access for public-domain/PPAPP works; intranet-only for in-copyright clippings."),
        ],
        "day15-microfilm-copibook-archive.jpg",
        "CopiBook overhead scanner & 72-reel microfilm archive at HQ",
        "Outcome: Preserves irreplaceable Penang heritage artifacts while enabling safe statewide digital research.",
        "11:30-13:30 | Detail Issue 3: In Unit Rujukan, 72 microfilm reels, Berita Harian clippings, and rare Penang books face "
        "physical wear and limited remote visibility. Best practice: systematic CopiBook planetary scanning (preserving spines), "
        "MARC21 tag 856 linking in Koha WebOPAC, and clear copyright-compliant access tiers.",
    )

    # SLIDE 12: ISSUE 4
    build_issue_slide(
        12,
        "Issue 4: Branch Discovery, Outreach Prep & Intern Boundaries",
        "Spatial Unfamiliarity, Manual Design Prep & Counter Limits",
        [
            ("Spatial Blindness:", "Remote families & PPKI educators cannot preview branch study or sensory rooms beforehand."),
            ("Manual Prep Load:", "Staff recreate carnival posters and activity guides from scratch for recurring outreaches."),
            ("Payment Friction:", "Busy counters risk confusion because interns are barred from handling cash or DuitNow QR."),
        ],
        "Virtual Tour Portal, AI Toolkits & Day-1 Handbook",
        [
            ("Portal & Kiosks:", "Embed the 422-node 360° Virtual Tour on WebOPAC & lobby touchscreens (zero extra license cost)."),
            ("Reusable Toolkits:", "Standardize Google Gemini visual prompts & Pickatale guides for Unit Gerakan Literasi."),
            ("Boundary Protocol:", "Issue a Day-1 Intern Orientation Handbook defining Koha lookup vs. officer payment handoff."),
        ],
        "day32-36-virtual-tour-branch-mapping.jpg",
        "Branch-wide 360° mapping across Bertam, Jawi, DTL & HQ",
        "Outcome: Immediate zero-cost branch visibility, faster outreach prep & zero counter audit discrepancies.",
        "13:30-15:15 | Detail Issue 4: Three linked frontline gaps — patrons unable to preview branches, repetitive carnival "
        "design prep, and counter cash/DuitNow QR boundary friction. Best practices: link our already-built 422-node Virtual "
        "Tour onto WebOPAC/touchscreens, package reusable Gemini/Pickatale kits, and issue a Day-1 Intern Handbook.",
    )

    # ------------------------------------------------------------------
    # SLIDE 13: RECOMMENDATIONS — PPAPP & UITM (10%)
    # ------------------------------------------------------------------
    s13 = prs.slides.add_slide(blank)
    add_chrome(s13, "Actionable Recommendations for PPAPP & UiTM", "Conclusion & Recs (10%)", 13)

    add_rect(s13, 0.55, 1.32, 6.05, 5.52, WHITE, line_color=BORDER, rounded=True)
    add_rect(s13, 0.55, 1.32, 6.05, 0.54, NAVY)
    add_textbox(s13, 0.75, 1.36, 5.65, 0.46, "For Host Organization (PPAPP)", font_size=18, bold=True, color=WHITE, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(
        s13,
        0.75,
        2.02,
        5.65,
        4.65,
        [
            ("1. Workstation & Security:", "Complete 240/480GB SSD + 4–8GB RAM retrofits and monthly PC Audit Toolkit checks."),
            ("2. Heritage Digitization:", "Expand CopiBook overhead scanning and index digital surrogates via WebOPAC tag 856."),
            ("3. Digital Gateways:", "Publish the 360° Virtual Tour on WebOPAC/kiosks and adopt reusable Gemini/Pickatale kits."),
            ("4. Intern Onboarding:", "Deploy a standardized Day-1 Intern Orientation Handbook with payment-handling rules."),
        ],
        font_size=15,
        space_after=16,
    )

    add_rect(s13, 6.80, 1.32, 5.98, 5.52, WHITE, line_color=BORDER, rounded=True)
    add_rect(s13, 6.80, 1.32, 5.98, 0.54, ROYAL_BLUE)
    add_textbox(s13, 7.00, 1.36, 5.58, 0.46, "For UiTM (Faculty of Information Science)", font_size=18, bold=True, color=WHITE, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(
        s13,
        7.00,
        2.02,
        5.58,
        4.65,
        [
            ("1. Extend Duration (8 → 10 Weeks):", "Allows deeper rotation across 6 divisions and full project testing without public-holiday crunches."),
            ("2. Pre-Deployment Koha Labs:", "Hands-on MARC21, RDA & DDC 23rd ed. cataloging labs before internship deployment."),
            ("3. Student Travel Stipends:", "Monthly transport allowance for trainees rotating across regional district branches & outreaches."),
            ("4. Digital Logbook Alignment:", "Standardized digital templates & real-time mid-placement supervisor check-ins."),
        ],
        font_size=15,
        space_after=16,
    )

    set_notes(
        s13,
        "15:15-16:15 | Summarize the two recommendation tracks clearly: four practical pillars for PPAPP (SSD/audit, "
        "CopiBook + WebOPAC 856, Virtual Tour + outreach kits, Day-1 Intern Handbook) and curriculum/welfare enhancements "
        "for UiTM CDIM144 (8 to 10 weeks, Koha/DDC labs, regional travel support)."
    )

    # ------------------------------------------------------------------
    # SLIDE 14: CONCLUSION & REFLECTIONS (10%)
    # ------------------------------------------------------------------
    s14 = prs.slides.add_slide(blank)
    add_chrome(s14, "Conclusion & Key Professional Reflections", "Conclusion & Recs (10%)", 14)

    add_rect(s14, 0.55, 1.32, 6.35, 5.50, WHITE, line_color=BORDER, rounded=True)
    add_rect(s14, 0.55, 1.32, 6.35, 0.52, SOL_ACCENT)
    add_textbox(s14, 0.75, 1.35, 5.95, 0.45, "Synthesizing Academic Discipline & Public Service", font_size=17, bold=True, color=WHITE, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(
        s14,
        0.75,
        2.00,
        5.95,
        4.65,
        [
            ("Holistic Perspective:", "Six-division rotation connected acquisition, IT, reference, outreach & mobile libraries."),
            ("Dual Standards Mastery:", "Bridged 18 years of academic LCC (PTAR) with public DDC 23rd ed. & community access."),
            ("Lasting Digital Value:", "Delivered a 422-node 360° Virtual Tour owned and maintained by BTM via GitHub."),
            ("Gratitude:", "Heartfelt thanks to Puan Norlina, Cik Norma, PPAPP mentors, Dr. Noryana, Puan Anis & teammates."),
        ],
        font_size=15,
        space_after=16,
    )

    add_picture_fit(
        s14,
        "day38-cenderahati-btm-farewell.jpg",
        7.12,
        1.32,
        5.66,
        5.50,
        caption="Day 38 Live Presentation & GitHub Handover with Encik Syariful Nahar & BTM",
    )
    set_notes(
        s14,
        "16:15-17:00 | Close with authentic reflection: stepping beyond the university library after 18 years proved that "
        "technical standards, IT readiness, and empathetic outreach together serve Penang's communities. Emphasize the "
        "lasting open-source handover to BTM and thank both PPAPP and UiTM supervisors."
    )

    # ------------------------------------------------------------------
    # SLIDE 15: THANK YOU & Q&A (20%)
    # ------------------------------------------------------------------
    s15 = prs.slides.add_slide(blank)
    set_slide_bg(s15, NAVY)
    add_rect(s15, 0, 0, 0.26, 7.5, GOLD)
    add_textbox(
        s15,
        0.85,
        1.35,
        7.8,
        1.1,
        "Thank You.\nQuestions & Discussion",
        font_size=42,
        bold=True,
        color=WHITE,
        font_name=FONT_HEAD,
    )
    add_textbox(
        s15,
        0.85,
        2.75,
        7.8,
        0.95,
        "Muhamad Nasrul Bin Hussain  |  2024620964  |  KCDIM1445E\nDiploma in Library Informatics, UiTM Cawangan Kedah",
        font_size=18,
        color=RGBColor(219, 234, 254),
    )
    add_rect(s15, 0.85, 4.05, 7.6, 2.25, NAVY_MID, line_color=GOLD, rounded=True, line_width_pt=1.2)
    add_bullets(
        s15,
        1.05,
        4.22,
        7.2,
        1.95,
        [
            ("Live Project URL:", "https://aplikasi-perpustakaan.github.io/PPAPP-360-Virtual-Tour/"),
            ("Coverage:", "422 Interactive Nodes  |  594 Markers  |  7 PPAPP Locations"),
            ("Open for Q&A:", "Ready to discuss Issues, Best Practices, Koha/DDC & Virtual Tour Architecture"),
        ],
        font_size=14,
        color=WHITE,
        space_after=12,
    )
    for p in s15.shapes[-1].text_frame.paragraphs:
        p.runs[0].font.color.rgb = GOLD

    add_picture_fit(
        s15,
        "ppapp_virtual_tour_qr.png",
        9.15,
        1.75,
        3.35,
        3.65,
        caption="Scan to Launch Live 360° Virtual Tour",
    )
    s15.shapes[-1].text_frame.paragraphs[0].runs[0].font.color.rgb = GOLD

    set_notes(
        s15,
        "17:00+ | Thank the panel warmly and invite questions. Refer to presentation/IML310-QA-Defense-Guide.md for "
        "3-step structured answers (Direct Answer -> PPAPP Evidence -> Best-Practice Rationale). You can also offer to "
        "demonstrate the live 360-degree Virtual Tour via the QR code or URL if time permits."
    )

    OUTPUT_PPTX.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(OUTPUT_PPTX))
    print(f"Saved {len(prs.slides)} slides to {OUTPUT_PPTX}")


if __name__ == "__main__":
    build_deck()
