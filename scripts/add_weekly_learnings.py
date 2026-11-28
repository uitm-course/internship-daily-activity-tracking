from pathlib import Path

# ---------------------------------------------------------
# 1. Update scripts/build_and_audit_senior_report.py
# ---------------------------------------------------------
builder_path = Path('scripts/build_and_audit_senior_report.py')
text = builder_path.read_text(encoding='utf-8')

# Week 1
target_w1 = '    md.append("*Figure 6: Physical End-Processing: Property Stamping, RFID Tag Integration and Spine Labelling*\\n")\n'
insert_w1 = '''    md.append("*Figure 6: Physical End-Processing: Property Stamping, RFID Tag Integration and Spine Labelling*\\n")
    md.append("#### What I Have Learned from This Activity\\n")
    md.append(
        "Through inspecting incoming book consignments and typing MARC21 tags into the Koha system, I was learning that careful cataloguing is keeping the entire "
        "library database reliable, whilst ensuring that library visitors can search for their favourite titles without any delay. Accurate records make borrowing easy. "
        "By stamping ownership marks and inserting silver RFID security strips into book spines, I was observing how public libraries protect valuable materials, "
        "whilst preparing neat crates for branch libraries taught me statewide teamwork. Precision is necessary.\\n"
    )
'''

# Week 2
target_w2 = '    md.append("*Figure 8: System Image Deployment at Circulation Counter Workstations*\\n")\n'
insert_w2 = '''    md.append("*Figure 8: System Image Deployment at Circulation Counter Workstations*\\n")
    md.append("#### What I Have Learned from This Activity\\n")
    md.append(
        "Through maintaining computer workstations and touring the central server room, I was understanding that dependable technology is the quiet backbone of every "
        "modern public library, where fast network connections are allowing patrons to read digital resources smoothly. Good computers help everyone. "
        "By crimping blue RJ45 network cables and testing them with a continuity meter, I was gaining practical technical confidence, whilst upgrading desktop memory "
        "and installing clean operating systems showed me how libraries extend computer lifespan economically. Regular maintenance prevents unexpected breakdowns.\\n"
    )
'''

# Week 3
target_w3 = '    md.append("*Figure 9: Koha ILS Self-Checkout Terminals and Patron Service Advisory Desk*\\n")\n'
insert_w3 = '''    md.append("*Figure 9: Koha ILS Self-Checkout Terminals and Patron Service Advisory Desk*\\n")
    md.append("#### What I Have Learned from This Activity\\n")
    md.append(
        "During frontline circulation counter shifts and patron registrations, I was discovering that courteous customer service is creating a welcoming atmosphere "
        "for families, where clear explanations are helping new members feel confident when borrowing books. Friendly assistance reassures young readers. "
        "By clearing the exterior book chute and handling reference inquiries patiently, I was developing strong active listening habits, whilst testing the Luna "
        "Dashboard prototype demonstrated how live circulation figures help supervisors make better daily planning decisions. Patient service builds community trust.\\n"
    )
'''

# Week 4
target_w4 = '    md.append("*Figure 10: Regional Branch Library Operations and Community Outreach at Penanti Branch*\\n")\n'
insert_w4 = '''    md.append("*Figure 10: Regional Branch Library Operations and Community Outreach at Penanti Branch*\\n")
    md.append("#### What I Have Learned from This Activity\\n")
    md.append(
        "Across our journeys to rural branches and school outreach locations, I was realizing that public libraries must travel beyond central buildings to reach "
        "children in distant villages, where mobile visits and book games are inspiring lifelong reading habits. Outreach sparks curious minds. "
        "By shelving over one thousand volumes and auditing coastal collections, I was observing how branch collections are tailored to meet unique neighborhood "
        "interests, whilst collaborating with regional library staff demonstrated how mobile services unite diverse communities. Rural access matters deeply.\\n"
    )
'''

# Week 5
target_w5 = '    md.append("*Figure 11: Reference Advisory and Local Heritage Research Services*\\n")\n'
insert_w5 = '''    md.append("*Figure 11: Reference Advisory and Local Heritage Research Services*\\n")
    md.append("#### What I Have Learned from This Activity\\n")
    md.append(
        "Through hosting special education pupils in the multi-sensory room and guiding them with tactile learning books, I was appreciating that public libraries "
        "are inclusive spaces for children of all abilities, where gentle guidance is encouraging everyone to participate happily. Compassionate patience opens young "
        "hearts. In preparing Merdeka quiz cards with generative artificial intelligence and managing large carnival crowds at UiTM, I was discovering that creative "
        "promotional methods are keeping community engagement exciting, whilst cooperative teamwork makes public celebrations run smoothly. Inclusive literacy "
        "brings people together.\\n"
    )
'''

# Week 6
target_w6 = '    md.append("*Figure 12: School Reading Outreach and Storytelling Session at SK Macang Bubok*\\n")\n'
insert_w6 = '''    md.append("*Figure 12: School Reading Outreach and Storytelling Session at SK Macang Bubok*\\n")
    md.append("#### What I Have Learned from This Activity\\n")
    md.append(
        "During the dawn National Day mobilization at Padang Kota Lama and preschool storytelling sessions at headquarters, I was learning that public librarians "
        "are cultural ambassadors who represent reading with enthusiasm, where lively voice expressions and paper crafts are making stories memorable for young "
        "minds. Storytelling nurtures creative thinking. By evaluating digital reading applications at KOMTAR and shelf-reading older volumes in Georgetown, "
        "I was observing how modern electronic platforms complement traditional book stacks, whilst serving city workers showed me how urban libraries support "
        "everyday civic routines. Dedicated service inspires civic pride.\\n"
    )
'''

# Week 7
target_w7 = '    md.append("*Figure 13: 360-Degree Panoramic Photography Mapping Session for Virtual Tour*\\n")\n'
insert_w7 = '''    md.append("*Figure 13: 360-Degree Panoramic Photography Mapping Session for Virtual Tour*\\n")
    md.append("#### What I Have Learned from This Activity\\n")
    md.append(
        "Through leading the spatial node mapping and operating the 360-degree panoramic camera across five regional branches, I was learning that thorough "
        "preparation is determining the visual quality of digital tours, where careful tripod levelling is ensuring that panoramic scenes stitch together smoothly "
        "without distortions. Good planning prevents technical errors. In coordinating field travel schedules and respecting visitor privacy during photography, "
        "I was strengthening my project leadership capabilities, whilst experiencing diverse branch architectures gave me a broader appreciation of public library "
        "design. Practical initiative drives digital innovation.\\n"
    )
'''

# Week 8
target_w8 = '    md.append(\n        "On Friday, 18 September 2026, I was delivering a formal oral presentation and live demonstration of the virtual tour application before an evaluation "\n        "panel comprising Assistant IT Officer Encik Hairul Fikri bin Omar, Penolong Pustakawan Encik Syariful Nahar bin Mat Saad and BTM IT officers in the "\n        "corporate meeting room. The panel was praising the application as an innovative digital asset for Penang citizens. After the presentation, I was completing "\n        "official exit clearance and concluding my practical training. My eight weeks of training finished on a high note. The final oral presentation concluded with great success.\\n"\n    )\n'
insert_w8 = '''    md.append(
        "On Friday, 18 September 2026, I was delivering a formal oral presentation and live demonstration of the virtual tour application before an evaluation "
        "panel comprising Assistant IT Officer Encik Hairul Fikri bin Omar, Penolong Pustakawan Encik Syariful Nahar bin Mat Saad and BTM IT officers in the "
        "corporate meeting room. The panel was praising the application as an innovative digital asset for Penang citizens. After the presentation, I was completing "
        "official exit clearance and concluding my practical training. My eight weeks of training finished on a high note. The final oral presentation concluded with great success.\\n"
    )
    md.append("#### What I Have Learned from This Activity\\n")
    md.append(
        "Through assembling the equirectangular panoramas and demonstrating the completed web application before senior evaluators, I was realizing that modern "
        "digital innovations can transform public library outreach, where remote visitors and schoolchildren are exploring facilities from home before visiting "
        "in person. Interactive tours remove spatial distances. In answering technical questions during our final demonstration and completing exit handover procedures, "
        "I was consolidating eight weeks of rich experiential learning, whilst reflecting on my entire placement confirmed that continuous technological adaptation "
        "is essential for dedicated library professionals. Meaningful service leaves lasting benefits.\\n"
    )
'''

replacements = [
    (target_w1, insert_w1, "Week 1"),
    (target_w2, insert_w2, "Week 2"),
    (target_w3, insert_w3, "Week 3"),
    (target_w4, insert_w4, "Week 4"),
    (target_w5, insert_w5, "Week 5"),
    (target_w6, insert_w6, "Week 6"),
    (target_w7, insert_w7, "Week 7"),
    (target_w8, insert_w8, "Week 8")
]

for old, new, label in replacements:
    if old in text:
        text = text.replace(old, new, 1)
        print(f"Inserted reflection for {label}")
    else:
        print(f"Error: Target for {label} not found!")
        exit(1)

builder_path.write_text(text, encoding='utf-8')
print("Successfully updated scripts/build_and_audit_senior_report.py with all 8 weekly reflections.")

# ---------------------------------------------------------
# 2. Update scripts/report/build_senior_exemplar_report.py
# ---------------------------------------------------------
docx_path = Path('scripts/report/build_senior_exemplar_report.py')
docx_text = docx_path.read_text(encoding='utf-8')

# Add add_heading_4 after add_heading_3
old_h3_def = '''def add_heading_3(doc, text):
    """Heading 3: X.Y.Z Sub-subheading (Left, Bold, Arial 11pt)."""
    p = doc.add_paragraph(style='Heading 3')
    set_para_format(p, align=WD_ALIGN_PARAGRAPH.LEFT, space_before_pt=6, space_after_pt=3, line_spacing=1.15)
    r = p.add_run(text)
    set_run_font(r, font_name="Arial", size_pt=11, bold=True)
    return p'''

new_h4_def = '''def add_heading_3(doc, text):
    """Heading 3: X.Y.Z Sub-subheading (Left, Bold, Arial 11pt)."""
    p = doc.add_paragraph(style='Heading 3')
    set_para_format(p, align=WD_ALIGN_PARAGRAPH.LEFT, space_before_pt=6, space_after_pt=3, line_spacing=1.15)
    r = p.add_run(text)
    set_run_font(r, font_name="Arial", size_pt=11, bold=True)
    return p

def add_heading_4(doc, text):
    """Heading 4: Sub-sub-subheading / Weekly Learning Reflection (Left, Bold Italic, Arial 11pt)."""
    p = doc.add_paragraph(style='Normal')
    set_para_format(p, align=WD_ALIGN_PARAGRAPH.LEFT, space_before_pt=8, space_after_pt=3, line_spacing=1.15)
    r = p.add_run(text)
    set_run_font(r, font_name="Arial", size_pt=11, bold=True, italic=True)
    return p'''

if old_h3_def in docx_text:
    docx_text = docx_text.replace(old_h3_def, new_h4_def, 1)
    print("Added add_heading_4 definition in docx builder.")
else:
    print("Warning: old_h3_def not found in docx builder!")

# Add #### parser before ### parser
old_h3_parse = '''        if line.startswith("### "):
            title = line[4:].strip()
            add_heading_3(doc, title)
            i += 1
            continue'''

new_h4_parse = '''        if line.startswith("#### "):
            title = line[5:].strip()
            add_heading_4(doc, title)
            i += 1
            continue

        if line.startswith("### "):
            title = line[4:].strip()
            add_heading_3(doc, title)
            i += 1
            continue'''

if old_h3_parse in docx_text:
    docx_text = docx_text.replace(old_h3_parse, new_h4_parse, 1)
    print("Added #### parser in docx builder.")
else:
    print("Warning: old_h3_parse not found in docx builder!")

docx_path.write_text(docx_text, encoding='utf-8')
print("Successfully updated docx builder.")
