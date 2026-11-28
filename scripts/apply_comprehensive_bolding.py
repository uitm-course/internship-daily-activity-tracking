from pathlib import Path
import re

# 1. Update scripts/report/build_senior_exemplar_report.py to support markdown bold/italic runs in add_body_p
docx_builder_path = Path('scripts/report/build_senior_exemplar_report.py')
docx_text = docx_builder_path.read_text(encoding='utf-8')

old_add_body_p = '''def add_body_p(doc, text="", space_before_pt=0, space_after_pt=6, line_spacing=1.5, bold=False, italic=False):
    """Adds a standard body paragraph in Normal style with Arial 11 pt, justified."""
    p = doc.add_paragraph(style='Normal')
    set_para_format(p, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before_pt=space_before_pt, space_after_pt=space_after_pt, line_spacing=line_spacing)
    if text:
        r = p.add_run(text)
        set_run_font(r, font_name="Arial", size_pt=11, bold=bold, italic=italic)
    return p'''

new_add_body_p = '''def add_body_p(doc, text="", space_before_pt=0, space_after_pt=6, line_spacing=1.5, bold=False, italic=False):
    """Adds a standard body paragraph in Normal style with Arial 11 pt, justified, supporting markdown **bold** and *italic* runs."""
    p = doc.add_paragraph(style='Normal')
    set_para_format(p, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before_pt=space_before_pt, space_after_pt=space_after_pt, line_spacing=line_spacing)
    if not text:
        return p

    if ('**' not in text and '*' not in text) or (bold or italic):
        r = p.add_run(text)
        set_run_font(r, font_name="Arial", size_pt=11, bold=bold, italic=italic)
        return p

    # Parse markdown **bold** and *italic* tokens
    tokens = re.split(r'(\*\*[^*]+?\*\*|\*[^*]+?\*)', text)
    for token in tokens:
        if not token:
            continue
        if token.startswith('**') and token.endswith('**') and len(token) > 4:
            clean_text = token[2:-2]
            r = p.add_run(clean_text)
            set_run_font(r, font_name="Arial", size_pt=11, bold=True, italic=False)
        elif token.startswith('*') and token.endswith('*') and len(token) > 2:
            clean_text = token[1:-1]
            r = p.add_run(clean_text)
            set_run_font(r, font_name="Arial", size_pt=11, bold=False, italic=True)
        else:
            r = p.add_run(token)
            set_run_font(r, font_name="Arial", size_pt=11, bold=False, italic=False)
    return p'''

if old_add_body_p in docx_text:
    docx_text = docx_text.replace(old_add_body_p, new_add_body_p, 1)
    docx_builder_path.write_text(docx_text, encoding='utf-8')
    print("Updated add_body_p in docx builder to parse markdown bold runs.")
else:
    print("Warning: old_add_body_p not found in docx builder!")

# 2. Update scripts/build_and_audit_senior_report.py to include bolding function and apply before writing
builder_path = Path('scripts/build_and_audit_senior_report.py')
b_text = builder_path.read_text(encoding='utf-8')

bold_code = '''
# ---------------------------------------------------------------------------
# Comprehensive Bolding for Terms, Names & Malay Terms (User Directive)
# ---------------------------------------------------------------------------
TERMS_AND_NAMES_TO_BOLD = [
    # Institutional & Statutory Bodies
    "Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP)",
    "Perbadanan Perpustakaan Awam Pulau Pinang",
    "Perpustakaan Tun Abdul Razak (PTAR)",
    "Perpustakaan Tun Abdul Razak",
    "Universiti Teknologi MARA (UiTM)",
    "Universiti Teknologi MARA",
    "KPPIM UiTM",
    "UiTM Cawangan Pulau Pinang",
    "UiTM Cawangan Kedah",
    "Kampus Permatang Pauh",
    "Kampus Sungai Petani",
    "Kampus Merbok",
    "Butterworth Digital Library",
    "Agensi Penguatkuasaan Maritim Malaysia (APMM)",
    "Perbadanan Kota Buku",
    "Kementerian Pendidikan Malaysia (KPM)",
    "Kementerian Pendidikan Malaysia",
    "Persatuan Perpustakaan Malaysia (PPM)",
    "Dewan Bandaraya Pulau Pinang (MBPP)",
    "Majlis Bandaraya Seberang Perai (MBSP)",
    "Kerajaan Negeri Pulau Pinang",
    "Dewan Undangan Negeri",
    "Enakmen Perbadanan Perpustakaan Awam Pulau Pinang 1972",
    "Enakmen 1972",
    "Akta Hakcipta 1987",
    "PPAPP",
    "PTAR",
    "UiTM",
    "APMM",

    # Key Personnel Full Names & Variants
    "Puan Norlina binti Ahmad",
    "Puan Norlina binti Hj. Ahmad",
    "Puan Norlina",
    "Puan Norma binti Abdullah @ Omar",
    "Puan Norma",
    "Encik Syariful Nahar bin Mat Saad",
    "Encik Syariful Nahar",
    "Puan Hasliza binti Abd Majid",
    "Puan Hasliza",
    "Encik Parmeswaran A/L Balasubramaniam",
    "Encik Parmeswaran",
    "Encik Mohd Fadly bin Mohd Ismail",
    "Encik Mohd Fadly",
    "Encik Hairul Fikri bin Omar",
    "Encik Hairul Fikri",
    "Puan Asmah binti Ahmad",
    "Puan Asmah",
    "Encik Muhammad Amir Hafizi bin Zulkifly",
    "Encik Muhammad Amir Hafizi",
    "Encik Amir Hafizi",
    "Encik Zairul Iftarsani bin Zulkifle",
    "Encik Zairul Iftarsani",
    "Cik Ummil Khairiah binti Azhar",
    "Cik Ummil Khairiah",
    "Puan Sabariah binti Ayub",
    "Puan Sabariah",
    "Encik Mohd Hafiz",
    "Puan Nuraisyah Hajjar binti Ismail (Puan Aisyah)",
    "Puan Nuraisyah Hajjar binti Ismail",
    "Puan Aisyah",
    "Puan Noor Hidayah binti Yusoff",
    "Puan Dayah",
    "Puan Nuraida binti Musa",
    "Puan Sabrina binti Abdul Rashid",
    "Puan Sabrina",
    "Dr. Noryana binti Ahmad Khusaini",
    "Puan Anis Faradella binti Abdul Malik",
    "Muhamad Nasrul Bin Hussain",
    "Puan Zira Mazlinna",
    "Puan Faizah binti Che Don",
    "Encik Yusri",
    "Rizq Syahmi bin Muhammad Fuad",
    "Rizq Syahmi",
    "Rizq",
    "Muhammad Aliff bin Md Khairani",
    "Muhammad Aliff",
    "Alif",
    "Encik Sohaime bin Abu Hassan",
    "Encik Zarimi bin Kamis",
    "Cik Nur Fatin Insyirah binti Zulkefly",
    "Encik Badrol Hisham bin Bonyaamin",
    "Encik Raja Izzad Izzuddin",
    "Puan Manja binti Awang",
    "Kak Manja",
    "Cik Kalaivehni A/P Mogan",
    "Encik Mohd Syahril bin Alaidin",
    "Encik Amirul bin Ahmad",
    "Puan Hazrawaty binti Mustapha",
    "Puan Noor Najihah binti Harun",
    "Puan Murniwati binti Roslani",
    "Puan Norahanin binti Hussain",
    "Puan Nur Syazwany binti Mahayaddin",
    "Puan Maizol binti Abdullah",

    # Divisions, Units & Departments (Malay)
    "Bahagian Khidmat Pengurusan (BKP)",
    "Bahagian Khidmat Pengurusan",
    "Bahagian Pengurusan dan Pembangunan Koleksi (BPPK)",
    "Bahagian Pengurusan dan Pembangunan Koleksi",
    "Bahagian Teknologi Maklumat (BTM)",
    "Bahagian Teknologi Maklumat",
    "Bahagian Perkhidmatan Perpustakaan dan Maklumat (BPPM)",
    "Bahagian Perkhidmatan Perpustakaan dan Maklumat",
    "Bahagian Rangkaian Perpustakaan",
    "Bahagian Perancangan dan Pembangunan",
    "Unit Perolehan Koleksi",
    "Unit Perolehan",
    "Unit Pendokumentasian dan Teknikal",
    "Unit Pendokumentasian",
    "Unit Teknikal",
    "Unit Pentadbiran dan Sumber Manusia",
    "Unit Kewangan",
    "Unit Sirkulasi",
    "Unit Rujukan",
    "Unit Gerakan Literasi (UGL)",
    "Unit Gerakan Literasi",
    "Unit Promosi & Outreach Negeri",
    "Unit Promosi dan Outreach Negeri",
    "Unit Promosi",
    "Unit Projek Khas",
    "Projek Khas",
    "Perpustakaan Kanak-Kanak",
    "Children's Library",
    "Bilik Snoezelen",
    "Zon E-Sukan",
    "E-Sport Zone",
    "Auditorium Utama",
    "Main Auditorium",

    # Branches & Locations (Malay)
    "PPAPP @ Penanti",
    "Perpustakaan Desa Penanti",
    "PPAPP @ Bertam",
    "PPAPP @ Jawi",
    "PPAPP @ Bukit Mertajam",
    "PPAPP @ AEON Alma",
    "PPAPP @ AEON Mall Alma",
    "PPAPP @ Digital Tasek Gelugor (PDTG)",
    "PPAPP @ Digital Tasek Gelugor",
    "PPAPP @ Pekan Bagan Ajam (PBA)",
    "PPAPP @ Pekan Bagan Ajam",
    "Perpustakaan Cawangan KOMTAR",
    "Perpustakaan Cawangan Daerah Timur Laut",
    "PDTG",
    "PBA",
    "Padang Kota Lama (Esplanade)",
    "Padang Kota Lama",
    "SK Macang Bubok",
    "Sekolah Kebangsaan Macang Bubok",
    "SK Permatang Pasir",
    "Sekolah Kebangsaan Permatang Pasir",
    "PPKI SK Bandar Baru Perda",
    "Tadika Kota Konstantinopel",
    "Tadika KEMAS",

    # Official Designations & Government Grades (Malay)
    "Pengarah (Director)",
    "Pengarah",
    "Pustakawan Kanan",
    "Pustakawan",
    "Penolong Pustakawan Kanan",
    "Penolong Pustakawan",
    "Pembantu Perpustakaan Kanan",
    "Pembantu Perpustakaan",
    "Pegawai Teknologi Maklumat",
    "Penolong Pegawai Teknologi Maklumat",
    "Juruteknik Komputer",
    "Pembantu Operasi",
    "Pegawai Promosi",
    "Penolong Pegawai Tadbir",
    "Pembantu Tadbir",
    "Penolong Akauntan",
    "Pembantu Akauntan",
    "Pembantu Khidmat Am",
    "Gred S12",
    "Gred S10",
    "Gred S9",
    "Gred S6",
    "Gred S5",
    "Gred S3",
    "Gred S2",
    "Gred S1",
    "Gred FA6",
    "Gred FA5",
    "Gred FT2",
    "Gred FT1",
    "Gred N29",
    "Gred N22",
    "Gred W32",
    "Gred W29",
    "Gred W19",

    # Events, Programmes & Specific Concepts (Malay)
    "Karnival Ambang Merdeka Sahabat MADANI",
    "Majlis Malaysia #QuranHour",
    "Malaysia #QuranHour",
    "#QuranHour",
    "Sambutan Hari Kebangsaan Peringkat Negeri",
    "Penang State National Day Parade",
    "Hari Kebangsaan",
    "Hari Malaysia",
    "Pesta Buku",
    "Hari Iqra",
    "Malaysiana",
    "Koleksi Kelantan",
    "Koleksi Pulau Pinang",
    "u-Pustaka",
    "Pickatale",
    "The Smart Crow",
    "Info Hunt",

    # Technical & Library Informatics Terms
    "Dewey Decimal Classification (DDC)",
    "Dewey Decimal Classification",
    "Sears List of Subject Headings (SLSH)",
    "Sears List of Subject Headings",
    "Resource Description and Access (RDA)",
    "Cataloguing Input Sheet (Form BPPK.BRG.01/5)",
    "Cataloguing Input Sheet",
    "Form BPPK.BRG.01/5",
    "360-Degree Virtual Tour",
    "Lawatan Maya 360°",
    "Luna Dashboard",
    "TimeTec HR",
    "TimeTec",
    "Windows 11 Pro",
    "Windows 11",
    "DDR4 RAM",
    "Koha ILS",
    "WebOPAC",
    "Client Charter",
    "Insta360",
    "Ventoy",
    "MARC21",
    "DDC",
    "RDA",
    "RFID",
    "RJ45",
    "Koha",
    "OPAC",
    "GitHub"
]

# Sort terms by length descending to ensure longer multi-word phrases match first
TERMS_AND_NAMES_TO_BOLD = sorted(list(set(TERMS_AND_NAMES_TO_BOLD)), key=len, reverse=True)

def bold_paragraph_content(para: str) -> str:
    line = para.strip()
    if not line:
        return para
    # Do not bold markdown structural elements (headings, tables, figure lines, image tags, hr)
    if line.startswith(('#', '|', '![', '*Figure', '---', 'Table ')):
        return para

    # Placeholder storage
    placeholders = {}

    # Protect existing markdown structures
    def repl_existing(m):
        key = f"__PH_{len(placeholders)}__"
        placeholders[key] = m.group(0)
        return key

    # Protect links [text](url)
    p = re.sub(r'\\[.*?\\]\\(.*?\\)', repl_existing, para)
    # Protect existing bold **...**
    p = re.sub(r'\\*\\*[^*]+?\\*\\*', repl_existing, p)
    # Protect inline code `...`
    p = re.sub(r'`.*?`', repl_existing, p)

    # Replace each term with bold placeholder
    for term in TERMS_AND_NAMES_TO_BOLD:
        escaped = re.escape(term)
        pattern = r'(?<![A-Za-z0-9])' + escaped + r'(?![A-Za-z0-9])'
        def repl_term(m):
            key = f"__PH_{len(placeholders)}__"
            placeholders[key] = f"**{m.group(0)}**"
            return key
        p = re.sub(pattern, repl_term, p)

    # Restore placeholders in reverse order
    for key, val in reversed(placeholders.items()):
        p = p.replace(key, val)

    return p

def bold_all_paragraphs(full_md: str) -> str:
    lines = full_md.splitlines()
    processed_lines = []
    for line in lines:
        processed_lines.append(bold_paragraph_content(line))
    return "\\n".join(processed_lines)
'''

# Find the write location in scripts/build_and_audit_senior_report.py
old_write = '''    full_text = "\\n".join(md)
    OUTPUT_PATH.write_text(full_text, encoding="utf-8")'''

new_write = '''    full_text = "\\n".join(md)
    full_text = bold_all_paragraphs(full_text)
    OUTPUT_PATH.write_text(full_text, encoding="utf-8")'''

if bold_code not in b_text:
    # Insert bold_code before build_senior_report
    pos = b_text.find('def build_senior_report():')
    if pos != -1:
        b_text = b_text[:pos] + bold_code + '\n' + b_text[pos:]
        print("Inserted bolding logic into build script.")
    else:
        print("Error: def build_senior_report not found!")
        exit(1)

if old_write in b_text:
    b_text = b_text.replace(old_write, new_write, 1)
    print("Updated full_text write with bold_all_paragraphs call.")
else:
    print("Warning: old_write not found in build script!")

builder_path.write_text(b_text, encoding='utf-8')
print("Successfully updated scripts/build_and_audit_senior_report.py with comprehensive bolding.")
