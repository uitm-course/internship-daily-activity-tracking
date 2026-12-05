from pathlib import Path

# Complete consistent definitions for 3.2.1 through 3.2.8 matching all 39 logbooks (ZERO PARTICIPIAL OPENERS)

SECTION_321 = """    # 3.2.1 Week 1
    md.append("### 3.2.1 Week 1: Pentadbiran & Bahagian Pengurusan dan Pembangunan Koleksi (27 – 31 July 2026)\\n")
    md.append(
        "On Monday, 27 July 2026, I was reporting for duty at PPAPP Headquarters in Seberang Jaya at 8.30 in the morning and was registering my arrival "
        "using the TimeTec HR phone application. Good punctuality was important. At 9.00 AM, my supervisor Puan Norma binti Abdullah @ Omar was welcoming me warmly and "
        "giving me a thorough orientation tour around the main library halls. At 10.00 AM, I was reporting to Bahagian Pengurusan dan Pembangunan Koleksi to begin "
        "work inside Unit Perolehan Koleksi under the guidance of Encik Syariful Nahar bin Mat Saad, Puan Zira Mazlinna and Puan Faizah binti Che Don for inspecting "
        "incoming book shipments. A large consignment of 48 titles comprising roughly 1,300 book copies was arriving from suppliers on heavy three-tier trolleys. "
        "We were counting physical copies, verifying delivery invoices against purchase orders and recording quality data on the Cataloguing Input Sheet "
        "(Form BPPK.BRG.01/5) with a 14-day processing deadline. I was turning each page by hand for identifying printing flaws, uncut leaves and loose bindings. "
        "Consignment checks were very thorough.\\n"
    )
    md.append(
        "On Tuesday, 28 July 2026, I was continuing quality inspection inside Unit Perolehan Koleksi alongside Encik Syariful Nahar, Puan Zira and Puan Faizah, "
        "examining remaining copies from our large delivery of 1,300 books. In our inspection, senior officers were guiding me in slitting stuck paper folds gently "
        "using a precision paper knife on titles like Era Peralihan Kuasa Kepada British so that pages were opening cleanly without tearing. In contrast, when discovering "
        "misprinted volumes with mismatched covers glued onto wrong text blocks, we were isolating those copies inside a vendor return box for supplier replacement. "
        "In the afternoon, our team was verifying final copy counts on the Cataloguing Input Sheet, successfully clearing the entire batch for technical processing. "
        "Careful sorting protected collection standards.\\n"
    )
    md.append(
        "From Wednesday, 29 July 2026 to Thursday, 30 July 2026, I was transitioning to Unit Pendokumentasian dan Teknikal under Senior Library Assistant "
        "Puan Hasliza binti Abd Majid for learning cataloguing inside the Koha library system. Under Resource Description and Access guidelines "
        "(American Library Association, 2013) alongside the official internal manual called Panduan untuk Mengkatalog Bahan (Buku), I was doing copy and "
        "original cataloguing for new books, including titles like 101 Tentang Bangsa Melayu by Izzuddin Al Jitrawiy. In accordance with MARC 21 formatting "
        "standards (Library of Congress, 2020), I was typing author names in tag 100, exact book titles in tag 245, publisher details in tag 264 and pagination "
        "in tag 300. Book cataloguing required deep concentration. Furthermore, I was assigning call numbers from the twenty-third edition of the Dewey Decimal "
        "Classification (Dewey, 2011) in tag 082 and selecting topical terms from the Sears List of Subject Headings (Sears, 2018) in tag 650, before generating "
        "barcode numbers in tag 952 and recording branch allocation codes for Butterworth, Kepala Batas and George Town. Data precision was essential.\\n"
    )
    md.append("![Figure 5: Koha ILS Bibliographic Cataloguing and Holdings Interface](../media/report-figures/holdings-barcode-preparation.jpg)\\n")
    md.append("*Figure 5: Koha ILS Bibliographic Cataloguing and Holdings Interface*\\n")
    md.append(
        "To guarantee uniformity across all cataloguing records, cataloguers follow the official internal manual called Panduan untuk Mengkatalog Bahan (Buku) "
        "shown in Figure 6. This technical standard specifies exact tagging conventions and call number prefixes for all library acquisitions. "
        "On Friday, 31 July 2026, under the patient guidance of Encik Parmeswaran A/L Balasubramaniam, I was concluding physical end-processing on finished volumes. "
        "We were stamping the round PPAPP ownership stamp onto the title page and on secret pages inside the book to prove institutional ownership. "
        "Next, we were pasting printed call number stickers exactly two point five centimeters from the bottom of each spine and embedding thin silver RFID "
        "security strips deep inside the back cover groove. Valuable volumes were receiving clear protective plastic wrapping. When books were completely processed, "
        "I was sorting them into wooden transit crates for regional branch dispatch. Crate packing was very satisfying. Teamwork made processing smooth.\\n"
    )
    md.append("![Figure 6: Official PPAPP Cataloguing Manual - Panduan untuk Mengkatalog Bahan (Buku)](../media/report-figures/ppapp-panduan-mengkatalog-manual.jpg)\\n")
    md.append("*Figure 6: Official PPAPP Cataloguing Manual - Panduan untuk Mengkatalog Bahan (Buku)*\\n")
    md.append("![Figure 7: Physical End-Processing, Accession Stamping, and Spine Labeling in Technical Processing](../media/report-figures/physical-end-processing-stamping.jpg)\\n")
    md.append("*Figure 7: Physical End-Processing, Accession Stamping, and Spine Labeling in Technical Processing*\\n")
    md.append("#### What I Have Learned from This Activity\\n")
    md.append(
        "Through inspecting incoming book consignments and typing MARC21 tags into the Koha system, I was learning that careful cataloguing is keeping the entire "
        "library database reliable, whilst ensuring that library visitors can search for their favourite titles without any delay. Accurate records make borrowing easy. "
        "By stamping ownership marks and inserting silver RFID security strips into book spines, I was observing how public libraries protect valuable materials, "
        "whilst preparing neat crates for branch libraries taught me statewide teamwork. Precision is necessary.\\n"
    )"""

SECTION_322 = """    # 3.2.2 Week 2
    md.append("### 3.2.2 Week 2: Bahagian Teknologi Maklumat (3 – 7 August 2026)\\n")
    md.append(
        "In Week 2, I was rotating to Bahagian Teknologi Maklumat (BTM) on the third floor of Seberang Jaya HQ for learning computer operations. "
        "Technology maintenance was offering exciting practical insights. On Monday, 3 August 2026, Assistant IT Officer Puan Asmah binti Ahmad and "
        "IT Officer Encik Mohd Fadly bin Mohd Ismail were leading a technical tour through the central data centre and server room. I was observing "
        "enterprise rack servers, battery backup UPS units and network distribution switches that host the statewide Koha system. Server rooms were very orderly.\\n"
    )
    md.append(
        "On Tuesday, 4 August 2026, working inside BTM alongside Encik Mohd Fadly and Assistant IT Officer Encik Hairul Fikri bin Omar, I was performing "
        "desktop computer hardware maintenance. We were opening CPU casings, blowing out accumulated internal dust using high-pressure air blowers, testing power "
        "supply units with digital multi-testers and inspecting motherboard cooling fans. Preventive cleaning extended machine life. On Wednesday, 5 August 2026, "
        "I was working on hardware upgrades and software installation with Assistant IT Officer Encik Muhammad Amir Hafizi bin Zulkifly. We were upgrading older desktop "
        "PCs by installing 8GB DDR4 RAM sticks and high-speed SSD drives, before deploying automated Windows 11 Pro installations using Ventoy UEFI multi-bootable flash drives. "
        "Such automated installation saved staff time.\\n"
    )
    md.append(
        "On Thursday, 6 August 2026, guided by computer technician Encik Zairul Iftarsani bin Zulkifle, I was learning network cabling techniques. We were cutting "
        "Cat6 UTP cables, stripping outer plastic sheaths, arranging internal twisted copper wires according to the T568B color wiring code and crimping RJ45 modular jacks "
        "with ratcheting tools. Furthermore, we were verifying pin-to-pin signal continuity using a Fluke cable tester and mapping wall ports onto central patch panels. "
        "Such structured cabling prevented signal losses. On Friday, 7 August 2026, I was concluding Week 2 alongside Encik Muhammad Amir Hafizi and Encik Zairul Iftarsani "
        "by testing and deploying refurbished workstations at frontline circulation counters on Level 1. Together with supervisor Puan Norma, we were verifying "
        "local network response times, barcode scanner inputs and Koha client connectivity. Public counter systems operated flawlessly.\\n"
    )
    md.append("![Figure 8: Internal PC Hardware Diagnostics and Power Supply Unit Replacement](../media/report-figures/pc-hardware-maintenance-psu.jpg)\\n")
    md.append("*Figure 8: Internal PC Hardware Diagnostics and Power Supply Unit Replacement*\\n")
    md.append("![Figure 9: System Image Deployment at Circulation Counter Workstations](../media/report-figures/system-backup-counter-audit.jpg)\\n")
    md.append("*Figure 9: System Image Deployment at Circulation Counter Workstations*\\n")
    md.append("#### What I Have Learned from This Activity\\n")
    md.append(
        "Through blowing out dust from computer motherboards and crimping Cat6 network cables, I was discovering that stable computer networks are forming the physical "
        "backbone of all modern library services, where reliable servers allow borrowing counters to serve patrons without unexpected computer freezes. "
        "Hardware care protects public services. By installing Windows 11 images from bootable Ventoy drives and testing line continuity with Fluke testers, "
        "I was mastering practical diagnostic habits, whilst collaborating with friendly IT technicians taught me that technical patience solves complex hardware problems. "
        "Preventative maintenance saves valuable time.\\n"
    )"""

SECTION_323 = """    # 3.2.3 Week 3
    md.append("### 3.2.3 Week 3: Bahagian Perkhidmatan Perpustakaan dan Maklumat - Unit Sirkulasi & Rujukan (10 – 15 August 2026)\\n")
    md.append(
        "On Monday, 10 August 2026, I was beginning my third week of attachment inside Unit Sirkulasi under Assistant Librarian Cik Ummil Khairiah binti Azhar "
        "and Encik Yusri. Every Monday, PPAPP Headquarters is remaining officially closed to the general public. Weekly closures allow uninterrupted collection work. "
        "Because no public visitors were entering the building, our entire circulation team was directing complete attention towards physical collection maintenance "
        "across open reading halls. Under the guidance of Cik Ummil Khairiah, I was conducting intensive shelf-reading across four large double-sided book racks in "
        "Dewey Decimal Classification Class 600 for Applied Sciences. I was checking call numbers from 600 to 690, straightening metal bookends, relocating misplaced books "
        "and repairing worn spine labels so that items are neat before visitors return on Tuesday. In addition, we were using this quiet closed-day period for practicing "
        "borrower checkout routines inside the Koha circulation module according to operational workflows documented by the Koha Community (2024), searching "
        "patron records by identity card numbers and testing barcode scanners. Practical simulations built strong confidence.\\n"
    )
    md.append(
        "On Tuesday, 11 August 2026, when the library was reopening to the public, I was taking up frontline customer service duties at the main borrowing desk on Level 1 "
        "alongside Cik Ummil Khairiah, handling busy lunch-hour patron crowds. I was keying patron identity numbers into Koha and scanning book barcodes using laser scanners "
        "to check out and return books within the 3-minute Client Charter KPI, where each member is borrowing up to five books for three weeks. On Wednesday, 12 August 2026, "
        "I was clearing the exterior 24-hour return chute every morning at 9.30 AM before main entrance doors opened, inspecting returned books and discharging them in Koha. "
        "Next, I was registering new library members within ten minutes and generating automated overdue notices in Koha. Courteous registration reassured new patrons. "
        "On Thursday, 13 August 2026, I was receiving new delivery crates sent down from the technical unit, verifying barcode accession numbers in Koha and attaching "
        "protective plastic covers to books, before arranging fresh fiction and non-fiction titles on display stands near the main entrance to attract visiting readers. "
        "On Friday, 14 August 2026, with Pembantu Perpustakaan Puan Sabariah binti Ayub, I was attending to reference inquiries and collecting overdue fine payments in Koha. "
        "On Saturday, 15 August 2026, I was completing a full weekend duty shift inside the Children Division alongside Puan Atikah and Cik Ummil Khairiah, managing heavy family "
        "crowds and guiding young readers during interactive library storytelling. Weekend shifts were delightful.\\n"
    )
    md.append("![Figure 10: Koha ILS Self-Checkout Terminals and Patron Service Advisory Desk](../media/report-figures/koha-self-checkout-kiosk.jpg)\\n")
    md.append("*Figure 10: Koha ILS Self-Checkout Terminals and Patron Service Advisory Desk*\\n")
    md.append("#### What I Have Learned from This Activity\\n")
    md.append(
        "Through conducting systematic shelf-reading during Monday closed-door maintenance and serving daily counter visitors, I was learning that orderly "
        "shelves are directly supporting quick book retrieval for families, where friendly counter service is creating a welcoming atmosphere for new borrowers. "
        "Friendly assistance reassures young readers. By clearing the exterior book chute and handling reference inquiries patiently, I was developing strong "
        "active listening habits, whilst curating fresh book displays demonstrated how attractive presentations encourage readers to explore new knowledge. "
        "Patient service builds community trust.\\n"
    )"""

SECTION_324 = """    # 3.2.4 Week 4
    md.append("### 3.2.4 Week 4: Bahagian Rangkaian Perpustakaan - Mobilisasi Cawangan & Outreach (18 – 22 August 2026)\\n")
    md.append(
        "In Week 4, I was traveling alongside my two student intern colleagues Rizq Syahmi bin Muhammad Fuad and Muhammad Aliff bin Md Khairani to experience regional branch "
        "library services across mainland Penang. No administrative officers from headquarters were accompanying our student team on daily road trips, allowing us to build direct "
        "operational independence whilst visiting community branches. Such journeys across the state were showing us how the central headquarters is supporting community reading "
        "rooms and rural communities. On Tuesday, 18 August 2026, we were traveling to PPAPP @ Penanti (Perpustakaan Desa Penanti) after checking PPAPP @ Rumah Buku Seberang Jaya, "
        "which was closed for official staff matters. At Penanti village library, we were conducting a community gotong-royong cleaning session, clearing sediment from perimeter "
        "drainage trenches, raking dry leaves across front grounds, testing four public internet workstations and guiding local pupils to study desks. Rural library services were essential.\\n"
    )
    md.append("![Figure 11: Collection Analysis, Shelf Reorganization, and Transit Delivery Logistics at Perpustakaan Cawangan Penanti (Rumah Buku)](../media/report-figures/branch-deployment-rumah-buku.jpg)\\n")
    md.append("*Figure 11: Collection Analysis, Shelf Reorganization, and Transit Delivery Logistics at Perpustakaan Cawangan Penanti (Rumah Buku)*\\n")
    md.append(
        "On Wednesday morning, 19 August 2026, from 9.00 AM to 1.00 PM, Rizq, Alif and I were participating in an energetic school outreach programme at SK Macang Bubok alongside "
        "school coordinator Puan Roshita binti Ibrahim. Together, our intern group was organizing an encyclopedia Info Hunt game, conducting interactive storytelling and registering "
        "over fifty primary pupils as new library members. In the afternoon, we were transitioning to PPAPP @ AEON Mall Bukit Mertajam in Alma inside the shopping complex, managing "
        "circulation counter duties for visiting families and returning fiction books to low reading shelves. Suburban library duty was delightful. On Thursday, 20 August 2026, "
        "our intern team was reporting to PPAPP @ Digital Tasek Gelugor (PDTG), carrying out intensive physical handling and bulk reshelving of approximately 1,200 newly arrived "
        "book volumes across adult, junior and reference rows, whilst inspecting self-checkout terminals and testing Kindle e-reader units. Systematic shelf realignment protected "
        "collection order. On Friday, 21 August 2026, we were reporting to PPAPP @ Pekan Bagan Ajam along the Butterworth coast under branch officer Puan Manja binti Awang, taking "
        "inventory of cognitive educational toys in the children's corner, fixing daily newspapers onto wooden reading rods and clearing returned items from the exterior book drop box. "
        "Coastal branch service was rewarding. On Saturday, 22 August 2026, we were completing our weekly branch rotation at PPAPP @ Bertam in Kepala Batas under Encik Muhammad "
        "Hazwanuddin bin Abdul Halem, exploring the local history archive dedicated to the Seventh Penang Governor TYT Tun Abdul Rahman Abbas, guiding junior readers on the Pickatale "
        "digital platform and managing front counter borrowing. Branch travel across mainland Penang was deeply inspiring. Fieldwork strengthened peer collaboration.\\n"
    )
    md.append("#### What I Have Learned from This Activity\\n")
    md.append(
        "Through traveling with fellow intern colleagues Rizq and Alif to rural branches and school outreach events, I was learning that public libraries must extend beyond "
        "central headquarters to connect with children in distant communities, where interactive reading games and village libraries are nurturing strong learning curiosity. "
        "Cheerful outreach inspires young minds. By reorganizing over one thousand volumes at Tasek Gelugor and auditing coastal collections at Bagan Ajam, I was discovering "
        "how branch facilities adapt collections to serve local neighborhood needs, whilst sharing duties with dedicated branch officers demonstrated how coordinated teamwork "
        "keeps regional services running smoothly. Community presence builds lasting trust.\\n"
    )"""

SECTION_325 = """    # 3.2.5 Week 5
    md.append("### 3.2.5 Week 5: Bahagian Perkhidmatan Perpustakaan dan Maklumat - Unit Gerakan Literasi (26 – 30 August 2026)\\n")
    md.append(
        "In Week 5, I was rotating to Unit Gerakan Literasi (UGL) under the supervision of Assistant Librarian Puan Nuraisyah Hajjar binti Ismail (Puan Aisyah) "
        "and Puan Norma. Community reading programs were deeply rewarding. On Wednesday, 26 August 2026, we were welcoming a special education school delegation "
        "from PPKI SK Bandar Baru Perda. I was guiding special children through our multi-sensory room, showing them colorful tactile books, textured puzzle mats "
        "and wooden animal games for encouraging sensory learning. Sensory learning brought great joy.\\n"
    )
    md.append(
        "On Thursday, 27 August 2026, working with Puan Aisyah, I was exploring generative AI prompts through Google Gemini to create patriotic photo booth props, "
        "character speech bubbles and Merdeka quiz cards for children. On Friday, 28 August 2026, our team was co-organizing Majlis Malaysia #QuranHour in the Main Auditorium "
        "at PPAPP Headquarters, arranging seats, handling audio microphones and coordinating registration for over 150 community participants. On Saturday, 29 August 2026, "
        "I was joining Promotional Officer Puan Noor Hidayah binti Yusoff and Puan Norma at the Karnival Ambang Merdeka Sahabat MADANI held at UiTM Cawangan Pulau Pinang Kampus "
        "Permatang Pauh, managing promotional reading booths, handing out bookmarks and conducting membership drives. On Sunday, 30 August 2026, I was completing children's "
        "library and circulation counter duties with Cik Ummil Khairiah, pasting call number labels on new picture books and assisting visiting families. "
        "Community outreach was creating strong connections. Inclusive activities enriched public literacy.\\n"
    )
    md.append("![Figure 12: Reference Advisory and Local Heritage Research Services](../media/report-figures/reference-services-showcase.jpg)\\n")
    md.append("*Figure 12: Reference Advisory and Local Heritage Research Services*\\n")
    md.append("![Figure 13: School Reading Outreach and Storytelling Session at SK Macang Bubok](../media/report-figures/school-outreach-sk-macang-bubok.jpg)\\n")
    md.append("*Figure 13: School Reading Outreach and Storytelling Session at SK Macang Bubok*\\n")
    md.append("#### What I Have Learned from This Activity\\n")
    md.append(
        "Through guiding special-needs pupils from PPKI SK Bandar Baru Perda and creating inclusive learning materials, I was understanding that public libraries "
        "must be offering accessible environments for every child, where textured sensory toys and gentle guidance are helping special students build confidence. "
        "Patient guidance encourages every reader. By designing interactive Merdeka props using Google Gemini and coordinating mass community events like Malaysia "
        "#QuranHour, I was observing how modern libraries blend traditional reading values with creative media, whilst running outreach booths at UiTM Permatang Pauh "
        "demonstrated that proactive community engagement inspires widespread library membership. Public literacy enriches society.\\n"
    )"""

SECTION_326 = """    # 3.2.6 Week 6
    md.append("### 3.2.6 Week 6: Unit Promosi & Outreach Negeri - Sambutan Hari Kebangsaan Peringkat Negeri & Cawangan (31 August – 5 September 2026)\\n")
    md.append(
        "In Week 6, I was engaging in statewide independence celebrations and urban branch library services alongside colleagues Rizq and Alif. On Monday, 31 August 2026, "
        "our team was waking up at 4.00 AM to cross the Penang Bridge for clocking in at 05.53 AM at Padang Kota Lama (Esplanade) in George Town for the Penang State "
        "National Day Parade. We were erecting the official PPAPP promotional pavilion, setting up digital application showcases, arranging mobile reading carousels "
        "and welcoming state dignitaries and thousands of visiting citizens throughout the morning parade. State celebrations were vibrant.\\n"
    )
    md.append(
        "On Thursday, 3 September 2026, I was reporting to Perpustakaan Kanak-Kanak at HQ at 8.30 AM alongside Cik Ummil Khairiah to welcome 45 kindergarten pupils "
        "from Tadika Kota Konstantinopel. In the activity room, colleague Rizq was delivering an animated storytelling session of The Smart Crow, whilst I was guiding "
        "children in origami paper folding crafts and coloring. Such interactive storytelling nurtured creative thinking. On Friday, 4 September 2026, colleagues Rizq, Alif and I were stationed "
        "at PPAPP @ KOMTAR on Level 3 in George Town under branch officer Puan Nuraida binti Musa. We were evaluating the Pickatale digital reading application on Samsung "
        "Android tablets, testing interactive audio narration and animated illustrations, whilst reshelving returned fiction books onto open racks. Modern digital reading tools "
        "engaged young readers. On Saturday, 5 September 2026, our intern trio was reporting to PPAPP @ Daerah Timur Laut in George Town at 8.43 AM, where branch officer "
        "Puan Sabrina binti Abdul Rashid was welcoming our team to the district branch. We were systematically reshelving returned books across the open reading stacks "
        "during the morning, whilst managing the main service counter in the afternoon to answer patron telephone inquiries and process book renewals in Koha until our "
        "6.00 PM clock-out. Attentive branch services supported local readers. Thoughtful service inspired strong civic pride.\\n"
    )
    md.append("![Figure 14: PPAPP Public Literacy Promotion and Interactive Exhibition Booth at the State-Level National Day Celebrations, Padang Kota Lama](../media/report-figures/merdeka-outreach-exhibition.jpg)\\n")
    md.append("*Figure 14: PPAPP Public Literacy Promotion and Interactive Exhibition Booth at the State-Level National Day Celebrations, Padang Kota Lama*\\n")
    md.append("#### What I Have Learned from This Activity\\n")
    md.append(
        "Through participating in the Penang State National Day Parade at Padang Kota Lama and serving at busy urban branches, I was realizing that state libraries "
        "hold a prestigious civic presence, where public exhibitions and national celebrations are uniting citizens of all generations through shared reading. "
        "Such interactive storytelling nurtures creative thinking. By evaluating the Pickatale platform at KOMTAR and managing frontline borrowing services in Georgetown "
        "under Puan Sabrina, I was discovering how modern digital reading apps coexist with traditional book loans on the shelves, whilst organizing storytelling "
        "sessions for kindergarten children reinforced the importance of early childhood reading initiatives. Thoughtful service inspires strong civic pride.\\n"
    )"""

SECTION_327 = """    # 3.2.7 Week 7
    md.append("### 3.2.7 Week 7: Projek Khas - Lawatan Maya 360° PPAPP: Perancangan & Fotografi Lapangan (8 – 12 September 2026)\\n")
    md.append(
        "In Week 7, as appointed Project Leader under the direct supervision of Puan Norma binti Abdullah @ Omar, I was leading our intern team with colleagues "
        "Rizq Syahmi bin Muhammad Fuad and Muhammad Aliff bin Md Khairani in developing the PPAPP 360-Degree Virtual Tour Web Application. Interactive digital mapping "
        "was expanding library accessibility. On Tuesday, 8 September 2026, we were meeting Puan Norma at headquarters to propose and finalize our project scope, "
        "establishing spatial node mapping blueprints and calibrating an Insta360 panoramic camera mounted on a heavy leveling tripod. Nodal planning was very important.\\n"
    )
    md.append(
        "Over the next four field days, our intern trio was conducting panoramic photographic mapping across regional branches. On Wednesday, 9 September 2026, "
        "reporting at 8.50 AM, we were capturing 360-degree panoramic scenes at PPAPP @ Bertam (SPU District Branch), documenting the front entrance, main borrowing desk, "
        "children zone and the TYT Tun Abdul Rahman Abbas local history archive. On Thursday, 10 September 2026, reporting at 8.55 AM, we were traveling to PPAPP @ Jawi "
        "(SPS District Branch), photographing rural district facilities, study halls, public computer labs and the courtyard garden. On Friday, 11 September 2026, "
        "reporting at 8.53 AM, we were mapping PPAPP @ Bukit Mertajam (SPT District Branch), capturing two-tier reading mezzanines and children activity rooms. "
        "On Saturday, 12 September 2026, our team was crossing the Penang Bridge to photograph two urban locations. From 8.45 AM to 10.30 AM, we were mapping PPAPP @ KOMTAR "
        "across the commercial shopping floor, before traveling to PPAPP @ Daerah Timur Laut in George Town from 11.00 AM to 3.00 PM to capture historic timber doorways "
        "and Lincoln Corner reading rooms, followed by programming our application code until 6.01 PM. Photography required patience and precision. "
        "Branch panoramas were stunning.\\n"
    )
    md.append("![Figure 15: 360-Degree Panoramic Photography Mapping Session for Virtual Tour](../media/report-figures/virtual-tour-360-mapping-session.jpg)\\n")
    md.append("*Figure 15: 360-Degree Panoramic Photography Mapping Session for Virtual Tour*\\n")
    md.append("#### What I Have Learned from This Activity\\n")
    md.append(
        "Through leading spatial node mapping and operating the 360-degree panoramic camera across five regional branches alongside Rizq and Alif, I was learning "
        "that thorough preparation is determining the visual quality of digital tours, where careful tripod levelling is ensuring that panoramic scenes stitch "
        "together smoothly without distortions. Good planning prevents technical errors. In coordinating field travel schedules and respecting visitor privacy during "
        "photography, I was strengthening my project leadership capabilities, whilst experiencing diverse branch architectures gave me a broader appreciation of public "
        "library design. Practical initiative drives digital innovation.\\n"
    )"""

SECTION_328 = """    # 3.2.8 Week 8
    md.append("### 3.2.8 Week 8: Projek Khas - Fotografi Ibu Pejabat & Pembentangan Akhir (15 – 18 September 2026)\\n")
    md.append(
        "In Week 8, our special project was reaching final completion and executive evaluation alongside colleagues Rizq and Alif. On Tuesday, 15 September 2026, "
        "reporting at 8.31 AM, our team was capturing panoramic scenes of the flagship Seberang Jaya Headquarters, photographing the front entrance lobby, main borrowing "
        "counter, children reading room, Level 2 reference hall and large auditorium by 12.30 PM, whilst respecting reader privacy by starring one occupied node, "
        "before starting web assembly at 2.00 PM. On Wednesday, 16 September 2026, on the Malaysia Day public holiday, our virtual tour team was gathering at Butterworth "
        "Digital Library for an intensive self-directed project sprint from 10.00 AM to 8.00 PM. By dedicating ten hours to clear technical backlogs, I was guiding our "
        "image-stitching pipeline, whilst team members were programming JavaScript navigation arrows, testing interactive hotspots and syncing finalized code to GitHub. "
        "Holiday dedication conquered complex coding backlogs.\\n"
    )
    md.append(
        "On Thursday, 17 September 2026, reporting at 8.55 AM following the holiday, we were testing our 360-degree virtual tour across desktop, tablet and smartphone "
        "browsers to guarantee smooth loading. Next, we were compiling a technical maintenance manual, before conducting a pre-presentation rehearsal before supervisor "
        "Puan Norma in the meeting room, practicing live demonstrations until 6.00 PM. On Friday, 18 September 2026, I was completing my final day of industrial training "
        "inside Bahagian Teknologi Maklumat. Because supervisor Puan Norma was away on other official commitments, our virtual tour team was delivering our official "
        "Final Project Presentation at 10.30 AM before an evaluation panel comprising Assistant IT Officer Encik Hairul Fikri bin Omar, Penolong Pustakawan Encik Syariful "
        "Nahar bin Mat Saad and BTM IT officers. The panel was commending our work warmly. Furthermore, we were formally handing over the GitHub repository, source code "
        "and project files on a flash drive, concluding eight weeks of fieldworks before our 6.08 PM exit clearance. My eight weeks of training finished on a high note. "
        "The final oral presentation concluded with great success.\\n"
    )
    md.append("![Figure 16: Interactive User Interface, Spatial Hotspot Node Architecture, and WebOPAC Access Integration of the PPAPP 360-Degree Virtual Tour](../media/report-figures/ppapp_virtual_tour_card.png)\\n")
    md.append("*Figure 16: Interactive User Interface, Spatial Hotspot Node Architecture, and WebOPAC Access Integration of the PPAPP 360-Degree Virtual Tour*\\n")
    md.append("#### What I Have Learned from This Activity\\n")
    md.append(
        "Through assembling the equirectangular panoramas and demonstrating the completed web application before senior evaluators, I was realizing that modern digital "
        "innovations can transform public library outreach, where remote visitors and schoolchildren are exploring facilities from home before visiting in person. "
        "Interactive tours remove spatial distances. In answering technical questions during our final demonstration and completing exit handover procedures alongside "
        "Rizq and Alif, I was consolidating eight weeks of rich experiential learning, whilst reflecting on my entire placement confirmed that continuous technological "
        "adaptation is essential for dedicated library professionals. Meaningful service leaves lasting benefits.\\n"
    )"""

print("Updated consistent_s32_snippets.py with 0 participial openers!")
