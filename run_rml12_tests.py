"""
Small test runner for the RML 1.2 proof-of-concept fixtures.

It mirrors the spirit of Morph-KGC's RML-star test folders: every test case is
its own directory with data, mapping, expected output, and a manifest.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from rml12_engine import RML12Error, materialize


def normalize(lines: list[str] | str) -> set[str]:
    """Compare RDF output as line sets, ignoring blank lines and ordering."""

    if isinstance(lines, str):
        source = lines.splitlines()
    else:
        source = lines
    return {line.strip() for line in source if line.strip()}


def run_case(case_dir: Path) -> tuple[bool, str]:
    """Run one manifest-described test case."""

    manifest_path = case_dir / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    mapping_path = case_dir / manifest["mapping"]
    expected_path = case_dir / manifest["expected"]
    expect_error = manifest.get("expect_error", False)

    try:
        generated = materialize(str(mapping_path), str(case_dir))
    except RML12Error as error:
        if expect_error:
            return True, f"PASS {manifest['id']} expected error"
        return False, f"FAIL {manifest['id']} unexpected error: {error}"

    if expect_error:
        return False, f"FAIL {manifest['id']} expected an error but materialization succeeded"

    expected = expected_path.read_text(encoding="utf-8")
    generated_set = normalize(generated)
    expected_set = normalize(expected)

    if generated_set == expected_set:
        return True, f"PASS {manifest['id']}"

    missing = sorted(expected_set - generated_set)
    extra = sorted(generated_set - expected_set)
    detail = []
    if missing:
        detail.append("missing: " + " | ".join(missing))
    if extra:
        detail.append("extra: " + " | ".join(extra))
    return False, f"FAIL {manifest['id']} " + "; ".join(detail)


def discover_cases(root: Path, only: str | None) -> list[Path]:
    """Discover test directories under tests/rml12."""

    case_dirs = sorted(path for path in root.iterdir() if path.is_dir())
    if only:
        case_dirs = [path for path in case_dirs if path.name == only]
    return case_dirs


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the mini RML 1.2 test suite.")
    parser.add_argument("case", nargs="?", help="Optional single test id, e.g. RML12TC001a.")
    args = parser.parse_args()

    suite_root = Path(__file__).parent / "tests" / "rml12"
    cases = discover_cases(suite_root, args.case)

    if not cases:
        print(f"No tests found for {args.case!r}.")
        return 1

    passed = 0
    failed = 0

    for case_dir in cases:
        ok, message = run_case(case_dir)
        print(message)
        if ok:
            passed += 1
        else:
            failed += 1

    print(f"{passed} passed, {failed} failed")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
