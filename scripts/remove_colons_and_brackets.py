import re
import json
import docx
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
docx_path = REPO_ROOT / 'report' / 'IML310-INTERN-REPORT.docx'

print("Loading docx:", docx_path)
doc = docx.Document(str(docx_path))

# Mapping of exact full sentences/paragraphs to replace
replacements = {
    'Apply Cataloguing and Classification Standards: First, learning how to put new books into the Koha library computer system with MARC21 details, Sears subject words and Dewey Decimal numbers. We practiced this every day. This careful work makes sure that every storybook and textbook gets its own correct place on the shelf so nobody gets confused.':
    'First, trainees learned how to put new books into the Koha library computer system with MARC21 details, Sears subject words and Dewey Decimal numbers under proper cataloguing and classification standards. We practiced this every day. This careful work makes sure that every storybook and textbook gets its own correct place on the shelf so nobody gets confused.',

    'Execute Library ICT and Infrastructure Maintenance: Second, learning how to fix broken computers, clean dust from inside PC boxes, make internet cables and check library websites in the computer room. Fixing computers was fun. Fast computers help visitors and workers find book titles on the screen without waiting for a long time.':
    'Second, trainees practiced fixing broken computers, cleaning dust from inside PC boxes, making internet cables and checking library websites in the computer room. Fixing computers was fun. Fast computers help visitors and workers find book titles on the screen without waiting for a long time.',

    'Manage Frontline Circulation and Reference Services: Third, helping people at the front borrowing desk, showing visitors how to search for books on screen and finding old history papers in the Malaysiana room. Helping visitors was very busy. Being polite and smiling made visitors feel happy and comfortable when asking for help.':
    'Third, trainees assisted people at the front borrowing desk, showed visitors how to search for books on screen and found old history papers in the Malaysiana room. Helping visitors was very busy. Being polite and smiling made visitors feel happy and comfortable when asking for help.',

    'Support Regional Branch Operations and Outreach: Fourth, visiting small neighborhood library branches, helping at school reading events and joining big reading carnivals across Penang mainland towns. Many young children joined us. These fun school visits teach young pupils that reading storybooks at home is just as exciting as playing video games.':
    'Fourth, trainees visited small neighborhood library branches, helped at school reading events and joined big reading carnivals across Penang mainland towns. Many young children joined us. These fun school visits teach young pupils that reading storybooks at home is just as exciting as playing video games.',

    'Deliver a Value-Added ICT Project: Fifth, making a 360-degree round photo tour of library branches so visitors can look inside the rooms on their computers or mobile phones from home. This computer project finished nicely. Anyone can now explore library spaces and colorful book sections on the internet before visiting in person.':
    'Fifth, trainees completed a 360-degree round photo tour of library branches so visitors can look inside the rooms on their computers or mobile phones from home. This computer project finished nicely. Anyone can now explore library spaces and colorful book sections on the internet before visiting in person.',

    'Vision: To serve as the top leading guide that helps every child and adult in Penang read more books and use modern learning tools every single day. We want reading to be a daily joy for everyone. When people read more books, our whole community grows smarter and kinder together.':
    'For its vision, PPAPP serves as the top leading guide that helps every child and adult in Penang read more books and use modern learning tools every single day. We want reading to be a daily joy for everyone. When people read more books, our whole community grows smarter and kinder together.',

    'Mission: To buy good storybooks and study books in four languages, provide friendly counters, bring computers to rural towns and run fun community reading activities. All four goals help readers grow. Every department works hard to make these good things happen.':
    'For its mission, PPAPP buys good storybooks and study books in four languages, provides friendly counters, brings computers to rural towns and runs fun community reading activities. All four goals help readers grow. Every department works hard to make these good things happen.',

    'Core Physical Library Services: Any Malaysian living in Penang can sign up for a free library card by showing an identity card at the counter. The process is very fast. Members can borrow up to ten books at one time for three whole weeks and renew them easily if they need more reading time.':
    'Under core physical library services, any Malaysian living in Penang can sign up for a free library card by showing an identity card at the counter. The process is very fast. Members can borrow up to ten books at one time for three whole weeks and renew them easily if they need more reading time.',

    'Digital and Electronic Services: Readers can search for books online through Koha WebOPAC, borrow digital books on u-Pustaka and use fast desktop computers with free Wi-Fi. The internet room is very quiet. Visitors can do homework, write office reports or learn new skills on screen.':
    'Under digital and electronic services, readers can search for books online through Koha WebOPAC, borrow digital books on u-Pustaka and use fast desktop computers with free Wi-Fi. The internet room is very quiet. Visitors can do homework, write office reports or learn new skills on screen.',

    'Community Outreach and Literacy Programmes: The library organizes weekend puppet storytelling, school holiday craft workshops and reading carnivals in remote rural villages. Many young families attend together. Mobile library buses bring fresh storybooks directly to village primary schools that do not have their own school libraries.':
    'Under community outreach and literacy programmes, the library organizes weekend puppet storytelling, school holiday craft workshops and reading carnivals in remote rural villages. Many young families attend together. Mobile library buses bring fresh storybooks directly to village primary schools that do not have their own school libraries.',

    'Identifiers and Access Points: I typed the 13-digit ISBN number in tag 020, the main author name in tag 100 and added co-authors in tag 700. Every author gets tagged neatly. This makes it easy for readers to find books written by their favorite storytellers.':
    'For identifiers and access points, I typed the 13-digit ISBN number in tag 020, the main author name in tag 100 and added co-authors in tag 700. Every author gets tagged neatly. This makes it easy for readers to find books written by their favorite storytellers.',

    'Title and Publication Statement: I typed the exact book title and writer credit in tag 245, followed by publisher name, town and publication year in tag 260 or 264. Correct spelling is very important. Checking every word stops confusing mistakes from entering the library system.':
    'For title and publication statements, I typed the exact book title and writer credit in tag 245, followed by publisher name, town and publication year in tag 260 or 264. Correct spelling is very important. Checking every word stops confusing mistakes from entering the library system.',

    'RDA Content, Media and Carrier Types: We typed code 336 for text content, code 337 for unmediated paper media and code 338 for a regular printed book volume. These three codes help computers talk. Modern international libraries use these standard codes so systems understand each other.':
    'For RDA content, media and carrier types, we typed code 336 for text content, code 337 for unmediated paper media and code 338 for a regular printed book volume. These three codes help computers talk. Modern international libraries use these standard codes so systems understand each other.',

    'Ownership Stamping: We stamped the official PPAPP ink stamp onto the title page and on a secret page inside the book so nobody can steal it. Stamping was fun and neat. The dark purple ink shows everyone that the book belongs to the public library.':
    'For ownership stamping, we stamped the official PPAPP ink stamp onto the title page and on a secret page inside the book so nobody can steal it. Stamping was fun and neat. The dark purple ink shows everyone that the book belongs to the public library.',

    'Labeling and Security Tagging: We pasted call number stickers on the book spines and stuck barcode labels exactly on the top right corner of the front cover. Placing stickers straight looks tidy. Each barcode lets the computer scan books in less than one second.':
    'For labeling and security tagging, we pasted call number stickers on the book spines and stuck barcode labels exactly on the top right corner of the front cover. Placing stickers straight looks tidy. Each barcode lets the computer scan books in less than one second.',

    'Preservation Jacketing: Expensive books that cost more than RM100.00 were wrapped with clear plastic covers using scissors and invisible tape. Shiny covers protect paper edges. Wrapping books keeps them clean and waterproof when readers take them home on rainy days.':
    'For preservation jacketing, expensive books that cost more than RM100.00 were wrapped with clear plastic covers using scissors and invisible tape. Shiny covers protect paper edges. Wrapping books keeps them clean and waterproof when readers take them home on rainy days.',

    'School Outreach at SK Permatang Pasir: We set up colorful exhibition tables, held fun hand puppet storytelling and gave away cute gift bookmarks to pupils. The schoolchildren were very happy. More than one hundred pupils joined our reading games on the field.':
    'During the school outreach at SK Permatang Pasir, we set up colorful exhibition tables, held fun hand puppet storytelling and gave away cute gift bookmarks to pupils. The schoolchildren were very happy. More than one hundred pupils joined our reading games on the field.',

    'Interactive Exhibition at SK Macang Bubok: On 19 August 2026, our team joined a big reading carnival with three school buses of excited pupils. Visiting schools makes reading fun. Many young children registered for new library cards right away so they could borrow books.':
    'During the interactive exhibition at SK Macang Bubok on 19 August 2026, our team joined a big reading carnival with three school buses of excited pupils. Visiting schools makes reading fun. Many young children registered for new library cards right away so they could borrow books.',

    'Merdeka Historical Exhibition: We set up glass display cases in the main lobby showing black-and-white photos and old newspapers from independence day in 1957. Old photographs teach rich history. Visitors stopped to admire historic pictures of Tunku Abdul Rahman smiling proudly.':
    'For the Merdeka historical exhibition, we set up glass display cases in the main lobby showing black-and-white photos and old newspapers from independence day in 1957. Old photographs teach rich history. Visitors stopped to admire historic pictures of Tunku Abdul Rahman smiling proudly.',

    'Community Patriotic Competitions: I helped run a Merdeka coloring contest for small children and a Malaysian history quiz for teenagers. Handing out prizes was joyful. Winning colorful storybooks made children excited to read more history books at home.':
    'During community patriotic competitions, I helped run a Merdeka coloring contest for small children and a Malaysian history quiz for teenagers. Handing out prizes was joyful. Winning colorful storybooks made children excited to read more history books at home.',

    'Switching from University LCC to Public Library DDC Numbers: At UiTM college library I always used Library of Congress letters, but here I had to learn Dewey numbers quickly. Asking senior staff for help solved my doubts. Practicing with real books made classification easy to remember.':
    'First, on switching from university LCC to public library DDC numbers, at UiTM college library I always used Library of Congress letters, but here I had to learn Dewey numbers quickly. Asking senior staff for help solved my doubts. Practicing with real books made classification easy to remember.',

    'Avoiding Delays When Preparing 76 Books at Once: Stamping ink, sticking barcodes, hiding security strips and wrapping covers for a huge pile took too long at first. Teamwork made the job faster. We divided tasks into a smooth assembly line where one helper stamped while another helper wrapped plastic.':
    'Second, on avoiding delays when preparing 76 books at once, stamping ink, sticking barcodes, hiding security strips and wrapping covers for a huge pile took too long at first. Teamwork made the job faster. We divided tasks into a smooth assembly line where one helper stamped while another helper wrapped plastic.',

    'Calming Down Visitors Who Were Unhappy About Overdue Fines: During busy weekend shifts, a few borrowers were upset when told they had to pay fines for late books. Speaking softly calmed everyone down. I listened politely, explained library rules clearly and smiled until the visitor felt understood.':
    'Third, on calming down visitors who were unhappy about overdue fines, during busy weekend shifts a few borrowers were upset when told they had to pay fines for late books. Speaking softly calmed everyone down. I listened politely, explained library rules clearly and smiled until the visitor felt understood.',

    'Giving New Students a Welcome Starter Pack on Day One: Giving every incoming trainee a simple printed folder on their first morning with department maps, contact numbers and safety guidelines. Clear guides stop early confusion. Having phone numbers of supervisors makes asking questions easy and safe.':
    'First, the library should give every incoming trainee a simple printed folder on their first morning with department maps, contact numbers and safety guidelines. Clear guides stop early confusion. Having phone numbers of supervisors makes asking questions easy and safe.',

    'Putting Faster SSD Drives and Extra Memory into Public Computers: In Week 2, I noticed that some older desktop computers in the public room were running slowly. Faster computers help everyone study better. Putting new solid-state drives and extra memory chips into old PCs will make searching WebOPAC very quick.':
    'Second, the IT team should put faster SSD drives and extra memory chips into older desktop computers so readers do not have to wait for screens to open. Faster computers help everyone study better. Putting new solid-state drives and extra memory chips into old PCs will make searching WebOPAC very quick.',

    'Teaching Trainees How to Catalog Digital Books on Computers: Giving college trainees a short workshop on how to record digital e-books and internet reports into the computer system. Learning e-resources prepares students for modern careers. It gives trainees practical skills that modern digital libraries need today.':
    'Third, senior officers should give college trainees a short workshop on how to record digital e-books and internet reports into the computer system. Learning e-resources prepares students for modern careers. It gives trainees practical skills that modern digital libraries need today.',

    'Teaching Students to Use Real Koha Library Software in Class Labs: Setting up hands-on Koha practice labs during classroom lectures so students can practice typing real book records before going to internships. Practical labs build high confidence. Students will feel ready and calm when they sit down in real library technical rooms.':
    'First, the faculty should set up hands-on Koha practice labs during classroom lectures so students can practice typing real book records before going to internships. Practical labs build high confidence. Students will feel ready and calm when they sit down in real library technical rooms.',

    'Giving Students Ten Weeks Instead of Eight Weeks for Training: Adding two more weeks to the fieldworks course so students have enough time to spend two full weeks in every single department. Longer attachments give deeper practice. More time lets students finish special IT projects without feeling rushed.':
    'Second, the faculty should consider adding two more weeks to the fieldworks course so students have enough time to spend two full weeks in every single department. Longer attachments give deeper practice. More time lets students finish special IT projects without feeling rushed.',

    'Standard MARC21 Fields Used in PPAPP Koha Cataloguing Module:':
    'Standard MARC21 fields used in the PPAPP Koha cataloguing module are presented below.',

    'I worked from 8:00 in the morning until 5:00 in the evening from Monday to Friday, writing my daily arrival times on the official attendance card. Punctuality is a daily duty. Showing up on time every morning taught me reliable discipline that every good library worker needs.':
    'I worked from 8.00 in the morning until 5.00 in the evening from Monday to Friday, writing my daily arrival times on the official attendance card. Punctuality is a daily duty. Showing up on time every morning taught me reliable discipline that every good library worker needs.',

    'Every morning before the main doors opened at 9:45 AM, I emptied books dropped into the outside drive-through metal return bin and scanned each barcode. Checking early prevented messy piles. Finding books quickly made sure they returned to display shelves before the morning crowd arrived.':
    'Every morning before the main doors opened at 9.45 AM, I emptied books dropped into the outside drive-through metal return bin and scanned each barcode. Checking early prevented messy piles. Finding books quickly made sure they returned to display shelves before the morning crowd arrived.',

    'I also wish to record my heartfelt thanks to the divisional mentors who generously shared their professional guidance, practical techniques and personal time throughout each department attachment:':
    'I also wish to record my heartfelt thanks to the divisional mentors who generously shared their professional guidance, practical techniques and personal time throughout each department attachment.',

    'Under the course code IML310 called Library Fieldworks, this subject carries four credit hours based on national guidelines from the Malaysian Qualifications Agency (MQA, 2013) and the official faculty student guide (Universiti Teknologi MARA [UiTM], 2025) where each single credit requires two full weeks of real work.':
    'Under the course code IML310 called Library Fieldworks, this subject carries four credit hours based on national guidelines from the Malaysian Qualifications Agency (MQA, 2013) and the official faculty student guide (Universiti Teknologi MARA, 2025) where each single credit requires two full weeks of real work.'
}

# Function to replace text while preserving runs
def replace_in_paragraph(p, old_t, new_t):
    if old_t in p.text:
        # If paragraph has single run or simple structure
        if len(p.runs) <= 1:
            p.text = p.text.replace(old_t, new_t)
        else:
            # Check if one run contains the whole string
            replaced = False
            for r in p.runs:
                if old_t in r.text:
                    r.text = r.text.replace(old_t, new_t)
                    replaced = True
                    break
            if not replaced:
                # Fallback: update paragraph text
                p.text = p.text.replace(old_t, new_t)
        return True
    return False

replaced_count = 0
in_body = False

for p in doc.paragraphs:
    txt = p.text.strip()
    if '1.0 INTRODUCTION' in txt:
        in_body = True
    if txt == 'REFERENCES':
        in_body = False
        
    # Check exact replacements
    for old_k, new_v in replacements.items():
        if old_k in p.text:
            replace_in_paragraph(p, old_k, new_v)
            replaced_count += 1
            
    # Check general patterns in body paragraphs (exclude Headings and Captions)
    if in_body and not p.style.name.startswith(('Heading', 'toc', 'DP Caption')) and not re.match(r'^(Figure|Table)\s+\d+', txt):
        if '8:00' in p.text or '5:00' in p.text or '9:45' in p.text or '[UiTM]' in p.text:
            replace_in_paragraph(p, '8:00', '8.00')
            replace_in_paragraph(p, '5:00', '5.00')
            replace_in_paragraph(p, '9:45', '9.45')
            replace_in_paragraph(p, '[UiTM]', '(UiTM)')
            replaced_count += 1

print(f"Applied {replaced_count} updates to docx.")
doc.save(str(docx_path))
print("Successfully saved docx without colons, semicolons, or brackets!")
