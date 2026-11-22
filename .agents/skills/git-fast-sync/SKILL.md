---
name: git-fast-sync
description: >-
  Ultra-fast, single-turn Git operations skill for staging, conventional committing, and pushing.
  Use when the user asks to git commit, push, sync, save progress to git, or check repository status.
---

# Git Fast Sync Skill

This skill provides an ultra-fast, single-turn synchronization workflow for Git. Instead of executing multiple conversational turns for `git status`, `git add`, `git commit`, and `git push`, the agent executes the bundled automation script in a single tool call.

## When to Use

Activate this skill whenever:
- The user requests: *"please do git commit push"*, *"commit and push my work"*, *"save to git"*, *"sync to github"*.
- The user asks to commit specific files or check repository sync status.
- You need to commit your changes with minimal roundtrip latency.

## Execution Command

Run the bundled Python script using `py -3.13`:

```powershell
py .agents/skills/git-fast-sync/scripts/git_fast_sync.py "<Commit Message>"
```

*(Or use the global path `py C:/Users/Administrator/.gemini/config/skills/git-fast-sync/scripts/git_fast_sync.py "<Commit Message>"` if outside this repository).*

### Supported Flags & Parameters

- **Default (Stage, Commit & Push):**
  `py .agents/skills/git-fast-sync/scripts/git_fast_sync.py "feat(scope): your descriptive message"`
- **Auto-Generate Commit Message:**
  `py .agents/skills/git-fast-sync/scripts/git_fast_sync.py`
  *(Automatically detects modified directory scopes such as `docs(logbook)`, `feat(templates)`, etc.)*
- **Commit Specific Files Only:**
  `py .agents/skills/git-fast-sync/scripts/git_fast_sync.py "fix(logbook): update Friday log" --files progress/Week\ 1/2026-07-31-friday.md`
- **Commit Locally (Skip Push):**
  `py .agents/skills/git-fast-sync/scripts/git_fast_sync.py "docs: draft chapter 1" --no-push`
- **Fast Status Check:**
  `py .agents/skills/git-fast-sync/scripts/git_fast_sync.py --status`
- **Dry-Run Preview:**
  `py .agents/skills/git-fast-sync/scripts/git_fast_sync.py "test message" --dry-run`

## Performance Benefits

1. **Collapses 4 Rounds to 1:** Replaces 4 distinct agent turn cycles (`status` -> `add` -> `commit` -> `push`) with a single tool execution.
2. **Sub-Second Execution:** Runs natively via Python subprocess in ~100-500 ms (excluding GitHub network transfer).
3. **Automatic Clean Detection:** If the working tree is already clean, it returns immediately without redundant commits.
4. **Safety & Conflicts:** Detects non-fast-forward divergence and guides on rebasing safely.
