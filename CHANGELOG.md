# Changelog

All notable changes to `thytech-architect` will be documented in this file.

## [1.0.5] - 2026-12-31

### Added
- `skills/liquid-glass`: skill for the Flutter package `thy_liquid_glass` (https://pub.dev/packages/thy_liquid_glass): setup, widget cheat sheet, glass buttons through the theme, the agreed glass look, verification and release flow. Copied from the package repo (`ThyTech/thy_liquid_glass`, `.claude/skills/liquid-glass/SKILL.md`), which stays the source; copy it again here after changing it there.

## [1.0.4] - 2026-12-25

### Added
- `skills/thytech-ui-polish/references/flutter/`: Flutter responsive playbook (`RESPONSIVE.md`: units/tokens, fixed screens without scroll, shared sibling layout, collapsing conditional hints, widget-test + `adb wm size` sweep), drop-in `FixedScreenSplitFit` render object (`fixed_screen_split_fit.dart`) and widget-test template, proven on MyPass Vault 1.0.3 PIN screens.
- `rules/AGENTS.md` rule 9 and `thytech-ui-polish` point Flutter projects to that playbook.

## [1.0.3] - 2026-12-25

### Added
- `rules/AGENTS.md` rule 9: shared layout component for sibling screens (same primary-control size/position and the same secondary-action component), tight control groups (no flexible spacer inside; conditional hints collapse to zero, one-side gap, animated size), and responsive fixed screens without scroll (shrink secondary content first, primary group last; test smallest height and tablet).
- `thytech-ui-polish`: Shared Layout and Tight Groups steps; verify sibling screens at the smallest height and on a tablet, with and without conditional hints.
- `thytech-audit`: Shared Layout & Tight Groups checklist item.

## [1.0.2] - 2026-12-24

### Added
- `rules/AGENTS.md` rule 9 "UI Consistency: One Style, Both Themes": Light/Dark parity check, one global section-gap token on one side only, shared hairline token for dividers/borders (no light-grey line colors in Light theme), opaque variant for floating glass overlays, color never the only signal, CSPRNG for secret generators.
- `thytech-ui-polish`: section gap, hairline and glass rules; verify step checks Light AND Dark.
- `thytech-audit`: Light/Dark parity and secret-generator checklist items.

## [1.0.1] - 2026-12-21

### Added
- `rules/AGENTS.md`: Strict Scope Lock & Artifact Preservation, Modular & Idiomatic Architecture (MVC/HMVC & feature-first), Dependency & Package Discipline (`composer`, `npm`, `flutter pub`, etc.), and Database & Migration Safety.
- `skills/thytech-new-app`, `thytech-feature`, `thytech-ui-polish`, `thytech-audit`: Scope-lock and modular placement guardrails.
- `CHANGELOG.md` for release tracking.

### Fixed
- `install.sh`: Forward all CLI flags (`--status`, `--project`, `--uninstall-global`, etc.) directly to `install.py`.

## [1.0.0] - 2026-12-21

### Added
- Initial release of `thytech-architect` plugin (`plugin.json`, `rules/AGENTS.md`, and 6 `/thytech-*` skills).
- Universal 1-command codebase inventory scanner (`scan_inventory.py`) with monorepo detection.
- Cross-platform installer (`install.py`, `install.sh`) with `--global`, `--project`, `--status`, and `--uninstall-global`.
- Unit tests (`tests/test_thytech_architect.py`) and GitHub Actions CI (`.github/workflows/ci.yml`).
