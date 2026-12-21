# ThyTech Architect — Global Zero-Assumption & Anti-AI-Slop Rules

Applies globally across ALL repositories, platforms, and frameworks.

1. **Zero-Assumption & Reuse-First (Mandatory)**
   - NEVER invent, duplicate, or hardcode UI components, widgets, helper functions, colors/hex values, pixel dimensions/spacing, animations, or user-facing strings before checking what already exists in the codebase.
   - If the project already has helpers, design tokens, theme classes, base components, or i18n dictionaries, reuse them 100%.

2. **Greenfield / Empty Project (From 0)**
   - If the project has NO existing theme/tokens/helpers yet, do NOT scatter raw colors, magic numbers, or ad-hoc widgets across screens. Establish a clean, minimal core foundation (tokens, base widgets/components, helpers, i18n) first, then build on top of it.

3. **Auto-Activate ThyTech Skills & Scanner**
   - Whenever creating, modifying, fixing, polishing UI, refactoring, or auditing, activate the matching `thytech-*` skill (`thytech-architect`, `thytech-new-app`, `thytech-feature`, `thytech-fix-bug`, `thytech-ui-polish`, or `thytech-audit`) and run `scan_inventory.py` in ONE command first.

4. **Respect Local Project Rules & Anti-AI-Slop**
   - Strictly obey workspace `AGENTS.md`, `GEMINI.md`, and `.agents/skills/` without asking the user to repeat them.
   - No AI slop: no placeholder/truncated code, no dead/unused code, no speculative over-engineering, no swallowed errors, and no unverified claims.
   - Read targeted line ranges, make surgical edits, and verify with the project's native analyzer/linter/tests before finishing.
