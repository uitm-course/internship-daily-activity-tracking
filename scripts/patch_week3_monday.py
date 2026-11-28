from pathlib import Path

p = Path('scripts/build_and_audit_senior_report.py')
text = p.read_text(encoding='utf-8')

old_s323 = '''# 3.2.3 Week 3
    md.append("### 3.2.3 Week 3: Bahagian Perkhidmatan Perpustakaan dan Maklumat - Unit Sirkulasi & Rujukan (10 – 15 August 2026)\\n")
    md.append(
        "In Week 3, I was serving at the front customer service desk on Level 1 of Seberang Jaya library under the friendly guidance of Assistant Librarian "
        "Cik Ummil Khairiah binti Azhar and Encik Yusri. Counter duty was giving me direct interaction with daily library visitors. I was keying patron ID "
        "numbers into Koha and scanning book barcodes using laser scanners to check out and return books within the 3-minute Client Charter KPI. "
        "Each borrower is taking up to 5 books for three weeks. Front counter service was exciting.\\n"
    )
    md.append(
        "On Tuesday, I was registering new library members within 10 minutes and clearing the exterior 24-hour return chute every morning at 9.30 AM before "
        "the main doors opened. The morning chute clearance was requiring us to inspect returned books and discharge them in Koha. On Wednesday, I was collaborating with "
        "Unit Promosi in curating attractive new arrival displays on wooden racks and preparing materials for school visits. On Thursday, I was working with "
        "Encik Hairul Fikri bin Omar in BTM on building a prototype for the 'Luna Dashboard', testing real-time graphs for circulation statistics. "
        "On Friday, with Pembantu Perpustakaan Puan Sabariah binti Ayub, I was attending to reference inquiries and collecting overdue fine payments in Koha. "
        "On Saturday, 15 August 2026, I was completing a full weekend duty shift managing heavy family crowds and guiding children during library storytelling. "
        "Weekend shifts were vibrant.\\n"
    )
    md.append("![Figure 9: Koha ILS Self-Checkout Terminals and Patron Service Advisory Desk](../media/report-figures/koha-self-checkout-kiosk.jpg)\\n")
    md.append("*Figure 9: Koha ILS Self-Checkout Terminals and Patron Service Advisory Desk*\\n")
    md.append("#### What I Have Learned from This Activity\\n")
    md.append(
        "During frontline circulation counter shifts and patron registrations, I was discovering that courteous customer service is creating a welcoming atmosphere "
        "for families, where clear explanations are helping new members feel confident when borrowing books. Friendly assistance reassures young readers. "
        "By clearing the exterior book chute and handling reference inquiries patiently, I was developing strong active listening habits, whilst testing the Luna "
        "Dashboard prototype demonstrated how live circulation figures help supervisors make better daily planning decisions. Patient service builds community trust.\\n"
    )'''

new_s323 = '''# 3.2.3 Week 3
    md.append("### 3.2.3 Week 3: Bahagian Perkhidmatan Perpustakaan dan Maklumat - Unit Sirkulasi & Rujukan (10 – 15 August 2026)\\n")
    md.append(
        "On Monday, 10 August 2026, I was beginning my third week of attachment inside Unit Sirkulasi under Assistant Librarian Cik Ummil Khairiah binti Azhar "
        "and Encik Yusri. Every Monday, PPAPP Headquarters is remaining officially closed to the general public. Weekly closures allow uninterrupted collection work. "
        "Because no public visitors were entering the building, our entire circulation team was directing complete attention towards physical collection maintenance "
        "across open reading halls. Under the guidance of Cik Ummil Khairiah, I was conducting intensive shelf-reading across four large double-sided book racks in "
        "Dewey Decimal Classification Class 600 for Applied Sciences. I was checking call numbers from 600 to 690, straightening metal bookends, relocating misplaced books "
        "and repairing worn spine labels so that items are neat before visitors return on Tuesday. In addition, we were using this quiet closed-day period for practicing "
        "borrower checkout routines inside the Koha circulation module, searching patron records by identity card numbers and testing barcode scanners. "
        "Practical simulations built strong confidence.\\n"
    )
    md.append(
        "On Tuesday, when the library was reopening to the public, I was taking up frontline customer service duties at the main borrowing desk on Level 1. "
        "Public service brought energetic daily interactions. I was keying patron identity numbers into Koha and scanning book barcodes using laser scanners to check "
        "out and return books within the 3-minute Client Charter KPI, where each member is borrowing up to five books for three weeks. On Wednesday, I was registering "
        "new library members within ten minutes and clearing the exterior 24-hour return chute every morning at 9.30 AM before main entrance doors opened. Furthermore, "
        "I was collaborating with Unit Promosi in curating attractive new arrival displays on wooden racks and preparing reading materials for school visits. "
        "On Thursday, I was working with Encik Hairul Fikri bin Omar in BTM on building a prototype for the Luna Dashboard, testing real-time graphs for circulation "
        "statistics. On Friday, with Pembantu Perpustakaan Puan Sabariah binti Ayub, I was attending to reference inquiries and collecting overdue fine payments in Koha. "
        "On Saturday, 15 August 2026, I was completing a full weekend duty shift managing heavy family crowds and guiding children during library storytelling. "
        "Weekend shifts were delightful.\\n"
    )
    md.append("![Figure 9: Koha ILS Self-Checkout Terminals and Patron Service Advisory Desk](../media/report-figures/koha-self-checkout-kiosk.jpg)\\n")
    md.append("*Figure 9: Koha ILS Self-Checkout Terminals and Patron Service Advisory Desk*\\n")
    md.append("#### What I Have Learned from This Activity\\n")
    md.append(
        "Through conducting systematic shelf-reading during Monday closed-door maintenance and serving daily counter visitors, I was learning that orderly "
        "shelves are directly supporting quick book retrieval for families, where friendly counter service is creating a welcoming atmosphere for new borrowers. "
        "Friendly assistance reassures young readers. By clearing the exterior book chute and handling reference inquiries patiently, I was developing strong "
        "active listening habits, whilst testing the Luna Dashboard prototype demonstrated how live circulation figures help supervisors make better daily planning decisions. "
        "Patient service builds community trust.\\n"
    )'''

if old_s323 in text:
    text = text.replace(old_s323, new_s323)
    p.write_text(text, encoding='utf-8')
    print("Successfully patched Section 3.2.3 with Monday closed-day routines.")
else:
    print("Error: old_s323 not found in build script!")
    exit(1)
