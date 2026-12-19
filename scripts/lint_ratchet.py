"""Fail when Ruff finds more violations for any file and rule than the baseline allows."""

import argparse
from collections import Counter
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[1]
BASELINE = Path("scripts/lint_ratchet_baseline.json")


def lint_counts(root: Path) -> Counter:
    result = subprocess.run(
        ["ruff", "check", "--output-format", "json"],
        cwd=root,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    if result.returncode not in (0, 1):
        raise RuntimeError(f"Ruff exited {result.returncode}: {result.stderr.strip()}")

    counts = Counter()
    for diagnostic in json.loads(result.stdout):
        filename = Path(diagnostic["filename"]).relative_to(root).as_posix()
        counts[filename, diagnostic["code"]] += 1
    return counts


def compare(baseline: Counter, current: Counter) -> int:
    print(f"Ruff violations: {sum(baseline.values())} in baseline, {sum(current.values())} now.")
    increases = current - baseline
    for filename, rule in sorted(increases):
        key = filename, rule
        print(f"  {filename}: {rule} increased from {baseline[key]} to {current[key]}")
    if baseline - current and not increases:
        print("Ruff violations dropped. Run python3 scripts/lint_ratchet.py --write-baseline to update the baseline.")
    return int(bool(increases))


def self_test() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp).resolve()
        shutil.copyfile(ROOT / "ruff.toml", root / "ruff.toml")
        target = root / "planted.py"
        target.write_text("value = 1\n", encoding="utf-8")
        baseline = lint_counts(root)
        target.write_text("value = missing_name\n", encoding="utf-8")
        current = lint_counts(root)
        if baseline or current != {("planted.py", "F821"): 1} or compare(baseline, current) != 1:
            print(f"self-test: MISSED the planted F821 violation: {current}", file=sys.stderr)
            return 1
        print("self-test: caught the planted F821 violation")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write-baseline", action="store_true", help="record the current counts")
    mode.add_argument("--self-test", action="store_true", help="check that a planted violation fails")
    args = parser.parse_args()

    try:
        if args.self_test:
            return self_test()

        current = lint_counts(ROOT)
        path = ROOT / BASELINE
        previous = json.loads(path.read_text(encoding="utf-8")) if path.exists() or not args.write_baseline else {}
        baseline = Counter({
            (filename, rule): count
            for filename, rules in previous.items()
            for rule, count in rules.items()
        })
        if args.write_baseline:
            data = {}
            for (filename, rule), count in sorted(current.items()):
                data.setdefault(filename, {})[rule] = count
            path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
            print(f"Ruff baseline updated: {sum(baseline.values())} previously, {sum(current.values())} now.")
            return 0
        return compare(baseline, current)
    except (OSError, RuntimeError, ValueError) as error:
        print(f"Ruff ratchet failed: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
