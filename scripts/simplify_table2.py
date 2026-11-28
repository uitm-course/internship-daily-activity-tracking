from pathlib import Path

builder_path = Path('scripts/build_and_audit_senior_report.py')
text = builder_path.read_text(encoding='utf-8')

old_t2 = '''    t2_rows = [
        ["Division / Unit", "Main Functions (Library Management Perspective)"],
        ["Bahagian Pengurusan dan Pembangunan Koleksi (BPPK)", "Monitors acquisition intake through Unit Perolehan Koleksi, inspects physical quality of new books using Form BPPK.BRG.01/5, executes copy and original cataloguing in Koha ILS using MARC21 and RDA standards via Unit Pendokumentasian dan Teknikal, assigns Dewey Decimal Classification numbers and Sears subject headings, executes physical end-processing (ownership stamping, 2.5 cm spine labeling, RFID security tagging, plastic jacketing), and coordinates transit crates for branches."],
        ["Bahagian Teknologi Maklumat (BTM)", "Maintains data centre server infrastructure, network switches, workstation hardware diagnostics, preventive maintenance, RAM (8GB DDR4) and SSD upgrades, Windows 11 Pro deployment via Ventoy UEFI bootable drives, RJ45 network cabling and crimping, patch panel port mapping, and Koha ILS administration."],
        ["Bahagian Perkhidmatan Perpustakaan dan Maklumat (BPPM)", "Executes book loans, returns, and renewals within the 3-minute Client Charter KPI at frontline circulation counters via Unit Sirkulasi; registers new members (10-minute KPI); empties 24-hour exterior book drop chutes; collects overdue fines; provides Level 2 reference advisory and manages local history materials via Unit Rujukan; organizes community literacy programmes, special education school sessions (PPKI), and reading outreach via Unit Gerakan Literasi."],
        ["Bahagian Rangkaian Perpustakaan", "Coordinates regional public library services across 7 district branches and village reading rooms (including Penanti, Bertam, Pekan Bagan Ajam, Digital Tasek Gelugor, and AEON Alma), deploys the Mobile Library Bus and MOBBY Van to rural schools and villages, and conducts community reading outreach programmes."]
    ]'''

new_t2 = '''    t2_rows = [
        ["Division / Unit", "Main Functions (Library Management Perspective)"],
        ["Bahagian Pengurusan dan Pembangunan Koleksi (BPPK)", "Acquisition, cataloguing, classification, and physical preparation of library materials"],
        ["Bahagian Teknologi Maklumat (BTM)", "Workstation maintenance, network cabling, hardware diagnostics, and library systems administration"],
        ["Bahagian Perkhidmatan Perpustakaan dan Maklumat (BPPM)", "Circulation services, reference advisory, user registration, and community literacy programmes"],
        ["Bahagian Rangkaian Perpustakaan", "Branch library management, mobile library services, and community reading outreach"]
    ]'''

if old_t2 in text:
    text = text.replace(old_t2, new_t2)
    print("Replaced Table 2 in scripts/build_and_audit_senior_report.py successfully.")
else:
    print("Error: old_t2 not found in scripts/build_and_audit_senior_report.py!")
    exit(1)

builder_path.write_text(text, encoding='utf-8')
