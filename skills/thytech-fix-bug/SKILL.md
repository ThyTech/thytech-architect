---
name: thytech-fix-bug
description: >-
  Root-cause bug fixing workflow (/thytech-fix-bug). Investigates the real
  cause, avoids band-aid patches or swallowed errors, fixes all related call
  sites consistently, and verifies with native checks/tests.
---

# ThyTech Bug Fixer (Root-Cause First)

Use when fixing bugs, crashes, state glitches, or broken flows.

## Workflow

1. **Scan Context & Rules**:
   ```bash
   python3 .agents/plugins/thytech-architect/skills/thytech-architect/scripts/scan_inventory.py . 2>/dev/null || python3 ~/.gemini/config/plugins/thytech-architect/skills/thytech-architect/scripts/scan_inventory.py .
   ```
   Check `AGENTS.md` / `GEMINI.md` for project-specific constraints (e.g., loader order, focus/keyboard rules, offline fallbacks, error handling).

2. **Trace Root Cause**:
   - Locate the exact failing symbol/route/state using targeted search and line-range reads.
   - Identify *why* it happens (race condition, stale state, missing null/edge guard, wrong lifecycle order, mismatched token).
   - Never apply silent `catch (_) {}` or cosmetic band-aids.

3. **Apply Minimal, Complete Fix**:
   - Fix the root cause and check all sibling call sites for the same bug.
   - Reuse existing project helpers/alerts/loggers instead of ad-hoc code.

4. **Verify**:
   Run native analyzer/typechecker/linter and relevant tests. Confirm 0 errors/warnings.
