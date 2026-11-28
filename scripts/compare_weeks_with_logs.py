import json
from pathlib import Path

# Load authentic days
with open("scratch_all_days.json", "r", encoding="utf-8") as f:
    days = json.load(f)

# Load current report text
report_text = Path("report/IML310-INTERN-REPORT.md").read_text(encoding="utf-8")

weeks_info = [
    ("Week 1", "3.2.1", ["1", "2", "3", "4", "5"]),
    ("Week 2", "3.2.2", ["6", "7", "8", "9", "10"]),
    ("Week 3", "3.2.3", ["11", "12", "13", "14", "15", "16"]),
    ("Week 4", "3.2.4", ["17", "18", "19", "20", "21"]),
    ("Week 5", "3.2.5", ["22", "23", "24", "25", "26"]),
    ("Week 6", "3.2.6", ["27", "28", "29", "30"]),
    ("Week 7", "3.2.7", ["31", "32", "33", "34", "35"]),
    ("Week 8", "3.2.8", ["36", "special", "37", "38"]),
]

for w_label, sec_num, day_keys in weeks_info:
    print(f"======================================================================")
    print(f"                       {w_label} ({sec_num})")
    print(f"======================================================================")
    
    # Extract report text for this section
    start_str = f"### {sec_num}"
    start_pos = report_text.find(start_str)
    next_sec = f"### 3.2.{int(sec_num[-1])+1}" if int(sec_num[-1]) < 8 else "### Table 5:"
    end_pos = report_text.find(next_sec, start_pos) if start_pos != -1 else -1
    
    sec_content = report_text[start_pos:end_pos].strip() if start_pos != -1 and end_pos != -1 else "NOT FOUND"
    print("--- CURRENT REPORT TEXT ---")
    print(sec_content)
    print()
    print("--- AUTHENTIC DAILY LOGS ---")
    for dk in day_keys:
        d_info = days.get(dk, {})
        dt = d_info.get("date", "")
        work = d_info.get("work", "")
        sup = d_info.get("supervisor", "")
        # clean reflection and word count from work
        refl_idx = work.find("Reflection.")
        work_core = work[:refl_idx].strip() if refl_idx != -1 else work.strip()
        print(f"Day {dk} ({dt}) [Sup: {sup.split()[0] if sup else 'N/A'}]:")
        print(f"  {work_core}")
    print()
