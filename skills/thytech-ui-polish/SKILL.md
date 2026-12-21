---
name: thytech-ui-polish
description: >-
  UI/UX refinement workflow (/thytech-ui-polish). Improves layout, visual
  hierarchy, spacing, Light/Dark contrast, responsiveness, and animations while
  strictly reusing existing project color tokens, sizes, and components.
---

# ThyTech UI Polish & Redesign

Use when the user wants to improve, refresh, or fix a page/modal/component's appearance without breaking project standards.

## Workflow

1. **Inventory & Design Rules**:
   ```bash
   python3 .agents/plugins/thytech-architect/skills/thytech-architect/scripts/scan_inventory.py . 2>/dev/null || python3 ~/.gemini/config/plugins/thytech-architect/skills/thytech-architect/scripts/scan_inventory.py .
   ```
   Read project UI rules (`AGENTS.md`, theme/color helpers, size/spacing helpers, animation helpers).

2. **Clarify Visual Direction (If Needed)**:
   If the user says "kurang suka tampilannya" without specifying what feels off, ask 1 concise `ask_question` (e.g., layout terlalu padat, kontras Light/Dark, animasi/transisi, atau hierarki visual).

3. **Polish Target Scope Only (Using Existing Tokens)**:
   - **Scope Lock**: Only refine the specific page/modal/component requested by the user. **Do NOT** alter global theme tokens, shared base component defaults, or unrelated screens unless explicitly asked.
   - **Colors**: Strictly use existing theme/color tokens; ensure sharp Light & Dark contrast.
   - **Spacing & Responsiveness**: Use existing size constants; prevent overflow on small screens and respect safe areas/bottom bars.
   - **Motion**: Use existing animation/transition/haptic helpers smoothly without jank.
   - **Components**: Keep reusing existing buttons, cards, dialogs, and typography.

4. **Verify**:
   Run native analyzer/linter + any UI/quality audit scripts in the repo.
