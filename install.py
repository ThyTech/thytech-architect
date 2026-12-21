#!/usr/bin/env python3
"""
ThyTech Architect Installer (macOS, Linux, Windows).

Usage:
  python3 install.py --global            # Install globally for ALL projects (~/.gemini/config/plugins/thytech-architect)
  python3 install.py --project .         # Install into a specific project (.agents/plugins/thytech-architect)
  python3 install.py --status            # Check global and current project installation status
  python3 install.py --uninstall-global  # Remove global installation
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
from pathlib import Path

PACKAGE_NAME = "thytech-architect"
ITEMS_TO_COPY = ("plugin.json", "rules", "skills")


def copy_package(src_root: Path, dest_root: Path) -> None:
    if dest_root.exists():
        shutil.rmtree(dest_root)
    dest_root.mkdir(parents=True, exist_ok=True)

    for item in ITEMS_TO_COPY:
        src = src_root / item
        dst = dest_root / item
        if src.is_dir():
            shutil.copytree(src, dst)
        elif src.is_file():
            shutil.copy2(src, dst)

    # Ensure scanner script is executable on Unix
    scanner = dest_root / "skills" / "thytech-architect" / "scripts" / "scan_inventory.py"
    if scanner.exists() and os.name != "nt":
        scanner.chmod(scanner.stat().st_mode | 0o755)


def read_plugin_version(plugin_dir: Path) -> str:
    manifest = plugin_dir / "plugin.json"
    if not manifest.exists():
        return "unknown"
    try:
        data = json.loads(manifest.read_text(encoding="utf-8", errors="ignore"))
        return str(data.get("version") or "unknown")
    except Exception:
        return "unknown"


def print_status(global_dest: Path, cwd: Path) -> int:
    project_dest = cwd / ".agents" / "plugins" / PACKAGE_NAME
    targets = [
        ("Global", global_dest),
        ("Project", project_dest),
    ]
    for label, path in targets:
        if path.exists():
            version = read_plugin_version(path)
            print(f"{label}: installed (v{version}) -> {path}")
        else:
            print(f"{label}: not installed ({path})")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Install ThyTech Architect plugin for Antigravity.")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--global", dest="is_global", action="store_true", help="Install globally for all projects (default)")
    group.add_argument("--project", type=str, help="Install into a specific project directory (.agents/plugins/thytech-architect)")
    group.add_argument("--status", action="store_true", help="Check global and current project installation status")
    group.add_argument("--uninstall-global", action="store_true", help="Uninstall global ThyTech Architect plugin")
    args = parser.parse_args()

    src_root = Path(__file__).resolve().parent
    global_dest = Path.home() / ".gemini" / "config" / "plugins" / PACKAGE_NAME

    if args.status:
        return print_status(global_dest, Path.cwd())

    if args.uninstall_global:
        if global_dest.exists():
            shutil.rmtree(global_dest)
            print(f"Removed global plugin: {global_dest}")
        else:
            print("Global plugin is not installed.")
        return 0

    if args.project:
        project_root = Path(args.project).resolve()
        if not project_root.exists():
            print(f"Error: project path not found: {project_root}", file=sys.stderr)
            return 1
        dest = project_root / ".agents" / "plugins" / PACKAGE_NAME
        copy_package(src_root, dest)
        print(f"Installed {PACKAGE_NAME} into project: {dest}")
    else:
        copy_package(src_root, global_dest)
        print(f"Installed {PACKAGE_NAME} globally: {global_dest}")

    print("\nAvailable slash commands in Antigravity chat:")
    print("  /thytech-architect  -> Interactive menu (choose Create, New App, Fix Bug, UI Polish, or Audit)")
    print("  /thytech-new-app    -> Build a brand-new project from 0 (Foundation-First)")
    print("  /thytech-feature    -> Add feature/page using 100% existing project helpers & tokens")
    print("  /thytech-fix-bug    -> Root-cause bug fixing (no band-aids)")
    print("  /thytech-ui-polish  -> Redesign/refine UI using project tokens & animations")
    print("  /thytech-audit      -> Audit & clean AI slop, hardcodes, and duplication")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
