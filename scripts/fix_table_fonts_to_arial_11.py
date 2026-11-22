import docx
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
    
    # Fonts
    rFonts_list = rPr.xpath('./w:rFonts')
    if not rFonts_list:
        rf = OxmlElement('w:rFonts')
        rPr.append(rf)
    else:
        rf = rFonts_list[0]
    rf.set(qn('w:ascii'), 'Arial')
    rf.set(qn('w:hAnsi'), 'Arial')
    rf.set(qn('w:cs'), 'Arial')
    
    # Size 22 (11 pt)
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
    
    szCs_list = rPr.xpath('./w:szCs')
    if not szCs_list:
        szCs = OxmlElement('w:szCs')
        rPr.append(szCs)
    else:
        szCs = szCs_list[0]
    szCs.set(qn('w:val'), '22')

total_cells = 0
total_runs = 0

for t_idx, table in enumerate(doc.tables):
    for row in table.rows:
        for cell in row.cells:
            total_cells += 1
            for p in cell.paragraphs:
                set_para_arial_11(p)
                for r in p.runs:
                    total_runs += 1
                    set_run_arial_11(r)

print(f"2. Updated {len(doc.tables)} tables ({total_cells} cells, {total_runs} runs) to Arial 11 pt.", flush=True)

doc.save(str(docs_path))
print("3. Saved modified docs/IML310-INTERN-REPORT.docx.", flush=True)

# 4. Open in Word COM to refresh fields and verify font across all tables
print("4. Launching Word COM...", flush=True)
word = win32com.client.DispatchEx('Word.Application')
word.Visible = False
word.DisplayAlerts = 0

try:
    print("5. Opening document in Word COM...", flush=True)
    d = word.Documents.Open(str(docs_path))
    
    print("6. Updating TOC, TOF, and Fields...", flush=True)
    for toc in d.TablesOfContents:
        toc.Update()
    for tof in d.TablesOfFigures:
        tof.Update()
    d.Fields.Update()
    
    d.Save()
    print("7. Document saved in Word COM.", flush=True)
    
    print("\n--- Verified Tables in Word COM ---", flush=True)
    for i in range(1, d.Tables.Count + 1):
        tbl = d.Tables.Item(i)
        c1 = tbl.Cell(1, 1).Range
        c2 = tbl.Cell(2, 1).Range if tbl.Rows.Count > 1 else c1
        print(f"  Table {i-1:2d} ({tbl.Rows.Count:2d} rows x {tbl.Columns.Count:2d} cols):")
        print(f"     Header Cell(1,1): Font = {c1.Font.Name}, Size = {c1.Font.Size} pt, Bold = {c1.Font.Bold == -1}")
        print(f"     Data   Cell(2,1): Font = {c2.Font.Name}, Size = {c2.Font.Size} pt, Bold = {c2.Font.Bold == -1}")
        
    d.Close(False)
finally:
    word.Quit()
print("8. Word COM closed cleanly.", flush=True)

# 5. Synchronize to report/ and report/output/
REPO_ROOT = Path('.').resolve()
shutil.copy2(docs_path, REPO_ROOT / 'report' / 'IML310-INTERN-REPORT.docx')
shutil.copy2(docs_path, REPO_ROOT / 'report' / 'output' / 'IML310-INTERN-REPORT.docx')
print("9. Synchronized docx across report/ and report/output/.", flush=True)

