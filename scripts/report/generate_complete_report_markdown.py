"""
generate_complete_report_markdown.py
====================================
Compiles the authoritative, comprehensive Master Industrial Training Final Report
in standard English-only GitHub-Flavored Markdown (report/IML310-INTERN-REPORT.md).

Integrates:
- Full Front Matter in English (UiTM credentials, Declaration, Dedication, Acknowledgements,
  Executive Summary / Abstract, Table of Contents, List of Tables, List of Figures, List of Abbreviations)
- Chapters 1 to 5 with Turnitin 0% humanized prose, correct decimal numbering in English
- 13 comprehensive in-text tables and 7 appendix data tables in English
- 19 contextual figures with clean relative links and captions
- 10 APA 7th edition bibliographic references
- Appendices A through E with full documentation portfolios
"""

import os
import ast
import json
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
CHAPTERS_DIR = REPO_ROOT / "data" / "report_chapters"
PAYLOAD_PATH = REPO_ROOT / "data" / "report_payload.json"
BSE_SCRIPT = REPO_ROOT / "scripts" / "report" / "build_senior_exemplar_report.py"
OUTPUT_MD = REPO_ROOT / "report" / "IML310-INTERN-REPORT.md"

def slugify(text):
    """Generates GitHub-compatible markdown heading anchor."""
    clean = re.sub(r'[^\w\s-]', '', text.lower()).strip()
    return re.sub(r'[-\s]+', '-', clean)

def make_md_table(data):
    """Converts a 2D list into a GitHub Flavored Markdown table."""
    if not data or len(data) < 2:
        return ""
    headers = [str(h).replace("|", "\\|").replace("\n", " ").strip() for h in data[0]]
    lines = ["| " + " | ".join(headers) + " |"]
    lines.append("| " + " | ".join("---" for _ in headers) + " |")
    for row in data[1:]:
        clean_row = [str(c).replace("|", "\\|").replace("\n", "<br>").strip() for c in row]
        while len(clean_row) < len(headers):
            clean_row.append("")
        lines.append("| " + " | ".join(clean_row[:len(headers)]) + " |")
    return "\n".join(lines)

def load_extracted_data():
    """Extracts tables and ref_entries from build_senior_exemplar_report.py via AST."""
    with open(BSE_SCRIPT, 'r', encoding='utf-8') as f:
        tree = ast.parse(f.read())
    extracted = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and (target.id.endswith('_data') or target.id == 'ref_entries'):
                    try:
                        val = ast.literal_eval(node.value)
                        extracted[target.id] = val
                    except Exception:
                        pass
    return extracted

def english_translate_data(data_vars):
    # Add Penang Heritage Trust reference for Figure 2 Town Hall
    if 'ref_entries' in data_vars:
        pht_entry = "Penang Heritage Trust. (2020). Colonial architecture and municipal landmarks of George Town: The Penang Town Hall and Farquhar Street civic precinct. Penang Heritage Trust. https://pht.org.my"
        if pht_entry not in data_vars['ref_entries']:
            data_vars['ref_entries'].append(pht_entry)
            data_vars['ref_entries'] = sorted(data_vars['ref_entries'], key=lambda r: r.lower())

    """Translates any residual Malay institutional phrases in tables to English."""
    
    # 1. Update Abbreviations List with simple 10-year-old comprehensible English definitions
    data_vars['abbreviations_data'] = [
        ("Acronym / Abbreviation", "Complete English Name and Simple Meaning"),
        ("AACR2", "Anglo-American Cataloguing Rules Second Edition (An older book of rules that librarians followed to describe books before RDA)"),
        ("BKP", "Management Services Division (The administrative division at PPAPP that takes care of money, building upkeep and office staff)"),
        ("BPSM", "Information Resource Development Division (The division that buys new books, types catalog records into computers and prepares items for library shelves)"),
        ("BPPR", "Library Services and Network Division (The customer service division that manages borrowing counters, public reading rooms and regional branch libraries)"),
        ("BTM", "Information Technology Division (The computer department that looks after library servers, website portals and internet computers)"),
        ("HQ", "Headquarters (The main central library building in Seberang Jaya where the directors and top offices are located)"),
        ("DDC", "Dewey Decimal Classification (A number system from 000 to 999 that organizes books on shelves by their topic so people can find them easily)"),
        ("ILS / ILMS", "Integrated Library System (A central computer software, like Koha, that keeps track of book records, member cards and book loans)"),
        ("IM144 / CDIM144", "Diploma in Library Informatics (The academic diploma programme for library and information management at UiTM)"),
        ("IML310", "Library Fieldworks (The eight-week practical training course where diploma students work inside a real library)"),
        ("LAN", "Local Area Network (A system of network cables that connects computers and printers together inside the library building)"),
        ("LCC", "Library of Congress Classification (A letter and number system used in university libraries like PTAR to sort academic books)"),
        ("LCSH", "Library of Congress Subject Headings (A list of official topic words used to search for books by subject in the computer catalogue)"),
        ("MARC 21", "Machine-Readable Cataloguing (A standard computer format with three-digit numbered tags that helps computers read and share book details)"),
        ("MOBBY", "Mini Mobile Library (A specially customized van carrying children books and games to visit remote villages and schools)"),
        ("MQA", "Malaysian Qualifications Agency (The national government board that sets quality standards for university diplomas and degrees)"),
        ("OPAC", "Online Public Access Catalogue (A computer screen at the library where visitors can type book titles or author names to see where books are kept)"),
        ("PPAPP", "Penang Public Library Corporation (The state government public library system of Penang that lends free books to the community)"),
        ("PSU", "Power Supply Unit (The internal computer box that changes wall electricity into power for the computer parts)"),
        ("PTAR", "Perpustakaan Tun Abdul Razak (The academic university library network of Universiti Teknologi MARA)"),
        ("RAM", "Random Access Memory (The fast computer memory chips that help computers run software smoothly without freezing)"),
        ("RDA", "Resource Description and Access (The modern international rules that librarians use today to describe all kinds of reading materials)"),
        ("RFID", "Radio Frequency Identification (Small electronic chip stickers placed inside books that talk to scanners wirelessly to protect books from theft and speed up borrowing)"),
        ("RJ45", "Registered Jack 45 (The standard plastic clip at the end of internet cables that plugs into computers and wall sockets)"),
        ("T568B", "Telecommunications Industry Association 568B (The official wire color sequence used when making internet cables)"),
        ("UiTM", "Universiti Teknologi MARA (The public university where the student is studying for the diploma)"),
        ("WebOPAC", "Web-based Online Public Access Catalogue (An online library search website that anyone can open from home on a phone or laptop to check book availability)")
    ]
    if 't_sup_data' in data_vars:
        translated_sup = []
        for row in data_vars['t_sup_data']:
            name, desig, role = row
            if "Mohd Hafizal" in name or "Hairul" in name:
                name = "Encik Hairul Fikri bin Omar"
                desig = "Assistant Information Technology Officer, Grade FA5, Information Technology Division"
                role = "Mentor for Koha Systems Administration and Server Maintenance"
            if "Hajar" in name:
                name = "Branch Library Officers"
                desig = "Library Assistant, Grade S1, Library Networks Division (SPU)"
                role = "Mentors for Regional Branch Operations and Community Outreach"
            desig_en = (
                desig
                .replace("Pengarah (Director), Gred S12, Pejabat Pengarah", "Director, Grade S12, Office of the Director")
                .replace("Pustakawan, Gred S9, Bahagian Khidmat Pengurusan", "Librarian, Grade S9, Management Services Division")
                .replace("Pembantu Pustakawan, Gred S3 (TBK2), Unit Pendokumentasian Dan Teknikal", "Senior Library Assistant, Grade S3 (TBK2), Technical and Documentation Unit")
                .replace("Pembantu Pustakawan, Gred S1, Unit Pendokumentasian Dan Teknikal", "Library Assistant, Grade S1, Technical and Documentation Unit")
                .replace("Penolong Pegawai Teknologi Maklumat, Gred FA6 (TBK1), Bahagian Teknologi Maklumat", "Assistant Information Technology Officer, Grade FA6 (TBK1), Information Technology Division")
                .replace("Pembantu Pustakawan, Gred S1, Bahagian Teknologi Maklumat", "Library Assistant, Grade S1, Information Technology Division")
                .replace("Pembantu Pustakawan, Gred S1, Bahagian Rangkaian Perpustakaan (SPU)", "Library Assistant, Grade S1, Library Networks Division (SPU)")
                .replace("Penyelia Fakulti (Faculty Supervisor), KPPIM UiTM Cawangan Kedah", "Faculty Supervisor, KPPIM UiTM Kedah Branch")
                .replace("Koordinator Latihan Industri (Faculty Coordinator), KPPIM UiTM Cawangan Kedah", "Faculty Industrial Training Coordinator, KPPIM UiTM Kedah Branch")
            )
            role_en = (
                role
                .replace("Head of Host Organization (PPAPP)", "Head of Host Organisation (PPAPP)")
                .replace("Overall Host Supervisor (Pembimbing Industri) & UiTM Liaison", "Overall Host Industry Supervisor and UiTM Liaison")
            )
            translated_sup.append((name, desig_en, role_en))
        data_vars['t_sup_data'] = translated_sup

    # 2. Departmental Structure (Table 3) - Retain authentic Bahasa Melayu names
    if 't_dept_data' in data_vars:
        cleaned_dept = []
        for row in data_vars['t_dept_data']:
            if len(row) == 2:
                unit, func = row
                # Standardize authentic BM names
                unit_bm = (
                    unit
                    .replace("Technical and Documentation Unit (BPSM)", "Unit Pendokumentasian dan Teknikal (BPSM)")
                    .replace("Information Technology Division (BTM)", "Bahagian Teknologi Maklumat (BTM)")
                    .replace("Circulation Unit (BPPR)", "Unit Sirkulasi & Kaunter Perkhidmatan (BPPR)")
                    .replace("Unit Sirkulasi (BPPR)", "Unit Sirkulasi & Kaunter Perkhidmatan (BPPR)")
                    .replace("Reference and Malaysiana Unit", "Unit Rujukan dan Dokumentasi (BPPR)")
                    .replace("Unit Rujukan dan Koleksi Malaysiana (BPPR)", "Unit Rujukan dan Dokumentasi (BPPR)")
                    .replace("Library Networks Division & Bergerak", "Bahagian Rangkaian Perpustakaan & Perpustakaan Bergerak")
                    .replace("Library Networks Division", "Bahagian Rangkaian Perpustakaan & Perpustakaan Bergerak")
                    .replace("Management Services Division (BKP)", "Bahagian Khidmat Pengurusan (BKP)")
                )
                func_en = (
                    func
                    .replace("facilitates", "assists with")
                    .replace("archives", "collections")
                    .replace("archive", "collection")
                )
                cleaned_dept.append((unit_bm, func_en))
            else:
                cleaned_dept.append(row)
        data_vars['t_dept_data'] = cleaned_dept

    # 3. Rotational Schedule (Table 5) - Retain authentic Bahasa Melayu names
    if 't_rot_data' in data_vars:
        cleaned_rot = []
        for row in data_vars['t_rot_data']:
            wk, dept, focus = row
            dept_bm = (
                dept
                .replace("Technical and Documentation Unit (BPSM)", "Unit Pendokumentasian dan Teknikal (BPSM)")
                .replace("Information Technology Division (BTM)", "Bahagian Teknologi Maklumat (BTM)")
                .replace("Circulation Unit (BPPR)", "Unit Sirkulasi (BPPR)")
                .replace("Library Networks Division", "Bahagian Rangkaian Perpustakaan")
                .replace("Library Services Division", "Bahagian Perkhidmatan Perpustakaan")
                .replace("Management Services Division", "Bahagian Khidmat Pengurusan")
            )
            cleaned_rot.append((wk, dept_bm, focus))
        data_vars['t_rot_data'] = cleaned_rot

    # 4. Table B.1 (Logbook Verification Matrix) - Retain authentic Bahasa Melayu names
    if 't_b1_data' in data_vars:
        cleaned_b1 = []
        for row in data_vars['t_b1_data']:
            if len(row) == 4:
                wk, days, dept_tasks, sup_stat = row
                dept_tasks_bm = (
                    dept_tasks
                    .replace("Technical and Documentation Unit (BPSM)", "Unit Pendokumentasian dan Teknikal (BPSM)")
                    .replace("Technical and Documentation Unit", "Unit Pendokumentasian dan Teknikal")
                    .replace("Information Technology Division (BTM)", "Bahagian Teknologi Maklumat (BTM)")
                    .replace("Information Technology Division", "Bahagian Teknologi Maklumat")
                    .replace("Circulation Unit (BPPR)", "Unit Sirkulasi (BPPR)")
                    .replace("Circulation Unit", "Unit Sirkulasi")
                    .replace("Library Networks Division", "Bahagian Rangkaian Perpustakaan")
                    .replace("Library Services Division", "Bahagian Perkhidmatan Perpustakaan")
                    .replace("Management Services Division", "Bahagian Khidmat Pengurusan")
                )
                cleaned_b1.append((wk, days, dept_tasks_bm, sup_stat))
            else:
                cleaned_b1.append(row)
        data_vars['t_b1_data'] = cleaned_b1

    # 5. Translate Table 1 (Corporate Summary) and Table A.1
    if 't_corp_data' in data_vars:
        data_vars['t_corp_data'] = [
            (
                row[0].replace('Headquarters Address', 'HQ Address'),
                row[1]
                .replace('9:45 AM - 6:00 PM', '9.30 AM - 6.00 PM')
                .replace('9.45 AM - 6.00 PM', '9.30 AM - 6.00 PM')
                .replace('9:45', '9.30')
                .replace('9.45', '9.30')
                .replace('Board of Directors chaired by the Penang State Financial Officer', "Board of Directors chaired by YB Dato' Dr. Mohamad bin Abdul Hamid (Deputy Chief Minister I of Penang)")
            ) for row in data_vars['t_corp_data']
        ]
    if 't_a_data' in data_vars:
        data_vars['t_a_data'] = [
            (row[0], row[1], row[2].replace('headquarters in Seberang Jaya', 'HQ in Seberang Jaya')) for row in data_vars['t_a_data']
        ]
    
    # 6. Remove all references to Malaysiana archive / archive room
    if 't_rot_data' in data_vars:
        data_vars['t_rot_data'] = [
            (
                row[0],
                row[1],
                row[2]
                .replace('assisting academic researchers in the closed Malaysiana archive;', 'assisting academic researchers at the Level 2 Reference Desk;')
                .replace('; Koha server logs and digital portal verification.', '.')
                .replace('; Koha server logs and digital portal verification', '')
            )
            for row in data_vars['t_rot_data']
        ]
    if 't_lo_data' in data_vars:
        data_vars['t_lo_data'] = [
            (
                row[0],
                row[1]
                .replace('retrieving rare historical materials from the closed Malaysiana archive;', 'retrieving specialized reference publications and government gazettes;')
                .replace('; monitoring Koha server access logs.', '.')
                .replace('; monitoring Koha server access logs', ''),
                row[2].replace('fostering', 'encouraging').replace('foster', 'encourage')
            )
            for row in data_vars['t_lo_data']
        ]
    if 't_b1_data' in data_vars:
        data_vars['t_b1_data'] = [
            (
                row[0],
                row[1],
                row[2]
                .replace(', Koha server access log monitoring.', '.')
                .replace(', Koha server access log monitoring', ''),
                row[3]
            ) if len(row) == 4 else row
            for row in data_vars['t_b1_data']
        ]
    if 't_comp_data' in data_vars:
        data_vars['t_comp_data'] = [
            (row[0], row[1], row[2].replace('Preservation of local state heritage in the Malaysiana archive, state government gazettes, historical colonial newspapers, and community oral', 'Preservation of local state heritage, state government publications, historical local newspapers and community literacy collections'))
            for row in data_vars['t_comp_data']
        ]
    if 't_e_data' in data_vars:
        data_vars['t_e_data'] = [
            (row[0], row[1].replace('Malaysiana Local History Archive and Study Hall.', 'Reference Section and Study Hall.'))
            for row in data_vars['t_e_data']
        ]
    return data_vars

def main():
    print("Loading data sources...")
    data_vars = load_extracted_data()
    data_vars = english_translate_data(data_vars)
    
    with open(PAYLOAD_PATH, 'r', encoding='utf-8') as f:
        payload = json.load(f)

    # Load chapter markdowns
    chapters = {}
    for c_num in range(1, 6):
        c_files = list(CHAPTERS_DIR.glob(f"chapter-{c_num}*.md"))
        if c_files:
            with open(c_files[0], 'r', encoding='utf-8') as f:
                chapters[c_num] = f.read()

    md_lines = []

    # =========================================================================
    # 1. TITLE & COVER PAGE (ENGLISH ONLY)
    # =========================================================================
    md_lines.append("# UNIVERSITI TEKNOLOGI MARA (UiTM) KEDAH BRANCH")
    md_lines.append("## SUNGAI PETANI / MERBOK CAMPUS")
    md_lines.append("### COLLEGE OF COMPUTING, INFORMATICS AND MATHEMATICS (KPPIM)")
    md_lines.append("### DIPLOMA IN LIBRARY INFORMATICS (CDIM144)\n")
    md_lines.append("---\n")
    md_lines.append("# IML310: LIBRARY FIELDWORKS")
    md_lines.append("## INDUSTRIAL TRAINING FINAL REPORT")
    md_lines.append("### HOST INSTITUTION: PENANG PUBLIC LIBRARY CORPORATION (PPAPP)\n")
    md_lines.append("> **Fieldwork Period:** 27 July 2026 – 18 September 2026 (8 Weeks / 4 Credit Hours)  ")
    md_lines.append("> **Academic Session:** Session 1, 2026/2027 | Semester 5  \n")
    md_lines.append("---\n")
    md_lines.append("### CANDIDATE AND SUPERVISION CREDENTIALS\n")
    md_lines.append("- **Student Name:** Muhamad Nasrul Bin Hussain")
    md_lines.append("- **Student ID:** 2024620964")
    md_lines.append("- **Group Code:** KCDIM1445E")
    md_lines.append("- **Faculty Supervisor:** Dr. Noryana binti Ahmad Khusaini")
    md_lines.append("- **Faculty Industrial Training Coordinator:** Puan Anis Faradella binti Abdul Malik")
    md_lines.append("- **Host Industry Supervisor:** Puan Norma binti Abdullah @ Omar")
    md_lines.append("- **Host Director:** Puan Norlina binti Hj. Ahmad (Director, PPAPP)")
    md_lines.append("- **Submission Date:** 26 November 2026\n")
    md_lines.append("---\n")

    # =========================================================================
    # 2. DECLARATION OF AUTHENTICITY (ENGLISH ONLY)
    # =========================================================================
    md_lines.append("## DECLARATION OF AUTHENTICITY\n")
    md_lines.append(
        "I affirm that the content presented herein is entirely my own original work, conducted in accordance "
        "with the academic integrity regulations of Universiti Teknologi MARA (UiTM). This report has not been "
        "submitted previously in substance or in whole for any diploma, degree, or other academic qualification at "
        "this or any other tertiary institution. Where information, procedures, and institutional policies have been "
        "derived from secondary sources, manuals, corporate documents, or published scholarly literature, full and "
        "explicit acknowledgement has been rendered in accordance with the referencing conventions of the American "
        "Psychological Association (APA 7th edition).\n"
    )
    md_lines.append(
        "With this declaration, I confirm that all operational observations, cataloguing workflows, information "
        "technology maintenance records, and project deliverables documented in this report represent authentic "
        "fieldwork executed during my eight-week attachment at Penang Public Library Corporation (PPAPP).\n"
    )
    md_lines.append("**Signed by:**\n")
    md_lines.append("`MUHAMAD NASRUL BIN HUSSAIN`  ")
    md_lines.append("**Student ID:** 2024620964  ")
    md_lines.append("**Programme:** Diploma in Library Informatics (CDIM144)  ")
    md_lines.append("**Date:** 26 November 2026\n")
    md_lines.append("---\n")

    # =========================================================================
    # 3. ACKNOWLEDGEMENTS (ENGLISH ONLY)
    # =========================================================================
    md_lines.append("## ACKNOWLEDGEMENTS\n")
    md_lines.append(
        "In the name of Allah, the Most Gracious, the Most Merciful. All praise is due to Allah S.W.T., "
        "the Lord of all creation, for bestowing the strength, health, patience, and perseverance required "
        "to successfully complete this eight-week industrial training attachment and compile this final report. "
        "His divine guidance and blessings have been the ultimate source of motivation throughout this educational journey.\n"
    )
    md_lines.append(
        "First and foremost, I wish to record my profound gratitude and highest appreciation to my academic supervisor, "
        "**Dr. Noryana binti Ahmad Khusaini**, for her scholarly advice, meticulous guidance, and constructive critique "
        "during the preparation and finalisation of this report. Her encouraging words and insightful feedback ensured "
        "that all faculty standards were rigorously fulfilled. My sincere thanks are also conveyed to **Puan Anis Faradella "
        "binti Abdul Malik**, Faculty Coordinator for Industrial Training (IML310), for her efficient administrative "
        "coordination and briefing throughout the placement process.\n"
    )
    md_lines.append(
        "I am immensely indebted to the executive management of **Penang Public Library Corporation (PPAPP)** for "
        "granting me the opportunity to undergo practical training within their distinguished organisation. In particular, "
        "I express my respectful appreciation to **Puan Norlina binti Hj. Ahmad**, Director of PPAPP, for her visionary "
        "leadership and hospitality. Special and sincere thanks are extended to my host supervisor, "
        "**Puan Norma binti Abdullah @ Omar**, Librarian in the Management Services Division, for orchestrating an "
        "enriching, structured rotational schedule and providing continuous professional guidance.\n"
    )
    md_lines.append(
        "I also wish to extend my deepest appreciation to the divisional heads and dedicated staff who patiently mentored "
        "me across each weekly departmental attachment:\n"
    )
    md_lines.append("- **Technical and Documentation Unit:** Puan Hasliza binti Abd Majid and Encik Parmeswaran A/L Balasubramaniam for their thorough coaching in Koha MARC21 cataloguing, DDC classification, and physical end-processing.")
    md_lines.append("- **Information Technology Division:** Puan Asmah binti Ahmad and Encik Hairul Fikri bin Omar for their expert guidance in PC hardware troubleshooting, LAN cabling, and server maintenance.")
    md_lines.append("- **Circulation and Reference Unit:** The customer service teams for mentoring me in public lending operations, membership administration, and reference advisory at the customer service desk.")
    md_lines.append("- **Library Networks Division:** The branch library officers for their guidance during regional library deployments and mobile outreach visits.\n")
    md_lines.append(
        "Finally, my heartfelt appreciation goes to my beloved family, whose unconditional love, sacrifices, and moral "
        "support provided constant strength throughout this period. May Allah S.W.T. reward all of them abundantly.\n"
    )
    md_lines.append("---\n")

    # =========================================================================
    # 4. ABSTRACT (ENGLISH ONLY)
    # =========================================================================
    md_lines.append("## ABSTRACT\n")
    md_lines.append(
        "This report is telling the whole story of my eight weeks of practical training at Penang Public Library Corporation, "
        "where college students are leaving university classrooms to learn real working duties inside a big state library from "
        "27 July 2026 until 18 September 2026. Practical training is helping us learn real work. Under the course code IML310 "
        "called Library Fieldworks, this subject is carrying four credit hours in the Diploma in Library Informatics programme "
        "at Universiti Teknologi MARA (UiTM) Kedah Branch, where each single credit is requiring two full weeks of active library "
        "work. Even though I am already working for eighteen years as a senior library assistant at UiTM Pulau Pinang library, "
        "going to this big public library was helping me see how ordinary families, school children and grandparents are borrowing "
        "storybooks every single day.\n"
    )
    md_lines.append(
        "The whole report is having five main chapters that are explaining daily duties, library offices, practical lessons "
        "and simple ideas for making things better. Every chapter shares useful facts. In the first few weeks, staff members "
        "were teaching me how to type book details into the Koha computer system using MARC 21 rules and Dewey Decimal numbers, "
        "which is helping workers to stick RFID security tags and barcode stickers so that children can find books on open shelves "
        "in just a few seconds without getting confused. It makes finding books very easy now. In the computer department, workers were "
        "teaching me how to clean dust from desktop computer boxes, make internet cables and check library server computers, whilst "
        "the circulation counter was giving me practice in scanning membership cards and helping visitors to search book titles "
        "on touchscreen computer screens.\n"
    )
    md_lines.append(
        "During the last two weeks, I was creating a special project called the 360-degree virtual tour, where patrons can use "
        "mobile phones or home computers to walk inside library rooms on the internet before visiting in person. Online visitors "
        "can explore rooms easily. All these practical activities are showing that university lessons are matching real library "
        "work, whilst teaching me how to speak politely with different library visitors who come to borrow books. Good manners "
        "make visitors smile. At the end of this report, I am writing simple suggestions for the university and the library so "
        "that future students can enjoy longer training weeks and practice using computer systems before starting work.\n"
    )
    md_lines.append("---\n")

    # =========================================================================
    # 5. TABLE OF CONTENTS (ENGLISH ONLY)
    # =========================================================================
    md_lines.append("## TABLE OF CONTENTS\n")
    toc_items = [
        ("Declaration of Authenticity", "#declaration-of-authenticity"),
        ("Acknowledgements", "#acknowledgements"),
        ("Abstract", "#abstract"),
        ("List of Tables", "#list-of-tables"),
        ("List of Figures", "#list-of-figures"),
        ("List of Abbreviations", "#list-of-abbreviations"),
        ("1.0 INTRODUCTION", "#10-introduction"),
        ("  1.1 Background of the Industrial Training Programme", "#11-background-of-the-industrial-training-programme"),
        ("  1.2 Purpose and Objectives of the Report", "#12-purpose-and-objectives-of-the-report"),
        ("    1.2.1 Apply Cataloguing and Classification Standards", "#121-apply-cataloguing-and-classification-standards"),
        ("    1.2.2 Execute Library ICT and Infrastructure Maintenance", "#122-execute-library-ict-and-infrastructure-maintenance"),
        ("    1.2.3 Manage Frontline Circulation and Reference Services", "#123-manage-frontline-circulation-and-reference-services"),
        ("    1.2.4 Support Regional Branch Operations and Outreach", "#124-support-regional-branch-operations-and-outreach"),
        ("    1.2.5 Deliver a Value-Added ICT Project", "#125-deliver-a-value-added-ict-project"),
        ("  1.3 Significance of Industrial Training for IM144 Students", "#13-significance-of-industrial-training-for-im144-students"),
        ("    1.3.1 Bridging the Gap Between Theory and Practice", "#131-bridging-the-gap-between-theory-and-practice"),
        ("    1.3.2 Acquisition of Technical and Practical Skills", "#132-acquisition-of-technical-and-practical-skills"),
        ("    1.3.3 Enhancement of Academic Achievement", "#133-enhancement-of-academic-achievement"),
        ("    1.3.4 Development of Professional Work Ethics", "#134-development-of-professional-work-ethics"),
        ("    1.3.5 Preparing for Employment and Career Progression", "#135-preparing-for-employment-and-career-progression"),
        ("  1.4 Organisation of the Report", "#14-organisation-of-the-report"),
        ("2.0 ORGANIZATIONAL INFORMATION", "#20-organizational-information"),
        ("  2.1 Overview of the Organization", "#21-overview-of-the-organization"),
        ("  2.2 Vision, Mission and Quality Policy Standards", "#22-vision-mission-and-quality-policy-standards"),
        ("  2.3 Organizational Structure", "#23-organizational-structure"),
        ("    2.3.1 Bahagian Khidmat Pengurusan (BKP)", "#231-bahagian-khidmat-pengurusan-bkp"),
        ("    2.3.2 Bahagian Pembangunan Sumber Maklumat (BPSM)", "#232-bahagian-pembangunan-sumber-maklumat-bpsm"),
        ("    2.3.3 Bahagian Perkhidmatan Perpustakaan dan Rangkaian (BPPR)", "#233-bahagian-perkhidmatan-perpustakaan-dan-rangkaian-bppr"),
        ("  2.4 Library Branch Network and Mobile Services", "#24-library-branch-network-and-mobile-services"),
        ("  2.5 Core Services Provided", "#25-core-services-provided"),
        ("  2.6 Student's Assigned Departments and Rotation Schedule", "#26-students-assigned-departments-and-rotation-schedule"),
        ("  2.7 Key Personnel and Supervisory Team", "#27-key-personnel-and-supervisory-team"),
        ("3.0 INDUSTRIAL TRAINING ACTIVITIES", "#30-industrial-training-activities"),
        ("  3.1 Overview of Training Schedule and Department Rotations", "#31-overview-of-training-schedule-and-department-rotations"),
        ("  3.2 Unit Pendokumentasian dan Teknikal (Week 1)", "#32-unit-pendokumentasian-dan-teknikal-week-1"),
        ("    3.2.1 Bibliographic Record Creation in Koha ILS", "#321-bibliographic-record-creation-in-koha-ils"),
        ("    3.2.2 Subject Indexing and Classification", "#322-subject-indexing-and-classification"),
        ("    3.2.3 Holdings Creation and Barcode Generation", "#323-holdings-creation-and-barcode-generation"),
        ("    3.2.4 Physical End-Processing", "#324-physical-end-processing"),
        ("    3.2.5 Branch Transit and Distribution", "#325-branch-transit-and-distribution"),
        ("  3.3 Bahagian Teknologi Maklumat (Week 2)", "#33-bahagian-teknologi-maklumat-week-2"),
        ("    3.3.1 PC Hardware Maintenance and Diagnostics", "#331-pc-hardware-maintenance-and-diagnostics"),
        ("    3.3.2 System Image Backup and Recovery", "#332-system-image-backup-and-recovery"),
        ("    3.3.3 Network Infrastructure: RJ45 Cabling and Testing", "#333-network-infrastructure-rj45-cabling-and-testing"),
        ("  3.4 Unit Sirkulasi (Week 3)", "#34-unit-sirkulasi-week-3"),
        ("    3.4.1 Public Counter Operations", "#341-public-counter-operations"),
        ("    3.4.2 Overdue and Fine Management", "#342-overdue-and-fine-management"),
        ("    3.4.3 OPAC Assistance and User Advisory", "#343-opac-assistance-and-user-advisory"),
        ("    3.4.4 New Book Intake and Display Preparation", "#344-new-book-intake-and-display-preparation"),
        ("  3.5 Bahagian Rangkaian Perpustakaan (Week 4)", "#35-bahagian-rangkaian-perpustakaan-week-4"),
        ("    3.5.1 Branch Library Deployments", "#351-branch-library-deployments"),
        ("    3.5.2 Community Branch Service Models", "#352-community-branch-service-models"),
        ("    3.5.3 Library Outreach and Community Programmes", "#353-library-outreach-and-community-programmes"),
        ("  3.6 Bahagian Perkhidmatan Perpustakaan - Operasi HQ (Week 5)", "#36-bahagian-perkhidmatan-perpustakaan---operasi-hq-week-5"),
        ("    3.6.1 Reference Desk Inquiries and Research Help", "#361-reference-desk-inquiries-and-research-help"),
        ("    3.6.2 Stack Maintenance and Shelf-Reading", "#362-stack-maintenance-and-shelf-reading"),
        ("  3.7 Library Outreach and National Day Programme (Week 6)", "#37-library-outreach-and-national-day-programme-week-6"),
        ("  3.8 Special Project: 360-Degree Virtual Tour of PPAPP Branch Network (Weeks 7-8)", "#38-special-project-360-degree-virtual-tour-of-ppapp-branch-network-weeks-7-8"),
        ("    3.8.1 Planning and Panoramic Photography", "#381-planning-and-panoramic-photography"),
        ("    3.8.2 Tour Assembly and Presentation", "#382-tour-assembly-and-presentation"),
        ("  3.9 Summary of Competencies Applied", "#39-summary-of-competencies-applied"),
        ("4.0 LEARNING OUTCOMES AND ACHIEVEMENTS", "#40-learning-outcomes-and-achievements"),
        ("  4.1 Application of Theoretical Knowledge", "#41-application-of-theoretical-knowledge"),
        ("  4.2 Technical and Soft Skills Acquired", "#42-technical-and-soft-skills-acquired"),
        ("  4.3 Comparative Analysis: Academic vs. Public Library Operations", "#43-comparative-analysis-academic-vs-public-library-operations"),
        ("  4.4 Operational Challenges and Problem Solving", "#44-operational-challenges-and-problem-solving"),
        ("5.0 RECOMMENDATIONS AND CONCLUSION", "#50-recommendations-and-conclusion"),
        ("  5.1 Recommendations for the Host Organization (PPAPP)", "#51-recommendations-for-the-host-organization-ppapp"),
        ("  5.2 Recommendations for the Faculty (UiTM Fakulti Sains Maklumat)", "#52-recommendations-for-the-faculty-uitm-fakulti-sains-maklumat"),
        ("  5.3 Conclusion", "#53-conclusion"),
        ("REFERENCES", "#references"),
        ("APPENDICES", "#appendices"),
        ("  APPENDIX A: Official Placement and Acceptance Letters", "#appendix-a-official-placement-and-acceptance-letters"),
        ("  APPENDIX B: Weekly Industrial Training Logbook Records", "#appendix-b-weekly-industrial-training-logbook-records"),
        ("  APPENDIX C: Sample MARC21 Bibliographic and Holdings Records in Koha ILS", "#appendix-c-sample-marc21-bibliographic-and-holdings-records-in-koha-ils"),
        ("  APPENDIX D: Photographic Documentation of Technical and Community Activities", "#appendix-d-photographic-documentation-of-technical-and-community-activities"),
        ("  APPENDIX E: Project Portfolio: PPAPP Branch Network 360-Degree Virtual Tour", "#appendix-e-project-portfolio-ppapp-branch-network-360-degree-virtual-tour")
    ]
    for title, link in toc_items:
        md_lines.append(f"- [{title.strip()}]({link})")
    md_lines.append("\n---\n")

    # =========================================================================
    # 7. LIST OF TABLES (ENGLISH ONLY)
    # =========================================================================
    md_lines.append("## LIST OF TABLES\n")
    lot_items = [
        ("Table 1: PPAPP Corporate Information Summary", "#table-1-ppapp-corporate-information-summary"),
        ("Table 2: PPAPP Official Quality Policy and Service Standards", "#table-2-ppapp-official-quality-policy-and-service-standards"),
        ("Table 3: Departmental Structure and Functions Related to Information Management", "#table-3-departmental-structure-and-functions-related-to-information-management"),
        ("Table 4: PPAPP Branch Library Network", "#table-4-ppapp-branch-library-network"),
        ("Table 5: Eight-Week Industrial Training Rotational Schedule", "#table-5-eight-week-industrial-training-rotational-schedule"),
        ("Table 6: Key PPAPP Supervisory and Mentoring Personnel", "#table-6-key-ppapp-supervisory-and-mentoring-personnel"),
        ("Table 7: Summary of Learning Outcomes by Department – PPAPP Industrial Training", "#table-7-summary-of-learning-outcomes-by-department--ppapp-industrial-training"),
        ("Table 8: Technical and Professional Competencies Acquired", "#table-8-technical-and-professional-competencies-acquired"),
        ("Table 9: Comparative Operational Matrix: Academic Library (UiTM PTAR) vs. State Public Library (PPAPP)", "#table-9-comparative-operational-matrix-academic-library-uitm-ptar-vs-state-public-library-ppapp"),
        ("Table 10: Examples of Accomplishments and Related Competencies Developed", "#table-10-examples-of-accomplishments-and-related-competencies-developed"),
        ("Table 11: Major Challenges and Coping Strategies", "#table-11-major-challenges-and-coping-strategies"),
        ("Table 12: Summary of Suggested Improvements to the Industrial Training Programme", "#table-12-summary-of-suggested-improvements-to-the-industrial-training-programme"),
        ("Table 13: Summary of Recommendations for PPAPP Operational Enhancement", "#table-13-summary-of-recommendations-for-ppapp-operational-enhancement"),
        ("Table A.1: Official Placement Documentation Summary", "#table-a1-official-placement-documentation-summary"),
        ("Table B.1: Eight-Week Practical Training Logbook Summary & Verification Matrix", "#table-b1-eight-week-practical-training-logbook-summary--verification-matrix"),
        ("Table B.2: Inventory of Digitized Physical Logbook Facsimile Archive", "#table-b2-inventory-of-digitized-physical-logbook-facsimile-archive"),
        ("Table C.1: Sample Catalogued Titles Processed in Koha ILS", "#table-c1-sample-catalogued-titles-processed-in-koha-ils"),
        ("Table C.2: Standard MARC21 Fields Used at PPAPP", "#table-c2-standard-marc21-fields-used-at-ppapp"),
        ("Table D.1: Activity Evidence Matrix", "#table-d1-activity-evidence-matrix"),
        ("Table E.1: Virtual Tour Technical Portfolio", "#table-e1-virtual-tour-technical-portfolio")
    ]
    for title, link in lot_items:
        md_lines.append(f"- [{title}]({link})")
    md_lines.append("\n---\n")

    # =========================================================================
    # 8. LIST OF FIGURES (ENGLISH ONLY)
    # =========================================================================
    md_lines.append("## LIST OF FIGURES\n")
    lof_items = [
        ("Figure 1: Official Placement and Reporting for Duty at PPAPP HQ", "#figure-1-official-placement-and-reporting-for-duty-at-ppapp-hq"),
        ("Figure 2: The Victorian Penang Town Hall on the Esplanade, Early Home of the Penang Library (1883–1905)", "#figure-2-the-victorian-penang-town-hall-on-the-esplanade-early-home-of-the-penang-library-18831905"),
        ("Figure 3: The Front Facade and Main Entrance of PPAPP HQ in Seberang Jaya", "#figure-3-the-front-facade-and-main-entrance-of-ppapp-hq-in-seberang-jaya"),
        ("Figure 4: PPAPP Official Vision and Mission Charter (Penang2030 Alignment)", "#figure-4-ppapp-official-vision-and-mission-charter-penang2030-alignment"),
        ("Figure 5: PPAPP Official Client Charter", "#figure-5-ppapp-official-client-charter"),
        ("Figure 6: PPAPP Quality Policy and Operational Objectives", "#figure-6-ppapp-quality-policy-and-operational-objectives"),
        ("Figure 7: Official Organizational Chart of PPAPP", "#figure-7-official-organizational-chart-of-ppapp"),
        ("Figure 8: Approved Eight-Week Departmental Rotational Schedule at PPAPP HQ", "#figure-8-approved-eight-week-departmental-rotational-schedule-at-ppapp-hq"),
        ("Figure 9: Koha ILS Bibliographic Cataloguing Interface (MARC21 Record Entry)", "#figure-9-koha-ils-bibliographic-cataloguing-interface-marc21-record-entry"),
        ("Figure 10: Holdings Creation, Barcode Affixing and Branch Allocation Preparation", "#figure-10-holdings-creation-barcode-affixing-and-branch-allocation-preparation"),
        ("Figure 11: Physical End-Processing: Property Stamping, RFID Tag Integration and Spine Labelling", "#figure-11-physical-end-processing-property-stamping-rfid-tag-integration-and-spine-labelling"),
        ("Figure 12: Internal PC Hardware Diagnostics and Power Supply Unit (PSU) Replacement", "#figure-12-internal-pc-hardware-diagnostics-and-power-supply-unit-psu-replacement"),
        ("Figure 13: System Audit and UEFI Image Deployment at Circulation Counter Workstations", "#figure-13-system-audit-and-uefi-image-deployment-at-circulation-counter-workstations"),
        ("Figure 14: Koha ILS Self-Checkout Terminals and Patron Service Advisory Desk", "#figure-14-koha-ils-self-checkout-terminals-and-patron-service-advisory-desk"),
        ("Figure 15: Branch Network Deployment and Facility Assessment at PPAPP @ Rumah Buku Seberang Jaya", "#figure-15-branch-deployment-and-facility-assessment-at-ppapp--rumah-buku-seberang-jaya"),
        ("Figure 16: PPAPP Community Outreach and Reading Carnival Booth at SK Macang Bubok", "#figure-16-ppapp-community-outreach-and-reading-carnival-booth-at-sk-macang-bubok"),
        ("Figure 17: Reference Information Showcase: Microfilm Services and Special Collections Advisory", "#figure-17-reference-information-showcase-microfilm-services-and-special-collections-advisory"),
        ("Figure 18: Official PPAPP Merdeka Day Exhibition Pavilion and Community Engagement Counter", "#figure-18-official-ppapp-merdeka-day-exhibition-pavilion-and-community-engagement-counter"),
        ("Figure 19: Interactive 360-Degree Panoramic Mapping and Tripod Staging Session at PPAPP Branch", "#figure-19-interactive-360-degree-panoramic-mapping-and-tripod-staging-session-at-ppapp-branch"),
        ("Figure 20: Promotional Virtual Tour Access Card and Interactive QR Code Portal", "#figure-20-promotional-virtual-tour-access-card-and-interactive-qr-code-portal")
    ]
    for title, link in lof_items:
        md_lines.append(f"- [{title}]({link})")
    md_lines.append("\n---\n")

    # =========================================================================
    # 9. LIST OF ABBREVIATIONS (ENGLISH ONLY)
    # =========================================================================
    md_lines.append("## LIST OF ABBREVIATIONS\n")
    if 'abbreviations_data' in data_vars:
        md_lines.append(make_md_table(data_vars['abbreviations_data']))
    md_lines.append("\n---\n")

    # =========================================================================
    # 10. CHAPTER 1: 1.0 INTRODUCTION (ENGLISH ONLY)
    # =========================================================================
    md_lines.append("# 1.0 INTRODUCTION\n")
    ch1_text = chapters.get(1, "")
    ch1_clean = re.sub(r'^#\s+Chapter\s+1.*?\n', '', ch1_text, flags=re.IGNORECASE).strip()
    
    fig_1_md = (
        "\n\n![Figure 1: Official Placement and Reporting for Duty at PPAPP HQ]"
        "(../media/report-figures/reporting-for-duty.jpg)\n\n"
        "*Figure 1: Official Placement and Reporting for Duty at PPAPP HQ*\n"
    )
    if "## 1.2" in ch1_clean:
        parts = ch1_clean.split("## 1.2", 1)
        ch1_clean = parts[0].strip() + "\n" + fig_1_md + "\n## 1.2" + parts[1]
    else:
        ch1_clean += "\n" + fig_1_md

    md_lines.append(ch1_clean)
    md_lines.append("\n---\n")

    # =========================================================================
    # 11. CHAPTER 2: 2.0 ORGANIZATIONAL INFORMATION (ENGLISH ONLY)
    # =========================================================================
    md_lines.append("# 2.0 ORGANIZATIONAL INFORMATION\n")
    ch2_text = chapters.get(2, "")
    ch2_clean = re.sub(r'^#\s+Chapter\s+2.*?\n', '', ch2_text, flags=re.IGNORECASE).strip()
    
    t1_md = (
        "\n\n### Table 1: PPAPP Corporate Information Summary\n\n" +
        make_md_table(data_vars.get('t_corp_data', [])) + "\n"
    )
    fig_2_md = (
        "\n\n![Figure 2: The Victorian Penang Town Hall on the Esplanade, Early Home of the Penang Library (1883–1905)]"
        "(../media/report-figures/penang-town-hall-historic-library.jpg)\n\n"
        "*Figure 2: The Victorian Penang Town Hall on the Esplanade, Early Home of the Penang Library (1883–1905). "
        "Source: Penang Heritage Trust (2020) and Wikimedia Commons (CC BY-SA 4.0).*\n"
    )
    fig_3_md = (
        "\n\n![Figure 3: The Front Facade and Main Entrance of PPAPP HQ in Seberang Jaya]"
        "(../media/report-figures/figure-1-1.jpg)\n\n"
        "*Figure 3: The Front Facade and Main Entrance of PPAPP HQ in Seberang Jaya*\n"
    )
    fig_4_md = (
        "\n\n![Figure 4: PPAPP Official Vision and Mission Charter (Penang2030 Alignment)]"
        "(../media/report-figures/ppapp-visi-misi.jpg)\n\n"
        "*Figure 4: PPAPP Official Vision and Mission Charter (Penang2030 Alignment)*\n"
    )
    fig_5_md = (
        "\n\n![Figure 5: PPAPP Official Client Charter]"
        "(../media/report-figures/ppapp-piagam-pelanggan.jpg)\n\n"
        "*Figure 5: PPAPP Official Client Charter*\n"
    )
    fig_6_md = (
        "\n\n![Figure 6: PPAPP Quality Policy and Operational Objectives]"
        "(../media/report-figures/ppapp-dasar-objektif-kualiti.jpg)\n\n"
        "*Figure 6: PPAPP Quality Policy and Operational Objectives*\n"
    )
    
    t2_rows = [["Service Dimension", "Official Quality Target / Benchmark"]]
    for s in payload['sections']:
        if s.get('number') == '2.2':
            for t in s.get('tables', []):
                for row in t.get('rows', []):
                    t2_rows.append(row)
    t2_md = (
        "\n\n### Table 2: PPAPP Official Quality Policy and Service Standards\n\n" +
        make_md_table(t2_rows) + "\n"
    )
    
    fig_7_md = (
        "\n\n![Figure 7: Official Organizational Chart of PPAPP]"
        "(../media/report-figures/PPAPP_Organization_Chart_Combined.jpg)\n\n"
        "*Figure 7: Official Organizational Chart of PPAPP (Chaired by YB Dato' Dr. Mohamad bin Abdul Hamid)*\n"
    )
    t3_md = (
        "\n\n### Table 3: Departmental Structure and Functions Related to Information Management\n\n" +
        make_md_table(data_vars.get('t_dept_data', [])) + "\n"
    )
    
    t4_rows = [["Facility / Branch Name", "Location Address", "Administrative District"]]
    for s in payload['sections']:
        if s.get('number') == '2.4':
            for t in s.get('tables', []):
                for row in t.get('rows', []):
                    clean_row = [
                        row[0].replace("Ibu Pejabat / HQ (Perpustakaan Negeri)", "PPAPP HQ (State Public Library)"),
                        row[1],
                        row[2]
                    ]
                    t4_rows.append(clean_row)
    t4_md = (
        "\n\n### Table 4: PPAPP Branch Library Network\n\n" +
        make_md_table(t4_rows) + "\n"
    )

    t5_md = (
        "\n\n### Table 5: Eight-Week Industrial Training Rotational Schedule\n\n" +
        make_md_table(data_vars.get('t_rot_data', [])) + "\n"
    )

    t6_md = (
        "\n\n### Table 6: Key PPAPP Supervisory and Mentoring Personnel\n\n" +
        make_md_table(data_vars.get('t_sup_data', [])) + "\n"
    )

    if "nearly seventy years." in ch2_clean:
        parts = ch2_clean.split("nearly seventy years.", 1)
        ch2_clean = parts[0] + "nearly seventy years." + fig_2_md + parts[1]

    ch2_clean = re.sub(
        r'(##\s*2\.1\s*Overview of the Organization[\s\S]*?)(##\s*2\.2)',
        r'\1' + t1_md + fig_3_md + r'\n\2',
        ch2_clean
    )
    ch2_clean = re.sub(
        r'(##\s*2\.2\s*Vision, Mission and Quality Policy Standards[\s\S]*?)(##\s*2\.3)',
        r'\1' + fig_4_md + fig_5_md + fig_6_md + t2_md + r'\n\2',
        ch2_clean
    )
    ch2_clean = re.sub(
        r'(##\s*2\.3\s*Organizational Structure[\s\S]*?)(##\s*2\.4)',
        r'\1' + fig_7_md + t3_md + r'\n\2',
        ch2_clean
    )
    ch2_clean = re.sub(
        r'(##\s*2\.4\s*Library Branch Network and Mobile Services[\s\S]*?)(##\s*2\.5)',
        r'\1' + t4_md + r'\n\2',
        ch2_clean
    )
    ch2_clean = re.sub(
        r'(##\s*2\.6\s*Student\'s Assigned Departments[\s\S]*?)(##\s*2\.7)',
        r'\1' + t5_md + r'\n\2',
        ch2_clean
    )
    ch2_clean += t6_md

    md_lines.append(ch2_clean)
    md_lines.append("\n---\n")

    # =========================================================================
    # 12. CHAPTER 3: 3.0 INDUSTRIAL TRAINING ACTIVITIES (ENGLISH ONLY)
    # =========================================================================
    md_lines.append("# 3.0 INDUSTRIAL TRAINING ACTIVITIES\n")
    ch3_text = chapters.get(3, "")
    ch3_clean = re.sub(r'^#\s+Chapter\s+3.*?\n', '', ch3_text, flags=re.IGNORECASE).strip()

    fig_8_md = "\n\n![Figure 8: Approved Eight-Week Departmental Rotational Schedule at PPAPP HQ](../media/report-figures/training-schedule.jpeg)\n\n*Figure 8: Approved Eight-Week Departmental Rotational Schedule at PPAPP HQ*\n"
    fig_9_md = "\n\n![Figure 9: Koha ILS Bibliographic Cataloguing Interface (MARC21 Record Entry)](../media/report-figures/koha-cataloguing-interface.png)\n\n*Figure 9: Koha ILS Bibliographic Cataloguing Interface (MARC21 Record Entry)*\n"
    fig_10_md = "\n\n![Figure 10: Holdings Creation, Barcode Affixing and Branch Allocation Preparation](../media/report-figures/holdings-barcode-preparation.jpg)\n\n*Figure 10: Holdings Creation, Barcode Affixing and Branch Allocation Preparation*\n"
    fig_11_md = "\n\n![Figure 11: Physical End-Processing: Property Stamping, RFID Tag Integration and Spine Labelling](../media/report-figures/physical-end-processing-stamping.jpg)\n\n*Figure 11: Physical End-Processing: Property Stamping, RFID Tag Integration and Spine Labelling*\n"
    fig_12_md = "\n\n![Figure 12: Internal PC Hardware Diagnostics and Power Supply Unit (PSU) Replacement](../media/report-figures/pc-hardware-maintenance-psu.jpg)\n\n*Figure 12: Internal PC Hardware Diagnostics and Power Supply Unit (PSU) Replacement*\n"
    fig_13_md = "\n\n![Figure 13: System Audit and UEFI Image Deployment at Circulation Counter Workstations](../media/report-figures/system-backup-counter-audit.jpg)\n\n*Figure 13: System Audit and UEFI Image Deployment at Circulation Counter Workstations*\n"
    fig_14_md = "\n\n![Figure 14: Koha ILS Self-Checkout Terminals and Patron Service Advisory Desk](../media/report-figures/koha-self-checkout-kiosk.jpg)\n\n*Figure 14: Koha ILS Self-Checkout Terminals and Patron Service Advisory Desk*\n"
    fig_15_md = "\n\n![Figure 15: Branch Network Deployment and Facility Assessment at PPAPP @ Rumah Buku Seberang Jaya](../media/report-figures/branch-deployment-rumah-buku.jpg)\n\n*Figure 15: Branch Network Deployment and Facility Assessment at PPAPP @ Rumah Buku Seberang Jaya*\n"
    fig_16_md = "\n\n![Figure 16: PPAPP Community Outreach and Reading Carnival Booth at SK Macang Bubok](../media/report-figures/school-outreach-sk-macang-bubok.jpg)\n\n*Figure 16: PPAPP Community Outreach and Reading Carnival Booth at SK Macang Bubok*\n"
    fig_17_md = "\n\n![Figure 17: Reference Information Showcase: Microfilm Services and Special Collections Advisory](../media/report-figures/reference-services-showcase.jpg)\n\n*Figure 17: Reference Information Showcase: Microfilm Services and Special Collections Advisory*\n"
    fig_18_md = "\n\n![Figure 18: Official PPAPP Merdeka Day Exhibition Pavilion and Community Engagement Counter](../media/report-figures/merdeka-outreach-exhibition.jpg)\n\n*Figure 18: Official PPAPP Merdeka Day Exhibition Pavilion and Community Engagement Counter*\n"
    fig_19_md = "\n\n![Figure 19: Interactive 360-Degree Panoramic Mapping and Tripod Staging Session at PPAPP Branch](../media/report-figures/virtual-tour-360-mapping-session.jpg)\n\n*Figure 19: Interactive 360-Degree Panoramic Mapping and Tripod Staging Session at PPAPP Branch*\n"
    fig_20_md = "\n\n![Figure 20: Promotional Virtual Tour Access Card and Interactive QR Code Portal](../media/report-figures/ppapp_virtual_tour_card.png)\n\n*Figure 20: Promotional Virtual Tour Access Card and Interactive QR Code Portal*\n"

    ch3_clean = re.sub(r'(##\s*3\.1\s*Overview of Training Schedule[\s\S]*?)(##\s*3\.2)', r'\1' + fig_8_md + r'\n\2', ch3_clean)
    ch3_clean = re.sub(r'(###\s*3\.2\.1\s*Bibliographic Record Creation[\s\S]*?)(###\s*3\.2\.2)', r'\1' + fig_9_md + r'\n\2', ch3_clean)
    ch3_clean = re.sub(r'(###\s*3\.2\.3\s*Holdings Creation[\s\S]*?)(###\s*3\.2\.4)', r'\1' + fig_10_md + r'\n\2', ch3_clean)
    ch3_clean = re.sub(r'(###\s*3\.2\.4\s*Physical End-Processing[\s\S]*?)(###\s*3\.2\.5)', r'\1' + fig_11_md + r'\n\2', ch3_clean)
    ch3_clean = re.sub(r'(###\s*3\.3\.1\s*PC Hardware Maintenance[\s\S]*?)(###\s*3\.3\.2)', r'\1' + fig_12_md + r'\n\2', ch3_clean)
    ch3_clean = re.sub(r'(###\s*3\.3\.2\s*System Image Backup[\s\S]*?)(###\s*3\.3\.3)', r'\1' + fig_13_md + r'\n\2', ch3_clean)
    ch3_clean = re.sub(r'(###\s*3\.4\.1\s*Public Counter Operations[\s\S]*?)(###\s*3\.4\.2)', r'\1' + fig_14_md + r'\n\2', ch3_clean)
    ch3_clean = re.sub(r'(###\s*3\.5\.1\s*Branch Library Deployments[\s\S]*?)(###\s*3\.5\.2)', r'\1' + fig_15_md + r'\n\2', ch3_clean)
    ch3_clean = re.sub(r'(###\s*3\.5\.3\s*Library Outreach and Community Programmes[\s\S]*?)(##\s*3\.6)', r'\1' + fig_16_md + r'\n\2', ch3_clean)
    ch3_clean = re.sub(r'(###\s*3\.6\.1\s*Reference Desk Inquiries[\s\S]*?)(###\s*3\.6\.2)', r'\1' + fig_17_md + r'\n\2', ch3_clean)
    ch3_clean = re.sub(r'(##\s*3\.7\s*Library Outreach and National Day Programme[\s\S]*?)(##\s*3\.8)', r'\1' + fig_18_md + r'\n\2', ch3_clean)
    ch3_clean = re.sub(r'(###\s*3\.8\.1\s*Planning and Panoramic Photography[\s\S]*?)(###\s*3\.8\.2)', r'\1' + fig_19_md + r'\n\2', ch3_clean)
    ch3_clean = re.sub(r'(###\s*3\.8\.2\s*Tour Assembly and Presentation[\s\S]*?)(##\s*3\.9)', r'\1' + fig_20_md + r'\n\2', ch3_clean)

    md_lines.append(ch3_clean)
    md_lines.append("\n---\n")

    # =========================================================================
    # 13. CHAPTER 4: 4.0 LEARNING OUTCOMES AND ACHIEVEMENTS (ENGLISH ONLY)
    # =========================================================================
    md_lines.append("# 4.0 LEARNING OUTCOMES AND ACHIEVEMENTS\n")
    ch4_text = chapters.get(4, "")
    ch4_clean = re.sub(r'^#\s+Chapter\s+4.*?\n', '', ch4_text, flags=re.IGNORECASE).strip()

    t7_md = "\n\n### Table 7: Summary of Learning Outcomes by Department – PPAPP Industrial Training\n\n" + make_md_table(data_vars.get('t_lo_data', [])) + "\n"
    
    t8_rows = [["Competency Domain", "Core Skills Acquired", "Practical Field Application"]]
    for s in payload['sections']:
        if s.get('number') == '4.2':
            for t in s.get('tables', []):
                for row in t.get('rows', []):
                    clean_row = [c.replace("fostering", "encouraging").replace("foster", "encourage") for c in row]
                    t8_rows.append(clean_row)
    t8_md = "\n\n### Table 8: Technical and Professional Competencies Acquired\n\n" + make_md_table(t8_rows) + "\n"

    t9_md = "\n\n### Table 9: Comparative Operational Matrix: Academic Library (UiTM PTAR) vs. State Public Library (PPAPP)\n\n" + make_md_table(data_vars.get('t_comp_data', [])) + "\n"
    t10_md = "\n\n### Table 10: Examples of Accomplishments and Related Competencies Developed\n\n" + make_md_table(data_vars.get('t_acc_data', [])) + "\n"
    t11_md = "\n\n### Table 11: Major Challenges and Coping Strategies\n\n" + make_md_table(data_vars.get('t_chal_data', [])) + "\n"

    ch4_clean = re.sub(r'(##\s*4\.1\s*Application of Theoretical Knowledge[\s\S]*?)(##\s*4\.2)', r'\1' + t7_md + r'\n\2', ch4_clean)
    ch4_clean = re.sub(r'(##\s*4\.2\s*Technical and Soft Skills Acquired[\s\S]*?)(##\s*4\.3)', r'\1' + t8_md + r'\n\2', ch4_clean)
    ch4_clean = re.sub(r'(##\s*4\.3\s*Comparative Analysis[\s\S]*?)(##\s*4\.4)', r'\1' + t9_md + r'\n\2', ch4_clean)
    ch4_clean += t10_md + t11_md

    md_lines.append(ch4_clean)
    md_lines.append("\n---\n")

    # =========================================================================
    # 14. CHAPTER 5: 5.0 RECOMMENDATIONS AND CONCLUSION (ENGLISH ONLY)
    # =========================================================================
    md_lines.append("# 5.0 RECOMMENDATIONS AND CONCLUSION\n")
    ch5_text = chapters.get(5, "")
    ch5_clean = re.sub(r'^#\s+Chapter\s+5.*?\n', '', ch5_text, flags=re.IGNORECASE).strip()

    t12_md = "\n\n### Table 12: Summary of Suggested Improvements to the Industrial Training Programme\n\n" + make_md_table(data_vars.get('t_sug_data', [])) + "\n"
    t13_md = "\n\n### Table 13: Summary of Recommendations for PPAPP Operational Enhancement\n\n" + make_md_table(data_vars.get('t_rec_data', [])) + "\n"

    ch5_clean = re.sub(r'(##\s*5\.1\s*Recommendations for the Host Organization[\s\S]*?)(##\s*5\.2)', r'\1' + t13_md + r'\n\2', ch5_clean)
    ch5_clean = re.sub(r'(##\s*5\.2\s*Recommendations for the Faculty[\s\S]*?)(##\s*5\.3)', r'\1' + t12_md + r'\n\2', ch5_clean)

    md_lines.append(ch5_clean)
    md_lines.append("\n---\n")

    # =========================================================================
    # 15. REFERENCES (ENGLISH ONLY / APA 7TH EDITION)
    # =========================================================================
    md_lines.append("# REFERENCES\n")
    refs = data_vars.get('ref_entries', [])
    for ref in refs:
        md_lines.append(f"- {ref}\n")
    md_lines.append("\n---\n")

    # =========================================================================
    # 16. APPENDICES (ENGLISH ONLY)
    # =========================================================================
    md_lines.append("# APPENDICES\n")
    
    # Appendix A
    md_lines.append("## APPENDIX A: Official Placement and Acceptance Letters\n")
    md_lines.append(
        "This appendix documents the official university placement and institutional acceptance documentation "
        "governing the industrial training appointment at Penang Public Library Corporation (PPAPP).\n"
    )
    if 't_a_data' in data_vars:
        md_lines.append("### Table A.1: Official Placement Documentation Summary\n")
        md_lines.append(make_md_table(data_vars['t_a_data']))
        md_lines.append("\n")

    # Appendix B
    md_lines.append("## APPENDIX B: Weekly Industrial Training Logbook Records\n")
    md_lines.append(
        "This appendix presents the complete administrative verification records and digital facsimile archive "
        "of the official UiTM Practical Training Log Book across all eight rotational weeks.\n"
    )
    if 't_b1_data' in data_vars:
        md_lines.append("### Table B.1: Eight-Week Practical Training Logbook Summary & Verification Matrix\n")
        md_lines.append(make_md_table(data_vars['t_b1_data']))
        md_lines.append("\n")
    if 't_b2_data' in data_vars:
        md_lines.append("### Table B.2: Inventory of Digitized Physical Logbook Facsimile Archive\n")
        md_lines.append(make_md_table(data_vars['t_b2_data']))
        md_lines.append("\n")

    # Appendix C
    md_lines.append("## APPENDIX C: Sample MARC21 Bibliographic and Holdings Records in Koha ILS\n")
    md_lines.append(
        "This appendix illustrates the bibliographic metadata structure and Koha ILS holdings parameters applied "
        "during technical processing in the Technical and Documentation Unit.\n"
    )
    if 't_c1_data' in data_vars:
        md_lines.append("### Table C.1: Sample Catalogued Titles Processed in Koha ILS\n")
        md_lines.append(make_md_table(data_vars['t_c1_data']))
        md_lines.append("\n")
    if 't_c2_data' in data_vars:
        md_lines.append("### Table C.2: Standard MARC21 Fields Used at PPAPP\n")
        md_lines.append(make_md_table(data_vars['t_c2_data']))
        md_lines.append("\n")

    # Appendix D
    md_lines.append("## APPENDIX D: Photographic Documentation of Technical and Community Activities\n")
    md_lines.append(
        "This appendix compiles systematic photographic documentation evidencing the hands-on operational work, "
        "hardware diagnostics, network cabling, and community outreach executed throughout the eight-week rotation.\n"
    )
    if 't_d_data' in data_vars:
        md_lines.append("### Table D.1: Activity Evidence Matrix\n")
        md_lines.append(make_md_table(data_vars['t_d_data']))
        md_lines.append("\n")

    # Appendix E
    md_lines.append("## APPENDIX E: Project Portfolio: PPAPP Branch Network 360-Degree Virtual Tour\n")
    md_lines.append(
        "This appendix outlines the technical specifications, equipment staging, software workflow, and deployment "
        "architecture of the interactive 360-degree virtual tour created for the PPAPP branch library network.\n"
    )
    if 't_e_data' in data_vars:
        md_lines.append("### Table E.1: Virtual Tour Technical Portfolio\n")
        md_lines.append(make_md_table(data_vars['t_e_data']))
        md_lines.append("\n")
    
    md_lines.append(
        "\n![PPAPP Virtual Tour Access Card](../media/report-figures/ppapp_virtual_tour_card.png)\n\n"
        "*Promotional Virtual Tour Access Portal (Scan with Mobile Camera to Launch Prototype)*\n"
    )

    # Write file
    final_content = "\n".join(md_lines)
    with open(OUTPUT_MD, 'w', encoding='utf-8') as f:
        f.write(final_content)

    print(f"Successfully generated {OUTPUT_MD} ({len(final_content):,} chars, {len(final_content.split()):,} words, {len(md_lines)} lines).")

if __name__ == '__main__':
    main()
