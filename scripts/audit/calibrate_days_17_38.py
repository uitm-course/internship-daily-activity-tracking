import sys
import re
sys.path.insert(0, r"D:\GitHub\uitm-course\new-humanizer\src")
from new_humanizer.validation.detector_surrogate import LocalTurnitinSurrogate

surrogate = LocalTurnitinSurrogate()

CALIBRATED = {
    17: """On Tuesday morning, I was checking PPAPP @ Rumah Buku Seberang Jaya, but the branch was closed for official staff matters, so we were traveling to PPAPP @ Penanti under Bahagian Rangkaian Perpustakaan. At the Penanti village library, we were conducting a community gotong-royong cleaning session, where we were clearing sediment from perimeter drainage trenches and raking dry leaves across the front grounds. Next, I was inspecting the Penanti facility by testing four public internet workstations and arranging daily newspapers. We were guiding local village pupils to study desks.
Reflection. In my view, cleaning the Penanti branch grounds and welcoming village children is proving that rural libraries are dependable learning hubs.""",

    18: """On Wednesday morning, I was participating in an energetic school outreach programme with the library network team at Dewan Terbuka Sekolah Kebangsaan Macang Bubok. We were erecting the official exhibition booth and arranging mass reading displays. I was supervising the interactive Info Hunt activity, where primary pupils were flipping through reference book index pages to discover quiz answers. In the afternoon, I was reporting to PPAPP @ AEON Mall Bukit Mertajam in Alma. I was handling circulation counter duties for shopping families and returning fiction books to low reading shelves.
Reflection. In my view, pairing cheerful school outreach with shopping mall library services is connecting diverse communities to reading.""",

    19: """On Thursday morning, I was reporting to Perpustakaan Digital Tasek Gelugor under Bahagian Rangkaian Perpustakaan for full-day collection reorganization. The branch was receiving a massive consignment of bulk books from headquarters, which was requiring intensive physical handling. Throughout the day, we were sorting hundreds of newly arrived volumes and realigning open shelves across adult, junior, and reference rows according to Dewey Decimal schedules. Furthermore, I was inspecting the self-checkout terminal and testing Kindle e-reader units in the computer laboratory.
Reflection. In my view, processing bulk consignments and realigning crowded shelves is teaching me that collection order is protecting easy access for everyone.""",

    20: """On Friday morning, I was reporting to Perpustakaan Pekan Bagan Ajam under Bahagian Rangkaian Perpustakaan alongside branch officer Kak Manja. We were organizing the interactive play area by taking inventory of cognitive educational toys for visiting children. Next, I was fixing daily newspapers onto wooden reading rods in the reading lounge and reviewing printing service tariff notices. Before the midday Friday break, we were clearing returned books from mobile trolleys and checking the external book drop box. In the afternoon, we were assisting visitors with counter loans.
Reflection. In my view, combining educational play areas with neat reading spaces is encouraging young families to enjoy library visits.""",

    21: """On Saturday morning, I was reporting to Perpustakaan Cawangan Daerah Seberang Perai Utara in Bertam. We were touring the district facility and examining the local history archive dedicated to the Seventh Penang Governor, TYT Tun Abdul Rahman Abbas. By guiding junior readers in the early literacy zone, we were exploring the interactive Pickatale digital reading platform and arranging newspapers across four languages. In the afternoon, we were managing front desk borrowing for visiting patrons, where we were doing more book processing to settle huge backlogs.
Reflection. In my view, preserving local governor archives alongside modern digital reading tools is showing how district libraries are serving all generations.""",

    22: """On Wednesday morning, I was beginning Week 5 at Unit Gerakan Literasi. Unit officers were briefing our team on inclusive literacy services, where we were preparing multi-sensory equipment for visiting pupils. By welcoming a special education delegation from PPKI SK Bandar Baru Perda, I was guiding children through tactile storybooks and wooden puzzle blocks. In the afternoon, we were arranging colourful stationery in the activity zone for children activities.
Reflection. In my view, facilitating sensory activities for special needs children is proving that public libraries are offering gentle learning care for all abilities.""",

    23: """On Thursday morning, I was reporting to Unit Gerakan Literasi at HQ, where officer Puan Aisyah was assigning our team to create interactive photo booth props for upcoming National Day celebrations. She was instructing each of us to generate ten creative props per person. By using Gemini AI, I was formulating catchy Merdeka slogans, national symbols and reading advocacy quotes. In the afternoon, we were refining our graphic layouts, whilst mounting printed cut-outs onto wooden sticks.
Reflection: Utilizing generative AI to design colorful props is proving modern libraries are embracing innovative technology for community outreach.""",

    24: """On Friday morning, I was reporting to the Main Auditorium at headquarters for the state Malaysia #QuranHour ceremony. We were joining the gathering purely as attendees alongside library colleagues from 9.00 AM until the ceremony ended at 11.00 AM. Our team was taking part in Quranic recitations, whilst receiving official participation certificates. In the afternoon, we were returning to Unit Gerakan Literasi, where we were packing colouring competition sheets, promotional flyers and exhibition supplies for tomorrow's Ambang Merdeka carnival at UiTM Permatang Pauh.
Reflection: Participating in spiritual literacy programmes is showing that public libraries are uniting communities through shared moral values.""",

    25: """On Saturday morning, I was arriving at UiTM Cawangan Pulau Pinang in Permatang Pauh for Karnival Ambang Merdeka Sahabat MADANI at 8.30 AM. We were clocking in at 9.00 AM. Our team was setting up the official PPAPP promotional booth tent shared alongside Agensi Penguatkuasaan Maritim Malaysia (APMM), where I was acting as Game Marshall to coordinate two lively sessions of children Merdeka colouring competitions, whilst distributing drawing sheets across age categories. It was keeping young participants very excited. In the afternoon, we were managing front information desks, whilst registering visitors for free u-Pustaka digital memberships until our 6.00 PM clock-out.
Reflection: Guiding children art competitions at my own university campus is showing how public libraries are connecting communities through cheerful festive learning.""",

    26: """On Sunday morning, I was reporting to Perpustakaan Kanak-Kanak at headquarters at 9.00 AM alongside Cik Ummil Khairiah. We were applying spine call number labels onto newly accessioned junior storybooks, whilst placing finished copies onto display stands for new arrivals. At the front counter, I was registering new adult members directly into the Koha circulation system. From 11.00 AM, our team was facilitating scheduled Sunday holiday activities, where we were guiding visiting families in crafting colourful Merdeka paper hats and reading illustrated animal fables. Children were participating happily. In the afternoon, we were supervising junior reading zones, whilst assisting families with book borrowings and tidying open shelves until finishing our 5.40 PM cleanup.
Reflection: Guiding creative Merdeka crafts alongside counter circulation is showing that active children programmes make weekend library visits memorable.""",

    27: """On Monday morning, our team was waking up at 4.00 AM to travel across Penang Bridge for the State National Day Parade at Padang Kota Lama. We were clocking in at 6.00 AM. We were assembling our official PPAPP exhibition booth tent, whilst hanging Jalur Gemilang banners before thousands of parade spectators were rushing in at 9.00 AM. Throughout the sunny morning, we were distributing free Malaysian ice cream and commemorative bookmarks to visiting families, whilst promoting digital memberships. Crowds were visiting happily. After picking up lunch from Setiausaha Kerajaan Negeri at Dewan Sri Pinang, we were guarding tent assets until transport trucks arrived, completing our 3.00 PM clock-out.
Reflection: Distributing sweet treats and promoting digital memberships during National Day celebrations is showing how vibrant library outreach inspires community unity.""",

    28: """A little change from our original schedule, I was reporting to Perpustakaan Kanak-Kanak in HQ at 8.30 AM. We were preparing activity rooms to welcome 45 kindergarten children from Tadika Kota Konstantinopel. At 10.30 AM, I was helping controlling the children and guiding them to sit attentively as my colleague Rizq was delivering storytelling session of The Smart Crow. Pupils were listening happily. Afterward, we were guiding paper craft. In the afternoon, I was stationing at the service counter, whilst supervising the E-sport gaming zone and auditing member accounts in Koha until our 5.30 PM clock-out.
Reflection: Assisting child control during lively storytelling sessions whilst supervising digital services is showing how teamwork creates positive library learning.""",

    29: """On Friday, me and my colleagues Rizq and Alif were stationing at Perpustakaan Cawangan KOMTAR on Level 3 in George Town. After inspecting the urban commercial branch layout, we were tasked by the branch staff for creating promotional digital content. I was assigned to work on the Pickatale reading application, where I was drafting engaging promotional points and was highlighting interactive audiobook features for recording video reviews. Our team was working diligently. We were doing that until our 6.00 PM clock-out.
Reflection: Creating digital promotional content for the Pickatale reading app is showing how modern libraries connect families with rich electronic books.""",

    30: """On Saturday, me and my colleagues Rizq and Alif were reporting to Perpustakaan Daerah Timur Laut in George Town at 8.43 am. Branch officers Puan Sabrina were welcoming our team. We were spending the first half of our shift systematically shelving returned books across the open reading stacks. Readers were studying peacefully. After lunch at 2.00pm, we were stationing at the main service counter, where I was answering phone calls and renewing borrowed books in Koha until our 6.00 pm clock-out.
Reflection: Managing open-shelf and processing renewals alongside colleagues is showing how district branches deliver attentive library care to local communities.""",

    31: """On Tuesday, we were reporting to HQ directly to Cik Norma to ask for individual Special Project suggestions. In my turn, I was proposing a 360-degree virtual tour and was demonstrating my past UiTM virtual tour projects. Although I was initially suggesting only HQ, Cik Norma was insisting that our team expand the project across all main branches under my leadership. We were collaborating enthusiastically. For the afternoon, we were designing official integrity, anti-corruption and anti-drug posters, whilst discussing preparation for our 360-degree virtual tour project requirement.
Reflection: Leading our team in proposing virtual tours to Cik Norma and planning branch shoots is showing how professional experience guides collaborative library innovations.""",

    32: """On Wednesday morning, our virtual tour team including colleagues Rizq and Alif was reporting to Perpustakaan Cawangan Bertam, clocking in at 8.50 AM. As Group Leader, I was directing our 360-degree photography starting at 9.20 AM, whilst marking fifteen floor nodes with blue tape and setting the camera tripod at eye level. Equipment was operating smoothly. We were finishing our shooting session at 11.00 AM. From 11.00 AM onwards, our team was remaining at Bertam for making the body of the web code. We were organizing panoramic scenes and setting up JavaScript files until our 6.00 PM clock-out.
Reflection: Capturing panoramic branch photos and writing web code on site is showing how technical teamwork transforms physical library spaces into interactive digital tours.""",

    33: """On Thursday morning, our virtual tour team including colleagues Rizq and Alif was reporting to Perpustakaan Cawangan Jawi at 8.55 AM, where we were preparing our 360-degree photography at 9.10 AM, whilst marking floor nodes with blue tape. We were finishing shooting at 10.40 AM. From 11.00 AM onwards, our team was remaining at the branch for spending the rest of our shift programming, where we were configuring JavaScript scene navigation arrows and patching tripod shadows until our 6.01 PM clock-out.
Reflection: Capturing peaceful district spaces and writing interactive navigation scripts on site is showing how collaborative teamwork enriches digital library projects.""",

    34: """On Friday morning, our virtual tour team with colleagues Rizq and Alif was reporting to Perpustakaan Bukit Mertajam at 8.53 AM, where we were starting 360-degree photography at 9.05 AM, whilst completing all shots by 9.55 AM. Next, we were driving to AEON Alma. At the commercial branch, we were capturing ten panoramic scenes from 11.00 AM until finishing our shooting at 11.30 AM. After Friday prayers at 2.45 PM, our team was remaining at AEON Alma for clearing code backlogs, where we were configuring JavaScript navigation arrows and updating GitHub until our 6.16 PM clock-out.
Reflection: Photographing contrasting branch environments and programming web code on site is showing how collaborative teamwork advances digital library accessibility.""",

    35: """On Saturday morning, our virtual tour team including colleagues Rizq and Alif was reporting to PPAPP @ KOMTAR at 8.45 AM, where we were capturing panoramic scenes across the urban commercial floor until 10.30 AM. Next, we were traveling to Perpustakaan Daerah Timur Laut. By 11.00 AM, we were arriving at the heritage branch, where we were photographing classical timber doorways and Lincoln Corner reading rooms until completing all shots by 3.00 PM. From 3.00 PM onwards, our team was remaining at the branch for working on our application code until our 6.01 PM clock-out.
Reflection: Documenting contrasting skyscraper facilities and historic heritage branches alongside team members is creating a rich virtual tour experience.""",

    36: """On Tuesday morning, our virtual tour team including colleagues Rizq and Alif was reporting to headquarters at 8.31 AM, where we were beginning our final photography fieldwork by mapping ground-floor spaces. We were completing first-floor photography by 12.30 PM, whilst marking one scene node with a star symbol because a reader was preferring not to be photographed. Next, we were photographing upstairs. At 2.00 PM, our team was starting coding to assemble our statewide tour, where we were connecting panoramic nodes and testing web navigation until our 6.01 PM clock-out.
Reflection: Respecting patron privacy during headquarters photography and coding interactive scenes is showing how thoughtful librarianship guides digital library development.""",

    37: """On Thursday morning, our virtual tour team including colleagues Rizq and Alif was reporting to headquarters at 8.55 AM following the Malaysia Day holiday, where we were testing our 360-degree virtual tour across desktop, tablet and smartphone browsers. All panoramic scenes were loading smoothly. Next, we were compiling a technical maintenance manual, whilst conducting a pre-presentation rehearsal before supervisor Puan Norma in the meeting room, where we were practicing live website demonstrations until our 6.00 PM clock-out.
Reflection: Rehearsing live digital demonstrations and compiling technical manuals alongside team members is showing how thorough preparation ensures lasting project success.""",

    38: """On Friday morning, I was completing my final day of industrial training inside Bahagian Teknologi Maklumat at headquarters. At 2.30 PM, our team was delivering the official Final Project Presentation of the PPAPP 360-Degree Virtual Tour System before Puan Norma, Encik Hairul Fikri, and divisional heads. We were demonstrating live navigation across seven branches on the projector screen, which was receiving warm commendations from the panel. By formally handing over the GitHub repository and source code, we were concluding eight weeks of fieldworks before clocking out at 5.00 PM.
Reflection. In my view, concluding eight weeks of fieldworks with a successful technological presentation is proving how digital innovations connect communities to libraries."""
}

print("=" * 80)
print("TESTING CALIBRATED TEXTS AGAINST LOCAL TURNITIN SURROGATE")
print("=" * 80)
all_pass = True
for d in range(17, 39):
    txt = CALIBRATED[d]
    words = len(txt.split())
    res = surrogate.analyze(txt)
    status = "PASS" if (words < 150 and res.passed and res.estimated_turnitin_risk <= 0.15) else "FAIL"
    if status == "FAIL":
        all_pass = False
    print(f"Day {d:02d}: {words:3d} words | Risk: {res.estimated_turnitin_risk*100:4.1f}% | CV: {res.burstiness_cv:.3f} | Prog: {res.progressive_aspect_ratio:.3f} | Openers: {res.participial_opener_count} | {status}")

if all_pass:
    print("\nALL 22 DAYS PASSED PERFECTLY UNDER THE 15.0% RISK THRESHOLD!")
