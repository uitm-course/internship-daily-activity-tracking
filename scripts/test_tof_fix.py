import win32com.client
from pathlib import Path
import subprocess
import time
import docx
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

subprocess.run(['taskkill', '/F', '/IM', 'WINWORD.EXE'], capture_output=True)
time.sleep(0.5)

# Create a test document with python-docx
doc = docx.Document()

# 1. Add TOF
p_tof = doc.add_paragraph()
p = p_tof._p
r = OxmlElement('w:r')
fld1 = OxmlElement('w:fldChar')
fld1.set(qn('w:fldCharType'), 'begin')
r.append(fld1)
p.append(r)
r2 = OxmlElement('w:r')
instr = OxmlElement('w:instrText')
instr.text = ' TOC \\h \\z \\c "Figure" '
r2.append(instr)
p.append(r2)
r3 = OxmlElement('w:r')
fld2 = OxmlElement('w:fldChar')
fld2.set(qn('w:fldCharType'), 'separate')
r3.append(fld2)
p.append(r3)
r4 = OxmlElement('w:r')
fld3 = OxmlElement('w:fldChar')
fld3.set(qn('w:fldCharType'), 'end')
r4.append(fld3)
p.append(r4)

# 2. Add Caption paragraph properly:
# 'Figure ' + SEQ Figure + ': Official Placement'
p_cap = doc.add_paragraph(style='Caption')
p_cap.add_run('Figure ')

p_c = p_cap._p
r_seq1 = OxmlElement('w:r')
f_b = OxmlElement('w:fldChar')
f_b.set(qn('w:fldCharType'), 'begin')
r_seq1.append(f_b)
p_c.append(r_seq1)

r_seq2 = OxmlElement('w:r')
i_seq = OxmlElement('w:instrText')
i_seq.text = ' SEQ Figure \\* ARABIC '
r_seq2.append(i_seq)
p_c.append(r_seq2)

r_seq3 = OxmlElement('w:r')
f_s = OxmlElement('w:fldChar')
f_s.set(qn('w:fldCharType'), 'separate')
r_seq3.append(f_s)
p_c.append(r_seq3)

r_seq4 = OxmlElement('w:r')
t_seq = OxmlElement('w:t')
t_seq.text = '1'
r_seq4.append(t_seq)
p_c.append(r_seq4)

r_seq5 = OxmlElement('w:r')
f_e = OxmlElement('w:fldChar')
f_e.set(qn('w:fldCharType'), 'end')
r_seq5.append(f_e)
p_c.append(r_seq5)

p_cap.add_run(': Official Placement and Reporting for Duty at PPAPP Headquarters')

test_p = Path('report/output/test_seq_tof.docx').resolve()
doc.save(str(test_p))

# Open in Word COM and update
word = win32com.client.Dispatch('Word.Application')
word.Visible = False
word.DisplayAlerts = 0
try:
    d = word.Documents.Open(str(test_p))
    for f in d.Fields:
        f.Update()
    for tof in d.TablesOfFigures:
        tof.Update()
    print('Updated TOF in test document:')
    print('TOF text:', repr(d.TablesOfFigures.Item(1).Range.Text))
    d.Close(False)
finally:
    word.Quit()
    if test_p.exists():
        test_p.unlink()
