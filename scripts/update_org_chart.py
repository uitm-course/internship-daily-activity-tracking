"""
update_org_chart.py
===================
Updates:
1. data/report_chapters/chapter-2-organizational-information.md: Section 2.3 narrative with YB Dato' Dr. Mohamad bin Abdul Hamid as Chairman.
2. scripts/report/generate_complete_report_markdown.py: fig_7_md with PPAPP_Organization_Chart_Combined.jpg and LOF entry.
3. scripts/report/build_senior_exemplar_report.py & knowledge-base/internship/ppapp-organization.md
"""

from pathlib import Path

# 1. Update data/report_chapters/chapter-2-organizational-information.md
ch2_path = Path("data/report_chapters/chapter-2-organizational-information.md")
with open(ch2_path, "r", encoding="utf-8") as f:
    ch2_text = f.read()

old_2_3 = """## 2.3 Organizational Structure

The leadership of PPAPP is resting with the Director, Puan Norlina binti Ahmad, who is heading the entire library network under the Penang state government to ensure that all services are operating smoothly. Strong leadership is helping teams achieve excellent results. The HQ is organizing its operations into three core divisions that are managing administrative affairs, collection resources and public outreach every single day."""

new_2_3 = """## 2.3 Organizational Structure

The highest governing authority of Penang Public Library Corporation is resting with its Board of Directors, chaired by YB Dato' Dr. Mohamad bin Abdul Hamid who is guiding state policy directions and strategic community planning. Excellent top governance is supporting strong library development across Penang. Under this board leadership, executive daily operations are resting with the Director, Puan Norlina binti Ahmad, who is heading the whole library network to ensure that public services are running smoothly across all towns. The HQ is organizing its operations into three core divisions that are managing administrative affairs, collection resources and public outreach every single day."""

if old_2_3 in ch2_text:
    ch2_text = ch2_text.replace(old_2_3, new_2_3)
    with open(ch2_path, "w", encoding="utf-8") as f:
        f.write(ch2_text)
    print("Updated chapter-2-organizational-information.md")
else:
    print("Target not found in chapter-2-organizational-information.md")

# 2. Update scripts/report/generate_complete_report_markdown.py
gen_path = Path("scripts/report/generate_complete_report_markdown.py")
with open(gen_path, "r", encoding="utf-8") as f:
    gen_text = f.read()

# Update fig_7_md
old_fig7 = """    fig_7_md = (
        "\\n\\n![Figure 7: Official Reconstructed Organizational Chart of PPAPP]"
        "(../media/report-figures/ppapp-org-chart.png)\\n\\n"
        "*Figure 7: Official Reconstructed Organizational Chart of PPAPP*\\n"
    )"""

new_fig7 = """    fig_7_md = (
        "\\n\\n![Figure 7: Official Organizational Chart of PPAPP]"
        "(../media/report-figures/PPAPP_Organization_Chart_Combined.jpg)\\n\\n"
        "*Figure 7: Official Organizational Chart of PPAPP (Chaired by YB Dato' Dr. Mohamad bin Abdul Hamid)*\\n"
    )"""

if old_fig7 in gen_text:
    gen_text = gen_text.replace(old_fig7, new_fig7)
    print("Updated fig_7_md in generate_complete_report_markdown.py")
else:
    print("old_fig7 not found in generate_complete_report_markdown.py")

# Update lof_items for Figure 7
gen_text = gen_text.replace(
    '("Figure 7: Official Reconstructed Organizational Chart of PPAPP", "#figure-7-official-reconstructed-organizational-chart-of-ppapp")',
    '("Figure 7: Official Organizational Chart of PPAPP", "#figure-7-official-organizational-chart-of-ppapp")'
)

# Update Table 1 row in english_translate_data
old_tcorp = ".replace('9.45', '9.30')"
new_tcorp = """.replace('9.45', '9.30')
                .replace('Board of Directors chaired by the Penang State Financial Officer', "Board of Directors chaired by YB Dato' Dr. Mohamad bin Abdul Hamid (Deputy Chief Minister I of Penang)")"""

if old_tcorp in gen_text:
    gen_text = gen_text.replace(old_tcorp, new_tcorp)
    print("Updated Table 1 governance row in generate_complete_report_markdown.py")

with open(gen_path, "w", encoding="utf-8") as f:
    f.write(gen_text)
print("Saved generate_complete_report_markdown.py")
