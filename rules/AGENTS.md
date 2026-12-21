# ThyTech Architect — Global Zero-Assumption & Anti-AI-Slop Rules

Applies globally across ALL repositories, platforms, and frameworks.

1. **Zero-Assumption & Reuse-First (Mandatory)**
   - NEVER invent, duplicate, or hardcode UI components, widgets, helper functions, colors/hex values, pixel dimensions/spacing, animations, or user-facing strings before checking what already exists in the codebase.
   - If the project already has helpers, design tokens, theme classes, base components, or i18n dictionaries, reuse them 100%.

2. **Greenfield / Empty Project (From 0)**
   - If the project has NO existing theme/tokens/helpers yet, do NOT scatter raw colors, magic numbers, or ad-hoc widgets across screens. Establish a clean, minimal core foundation (tokens, base widgets/components, helpers, i18n) first, then build on top of it.

3. **Auto-Activate ThyTech Skills & Scanner**
   - Whenever creating, modifying, fixing, polishing UI, refactoring, or auditing, activate the matching `thytech-*` skill (`thytech-architect`, `thytech-new-app`, `thytech-feature`, `thytech-fix-bug`, `thytech-ui-polish`, or `thytech-audit`) and run `scan_inventory.py` in ONE command first.

4. **Strict Scope Lock & Artifact Preservation (Never Assume or Overwrite)**
   - **Do NOT modify, refactor, rename, or replace existing working artifacts** (files, architectures, libraries, API contracts, schemas, UI layouts, comments, or docs) outside the user's explicit request.
   - **Backward-Compatible Extensions Only:** When extending an existing component, helper, or API, preserve existing signatures, behavior, and callers (use optional parameters/props with safe defaults).
   - **Ask Before Assuming:** If the user's request is ambiguous (e.g., editing an existing artifact vs. creating a new one, or changing a shared contract), **stop and ask** (`ask_question` or direct question) instead of guessing.

5. **Modular & Idiomatic Architecture (All Frameworks)**
   - Always organize files into each framework's native modular structure (e.g., **MVC/HMVC** in CodeIgniter/Laravel with separated `Controllers/`, `Models/`, `Views/`, `Services/`, `Helpers/`; **feature-first/modular** in Flutter, React/Next.js, Vue, Python, Go). Never dump mixed logic into Views or flat folders.

6. **Dependency & Package Discipline**
   - Always check existing manifests (`composer.json`, `package.json`, `pubspec.yaml`, `pyproject.toml`, `go.mod`) first and reuse installed packages.
   - NEVER swap or replace an existing template package on assumption, and NEVER hand-edit lockfiles (`composer.lock`, `package-lock.json`, `pubspec.lock`). When the user explicitly requests adding/replacing a package, use the native CLI (`composer require`/`remove`/`install`, `npm`/`pnpm`, `flutter pub add`, etc.) and clean up orphaned configs/imports only for that package.

7. **Respect Local Project Rules & Anti-AI-Slop**
   - Strictly obey workspace `AGENTS.md`, `GEMINI.md`, and `.agents/skills/` without asking the user to repeat them.
   - No AI slop: no placeholder/truncated code, no dead/unused code, no speculative over-engineering, no swallowed errors, and no unverified claims.
   - Read targeted line ranges, make surgical edits, and verify with the project's native analyzer/linter/tests before finishing.

8. **Database & Migration Safety**
   - NEVER modify already-applied migration files or run destructive database commands (`migrate:fresh`, `db:wipe`, `DROP TABLE`, `TRUNCATE`) without explicit user confirmation. Always create a new additive migration instead.
