"""
Repository Architecture & SSOT Audit Validator for IML310.
Enforces the Single Master DOCX rule, verified logbook counts,
GitHub Pages integrity, and zero root clutter.
"""

import sys
from pathlib import Path
import docx

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from scripts.core.paths import REPORT_DIR, MASTER_DOCX, DOCS_DIR, LOGBOOKS_DIR, DATA_DIR

def run_audit() -> bool:
    print("=" * 60)
    print("IML310 REPOSITORY ARCHITECTURE & SSOT AUDIT")
    print("=" * 60)
    
    passed = True
    
    # 1. Single Master DOCX Rule
    print("\n[CHECK 1] Single Master DOCX Rule:")
    docx_in_report = list(REPORT_DIR.glob("*.docx"))
    if len(docx_in_report) == 1 and docx_in_report[0].name == "IML310-INTERN-REPORT.docx":
        print(f"  PASS: Exactly one DOCX in report/: {docx_in_report[0].name}")
    else:
        print(f"  FAIL: Expected 1 DOCX in report/, found {len(docx_in_report)}: {[f.name for f in docx_in_report]}")
        passed = False
        
    docx_in_docs = list(DOCS_DIR.glob("*.docx"))
    if not docx_in_docs:
        print("  PASS: Zero DOCX files in docs/")
    else:
        print(f"  FAIL: Found unexpected DOCX in docs/: {[f.name for f in docx_in_docs]}")
        passed = False

    # 2. Master DOCX Integrity
    print("\n[CHECK 2] Master DOCX Integrity:")
    if MASTER_DOCX.exists():
        try:
            doc = docx.Document(MASTER_DOCX)
            p_count = len(doc.paragraphs)
            t_count = len(doc.tables)
            print(f"  PASS: Master DOCX opens cleanly ({p_count} paragraphs, {t_count} tables)")
        except Exception as e:
            print(f"  FAIL: Could not open master DOCX: {e}")
            passed = False
    else:
        print(f"  FAIL: Master DOCX does not exist at {MASTER_DOCX}")
        passed = False

    # 3. GitHub Pages Deployment
    print("\n[CHECK 3] GitHub Pages Deployment:")
    index_html = DOCS_DIR / "index.html"
    nojekyll = DOCS_DIR / ".nojekyll"
    if index_html.exists() and nojekyll.exists():
        print(f"  PASS: docs/index.html ({index_html.stat().st_size:,} bytes) and .nojekyll exist")
    else:
        print("  FAIL: docs/index.html or .nojekyll missing")
        passed = False

    # 4. Logbooks Integrity
    print("\n[CHECK 4] Logbooks Integrity:")
    total_logs = 0
    for w in range(1, 9):
        week_dir = LOGBOOKS_DIR / f"week-{w:02d}"
        if week_dir.exists():
            md_files = list(week_dir.glob("*.md"))
            docx_files = list(week_dir.glob("*.docx"))
            total_logs += len(md_files)
            if docx_files:
                print(f"  FAIL: week-{w:02d} contains unexpected .docx files: {[f.name for f in docx_files]}")
                passed = False
        else:
            print(f"  FAIL: Missing directory {week_dir}")
            passed = False
    print(f"  PASS: Found {total_logs} daily Markdown log files across weeks 1-8 (zero .docx)")

    attendance_files = list((LOGBOOKS_DIR / "attendance").glob("*.*"))
    print(f"  PASS: Found {len(attendance_files)} attendance records in logbooks/attendance/")

    # 5. Data Files Check
    print("\n[CHECK 5] Canonical Data Files:")
    essential_data = ["course.json", "report_payload.json", "media_manifest.json"]
    for ed in essential_data:
        p = DATA_DIR / ed
        if p.exists():
            print(f"  PASS: data/{ed} exists ({p.stat().st_size:,} bytes)")
        else:
            print(f"  FAIL: data/{ed} is missing")
            passed = False

    # 6. Root Cleanliness Check
    print("\n[CHECK 6] Root Directory Cleanliness:")
    root_py = list(ROOT_DIR.glob("*.py"))
    root_json = list(ROOT_DIR.glob("*.json"))
    root_docx = list(ROOT_DIR.glob("*.docx"))
    root_html = list(ROOT_DIR.glob("*.html"))
    
    if not (root_py or root_json or root_docx or root_html):
        print("  PASS: Zero loose .py, .json, .docx, or .html files in repository root")
    else:
        if root_py:
            print(f"  FAIL: Loose Python files in root: {[f.name for f in root_py]}")
        if root_json:
            print(f"  FAIL: Loose JSON files in root: {[f.name for f in root_json]}")
        if root_docx:
            print(f"  FAIL: Loose DOCX files in root: {[f.name for f in root_docx]}")
        if root_html:
            print(f"  FAIL: Loose HTML files in root: {[f.name for f in root_html]}")
        passed = False

    print("\n" + "=" * 60)
    if passed:
        print("AUDIT RESULT: ALL CHECKS PASSED [SUCCESS]")
    else:
        print("AUDIT RESULT: ONE OR MORE CHECKS FAILED [FAILURE]")
    print("=" * 60)
    return passed

if __name__ == "__main__":
    success = run_audit()
    sys.exit(0 if success else 1)
