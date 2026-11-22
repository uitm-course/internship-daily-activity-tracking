import os
import sys
import json
import time
import shutil
import subprocess
import argparse
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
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
            print(f"  -> Deployed: {target_file.name} ({target_file.stat().st_size} bytes)")
            return
        except Exception as e:
            if attempt < 4:
                time.sleep(1.0)
            else:
                print(f"[WARN] Failed to deploy {target_file.name}: {e}")
                raise e

def run_post_processing(docx_path: Path):
    print("\n2. Executing Post-Processing Pipeline Guardrails...")
    scripts_dir = REPO_ROOT / "scripts"
    pipeline = [
        scripts_dir / "apply_page_breaks_and_chapter_renaming.py",
        scripts_dir / "apply_suggestions_1_and_4.py",
        scripts_dir / "fix_table_fonts_to_arial_11.py",
        scripts_dir / "add_appendices_to_report.py",
        scripts_dir / "fix_tof_and_lot.py",
        scripts_dir / "remove_colons_and_brackets.py"
    ]
    for script in pipeline:
        if script.exists():
            print(f"  -> Running {script.name}...")
            res = subprocess.run([sys.executable, str(script)], capture_output=True, text=True)
            if res.returncode != 0:
                print(f"  [WARN] {script.name} error: {res.stderr[:200]}")
            else:
                print(f"  ✓ {script.name} completed.")
        else:
            print(f"  [INFO] Optional script {script.name} not found, skipping.")

def convert_docx_to_pdf_via_word(docx_path: Path, pdf_path: Path):
    import win32com.client
    print(f"\nExporting PDF via Microsoft Word COM engine...")
    docx_path = Path(docx_path).resolve()
    pdf_path = Path(pdf_path).resolve()

    subprocess.run(["taskkill", "/F", "/IM", "WINWORD.EXE"], capture_output=True)
    time.sleep(0.5)

    word = win32com.client.Dispatch("Word.Application")
    word.Visible = False
    word.DisplayAlerts = 0  # wdAlertsNone

    try:
        doc = word.Documents.Open(str(docx_path))
        try:
            for field in doc.Fields:
                field.Update()
            for toc in doc.TablesOfContents:
                toc.Update()
        except Exception as e:
            print(f"  [Note] Field update note: {e}")

        # 17 = wdFormatPDF
        doc.SaveAs(str(pdf_path), FileFormat=17)
        doc.Close(False)
        print(f"  -> Generated PDF: {pdf_path.name} ({pdf_path.stat().st_size} bytes)")
    finally:
        try:
            word.Quit()
        except Exception:
            pass

def main():
    parser = argparse.ArgumentParser(description="Generate IML310 Intern Report with Pipeline Integrity Guardrails")
    parser.add_argument("--pdf", action="store_true", help="Explicitly enable PDF generation (disabled by default per strict guardrails)")
    args = parser.parse_args()

    print("=" * 70)
    print(" GENERATING IML310-INTERN-REPORT WITH PIPELINE INTEGRITY")
    print("=" * 70)

    payload_path = REPO_ROOT / "data" / "report_payload.json"
    if not payload_path.exists():
        payload_path = REPO_ROOT / "report_payload.json"

    with open(payload_path, "r", encoding="utf-8") as f:
        payload = json.load(f)

    d_student = dict(
        name=payload["student"]["name"],
        student_id=payload["student"]["student_id"],
        class_group=payload["student"]["class_group"]
    )
    
    docx_data = dict(payload)
    docx_data["student"] = d_student

    docx_svc = DOCXProcessorService()
    output_dir = REPO_ROOT / "report" / "output"
    output_dir.mkdir(parents=True, exist_ok=True)

    print("\n1. Building baseline DOCX document via DOCX-PROCESSOR...")
    req = DocxReq(**docx_data)
    res_docx = docx_svc.create_new(req, output_dir=output_dir)
    print(f"Raw DOCX built at: {res_docx.output_path}")

    # Deploy master DOCX: IML310-INTERN-REPORT.docx
    master_docx_report = REPO_ROOT / "report" / "IML310-INTERN-REPORT.docx"
    force_unlock_and_replace(res_docx.output_path, master_docx_report)

    # Run post-processing to ensure all polished settings are applied
    run_post_processing(master_docx_report)

    print("\n3. Building HTML preview via HTML-CONTENT-PROCESSOR...")
    html_svc = HTMLProcessorService()
    html_req = HtmlReq(**payload)
    res_html = html_svc.create_new(html_req, output_dir=output_dir)
    master_html_report = REPO_ROOT / "report" / "IML310-INTERN-REPORT.html"
    master_html_docs = REPO_ROOT / "docs" / "index.html"
    force_unlock_and_replace(res_html.output_path, master_html_report)
    force_unlock_and_replace(res_html.output_path, master_html_docs)

    # PDF generation: strictly disabled unless --pdf is explicitly passed
    if args.pdf:
        print("\n4. Explicit PDF generation requested...")
        master_pdf_output = output_dir / "IML310-INTERN-REPORT.pdf"
        master_pdf_report = REPO_ROOT / "report" / "IML310-INTERN-REPORT.pdf"
        convert_docx_to_pdf_via_word(master_docx_report, master_pdf_output)
        force_unlock_and_replace(master_pdf_output, master_pdf_report)
    else:
        print("\n[GUARD] Strict PDF Prohibition active: skipping PDF conversion.")

    print("\n" + "=" * 70)
    print(" ALL MASTER DELIVERABLES COMPLETED SUCCESSFULLY!")
    print(f" DOCX: {master_docx_report}")
    print("=" * 70)

if __name__ == "__main__":
    main()
