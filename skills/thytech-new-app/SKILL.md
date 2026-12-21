---
name: thytech-new-app
description: >-
  Greenfield / Build from 0 workflow (/thytech-new-app). Scaffolds a clean,
  minimal core foundation (colors/theme, sizes/spacing, motion, base components,
  helpers, i18n) before building features so new projects never accumulate
  hardcoded values or AI slop.
---

# ThyTech New App (Greenfield From 0)

Use when starting a brand-new project or module where helpers, tokens, and base components do not exist yet.

## Workflow

1. **Scan & Detect Stack**:
   ```bash
   python3 .agents/plugins/thytech-architect/skills/thytech-architect/scripts/scan_inventory.py . 2>/dev/null || python3 ~/.gemini/config/plugins/thytech-architect/skills/thytech-architect/scripts/scan_inventory.py .
   ```
   Check `AGENTS.md` / `GEMINI.md` if any exist.

2. **Clarify Minimal Scope (Only if Ambiguous)**:
   If app name, target platforms, or primary theme/style are unspecified, ask 1 concise `ask_question` before scaffolding.

3. **Scaffold Lean Core Foundation First** (adapt naming to the detected framework):
   - **Theme & Colors**: Semantic Light + Dark color tokens & theme helper (never scatter raw hex in screens).
   - **Sizes & Typography**: Spacing, radius, icon sizes, and font scale constants.
   - **Motion / Animation**: Standard durations, easing curves, and reusable transition helper.
   - **Base UI Components**: Only what is needed now (e.g., primary button, input field, dialog/modal, loading indicator, toast/alert).
   - **Localization (i18n)**: Base translation setup + `id` / `en` (or requested locales) so zero UI strings are hardcoded.

4. **Build First Feature on Top of Foundation**:
   Consume the new core layer 100%—zero raw hex, zero magic numbers, zero hardcoded strings.

5. **Verify**:
   Run native analyzer/typechecker/linter/tests (`flutter analyze`, `npx tsc --noEmit`, etc.) and confirm 0 errors/warnings.
