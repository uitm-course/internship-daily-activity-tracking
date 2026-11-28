import json
import sys
sys.path.insert(0, r"D:\GitHub\uitm-course\humanizer\scripts")
from verify_humanized import audit_text

from pathlib import Path

payload_path = Path("data/report_payload.json")
if not payload_path.exists():
    payload_path = Path("report_payload.json")

with open(payload_path, "r", encoding="utf-8") as f:
    data = json.load(f)

print("Auditing report_payload.json across all sections...")
total_paras = 0
failed_paras = 0
warnings_count = 0

for s in data["sections"]:
    for p_idx, p in enumerate(s["paragraphs"]):
        total_paras += 1
        res = audit_text(p)
        if not res["passed"]:
            failed_paras += 1
            print(f"[FAIL] Section {s['number']} '{s['title']}' Para {p_idx+1}:")
            for err in res["errors"]:
                print(f"   Error: {err}")
        if res["warnings"]:
            warnings_count += len(res["warnings"])
            print(f"[WARN] Section {s['number']} '{s['title']}' Para {p_idx+1}:")
            for w in res["warnings"]:
                print(f"   Warn: {w}")

print("-" * 50)
print(f"Total paragraphs audited: {total_paras}")
print(f"Failed paragraphs: {failed_paras}")
print(f"Total warnings: {warnings_count}")
if failed_paras == 0 and warnings_count == 0:
    print("PERFECT! ZERO ERRORS AND ZERO WARNINGS ACROSS ENTIRE REPORT PAYLOAD!")
