"""
Centralized Path Resolver for IML310 Repository.
Provides dynamic, root-relative paths for all canonical directories.
"""

from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
REPORT_DIR = ROOT_DIR / "report"
MASTER_DOCX = REPORT_DIR / "IML310-INTERN-REPORT.docx"
DOCS_DIR = ROOT_DIR / "docs"
LOGBOOKS_DIR = ROOT_DIR / "logbooks"
MEDIA_DIR = ROOT_DIR / "media"
DATA_DIR = ROOT_DIR / "data"
ADMIN_DIR = ROOT_DIR / "admin"
REFERENCES_DIR = ROOT_DIR / "references"
SCRIPTS_DIR = ROOT_DIR / "scripts"
