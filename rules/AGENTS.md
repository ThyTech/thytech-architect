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

9. **UI Consistency: One Style, Both Themes (All Frameworks)**
   - **Light & Dark parity:** Every UI change uses ONE style for both themes; only contrast adapts. Verify every changed screen in Light AND Dark (device/emulator/browser) before finishing.
   - **One global section gap:** Spacing between sibling cards/sections comes from ONE project token (e.g. `sectionGap`, `--space-section`, `gap-6`), applied on ONE side only (bottom margin OR a spacer between, never both). Items that belong together (input → its helper/generator → its meter) use the smaller in-group step.
   - **Shared layout for sibling screens:** Screens of the same kind (PIN/lock/OTP pages, auth forms, empty states) render through ONE shared layout component, so the primary control (keypad, input, CTA) has the same size and position on every one of them. Secondary actions use the same component on every sibling (e.g. one pill link, not a pill on one page and plain text on another).
   - **Groups stay tight; conditional helpers collapse:** Never put a flexible spacer (`Spacer`, `flex-grow`, `justify-between`) inside a control group (input → its hint → its keypad/actions); the group uses fixed in-group steps and free space goes outside it. A conditional helper (attempts left, validation hint) takes zero space while hidden, owns a gap on ONE side only, and animates its size in/out so the layout re-flows instead of reserving an empty slot.
   - **Responsive without scrolling fixed screens:** Lock/PIN/splash-type screens fit any height without scroll: keep the primary group at full size first, shrink secondary content (logo, title, description) next, down to a readable floor, and only then scale the whole group. Test the smallest supported height (e.g. 360x640) and a tablet. Flutter: reuse `skills/thytech-ui-polish/references/flutter/` (RESPONSIVE.md playbook, `FixedScreenSplitFit` template, widget-test template).
   - **Visible hairlines:** Dividers and thin borders use ONE shared hairline token derived from the ink color at low alpha (dark: white ~12%, light: near-black ~12%). Never use a light surface grey (e.g. slate-100/200, gray-100/200) as a line color in the light theme: it vanishes on white/glass cards.
   - **Glass & overlays:** Translucent/blurred surfaces keep the same translucency in both themes. Floating or sticky overlays over scrolling content need a near-opaque variant, because blur can be disabled (power saving, low-end devices, reduced transparency).
   - **Color is never the only signal:** Status colors (strength, errors, badges) always pair with a text label.
   - **Secrets:** Password/token generators use the platform CSPRNG (`Random.secure()`, `crypto.getRandomValues`, `secrets`, `random_bytes`), never a plain PRNG or a fixed pattern; prefer readable passphrases when users must read or type them.
