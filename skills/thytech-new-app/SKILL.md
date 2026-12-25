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

3. **Enforce Modular & Idiomatic Structure (Framework-Native)**:
   Place every file in its proper architectural layer from day one (never dump mixed logic into one folder or into Views):
   - **PHP (CodeIgniter / Laravel)**: Strict **MVC / HMVC** (`Controllers/`, `Models/`, `Views/`, `Services/`, `Helpers/`, `Language/` or `lang/`). Keep Controllers thin, Models/Services for data & business rules, Views purely for presentation.
   - **Flutter / Dart**: Modular `core/` (theme, sizes, motion, widgets, l10n) + `features/<feature>/` (`data/`, `domain/` or `models/`, `presentation/`).
   - **React / Next.js / Vue / Svelte**: Modular `components/`, `features/<feature>/`, `hooks/` or `composables/`, `lib/` or `utils/`, `locales/`.
   - **Python / Go / Kotlin / Swift**: Idiomatic modular packages/layers separated by responsibility (handlers/routes, services, repositories/models, helpers).

4. **Scaffold Lean Core Foundation First** (inside the framework's proper core/helper folders):
   - **Theme & Colors**: Semantic Light + Dark color tokens & theme helper (never scatter raw hex in screens).
   - **Sizes & Typography**: Spacing, radius, icon sizes, and font scale constants. Flutter: set up responsive units/tokens and shared fixed-screen layouts per `thytech-ui-polish/references/flutter/RESPONSIVE.md`.
   - **Motion / Animation**: Standard durations, easing curves, and reusable transition helper.
   - **Base UI Components**: Only what is needed now (e.g., primary button, input field, dialog/modal, loading indicator, toast/alert).
   - **Localization (i18n)**: Base translation setup + `id` / `en` (or requested locales) so zero UI strings are hardcoded.
   - **Dependencies**: Install packages strictly via native CLI (`composer require`, `npm install`, `flutter pub add`, etc.)—never hand-edit lockfiles.

5. **Build First Feature on Top of Foundation**:
   Consume the new core layer 100%—zero raw hex, zero magic numbers, zero hardcoded strings, and every file in its rightful modular folder.

6. **Verify**:
   Run native analyzer/typechecker/linter/tests (`flutter analyze`, `npx tsc --noEmit`, etc.) and confirm 0 errors/warnings.
