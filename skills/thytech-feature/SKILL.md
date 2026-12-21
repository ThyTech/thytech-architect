---
name: thytech-feature
description: >-
  Reuse-First feature & page builder (/thytech-feature). Scans existing project
  helpers, components, colors, sizes, animations, and i18n first so new pages
  or features follow 100% of project conventions with zero assumptions.
---

# ThyTech Feature Builder (Reuse-First)

Use when adding or updating a feature, page, modal, or component in an existing project.

## Workflow

1. **One-Shot Inventory & Rules Check**:
   ```bash
   python3 .agents/plugins/thytech-architect/skills/thytech-architect/scripts/scan_inventory.py . 2>/dev/null || python3 ~/.gemini/config/plugins/thytech-architect/skills/thytech-architect/scripts/scan_inventory.py .
   ```
   Read `AGENTS.md`, `GEMINI.md`, and relevant `.agents/skills/` first.

2. **Map Before Coding**:
   Read ONLY the relevant existing files from the scan:
   - Colors/Theme -> reuse existing tokens & Light/Dark context helpers.
   - Sizes/Spacing/Fonts -> reuse existing constants/scales.
   - Animations -> reuse existing motion helpers/durations/wrappers.
   - Components/Helpers -> reuse or extend existing base widgets/components/helpers; never duplicate.
   - i18n/L10n -> register all new keys in every active locale file (preserving A-Z order if used).

3. **Implement Surgically (Preserve Existing Artifacts & Modularity)**:
   - Place new files in the project's exact modular/MVC structure (e.g., Controller, Model, View, Service, Helper, Component in their respective folders).
   - **Do NOT alter, rename, or replace unrelated existing pages, components, comments, or template packages.** If extending a shared component/helper, keep it 100% backward-compatible.
   - **If asked to install/replace a template package** (e.g., via `composer install`/`require`, `npm install`, `flutter pub add`), use the native package manager CLI, never hand-edit lockfiles, and migrate affected imports/configs cleanly without leaving orphaned files.
   - If requirements are ambiguous and could change existing behavior, ask first before editing.

4. **Verify**:
   Run native analyzer/typechecker/linter/tests and any project audit script. Report reused primitives and exact check results.
