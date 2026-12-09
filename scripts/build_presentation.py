"""Build the IML310 Individual Presentation PowerPoint deck (.pptx) in Metro UI CSS style.

Applies an authentic Metro UI CSS (Windows Modern UI) visual language:
sharp 0px flat rectangular tiles, shadowless geometry, bold Metro palette
(Cobalt, Cyan, Teal, Emerald, Crimson, Amber, Dark Charcoal), and Segoe UI
typography across all 17 CLO3-aligned slides with embedded PPAPP photos,
dual UiTM/PPAPP logos, and full Presenter View speaker notes.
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
BRANDING_DIR = REPO_ROOT / "media" / "branding"
OUTPUT_PPTX = REPO_ROOT / "presentation" / "IML310-Presentation-Deck.pptx"

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)
TOTAL_SLIDES = 17

# Authentic Metro UI CSS Color Palette (metroui.org.ua / Windows Modern UI)
METRO_DARK = RGBColor(29, 29, 29)        # #1D1D1D
METRO_BLACK = RGBColor(17, 17, 17)       # #111111
METRO_LIGHT = RGBColor(244, 244, 244)    # #F4F4F4
METRO_WHITE = RGBColor(255, 255, 255)    # #FFFFFF
METRO_INK = RGBColor(34, 34, 34)         # #222222
METRO_MUTED = RGBColor(102, 102, 102)    # #666666
METRO_BORDER = RGBColor(214, 214, 214)   # #D6D6D6

METRO_COBALT = RGBColor(0, 80, 239)      # #0050EF
METRO_BLUE = RGBColor(45, 137, 239)      # #2D89EF
METRO_CYAN = RGBColor(27, 161, 226)      # #1BA1E2
METRO_TEAL = RGBColor(0, 171, 169)       # #00ABA9
METRO_EMERALD = RGBColor(0, 138, 0)      # #008A00
METRO_CRIMSON = RGBColor(162, 0, 37)     # #A20025
METRO_AMBER = RGBColor(240, 163, 10)     # #F0A30A
METRO_ORANGE = RGBColor(250, 104, 0)     # #FA6800
METRO_INDIGO = RGBColor(106, 0, 255)     # #6A00FF

METRO_ISSUE_BG = RGBColor(253, 242, 242)
METRO_SOL_BG = RGBColor(240, 250, 240)
METRO_AMBER_BG = RGBColor(255, 248, 225)

FONT_UI = "Segoe UI"


def set_slide_bg(slide, color: RGBColor) -> None:
    """Apply a solid flat Metro background color."""
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def set_notes(slide, text: str) -> None:
    """Populate PowerPoint speaker notes for Presenter View."""
    slide.notes_slide.notes_text_frame.text = text.strip()


def add_tile(
    slide,
    left: float,
    top: float,
    width: float,
    height: float,
    fill_color: RGBColor,
    line_color: Optional[RGBColor] = None,
    line_width_pt: float = 1.0,
):
    """Add a sharp-cornered (0px radius), shadowless Metro UI tile."""
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    shape.shadow.inherit = False
    if line_color is not None:
        shape.line.color.rgb = line_color
        shape.line.width = Pt(line_width_pt)
    else:
        shape.line.fill.background()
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
    color: RGBColor = METRO_INK,
    font_name: str = FONT_UI,
    align: PP_ALIGN = PP_ALIGN.LEFT,
    valign: MSO_ANCHOR = MSO_ANCHOR.TOP,
):
    """Add a crisp Segoe UI text box with clean Metro padding."""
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
    font_size: int = 14,
    lead_color: RGBColor = METRO_COBALT,
    body_color: RGBColor = METRO_INK,
    space_after: int = 8,
):
    """Add structured Metro-style square-bulleted points."""
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.08)
    tf.margin_right = Inches(0.08)
    tf.margin_top = Inches(0.04)
    tf.margin_bottom = Inches(0.04)

    for idx, (lead, body) in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        p.line_spacing = 1.15
        if lead:
            r1 = p.add_run()
            r1.text = f"▪ {lead} "
            r1.font.name = FONT_UI
            r1.font.size = Pt(font_size)
            r1.font.bold = True
            r1.font.color.rgb = lead_color
            r2 = p.add_run()
            r2.text = body
            r2.font.name = FONT_UI
            r2.font.size = Pt(font_size)
            r2.font.color.rgb = body_color
        else:
            r1 = p.add_run()
            r1.text = f"▪ {body}"
            r1.font.name = FONT_UI
            r1.font.size = Pt(font_size)
            r1.font.color.rgb = body_color
    return tb


def add_fitted_image(
    slide,
    img_path: Path,
    box_left: float,
    box_top: float,
    box_width: float,
    box_height: float,
) -> None:
    """Place an image centered inside a bounding box while preserving aspect ratio."""
    if not img_path.exists():
        raise FileNotFoundError(f"Missing image asset: {img_path}")
    with Image.open(img_path) as im:
        px_w, px_h = im.size
    img_ratio = px_w / px_h
    box_ratio = box_width / box_height
    if img_ratio > box_ratio:
        draw_w = box_width
        draw_h = box_width / img_ratio
    else:
        draw_h = box_height
        draw_w = box_height * img_ratio
    draw_left = box_left + (box_width - draw_w) / 2.0
    draw_top = box_top + (box_height - draw_h) / 2.0
    slide.shapes.add_picture(
        str(img_path),
        Inches(draw_left),
        Inches(draw_top),
        width=Inches(draw_w),
        height=Inches(draw_h),
    )


def add_picture_tile(
    slide,
    image_name: str,
    box_left: float,
    box_top: float,
    box_width: float,
    box_height: float,
    caption: Optional[str] = None,
    tile_bg: RGBColor = METRO_DARK,
    caption_color: RGBColor = METRO_WHITE,
    base_dir: Path = FIGURES_DIR,
) -> None:
    """Place an image inside a sharp-edged Metro media tile preserving aspect ratio."""
    img_path = base_dir / image_name
    cap_h = 0.36 if caption else 0.0
    pad = 0.06
    avail_w = max(0.5, box_width - 2 * pad)
    avail_h = max(0.5, box_height - cap_h - 2 * pad)

    add_tile(slide, box_left, box_top, box_width, box_height, METRO_WHITE, line_color=METRO_BORDER)
    add_fitted_image(slide, img_path, box_left + pad, box_top + pad, avail_w, avail_h)
    if caption:
        add_tile(slide, box_left, box_top + box_height - cap_h, box_width, cap_h, tile_bg)
        add_textbox(
            slide,
            box_left + 0.08,
            box_top + box_height - cap_h,
            box_width - 0.16,
            cap_h,
            caption,
            font_size=11,
            color=caption_color,
            align=PP_ALIGN.LEFT,
            valign=MSO_ANCHOR.MIDDLE,
        )


def add_metro_chrome(
    slide,
    title: str,
    badge: str,
    badge_color: RGBColor,
    slide_num: int,
    total_slides: int = TOTAL_SLIDES,
) -> None:
    """Apply consistent Metro UI header bar, rubric tile badge, and flat status bar."""
    set_slide_bg(slide, METRO_LIGHT)
    add_tile(slide, 0, 0, 13.333, 0.96, METRO_DARK)
    add_tile(slide, 0, 0.96, 13.333, 0.06, badge_color)
    add_textbox(
        slide,
        0.55,
        0.12,
        9.1,
        0.72,
        title,
        font_size=22,
        bold=True,
        color=METRO_WHITE,
        valign=MSO_ANCHOR.MIDDLE,
    )
    add_tile(slide, 9.85, 0.18, 2.95, 0.60, badge_color)
    add_textbox(
        slide,
        9.85,
        0.18,
        2.95,
        0.60,
        badge.upper(),
        font_size=12,
        bold=True,
        color=METRO_WHITE,
        align=PP_ALIGN.CENTER,
        valign=MSO_ANCHOR.MIDDLE,
    )
    add_tile(slide, 0, 7.12, 13.333, 0.38, METRO_WHITE, line_color=METRO_BORDER, line_width_pt=0.75)
    add_tile(slide, 0, 7.12, 0.18, 0.38, badge_color)
    add_textbox(
        slide,
        0.35,
        7.14,
        10.2,
        0.34,
        "IML310 Library Fieldworks  |  Muhamad Nasrul Bin Hussain (2024620964)  |  UiTM Kedah — PPAPP",
        font_size=11,
        color=METRO_MUTED,
        valign=MSO_ANCHOR.MIDDLE,
    )
    add_textbox(
        slide,
        11.8,
        7.14,
        1.05,
        0.34,
        f"{slide_num} / {total_slides}",
        font_size=11,
        bold=True,
        color=METRO_DARK,
        align=PP_ALIGN.RIGHT,
        valign=MSO_ANCHOR.MIDDLE,
    )


def build_deck() -> None:
    """Construct all 17 Metro UI slides and save presentation/IML310-Presentation-Deck.pptx."""
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    blank = prs.slide_layouts[6]

    # ------------------------------------------------------------------
    # SLIDE 1: METRO START SCREEN TITLE SLIDE
    # ------------------------------------------------------------------
    s1 = prs.slides.add_slide(blank)
    set_slide_bg(s1, METRO_BLACK)
    add_tile(s1, 0, 0, 0.22, 7.5, METRO_CYAN)
    add_tile(s1, 0.22, 0, 0.08, 7.5, METRO_COBALT)

    add_textbox(
        s1,
        0.75,
        0.52,
        7.8,
        0.38,
        "UiTM CAWANGAN KEDAH  |  FACULTY OF INFORMATION SCIENCE  |  CDIM144",
        font_size=12,
        bold=True,
        color=METRO_CYAN,
    )
    add_textbox(
        s1,
        0.75,
        1.00,
        7.8,
        1.42,
        "IML310: LIBRARY FIELDWORKS\nINDIVIDUAL PRESENTATION",
        font_size=36,
        bold=True,
        color=METRO_WHITE,
    )
    add_textbox(
        s1,
        0.75,
        2.54,
        7.7,
        0.78,
        "Operational Exposure, 360° Virtual Tour Innovation & Best-Practice Solutions\nat Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP)",
        font_size=16,
        color=RGBColor(210, 225, 245),
    )

    add_tile(s1, 0.75, 3.58, 7.65, 3.22, METRO_DARK)
    add_tile(s1, 0.75, 3.58, 7.65, 0.08, METRO_COBALT)
    add_bullets(
        s1,
        0.95,
        3.80,
        7.25,
        2.85,
        [
            ("Presenter:", "Muhamad Nasrul Bin Hussain (ID: 2024620964 | KCDIM1445E)"),
            ("Program:", "Diploma in Library Informatics (CDIM144) — Semester 5"),
            ("Placement:", "PPAPP HQ & Regional Branches (27 July – 18 Sept 2026 | 8 Weeks)"),
            ("Host Supervisor:", "Cik Norma binti Abdullah @ Omar (Pustakawan, Gred S9)"),
            ("Faculty Supervision:", "Dr. Noryana binti Ahmad Khusaini"),
        ],
        font_size=13,
        lead_color=METRO_CYAN,
        body_color=METRO_WHITE,
        space_after=9,
    )

    # Right Column: Dual-Logo Tile + HQ Photo Tile
    add_tile(s1, 8.70, 0.58, 4.08, 1.38, METRO_WHITE, line_color=METRO_BORDER)
    add_tile(s1, 8.70, 0.58, 4.08, 0.08, METRO_COBALT)
    add_fitted_image(s1, BRANDING_DIR / "uitm_logo_extracted.png", 8.84, 0.74, 2.15, 1.08)
    add_tile(s1, 11.10, 0.80, 0.02, 0.96, METRO_BORDER)
    add_fitted_image(s1, BRANDING_DIR / "ppapp_logo_extracted.png", 11.24, 0.74, 1.40, 1.08)

    add_picture_tile(
        s1,
        "figure-1-1.jpg",
        8.70,
        2.16,
        4.08,
        4.64,
        caption="PPAPP Headquarters, Seberang Jaya",
        tile_bg=METRO_COBALT,
    )

    set_notes(
        s1,
        "0:00-0:35 | Assalamualaikum and good morning/afternoon to Faculty Supervisor Dr. Noryana binti Ahmad Khusaini "
        "and panel evaluators. I am Muhamad Nasrul Bin Hussain "
        "(2024620964, KCDIM1445E). Having served 18 years at UiTM PTAR, today I will present my 8-week IML310 training "
        "at PPAPP, highlighting our 422-node 360-degree Virtual Tour and practical best-practice solutions for four library "
        "management issues."
    )

    # ------------------------------------------------------------------
    # SLIDE 2: ORGANIZATION HISTORY TIMELINE (1816 - PRESENT) (10%)
    # ------------------------------------------------------------------
    s2 = prs.slides.add_slide(blank)
    add_metro_chrome(s2, "Organization History: Over Two Centuries (1816 – Present)", "Organization (10%)", METRO_CYAN, 2)

    timeline = [
        ("1816 – 1817", METRO_COBALT, "Prince of Wales Island Library", "Malaysia's earliest colonial subscription library; founded Oct 1816 and opened Jan 1817 (early site unconfirmed)."),
        ("1883 – 1905", METRO_CYAN, "Victorian Penang Town Hall (Esplanade)", "Relocated into the civic Town Hall facing the Esplanade to accommodate growing public collections."),
        ("1905 – 1972", METRO_TEAL, "Supreme Court Building (Light St. / Farquhar St.)", "Operated inside the Supreme Court's upper wing facing Farquhar Street for 67 years prior to state incorporation."),
        ("1972 – 1990s", METRO_EMERALD, "Dewan Sri Pinang & Enactment No. 2 of 1972", "Enactment passed 7 Aug 1972; PPAPP launched Jan 1973 as a State Statutory Body, based here until the 1990s."),
        ("PRESENT", METRO_AMBER, "Seberang Jaya HQ (JKR 2118) & 5-District Network", "Relocated in the 1990s to its central HQ (Tue–Sun, 9.30 AM – 6.00 PM) serving island & mainland communities."),
    ]
    y = 1.28
    for era, tag_col, title, desc in timeline:
        add_tile(s2, 0.55, y, 1.72, 1.00, tag_col)
        add_textbox(s2, 0.55, y, 1.72, 1.00, era, font_size=14, bold=True, color=METRO_WHITE, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_tile(s2, 2.27, y, 5.45, 1.00, METRO_WHITE, line_color=METRO_BORDER)
        add_textbox(s2, 2.40, y + 0.08, 5.20, 0.30, title, font_size=14, bold=True, color=METRO_DARK)
        add_textbox(s2, 2.40, y + 0.38, 5.20, 0.56, desc, font_size=11.5, color=METRO_MUTED)
        y += 1.13

    add_picture_tile(
        s2,
        "farquhar-street-george-town.jpg",
        7.95,
        1.28,
        4.83,
        2.70,
        caption="Supreme Court Wing Facing Farquhar Street (1905–1972)",
        tile_bg=METRO_COBALT,
    )
    add_picture_tile(
        s2,
        "penang-town-hall-historic-library.jpg",
        7.95,
        4.14,
        4.83,
        2.70,
        caption="Victorian Penang Town Hall, Esplanade (1883–1905)",
        tile_bg=METRO_CYAN,
    )
    set_notes(
        s2,
        "0:35-1:15 | Trace PPAPP's heritage accurately: founded in October 1816 and opened in January 1817 as the Prince of "
        "Wales Island Library (early site unconfirmed due to wartime record losses), moving into the Victorian Penang Town "
        "Hall (1883-1905), then inside the Supreme Court building's upper wing facing Farquhar Street (1905-1972) for 67 "
        "years, relocating to Dewan Sri Pinang under Penang Enactment No. 2 of 1972 (effective January 1973) until the "
        "1990s, and operating today from Seberang Jaya HQ across all five Penang districts."
    )

    # ------------------------------------------------------------------
    # SLIDE 3: VISION, MISSION & CLIENT CHARTER (10%)
    # ------------------------------------------------------------------
    s3 = prs.slides.add_slide(blank)
    add_metro_chrome(s3, "Vision, Mission & Client Charter Commitments", "Organization (10%)", METRO_CYAN, 3)

    add_tile(s3, 0.55, 1.28, 6.50, 1.62, METRO_WHITE, line_color=METRO_BORDER)
    add_tile(s3, 0.55, 1.28, 6.50, 0.46, METRO_COBALT)
    add_textbox(s3, 0.72, 1.30, 6.15, 0.42, "Vision (Visi PPAPP)", font_size=15, bold=True, color=METRO_WHITE, valign=MSO_ANCHOR.MIDDLE)
    add_textbox(
        s3,
        0.72,
        1.82,
        6.15,
        0.98,
        "To be the leading information gateway guiding children and adults in Penang towards reading books and mastering modern technology by 2030.",
        font_size=14,
        color=METRO_INK,
        valign=MSO_ANCHOR.MIDDLE,
    )

    add_tile(s3, 0.55, 3.04, 6.50, 2.22, METRO_WHITE, line_color=METRO_BORDER)
    add_tile(s3, 0.55, 3.04, 6.50, 0.46, METRO_TEAL)
    add_textbox(s3, 0.72, 3.06, 6.15, 0.42, "Mission (Misi PPAPP)", font_size=15, bold=True, color=METRO_WHITE, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(
        s3,
        0.72,
        3.58,
        6.15,
        1.60,
        [
            ("Quality Collections:", "Acquire balanced materials in 4 main languages."),
            ("Welcoming Access:", "Courteous counters & mobile outreach to rural villages."),
            ("Lifelong Reading:", "Cultivate an informed, reading society across all ages."),
        ],
        font_size=13.5,
        lead_color=METRO_TEAL,
        space_after=7,
    )

    charter_kpis = [
        ("10 Min", "Membership\nRegistration", METRO_COBALT),
        ("3 Min", "Book Borrowing\n& Returns", METRO_EMERALD),
        ("15 Min", "Simple Reference\nInquiries", METRO_AMBER),
    ]
    for idx, (val, lbl, col_bg) in enumerate(charter_kpis):
        x = 0.55 + idx * 2.22
        add_tile(s3, x, 5.42, 2.06, 1.44, col_bg)
        add_textbox(s3, x, 5.54, 2.06, 0.56, val, font_size=26, bold=True, color=METRO_WHITE, align=PP_ALIGN.CENTER)
        add_textbox(s3, x + 0.08, 6.14, 1.90, 0.60, lbl, font_size=12, color=METRO_WHITE, align=PP_ALIGN.CENTER)

    add_picture_tile(s3, "ppapp-visi-misi.jpg", 7.28, 1.28, 2.66, 5.58, caption="Official Vision & Mission", tile_bg=METRO_COBALT)
    add_picture_tile(s3, "ppapp-piagam-pelanggan.jpg", 10.12, 1.28, 2.66, 5.58, caption="Client Charter (Piagam)", tile_bg=METRO_TEAL)

    set_notes(
        s3,
        "1:15-1:50 | Present PPAPP's official Vision (leading information gateway by 2030), Mission (quality collections in "
        "four languages, welcoming counters, mobile rural outreach, and lifelong reading), and the 2023 Client Charter service "
        "promises: 10-minute registration, 3-minute borrowing/returns, and 15-minute reference assistance."
    )

    # ------------------------------------------------------------------
    # SLIDE 4: CORE SYSTEMS & INTEGRATED PUBLIC SERVICES (10%)
    # ------------------------------------------------------------------
    s4 = prs.slides.add_slide(blank)
    add_metro_chrome(s4, "Core Systems & Integrated Public Services", "Organization (10%)", METRO_CYAN, 4)

    services = [
        ("Koha ILS & WebOPAC", METRO_COBALT, [("Cataloging:", "Open-source MARC21 & RDA database."), ("Discovery:", "Statewide WebOPAC search & telephone renewals.")]),
        ("Self-Service & Access", METRO_TEAL, [("Self-Checkout:", "RFID kiosks (up to 6 items per loan)."), ("24-Hr Book Drop:", "After-hours returns & public PC carrels.")]),
        ("HUB DIGITAL & eBayar", METRO_EMERALD, [("Databases:", "eLib, u-Pustaka, OverDrive, Emerald, eLaw & WorldCat."), ("Payments:", "eBayar & DuitNow QR cashless counter integration.")]),
        ("Mobile Reading Fleet", METRO_ORANGE, [("Mobile Bus & MOBBY:", "Rural village & school deployments."), ("Outreach Kits:", "Storybooks, board games & digital tablets.")]),
    ]
    for idx, (head, accent, bullets) in enumerate(services):
        col = idx % 2
        row = idx // 2
        x = 0.55 + col * 3.60
        y = 1.28 + row * 2.86
        add_tile(s4, x, y, 3.42, 2.68, METRO_WHITE, line_color=METRO_BORDER)
        add_tile(s4, x, y, 3.42, 0.48, accent)
        add_textbox(s4, x + 0.14, y + 0.04, 3.14, 0.40, head, font_size=15, bold=True, color=METRO_WHITE, valign=MSO_ANCHOR.MIDDLE)
        add_bullets(s4, x + 0.10, y + 0.60, 3.22, 1.98, bullets, font_size=13.5, lead_color=accent, space_after=10)

    add_picture_tile(s4, "koha-self-checkout-kiosk.jpg", 7.82, 1.28, 4.96, 2.70, caption="Koha Self-Checkout Kiosk at PPAPP", tile_bg=METRO_COBALT)
    add_picture_tile(s4, "appendix-hub-digital-ppapp.jpg", 7.82, 4.14, 4.96, 2.70, caption="HUB DIGITAL @ PPAPP Electronic Databases", tile_bg=METRO_EMERALD)

    set_notes(
        s4,
        "1:50-2:25 | Highlight PPAPP's technology and delivery ecosystem: Koha ILS and WebOPAC at the core, paired with "
        "self-checkout kiosks, 24-hour Book Drop chutes, HUB DIGITAL e-resources (OverDrive, Emerald, eLaw, WorldCat, Ookbee, "
        "u-Pustaka, eLib), eBayar cashless settlement, and mobile outreach via the Mobile Library Bus and MOBBY Van."
    )

    # ------------------------------------------------------------------
    # SLIDE 5: VISION ALIGNMENT (PENANG2030) & QUALITY POLICY (10%)
    # ------------------------------------------------------------------
    s5 = prs.slides.add_slide(blank)
    add_metro_chrome(s5, "Vision Alignment (Penang2030) & Quality Objectives", "Organization (10%)", METRO_CYAN, 5)

    add_tile(s5, 0.55, 1.28, 7.05, 1.60, METRO_WHITE, line_color=METRO_BORDER)
    add_tile(s5, 0.55, 1.28, 0.14, 1.60, METRO_EMERALD)
    add_textbox(s5, 0.84, 1.38, 6.55, 0.38, "Penang2030 State Vision Alignment", font_size=17, bold=True, color=METRO_EMERALD)
    add_textbox(
        s5,
        0.84,
        1.78,
        6.55,
        0.96,
        "Advancing a Clean, Green, Smart & Family-Oriented Penang through zero-fee membership access, inclusive PPKI sensory & Toy Library programmes, and statewide digital literacy across all 5 districts.",
        font_size=14,
        color=METRO_INK,
    )

    add_tile(s5, 0.55, 3.04, 7.05, 2.04, METRO_WHITE, line_color=METRO_BORDER)
    add_tile(s5, 0.55, 3.04, 7.05, 0.44, METRO_COBALT)
    add_textbox(s5, 0.72, 3.06, 6.70, 0.40, "2023 Quality Policy: Balanced 4-Language Collection Mandate", font_size=14, bold=True, color=METRO_WHITE, valign=MSO_ANCHOR.MIDDLE)

    lang_ratios = [
        ("45%", "Bahasa Melayu", METRO_COBALT),
        ("35%", "English", METRO_CYAN),
        ("10%", "Chinese", METRO_TEAL),
        ("10%", "Tamil", METRO_INDIGO),
    ]
    for idx, (pct, lang, col_bg) in enumerate(lang_ratios):
        x = 0.72 + idx * 1.70
        add_tile(s5, x, 3.64, 1.56, 1.26, col_bg)
        add_textbox(s5, x, 3.74, 1.56, 0.56, pct, font_size=26, bold=True, color=METRO_WHITE, align=PP_ALIGN.CENTER)
        add_textbox(s5, x + 0.04, 4.34, 1.48, 0.44, lang, font_size=11.5, color=METRO_WHITE, align=PP_ALIGN.CENTER)

    q_kpis = [
        ("14 Days", "Collection Processing\nTurnaround", METRO_AMBER),
        ("30+", "Participants per\nReading Program", METRO_CYAN),
        ("7 Days", "Public Complaint\nResolution", METRO_EMERALD),
    ]
    for idx, (val, lbl, accent) in enumerate(q_kpis):
        x = 0.55 + idx * 2.40
        add_tile(s5, x, 5.26, 2.24, 1.58, METRO_DARK)
        add_textbox(s5, x, 5.42, 2.24, 0.54, val, font_size=24, bold=True, color=accent, align=PP_ALIGN.CENTER)
        add_textbox(s5, x + 0.08, 6.02, 2.08, 0.66, lbl, font_size=12, color=METRO_WHITE, align=PP_ALIGN.CENTER)

    add_picture_tile(
        s5,
        "ppapp-dasar-objektif-kualiti.jpg",
        7.84,
        1.28,
        4.94,
        5.56,
        caption="Quality Policy & 7 Objectives (30 Jan 2023)",
        tile_bg=METRO_EMERALD,
    )
    set_notes(
        s5,
        "2:25-2:55 | Connect PPAPP's operations to Penang2030 (a Clean, Green, Smart and Family-Oriented State) and its "
        "30 January 2023 Quality Policy & Seven Measurable Quality Objectives: balanced multilingual collection targets "
        "(45% Malay, 35% English, 10% Chinese, 10% Tamil), 14-day technical processing turnaround, 30+ participants per "
        "reading program, and 7-day complaint resolution."
    )

    # ------------------------------------------------------------------
    # SLIDE 6: GOVERNANCE & 6 OPERATING DIVISIONS (10%)
    # ------------------------------------------------------------------
    s6 = prs.slides.add_slide(blank)
    add_metro_chrome(s6, "Governance & Six Operating Divisions", "Organization (10%)", METRO_CYAN, 6)

    add_tile(s6, 0.55, 1.28, 5.45, 1.12, METRO_DARK)
    add_tile(s6, 0.55, 1.28, 0.12, 1.12, METRO_AMBER)
    add_bullets(
        s6,
        0.74,
        1.36,
        5.22,
        0.96,
        [
            ("Board Chair:", "YB Dato' Dr. Mohamad bin Abdul Hamid (DCM I)"),
            ("Director:", "Puan Norlina binti Ahmad (Pengarah, Gred S12)"),
        ],
        font_size=13,
        lead_color=METRO_AMBER,
        body_color=METRO_WHITE,
        space_after=8,
    )

    divisions = [
        ("BKP", "HR, finance, procurement & facilities (Cik Norma)", METRO_COBALT),
        ("BPPK", "Acquisition, Koha MARC21/DDC & prep (En. Syariful Nahar)", METRO_BLUE),
        ("BPP", "Research, MS ISO & state outreach (Pn. Azizah)", METRO_TEAL),
        ("BTM", "Servers, PC maintenance & Koha IT (Pn. Asmah)", METRO_EMERALD),
        ("BPPM", "Circulation, reference & literacy (Pn. Azariah)", METRO_ORANGE),
        ("Rangkaian", "5-district branches & mobile buses (En. Ahmad Zaini)", METRO_INDIGO),
    ]
    for idx, (abbr, desc, col_bg) in enumerate(divisions):
        y = 2.56 + idx * 0.72
        add_tile(s6, 0.55, y, 1.32, 0.62, col_bg)
        add_textbox(s6, 0.55, y, 1.32, 0.62, abbr, font_size=14, bold=True, color=METRO_WHITE, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_tile(s6, 1.87, y, 4.13, 0.62, METRO_WHITE, line_color=METRO_BORDER)
        add_textbox(s6, 1.98, y + 0.04, 3.95, 0.54, desc, font_size=12, color=METRO_INK, valign=MSO_ANCHOR.MIDDLE)

    add_picture_tile(
        s6,
        "PPAPP_Organization_Chart_Combined.jpg",
        6.20,
        1.28,
        6.58,
        5.56,
        caption="Official PPAPP Organizational Chart across Six Divisions",
        tile_bg=METRO_DARK,
    )
    set_notes(
        s6,
        "2:55-3:35 | Explain PPAPP governance under Board Chairman YB Dato' Dr. Mohamad bin Abdul Hamid and Director "
        "Puan Norlina binti Ahmad, flowing into six divisions: BKP, BPPK, BPP, BTM, BPPM, and Bahagian Rangkaian "
        "Perpustakaan serving all 5 Penang districts."
    )

    # ------------------------------------------------------------------
    # SLIDE 7: 8-WEEK ROTATIONAL JOURNEY (10%)
    # ------------------------------------------------------------------
    s7 = prs.slides.add_slide(blank)
    add_metro_chrome(s7, "Eight-Week Rotational Journey (27 July – 18 Sept 2026)", "Tasks & Project (10%)", METRO_COBALT, 7)

    weeks = [
        ("WEEK 1", "BKP & BPPK", "Onboarding, 1,300-vol QA (BPPK.BRG.01/5), Koha cataloging, RFID & dispatch.", METRO_COBALT),
        ("WEEK 2", "BTM (IT)", "Server EMS, Board AV standby, Win 11/Acronis imaging, SSD/RAM & Cat6 cabling.", METRO_CYAN),
        ("WEEK 3", "BPPM (HQ)", "DDC 600 shelf-reading, 3-min loans, Book Drop, 72-reel microfilm & craft.", METRO_TEAL),
        ("WEEK 4", "Rangkaian", "Penanti, AEON Mall BM, Digital Tasek Gelugor, Bagan Ajam, Bertam & outreach.", METRO_EMERALD),
        ("WEEK 5", "Literasi & Promosi", "PPKI inclusive Lego/Snoezelen, AI Merdeka props, #QuranHour & UiTM.", METRO_INDIGO),
        ("WEEK 6", "Outreach & Branch", "69th National Day Padang Kota Lama, KOMTAR Pickatale iMac & DTL.", METRO_ORANGE),
        ("WEEK 7", "Projek Khas", "360° framework design, tripod/blue-tape protocol & 6 branch panoramic shoots.", METRO_CRIMSON),
        ("WEEK 8", "Projek Khas & BTM", "Seberang Jaya HQ (151 nodes), Malaysia Day sprint, live demo & GitHub handover.", METRO_AMBER),
    ]

    for idx, (wk, dept, summary, tile_col) in enumerate(weeks):
        col = idx % 4
        row = idx // 4
        x = 0.55 + col * 3.12
        y = 1.32 + row * 2.76
        add_tile(s7, x, y, 2.95, 2.54, tile_col)
        add_tile(s7, x, y + 0.62, 2.95, 1.92, METRO_WHITE, line_color=tile_col, line_width_pt=1.5)
        add_textbox(s7, x + 0.14, y + 0.08, 2.68, 0.46, f"{wk}  |  {dept}", font_size=14, bold=True, color=METRO_WHITE, valign=MSO_ANCHOR.MIDDLE)
        add_textbox(s7, x + 0.14, y + 0.76, 2.68, 1.65, summary, font_size=13, color=METRO_INK)

    set_notes(
        s7,
        "3:35-4:30 | Walk briskly through the 8-week rotation designed by Cik Norma binti Abdullah @ Omar: "
        "Weeks 1-2 covered back-office BPPK acquisition/cataloging and BTM IT infrastructure; Weeks 3-6 covered HQ "
        "circulation/reference, regional branches, PPKI inclusive literacy, and 69th National Day outreach; Weeks 7-8 "
        "focused on leading the 360-degree Virtual Tour project and handing over the GitHub repo to BTM."
    )

    # ------------------------------------------------------------------
    # SLIDE 8: CORE DEPARTMENTAL DELIVERABLES (10%)
    # ------------------------------------------------------------------
    s8 = prs.slides.add_slide(blank)
    add_metro_chrome(s8, "Core Departmental Deliverables & Operational Metrics", "Tasks & Project (10%)", METRO_COBALT, 8)

    cols = [
        (
            "BPPK: Acquisition & Cataloging",
            METRO_COBALT,
            [
                ("1,300 Vols:", "Physical QA via Form BPPK.BRG.01/5."),
                ("76 Copies:", "Koha MARC21/RDA cataloging & DDC."),
                ("Processing:", "RFID strips, 2.5cm labels & dispatch."),
            ],
            "koha-cataloguing-interface.png",
            "Koha ILS bibliographic & item processing",
        ),
        (
            "BTM: IT, Hardware & Security",
            METRO_EMERALD,
            [
                ("Hardware:", "4GB RAM & ADATA SU650 SSDs."),
                ("OS & Cabling:", "Win 11 Pro, Acronis PE & Cat6."),
                ("Audits:", "Server EMS, AV & PC Audit Toolkit."),
            ],
            "day09-hardware-acronis-imaging.jpg",
            "Workstation SSD/RAM upgrade & Acronis imaging",
        ),
        (
            "BPPM & State Outreach",
            METRO_ORANGE,
            [
                ("Circulation:", "3-min loans, Book Drop & CK 741.5."),
                ("Reference:", "72 microfilm reels & BRG.02/5 files."),
                ("Community:", "195 SK Permatang Pasir pupils & state booth."),
            ],
            "day27-padang-kota-merdeka-outreach.jpg",
            "69th National Day Pavilion, Padang Kota Lama",
        ),
    ]

    for idx, (head, accent, bullets, img, cap) in enumerate(cols):
        x = 0.55 + idx * 4.18
        add_tile(s8, x, 1.28, 3.92, 2.55, METRO_WHITE, line_color=METRO_BORDER)
        add_tile(s8, x, 1.28, 3.92, 0.46, accent)
        add_textbox(s8, x + 0.12, 1.30, 3.70, 0.42, head, font_size=15, bold=True, color=METRO_WHITE, valign=MSO_ANCHOR.MIDDLE)
        add_bullets(s8, x + 0.10, 1.82, 3.72, 1.92, bullets, font_size=13, lead_color=accent, space_after=8)
        add_picture_tile(s8, img, x, 3.98, 3.92, 2.86, caption=cap, tile_bg=accent)

    set_notes(
        s8,
        "4:30-5:40 | Emphasize measurable outputs rather than generic duties: 1,300 volumes QA-checked and 76 copies "
        "cataloged in Koha at BPPK; SSD/RAM upgrades, Acronis bare-metal imaging, Cat6 crimping and PC Audit Toolkit "
        "security audits in BTM; 72-reel microfilm audit, 3-minute circulation KPI, and 195-pupil outreach plus Padang "
        "Kota Lama National Day pavilion in BPPM/BPP."
    )

    # ------------------------------------------------------------------
    # SLIDE 9: SPECIAL PROJECT — 360° VIRTUAL TOUR (10%)
    # ------------------------------------------------------------------
    s9 = prs.slides.add_slide(blank)
    add_metro_chrome(s9, "Special Project: PPAPP 360-Degree Virtual Tour", "Tasks & Project (10%)", METRO_COBALT, 9)

    stats = [
        ("422", "Interactive Scene Nodes", METRO_COBALT),
        ("594", "Custom Info Markers", METRO_CYAN),
        ("7", "Mapped Penang Locations", METRO_EMERALD),
        ("0", "Build Bundlers Required", METRO_AMBER),
    ]
    for idx, (num, lbl, col_bg) in enumerate(stats):
        x = 0.55 + idx * 1.92
        add_tile(s9, x, 1.28, 1.78, 1.08, col_bg)
        add_textbox(s9, x, 1.34, 1.78, 0.54, num, font_size=26, bold=True, color=METRO_WHITE, align=PP_ALIGN.CENTER)
        add_textbox(s9, x + 0.06, 1.90, 1.66, 0.40, lbl, font_size=11, color=METRO_WHITE, align=PP_ALIGN.CENTER)

    add_tile(s9, 0.55, 2.52, 7.55, 4.32, METRO_WHITE, line_color=METRO_BORDER)
    add_tile(s9, 0.55, 2.52, 0.12, 4.32, METRO_COBALT)
    add_textbox(s9, 0.80, 2.64, 7.10, 0.38, "Architecture, Field Protocol & Sustainable Handover", font_size=17, bold=True, color=METRO_DARK)
    add_bullets(
        s9,
        0.80,
        3.08,
        7.10,
        3.62,
        [
            ("Architecture:", "Photo Sphere Viewer v5 + Three.js ES Modules (<custom-marker>)."),
            ("Zero Bundlers:", "Runs natively on GitHub Pages, Apache, or Windows IIS."),
            ("Privacy Grid:", "Blue floor tape (X planned, / cleared, * occupied skipped)."),
            ("7 Locations:", "HQ (151), DTL (101), Bertam (72), Jawi (57), BM (19), KOMTAR (12), AEON (10)."),
            ("Handover:", "Led by Nasrul with Rizq & Aliff; GitHub transferred to BTM."),
        ],
        font_size=14,
        lead_color=METRO_COBALT,
        space_after=10,
    )

    add_picture_tile(s9, "projek-khas-equipment-rig-workflow.jpg", 8.32, 1.28, 4.46, 2.70, caption="HUAWEI CV60 rig & blue tape mapping workflow", tile_bg=METRO_DARK)
    add_picture_tile(s9, "ppapp_virtual_tour_card.png", 8.32, 4.12, 4.46, 2.72, caption="QR access card — Live on GitHub Pages", tile_bg=METRO_COBALT)

    set_notes(
        s9,
        "5:40-7:00 | Highlight your role as Group Leader & Web Architect with Rizq Syahmi and Muhammad Aliff. Explain why "
        "we chose Photo Sphere Viewer v5 + Three.js ES Modules without heavy bundlers (easy maintenance by BTM on IIS/Apache/"
        "GitHub Pages). Mention 422 nodes (5376x2688 panoramas), 594 markers, 7 branches, the asterisk privacy rule, and "
        "Day 38 live demo + GitHub handover to Encik Zairul Iftarsani."
    )

    # ------------------------------------------------------------------
    # SLIDE 10: ISSUES IN LIBRARY MANAGEMENT — OVERVIEW (50% CORE)
    # ------------------------------------------------------------------
    s10 = prs.slides.add_slide(blank)
    set_slide_bg(s10, METRO_BLACK)
    add_tile(s10, 0, 0, 13.333, 0.12, METRO_CRIMSON)
    add_tile(s10, 0.70, 0.65, 3.60, 0.44, METRO_CRIMSON)
    add_textbox(s10, 0.70, 0.65, 3.60, 0.44, "CLO3 CORE FOCUS  |  50% OF GRADE", font_size=13, bold=True, color=METRO_WHITE, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_textbox(
        s10,
        0.70,
        1.25,
        11.9,
        0.75,
        "Issues in Library Management & Proposed Best Practices",
        font_size=30,
        bold=True,
        color=METRO_WHITE,
    )
    add_textbox(
        s10,
        0.70,
        2.06,
        11.5,
        0.52,
        "Critical analysis of four real operational challenges observed across PPAPP headquarters and regional branches",
        font_size=16,
        color=RGBColor(205, 215, 225),
    )

    issues_overview = [
        ("ISSUE 1  |  TECHNICAL SERVICES", "Cataloging Notation Shift &\nEnd-Processing Bottlenecks", "LCC-to-DDC mapping risk + solo sequential RFID/barcode delays across 1,300+ volumes.", METRO_CRIMSON),
        ("ISSUE 2  |  ICT & SECURITY", "Legacy Workstation Latency &\nEndpoint Security Gaps", "Mechanical HDD lag threatening 3-min KPI + disabled Windows Defender alerts.", METRO_COBALT),
        ("ISSUE 3  |  REFERENCE & ARCHIVES", "Heritage Physical Wear vs.\nRemote Access Barriers", "Rare Penang monographs, clippings & 72 microfilm reels limited to physical retrieval.", METRO_TEAL),
        ("ISSUE 4  |  OUTREACH & POLICY", "Spatial Discovery, Outreach Prep &\nIntern Payment Boundaries", "Unseen branch layouts, manual carnival design & cash/DuitNow QR counter friction.", METRO_ORANGE),
    ]
    for idx, (tag, title, desc, col_bg) in enumerate(issues_overview):
        col = idx % 2
        row = idx // 2
        x = 0.70 + col * 6.08
        y = 2.90 + row * 2.02
        add_tile(s10, x, y, 5.85, 1.80, METRO_DARK)
        add_tile(s10, x, y, 0.16, 1.80, col_bg)
        add_textbox(s10, x + 0.30, y + 0.14, 5.35, 0.30, tag, font_size=12, bold=True, color=col_bg if col_bg != METRO_COBALT else METRO_CYAN)
        add_textbox(s10, x + 0.30, y + 0.44, 5.35, 0.66, title, font_size=17, bold=True, color=METRO_WHITE)
        add_textbox(s10, x + 0.30, y + 1.14, 5.35, 0.52, desc, font_size=13, color=RGBColor(215, 225, 238))

    set_notes(
        s10,
        "7:00-7:40 | Transition clearly into the 50% core section of the CLO3 rubric. Emphasize that these four issues are "
        "grounded in direct field observation at PPAPP, and each will be paired with a practical, standards-driven best "
        "practice solution."
    )

    # Helper for Metro Issues Slides (11-14)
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
        add_metro_chrome(sl, title, "Issues & Best Practices (50%)", METRO_CRIMSON, slide_num)

        add_tile(sl, 0.55, 1.28, 7.65, 2.38, METRO_ISSUE_BG, line_color=METRO_CRIMSON, line_width_pt=1.2)
        add_tile(sl, 0.55, 1.28, 7.65, 0.44, METRO_CRIMSON)
        add_textbox(sl, 0.72, 1.30, 7.30, 0.40, f"OBSERVED ISSUE: {issue_head}", font_size=14, bold=True, color=METRO_WHITE, valign=MSO_ANCHOR.MIDDLE)
        add_bullets(sl, 0.72, 1.80, 7.30, 1.78, issue_bullets, font_size=14, lead_color=METRO_CRIMSON, space_after=7)

        add_tile(sl, 0.55, 3.80, 7.65, 2.48, METRO_SOL_BG, line_color=METRO_EMERALD, line_width_pt=1.2)
        add_tile(sl, 0.55, 3.80, 7.65, 0.44, METRO_EMERALD)
        add_textbox(sl, 0.72, 3.82, 7.30, 0.40, f"PROPOSED BEST PRACTICE: {sol_head}", font_size=14, bold=True, color=METRO_WHITE, valign=MSO_ANCHOR.MIDDLE)
        add_bullets(sl, 0.72, 4.32, 7.30, 1.88, sol_bullets, font_size=14, lead_color=METRO_EMERALD, space_after=7)

        add_tile(sl, 0.55, 6.42, 7.65, 0.52, METRO_AMBER_BG, line_color=METRO_AMBER, line_width_pt=1.2)
        add_tile(sl, 0.55, 6.42, 0.14, 0.52, METRO_AMBER)
        add_textbox(sl, 0.80, 6.45, 7.25, 0.46, impact_banner, font_size=13, bold=True, color=METRO_DARK, valign=MSO_ANCHOR.MIDDLE)

        add_picture_tile(sl, img_name, 8.42, 1.28, 4.36, 5.66, caption=img_cap, tile_bg=METRO_DARK)
        set_notes(sl, notes)

    # SLIDE 11: ISSUE 1
    build_issue_slide(
        11,
        "Issue 1: Cataloging Notation Shift & Processing Bottlenecks",
        "LCC-to-DDC Adaptation & Sequential Batch Delays",
        [
            ("Notation Gap:", "Academic LCC background meets unfamiliar public DDC 23rd ed. mapping."),
            ("Discovery Risk:", "Tag 090 Cutter errors risk 'invisible books' in Koha WebOPAC."),
            ("Physical Stall:", "Solo RFID, barcode, wrapping & labeling delays 1,300-vol batches."),
        ],
        "Dual Authority & Cellular Assembly Workflow",
        [
            ("Authority Control:", "Apply Dewey (2011) + LC (2020) MARC21 & Panduan Mengkatalog check."),
            ("Station Splitting:", "Run parallel RFID, barcoding, wrapping & pigeonhole sorting stations."),
            ("Pre-Placement Labs:", "Embed Koha/DDC labs early (Sinnasamy & Edzan, 2015)."),
        ],
        "physical-end-processing-rfid-labeling.jpg",
        "BPPK sequential RFID, barcoding & spine labeling station",
        "Benchmark: Dewey (2011), LC (2020) & Sinnasamy & Edzan (2015)  |  0 errors across 76 copies.",
        "7:40-9:40 | Detail Issue 1: Transitioning from 18 years of LCC at PTAR to DDC 23rd ed. at PPAPP (comics, juvenile "
        "collections), plus solo sequential end-processing delays across 1,300 volumes. Anchor best practices in Dewey (2011), "
        "Library of Congress (2020) MARC21 tag 090 verification, cellular assembly-line task division under Encik Parmeswaran, "
        "and Sinnasamy & Edzan (2015) on bridging LIS classroom theory with hands-on Koha/DDC pre-deployment labs.",
    )

    # SLIDE 12: ISSUE 2
    build_issue_slide(
        12,
        "Issue 2: Legacy Workstation Latency & Security Gaps",
        "Mechanical HDD Lag & Disabled Endpoint Protection",
        [
            ("Hardware Lag:", "Legacy Dell/Acer HDD towers slow Koha circulation & public OPAC."),
            ("KPI Threat:", "Boot delays threaten PPAPP's 3-min loan & 10-min registration KPIs."),
            ("Security Risk:", "Counter audits detected disabled Windows Defender alerts."),
        ],
        "SSD/RAM Lifecycle Retrofits & Monthly Audits",
        [
            ("Targeted Retrofits:", "Migrate HDDs to 240/480GB SSDs + 4–8GB RAM at fraction of new-PC cost."),
            ("Golden Imaging:", "Standardize Win 11 Pro & Acronis PE images for Koha (2024) endpoints."),
            ("Routine Audits:", "Log monthly PPAPP PC Audit Toolkit checks in MS ISO records."),
        ],
        "day09-cabling-security-audit.jpg",
        "BTM security audit & Cat6 continuity verification",
        "Benchmark: Koha Community (2024) & PPAPP (2023) Client Charter  |  Extends fleet life safely.",
        "9:40-11:35 | Detail Issue 2: Observed HDD slowness on legacy Dell/Acer PCs and disabled Windows Defender alerts during "
        "Week 2 BTM audits. Best practices: targeted ADATA SU650 SSD + RAM retrofits at a fraction of full-PC replacement cost, "
        "Acronis PE golden images for reliable Koha Community (2024) browser terminals, and monthly MS ISO-tracked PC Audit Toolkit "
        "checks to uphold PPAPP (2023) Client Charter KPIs.",
    )

    # SLIDE 13: ISSUE 3
    build_issue_slide(
        13,
        "Issue 3: Heritage Collection Wear vs. Remote Discovery",
        "Physical Handling Degradation & Location-Bound Access",
        [
            ("Fragile Holdings:", "Rare Penang books, BRG.02/5 clippings & 72 microfilm reels."),
            ("Wear & Tear:", "Repeated manual retrieval stresses fragile bindings and newsprint."),
            ("Access Barrier:", "Remote researchers outside Seberang Jaya cannot preview records."),
        ],
        "Planetary Scanning & WebOPAC Tag 856 Links",
        [
            ("Planetary Scan:", "Use Level 2 CopiBook overhead scanner under IFLA/OAIS standards."),
            ("OPAC Linking:", "Connect Dublin Core / MARC21 tag 856 surrogates inside Koha WebOPAC."),
            ("Copyright Tiers:", "Open remote access for public domain; intranet-only for clippings."),
        ],
        "day15-microfilm-copibook-archive.jpg",
        "CopiBook overhead scanner & 72-reel microfilm archive at HQ",
        "Benchmark: IFLA/OAIS Preservation & Library of Congress (2020) MARC21 Tag 856 linking.",
        "11:35-13:30 | Detail Issue 3: In Unit Rujukan, 72 microfilm reels, Berita Harian clippings, and rare Penang books face "
        "physical wear and limited remote visibility. Best practice: systematic CopiBook planetary scanning (preserving spines "
        "per IFLA/OAIS standards), MARC21 tag 856 linking (Library of Congress, 2020) in Koha WebOPAC, and copyright-compliant tiers.",
    )

    # SLIDE 14: ISSUE 4
    build_issue_slide(
        14,
        "Issue 4: Branch Discovery, Outreach Prep & Intern Boundaries",
        "Spatial Unfamiliarity, Manual Design Prep & Counter Limits",
        [
            ("Spatial Blindness:", "Remote families & PPKI teachers cannot preview branches beforehand."),
            ("Manual Prep Load:", "Staff rebuild recurring carnival visuals and guides from scratch."),
            ("Payment Friction:", "Counters risk confusion over intern cash/DuitNow QR prohibitions."),
        ],
        "360° Tour Portal, AI Toolkits & Day-1 Handbook",
        [
            ("Portal & Kiosks:", "Embed 422-node Virtual Tour on WebOPAC & touchscreens (IFLA access)."),
            ("Outreach Kits:", "Standardize reusable Google Gemini prompts & Pickatale guides."),
            ("Boundary Protocol:", "Issue Day-1 Intern Handbook separating Koha checks from cash handoff."),
        ],
        "day32-36-virtual-tour-branch-mapping.jpg",
        "Branch-wide 360° mapping across Bertam, Jawi, DTL & HQ",
        "Benchmark: IFLA Public Library Accessibility & PPAPP (2023) Governance  |  Zero-cost rollout.",
        "13:30-15:20 | Detail Issue 4: Three linked frontline gaps — patrons unable to preview branches, repetitive carnival "
        "design prep, and counter cash/DuitNow QR boundary friction. Best practices aligned with IFLA public library accessibility "
        "and PPAPP (2023) governance: link our 422-node Virtual Tour onto WebOPAC/touchscreens, package reusable Gemini/Pickatale kits, "
        "and issue a Day-1 Intern Handbook.",
    )

    # ------------------------------------------------------------------
    # SLIDE 15: RECOMMENDATIONS — PPAPP & UITM (10%)
    # ------------------------------------------------------------------
    s15 = prs.slides.add_slide(blank)
    add_metro_chrome(s15, "Actionable Recommendations for PPAPP & UiTM", "Conclusion & Recs (10%)", METRO_EMERALD, 15)

    add_tile(s15, 0.55, 1.30, 6.05, 5.52, METRO_WHITE, line_color=METRO_BORDER)
    add_tile(s15, 0.55, 1.30, 6.05, 0.54, METRO_COBALT)
    add_textbox(s15, 0.75, 1.34, 5.65, 0.46, "For Host Organization (PPAPP)", font_size=18, bold=True, color=METRO_WHITE, valign=MSO_ANCHOR.MIDDLE)

    ppapp_recs = [
        ("ZERO COST", METRO_EMERALD, "3. Publish 360° Tour & Outreach Kits", "Link Virtual Tour on WebOPAC + reuse Gemini/Pickatale templates."),
        ("POLICY", METRO_TEAL, "4. Day-1 Intern Orientation Handbook", "Clarify division contacts & strict cash/DuitNow QR limits."),
        ("LOW CAPEX", METRO_COBALT, "1. SSD/RAM Retrofits & PC Audits", "Upgrade remaining HDDs (240/480GB) + monthly audit logs."),
        ("MEDIUM CAPEX", METRO_ORANGE, "2. CopiBook Digitization Pipeline", "Scan fragile heritage files & link via WebOPAC tag 856."),
    ]
    y = 2.02
    for tag, tag_col, head, body in ppapp_recs:
        add_tile(s15, 0.75, y, 1.32, 0.96, tag_col)
        add_textbox(s15, 0.75, y, 1.32, 0.96, tag, font_size=11, bold=True, color=METRO_WHITE, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_tile(s15, 2.07, y, 4.33, 0.96, METRO_LIGHT, line_color=METRO_BORDER)
        add_textbox(s15, 2.20, y + 0.08, 4.10, 0.34, head, font_size=14, bold=True, color=METRO_DARK)
        add_textbox(s15, 2.20, y + 0.44, 4.10, 0.46, body, font_size=12, color=METRO_MUTED)
        y += 1.15

    add_tile(s15, 6.80, 1.30, 5.98, 5.52, METRO_WHITE, line_color=METRO_BORDER)
    add_tile(s15, 6.80, 1.30, 5.98, 0.54, METRO_TEAL)
    add_textbox(s15, 7.00, 1.34, 5.58, 0.46, "For UiTM (Faculty of Information Science)", font_size=18, bold=True, color=METRO_WHITE, valign=MSO_ANCHOR.MIDDLE)

    uitm_recs = [
        ("CURRICULUM", METRO_COBALT, "1. Pre-Deployment Koha & DDC Labs", "Hands-on MARC21, RDA & DDC 23rd ed. labs before Week 1."),
        ("STRUCTURE", METRO_INDIGO, "2. Extend Duration (8 → 10 Weeks)", "Avoid holiday crunches; deepen 6-division & project testing."),
        ("WELFARE", METRO_AMBER, "3. Regional Travel Stipends", "Support trainees rotating across mainland & island branches."),
        ("ADVISORY", METRO_EMERALD, "4. Digital Logbook Alignment", "Standardize digital templates & live mid-placement check-ins."),
    ]
    y = 2.02
    for tag, tag_col, head, body in uitm_recs:
        add_tile(s15, 7.00, y, 1.32, 0.96, tag_col)
        add_textbox(s15, 7.00, y, 1.32, 0.96, tag, font_size=11, bold=True, color=METRO_WHITE, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_tile(s15, 8.32, y, 4.26, 0.96, METRO_LIGHT, line_color=METRO_BORDER)
        add_textbox(s15, 8.45, y + 0.08, 4.02, 0.34, head, font_size=14, bold=True, color=METRO_DARK)
        add_textbox(s15, 8.45, y + 0.44, 4.02, 0.46, body, font_size=12, color=METRO_MUTED)
        y += 1.15

    set_notes(
        s15,
        "15:20-16:20 | Highlight prioritization clearly: PPAPP can execute the Virtual Tour WebOPAC embed, outreach kits, "
        "and Day-1 Intern Handbook immediately at zero extra budget, followed by SSD/RAM retrofits and CopiBook digitization. "
        "For UiTM CDIM144, pre-deployment Koha/DDC labs (Sinnasamy & Edzan, 2015), 10-week duration, and travel stipends "
        "strengthen student readiness."
    )

    # ------------------------------------------------------------------
    # SLIDE 16: CONCLUSION & REFLECTIONS (10%)
    # ------------------------------------------------------------------
    s16 = prs.slides.add_slide(blank)
    add_metro_chrome(s16, "Conclusion & Key Professional Reflections", "Conclusion & Recs (10%)", METRO_EMERALD, 16)

    add_tile(s16, 0.55, 1.30, 6.35, 5.50, METRO_WHITE, line_color=METRO_BORDER)
    add_tile(s16, 0.55, 1.30, 6.35, 0.54, METRO_EMERALD)
    add_textbox(s16, 0.75, 1.34, 5.95, 0.46, "Synthesizing Academic Discipline & Public Service", font_size=17, bold=True, color=METRO_WHITE, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(
        s16,
        0.75,
        2.00,
        5.95,
        4.65,
        [
            ("Holistic Perspective:", "Six-division rotation connected acquisition, IT, reference, outreach & mobile libraries."),
            ("Dual Standards Mastery:", "Bridged 18 years of academic LCC (PTAR) with public DDC 23rd ed. & community access."),
            ("Lasting Digital Value:", "Delivered a 422-node 360° Virtual Tour owned and maintained by BTM via GitHub."),
            ("Gratitude:", "Heartfelt thanks to Puan Norlina, Cik Norma, PPAPP mentors, Dr. Noryana & teammates."),
        ],
        font_size=15,
        lead_color=METRO_EMERALD,
        space_after=16,
    )

    add_picture_tile(
        s16,
        "day38-cenderahati-btm-farewell.jpg",
        7.12,
        1.30,
        5.66,
        5.50,
        caption="Day 38 Live Presentation & GitHub Handover with Encik Syariful Nahar & BTM",
        tile_bg=METRO_EMERALD,
    )
    set_notes(
        s16,
        "16:20-17:00 | Close with authentic reflection: stepping beyond the university library after 18 years proved that "
        "technical standards, IT readiness, and empathetic outreach together serve Penang's communities. Emphasize the "
        "lasting open-source handover to BTM and thank both PPAPP and UiTM supervisors."
    )

    # ------------------------------------------------------------------
    # SLIDE 17: THANK YOU & Q&A (20%)
    # ------------------------------------------------------------------
    s17 = prs.slides.add_slide(blank)
    set_slide_bg(s17, METRO_BLACK)
    add_tile(s17, 0, 0, 0.22, 7.5, METRO_AMBER)
    add_tile(s17, 0.22, 0, 0.08, 7.5, METRO_CYAN)

    add_textbox(
        s17,
        0.80,
        1.15,
        7.8,
        1.25,
        "Thank You.\nQuestions & Discussion",
        font_size=42,
        bold=True,
        color=METRO_WHITE,
    )
    add_textbox(
        s17,
        0.80,
        2.65,
        7.8,
        0.90,
        "Muhamad Nasrul Bin Hussain  |  2024620964  |  KCDIM1445E\nDiploma in Library Informatics, UiTM Cawangan Kedah",
        font_size=17,
        color=METRO_CYAN,
    )
    add_tile(s17, 0.80, 3.85, 7.65, 2.40, METRO_DARK)
    add_tile(s17, 0.80, 3.85, 0.14, 2.40, METRO_AMBER)
    add_bullets(
        s17,
        1.10,
        4.04,
        7.20,
        2.05,
        [
            ("Live Project URL:", "https://aplikasi-perpustakaan.github.io/PPAPP-360-Virtual-Tour/"),
            ("Coverage:", "422 Interactive Nodes  |  594 Markers  |  7 PPAPP Locations"),
            ("Open for Q&A:", "Ready to discuss Issues, Best Practices, Koha/DDC & Virtual Tour Architecture"),
        ],
        font_size=14,
        lead_color=METRO_AMBER,
        body_color=METRO_WHITE,
        space_after=12,
    )

    add_picture_tile(
        s17,
        "ppapp_virtual_tour_qr.png",
        9.15,
        1.55,
        3.40,
        3.85,
        caption="Scan to Launch Live 360° Virtual Tour",
        tile_bg=METRO_COBALT,
    )

    set_notes(
        s17,
        "17:00+ | Thank the panel warmly and invite questions. Refer to presentation/IML310-QA-Defense-Guide.md for "
        "3-step structured answers (Direct Answer -> PPAPP Evidence -> Best-Practice Rationale). You can also offer to "
        "demonstrate the live 360-degree Virtual Tour via the QR code or URL if time permits."
    )

    OUTPUT_PPTX.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(OUTPUT_PPTX))
    print(f"Saved {len(prs.slides)} Metro UI slides to {OUTPUT_PPTX}")


if __name__ == "__main__":
    build_deck()
