import json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent
file_path = REPO_ROOT / 'draft_payload.json'

with open(file_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

for section in data['sections']:
    if section['number'] == '1.1':
        # Remove the text placeholder
        section['paragraphs'] = [p for p in section['paragraphs'] if "[TABLE 1.1" not in p]
        
        # Add the image as a figure
        section['figures'] = [
            {
                "caption": "Industrial Training Schedule (27 July - 18 September 2026)",
                "image_path": str(REPO_ROOT / 'report' / 'assets' / 'training-schedule.jpeg'),
                "width_inches": 6.5
            }
        ]

with open(file_path, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2)

print("Updated payload with the image.")
