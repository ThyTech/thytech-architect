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
   - **Section Gap**: One global token for the gap between sibling cards/sections, set on one side only; related controls stay grouped with the smaller in-group step.
   - **Shared Layout**: Sibling screens of one kind (PIN/lock/auth) go through one shared layout component; same primary-control size/position and the same secondary-action component on each.
   - **Tight Groups**: No flexible spacer inside a control group; conditional hints collapse to zero, own a one-side gap and animate their size. Fixed screens never scroll: shrink secondary content first (readable floor), the primary group last.
   - **Flutter Responsive**: For Flutter projects follow `references/flutter/RESPONSIVE.md` (units/tokens, fixed screens via `fixed_screen_split_fit.dart`, collapsing hints, widget-test template, `adb wm size` sweep).
   - **Hairlines**: Dividers/thin borders use one shared hairline token (ink color at ~12% alpha in each theme). Never a light surface grey as line color in Light theme.
   - **Glass**: Same translucent style in both themes; sticky/floating overlays get a near-opaque variant (blur may be off).

4. **Verify**:
   Run native analyzer/linter + any UI/quality audit scripts in the repo, then check the changed screen in Light AND Dark: every divider/border visible, spacing between cards identical, sibling screens identical at the smallest supported height and on a tablet, with and without conditional hints.
