"""
generate_senior_structure_report_markdown.py
============================================
Delegates directly to scripts/build_and_audit_senior_report.py to ensure single-source-of-truth
generation for the Senior Structure report.
"""

from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from build_and_audit_senior_report import build_senior_report, audit_generated_report

if __name__ == "__main__":
    build_senior_report()
    audit_generated_report()
