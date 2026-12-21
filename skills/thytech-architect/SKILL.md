---
name: thytech-architect
description: >-
  Main ThyTech Universal Architect menu and full workflow. Invoke via
  /thytech-architect to show interactive mode choices (new app from 0, new
  feature/page, fix bug, polish/redesign UI, or audit/clean AI slop) or run
  the end-to-end Zero-Assumption & Reuse-First engineering workflow.
---

# ThyTech Universal Architect

## Step 1: Interactive Mode Selection (When Invoked Without Specific Task)

If the user invokes `/thytech-architect` without specifying a concrete task yet, **immediately** call `ask_question` so they can pick what they want to do:

- Question: `"Apa yang ingin Anda kerjakan dengan ThyTech Architect?"`
- Options:
  1. `"Tambah fitur atau halaman baru (Reuse-First — pakai helper & komponen yang ada)"`
  2. `"Buat proyek / aplikasi baru dari 0 (Greenfield — siapkan fondasi theme, sizes, widgets, i18n)"`
  3. `"Perbaiki bug / error (Root-Cause Fix — tanpa tambalan sementara)"`
  4. `"Perbaharui / perbaiki tampilan UI (UI Polish — tetap ikut token & animasi proyek)"`
  5. `"Audit & bersihkan kode (Anti-AI-Slop — cek hardcode, duplikasi, dead code)"`

Once the user picks (or if they already stated their request), execute the matching workflow below.

---

## Step 2: One-Shot Codebase Inventory (Always First, Save Tokens)

Run the universal scanner once from the project root:

```bash
python3 .agents/plugins/thytech-architect/skills/thytech-architect/scripts/scan_inventory.py . 2>/dev/null || python3 ~/.gemini/config/plugins/thytech-architect/skills/thytech-architect/scripts/scan_inventory.py .
```

1. **Read Local Project Rules**: Read `AGENTS.md`, `GEMINI.md`, or `.agents/skills/` if present—treat them as binding law.
2. **Inspect Existing Primitives**: Read ONLY the relevant theme/color, size/spacing, animation, base component, helper, and i18n files surfaced by the scan (use `StartLine`/`EndLine` for large files).

---

## Step 3: Execute by Mode

- **Existing Feature / Page**: Reuse 100% of existing colors, sizes, animations, components, helpers, and i18n. Extend existing components rather than cloning.
- **Greenfield (From 0)**: Scaffold a lean core foundation first (`colors`, `sizes`, `motion`, `base widgets/components`, `l10n`) before building screens.
- **Fix Bug**: Trace and fix the root cause; never swallow errors or leave band-aids. Fix all related call sites.
- **UI Polish**: Improve layout, spacing, hierarchy, Light/Dark contrast, and motion using ONLY existing project tokens/helpers (or foundation tokens).
- **Audit**: Eliminate hardcoded hex/colors, magic pixel numbers, hardcoded strings, duplicated logic, dead code, and `TODO`/slop.

---

## Step 4: Native Verification & Report

Run the project's native analyzer/typechecker/linter/tests (e.g., `flutter analyze`, `npx tsc --noEmit`, `npm run lint`, `pytest`, `php artisan test`, `go vet ./...`) plus any project audit script. Fix all issues before reporting.
