import re
import docx
from docx.enum.text import WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import win32com.client
from pathlib import Path
import subprocess
import time
import shutil

REPO_ROOT = Path(__file__).resolve().parent.parent
docx_path = REPO_ROOT / 'report' / 'IML310-INTERN-REPORT.docx'

doc = docx.Document(docx_path)

# 1. Update style-level page break before
for s_name in ['Heading 1', 'DP Preliminary Heading', 'DP Student Pledge Heading']:
    try:
        s = doc.styles[s_name]
        s.paragraph_format.page_break_before = True
        print(f"Set style {s_name} page_break_before = True")
    except Exception as e:
        print(f"Style {s_name} warning: {e}")

# 2. Rename Chapter headings
chapter_map = {
    'Chapter 1 INTRODUCTION': '1.0 INTRODUCTION',
    'Chapter 2 ORGANIZATIONAL INFORMATION': '2.0 ORGANIZATIONAL INFORMATION',
    'Chapter 3 INDUSTRIAL TRAINING ACTIVITIES': '3.0 INDUSTRIAL TRAINING ACTIVITIES',
    'Chapter 4 LEARNING OUTCOMES AND ACHIEVEMENTS': '4.0 LEARNING OUTCOMES AND ACHIEVEMENTS',
    'Chapter 5 RECOMMENDATIONS AND CONCLUSIONS': '5.0 RECOMMENDATIONS AND CONCLUSIONS'
}

for p in doc.paragraphs:
    txt = p.text.strip()
    if txt in chapter_map and p.style.name == 'Heading 1':
        new_title = chapter_map[txt]
        # Preserve runs or replace text cleanly
        p.text = new_title
        p.paragraph_format.page_break_before = True
        print(f"Renamed heading: '{txt}' -> '{new_title}'")

# 3. Explicit page break before LIST OF ABBREVIATIONS
for i, p in enumerate(doc.paragraphs):
    if p.text.strip() == 'LIST OF ABBREVIATIONS' and p.style.name == 'DP Preliminary Heading':
        p.paragraph_format.page_break_before = True
        # Check previous paragraph
        prev_p = doc.paragraphs[i - 1]
        has_page_br = any(
            b.get(qn('w:type')) == 'page'
            for b in prev_p._p.xpath('.//w:br')
        )
        if not has_page_br:
            # Add page break in previous paragraph
            run = prev_p.add_run()
            run.add_break(WD_BREAK.PAGE)
            print("Added explicit page break before LIST OF ABBREVIATIONS")

# 4. Explicit page break before TABLE OF CONTENTS
for i, p in enumerate(doc.paragraphs):
    if p.text.strip() == 'TABLE OF CONTENTS' and p.style.name == 'DP Preliminary Heading':
        p.paragraph_format.page_break_before = True
        prev_p = doc.paragraphs[i - 1]
        has_page_br = any(
            b.get(qn('w:type')) == 'page'
            for b in prev_p._p.xpath('.//w:br')
        )
        if not has_page_br:
            run = prev_p.add_run()
            run.add_break(WD_BREAK.PAGE)
            print("Added explicit page break before TABLE OF CONTENTS")

# 5. Ensure all main headings and appendices have page_break_before
for p in doc.paragraphs:
    txt = p.text.strip()
    if p.style.name in ['Heading 1', 'DP Preliminary Heading', 'DP Student Pledge Heading']:
        p.paragraph_format.page_break_before = True
    elif p.style.name == 'Heading 2' and txt.startswith('Appendix '):
        p.paragraph_format.page_break_before = True

doc.save(str(docx_path))
print("Saved modified DOCX with updated styles, chapter titles and page breaks.")

# 6. Word COM automation: update TOC, TOF, LOT, and all fields
subprocess.run(['taskkill', '/F', '/IM', 'WINWORD.EXE'], capture_output=True)
time.sleep(0.5)

word = win32com.client.Dispatch('Word.Application')
word.Visible = False
word.DisplayAlerts = 0

try:
    d = word.Documents.Open(str(docx_path.resolve()))
    
    # Update fields
    print("Updating Word fields...")
    for f in d.Fields:
        f.Update()
    for toc in d.TablesOfContents:
        toc.Update()
    for tof in d.TablesOfFigures:
        tof.Update()
        
    d.Save()
    print("Word document updated and saved.")
    
    # Print verified TOC & TOF
    print("\n--- Updated Table of Contents ---")
    for toc in d.TablesOfContents:
        print(toc.Range.Text[:500] + "...")
        
    print("\n--- Verified Heading Page Numbers ---")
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
        '4.0 LEARNING OUTCOMES',
        '5.0 RECOMMENDATIONS',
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
            if h in ptxt and p.Range.Information(12) is False: # not inside a table
                pg = p.Range.Information(3) # wdActiveEndPageNumber
                print(f"  {h[:32]:<32} -> Page {pg}")
                break
                
    d.Close(False)
finally:
    word.Quit()

# 7. Synchronize docx across docs/ and report/output/
shutil.copy2(docx_path, REPO_ROOT / 'docs' / 'IML310-INTERN-REPORT.docx')
shutil.copy2(docx_path, REPO_ROOT / 'report' / 'output' / 'IML310-INTERN-REPORT.docx')
print("Synchronized DOCX to docs/ and report/output/.")

# 8. Synchronize HTML files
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
        print(f"Updated {html_file.name} with new numbered chapter headings.")
