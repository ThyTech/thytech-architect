---
name: thytech-audit
description: >-
  Anti-AI-Slop code quality & consistency audit (/thytech-audit). Detects and
  cleans hardcoded colors/sizes/strings, duplicated logic, dead code,
  placeholder comments, and convention violations across any stack.
---

# ThyTech Quality & Anti-AI-Slop Audit

Use to audit and clean up a file, feature, or repository.

## Workflow

1. **Scan Inventory & Project Audit Tools**:
   ```bash
   python3 .agents/plugins/thytech-architect/skills/thytech-architect/scripts/scan_inventory.py . 2>/dev/null || python3 ~/.gemini/config/plugins/thytech-architect/skills/thytech-architect/scripts/scan_inventory.py .
   ```
   If the project has its own audit script (e.g. `audit_quality.py`), run it first!

2. **Audit Checklist**:
   - [ ] **Hardcoded Tokens**: Replace raw hex/framework colors, magic pixel numbers, and hardcoded UI strings with project tokens & i18n.
   - [ ] **Duplication**: Extract repeated UI blocks or helper logic into existing/shared helpers.
   - [ ] **AI Slop**: Remove `TODO`/placeholder comments, unused imports, dead variables/files, and unnecessary wrapper bloat.
   - [ ] **Light/Dark Parity**: Same style in both themes; dividers/borders use one hairline token, never `isDark ? white@low-alpha : light-grey-surface` (line disappears in Light theme); one global section-gap token, applied on one side only.
   - [ ] **Secrets**: Password/token generators use the CSPRNG, no fixed patterns.
   - [ ] **Shared Layout & Tight Groups**: Sibling screens (PIN/lock/auth) share one layout component (same primary-control size/position, same secondary-action component); no flexible spacer inside a control group; conditional hints collapse to zero with a one-side gap; fixed screens fit the smallest height without scroll.
   - [ ] **Safety & Edge Cases**: No swallowed exceptions, no memory leaks, proper Light/Dark reactivity.

3. **Fix & Verify (Respect Scope & Safety)**:
   - Stay strictly within the requested file/folder/scope. Never silently rewrite unrelated modules or delete code that may be referenced dynamically/externally without verifying first; for large cross-module cleanups, report findings before deleting/replacing existing artifacts.
   - Apply clean surgical fixes, then run native analyzer/typechecker/linter/tests + project audit script until 100% clean.
