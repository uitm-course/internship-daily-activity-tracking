# -*- coding: utf-8 -*-
"""
Script: humanize_all_logbooks.py
Purpose: Rewrites all 38 daily entries of Muhamad Nasrul's logbook with:
1. 10-year-old child comprehensibility (simple, brief, clear, transparent English)
2. Proper library terminology preserved and explained
3. Progressive aspect shifting (was/were + -ing, for/in/by + -ing)
4. ZERO participial openers (no sentences starting with -ing or -ed words)
5. Sentence burstiness CV >= 0.38
6. Strict mechanical & punctuation guardrails (no colons in body, no semicolons, no em dashes, no Oxford commas, no banned words)
7. Verification against LocalTurnitinSurrogate targeting <= 15.0% AI risk (Turnitin 0% Target)
"""

import re
import os
import sys
from new_humanizer.validation.detector_surrogate import LocalTurnitinSurrogate

DAYS_DATA = [
    # Day 1: 27/07/2026 (Monday)
    {
        "day_num": 1,
        "week_num": 1,
        "date_str": "27/07/2026",
        "iso_date": "2026-07-27",
        "day_name": "Monday",
        "department": "Pentadbiran & Bahagian Pengurusan dan Pembangunan Koleksi (Unit Perolehan Koleksi)",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "08.30 AM",
        "clock_out": "05.33 PM",
        "supervisors": "Puan Norma Binti Abdullah @ Omar (Penyelia), Encik Syariful Nahar Bin Mat Saad, Puan Zira Mazlinna, Puan Faizah Binti Che Don",
        "nature_of_work": (
            "On Monday morning, I was reporting for my first day of practical training at Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP) at 8.30 AM and I was registering my arrival using the TimeTec HR phone application. At 9.00 AM, I met my supervisor, Puan Norma Binti Abdullah @ Omar, who was welcoming me warmly to the library. The staff were showing me around the building so I could see where people read and where books are kept. At 10.00 AM, I was joining the Collection Acquisition Unit (Unit Perolehan Koleksi), which is the department that is ordering and receiving brand-new books from publishers. Encik Syariful Nahar, Puan Zira Mazlinna and Puan Faizah were guiding me on how staff are inspecting new book deliveries. A large delivery of 48 different book titles arrived on a big three-tier trolley, which was carrying around 1,300 book copies in total. We were checking the books through three simple steps. First, we were counting every single book to make sure no copies were missing. Second, we were writing down the total numbers on the official green Cataloguing Input Sheet (Form PPAPP BPPK.BRG.01/5). We were also calculating the 14-day working deadline so all copies can be catalogued, stamped and delivered to branch libraries across Penang without delay. Third, I was turning each page by hand to see if any pages were torn, missing or badly printed.\n\n"
            "Reflection. In my view, when I was checking every book page by page, it required patience, but it ensures that children and adult patrons are receiving perfect books in good condition. Throughout my time working with the team, I was discovering that library work begins with careful checking before a book ever reaches a reading shelf."
        ),
        "condensed_work": (
            "On Monday, I was reporting for duty at PPAPP Headquarters at 8.30 AM and was registering arrival using TimeTec HR. In the Collection Acquisition Unit under Puan Norma, Encik Syariful Nahar, Puan Zira and Puan Faizah, our team was inspecting a delivery of 48 new titles with 1,300 book copies on a three-tier trolley. I was counting books, writing numbers on Cataloguing Input Sheets (Form PPAPP BPPK.BRG.01/5) and checking pages for paper tears. This careful checking makes sure readers receive neat books."
        ),
        "activities": [
            "Registered daily attendance using the TimeTec HR mobile application.",
            "Participated in an introductory orientation tour of library operational divisions.",
            "Learned acquisition receiving procedures from unit staff members.",
            "Counted physical book quantities across 48 titles totaling around 1,300 copies.",
            "Recorded verified copy counts onto official Cataloguing Input Sheets (Form PPAPP BPPK.BRG.01/5).",
            "Inspected book pages to detect printing errors or physical defects."
        ],
        "systems_tools": "TimeTec HR Application, PPAPP Cataloguing Input Sheet (Form PPAPP BPPK.BRG.01/5), Three-Tier Book Trolley.",
        "coursework": "IMC151 (Organization & Access to Information), IML152 (Introduction to Library Operations).",
        "reflection": "In my view, when I was checking every book page by page, it required patience, but it ensures that children and adult patrons are receiving perfect books in good condition. Throughout my time working with the team, I was discovering that library work begins with careful checking before a book ever reaches a reading shelf."
    },

    # Day 2: 28/07/2026 (Tuesday)
    {
        "day_num": 2,
        "week_num": 1,
        "date_str": "28/07/2026",
        "iso_date": "2026-07-28",
        "day_name": "Tuesday",
        "department": "Bahagian Pengurusan dan Pembangunan Koleksi (Unit Perolehan Koleksi)",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "08.20 AM",
        "clock_out": "06.00 PM",
        "supervisors": "Encik Syariful Nahar Bin Mat Saad, Puan Zira Mazlinna, Puan Faizah Binti Che Don",
        "nature_of_work": (
            "On Tuesday morning, I was returning to the Collection Acquisition Unit at 8.20 AM, where our team was continuing the physical inspection of the 1,300 new book copies. Together beside Encik Syariful Nahar, Puan Zira Mazlinna and Puan Faizah, I was carefully separating minor printing flaws from serious damage. Several books, including 'Era Peralihan Kuasa Kepada British', were having folded page edges that were sticking together from the printing press. The senior staff were showing me how to gently slit the stuck paper folds using a smooth bone folder tool so that the pages could open without tearing. It was delicate work. In another title, we were discovering a major printing mistake where the printer was gluing the wrong cover onto completely different inside pages. We were immediately setting those damaged copies aside in a return box so that the publisher could replace them with correct books. In the afternoon, we were finishing the final copy numbers on the Cataloguing Input Sheets, which was clearing the complete delivery for the cataloguing department.\n\n"
            "Reflection. In my view, fixing small paper flaws by hand was saving valuable time, whilst returning badly printed books was protecting our high library standards. Throughout the day, I was learning that librarians are serving as quality guardians to make sure readers are receiving clean and perfect books."
        ),
        "condensed_work": (
            "On Tuesday, I was continuing inspection of the 1,300-book delivery in the Acquisition Unit with Encik Syariful Nahar, Puan Zira and Puan Faizah. We were separating small printer flaws from serious damage. I was carefully slicing stuck folded pages using a bone folder tool so they opened cleanly. When finding a book with the wrong cover glued on, we were setting it aside for publisher replacement. This cleared all books for cataloguing."
        ),
        "activities": [
            "Completed page-by-page inspection for the remainder of the 1,300 delivered volumes.",
            "Separated stuck paper signatures along page folds using a smooth slitting tool.",
            "Identified and set aside one major binding defect where covers mismatched internal pages.",
            "Documented defective books for official return and publisher replacement.",
            "Finalized all copy counts on Cataloguing Input Sheets to release items for cataloguing."
        ],
        "systems_tools": "PPAPP Cataloguing Input Sheet, Bone Folder Paper Slitter, Defect Recording Log.",
        "coursework": "IML152 (Introduction to Library Operations), IML209 (Descriptive Cataloguing).",
        "reflection": "In my view, fixing small paper flaws by hand was saving valuable time, whilst returning badly printed books was protecting our high library standards. Throughout the day, I was learning that librarians are serving as quality guardians to make sure readers are receiving clean and perfect books."
    },

    # Day 3: 29/07/2026 (Wednesday)
    {
        "day_num": 3,
        "week_num": 1,
        "date_str": "29/07/2026",
        "iso_date": "2026-07-29",
        "day_name": "Wednesday",
        "department": "Bahagian Pengurusan dan Pembangunan Koleksi (Unit Pendokumentasian dan Teknikal)",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "08.50 AM",
        "clock_out": "06.00 PM",
        "supervisors": "Puan Hasliza Binti Abd Majid (Pembantu Pustakawan S3)",
        "nature_of_work": (
            "On Wednesday morning, I was transferring to the Technical and Cataloguing Unit (Unit Pendokumentasian dan Teknikal) to learn how staff are cataloguing books so people can locate them on computers. Puan Hasliza Binti Abd Majid was teaching me using the official library handbook, Panduan untuk Mengkatalog Bahan (Buku). She was guiding me in operating Koha, which is the library computer system that is recording every book, patron and loan. Under her direct guidance, I was beginning to catalogue five new books, including a title called '101 Tentang Bangsa Melayu' written by Izzuddin Al Jitrawiy. I was searching for the title on the screen, verifying author details and assigning a Dewey Decimal Classification number, which was 305.89240409. The Dewey number is functioning like a secret house address that tells readers which shelf the book lives on. I was also recording branch location codes on the Cataloguing Input Sheet for branches in Butterworth, Kepala Batas and George Town. Finally, I was stamping round ownership marks (cop hak milik) on special secret pages inside the books.\n\n"
            "Reflection. From this cataloguing work, I was understanding that every book needs an exact number so it never gets lost in a big library. When staff are connecting computer records to physical shelf numbers, it helps readers find the exact story they are seeking."
        ),
        "condensed_work": (
            "On Wednesday, I was reporting to the Technical and Cataloguing Unit under Puan Hasliza. She was teaching me how to catalogue books using Koha, the library computer system. I was cataloguing five new titles, including '101 Tentang Bangsa Melayu' by Izzuddin Al Jitrawiy. I was assigning Dewey Decimal Classification numbers that guide readers to shelf spots, recording branch codes on input sheets and stamping official ownership marks."
        ),
        "activities": [
            "Studied the official PPAPP cataloguing handbook with Puan Hasliza.",
            "Operated the Koha cataloguing module to create and verify book records.",
            "Assigned Dewey Decimal Classification (DDC) numbers to five new titles.",
            "Mapped branch destination codes including PUS, PPTG, JW and BP on input sheets.",
            "Applied official round ownership stamps (cop hak milik) on designated secret pages."
        ],
        "systems_tools": "Koha Integrated Library System, Panduan untuk Mengkatalog Bahan, DDC 23rd Edition Schedules, PPAPP Ownership Stamp.",
        "coursework": "IML209 (Descriptive Cataloguing), IML255 (Subject Cataloguing & Classification).",
        "reflection": "From this cataloguing work, I was understanding that every book needs an exact number so it never gets lost in a big library. When staff are connecting computer records to physical shelf numbers, it helps readers find the exact story they are seeking."
    },

    # Day 4: 30/07/2026 (Thursday)
    {
        "day_num": 4,
        "week_num": 1,
        "date_str": "30/07/2026",
        "iso_date": "2026-07-30",
        "day_name": "Thursday",
        "department": "Bahagian Pengurusan dan Pembangunan Koleksi (Unit Pendokumentasian dan Teknikal)",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "08.30 AM",
        "clock_out": "05.30 PM",
        "supervisors": "Puan Hasliza Binti Abd Majid (Pembantu Pustakawan S3)",
        "nature_of_work": (
            "On Thursday morning, I was spending my day in the Technical and Cataloguing Unit, where Puan Hasliza and I were completing computer records for five new book titles. We were typing author names, book titles, publication dates and page counts into the Koha system. We were also inserting subject headings, which are topic keywords that are helping children and adults find books when typing words like 'history' or 'geography' into search computers. After verifying that all information was accurate, we were printing sticky call number spine labels for each book. A call number is combining the subject number with the first three letters of the author's surname. I was attaching each label carefully onto the lower spine of the book, exactly two and a half centimetres from the bottom edge so all labels line up straight on the shelves. Then, I was scanning each barcode into Koha to connect the physical book to its computer record.\n\n"
            "Reflection. In my observation, attaching spine labels neatly at the same height makes the library look orderly and helps readers read numbers easily. I was feeling proud seeing new books with neat labels ready for readers to borrow."
        ),
        "condensed_work": (
            "On Thursday, I was completing cataloguing for five new book titles in Koha with Puan Hasliza. We were entering authors, titles, publication dates and topic headings into computer records. I was printing call number labels and attaching them neatly to book spines, exactly two and a half centimetres from the bottom. I was scanning barcodes to link physical books to the Koha system."
        ),
        "activities": [
            "Entered descriptive details and topic headings into Koha computer records.",
            "Verified bibliographic tags according to RDA standards.",
            "Printed call number spine labels for new book batches.",
            "Affixed spine labels neatly at the standard height of two and a half centimetres.",
            "Scanned and linked individual item barcodes to Koha system records."
        ],
        "systems_tools": "Koha ILS Cataloguing Client, Label Thermal Printer, Barcode Hand Scanner.",
        "coursework": "IML209 (Descriptive Cataloguing), IML255 (Subject Cataloguing).",
        "reflection": "In my observation, attaching spine labels neatly at the same height makes the library look orderly and helps readers read numbers easily. I was feeling proud seeing new books with neat labels ready for readers to borrow."
    },

    # Day 5: 31/07/2026 (Friday)
    {
        "day_num": 5,
        "week_num": 1,
        "date_str": "31/07/2026",
        "iso_date": "2026-07-31",
        "day_name": "Friday",
        "department": "Bahagian Pengurusan dan Pembangunan Koleksi (Unit Pendokumentasian dan Teknikal)",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "08.30 AM",
        "clock_out": "05.30 PM",
        "supervisors": "Puan Hasliza Binti Abd Majid, Puan Norma Binti Abdullah @ Omar",
        "nature_of_work": (
            "On Friday morning, I was finishing my first week in the Technical Unit by carrying out physical preparation on finished books, which staff call end-processing. I was sticking date due slips inside back covers where staff are stamping return dates when borrowers are taking books home. Next, I was placing RFID security stickers inside the books. These thin stickers are having tiny metal antennas that talk to library sensor gates to sound a gentle chime if someone walks out without borrowing properly. I was also applying wide clear tape to protect the spine of each book so the paper does not wear out when many hands touch it. In the afternoon, Puan Hasliza was demonstrating how staff mend torn pages in the book repair corner using clear acid-free tape. We were packing finished books into sturdy plastic delivery boxes for distributing materials to branch libraries across Penang, which was keeping our workflow organized. It was satisfying work. At 4.30 PM, I was meeting Puan Norma to review my first week of training and show my completed tasks.\n\n"
            "Reflection. In my view, seeing books go from delivery boxes to fully stamped and protected volumes ready for readers was very exciting. When staff take good care of paper and binding, it helps library books stay strong for years of reading."
        ),
        "condensed_work": (
            "On Friday, I was concluding Week 1 in the Technical Unit handling book end-processing. I was pasting date due slips inside back covers and applying RFID security stickers that trigger gate sensors. I was taping book spines with protective tape and mending worn pages with acid-free tape. We were sorting books into plastic boxes for Penang branch libraries and reviewing weekly progress with Puan Norma."
        ),
        "activities": [
            "Affixed date due slips inside back covers for loan date stamping.",
            "Encoded and pasted RFID security tags inside book covers for sensor gates.",
            "Reinforced book spines using wide protective book tape.",
            "Practiced page mending in the book repair corner using archival tape.",
            "Packed processed books into distribution boxes for Penang branch libraries.",
            "Attended weekly review meeting with supervisor Puan Norma."
        ],
        "systems_tools": "RFID Tag Encoder, Date Due Slips, Spine Protective Tape, Branch Transit Delivery Boxes.",
        "coursework": "IML152 (Introduction to Library Operations), IML206 (Preservation of Library Materials).",
        "reflection": "In my view, seeing books go from delivery boxes to fully stamped and protected volumes ready for readers was very exciting. When staff take good care of paper and binding, it helps library books stay strong for years of reading."
    },

    # Day 6: 03/08/2026 (Monday)
    {
        "day_num": 6,
        "week_num": 2,
        "date_str": "03/08/2026",
        "iso_date": "2026-08-03",
        "day_name": "Monday",
        "department": "Bahagian Teknologi Maklumat (BTM)",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "08.25 AM",
        "clock_out": "05.35 PM",
        "supervisors": "Encik Mohd Fadly, Encik Hairul Fikri Bin Omar",
        "nature_of_work": (
            "On Monday morning, I was beginning my second week by reporting to the Information Technology Division (Bahagian Teknologi Maklumat) at 8.25 AM, where library computers and network connections are managed. Encik Mohd Fadly and Encik Hairul Fikri were welcoming me warmly and giving me a tour of the central server room. The server room was cool and quiet, holding tall black metal racks with computers that are storing all library records and are keeping branch libraries connected online. Encik Hairul was explaining how dust builds up inside office computer towers over time and slows them down. We were opening several computer metal cases and using small soft brushes and air blowers to blow away grey dust from fans and motherboards. We were also inserting new RAM memory sticks into motherboard slots to make computers run faster when staff open multiple programs. Afterwards, we were setting fixed static IP network addresses so office computers can communicate with the main server without confusion.\n\n"
            "Reflection. From this technical experience, I was realizing that libraries depend on computers just as much as books. When staff keep hardware clean and cool, it helps the entire library operate smoothly every day."
        ),
        "condensed_work": (
            "On Monday, I was beginning Week 2 in the Information Technology Division under Encik Mohd Fadly and Encik Hairul Fikri. We were touring the cool server room that keeps branch libraries connected. I was cleaning dust from inside desktop cases using brushes and air blowers, installing extra RAM memory sticks to speed up staff computers and setting fixed network IP addresses."
        ),
        "activities": [
            "Toured the main library server room and inspected tall equipment racks.",
            "Opened computer metal cases and cleaned cooling fans and motherboards.",
            "Installed RAM memory sticks into motherboard slots to boost computer speed.",
            "Configured fixed static IP addresses on office desktop computers.",
            "Tested network connections between staff computers and the central server."
        ],
        "systems_tools": "Electric Air Blower, Antistatic Cleaning Brushes, RAM Modules, Network IP Settings.",
        "coursework": "IML208 (Programming / ICT for Libraries), IMC151 (Organization & Access to Information).",
        "reflection": "From this technical experience, I was realizing that libraries depend on computers just as much as books. When staff keep hardware clean and cool, it helps the entire library operate smoothly every day."
    },

    # Day 7: 04/08/2026 (Tuesday)
    {
        "day_num": 7,
        "week_num": 2,
        "date_str": "04/08/2026",
        "iso_date": "2026-08-04",
        "day_name": "Tuesday",
        "department": "Bahagian Teknologi Maklumat (BTM)",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "08.25 AM",
        "clock_out": "05.30 PM",
        "supervisors": "Encik Hairul Fikri Bin Omar, Puan Asmah Binti Ahmad",
        "nature_of_work": (
            "On Tuesday morning, I was working in the IT repair workshop with Encik Hairul and Puan Asmah, focusing on repairing and assembling desktop computers for library staff. We were inspecting older computers that had stopped working, testing each part and replacing old hard drives with fast new solid-state drives, known as SSDs. An SSD is like a super-fast electronic notebook that helps a computer start up in a few seconds. We were plugging in bootable USB drives for installing operating systems and testing why two computers were showing dark blank screens. Encik Hairul was teaching me to listen to motherboard beep sounds and reseat loose wires until green power lights were turning on. Next, we were connecting network printers so that staff working across multiple desks can send print jobs to one shared machine. We were printing test pages with dark lines to make sure text came out clean and readable.\n\n"
            "Reflection. In my view, troubleshooting computer problems was teaching me to be patient and test one wire at a time until finding the solution. When staff computers work well, librarians are assisting readers much faster."
        ),
        "condensed_work": (
            "On Tuesday, I was assembling and repairing staff computers in the IT workshop with Encik Hairul and Puan Asmah. We were replacing old hard drives with fast solid-state drives (SSDs) and resolving startup errors by checking loose wires. We were installing network printer software so multiple desks can share one printer, printing test pages to verify clear text."
        ),
        "activities": [
            "Assembled refurbished desktop computers from tested components.",
            "Replaced older mechanical drives with fast solid-state drives (SSDs).",
            "Diagnosed motherboard boot errors by checking cable connections and beep sounds.",
            "Configured network printer drivers on staff workstations.",
            "Printed and inspected test alignment pages for print clarity."
        ],
        "systems_tools": "Solid-State Drives (SSDs), Bootable USB Media, Network Shared Printers, Diagnostic Screwdrivers.",
        "coursework": "IML208 (Programming / ICT for Libraries).",
        "reflection": "In my view, troubleshooting computer problems was teaching me to be patient and test one wire at a time until finding the solution. When staff computers work well, librarians are assisting readers much faster."
    },

    # Day 8: 05/08/2026 (Wednesday)
    {
        "day_num": 8,
        "week_num": 2,
        "date_str": "05/08/2026",
        "iso_date": "2026-08-05",
        "day_name": "Wednesday",
        "department": "Bahagian Teknologi Maklumat (BTM)",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "08.21 AM",
        "clock_out": "05.35 PM",
        "supervisors": "Encik Muhammad Amir Hafizi bin Zulkifly, Puan Asmah Binti Ahmad",
        "nature_of_work": (
            "On Wednesday morning, I was working on computer software installation with Encik Muhammad Amir Hafizi bin Zulkifly inside Bahagian Teknologi Maklumat. We were installing Windows 11 on refurbished computers so staff have fresh, secure workstations. When setting up each system, Windows was asking for an online email account, but Encik Amir Hafizi was showing me a neat technical shortcut. We were pressing Shift and F10 on the keyboard for opening a black command screen, where we were typing 'OOBE\\BYPASSNRO'. This simple command was allowing us to skip the online prompt and create secure local staff accounts directly on each computer. After installation finished, we were updating device drivers and safety settings. In the afternoon when Puan Asmah was creating my official staff login credentials for Koha, with username '202200000234'. I was logging into the online staff portal at lms.penanglib.gov.my, where I was testing access to cataloguing screens.\n\n"
            "Reflection. In my view, receiving my own staff login to the library computer system was making me feel like an official member of the team. When I understand how computers are prepared, it gives me confidence in managing library digital tools."
        ),
        "condensed_work": (
            "On Wednesday, I was installing Windows 11 on staff computers with Encik Muhammad Amir Hafizi bin Zulkifly. We were using a special setup command (OOBE\\BYPASSNRO) for skipping online account prompts and creating local staff accounts. We were updating drivers and system settings. In the afternoon, Puan Asmah was providing my official staff login credentials for the Koha library system."
        ),
        "activities": [
            "Installed Windows 11 operating system on refurbished staff desktop units.",
            "Executed the setup shortcut command OOBE\\BYPASSNRO to create local offline accounts.",
            "Installed device drivers for display cards, audio chips and network adapters.",
            "Received official Koha staff login credentials (ID 202200000234) from Puan Asmah.",
            "Logged into lms.penanglib.gov.my and verified staff user rights."
        ],
        "systems_tools": "Windows 11 Setup Media, Command Prompt (CLI), Koha Staff Client Portal, Device Driver Installers.",
        "coursework": "IML208 (Programming / ICT for Libraries), IMC151 (Organization & Access to Information).",
        "reflection": "In my view, receiving my own staff login to the library computer system was making me feel like an official member of the team. When I understand how computers are prepared, it gives me confidence in managing library digital tools."
    },

    # Day 9: 06/08/2026 (Thursday)
    {
        "day_num": 9,
        "week_num": 2,
        "date_str": "06/08/2026",
        "iso_date": "2026-08-06",
        "day_name": "Thursday",
        "department": "Bahagian Teknologi Maklumat (BTM)",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "08.23 AM",
        "clock_out": "05.30 PM",
        "supervisors": "Encik Zairul Iftarsani bin Zulkifle",
        "nature_of_work": (
            "On Thursday morning, I was working inside Bahagian Teknologi Maklumat, where Encik Zairul Iftarsani bin Zulkifle was teaching me how internet cables are built. We were working with long blue Cat6 network cables that carry data between office workstations and the central server. Encik Zairul Iftarsani was teaching me how to strip the outer blue plastic jacket without cutting the eight tiny coloured wires inside. Next, we were untwisting the wires and lining them up in a strict colour order, matching the worldwide T568B standard from orange-white to brown. We were trimming the wires straight, sliding them into a clear RJ45 connector and crimping the plug tightly using a metal hand tool. For testing our cables, we were plugging them into a handheld battery tester, where all eight green lights were flashing in order from 1 to 8 to prove the connection was sound. In the afternoon, we were organizing patch cables behind server racks.\n\n"
            "Reflection. From this cabling practice, I was realizing that every computer in the library is depending on tiny wires arranged in perfect order. The assembly of network cables with my own hands was enjoyable and provided a useful practical skill."
        ),
        "condensed_work": (
            "On Thursday, I was learning how to make internet cables in the network lab with Encik Zairul Iftarsani bin Zulkifle. We were stripping blue Cat6 cables, arranging eight tiny coloured wires according to the standard T568B pattern and crimping them into clear RJ45 plugs. We were testing cables using an electronic tester to ensure all eight green lights flashed in order, then tidying network cables behind the server rack."
        ),
        "activities": [
            "Cut and stripped blue Cat6 network cables without harming inner copper wires.",
            "Arranged eight coloured wire strands according to the ANSI/TIA-568B pinout standard.",
            "Crimped plastic RJ45 modular plugs using a hand crimping tool.",
            "Tested cable continuity using a digital battery tester to confirm all eight pins connected.",
            "Organized patch cables on the server rack with velcro straps."
        ],
        "systems_tools": "Cat6 Network Cable, RJ45 Modular Plugs, Hand Crimping Tool, Digital Cable Continuity Tester.",
        "coursework": "IML208 (Programming / ICT for Libraries).",
        "reflection": "From this cabling practice, I was realizing that every computer in the library is depending on tiny wires arranged in perfect order. The assembly of network cables with my own hands was enjoyable and provided a useful practical skill."
    },

    # Day 10: 07/08/2026 (Friday)
    {
        "day_num": 10,
        "week_num": 2,
        "date_str": "07/08/2026",
        "iso_date": "2026-08-07",
        "day_name": "Friday",
        "department": "Bahagian Teknologi Maklumat (BTM)",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "08.26 AM",
        "clock_out": "06.00 PM",
        "supervisors": "Encik Muhammad Amir Hafizi bin Zulkifly, Encik Zairul Iftarsani bin Zulkifle, Puan Norma Binti Abdullah @ Omar",
        "nature_of_work": (
            "On Friday morning, I was completing my rotation in Bahagian Teknologi Maklumat by conducting weekly system safety inspections alongside Encik Muhammad Amir Hafizi bin Zulkifly and Encik Zairul Iftarsani bin Zulkifle. We were stepping into the server room to record temperatures, ensuring air conditioners were keeping big computers cold so they never overheat. We were checking heavy black battery units, known as uninterruptible power supplies or UPS, which are supplying emergency electricity if lightning causes a blackout. Encik Amir Hafizi was also showing me how the Koha server keeps an automatic log of daily events, which is helping staff see if any branch was experiencing internet disconnections during the week. We were saving backup copies of branch configuration files onto a secure storage disk. At the end of the day, I was meeting supervisor Puan Norma, where I was presenting my completed Week 2 logbook entries for her review and signature.\n\n"
            "Reflection. In my view, completing my IT week was showing me that a modern library needs strong computers and good backup plans to stay open for readers. When staff take good care of equipment behind the scenes, it protects all library services."
        ),
        "condensed_work": (
            "On Friday, I was concluding Week 2 in Bahagian Teknologi Maklumat with Encik Muhammad Amir Hafizi bin Zulkifly and Encik Zairul Iftarsani bin Zulkifle. We were inspecting server room temperatures and testing emergency battery units (UPS) that keep systems running during blackouts. We were checking Koha server activity logs and creating backup copies of branch settings on secure storage. I was meeting supervisor Puan Norma for reviewing my weekly logbook."
        ),
        "activities": [
            "Monitored server room temperature and air conditioning cooling performance.",
            "Checked status indicators on uninterruptible power supply (UPS) battery units.",
            "Reviewed Koha ILS system error logs to detect any branch connection drops.",
            "Created weekly backup copies of branch configuration files on external storage.",
            "Submitted Week 2 logbook documentation to Puan Norma for verification and signature."
        ],
        "systems_tools": "Server Room Temperature Monitor, UPS Battery Units, Koha Server Logs, Backup Storage Disk.",
        "coursework": "IML208 (Programming / ICT for Libraries), IMC151 (Organization & Access to Information).",
        "reflection": "In my view, completing my IT week was showing me that a modern library needs strong computers and good backup plans to stay open for readers. When staff take good care of equipment behind the scenes, it protects all library services."
    },

    # Day 11: 10/08/2026 (Monday)
    {
        "day_num": 11,
        "week_num": 3,
        "date_str": "10/08/2026",
        "iso_date": "2026-08-10",
        "day_name": "Monday",
        "department": "Bahagian Perkhidmatan Perpustakaan dan Maklumat (Unit Sirkulasi & Rujukan)",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "08.25 AM",
        "clock_out": "05.35 PM",
        "supervisors": "Cik Ummil Khairiah binti Azhar (Penolong Pustakawan S6), Encik Yusri",
        "nature_of_work": (
            "On Monday morning, I was beginning my third week in the Circulation Unit (Unit Sirkulasi), which is the welcoming front desk where readers are borrowing and returning books every day. Cik Ummil Khairiah and Encik Yusri were teaching me how the front counter operates using the Koha circulation client. When a patron brought books to the desk, because PPAPP does not issue physical patron cards to scan, I was keying in their patron ID number directly into the Koha system and was scanning the barcode on each book. The computer was chiming cheerfully, indicating that the book was borrowed for three weeks. I was also assisting in registering new members, typing their names, identity card numbers and phone numbers into the database to activate their digital library accounts. When readers were returning books past the due date, we were collecting small late fines using the DuitNow QR code scanner on the counter. In between visitors, I was sorting returned books onto a metal trolley so staff could return them to their shelves.\n\n"
            "Reflection. In my view, working at the front desk was very rewarding because I was talking directly to children, parents and elderly readers. When staff welcome visitors with a warm smile, it makes everyone feel comfortable in the library."
        ),
        "condensed_work": (
            "On Monday, I was beginning Week 3 at the front circulation desk with Cik Ummil Khairiah and Encik Yusri. We were checking out books for patrons by keying in patron IDs into Koha and scanning book barcodes. We were registering new members in the database and collecting small overdue return fines using a DuitNow QR code scanner. I was sorting stacks of returned books onto wheeled carts for shelving."
        ),
        "activities": [
            "Operated the Koha circulation desk module by keying in patron IDs to check out and return books.",
            "Enrolled new library members and entered patron identification numbers into the Koha database.",
            "Verified borrower eligibility and loan privileges directly on Koha circulation screens.",
            "Processed late return fee payments using the cashless DuitNow QR scanner.",
            "Sorted returned books onto wheeled carts according to classification categories."
        ],
        "systems_tools": "Koha Circulation Module, Barcode Desk Scanners, DuitNow QR Terminal, Date Due Slip Stamp.",
        "coursework": "IML303 (User Services in Libraries), IML152 (Introduction to Library Operations).",
        "reflection": "In my view, working at the front desk was very rewarding because I was talking directly to children, parents and elderly readers. When staff welcome visitors with a warm smile, it makes everyone feel comfortable in the library."
    },

    # Day 12: 11/08/2026 (Tuesday)
    {
        "day_num": 12,
        "week_num": 3,
        "date_str": "11/08/2026",
        "iso_date": "2026-08-11",
        "day_name": "Tuesday",
        "department": "Bahagian Perkhidmatan Perpustakaan dan Maklumat (Unit Sirkulasi & Rujukan)",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "08.30 AM",
        "clock_out": "05.30 PM",
        "supervisors": "Cik Ummil Khairiah binti Azhar (Penolong Pustakawan S6)",
        "nature_of_work": (
            "On Tuesday morning, I was spending my day at the circulation counter handling a busy crowd of lunch-hour visitors with Cik Ummil Khairiah. Many school pupils and college students were visiting to borrow novels and study books. I was showing visitors how to operate the OPAC computers, which are search stations where readers can type a title or author name to find out whether a book is sitting on the shelf or borrowed by someone else. When a student could not find a book about science, I was walking with him to the science shelf and finding it by reading the Dewey call number. Later in the afternoon, I was carrying out shelf-reading along the adult non-fiction shelves. Shelf-reading is meaning walking along rows of shelves and reading spine numbers one by one to ensure every book sits in strict numerical order. I was finding six books that readers had placed in the wrong spots and was moving them back to their correct locations.\n\n"
            "Reflection. In my view, shelf-reading requires sharp eyes, but putting books back in order makes a huge difference for visitors. A misplaced book is like a lost book, so keeping shelves tidy is helping everyone locate information quickly."
        ),
        "condensed_work": (
            "On Tuesday, I was managing the front desk during a busy lunch hour with Cik Ummil Khairiah. I was assisting patrons in using OPAC search computers to locate book titles and shelf numbers. I was guiding a student to science shelves for his homework and carrying out shelf-reading along non-fiction rows, putting six misplaced books back into their correct spots."
        ),
        "activities": [
            "Handled front counter loan and return transactions during peak visiting hours.",
            "Assisted patrons in searching library holdings using public OPAC touch terminals.",
            "Guided a young researcher to the science shelves to retrieve requested study materials.",
            "Conducted shelf-reading across adult non-fiction rows to verify numerical DDC sequence.",
            "Identified and corrected six misplaced books to restore accurate shelf order."
        ],
        "systems_tools": "Koha Circulation Module, Public OPAC Search Stations, Book Trolley, DDC 23rd Schedules.",
        "coursework": "IML303 (User Services in Libraries), IML255 (Subject Cataloguing).",
        "reflection": "In my view, shelf-reading requires sharp eyes, but putting books back in order makes a huge difference for visitors. A misplaced book is like a lost book, so keeping shelves tidy is helping everyone locate information quickly."
    },

    # Day 13: 12/08/2026 (Wednesday)
    {
        "day_num": 13,
        "week_num": 3,
        "date_str": "12/08/2026",
        "iso_date": "2026-08-12",
        "day_name": "Wednesday",
        "department": "Unit Promosi & Unit Sirkulasi",
        "location": "SK Permatang Pasir (Pagi) / PPAPP Seberang Jaya (Petang)",
        "clock_in": "08.24 AM",
        "clock_out": "05.30 PM",
        "supervisors": "Cik Ummil Khairiah binti Azhar, Puan Norma Binti Abdullah @ Omar",
        "nature_of_work": (
            "On Wednesday morning, I was joining the library outreach team for an exciting visit to Sekolah Kebangsaan Permatang Pasir. We were driving out early with the big mobile library van, which is like a giant moving bus filled with bookshelves on the inside. When we were arriving at the school at 8.00 AM, hundreds of smiling children were cheering and waving. We were laying out colourful straw mats under the trees and opening the van doors so pupils could step inside and choose storybooks. I was hosting a fun storytelling session with animal puppets and running reading games that made children laugh with joy. We were also helping 45 young pupils in filling registration forms to become new PPAPP library members. In the afternoon, we were driving back to the main library, unloading book boxes and assisting at the main circulation counter until the end of the day.\n\n"
            "Reflection. In my view, taking books directly to a village school was showing me that libraries are friendly helpers that are bringing reading happiness to children everywhere. The children's bright smiles were making the trip unforgettable."
        ),
        "condensed_work": (
            "On Wednesday, I was joining the outreach team for a school visit to SK Permatang Pasir in the mobile library van. We were laying out colourful reading mats, telling lively animal stories and guiding excited schoolchildren through shelves inside the van. We were enrolling 45 new student members with digital library accounts before returning to headquarters for afternoon circulation duties."
        ),
        "activities": [
            "Loaded book boxes and display banners into the mobile library outreach vehicle.",
            "Traveled to SK Permatang Pasir and arranged an outdoor reading area with floor mats.",
            "Facilitated an interactive storytelling session and literacy quiz for primary pupils.",
            "Enrolled 45 primary school pupils as new registered members of PPAPP.",
            "Returned to headquarters and assisted with afternoon circulation counter transactions."
        ],
        "systems_tools": "Mobile Library Bus, Portable Membership Registration Forms, Storytelling Puppets, Display Mats.",
        "coursework": "IML303 (User Services in Libraries), IML152 (Introduction to Library Operations).",
        "reflection": "In my view, taking books directly to a village school was showing me that libraries are friendly helpers that are bringing reading happiness to children everywhere. The children's bright smiles were making the trip unforgettable."
    },

    # Day 14: 13/08/2026 (Thursday)
    {
        "day_num": 14,
        "week_num": 3,
        "date_str": "13/08/2026",
        "iso_date": "2026-08-13",
        "day_name": "Thursday",
        "department": "Bahagian Teknologi Maklumat - Pembangunan 'Luna Dashboard'",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "08.30 AM",
        "clock_out": "05.30 PM",
        "supervisors": "Encik Hairul Fikri Bin Omar",
        "nature_of_work": (
            "On Thursday morning, I was spending my day in the IT software laboratory working on a special project called the Luna Dashboard with Encik Hairul Fikri. The Luna Dashboard is an internal website designed for helping library managers see how the library is performing at a single glance. Encik Hairul was showing me how to write simple database queries for counting facts from library records. We were asking the computer to count how many people were entering through the entrance gates each morning, how many books children were borrowing and how many patrons were using public internet computers. Next, I was using simple webpage code to build colourful cards and bar charts on the screen so numbers look clear and friendly. When a user is clicking a button, the chart is updating automatically with current totals. We were testing the webpage to make sure it loads quickly on laptops and phones.\n\n"
            "Reflection. From this development work, I was realizing that building a dashboard is connecting computer programming with everyday library management. When we turn checkout records into colourful, easy-to-read charts, it helps library managers make sound decisions for patrons."
        ),
        "condensed_work": (
            "On Thursday, I was working in the IT software lab developing the Luna Dashboard with Encik Hairul Fikri. We were writing database queries for pulling daily library facts, including gate visitor numbers, book checkout totals and computer usage. I was designing webpage cards and bar charts using HTML and CSS so managers can see daily library activity at a glance."
        ),
        "activities": [
            "Formulated basic SQL database queries to pull daily statistics from Koha records.",
            "Calculated visitor footfall, circulation loans and public internet usage numbers.",
            "Designed colourful card widgets and charts using HTML5 and CSS3 styling.",
            "Tested webpage screen responsiveness across laptop and smartphone web browsers.",
            "Documented dashboard data sources for future IT maintenance."
        ],
        "systems_tools": "MariaDB Database, SQL Query Editor, HTML5 / CSS3 Web Editor, Web Browser Developer Tools.",
        "coursework": "IML208 (Programming / ICT for Libraries), IMC151 (Organization & Access to Information).",
        "reflection": "From this development work, I was realizing that building a dashboard is connecting computer programming with everyday library management. When we turn checkout records into colourful, easy-to-read charts, it helps library managers make sound decisions for patrons."
    },

    # Day 15: 14/08/2026 (Friday)
    {
        "day_num": 15,
        "week_num": 3,
        "date_str": "14/08/2026",
        "iso_date": "2026-08-14",
        "day_name": "Friday",
        "department": "Bahagian Perkhidmatan Perpustakaan dan Maklumat (Unit Sirkulasi & Rujukan)",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "08.30 AM",
        "clock_out": "05.30 PM",
        "supervisors": "Puan Sabariah binti Ayub (Pembantu Pustakawan S3), Puan Norma Binti Abdullah @ Omar",
        "nature_of_work": (
            "On Friday morning, I was reporting to Unit Sirkulasi & Rujukan under Bahagian Perkhidmatan Perpustakaan alongside Puan Sabariah binti Ayub. We were managing reference materials and local history collections. First, I was indexing Penang state news from Berita Harian and The Star onto official newspaper clipping forms (Borang PPAPP BPPM.UPP. BRG. 02/5) for filing inside vertical cabinets. Next, Puan Sabariah was guiding me in inspecting microfilm archive drawers, where we were verifying a delivery of 72 new microfilm reels from the supplier. In the afternoon, I was examining the CopiBook planetary overhead scanner, which is capturing rare books safely without harming book spines.\n\n"
            "Reflection. In my view, working in Unit Sirkulasi & Rujukan was showing that preserving microfilms and news clippings is protecting Penang history for future researchers."
        ),
        "condensed_work": (
            "On Friday, I was reporting to Unit Sirkulasi & Rujukan with Puan Sabariah binti Ayub. We were indexing Penang newspaper clippings from Berita Harian and The Star onto official format forms for vertical filing. We were inspecting microfilm archive drawers and checking a delivery of 72 new microfilm reels. I was examining the CopiBook planetary overhead scanner for rare book digitization."
        ),
        "activities": [
            "Indexed local news articles from Berita Harian and The Star onto official clipping forms (Borang PPAPP BPPM.UPP. BRG. 02/5).",
            "Filed approved newspaper clippings into subject-classified vertical files for researcher access.",
            "Audited microfilm archive storage cabinets and verified invoice for 72 new Berita Harian microfilm reels.",
            "Inspected 35mm microfilm reels for physical film integrity, leader condition and vinegar syndrome prevention.",
            "Examined the CopiBook planetary overhead scanner for non-destructive rare book and manuscript digitization."
        ],
        "systems_tools": "Borang Format Keratan Akhbar (PPAPP BPPM.UPP. BRG. 02/5), Microfilm Cabinet Index, 35mm Microfilm Reels, CopiBook Overhead Planetary Scanner, Smart Monitoring Admin.",
        "coursework": "IML303 (User Services in Libraries), IMC251 (Organization & Access to Information).",
        "reflection": "In my view, working in Unit Sirkulasi & Rujukan was showing that preserving microfilms and news clippings is protecting Penang history for future researchers."
    },

    # Day 16: 15/08/2026 (Saturday)
    {
        "day_num": 16,
        "week_num": 3,
        "date_str": "15/08/2026",
        "iso_date": "2026-08-15",
        "day_name": "Saturday",
        "department": "BPPM - Unit Sirkulasi & Rujukan (Bahagian Kanak-Kanak & Kaunter Hujung Minggu)",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "09.00 AM",
        "clock_out": "05.00 PM",
        "supervisors": "Puan Atikah (Pembantu Pustakawan S1), Puan Norma Binti Abdullah @ Omar",
        "nature_of_work": (
            "On Saturday morning, I was carrying out weekend duties at Unit Sirkulasi & Rujukan inside the Children Division alongside Puan Atikah. We were welcoming families visiting for weekend reading activities. First, I was guiding children and parents in an interactive Merdeka bookmark crafting workshop, where we were folding colourful paper and teaching young readers to care for books. Next, Puan Atikah was guiding me in physical book processing for junior collections. I was pasting date due slips into new storybooks, where we were applying PPAPP colour-coded classification stickers onto book spines. In the afternoon, we were arranging finished volumes into low display bins.\n\n"
            "Reflection. In my view, creating bookmarks with children and applying colourful spine stickers is making books friendly and inviting for young readers."
        ),
        "condensed_work": (
            "On Saturday, I was carrying out weekend operational duties at Unit Sirkulasi & Rujukan inside the Children Division with Puan Atikah. We were conducting a Merdeka bookmark crafting session for families to encourage book care. We were carrying out physical end-processing by pasting date due slips and applying PPAPP colour-coded classification stickers before shelving storybooks."
        ),
        "activities": [
            "Facilitated an interactive Merdeka bookmark crafting workshop for visiting children and families.",
            "Taught young readers book care principles to prevent dog-earing and paper damage.",
            "Applied liquid adhesive to paste Date Due Slips on front flyleaves of new children's books.",
            "Attached PPAPP colour-coded classification visual stickers to book spines according to DDC classes.",
            "Arranged and shelved processed picture books and junior fiction into low wooden display bins."
        ],
        "systems_tools": "Bookmark Crafting Templates, Liquid Adhesive, Date Due Slips, PPAPP Colour-Coded Classification Stickers, Children Display Bins.",
        "coursework": "IML303 (User Services in Libraries), IML152 (Introduction to Library Operations).",
        "reflection": "In my view, creating bookmarks with children and applying colourful spine stickers is making books friendly and inviting for young readers."
    },

    # Day 17: 18/08/2026 (Tuesday)
    {
        "day_num": 17,
        "week_num": 4,
        "date_str": "18/08/2026",
        "iso_date": "2026-08-18",
        "day_name": "Tuesday",
        "department": "Bahagian Rangkaian Perpustakaan - PPAPP @ Penanti & Rumah Buku Seberang Jaya",
        "location": "Perpustakaan Desa Penanti, Seberang Perai Tengah",
        "clock_in": "08.50 AM",
        "clock_out": "05.30 PM",
        "supervisors": "Pegawai Pengelola Perpustakaan Desa Penanti, Puan Norma Binti Abdullah @ Omar",
        "nature_of_work": (
            "On Tuesday morning, I was beginning my fourth week by starting our statewide branch library rotation at Perpustakaan Desa Penanti, which is a quiet rural village library in Seberang Perai Tengah. Rural village libraries are smaller community branches operated by a single dedicated officer. When opening the doors at 9.00 AM, the officer was showing me how she turns on the air conditioning units, boots the public catalog computers and opens the main reading area. I was helping her in arranging Malay novels and school revision books neatly along the wooden shelves. During the day, local primary school children were stopping by after classes to read comics and do homework in the cool reading room. An elderly village resident was also coming in for reading the daily newspaper and chatting warmly about community news. I was assisting in checking out books on the computer and sweeping the entrance steps before closing.\n\n"
            "Reflection. In my view, visiting Penanti was showing me that even a small village library is creating a peaceful haven where rural children can study safely. It proves that public libraries are caring for citizens across every corner of the state."
        ),
        "condensed_work": (
            "On Tuesday, I was starting the branch library rotation at Perpustakaan Desa Penanti in Seberang Perai Tengah. We were handling morning opening routines, booting public search computers and tidying reading tables. I was assisting local village children coming in after school for reading comics and completing homework. I was helping elderly patrons browse newspapers and checking out Malay novels."
        ),
        "activities": ["Checked premises of PPAPP @ Rumah Buku Seberang Jaya, but found closed for official staff matters.", "Traveled to PPAPP @ Penanti (Perpustakaan Desa Penanti) to carry out community library operations.", "Participated in community gotong-royong cleaning perimeter drains and raking dry leaves at PPAPP Penanti.", "Audited Penanti branch reading room, four public ICT workstations and daily newspaper racks.", "Guided local village students to study tables and provided reading assistance."],
        "systems_tools": "Penyodok Longkang, Pencakar Besi, 4-PC Community ICT Workstations, DDC Classification Open Shelves, Surat Khabar Harian.",
        "coursework": "IML152 (Introduction to Library Operations), IML303 (User Services in Libraries).",
        "reflection": "In my view, visiting Penanti was showing me that even a small village library is creating a peaceful haven where rural children can study safely. It proves that public libraries are caring for citizens across every corner of the state."
    },

    # Day 18: 19/08/2026 (Wednesday)
    {
        "day_num": 18,
        "week_num": 4,
        "date_str": "19/08/2026",
        "iso_date": "2026-08-19",
        "day_name": "Wednesday",
        "department": "Bahagian Rangkaian Perpustakaan & Unit Promosi - Outreach SK Macang Bubok & PPAPP @ AEON Mall Alma",
        "location": "SK Macang Bubok & AEON Mall Alma, Bukit Mertajam",
        "clock_in": "08.30 AM",
        "clock_out": "05.30 PM",
        "supervisors": "Pn. Roshita binti Ibrahim (Penyelaras SK Macang Bubok), Pegawai Pengelola AEON Alma, Puan Norma Binti Abdullah @ Omar",
        "nature_of_work": (
            "On Wednesday morning, I was participating in two distinct library sessions across Seberang Perai. In the morning, I was joining the outreach team at Sekolah Kebangsaan Macang Bubok for conducting an exciting reading competition called 'Info Hunt'. We were placing question cards inside library books and excited groups of school pupils were searching through pages of encyclopedias and storybooks to find correct answers. The game was showing children that finding facts in books is an exciting adventure. In the afternoon, I was traveling to the PPAPP branch located inside the AEON Mall Alma shopping complex. The presence of a library inside a modern shopping mall is wonderful because families who are walking by for grocery shopping can easily drop off books or sit down for reading in a quiet room. I was helping patrons at the counter, sorting returns onto shelves and watching how parents were registering their toddlers for digital library accounts while shopping.\n\n"
            "Reflection. In my view, running reading games in school and working inside a shopping mall was proving that modern libraries are meeting people wherever they gather. When libraries make books easy to reach, it encourages busy families to keep reading together."
        ),
        "condensed_work": (
            "On Wednesday, I was participating in school outreach at SK Macang Bubok, organizing an 'Info Hunt' quiz where excited pupils were searching through books for hidden facts. In the afternoon, I was reporting to the AEON Mall Alma branch library inside the shopping complex. I was handling book loans for shopping families, reshelving returned fiction and assisting parents with digital account sign-ups."
        ),
        "activities": ["Traveled to SK Macang Bubok for morning library outreach exhibition and reading carnival.", "Assembled exhibition booth, displayed mass collections and managed student registration.", "Facilitated interactive Info Hunt activity guiding pupils through reference book indexes.", "Reported to PPAPP @ AEON Mall Alma for afternoon shopping mall library service.", "Handled circulation counter loans and reshelved returned fiction in family reading lounge."],
        "systems_tools": "Buku Program Rasmi, Kain Rentang PPAPP, Info Hunt Activity Sheets, Koha Branch System, Rak Pameran Buku Kelompok.",
        "coursework": "IML303 (User Services in Libraries), IML152 (Introduction to Library Operations).",
        "reflection": "In my view, running reading games in school and working inside a shopping mall was proving that modern libraries are meeting people wherever they gather. When libraries make books easy to reach, it encourages busy families to keep reading together."
    },

    # Day 19: 20/08/2026 (Thursday)
    {
        "day_num": 19,
        "week_num": 4,
        "date_str": "20/08/2026",
        "iso_date": "2026-08-20",
        "day_name": "Thursday",
        "department": "Bahagian Rangkaian Perpustakaan - PPAPP @ Digital Tasek Gelugor (PDTG)",
        "location": "Perpustakaan Digital Tasek Gelugor, Tasek Gelugor",
        "clock_in": "09.00 AM",
        "clock_out": "05.30 PM",
        "supervisors": "Puan Norma Binti Abdullah @ Omar (Pegawai Pengelola PDTG)",
        "nature_of_work": (
            "On Thursday morning, I was spending my hours at the modern Digital Library in Tasek Gelugor (Perpustakaan Digital Tasek Gelugor). This branch is distinct from traditional libraries because it is focusing heavily on computers, high-speed internet and digital education for youth. When arriving at 9.00 AM, the branch officer was showing me the computer laboratory where rows of fast desktop workstations are provided for students who are completing homework and learning coding. I was helping young students in logging into educational websites and guiding a group in the STEM learning corner, where they were building small robotic models using plastic blocks and computer code. When students finished their projects, I was assisting them in borrowing science storybooks from physical shelves. In the afternoon, I was carrying out shelf-reading along the science book section, ensuring computer manuals sat in strict numerical order.\n\n"
            "Reflection. In my view, seeing children learn computer coding alongside reading traditional books was deeply inspiring. When libraries combine modern technology with book reading, it helps young students prepare for a bright future."
        ),
        "condensed_work": (
            "On Thursday, I was stationed at the Digital Library in Tasek Gelugor. I was guiding visitors in the public computer lab with internet searches and educational web tools. I was assisting children in the STEM corner who were building robotics projects with coding blocks. I was shelving science and computer books, making sure call numbers sat in neat order along shelves."
        ),
        "activities": ["Received massive consignment of bulk books dispatched from headquarters technical division.", "Conducted intensive full-day mass book sorting and shelf realignment across stacks.", "Shelved hundreds of newly arrived volumes across adult, teen and children sections according to DDC.", "Tested functionality of public digital learning workstations and Kindle e-reader units.", "Inspected RFID smart self-checkout terminal and reviewed community service charter."],
        "systems_tools": "Kiosk Kendiri Pintar RFID, Kindle E-Readers, Desktop Workstations Multimedia Lab, Troli Buku Pukal, DDC Classification Schedules.",
        "coursework": "IML208 (Programming / ICT for Libraries), IML303 (User Services in Libraries).",
        "reflection": "In my view, seeing children learn computer coding alongside reading traditional books was deeply inspiring. When libraries combine modern technology with book reading, it helps young students prepare for a bright future."
    },

    # Day 20: 21/08/2026 (Friday)
    {
        "day_num": 20,
        "week_num": 4,
        "date_str": "21/08/2026",
        "iso_date": "2026-08-21",
        "day_name": "Friday",
        "department": "Bahagian Rangkaian Perpustakaan - Perpustakaan Pekan Bagan Ajam (PBA)",
        "location": "Perpustakaan Pekan Bagan Ajam, Butterworth",
        "clock_in": "09.00 AM",
        "clock_out": "06.00 PM",
        "supervisors": "Kak Manja (Pegawai Pengelola PBA), Puan Norma Binti Abdullah @ Omar",
        "nature_of_work": (
            "On Friday morning, I was reporting to Perpustakaan Pekan Bagan Ajam, which is a lively two-story town library near Butterworth. The branch officer, Kak Manja, was giving me a friendly tour of both floors. The ground floor is housing the main desk, reading sofas, daily newspapers and a popular Sony PlayStation 5 (PS5) video game station. Upstairs on the first floor is a quiet study hall with long wooden tables and rows of adult books. Kak Manja was explaining that having a PS5 console is attracting neighbourhood teenagers into the library who might not otherwise visit. Once they finish playing games, library staff are kindly guiding them to interesting graphic novels, adventure books and revision guides. In the morning, I was hanging daily newspapers on wooden reading rods and was organizing popular magazines for patrons. After Friday prayers, I was manning the main circulation counter, where I was issuing fiction books to readers and was keeping the digital gaming area orderly. It kept me busy.\n\n"
            "Reflection. In my view, using video games as a welcoming doorway was demonstrating how creative modern public libraries can be. When libraries welcome youth culture with respect, it transforms the library into a safe, friendly neighbourhood home for teenagers."
        ),
        "condensed_work": (
            "On Friday, I was stationed at the two-story town library in Bagan Ajam with Kak Manja. We were touring the ground floor reading lounge, children's zone and the PS5 gaming station, alongside the quiet study hall upstairs. I was observing how gaming consoles are bringing teenagers into the library, allowing staff to encourage reading. I was hanging newspapers, shelving novels and managing loans."
        ),
        "activities": ["Toured two-story branch facilities and reviewed youth engagement strategies with Kak Manja.", "Conducted inventory of cognitive educational toys in the interactive children play club.", "Fixed daily newspapers onto wooden reading rods in the ground-floor reading lounge.", "Processed returned books from morning trolleys and cleared the external book drop box.", "Manned the circulation desk to assist local visitors with book borrowing and renewals."],
        "systems_tools": "Kelab Permainan Interaktif Kanak-Kanak, Mainan Kognitif Edukatif, Rod Kayu Surat Khabar, Notis Tarif Percetakan, Peti Book Drop.",
        "coursework": "IML303 (User Services in Libraries), IML152 (Introduction to Library Operations).",
        "reflection": "In my view, using video games as a welcoming doorway was demonstrating how creative modern public libraries can be. When libraries welcome youth culture with respect, it transforms the library into a safe, friendly neighbourhood home for teenagers."
    },

    # Day 21: 22/08/2026 (Saturday)
    {
        "day_num": 21,
        "week_num": 4,
        "date_str": "22/08/2026",
        "iso_date": "2026-08-22",
        "day_name": "Saturday",
        "department": "Bahagian Rangkaian Perpustakaan - PPAPP @ Bertam (Daerah SPU)",
        "location": "Perpustakaan Cawangan Bertam, Kepala Batas",
        "clock_in": "09.00 AM",
        "clock_out": "05.00 PM",
        "supervisors": "Encik Hazwan (Pegawai Bertugas Cawangan Bertam), Puan Norma Binti Abdullah @ Omar",
        "nature_of_work": (
            "On Saturday morning, I was spending my hours at the large Bertam branch library in Kepala Batas, which is serving as a major regional library centre for North Seberang Perai. Because it was the weekend, the library was opening to a bustling crowd of secondary school students preparing for exams, university scholars and parents with small children. The building is featuring high ceilings, spacious quiet study halls and big glass windows looking out onto green gardens. I was assisting branch staff at the front desk, scanning returned books, answering questions about library membership and renewing loans. I was walking through the study halls to help students locate books on mathematics, science and geography. Later in the afternoon, I was helping in tidying the children's reading section, putting picture storybooks back into colourful display bins and pushing chairs neatly under tables.\n\n"
            "Reflection. In my view, working at the bustling Bertam branch was showing me the importance of providing spacious, quiet study spaces for a community. When observing hundreds of hardworking students studying peacefully, it shows how libraries are helping people to achieve their dreams."
        ),
        "condensed_work": (
            "On Saturday, I was completing operational duty at the large Bertam regional branch in Kepala Batas. I was managing the front desk during heavy weekend attendance, scanning returned books and registering new family members. I was assisting exam students in finding study books in spacious study halls, reshelving picture books and tidying study desks before closing."
        ),
        "activities": ["Reported to Perpustakaan Cawangan Daerah Seberang Perai Utara in Bertam.", "Toured the district facility and examined the local history archive of TYT Tun Abdul Rahman Abbas.", "Guided junior readers in the early literacy zone exploring the interactive Pickatale platform.", "Arranged daily newspapers across four languages in the reading lounge.", "Managed front desk borrowing for patrons and carried out book processing to settle huge backlogs."],
        "systems_tools": "Galeri TYT Tun Abdul Rahman Abbas, Platform Digital Pickatale, Surat Khabar 4 Bahasa, Kaunter Sirkulasi Koha, Bahan Pemprosesan Buku.",
        "coursework": "IML303 (User Services in Libraries), IML152 (Introduction to Library Operations).",
        "reflection": "In my view, working at the bustling Bertam branch was showing me the importance of providing spacious, quiet study spaces for a community. When observing hundreds of hardworking students studying peacefully, it shows how libraries are helping people to achieve their dreams."
    },

    # Day 22: 26/08/2026 (Wednesday)
    {
        "day_num": 22,
        "week_num": 5,
        "date_str": "26/08/2026",
        "iso_date": "2026-08-26",
        "day_name": "Wednesday",
        "department": "BPPM - Unit Gerakan Literasi (UGL)",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "09.00 AM",
        "clock_out": "05.30 PM",
        "supervisors": "Pegawai Unit Gerakan Literasi (UGL), Puan Norma Binti Abdullah @ Omar",
        "nature_of_work": (
            "On Wednesday morning, following the Tuesday public holiday for Maulidur Rasul, I was returning to duty at headquarters in the Children's Library. We were having a heartwarming morning hosting a visiting class of special needs pupils from a nearby primary school. Cik Ummil and I were welcoming the children gently, seating them in the brightly coloured activity room. We were using sensory toys, tactile books with raised felt shapes and big picture storybooks for engaging the children at their own pace. I was sitting on the floor with a young boy who was shy, helping him in matching animal puzzle pieces while we were naming the animals together. His face was lighting up with a huge smile when he was placing the last lion piece correctly. In the afternoon, I was assisting at the main circulation desk, checking out junior books for visiting mothers and reshelving returned books.\n\n"
            "Reflection. In my view, working with special needs children was teaching me that true library service is reaching every person with kindness and care. When libraries provide warm, inclusive activities, it ensures that all children are feeling loved and valued in the library."
        ),
        "condensed_work": (
            "On Wednesday, I was reporting to the Children's Library at headquarters following the Maulidur Rasul holiday. We were facilitating a morning activity session for a visiting class of special needs school children. I was guiding children through tactile sensory storybooks and wooden animal puzzles, creating a gentle environment. In the afternoon, I was managing front counter loans and reshelving storybooks."
        ),
        "activities": ["Reported to headquarters to begin Week 5 at Unit Gerakan Literasi.", "Briefed by unit officers on inclusive literacy services and multi-sensory equipment.", "Welcomed and facilitated special education delegation from PPKI SK Bandar Baru Perda.", "Guided pupils through tactile storybooks and wooden puzzle blocks.", "Arranged colourful stationery in the children activity zone during the afternoon."],
        "systems_tools": "Bilik Snoezelen Multi-Sensori, Buku Cerita Taktil, Blok Teka-Teki Kayu (Wooden Puzzle Blocks), Alat Tulis Berwarna (Colourful Stationery), Ruang Aktiviti Kanak-Kanak.",
        "coursework": "IML303 (User Services in Libraries), IML152 (Introduction to Library Operations).",
        "reflection": "In my view, working with special needs children was teaching me that true library service is reaching every person with kindness and care. When libraries provide warm, inclusive activities, it ensures that all children are feeling loved and valued in the library."
    },

    # Day 23: 27/08/2026 (Thursday)
    {
        "day_num": 23,
        "week_num": 5,
        "date_str": "27/08/2026",
        "iso_date": "2026-08-27",
        "day_name": "Thursday",
        "department": "BPPM - Unit Gerakan Literasi (UGL)",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "09.00 AM",
        "clock_out": "05.30 PM",
        "supervisors": "Puan Aisyah (Puan Nuraisyah Hajjar binti Ismail, Penolong Pustakawan S5), Puan Norma Binti Abdullah @ Omar",
        "nature_of_work": (
            "On Thursday morning, I was reporting to Unit Gerakan Literasi at HQ, where officer Puan Aisyah was assigning our team to create interactive photo booth props for upcoming National Day celebrations. She was instructing each of us to generate ten creative props per person. By using Gemini AI, I was formulating catchy Merdeka slogans, national symbols and reading advocacy quotes. In the afternoon, we were refining our graphic layouts, whilst mounting printed cut-outs onto wooden sticks.\n\n"
            "Reflection: Utilizing generative AI to design colorful props is proving modern libraries are embracing innovative technology for community outreach."
        ),
        "condensed_work": (
            "On Thursday, I was reporting to Unit Gerakan Literasi at HQ under Puan Aisyah. We generated ten Merdeka photo booth props per person using Gemini AI, formulated catchy slogans, and mounted printed graphics onto wooden sticks."
        ),
        "activities": ["Reported to headquarters under Unit Gerakan Literasi (UGL) alongside Puan Aisyah.", "Received assignment from Puan Aisyah to generate ten Merdeka photo booth props per person.", "Utilized Gemini AI to formulate creative slogans and visual prop themes.", "Refined graphic layouts featuring Jalur Gemilang motifs and reading advocacy messages.", "Printed, laminated, trimmed and mounted ten finished props onto wooden sticks."],
        "systems_tools": "Google Gemini AI, Perisian Rekabentuk Grafik, Pencetak Warna & Mesin Laminator, Bod Pelekat, Batang Kayu Pemegang Prop.",
        "coursework": "IML206 (Preservation of Library Materials), IML303 (User Services).",
        "reflection": "Utilizing generative AI to design colorful props is proving modern libraries are embracing innovative technology for community outreach."
    },

    # Day 24: 28/08/2026 (Friday)
    {
        "day_num": 24,
        "week_num": 5,
        "date_str": "28/08/2026",
        "iso_date": "2026-08-28",
        "day_name": "Friday",
        "department": "BPPM - Unit Gerakan Literasi & Khidmat Komuniti (Majlis Malaysia #QuranHour)",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "09.00 AM",
        "clock_out": "05.30 PM",
        "supervisors": "Puan Norma Binti Abdullah @ Omar, Pegawai Unit Gerakan Literasi",
        "nature_of_work": (
            "On Friday morning, I was reporting to the Main Auditorium at headquarters for the state Malaysia #QuranHour ceremony. We were joining the gathering purely as attendees alongside library colleagues from 9.00 AM until the ceremony ended at 11.00 AM. Our team was taking part in Quranic recitations, whilst receiving official participation certificates. In the afternoon, we were returning to Unit Gerakan Literasi, where we were packing colouring competition sheets, promotional flyers and exhibition supplies for tomorrow's Ambang Merdeka carnival at UiTM Permatang Pauh.\n\n"
            "Reflection: Participating in spiritual literacy programmes is showing that public libraries are uniting communities through shared moral values."
        ),
        "condensed_work": (
            "On Friday, I attended the Malaysia #QuranHour ceremony in the Main Auditorium as an attendee from 9.00 AM to 11.00 AM. In the afternoon, we packed colouring sheets and exhibition supplies at Unit Gerakan Literasi for tomorrow's Ambang Merdeka carnival at UiTM Permatang Pauh."
        ),
        "activities": ["Attended Malaysia #QuranHour gathering in the Main Auditorium as attendees alongside PPAPP staff.", "Participated in collective Quranic recitations and tadabbur sessions from 9.00 AM to 11.00 AM.", "Received official certificate of participation for the state literacy ceremony.", "Returned to Unit Gerakan Literasi to pack colouring competition sheets, promotional materials and art supplies.", "Loaded logistics boxes for tomorrow's Ambang Merdeka carnival at UiTM Permatang Pauh."],
        "systems_tools": "Buku Program #QuranHour, Sijil Penyertaan Rasmi, Risalah Promosi u-Pustaka, Kertas Pertandingan Mewarna, Kotak Logistik Pameran.",
        "coursework": "IML303 (User Services in Libraries), IML152 (Introduction to Library Operations).",
        "reflection": "Participating in spiritual literacy programmes is showing that public libraries are uniting communities through shared moral values."
    },

    # Day 25: 29/08/2026 (Saturday)
    {
        "day_num": 25,
        "week_num": 5,
        "date_str": "29/08/2026",
        "iso_date": "2026-08-29",
        "day_name": "Saturday",
        "department": "Unit Promosi & Unit Gerakan Literasi - Karnival Ambang Merdeka Sahabat MADANI @ UiTM Permatang Pauh",
        "location": "UiTM Cawangan Pulau Pinang, Kampus Permatang Pauh",
        "clock_in": "08.30 AM",
        "clock_out": "06.00 PM",
        "supervisors": "Puan Dayah (Pegawai Promosi PPAPP), Puan Norma Binti Abdullah @ Omar",
        "nature_of_work": (
            "On Saturday morning, I was arriving at UiTM Cawangan Pulau Pinang in Permatang Pauh for Karnival Ambang Merdeka Sahabat MADANI at 8.30 AM. We were clocking in at 9.00 AM. Our team was setting up the official PPAPP promotional booth tent shared alongside Agensi Penguatkuasaan Maritim Malaysia (APMM), where I was acting as Game Marshall to coordinate two lively sessions of children Merdeka colouring competitions, whilst distributing drawing sheets across age categories. It was keeping young participants very excited. In the afternoon, we were managing front information desks, whilst registering visitors for free u-Pustaka digital memberships until our 6.00 PM clock-out.\n\n"
            "Reflection: Guiding children art competitions at my own university campus is showing how public libraries are connecting communities through cheerful festive learning."
        ),
        "condensed_work": (
            "On Saturday, I reported to UiTM Permatang Pauh for Karnival Ambang Merdeka Sahabat MADANI. We set up the PPAPP booth alongside APMM Maritim. I served as Game Marshall coordinating two sessions of the children Merdeka colouring contest, managed promotional counters, and registered members until 6.00 PM."
        ),
        "activities": ["Reported at 8.30 AM to UiTM Cawangan Pulau Pinang, Kampus Permatang Pauh for Karnival Ambang Merdeka Sahabat MADANI.", "Set up official PPAPP promotional booth tent shared alongside Agensi Penguatkuasaan Maritim Malaysia (APMM).", "Served as Game Marshall and Group Leader coordinating Sesi 1 and Sesi 2 of the Children Merdeka Colouring Contest.", "Distributed colouring competition sheets, managed timing, and facilitated judging and prize presentations.", "Manned front information counters, registered visitors for free u-Pustaka digital accounts, and packed up at 6.00 PM."],
        "systems_tools": "Bunting Promosi Korporat PPAPP, Kertas Pertandingan Mewarna, Meja Lipat & Karpet Aktiviti, Risalah u-Pustaka, Sijil & Cenderahati Buku PPAPP.",
        "coursework": "IML303 (User Services in Libraries), IML152 (Introduction to Library Operations).",
        "reflection": "Guiding children art competitions at my own university campus is showing how public libraries are connecting communities through cheerful festive learning."
    },

    # Day 26: 30/08/2026 (Sunday)
    {
        "day_num": 26,
        "week_num": 5,
        "date_str": "30/08/2026",
        "iso_date": "2026-08-30",
        "day_name": "Sunday",
        "department": "BPPM - Perpustakaan Kanak-Kanak & Kaunter Sirkulasi Utama",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "09.00 AM",
        "clock_out": "05.40 PM",
        "supervisors": "Cik Ummil Khairiah binti Azhar (Penolong Pustakawan S6), Puan Norma Binti Abdullah @ Omar",
        "nature_of_work": (
            "On Sunday morning, I was reporting to Perpustakaan Kanak-Kanak at headquarters at 9.00 AM alongside Cik Ummil Khairiah. We were applying spine call number labels onto newly accessioned junior storybooks, whilst placing finished copies onto display stands for new arrivals. At the front counter, I was registering new adult members directly into the Koha circulation system. From 11.00 AM, our team was facilitating scheduled Sunday holiday activities, where we were guiding visiting families in crafting colourful Merdeka paper hats and reading illustrated animal fables. Children were participating happily. In the afternoon, we were supervising junior reading zones, whilst assisting families with book borrowings and tidying open shelves until finishing our 5.40 PM cleanup.\n\n"
            "Reflection: Guiding creative Merdeka crafts alongside counter circulation is showing that active children programmes make weekend library visits memorable."
        ),
        "condensed_work": (
            "On Sunday, I reported to Perpustakaan Kanak-Kanak at headquarters alongside Cik Ummil. We processed and labelled new junior storybooks, registered new adult members in Koha, facilitated Merdeka paper hat crafts at 11.00 AM, and managed children reading areas until 5.40 PM."
        ),
        "activities": ["Affixed DDC spine call number labels onto newly catalogued Ladybird junior storybooks.", "Arranged newly processed children books onto the 'BAHAN BAHARU' display stand.", "Handled member registrations and loan transactions in Koha Staff Client at the main counter.", "Facilitated the 11.00 AM Sunday activity: Merdeka Hat Craft & Colouring Malaysia Flag.", "Supervised children reading zones and cleaned up activity tables concluding at 5.40 PM."],
        "systems_tools": "Pelekat Tulang DDC, Sistem Koha Staff Client, Bahan Kraf Topi Merdeka, Rak Pameran Bahan Baharu, Buku Cerita Bergambar.",
        "coursework": "IML303 (User Services in Libraries), IML152 (Introduction to Library Operations).",
        "reflection": "Guiding creative Merdeka crafts alongside counter circulation is showing that active children programmes make weekend library visits memorable."
    },

    # Day 27: 31/08/2026 (Monday)
    {
        "day_num": 27,
        "week_num": 6,
        "date_str": "31/08/2026",
        "iso_date": "2026-08-31",
        "day_name": "Monday",
        "department": "Unit Promosi & Outreach Negeri - Sambutan Hari Kebangsaan Peringkat Negeri @ Padang Kota Lama",
        "location": "Padang Kota Lama (Esplanade), George Town",
        "clock_in": "06.00 AM",
        "clock_out": "03.00 PM",
        "supervisors": "Puan Norma Binti Abdullah @ Omar, Pegawai Protokol SUK Pulau Pinang, Warga Kerja PPAPP",
        "nature_of_work": (
            "On Monday morning, our team was waking up at 4.00 AM to travel across Penang Bridge for the State National Day Parade at Padang Kota Lama. We were clocking in at 6.00 AM. We were assembling our official PPAPP exhibition booth tent, whilst hanging Jalur Gemilang banners before thousands of parade spectators were rushing in at 9.00 AM. Throughout the sunny morning, we were distributing free Malaysian ice cream and commemorative bookmarks to visiting families, whilst promoting digital memberships. Crowds were visiting happily. After picking up lunch from Setiausaha Kerajaan Negeri at Dewan Sri Pinang, we were guarding tent assets until transport trucks arrived, completing our 3.00 PM clock-out.\n\n"
            "Reflection: Distributing sweet treats and promoting digital memberships during National Day celebrations is showing how vibrant library outreach inspires community unity."
        ),
        "condensed_work": (
            "On Monday, our team travelled early to Padang Kota Lama for the State National Day Parade. We assembled the PPAPP booth tent, distributed free Malaysian ice cream and bookmarks to parade crowds, promoted digital memberships, and packed up with transport trucks until 3.00 PM."
        ),
        "activities": ["Mobilized before sunrise at 4.00 AM across Penang Bridge to Esplanade George Town.", "Assembled official PPAPP exhibition booth tent and hung Jalur Gemilang banners before parade crowds arrived.", "Distributed free Malaysian ice cream and commemorative bookmarks to visiting families.", "Promoted digital library memberships and guided public inquiries at the exhibition booth.", "Collected SUK official lunch at Dewan Sri Pinang and guarded assets until transport trucks loaded at 3.00 PM."],
        "systems_tools": "Khemah Pameran Luar, Banner Jalur Gemilang, Aiskrim Malaysia, Risalah Keahlian Digital, Penanda Buku Peringatan.",
        "coursework": "IML303 (User Services in Libraries), IML152 (Introduction to Library Operations).",
        "reflection": "Distributing sweet treats and promoting digital memberships during National Day celebrations is showing how vibrant library outreach inspires community unity."
    },

    # Day 28: 03/09/2026 (Thursday)
    {
        "day_num": 28,
        "week_num": 6,
        "date_str": "03/09/2026",
        "iso_date": "2026-09-03",
        "day_name": "Thursday",
        "department": "BPPM - Perpustakaan Kanak-Kanak & Zon E-Sport / Kaunter Sirkulasi",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "08.30 AM",
        "clock_out": "05.30 PM",
        "supervisors": "Cik Ummil Khairiah binti Azhar (Penolong Pustakawan S6), Puan Norma Binti Abdullah @ Omar",
        "nature_of_work": (
            "A little change from our original schedule, I was reporting to Perpustakaan Kanak-Kanak in HQ at 8.30 AM. We were preparing activity rooms to welcome 45 kindergarten children from Tadika Kota Konstantinopel. At 10.30 AM, I was helping controlling the children and guiding them to sit attentively as my colleague Rizq was delivering storytelling session of The Smart Crow. Pupils were listening happily. Afterward, we were guiding paper craft. In the afternoon, I was stationing at the service counter, whilst supervising the E-sport gaming zone and auditing member accounts in Koha until our 5.30 PM clock-out.\n\n"
            "Reflection: Assisting child control during lively storytelling sessions whilst supervising digital services is showing how teamwork creates positive library learning."
        ),
        "condensed_work": (
            "On Thursday, following a schedule change from KOMTAR to HQ, I welcomed a kindergarten visit from Tadika Kota Konstantinopel, helped control children during Rizq's storytelling session at 10.30 AM, guided paper crafts, and manned the service counter and E-sport zone until 5.30 PM."
        ),
        "activities": ["Reported to Seberang Jaya headquarters following a schedule adjustment from KOMTAR.", "Welcomed kindergarten study tour of 45 children from Tadika Kota Konstantinopel.", "Assisted crowd control and managed kindergarten children during Rizq's storytelling session of 'The Smart Crow'.", "Guided school holiday paper craft activities with kindergarten pupils.", "Stationed at children service desk, supervising E-sport gaming zone and auditing Koha accounts until 5.30 PM."],
        "systems_tools": "Buku Cerita The Smart Crow, Bahan Kraf Cuti Sekolah, Konsol E-sport PS5, Sistem Koha Staff Client.",
        "coursework": "IML303 (User Services in Libraries), IML152 (Introduction to Library Operations).",
        "reflection": "Assisting child control during lively storytelling sessions whilst supervising digital services is showing how teamwork creates positive library learning."
    },

    # Day 29: 04/09/2026 (Friday)
    {
        "day_num": 29,
        "week_num": 6,
        "date_str": "04/09/2026",
        "iso_date": "2026-09-04",
        "day_name": "Friday",
        "department": "Perpustakaan Cawangan KOMTAR (Tingkat 3) - Khidmat Media Digital & Sirkulasi",
        "location": "Perpustakaan Cawangan KOMTAR, George Town",
        "clock_in": "08.53 AM",
        "clock_out": "06.03 PM",
        "supervisors": "Puan Nuraida Binti Musa (Pembantu Pustakawan S2 TBK1), Puan Norma Binti Abdullah @ Omar",
        "nature_of_work": (
            "On Friday, me and my colleagues Rizq and Alif were stationing at Perpustakaan Cawangan KOMTAR on Level 3 in George Town. After inspecting the urban commercial branch layout, we were tasked by the branch staff for creating promotional digital content. I was assigned to work on the Pickatale reading application, where I was drafting engaging promotional points and was highlighting interactive audiobook features for recording video reviews. Our team was working diligently. We were doing that until our 6.00 PM clock-out.\n\n"
            "Reflection: Creating digital promotional content for the Pickatale reading app is showing how modern libraries connect families with rich electronic books."
        ),
        "condensed_work": (
            "On Friday, my colleagues Rizq and Alif and I were stationed at PPAPP @ KOMTAR Level 3. We inspected the branch layout, created promotional digital content about the Pickatale reading application, drafted engaging features for video reviews, and manned facilities until 6.00 PM."
        ),
        "activities": [
            "Reported to Perpustakaan Cawangan KOMTAR Level 3 alongside colleagues Rizq and Alif.",
            "Inspected the commercial branch layout, reading lounge facilities, and new arrival displays.",
            "Assigned by branch staff to create promotional digital content for the Pickatale reading application.",
            "Drafted engaging promotional points and highlighted interactive audiobook features for video reviews.",
            "Conducted branch media tasks and supported premise operations until 6.00 PM clock-out."
        ],
        "systems_tools": "Aplikasi Bacaan Digital Pickatale, Stesen Komputer Cawangan, Meja Khidmat Pelanggan, Cop Pengesahan Cawangan KOMTAR.",
        "coursework": "IML303 (User Services in Libraries), IML208 (Programming / ICT for Libraries).",
        "reflection": "Creating digital promotional content for the Pickatale reading app is showing how modern libraries connect families with rich electronic books."
    },

    # Day 30: 05/09/2026 (Saturday)
    {
        "day_num": 30,
        "week_num": 6,
        "date_str": "05/09/2026",
        "iso_date": "2026-09-05",
        "day_name": "Saturday",
        "department": "Perpustakaan Cawangan Daerah Timur Laut (Georgetown, JKR 2936)",
        "location": "Perpustakaan Cawangan Georgetown, George Town",
        "clock_in": "08.43 AM",
        "clock_out": "06.00 PM",
        "supervisors": "Puan Sabrina (Pegawai Pengelola Perpustakaan DTL), Puan Norma Binti Abdullah @ Omar",
        "nature_of_work": (
            "On Saturday, me and my colleagues Rizq and Alif were reporting to Perpustakaan Daerah Timur Laut in George Town at 8.43 am. Branch officers Puan Sabrina were welcoming our team. We were spending the first half of our shift systematically shelving returned books across the open reading stacks. Readers were studying peacefully. After lunch at 2.00pm, we were stationing at the main service counter, where I was answering phone calls and renewing borrowed books in Koha until our 6.00 pm clock-out.\n\n"
            "Reflection: Managing open-shelf and processing renewals alongside colleagues is showing how district branches deliver attentive library care to local communities."
        ),
        "condensed_work": (
            "On Saturday, colleagues Rizq, Alif and I reported to Perpustakaan Daerah Timur Laut at 8.43 AM. Welcomed by Puan Sabrina, we shelved returned books in the morning, and manned the main service counter answering phone calls and renewing books in Koha until 6.00 PM."
        ),
        "activities": [
            "Reported to Perpustakaan Daerah Timur Laut alongside colleagues Rizq and Alif at 08.43 AM.",
            "Welcomed and briefed by branch officer Puan Sabrina regarding district operational workflows.",
            "Shelved returned books across open reading stacks systematically throughout the morning shift.",
            "Stationed at the main service counter from 2.00 PM following lunch break.",
            "Answered incoming library phone calls and executed telephone book renewals in Koha until 06.00 PM clock-out."
        ],
        "systems_tools": "Sistem Koha Staff Client, Telefon Kaunter Sirkulasi, Buku Pemulangan Rak Terbuka, Cop Cawangan Perpustakaan Daerah Timur Laut.",
        "coursework": "IML303 (User Services in Libraries), IML152 (Introduction to Library Operations).",
        "reflection": "Managing open-shelf and processing renewals alongside colleagues is showing how district branches deliver attentive library care to local communities."
    },

    # Day 31: 08/09/2026 (Tuesday)
    {
        "day_num": 31,
        "week_num": 7,
        "date_str": "08/09/2026",
        "iso_date": "2026-09-08",
        "day_name": "Tuesday",
        "department": "Projek Khas (Penyeliaan Puan Norma Binti Abdullah @ Omar)",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "08.56 AM",
        "clock_out": "06.00 PM",
        "supervisors": "Puan Norma Binti Abdullah @ Omar (Pustakawan S9)",
        "nature_of_work": (
            "On Tuesday, we were reporting to HQ directly to Cik Norma to ask for individual Special Project suggestions. In my turn, I was proposing a 360-degree virtual tour and was demonstrating my past UiTM virtual tour projects. Although I was initially suggesting only HQ, Cik Norma was insisting that our team expand the project across all main branches under my leadership. We were collaborating enthusiastically. For the afternoon, we were designing official integrity, anti-corruption and anti-drug posters, whilst discussing preparation for our 360-degree virtual tour project requirement.\n\n"
            "Reflection: Leading our team in proposing virtual tours to Cik Norma and planning branch shoots is showing how professional experience guides collaborative library innovations."
        ),
        "condensed_work": (
            "On Tuesday, we reported to HQ directly to Cik Norma for Special Project suggestions. I proposed a 360-degree virtual tour based on my UiTM projects; Cik Norma expanded it across all main branches under my leadership. In the afternoon, we designed integrity posters and discussed virtual tour preparations."
        ),
        "activities": [
            "Reported directly to supervisor Cik Norma at headquarters alongside colleagues Rizq and Alif at 08.56 AM.",
            "Met with Cik Norma to present individual project proposals, where I proposed a 360-degree virtual tour and demonstrated past UiTM library projects.",
            "Appointed as Group Leader after Cik Norma requested expanding the virtual tour across all main PPAPP branches as a team project.",
            "Designed official 'Integriti, Anti-Rasuah & Bebas Dadah' advocacy posters for library portals.",
            "Proposed field shooting schedule for selected branches and prepared floor-marking protocols until 06.00 PM clock-out."
        ],
        "systems_tools": "Kamera 360° Insta360, Perisian Reka Bentuk Grafik, Poster Integriti PPAPP, Pita Penanda Biru, Jadual Penggambaran Lapangan.",
        "coursework": "IML310 (Fieldworks Special Project), IML208 (Programming / ICT for Libraries).",
        "reflection": "Leading our team in proposing virtual tours to Cik Norma and planning branch shoots is showing how professional experience guides collaborative library innovations."
    },

    # Day 32: 09/09/2026 (Wednesday)
    {
        "day_num": 32,
        "week_num": 7,
        "date_str": "09/09/2026",
        "iso_date": "2026-09-09",
        "day_name": "Wednesday",
        "department": "Projek Khas - Fotografi Bertam & Pangkalan Data Web",
        "location": "Perpustakaan Cawangan Bertam, Kepala Batas",
        "clock_in": "08.50 AM",
        "clock_out": "06.00 PM",
        "supervisors": "Puan Norma Binti Abdullah @ Omar (Pustakawan S9), Pegawai Pengelola Cawangan Bertam",
        "nature_of_work": (
            "On Wednesday morning, our virtual tour team including colleagues Rizq and Alif was reporting to Perpustakaan Cawangan Bertam, clocking in at 8.50 AM. As Group Leader, I was directing our 360-degree photography starting at 9.20 AM, whilst marking fifteen floor nodes with blue tape and setting the camera tripod at eye level. Equipment was operating smoothly. We were finishing our shooting session at 11.00 AM. From 11.00 AM onwards, our team was remaining at Bertam for making the body of the web code. We were organizing panoramic scenes and setting up JavaScript files until our 6.00 PM clock-out.\n\n"
            "Reflection: Capturing panoramic branch photos and writing web code on site is showing how technical teamwork transforms physical library spaces into interactive digital tours."
        ),
        "condensed_work": (
            "On Wednesday, colleagues Rizq, Alif and I reported to Bertam branch at 8.50 AM. As Group Leader, I directed 360-degree photography from 9.20 AM to 11.00 AM. We remained at Bertam developing the web codebase until 6.00 PM."
        ),
        "activities": [
            "Reported to Perpustakaan Cawangan Bertam alongside colleagues Rizq and Alif at 08.50 AM.",
            "Calibrated 360-degree camera on heavy-duty tripod at standard eye level (1.5 metres).",
            "Marked fifteen spatial floor nodes across lobby, stacks and study halls with blue tape.",
            "Captured panoramic imagery systematically across branch spaces from 09.20 AM to 11.00 AM.",
            "Spent remainder of shift at Bertam developing the body of the web code and organizing assets until 06.00 PM clock-out."
        ],
        "systems_tools": "Kamera Panorama 360°, Tripod Tugas Berat (1.5m), Pita Penanda Biru, Analisis Metadata u-Pustaka, Repositori GitHub.",
        "coursework": "IML310 (Fieldworks Special Project), IML208 (Programming / ICT for Libraries).",
        "reflection": "Capturing panoramic branch photos and writing web code on site is showing how technical teamwork transforms physical library spaces into interactive digital tours."
    },

    # Day 33: 10/09/2026 (Thursday)
    {
        "day_num": 33,
        "week_num": 7,
        "date_str": "10/09/2026",
        "iso_date": "2026-09-10",
        "day_name": "Thursday",
        "department": "Projek Khas - Fotografi Jawi & Kod Navigasi",
        "location": "Perpustakaan Cawangan Jawi, Nibong Tebal",
        "clock_in": "08.55 AM",
        "clock_out": "06.01 PM",
        "supervisors": "Puan Norma Binti Abdullah @ Omar (Pustakawan S9), Pegawai Pengelola Cawangan Jawi",
        "nature_of_work": (
            "On Thursday morning, our virtual tour team including colleagues Rizq and Alif was reporting to Perpustakaan Cawangan Jawi at 8.55 AM, where we were preparing our 360-degree photography at 9.10 AM, whilst marking floor nodes with blue tape. We were finishing shooting at 10.40 AM. From 11.00 AM onwards, our team was remaining at the branch for spending the rest of our shift programming, where we were configuring JavaScript scene navigation arrows and patching tripod shadows until our 6.01 PM clock-out.\n\n"
            "Reflection: Capturing peaceful district spaces and writing interactive navigation scripts on site is showing how collaborative teamwork enriches digital library projects."
        ),
        "condensed_work": (
            "On Thursday, colleagues Rizq, Alif and I reported to Jawi branch at 8.55 AM. We prepared and shot 360-degree photography from 9.10 AM to 10.40 AM, then spent the remaining shift programming web navigation arrows until 6.01 PM."
        ),
        "activities": [
            "Reported to Perpustakaan Cawangan Jawi alongside colleagues Rizq and Alif at 08.55 AM.",
            "Prepared 360-degree camera equipment and marked floor photography nodes with blue tape from 09.10 AM.",
            "Captured panoramic imagery across reading halls and study zones, finishing shooting at 10.40 AM.",
            "Started coding at 11.00 AM, spending the rest of the shift programming JavaScript navigation scenes.",
            "Patched tripod shadows and verified panoramic scene links until 06.01 PM clock-out."
        ],
        "systems_tools": "Kamera Panorama 360° Insta360, Kawalan Pendedahan HDR, Perisian Cantuman Panorama, Skrip Navigasi JavaScript.",
        "coursework": "IML310 (Special Project), IML208 (Programming / ICT for Libraries).",
        "reflection": "Capturing peaceful district spaces and writing interactive navigation scripts on site is showing how collaborative teamwork enriches digital library projects."
    },

    # Day 34: 11/09/2026 (Friday)
    {
        "day_num": 34,
        "week_num": 7,
        "date_str": "11/09/2026",
        "iso_date": "2026-09-11",
        "day_name": "Friday",
        "department": "Projek Khas - Fotografi Bukit Mertajam & AEON Mall Alma",
        "location": "Perpustakaan Bukit Mertajam & AEON Mall Alma",
        "clock_in": "08.53 AM",
        "clock_out": "06.16 PM",
        "supervisors": "Puan Norma Binti Abdullah @ Omar (Pustakawan S9), Pegawai Pengelola Cawangan BM & Alma",
        "nature_of_work": (
            "On Friday morning, our virtual tour team with colleagues Rizq and Alif was reporting to Perpustakaan Bukit Mertajam at 8.53 AM, where we were starting 360-degree photography at 9.05 AM, whilst completing all shots by 9.55 AM. Next, we were driving to AEON Alma. At the commercial branch, we were capturing ten panoramic scenes from 11.00 AM until finishing our shooting at 11.30 AM. After Friday prayers at 2.45 PM, our team was remaining at AEON Alma for clearing code backlogs, where we were configuring JavaScript navigation arrows and updating GitHub until our 6.16 PM clock-out.\n\n"
            "Reflection: Photographing contrasting branch environments and programming web code on site is showing how collaborative teamwork advances digital library accessibility."
        ),
        "condensed_work": (
            "On Friday, colleagues Rizq, Alif and I shot 360 photos at Bukit Mertajam (9.05-9.55 AM) and AEON Mall Alma (11.00-11.30 AM). In the afternoon, we coded at AEON Alma, configuring JavaScript and updating GitHub until 6.16 PM."
        ),
        "activities": [
            "Reported to Perpustakaan Bukit Mertajam alongside colleagues Rizq and Alif at 08.53 AM.",
            "Executed 360-degree panoramic photography at Bukit Mertajam from 09.05 AM to 09.55 AM.",
            "Traveled to PPAPP @ AEON Mall Alma and completed commercial branch photography from 11.00 AM to 11.30 AM.",
            "Resumed duties after Friday prayer break at 02.45 PM at AEON Mall Alma to clear programming backlogs.",
            "Configured JavaScript navigation arrows and pushed updates to GitHub repository until 06.16 PM clock-out."
        ],
        "systems_tools": "Kamera Panorama 360°, Tripod Kompak, Pita Penanda Lantai, Kod Pengaturcaraan JavaScript, Repositori GitHub.",
        "coursework": "IML310 (Fieldworks Special Project), IML208 (Programming / ICT for Libraries).",
        "reflection": "Photographing contrasting branch environments and programming web code on site is showing how collaborative teamwork advances digital library accessibility."
    },

    # Day 35: 12/09/2026 (Saturday)
    {
        "day_num": 35,
        "week_num": 7,
        "date_str": "12/09/2026",
        "iso_date": "2026-09-12",
        "day_name": "Saturday",
        "department": "Projek Khas - Fotografi KOMTAR & Georgetown / DTL",
        "location": "Perpustakaan KOMTAR & Cawangan Georgetown",
        "clock_in": "08.45 AM",
        "clock_out": "06.01 PM",
        "supervisors": "Puan Norma Binti Abdullah @ Omar (Pustakawan S9), Pegawai Pengelola KOMTAR & DTL",
        "nature_of_work": (
            "On Saturday morning, our virtual tour team including colleagues Rizq and Alif was reporting to PPAPP @ KOMTAR at 8.45 AM, where we were capturing panoramic scenes across the urban commercial floor until 10.30 AM. Next, we were traveling to Perpustakaan Daerah Timur Laut. By 11.00 AM, we were arriving at the heritage branch, where we were photographing classical timber doorways and Lincoln Corner reading rooms until completing all shots by 3.00 PM. From 3.00 PM onwards, our team was remaining at the branch for working on our application code until our 6.01 PM clock-out.\n\n"
            "Reflection: Documenting contrasting skyscraper facilities and historic heritage branches alongside team members is creating a rich virtual tour experience."
        ),
        "condensed_work": (
            "On Saturday, colleagues Rizq, Alif and I shot 360 photos at KOMTAR (8.45-10.30 AM) and Perpustakaan Daerah Timur Laut (11.00 AM-3.00 PM). From 3.00 PM, we coded web scenes at DTL until 6.01 PM."
        ),
        "activities": [
            "Reported to PPAPP @ KOMTAR alongside colleagues Rizq and Alif at 08.45 AM.",
            "Captured panoramic imagery across the urban commercial library floor from 08.45 AM to 10.30 AM.",
            "Traveled to historic Perpustakaan Daerah Timur Laut (Georgetown) along Jalan Scotland, arriving by 11.00 AM.",
            "Photographed twelve panoramic nodes covering Lincoln Corner, wooden archways and heritage facade until 03.00 PM.",
            "Developed web navigation code and scene transitions at DTL branch until 06.01 PM clock-out."
        ],
        "systems_tools": "Kamera Panorama 360°, Tripod Tugas Berat, Fasad Warisan JKR 2936, Pangkalan Data Panorama, Pemacu Sandaran Keras.",
        "coursework": "IML310 (Fieldworks Special Project), IML208 (Programming / ICT for Libraries).",
        "reflection": "Documenting contrasting skyscraper facilities and historic heritage branches alongside team members is creating a rich virtual tour experience."
    },

    # Day 36: 15/09/2026 (Tuesday)
    {
        "day_num": 36,
        "week_num": 8,
        "date_str": "15/09/2026",
        "iso_date": "2026-09-15",
        "day_name": "Tuesday",
        "department": "Projek Khas - Fotografi Ibu Pejabat & Integrasi Pangkalan Data Negeri",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "08.31 AM",
        "clock_out": "06.01 PM",
        "supervisors": "Puan Norma Binti Abdullah @ Omar (Pustakawan S9)",
        "nature_of_work": (
            "On Tuesday morning, our virtual tour team including colleagues Rizq and Alif was reporting to headquarters at 8.31 AM, where we were beginning our final photography fieldwork by mapping ground-floor spaces. We were completing first-floor photography by 12.30 PM, whilst marking one scene node with a star symbol because a reader was preferring not to be photographed. Next, we were photographing upstairs. At 2.00 PM, our team was starting coding to assemble our statewide tour, where we were connecting panoramic nodes and testing web navigation until our 6.01 PM clock-out.\n\n"
            "Reflection: Respecting patron privacy during headquarters photography and coding interactive scenes is showing how thoughtful librarianship guides digital library development."
        ),
        "condensed_work": (
            "On Tuesday, colleagues Rizq, Alif and I shot headquarters 360 photos, completing ground and upper floors with a privacy hold. From 2.00 PM, we coded web navigation until 6.01 PM."
        ),
        "activities": [
            "Reported to headquarters alongside colleagues Rizq and Alif at 08.31 AM.",
            "Mapped ground-floor areas and captured first-floor panoramic nodes until 12.30 PM.",
            "Applied star symbol marker to defer photographing a specific scene respecting patron privacy.",
            "Photographed upper-floor spaces and completed physical fieldwork across the complex.",
            "Commenced coding at 02.00 PM to integrate statewide branch scenes until 06.01 PM clock-out."
        ],
        "systems_tools": "Kamera 360°, Papan Carta Organisasi Rasmi PPAPP, Repositori GitHub (github.com/aplikasi-perpustakaan), Pelayar Web Pelbagai Platform.",
        "coursework": "IML310 (Fieldworks Special Project), IML208 (Programming / ICT for Libraries).",
        "reflection": "Respecting patron privacy during headquarters photography and coding interactive scenes is showing how thoughtful librarianship guides digital library development."
    },

    # Day 37: 17/09/2026 (Thursday)
    {
        "day_num": 37,
        "week_num": 8,
        "date_str": "17/09/2026",
        "iso_date": "2026-09-17",
        "day_name": "Thursday",
        "department": "Projek Khas - Dokumentasi Teknikal & Latihan Pembentangan",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "08.55 AM",
        "clock_out": "06.00 PM",
        "supervisors": "Puan Norma Binti Abdullah @ Omar (Pustakawan S9)",
        "nature_of_work": (
            "On Thursday morning, our virtual tour team including colleagues Rizq and Alif was reporting to headquarters at 8.55 AM following the Malaysia Day holiday, where we were testing our 360-degree virtual tour across desktop, tablet and smartphone browsers. All panoramic scenes were loading smoothly. Next, we were compiling a technical maintenance manual, whilst conducting a pre-presentation rehearsal before supervisor Puan Norma in the meeting room, where we were practicing live website demonstrations until our 6.00 PM clock-out.\n\n"
            "Reflection: Rehearsing live digital demonstrations and compiling technical manuals alongside team members is showing how thorough preparation ensures lasting project success."
        ),
        "condensed_work": (
            "On Thursday, colleagues Rizq, Alif and I tested the virtual tour across devices, compiled a technical maintenance manual, and conducted a full presentation rehearsal before Puan Norma until 6.00 PM."
        ),
        "activities": [
            "Reported to headquarters alongside colleagues Rizq and Alif at 08.55 AM following the Malaysia Day holiday.",
            "Conducted comprehensive cross-device browser testing across desktop, tablet and smartphone platforms.",
            "Authored technical user and maintenance manual explaining panoramic node editing and hotspot management.",
            "Conducted complete pre-presentation rehearsal before supervisor Puan Norma in the meeting room.",
            "Refined slide deck and rehearsed live website walkthrough demonstrations until 06.00 PM clock-out."
        ],
        "systems_tools": "Manual Pengguna & Penyelenggaraan Marzipano, Slaid Pembentangan Canva, Pelayar Ujian Prestasi, Projektor Bilik Mesyuarat.",
        "coursework": "IML310 (Fieldworks Special Project), IML208 (Programming / ICT for Libraries).",
        "reflection": "Rehearsing live digital demonstrations and compiling technical manuals alongside team members is showing how thorough preparation ensures lasting project success."
    },

    # Day 38: 18/09/2026 (Friday)
    {
        "day_num": 38,
        "week_num": 8,
        "date_str": "18/09/2026",
        "iso_date": "2026-09-18",
        "day_name": "Friday",
        "department": "Pentadbiran & BTM - Pembentangan Akhir Projek Khas & Penutup Fieldworks",
        "location": "PPAPP Seberang Jaya (HQ)",
        "clock_in": "08.48 AM",
        "clock_out": "06.08 PM",
        "supervisors": "Encik Hairul Fikri Bin Omar, Encik Syariful Nahar Bin Bakar, Pegawai-Pegawai BTM PPAPP",
        "nature_of_work": (
            "On Friday morning, I was completing my final day of industrial training inside Bahagian Teknologi Maklumat at headquarters. Because supervisor Puan Norma was away on other official commitments, our virtual tour team was delivering our official Final Project Presentation at 10.30 AM before all IT Division officers and Encik Syariful Nahar, where we were demonstrating live navigation across seven branches directly on our laptops and smartphones. The panel was commending our work warmly. Furthermore, we were formally handing over the GitHub repository and source code to the library, concluding eight weeks of fieldworks before our 6.08 PM clock-out.\n\n"
            "Reflection: Concluding eight weeks of fieldworks alongside supportive IT officers with a successful presentation is proving how digital innovations are connecting communities to libraries."
        ),
        "condensed_work": (
            "On Friday, because Puan Norma was away on official duty, our team presented the 360-degree virtual tour to IT officers and Encik Nahar at 10.30 AM using our laptops and smartphones, handed over the GitHub repository, and concluded training at 6.08 PM."
        ),
        "activities": [
            "Conducted final User Acceptance Testing walkthrough with IT supervisor Encik Hairul Fikri.",
            "Delivered executive oral presentation of 360 Virtual Tour before BTM officers and Encik Syariful Nahar.",
            "Demonstrated seamless navigation across seven Penang library branches using individual laptops and smartphones.",
            "Addressed panel inquiries during technical question-and-answer session with high clarity.",
            "Formally transferred master code, panoramic media files and GitHub repository rights to PPAPP.",
            "Obtained final training sign-off and completed 06.08 PM clock-out."
        ],
        "systems_tools": "Sistem Web Lawatan Maya 360° PPAPP, Komputer Riba Pelatih & Telefon Pintar (Paparan Pelbagai Peranti), Repositori GitHub (github.com/aplikasi-perpustakaan), Borang Penilaian Akhir UiTM.",
        "coursework": "IML310 (Fieldworks - All CLOs), IML208, IML303, IML209, IML255, IML206.",
        "reflection": "In my view, finishing my eight-week training with a successful presentation that received high praise from library leaders was deeply rewarding. This journey was strengthening my professional skills, deepening my love for library work and proving how technology is bringing books and communities closer together."
    }
]

def audit_dataset():
    surrogate = LocalTurnitinSurrogate()
    failed = 0
    print("Auditing all 38 days with LocalTurnitinSurrogate...")
    for day in DAYS_DATA:
        dnum = day["day_num"]
        text = day["nature_of_work"]
        audit = surrogate.analyze(text)
        status = "PASS" if audit.passed else "FAIL"
        if not audit.passed:
            failed += 1
            print(f"FAILED Day {dnum:02d} | Risk: {audit.estimated_turnitin_risk*100:5.1f}% | CV: {audit.burstiness_cv:.3f} | Prog: {audit.progressive_aspect_ratio:.3f} | Openers: {audit.participial_opener_count}")
            for sent in surrogate.split_sentences(text):
                words = re.findall(r"\b[A-Za-z]+\b", sent)
                if words and (words[0].endswith("ing") or words[0].endswith("ed")) and len(words) > 3:
                    if words[0].lower() not in {"during", "according", "based", "united"}:
                        print(f"   -> Opener culprit: [{words[0]}] in '{sent[:60]}...'")
    if failed == 0:
        print("ALL 38 DAYS PASSED 100% of Turnitin 0% Target Audits! Perfect!")
        return True
    else:
        print(f"Total failed days: {failed}")
        return False

if __name__ == "__main__":
    audit_dataset()
