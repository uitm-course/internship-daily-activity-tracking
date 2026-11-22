import os
import json
import re
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent
CHAPTERS_DIR = ROOT_DIR / "report" / "chapters"
ASSETS_DIR = ROOT_DIR / "report" / "assets"

def clean_markdown_text(text: str) -> str:
    # Strip markdown bold and italics
    t = re.sub(r'\*\*(.*?)\*\*', r'\1', text)
    t = re.sub(r'\*(.*?)\*', r'\1', t)
    # Strip leading bullet marks if any
    t = re.sub(r'^[\*\-]\s+', '', t)
    return t.strip()

def parse_markdown_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        
    sections = []
    current_section = None
    table_lines = []
    
    def flush_table():
        nonlocal table_lines, current_section
        if table_lines and len(table_lines) >= 3 and current_section is not None:
            headers = [clean_markdown_text(c) for c in table_lines[0].split('|')[1:-1]]
            rows = [[clean_markdown_text(c) for c in r.split('|')[1:-1]] for r in table_lines[2:]]
            caption = 'Summary Table for ' + current_section['title']
            
            # Context-sensitive captions
            h_str = " ".join(headers).lower()
            if 'parameter' in h_str or 'corporate' in h_str or current_section['number'] == '2.1':
                caption = 'Table 2.1: PPAPP Corporate Information Summary'
            elif 'standard' in h_str or 'piagam' in h_str or current_section['number'] == '2.2':
                caption = 'Table 2.2: PPAPP Official Quality Policy and Service Standards'
            elif 'branch' in h_str or 'network' in h_str or current_section['number'] == '2.4':
                caption = 'Table 2.3: PPAPP Branch Library Network'
            elif 'personnel' in h_str or 'designation' in h_str or current_section['number'] == '2.7':
                caption = 'Table 2.4: Key PPAPP Supervisory and Mentoring Personnel'
            elif 'week' in h_str or 'rotation' in h_str or '3.1' in current_section['number']:
                caption = 'Table 3.1: Eight-Week Industrial Training Rotational Schedule'
            elif 'competency' in h_str or 'skill' in h_str or '3.10' in current_section['number']:
                caption = 'Table 3.2: Technical and Professional Competencies Acquired'
            elif 'dimension' in h_str or 'academic' in h_str or '4.3' in current_section['number']:
                caption = 'Table 4.1: Comparative Operational Matrix: Academic vs. Public Library'
                
            current_section['tables'].append({
                'caption': caption,
                'headers': headers,
                'rows': rows
            })
        table_lines = []
        
    for line in lines:
        stripped = line.strip()
        if not stripped:
            flush_table()
            continue
            
        heading_match = re.match(r'^(#{1,3})\s+(.+)$', stripped)
        if heading_match:
            flush_table()
            level = len(heading_match.group(1))
            heading_text = heading_match.group(2).strip()
            
            # Matches "Chapter 1: Introduction" or "1.1 Background" or "1.1.1 Detail" or "References"
            num_match = re.match(r'^(Chapter \d+:?|\d+\.\d+(?:\.\d+)?)\s*(.*)$', heading_text)
            
            if num_match:
                number = num_match.group(1).replace(':', '').strip()
                title = clean_markdown_text(num_match.group(2).strip())
                if not title:
                    title = number
            else:
                number = f"Sec-{len(sections)+1}"
                title = clean_markdown_text(heading_text)
                
            current_section = {
                "level": level,
                "number": number,
                "title": title,
                "paragraphs": [],
                "figures": [],
                "tables": []
            }
            sections.append(current_section)
        elif stripped.startswith('|') and stripped.endswith('|'):
            table_lines.append(stripped)
        else:
            flush_table()
            if current_section is not None:
                cleaned_para = clean_markdown_text(stripped)
                if cleaned_para:
                    current_section["paragraphs"].append(cleaned_para)
                
    flush_table()
    return sections

def main():
    all_sections = []
    ordered_files = [
        "chapter-1-introduction.md",
        "chapter-2-organizational-information.md",
        "chapter-3-training-activities.md",
        "chapter-4-learning-outcomes.md",
        "chapter-5-recommendations.md"
    ]
    
    for f in ordered_files:
        filepath = CHAPTERS_DIR / f
        if filepath.exists():
            sections = parse_markdown_file(filepath)
            all_sections.extend(sections)
            
    # Attach official figures to corresponding sections
    duty_img = ASSETS_DIR / "reporting-for-duty.jpg"
    visi_img = ASSETS_DIR / "ppapp-visi-misi.jpg"
    piagam_img = ASSETS_DIR / "ppapp-piagam-pelanggan.jpg"
    dasar_img = ASSETS_DIR / "ppapp-dasar-objektif-kualiti.jpg"
    org_chart_img = ASSETS_DIR / "ppapp-org-chart.png"
    sched_img = ASSETS_DIR / "training-schedule.jpeg"
    koha_img = ASSETS_DIR / "koha-cataloguing-interface.png"
    
    for sec in all_sections:
        if sec["number"] == "1.1" and duty_img.exists() and not sec["figures"]:
            sec["figures"].append({
                "caption": "Figure 1.1: Official Placement and Reporting for Duty at PPAPP Headquarters",
                "image_path": str(duty_img),
                "width_inches": 5.5
            })
        elif sec["number"] == "2.2":
            if visi_img.exists():
                sec["figures"].append({
                    "caption": "Figure 2.1: PPAPP Official Vision and Mission Charter (2030 Vision)",
                    "image_path": str(visi_img),
                    "width_inches": 4.8
                })
            if piagam_img.exists():
                sec["figures"].append({
                    "caption": "Figure 2.2: PPAPP Official Client Charter (Piagam Pelanggan)",
                    "image_path": str(piagam_img),
                    "width_inches": 4.8
                })
            if dasar_img.exists():
                sec["figures"].append({
                    "caption": "Figure 2.3: PPAPP Quality Policy and Objectives (Dasar & Objektif Kualiti)",
                    "image_path": str(dasar_img),
                    "width_inches": 4.8
                })
        elif sec["number"] == "2.3" and org_chart_img.exists() and not sec["figures"]:
            sec["figures"].append({
                "caption": "Figure 2.4: Official Organizational Chart of PPAPP (Reconstructed High-Resolution Chart)",
                "image_path": str(org_chart_img),
                "width_inches": 6.0
            })
        elif sec["number"] == "3.1" and sched_img.exists() and not sec["figures"]:
            sec["figures"].append({
                "caption": "Figure 3.1: Approved Eight-Week Departmental Rotational Schedule",
                "image_path": str(sched_img),
                "width_inches": 5.5
            })
        elif sec["number"] == "3.2.1" and koha_img.exists() and not sec["figures"]:
            sec["figures"].append({
                "caption": "Figure 3.2: Koha ILS Bibliographic Cataloguing Interface (MARC21 Record Entry)",
                "image_path": str(koha_img),
                "width_inches": 5.5
            })
            
    acknowledgement_text = (
        "In the name of Allah, the Most Gracious, the Most Merciful. All praise is due to Allah SWT for providing me with the strength, health and perseverance to successfully complete my eight-week industrial training attachment (IML310) at Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP) from 27 July 2026 to 18 September 2026.\n\n"
        "First and foremost, I wish to express my deepest gratitude to my academic supervisor and Faculty Coordinator, Dr. Noryana binti Ahmad Khusaini, for her invaluable guidance, constructive critique and continuous encouragement throughout this academic journey.\n\n"
        "I extend my sincere appreciation to the management of Perbadanan Perpustakaan Awam Pulau Pinang, particularly Puan Norlina binti Ahmad, Director of PPAPP, for granting me the privilege to undergo my industrial training at this esteemed statutory institution. Special thanks go to my dedicated host supervisor, Puan Norma binti Abdullah @ Omar, for orchestrating a well-rounded rotational schedule across all operational divisions.\n\n"
        "I also wish to record my heartfelt thanks to the divisional mentors who generously shared their professional expertise: Puan Hasliza and Encik Parmeswaran in Technical Processing, Puan Asmah in Circulation, Encik Mohd Hafiz in Information Technology and Puan Siti Hajar in Library Networks. Finally, I thank my beloved family and colleagues at Perpustakaan Tun Abdul Razak (PTAR), UiTM Pulau Pinang, for their unwavering moral support."
    )
    
    reference_list = [
        "American Psychological Association. (2020). Publication manual of the American Psychological Association (7th ed.). https://doi.org/10.1037/0000165-000",
        "Malaysian Qualifications Agency. (2013). Programme standards: Information science. Malaysian Qualifications Agency. https://www2.mqa.gov.my/qad/garispanduan/2013/2013%2012%2017%20PS_Info%20Sci_BI.pdf",
        "Perbadanan Perpustakaan Awam Pulau Pinang. (2023, January 30). Dasar Kualiti dan Piagam Pelanggan Perbadanan Perpustakaan Awam Pulau Pinang [Quality Policy and Client Charter]. PPAPP Corporate Portal. https://www.penanglib.gov.my",
        "Sinnasamy, J., & Edzan, N. N. (2015). Bridging the gap between theory and practice: Industrial training in library and information science education in Malaysia. Malaysian Journal of Library & Information Science, 20(2), 45-58.",
        "Universiti Teknologi MARA. (2025). Student guide: IML310 library fieldworks (Version 1). College of Computing, Informatics and Mathematics, Universiti Teknologi MARA."
    ]
    
    request_payload = {
        "student": {
            "name": "Muhamad Nasrul Bin Hussain",
            "student_id": "2024620964",
            "class_group": "KCDIM1445E",
            "programme_name": "Diploma in Library Informatics (IM144)",
            "faculty_campus": "UiTM Cawangan Kedah, Kampus Sungai Petani"
        },
        "assignment": {
            "course_code": "IML310",
            "subject_name": "Library Fieldworks",
            "lecturer_name": "Dr. Noryana binti Ahmad Khusaini",
            "assignment_title": "Industrial Training Final Report\nPERBADANAN PERPUSTAKAAN AWAM PULAU PINANG (PPAPP)",
            "submission_date": "2026-11-26"
        },
        "acknowledgement": acknowledgement_text,
        "references": reference_list,
        "sections": all_sections
    }
    
    out_file = ROOT_DIR / "report_payload.json"
    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(request_payload, f, indent=2, ensure_ascii=False)
        
    print(f"Successfully compiled {len(all_sections)} sections into {out_file}")
    total_figs = sum(len(s.get("figures", [])) for s in all_sections)
    total_tabs = sum(len(s.get("tables", [])) for s in all_sections)
    print(f"Total Figures: {total_figs}, Total Tables: {total_tabs}")

if __name__ == "__main__":
    main()
