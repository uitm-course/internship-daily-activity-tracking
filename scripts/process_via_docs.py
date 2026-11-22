import docx
from docx.enum.text import WD_BREAK
from pathlib import Path
import shutil
import win32com.client
import sys

sys.stdout.reconfigure(line_buffering=True)

docs_path = Path('docs/IML310-INTERN-REPORT.docx').resolve()
print("1. Loading docs/IML310-INTERN-REPORT.docx...", flush=True)
doc = docx.Document(docs_path)

# Chapter renaming map
chapter_map = {
    'Chapter 1 INTRODUCTION': '1.0 INTRODUCTION',
    'Chapter 2 ORGANIZATIONAL INFORMATION': '2.0 ORGANIZATIONAL INFORMATION',
    'Chapter 3 INDUSTRIAL TRAINING ACTIVITIES': '3.0 INDUSTRIAL TRAINING ACTIVITIES',
    'Chapter 4 LEARNING OUTCOMES AND ACHIEVEMENTS': '4.0 LEARNING OUTCOMES AND ACHIEVEMENTS',
    'Chapter 5 RECOMMENDATIONS AND CONCLUSIONS': '5.0 RECOMMENDATIONS AND CONCLUSIONS'
}

# 1. Update Heading 1 text without destroying bookmarks
for p in doc.paragraphs:
    if p.style.name == 'Heading 1':
        for old_t, new_t in chapter_map.items():
            if old_t in p.text:
                for r in p.runs:
                    if old_t in r.text:
                        r.text = r.text.replace(old_t, new_t)
                p.paragraph_format.page_break_before = True
                print(f"   Heading renamed: '{old_t}' -> '{new_t}'", flush=True)

# 2. Add explicit page break before LIST OF ABBREVIATIONS
for i, p in enumerate(doc.paragraphs):
    if p.text.strip() == 'LIST OF ABBREVIATIONS' and p.style.name == 'DP Preliminary Heading':
        p.paragraph_format.page_break_before = True
        prev_p = doc.paragraphs[i - 1]
        prev_p.add_run().add_break(WD_BREAK.PAGE)
        print("   Added page break before LIST OF ABBREVIATIONS", flush=True)

# 3. Add explicit page break before TABLE OF CONTENTS
for i, p in enumerate(doc.paragraphs):
    if p.text.strip() == 'TABLE OF CONTENTS' and p.style.name == 'DP Preliminary Heading':
        p.paragraph_format.page_break_before = True
        prev_p = doc.paragraphs[i - 1]
        prev_p.add_run().add_break(WD_BREAK.PAGE)
        print("   Added page break before TABLE OF CONTENTS", flush=True)

# 4. Set page_break_before on all other main headings and appendices
for p in doc.paragraphs:
    txt = p.text.strip()
    if p.style.name in ['DP Preliminary Heading', 'DP Student Pledge Heading', 'Heading 1']:
        p.paragraph_format.page_break_before = True
    elif p.style.name == 'Heading 2' and txt.startswith('Appendix '):
        p.paragraph_format.page_break_before = True

doc.save(str(docs_path))
print("2. Saved modified docs/IML310-INTERN-REPORT.docx.", flush=True)

# 5. Open in Word COM to refresh all fields (TOC, TOF, LOT)
print("3. Launching Word COM...", flush=True)
word = win32com.client.DispatchEx('Word.Application')
word.Visible = False
word.DisplayAlerts = 0

try:
    print("4. Opening document in Word COM...", flush=True)
    d = word.Documents.Open(str(docs_path))
    print(f"   Document opened! Total pages before update: {d.ComputeStatistics(2)}", flush=True)
    
    print("5. Updating TOC...", flush=True)
    for toc in d.TablesOfContents:
        toc.Update()
        
    print("6. Updating TablesOfFigures...", flush=True)
    for tof in d.TablesOfFigures:
        tof.Update()
        
    print("7. Updating Fields...", flush=True)
    d.Fields.Update()
    
    print("8. Saving document...", flush=True)
    d.Save()
    total_pages = d.ComputeStatistics(2)
    print(f"   Saved! Final total pages: {total_pages}", flush=True)
    
    print("\n--- Verified Heading Page Numbers ---", flush=True)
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
        ptxt = p.Range.Text.strip()
        for h in headings_to_check:
            if h in ptxt and p.Range.Information(12) is False:
                pg = p.Range.Information(3)
                print(f"  {h[:32]:<32} -> Page {pg}", flush=True)
                break
                
    d.Close(False)
finally:
    word.Quit()
print("9. Word COM finished cleanly.", flush=True)

# 6. Copy to report/ and report/output/
REPO_ROOT = Path('.').resolve()
shutil.copy2(docs_path, REPO_ROOT / 'report' / 'IML310-INTERN-REPORT.docx')
shutil.copy2(docs_path, REPO_ROOT / 'report' / 'output' / 'IML310-INTERN-REPORT.docx')
print("10. Synchronized to report/ and report/output/.", flush=True)

# 7. Update HTML files
html_replacements = [
    ('Chapter 1 INTRODUCTION', '1.0 INTRODUCTION'),
    ('Chapter 2 ORGANIZATIONAL INFORMATION', '2.0 ORGANIZATIONAL INFORMATION'),
    ('Chapter 3 INDUSTRIAL TRAINING ACTIVITIES', '3.0 INDUSTRIAL TRAINING ACTIVITIES'),
    ('Chapter 4 LEARNING OUTCOMES AND ACHIEVEMENTS', '4.0 LEARNING OUTCOMES AND ACHIEVEMENTS'),
    ('Chapter 5 RECOMMENDATIONS AND CONCLUSIONS', '5.0 RECOMMENDATIONS AND CONCLUSIONS')
]

for html_file in [
    REPO_ROOT / 'report' / 'IML310-INTERN-REPORT.html',
    REPO_ROOT / 'docs' / 'index.html',
    REPO_ROOT / 'index.html',
    REPO_ROOT / 'report' / 'output' / 'IML310-INTERN-REPORT.html'
]:
    if html_file.exists():
        content = html_file.read_text(encoding='utf-8')
        for old_txt, new_txt in html_replacements:
            content = content.replace(old_txt, new_txt)
        html_file.write_text(content, encoding='utf-8')
        print(f"11. Updated {html_file.name} with new numbered chapter headings.", flush=True)
