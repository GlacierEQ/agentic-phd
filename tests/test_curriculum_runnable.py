"""Regression test ensuring all stdlib curriculum and lab scripts execute exit-0."""

from __future__ import annotations

import pathlib
import subprocess
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]

# Hardware-specific Apple Silicon modules require mlx/coremltools/torch/numpy;
# tower_integration requires an external sibling checkout of tower-of-babel.
OPTIONAL_HARDWARE_SUBPATHS = {
    "phase3-agentic-ai/apple-silicon-ml",
    "phase5_agentic_upgrade/tower_integration",
}


def _discover_stdlib_runnables() -> list[pathlib.Path]:
    files: list[pathlib.Path] = []
    for folder in (
        "phase1-foundations",
        "phase2-core-ml",
        "phase3-agentic-ai",
        "phase4-research",
        "phase5_agentic_upgrade",
        "labs",
    ):
        base = ROOT / folder
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*.py")):
            if path.name == "__init__.py" or "tests" in path.parts:
                continue
            rel = path.relative_to(ROOT).as_posix()
            if any(rel.startswith(prefix) for prefix in OPTIONAL_HARDWARE_SUBPATHS):
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            if 'if __name__' in text:
                files.append(path)
    return files


class CurriculumRunnableTests(unittest.TestCase):
    def test_all_stdlib_curriculum_and_lab_scripts_execute_exit_zero(self) -> None:
        scripts = _discover_stdlib_runnables()
        self.assertGreaterEqual(len(scripts), 30, "Expected at least 30 runnable stdlib modules")
        failures: list[str] = []
        for script in scripts:
            proc = subprocess.run(
                [sys.executable, str(script)],
                cwd=str(ROOT),
                capture_output=True,
                text=True,
                timeout=20,
                check=False,
            )
            if proc.returncode != 0:
                rel = script.relative_to(ROOT).as_posix()
                tail = (proc.stderr or proc.stdout).strip().splitlines()[-3:]
                failures.append(f"{rel} (exit {proc.returncode}): {' | '.join(tail)}")
        self.assertEqual(failures, [], "Curriculum script failures:\n" + "\n".join(failures))


if __name__ == "__main__":
    unittest.main()
