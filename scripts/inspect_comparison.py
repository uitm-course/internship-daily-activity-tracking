import json

with open("scratch_all_days.json", "r", encoding="utf-8") as f:
    days = json.load(f)

weeks = {
    "3.2.1 (Week 1)": ["1", "2", "3", "4", "5"],
    "3.2.2 (Week 2)": ["6", "7", "8", "9", "10"],
    "3.2.3 (Week 3)": ["11", "12", "13", "14", "15", "16"],
    "3.2.4 (Week 4)": ["17", "18", "19", "20", "21"],
    "3.2.5 (Week 5)": ["22", "23", "24", "25", "26"],
    "3.2.6 (Week 6)": ["27", "28", "29", "30"],
    "3.2.7 (Week 7)": ["31", "32", "33", "34", "35"],
    "3.2.8 (Week 8)": ["36", "special", "37", "38"]
}

for w_name, d_list in weeks.items():
    print(f"==================== {w_name} ====================")
    for d in d_list:
        info = days.get(d, {})
        dt = info.get("date", "")
        work = info.get("work", "")
        sup = info.get("supervisor", "")
        print(f"--- Day {d} | {dt} | Supervisor: {sup} ---")
        print(work)
        print()
