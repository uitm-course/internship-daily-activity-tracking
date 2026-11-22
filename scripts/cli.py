"""
Unified CLI Entry Point for IML310 Automation Tooling.
Usage:
    py -3.13 scripts/cli.py audit
    py -3.13 scripts/cli.py index-media
"""

import sys
import argparse
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

def main():
    parser = argparse.ArgumentParser(
        description="IML310 Automation Tooling & Repository Manager",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    subparsers = parser.add_subparsers(dest="command", help="Command to run")

    # audit
    subparsers.add_parser("audit", help="Run full repository architecture & SSOT audit")

    # index-media
    subparsers.add_parser("index-media", help="Scan media/ and regenerate data/media_manifest.json")

    args = parser.parse_args()

    if args.command == "audit":
        from scripts.audit.validate import run_audit
        success = run_audit()
        sys.exit(0 if success else 1)
    elif args.command == "index-media":
        from scripts.media.manifest import build_manifest
        build_manifest()
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
