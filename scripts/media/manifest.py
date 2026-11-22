"""
Media Manifest Builder for IML310 Repository.
Scans all digital assets under media/, computes SHA-256 hashes,
categorizes assets, and generates data/media_manifest.json.
"""

import os
import json
import hashlib
from datetime import datetime, timezone
from pathlib import Path
import sys

# Ensure root is on sys.path
ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from scripts.core.paths import MEDIA_DIR, DATA_DIR

def compute_sha256(file_path: Path) -> str:
    h = hashlib.sha256()
    with open(file_path, "rb") as f:
        while chunk := f.read(65536):
            h.update(chunk)
    return h.hexdigest()

def build_manifest():
    manifest_data = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "total_assets": 0,
        "categories": {
            "evidence": 0,
            "staff": 0,
            "branding": 0,
            "report_figures": 0
        },
        "assets": []
    }

    if not MEDIA_DIR.exists():
        print(f"Error: {MEDIA_DIR} does not exist.")
        return

    asset_count = 0
    for root, _, files in os.walk(MEDIA_DIR):
        for f in files:
            full_path = Path(root) / f
            rel_path = full_path.relative_to(ROOT_DIR).as_posix()
            
            # Determine category
            category = "other"
            day_num = None
            if "media/evidence" in rel_path:
                category = "evidence"
                manifest_data["categories"]["evidence"] += 1
                parts = Path(root).parts
                for part in parts:
                    if part.lower().startswith("day-"):
                        try:
                            day_num = int(part.lower().replace("day-", ""))
                        except ValueError:
                            pass
            elif "media/staff" in rel_path:
                category = "staff"
                manifest_data["categories"]["staff"] += 1
            elif "media/branding" in rel_path:
                category = "branding"
                manifest_data["categories"]["branding"] += 1
            elif "media/report-figures" in rel_path:
                category = "report_figures"
                manifest_data["categories"]["report_figures"] += 1

            sha256 = compute_sha256(full_path)
            file_size = full_path.stat().st_size
            ext = full_path.suffix.lower()

            asset_record = {
                "id": f"AST-{asset_count + 1:04d}",
                "filename": f,
                "path": rel_path,
                "sha256": sha256,
                "size_bytes": file_size,
                "extension": ext,
                "category": category,
            }
            if day_num is not None:
                asset_record["day"] = day_num

            manifest_data["assets"].append(asset_record)
            asset_count += 1

    manifest_data["total_assets"] = asset_count

    output_path = DATA_DIR / "media_manifest.json"
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(manifest_data, f, indent=2)

    print(f"Media manifest built successfully: {asset_count} assets cataloged at {output_path}")

if __name__ == "__main__":
    build_manifest()
