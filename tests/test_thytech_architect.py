from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
INSTALLER_PATH = REPO_ROOT / "install.py"
SCANNER_PATH = REPO_ROOT / "skills" / "thytech-architect" / "scripts" / "scan_inventory.py"


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


installer = load_module("thytech_install", INSTALLER_PATH)
scanner = load_module("thytech_scanner", SCANNER_PATH)


class ScanInventoryTests(unittest.TestCase):
    def test_detect_stacks_and_monorepo(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "package.json").write_text(
                json.dumps({"dependencies": {"next": "15.0.0"}, "devDependencies": {"tailwindcss": "4.0.0"}}),
                encoding="utf-8",
            )
            (root / "pnpm-workspace.yaml").write_text("packages:\n  - apps/*\n", encoding="utf-8")

            stacks = scanner.detect_stacks(root)
            self.assertIn("Next.js", stacks)
            self.assertIn("TailwindCSS", stacks)
            self.assertIn("Monorepo", stacks)

    def test_scan_categorizes_expected_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "AGENTS.md").write_text("# rules", encoding="utf-8")
            (root / "src" / "theme").mkdir(parents=True)
            (root / "src" / "theme" / "colors.ts").write_text("export const primary = '#000';", encoding="utf-8")
            (root / "src" / "components").mkdir(parents=True)
            (root / "src" / "components" / "Button.tsx").write_text("export function Button() {}", encoding="utf-8")
            (root / "src" / "locales").mkdir(parents=True)
            (root / "src" / "locales" / "en.json").write_text("{}", encoding="utf-8")

            cats = scanner.scan(root)
            self.assertIn("AGENTS.md", cats["rules_and_skills"])
            self.assertIn("src/theme/colors.ts", cats["colors_and_themes"])
            self.assertIn("src/components/Button.tsx", cats["components_and_widgets"])
            self.assertIn("src/locales/en.json", cats["localization"])


class InstallerTests(unittest.TestCase):
    def test_project_install_and_status(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project_dir = Path(tmp) / "demo-project"
            project_dir.mkdir()

            install_res = subprocess.run(
                [sys.executable, str(INSTALLER_PATH), "--project", str(project_dir)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(install_res.returncode, 0, install_res.stderr)

            dest = project_dir / ".agents" / "plugins" / "thytech-architect"
            self.assertTrue((dest / "plugin.json").exists())
            self.assertTrue((dest / "rules" / "AGENTS.md").exists())
            self.assertTrue((dest / "skills" / "thytech-architect" / "SKILL.md").exists())

            status_res = subprocess.run(
                [sys.executable, str(INSTALLER_PATH), "--status"],
                cwd=project_dir,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(status_res.returncode, 0, status_res.stderr)
            self.assertIn("Project: installed", status_res.stdout)


if __name__ == "__main__":
    unittest.main()
