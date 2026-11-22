import sys
import time
from pathlib import Path
import shutil
import win32com.client

sys.stdout.reconfigure(line_buffering=True)

docx_path = Path('report/IML310-INTERN-REPORT.docx').resolve()
print("1. Initializing Word Application...", flush=True)

word = win32com.client.DispatchEx('Word.Application')
word.Visible = False
word.DisplayAlerts = 0

try:
    print(f"2. Opening document: {docx_path.name}...", flush=True)
    t0 = time.time()
    d = word.Documents.Open(str(docx_path))
    t1 = time.time()
    print(f"   Document opened in {t1 - t0:.2f} seconds.", flush=True)
    
    print("3. Updating all fields in document...", flush=True)
    d.Fields.Update()
    t2 = time.time()
    print(f"   Fields updated in {t2 - t1:.2f} seconds.", flush=True)
    
    print("4. Updating TablesOfContents...", flush=True)
    for i, toc in enumerate(d.TablesOfContents):
        toc.Update()
        print(f"   TOC {i+1} updated.", flush=True)
        
    print("5. Updating TablesOfFigures...", flush=True)
    for i, tof in enumerate(d.TablesOfFigures):
        tof.Update()
        print(f"   TOF {i+1} updated.", flush=True)
        
    print("6. Saving document...", flush=True)
    t3 = time.time()
    d.Save()
    t4 = time.time()
    print(f"   Document saved in {t4 - t3:.2f} seconds.", flush=True)
    
    print("\n--- Summary of Verification ---", flush=True)
    print(f"Total Pages: {d.ComputeStatistics(2)}", flush=True)
    
    headings_to_check = [
        'STUDENT PLEDGE',
        'ACKNOWLEDGEMENT',
        'EXECUTIVE SUMMARY',
        'TABLE OF CONTENTS',
        'TABLE OF FIGURES',
        'LIST OF TABLES',
        'LIST OF ABBREVIATIONS',
        '1.0 INTRODUCTION',
        '2.0 ORGANIZATIONAL INFORMATION',
        '3.0 INDUSTRIAL TRAINING ACTIVITIES',
        '4.0 LEARNING OUTCOMES AND ACHIEVEMENTS',
        '5.0 RECOMMENDATIONS AND CONCLUSIONS',
        'REFERENCES',
        'APPENDICES',
        'Appendix A:',
        'Appendix B:',
        'Appendix C:',
        'Appendix D:',
        'Appendix E:'
    ]
    
    for p in d.Paragraphs:
        txt = p.Range.Text.strip()
        for h in headings_to_check:
            if h in txt and p.Range.Information(12) is False:
                pg = p.Range.Information(3)
                print(f"  {h[:35]:<35} -> Page {pg}", flush=True)
                break
                
    d.Close(False)
    print("7. Document closed cleanly.", flush=True)
finally:
    word.Quit()
    print("8. Word application quit cleanly.", flush=True)

# Synchronize docx across docs/ and report/output/
REPO_ROOT = Path('.').resolve()
shutil.copy2(docx_path, REPO_ROOT / 'docs' / 'IML310-INTERN-REPORT.docx')
shutil.copy2(docx_path, REPO_ROOT / 'report' / 'output' / 'IML310-INTERN-REPORT.docx')
print("9. Synchronized DOCX to docs/ and report/output/.", flush=True)
