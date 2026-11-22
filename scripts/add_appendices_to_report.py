import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import win32com.client
from pathlib import Path
import shutil
import time
import subprocess

REPO_ROOT = Path(__file__).resolve().parent.parent
docx_path = REPO_ROOT / 'report' / 'IML310-INTERN-REPORT.docx'

doc = docx.Document(docx_path)

# Helper function to add a heading with page break
def add_p(text, style='Normal', bold=False, italic=False, space_after=10, space_before=0, align=WD_ALIGN_PARAGRAPH.JUSTIFY):
    p = doc.add_paragraph(style=style)
    p.alignment = align
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.5
    if text:
        r = p.add_run(text)
        r.font.name = 'Arial'
        r.font.size = Pt(11)
        r.bold = bold
        r.italic = italic
    return p

# 1. Page Break before Appendices
doc.add_page_break()

# 2. Main Appendices Heading
h_app = doc.add_paragraph('APPENDICES', style='Heading 1')
h_app.paragraph_format.space_before = Pt(12)
h_app.paragraph_format.space_after = Pt(12)

add_p(
    'This section contains official letters, technical record samples, activity evidence and project summaries that support the eight-week industrial training report at Penang Public Library Corporation (PPAPP).'
)

# ==============================================================================
# APPENDIX A
# ==============================================================================
doc.add_page_break()
h_a = doc.add_paragraph('Appendix A: Official Placement and Acceptance Letters', style='Heading 2')
h_a.paragraph_format.space_before = Pt(12)
h_a.paragraph_format.space_after = Pt(8)

add_p(
    'Appendix A includes the official university letters and government library documents that approved my practical training attachment at PPAPP from 27 July 2026 until 18 September 2026.'
)

# Table for Appendix A
tbl_a = doc.add_table(rows=4, cols=3)
tbl_a.style = 'Table Grid'
tbl_a.alignment = WD_TABLE_ALIGNMENT.CENTER
headers_a = ['Document Name', 'Issuing Authority', 'Official Purpose']
widths_a = [Inches(2.5), Inches(2.0), Inches(2.2)]

for c_idx, h_text in enumerate(headers_a):
    cell = tbl_a.rows[0].cells[c_idx]
    cell.width = widths_a[c_idx]
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run(h_text)
    r.bold = True
    r.font.name = 'Arial'
    r.font.size = Pt(10)

docs_a = [
    ('Surat Permohonan Latihan Industri (UiTM/KCD/IM144/IML310)', 'UiTM Faculty of Information Science', 'Official university request asking PPAPP to accept trainee for eight weeks of practical training.'),
    ('Surat Penerimaan dan Penempatan Pelajar', 'PPAPP Human Resource Division', 'Official government letter confirming trainee acceptance and assignment to headquarters in Seberang Jaya.'),
    ('Student Letter of Undertaking (Surat Aku Janji)', 'Muhamad Nasrul Bin Hussain', 'Signed student pledge agreeing to follow all library safety rules, working hours and confidentiality guidelines.')
]

for r_idx, (d_name, auth, purp) in enumerate(docs_a):
    row = tbl_a.rows[r_idx + 1]
    for c_idx, val in enumerate([d_name, auth, purp]):
        cell = row.cells[c_idx]
        cell.width = widths_a[c_idx]
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        r = p.add_run(val)
        r.font.name = 'Arial'
        r.font.size = Pt(9.5)
        if c_idx == 0:
            r.bold = True

add_p('')

# ==============================================================================
# APPENDIX B (PLACEHOLDER)
# ==============================================================================
doc.add_page_break()
h_b = doc.add_paragraph('Appendix B: Weekly Industrial Training Logbook Records', style='Heading 2')
h_b.paragraph_format.space_before = Pt(12)
h_b.paragraph_format.space_after = Pt(8)

add_p(
    'This section represents the official eight-week daily logbook sheets containing forty daily entries and eight weekly supervisor reviews.'
)

# Placeholder Box
tbl_b = doc.add_table(rows=1, cols=1)
tbl_b.style = 'Table Grid'
tbl_b.alignment = WD_TABLE_ALIGNMENT.CENTER
cell_b = tbl_b.rows[0].cells[0]
cell_b.width = Inches(6.7)
p_box = cell_b.paragraphs[0]
p_box.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_box.paragraph_format.space_before = Pt(18)
p_box.paragraph_format.space_after = Pt(18)
r_box = p_box.add_run(
    '[ PLACEHOLDER FOR VERIFIED WEEKLY LOGBOOK SHEETS ]\n\n'
    'The complete 40-day handwritten and digitally verified daily log sheets, signed weekly by host supervisor '
    'Puan Norma binti Abdullah @ Omar and verified by Faculty Supervisor Dr. Noryana binti Ahmad Khusaini, '
    'are bound in the accompanying official IML310 Practical Training Log Book and will be appended upon final hardcopy submission.'
)
r_box.font.name = 'Arial'
r_box.font.size = Pt(10.5)
r_box.italic = True
r_box.bold = True

add_p('')

# ==============================================================================
# APPENDIX C
# ==============================================================================
doc.add_page_break()
h_c = doc.add_paragraph('Appendix C: Sample MARC21 Bibliographic and Holdings Records in Koha ILS', style='Heading 2')
h_c.paragraph_format.space_before = Pt(12)
h_c.paragraph_format.space_after = Pt(8)

add_p(
    'During Week 1 in the Technical Room, I cataloged newly acquired books into the Koha library system. '
    'Below are the five primary book titles cataloged across seventy-six physical item copies, followed by the standard MARC21 tag layout used.'
)

# Table of Cataloged Books
tbl_c1 = doc.add_table(rows=6, cols=5)
tbl_c1.style = 'Table Grid'
tbl_c1.alignment = WD_TABLE_ALIGNMENT.CENTER
headers_c1 = ['No.', 'Book Title', 'Author', 'DDC Call No.', 'Copies']
widths_c1 = [Inches(0.6), Inches(2.6), Inches(1.8), Inches(1.1), Inches(0.6)]

for c_idx, h_text in enumerate(headers_c1):
    cell = tbl_c1.rows[0].cells[c_idx]
    cell.width = widths_c1[c_idx]
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx in [0, 4] else WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run(h_text)
    r.bold = True
    r.font.name = 'Arial'
    r.font.size = Pt(10)

books_c = [
    ('1', '101 Tentang Bangsa Melayu', 'Izzuddin Al Jitrawiy', '305.89923 IZZ', '31'),
    ('2', 'Bad Badger: A Love Story', 'Maryrose Wood', 'K WOO', '6'),
    ('3', 'Guru Teknikal Berkualiti', 'Nur Shahirah Sini Mohd et al.', '607.1 NUR', '9'),
    ('4', 'Penubuhan Kerajaan di Malaysia', 'Muhammad Fathi Yusof', '320.09595 MUH', '18'),
    ('5', 'Topeng Berdarah', 'Saidee Nor Azam', 'F SAI', '12')
]

for r_idx, b_data in enumerate(books_c):
    row = tbl_c1.rows[r_idx + 1]
    for c_idx, val in enumerate(b_data):
        cell = row.cells[c_idx]
        cell.width = widths_c1[c_idx]
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx in [0, 4] else WD_ALIGN_PARAGRAPH.LEFT
        r = p.add_run(val)
        r.font.name = 'Arial'
        r.font.size = Pt(9.5)
        if c_idx == 1:
            r.bold = True

add_p('')
add_p('Standard MARC21 Fields Used in PPAPP Koha Cataloguing Module:', bold=True)

# Table of MARC21 Tags
tbl_c2 = doc.add_table(rows=12, cols=3)
tbl_c2.style = 'Table Grid'
tbl_c2.alignment = WD_TABLE_ALIGNMENT.CENTER
headers_c2 = ['MARC Tag', 'Field Name in Koha', 'Purpose & Example in Library Catalog']
widths_c2 = [Inches(1.1), Inches(2.2), Inches(3.4)]

for c_idx, h_text in enumerate(headers_c2):
    cell = tbl_c2.rows[0].cells[c_idx]
    cell.width = widths_c2[c_idx]
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run(h_text)
    r.bold = True
    r.font.name = 'Arial'
    r.font.size = Pt(10)

marc_tags = [
    ('020', 'ISBN Number', 'Records the 13-digit barcode number printed on book back covers (e.g. 978-967-12345-6-7).'),
    ('040', 'Cataloguing Source', 'Identifies the creating library agency code (e.g. PPAPP).'),
    ('082', 'Dewey Decimal Number', 'Records the DDC classification call number (e.g. 305.89923 for Malay culture).'),
    ('100', 'Author Name', 'Records the primary creator name in inverted format ($a Lastname, Firstname).'),
    ('245', 'Title & Responsibility', 'Records book title ($a), subtitle ($b) and author credit statement ($c).'),
    ('264', 'Publication Details', 'Records place of publishing ($a), publisher house ($b) and year printed ($c).'),
    ('300', 'Physical Description', 'Records total page count ($a), illustrations ($b) and book height in cm ($c).'),
    ('336-338', 'RDA Content & Carrier', 'Defines modern RDA media formats (text, unmediated, volume).'),
    ('650', 'Subject Headings', 'Standardized topical index words from Sears and LCSH lists for easy OPAC search.'),
    ('942', 'Koha Item Category', 'Controls Koha item circulation rules ($c BK for general circulating books).'),
    ('952', 'Item Holdings Record', 'Records individual branch code ($a, $b), call number ($o) and barcode ($p).')
]

for r_idx, (tag, fname, desc) in enumerate(marc_tags):
    row = tbl_c2.rows[r_idx + 1]
    for c_idx, val in enumerate([tag, fname, desc]):
        cell = row.cells[c_idx]
        cell.width = widths_c2[c_idx]
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        r = p.add_run(val)
        r.font.name = 'Arial'
        r.font.size = Pt(9.5)
        if c_idx == 0:
            r.bold = True

add_p('')

# ==============================================================================
# APPENDIX D
# ==============================================================================
doc.add_page_break()
h_d = doc.add_paragraph('Appendix D: Photographic Documentation of Technical and Community Activities', style='Heading 2')
h_d.paragraph_format.space_before = Pt(12)
h_d.paragraph_format.space_after = Pt(8)

add_p(
    'This appendix summarizes the photographic evidence captured across the eight-week rotation demonstrating hands-on operational work in library IT, circulation, branch visits and community outreach.'
)

tbl_d = doc.add_table(rows=7, cols=3)
tbl_d.style = 'Table Grid'
tbl_d.alignment = WD_TABLE_ALIGNMENT.CENTER
headers_d = ['Activity Domain', 'Tasks Documented in Photos', 'Key Skills Demonstrated']
widths_d = [Inches(1.8), Inches(2.6), Inches(2.3)]

for c_idx, h_text in enumerate(headers_d):
    cell = tbl_d.rows[0].cells[c_idx]
    cell.width = widths_d[c_idx]
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run(h_text)
    r.bold = True
    r.font.name = 'Arial'
    r.font.size = Pt(10)

photos_d = [
    ('Week 1: Cataloguing', 'Koha ILS catalog entry screens, book property stamping, spine sticker placement and polypropylene book covering.', 'Accurate bibliographic data entry, physical preservation and RFID tag application.'),
    ('Week 2: IT Hardware', 'Desktop PC chassis opening, dust cleaning, RAM memory upgrades, power supply testing and disk cloning.', 'Computer diagnostic troubleshooting, hardware maintenance and UEFI backup imaging.'),
    ('Week 2: Networking', 'TIA/EIA-568B colour sequence wire arrangement, RJ45 modular jack crimping and LAN cable tester verification.', 'Structured network cabling, cable assembly and physical LAN troubleshooting.'),
    ('Week 3: Front Desk', 'Patron registration counter, barcode scanning with hand-held laser scanners, borrower card printing and fine handling.', 'Courteous customer care, patron advisory and automated circulation operations.'),
    ('Week 4: Branch Network', 'Branch visits to Penanti and Bertam libraries, delivery crates inspection, shelf-reading and mobile library van setup.', 'Multi-branch logistics, rural library support and mobile outreach services.'),
    ('Week 6: Merdeka Exhibit', 'Assembly of Merdeka National Day historical photo panels, exhibition poster mounting and storytelling assistance for pupils.', 'Display curation, community literacy engagement and public event coordination.')
]

for r_idx, (domain, tasks, skills) in enumerate(photos_d):
    row = tbl_d.rows[r_idx + 1]
    for c_idx, val in enumerate([domain, tasks, skills]):
        cell = row.cells[c_idx]
        cell.width = widths_d[c_idx]
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        r = p.add_run(val)
        r.font.name = 'Arial'
        r.font.size = Pt(9.5)
        if c_idx == 0:
            r.bold = True

add_p('')

# ==============================================================================
# APPENDIX E
# ==============================================================================
doc.add_page_break()
h_e = doc.add_paragraph('Appendix E: Project Portfolio: PPAPP Branch Network 360-Degree Virtual Tour', style='Heading 2')
h_e.paragraph_format.space_before = Pt(12)
h_e.paragraph_format.space_after = Pt(8)

add_p(
    'In Weeks 7 and 8, I planned and produced an interactive 360-degree virtual tour prototype for PPAPP branches. '
    'This project allows children, families, students and researchers to walk through library rooms online from their mobile phones or computers before visiting in person.'
)

tbl_e = doc.add_table(rows=6, cols=2)
tbl_e.style = 'Table Grid'
tbl_e.alignment = WD_TABLE_ALIGNMENT.CENTER
headers_e = ['Project Element', 'Technical Description and Workflow']
widths_e = [Inches(2.2), Inches(4.5)]

for c_idx, h_text in enumerate(headers_e):
    cell = tbl_e.rows[0].cells[c_idx]
    cell.width = widths_e[c_idx]
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run(h_text)
    r.bold = True
    r.font.name = 'Arial'
    r.font.size = Pt(10)

specs_e = [
    ('Primary Objective', 'Create an engaging online virtual exploration tool so patrons can preview branch reading rooms, children sections and study spaces.'),
    ('Equipment Used', 'Dual-lens 360-degree panoramic camera, eye-level tripod mount, smartphone remote trigger and micro-SD high-speed storage.'),
    ('Software Workflow', 'Equirectangular panoramic photo stitching, exposure balancing, HTML5 interactive hotspot authoring and WebVR viewer embedding.'),
    ('Key Scenes Captured', 'Main Entrance Foyer, Customer Service Lending Desk, Children Discovery Room, Cyber Cafe PC Lab, Malaysiana Local History Archive and Study Hall.'),
    ('Final Handover Deliverable', 'Packaged web bundle containing HTML, JavaScript assets, equirectangular 360 images, interactive hotspots and QR code poster for branch promotion.')
]

for r_idx, (elem, desc) in enumerate(specs_e):
    row = tbl_e.rows[r_idx + 1]
    for c_idx, val in enumerate([elem, desc]):
        cell = row.cells[c_idx]
        cell.width = widths_e[c_idx]
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        r = p.add_run(val)
        r.font.name = 'Arial'
        r.font.size = Pt(9.5)
        if c_idx == 0:
            r.bold = True

add_p('')

doc.save(str(docx_path))
print('Saved Word document with complete Appendices!')

# Update Word fields & TOC via Word COM (NO PDF CREATION!)
subprocess.run(['taskkill', '/F', '/IM', 'WINWORD.EXE'], capture_output=True)
time.sleep(0.5)

word = win32com.client.Dispatch('Word.Application')
word.Visible = False
word.DisplayAlerts = 0
try:
    d = word.Documents.Open(str(docx_path.resolve()))
    for field in d.Fields:
        field.Update()
    for toc in d.TablesOfContents:
        toc.Update()
    d.Save()
    d.Close(False)
    print('Word COM updated TOC and saved docx successfully.')
finally:
    word.Quit()

# Synchronize docx across docs/ and report/output/
shutil.copy2(docx_path, REPO_ROOT / 'docs' / 'IML310-INTERN-REPORT.docx')
shutil.copy2(docx_path, REPO_ROOT / 'report' / 'output' / 'IML310-INTERN-REPORT.docx')
print('Synchronized updated docx files to docs/ and report/output/')
