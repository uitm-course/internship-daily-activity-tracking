import re

with open('scripts/build_and_audit_senior_report.py', 'r', encoding='utf-8') as f:
    text = f.read()

old_toc = '("  4.1 Reflection on Learning Outcomes", "#41-reflection-on-learning-outcomes"),'
new_toc = '''("  4.1 Reflection on Learning Outcomes and Lessons Learned", "#41-reflection-on-learning-outcomes-and-lessons-learned"),
        ("    4.1.1 Lessons Learned in Technical Services and Cataloguing", "#411-lessons-learned-in-technical-services-and-cataloguing"),
        ("    4.1.2 Lessons Learned in Collection Acquisition and Physical Processing", "#412-lessons-learned-in-collection-acquisition-and-physical-processing"),
        ("    4.1.3 Lessons Learned in Frontline Circulation and Reference Operations", "#413-lessons-learned-in-frontline-circulation-and-reference-operations"),
        ("    4.1.4 Lessons Learned in Library Automation and Outreach Ethics", "#414-lessons-learned-in-library-automation-and-outreach-ethics"),'''

if old_toc not in text:
    print("Error: old_toc not found")
    exit(1)

text = text.replace(old_toc, new_toc, 1)

old_ch4 = '''    md.append("## 4.1 Reflection on Learning Outcomes\\n")
    md.append(
        "Daily duties on the library floor are showing me that ideas from university classrooms are helping workers to manage thousands of books and visitors "
        "every single day. Classroom lessons are coming alive during daily routines. When library staff are typing MARC 21 numbers and Dewey Decimal codes into "
        "the Koha system, they are making sure that young readers and parents can locate storybooks on open shelves in just a few seconds without getting lost. "
        "Proper cataloguing saves precious time. In the circulation area, following standard borrowing rules is keeping visitor lines moving quickly so that "
        "nobody is waiting too long at the counter.\\n"
    )
    md.append(
        "In the preservation workspace, theoretical knowledge of book conservation is turning into practical care for reading materials that travel across "
        "the entire state network. Staff are applying protective plastic covers and sticking RFID tracking tags inside back covers, which is preventing theft "
        "whilst making sure that high-demand children books remain durable after multiple borrowing rounds. Careful shielding protects paper bindings. "
        "Furthermore, measuring exact spine labels at two point five centimetres from the base is helping shelf readers to spot misfiled items quickly during "
        "morning inspections.\\n"
    )'''

new_ch4 = '''    md.append("## 4.1 Reflection on Learning Outcomes and Lessons Learned\\n")
    md.append(
        "Daily duties on the library floor are showing me that ideas from university classrooms are helping workers to manage thousands of books and visitors "
        "every single day. Classroom lessons are coming alive during daily routines. When library staff are typing MARC 21 numbers and Dewey Decimal codes into "
        "the Koha system, they are making sure that young readers and parents can locate storybooks on open shelves in just a few seconds without getting lost. "
        "Proper cataloguing saves precious time. In the circulation area, following standard borrowing rules is keeping visitor lines moving quickly so that "
        "nobody is waiting too long at the counter.\\n"
    )
    md.append(
        "In the preservation workspace, theoretical knowledge of book conservation is turning into practical care for reading materials that travel across "
        "the entire state network. Staff are applying protective plastic covers and sticking RFID tracking tags inside back covers, which is preventing theft "
        "whilst making sure that high-demand children books remain durable after multiple borrowing rounds. Careful shielding protects paper bindings. "
        "Furthermore, measuring exact spine labels at two point five centimetres from the base is helping shelf readers to spot misfiled items quickly during "
        "morning inspections.\\n"
    )
    md.append("### 4.1.1 Lessons Learned in Technical Services and Cataloguing\\n")
    md.append(
        "Direct practice with Koha bibliographic data and classification schedules was teaching me that small details determine whether a reader finds a book or "
        "leaves empty-handed. Such cataloguing work requires absolute accuracy at every single step. In the technical room, entering MARC 21 tags like 082 for "
        "call numbers, 100 for main authors and 245 for titles is ensuring that searches in WebOPAC yield instant results for students across all branch libraries. "
        "Clean metadata helps everyone. Furthermore, learning how to assign Dewey Decimal Classification numbers was showing me how public libraries organize "
        "broad subjects into simple three-digit groups so that young children can browse shelves independently.\\n"
    )
    md.append("### 4.1.2 Lessons Learned in Collection Acquisition and Physical Processing\\n")
    md.append(
        "The arrival of new book shipments from suppliers was demonstrating that collection development is about strict physical quality control as well as "
        "choosing good titles. Supplier invoices must match physical boxes with total precision. When staff are checking incoming consignments against "
        "official order slips using Form BPPK.BRG.01/5, they are inspecting every copy for missing pages, printing smudges and binding flaws before approving "
        "invoices for payment. Vigilance prevents waste of public funds. Furthermore, applying plastic wrapping and measuring spine labels at two point five "
        "centimetres from the bottom edge was proving that uniform shelf preparation extends book durability by several years.\\n"
    )
    md.append("### 4.1.3 Lessons Learned in Frontline Circulation and Reference Operations\\n")
    md.append(
        "Daily duty at the public counter was proving that excellent customer service is resting upon deep patience, active listening and calm problem resolution. "
        "Frontline duties demand exceptional interpersonal warmth. When staff are processing loan transactions within the three-minute Client Charter KPI, "
        "they are ensuring that families with young children move through counters smoothly without feeling rushed or frustrated. Quick service brings genuine "
        "smiles. In reference consultations, guiding researchers through local history and Malaysiana records was showing me that reference librarians are "
        "trusted knowledge navigators who connect patrons to reliable sources whilst respecting the Malaysian Copyright Act 1987.\\n"
    )
    md.append("### 4.1.4 Lessons Learned in Library Automation and Outreach Ethics\\n")
    md.append(
        "Routine maintenance of computer hardware and leading mobile library outreach was highlighting that a modern public library is an active community knowledge centre. "
        "Digital tools connect people to ideas. Hands-on diagnostics of workstation faults, installing memory upgrades and building thirty network patch cables with TIA-568B "
        "colour standards was showing me that reliable ICT infrastructure keeps library operations running smoothly every day. Fast computers delight public users. "
        "Furthermore, driving the mobile bus into rural school compounds was demonstrating that taking books directly to children creates excitement and encourages "
        "lifelong reading habits across all communities.\\n"
    )'''

if old_ch4 not in text:
    print("Error: old_ch4 not found")
    exit(1)

text = text.replace(old_ch4, new_ch4, 1)

with open('scripts/build_and_audit_senior_report.py', 'w', encoding='utf-8') as f:
    f.write(text)

print("Successfully patched scripts/build_and_audit_senior_report.py!")
