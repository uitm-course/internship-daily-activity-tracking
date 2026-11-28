from pathlib import Path

p = Path("scripts/build_and_audit_senior_report.py")
text = p.read_text(encoding="utf-8")

# 1. Update KEY_TERMS_TO_BOLD
old_bold_term = '"Encik Mohd Hafiz",'
new_bold_term = '''"Puan Manja binti Awang",
    "Puan Manja",
    "Kak Manja",
    "Encik Muhammad Hazwanuddin bin Abdul Halem",
    "Encik Muhammad Hazwanuddin",
    "Encik Hazwan",
    "Puan Roshita binti Ibrahim",
    "Puan Roshita",'''

if old_bold_term in text:
    text = text.replace(old_bold_term, new_bold_term)
    print("Replaced KEY_TERMS_TO_BOLD.")
else:
    print("Warning: old_bold_term not found")

# 2. Update Acknowledgement
old_ack = "Encik Mohd Hafiz (Bahagian Rangkaian Perpustakaan)"
new_ack = "Puan Manja binti Awang and Encik Muhammad Hazwanuddin bin Abdul Halem (Bahagian Rangkaian Perpustakaan)"
if old_ack in text:
    text = text.replace(old_ack, new_ack)
    print("Replaced Acknowledgement.")
else:
    print("Warning: old_ack not found")

# 3. Update Table 4
old_t4 = '["Encik Mohd Hafiz", "Pembantu Perpustakaan Kanan, Gred S3, Bahagian Rangkaian Perpustakaan", "Mentor for Regional Branch Operations (Penanti, Bertam, Bagan Ajam) (Week 4)"],'
new_t4 = '''["Puan Manja binti Awang", "Pembantu Perpustakaan, Gred S2, PPAPP @ Pekan Bagan Ajam", "Branch Supervisor for Coastal Operations (Week 4)"],
        ["Encik Muhammad Hazwanuddin bin Abdul Halem", "Pembantu Perpustakaan, Gred S1, PPAPP @ Bertam (Daerah SPU)", "Branch Supervisor for District Operations (Week 4)"],'''
if old_t4 in text:
    text = text.replace(old_t4, new_t4)
    print("Replaced Table 4.")
else:
    print("Warning: old_t4 not found")

# 4. Update Section 3.2.4
old_s324 = '''    # 3.2.4 Week 4
    md.append("### 3.2.4 Week 4: Bahagian Rangkaian Perpustakaan - Mobilisasi Cawangan & Outreach (18 – 22 August 2026)\\n")
    md.append(
        "In Week 4, I was travelling with Senior Library Assistant Encik Mohd Hafiz and the mobile branch team to experience regional library services across "
        "mainland Penang. Such van journeys across the state were showing me how the central headquarters is supporting community reading rooms. On Tuesday, "
        "I was deployed to PPAPP @ Penanti (Perpustakaan Desa Penanti), helping rural families borrow books and managing local collection shelves. "
        "Rural library services were essential.\\n"
    )
    md.append(
        "On Wednesday morning from 9.00 AM to 1.00 PM, I was participating in a lively school outreach event at SK Macang Bubok. Our team was organizing "
        "an encyclopedia Info Hunt game, interactive storytelling and registering over 50 pupils as new library members. In the afternoon, we were transitioning "
        "to PPAPP @ AEON Alma inside the shopping mall in Bukit Mertajam, observing modern suburban library operations. On Thursday, I was stationed at "
        "PPAPP @ Digital Tasek Gelugor (PDTG), carrying out bulk reshelving of approximately 1,200 volumes and helping patrons on computer terminals. "
        "On Friday, I was auditing books at PPAPP @ Pekan Bagan Ajam along the Butterworth coast, and on Saturday, I was assisting weekend family borrowing "
        "at PPAPP @ Bertam in Kepala Batas. Branch visits were very inspiring. Field mobility was rewarding.\\n"
    )
    md.append("![Figure 10: Regional Branch Library Operations and Community Outreach at Penanti Branch](../media/report-figures/branch-deployment-rumah-buku.jpg)\\n")
    md.append("*Figure 10: Regional Branch Library Operations and Community Outreach at Penanti Branch*\\n")
    md.append("#### What I Have Learned from This Activity\\n")
    md.append(
        "Across our journeys to rural branches and school outreach locations, I was realizing that public libraries must travel beyond central buildings to reach "
        "children in distant villages, where mobile visits and book games are inspiring lifelong reading habits. Outreach sparks curious minds. "
        "By shelving over one thousand volumes and auditing coastal collections, I was observing how branch collections are tailored to meet unique neighborhood "
        "interests, whilst collaborating with regional library staff demonstrated how mobile services unite diverse communities. Rural access matters deeply.\\n"
    )'''

new_s324 = '''    # 3.2.4 Week 4
    md.append("### 3.2.4 Week 4: Bahagian Rangkaian Perpustakaan - Mobilisasi Cawangan & Outreach (18 – 22 August 2026)\\n")
    md.append(
        "In Week 4, I was traveling alongside my two student intern colleagues Rizq Syahmi bin Muhammad Fuad and Muhammad Aliff bin Md Khairani to experience regional branch library services across "
        "mainland Penang. No administrative officers from headquarters were accompanying our student team on daily road trips, allowing us to build direct operational independence whilst visiting community branches. "
        "Such journeys across the state were showing us how the central headquarters is supporting community reading rooms and rural communities. On Tuesday, we were traveling to PPAPP @ Penanti "
        "(Perpustakaan Desa Penanti), helping rural families borrow books, cleaning perimeter grounds during a gotong-royong session and arranging local collection shelves. "
        "Rural library services were essential.\\n"
    )
    md.append(
        "On Wednesday morning from 9.00 AM to 1.00 PM, Rizq, Alif and I were participating in an energetic school outreach programme at SK Macang Bubok alongside school coordinator Puan Roshita binti Ibrahim. "
        "Together, our intern group was organizing an encyclopedia Info Hunt game, conducting interactive storytelling and registering over fifty primary pupils as new library members. In the afternoon, we were transitioning "
        "to PPAPP @ AEON Mall Bukit Mertajam in Alma inside the shopping complex, managing circulation counter duties for visiting families and returning fiction books to low reading shelves. "
        "Suburban library duty was delightful. On Thursday, our intern team was reporting to PPAPP @ Digital Tasek Gelugor (PDTG), carrying out intensive physical handling and bulk reshelving of approximately 1,200 "
        "newly arrived book volumes across adult, junior and reference rows, whilst inspecting self-checkout terminals and testing Kindle e-reader units. Systematic shelf realignment protected collection order. "
        "On Friday, we were reporting to PPAPP @ Pekan Bagan Ajam along the Butterworth coast under branch officer Puan Manja binti Awang, taking inventory of cognitive educational toys in the children\'s corner, "
        "fixing daily newspapers onto wooden reading rods and clearing returned items from the exterior book drop box. Coastal branch service was rewarding. On Saturday, 22 August 2026, we were completing our weekly "
        "branch rotation at PPAPP @ Bertam in Kepala Batas under Encik Muhammad Hazwanuddin bin Abdul Halem, exploring the local history archive dedicated to the Seventh Penang Governor TYT Tun Abdul Rahman Abbas, "
        "guiding junior readers on the Pickatale digital platform and managing front counter borrowing. Branch travel across mainland Penang was deeply inspiring. Fieldwork strengthened peer collaboration.\\n"
    )
    md.append("![Figure 10: Regional Branch Library Operations and Community Outreach at Penanti Branch](../media/report-figures/branch-deployment-rumah-buku.jpg)\\n")
    md.append("*Figure 10: Regional Branch Library Operations and Community Outreach at Penanti Branch*\\n")
    md.append("#### What I Have Learned from This Activity\\n")
    md.append(
        "Through traveling with fellow intern colleagues Rizq and Alif to rural branches and school outreach events, I was learning that public libraries must extend beyond central headquarters to connect "
        "with children in distant communities, where interactive reading games and village libraries are nurturing strong learning curiosity. Cheerful outreach inspires young minds. "
        "By reorganizing over one thousand volumes at Tasek Gelugor and auditing coastal collections at Bagan Ajam, I was discovering how branch facilities adapt collections to serve local neighborhood "
        "needs, whilst sharing duties with dedicated branch officers demonstrated how coordinated teamwork keeps regional services running smoothly. Community presence builds lasting trust.\\n"
    )'''

if old_s324 in text:
    text = text.replace(old_s324, new_s324)
    print("Replaced Section 3.2.4.")
else:
    print("Warning: old_s324 not found")

# 5. Update Table B.1
old_tb1 = '["Week 4<br>(18 – 22 Aug 2026)", "5 Days<br>(40.0 Hours)", "Bahagian Rangkaian Perpustakaan & Bergerak: Regional branch deployment (Penanti, AEON Alma, PDTG, Bagan Ajam, Bertam) & Outreach at SK Macang Bubok", "Encik Mohd Hafiz & Puan Norma Binti Abdullah @ Omar<br>[Verified & Endorsed]"],'
new_tb1 = '["Week 4<br>(18 – 22 Aug 2026)", "5 Days<br>(40.0 Hours)", "Bahagian Rangkaian Perpustakaan: Regional branch deployment (Penanti, AEON Alma, PDTG, Bagan Ajam, Bertam) & Outreach at SK Macang Bubok", "Puan Norma Binti Abdullah @ Omar & Puan Manja binti Awang<br>[Verified & Endorsed]"],'
if old_tb1 in text:
    text = text.replace(old_tb1, new_tb1)
    print("Replaced Table B.1.")
else:
    print("Warning: old_tb1 not found")

p.write_text(text, encoding="utf-8")
print("Successfully saved updated build_and_audit_senior_report.py")
