import json
from pathlib import Path

path = Path("data/report_payload.json")
payload = json.loads(path.read_text(encoding="utf-8"))

# 1. Remove 3.3.4 from sections
payload["sections"] = [s for s in payload["sections"] if s.get("number") != "3.3.4"]

# 2. Clean table in 3.1
for s in payload["sections"]:
    for t in s.get("tables", []):
        for row in t.get("rows", []):
            for i in range(len(row)):
                row[i] = row[i].replace("PC diagnostics, RAM/PSU upgrades, T568B cabling and server logs", "PC diagnostics, RAM/PSU upgrades and T568B cabling")
                row[i] = row[i].replace("; Koha server logs and digital portal verification.", ".")
                row[i] = row[i].replace("; Koha server logs and digital portal verification", "")
                row[i] = row[i].replace(", server access logs", "")
                row[i] = row[i].replace("; monitoring Koha server access logs.", ".")
                row[i] = row[i].replace("; monitoring Koha server access logs", "")
                row[i] = row[i].replace(", Koha server access log monitoring.", ".")
                row[i] = row[i].replace(", Koha server access log monitoring", "")

path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
print("Saved data/report_payload.json. Section count:", len(payload["sections"]))
