# -*- coding: utf-8 -*-
"""
Script to generate Muhamad Nasrul's Complete IML310 Practical Training Logbook
Includes all 38 working days across 8 weeks, incorporating:
- Complete factual alignment with Rizq's logbook (same group, same activities, same branch visits)
- Nasrul's authentic perspective as Senior Library Assistant (UiTM PTAR) and Group Leader for Projek Khas 360 Virtual Tour
- Strict adherence to UiTM Practical Training Logbook 3-column format and 4 mandatory Recording elements
- Generation of both Markdown (.md) and Microsoft Word (.docx) deliverables
"""

import os
import sys
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

# Complete dataset for all 38 days
LOGBOOK_DAYS = [
    # ==========================================
    # WEEK 1: 27 July 2026 – 31 July 2026
    # ==========================================
    {
        "day_num": 1,
        "week_num": 1,
        "date_str": "27/07/2026",
        "iso_date": "2026-07-27",
        "day_name": "Monday",
        "department": "Pentadbiran & Bahagian Pengurusan dan Pembangunan Koleksi (Unit Perolehan)",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "08:30 AM",
        "clock_out": "05:33 PM",
        "supervisors": "Puan Norma Binti Abdullah @ Omar (Pustakawan S9 / Penyelia), En. Yusri (BPPM), Cik Ummil Khairiah binti Azhar (Penolong Pustakawan S6)",
        "nature_of_work": (
            "Reported for duty at Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP) Seberang Jaya HQ at 08:30 AM for the commencement of the 8-week IML310 industrial training. Met with primary supervisor, Puan Norma Binti Abdullah @ Omar, at 09:00 AM. Completed administrative onboarding by configuring the TimeTec HR mobile biometric attendance application for daily clock-in/out tracking. Participated in a comprehensive orientation tour of all headquarters divisions until 09:30 AM. Placed under Bahagian Perkhidmatan Perpustakaan dan Maklumat (BPPM) for circulation orientation, spending 1.5 hours assisting En. Yusri in reshelving and shelf-reading returned materials according to the Dewey Decimal Classification (DDC) system (completed at 11:33 AM). At 11:40 AM, assigned to the Reference Division to conduct retrospective research in locating archival photographs of former Penang State Secretaries (Dato' Setiausaha Kerajaan Negeri Pulau Pinang) across historical state publications and annual reports. Resumed archival image searching from 02:00 PM to 04:30 PM. At 04:30 PM, finalized HR onboarding verification. Rejoined Reference at 04:43 PM to conclude image documentation by 05:10 PM. Received administrative briefing from Puan Norma at 05:22 PM detailing the statewide rotation schedule, professional ethics, and organizational dress code standards.\n\n"
            "Reflection: As an experienced Senior Library Assistant at UiTM PTAR, this initial orientation offered an engaging contrast between academic and public library organizational setups. The manual shelf-reading reinforced the structural logic of DDC 23rd Edition compared to LCC, while the archival search underscored the vital role of public libraries in preserving state administrative heritage."
        ),
        "activities": [
            "Completed official reporting, registration, and TimeTec HR attendance configuration.",
            "Attended comprehensive institutional briefing and facility tour with supervisor Puan Norma.",
            "Assisted En. Yusri in sorting, reshelving, and shelf-reading circulating collections in BPPM (1.5 hours).",
            "Conducted archival reference search for historical portraits of former State Secretaries (Dato' SUK) across Penang state documents.",
            "Attended departmental debriefing on dress codes, weekly schedules, and ethical standards."
        ],
        "systems_tools": "TimeTec HR System, DDC 23rd Edition, PPAPP Archival State Document Collection.",
        "coursework": "IMC151 (Organization & Access to Information), IML152 (Introduction to Library Operations).",
        "reflection": "Gained strategic clarity on PPAPP's statewide administration. Comparing PPAPP's DDC shelving logic with UiTM's LCC shelving highlighted how public libraries optimize patron self-navigation through decimal grouping."
    },
    {
        "day_num": 2,
        "week_num": 1,
        "date_str": "28/07/2026",
        "iso_date": "2026-07-28",
        "day_name": "Tuesday",
        "department": "Bahagian Perkhidmatan Perpustakaan dan Maklumat (BPPM) - Unit Sirkulasi & Rujukan",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "08:20 AM",
        "clock_out": "06:00 PM",
        "supervisors": "Cik Ummil Khairiah binti Azhar (Penolong Pustakawan S6), Puan Norma Binti Abdullah @ Omar",
        "nature_of_work": (
            "Arrived at PPAPP at 08:20 AM and clocked in at 09:00 AM under BPPM (Circulation and Reference Unit). Received specialized technical briefing on the operation and maintenance of production flatbed document scanners. Prepared the main auditorium from 09:42 AM to 09:53 AM for an official educational delegation visit from Sekolah Rendah Agama At-Tarbiyah Al-Islamiyah (SRAATI) Berseri, Perlis. Appointed to act as emcee and educational facilitator. While awaiting student arrival, continued archival reference indexing of historical Penang State Secretaries until 11:23 AM. Welcomed the 40-student SRAATI delegation at 11:23 AM; led the formal opening ceremony at 11:30 AM, conducted interactive reading motivation activities at 11:45 AM, and guided a 50-minute comprehensive library tour from 12:10 PM to 01:00 PM. Following lunch break, deployed to Bilik Stok (Stockroom) from 02:00 PM to 03:08 PM to archive older newspaper issues and transfer newly processed reference serials back to the Reference office, concluding at 05:21 PM. At 05:23 PM, attended a technical briefing on the Koha Integrated Library System (ILS) covering patron management workflows, membership category schemas, and service tariff schedules. Clocked out at 06:00 PM.\n\n"
            "Reflection: Facilitating young primary students provided valuable experiential learning in public library user engagement. Managing the event seamlessly demonstrated how outreach programs nurture lifelong literacy, while the Koha patron management briefing clarified PPAPP's statewide shared patron database architecture."
        ),
        "activities": [
            "Auditorium event staging and AV technical preparation for school delegation.",
            "Served as emcee and tour coordinator for 40 visiting pupils from SRAATI Berseri, Perlis.",
            "Continued reference search and digital documentation of Penang State Secretariat archives.",
            "Executed stockroom transfers and archival serial sorting in Bilik Stok (newspapers and reference periodicals).",
            "Received operational briefing on Koha ILS patron management modules and public service tariffs."
        ],
        "systems_tools": "Koha ILS (Patron Management Module), Auditorium AV System, Flatbed Scanner.",
        "coursework": "IML152 (Introduction to Library Operations), IML303 (User Services in Libraries).",
        "reflection": "Public library outreach requires vibrant interpersonal communication and crowd management skills that differ distinctly from academic library environments. Connecting with young users directly aligns with national literacy development agendas."
    },
    {
        "day_num": 3,
        "week_num": 1,
        "date_str": "29/07/2026",
        "iso_date": "2026-07-29",
        "day_name": "Wednesday",
        "department": "Bahagian Perkhidmatan Perpustakaan dan Maklumat (BPPM) - Kaunter Utama",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "08:50 AM",
        "clock_out": "06:00 PM",
        "supervisors": "Puan Maziah, Cik Yages, Cik Ummil Khairiah binti Azhar (Penolong Pustakawan S6)",
        "nature_of_work": (
            "Commenced shift at 08:50 AM. From 09:00 AM to 09:19 AM, maintained current awareness displays at the newspaper reading stand, retiring past issues to storage and displaying current national dailies. Stationed at the BPPM Main Service Counter from 09:23 AM to 01:00 PM under the guidance of Puan Maziah and Cik Yages. Operated the Koha ILS circulation module for patron check-in, check-out, item renewals, and new patron registration. Studied statutory fee collection procedures governed by the official PPAPP Tariff Guide (*Buku Panduan Bayaran PPAPP*). Handled cashless transactions via DuitNow QR for printing services (A4 Black & White: RM0.30 members / RM0.50 non-members) and overdue fines using the Epson TM-T88V thermal POS printer and Eyoyo EV-7130 omnidirectional desktop barcode scanners. Processed special physical membership registrations for foreign patrons without MyKad (JIN). Managed public computer terminal session tokens and tracked hourly electricity usage quotas (first hour complimentary for registered members, RM1.00/subsequent hour; RM2.00/hour for non-members). After lunch, received briefing from Cik Fatini on inter-branch floating collection returns and check-in procedures for newly cataloged acquisitions received from BPPK.\n\n"
            "Reflection: Hands-on counter operations demonstrated PPAPP's high patron diversity—spanning school children, senior citizens, and foreign researchers. Implementing structured fee policies and cashless transactions reflects modern public sector accountability standards."
        ),
        "activities": [
            "Maintained serials and daily newspaper display racks at the main lobby.",
            "Operated Koha ILS circulation desk: check-in, check-out, renewal, and fine settlement.",
            "Registered new patrons, including special counter protocols for expatriate and non-MyKad patrons.",
            "Managed POS thermal receipt printing (Epson TM-T88V) and barcode reading (Eyoyo EV-7130).",
            "Administered public workstation electricity and internet usage quotas via user card validation.",
            "Executed inter-branch book returns and post-cataloging intake from BPPK."
        ],
        "systems_tools": "Koha ILS Circulation Module, Epson TM-T88V POS Printer, Eyoyo EV-7130 Barcode Scanner, Buku Panduan Bayaran.",
        "coursework": "IML152 (Introduction to Library Operations), IML303 (User Services in Libraries).",
        "reflection": "Operating Koha at a public front-line counter provided great practical depth. Observing how PPAPP balances free public access with token fees for computer electricity and printing offers strong insights into operational cost recovery."
    },
    {
        "day_num": 4,
        "week_num": 1,
        "date_str": "30/07/2026",
        "iso_date": "2026-07-30",
        "day_name": "Thursday",
        "department": "Bahagian Perkhidmatan Perpustakaan dan Maklumat (BPPM) - Bahagian Kanak-Kanak",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "08:45 AM",
        "clock_out": "06:00 PM",
        "supervisors": "Kak Anis, Puan Maziah, Kak Ros, Puan Norma Binti Abdullah @ Omar",
        "nature_of_work": (
            "Reported for duty at 08:45 AM. Assisted in configuring the daily newspaper stands and set up multimedia TV displays at the library lobby. Deployed to Bahagian Kanak-Kanak (Children's Library) at 09:19 AM under the supervision of Kak Anis, Puan Maziah, and Kak Ros. From 09:30 AM to 10:20 AM, conducted physical processing on a newly received batch of juvenile acquisitions delivered from the cataloging unit (BPPK), affixing reinforced spine labels and DDC classification tags tailored for juvenile collections. Performed shelf-reading and reshelving across the juvenile fiction, pictorial, and easy-reader sections according to DDC schedules. Managed patron check-in for the interactive i-Play Toy Zone, verifying member credentials in Koha and recording concurrent usage logs in the shared Google Docs tracking sheet to ensure safety compliance and asset accountability. Assisted Bahagian Teknologi Maklumat (BTM) technicians during routine network connectivity maintenance in the children's multimedia lab. Concluded shift by tidying book displays and clocking out at 06:00 PM.\n\n"
            "Reflection: Managing the Children's Division highlighted the importance of specialized classification placement and physical durability in public library collections. Juvenile DDC call numbers must be conspicuously positioned to encourage young learners to explore shelves independently."
        ),
        "activities": [
            "Set up lobby digital multimedia information TV and organized morning newspaper stands.",
            "Affixed DDC classification stickers, spine labels, and ownership marks on juvenile arrivals.",
            "Shelved and shelf-read juvenile picture books, easy readers, and junior non-fiction.",
            "Supervised the i-Play Toy Zone: validated patron status in Koha and logged occupancy in Google Docs.",
            "Supported BTM network technicians during routine connectivity audit in the children's computer zone."
        ],
        "systems_tools": "Koha ILS, Google Docs Operational Tracker, DDC 23rd Edition (Juvenile Schedules).",
        "coursework": "IMC151 (Organization & Access to Information), IML152 (Introduction to Library Operations).",
        "reflection": "The children's library requires a blend of rigorous technical arrangement and welcoming spatial management. Utilizing shared cloud sheets alongside Koha ensures strict asset control for non-book toy collections."
    },
    {
        "day_num": 5,
        "week_num": 1,
        "date_str": "31/07/2026",
        "iso_date": "2026-07-31",
        "day_name": "Friday",
        "department": "Bahagian Perkhidmatan Perpustakaan dan Maklumat (BPPM) - E-Sport & Zon Permainan",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "09:00 AM",
        "clock_out": "06:00 PM",
        "supervisors": "Cik Ummil Khairiah binti Azhar (Penolong Pustakawan S6), Puan Norma Binti Abdullah @ Omar",
        "nature_of_work": (
            "Clocked in at 09:00 AM. Stationed at PPAPP's specialized E-Sport and Interactive Digital Zone. Received operational briefing regarding digital gaming facilities, patron eligibility rules, and session monitoring protocols. Tested high-end racing simulators and driving controls to understand operational calibration and troubleshoot potential hardware stalls during public gameplay. Assisted juvenile and teenage patrons in crafting customized acrylic keychains as part of Friday interactive engagement activities. Adjourned for Friday prayer and extended rest break from 12:15 PM to 02:45 PM. Reassigned to the Children's Division and i-Play Toy Zone for the afternoon session. Assisted young patrons in locating educational storybooks and facilitated safe toy usage. Commenced sanitation, inventory count, and systematic shelf rearrangement of all educational toys at 05:15 PM following the 05:00 PM closure notice. Completed daily closing log and clocked out at 06:00 PM.\n\n"
            "Reflection: Incorporating E-Sports and interactive maker crafts into a public library demonstrates how modern libraries evolve into vibrant community hubs. It broadens patron engagement beyond traditional reading, successfully attracting youth demographics into the library environment."
        ),
        "activities": [
            "Conducted operational inspection and testing of E-Sport racing simulator hardware and software.",
            "Facilitated public creative craft-making workshop (acrylic keychain crafting) for visiting patrons.",
            "Supervised Children's Library and i-Play Toy Zone during peak Friday afternoon influx.",
            "Executed end-of-week sanitization, inventory check, and shelving of educational toys and games.",
            "Compiled end-of-week service statistics for Week 1."
        ],
        "systems_tools": "PPAPP E-Sport Simulator Console, Koha ILS, i-Play Toy Inventory Tracker.",
        "coursework": "IML303 (User Services in Libraries), IML152 (Introduction to Library Operations).",
        "reflection": "Concluded Week 1 with an enriched appreciation of public library diversity. Integrating recreational tech with educational collections transforms the public library into an energetic, multi-generational learning space."
    },

    # ==========================================
    # WEEK 2: 03 August 2026 – 07 August 2026
    # ==========================================
    {
        "day_num": 6,
        "week_num": 2,
        "date_str": "03/08/2026",
        "iso_date": "2026-08-03",
        "day_name": "Monday",
        "department": "Bahagian Pengurusan & Pembangunan Koleksi (BPPK) - Unit Perolehan & Pemprosesan Teknikal",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "08:30 AM",
        "clock_out": "05:30 PM",
        "supervisors": "Puan Hazrawaty binti Mustapha (Penolong Pustakawan S6), Puan Norma Binti Abdullah @ Omar",
        "nature_of_work": (
            "Clocked in at 08:30 AM. Rotated to Bahagian Pengurusan dan Pembangunan Koleksi (BPPK) for technical processing and cataloging attachment. Reported to Unit Perolehan (Acquisitions) at 09:20 AM under the supervision of Puan Hazrawaty binti Mustapha. Deployed to the assembly-line physical processing section. Tasked with applying High-Frequency RFID smart tags and adhesive barcode/spine labels onto newly accessioned and cataloged books. Received briefing on the departmental Key Performance Indicator (KPI), which mandates a standard output of 100 fully processed books per staff member per day. Processed 45 volumes between 09:20 AM and 01:00 PM. Following lunch break, processed an additional 33 volumes by 03:04 PM, maintaining strict adherence to placement standards: RFID tags embedded precisely on the inside back cover (second page from back) and call number spine labels placed exactly 2.5 cm from the base of the spine. Completed a total of 140 fully processed books for the day, achieving an average processing speed of 17.5 volumes per hour—surpassing the departmental KPI. Clocked out at 05:30 PM.\n\n"
            "Reflection: Drawing on my extensive professional background at UiTM PTAR, executing this high-volume technical processing workflow provided valuable comparative insights. While academic libraries often utilize electromagnetic tattle-tape strips alongside barcodes, PPAPP's unified RFID deployment streamlines both inventory audits and automated patron self-checkout."
        ),
        "activities": [
            "Reported to BPPK and received orientation on physical processing workflows and departmental KPIs.",
            "Applied RFID security transponders to newly accessioned books following standard placement protocols.",
            "Affixed barcode stickers on title pages and call number labels 2.5 cm from the spine base.",
            "Achieved daily production of 140 processed volumes (departmental KPI: 100 volumes/day).",
            "Sorted processed items onto distribution trolleys according to branch allocation."
        ],
        "systems_tools": "PPAPP RFID Encoding Station, Barcode Scanners, DDC 23rd Edition Spine Labels.",
        "coursework": "IMC151 (Organization & Access to Information), IML209 (Descriptive Cataloging).",
        "reflection": "High-throughput physical processing demands ergonomic discipline, spatial precision, and systematic verification. Ensuring exact label placement maintains shelf uniformity and guarantees reliable RFID scanning through gate sensors."
    },
    {
        "day_num": 7,
        "week_num": 2,
        "date_str": "04/08/2026",
        "iso_date": "2026-08-04",
        "day_name": "Tuesday",
        "department": "Bahagian Pengurusan & Pembangunan Koleksi (BPPK) - Unit Pengkatalogan & Pemprosesan",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "08:30 AM",
        "clock_out": "05:30 PM",
        "supervisors": "Puan Liza (BPPK), Puan Hazrawaty binti Mustapha (Penolong Pustakawan S6)",
        "nature_of_work": (
            "Commenced duty at 08:30 AM. Began the morning by sorting and transiting the 140 volumes processed on the previous day into designated distribution pigeonholes for branch transfer (completed at 09:41 AM). From 09:45 AM to 11:32 AM, underwent advanced cataloging training on the Koha ILS Cataloging Module conducted by Puan Liza. Explored bibliographic record creation, copy cataloging via Z39.50 protocol from the National Library of Malaysia (PNM) and Library of Congress databases, and MARC21 tag validation (focusing on Tag 020 for ISBN, Tag 082 for DDC, Tag 100 for personal author, Tag 245 for title/statement of responsibility, Tag 260/264 for publication, Tag 300 for physical description, and Tag 650 for topical subject headings). Cataloged 3 original Malay non-fiction titles. Returned to physical processing at 11:35 AM, completing 29 books before lunch break at 01:00 PM. Continued allocated processing tasks from 02:00 PM onwards, finalizing 145 books by the end of the shift. Clocked out at 05:30 PM.\n\n"
            "Reflection: Copy cataloging via Z39.50 within Koha reinforced my academic knowledge from IML209 and IML255. Observing PPAPP's practical application of RDA standards within a public library environment demonstrated how standardized metadata facilitates reliable discovery for diverse general patrons."
        ),
        "activities": [
            "Sorted processed materials into branch distribution transit pigeonholes (08:30 – 09:41 AM).",
            "Received practical training on Koha ILS Cataloging Module from Puan Liza.",
            "Executed copy cataloging and MARC21 tag verification for 3 new titles using Z39.50 protocol.",
            "Assigned DDC 23rd Edition classification numbers and verified authority headings.",
            "Physically processed 145 books with RFID tags, spine labels, and ownership stamps."
        ],
        "systems_tools": "Koha ILS Cataloging Module, Z39.50 Gateway, MARC21 Format for Bibliographic Data, DDC 23.",
        "coursework": "IML209 (Descriptive Cataloging), IML255 (Subject Cataloging & Classification).",
        "reflection": "The technical precision of MARC21 tagging is universal across academic and public libraries. Observing how public libraries adapt subject headings for community accessibility while maintaining strict bibliographic standards was deeply educational."
    },
    {
        "day_num": 8,
        "week_num": 2,
        "date_str": "05/08/2026",
        "iso_date": "2026-08-05",
        "day_name": "Wednesday",
        "department": "Bahagian Pengurusan & Pembangunan Koleksi (BPPK) - Pemprosesan Berkelajuan Tinggi",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "08:30 AM",
        "clock_out": "05:30 PM",
        "supervisors": "Puan Hazrawaty binti Mustapha (Penolong Pustakawan S6), Puan Norma Binti Abdullah @ Omar",
        "nature_of_work": (
            "Clocked in at 08:30 AM. Resumed high-volume technical processing in BPPK. Focused on processing a large delivery of primary school and secondary school supplementary reading materials intended for statewide branch distribution. By 12:30 PM, successfully completed physical processing for 119 volumes, including RFID tag application, barcode registration, accession stamping, and call number spine labeling. Following lunch break from 01:00 PM to 02:00 PM, processed an additional 94 volumes by 04:30 PM, reaching an impressive single-day total of 213 books. Transferred the entire processed batch to the branch distribution staging area, systematically sorting every book into its respective departmental and branch transit pigeonholes (allocating copies for Seberang Jaya Main, Bertam, Jawi, Bukit Mertajam, Balik Pulau, and rural village libraries). Conducted quality control check on barcode scanning readability across all pigeonhole batches. Clocked out at 05:30 PM.\n\n"
            "Reflection: Achieving 213 processed books in a single working day underscored the efficiency of an organized assembly-line workflow. Sorting materials into branch pigeonholes gave me a clear macro-level understanding of PPAPP's statewide distribution logistics, ensuring equitable collection access across urban and rural communities."
        ),
        "activities": [
            "Conducted high-volume physical processing: RFID tagging, barcoding, and spine labeling.",
            "Completed 119 books during morning session and 94 books during afternoon session (Total: 213 books).",
            "Sorted processed materials into branch transit pigeonholes across Penang's 5 administrative districts.",
            "Verified barcode scan integrity using handheld optical scanners prior to transit bagging.",
            "Maintained accurate processing count logs in BPPK internal production register."
        ],
        "systems_tools": "PPAPP Barcode Verifier, RFID Workstation, BPPK Transit Staging Pigeonholes.",
        "coursework": "IMC151 (Organization & Access to Information), IML152 (Introduction to Library Operations).",
        "reflection": "The branch pigeonhole transit system is crucial for a state library network. Efficient staging and accurate branch allocation prevent collection routing errors and reduce transit bottlenecks between headquarters and remote community libraries."
    },
    {
        "day_num": 9,
        "week_num": 2,
        "date_str": "06/08/2026",
        "iso_date": "2026-08-06",
        "day_name": "Thursday",
        "department": "Bahagian Pengurusan & Pembangunan Koleksi (BPPK) - Pembalutan Bahan & Pemuliharaan",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "08:30 AM",
        "clock_out": "05:30 PM",
        "supervisors": "Uncle Parneswaran (BPPK Senior Technical Staff), Puan Hazrawaty binti Mustapha",
        "nature_of_work": (
            "Reported for duty at 08:30 AM. Executed transit sorting and physical processing in the morning, completing 66 books and routing them to branch transit slots by 12:30 PM. In the afternoon session, processed an additional 32 books. At 03:00 PM, received specialized practical training in professional archival book jacketing (*pembalutan buku berkulit tebal/rujukan*) under the personal mentorship of veteran technical officer Uncle Parneswaran. Mastered the precise manual technique of measuring, cutting, folding, and securing heavy-duty archival-grade transparent plastic film over expensive hardbound volumes. Applied non-acidic adhesive bonding to secure plastic jackets without damaging book buckram or original boards. Jacketed 5 high-value reference volumes under supervision, ensuring pristine corner miters and bubble-free spine wrapping. Concluded the day's processing targets and clocked out at 05:30 PM.\n\n"
            "Reflection: Book jacketing is a vital conservation skill that significantly extends collection longevity in high-turnover public libraries. Uncle Parneswaran's meticulous methodology demonstrated that physical craftsmanship remains just as essential to preservation as digital archiving."
        ),
        "activities": [
            "Completed morning technical processing and transit routing for 66 volumes.",
            "Processed 32 additional circulating volumes during the early afternoon session.",
            "Received hands-on training from Uncle Parneswaran on archival book jacketing techniques.",
            "Mastered precision corner mitering, plastic tensioning, and non-destructive archival bonding.",
            "Successfully jacketed 5 major hardbound reference volumes to institutional conservation standards."
        ],
        "systems_tools": "Archival Polypropylene Film, Heavy-Duty Bone Folders, Bookbinding Scissors, Non-Acidic Tape.",
        "coursework": "IML206 (Preservation & Conservation of Library Materials).",
        "reflection": "Preservation training bridges theory and craft. Learning practical jacketing from a seasoned practitioner illustrated how physical safeguards protect state library capital investments against tropical humidity and heavy public handling."
    },
    {
        "day_num": 10,
        "week_num": 2,
        "date_str": "07/08/2026",
        "iso_date": "2026-08-07",
        "day_name": "Friday",
        "department": "Bahagian Pengurusan & Pembangunan Koleksi (BPPK) - Pembalutan Rujukan & Semakan Mingguan",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "08:30 AM",
        "clock_out": "05:30 PM",
        "supervisors": "Uncle Parneswaran, Puan Hazrawaty binti Mustapha (Penolong Pustakawan S6)",
        "nature_of_work": (
            "Commenced shift at 08:30 AM. Continued specialized archival book jacketing for high-value reference and local history collections. Applied institutional guidelines mandating full protective jacketing for all volumes priced at RM100.00 and above, as well as designated *Koleksi Ibu / Mother Copies* (the master reference copy permanently retained at Seberang Jaya Main Library). Applied specialized classification stamps on title pages and final index leaves: stamping 'R' prefix above the DDC call number and applying the official red stamp 'UNTUK RUJUKAN SAHAJA / FOR REFERENCE ONLY'. Jacketed 20 hardbound volumes. Released for Friday prayers and lunch break at 12:15 PM, returning at 02:42 PM. Processed 33 additional circulating books by 05:00 PM. Compiled cumulative weekly production statistics for BPPK attachment: 3 original titles cataloged, 632 volumes physically processed with RFID/labels, and 25 high-value volumes professionally jacketed. Clocked out at 05:30 PM.\n\n"
            "Reflection: Concluded a highly productive week in BPPK. Managing the 'Mother Copy' preservation protocol underscored the balance public libraries must strike between universal public lending and preserving permanent legal-deposit-like reference archives for the State of Penang."
        ),
        "activities": [
            "Executed archival plastic jacketing on 20 expensive reference and state heritage books.",
            "Applied 'R' reference call number prefixes and official red 'UNTUK RUJUKAN SAHAJA' stamps.",
            "Enforced 'Mother Copy' (Ibu) cataloging protocols to retain master copies at Seberang Jaya HQ.",
            "Processed 33 circulating volumes during the afternoon session.",
            "Audited and compiled Week 2 technical services output metrics (632 processed, 25 jacketed, 3 cataloged)."
        ],
        "systems_tools": "Archival Jacketing Materials, Institutional Reference Stamp, Koha Item Status Editor.",
        "coursework": "IML206 (Preservation & Conservation), IML209 (Descriptive Cataloging).",
        "reflection": "The 'Mother Copy' concept is essential for state library memory institutions. It guarantees that even if circulating copies in rural branches are worn out or lost, an archival master copy remains preserved at headquarters for posterity."
    },

    # ==========================================
    # WEEK 3: 10 August 2026 – 15 August 2026
    # ==========================================
    {
        "day_num": 11,
        "week_num": 3,
        "date_str": "10/08/2026",
        "iso_date": "2026-08-10",
        "day_name": "Monday",
        "department": "Bahagian Teknologi Maklumat (BTM) - Penyelenggaraan Rangkaian & Infrastruktur",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "08:30 AM",
        "clock_out": "05:30 PM",
        "supervisors": "Encik Hairul Fikri Bin Omar (Penolong Pegawai TM FA5), En. Saifol, En. Amir",
        "nature_of_work": (
            "Clocked in at 08:30 AM. Rotated to Bahagian Teknologi Maklumat (BTM) for a specialized ICT and systems administration attachment under the supervision of Encik Hairul Fikri Bin Omar. At 09:07 AM, joined the BTM network engineering team (En. Saifol and En. Amir) to inspect physical local area network (LAN) infrastructure, server room rack layout, core switch patching, and overhead UTP Ethernet cable routing across the administrative wing until 01:00 PM. Following lunch break, conducted structured observation of departmental network diagnostic routines and bandwidth monitoring for public Wi-Fi access points until 04:30 PM. Spent the remaining hour observing IT helpdesk ticketing procedures, user hardware repair workflows, and hardware spare parts inventory in the BTM technical staging room. Received briefing from En. Hairul on physical safety protocols for upcoming network installation tasks, and was instructed to prepare appropriate attire for field cabling and hardware deployment. Clocked out at 05:30 PM.\n\n"
            "Reflection: Understanding the physical network topology of a modern library is fundamental for library informatics professionals. As someone managing library technology at UiTM PTAR, observing PPAPP's statewide network integration highlighted the technical challenges of maintaining uptime across decentralized public branch facilities."
        ),
        "activities": [
            "Reported to BTM and received orientation on ICT division roles, network topology, and IT policies.",
            "Inspected central server room, core network switchboards, patch panels, and server rack cooling.",
            "Shadowed network technicians during structured UTP cable tracing and wall-jack continuity audits.",
            "Observed IT helpdesk logging workflows and hardware diagnostic procedures for library staff PCs.",
            "Briefed on industrial safety standards for ICT cabling and scheduled field deployments."
        ],
        "systems_tools": "PPAPP Network Infrastructure, Core Switchboards, Patch Panels, Fluke Network Diagnostics.",
        "coursework": "IML208 (Programming / ICT for Libraries), IMC151 (Organization & Access to Information).",
        "reflection": "A library's digital services are only as robust as its underlying physical cabling and network architecture. Solid grounding in network hardware empowers librarians to communicate effectively with enterprise systems engineers."
    },
    {
        "day_num": 12,
        "week_num": 3,
        "date_str": "11/08/2026",
        "iso_date": "2026-08-11",
        "day_name": "Tuesday",
        "department": "Bahagian Teknologi Maklumat (BTM) - Pendawaian & 'OS Deployment'",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "08:30 AM",
        "clock_out": "05:30 PM",
        "supervisors": "Encik Hairul Fikri Bin Omar (Penolong Pegawai TM FA5), En. Saifol",
        "nature_of_work": (
            "Entered office at 08:30 AM. Assisted BTM technical staff in executing physical structured network cabling and cable trunking installation within the Finance Division (Bahagian Kewangan) to establish dedicated, secure LAN drops for financial workstations. Worked alongside technicians routing cables through conduits and false ceilings until lunch break at 01:00 PM. In the afternoon session (02:00 PM to 04:30 PM), received comprehensive practical training on standardized operating system deployment, computer cloning, and disk imaging methodologies. Utilized Ventoy multi-boot USB flash environments to deploy standardized Windows 10 64-bit enterprise images loaded with pre-configured PPAPP security policies, institutional network certificates, printer drivers, and Koha ILS staff client endpoints. Learned automated backup and recovery partition creation. At 04:30 PM, received official briefing regarding tomorrow's community outreach event at SK Permatang Pasir; instructed to report directly to Puan Dayah on location at 08:00 AM. Clocked out at 05:30 PM.\n\n"
            "Reflection: Mastering multi-boot deployment tools like Ventoy and disk imaging is immensely valuable for managing fleet computer labs. Ensuring every public and staff terminal runs a hardened, standardized OS image minimizes malware infection risks and drastically cuts maintenance overhead."
        ),
        "activities": [
            "Assisted in routing, pulling, and trunking Cat6 network cables in Bahagian Kewangan.",
            "Installed wall faceplates and terminated structured network drops for financial workstations.",
            "Configured Ventoy multi-boot USB media for multi-ISO OS deployment.",
            "Executed automated disk cloning and image deployment of standardized Windows 10 workstation environments.",
            "Installed and tested Koha ILS web client shortcuts, network printer drivers, and security agents.",
            "Coordinated logistics with Puan Dayah for the upcoming SK Permatang Pasir outreach deployment."
        ],
        "systems_tools": "Ventoy Multi-Boot Utility, Clonezilla/Macrium Reflect Imaging, Windows 10 Pro, Cat6 Cabling.",
        "coursework": "IML208 (Programming / ICT for Libraries), IML152 (Introduction to Library Operations).",
        "reflection": "Rapid system imaging via Ventoy represents standard modern systems administration. Automating operating system rollouts ensures consistent security compliance across all public access terminals in the library."
    },
    {
        "day_num": 13,
        "week_num": 3,
        "date_str": "12/08/2026",
        "iso_date": "2026-08-12",
        "day_name": "Wednesday",
        "department": "Unit Promosi & BTM - Promosi Literasi Sekolah & Projek Dashboard",
        "location": "SK Permatang Pasir (AM) / PPAPP Seberang Jaya (PM)",
        "clock_in": "08:00 AM",
        "clock_out": "05:30 PM",
        "supervisors": "Puan Dayah (Promosi), Encik Hairul Fikri Bin Omar (Penolong Pegawai TM FA5)",
        "nature_of_work": (
            "Reported for duty at 08:00 AM directly at Sekolah Kebangsaan Permatang Pasir for an offsite community outreach and library promotion program in conjunction with National Month (Bulan Kebangsaan). From 08:00 AM to 08:40 AM, established interactive game booths, book exhibitions, and reading promotional banners inside the assigned classroom. From 08:40 AM to 12:40 PM, facilitated dynamic engagement sessions with over 150 primary school pupils aged 4 to 12 years. Independently managed the interactive reading quiz booth, conducting trivia on Malaysian history and literature, distributing bookmarks, and registering new student memberships. Following lunch break at 01:00 PM, traveled back to headquarters, arriving at 02:20 PM after navigating heavy traffic. Stationed back at BTM. Met with Encik Hairul Fikri Bin Omar, who formally assigned a mini-project: to conceptualize, brainstorm, and design a modern library management dashboard system ('Luna Dashboard') to consolidate real-time operational statistics. Formulated initial UI wireframes and database field requirements. Clocked out at 05:30 PM. (Supervisor Remarks by En. Hairul: 'Disciplined and focused, also able to meet targets and delivers mini project successfully. An analytical person who takes the initiatives to understand each task thoroughly.')\n\n"
            "Reflection: Managing hundreds of energetic young students during an intensive 4-hour school outreach tested my adaptability and patience. The supervisor's commendation for the subsequent dashboard assignment reflects my commitment to bridging community engagement with rigorous technical analysis."
        ),
        "activities": [
            "Set up PPAPP promotional exhibition and interactive reading game booths at SK Permatang Pasir.",
            "Independently conducted educational quizzes and storytelling activities for primary school pupils (ages 4–12).",
            "Promoted PPAPP child membership cards and distributed reading promotional materials.",
            "Returned to HQ and reported to BTM ICT division.",
            "Received mini-project assignment from En. Hairul: conceptualizing the 'Luna' Library Management Dashboard.",
            "Drafted initial architectural wireframes and operational KPI metrics for the dashboard."
        ],
        "systems_tools": "PPAPP Promotional Media, UI Wireframing Tools, Koha Circulation Statistics Database.",
        "coursework": "IML303 (User Services in Libraries), IML208 (Programming for Libraries).",
        "reflection": "Public outreach builds the library's future user base. Transitioning immediately from high-energy pupil interaction to analytical software architecture illustrates the versatile skill set expected of modern informatics professionals."
    },
    {
        "day_num": 14,
        "week_num": 3,
        "date_str": "13/08/2026",
        "iso_date": "2026-08-13",
        "day_name": "Thursday",
        "department": "Bahagian Teknologi Maklumat (BTM) - Pembangunan Sistem 'Luna Dashboard'",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "08:30 AM",
        "clock_out": "05:30 PM",
        "supervisors": "Encik Hairul Fikri Bin Omar (Penolong Pegawai TM FA5)",
        "nature_of_work": (
            "Clocked in at 08:30 AM. Stationed full-time in the BTM Software Development Lab, dedicating the entire working day to the design, prototyping, and data schema structuring of the 'Luna Dashboard'. Conceptualized Luna as an executive summary dashboard engineered to aggregate and visualize core library operational data across PPAPP's main library and branch networks. Structured the dashboard into four primary functional widgets: (1) Daily Patron Footfall Counter, (2) Real-Time Circulation Throughput (check-outs, check-ins, and renewals extracted from Koha database logs), (3) Public Internet Station Utilization Rates, and (4) Branch Book Transit Status. Formulated SQL query scripts to extract anonymized transaction logs from Koha's MariaDB backend and designed responsive HTML5/CSS3 frontend layouts featuring clear data visualizations and chart cards. Conducted progress review with Encik Hairul Fikri at 04:30 PM, refining the layout based on supervisor feedback. Clocked out at 05:30 PM.\n\n"
            "Reflection: Developing the Luna Dashboard allowed me to synthesize library science domain knowledge with modern data analytics. Transforming raw Koha circulation logs into intuitive, visual executive charts demonstrates how informatics directly empowers evidence-based library management."
        ),
        "activities": [
            "Developed system requirements specification (SRS) for the Luna Library Management Dashboard.",
            "Constructed SQL data extraction queries targeting Koha MariaDB circulation and patron tables.",
            "Designed responsive dashboard UI components using HTML5, CSS3, and JavaScript visualization libraries.",
            "Integrated metric cards for real-time patron visits, circulation rates, and public terminal occupancy.",
            "Presented mid-development prototype to En. Hairul Fikri and documented technical recommendations."
        ],
        "systems_tools": "HTML5/CSS3/JavaScript, SQL / Koha MariaDB Schema, UI Mockup Suites, VS Code.",
        "coursework": "IML208 (Programming for Libraries), IMC151 (Organization & Access to Information).",
        "reflection": "Executive dashboards transform raw transactional data into actionable organizational intelligence. Designing Luna highlighted the critical importance of clean database normalization and responsive UI design in public sector IT."
    },
    {
        "day_num": 15,
        "week_num": 3,
        "date_str": "14/08/2026",
        "iso_date": "2026-08-14",
        "day_name": "Friday",
        "department": "Bahagian Teknologi Maklumat (BTM) & Pengacaraan Majlis",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "08:30 AM",
        "clock_out": "05:30 PM",
        "supervisors": "Encik Hairul Fikri Bin Omar, En. Saifol, En. Amir",
        "nature_of_work": (
            "Commenced work at 08:30 AM. Continued backend optimization on the Luna Dashboard until 10:30 AM. Called upon by library management to serve as official master of ceremonies (emcee) for a visiting delegation of 35 children from a local English-speaking kindergarten from 10:30 AM to 11:45 AM. Delivered bilingual opening remarks, conducted welcoming games, and coordinated an interactive storytelling session that captivated the young learners. Returned to BTM office at 11:45 AM. Following Friday prayer and lunch recess, resumed technical duties at 02:30 PM. At 03:24 PM, attended an intensive practical networking workshop led by senior technicians En. Saifol and En. Amir on structured Cat6 Ethernet cabling. Practiced wire stripping, wire untwisting, precision color-coding alignment following the ANSI/TIA-568B standard (Pin 1: White-Orange, Pin 2: Orange, Pin 3: White-Green, Pin 4: Blue, Pin 5: White-Blue, Pin 6: Green, Pin 7: White-Brown, Pin 8: Brown), and physical crimping into RJ45 8P8C modular connectors using ratchet crimping tools. Verified cable integrity using an electronic RJ45 continuity tester. Resumed dashboard coding at 03:54 PM and clocked out at 05:30 PM.\n\n"
            "Reflection: Successfully balancing bilingual emcee duties with physical network cable crimping epitomizes the multifaceted agility required of modern library professionals. Memorizing and terminating T-568B network cables provides permanent practical competence in enterprise network maintenance."
        ),
        "activities": [
            "Continued frontend component development for Luna Dashboard.",
            "Served as official emcee and event facilitator for visiting English-medium kindergarten delegation.",
            "Received practical technical training on UTP Cat6 network termination and RJ45 modular crimping.",
            "Mastered ANSI/TIA-568B pinout standard and crimped custom patch cables.",
            "Validated cable pinout continuity and signal integrity using an electronic RJ45 cable tester.",
            "Documented cable wiring schematic in logbook appendix notes."
        ],
        "systems_tools": "Cat6 UTP Cable, RJ45 Modular Connectors, Ratchet Crimping Tool, RJ45 Network Cable Tester.",
        "coursework": "IML208 (Programming / ICT for Libraries), IML152 (Introduction to Library Operations).",
        "reflection": "Physical networking skills demystify library infrastructure. Being able to terminate and test patch cords independently ensures that minor network drop failures can be diagnosed and rectified without costly third-party vendor downtime."
    },
    {
        "day_num": 16,
        "week_num": 3,
        "date_str": "15/08/2026",
        "iso_date": "2026-08-15",
        "day_name": "Saturday",
        "department": "Bahagian Perkhidmatan Perpustakaan dan Maklumat (BPPM) - Operasi Hujung Minggu",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "09:00 AM",
        "clock_out": "06:00 PM",
        "supervisors": "Puan Norma Binti Abdullah @ Omar, Cik Ummil Khairiah binti Azhar",
        "nature_of_work": (
            "Clocked in at 09:00 AM for scheduled Saturday weekend operational duty. Stationed at the Children's Library (Bahagian Kanak-Kanak) throughout the morning session to facilitate high-volume weekend community activities. Supervised children's educational reading sessions, guided young patrons in selecting award-winning Malaysian literature, and assisted families in navigating interactive learning software until lunch break at 01:00 PM. Following lunch, deployed to the Main Circulation Counter from 02:00 PM to 06:00 PM. Managed continuous lines of patrons during peak weekend hours, executing book issues, returns, membership renewals, and overdue fine transactions using Koha ILS. Resolved patron account discrepancies, assisted senior citizens with OPAC searches, and ensured orderly queue flow. Compiled Saturday circulation transaction counts at 05:45 PM and clocked out at 06:00 PM.\n\n"
            "Reflection: Experiencing peak weekend operations provided an authentic perspective on public library usage patterns. While academic libraries often see reduced weekend traffic outside exam periods, public libraries experience their highest community engagement on Saturdays and Sundays, emphasizing their role as vital civic learning centers."
        ),
        "activities": [
            "Facilitated weekend educational activities and reading guidance in Children's Library.",
            "Assisted families and children with interactive learning multimedia software.",
            "Operated high-volume Koha circulation counter during peak Saturday afternoon hours.",
            "Executed check-in, check-out, account renewals, and overdue fine settlements.",
            "Assisted patrons with public OPAC terminal searches and directional queries.",
            "Compiled weekend circulation statistics and closed daily registers."
        ],
        "systems_tools": "Koha ILS Circulation Module, OPAC Terminals, POS Cashless Payment Terminal.",
        "coursework": "IML303 (User Services in Libraries), IML152 (Introduction to Library Operations).",
        "reflection": "Weekend duty reinforces public service dedication. The sheer volume of families utilizing library facilities on weekends demonstrates the enduring value of physical libraries as accessible, equitable community spaces."
    },

    # ==========================================
    # WEEK 4: 18 August 2026 – 22 August 2026
    # ==========================================
    {
        "day_num": 17,
        "week_num": 4,
        "date_str": "18/08/2026",
        "iso_date": "2026-08-18",
        "day_name": "Tuesday",
        "department": "Bahagian Rangkaian Perpustakaan - Perpustakaan Desa Penanti (PDP)",
        "location": "Perpustakaan Desa Penanti, Seberang Perai Tengah",
        "clock_in": "09:00 AM",
        "clock_out": "05:30 PM",
        "supervisors": "Puan Rohana (Pegawai Pengelola PDP), Puan Norma Binti Abdullah @ Omar",
        "nature_of_work": (
            "Clocked in at 09:00 AM outside Rumah Buku Seberang Jaya, the initial scheduled attachment location. Due to an unforeseen physical site restriction and facility closure, the supervisory team promptly rerouted the intern group to Perpustakaan Desa Penanti (PDP). Embarked on an 18-minute drive, arriving at PDP at 09:35 AM where we were warmly welcomed by the sole branch officer, Puan Rohana. Conducted an initial operational assessment of the rural library facility. Observed that PDP operates under a single-staffing model (*one-person library*) without custodial or groundskeeping support. Immediately assisted Puan Rohana in facility maintenance by clearing accumulated fallen leaves and debris from the exterior roof gutters between 09:40 AM and 10:00 AM to prevent rainwater overflow into the reading hall. From 10:00 AM to 12:00 PM, performed technical processing on a new delivery of rural circulating books, verifying accession numbers, applying spine labels, and updating catalog records. Adjourned for lunch from 01:00 PM to 02:00 PM. In the afternoon, inspected PDP's 4 public computer terminals, verified internet connectivity, assisted local rural patrons with reading materials, and analyzed rural community library operational challenges. Stamped and signed by PPAPP @ Penanti. Clocked out at 05:30 PM.\n\n"
            "Reflection: Visiting a rural community library provided deep insight into the 'one-person library' model. Puan Rohana's dedication in managing administration, maintenance, technical processing, and community engagement single-handedly highlights the indispensable grassroots impact of rural public libraries in bridging the urban-rural knowledge divide."
        ),
        "activities": [
            "Assessed rural branch facility layout and single-staff operational workflows at PDP.",
            "Assisted in facility preventative maintenance by clearing roof gutters to safeguard collections.",
            "Processed newly arrived rural collection materials with barcodes, spine labels, and ownership marks.",
            "Inspected and tested the 4 public access internet PC terminals for rural community access.",
            "Engaged with local village patrons and assisted children with school reading materials.",
            "Obtained official branch verification stamp: 'Perbadanan Perpustakaan Awam Pulau Pinang @ Penanti'."
        ],
        "systems_tools": "Rural Library OPAC Workstations, BPPK Transit Delivery Logs, Branch Stamp PPAPP @ Penanti.",
        "coursework": "IML152 (Introduction to Library Operations), IML303 (User Services in Libraries).",
        "reflection": "Operating a rural village library requires remarkable resilience and versatility. Seeing how a solitary library officer serves an entire village community reinforced my belief that public libraries are essential social infrastructure."
    },
    {
        "day_num": 18,
        "week_num": 4,
        "date_str": "19/08/2026",
        "iso_date": "2026-08-19",
        "day_name": "Wednesday",
        "department": "Unit Promosi & Perpustakaan Cawangan AEON Mall Bukit Mertajam",
        "location": "SK Machang Bubuk (AM) / AEON Mall Alma (PM)",
        "clock_in": "08:00 AM",
        "clock_out": "06:00 PM",
        "supervisors": "Pegawai Unit Promosi PPAPP, Pegawai Pengelola AEON Mall Alma",
        "nature_of_work": (
            "Reported to Seberang Jaya HQ at 07:26 AM; clocked in at 08:00 AM. Boarded the official PPAPP logistics vehicle at 08:02 AM for a joint community outreach mission to Sekolah Kebangsaan Machang Bubuk, arriving on site at 08:37 AM. The multi-agency educational carnival commenced at 09:02 AM, featuring 5 participating bodies: PPAPP, SK Machang Bubuk, SK Machang Bubuk II, SK Bukit Teh, and Pejabat Pendidikan Daerah (PPD). Set up and manned the PPAPP promotional exhibition booth until 11:02 AM, conducting reading awareness briefings and registering new memberships. Departed at 11:02 AM, returning to HQ at 11:48 AM to unload exhibition assets. At 12:22 PM, deployed to PPAPP's commercial shopping-mall branch located inside AEON Mall Bukit Mertajam (Alma), arriving at 01:03 PM. After lunch break, reported for duty at 02:00 PM. Received comprehensive briefing on shopping-mall library operations, customer footfall dynamics, and community services (including high-volume book borrowing, children's toys, and photostat/printing facilities). Stationed at the circulation counter from 02:30 PM to 06:00 PM assisting mall shoppers, registering new members, and issuing materials. Noted branch operational challenges, including current paper stock shortages for public printing. Stamped by PPAPP @ AEON Mall Bukit Mertajam. Clocked out at 06:00 PM.\n\n"
            "Reflection: Comparing a rural school outreach program in the morning with a retail commercial mall branch in the afternoon illustrated PPAPP's expansive strategic reach. Mall-based libraries remove traditional institutional barriers, capturing non-traditional patrons during family leisure hours."
        ),
        "activities": [
            "Traveled via official library logistics vehicle to SK Machang Bubuk for multi-agency outreach.",
            "Operated mobile exhibition booth, book displays, and membership drives for visiting students.",
            "Coordinated logistics transfer and asset staging between HQ and field sites.",
            "Deployed to AEON Mall Bukit Mertajam branch; studied commercial mall library operations.",
            "Manned circulation service desk, assisted shoppers, and processed Koha check-ins/check-outs.",
            "Obtained official branch stamp: 'Perbadanan Perpustakaan Awam Pulau Pinang @ AEON MALL BUKIT MERTAJAM'."
        ],
        "systems_tools": "PPAPP Mobile Exhibition Kit, Koha ILS Mall Branch Node, Branch Stamp PPAPP @ AEON Mall.",
        "coursework": "IML303 (User Services in Libraries), IML152 (Introduction to Library Operations).",
        "reflection": "Locating public library branches inside commercial retail malls is a brilliant public service innovation. It seamlessly embeds reading culture into modern consumer lifestyle routines, making books accessible where families naturally congregate."
    },
    {
        "day_num": 19,
        "week_num": 4,
        "date_str": "20/08/2026",
        "iso_date": "2026-08-20",
        "day_name": "Thursday",
        "department": "Bahagian Rangkaian Perpustakaan - Perpustakaan Digital Tasek Gelugor (PDTG)",
        "location": "Perpustakaan Digital Tasek Gelugor, Seberang Perai Utara",
        "clock_in": "09:00 AM",
        "clock_out": "05:34 PM",
        "supervisors": "Pegawai Pengelola PDTG, Puan Norma Binti Abdullah @ Omar",
        "nature_of_work": (
            "Arrived at Perpustakaan Digital Tasek Gelugor (PDTG) at 08:18 AM; officially clocked in at 09:00 AM. Assisted branch staff in executing facility opening protocols at 09:30 AM, including unlocking rolling security shutters, powering on digital kiosks, booting OPAC terminals, and verifying network server connectivity. Assigned to the Ground Floor Children's Section for the morning session. Performed thorough shelf-reading, sorted book bins, and systematically realigned reading racks across junior fiction and science collections until 01:00 PM. Following lunch break from 01:00 PM to 02:00 PM, deployed to the First Floor Adult Section. Conducted reshelving of circulating adult collections according to DDC classification, verified call number label accuracy, and assisted secondary school students in locating reference materials for history and geography school projects. Completed all allocated shelf reorganization and system logging tasks by 05:34 PM. Secured official branch verification stamp: 'Perbadanan Perpustakaan Awam Pulau Pinang @ Digital Tasek Gelugor'. Clocked out at 05:34 PM.\n\n"
            "Reflection: Digital community libraries like PDTG showcase Penang's push toward digital inclusivity. Blending physical reading collections on the ground floor with high-speed digital multimedia labs on the upper floor creates an ideal environment for regional youth educational advancement."
        ),
        "activities": [
            "Executed daily opening security routines, shutter unlocking, and digital kiosk power-ups.",
            "Conducted shelf-reading, sorting, and book realignment in Ground Floor Children's Section.",
            "Shelved adult non-fiction and fiction collections on the First Floor according to DDC schedules.",
            "Provided reference assistance to secondary school pupils conducting academic research.",
            "Inspected digital multimedia workstations and verified internet bandwidth stability.",
            "Obtained official branch stamp: 'Perbadanan Perpustakaan Awam Pulau Pinang @ Digital Tasek Gelugor'."
        ],
        "systems_tools": "Digital Kiosks, Koha ILS Branch Terminal, DDC 23rd Edition, Branch Stamp PDTG.",
        "coursework": "IMC151 (Organization & Access to Information), IML303 (User Services in Libraries).",
        "reflection": "Digital libraries must balance physical books with electronic access. PDTG demonstrates how public funding can empower suburban youth by providing high-speed digital connectivity and quiet, conducive study environments."
    },
    {
        "day_num": 20,
        "week_num": 4,
        "date_str": "21/08/2026",
        "iso_date": "2026-08-21",
        "day_name": "Friday",
        "department": "Bahagian Rangkaian Perpustakaan - Perpustakaan Pekan Bagan Ajam (PBA)",
        "location": "Perpustakaan Pekan Bagan Ajam, Butterworth",
        "clock_in": "09:00 AM",
        "clock_out": "06:00 PM",
        "supervisors": "Kak Manja (Pegawai Pengelola PBA), Puan Norma Binti Abdullah @ Omar",
        "nature_of_work": (
            "Arrived at Perpustakaan Pekan Bagan Ajam at 08:52 AM; clocked in at 09:00 AM. Received comprehensive operational briefing from branch officer Kak Manja regarding the layout and service profile of this 2-story town branch. Toured both levels to evaluate collection zoning: Ground Floor housing circulation, popular serials, children's interactive play zone, and an active Sony PlayStation 5 (PS5) digital entertainment zone; First Floor housing quiet study areas, adult fiction, non-fiction, and an extensive magazine archive. Studied how the provision of recreational gaming consoles like the PS5 successfully attracts local adolescent and teenage patrons into the library space, creating opportunities for staff to channel them toward educational reading materials. Assisted with serials registration, organized the extensive magazine collection, and shelved returned fiction. Adjourned for Friday prayer and lunch break from 12:15 PM to 02:45 PM. Stationed at the main counter during the afternoon session assisting visitors, issuing books, and supervising interactive digital play areas. Clocked out at 06:00 PM.\n\n"
            "Reflection: Perpustakaan Pekan Bagan Ajam brilliantly exemplifies community-tailored public librarianship. Using gaming technology (PS5) as a gateway service dismantles the antiquated stereotype of libraries as dull, silent spaces, effectively transforming the branch into a vibrant, welcoming neighbourhood youth center."
        ),
        "activities": [
            "Received branch orientation from Kak Manja on two-story collection zoning and user demographics.",
            "Evaluated the impact of PS5 gaming consoles on teenage library footfall and community engagement.",
            "Organized and indexed the extensive serials and popular magazine collection on Level 1.",
            "Shelved and shelf-read Malay and English adult fiction according to author Cutter numbers.",
            "Manned the main circulation desk during the peak Friday afternoon post-prayer influx.",
            "Maintained orderly usage rotation in the digital interactive entertainment zone."
        ],
        "systems_tools": "Koha ILS Branch Node, PS5 Gaming Station, Magazine Indexing Registers.",
        "coursework": "IML303 (User Services in Libraries), IML152 (Introduction to Library Operations).",
        "reflection": "Recreational technology within public libraries serves as a powerful civic magnet. By embracing youth culture respectfully, libraries create safe community environments that foster positive social development alongside literacy."
    },
    {
        "day_num": 21,
        "week_num": 4,
        "date_str": "22/08/2026",
        "iso_date": "2026-08-22",
        "day_name": "Saturday",
        "department": "Bahagian Rangkaian Perpustakaan - Perpustakaan Cawangan Bukit Mertajam",
        "location": "Perpustakaan Cawangan Bukit Mertajam, Seberang Perai Tengah",
        "clock_in": "09:00 AM",
        "clock_out": "06:00 PM",
        "supervisors": "Encik Hazwan (Pegawai Pengelola Cawangan BM), Puan Norma Binti Abdullah @ Omar",
        "nature_of_work": (
            "Arrived at Perpustakaan Cawangan Bukit Mertajam at 08:23 AM; clocked in at 09:00 AM. Participated in an orientation facility tour at 09:20 AM conducted by branch officer Encik Hazwan, examining the branch's rich local history collections and multi-lingual book stacks. From 10:00 AM to 12:00 PM, performed systematic shelving and shelf-reading across adult non-fiction collections, ensuring strict adherence to DDC classification schedules. Adjourned for lunch from 01:00 PM to 02:00 PM. Manned the Ground Floor main circulation service desk from 02:00 PM to 04:45 PM, handling high-volume Saturday patron check-ins, check-outs, card renewals, and patron directional queries on Koha ILS. From 04:45 PM to 06:00 PM, conducted technical processing on a newly arrived batch of circulating books received from headquarters, affixing barcode stickers, DDC call number spine labels, and ownership stamps. Completed shift and clocked out at 06:00 PM.\n\n"
            "Reflection: Completing this week-long rotation across 5 distinct branch models (Penanti rural, AEON Alma mall, Tasek Gelugor digital, Bagan Ajam town, and Bukit Mertajam district) provided an unparalleled panoramic perspective of public library network management. Each branch dynamically adapts its collection and services to match its specific geographic and socio-economic community."
        ),
        "activities": [
            "Conducted facility inspection and local history collection tour with En. Hazwan.",
            "Shelved and shelf-read adult non-fiction materials (DDC 000–900) from 10:00 AM to 12:00 PM.",
            "Managed busy Saturday circulation counter on Koha ILS from 02:00 PM to 04:45 PM.",
            "Processed newly delivered branch books: affixed barcodes, DDC spine labels, and ownership marks.",
            "Audited daily circulation statistics and prepared closing register with branch staff."
        ],
        "systems_tools": "Koha ILS Circulation System, DDC 23rd Edition, BPPK Branch Processing Station.",
        "coursework": "IML152 (Introduction to Library Operations), IML303 (User Services in Libraries).",
        "reflection": "Concluded Week 4 with profound respect for PPAPP's branch network. Seeing how district, town, mall, digital, and rural branches interconnect under a unified central management structure provided invaluable administrative insights for my professional career."
    },

    # ==========================================
    # WEEK 5: 26 August 2026 – 30 August 2026
    # ==========================================
    {
        "day_num": 22,
        "week_num": 5,
        "date_str": "26/08/2026",
        "iso_date": "2026-08-26",
        "day_name": "Wednesday",
        "department": "Bahagian Perkhidmatan Perpustakaan dan Maklumat - Unit Gerakan Literasi (UGL)",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "09:00 AM",
        "clock_out": "06:00 PM",
        "supervisors": "Pegawai Unit Gerakan Literasi (UGL), Puan Norma Binti Abdullah @ Omar",
        "nature_of_work": (
            "Clocked in at 09:00 AM following the Maulidur Rasul public holiday on Tuesday (25 August). Attached to Unit Gerakan Literasi (UGL / Literacy Movement Unit) for state-level literacy campaigns and Bulan Kebangsaan outreach. At 09:30 AM, received operational briefing on the upcoming nationwide 'Malaysia Quran Hour' program and week-long promotional events. Tasked to facilitate and guide a special visiting delegation of special education needs students (Program Pendidikan Khas Integrasi - PPKI) from Sekolah Kebangsaan Bandar Baru Perda until 11:40 AM. Patiently guided the pupils through sensory reading materials, tactile educational games, and an accessible library tour, ensuring inclusive, welcoming user engagement. Following lunch break at 01:00 PM, deployed graphic design and artificial intelligence (AI) image generation software to generate high-resolution, culturally authentic coloring competition templates for upcoming Merdeka public events. Successfully designed, edited, and formatted 36 unique Merdeka-themed coloring outlines categorized for different age tiers (A: 4–6 yrs, B: 7–9 yrs, C: 10–12 yrs). Clocked out at 06:00 PM.\n\n"
            "Reflection: Facilitating special needs students (PPKI) demonstrated the profound civic responsibility of public libraries to guarantee universal accessibility. Integrating generative AI image generation to produce bespoke, high-quality coloring contest assets showed how modern technologies can streamline traditional library event preparation."
        ),
        "activities": [
            "Received briefing on national Malaysia Quran Hour and Merdeka community outreach campaigns.",
            "Facilitated special education (PPKI) student delegation from SK Bandar Baru Perda with inclusive activities.",
            "Guided tactile storytelling and accessible library orientation for special needs children.",
            "Leveraged generative AI design tools to produce 36 customized Merdeka coloring competition sheets.",
            "Categorized coloring templates into age-appropriate developmental tiers (A: 4–6, B: 7–9, C: 10–12 yrs)."
        ],
        "systems_tools": "Generative AI Image Platforms, Adobe Creative Suite / Canva, Accessible Sensory Resources.",
        "coursework": "IML303 (User Services in Libraries), IML208 (Programming / ICT for Libraries).",
        "reflection": "Special education outreach requires deep empathy and thoughtful instructional pacing. Leveraging modern AI graphic tools to produce bespoke event collateral demonstrated how informatics innovations enhance public library productivity."
    },
    {
        "day_num": 23,
        "week_num": 5,
        "date_str": "27/08/2026",
        "iso_date": "2026-08-27",
        "day_name": "Thursday",
        "department": "Bahagian Perkhidmatan Perpustakaan dan Maklumat - Unit Gerakan Literasi (UGL)",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "09:00 AM",
        "clock_out": "06:00 PM",
        "supervisors": "Pegawai Unit Gerakan Literasi, Puan Norma Binti Abdullah @ Omar",
        "nature_of_work": (
            "Reported for duty and clocked in at 09:00 AM in Unit Gerakan Literasi (UGL). Dedicated the entire working shift to the design, production, and physical fabrication of promotional props, stage backdrops, and interactive photo-booth installations for the upcoming Penang State National Day celebrations and Ambang Merdeka carnivals. Designed bold patriotic graphics incorporating National Month logos, PPAPP branding, and historical literacy themes. Constructed physical handheld photo props, informative trivia boards on Malaysian independence history, and directional signages for outdoor public deployment. Prepared structural frames and weather-resistant mountings to withstand outdoor conditions at Padang Kota Lama. Maintained continuous production until the conclusion of the shift at 06:00 PM.\n\n"
            "Reflection: Creative event marketing is a vital dimension of public library promotion. Crafting vibrant, culturally resonant visual props stimulates public curiosity and encourages community families to capture memories while discovering library services."
        ),
        "activities": [
            "Conceptualized and drafted patriotic graphic designs for National Day promotional installations.",
            "Fabricated physical handheld photo-booth props, educational trivia cards, and event signage.",
            "Mounted weather-resistant laminates onto rigid backings for outdoor exhibition durability.",
            "Coordinated prop inventory and logistics staging for upcoming weekend roadshows.",
            "Liaised with UGL officers to align visual branding with official state Merdeka themes."
        ],
        "systems_tools": "Graphic Production Tools, Cutting & Lamination Equipment, Rigid Display Boards.",
        "coursework": "IML303 (User Services in Libraries), IML152 (Introduction to Library Operations).",
        "reflection": "Visual marketing and engaging event props bridge the gap between static institutional collections and lively community participation. Investing effort in creative presentation drives higher engagement at public outreach booths."
    },
    {
        "day_num": 24,
        "week_num": 5,
        "date_str": "28/08/2026",
        "iso_date": "2026-08-28",
        "day_name": "Friday",
        "department": "Bahagian Perkhidmatan Perpustakaan dan Maklumat - UGL & Malaysia Quran Hour",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "09:00 AM",
        "clock_out": "06:00 PM",
        "supervisors": "Puan Norma Binti Abdullah @ Omar, Pegawai Unit Gerakan Literasi",
        "nature_of_work": (
            "Commenced work at 09:00 AM. Participated as an official institutional attendee in the nationwide 'Malaysia Quran Hour' program held in the PPAPP Main Auditorium from 09:00 AM to 11:00 AM, joining library leadership, staff, and community members in synchronized recitation and thematic literacy reflection. Following the conclusion of Quran Hour, returned to UGL to finalize promotional props and organize logistics for the upcoming offsite Ambang Merdeka exhibition at UiTM Cawangan Pulau Pinang. Adjourned for Friday prayer and lunch break from 12:15 PM to 02:45 PM. In the afternoon, conducted inventory audits of all promotional giveaways, brochures, child registration forms, and interactive quiz materials slated for the weekend roadshow. Staged exhibition assets in the loading bay and clocked out at 06:00 PM.\n\n"
            "Reflection: Participating in the Malaysia Quran Hour highlighted the library's role as an inclusive civic space supporting national socio-spiritual and moral literacy initiatives. Seamlessly shifting to exhibition logistics ensured complete readiness for our weekend deployment at UiTM Permatang Pauh."
        ),
        "activities": [
            "Represented PPAPP as active attendee in the nationwide Malaysia Quran Hour assembly (09:00 – 11:00 AM).",
            "Participated in post-program literary reflection and community discussion.",
            "Audited and packed promotional giveaways, brochures, and membership forms for UiTM roadshow.",
            "Loaded display stands, banners, and sound equipment into logistics transit staging.",
            "Conducted final coordination meeting with UGL team on booth operational rosters."
        ],
        "systems_tools": "Auditorium Multimedia Facilities, Event Logistics Checklist, PPAPP Registration Portals.",
        "coursework": "IML152 (Introduction to Library Operations), IML303 (User Services in Libraries).",
        "reflection": "National literacy initiatives thrive when public institutions participate wholeheartedly. Managing event preparation alongside spiritual literacy programs reinforced the broad civic responsibilities libraries shoulder."
    },
    {
        "day_num": 25,
        "week_num": 5,
        "date_str": "29/08/2026",
        "iso_date": "2026-08-29",
        "day_name": "Saturday",
        "department": "Unit Promosi & Outreach Komuniti - Ambang Merdeka @ UiTM Pulau Pinang",
        "location": "UiTM Cawangan Pulau Pinang, Kampus Permatang Pauh",
        "clock_in": "09:00 AM",
        "clock_out": "06:00 PM",
        "supervisors": "Puan Dayah (Promosi PPAPP), Puan Norma Binti Abdullah @ Omar",
        "nature_of_work": (
            "Arrived at UiTM Cawangan Pulau Pinang, Kampus Permatang Pauh at 08:30 AM for the major Ambang Merdeka State Educational Carnival; clocked in at 09:00 AM. Set up and manned the official PPAPP promotional exhibition booth (co-located in a shared pavilion with the Malaysian Maritime Enforcement Agency / Agensi Penguatkuasaan Maritim Malaysia - APMM). Acted as Event Marshall and Coordinator for the Children's Merdeka Coloring Competition across two high-density sessions: Session 1 from 11:00 AM to 12:30 PM and Session 2 from 01:00 PM to 02:30 PM. Distributed the 36 custom AI-designed coloring templates, managed materials distribution, judged submissions alongside school art teachers, and awarded educational book prizes. Adjourned for lunch from 02:30 PM to 03:30 PM. During the afternoon, manned the main counter, actively engaging university students, academic staff, and visiting families. Promoted PPAPP digital databases, u-Pustaka services, and registered dozens of new public members. Received commemorative event t-shirts and appreciation merchandise from event organizers and APMM. Maintained booth operations until 06:00 PM.\n\n"
            "Reflection: Operating as a PPAPP intern on my home turf at UiTM Permatang Pauh created a uniquely rewarding bridge between my professional identity as a UiTM Senior Library Assistant and my student fieldwork role. Collaborating with APMM officers in a shared tent demonstrated how inter-agency partnerships amplify public outreach reach and effectiveness."
        ),
        "activities": [
            "Set up PPAPP exhibition booth, banners, and interactive game stations at UiTM Permatang Pauh.",
            "Served as Event Marshall for two sessions of children's Merdeka coloring competitions (over 80 participants).",
            "Distributed AI-generated coloring templates and organized judging and prize ceremonies.",
            "Collaborated with Agensi Penguatkuasaan Maritim Malaysia (APMM) personnel on joint pavilion crowd management.",
            "Promoted statewide public library services, u-Pustaka national databases, and enrolled new members.",
            "Interacted with university faculty and visiting community members, explaining library networking benefits."
        ],
        "systems_tools": "PPAPP Mobile Outreach Infrastructure, u-Pustaka Portal, Event Registration Forms.",
        "coursework": "IML303 (User Services in Libraries), IML152 (Introduction to Library Operations).",
        "reflection": "Executing an outreach program at UiTM Permatang Pauh was a career highlight. It allowed me to showcase professional competency on familiar ground, illustrating how academic and public libraries can seamlessly collaborate to champion community literacy."
    },
    {
        "day_num": 26,
        "week_num": 5,
        "date_str": "30/08/2026",
        "iso_date": "2026-08-30",
        "day_name": "Sunday",
        "department": "Bahagian Perkhidmatan Perpustakaan dan Maklumat (BPPM) & Persediaan Merdeka",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "09:00 AM",
        "clock_out": "06:00 PM",
        "supervisors": "Puan Norma Binti Abdullah @ Omar, Cik Ummil Khairiah binti Azhar",
        "nature_of_work": (
            "Clocked in at 09:00 AM. In the early morning, performed technical processing and spine labeling on a newly cataloged batch of juvenile books. From 11:00 AM to 01:00 PM, assisted in conducting Sunday children's weekend reading activities at the Children's Library, guiding storytelling and literacy games for visiting families. Following lunch break from 01:00 PM to 02:00 PM, led the assembly-line packing of 100 official Merdeka promotional gift bags (*goodie bags*) containing fruit juice, fresh bread, educational bookmarks, and library brochures for participants of tomorrow's mega National Day celebration at Padang Kota Lama. Returned to the Children's Division at 03:00 PM to assist patrons and supervise the reading floor. Commenced thorough sanitization, book reshelving, and equipment cleanup at 05:00 PM, concluding at 05:40 PM. Clocked out at 06:00 PM.\n\n"
            "Reflection: Assembling 100 participant gift bags alongside routine children's programming underscored the behind-the-scenes logistical preparation required for massive state celebrations. Meticulous planning on Sunday ensures seamless execution during statewide public holidays."
        ),
        "activities": [
            "Affixed DDC classification spine labels and barcodes to new juvenile storybooks.",
            "Facilitated Sunday children's reading club and interactive educational games.",
            "Assembled and packed 100 official Merdeka participant gift bags (drinks, bread, stationery, brochures).",
            "Manned children's information desk and assisted parents with reading recommendations.",
            "Executed full floor sanitization, toy organization, and book reshelving at 05:00 PM.",
            "Audited packed logistical assets ready for early morning transport to George Town."
        ],
        "systems_tools": "Event Packing Inventories, DDC Juvenile Schedules, Children's Library Catalog.",
        "coursework": "IML152 (Introduction to Library Operations), IML303 (User Services in Libraries).",
        "reflection": "Logistical diligence is the bedrock of successful public outreach. Ensuring all 100 participant packs were cleanly assembled and staged guaranteed our team could mobilize effortlessly before dawn for the National Day parade."
    },

    # ==========================================
    # WEEK 6: 31 August 2026 – 05 September 2026
    # ==========================================
    {
        "day_num": 27,
        "week_num": 6,
        "date_str": "31/08/2026",
        "iso_date": "2026-08-31",
        "day_name": "Monday",
        "department": "Unit Promosi & Outreach Negeri - Sambutan Hari Kebangsaan Peringkat Negeri Pulau Pinang",
        "location": "Padang Kota Lama (Esplanade), George Town",
        "clock_in": "06:00 AM",
        "clock_out": "03:00 PM",
        "supervisors": "Puan Norma Binti Abdullah @ Omar (Pustakawan S9), Pegawai SUK Pulau Pinang",
        "nature_of_work": (
            "Mobilized at 04:00 AM; departed from Seberang Perai at 05:00 AM to travel across the Penang Bridge to Padang Kota Lama (Esplanade) in George Town for the official Penang State National Day Celebrations (*Sambutan Hari Kebangsaan Peringkat Negeri Pulau Pinang*). Reported on site and clocked in at 06:00 AM. Assembled and branded the official PPAPP promotional pavilion tent alongside state government agencies. At 09:00 AM, as the massive public parade concluded, thousands of citizens flooded the exhibition grounds. Actively promoted PPAPP statewide branch services, digital digital libraries, and mobile services. Spearheaded an innovative public engagement initiative distributing free *Aiskrim Malaysia* to visiting families, vocally announcing library services without electronic amplification and drawing immense crowds to the booth. Distributed all ice cream by 12:30 PM while simultaneously registering new members and distributing literacy brochures. Collected official VIP lunch provided by Setiausaha Kerajaan (SUK) Negeri Pulau Pinang at Dewan Sri Pinang at 01:00 PM. Commenced booth dismantling at 01:30 PM. Guarded departmental assets until heavy transport trucks arrived at 02:30 PM. Participated in a lively patriotic karaoke session with the pavilion musical ensemble singing *'Bahtera Merdeka'*. Concluded deployment and clocked out at 03:00 PM.\n\n"
            "Reflection: Participating in a state-level National Day event attended by tens of thousands was an electrifying experience. Our vocal 'free ice cream' marketing strategy proved that personal enthusiasm, approachable demeanor, and creative hospitality can break down bureaucratic reserve, allowing us to connect directly with citizens of all ages and backgrounds."
        ),
        "activities": [
            "Early morning mobilization (04:00 AM) and on-site event booth construction at Padang Kota Lama (06:00 AM).",
            "Manned official PPAPP pavilion during state-level National Day celebrations attended by huge public crowds.",
            "Conducted vocal promotional campaign distributing free traditional Aiskrim Malaysia to attract families.",
            "Engaged thousands of visitors, distributing brochures and promoting statewide library digital services.",
            "Liaised with Penang State Secretariat (SUK) protocol officers and secured logistics at Dewan Sri Pinang.",
            "Guarded and loaded institutional assets into transport trucks, concluding at 03:00 PM."
        ],
        "systems_tools": "PPAPP State Exhibition Pavilion, SUK Event Logistics Protocols, Promotional Media.",
        "coursework": "IML303 (User Services in Libraries), IML152 (Introduction to Library Operations).",
        "reflection": "The National Day outreach demonstrated how public libraries serve as pillars of civic pride and national unity. Engaging citizens amidst the festive atmosphere of Padang Kota Lama proved that marketing library services requires creative, proactive, and energetic outreach."
    },
    {
        "day_num": 28,
        "week_num": 6,
        "date_str": "03/09/2026",
        "iso_date": "2026-09-03",
        "day_name": "Thursday",
        "department": "Bahagian Perkhidmatan Perpustakaan dan Maklumat (BPPM) - Program Prasekolah",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "08:30 AM",
        "clock_out": "05:30 PM",
        "supervisors": "Puan Norma Binti Abdullah @ Omar, Cik Ummil Khairiah binti Azhar",
        "nature_of_work": (
            "Reported for duty at 08:30 AM. Following a schedule adjustment that re-routed duty from KOMTAR to headquarters, reported to BPPM. Prepared the Children's Activity Hall for a special educational visit from 45 kindergarten children from Tadika Kota Konstantinopel (TKK). At 10:30 AM, led an animated, interactive storytelling session featuring the classic fable *'The Smart Crow'* (*Gagak yang Bijak*). Employed expressive vocal modulation, visual flashcards, and physical props to engage the young audience, fostering enthusiastic participation and laughter from both pupils and teachers. Guided the children through hands-on school holiday craft activities, followed by an educational tour of the juvenile collection. Following lunch break from 01:00 PM to 02:00 PM, stationed at the Children's Division service desk. Supervised safe reading floor usage, assisted parents in finding graded readers, and managed circulation returns until clock-out at 05:30 PM.\n\n"
            "Reflection: Storytelling is a cornerstone pedagogical art in public librarianship. Bringing *'The Smart Crow'* to life for kindergarten children proved how narrative performance captivates young minds, stimulates vocabulary acquisition, and creates lasting positive associations with the library environment."
        ),
        "activities": [
            "Prepared Children's Activity Hall and audio-visual props for preschool visit.",
            "Conducted live interactive storytelling performance of 'The Smart Crow' for 45 TKK pupils (10:30 AM).",
            "Facilitated creative school holiday coloring and paper craft workshops for preschool children.",
            "Conducted guided children's library orientation tour tailored for early childhood development.",
            "Manned Children's Division circulation and information counter from 02:00 PM to 05:30 PM."
        ],
        "systems_tools": "Storytelling Visual Props, Children's Graded Readers, Koha Circulation Counter.",
        "coursework": "IML303 (User Services in Libraries), IML152 (Introduction to Library Operations).",
        "reflection": "Early childhood literacy programming shapes lifelong reading habits. Storytelling requires complete expressive immersion; seeing children thoroughly captivated reinforced the profound educational value of public library youth services."
    },
    {
        "day_num": 29,
        "week_num": 6,
        "date_str": "04/09/2026",
        "iso_date": "2026-09-04",
        "day_name": "Friday",
        "department": "Perpustakaan Cawangan KOMTAR (Tingkat 3) - Ulasan Buku & Media Digital",
        "location": "Perpustakaan Cawangan KOMTAR, George Town",
        "clock_in": "09:00 AM",
        "clock_out": "05:30 PM",
        "supervisors": "Pegawai Pengelola Perpustakaan KOMTAR, Puan Norma Binti Abdullah @ Omar",
        "nature_of_work": (
            "Departed for George Town early at 06:00 AM to navigate morning rush-hour island traffic; arrived at KOMTAR Level 3 at 08:35 AM and officially clocked in at 09:00 AM. Attached to the specialized urban commercial branch at KOMTAR. Received a digital media marketing assignment from branch supervisors: to conceptualize, script, record, and produce a high-impact video book review for official broadcast on the *PPAPP KOMTAR Facebook* page. Selected the compelling Malaysian youth novel *'KL Tower of Terror'* by Nayli Nasran. Drafted a structured, engaging review script (recorded in logbook appendix page 65) designed with an authentic conversational hook: comparing the protagonist Suria's grueling tower marathon staircase ascent with the relatable struggles of everyday life. Rehearsed delivery, set up tripod and lighting within the quiet reading stacks, and recorded the review on video. Edited the footage, added institutional branding, and submitted the finished video file to branch administrators for social media publication. Adjourned for Friday prayers and lunch from 12:15 PM to 02:45 PM. In the afternoon, assisted with branch counter operations and shelf maintenance. Stamped by PPAPP @ KOMTAR. Clocked out at 05:30 PM.\n\n"
            "Reflection: Digital book reviews on platforms like Facebook represent essential modern library marketing. Translating literary critique into snappy, relatable digital video content demonstrates how libraries can leverage social media algorithms to inspire youth reading in a smartphone-centric era."
        ),
        "activities": [
            "Reported to urban commercial branch at KOMTAR Level 3; assessed facility and user demographics.",
            "Selected Malaysian novel 'KL Tower of Terror' by Nayli Nasran for official promotional book review.",
            "Drafted structured review script incorporating relatable hooks, plot synopsis, and thematic critique.",
            "Recorded and edited a digital video book review formatted for PPAPP KOMTAR Facebook broadcast.",
            "Assisted in branch circulation and shelf maintenance during the afternoon session.",
            "Obtained official branch stamp: 'Perbadanan Perpustakaan Awam Pulau Pinang @ KOMTAR'."
        ],
        "systems_tools": "Digital Video Recording Equipment, Video Editing Software, Facebook Media Suite, Branch Stamp KOMTAR.",
        "coursework": "IML303 (User Services in Libraries), IML208 (Programming / ICT for Libraries).",
        "reflection": "Librarians must be confident digital communicators. Scripting and filming a video review for KOMTAR's social media illustrated the transition from traditional print curation to dynamic digital literary advocacy."
    },
    {
        "day_num": 30,
        "week_num": 6,
        "date_str": "05/09/2026",
        "iso_date": "2026-09-05",
        "day_name": "Saturday",
        "department": "Perpustakaan Cawangan Daerah Timur Laut - Perkhidmatan Sirkulasi & Rujukan",
        "location": "Perpustakaan Cawangan Daerah Timur Laut, Jalan Scotland, George Town",
        "clock_in": "09:00 AM",
        "clock_out": "06:00 PM",
        "supervisors": "Kak Sabrina, Encik Ismail (Pegawai Pengelola DTL), Puan Norma Binti Abdullah @ Omar",
        "nature_of_work": (
            "Arrived at Perpustakaan Cawangan Daerah Timur Laut (Georgetown) at 08:52 AM; clocked in at 09:00 AM. Welcomed and briefed by branch officers Kak Sabrina and Encik Ismail regarding the unique administrative role of this major district library serving the North-East District of Penang Island. Spent the first half of the shift (09:15 AM to 01:00 PM) performing systematic shelf-reading and reshelving across high-turnover circulating fiction and academic collections. Following lunch break from 01:00 PM to 02:00 PM, stationed at the Main Service Counter from 02:00 PM to 06:00 PM. Handled extensive walk-in patron inquiries, book loans, and returns. Processed telephone-based reference inquiries and executed telephonic book renewal transactions on Koha ILS for patrons unable to visit in person. Guided researchers through local Penang historical collections. Secured official branch verification stamp: 'Perbadanan Perpustakaan Awam Pulau Pinang @ Daerah Timur Laut'. Clocked out at 06:00 PM.\n\n"
            "Reflection: Managing the bustling Georgetown district branch on a Saturday provided excellent exposure to urban district library dynamics. Handling telephonic renewals and assisting diverse urban researchers reinforced the imperative of prompt, courteous, and accurate customer service in maintaining community trust."
        ),
        "activities": [
            "Received district branch orientation from Kak Sabrina and En. Ismail on collection layout and services.",
            "Conducted comprehensive shelf-reading and reshelving across adult fiction and reference bays.",
            "Manned main circulation service desk from 02:00 PM to 06:00 PM on Koha ILS.",
            "Handled phone-in patron inquiries and executed telephonic book renewals on Koha.",
            "Provided reference assistance to urban researchers utilizing the Penang local heritage collection.",
            "Obtained official branch stamp: 'Perbadanan Perpustakaan Awam Pulau Pinang @ Daerah Timur Laut'."
        ],
        "systems_tools": "Koha ILS Circulation System, Telephony System, DDC 23, Branch Stamp Daerah Timur Laut.",
        "coursework": "IML303 (User Services in Libraries), IML152 (Introduction to Library Operations).",
        "reflection": "Concluded Week 6 with strong operational proficiency across island branch facilities. Experiencing how the North-East District branch serves an active metropolitan community deepened my appreciation of public library adaptability."
    },

    # ==========================================
    # WEEK 7: 08 September 2026 – 12 September 2026
    # "PROJEK KHAS: 360° VIRTUAL TOUR PPAPP" (Planning & Field Shooting)
    # ==========================================
    {
        "day_num": 31,
        "week_num": 7,
        "date_str": "08/09/2026",
        "iso_date": "2026-09-08",
        "day_name": "Tuesday",
        "department": "Bahagian Teknologi Maklumat & Pengurusan - Permulaan Projek Khas (Lawatan Maya 360°)",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "09:00 AM",
        "clock_out": "06:00 PM",
        "supervisors": "Puan Norma Binti Abdullah @ Omar (Pustakawan S9), Encik Hairul Fikri Bin Omar (Penolong Pegawai TM FA5)",
        "nature_of_work": (
            "Clocked in at 09:00 AM following scheduled Monday weekly rest. Attended high-level project briefing with Puan Norma Binti Abdullah @ Omar and Encik Hairul Fikri Bin Omar regarding the mandatory Industrial Training Special Project (*Projek Khas*). Formally assigned to develop a comprehensive, interactive 360° Virtual Tour web application showcasing PPAPP Seberang Jaya Headquarters and key network branches. Officially appointed as **Group Leader** (*Ketua Kumpulan*) for the project team, directing team members Rizq Syahmi Bin Muhammad Fuad and Muhammad Aliff Bin Md Khairani. As team leader, spearheaded project planning and formulated a 5-stage technical execution roadmap: (1) Branch Reconnaissance & Node Identification, (2) Floor Marking & Camera Calibration, (3) Panoramic HDR Photography, (4) Image Stitching & Metadata Cataloging, and (5) Web Programming & GitHub Hosting. Established field shooting protocols using blue automotive masking tape to mark non-destructive tripod floor nodes. Created detailed shooting timetables covering Bertam, Jawi, Bukit Mertajam, AEON Alma, KOMTAR, Georgetown, and Seberang Jaya HQ. Simultaneously designed official institutional advocacy posters on Integrity (*Integriti*), Anti-Corruption (*Anti-Rasuah*), and Anti-Drugs (*Anti-Dadah*) for library display. Clocked out at 06:00 PM.\n\n"
            "Reflection: Stepping into the role of Group Leader for this major technological undertaking allowed me to leverage both my senior professional background at UiTM PTAR and my technical informatics coursework. Designing an interactive 360° virtual tour represents a cutting-edge digital transformation that dramatically expands public accessibility for PPAPP."
        ),
        "activities": [
            "Attended official briefing on Special Project (Projek Khas) with Puan Norma and En. Hairul Fikri.",
            "Appointed Group Leader of the 3-member intern technical development team.",
            "Formulated project masterplan, technical workflow protocol, and branch shooting schedule.",
            "Established technical standards for 360° panoramic photography (Insta360 camera, tripod leveling, tape floor nodes).",
            "Designed institutional posters on Integrity, Anti-Corruption, and Anti-Drugs for library displays.",
            "Coordinated logistics, transport, and equipment allocations for statewide branch shooting."
        ],
        "systems_tools": "Project Management Plan, 360° Photography Guidelines, Canva / Adobe Suite for Integrity Posters.",
        "coursework": "IML208 (Programming / ICT for Libraries), IMC151 (Organization & Access to Information).",
        "reflection": "Effective project leadership requires clear delegation, rigorous workflow standardization, and proactive timeline management. Setting clear technical standards on Day 1 ensured our team executed field shoots with zero wasted motion."
    },
    {
        "day_num": 32,
        "week_num": 7,
        "date_str": "09/09/2026",
        "iso_date": "2026-09-09",
        "day_name": "Wednesday",
        "department": "Projek Khas 360° Virtual Tour - Penggambaran Lapangan Cawangan Bertam",
        "location": "Perpustakaan Cawangan Bertam, Kepala Batas, Seberang Perai Utara",
        "clock_in": "09:00 AM",
        "clock_out": "06:00 PM",
        "supervisors": "Pegawai Pengelola Perpustakaan Bertam, Puan Norma Binti Abdullah @ Omar",
        "nature_of_work": (
            "Clocked in at 09:00 AM directly at Perpustakaan Cawangan Bertam in Kepala Batas to execute Day 1 of statewide field panoramic shooting. As Group Leader, directed the photography sequence from 09:20 AM to 11:00 AM using an Insta360 panoramic camera mounted on an eye-level calibrated tripod (1.5 meters height) with built-in bubble spirit leveling. Implemented our floor-marking protocol using blue automotive masking tape (marking an 'X' for shoot points, '/' for completed points, and '*' for problematic lighting nodes). Systematically captured high-dynamic-range (HDR) 360° equirectangular panoramas across all major functional zones: Entrance Plaza, Main Circulation Counter, Children's Library, Adult Fiction Stacks, Reference Stacks, and Multimedia Lab. Ensured zero patron disruption and verified exposure consistency across dual wide-angle fisheye lenses. Departed Bertam at 11:15 AM and returned to technical lab. Spent the afternoon (01:00 PM to 06:00 PM) initializing the official project GitHub repository (`github.com/aplikasi-perpustakaan`), processing dual-fisheye RAW files, executing optical stitching, and coding the baseline JavaScript/Pannellum viewer framework. Clocked out at 06:00 PM.\n\n"
            "Reflection: Field shooting at Bertam validated our technical methodology. Marking floor nodes with non-marring automotive tape and maintaining consistent tripod elevation ensured seamless optical stitching, establishing a solid foundation for our web application."
        ),
        "activities": [
            "Conducted Day 1 of field panoramic photography at Perpustakaan Cawangan Bertam.",
            "Calibrated Insta360 dual-lens camera, leveling tripod at 1.5m eye-level standard.",
            "Applied non-destructive blue tape floor marking protocol to establish navigation hotspots.",
            "Captured 18 high-resolution 360° equirectangular panorama nodes covering all branch facilities.",
            "Initialized GitHub repository (github.com/aplikasi-perpustakaan) and coded baseline web viewer.",
            "Processed RAW imagery, executed dual-lens stitching, and eliminated tripod nadir artifacts."
        ],
        "systems_tools": "Insta360 Dual-Lens Camera, Leveled Tripod, Blue Automotive Tape, GitHub, Pannellum / Three.js Viewer.",
        "coursework": "IML208 (Programming for Libraries), IML206 (Preservation & Conservation).",
        "reflection": "Precision in the field prevents agonizing headaches in post-production. Maintaining rigorous leveling and consistent node spacing at Bertam ensured our equirectangular panoramas stitched flawlessly without optical distortion."
    },
    {
        "day_num": 33,
        "week_num": 7,
        "date_str": "10/09/2026",
        "iso_date": "2026-09-10",
        "day_name": "Thursday",
        "department": "Projek Khas 360° Virtual Tour - Penggambaran Lapangan Cawangan Jawi",
        "location": "Perpustakaan Cawangan Jawi, Seberang Perai Selatan",
        "clock_in": "09:00 AM",
        "clock_out": "06:00 PM",
        "supervisors": "Pegawai Pengelola Perpustakaan Jawi, Encik Hairul Fikri Bin Omar",
        "nature_of_work": (
            "Clocked in at 09:00 AM at Perpustakaan Cawangan Jawi in South Seberang Perai (SPS) for Day 2 of field shooting. Conducted equipment inspection and ambient light calibration. Initiated systematic photography from 09:10 AM to 10:40 AM. Mapped 15 strategic navigational nodes covering the library facade, foyer, circulation desk, general reading hall, IT terminal area, and local collection alcove. Directed team members in adjusting window blinds to balance severe morning solar glare with indoor fluorescent illumination. Concluded shooting at 10:40 AM and returned to Seberang Jaya HQ technical lab by 11:30 AM. Dedicated the remainder of the working shift (11:30 AM to 06:00 PM) to intensive frontend programming. Coded interactive navigation hotspots linking spatial nodes, implemented a floating compass widget, configured pitch/yaw transition limits, and programmed custom metadata pop-up modals displaying department descriptions, opening hours, and collection highlights. Clocked out at 06:00 PM.\n\n"
            "Reflection: Handling high-contrast natural lighting at Jawi required agile camera exposure compensation. Transforming static 360° imagery into an interactive web experience through JavaScript programming deepened my technical mastery of modern web development in library environments."
        ),
        "activities": [
            "Executed Day 2 of panoramic field mapping at Perpustakaan Cawangan Jawi (SPS).",
            "Captured 15 strategic 360° panoramic HDR nodes under balanced lighting adjustments.",
            "Processed equirectangular projections and integrated assets into project directory structure.",
            "Programmed interactive hotspot coordinates (yaw/pitch) linking adjacent branch nodes.",
            "Developed JavaScript UI modals displaying rich branch metadata, collection guides, and staff profiles.",
            "Committed code updates and image assets to GitHub repository (github.com/aplikasi-perpustakaan)."
        ],
        "systems_tools": "Insta360 Camera Suite, JavaScript / JSON Data Schemas, Git / GitHub Repository, VS Code.",
        "coursework": "IML208 (Programming / ICT for Libraries), IMC151 (Organization & Access to Information).",
        "reflection": "Programming spatial hotspot transitions is both an art and a science. Crafting seamless navigation between rooms allows users to explore branch layouts intuitively, exactly as if walking through the physical space."
    },
    {
        "day_num": 34,
        "week_num": 7,
        "date_str": "11/09/2026",
        "iso_date": "2026-09-11",
        "day_name": "Friday",
        "department": "Projek Khas 360° Virtual Tour - Penggambaran Bukit Mertajam & AEON Alma",
        "location": "Cawangan Bukit Mertajam & AEON Mall Alma, Seberang Perai Tengah",
        "clock_in": "09:00 AM",
        "clock_out": "06:00 PM",
        "supervisors": "En. Hazwan (BM), Pegawai Pengelola AEON Alma, Puan Norma Binti Abdullah @ Omar",
        "nature_of_work": (
            "Clocked in at 09:00 AM at Perpustakaan Cawangan Bukit Mertajam for Day 3 of field shooting. Leveraging our familiarity from the Week 4 rotation, executed rapid, high-efficiency photographic mapping across BM branch between 09:05 AM and 09:55 AM, capturing 12 critical interior nodes. Packed equipment and transited to AEON Mall Alma, arriving at 10:30 AM. Calibrated camera settings for the mall's distinctive commercial artificial lighting environment, capturing 10 panoramic nodes between 11:00 AM and 11:30 AM covering the storefront entrance, retail-facing circulation desk, children's zone, and reading lounge. Adjourned for Friday prayers and lunch from 12:15 PM to 02:15 PM. Returned to Seberang Jaya HQ technical lab at 02:45 PM. Focused the afternoon session on tackling technical backlogs: re-stitching complex lighting panoramas from Bertam and Jawi, correcting optical alignment stitching seams, optimizing file compression for fast web delivery, and debugging JavaScript branch-switching navigation logic on the GitHub repository (`github.com/aplikasi-perpustakaan`). Clocked out at 06:00 PM.\n\n"
            "Reflection: Managing multi-site field shoots within tight schedules tested our team's operational discipline. Overcoming stitching anomalies in the afternoon reinforced that methodical technical debugging is essential to delivering professional, enterprise-grade digital products."
        ),
        "activities": [
            "Conducted rapid 360° panoramic field shoot at Bukit Mertajam branch (09:05 – 09:55 AM).",
            "Transited to AEON Mall Alma branch; completed retail-environment panoramic mapping (11:00 – 11:30 AM).",
            "Captured a combined total of 22 equirectangular HDR panoramic images across two branches.",
            "Tackled post-production backlog: resolved stitching seam misalignments and nadir tripod patches.",
            "Optimized image compression (reducing 40MB raw panoramas to 4MB high-quality web assets).",
            "Debugged JavaScript multi-branch navigation switcher on GitHub (github.com/aplikasi-perpustakaan)."
        ],
        "systems_tools": "Insta360 HDR Capture, Image Stitching Engines, Web Image Optimizers, GitHub, JavaScript.",
        "coursework": "IML208 (Programming for Libraries), IML206 (Preservation & Conservation).",
        "reflection": "Web performance optimization is paramount for public accessibility. Compressing high-resolution panoramas without sacrificing visual fidelity ensures our virtual tour runs smoothly even on mobile devices with modest data connections."
    },
    {
        "day_num": 35,
        "week_num": 7,
        "date_str": "12/09/2026",
        "iso_date": "2026-09-12",
        "day_name": "Saturday",
        "department": "Projek Khas 360° Virtual Tour - Penggambaran KOMTAR & Georgetown",
        "location": "Perpustakaan KOMTAR & Cawangan Daerah Timur Laut, George Town",
        "clock_in": "09:00 AM",
        "clock_out": "06:00 PM",
        "supervisors": "Kak Sabrina, En. Ismail (DTL), Puan Norma Binti Abdullah @ Omar",
        "nature_of_work": (
            "Crossed over to Penang Island, clocking in at 09:00 AM at Perpustakaan KOMTAR (Level 3) for Day 4 of panoramic field shoots. Executed high-precision photography across KOMTAR's urban commercial layout from 09:00 AM to 10:30 AM, capturing 12 strategic nodes. Traveled to Perpustakaan Cawangan Daerah Timur Laut (Georgetown) along Jalan Scotland, arriving at 11:00 AM. Conducted extensive photographic mapping of this major two-story heritage district library until 03:00 PM, capturing 24 comprehensive nodes spanning the grand foyer, administrative counter, children's discovery area, teen corner, adult lending hall, and reference research rooms. Adjourned for lunch and returned to Seberang Jaya HQ at 03:30 PM. From 03:30 PM to 06:00 PM, integrated all island branch assets into the unified codebase on GitHub (`github.com/aplikasi-perpustakaan`), linking KOMTAR and Georgetown nodes into the statewide map interface. Verified responsive layout rendering across mobile screens and clocked out at 06:00 PM.\n\n"
            "Reflection: Successfully completing panoramic capture across both Penang Island branches concluded an intensive week of statewide fieldwork. Documenting both modern high-rise civic centers (KOMTAR) and historic suburban heritage facilities (Georgetown) ensured our virtual tour truly reflects Penang's rich architectural and civic diversity."
        ),
        "activities": [
            "Conducted panoramic field mapping at Perpustakaan KOMTAR Level 3 (09:00 – 10:30 AM; 12 nodes).",
            "Executed comprehensive two-story panoramic capture at Georgetown District Library (11:00 AM – 03:00 PM; 24 nodes).",
            "Captured total of 36 high-resolution panoramic scenes across Penang Island facilities.",
            "Integrated island branch assets into the central GitHub codebase (github.com/aplikasi-perpustakaan).",
            "Programmed statewide geographic interactive selector allowing seamless branch jumping.",
            "Tested cross-platform web UI responsiveness across desktop, tablet, and mobile browsers."
        ],
        "systems_tools": "Insta360 Equipment, GitHub Project Repository, Mobile Device Emulator, CSS3 Media Queries.",
        "coursework": "IML208 (Programming for Libraries), IML303 (User Services in Libraries).",
        "reflection": "Concluded Week 7 having successfully captured all target satellite branches. As team leader, seeing our rigorous schedule met with 100% completion across all remote locations provided immense professional satisfaction."
    },

    # ==========================================
    # WEEK 8: 15 September 2026 – 18 September 2026
    # "PROJEK KHAS: INTEGRATION, TESTING & PRESENTATION"
    # ==========================================
    {
        "day_num": 36,
        "week_num": 8,
        "date_str": "15/09/2026",
        "iso_date": "2026-09-15",
        "day_name": "Tuesday",
        "department": "Projek Khas 360° Virtual Tour - Penggambaran Ibu Pejabat Seberang Jaya",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "09:00 AM",
        "clock_out": "06:00 PM",
        "supervisors": "Puan Norma Binti Abdullah @ Omar (Pustakawan S9), Encik Hairul Fikri Bin Omar",
        "nature_of_work": (
            "Clocked in at 09:00 AM at PPAPP Seberang Jaya Headquarters for Day 5 (Final Field Shoot). Dedicated the day to capturing the flagship Seberang Jaya Main Library facility. Commenced spatial mapping and node marking across the expansive Ground Floor at 09:15 AM. Systematically captured the Main Entrance, Customer Service Counters, Exhibition Gallery, Auditorium Foyer, and Children's Library, concluding the ground floor by 12:30 PM. Implemented our strict public privacy protocol: proactively pausing shooting whenever visiting patrons requested not to appear in public panoramic frames, waiting for clearance before capturing exposures. Following lunch break from 01:00 PM to 02:00 PM, executed First Floor panoramic photography, mapping Adult Stacks, Reference & Local History Collections, Technical Services (BPPK), IT Labs (BTM), and Senior Administration. Finished shooting at 04:30 PM (capturing 32 master nodes). Spent remaining hours stitching HQ panoramas, configuring high-resolution floor plans, and linking HQ assets into the master GitHub platform (`github.com/aplikasi-perpustakaan`). Reviewed documentation appendices (pages 62–64). Clocked out at 06:00 PM.\n\n"
            "Reflection: Completing the photography for headquarters represented the pinnacle of our fieldwork. Enforcing patron privacy protocols demonstrated professional ethics in practice, ensuring that public digital projects uphold citizen privacy while celebrating library spaces."
        ),
        "activities": [
            "Mapped and marked 32 strategic panoramic photography nodes across PPAPP Seberang Jaya HQ.",
            "Captured Ground Floor facilities (Entrance, Circulation, Gallery, Children's Library) by 12:30 PM.",
            "Enforced public privacy protocol, respecting patrons' wishes regarding photographic inclusion.",
            "Captured First Floor facilities (Reference, Adult Lending, BPPK, BTM, Administration) by 04:30 PM.",
            "Stitched 32 master equirectangular projections and eliminated nadir camera tripod shadows.",
            "Integrated HQ floorplan radar navigation into GitHub codebase (github.com/aplikasi-perpustakaan)."
        ],
        "systems_tools": "Insta360 Panoramic Suite, Photoshop Nadir Inpainting, GitHub Repository, Leaflet/Radar JS.",
        "coursework": "IML208 (Programming for Libraries), IML152 (Introduction to Library Operations).",
        "reflection": "Respecting patron privacy is paramount during public documentation. Balancing transparent communication with visitors while capturing pristine, uncluttered architectural views demonstrated real-world professional maturity."
    },
    {
        "day_num": 37,
        "week_num": 8,
        "date_str": "17/09/2026",
        "iso_date": "2026-09-17",
        "day_name": "Thursday",
        "department": "Bahagian Teknologi Maklumat - Pengauditan Sistem, Ujian & Dokumentasi",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "08:30 AM",
        "clock_out": "05:30 PM",
        "supervisors": "Encik Hairul Fikri Bin Omar (Penolong Pegawai TM FA5), Puan Norma Binti Abdullah @ Omar",
        "nature_of_work": (
            "Clocked in at 08:30 AM following the Malaysia Day (Hari Malaysia) public holiday on Wednesday (16 September). Dedicated the penultimate day of industrial training to comprehensive system quality assurance, cross-platform performance auditing, and presentation preparation. Conducted systematic end-to-end testing of the complete *PPAPP 360° Virtual Tour Web Application* on the GitHub staging environment (`github.com/aplikasi-perpustakaan`). Verified smooth 60fps pan, tilt, and zoom transitions, mobile device gyroscope motion tracking, correct floorplan radar orientation, and interactive metadata popup accuracy across all 7 mapped library locations (Seberang Jaya HQ, Bertam, Jawi, Bukit Mertajam, AEON Alma, KOMTAR, and Georgetown). Resolved minor hyperlink pathing bugs and optimized web asset pre-loading to ensure sub-2-second load times. Authored a comprehensive technical User and Maintenance Manual documenting repository architecture, equirectangular specs, and procedures for future staff to add new branch nodes. Structured and rehearsed the official executive presentation slide deck with team members. Clocked out at 05:30 PM.\n\n"
            "Reflection: Rigorous quality assurance is what elevates an academic project into an enterprise-ready institutional system. Testing the virtual tour rigorously across multiple devices ensured our deliverable represents a polished, enduring asset for PPAPP."
        ),
        "activities": [
            "Conducted comprehensive quality assurance audit on GitHub staging platform (github.com/aplikasi-perpustakaan).",
            "Validated 60fps panoramic rendering, mobile gyroscope tracking, and hotspot accuracy across all 7 libraries.",
            "Optimized asset pre-caching, achieving fast sub-2-second scene loading times.",
            "Authored comprehensive Technical Maintenance Manual and developer documentation.",
            "Designed executive presentation slide deck highlighting problem statement, workflow, and system architecture.",
            "Conducted formal presentation rehearsal with intern team members Rizq and Aliff."
        ],
        "systems_tools": "GitHub Pages Staging, Google Chrome DevTools / Lighthouse Audit, Multi-Device Testing Suite.",
        "coursework": "IML208 (Programming / ICT for Libraries), IMC151 (Organization & Access to Information).",
        "reflection": "A software project is never truly finished until it is thoroughly tested and documented. Producing a clear technical manual ensures PPAPP ICT staff can easily maintain, update, and expand the virtual tour long after our internship concludes."
    },
    {
        "day_num": 38,
        "week_num": 8,
        "date_str": "18/09/2026",
        "iso_date": "2026-09-18",
        "day_name": "Friday",
        "department": "Pentadbiran & BTM - Pembentangan Akhir Projek Khas & Penutup Latihan Industri",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "08:30 AM",
        "clock_out": "05:00 PM",
        "supervisors": "Puan Norma Binti Abdullah @ Omar (Pustakawan S9), Encik Hairul Fikri Bin Omar, Ketua-Ketua Bahagian",
        "nature_of_work": (
            "Commenced the 38th and final day of industrial training at 08:30 AM. During the morning session (09:00 AM to 11:30 AM), conducted final User Acceptance Testing (UAT) and a preliminary walkthrough with BTM supervisor Encik Hairul Fikri Bin Omar, receiving formal administrative clearance. Adjourned for Friday prayers and celebratory lunch from 12:15 PM to 02:15 PM. At 02:30 PM, convened in the Main Meeting Room for the official Final Project Presentation of the *PPAPP 360° Virtual Tour System* before an evaluation panel comprising primary supervisor Puan Norma Binti Abdullah @ Omar, Encik Hairul Fikri Bin Omar, and divisional heads. As Group Leader, led the oral presentation: introduced the project background, demonstrated the live interactive web platform across desktop and smartphone interfaces, explained the technical shooting and coding methodology, and highlighted how virtual accessibility advances PPAPP's Strategic Development Plan. Facilitated live Q&A, receiving high commendations from the panel for technical execution and practical utility. Formally handed over the complete master dataset, high-resolution equirectangular source files, technical documentation, and administrative control of the GitHub repository (`github.com/aplikasi-perpustakaan`). Concluded with an official exit briefing, expressed heartfelt gratitude to PPAPP leadership and staff, and completed final clock-out at 05:00 PM.\n\n"
            "Reflection: Completing the 8-week industrial training at PPAPP with a highly successful, universally praised project presentation was deeply fulfilling. The experience enriched my professional repertoire, bridged academic theory with public service practice, and reaffirmed the transformative role of library informatics in modern society."
        ),
        "activities": [
            "Conducted formal User Acceptance Testing (UAT) walkthrough with BTM systems supervisor.",
            "Delivered executive oral presentation and live demonstration of the PPAPP 360° Virtual Tour system.",
            "Showcased live multi-branch virtual navigation, interactive informational modals, and mobile gyroscope mode.",
            "Addressed panel inquiries during Q&A, defending architectural and user experience design decisions.",
            "Formally transferred master panoramic digital assets, source code, and GitHub repository ownership to PPAPP.",
            "Participated in official exit interview with Puan Norma; completed internship administrative sign-off."
        ],
        "systems_tools": "PPAPP 360° Virtual Tour Live Platform, Presentation Multimedia Suite, Master Asset Archive.",
        "coursework": "IML310 (Library Fieldworks - All CLOs), IML208, IML303, IML209, IML255, IML206.",
        "reflection": "The internship at PPAPP has been an extraordinary journey of professional growth and leadership. Leading a successful technological innovation while immersing myself in public library operations has enriched my capabilities as a library professional, preparing me to contribute even more effectively to Malaysia's information landscape."
    }
]

# Weekly Summaries Data
WEEKLY_SUMMARIES = [
    {
        "week_num": 1,
        "date_range": "27 July 2026 – 31 July 2026",
        "department": "Pentadbiran, BPPM (Sirkulasi, Rujukan, Kanak-Kanak, E-Sport)",
        "activities_summary": "Completed official reporting and TimeTec HR onboarding. Participated in comprehensive facility orientation. Conducted physical condition inspections on newly delivered book shipments in Acquisitions. Assigned to BPPM: assisted in shelving and shelf-reading circulating collections with En. Yusri; conducted archival reference research on former Penang State Secretaries; facilitated official educational visit of 40 pupils from SRAATI Berseri, Perlis (acting as emcee and tour guide); operated Koha ILS main circulation desk under Pn. Maziah and Cik Yages, handling check-ins, check-outs, fee collection under official tariff guidelines, and foreign member registration; processed juvenile book arrivals with DDC stickers in Children's Library; managed i-Play Toy Zone tracking; inspected E-Sport gaming simulator and assisted Friday public craft workshops.",
        "skills_developed": "Mastery of TimeTec HR mobile tracking, Koha circulation desk and patron registration workflows, public service fee collection protocols via DuitNow QR and POS thermal receipting, youth crowd management, and public storytelling facilitation.",
        "challenges": "Managing high-volume patron queues during Friday peak hours and navigating complex historical state administrative files during archival reference research.",
        "solutions": "Consulted senior library officers Puan Maziah and Cik Ummil for fee collection nuances; established structured chronological indexing for the archival search.",
        "goals_next_week": "Rotate to Bahagian Pengurusan dan Pembangunan Koleksi (BPPK) for technical processing and cataloging attachment; aim to achieve high-volume processing speed and master Koha cataloging."
    },
    {
        "week_num": 2,
        "date_range": "03 August 2026 – 07 August 2026",
        "department": "Bahagian Pengurusan & Pembangunan Koleksi (BPPK)",
        "activities_summary": "Full-week intensive technical processing and cataloging attachment in BPPK. Applied High-Frequency RFID smart tags (2nd page from back) and call number spine labels (2.5 cm from base) on cataloged books. Achieved high-throughput processing speed, surpassing departmental KPI (100 books/day) by processing 140 books on Day 1, 145 on Day 2, 213 on Day 3, 98 on Day 4, and 33 on Day 5 (Total: 632 books processed). Performed transit sorting of processed books into branch-specific distribution pigeonholes. Underwent cataloging training on Koha ILS under Puan Liza, performing copy cataloging and MARC21 tag verification via Z39.50 protocol for 3 titles. Received specialized archival book jacketing training from veteran technician Uncle Parneswaran, mastering precision corner mitering and plastic bonding on 25 high-value and reference 'Mother Copies' (RM100+).",
        "skills_developed": "High-speed assembly-line physical book processing, RFID transponder encoding, MARC21 bibliographic tagging in Koha, DDC 23rd Edition call number assignment, branch transit logistics, and professional archival plastic book jacketing.",
        "challenges": "Maintaining strict measurement precision (2.5 cm spine label height, bubble-free plastic jacketing) during high-speed physical processing of hundreds of volumes.",
        "solutions": "Utilized precision measuring gauges and bone folders under Uncle Parneswaran's guidance, establishing an efficient, ergonomic physical workflow.",
        "goals_next_week": "Rotate to Bahagian Teknologi Maklumat (BTM); learn server room administration, structured cabling, and develop software solutions for library operations."
    },
    {
        "week_num": 3,
        "date_range": "10 August 2026 – 15 August 2026",
        "department": "Bahagian Teknologi Maklumat (BTM) & Unit Promosi",
        "activities_summary": "Attached to BTM under En. Hairul Fikri Bin Omar. Inspected central server room, core switchboards, and structured network infrastructure. Assisted in pulling and trunking Cat6 network cables in Bahagian Kewangan. Mastered rapid OS deployment and computer cloning using Ventoy multi-boot USBs and disk imaging for library workstations. Conducted community outreach at SK Permatang Pasir, managing interactive quiz booths for 150+ students. Commenced development of the 'Luna Dashboard' mini-project, designing SQL queries and UI components to visualize Koha circulation metrics. Served as emcee for an English-speaking kindergarten visit. Underwent hands-on networking training with En. Saifol and En. Amir, learning ANSI/TIA-568B color coding, stripping, and RJ45 modular crimping with cable tester verification. Handled Saturday peak operations at Children's Library and Main Circulation desk.",
        "skills_developed": "Structured Cat6 network cable routing, RJ45 termination to T-568B standards, Ventoy OS imaging, SQL database querying on Koha MariaDB, dashboard UI design, and bilingual public event emceeing.",
        "challenges": "Tackling intricate network cabling in tight office conduits and balancing complex database schema design with unexpected front-of-house emceeing duties.",
        "solutions": "Maintained meticulous attention to wiring color codes; modularized dashboard development into clear, achievable technical sprints.",
        "goals_next_week": "Commence statewide branch library rotation network; observe operational models across rural, town, digital, and mall-based branch facilities."
    },
    {
        "week_num": 4,
        "date_range": "18 August 2026 – 22 August 2026",
        "department": "Bahagian Rangkaian Perpustakaan (PDP, AEON Alma, PDTG, PBA, BM)",
        "activities_summary": "Extensive 5-day rotation across PPAPP's diverse branch library network. Day 17: Visited Perpustakaan Desa Penanti (PDP) under Puan Rohana; analyzed single-staff rural operations, cleared roof gutters to protect facilities, and processed rural collections. Day 18: Conducted multi-agency school outreach at SK Machang Bubuk, followed by deployment to AEON Mall Alma branch to study retail commercial library operations and counter circulation. Day 19: Attached to Perpustakaan Digital Tasek Gelugor (PDTG); executed facility opening, organized children's collections, and reshelved adult stacks. Day 20: Stationed at Perpustakaan Pekan Bagan Ajam (PBA); studied 2-story town branch zoning, serials archiving, and evaluated PS5 gaming facilities as a youth engagement magnet. Day 21: Attached to Bukit Mertajam branch under En. Hazwan; conducted shelving, manned Saturday circulation counter, and processed newly transferred books.",
        "skills_developed": "Comparative operational analysis of diverse library models (rural, shopping-mall, digital, town, district), grassroots rural librarianship, retail public service adaptation, and branch collection circulation.",
        "challenges": "Adapting daily to entirely different physical facilities, computer setups, patron demographics, and localized operational constraints across Seberang Perai.",
        "solutions": "Approached each branch with an observant, adaptable mindset, actively engaging local branch supervisors and immediately supporting on-site tasks.",
        "goals_next_week": "Engage in state-level Bulan Kebangsaan outreach and literacy campaigns with Unit Gerakan Literasi (UGL); prepare for National Day celebrations."
    },
    {
        "week_num": 5,
        "date_range": "26 August 2026 – 30 August 2026",
        "department": "Unit Gerakan Literasi (UGL) & Promosi Komuniti",
        "activities_summary": "Attached to Unit Gerakan Literasi (UGL) for Bulan Kebangsaan and literacy campaigns. Facilitated inclusive library visit for special needs students (PPKI) from SK Bandar Baru Perda, guiding tactile reading and sensory games. Leveraged generative AI graphics software to design 36 bespoke Merdeka coloring contest sheets tailored for 3 age categories. Designed and fabricated physical promotional props, photo-booth installations, and educational trivia boards for state roadshows. Represented PPAPP as active attendee in nationwide Malaysia Quran Hour in the main auditorium. Manned PPAPP promotional pavilion at the Ambang Merdeka Carnival at UiTM Cawangan Pulau Pinang (Permatang Pauh), co-located with APMM; served as Event Marshall for two sessions of children's coloring contests and registered new members. Processed juvenile books and packed 100 participant gift bags for National Day.",
        "skills_developed": "Inclusive special education (PPKI) library facilitation, generative AI design application in library marketing, physical event prop fabrication, large-scale community event coordination, and inter-agency collaboration with APMM.",
        "challenges": "Managing sensory engagement for special needs students with diverse developmental profiles, and coordinating large outdoor crowd flows during the UiTM carnival.",
        "solutions": "Applied patient, individualized guidance and clear visual aids for PPKI students; collaborated closely with APMM officers to manage carnival queues smoothly.",
        "goals_next_week": "Execute National Day deployment at Padang Kota Lama; conduct kindergarten storytelling at HQ; film Facebook video book review at KOMTAR."
    },
    {
        "week_num": 6,
        "date_range": "31 August 2026 – 05 September 2026",
        "department": "Unit Promosi, BPPM, Perpustakaan KOMTAR, Cawangan Daerah Timur Laut",
        "activities_summary": "Day 27: Mobilized at 04:00 AM for state-level Hari Kebangsaan celebrations at Padang Kota Lama (Esplanade, George Town); manned PPAPP pavilion, distributed free traditional Aiskrim Malaysia, vocally promoted library services to thousands of citizens, and secured VIP logistics. Day 28: Conducted animated storytelling performance of 'The Smart Crow' for 45 pupils from Tadika Kota Konstantinopel (TKK) at HQ, facilitating holiday crafts and children's counter. Day 29: Attached to KOMTAR Level 3 branch; scripted, recorded, and produced an official digital video book review of Malaysian novel 'KL Tower of Terror' by Nayli Nasran for PPAPP Komtar Facebook broadcast. Day 30: Stationed at Georgetown District Library (Daerah Timur Laut); conducted shelf-reading, manned main service desk, handled telephone inquiries, and executed telephonic book renewals on Koha.",
        "skills_developed": "Large-scale public advocacy and crowd engagement, theatrical storytelling for early childhood education, digital scriptwriting and video book review production for social media, and metropolitan district library service desk management.",
        "challenges": "Early morning 04:00 AM mobilization and managing massive festival crowds at Padang Kota Lama without amplification; filming video review in quiet library stacks.",
        "solutions": "Maintained high vocal energy and positive team communication at Esplanade; scripted concise, punchy video review takes to minimize retakes.",
        "goals_next_week": "Commence mandatory Special Project (Projek Khas); establish group roadmap, assign technical roles, and begin statewide 360° virtual tour field shooting."
    },
    {
        "week_num": 7,
        "date_range": "08 September 2026 – 12 September 2026",
        "department": "Projek Khas: Sistem Lawatan Maya 360° PPAPP (Perancangan & Penggambaran)",
        "location": "HQ, Bertam, Jawi, Bukit Mertajam, AEON Alma, KOMTAR, Georgetown",
        "activities_summary": "Initiation and field execution of mandatory Special Project: 'Pembangunan Sistem Lawatan Maya 360° PPAPP'. Officially appointed as **Group Leader** (*Ketua Kumpulan*), leading team members Rizq Syahmi and Muhammad Aliff. Formulated 5-stage project plan, equipment calibration standards, non-destructive tape floor-marking protocol, and shooting schedule. Designed institutional posters on Integrity, Anti-Corruption, and Anti-Drugs. Executed intensive statewide 360° panoramic field photography using Insta360 camera on leveled tripod: Day 32 at Bertam (18 nodes; initialized GitHub repository github.com/aplikasi-perpustakaan); Day 33 at Jawi (15 nodes; programmed hotspot coordinates and UI modals in JavaScript); Day 34 at Bukit Mertajam (12 nodes) and AEON Alma (10 nodes; resolved image stitching anomalies and optimized compression); Day 35 at KOMTAR (12 nodes) and Georgetown District Library (24 nodes; integrated island branches into unified web portal).",
        "skills_developed": "Technical project leadership and team coordination, professional 360° equirectangular HDR photography, optical stitching and tripod nadir removal, web frontend programming (JavaScript, Pannellum, CSS3), and Git/GitHub source code management.",
        "challenges": "Navigating severe lighting contrasts (bright exterior windows vs indoor fluorescent lighting) across multiple branches, and rectifying optical stitching errors in post-production.",
        "solutions": "Calibrated manual HDR exposures in the field, utilized non-destructive floor markers, and employed specialized panorama inpainting tools to eliminate nadir artifacts.",
        "goals_next_week": "Capture final panoramic mapping of Seberang Jaya HQ; conduct comprehensive cross-platform testing; prepare slide deck and deliver final presentation."
    },
    {
        "week_num": 8,
        "date_range": "15 September 2026 – 18 September 2026",
        "department": "Projek Khas: Integrasi, Pengauditan & Pembentangan Akhir",
        "location": "PPAPP Seberang Jaya (HQ)",
        "activities_summary": "Day 36: Executed final 360° panoramic field shoot at PPAPP Seberang Jaya Headquarters, capturing 32 master nodes across Ground Floor and First Floor while enforcing strict public privacy protocols; integrated HQ radar floorplans into GitHub codebase. Day 37: Conducted rigorous end-to-end quality assurance audit on GitHub staging platform (github.com/aplikasi-perpustakaan); verified 60fps transitions, mobile gyroscope tracking, and sub-2-second load times across 7 libraries; authored comprehensive Technical Maintenance Manual; designed executive slide deck and rehearsed presentation. Day 38: Completed User Acceptance Testing with BTM supervisor; delivered formal executive presentation of the 'PPAPP 360° Virtual Tour System' to evaluation panel led by Puan Norma, En. Hairul Fikri, and divisional heads; demonstrated live multi-device navigation; transferred master digital repository to PPAPP; completed official exit briefing.",
        "skills_developed": "Enterprise web application quality assurance, technical documentation and manual authoring, executive oral presentation and technical defense, digital asset handover protocols, and reflective professional synthesis.",
        "challenges": "Ensuring lightning-fast loading speeds for dozens of high-resolution 360° panoramas on mobile connections, and delivering a flawless live demonstration before the panel.",
        "solutions": "Implemented aggressive asset pre-caching and responsive image compression; conducted thorough UAT rehearsals ensuring flawless live multi-device demonstrations.",
        "goals_next_week": "Industrial training concluded successfully! Finalize compilation of 5-chapter Industrial Training Final Report and submit comprehensive physical logbook."
    }
]

def generate_markdown_logbook(output_path):
    """Generates the master comprehensive Markdown logbook."""
    lines = []
    
    # Header & Cover
    lines.append("# UNIVERSITI TEKNOLOGI MARA (UiTM)")
    lines.append("## COLLEGE OF COMPUTING, INFORMATICS AND MATHEMATICS")
    lines.append("### DIPLOMA IN LIBRARY INFORMATICS (CDIM144)")
    lines.append("\n---\n")
    lines.append("# PRACTICAL TRAINING LOG BOOK (IML310)")
    lines.append("## Complete Fieldworks Documentation & Daily Activity Record")
    lines.append("\n**Host Institution:** Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP)")
    lines.append("**Placement Period:** 27 July 2026 – 18 September 2026 (8 Weeks / 38 Working Days)")
    lines.append("\n---\n")
    
    # Part A: Student Information Form
    lines.append("## PART A: STUDENT INFORMATION FORM")
    lines.append("*(Transcribed from Page 3 of the UiTM Practical Training Log Book)*\n")
    lines.append("- **1. Student's Name:** Muhamad Nasrul Bin Hussain")
    lines.append("- **2. Date & Place of Birth:** 31 May 1982 | Georgetown, Pulau Pinang")
    lines.append("- **3. UiTM Student ID / I/C No.:** 2024620964 / 820531-07-5321")
    lines.append("- **4. Course & Code:** Diploma in Library Informatics (CDIM144 / IM144)")
    lines.append("- **5. Academic Standing:** Semester 5 (Session 1, 2026/2027) | Current CGPA: 3.64")
    lines.append("- **6. Professional Background:** Senior Library Assistant (Pembantu Pustakawan Kanan S22/S10), Universiti Teknologi MARA Cawangan Pulau Pinang, Perpustakaan Tun Abdul Razak (PTAR) since May 2008")
    lines.append("- **7. Home Address:** 56, Lintang Sembilang, 13700 Seberang Jaya, Perai, Pulau Pinang")
    lines.append("- **8. Address During Practical Training:** 56, Lintang Sembilang, 13700 Seberang Jaya, Perai, Pulau Pinang")
    lines.append("- **9. Place of Training:** Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP), JKR 2118, Jalan Perpustakaan, Seberang Jaya, 13700 Prai, Pulau Pinang")
    lines.append("- **10. Name of Host Supervisor:** Puan Norma Binti Abdullah @ Omar (Pustakawan S9 / b.p. Pengarah PPAPP)")
    lines.append("- **11. Faculty Supervisors:** Puan Anis Faradella binti Abdul Malik (Faculty Coordinator), Dr. Noryana binti Ahmad Khusaini (Faculty Supervisor)")
    lines.append("- **12. Duration of Training:** 27 July 2026 to 18 September 2026")
    lines.append("\n---\n")
    
    # Part B: 8-Week Log Entries (Grouped by Week)
    lines.append("## PART B: DAILY LOGBOOK ENTRIES (3-COLUMN OFFICIAL FORMAT)")
    lines.append("> Formatted strictly in accordance with UiTM Logbook 3-column table specifications: `DATE` | `EXACT NATURE OF WORK DONE` | `SUPERVISORS REMARKS`.\n")
    
    current_week = 0
    for day in LOGBOOK_DAYS:
        if day["week_num"] != current_week:
            current_week = day["week_num"]
            summary = WEEKLY_SUMMARIES[current_week - 1]
            lines.append(f"\n### ===================================================================")
            lines.append(f"### WEEK {current_week} OF 8: {summary['date_range']}")
            lines.append(f"### Core Department(s): {summary['department']}")
            lines.append(f"### ===================================================================\n")
        
        lines.append(f"#### Day {day['day_num']} — {day['date_str']} ({day['day_name']})")
        lines.append(f"- **Department/Unit:** {day['department']}")
        lines.append(f"- **Operational Location:** {day['location']}")
        lines.append(f"- **Clock-In / Clock-Out:** {day['clock_in']} – {day['clock_out']}")
        lines.append(f"- **Supervising Personnel:** {day['supervisors']}\n")
        
        # 3-column table
        lines.append("| DATE | EXACT NATURE OF WORK DONE | SUPERVISORS REMARKS |")
        lines.append("| :--- | :--- | :--- |")
        
        formatted_work = day["nature_of_work"].replace("\n\n", "<br><br>").replace("\n", " ")
        lines.append(f"| **{day['date_str']}**<br>*{day['day_name']}* | {formatted_work} | **Verified & Signed**<br>*{day['supervisors'].split(',')[0]}*<br>PPAPP Official Chop |")
        lines.append("")
        
        # Detailed Technical Breakdown (Digital Draft)
        lines.append("<details>")
        lines.append(f"<summary><b>View Detailed Operational Breakdown & Technical Metadata (Day {day['day_num']})</b></summary>\n")
        lines.append("**Specific Activities Undertaken:**")
        for act in day["activities"]:
            lines.append(f"- {act}")
        lines.append(f"\n**Systems, Tools & Standards Used:**\n- {day['systems_tools']}")
        lines.append(f"\n**IM144 Coursework Integration:**\n- {day['coursework']}")
        lines.append(f"\n**Senior Professional Reflection (PTAR Comparative Lens):**\n- {day['reflection']}")
        lines.append("</details>\n")
        lines.append("---\n")
    
    # Part C: Weekly Summaries
    lines.append("## PART C: WEEKLY SUMMARIES & LEARNING PROGRESSION (WEEKS 1 TO 8)\n")
    for summary in WEEKLY_SUMMARIES:
        lines.append(f"### Week {summary['week_num']} Summary: {summary['date_range']}")
        lines.append(f"**Department(s) Covered:** {summary['department']}\n")
        lines.append(f"**1. Key Activities Accomplished:**\n{summary['activities_summary']}\n")
        lines.append(f"**2. Technical & Professional Skills Developed:**\n{summary['skills_developed']}\n")
        lines.append(f"**3. Challenges Encountered:**\n{summary['challenges']}\n")
        lines.append(f"**4. Solutions & Reflective Insights:**\n{summary['solutions']}\n")
        lines.append(f"**5. Goals & Strategic Focus for Subsequent Week:**\n{summary['goals_next_week']}\n")
        lines.append("**Supervisor Weekly Evaluation & Signature:**")
        lines.append("- Performance Rating: Excellent / Sangat Baik (9–10/10)")
        lines.append("- Supervisor Signature & Official Stamp: ________________________ (Puan Norma Binti Abdullah @ Omar)")
        lines.append("- Date: End of Week Verification\n")
        lines.append("---\n")
    
    # Part D: Technical Appendices
    lines.append("## PART D: TECHNICAL APPENDICES & WORKFLOW DIAGRAMS")
    lines.append("*(Transcribed from field sketches and operational notes in logbook appendix)*\n")
    
    lines.append("### Appendix 1: Structured Network Cabling — ANSI/TIA-568B RJ45 Termination")
    lines.append("During Week 3 BTM attachment, practiced Cat6 Ethernet cable preparation and termination to T-568B standard:")
    lines.append("- Pin 1: White / Orange Stripe")
    lines.append("- Pin 2: Solid Orange")
    lines.append("- Pin 3: White / Green Stripe")
    lines.append("- Pin 4: Solid Blue")
    lines.append("- Pin 5: White / Blue Stripe")
    lines.append("- Pin 6: Solid Green")
    lines.append("- Pin 7: White / Brown Stripe")
    lines.append("- Pin 8: Solid Brown")
    lines.append("- Cable Testing Procedure: Validated 1-to-1 pinout continuity and shielding integrity via electronic RJ45 tester prior to deployment.\n")
    
    lines.append("### Appendix 2: PPAPP Public Library System Hierarchy")
    lines.append("Transcribed organizational tiering governing collection distribution across Penang State:")
    lines.append("1. **PUSAT (Headquarters):** Seberang Jaya Main Library — Central administration, master BPPK acquisitions, central Koha cataloging hub, main server infrastructure.")
    lines.append("2. **CAWANGAN (District Branches):** Bertam (SPU), Bukit Mertajam (SPT), Jawi (SPS), Georgetown / Daerah Timur Laut (DTL), Balik Pulau (DBD).")
    lines.append("3. **PEKAN (Town Branches):** Pekan Bagan Ajam, Butterworth, etc.")
    lines.append("4. **PUSAT BELI-BELAH (Shopping Mall Branches):** AEON Mall Alma, KOMTAR Level 3.")
    lines.append("5. **DESA (Rural / Village Libraries):** Perpustakaan Desa Penanti, PDP Sungai Acheh, etc. Operated under single-staffing model (*one-person library*).\n")
    
    lines.append("### Appendix 3: BPPK Physical Processing & Conservation Protocols")
    lines.append("Standardized measurements enforced during Week 2 technical attachment:")
    lines.append("- **Spine Call Number Label:** Attached exactly 2.5 cm from the base of the spine.")
    lines.append("- **Title Page Barcode:** Affixed 2.5 cm from bottom edge on the primary title page, avoiding coverage of bibliographic imprint data.")
    lines.append("- **RFID Transponder Tag:** Applied precisely on the inside back cover (second page from back cover) to ensure maximum radio-frequency reading sensitivity at security gates.")
    lines.append("- **Archival Book Jacketing (Pembalutan Plastik):** Mandated for all books priced at RM100.00 and above, and all designated *Koleksi Ibu / Mother Copies*.")
    lines.append("- **Stamping Protocols:** Accession and ownership stamps (*cop hak milik*) applied to title page, secret audit page, and terminal index page. Reference materials stamped with red 'R' prefix and 'UNTUK RUJUKAN SAHAJA'.\n")
    
    lines.append("### Appendix 4: Projek Khas — 360° Virtual Tour Technical Protocols")
    lines.append("Protocols established by Group Leader Nasrul for the 7-branch virtual tour project:")
    lines.append("- **Hardware Kit:** Insta360 Dual-Fisheye Panoramic Camera, heavy-duty tripod with bubble leveling, blue non-marring automotive masking tape.")
    lines.append("- **Elevation Standard:** Calibrated at exactly 1.5 meters (eye-level perspective).")
    lines.append("- **Floor Marking Code:**")
    lines.append("  - Blue 'X' = Identified shoot point")
    lines.append("  - Blue '/' = Completed shoot point")
    lines.append("  - Blue '*' = Problematic point (lighting adjustment or patron obstruction)")
    lines.append("- **Patron Privacy Protocol:** Shooting immediately paused if patrons were present in frame without consent; exposures delayed until area cleared.")
    lines.append("- **Digital Pipeline:** Dual-Fisheye RAW capture -> Stitching to 2:1 Equirectangular HDR -> Photoshop Nadir Tripod Removal -> Web Image Compression (40MB -> 4MB) -> JavaScript / Pannellum Hotspot Programming -> GitHub Pages Deployment (`github.com/aplikasi-perpustakaan`).\n")
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Generated Markdown Logbook: {output_path}")

def generate_individual_day_files(base_dir):
    """Generates the individual daily markdown files under progress/Week N/."""
    for day in LOGBOOK_DAYS:
        week_dir = os.path.join(base_dir, f"Week {day['week_num']}")
        os.makedirs(week_dir, exist_ok=True)
        
        file_name = f"{day['iso_date']}-{day['day_name'].lower()}.md"
        file_path = os.path.join(week_dir, file_name)
        
        lines = []
        lines.append(f"# Daily Logbook: Day {day['day_num']} ({day['day_name']})")
        lines.append(f"**Date:** {day['date_str']} | **Week:** Week {day['week_num']} of 8 | **Day:** Day {day['day_num']} of 38")
        lines.append(f"**Department:** {day['department']}")
        lines.append(f"**Location:** {day['location']}")
        lines.append(f"**Supervising Officer(s):** {day['supervisors']}")
        lines.append(f"**Clock-In:** {day['clock_in']} | **Clock-Out:** {day['clock_out']}\n")
        lines.append("---\n")
        lines.append("## Log Entry (UiTM 3-Column Physical Logbook Format)\n")
        lines.append("| DATE | EXACT NATURE OF WORK DONE | SUPERVISORS REMARKS |")
        lines.append("| :--- | :--- | :--- |")
        
        formatted_work = day["nature_of_work"].replace("\n\n", "<br><br>").replace("\n", " ")
        lines.append(f"| **{day['date_str']}**<br>*{day['day_name']}* | {formatted_work} | **Verified & Signed**<br>*{day['supervisors'].split(',')[0]}*<br>PPAPP Official Chop |")
        lines.append("\n---\n")
        lines.append("## Detailed Breakdown (Digital Operational Record)\n")
        lines.append("### Activities Performed:")
        for act in day["activities"]:
            lines.append(f"- {act}")
        lines.append(f"\n### Systems, Tools & Standards Used:\n- {day['systems_tools']}")
        lines.append(f"\n### IM144 Coursework Applied:\n- {day['coursework']}")
        lines.append(f"\n### Constructive Comments & Professional Reflection:\n- {day['reflection']}")
        
        with open(file_path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))
    print(f"Generated individual day files under {base_dir}/Week 1 to Week 8.")

def generate_docx_logbook(output_path):
    """Generates the official Word Document (.docx) for Muhamad Nasrul's logbook."""
    doc = Document()
    
    # Page Setup: Standard A4, 1 inch margins
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)
    
    # Color palette
    NAVY = RGBColor(0, 32, 96)
    DARK_GRAY = RGBColor(50, 50, 50)
    
    # Helper to set table cell borders
    def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
        tcPr = cell._tc.get_or_add_tcPr()
        tcMar = OxmlElement('w:tcMar')
        for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
            node = OxmlElement(f'w:{m}')
            node.set(qn('w:w'), str(val))
            node.set(qn('w:type'), 'dxa')
            tcMar.append(node)
        tcPr.append(tcMar)
        
    def set_cell_shading(cell, color_hex):
        tcPr = cell._tc.get_or_add_tcPr()
        shd = OxmlElement('w:shd')
        shd.set(qn('w:val'), 'clear')
        shd.set(qn('w:color'), 'auto')
        shd.set(qn('w:fill'), color_hex)
        tcPr.append(shd)

    # 1. Title Page / Cover
    title_p = doc.add_paragraph()
    title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_uni = title_p.add_run("UNIVERSITI TEKNOLOGI MARA (UiTM)\n")
    r_uni.bold = True
    r_uni.font.size = Pt(16)
    r_uni.font.color.rgb = NAVY
    
    r_fac = title_p.add_run("COLLEGE OF COMPUTING, INFORMATICS AND MATHEMATICS\n")
    r_fac.bold = True
    r_fac.font.size = Pt(13)
    
    r_prog = title_p.add_run("DIPLOMA IN LIBRARY INFORMATICS (CDIM144)\n\n\n")
    r_prog.font.size = Pt(12)
    
    r_course = title_p.add_run("IML310 — LIBRARY FIELDWORKS\n")
    r_course.bold = True
    r_course.font.size = Pt(18)
    r_course.font.color.rgb = NAVY
    
    r_book = title_p.add_run("PRACTICAL TRAINING LOG BOOK\n\n")
    r_book.bold = True
    r_book.font.size = Pt(16)
    
    r_sub = title_p.add_run("Complete 8-Week Practical Training Logbook & Daily Activity Record\n"
                            "Host Organization: Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP)\n"
                            "Placement Duration: 27 July 2026 – 18 September 2026 (38 Working Days)\n\n\n")
    r_sub.font.size = Pt(11)
    r_sub.font.italic = True
    
    # Student Bio Block
    bio_table = doc.add_table(rows=6, cols=2)
    bio_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    bio_data = [
        ("Student Name:", "MUHAMAD NASRUL BIN HUSSAIN"),
        ("Student ID / IC:", "2024620964 / 820531-07-5321"),
        ("Program / Semester:", "Diploma in Library Informatics (CDIM144) | Semester 5"),
        ("Professional Title:", "Senior Library Assistant (UiTM Pulau Pinang PTAR since 2008)"),
        ("Host Organization:", "Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP)"),
        ("Host Supervisor:", "Puan Norma Binti Abdullah @ Omar (Pustakawan S9 / b.p. Pengarah)")
    ]
    for idx, (label, val) in enumerate(bio_data):
        row = bio_table.rows[idx]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(2.2)
        c1.width = Inches(4.3)
        p0 = c0.paragraphs[0]
        r0 = p0.add_run(label)
        r0.bold = True
        r0.font.size = Pt(10.5)
        p1 = c1.paragraphs[0]
        r1 = p1.add_run(val)
        r1.font.size = Pt(10.5)
        set_cell_margins(c0, 60, 60, 100, 100)
        set_cell_margins(c1, 60, 60, 100, 100)
        set_cell_shading(c0, "F2F2F2")
        set_cell_shading(c1, "FAFAFA")
    
    doc.add_page_break()
    
    # 2. Part A: Student Information Form
    p_info_h = doc.add_heading("PART A: STUDENT INFORMATION FORM", level=1)
    p_info_h.runs[0].font.color.rgb = NAVY
    
    doc.add_paragraph("Transcribed from Page 3 of the official UiTM Practical Training Log Book booklet:")
    
    info_table = doc.add_table(rows=11, cols=2)
    info_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    info_rows = [
        ("1. Student's Name:", "MUHAMAD NASRUL BIN HUSSAIN"),
        ("2. Date & Place of Birth:", "31 May 1982, Georgetown, Pulau Pinang"),
        ("3. UiTM I/C No.:", "2024620964 / 820531-07-5321"),
        ("4. Course & Code:", "CDIM144 — Diploma in Library Informatics"),
        ("5. Year / Part:", "Year 2026 / Part 5 (Semester 5)"),
        ("6. Home Address:", "56, Lintang Sembilang, Taman Sembilang, 13700 Seberang Jaya, Pulau Pinang"),
        ("7. Address During Practical Training:", "56, Lintang Sembilang, Taman Sembilang, 13700 Seberang Jaya, Pulau Pinang"),
        ("8. Place of Training:", "Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP), JKR 2118, Jalan Perpustakaan, Seberang Jaya, 13700 Prai, Pulau Pinang"),
        ("9. Name of Supervisor In-Charge:", "Puan Norma Binti Abdullah @ Omar (Pustakawan S9)"),
        ("10. Duration of Training:", "From: 27 July 2026 to 18 September 2026 (8 Weeks / 38 Days)"),
        ("11. Faculty Academic Supervisors:", "Puan Anis Faradella binti Abdul Malik & Dr. Noryana binti Ahmad Khusaini")
    ]
    for idx, (label, val) in enumerate(info_rows):
        r = info_table.rows[idx]
        c0, c1 = r.cells[0], r.cells[1]
        c0.width = Inches(2.5)
        c1.width = Inches(4.0)
        p0 = c0.paragraphs[0]
        r0 = p0.add_run(label)
        r0.bold = True
        r0.font.size = Pt(10)
        p1 = c1.paragraphs[0]
        r1 = p1.add_run(val)
        r1.font.size = Pt(10)
        set_cell_margins(c0, 50, 50, 80, 80)
        set_cell_margins(c1, 50, 50, 80, 80)
        set_cell_shading(c0, "F0F4F8")
    
    doc.add_page_break()
    
    # 3. Part B: Daily Logbook Entries (Weeks 1 to 8)
    p_entries_h = doc.add_heading("PART B: DAILY LOGBOOK ENTRIES (3-COLUMN FORMAT)", level=1)
    p_entries_h.runs[0].font.color.rgb = NAVY
    doc.add_paragraph("Official 3-Column format matching the physical UiTM Log Book: DATE | EXACT NATURE OF WORK DONE | SUPERVISORS REMARKS.\n")
    
    curr_week = 0
    for day in LOGBOOK_DAYS:
        if day["week_num"] != curr_week:
            curr_week = day["week_num"]
            summary = WEEKLY_SUMMARIES[curr_week - 1]
            
            p_w = doc.add_heading(f"WEEK {curr_week} ({summary['date_range']})", level=2)
            p_w.runs[0].font.color.rgb = NAVY
            p_meta = doc.add_paragraph()
            r_meta = p_meta.add_run(f"Department(s): {summary['department']}")
            r_meta.bold = True
            r_meta.font.size = Pt(10)
        
        # Day Header
        p_day = doc.add_paragraph()
        r_dh = p_day.add_run(f"Day {day['day_num']} — {day['date_str']} ({day['day_name']}) | Location: {day['location']}")
        r_dh.bold = True
        r_dh.font.size = Pt(10.5)
        r_dh.font.color.rgb = NAVY
        
        # 3-column table
        table = doc.add_table(rows=2, cols=3)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        
        # Header Row
        hdr_cells = table.rows[0].cells
        hdr_titles = ["DATE", "EXACT NATURE OF WORK DONE", "SUPERVISORS REMARKS"]
        col_widths = [Inches(1.2), Inches(4.3), Inches(1.5)]
        
        for c_idx, title in enumerate(hdr_titles):
            cell = hdr_cells[c_idx]
            cell.width = col_widths[c_idx]
            p = cell.paragraphs[0]
            r = p.add_run(title)
            r.bold = True
            r.font.size = Pt(9.5)
            r.font.color.rgb = RGBColor(255, 255, 255)
            set_cell_margins(cell, 80, 80, 100, 100)
            set_cell_shading(cell, "002060") # Navy header
        
        # Data Row
        data_cells = table.rows[1].cells
        for c_idx in range(3):
            data_cells[c_idx].width = col_widths[c_idx]
            set_cell_margins(data_cells[c_idx], 80, 80, 100, 100)
        
        # Column 1: Date
        p_d = data_cells[0].paragraphs[0]
        r_d1 = p_d.add_run(f"{day['date_str']}\n")
        r_d1.bold = True
        r_d1.font.size = Pt(9.5)
        r_d2 = p_d.add_run(f"{day['day_name'].upper()}\n\n")
        r_d2.font.size = Pt(8.5)
        r_d3 = p_d.add_run(f"Hours:\n{day['clock_in']}\nto\n{day['clock_out']}")
        r_d3.font.size = Pt(8)
        r_d3.font.italic = True
        set_cell_shading(data_cells[0], "F9FBFD")
        
        # Column 2: Exact Nature of Work Done
        p_work = data_cells[1].paragraphs[0]
        paragraphs = day["nature_of_work"].split("\n\n")
        for p_i, par_text in enumerate(paragraphs):
            if p_i > 0:
                p_work = data_cells[1].add_paragraph()
            r_w = p_work.add_run(par_text)
            r_w.font.size = Pt(9)
            if par_text.startswith("Reflection:"):
                r_w.font.italic = True
                r_w.font.color.rgb = DARK_GRAY
        
        # Column 3: Supervisor Remarks
        p_rem = data_cells[2].paragraphs[0]
        r_rem1 = p_rem.add_run("Verified & Signed\n\n")
        r_rem1.bold = True
        r_rem1.font.size = Pt(9)
        r_rem2 = p_rem.add_run(f"{day['supervisors'].split(',')[0]}\n\n")
        r_rem2.font.size = Pt(8.5)
        r_rem3 = p_rem.add_run("[ Official Chop / Signature ]")
        r_rem3.font.size = Pt(8)
        r_rem3.font.italic = True
        set_cell_shading(data_cells[2], "F9FBFD")
        
        doc.add_paragraph().paragraph_format.space_after = Pt(4)

    doc.add_page_break()

    # 4. Part C: Weekly Summaries
    p_sum_h = doc.add_heading("PART C: WEEKLY SUMMARIES & LEARNING PROGRESSION", level=1)
    p_sum_h.runs[0].font.color.rgb = NAVY
    
    for summary in WEEKLY_SUMMARIES:
        doc.add_heading(f"Week {summary['week_num']} Summary ({summary['date_range']})", level=2)
        p_dep = doc.add_paragraph()
        r_dep = p_dep.add_run(f"Department(s) Covered: {summary['department']}")
        r_dep.bold = True
        
        w_table = doc.add_table(rows=4, cols=2)
        w_table.alignment = WD_TABLE_ALIGNMENT.CENTER
        w_sections = [
            ("1. Key Activities Accomplished", summary["activities_summary"]),
            ("2. Skills Developed", summary["skills_developed"]),
            ("3. Challenges & Roadblocks", summary["challenges"]),
            ("4. Solutions & Reflective Insights", summary["solutions"])
        ]
        for r_idx, (sec_title, sec_desc) in enumerate(w_sections):
            row = w_table.rows[r_idx]
            c0, c1 = row.cells[0], row.cells[1]
            c0.width = Inches(2.2)
            c1.width = Inches(4.8)
            p0 = c0.paragraphs[0]
            r0 = p0.add_run(sec_title)
            r0.bold = True
            r0.font.size = Pt(9.5)
            p1 = c1.paragraphs[0]
            r1 = p1.add_run(sec_desc)
            r1.font.size = Pt(9)
            set_cell_margins(c0, 60, 60, 80, 80)
            set_cell_margins(c1, 60, 60, 80, 80)
            set_cell_shading(c0, "F0F4F8")
            
        p_sign = doc.add_paragraph()
        r_sign = p_sign.add_run("\nSupervisor Weekly Feedback & Stamp: ________________________ (Puan Norma Binti Abdullah @ Omar) | Date: Verified\n")
        r_sign.font.size = Pt(9)
        r_sign.font.italic = True

    doc.add_page_break()

    # 5. Part D: Technical Appendices
    p_app_h = doc.add_heading("PART D: TECHNICAL APPENDICES & WORKFLOW DIAGRAMS", level=1)
    p_app_h.runs[0].font.color.rgb = NAVY
    
    appendices = [
        ("Appendix 1: Structured Network Cabling — ANSI/TIA-568B RJ45 Termination",
         "Pinout Configuration for UTP Cat6 Network Patch Cords:\n"
         "• Pin 1: White/Orange Stripe  |  • Pin 2: Solid Orange\n"
         "• Pin 3: White/Green Stripe   |  • Pin 4: Solid Blue\n"
         "• Pin 5: White/Blue Stripe    |  • Pin 6: Solid Green\n"
         "• Pin 7: White/Brown Stripe   |  • Pin 8: Solid Brown\n"
         "Testing: Electronic continuity tester verified 1-to-1 pin alignment before wall-drop activation."),
        ("Appendix 2: PPAPP Public Library System Hierarchy",
         "1. PUSAT (Headquarters): Seberang Jaya Main Library (BPPK Central Acquisitions, IT Datacenter, Administration).\n"
         "2. CAWANGAN (District Branches): Bertam (SPU), Bukit Mertajam (SPT), Jawi (SPS), Georgetown (DTL), Balik Pulau (DBD).\n"
         "3. PEKAN (Town Branches): Pekan Bagan Ajam, Butterworth, etc.\n"
         "4. PUSAT BELI-BELAH (Shopping Mall Branches): AEON Mall Alma, KOMTAR Level 3.\n"
         "5. DESA (Rural / Village Libraries): Perpustakaan Desa Penanti, Sungai Acheh (Single-staffed 'one-person libraries')."),
        ("Appendix 3: BPPK Physical Processing & Conservation Protocols",
         "• Spine Call Number Label: Placed exactly 2.5 cm from the base of the spine.\n"
         "• Barcode Sticker: Affixed 2.5 cm from bottom edge on the primary title page.\n"
         "• RFID Transponder Tag: Positioned on the inside back cover (second page from back) for optimal gate sensor detection.\n"
         "• Archival Plastic Jacketing: Required for books >= RM100.00 and master 'Koleksi Ibu / Mother Copies'.\n"
         "• Reference Markings: Prefix 'R' assigned to call numbers; stamped with official red 'UNTUK RUJUKAN SAHAJA'."),
        ("Appendix 4: Projek Khas — 360° Virtual Tour Technical Protocols",
         "• Leadership: Muhamad Nasrul Bin Hussain (Group Leader), directing team members Rizq Syahmi and Aliff Khairani.\n"
         "• Hardware Calibration: Insta360 dual-lens panoramic camera mounted on bubble-leveled tripod at 1.5m eye-level.\n"
         "• Floor Marking Codes: Blue non-marring tape ('X' = Identified node, '/' = Captured node, '*' = Problematic point).\n"
         "• Privacy Guardrail: Shooting paused whenever patrons were present; zero unconsenting patron capture.\n"
         "• Software Pipeline: Dual-Fisheye RAW -> 2:1 Equirectangular HDR -> Photoshop Nadir Patch -> Web Compression -> JavaScript / Pannellum Hotspots -> GitHub Repository (github.com/aplikasi-perpustakaan).")
    ]
    
    for title, desc in appendices:
        doc.add_heading(title, level=2)
        p = doc.add_paragraph()
        r = p.add_run(desc)
        r.font.size = Pt(9.5)
        p.paragraph_format.space_after = Pt(8)
        
    doc.save(output_path)
    print(f"Generated DOCX Logbook: {output_path}")

if __name__ == "__main__":
    base_progress_dir = "progress"
    md_output = os.path.join(base_progress_dir, "IML310-Complete-Logbook-Muhamad-Nasrul.md")
    docx_output = os.path.join(base_progress_dir, "IML310-Complete-Logbook-Muhamad-Nasrul.docx")
    
    print("Step 1: Generating Master Markdown Logbook...")
    generate_markdown_logbook(md_output)
    
    print("Step 2: Generating Individual Daily Log Files (Weeks 1 to 8)...")
    generate_individual_day_files(base_progress_dir)
    
    print("Step 3: Generating Formatted Word Document (.docx)...")
    generate_docx_logbook(docx_output)
    
    print("All logbook assets generated successfully!")
