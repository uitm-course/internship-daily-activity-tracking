import re
import docx
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import win32com.client
from pathlib import Path
import subprocess
import time
import shutil

REPO_ROOT = Path(__file__).resolve().parent.parent
docx_path = REPO_ROOT / 'report' / 'IML310-INTERN-REPORT.docx'

subprocess.run(['taskkill', '/F', '/IM', 'WINWORD.EXE'], capture_output=True)
time.sleep(0.5)

doc = docx.Document(docx_path)

def set_seq_caption(paragraph, label: str, title: str, seq_num: int):
    # Clear all children of paragraph
    p_elem = paragraph._element
    for child in list(p_elem):
        if child.tag != qn('w:pPr'):
            p_elem.remove(child)
            
    # Add label: "Figure " or "Table "
    r_label = OxmlElement('w:r')
    t_label = OxmlElement('w:t')
    t_label.set(qn('xml:space'), 'preserve')
    t_label.text = f"{label} "
    r_label.append(t_label)
    p_elem.append(r_label)
    
    # Add SEQ field: SEQ <label> \* ARABIC
    r_b = OxmlElement('w:r')
    f_b = OxmlElement('w:fldChar')
    f_b.set(qn('w:fldCharType'), 'begin')
    r_b.append(f_b)
    p_elem.append(r_b)
    
    r_i = OxmlElement('w:r')
    instr = OxmlElement('w:instrText')
    instr.set(qn('xml:space'), 'preserve')
    instr.text = f" SEQ {label} \\* ARABIC "
    r_i.append(instr)
    p_elem.append(r_i)
    
    r_s = OxmlElement('w:r')
    f_s = OxmlElement('w:fldChar')
    f_s.set(qn('w:fldCharType'), 'separate')
    r_s.append(f_s)
    p_elem.append(r_s)
    
    r_t = OxmlElement('w:r')
    t_val = OxmlElement('w:t')
    t_val.text = str(seq_num)
    r_t.append(t_val)
    p_elem.append(r_t)
    
    r_e = OxmlElement('w:r')
    f_e = OxmlElement('w:fldChar')
    f_e.set(qn('w:fldCharType'), 'end')
    r_e.append(f_e)
    p_elem.append(r_e)
    
    # Add colon and title
    r_title = OxmlElement('w:r')
    t_title = OxmlElement('w:t')
    t_title.text = f": {title}"
    r_title.append(t_title)
    p_elem.append(r_title)

# Clean titles map
figure_titles = [
    "Official Placement and Reporting for Duty at PPAPP Headquarters",
    "PPAPP Official Vision and Mission Charter (2030 Vision)",
    "PPAPP Official Client Charter (Piagam Pelanggan)",
    "PPAPP Quality Policy and Objectives (Dasar & Objektif Kualiti)",
    "Official Organizational Chart of PPAPP (Reconstructed High-Resolution Chart)",
    "Approved Eight-Week Departmental Rotational Schedule",
    "Koha ILS Bibliographic Cataloguing Interface (MARC21 Record Entry)",
    "Holdings Creation, Barcode Affixing and Branch Allocation Preparation",
    "Physical End-Processing: Property Stamping, RFID Tag Integration and Spine Labelling",
    "Internal PC Hardware Diagnostics and Power Supply Unit (PSU) Replacement",
    "System Audit and UEFI Image Deployment at Circulation Counter Workstations",
    "Koha ILS Self-Checkout Terminals and Patron Service Advisory Desk",
    "Branch Network Deployment and Facility Assessment at PPAPP @ Rumah Buku Seberang Jaya",
    "PPAPP Community Outreach and Reading Carnival Booth at SK Macang Bubok",
    "Reference Information Showcase: Microfilm Services and Special Collections Advisory",
    "Official PPAPP Merdeka Day Exhibition Pavilion and Community Engagement Counter",
    "Interactive 360-Degree Panoramic Mapping and Tripod Staging Session at PPAPP Branch",
    "Promotional Virtual Tour Access Card and Interactive QR Code Portal"
]

table_titles = [
    "PPAPP Corporate Information Summary",
    "PPAPP Official Quality Policy and Service Standards",
    "PPAPP Branch Library Network",
    "Key PPAPP Supervisory and Mentoring Personnel",
    "Eight-Week Industrial Training Rotational Schedule",
    "Technical and Professional Competencies Acquired",
    "Comparative Operational Matrix: Academic vs. Public Library"
]

fig_count = 0
tab_count = 0

for p in doc.paragraphs:
    if p.style.name == 'DP Caption':
        txt = p.text.strip()
        if 'Figure' in txt:
            if fig_count < len(figure_titles):
                title = figure_titles[fig_count]
            else:
                title = txt.split(':', 1)[1].strip() if ':' in txt else txt
            fig_count += 1
            set_seq_caption(p, 'Figure', title, fig_count)
            print(f"Updated Figure caption {fig_count}: {title}")
        elif 'Table' in txt:
            if tab_count < len(table_titles):
                title = table_titles[tab_count]
            else:
                title = txt.split(':', 1)[1].strip() if ':' in txt else txt
            tab_count += 1
            set_seq_caption(p, 'Table', title, tab_count)
            print(f"Updated Table caption {tab_count}: {title}")

# Now ensure fields under TABLE OF FIGURES and LIST OF TABLES
def set_toc_field(paragraph, instruction: str):
    p_elem = paragraph._element
    for child in list(p_elem):
        if child.tag != qn('w:pPr'):
            p_elem.remove(child)
            
    r_b = OxmlElement('w:r')
    f_b = OxmlElement('w:fldChar')
    f_b.set(qn('w:fldCharType'), 'begin')
    r_b.append(f_b)
    p_elem.append(r_b)
    
    r_i = OxmlElement('w:r')
    instr = OxmlElement('w:instrText')
    instr.set(qn('xml:space'), 'preserve')
    instr.text = f" {instruction} "
    r_i.append(instr)
    p_elem.append(r_i)
    
    r_s = OxmlElement('w:r')
    f_s = OxmlElement('w:fldChar')
    f_s.set(qn('w:fldCharType'), 'separate')
    r_s.append(f_s)
    p_elem.append(r_s)
    
    r_t = OxmlElement('w:r')
    t_val = OxmlElement('w:t')
    t_val.text = "Loading..."
    r_t.append(t_val)
    p_elem.append(r_t)
    
    r_e = OxmlElement('w:r')
    f_e = OxmlElement('w:fldChar')
    f_e.set(qn('w:fldCharType'), 'end')
    r_e.append(f_e)
    p_elem.append(r_e)

# Find TABLE OF FIGURES and LIST OF TABLES paragraphs
p_tof_idx = None
p_lot_idx = None
for i, p in enumerate(doc.paragraphs):
    if p.text.strip() == 'TABLE OF FIGURES' and p.style.name == 'DP Preliminary Heading':
        p_tof_idx = i
    elif p.text.strip() == 'LIST OF TABLES' and p.style.name == 'DP Preliminary Heading':
        p_lot_idx = i

print(f"TABLE OF FIGURES at {p_tof_idx}, LIST OF TABLES at {p_lot_idx}")

# Set field under TABLE OF FIGURES
p_tof_field = doc.paragraphs[p_tof_idx + 1]
set_toc_field(p_tof_field, 'TOC \\h \\z \\c "Figure"')

# For LIST OF TABLES, check if next paragraph is LIST OF ABBREVIATIONS
p_after_lot = doc.paragraphs[p_lot_idx + 1]
if p_after_lot.text.strip() == 'LIST OF ABBREVIATIONS':
    # Insert new paragraph before LIST OF ABBREVIATIONS
    p_lot_field = p_after_lot.insert_paragraph_before('', style='Normal')
    set_toc_field(p_lot_field, 'TOC \\h \\z \\c "Table"')
    print("Inserted new field paragraph for LIST OF TABLES.")
else:
    set_toc_field(p_after_lot, 'TOC \\h \\z \\c "Table"')
    print("Updated existing field paragraph for LIST OF TABLES.")

doc.save(str(docx_path))
print("Saved docx with corrected captions and TOF/LOT fields.")

# Open in Word COM, update fields, save docx (NO PDF!)
subprocess.run(['taskkill', '/F', '/IM', 'WINWORD.EXE'], capture_output=True)
time.sleep(0.5)

word = win32com.client.Dispatch('Word.Application')
word.Visible = False
word.DisplayAlerts = 0

try:
    d = word.Documents.Open(str(docx_path.resolve()))
    for f in d.Fields:
        f.Update()
    for tof in d.TablesOfFigures:
        tof.Update()
    for toc in d.TablesOfContents:
        toc.Update()
    d.Save()
    print("\n--- Word COM TOF / LOT Results ---")
    print(f"TablesOfFigures count in Word: {d.TablesOfFigures.Count}")
    for idx in range(1, d.TablesOfFigures.Count + 1):
        tof_item = d.TablesOfFigures.Item(idx)
        print(f"TOF {idx} ({tof_item.Caption}):\n{tof_item.Range.Text}")
    d.Close(False)
finally:
    word.Quit()

# Synchronize docx across report/output/
shutil.copy2(docx_path, REPO_ROOT / 'report' / 'output' / 'IML310-INTERN-REPORT.docx')
print("Synchronized docx files to report/output/.")
