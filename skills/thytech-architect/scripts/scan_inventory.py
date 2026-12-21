#!/usr/bin/env python3
"""
Universal Codebase Inventory Scanner (Framework-Agnostic, Zero Dependencies).
Produces a compact, token-efficient map of existing project rules, design tokens,
colors, sizes, animations, shared components/widgets, helpers, and i18n files.
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

IGNORE_DIRS = {
    ".git",
    ".dart_tool",
    ".idea",
    ".vscode",
    ".next",
    ".nuxt",
    ".svelte-kit",
    ".turbo",
    ".cache",
    "node_modules",
    "build",
    "dist",
    "out",
    "target",
    "vendor",
    "Pods",
    "__pycache__",
    ".venv",
    "venv",
    ".gradle",
    "coverage",
}

CODE_EXTS = {
    ".dart",
    ".ts",
    ".tsx",
    ".js",
    ".jsx",
    ".vue",
    ".svelte",
    ".css",
    ".scss",
    ".php",
    ".py",
    ".go",
    ".swift",
    ".kt",
    ".kts",
    ".java",
    ".json",
    ".yaml",
    ".yml",
    ".md",
}

MAX_PER_CATEGORY = 25


def detect_stacks(root: Path) -> list[str]:
    stacks: list[str] = []
    if (root / "pubspec.yaml").exists():
        stacks.append("Flutter/Dart")
    pkg = root / "package.json"
    if pkg.exists():
        try:
            data = json.loads(pkg.read_text(encoding="utf-8", errors="ignore"))
            deps = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
            if "next" in deps:
                stacks.append("Next.js")
            elif "react" in deps:
                stacks.append("React")
            elif "vue" in deps:
                stacks.append("Vue")
            elif "svelte" in deps:
                stacks.append("Svelte")
            else:
                stacks.append("Node/JS/TS")
            if "tailwindcss" in deps:
                stacks.append("TailwindCSS")
        except Exception:
            stacks.append("Node/JS/TS")
    if (root / "composer.json").exists():
        stacks.append("PHP/Laravel")
    if (root / "pyproject.toml").exists() or (root / "requirements.txt").exists():
        stacks.append("Python")
    if (root / "go.mod").exists():
        stacks.append("Go")
    if any(root.glob("*.xcodeproj")) or (root / "Package.swift").exists():
        stacks.append("Swift/iOS")
    if (root / "build.gradle").exists() or (root / "build.gradle.kts").exists():
        stacks.append("Kotlin/Android")
    if any(
        (root / marker).exists()
        for marker in ("pnpm-workspace.yaml", "turbo.json", "nx.json", "lerna.json", "melos.yaml")
    ):
        stacks.append("Monorepo")
    return stacks or ["Generic"]


def add_capped(bucket: list[str], rel: str) -> None:
    if rel not in bucket:
        bucket.append(rel)


def scan(root: Path) -> dict:
    categories: dict[str, list[str]] = {
        "rules_and_skills": [],
        "colors_and_themes": [],
        "sizes_and_typography": [],
        "animations_and_motion": [],
        "components_and_widgets": [],
        "helpers_and_utils": [],
        "localization": [],
        "audit_or_scripts": [],
    }

    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(
            d for d in dirnames if d not in IGNORE_DIRS and not d.startswith(".git")
        )
        rel_dir = Path(dirpath).relative_to(root)
        dir_lower = rel_dir.as_posix().lower()

        for fname in sorted(filenames):
            fpath = Path(dirpath) / fname
            rel = fpath.relative_to(root).as_posix()
            low = rel.lower()
            ext = fpath.suffix.lower()

            if ext not in CODE_EXTS and fname not in {"Makefile", "Dockerfile"}:
                continue

            # Rules & skills
            if (
                fname in {"AGENTS.md", "GEMINI.md", "CLAUDE.md", ".cursorrules", "SKILL.md"}
                or "/.agents/" in f"/{low}"
                or low.startswith(".agents/")
            ):
                add_capped(categories["rules_and_skills"], rel)
                continue

            # Audit / quality scripts
            if "audit" in low or (
                fname.endswith((".py", ".sh")) and ("script" in dir_lower or "tool" in dir_lower)
            ):
                add_capped(categories["audit_or_scripts"], rel)

            # Colors & Themes
            if any(k in low for k in ("color", "theme", "palette", "token", "tailwind.config", "variables.css")):
                add_capped(categories["colors_and_themes"], rel)

            # Sizes, Spacing, Typography
            if any(k in low for k in ("size", "dimension", "spacing", "font", "typography", "breakpoint")):
                add_capped(categories["sizes_and_typography"], rel)

            # Animations & Motion
            if any(k in low for k in ("anim", "motion", "transition", "lottie", "rive", "keyframe")):
                add_capped(categories["animations_and_motion"], rel)

            # Localization
            if any(k in dir_lower for k in ("lang", "locale", "i18n", "l10n", "translation")) or any(
                k in fname.lower() for k in ("localizations", "i18n", "l10n")
            ):
                add_capped(categories["localization"], rel)

            # Components / Widgets
            if any(
                f"/{seg}/" in f"/{dir_lower}/"
                for seg in ("components", "widgets", "ui", "shared", "common")
            ):
                add_capped(categories["components_and_widgets"], rel)

            # Helpers / Utils / Services / Hooks / Composables
            if any(
                f"/{seg}/" in f"/{dir_lower}/"
                for seg in ("helpers", "helper", "utils", "util", "hooks", "composables")
            ) or any(k in fname.lower() for k in ("helper", "util")):
                add_capped(categories["helpers_and_utils"], rel)

    return categories


def main() -> int:
    target = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    if not target.exists():
        print(f"Error: path not found: {target}", file=sys.stderr)
        return 1

    stacks = detect_stacks(target)
    cats = scan(target)

    print(f"# Project Inventory: {target.name}")
    print(f"Stacks: {', '.join(stacks)}")
    print()

    for key, items in cats.items():
        if not items:
            continue
        total = len(items)
        shown = items[:MAX_PER_CATEGORY]
        label = key.replace("_", " ").title()
        print(f"## {label} ({total})")
        for item in shown:
            print(f"- {item}")
        if total > MAX_PER_CATEGORY:
            print(f"- ... (+{total - MAX_PER_CATEGORY} more)")
        print()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
