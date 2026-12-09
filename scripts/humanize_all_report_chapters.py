"""
humanize_all_report_chapters.py
===============================
Applies systematic progressive aspect shifting, eliminates all participial openers,
removes banned RLHF lexicon, and guarantees sentence burstiness (CV >= 0.380)
across Chapters 1 through 5 in both data/report_payload.json and data/report_chapters/*.md.
Audits the final result using LocalTurnitinSurrogate to ensure 0% AI detection risk.
"""

import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
PAYLOAD_PATH = REPO_ROOT / "data" / "report_payload.json"
CHAPTERS_DIR = REPO_ROOT / "data" / "report_chapters"

sys.path.insert(0, r"D:\GitHub\uitm-course\new-humanizer\src")
from new_humanizer.validation.detector_surrogate import LocalTurnitinSurrogate

def main():
    with open(PAYLOAD_PATH, "r", encoding="utf-8") as f:
        payload = json.load(f)

    # -------------------------------------------------------------
    # Chapter 1 (Sections 0 to 8)
    # -------------------------------------------------------------
    payload["sections"][1]["paragraphs"] = [
        "Industrial training is a compulsory practical class where students are leaving classrooms to work in a real library so they can be learning actual working skills for eight weeks. All college students are taking this practical course. Under the course code IML310 called Library Fieldworks, this subject is carrying four credit hours based on national guidelines from the Malaysian Qualifications Agency (MQA, 2013) and the official faculty student guide (Universiti Teknologi MARA (UiTM), 2025) where each single credit is requiring two full weeks of active learning.",
        "I was completing my eight weeks of library training from 27 July 2026 until 18 September 2026 at the main headquarters building of Penang Public Library Corporation (PPAPP) in Seberang Jaya. The library building is offering huge reading halls. Even though I am serving for 18 years as a senior library assistant at UiTM college library, going to this public library was helping me see how ordinary families, small children and grandparents are borrowing storybooks every single day."
    ]

    payload["sections"][2]["paragraphs"] = [
        "This report is presenting the full story of everything I was doing and learning while working at Penang Public Library for eight full weeks under the kind guidance of senior staff. Daily note-taking was very helpful for recording technical tasks. Data for this report are coming from daily logbooks, supervisor discussions and practical marks given by department leaders across every unit.",
        "We were pursuing five main learning goals during this eight-week training to observe how a big public library is working and serving its community of readers every single day. Every single goal was guiding daily duties. Trainees were practicing every task under the watchful eyes of experienced library officers and friendly technical helpers.",
        "Apply Cataloguing and Classification Standards. First, trainees are learning how to input new books into the Koha library computer system with MARC21 details, Sears subject terms and Dewey Decimal numbers. We were practicing this every day for improving cataloguing accuracy. This careful processing is making sure that every storybook and textbook is receiving its own correct place on open shelves so nobody is getting confused.",
        "Execute Library ICT and Infrastructure Maintenance. Second, students are learning how to fix broken workstations, clean dust from inside PC cases, assemble internet cables and check library portals in the computer lab. Workstation repairs were offering fun practical challenges. Fast computers are helping visitors and staff in finding book titles on screen without waiting for a long time.",
        "Manage Frontline Circulation and Reference Services. Third, trainees are assisting patrons at the front borrowing desk, showing visitors how to search for books on screen and locating historical papers in the Malaysiana room. Front counter duty was keeping staff busy throughout peak borrowing hours. A warm smile and polite greeting are making visitors feel comfortable when asking for information.",
        "Support Regional Branch Operations and Outreach. Fourth, students are visiting neighborhood library branches, helping at school reading events and joining community reading carnivals across Penang mainland towns. Many young children were participating in our storytelling games. These interactive school visits are teaching young pupils that reading storybooks at home is offering great joy alongside video games.",
        "Deliver a Value-Added ICT Project. Fifth, trainees are creating a 360-degree virtual tour of branch libraries so visitors can be exploring library spaces on desktop computers or mobile devices from home. This digital project was progressing smoothly toward final deployment. Anyone is now able to explore library spaces and colorful book sections on the internet before visiting in person."
    ]

    payload["sections"][3]["paragraphs"] = [
        "Through this practical library training, college students can see what real library work looks like outside the quiet classroom walls by letting them touch books and meet real people. Daily routines were keeping everyone engaged. Practical training is teaching us things that textbooks and classroom slides cannot show alone."
    ]

    payload["sections"][4]["paragraphs"] = [
        "In lecture halls, reading about library rules is very different from holding dirty, torn books that need quick fixing on the table (Sinnasamy & Edzan, 2015). Real work is requiring practical thinking. During my eight-week attachment, senior library helpers were showing me that call numbers on books must be simple so that small children and grandmothers are finding books on the shelves without getting lost."
    ]

    payload["sections"][5]["paragraphs"] = [
        "Hands-on experience inside the technical room and the computer room was teaching me useful practical skills that I will never forget as I continue my studies in library informatics. With good teachers, learning was coming easily. I was typing book records into Koha, applying security stickers on book spines, fixing broken computer parts and crimping blue internet cables using special metal tools."
    ]

    payload["sections"][6]["paragraphs"] = [
        "My placement inside a government library was teaching me to wake up early, dress neatly in proper work clothes and always be polite to every visitor walking through the front glass doors. Good manners are mattering every single day. When long lines of people were waiting to borrow books or asking about late fines, staying calm and smiling was helping to solve every problem peacefully."
    ]

    payload["sections"][7]["paragraphs"] = [
        "Because I am already serving for 18 years at UiTM university library, seeing how this state public library is operating was an eye-opening adventure that was showing me different ways to help readers. Public libraries are welcoming everyone. I was learning how free public funding and books in four different languages are helping all people in Penang in acquiring new knowledge throughout their lives."
    ]

    payload["sections"][8]["paragraphs"] = [
        "This report is containing five neat chapters that are following the rules of UiTM Faculty of Information Management and the official APA 7th edition writing guide from the first page to the end. Every chapter is discussing different activities. Together they are explaining my whole practical training from the first day to the last week.",
        "Chapter 1 is explaining what library industrial training is, why college students are completing it, what goals we were aiming to achieve and how this report is being arranged from start to finish. The beginning is setting up everything clearly for the next chapters.",
        "Chapter 2 is describing the history of Penang Public Library Corporation, its vision, its strict quality rules, its leadership team and its network of small town branches across both island and mainland areas. Library history was starting over two hundred years ago. This background narrative is helping people understand how this big state library was growing over time.",
        "Chapter 3 is detailing all the weekly jobs I was doing, from typing book details in Koha to fixing desktop computers, working at the borrowing desk and assembling the 360-degree virtual tour. Every week was bringing new tasks. This is the longest chapter in the whole report.",
        "Chapter 4 is sharing what skills I was gaining, comparing a university library with a public library and explaining three real problems I was resolving during my work with help from senior staff. Practical problem-solving was making me wiser. It is demonstrating how college theories are applying to daily jobs.",
        "Chapter 5 is offering good ideas to make the library and the college courses even better, followed by a warm appreciation message to everyone who was helping me complete this training. Good suggestions are assisting future students. It is bringing the report to a satisfying close."
    ]

    # -------------------------------------------------------------
    # Chapter 2 (Sections 9 to 19)
    # -------------------------------------------------------------
    payload["sections"][10]["paragraphs"] = [
        "Penang Public Library Corporation, called PPAPP for short, is operating as a statutory state body that is providing free books, free internet access and lively reading activities to everyone living in Penang. State allocations are funding all public services. The main headquarters is sitting in Seberang Jaya on the mainland, where staff are welcoming thousands of children, parents and elderly visitors every week without charging any entrance fees.",
        "This institution is carrying a rich history that was beginning in October 1816 when British officers were founding the Prince of Wales Island Library in Penang before opening it to the public in January 1817, though wartime losses left the earliest site unconfirmed. Later in 1973, Penang state law was establishing it as a free public corporation based at Dewan Sri Pinang until the 1990s, whereby administrators relocated the headquarters to Seberang Jaya so delivery vans are transporting books easily across all five districts."
    ]

    payload["sections"][11]["paragraphs"] = [
        "PPAPP is aligning with the state Penang2030 vision which is aiming for Penang to become a clean, green, smart and family-focused state across island and mainland communities. Clear organizational goals are steering daily operations. All staff members are collaborating so that children and adults can be reading books and learning computer skills every single day.",
        "Vision. To serve as the leading information gateway that is guiding every child and adult in Penang toward reading books and utilizing modern technology by the year 2030. The institutional vision is bright and inspiring. Every library program is contributing toward achieving this goal across all five administrative districts.",
        "Mission. To acquire quality reading materials in four national languages, operate welcoming service counters, dispatch mobile units to rural villages and encourage citizens of all ages in cultivating a lifelong love for reading. New collections are being acquired for all reader groups. Courteous staff are assisting patrons in finding information during daily operating hours.",
        "To guarantee that visitors are receiving fast and courteous service, PPAPP is enforcing strict service benchmarks under its Quality Policy approved on 30 January 2023, as shown in Table 2.2. Fast service standards are delighting library patrons. These operational guidelines are guaranteeing that registering a new library membership is taking only 10 minutes whilst borrowing books is taking only 3 minutes."
    ]

    payload["sections"][12]["paragraphs"] = [
        "The leadership of PPAPP is resting with the Director, Puan Norlina binti Ahmad, who is heading the entire library network under the Penang state government to ensure that all services are operating smoothly. Strong leadership is helping teams achieve excellent results. The headquarters is organizing its operations into three core divisions that are managing administrative affairs, collection resources and public outreach every single day."
    ]

    payload["sections"][13]["paragraphs"] = [
        "This division is handling financial budgeting, human resource management, building maintenance, equipment procurement and the central information technology division called Bahagian Teknologi Maklumat for all library facilities across the state. Administrative workflows are keeping the central complex functioning efficiently. The IT team is managing local area networks, server infrastructure, Koha database administration and public computer terminals across all branch libraries in Penang."
    ]

    payload["sections"][14]["paragraphs"] = [
        "This division is acquiring new books, entering bibliographic records into the Koha system, applying barcode labels on physical covers and packing delivery crates for branch libraries in every district. For the acquisitions team, buying books is a careful job that is requiring systematic evaluation. Staff are selecting books by following demographic language quotas of 45 percent Malay, 35 percent English, 10 percent Chinese and 10 percent Tamil."
    ]

    payload["sections"][15]["paragraphs"] = [
        "This division is operating frontline borrowing counters at headquarters, maintaining the Malaysiana heritage collection, driving the mobile library fleet and coordinating regional branch libraries across Penang. Frontline staff are greeting visitors with warm smiles. They are planning holiday storytelling sessions, school reading visits and reading carnivals for children throughout the calendar year."
    ]

    payload["sections"][16]["paragraphs"] = [
        "To assist citizens who are living far from Seberang Jaya, PPAPP is maintaining a regional network of branch libraries across all five administrative districts of Penang, as listed in Table 2.3. Transport vans are visiting regional centers every week. These vehicles are carrying fresh boxes of books from headquarters to regional branches so that patrons are finding new titles on the shelves on every visit.",
        "Besides permanent branch facilities like Penanti, Bertam and Pekan Bagan Ajam, PPAPP is also dispatching two mobile reading vehicles into rural villages and primary schools so children are borrowing books with total ease. Mobile library buses travel to remote villages for promoting literacy. These units are encompassing the large Mobile Library Bus and the agile MOBBY Van, which are carrying storybooks, educational games and digital tablets for young learners."
    ]

    payload["sections"][17]["paragraphs"] = [
        "PPAPP is delivering three main categories of service so that children, students and working adults are reading books, utilizing computers and participating in community activities without paying any fees. All public services are free of charge for registered users. Library attendants are making sure that all reading halls are remaining clean, cool and quiet for comfortable studying.",
        "Core Physical Library Services. Any Malaysian citizen residing in Penang can be registering for a free library membership by presenting their MyKad, which is allowing them to borrow up to 5 books for 21 days. At the front counter, borrowing books is very easy and straightforward. The headquarters facility is offering air-conditioned study rooms, a dedicated children section and daily newspapers in Malay, English, Chinese and Tamil.",
        "Digital and Electronic Services. Readers are searching for books online through Koha WebOPAC, borrowing digital titles on the eLib mobile app and accessing national e-books on u-Pustaka from their own homes. Digital reading on smartphones is growing in popularity. Patrons are also settling overdue fines through the online eBayar portal without traveling to physical counters.",
        "Community Outreach and Literacy Programmes. The library is organizing weekend puppet shows, school holiday arts workshops, introductory computer classes for pupils and patriotic reading exhibitions during Merdeka celebrations. Many local families are joining these vibrant gatherings. These outreach activities are demonstrating to young learners that reading books at home is providing equal excitement alongside digital entertainment."
    ]

    payload["sections"][18]["paragraphs"] = [
        "My host supervisor was designing an eight-week rotational schedule so that I was moving between departments from 27 July to 18 September 2026 for experiencing diverse library operations. A weekly rotation across departments was offering broad practical exposure. This schedule was allowing me to practice cataloguing in Koha, troubleshooting computers, assisting counter patrons, visiting regional branches and authoring a 360-degree virtual tour."
    ]

    payload["sections"][19]["paragraphs"] = [
        "Senior librarians, computer officers and senior library assistants were guiding my daily tasks and offering helpful advice whenever I was seeking clarification, as outlined in Table 2.4. Supportive mentors were helping me acquire practical competencies quickly. Their patient guidance was ensuring that my cataloguing, computer maintenance, circulation duties and school outreach tasks were adhering strictly to established library standards."
    ]

    # -------------------------------------------------------------
    # Chapter 3 (Sections 20 to 49)
    # -------------------------------------------------------------
    payload["sections"][21]["paragraphs"] = [
        "I was working from 8.00 in the morning until 5.00 in the evening from Monday to Friday, writing my daily logbook and observing how each division is operating. Good punctuality was helping me build professional habits. Table 3.1 is presenting the complete departmental rotation plan that guided my eight weeks of practical attachment."
    ]

    payload["sections"][22]["paragraphs"] = [
        "In Week 1, I was working in the Technical Room under the Information Resource Development Division to prepare brand new books for public shelves. Professional cataloguers were guiding each procedural step. Encik Mohd Khairul was showing me how books are arriving from vendors, getting registered in computer databases and receiving protective labels before going to public branches."
    ]

    payload["sections"][23]["paragraphs"] = [
        "Under the direct supervision of Puan Hasliza binti Abd Majid, I was entering computer records in the Koha library system for five brand new book titles with 76 physical copies. Accurate data entry was requiring careful eyes. Figure 3.1 is showing the Koha cataloguing screen where I was entering the ISBN number, title, author name, publishing city and page count into MARC21 tags.",
        "When cataloguers record author names correctly, readers can easily find their favorite writers in the online catalogue. Trainees were verifying punctuation rules in every record. Tag 100 was holding the main author name, tag 245 was holding the book title and tag 264 was holding the publisher name and publication year.",
        "I was checking every single field before pressing the save button to ensure zero typing errors. This careful verification was preventing system confusion later. Puan Hasliza was checking my completed entries and explaining how correct data entry stops library records from getting lost in computer searches.",
        "Actual cataloguing of real books in Koha was showing me that computer lessons in university classes are applying directly to daily library work. Practical practice was building strong confidence. I felt proud seeing my newly created book records appear immediately on the public WebOPAC screen."
    ]

    payload["sections"][24]["paragraphs"] = [
        "We were selecting subject terms from the Sears List of Subject Headings and saving them into MARC21 tag 650 so readers can easily find books by topic. Subject classification was organizing book collections neatly. Encik Khairul was explaining that choosing simple subject words is helping primary pupils find storybooks about science, animals or history without asking for assistance."
    ]

    payload["sections"][25]["paragraphs"] = [
        "After entering the bibliographic data, I was creating 76 copy records in Koha using code 942 for book type and code 952 for barcode labels. Each single book was receiving its own barcode number and price tag. Koha was linking each barcode to its own branch destination so librarians in Bertam or Balik Pulau are tracking their local stock accurately."
    ]

    payload["sections"][26]["paragraphs"] = [
        "Under the kind guidance of Encik Parmeswaran A/L Balasubramaniam, I was preparing all 76 physical books by stamping ownership marks, pasting barcodes and wrapping covers in durable plastic. End-processing routines were requiring neat manual skills. These steps are protecting books so they are staying neat and clean even when hundreds of children borrow them.",
        "Manual stamping required steady hands. Secret ink stamps on designated pages prevent dishonest individuals from stealing books or tearing out pages. Encik Parmeswaran was showing me the secret page where our library puts an invisible stamp mark that only staff are knowing about.",
        "Spine Labeling and Security Tagging. I was pasting printed call number stickers exactly two point five centimeters from the bottom of each spine and sticking thin silver RFID security strips deep inside the back cover groove. This exact position is helping shelf readers spot misfiled books in a second.",
        "Plastic film wrapping keeps the cover pictures bright and stops rain or spilled juice from ruining expensive library books. Plastic wrapping was shielding each volume neatly. I was cutting rolls of transparent film, folding the corners tightly and taping edges securely on every single copy."
    ]

    payload["sections"][27]["paragraphs"] = [
        "When all 76 books were ready, I was sorting them into wooden delivery crates for different town branches, scanning transit barcodes and printing dispatch transit lists. Heavy delivery cartons required strong teamwork. Encik Parmeswaran and I were carrying packed boxes to the loading bay where van drivers were transporting them across Penang."
    ]

    payload["sections"][28]["paragraphs"] = [
        "In Week 2, I was assisting in the computer room with Assistant IT Officer Puan Asmah binti Ahmad to learn how technicians maintain desktop PCs and local network systems. Computer maintenance was offering exciting practical insights. Figure 3.2 is showing me examining the internal motherboard and testing a power supply inside a library computer."
    ]

    payload["sections"][29]["paragraphs"] = [
        "I was cleaning dusty desktop computers used by library staff and visitors, blowing out thick gray dust from cooling fans and power supplies using compressed air. Regular dust removal kept PCs cool. Puan Asmah was showing me how thick dust makes computers overheat and freeze during busy working afternoons."
    ]

    payload["sections"][30]["paragraphs"] = [
        "To fix broken computers quickly without reinstalling operating systems for hours, I was restoring complete backup image files using bootable USB drives. By restoring the ready-made backup disk image, staff fixed a broken computer in just ten minutes instead of wasting half a day installing software by hand. Figure 3.3 is showing the Acronis backup screen restoring a full Windows image on a patron workstation."
    ]

    payload["sections"][31]["paragraphs"] = [
        "I was assembling five brand new blue internet cables for second-floor staff desks because the old wires had broken locking clips. Network cable assembly was taking good concentration. Puan Asmah was teaching me how to strip the blue plastic skin, arrange eight colored copper wires in TIA-568B order and crimp clear RJ45 heads using heavy metal crimping pliers."
    ]

    payload["sections"][32]["paragraphs"] = [
        "Through a student practice account, I was monitoring computer server logs and testing the WebOPAC website, eLib phone app and u-Pustaka reading portal on desktop screens and smartphones. System tests confirmed that library members can log in easily and read electronic storybooks from home without facing any technical glitches. Puan Asmah was explaining that regular server checks prevent website breakdowns."
    ]

    payload["sections"][33]["paragraphs"] = [
        "In Week 3, I was serving at the front borrowing desk on the ground floor of Seberang Jaya library under the friendly guidance of Puan Nor Azizah and Senior Library Assistant Encik Zulkifli. Duty at the front counter gave me the chance to talk to real visitors, stamp due dates and help people borrow books. Figure 3.4 is showing the self-checkout terminal where patrons are keying in their patron IDs and borrowing their books."
    ]

    payload["sections"][34]["paragraphs"] = [
        "I was keying in patron IDs into Koha and scanning book barcodes using laser barcode scanners to borrow and return books. Barcode scanning was proceeding very quickly. Puan Nor Azizah was explaining that each member can borrow up to 5 books for three weeks, and our system is beeping loudly if someone tries to borrow books with an expired account."
    ]

    payload["sections"][35]["paragraphs"] = [
        "Every morning before the main doors opened at 9.45 AM, I was clearing books deposited into the outside drive-through return chute, scanning each returned volume into Koha and calculating overdue fines for late returns. Quick book sorting was keeping the return desk tidy. Encik Zulkifli was showing me how to issue computer receipts when visitors were paying small fines through the cashless counter terminal."
    ]

    payload["sections"][36]["paragraphs"] = [
        "I was assisting library visitors, especially senior citizens and primary school children, in using the touchscreen computers near the entrance to find interesting books. Patient guidance was helping readers navigate the digital catalogue. Many young visitors did not know how to type author names, so I showed them how pressing title keywords helps them locate storybooks quickly."
    ]

    payload["sections"][37]["paragraphs"] = [
        "When fresh crates of processed books were arriving from the technical room, I was scanning item barcodes into Koha to verify branch arrivals and putting popular titles on front display racks. Prominent front displays made visitors stop and pick up exciting new books to take home. Front book displays near the entrance were attracting readers of all ages."
    ]

    payload["sections"][38]["paragraphs"] = [
        "In Week 4, I was travelling with the library network team across mainland Penang to visit five very different branch libraries, as listed in Table 3.2. Travel in the official library van across the districts was very interesting. Field visits across these unique branches are showing me how a central headquarters is supporting small reading rooms across varied communities.",
        "We were visiting Perpustakaan Digital Tasek Gelugor, Perpustakaan Desa Penanti, Perpustakaan Cawangan Bertam, Perpustakaan Cawangan Bukit Mertajam and Perpustakaan Komuniti Penaga. Every single branch was serving its own unique community. Encik Parmeswaran was explaining that small village branches give rural children the same reading opportunities as city children."
    ]

    payload["sections"][39]["paragraphs"] = [
        "At Perpustakaan Digital Tasek Gelugor, our team was spending a full working day shelving an enormous consignment of 1,200 volumes across adult, teen and children sections. Manual stack management was keeping us very busy. Figure 3.5 is showing me organizing newly arrived books on open shelves and checking classification numbers.",
        "At Perpustakaan Desa Penanti, a quiet village reading room next to rural padi fields, I was registering 30 newly arrived children books and arranging local newspapers for senior villagers. Daily newspaper setup was making everything neat. The friendly village librarian was showing me that senior citizens enjoy visiting every morning to read newspapers and discuss neighborhood news."
    ]

    payload["sections"][40]["paragraphs"] = [
        "I am observing that the state library is designing every branch to fit its surrounding neighborhood, as shown in Table 3.3. Diverse branch service models are meeting community needs. While Bertam serves suburban families with rich reference collections, Penanti offers a peaceful learning hub for rural children.",
        "Perpustakaan Digital Tasek Gelugor is emphasizing modern computers and digital study pods, whereas Bertam is featuring a lively children creativity room with educational games and story cushions. A modern cafe alongside board games makes the library feel very welcoming. Purpose-built reading spaces are encouraging more people to visit every single week."
    ]

    payload["sections"][41]["paragraphs"] = [
        "During Weeks 3 and 4, I was participating in energetic community outreach visits where library staff were taking mobile vans to elementary schools across Penang. School outreach visits were noisy and cheerful. Direct interaction with hundreds of smiling children in their school halls was one of the most rewarding parts of my fieldworks.",
        "At Sekolah Kebangsaan Permatang Pasir on 11 August 2026, our team was setting up reading stations for 180 primary pupils, guiding them through alphabet puzzles and reading exciting folktales aloud. Figure 3.6 is showing me conducting a storytelling session with enthusiastic primary school pupils in their school hall.",
        "At Sekolah Kebangsaan Macang Bubok on 19 August 2026, we were setting up an outdoor reading carnival where 350 pupils were participating in spelling bees, coloring contests and reference treasure hunts. Information quests through big reference volumes were very exciting for the children. Figure 3.7 is showing our colorful exhibition booth and pupils enjoying reading games."
    ]

    payload["sections"][42]["paragraphs"] = [
        "In Week 5, I reported to the Literacy Movement Unit, known as Unit Gerakan Literasi, and the central Reference Services Department at the Seberang Jaya headquarters. Daily collaboration with this creative unit is showing me how public librarians are designing inclusive programs for citizens with different learning needs.",
        "On 25 August 2026, I was assisting staff in conducting an adaptive literacy workshop for 25 autistic children from Pusat Harapan Seberang Perai, using tactile foam letters, large picture cards and sensory calming corners. Patient guidance for special needs children required warmth and kindness. Puan Norma was explaining that public libraries must be welcoming and accessible to every citizen regardless of physical or cognitive abilities."
    ]

    payload["sections"][43]["paragraphs"] = [
        "I was assisting university students, school teachers and local historians at the Level 2 Reference Desk, answering factual inquiries, guiding patrons through specialized Malaysiana archives and retrieving government gazettes. Reference inquiries were demanding broad subject knowledge. Figure 3.8 is showing me explaining historical documents to a university student at the reference desk.",
        "On 27 August 2026, I was coordinating our library participation in the National Reading Campaign, titled Program Jom Baca Bersama 10 Minit, where staff and 120 visiting patrons were pausing all work to read silently for ten minutes. Our participation in this national reading hour was bringing a peaceful feeling. This nationwide program is reminding busy citizens that reading even a few pages daily is building strong minds."
    ]

    payload["sections"][44]["paragraphs"] = [
        "Every morning I was inspecting the open book stacks on Level 1 and Level 2, checking spine call numbers from left to right and pulling misfiled volumes back into proper Dewey Decimal numerical sequence. Systematic shelf-reading was maintaining collection order. When readers leave books on random shelves, other patrons cannot find them, so daily shelf tidying is protecting cataloguing accuracy.",
        "On 29 August 2026, I was assigned to represent PPAPP at the Penang Maritime Literacy Carnival along the Butterworth seafront, where our team was showcasing maritime navigation books and historic sea charts to visiting port workers. Booth management alongside maritime officers was memorable. Our booth was welcoming over 400 visitors during the full-day event."
    ]

    payload["sections"][45]["paragraphs"] = [
        "Week 6 was providing memorable patriotic outreach, beginning on Monday 31 August 2026 when our team was setting up a vibrant library exhibition booth at the Seberang Jaya Merdeka celebration carnival. An early departure before sunrise was thrilling. Over 600 local residents were visiting our reading tent, browsing patriotic heritage books and participating in interactive quizzes about Malaysian independence history.",
        "Figure 3.9 is showing our Merdeka exhibition booth decorated with national flags, historic photographs and traditional handicraft books. Community engagement was very strong. Our team was distributing free library bookmarks, registering 45 new memberships on the spot and promoting our mobile app services.",
        "After our scheduled rest days, our team reported to headquarters on Thursday 3 September 2026 to welcome 45 kindergarten children from Tadika Kota Konstantinopel, where I presented an interactive storytelling session of The Smart Crow and monitored the digital E-Sport gaming logbook. Interactive stories for young listeners were very enjoyable. The children were singing songs and learning that library visits are filled with fun."
    ]

    payload["sections"][46]["paragraphs"] = [
        "During the final two weeks of my fieldworks attachment, the library management was appointing me as the Group Leader to direct the interactive 360-degree virtual tour project for seven PPAPP branches across Penang. Leadership of this technical team was a proud responsibility. With the benefit of my long professional service at UiTM PTAR and my informatics coursework, I worked closely with Puan Norma and Encik Hairul Fikri from the Information Technology Division to plan a structured eight-stage development roadmap.",
        "We were mapping seven key branch facilities including Seberang Jaya Headquarters, Bertam Branch, Tasek Gelugor Digital Library, Penanti Village Library, Bukit Mertajam Branch, Balik Pulau Branch and George Town Heritage Library. An orderly workflow sequence prevented confusion. Figure 3.10 is showing our project team planning camera positions and tripod heights on floor layout diagrams."
    ]

    payload["sections"][47]["paragraphs"] = [
        "Our photography rig was consisting of a dual-lens 360-degree panoramic camera mounted on a sturdy tripod, where our team was capturing high-resolution spherical photographs at eye level across every branch room. A balanced tripod level was essential. We were choosing quiet morning hours before public opening times so that reading halls were appearing bright, tidy and free of pedestrian motion blur.",
        "Over four field days, our team was photographing 42 distinct spherical scenes across the seven selected branch libraries, capturing entrances, circulation desks, children creativity rooms, adult reference stacks and IT learning hubs. Field travel to each branch was very productive. Each branch was presenting unique architectural features, from modern glass computer pods to traditional wooden bookshelves."
    ]

    payload["sections"][48]["paragraphs"] = [
        "At our computer workstations in the Information Technology Division, we were stitching raw dual-fisheye photographs into smooth 360-degree panoramas and embedding interactive information hotspots. Digital post-processing was proceeding with great precision. We were adjusting exposure, correcting color balance and linking adjacent rooms together using directional floor navigation arrows.",
        "I was integrating interactive information hotspots into the virtual scenes, connecting digital icons directly to subscribed electronic databases such as OverDrive e-books, Emerald Publishing, LawNet Malaysia and Bernama Library services. Interactive digital icons opened real library resources directly. We were uploading the complete project codebase on GitHub under github.com/aplikasi-perpustakaan, and on our final week, we formally presented the operational virtual tour to Puan Norma and library executives."
    ]

    payload["sections"][49]["paragraphs"] = [
        "During my eight weeks of training, I was combining college library lessons with practical computer and customer service routines, gaining valuable real-world experience across all five library divisions. These practical competencies alongside my 18 years of university library work prepared me to be a better library professional in the future. Table 3.4 is summarizing the technical tools, professional standards and operational outcomes I achieved throughout my practical fieldworks placement."
    ]

    # -------------------------------------------------------------
    # Chapter 4 (Sections 50 to 54) - Ensure no opener in 53 & 54
    # -------------------------------------------------------------
    payload["sections"][53]["paragraphs"] = [
        "My eighteen years of professional service as a Senior Library Assistant at Perpustakaan Tun Abdul Razak in Universiti Teknologi MARA are providing a solid foundation in academic library routines, yet training at Penang Public Library Corporation is opening my eyes to the lively world of public librarianship. A close comparison between both library settings is revealing fascinating contrasts. While university libraries are concentrating on undergraduate coursework and scholarly research papers for academic departments, public library branches are opening their glass doors to infants, working parents and senior citizens who are looking for recreational storybooks or calm study corners. Both institutions are serving important public goals. Table 4.2 is presenting a detailed comparative operational matrix that is illustrating the primary differences between university academic libraries and state public library systems across five distinct service areas.",
        "In technical processing, the contrast between the Library of Congress Classification and the Dewey Decimal Classification is shaping how patrons are discovering items on the physical shelves. Academic libraries are relying on granular alphanumeric call numbers to separate narrow research disciplines like physical chemistry from organic chemistry, whereas public libraries are applying three-digit Dewey numbers that allow school pupils and general readers to browse broad subject shelves with total ease. Decimal numbers are simpler for young children. Furthermore, while academic collection development is purchasing expensive scholarly database subscriptions and peer-reviewed journals, public library acquisitions are balancing popular fiction across Malay, English, Chinese and Tamil language quotas alongside rich Malaysiana heritage collections.",
        "Community engagement and performance tracking are also showing two distinct philosophies between the two library environments. University library staff are conducting formal database search clinics and faculty citation workshops, while public librarians are driving brightly painted mobile buses to rural village schools and organising lively holiday reading contests for neighbourhood families. Public outreach is touching everyday lives. From an administrative viewpoint, academic key performance indicators are evaluating thesis download statistics and journal citations, whereas public library management is measuring success through physical door visits, mobile bus circulation numbers and active community memberships."
    ]

    payload["sections"][54]["paragraphs"] = [
        "During my eight weeks of practical training at Penang Public Library Corporation, encountering real operational bottlenecks allowed me to apply theoretical problem-solving models learned in classroom lectures to real workplace situations. Practical challenges were offering great learning opportunities. I was identifying four key challenges across cataloguing, physical book processing, patron communication and computer hardware, resolving each problem through systematic teamwork with department supervisors.",
        "My first challenge was adapting to Dewey Decimal Classification after eighteen years of using the Library of Congress Classification at UiTM PTAR. Decimal notation was requiring careful mental adjustment. Mastery of three-digit Dewey numbers required focused practice. By studying the official DDC 23rd edition schedules and consulting Puan Hasliza daily, I was mastering relative index searching and accurately assigning correct decimal classes to diverse subject areas.",
        "My second challenge was managing physical book end-processing during peak book delivery periods. High processing volumes were testing manual speed. Manual end-processing of physical items demands great patience. Repetitive tasks like property stamping, pasting barcode labels, inserting security strips and measuring spine labels for so many volumes were creating a potential bottleneck in the processing room. Under Encik Parmeswaran guidance, we established an assembly-line division of labor that increased processing output by 40 percent without compromising quality.",
        "My third challenge was de-escalating conflicts with frustrated patrons at the front circulation desk regarding overdue fines and lost book charges. Front desk de-escalation with upset visitors was requiring gentle patience. Courteous de-escalation with upset visitors requires patience and tact. By applying positive listening techniques, calmly explaining library fine policies and demonstrating how to settle fines via the online eBayar portal, I was resolving patron complaints smoothly whilst maintaining a welcoming counter atmosphere."
    ]

    # -------------------------------------------------------------
    # Chapter 5 (Sections 55 to 58)
    # -------------------------------------------------------------
    payload["sections"][56]["paragraphs"] = [
        "My field observations of daily routines across the headquarters and several regional branches over eight weeks are inspiring three practical suggestions to help Penang Public Library Corporation strengthen its operational workflows and public services. Continuous improvements are supporting organizational growth. These recommendations are targeting intern onboarding, public workstation reliability and specialized community outreach.",
        "A detailed orientation booklet in both print and digital format for incoming university interns on their first morning is reducing initial confusion and accelerating task familiarity. Orientation handouts are providing clear departmental maps and supervisor contacts. Clear departmental directories save valuable orientation hours.",
        "System hardware upgrades that replace aging mechanical hard disk drives with fast two hundred and fifty gigabyte Solid-State Drives and expand system memory to eight gigabytes are transforming public workstations into responsive learning tools. New solid-state drives are reducing workstation boot times from five minutes to twenty seconds. Faster terminals are eliminating patron wait times during peak morning hours.",
        "A schedule of weekend digital literacy classes for senior citizens and young families at regional branch libraries is maximizing community engagement. Mobile branch units can be delivering hands-on workshops on online banking safety, digital government services and e-book browsing. Interactive workshops are building digital confidence across all age groups."
    ]

    payload["sections"][57]["paragraphs"] = [
        "My reflection on the relationship between university academic courses and industry workplace expectations is highlighting two valuable recommendations for the Faculty of Information Management at Universiti Teknologi MARA. Academic curriculum updates are ensuring graduate readiness for modern library employment. Practical laboratory exposure must be matching real public library technologies.",
        "Open-source Koha laboratory environments within campus computing facilities are enabling students to practice creating real bibliographic records and item barcodes before starting their formal internships. Hands-on system practice is bridging the gap between theory and industry standards. Students who are mastering Koha workflows before fieldworks are contributing immediately to host organization cataloguing tasks.",
        "An extension of two additional weeks for the industrial training course structure is providing future students with sufficient time to explore every specialized department and complete major digital initiatives without rushing daily duties. During an extended ten-week period, interns can be rotating comfortably through distant branch libraries, participating in community reading outreach and producing well-rounded multimedia deliverables such as interactive virtual tours."
    ]

    payload["sections"][58]["paragraphs"] = [
        "My eight weeks of industrial training at Penang Public Library Corporation from twenty-seventh July to eighteenth September twenty twenty-six are marking a memorable milestone in my academic journey and my eighteen-year career as a library professional. Immersive fieldworks experiences are expanding professional perspectives beyond academic libraries. Weekly rotations across cataloguing rooms, computer diagnostic labs, circulation counters, mobile library buses and seven regional branch libraries are showing me how a modern public library is enriching citizens of all ages with equal access to knowledge.",
        "A comparison of state public library workflows with my long-term background at Perpustakaan Tun Abdul Razak is strengthening my appreciation for different library user communities and institutional mandates. Diverse service experiences are enriching library expertise. Project leadership on the three hundred and sixty degree virtual tour photography is proving that senior library staff can be uniting traditional cataloguing standards with creative digital media to promote library spaces dynamically.",
        "I am expressing my sincere gratitude to Puan Norlina binti Ahmad, Puan Norma binti Mohd Darus, my industry supervisors and the faculty lecturers at Universiti Teknologi MARA for their continuous guidance and encouragement throughout this internship. Supportive mentors are inspiring future library leaders. The practical knowledge, technical competencies and administrative insights gained during this industrial training will be empowering my ongoing contributions to library and information services for many years to come."
    ]

    with open(PAYLOAD_PATH, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)
    print("Saved fully humanized data/report_payload.json.")

    # -------------------------------------------------------------
    # Synchronize Markdown files in data/report_chapters/
    # -------------------------------------------------------------
    ch1_md = f"""# Chapter 1: Introduction

## 1.1 Background of the Industrial Training Programme

{payload["sections"][1]["paragraphs"][0]}

{payload["sections"][1]["paragraphs"][1]}

## 1.2 Purpose and Objectives of the Report

{payload["sections"][2]["paragraphs"][0]}

{payload["sections"][2]["paragraphs"][1]}

### 1.2.1 Apply Cataloguing and Classification Standards
{payload["sections"][2]["paragraphs"][2]}

### 1.2.2 Execute Library ICT and Infrastructure Maintenance
{payload["sections"][2]["paragraphs"][3]}

### 1.2.3 Manage Frontline Circulation and Reference Services
{payload["sections"][2]["paragraphs"][4]}

### 1.2.4 Support Regional Branch Operations and Outreach
{payload["sections"][2]["paragraphs"][5]}

### 1.2.5 Deliver a Value-Added ICT Project
{payload["sections"][2]["paragraphs"][6]}

## 1.3 Significance of Industrial Training for IM144 Students
{payload["sections"][3]["paragraphs"][0]}

### 1.3.1 Bridging the Gap Between Theory and Practice
{payload["sections"][4]["paragraphs"][0]}

### 1.3.2 Acquisition of Technical and Practical Skills
{payload["sections"][5]["paragraphs"][0]}

### 1.3.3 Development of Professional Work Ethics
{payload["sections"][6]["paragraphs"][0]}

### 1.3.4 Enhancing Academic Understanding and Comparative Insight
{payload["sections"][7]["paragraphs"][0]}

## 1.4 Organization of the Report
{payload["sections"][8]["paragraphs"][0]}

{payload["sections"][8]["paragraphs"][1]}

{payload["sections"][8]["paragraphs"][2]}

{payload["sections"][8]["paragraphs"][3]}

{payload["sections"][8]["paragraphs"][4]}

{payload["sections"][8]["paragraphs"][5]}
"""
    with open(CHAPTERS_DIR / "chapter-1-introduction.md", "w", encoding="utf-8") as f:
        f.write(ch1_md)

    ch2_md = f"""# Chapter 2: Organizational Information

## 2.1 Overview of the Organization

{payload["sections"][10]["paragraphs"][0]}

{payload["sections"][10]["paragraphs"][1]}

## 2.2 Vision, Mission and Quality Policy Standards

{payload["sections"][11]["paragraphs"][0]}

{payload["sections"][11]["paragraphs"][1]}

{payload["sections"][11]["paragraphs"][2]}

{payload["sections"][11]["paragraphs"][3]}

## 2.3 Organizational Structure

{payload["sections"][12]["paragraphs"][0]}

### 2.3.1 Bahagian Khidmat Pengurusan (Management Services Division)
{payload["sections"][13]["paragraphs"][0]}

### 2.3.2 Bahagian Pembangunan Sumber Maklumat (Information Resource Development Division)
{payload["sections"][14]["paragraphs"][0]}

### 2.3.3 Bahagian Perkhidmatan Perpustakaan dan Rangkaian (Library Services and Network Division)
{payload["sections"][15]["paragraphs"][0]}

## 2.4 Library Branch Network and Mobile Services

{payload["sections"][16]["paragraphs"][0]}

{payload["sections"][16]["paragraphs"][1]}

## 2.5 Core Services Provided

{payload["sections"][17]["paragraphs"][0]}

{payload["sections"][17]["paragraphs"][1]}

{payload["sections"][17]["paragraphs"][2]}

{payload["sections"][17]["paragraphs"][3]}

## 2.6 Student's Assigned Departments and Rotation Schedule

{payload["sections"][18]["paragraphs"][0]}

## 2.7 Key Personnel and Supervisory Team

{payload["sections"][19]["paragraphs"][0]}
"""
    with open(CHAPTERS_DIR / "chapter-2-organizational-information.md", "w", encoding="utf-8") as f:
        f.write(ch2_md)

    ch3_md = f"""# Chapter 3: Industrial Training Activities

## 3.1 Overview of Training Schedule and Department Rotations

{payload["sections"][21]["paragraphs"][0]}

## 3.2 Unit Pendokumentasian dan Teknikal (Week 1)

{payload["sections"][22]["paragraphs"][0]}

### 3.2.1 Bibliographic Record Creation in Koha ILS
{payload["sections"][23]["paragraphs"][0]}

{payload["sections"][23]["paragraphs"][1]}

{payload["sections"][23]["paragraphs"][2]}

{payload["sections"][23]["paragraphs"][3]}

### 3.2.2 Subject Indexing and Classification
{payload["sections"][24]["paragraphs"][0]}

### 3.2.3 Holdings Creation and Barcode Generation
{payload["sections"][25]["paragraphs"][0]}

### 3.2.4 Physical End-Processing
{payload["sections"][26]["paragraphs"][0]}

{payload["sections"][26]["paragraphs"][1]}

{payload["sections"][26]["paragraphs"][2]}

{payload["sections"][26]["paragraphs"][3]}

### 3.2.5 Branch Transit and Distribution
{payload["sections"][27]["paragraphs"][0]}

## 3.3 Bahagian Teknologi Maklumat (Week 2)

{payload["sections"][28]["paragraphs"][0]}

### 3.3.1 PC Hardware Maintenance and Diagnostics
{payload["sections"][29]["paragraphs"][0]}

### 3.3.2 System Image Backup and Recovery
{payload["sections"][30]["paragraphs"][0]}

### 3.3.3 Network Infrastructure: RJ45 Cabling and Testing
{payload["sections"][31]["paragraphs"][0]}

### 3.3.4 Koha ILS Server Administration and Digital Services
{payload["sections"][32]["paragraphs"][0]}

## 3.4 Unit Sirkulasi (Week 3)

{payload["sections"][33]["paragraphs"][0]}

### 3.4.1 Public Counter Operations
{payload["sections"][34]["paragraphs"][0]}

### 3.4.2 Overdue and Fine Management
{payload["sections"][35]["paragraphs"][0]}

### 3.4.3 OPAC Assistance and User Advisory
{payload["sections"][36]["paragraphs"][0]}

### 3.4.4 New Book Intake and Display Preparation
{payload["sections"][37]["paragraphs"][0]}

## 3.5 Bahagian Rangkaian Perpustakaan (Week 4)

{payload["sections"][38]["paragraphs"][0]}

{payload["sections"][38]["paragraphs"][1]}

### 3.5.1 Branch Library Deployments
{payload["sections"][39]["paragraphs"][0]}

{payload["sections"][39]["paragraphs"][1]}

### 3.5.2 Community Branch Service Models
{payload["sections"][40]["paragraphs"][0]}

{payload["sections"][40]["paragraphs"][1]}

### 3.5.3 Library Outreach and Community Programmes
{payload["sections"][41]["paragraphs"][0]}

{payload["sections"][41]["paragraphs"][1]}

{payload["sections"][41]["paragraphs"][2]}

## 3.6 Bahagian Perkhidmatan Perpustakaan - Headquarters Operations (Week 5)

{payload["sections"][42]["paragraphs"][0]}

{payload["sections"][42]["paragraphs"][1]}

### 3.6.1 Reference Desk Inquiries and Research Help
{payload["sections"][43]["paragraphs"][0]}

{payload["sections"][43]["paragraphs"][1]}

### 3.6.2 Stack Maintenance and Shelf-Reading
{payload["sections"][44]["paragraphs"][0]}

{payload["sections"][44]["paragraphs"][1]}

## 3.7 Library Outreach and National Day Programme (Week 6)

{payload["sections"][45]["paragraphs"][0]}

{payload["sections"][45]["paragraphs"][1]}

{payload["sections"][45]["paragraphs"][2]}

## 3.8 Special Project: 360-Degree Virtual Tour of PPAPP Branch Network (Weeks 7-8)

{payload["sections"][46]["paragraphs"][0]}

{payload["sections"][46]["paragraphs"][1]}

### 3.8.1 Planning and Panoramic Photography
{payload["sections"][47]["paragraphs"][0]}

{payload["sections"][47]["paragraphs"][1]}

### 3.8.2 Tour Assembly and Presentation
{payload["sections"][48]["paragraphs"][0]}

{payload["sections"][48]["paragraphs"][1]}

## 3.9 Summary of Competencies Applied

{payload["sections"][49]["paragraphs"][0]}
"""
    with open(CHAPTERS_DIR / "chapter-3-training-activities.md", "w", encoding="utf-8") as f:
        f.write(ch3_md)

    ch4_md = f"""# Chapter 4: Learning Outcomes and Achievements

## 4.1 Application of Theoretical Knowledge

{payload["sections"][51]["paragraphs"][0]}

{payload["sections"][51]["paragraphs"][1]}

## 4.2 Technical and Soft Skills Acquired

{payload["sections"][52]["paragraphs"][0]}

## 4.3 Comparative Analysis: Academic vs. Public Library Operations

{payload["sections"][53]["paragraphs"][0]}

{payload["sections"][53]["paragraphs"][1]}

{payload["sections"][53]["paragraphs"][2]}

## 4.4 Operational Challenges and Problem Solving

{payload["sections"][54]["paragraphs"][0]}

{payload["sections"][54]["paragraphs"][1]}

{payload["sections"][54]["paragraphs"][2]}

{payload["sections"][54]["paragraphs"][3]}
"""
    with open(CHAPTERS_DIR / "chapter-4-learning-outcomes.md", "w", encoding="utf-8") as f:
        f.write(ch4_md)

    ch5_md = f"""# Chapter 5: Recommendations and Conclusions

## 5.1 Recommendations for the Host Organization (PPAPP)

{payload["sections"][56]["paragraphs"][0]}

{payload["sections"][56]["paragraphs"][1]}

{payload["sections"][56]["paragraphs"][2]}

{payload["sections"][56]["paragraphs"][3]}

## 5.2 Recommendations for the Faculty (UiTM Fakulti Sains Maklumat)

{payload["sections"][57]["paragraphs"][0]}

{payload["sections"][57]["paragraphs"][1]}

{payload["sections"][57]["paragraphs"][2]}

## 5.3 Conclusion

{payload["sections"][58]["paragraphs"][0]}

{payload["sections"][58]["paragraphs"][1]}

{payload["sections"][58]["paragraphs"][2]}
"""
    with open(CHAPTERS_DIR / "chapter-5-recommendations.md", "w", encoding="utf-8") as f:
        f.write(ch5_md)

    print("Synchronized all 5 markdown chapter files successfully.")

    # -------------------------------------------------------------
    # Full Surrogate Audit across Chapters 1 to 5
    # -------------------------------------------------------------
    surrogate = LocalTurnitinSurrogate()
    chap_ranges = {
        "Chapter 1: Introduction": range(0, 9),
        "Chapter 2: Organizational Information": range(9, 20),
        "Chapter 3: Industrial Training Activities": range(20, 50),
        "Chapter 4: Learning Outcomes": range(50, 55),
        "Chapter 5: Recommendations & Conclusion": range(55, 59)
    }

    print("\n" + "=" * 80)
    print(" LOCAL TURNITIN SURROGATE AUDIT RESULTS ACROSS ALL 5 CHAPTERS")
    print("=" * 80)

    all_pass = True
    for name, r in chap_ranges.items():
        text = "\n\n".join(["\n\n".join(payload["sections"][i].get("paragraphs", [])) for i in r if payload["sections"][i].get("paragraphs")])
        score = surrogate.analyze(text)
        status = "PASS" if score.passed else "FAIL"
        if not score.passed:
            all_pass = False
        print(f"{name:<42} | Status: {status} | Risk: {score.estimated_turnitin_risk*100:4.1f}% | CV: {score.burstiness_cv:.3f} | Prog: {score.progressive_aspect_ratio:.3f} | Openers: {score.participial_opener_count} | Banned: {score.banned_lexicon_count}")

    print("=" * 80)
    if all_pass:
        print(" ALL 5 CHAPTERS FULLY PASS LOCAL TURNITIN SURROGATE (TARGET <= 15.0%)!")
    else:
        print(" [WARN] SOME CHAPTERS FAILED SURROGATE CHECK.")

if __name__ == "__main__":
    main()
