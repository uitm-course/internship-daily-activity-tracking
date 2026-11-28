from pathlib import Path
import re

builder_path = Path('scripts/build_and_audit_senior_report.py')
text = builder_path.read_text(encoding='utf-8')

new_t3 = '''    t3_rows = [
        ["Week", "Main Department(s)", "General Focus of Activities"],
        ["Week 1<br>(27 - 31 July 2026)", "Pentadbiran & Bahagian Pengurusan dan Pembangunan Koleksi (Unit Perolehan Koleksi & Unit Pendokumentasian dan Teknikal)", "Staff onboarding, physical inspection of newly delivered books, copy cataloguing using Koha ILS, classification, and physical item processing"],
        ["Week 2<br>(3 - 7 Aug 2026)", "Bahagian Teknologi Maklumat (BTM)", "Data centre server orientation, workstation diagnostics and maintenance, operating system deployment, and network cabling"],
        ["Week 3<br>(10 - 15 Aug 2026)", "Bahagian Perkhidmatan Perpustakaan dan Maklumat (Unit Sirkulasi & Rujukan)", "Frontline circulation counter routines, patron registration, overdue management, reference assistance, and children storytelling sessions"],
        ["Week 4<br>(18 - 22 Aug 2026)", "Bahagian Rangkaian Perpustakaan", "Branch library operations, rural school reading outreach, collection maintenance, and mobile library services"],
        ["Week 5<br>(26 - 30 Aug 2026)", "Bahagian Perkhidmatan Perpustakaan dan Maklumat (Unit Gerakan Literasi)", "Special education library activities, reading campaign promotions, community literacy events, and Merdeka programmes"],
        ["Week 6<br>(31 Aug - 5 Sep 2026)", "Unit Promosi, Outreach Negeri & Perpustakaan Cawangan", "State National Day reading pavilion support, preschool storytelling workshops, digital reading applications review, and branch circulation support"],
        ["Weeks 7-8<br>(8 - 18 Sep 2026)", "Projek Khas (Lawatan Maya 360° PPAPP) & BTM", "Virtual tour photographic documentation across branch libraries, web application development, final project presentation, and internship handover"]
    ]
'''

pattern = r'    t3_rows = \[.*?    \]\n'
if re.search(pattern, text, re.DOTALL):
    text = re.sub(pattern, new_t3, text, count=1, flags=re.DOTALL)
    builder_path.write_text(text, encoding='utf-8')
    print("Table 3 in scripts/build_and_audit_senior_report.py simplified successfully.")
else:
    print("Error: t3_rows pattern not matched!")
    exit(1)
