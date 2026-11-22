import sys
import json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent
CANDIDATE_PATHS = [
    REPO_ROOT.parent / "html-content-processor" / "src",
    Path(r"D:\GitHub\uitm-course\html-content-processor\src"),
    Path(r"D:\_ASSISTANTS\COURSES\TOOLS\WORD-PROCESSORS\HTML-CONTENT-PROCESSOR\src"),
]
for p in CANDIDATE_PATHS:
    if p.exists():
        sys.path.insert(0, str(p))
        break

from html_processor.service import HTMLProcessorService
from html_processor.contracts.requests import CreateNewRequest

def main():
    payload_file = REPO_ROOT / "report_payload.json"
    with open(payload_file, 'r', encoding='utf-8') as f:
        payload = json.load(f)

    request = CreateNewRequest(**payload)
    service = HTMLProcessorService()
    
    output_dir = REPO_ROOT / "report" / "output"
    output_dir.mkdir(parents=True, exist_ok=True)
    result = service.create_new(request, output_dir)
    
    print(f"Generated HTML report at: {result.output_path}")
    print("\nValidation Items:")
    for item in result.validation_items:
        status_str = getattr(item.status, 'value', getattr(item.status, 'name', str(item.status))).upper()
        print(f"- [{status_str}] {item.label}: {item.details}")
        
    print("\nChange Summary:")
    for change in result.change_summary:
        print(f"- {change}")

if __name__ == "__main__":
    main()
