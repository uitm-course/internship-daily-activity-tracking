import json
from pathlib import Path

with open('staff_data/staff_details_full.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

targets = ['NORLINA', 'NORMA', 'HASLIZA', 'PARMESWARAN', 'ASMAH', 'HAFIZ', 'HAJAR', 'ZAMBRI']

for k, v in data.items():
    if any(t in k.upper() for t in targets):
        print(f"Name: {k}")
        print(f"  Organization: {v.get('Organization Structure')}")
        print(f"  Designation: {v.get('Designation')}")
        print(f"  Email: {v.get('Login User Name (email)')}")
        print("-" * 50)
