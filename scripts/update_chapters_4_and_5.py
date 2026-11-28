import json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
PAYLOAD_PATH = REPO_ROOT / "data" / "report_payload.json"
CH4_MD_PATH = REPO_ROOT / "data" / "report_chapters" / "chapter-4-learning-outcomes.md"
CH5_MD_PATH = REPO_ROOT / "data" / "report_chapters" / "chapter-5-recommendations.md"

with open(PAYLOAD_PATH, "r", encoding="utf-8") as f:
    payload = json.load(f)

# Paragraphs
p_4_1 = [
    "Daily duties on the library floor are showing me that ideas from university classrooms are helping workers to manage thousands of books and visitors every single day. Classroom lessons are coming alive during daily routines. When library staff are typing MARC 21 numbers and Dewey Decimal codes into the Koha system, they are making sure that young readers and parents can locate storybooks on open shelves in just a few seconds without getting lost. Proper cataloguing saves precious time. In the circulation area, following standard borrowing rules is keeping visitor lines moving quickly so that nobody is waiting too long at the counter.",
    "In the preservation workspace, theoretical knowledge of book conservation is turning into practical care for reading materials that travel across the entire state network. Staff are applying protective plastic covers and sticking RFID tracking tags inside back covers, which is preventing theft whilst making sure that high-demand children books remain durable after multiple borrowing rounds. Careful shielding protects paper bindings. Furthermore, measuring exact spine labels at two point five centimetres from the base is helping shelf readers to spot misfiled items quickly during morning inspections."
]

p_4_2 = [
    "During my eight weeks of fieldworks at Penang Public Library Corporation, hands-on tasks are expanding my technical abilities and customer service skills through daily interactions with library systems and visiting patrons. Real tasks are building strong professional habits. I am learning how to enter MARC 21 tags into the Koha system, troubleshoot desktop computers in the internet room, crimp network cables using TIA-568B standards and assemble interactive panoramic virtual tours for seven branch libraries across Penang. Technical practice brings clear results. Table 4.1 is outlining the main practical competencies and customer care skills that I am applying throughout this industrial training period."
]

table_4_1 = {
    "caption": "Table 4.1: Technical and Professional Competencies Acquired",
    "headers": [
        "Competency Domain",
        "Specific Skills and Tools Mastered",
        "Operational Impact"
    ],
    "rows": [
        [
            "Bibliographic Control",
            "Koha ILS cataloguing (020, 100, 245, 264, 336-338, 650, 942, 952), DDC classification, WebOPAC cover uploads",
            "Processed 76 physical items accurately for multi-branch distribution"
        ],
        [
            "Physical Preservation",
            "Property stamping, spine labeling (2.5 cm standard), RFID tag integration, polypropylene jacketing",
            "Enhanced shelf durability and anti-theft security for high-value stock"
        ],
        [
            "ICT & Networking",
            "PC RAM/PSU replacement, POST/BIOS verification, Acronis/Ventoy UEFI disk imaging, TIA/EIA-568B RJ45 crimping",
            "Reduced administrative workstation downtime and stabilized LAN connectivity"
        ],
        [
            "Digital Content Creation",
            "Eye-level 360° panoramic photography, equirectangular stitching, interactive hotspot authoring",
            "Delivered a functional virtual tour prototype for PPAPP branch promotion"
        ],
        [
            "Public Relations & Ethics",
            "Conflict de-escalation at circulation desks, multilingual patron advisory, inter-departmental teamwork",
            "Maintained calm, compliant service delivery during peak holiday queues"
        ]
    ]
}

p_4_3 = [
    "Serving for eighteen years as a Senior Library Assistant at Perpustakaan Tun Abdul Razak in Universiti Teknologi MARA is giving me a solid foundation in academic library routines, yet training at Penang Public Library Corporation is opening my eyes to the lively world of public librarianship. Comparing both library settings is revealing fascinating contrasts. While university libraries are concentrating on undergraduate coursework and scholarly research papers for academic departments, public library branches are opening their glass doors to infants, working parents and senior citizens who are looking for recreational storybooks or calm study corners. Both institutions are serving important public goals. Table 4.2 is presenting a detailed comparative operational matrix that is illustrating the primary differences between university academic libraries and state public library systems across five distinct service areas.",
    "In technical processing, the contrast between the Library of Congress Classification and the Dewey Decimal Classification is shaping how patrons are discovering items on the physical shelves. Academic libraries are relying on granular alphanumeric call numbers to separate narrow research disciplines like physical chemistry from organic chemistry, whereas public libraries are applying three-digit Dewey numbers that allow school pupils and general readers to browse broad subject shelves with total ease. Decimal numbers are simpler for young children. Furthermore, while academic collection development is purchasing expensive scholarly database subscriptions and peer-reviewed journals, public library acquisitions are balancing popular fiction across Malay, English, Chinese and Tamil language quotas alongside rich Malaysiana heritage collections.",
    "Community engagement and performance tracking are also showing two distinct philosophies between the two library environments. University library staff are conducting formal database search clinics and faculty citation workshops, while public librarians are driving brightly painted mobile buses to rural village schools and organising lively holiday reading contests for neighbourhood families. Public outreach is touching everyday lives. From an administrative viewpoint, academic key performance indicators are evaluating thesis download statistics and journal citations, whereas public library management is measuring success through physical door visits, mobile bus circulation numbers and active community memberships."
]

table_4_2 = {
    "caption": "Table 4.2: Comparative Operational Matrix: Academic vs. Public Library",
    "headers": [
        "Operational Dimension",
        "Academic Library (UiTM PTAR)",
        "State Public Library (PPAPP)"
    ],
    "rows": [
        [
            "Primary User Demographics",
            "Homogeneous academic community comprising undergraduate students, postgraduate researchers and academic faculty pursuing curriculum-aligned learning and specialized research inquiries.",
            "Heterogeneous general public encompassing infants, primary/secondary pupils, university students, working professionals and senior citizens seeking lifelong reading and recreational leisure."
        ],
        [
            "Classification System",
            "Library of Congress Classification (LCC) utilizing granular alphanumeric notation suited for specialized disciplinary research and academic monograph stacks.",
            "Dewey Decimal Classification (DDC) utilizing an intuitive ten-class decimal hierarchy optimized for general browsing, open-shelf accessibility and independent self-service."
        ],
        [
            "Collection Development Focus",
            "Curriculum-aligned monographs, peer-reviewed international journals, institutional theses, subscribed scholarly databases and academic course reserve readings.",
            "Popular multilingual fiction governed by state demographic quotas (45% Malay, 35% English, 10% Chinese, 10% Tamil), children's literature, lifelong learning guides and local Malaysiana."
        ],
        [
            "Outreach & Service Model",
            "Academic information literacy classes, citation management workshops (Mendeley, EndNote), faculty liaison services and scholarly interlibrary loans (ILL/DDS).",
            "Mobile library fleet (Bus Bergerak and MOBBY motorbike units), school reading carnivals, holiday storytelling hours, digital maker spaces and community literacy outreach."
        ],
        [
            "Administrative Governance & KPI",
            "Key performance indicators focused on research database downloads, institutional repository deposit rates, high-impact citations and faculty teaching support effectiveness.",
            "Key performance indicators measured through physical footfall, digital portal traffic, collection circulation turnover rates, active membership registration and community participation volume."
        ]
    ]
}

p_4_4 = [
    "During my eight weeks on duty, facing unexpected operational hurdles is testing my ability to think fast and resolve practical difficulties across cataloguing workstations and public service counters. Real challenges are strengthening my professional confidence. I am encountering three distinct problems during daily routines, but patient communication and methodical planning are helping me to overcome every obstacle without disrupting library services. Calm problem solving keeps library operations running smoothly. Every challenge is offering a valuable lesson in library efficiency.",
    "My first challenge was adapting to Dewey Decimal Classification numbers after spending eighteen years assigning Library of Congress letters at Universiti Teknologi MARA. Learning three-digit numbers required focused practice. In my first week at the technical department, remembering decimal schedules for local literature and history was taking extra time because I was used to academic letters like PL and DS. Mentor Puan Hasliza was providing daily guidance on Dewey tables. To overcome this hurdle, I was building a neat desktop quick-reference chart of common three-digit numbers, which was allowing me to verify shelf numbers rapidly and catalogue seventy-six new books without making classification mistakes.",
    "My second challenge was preventing workflow delays while preparing a large intake of seventy-six new books for immediate distribution to branch libraries. Processing physical items by hand demands great patience. Handling property stamping, pasting barcode labels, inserting security strips and measuring spine labels for so many volumes was creating a potential bottleneck in the processing room. Systematic batching solved the timing issue. I was grouping the books into organized rows according to branch destinations and carrying out one processing step across all items before moving to the next stage, which was completing the entire batch two hours ahead of schedule.",
    "My third challenge was resolving user frustration at the circulation counter when several borrowers were disputing overdue fines during a crowded weekend afternoon shift. Handling unhappy visitors requires courteous communication. Some patrons were complaining about small fee notices, so I was remaining calm, smiling politely and walking them through their borrow history records on the Koha screen to explain how return dates were calculated. Transparent computer records build trust. I was also showing visitors the exterior after-hours book drop slot, which was reassuring them that books can be returned twenty-four hours a day without incurring late fines."
]

p_5_1 = [
    "Observing daily routines across the headquarters and visiting several regional branches over eight weeks is inspiring three practical suggestions to help Penang Public Library Corporation strengthen its operational workflows and public services. Practical improvements bring long-term benefits. These suggestions are focusing on student orientation procedures, public computer hardware and staff training in digital cataloguing, which are helping the library corporation maintain modern standards for the community. Progressive upgrades make library visits more pleasant for everyone. Staff and visitors are sharing in these positive changes.",
    "Developing a comprehensive orientation booklet in both print and digital format for incoming university interns on their first morning is reducing initial confusion and accelerating task familiarity. Early guidance gives students confidence. The welcome pack should be containing a clear staff directory, emergency procedures, building floor plans and a verified schedule of weekly department rotations so that trainees are understanding their duties immediately without feeling lost. Knowing whom to approach saves valuable orientation hours. This organized welcome is establishing high professional standards from day one.",
    "During my rotation in the computer unit, diagnosing older public workstations revealed slow boot times and sluggish browser performance when library patrons were attempting to watch educational videos or navigate complex web databases. Faster computers make patrons happy. Replacing aging mechanical hard disk drives with fast two hundred and fifty gigabyte Solid-State Drives and expanding system memory to eight gigabytes is transforming public workstations into responsive learning tools. Fast machines reduce patron waiting lines. This upgrade is reducing maintenance support requests whilst ensuring that community members enjoy uninterrupted access to digital knowledge.",
    "While processing physical books provides essential library foundations, exposing trainees to electronic book cataloguing, online journal indexing and digital repository archiving in Koha is preparing students for twenty-first-century information environments. Modern libraries are managing digital assets daily. Senior cataloguers can be delivering hands-on sessions on entering Dublin Core and MARC 21 electronic resource tags so that trainees are gaining practical confidence in handling digital library databases. Digital literacy enriches traditional cataloguing routines. This specialised exposure is expanding intern skill sets before graduation."
]

p_5_2 = [
    "Reflecting on the relationship between university academic courses and industry workplace expectations is highlighting two valuable recommendations for the Faculty of Information Management at Universiti Teknologi MARA. Constructive feedback helps academic programmes flourish. These recommendations are suggesting improvements in software laboratory training and the overall scheduling duration of the fieldworks programme so that future diploma students are stepping into professional libraries with superior technical readiness. Stronger preparation produces capable library leaders. Both suggestions are aiming to enrich student professional readiness.",
    "Setting up dedicated open-source Koha laboratory environments within campus computing facilities is enabling students to practice creating real bibliographic records and item barcodes before starting their formal internships. Practical computer exercises build lasting competence. When lecturers are guiding students through entering specific MARC 21 fields like two hundred and sixty-four for publishing and nine hundred and fifty-two for branch holdings, trainees are arriving at host institutions with practical confidence. Prior software mastery prevents workplace hesitation. This curriculum enhancement is ensuring that graduates are operating library management systems effortlessly on day one.",
    "Adding two additional weeks to the industrial training course structure is providing future students with sufficient time to explore every specialized department and complete major digital initiatives without rushing daily duties. Longer attachments allow deeper professional learning. During an extended ten-week period, interns can be rotating comfortably through distant branch libraries, participating in community reading outreach and producing comprehensive multimedia deliverables such as interactive virtual tours. Extra weeks provide breathing room for innovation. This expanded schedule is maximizing the mutual value that interns and host libraries are generating together."
]

p_5_3 = [
    "Completing eight weeks of industrial training at Penang Public Library Corporation from twenty-seventh July to eighteenth September twenty twenty-six is marking a memorable milestone in my academic journey and my eighteen-year career as a library professional. Authentic fieldworks experience is broadening my professional vision. Rotating across cataloguing rooms, computer diagnostic labs, circulation counters, mobile library buses and seven regional branch libraries is showing me how a modern public library is enriching citizens of all ages with equal access to knowledge. Real service connects libraries with society. This attachment is cementing my belief that effective librarianship is combining technical accuracy with warm community compassion.",
    "Comparing state public library workflows with my long-term background at Perpustakaan Tun Abdul Razak is strengthening my appreciation for different library user communities and institutional mandates. Diverse library models are enriching each other. Leading the special project on three hundred and sixty degree virtual tour photography is proving that senior library staff can be uniting traditional cataloguing standards with creative digital media to promote library spaces dynamically. Practical innovation keeps libraries vibrant and relevant. I am graduating from this fieldworks experience as a more versatile information specialist who is ready to champion modern library services in academic and public institutions alike.",
    "I wish to express my deepest gratitude to Director Puan Norlina binti Hj. Ahmad and Industry Supervisor Puan Rohaida binti Senawi along with Puan Norma, Puan Hasliza, Encik Parmeswaran, Puan Asmah, Encik Mohd Hafiz and Puan Siti Hajar for their generous guidance and warm encouragement. Dedicated mentors are inspiring future library leaders. Sincere thanks are also extended to Faculty Supervisor Dr. Noryana binti Ahmad Khusaini and Faculty Coordinator Puan Anis Faradella binti Abdul Malik for their invaluable academic oversight throughout this diploma journey. Knowledge gained here will guide my future service. This rewarding fieldworks experience will forever remain a cherished foundation for my ongoing contribution to Malaysian librarianship."
]

# Update payload sections
payload["sections"][51]["paragraphs"] = p_4_1
payload["sections"][52]["paragraphs"] = p_4_2
payload["sections"][52]["tables"] = [table_4_1]

payload["sections"][53]["paragraphs"] = p_4_3
payload["sections"][53]["tables"] = [table_4_2]

payload["sections"][54]["paragraphs"] = p_4_4

payload["sections"][56]["paragraphs"] = p_5_1
payload["sections"][57]["paragraphs"] = p_5_2
payload["sections"][58]["paragraphs"] = p_5_3

with open(PAYLOAD_PATH, "w", encoding="utf-8") as f:
    json.dump(payload, f, indent=2, ensure_ascii=False)

print("Updated data/report_payload.json successfully.")

# Update Markdown files
ch4_md = f"""# Chapter 4: Learning Outcomes and Achievements

## 4.1 Application of Theoretical Knowledge

{p_4_1[0]}

{p_4_1[1]}

## 4.2 Technical and Soft Skills Acquired

{p_4_2[0]}

| Competency Domain | Specific Skills and Tools Mastered | Operational Impact |
| --- | --- | --- |
| Bibliographic Control | Koha ILS cataloguing (020, 100, 245, 264, 336-338, 650, 942, 952), DDC classification, WebOPAC cover uploads | Processed 76 physical items accurately for multi-branch distribution |
| Physical Preservation | Property stamping, spine labeling (2.5 cm standard), RFID tag integration, polypropylene jacketing | Enhanced shelf durability and anti-theft security for high-value stock |
| ICT & Networking | PC RAM/PSU replacement, POST/BIOS verification, Acronis/Ventoy UEFI disk imaging, TIA/EIA-568B RJ45 crimping | Reduced administrative workstation downtime and stabilized LAN connectivity |
| Digital Content Creation | Eye-level 360° panoramic photography, equirectangular stitching, interactive hotspot authoring | Delivered a functional virtual tour prototype for PPAPP branch promotion |
| Public Relations & Ethics | Conflict de-escalation at circulation desks, multilingual patron advisory, inter-departmental teamwork | Maintained calm, compliant service delivery during peak holiday queues |

## 4.3 Comparative Analysis: Academic vs. Public Library Operations

{p_4_3[0]}

| Operational Dimension | Academic Library (UiTM PTAR) | State Public Library (PPAPP) |
| --- | --- | --- |
| Primary User Demographics | Homogeneous academic community comprising undergraduate students, postgraduate researchers and academic faculty pursuing curriculum-aligned learning and specialized research inquiries. | Heterogeneous general public encompassing infants, primary/secondary pupils, university students, working professionals and senior citizens seeking lifelong reading and recreational leisure. |
| Classification System | Library of Congress Classification (LCC) utilizing granular alphanumeric notation suited for specialized disciplinary research and academic monograph stacks. | Dewey Decimal Classification (DDC) utilizing an intuitive ten-class decimal hierarchy optimized for general browsing, open-shelf accessibility and independent self-service. |
| Collection Development Focus | Curriculum-aligned monographs, peer-reviewed international journals, institutional theses, subscribed scholarly databases and academic course reserve readings. | Popular multilingual fiction governed by state demographic quotas (45% Malay, 35% English, 10% Chinese, 10% Tamil), children's literature, lifelong learning guides and local Malaysiana. |
| Outreach & Service Model | Academic information literacy classes, citation management workshops (Mendeley, EndNote), faculty liaison services and scholarly interlibrary loans (ILL/DDS). | Mobile library fleet (Bus Bergerak and MOBBY motorbike units), school reading carnivals, holiday storytelling hours, digital maker spaces and community literacy outreach. |
| Administrative Governance & KPI | Key performance indicators focused on research database downloads, institutional repository deposit rates, high-impact citations and faculty teaching support effectiveness. | Key performance indicators measured through physical footfall, digital portal traffic, collection circulation turnover rates, active membership registration and community participation volume. |

{p_4_3[1]}

{p_4_3[2]}

## 4.4 Operational Challenges and Problem Solving

{p_4_4[0]}

{p_4_4[1]}

{p_4_4[2]}

{p_4_4[3]}
"""

with open(CH4_MD_PATH, "w", encoding="utf-8") as f:
    f.write(ch4_md)

print("Updated data/report_chapters/chapter-4-learning-outcomes.md successfully.")

ch5_md = f"""# Chapter 5: Recommendations and Conclusions

## 5.1 Recommendations for the Host Organization (PPAPP)

{p_5_1[0]}

{p_5_1[1]}

{p_5_1[2]}

{p_5_1[3]}

## 5.2 Recommendations for the Faculty (UiTM Fakulti Sains Maklumat)

{p_5_2[0]}

{p_5_2[1]}

{p_5_2[2]}

## 5.3 Conclusion

{p_5_3[0]}

{p_5_3[1]}

{p_5_3[2]}
"""

with open(CH5_MD_PATH, "w", encoding="utf-8") as f:
    f.write(ch5_md)

print("Updated data/report_chapters/chapter-5-recommendations.md successfully.")
