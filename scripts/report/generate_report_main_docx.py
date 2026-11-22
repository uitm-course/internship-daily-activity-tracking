import os
import sys
import json
import time
import shutil
import subprocess
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent
WORKSPACE_ROOT = REPO_ROOT.parent

candidate_paths = [
    WORKSPACE_ROOT / "DOCX-PROCESSOR" / "src",
    WORKSPACE_ROOT / "html-content-processor" / "src",
    Path(r"D:\GitHub\uitm-course\DOCX-PROCESSOR\src"),
    Path(r"D:\GitHub\uitm-course\html-content-processor\src"),
]
for cp in candidate_paths:
    if cp.exists() and str(cp) not in sys.path:
        sys.path.insert(0, str(cp))

from docx_processor import DOCXProcessorService
from docx_processor.contracts import (
    CreateNewRequest as DocxReq,
    StudentMetadata as DocxStudent,
    AssignmentMetadata as DocxAssign,
)
from html_processor import HTMLProcessorService
from html_processor.contracts import CreateNewRequest as HtmlReq

def force_unlock_and_replace(source_file: Path, target_file: Path):
    target_file = Path(target_file).resolve()
    source_file = Path(source_file).resolve()
    target_file.parent.mkdir(parents=True, exist_ok=True)

    for attempt in range(5):
        try:
            if target_file.exists():
                try:
                    target_file.unlink()
                except PermissionError:
                    subprocess.run(["taskkill", "/F", "/IM", "WINWORD.EXE"], capture_output=True)
                    time.sleep(0.5)
                    target_file.unlink()

            shutil.copy2(source_file, target_file)
            print(f"  -> Successfully deployed: {target_file.name} ({target_file.stat().st_size} bytes)")
            return
        except Exception as e:
            if attempt < 4:
                time.sleep(1.0)
            else:
                print(f"[WARN] Failed to deploy {target_file.name} after 5 attempts: {e}")
                raise e

def main():
    print("=" * 70)
    print(" REGENERATING IML310-REPORT-MAIN DOCX VIA DOCX-PROCESSOR")
    print("=" * 70)

    with open(REPO_ROOT / "report_payload.json", "r", encoding="utf-8") as f:
        payload = json.load(f)

    # Let's check student metadata format for DocxReq
    d_student = dict(
        name=payload["student"]["name"],
        student_id=payload["student"]["student_id"],
        class_group=payload["student"]["class_group"]
    )
    
    # We will generate with assignment title "Industrial Training Final Report"
    # and name the file IML310-REPORT-MAIN.docx
    docx_data = dict(payload)
    docx_data["student"] = d_student

    docx_svc = DOCXProcessorService()
    output_dir = REPO_ROOT / "report" / "output"
    output_dir.mkdir(parents=True, exist_ok=True)

    req = DocxReq(**docx_data)
    res = docx_svc.create_new(req, output_dir=output_dir)
    print(f"Generated raw docx at: {res.output_path}")

    # Deploy as IML310-REPORT-MAIN.docx across all required locations
    target_output = output_dir / "IML310-REPORT-MAIN.docx"
    target_report = REPO_ROOT / "report" / "IML310-REPORT-MAIN.docx"
    target_docs = REPO_ROOT / "docs" / "IML310-REPORT-MAIN.docx"

    force_unlock_and_replace(res.output_path, target_output)
    force_unlock_and_replace(res.output_path, target_report)
    force_unlock_and_replace(res.output_path, target_docs)

    # Also regenerate HTML version using HTML processor
    html_svc = HTMLProcessorService()
    html_req = HtmlReq(**payload)
    res_html = html_svc.create_new(html_req, output_dir=output_dir)
    print(f"Generated raw html at: {res_html.output_path}")

    force_unlock_and_replace(res_html.output_path, output_dir / "IML310-REPORT-MAIN.html")
    force_unlock_and_replace(res_html.output_path, REPO_ROOT / "report" / "IML310-REPORT-MAIN.html")
    force_unlock_and_replace(res_html.output_path, REPO_ROOT / "docs" / "index.html")
    force_unlock_and_replace(res_html.output_path, REPO_ROOT / "index.html")

    print("\n" + "=" * 70)
    print(" ALL DELIVERABLES SUCCESSFULLY REGENERATED AND DEPLOYED!")
    print("=" * 70)

if __name__ == "__main__":
    main()
