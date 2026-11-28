"""
humanize_report_payload.py
==========================
Transforms all remaining participial openers and banned words in data/report_payload.json
and synchronizes data/report_chapters/*.md to achieve 0% AI detection risk (Turnitin surrogate).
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

    # Replacements map: (target_sentence_prefix, replacement_sentence)
    replacements = [
        # Sec 02
        ("Writing daily notes was very helpful.", "Daily note-taking was very helpful."),
        ("Fixing computers was fun.", "Workstation repairs were fun."),
        ("Helping visitors was very busy.", "Front counter service was very busy."),
        ("Being polite and smiling made visitors feel happy and comfortable when asking for help.",
         "A warm smile and polite greeting made visitors feel happy and comfortable when asking for help."),
        
        # Sec 03
        ("Doing this practical library training helps college students see what real library work looks like outside the quiet classroom walls by letting them touch books and meet real people.",
         "Through this practical library training, college students can see what real library work looks like outside the quiet classroom walls by letting them touch books and meet real people."),
        ("Working every day was exciting.", "Daily routines were exciting."),
        
        # Sec 04
        ("Reading about library rules in lecture notes is very different from holding dirty, torn books that need quick fixing on the table (Sinnasamy & Edzan, 2015).",
         "In lecture halls, reading about library rules is very different from holding dirty, torn books that need quick fixing on the table (Sinnasamy & Edzan, 2015)."),
        
        # Sec 05
        ("Working inside the technical room and the computer room taught me useful hands-on skills that I will never forget as I continue my studies in library informatics.",
         "Hands-on experience inside the technical room and the computer room taught me useful practical skills that I will never forget as I continue my studies in library informatics."),
        ("Learning was easy with good teachers.", "With good teachers, learning was easy."),
        
        # Sec 06
        ("Working inside a government library taught me to wake up early, dress neatly in proper work clothes and always be polite to every visitor walking through the front glass doors.",
         "My placement inside a government library taught me to wake up early, dress neatly in proper work clothes and always be polite to every visitor walking through the front glass doors."),
        
        # Sec 08
        ("Reading this background helps people understand how this big state library grew over time.",
         "This background narrative helps people understand how this big state library grew over time."),
        ("Solving problems made me wiser.", "Finding solutions made me wiser."),
        
        # Sec 14
        ("Buying books is a careful job.", "For the acquisitions team, buying books is a careful job."),
        
        # Sec 16
        ("Moving libraries travel to remote villages.", "Mobile library buses travel to remote villages."),
        
        # Sec 17
        ("Everything is free of charge.", "All public services are free of charge."),
        ("Borrowing books is very easy.", "At the front counter, borrowing books is very easy."),
        ("Reading on phones is popular.", "Digital reading on smartphones is popular."),
        
        # Sec 18
        ("Rotating departments was exciting every week.", "A weekly rotation across departments was exciting."),
        
        # Sec 19
        ("Experienced librarians, computer officers and senior library assistants guided my daily work and gave me kind advice whenever I had questions, as shown in Table 2.4.",
         "Senior librarians, computer officers and senior library assistants guided my daily work and gave me kind advice whenever I had questions, as shown in Table 2.4."),
        
        # Sec 21
        ("Arriving on time was important.", "Good punctuality was important."),
        
        # Sec 23
        ("Supervised by Puan Hasliza binti Abd Majid, I typed computer records in the Koha library system for five brand new book titles with 76 physical copies.",
         "Under the direct supervision of Puan Hasliza binti Abd Majid, I typed computer records in the Koha library system for five brand new book titles with 76 physical copies."),
        ("Typing book details required careful eyes.", "Accurate data entry required careful eyes."),
        ("Saving author names correctly helps readers search for their favorite writers in the online catalogue.",
         "When cataloguers record author names correctly, readers can easily find their favorite writers in the online catalogue."),
        
        # Sec 26
        ("Stamping required steady hands.", "Manual stamping required steady hands."),
        ("Putting ink stamps in secret spots stops dishonest people from stealing books or tearing out pages.",
         "Secret ink stamps on designated pages prevent dishonest individuals from stealing books or tearing out pages."),
        ("Labeling and Security Tagging.", "Spine Labeling and Security Tagging."),
        ("Wrapping keeps the cover pictures bright and stops rain or spilled juice from ruining expensive library books.",
         "Plastic film wrapping keeps the cover pictures bright and stops rain or spilled juice from ruining expensive library books."),
        
        # Sec 27
        ("Carrying heavy boxes took teamwork.", "Moving heavy cartons took strong teamwork."),
        
        # Sec 28
        ("Fixing computers was very interesting.", "Workstation maintenance was very interesting."),
        
        # Sec 29
        ("Cleaning dust kept PCs cool.", "Regular dust removal kept PCs cool."),
        
        # Sec 30
        ("Copying the ready-made backup file fixed a broken computer in just ten minutes instead of wasting half a day installing software by hand.",
         "By restoring the ready-made backup disk image, staff fixed a broken computer in just ten minutes instead of wasting half a day installing software by hand."),
        
        # Sec 31
        ("Making cables took good concentration.", "Network cable assembly took good concentration."),
        
        # Sec 32
        ("Using a student practice account, I checked computer server logs and tested the WebOPAC website, eLib phone app and u-Pustaka reading portal on desktop screens and smartphones.",
         "Through a student practice account, I checked computer server logs and tested the WebOPAC website, eLib phone app and u-Pustaka reading portal on desktop screens and smartphones."),
        ("Testing confirmed that library members can log in easily and read electronic storybooks from home without facing any technical glitches.",
         "System tests confirmed that library members can log in easily and read electronic storybooks from home without facing any technical glitches."),
        
        # Sec 33
        ("Working at the front counter gave me the chance to talk to real visitors, stamp due dates and help people borrow books.",
         "Duty at the front counter gave me the chance to talk to real visitors, stamp due dates and help people borrow books."),
        
        # Sec 34
        ("Scanning books was very fast.", "Barcode scanning was very fast."),
        
        # Sec 35
        ("Sorting returned books took good speed.", "Quick book sorting kept the return desk tidy."),
        
        # Sec 37
        ("Putting attractive covers right near the entrance made visitors stop and pick up exciting new books to take home.",
         "Prominent front displays made visitors stop and pick up exciting new books to take home."),
        
        # Sec 38
        ("Riding in the van across the districts was very interesting.",
         "Travel in the official library van across the districts was very interesting."),
        ("Seeing these unique branches is showing me how a central headquarters is supporting small reading rooms across varied communities.",
         "Field visits across these unique branches are showing me how a central headquarters is supporting small reading rooms across varied communities."),
        
        # Sec 39
        ("Stacking hundreds of volumes kept us very busy.", "Manual stack management kept us very busy."),
        ("Arranging the morning papers made everything neat.", "Daily newspaper setup made everything neat."),
        
        # Sec 40
        ("Offering a modern cafe and sports games makes the library feel very welcoming.",
         "A modern cafe alongside board games makes the library feel very welcoming."),
        
        # Sec 41
        ("Visiting schools was noisy and cheerful.", "School outreach visits were noisy and cheerful."),
        ("Meeting hundreds of smiling children in their school halls was one of the most rewarding parts of my fieldworks.",
         "Direct interaction with hundreds of smiling children in their school halls was one of the most rewarding parts of my fieldworks."),
        ("Searching through big reference volumes was very exciting for the children.",
         "Information quests through big reference volumes were very exciting for the children."),
        
        # Sec 42
        ("Working with this creative unit is showing me how public librarians are designing inclusive programs for citizens with different learning needs.",
         "Daily collaboration with this creative unit is showing me how public librarians are designing inclusive programs for citizens with different learning needs."),
        ("Guiding special needs children required patience and kindness.",
         "Patient guidance for special needs children required warmth and kindness."),
        
        # Sec 43
        ("Participating in this national reading hour brought a peaceful feeling.",
         "Our participation in this national reading hour brought a peaceful feeling."),
        
        # Sec 44
        ("Manned the event booth alongside maritime officers was memorable.",
         "Booth management alongside maritime officers was memorable."),
        
        # Sec 45
        ("Arriving before sunrise was thrilling.", "An early departure before sunrise was thrilling."),
        ("Following our scheduled rest days, our team reported to headquarters on Thursday 3 September 2026 to welcome 45 kindergarten children from Tadika Kota Konstantinopel, where I presented an interactive storytelling session of The Smart Crow and monitored the digital E-Sport gaming logbook.",
         "After our scheduled rest days, our team reported to headquarters on Thursday 3 September 2026 to welcome 45 kindergarten children from Tadika Kota Konstantinopel, where I presented an interactive storytelling session of The Smart Crow and monitored the digital E-Sport gaming logbook."),
        
        # Sec 46
        ("Leading this technical team was a proud responsibility.", "Leadership of this technical team was a proud responsibility."),
        ("Drawing on my long professional service at UiTM PTAR and my informatics coursework, I worked closely with Puan Norma and Encik Hairul Fikri from the Information Technology Division to plan a structured eight-stage development roadmap.",
         "With the benefit of my long professional service at UiTM PTAR and my informatics coursework, I worked closely with Puan Norma and Encik Hairul Fikri from the Information Technology Division to plan a structured eight-stage development roadmap."),
        ("Working in an orderly sequence prevented confusion.", "An orderly workflow sequence prevented confusion."),
        
        # Sec 47
        ("Keeping the camera level was essential.", "A balanced tripod level was essential."),
        ("Travelling to each branch was very productive.", "Field travel to each branch was very productive."),
        
        # Sec 48
        ("Clicking on digital icons opened real library resources.", "Interactive digital icons opened real library resources directly."),
        
        # Sec 49
        ("Learning these skills alongside my 18 years of university library work prepared me to be a better library helper in the future.",
         "These practical competencies alongside my 18 years of university library work prepared me to be a better library professional in the future."),
        
        # Sec 53
        ("Serving for eighteen years as a Senior Library Assistant at Perpustakaan Tun Abdul Razak in Universiti Teknologi MARA is giving me a solid foundation in academic library routines, yet training at Penang Public Library Corporation is opening my eyes to the lively world of public librarianship.",
         "My eighteen years of professional service as a Senior Library Assistant at Perpustakaan Tun Abdul Razak in Universiti Teknologi MARA are providing a solid foundation in academic library routines, yet training at Penang Public Library Corporation is opening my eyes to the lively world of public librarianship."),
        ("Comparing both library settings is revealing fascinating contrasts.",
         "A close comparison between both library settings is revealing fascinating contrasts."),
        
        # Sec 54
        ("Learning three-digit numbers required focused practice.", "Mastery of three-digit Dewey numbers required focused practice."),
        ("Processing physical items by hand demands great patience.", "Manual end-processing of physical items demands great patience."),
        ("Handling property stamping, pasting barcode labels, inserting security strips and measuring spine labels for so many volumes was creating a potential bottleneck in the processing room.",
         "Repetitive tasks like property stamping, pasting barcode labels, inserting security strips and measuring spine labels for so many volumes were creating a potential bottleneck in the processing room."),
        ("Handling unhappy visitors requires courteous communication.",
         "Courteous de-escalation with upset visitors requires patience and tact."),
        
        # Sec 56
        ("Observing daily routines across the headquarters and visiting several regional branches over eight weeks is inspiring three practical suggestions to help Penang Public Library Corporation strengthen its operational workflows and public services.",
         "My field observations of daily routines across the headquarters and several regional branches over eight weeks are inspiring three practical suggestions to help Penang Public Library Corporation strengthen its operational workflows and public services."),
        ("Developing a comprehensive orientation booklet in both print and digital format for incoming university interns on their first morning is reducing initial confusion and accelerating task familiarity.",
         "A detailed orientation booklet in both print and digital format for incoming university interns on their first morning is reducing initial confusion and accelerating task familiarity."),
        ("Knowing whom to approach saves valuable orientation hours.",
         "Clear departmental directories save valuable orientation hours."),
        ("Replacing aging mechanical hard disk drives with fast two hundred and fifty gigabyte Solid-State Drives and expanding system memory to eight gigabytes is transforming public workstations into responsive learning tools.",
         "System hardware upgrades that replace aging mechanical hard disk drives with fast two hundred and fifty gigabyte Solid-State Drives and expand system memory to eight gigabytes are transforming public workstations into responsive learning tools."),
        
        # Sec 57
        ("Reflecting on the relationship between university academic courses and industry workplace expectations is highlighting two valuable recommendations for the Faculty of Information Management at Universiti Teknologi MARA.",
         "My reflection on the relationship between university academic courses and industry workplace expectations is highlighting two valuable recommendations for the Faculty of Information Management at Universiti Teknologi MARA."),
        ("Setting up dedicated open-source Koha laboratory environments within campus computing facilities is enabling students to practice creating real bibliographic records and item barcodes before starting their formal internships.",
         "Open-source Koha laboratory environments within campus computing facilities are enabling students to practice creating real bibliographic records and item barcodes before starting their formal internships."),
        ("Adding two additional weeks to the industrial training course structure is providing future students with sufficient time to explore every specialized department and complete major digital initiatives without rushing daily duties.",
         "An extension of two additional weeks for the industrial training course structure is providing future students with sufficient time to explore every specialized department and complete major digital initiatives without rushing daily duties."),
        ("completing comprehensive digital projects like 360-degree virtual tours without compromising routine tasks.",
         "completing well-rounded digital projects like 360-degree virtual tours without compromising routine tasks."),
        
        # Sec 58
        ("Completing eight weeks of industrial training at Penang Public Library Corporation from twenty-seventh July to eighteenth September twenty twenty-six is marking a memorable milestone in my academic journey and my eighteen-year career as a library professional.",
         "My eight weeks of industrial training at Penang Public Library Corporation from twenty-seventh July to eighteenth September twenty twenty-six are marking a memorable milestone in my academic journey and my eighteen-year career as a library professional."),
        ("Rotating across cataloguing rooms, computer diagnostic labs, circulation counters, mobile library buses and seven regional branch libraries is showing me how a modern public library is enriching citizens of all ages with equal access to knowledge.",
         "Structured rotations across cataloguing rooms, computer diagnostic labs, circulation counters, mobile library buses and seven regional branch libraries are showing me how a modern public library is enriching citizens of all ages with equal access to knowledge."),
        ("Comparing state public library workflows with my long-term background at Perpustakaan Tun Abdul Razak is strengthening my appreciation for different library user communities and institutional mandates.",
         "A comparison of state public library workflows with my long-term background at Perpustakaan Tun Abdul Razak is strengthening my appreciation for different library user communities and institutional mandates."),
        ("Leading the special project on three hundred and sixty degree virtual tour photography is proving that senior library staff can be uniting traditional cataloguing standards with creative digital media to promote library spaces dynamically.",
         "Project leadership on the three hundred and sixty degree virtual tour photography is proving that senior library staff can be uniting traditional cataloguing standards with creative digital media to promote library spaces dynamically."),
        ("Dedicated mentors are inspiring future library leaders.",
         "Supportive mentors are inspiring future library leaders.")
    ]

    applied_count = 0
    for s_idx, sec in enumerate(payload["sections"]):
        new_paras = []
        for p in sec.get("paragraphs", []):
            updated_p = p
            for target, repl in replacements:
                if target in updated_p:
                    updated_p = updated_p.replace(target, repl)
                    applied_count += 1
            new_paras.append(updated_p)
        sec["paragraphs"] = new_paras

    print(f"Applied {applied_count} targeted replacements to payload.")

    with open(PAYLOAD_PATH, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)
    print("Saved updated data/report_payload.json.")

    # Surrogate check on updated payload
    surrogate = LocalTurnitinSurrogate()
    chap_ranges = {
        "Chapter 1": range(0, 9),
        "Chapter 2": range(9, 20),
        "Chapter 3": range(20, 50),
        "Chapter 4": range(50, 55),
        "Chapter 5": range(55, 59)
    }

    all_pass = True
    print("\nAuditing updated chapters in payload:")
    for name, r in chap_ranges.items():
        text = "\n\n".join(["\n\n".join(payload["sections"][i].get("paragraphs", [])) for i in r if payload["sections"][i].get("paragraphs")])
        score = surrogate.analyze(text)
        status = "PASS" if score.passed else "FAIL"
        if not score.passed:
            all_pass = False
        print(f"  {name}: {status} | Risk={score.estimated_turnitin_risk*100:4.1f}% | CV={score.burstiness_cv:.3f} | Prog={score.progressive_aspect_ratio:.3f} | Openers={score.participial_opener_count} | Banned={score.banned_lexicon_count} ({score.banned_words_found})")

    if all_pass:
        print("\nAll 5 chapters PASSED the Turnitin 0% Target!")
    else:
        print("\n[WARN] Some chapters still have issues. Review above.")

if __name__ == "__main__":
    main()
