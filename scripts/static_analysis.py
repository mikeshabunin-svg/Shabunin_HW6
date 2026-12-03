"""Sequential CI runner. The final result is nonzero if any mandatory check fails."""

import argparse
import datetime as dt
import importlib.metadata
import os
from pathlib import Path
import platform
import shlex
import shutil
import subprocess
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PYTHON = sys.executable


def commands(baseline=False):
    vulture = ["vulture", "src"]
    if not baseline:
        vulture.append("vulture_whitelist.py")
    return [
        ("01 Black", [PYTHON, "-m", "black", "--check", "--diff", "src"], True, {0}),
        ("02 Flake8", [PYTHON, "-m", "flake8", "src", "--extend-ignore=CCR001"], True, {0}),
        ("03 Cognitive complexity", [PYTHON, "-m", "flake8", "src", "--select=CCR001", "--max-cognitive-complexity=7"], True, {0}),
        ("04 Pyrefly", ["pyrefly", "check"], True, {0}),
        ("05 Vulture", vulture, True, {0}),
        ("06 Bandit", ["bandit", "-r", "src"], True, {0}),
        ("07 Pytest", [PYTHON, "-m", "pytest", "-q"], True, {0}),
        ("08 Vulture tests (diagnostic)", ["vulture", "tests"], False, {0, 3}),
        ("09 Bandit tests (diagnostic)", ["bandit", "-r", "tests"], False, {0, 1}),
    ]


def run(command, cwd):
    try:
        result = subprocess.run(
            command,
            cwd=cwd,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=240,
            check=False,
        )
        return result.returncode, result.stdout
    except FileNotFoundError as exc:
        return 127, str(exc)
    except subprocess.TimeoutExpired as exc:
        return 124, f"Timeout: {exc}"


def run_suite(cwd, baseline=False):
    results = []
    for name, command, mandatory, allowed in commands(baseline):
        print(f"{'BEFORE' if baseline else 'AFTER'}: {name}", flush=True)
        code, output = run(command, cwd)
        print(f"Exit code: {code}\n{output}", flush=True)
        results.append((name, command, mandatory, allowed, code, output))
    return results


def baseline_suite():
    with tempfile.TemporaryDirectory(prefix="hw6-original-") as temp:
        path = Path(temp)
        with zipfile.ZipFile(ROOT / "reports/original-sources.zip") as source:
            source.extractall(path)  # Archive bundled by this project, not user input.
        for name in (".flake8", "pyproject.toml"):
            shutil.copy2(ROOT / name, path / name)
        (path / "server").mkdir()
        for jar in (ROOT / "server").glob("*.jar"):
            shutil.copy2(jar, path / "server" / jar.name)
        return run_suite(path, baseline=True)


def section(label, results, baseline=False):
    lines = [f"## {label}", "", "| Step | Exit code | Status |", "|---|---:|---|"]
    for name, _, mandatory, allowed, code, _ in results:
        status = "PASS" if code == 0 else "FAIL"
        if not mandatory and code in allowed and code != 0:
            status = "FINDINGS (diagnostic)"
        if baseline:
            status += " (baseline, not a release gate)"
        lines.append(f"| {name} | {code} | {status} |")
    for name, command, _, _, code, output in results:
        lines.extend(["", f"### {name}", "", f"Command: `{shlex.join(command)}`", "", f"Exit code: **{code}**", "", "````text", output.rstrip() or "(no output)", "````"])
    return lines


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compare", action="store_true", help="Run unchanged snapshot before final checks")
    parser.add_argument("--output", type=Path, default=ROOT / "reports/static-analysis.md")
    args = parser.parse_args()
    lines = ["# Static analysis: factual report", "", f"UTC: {dt.datetime.now(dt.timezone.utc).isoformat()}", f"Python: {platform.python_version()}", f"Platform: {platform.platform()}", f"Commit: {os.getenv('GITHUB_SHA', 'local')}", "", "## Installed versions", ""]
    for name in ("black", "flake8", "flake8-cognitive-complexity", "cognitive-complexity", "pyrefly", "vulture", "bandit", "pytest", "javaobj-py3", "requests"):
        try:
            version = importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError:
            version = "NOT INSTALLED"
        lines.append(f"- {name}: {version}")
    if args.compare:
        lines += [""] + section("Before: original snapshot (diagnostic)", baseline_suite(), True)
    results = run_suite(ROOT)
    lines += [""] + section("After: corrected code", results)
    failed = [name for name, _, _, allowed, code, _ in results if code not in allowed]
    lines += ["", "## Final verdict", "", "FAIL: " + ", ".join(failed) if failed else "PASS: all six mandatory analyzers and pytest succeeded; test diagnostics completed."]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
