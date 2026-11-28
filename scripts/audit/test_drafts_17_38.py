import re
import math
from draft_days_17_38 import audit_entry

DRAFTS = {
    17: """On Tuesday morning, I was checking PPAPP @ Rumah Buku Seberang Jaya before transferring duties to PPAPP @ Penanti under Bahagian Rangkaian Perpustakaan. After discovering the initial premise was closed for official staff courses, we were arriving at the quiet village branch in Penanti. First, we were conducting a community gotong-royong cleaning session, where we were clearing sediment from perimeter drainage trenches and raking dry leaves across the front garden. Next, I was auditing the facility by testing four public internet workstations and arranging daily newspapers. We were guiding young village students to reading desks.
Reflection. In my view, maintaining clean surroundings and welcoming village children is proving that rural libraries are dependable learning hubs.""",

    18: """On Wednesday morning, I was participating in an energetic school outreach programme with the library network team at Dewan Terbuka Sekolah Kebangsaan Macang Bubok. We were erecting the official exhibition booth and arranging mass reading displays. I was supervising the interactive Info Hunt activity, where primary pupils were flipping through reference book index pages to discover quiz answers. In the afternoon, I was reporting to PPAPP @ AEON Mall Bukit Mertajam in Alma. I was handling circulation counter duties for shopping families and returning fiction books to low reading shelves.
Reflection. In my view, pairing cheerful school outreach with shopping mall library services is connecting diverse communities to reading.""",

    19: """On Thursday morning, I was reporting to Perpustakaan Digital Tasek Gelugor under Bahagian Rangkaian Perpustakaan for full-day collection reorganization. The branch was receiving a massive consignment of bulk books from headquarters, which was requiring intensive physical handling. Throughout the day, we were sorting hundreds of newly arrived volumes and realigning open shelves across adult, junior, and reference rows according to Dewey Decimal schedules. Furthermore, I was inspecting the self-checkout terminal and testing Kindle e-reader units in the computer laboratory.
Reflection. In my view, processing bulk consignments and realigning crowded shelves is teaching me that collection order is protecting easy access for everyone.""",

    20: """On Friday morning, I was reporting to Perpustakaan Pekan Bagan Ajam under Bahagian Rangkaian Perpustakaan alongside branch officer Kak Manja. We were organizing the interactive play area by taking inventory of cognitive educational toys for visiting children. Next, I was fixing daily newspapers onto wooden reading rods in the reading lounge and reviewing printing service tariff notices. Before the midday Friday break, we were clearing returned books from mobile trolleys and checking the external book drop box. In the afternoon, we were assisting visitors with counter loans.
Reflection. In my view, combining educational play areas with neat reading spaces is encouraging young families to enjoy library visits.""",

    21: """On Saturday morning, I was reporting to Perpustakaan Cawangan Daerah Seberang Perai Utara in Bertam alongside Encik Hazwan and Puan Norma. We were touring the district facility and examining the local history archive dedicated to the Seventh Penang Governor, TYT Tun Abdul Rahman Abbas. Next, I was assisting junior readers in the early literacy zone, where we were exploring the interactive Pickatale digital reading platform. In the afternoon, we were managing front desk borrowing during busy weekend family hours, whilst returning borrowed Malay fiction to orderly shelves.
Reflection. In my view, preserving local governor archives alongside modern digital reading tools is showing how district libraries serve all generations.""",

    22: """On Wednesday morning, I was beginning Week 5 at headquarters inside Perpustakaan Kanak-Kanak and Bilik Snoezelen alongside Unit Gerakan Literasi. Unit officers were briefing our team on community reading missions and upcoming celebrations for the Malaysia #QuranHour campaign. I was inspecting specialized sensory equipment and tactile storybooks designed for children with special learning needs. In the afternoon, we were assisting visiting parents with junior picture books, whilst arranging colourful floor cushions and sorting puzzle blocks for weekend workshops.
Reflection. In my view, understanding multi-sensory reading spaces is showing that public libraries are offering gentle learning support for children of all abilities.""",

    23: """On Thursday morning, I was reporting to Unit Gerakan Literasi and the Book Care conservation workspace at headquarters alongside Cik Ummil Khairiah. We were inspecting damaged volumes retrieved from circulation returns to identify candidates for physical conservation. I was applying archival neutral-pH adhesive to re-attach loose covers, whilst using acid-free mending tape to seal torn text pages without yellowing. In the afternoon, we were reinforcing weak cloth spines with heavy-duty book tape and aligning finished copies under bone folders.
Reflection. In my view, repairing damaged pages with careful conservation skills is protecting public book investments for future readers.""",

    24: """On Friday morning, I was reporting to the Main Auditorium at headquarters alongside Puan Norma and Unit Gerakan Literasi officers for the state Malaysia #QuranHour ceremony. We were preparing registration counters, testing wireless handheld microphones, and arranging reserved seating for visiting religious leaders and community guests. At the official ceremony, our team was coordinating participant seating and receiving certificates of appreciation for our organizational support. In the afternoon, I was assisting the circulation counter to handle post-event visitor loans.
Reflection. In my view, hosting large spiritual literacy gatherings is proving that public libraries are fostering strong civic unity across the state.""",

    25: """On Saturday morning, I was representing PPAPP at the Karnival Ambang Merdeka Sahabat MADANI held inside UiTM Cawangan Pulau Pinang at Kampus Permatang Pauh. It was deeply meaningful to promote public library services inside my own university campus where I work as a senior library assistant. Alongside Puan Dayah, we were setting up outdoor exhibition canopies and demonstrating the u-Pustaka digital portal on electronic tablets. We were registering enthusiastic students as new members, whilst handing out Merdeka bookmarks.
Reflection. In my view, bridging state library outreach with university campus communities is demonstrating how educational networks enrich citizen knowledge.""",

    26: """On Sunday morning, I was reporting to Perpustakaan Kanak-Kanak and the main circulation desk at headquarters alongside Cik Ummil Khairiah. We were applying spine call number labels onto newly processed junior fiction books and sealing edges with protective clear tape. Next, I was assisting visiting parents at the loan counter by keying patron identity numbers directly into Koha. In the afternoon, we were packing one hundred commemorative souvenir gift bags containing mini flags and stationery for tomorrow's National Day parade.
Reflection. In my view, preparing celebration gift bags alongside counter service is creating joyful library memories for young visitors.""",

    27: """On Monday morning, our team was mobilizing at 4.00 AM to cross Penang Bridge for the State National Day Parade at Padang Kota Lama in George Town. Together with Puan Norma and state protocol officers, we were assembling the official PPAPP exhibition canopy and hanging Jalur Gemilang banners before crowds arrived. Throughout the festive celebration, we were distributing commemorative bookmarks and conducting patriotic trivia games for families. We were registering citizens for digital library memberships until our afternoon pack-up at 3.00 PM.
Reflection. In my view, participating in state independence celebrations at historic Esplanade is proving that public libraries inspire patriotic learning.""",

    28: """On Thursday morning, I was reporting to Perpustakaan Kanak-Kanak at headquarters alongside Cik Ummil Khairiah to welcome a study tour from Tadika Kota Konstantinopel. I was presenting an animated storytelling session of The Smart Crow, where children were imitating animal sounds and answering comprehension questions with wide smiles. In the afternoon, I was managing the youth E-Sport gaming zone, where we were supervising PS5 console rotations and auditing Koha member accounts for active borrowing privileges.
Reflection. In my view, blending imaginative storytelling with monitored electronic games is showing how libraries attract both toddlers and teenagers.""",

    29: """On Friday morning, I was traveling early across the bridge to Perpustakaan Cawangan KOMTAR on Level 3 in George Town alongside Rizq Syahmi. After inspecting the urban commercial branch layout, we were planning digital media content to promote youth reading. I was selected to record a video book review of the youth novel KL Tower of Terror by Nayli Nasran. We were setting up camera tripods, recording our spoken presentation, and editing the final video for the official PPAPP Facebook page.
Reflection. In my view, producing engaging video reviews for social media is helping modern libraries reach digital-native youth effectively.""",

    30: """On Saturday morning, I was reporting to Perpustakaan Daerah Timur Laut along historic Jalan Scotland alongside branch officers Kak Sabrina and Encik Ismail. We were sorting newspapers in four languages, tidying open book stacks, and inspecting the specialized American Lincoln Corner collection. Next, we were auditing sensory equipment inside the I-Play early childhood room, whilst verifying that self-checkout kiosks and study table power sockets functioned properly under branch rules. In the afternoon, we were assisting researchers with local history references.
Reflection. In my view, preserving historic colonial architecture while providing modern digital study spaces makes this heritage branch truly exceptional.""",

    31: """On Tuesday morning, I was beginning Week 7 inside Bahagian Teknologi Maklumat at headquarters alongside supervisor Puan Norma and Encik Hairul Fikri. We were launching the Special Project titled 360-Degree Virtual Tour of PPAPP Branches, where supervisor Puan Norma was appointing me as Group Leader. First, we were establishing floor-marking protocols using blue masking tape and designing integrity awareness posters. Next, we were mapping shooting nodes on architectural floor plans across seven selected branch locations to ensure smooth visitor navigation.
Reflection. In my view, leading technical project planning is teaching me how clear team coordination guides complex digital initiatives.""",

    32: """On Wednesday morning, our virtual tour team was traveling to Perpustakaan Cawangan Bertam to begin panoramic photography fieldwork alongside Encik Hairul Fikri. We were marking fifteen floor nodes with blue tape and calibrating the 360-degree camera on a heavy-duty tripod at eye level. In the afternoon, we were returning to the computer laboratory at headquarters. We were downloading raw circular images, analyzing u-Pustaka metadata, and setting up the core HTML virtual tour codebase on our GitHub repository.
Reflection. In my view, capturing accurate panoramic imagery and building structured web code is transforming physical library spaces into interactive digital tours.""",

    33: """On Thursday morning, our virtual tour team was traveling to South Seberang Perai to photograph Perpustakaan Cawangan Jawi alongside Encik Hairul Fikri. We were adjusting camera HDR exposure settings to balance sunlight from perimeter windows against indoor bookshelf shadows, whilst marking fourteen floor nodes across reading halls and gardens. In the afternoon, we were returning to headquarters. We were stitching raw fisheye files into equirectangular panoramas and integrating JavaScript navigation arrows between interconnected rooms.
Reflection. In my view, mastering HDR camera calibration is ensuring that virtual library visitors experience crisp and inviting interior spaces.""",

    34: """On Friday morning, our virtual tour team was photographing two mainland branches, Perpustakaan Bukit Mertajam and PPAPP @ AEON Mall Alma alongside Encik Hairul Fikri. At Bukit Mertajam, we were recording twelve panoramic nodes covering classic study tables, newspaper racks, and reference shelves. In the afternoon, we were photographing commercial spaces at AEON Mall Alma, where we were pausing shots politely whenever shoppers were browsing nearby. We were transferring all panoramic files to backup drives at headquarters.
Reflection. In my view, respecting visitor privacy while documenting varied branch layouts is maintaining professional library standards during media production.""",

    35: """On Saturday morning, our virtual tour team was crossing to Penang Island to photograph two distinctive facilities alongside Encik Hairul Fikri. We were capturing panoramic nodes across the modern urban floor at PPAPP @ KOMTAR Level 3 before traveling to historic Perpustakaan Daerah Timur Laut. At the heritage branch, we were photographing classical timber doorways, Lincoln Corner reading rooms, and the grand JKR 2936 exterior facade. In the afternoon, we were backing up all master assets.
Reflection. In my view, capturing contrasting modern skyscraper branches and historic heritage mansions is creating a rich virtual library experience.""",

    36: """On Tuesday morning, our virtual tour team was completing our final photography fieldwork across the Seberang Jaya headquarters complex alongside Encik Hairul Fikri. We were mapping ground-floor spaces including the corporate lobby, the official organizational chart board, the children library, and main circulation counters. In the afternoon, we were integrating all seven branch databases into our central navigation interface. We were conducting cross-platform browser testing, pushing final code to GitHub, and reviewing results with Puan Norma.
Reflection. In my view, unifying seven branch tours into one smooth web application is delivering a modern digital doorway for all Penang citizens.""",

    37: """On Thursday morning, I was working inside Bahagian Teknologi Maklumat alongside Encik Hairul Fikri to finalize our special project documentation. We were writing a technical user manual explaining how library staff can maintain panoramic scenes and edit navigation hotspots in future years. In the afternoon, our team was conducting a complete pre-presentation rehearsal before Puan Norma in the meeting room, where we were refining our slide deck and testing live web demonstration sequences.
Reflection. In my view, compiling thorough maintenance manuals is ensuring that technological projects remain useful long after fieldworks completion.""",

    38: """On Friday morning, I was completing my final day of industrial training inside Bahagian Teknologi Maklumat at headquarters. At 2.30 PM, our team was delivering the official Final Project Presentation of the PPAPP 360-Degree Virtual Tour System before Puan Norma, Encik Hairul Fikri, and divisional heads. We were demonstrating live navigation across seven branches on the projector screen, which was receiving warm commendations from the panel. We were formally handing over the GitHub repository and source code before clocking out at 5.00 PM.
Reflection. In my view, concluding eight weeks of fieldworks with a successful technological presentation is proving how digital innovations connect communities to libraries."""
}

print(f"Total drafts: {len(DRAFTS)}")
all_pass = True
for day, text in sorted(DRAFTS.items()):
    res = audit_entry(day, text)
    status = "PASS" if res['word_count'] < 150 and res['risk'] <= 15.0 and res['colons'] == 0 and res['semicolons'] == 0 else "FAIL"
    if status == "FAIL":
        all_pass = False
    print(f"Day {day:2d}: {res['word_count']:3d} words | CV: {res['cv']:.3f} | Ings: {res['ing_count']:2d} | Risk: {res['risk']:4.1f}% | {status}")
    if status == "FAIL":
        print(f"   Details: {res}")

if all_pass:
    print("\nALL 22 DRAFTS PASSED THE AUDIT PERFECTLY!")
