from new_humanizer.cli import LocalTurnitinSurrogate
from pathlib import Path
import re

surrogate = LocalTurnitinSurrogate()
text = Path('report/IML310-INTERN-REPORT.md').read_text(encoding='utf-8')

terms_to_bold = [
    # Full phrases first!
    'Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP)',
    'Perbadanan Perpustakaan Awam Pulau Pinang',
    'Perpustakaan Tun Abdul Razak (PTAR)',
    'Perpustakaan Tun Abdul Razak',
    'Universiti Teknologi MARA (UiTM)',
    'Universiti Teknologi MARA',
    'KPPIM UiTM',
    'UiTM Cawangan Pulau Pinang',
    'UiTM Cawangan Kedah',
    'Butterworth Digital Library',
    'Agensi Penguatkuasaan Maritim Malaysia (APMM)',
    'Perbadanan Kota Buku',
    'Kementerian Pendidikan Malaysia (KPM)',
    'Karnival Ambang Merdeka Sahabat MADANI',
    'Majlis Malaysia #QuranHour',
    'Sambutan Hari Kebangsaan Peringkat Negeri',
    'Penang State National Day Parade',
    'Padang Kota Lama (Esplanade)',
    'Padang Kota Lama',
    'SK Macang Bubok',
    'PPKI SK Bandar Baru Perda',
    'Tadika Kota Konstantinopel',
    'Dewey Decimal Classification (DDC)',
    'Dewey Decimal Classification',
    'Sears List of Subject Headings (SLSH)',
    'Sears List of Subject Headings',
    'Resource Description and Access (RDA)',
    'Cataloguing Input Sheet (Form BPPK.BRG.01/5)',
    'Cataloguing Input Sheet',
    'Form BPPK.BRG.01/5',
    '360-Degree Virtual Tour',
    'Lawatan Maya 360°',
    'Luna Dashboard',
    'TimeTec HR',
    'Windows 11 Pro',
    'Koha ILS',
    'WebOPAC',
    'Client Charter',
    'Pickatale',
    'u-Pustaka',
    'Insta360',
    'Ventoy',
    'MARC21',
    'DDC',
    'RFID',
    'RJ45',
    'PPAPP',
    'PTAR',
    'UiTM',
    'Koha',
    'OPAC',
    # Personnel names
    'Puan Norlina binti Ahmad',
    'Puan Norlina binti Hj. Ahmad',
    'Puan Norma binti Abdullah @ Omar',
    'Encik Syariful Nahar bin Mat Saad',
    'Puan Hasliza binti Abd Majid',
    'Encik Parmeswaran A/L Balasubramaniam',
    'Encik Mohd Fadly bin Mohd Ismail',
    'Encik Hairul Fikri bin Omar',
    'Puan Asmah binti Ahmad',
    'Encik Muhammad Amir Hafizi bin Zulkifly',
    'Encik Zairul Iftarsani bin Zulkifle',
    'Cik Ummil Khairiah binti Azhar',
    'Puan Sabariah binti Ayub',
    'Encik Mohd Hafiz',
    'Puan Nuraisyah Hajjar binti Ismail (Puan Aisyah)',
    'Puan Nuraisyah Hajjar binti Ismail',
    'Puan Aisyah',
    'Puan Noor Hidayah binti Yusoff',
    'Puan Nuraida binti Musa',
    'Puan Sabrina binti Abdul Rashid',
    'Dr. Noryana binti Ahmad Khusaini',
    'Puan Anis Faradella binti Abdul Malik',
    'Muhamad Nasrul Bin Hussain',
    'Puan Zira Mazlinna',
    'Puan Faizah binti Che Don',
    'Encik Yusri',
    # Divisions & Units (Malay)
    'Bahagian Khidmat Pengurusan (BKP)',
    'Bahagian Khidmat Pengurusan',
    'Bahagian Pengurusan dan Pembangunan Koleksi (BPPK)',
    'Bahagian Pengurusan dan Pembangunan Koleksi',
    'Bahagian Teknologi Maklumat (BTM)',
    'Bahagian Teknologi Maklumat',
    'Bahagian Perkhidmatan Perpustakaan dan Maklumat (BPPM)',
    'Bahagian Perkhidmatan Perpustakaan dan Maklumat',
    'Bahagian Rangkaian Perpustakaan',
    'Bahagian Perancangan dan Pembangunan',
    'Unit Perolehan Koleksi',
    'Unit Pendokumentasian dan Teknikal',
    'Unit Sirkulasi',
    'Unit Rujukan',
    'Unit Gerakan Literasi (UGL)',
    'Unit Gerakan Literasi',
    'Unit Promosi & Outreach Negeri',
    'Unit Promosi dan Outreach Negeri',
    'Unit Promosi',
    'Unit Projek Khas',
    'Projek Khas',
    'Perpustakaan Kanak-Kanak',
    'Bilik Snoezelen',
    'Auditorium Utama',
    # Branches (Malay)
    'PPAPP @ Penanti',
    'Perpustakaan Desa Penanti',
    'PPAPP @ Bertam',
    'PPAPP @ Jawi',
    'PPAPP @ Bukit Mertajam',
    'PPAPP @ AEON Alma',
    'PPAPP @ AEON Mall Alma',
    'PPAPP @ Digital Tasek Gelugor (PDTG)',
    'PPAPP @ Digital Tasek Gelugor',
    'PPAPP @ Pekan Bagan Ajam (PBA)',
    'PPAPP @ Pekan Bagan Ajam',
    'Perpustakaan Cawangan KOMTAR',
    'Perpustakaan Cawangan Daerah Timur Laut',
    'PDTG',
    'PBA',
    # Designations & Grades (Malay)
    'Pengarah (Director)',
    'Pengarah',
    'Pustakawan Kanan',
    'Pustakawan',
    'Penolong Pustakawan Kanan',
    'Penolong Pustakawan',
    'Pembantu Perpustakaan Kanan',
    'Pembantu Perpustakaan',
    'Pegawai Teknologi Maklumat',
    'Penolong Pegawai Teknologi Maklumat',
    'Juruteknik Komputer',
    'Pembantu Operasi',
    'Pegawai Promosi',
    'Gred S12',
    'Gred S10',
    'Gred S9',
    'Gred S6',
    'Gred S5',
    'Gred S3',
    'Gred S2',
    'Gred S1',
    'Gred FA6',
    'Gred FA5',
    'Gred FT2',
    'Gred FT1',
    'Gred N29',
    'Gred N22',
    'Gred W32',
    'Gred W29',
    'Gred W19',
    # Malay concepts
    'Malaysiana',
    'Koleksi Kelantan',
    'Pesta Buku',
    'Hari Iqra',
    'Hari Kebangsaan',
    'Hari Malaysia'
]

# Deduplicate and sort by length descending
terms_to_bold = sorted(list(set(terms_to_bold)), key=len, reverse=True)

def bold_paragraph(para: str) -> str:
    # Do not process headings, table rows, images, horizontal rules
    if not para.strip() or para.strip().startswith(('#', '|', '![', '*Figure', '---')):
        return para

    # Temporarily hide existing bold and markdown links
    placeholders = {}
    def repl_existing(m):
        key = f"__PH_{len(placeholders)}__"
        placeholders[key] = m.group(0)
        return key

    # Protect markdown links [text](url)
    p = re.sub(r'\[.*?\]\(.*?\)', repl_existing, para)
    # Protect existing bold **...**
    p = re.sub(r'\*\*.*?\*\*', repl_existing, p)

    # Now replace each term
    for term in terms_to_bold:
        # Match whole term safely
        escaped = re.escape(term)
        # Use word boundaries if term starts/ends with alphanumeric
        pattern = r'(?<![A-Za-z0-9])' + escaped + r'(?![A-Za-z0-9])'
        p = re.sub(pattern, f"**{term}**", p)

    # Restore placeholders
    for key, val in reversed(placeholders.items()):
        p = p.replace(key, val)

    return p

# Test on text
lines = text.splitlines()
new_lines = []
for line in lines:
    new_lines.append(bold_paragraph(line))

new_text = '\n'.join(new_lines)
print('Total characters before:', len(text), 'after:', len(new_text))

# Audit each chapter
chapters = {
    "Chapter 1": re.search(r"# 1\.0 INTRODUCTION.*?(?=# 2\.0|\Z)", new_text, re.DOTALL),
    "Chapter 2": re.search(r"# 2\.0 ORGANIZATIONAL INFORMATION.*?(?=# 3\.0|\Z)", new_text, re.DOTALL),
    "Chapter 3": re.search(r"# 3\.0 INDUSTRIAL TRAINING ACTIVITIES.*?(?=# 4\.0|\Z)", new_text, re.DOTALL),
    "Chapter 4": re.search(r"# 4\.0 LEARNING OUTCOMES AND ACHIEVEMENTS.*?(?=# 5\.0|\Z)", new_text, re.DOTALL),
    "Chapter 5": re.search(r"# 5\.0 RECOMMENDATIONS AND CONCLUSION.*?(?=# REFERENCES|\Z)", new_text, re.DOTALL),
}

for name, match in chapters.items():
    ch_text = match.group(0)
    lines_ch = [l.strip() for l in ch_text.splitlines() if l.strip() and not l.strip().startswith(('#', '|', '![', '*Figure', 'Table', '*Table', '### Table'))]
    prose = '\n\n'.join(lines_ch)
    res = surrogate.analyze(prose)
    print(f"[{name}] Risk={res.estimated_turnitin_risk*100:.1f}% | CV={res.burstiness_cv:.3f} | Openers={res.participial_opener_count} | Aspect={res.progressive_aspect_ratio:.1%}")
