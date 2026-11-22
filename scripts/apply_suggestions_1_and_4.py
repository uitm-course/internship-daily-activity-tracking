import docx
from docx.shared import Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from pathlib import Path
import win32com.client
import shutil
import sys

sys.stdout.reconfigure(line_buffering=True)

docs_path = Path('docs/IML310-INTERN-REPORT.docx').resolve()
print("1. Loading docs/IML310-INTERN-REPORT.docx...", flush=True)
doc = docx.Document(docs_path)

def set_run_arial_11(r):
    rPr = r._r.get_or_add_rPr()
    rFonts_list = rPr.xpath('./w:rFonts')
    if not rFonts_list:
        rf = OxmlElement('w:rFonts')
        rPr.append(rf)
    else:
        rf = rFonts_list[0]
    rf.set(qn('w:ascii'), 'Arial')
    rf.set(qn('w:hAnsi'), 'Arial')
    rf.set(qn('w:cs'), 'Arial')
    
    sz_list = rPr.xpath('./w:sz')
    if not sz_list:
        sz = OxmlElement('w:sz')
        rPr.append(sz)
    else:
        sz = sz_list[0]
    sz.set(qn('w:val'), '22')
    
    szCs_list = rPr.xpath('./w:szCs')
    if not szCs_list:
        szCs = OxmlElement('w:szCs')
        rPr.append(szCs)
    else:
        szCs = szCs_list[0]
    szCs.set(qn('w:val'), '22')

def set_para_arial_11(p):
    pPr = p._p.get_or_add_pPr()
    rPr_list = pPr.xpath('./w:rPr')
    if not rPr_list:
        rPr = OxmlElement('w:rPr')
        pPr.append(rPr)
    else:
        rPr = rPr_list[0]
        
    rFonts_list = rPr.xpath('./w:rFonts')
    if not rFonts_list:
        rf = OxmlElement('w:rFonts')
        rPr.append(rf)
    else:
        rf = rFonts_list[0]
    rf.set(qn('w:ascii'), 'Arial')
    rf.set(qn('w:hAnsi'), 'Arial')
    rf.set(qn('w:cs'), 'Arial')
    
    sz_list = rPr.xpath('./w:sz')
    if not sz_list:
        sz = OxmlElement('w:sz')
        rPr.append(sz)
    else:
        sz = sz_list[0]
    sz.set(qn('w:val'), '22')

# -------------------------------------------------------------
# Part 4: Update Table 4 (Supervisory Team & Mentors)
# -------------------------------------------------------------
print("2. Updating Table 4 with verified official designations...", flush=True)
t4 = doc.tables[4]

table_4_data = [
    ("Name", "Official Designation & Department", "Supervisory & Mentoring Role"),
    ("Puan Norlina binti Hj. Ahmad", "Pengarah (Director), Gred S12, Pejabat Pengarah", "Head of Host Organization (PPAPP)"),
    ("Puan Norma binti Abdullah @ Omar", "Pustakawan, Gred S9, Bahagian Khidmat Pengurusan", "Overall Host Supervisor (Pembimbing Industri) & UiTM Liaison"),
    ("Puan Hasliza binti Abd Majid", "Pembantu Pustakawan, Gred S3 (TBK2), Unit Pendokumentasian Dan Teknikal", "Divisional Mentor for Koha Cataloguing, MARC21 & DDC"),
    ("Encik Parmeswaran A/L Balasubramaniam", "Pembantu Pustakawan, Gred S1, Unit Pendokumentasian Dan Teknikal", "Supervisor for Physical End-Processing, Stamping & RFID Tagging"),
    ("Puan Asmah binti Ahmad", "Penolong Pegawai Teknologi Maklumat, Gred FA6 (TBK1), Bahagian Teknologi Maklumat", "Supervisor for PC Diagnostics, Cabling, Network & Koha Server"),
    ("Encik Mohd Hafizal bin Khalid", "Pembantu Pustakawan, Gred S1, Bahagian Teknologi Maklumat", "Mentor for Koha Systems Administration, Backups & Digital Services"),
    ("Puan Hajar binti Zakaria", "Pembantu Pustakawan, Gred S1, Bahagian Rangkaian Perpustakaan (SPU)", "Mentor for Regional Branch Operations & Community Outreach"),
    ("Dr. Noryana binti Ahmad Khusaini", "Penyelia Fakulti (Faculty Supervisor), KPPIM UiTM Cawangan Kedah", "Academic Mentoring, Progress Verification & Report Evaluation"),
    ("Puan Anis Faradella binti Abdul Malik", "Koordinator Latihan Industri (Faculty Coordinator), KPPIM UiTM Cawangan Kedah", "Faculty Placement Governance & Coursework Moderation")
]

# Adjust row count
while len(t4.rows) < len(table_4_data):
    t4.add_row()
while len(t4.rows) > len(table_4_data):
    t4._tbl.remove(t4.rows[-1]._tr)

for r_idx, row_values in enumerate(table_4_data):
    row = t4.rows[r_idx]
    for c_idx, val in enumerate(row_values):
        cell = row.cells[c_idx]
        cell.text = val
        p = cell.paragraphs[0]
        set_para_arial_11(p)
        for r in p.runs:
            set_run_arial_11(r)
            if r_idx == 0 or c_idx == 0:
                r.bold = True

print(f"   Table 4 updated to {len(t4.rows)} verified rows in Arial 11 pt.", flush=True)

# -------------------------------------------------------------
# Part 1: Insert QR Code into Section 3.9 and Appendix E
# -------------------------------------------------------------
print("3. Inserting 360° Virtual Tour QR Code into Section 3.9...", flush=True)
card_path = Path('report/assets/ppapp_virtual_tour_card.png').resolve()

# Find P313 (Section 3.9.2 Tour Assembly paragraph)
target_p_idx = None
for i, p in enumerate(doc.paragraphs):
    if "On my last week, I showed the finished virtual tour to Puan Norma" in p.text:
        target_p_idx = i
        break

if target_p_idx is not None:
    p_tour = doc.paragraphs[target_p_idx]
    
    # Check if image already added
    next_p = doc.paragraphs[target_p_idx + 1] if target_p_idx + 1 < len(doc.paragraphs) else None
    if next_p and not next_p.text.startswith("Figure"):
        # Insert image paragraph after p_tour
        p_img = p_tour.insert_paragraph_before('')
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = docx.shared.Pt(12)
        p_img.paragraph_format.space_after = docx.shared.Pt(6)
        run_img = p_img.add_run()
        run_img.add_picture(str(card_path), width=Inches(3.4))
        
        # Insert Caption paragraph
        p_cap = p_tour.insert_paragraph_before('', style='DP Caption')
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_after = docx.shared.Pt(14)
        
        # Caption with SEQ field: Figure { SEQ Figure \* ARABIC }: Title
        p_elem = p_cap._element
        r_lbl = OxmlElement('w:r')
        t_lbl = OxmlElement('w:t')
        t_lbl.set(qn('xml:space'), 'preserve')
        t_lbl.text = "Figure "
        r_lbl.append(t_lbl)
        p_elem.append(r_lbl)
        
        r_b = OxmlElement('w:r')
        f_b = OxmlElement('w:fldChar')
        f_b.set(qn('w:fldCharType'), 'begin')
        r_b.append(f_b)
        p_elem.append(r_b)
        
        r_i = OxmlElement('w:r')
        instr = OxmlElement('w:instrText')
        instr.set(qn('xml:space'), 'preserve')
        instr.text = " SEQ Figure \\* ARABIC "
        r_i.append(instr)
        p_elem.append(r_i)
        
        r_s = OxmlElement('w:r')
        f_s = OxmlElement('w:fldChar')
        f_s.set(qn('w:fldCharType'), 'separate')
        r_s.append(f_s)
        p_elem.append(r_s)
        
        r_t = OxmlElement('w:r')
        t_val = OxmlElement('w:t')
        t_val.text = "8"
        r_t.append(t_val)
        p_elem.append(r_t)
        
        r_e = OxmlElement('w:r')
        f_e = OxmlElement('w:fldChar')
        f_e.set(qn('w:fldCharType'), 'end')
        r_e.append(f_e)
        p_elem.append(r_e)
        
        r_title = OxmlElement('w:r')
        t_title = OxmlElement('w:t')
        t_title.text = ": Interactive QR Code Access to PPAPP 360° Virtual Tour Prototype"
        r_title.append(t_title)
        p_elem.append(r_title)
        
        print("   Inserted Figure 8 (QR Code Card) and Caption into Section 3.9.2.", flush=True)

# Also check Appendix E
print("4. Inserting QR Code Card into Appendix E...", flush=True)
p_app_e_idx = None
for i, p in enumerate(doc.paragraphs):
    if p.text.strip().startswith("Appendix E: Project Portfolio"):
        p_app_e_idx = i
        break

if p_app_e_idx is not None:
    # Add below Table 13
    p_last = doc.paragraphs[-1]
    p_app_img = doc.add_paragraph()
    p_app_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_app_img.paragraph_format.space_before = docx.shared.Pt(14)
    p_app_img.paragraph_format.space_after = docx.shared.Pt(6)
    r_app_img = p_app_img.add_run()
    r_app_img.add_picture(str(card_path), width=Inches(3.3))
    
    p_app_note = doc.add_paragraph(style='DP Caption')
    p_app_note.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_app_note.paragraph_format.space_after = docx.shared.Pt(12)
    r_note = p_app_note.add_run("Promotional Virtual Tour Access Portal (Scan with Mobile Camera to Launch Prototype)")
    r_note.bold = True
    print("   Inserted QR Code Card into Appendix E.", flush=True)

doc.save(str(docs_path))
print("5. Saved modified docs/IML310-INTERN-REPORT.docx.", flush=True)

# -------------------------------------------------------------
# Word COM: Refresh TOC, TOF (now with Figure 8), LOT, Fields
# -------------------------------------------------------------
print("6. Launching Word COM to refresh fields...", flush=True)
word = win32com.client.DispatchEx('Word.Application')
word.Visible = False
word.DisplayAlerts = 0

try:
    print("7. Opening document in Word COM...", flush=True)
    d = word.Documents.Open(str(docs_path))
    
    print("8. Updating TablesOfContents...", flush=True)
    d.TablesOfContents(1).Update()
    
    print("9. Updating TablesOfFigures...", flush=True)
    for tof in d.TablesOfFigures:
        tof.Update()
        
    print("10. Updating Fields...", flush=True)
    d.Fields.Update()
    
    d.Save()
    print("11. Saved document in Word COM.", flush=True)
    
    print("\n--- Verified TablesOfFigures Entries ---", flush=True)
    for i, tof in enumerate(d.TablesOfFigures):
        print(f"TOF {i+1} ({tof.Caption}):\n{tof.Range.Text.strip()}\n")
        
    d.Close(False)
finally:
    word.Quit()
print("12. Word COM closed cleanly.", flush=True)

# -------------------------------------------------------------
# Synchronize to report/ and report/output/
# -------------------------------------------------------------
REPO_ROOT = Path('.').resolve()
shutil.copy2(docs_path, REPO_ROOT / 'report' / 'IML310-INTERN-REPORT.docx')
shutil.copy2(docs_path, REPO_ROOT / 'report' / 'output' / 'IML310-INTERN-REPORT.docx')
print("13. Synchronized DOCX to report/ and report/output/.", flush=True)
