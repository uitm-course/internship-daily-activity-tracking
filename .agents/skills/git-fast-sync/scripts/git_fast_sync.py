#!/usr/bin/env python3
"""
git_fast_sync.py - Ultra-fast, single-turn Git staging, committing, and pushing utility.

Designed for Antigravity AI agents and developers to collapse multiple sequential
Git CLI turns (status -> add -> commit -> push) into a single sub-second execution.
"""

import sys
import os
import argparse
import subprocess
import time
from typing import List, Tuple, Optional


def run_git_cmd(args: List[str], cwd: Optional[str] = None) -> Tuple[int, str, str]:
    """Execute git command quickly with captured output."""
    try:
        proc = subprocess.run(
            ["git"] + args,
            cwd=cwd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace"
        )
        return proc.returncode, proc.stdout.strip(), proc.stderr.strip()
    except Exception as e:
        return -1, "", str(e)


def detect_conventional_scope(changed_files: List[str]) -> str:
    """Infer a conventional commit prefix based on modified file paths."""
    if not changed_files:
        return "chore: update repository files"

    has_progress = any("progress/" in f or "logbook" in f.lower() for f in changed_files)
    has_kb = any("knowledge-base/" in f for f in changed_files)
    has_templates = any("templates/" in f for f in changed_files)
    has_scripts = any(f.endswith(".py") or f.endswith(".sh") or f.endswith(".ps1") for f in changed_files)
    has_docs = any(f.endswith(".md") or f.endswith(".txt") for f in changed_files)

    if has_progress:
        return "docs(logbook): update daily fieldworks logbook records"
    if has_kb:
        return "docs(knowledge-base): update internship knowledge base"
    if has_templates:
        return "feat(templates): update report and logbook templates"
    if has_scripts:
        return "chore(scripts): update operational automation scripts"
    if has_docs:
        return "docs: update project documentation"

    return "chore: synchronize repository changes"


def main():
    parser = argparse.ArgumentParser(description="Ultra-fast Git sync (add, commit, push in 1 turn).")
    parser.add_argument("message", nargs="?", default=None, help="Commit message (optional).")
    parser.add_argument("-m", "--msg", dest="flag_message", default=None, help="Commit message flag.")
    parser.add_argument("--files", nargs="*", default=None, help="Specific files or patterns to stage.")
    parser.add_argument("--no-push", action="store_true", help="Commit only, do not push.")
    parser.add_argument("--status", action="store_true", help="Display quick status summary only.")
    parser.add_argument("--dry-run", action="store_true", help="Preview actions without modifying git state.")

    args = parser.parse_args()
    commit_msg = args.flag_message or args.message

    start_time = time.perf_counter()

    # 1. Verify git repository
    code, repo_root, err = run_git_cmd(["rev-parse", "--show-toplevel"])
    if code != 0:
        print(f"Error: Not inside a git repository ({err})")
        sys.exit(1)

    # 2. Get current branch
    code, current_branch, _ = run_git_cmd(["rev-parse", "--abbrev-ref", "HEAD"])
    if code != 0 or not current_branch:
        current_branch = "HEAD"

    # 3. Check status
    code, status_out, _ = run_git_cmd(["status", "--porcelain=v1"])
    status_lines = [line for line in status_out.splitlines() if line.strip()]

    # Check upstream divergence
    code, ahead_behind, _ = run_git_cmd(["rev-list", "--left-right", "--count", f"{current_branch}...origin/{current_branch}"])
    ahead_count = 0
    behind_count = 0
    if code == 0 and ahead_behind:
        parts = ahead_behind.split()
        if len(parts) == 2:
            ahead_count = int(parts[0])
            behind_count = int(parts[1])

    if args.status:
        elapsed = (time.perf_counter() - start_time) * 1000
        print(f"Branch: {current_branch} (Ahead: {ahead_count}, Behind: {behind_count})")
        print(f"Uncommitted Changes: {len(status_lines)}")
        for line in status_lines[:15]:
            print(f"  {line}")
        if len(status_lines) > 15:
            print(f"  ... and {len(status_lines) - 15} more files")
        print(f"Status check completed in {elapsed:.1f}ms")
        sys.exit(0)

    # If working tree is clean and not ahead
    if not status_lines and ahead_count == 0:
        elapsed = (time.perf_counter() - start_time) * 1000
        print(f"Nothing to commit. Working tree is clean and up to date on branch '{current_branch}'. ({elapsed:.1f}ms)")
        sys.exit(0)

    # If only ahead of remote (no new uncommitted files)
    if not status_lines and ahead_count > 0:
        if args.no_push:
            print(f"Branch '{current_branch}' is ahead of remote by {ahead_count} commit(s). Push skipped (--no-push).")
            sys.exit(0)
        print(f"Branch is ahead by {ahead_count} commit(s). Pushing to origin/{current_branch}...")
        p_code, p_out, p_err = run_git_cmd(["push", "origin", current_branch])
        elapsed = (time.perf_counter() - start_time) * 1000
        if p_code == 0:
            print(f"Push successful to origin/{current_branch}! ({elapsed:.1f}ms)")
            sys.exit(0)
        else:
            print(f"Push failed: {p_err or p_out}")
            sys.exit(1)

    # 4. Extract changed file list
    changed_files = [line[3:].strip() for line in status_lines]

    if not commit_msg:
        commit_msg = detect_conventional_scope(changed_files)

    if args.dry_run:
        print("[Dry Run] Would execute the following:")
        print(f"  Target files: {args.files or 'ALL (-A)'}")
        print(f"  Commit Message: {commit_msg}")
        print(f"  Branch: {current_branch}")
        print(f"  Push: {'No' if args.no_push else 'Yes'}")
        print(f"  Files affected ({len(status_lines)}):")
        for f in changed_files[:10]:
            print(f"    - {f}")
        if len(changed_files) > 10:
            print(f"    ... and {len(changed_files) - 10} more")
        sys.exit(0)

    # 5. Stage files
    if args.files:
        stage_args = ["add"] + args.files
    else:
        stage_args = ["add", "-A"]

    s_code, _, s_err = run_git_cmd(stage_args)
    if s_code != 0:
        print(f"Error staging files: {s_err}")
        sys.exit(1)

    # 6. Commit
    c_code, c_out, c_err = run_git_cmd(["commit", "-m", commit_msg])
    if c_code != 0:
        print(f"Error committing: {c_err or c_out}")
        sys.exit(1)

    # Get new commit hash
    _, commit_hash, _ = run_git_cmd(["rev-parse", "--short", "HEAD"])

    # 7. Push (unless --no-push)
    pushed = False
    if not args.no_push:
        p_code, p_out, p_err = run_git_cmd(["push", "origin", current_branch])
        if p_code != 0:
            print(f"Commit succeeded ({commit_hash}), but push failed: {p_err or p_out}")
            print("Tip: If remote has new commits, run 'git pull --rebase origin <branch>' and try again.")
            sys.exit(1)
        pushed = True

    elapsed = (time.perf_counter() - start_time) * 1000

    # Summary Output
    print(f"Git sync completed in {elapsed:.1f}ms")
    print(f"Commit: {commit_hash} - {commit_msg}")
    print(f"Branch: {current_branch} {'(Pushed to origin)' if pushed else '(Local only)'}")
    print(f"Files committed ({len(changed_files)}):")
    for f in changed_files[:8]:
        print(f"  - {f}")
    if len(changed_files) > 8:
        print(f"  ... and {len(changed_files) - 8} more files")


if __name__ == "__main__":
    main()
