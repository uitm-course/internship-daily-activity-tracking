"""
apply_bm_department_names.py
============================
Updates Department, Division, and Unit names to authentic Bahasa Melayu across:
1. data/report_chapters/chapter-2-organizational-information.md
2. data/report_chapters/chapter-3-training-activities.md
3. scripts/report/generate_complete_report_markdown.py (Table of Contents, Table 3, Table 5, Table B.1)
"""

from pathlib import Path
import re

# 1. Update Chapter 2
ch2_path = Path("data/report_chapters/chapter-2-organizational-information.md")
with open(ch2_path, "r", encoding="utf-8") as f:
    ch2 = f.read()

# Replace section 2.3 headings and department mentions
ch2 = ch2.replace(
    "### 2.3.1 Management Services Division",
    "### 2.3.1 Bahagian Khidmat Pengurusan (BKP)"
)
ch2 = ch2.replace(
    "### 2.3.2 Information Resource Development Division",
    "### 2.3.2 Bahagian Pembangunan Sumber Maklumat (BPSM)"
)
ch2 = ch2.replace(
    "### 2.3.3 Library Services and Network Division",
    "### 2.3.3 Bahagian Perkhidmatan Perpustakaan dan Rangkaian (BPPR)"
)
ch2 = ch2.replace(
    "central information technology division called the Information Technology Division",
    "central information technology unit called Bahagian Teknologi Maklumat (BTM)"
)

with open(ch2_path, "w", encoding="utf-8") as f:
    f.write(ch2)
print("Updated chapter-2-organizational-information.md")

# 2. Update Chapter 3
ch3_path = Path("data/report_chapters/chapter-3-training-activities.md")
with open(ch3_path, "r", encoding="utf-8") as f:
    ch3 = f.read()

ch3 = ch3.replace(
    "## 3.2 Technical and Documentation Unit (Week 1)",
    "## 3.2 Unit Pendokumentasian dan Teknikal (Week 1)"
)
ch3 = ch3.replace(
    "## 3.3 Information Technology Division (Week 2)",
    "## 3.3 Bahagian Teknologi Maklumat (Week 2)"
)
ch3 = ch3.replace(
    "## 3.4 Circulation Unit (Week 3)",
    "## 3.4 Unit Sirkulasi (Week 3)"
)
ch3 = ch3.replace(
    "## 3.5 Library Networks Division (Week 4)",
    "## 3.5 Bahagian Rangkaian Perpustakaan (Week 4)"
)
ch3 = ch3.replace(
    "## 3.6 Library Services Division - HQ Operations (Week 5)",
    "## 3.6 Bahagian Perkhidmatan Perpustakaan - Operasi HQ (Week 5)"
)

with open(ch3_path, "w", encoding="utf-8") as f:
    f.write(ch3)
print("Updated chapter-3-training-activities.md")

# 3. Update generate_complete_report_markdown.py
gen_path = Path("scripts/report/generate_complete_report_markdown.py")
with open(gen_path, "r", encoding="utf-8") as f:
    gen = f.read()

# TOC updates
gen = gen.replace(
    '("    2.3.1 Management Services Division", "#231-management-services-division"),',
    '("    2.3.1 Bahagian Khidmat Pengurusan (BKP)", "#231-bahagian-khidmat-pengurusan-bkp"),'
)
gen = gen.replace(
    '("    2.3.2 Information Resource Development Division", "#232-information-resource-development-division"),',
    '("    2.3.2 Bahagian Pembangunan Sumber Maklumat (BPSM)", "#232-bahagian-pembangunan-sumber-maklumat-bpsm"),'
)
gen = gen.replace(
    '("    2.3.3 Library Services and Network Division", "#233-library-services-and-network-division"),',
    '("    2.3.3 Bahagian Perkhidmatan Perpustakaan dan Rangkaian (BPPR)", "#233-bahagian-perkhidmatan-perpustakaan-dan-rangkaian-bppr"),'
)

gen = gen.replace(
    '("  3.2 Technical and Documentation Unit (Week 1)", "#32-technical-and-documentation-unit-week-1"),',
    '("  3.2 Unit Pendokumentasian dan Teknikal (Week 1)", "#32-unit-pendokumentasian-dan-teknikal-week-1"),'
)
gen = gen.replace(
    '("  3.3 Information Technology Division (Week 2)", "#33-information-technology-division-week-2"),',
    '("  3.3 Bahagian Teknologi Maklumat (Week 2)", "#33-bahagian-teknologi-maklumat-week-2"),'
)
gen = gen.replace(
    '("  3.4 Circulation Unit (Week 3)", "#34-circulation-unit-week-3"),',
    '("  3.4 Unit Sirkulasi (Week 3)", "#34-unit-sirkulasi-week-3"),'
)
gen = gen.replace(
    '("  3.5 Library Networks Division (Week 4)", "#35-library-networks-division-week-4"),',
    '("  3.5 Bahagian Rangkaian Perpustakaan (Week 4)", "#35-bahagian-rangkaian-perpustakaan-week-4"),'
)
gen = gen.replace(
    '("  3.6 Library Services Division - HQ Operations (Week 5)", "#36-library-services-division---hq-operations-week-5"),',
    '("  3.6 Bahagian Perkhidmatan Perpustakaan - Operasi HQ (Week 5)", "#36-bahagian-perkhidmatan-perpustakaan---operasi-hq-week-5"),'
)

# Table 3 (t_dept_data): Keep original Malay names!
old_dept_block = """    # 2. Translate Departmental Structure (Table 3)
    if 't_dept_data' in data_vars:
        translated_dept = []
        for row in data_vars['t_dept_data']:
            if len(row) == 2:
                unit, func = row
                unit_en = (
                    unit
                    .replace("Unit Pendokumentasian dan Teknikal (BPSM)", "Technical and Documentation Unit (BPSM)")
                    .replace("Bahagian Teknologi Maklumat (BTM)", "Information Technology Division (BTM)")
                    .replace("Unit Sirkulasi (BPPR)", "Circulation Unit (BPPR)")
                    .replace("Unit Rujukan dan Malaysiana", "Reference and Malaysiana Unit")
                    .replace("Bahagian Rangkaian Perpustakaan", "Library Networks Division")
                    .replace("Bahagian Khidmat Pengurusan (BKP)", "Management Services Division (BKP)")
                )
                func_en = (
                    func
                    .replace("facilitates", "assists with")
                    .replace("archives", "collections")
                    .replace("archive", "collection")
                )
                translated_dept.append((unit_en, func_en))
            else:
                translated_dept.append(row)
        data_vars['t_dept_data'] = translated_dept"""

new_dept_block = """    # 2. Departmental Structure (Table 3) - Retain authentic Bahasa Melayu names
    if 't_dept_data' in data_vars:
        cleaned_dept = []
        for row in data_vars['t_dept_data']:
            if len(row) == 2:
                unit, func = row
                # Standardize authentic BM names
                unit_bm = (
                    unit
                    .replace("Technical and Documentation Unit (BPSM)", "Unit Pendokumentasian dan Teknikal (BPSM)")
                    .replace("Information Technology Division (BTM)", "Bahagian Teknologi Maklumat (BTM)")
                    .replace("Circulation Unit (BPPR)", "Unit Sirkulasi & Kaunter Perkhidmatan (BPPR)")
                    .replace("Unit Sirkulasi (BPPR)", "Unit Sirkulasi & Kaunter Perkhidmatan (BPPR)")
                    .replace("Reference and Malaysiana Unit", "Unit Rujukan dan Koleksi Malaysiana (BPPR)")
                    .replace("Library Networks Division & Bergerak", "Bahagian Rangkaian Perpustakaan & Perpustakaan Bergerak")
                    .replace("Library Networks Division", "Bahagian Rangkaian Perpustakaan & Perpustakaan Bergerak")
                    .replace("Management Services Division (BKP)", "Bahagian Khidmat Pengurusan (BKP)")
                )
                func_en = (
                    func
                    .replace("facilitates", "assists with")
                    .replace("archives", "collections")
                    .replace("archive", "collection")
                )
                cleaned_dept.append((unit_bm, func_en))
            else:
                cleaned_dept.append(row)
        data_vars['t_dept_data'] = cleaned_dept"""

if old_dept_block in gen:
    gen = gen.replace(old_dept_block, new_dept_block)
    print("Updated Table 3 logic in generate_complete_report_markdown.py")
else:
    print("old_dept_block not found in generate_complete_report_markdown.py")

# Table 5 (t_rot_data): Retain authentic BM names
old_rot_block = """    # 3. Translate Rotational Schedule (Table 5)
    if 't_rot_data' in data_vars:
        translated_rot = []
        for row in data_vars['t_rot_data']:
            wk, dept, focus = row
            dept_en = (
                dept
                .replace("Unit Pendokumentasian dan Teknikal (BPSM)", "Technical and Documentation Unit (BPSM)")
                .replace("Bahagian Teknologi Maklumat (BTM)", "Information Technology Division (BTM)")
                .replace("Unit Sirkulasi (BPPR)", "Circulation Unit (BPPR)")
                .replace("Bahagian Rangkaian Perpustakaan", "Library Networks Division")
                .replace("Bahagian Perkhidmatan Perpustakaan", "Library Services Division")
                .replace("Bahagian Khidmat Pengurusan", "Management Services Division")
            )
            translated_rot.append((wk, dept_en, focus))
        data_vars['t_rot_data'] = translated_rot"""

new_rot_block = """    # 3. Rotational Schedule (Table 5) - Retain authentic Bahasa Melayu names
    if 't_rot_data' in data_vars:
        cleaned_rot = []
        for row in data_vars['t_rot_data']:
            wk, dept, focus = row
            dept_bm = (
                dept
                .replace("Technical and Documentation Unit (BPSM)", "Unit Pendokumentasian dan Teknikal (BPSM)")
                .replace("Information Technology Division (BTM)", "Bahagian Teknologi Maklumat (BTM)")
                .replace("Circulation Unit (BPPR)", "Unit Sirkulasi (BPPR)")
                .replace("Library Networks Division", "Bahagian Rangkaian Perpustakaan")
                .replace("Library Services Division", "Bahagian Perkhidmatan Perpustakaan")
                .replace("Management Services Division", "Bahagian Khidmat Pengurusan")
            )
            cleaned_rot.append((wk, dept_bm, focus))
        data_vars['t_rot_data'] = cleaned_rot"""

if old_rot_block in gen:
    gen = gen.replace(old_rot_block, new_rot_block)
    print("Updated Table 5 logic in generate_complete_report_markdown.py")
else:
    print("old_rot_block not found in generate_complete_report_markdown.py")

# Table B.1: Retain authentic BM names
old_b1_block = """    # 4. Translate Table B.1 (Logbook Verification Matrix)
    if 't_b1_data' in data_vars:
        translated_b1 = []
        for row in data_vars['t_b1_data']:
            if len(row) == 4:
                wk, days, dept_tasks, sup_stat = row
                dept_tasks_en = (
                    dept_tasks
                    .replace("Unit Pendokumentasian & Teknikal (BPSM)", "Technical and Documentation Unit (BPSM)")
                    .replace("Unit Pendokumentasian dan Teknikal", "Technical and Documentation Unit")
                    .replace("Bahagian Teknologi Maklumat (BTM)", "Information Technology Division (BTM)")
                    .replace("Bahagian Teknologi Maklumat", "Information Technology Division")
                    .replace("Unit Sirkulasi (BPPR)", "Circulation Unit (BPPR)")
                    .replace("Unit Sirkulasi", "Circulation Unit")
                    .replace("Bahagian Rangkaian Perpustakaan", "Library Networks Division")
                    .replace("Bahagian Perkhidmatan Perpustakaan", "Library Services Division")
                    .replace("Bahagian Khidmat Pengurusan", "Management Services Division")
                )
                translated_b1.append((wk, days, dept_tasks_en, sup_stat))
            else:
                translated_b1.append(row)
        data_vars['t_b1_data'] = translated_b1"""

new_b1_block = """    # 4. Table B.1 (Logbook Verification Matrix) - Retain authentic Bahasa Melayu names
    if 't_b1_data' in data_vars:
        cleaned_b1 = []
        for row in data_vars['t_b1_data']:
            if len(row) == 4:
                wk, days, dept_tasks, sup_stat = row
                dept_tasks_bm = (
                    dept_tasks
                    .replace("Technical and Documentation Unit (BPSM)", "Unit Pendokumentasian dan Teknikal (BPSM)")
                    .replace("Technical and Documentation Unit", "Unit Pendokumentasian dan Teknikal")
                    .replace("Information Technology Division (BTM)", "Bahagian Teknologi Maklumat (BTM)")
                    .replace("Information Technology Division", "Bahagian Teknologi Maklumat")
                    .replace("Circulation Unit (BPPR)", "Unit Sirkulasi (BPPR)")
                    .replace("Circulation Unit", "Unit Sirkulasi")
                    .replace("Library Networks Division", "Bahagian Rangkaian Perpustakaan")
                    .replace("Library Services Division", "Bahagian Perkhidmatan Perpustakaan")
                    .replace("Management Services Division", "Bahagian Khidmat Pengurusan")
                )
                cleaned_b1.append((wk, days, dept_tasks_bm, sup_stat))
            else:
                cleaned_b1.append(row)
        data_vars['t_b1_data'] = cleaned_b1"""

if old_b1_block in gen:
    gen = gen.replace(old_b1_block, new_b1_block)
    print("Updated Table B.1 logic in generate_complete_report_markdown.py")
else:
    print("old_b1_block not found in generate_complete_report_markdown.py")

with open(gen_path, "w", encoding="utf-8") as f:
    f.write(gen)
print("Saved generate_complete_report_markdown.py successfully.")
