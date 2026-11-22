from pathlib import Path
import shutil

abbrevs = [
    ("AACR2", "Anglo-American Cataloguing Rules, Second Edition", "The older set of international rules that librarians used to write down book details before modern computer rules."),
    ("BTM", "Bahagian Teknologi Maklumat", "The library Information Technology team that fixes computer boxes, cleans screen dust and connects blue internet wires."),
    ("CDIM", "College Diploma in Information Management", "The official college faculty code for the library study course at UiTM."),
    ("DDC", "Dewey Decimal Classification", "A famous number system (like 000 for computers and 300 for society) that gives every book a shelf number so visitors can find it easily."),
    ("ICT", "Information and Communication Technology", "All tools and machines relating to computers, internet cables, software programs and digital files."),
    ("ILS", "Integrated Library System", "The big library computer program that tracks book titles, visitor cards, borrowed books and returned items."),
    ("IM144", "Diploma in Library Informatics", "The academic diploma study programme taken by the student at UiTM Cawangan Kedah."),
    ("IML310", "Library Fieldworks", "The eight-week practical training class where students leave college to work inside a real library."),
    ("ISBN", "International Standard Book Number", "The special 13-digit barcode number printed on the back cover of every published book in the world."),
    ("Koha", "Koha Open-Source Integrated Library System", "The free web-based computer system used by Penang Public Library to catalog books and lend them to readers."),
    ("LAN", "Local Area Network", "The high-speed computer cables connecting all staff PCs, library servers and public computers together inside the building."),
    ("LCSH", "Library of Congress Subject Headings", "Standardized topic words used by cataloguers around the world to describe what a book is about."),
    ("MARC21", "Machine-Readable Cataloging (Format 21)", "A special computer format using numbered tags (like 100 for author and 245 for title) so computers can read book details."),
    ("MQA", "Malaysian Qualifications Agency", "The national government agency in Malaysia that checks college courses to ensure high learning quality."),
    ("OPAC", "Online Public Access Catalog", "The library search website where visitors can search for book titles on screens to see if they are on the shelf."),
    ("PC", "Personal Computer", "Desktop computers used by library staff for daily office tasks and by public visitors to browse the internet."),
    ("PPAPP", "Perbadanan Perpustakaan Awam Pulau Pinang", "Penang Public Library Corporation, the statutory state library authority in Penang with 46 branch libraries."),
    ("PTAR", "Perpustakaan Tun Abdul Razak", "The main academic university library system of Universiti Teknologi MARA (UiTM)."),
    ("RDA", "Resource Description and Access", "The modern international cataloging standard used today to describe all printed books and digital items."),
    ("RFID", "Radio-Frequency Identification", "Smart wireless electronic stickers inside books that beep at the security gate to stop unborrowed books from leaving."),
    ("UiTM", "Universiti Teknologi MARA", "Malaysia premier public university where the student is pursuing the library diploma."),
    ("URL", "Uniform Resource Locator", "The unique web address used to open websites, web pages and online resources on the internet.")
]

rows_html = "\n".join([
    f"      <tr><td><strong>{a}</strong></td><td>{f}</td><td>{e}</td></tr>"
    for a, f, e in abbrevs
])

html_section = f"""
<section class="preliminary-section" id="section-abbreviations">
  <h2 class="preliminary-heading">LIST OF ABBREVIATIONS</h2>
  <p>This table lists and explains the short forms, acronyms and technical abbreviations used throughout this industrial training report in simple terms.</p>
  <table class="report-table">
    <thead>
      <tr>
        <th style="width: 15%;">Abbreviation</th>
        <th style="width: 35%;">Full Term</th>
        <th style="width: 50%;">Simple Explanation</th>
      </tr>
    </thead>
    <tbody>
{rows_html}
    </tbody>
  </table>
</section>
"""

toc_entry = '<li><a href="#section-abbreviations">LIST OF ABBREVIATIONS</a><span class="toc-dots"></span><span class="toc-page">&mdash;</span></li>\n'

REPO_ROOT = Path(__file__).resolve().parent.parent

for f_path in [
    REPO_ROOT / 'report' / 'IML310-INTERN-REPORT.html',
    REPO_ROOT / 'docs' / 'index.html',
    REPO_ROOT / 'index.html',
    REPO_ROOT / 'report' / 'output' / 'IML310-INTERN-REPORT.html'
]:
    if f_path.exists():
        content = f_path.read_text(encoding='utf-8')
        if 'id="section-abbreviations"' not in content:
            lot_pos = content.find('section-lot')
            if lot_pos != -1:
                lot_end = content.find('</section>', lot_pos)
                if lot_end != -1:
                    insert_pos = lot_end + len('</section>')
                    content = content[:insert_pos] + '\n' + html_section + content[insert_pos:]
            
            lot_toc = content.find('href="#section-lot">LIST OF TABLES</a>')
            if lot_toc != -1:
                li_end = content.find('</li>', lot_toc) + len('</li>')
                content = content[:li_end] + '\n' + toc_entry + content[li_end:]
                
            f_path.write_text(content, encoding='utf-8')
            print(f"Updated {f_path.name} with abbreviations.")
        else:
            print(f"{f_path.name} already has abbreviations.")
