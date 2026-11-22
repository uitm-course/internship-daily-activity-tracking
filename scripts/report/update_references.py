import json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent
file_path = REPO_ROOT / 'draft_payload.json'

with open(file_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

# Update references
data['references'] = [
    "Perbadanan Perpustakaan Awam Pulau Pinang. (n.d.). Official website. Retrieved from http://www.penanglib.gov.my"
]

with open(file_path, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2)

print("Updated references in payload.")
