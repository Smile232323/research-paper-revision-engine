#!/usr/bin/env python3
"""Fast LaTeX paper audit for stale labels, risky wording, and build warnings.

This script intentionally performs heuristic checks only. It helps an agent find
likely issues before visual PDF inspection.
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

DEFAULT_FORBIDDEN = [
    r"test_raw",
    r"text_raw",
    r"paper_fillins",
    r"final_s\d+",
    r"epoch\s*10\s+.*degrad",
    r"Epoch\s*10\s+.*degrad",
    r"overfit",
    r"/Users/[^\s}]+",
]

RISKY_WORDING = [
    r"SOTA",
    r"state-of-the-art",
    r"quantum speedup",
    r"quantum hardware",
    r"physical entanglement",
    r"obviously",
    r"clearly proves",
]

LOG_PATTERNS = [
    r"Undefined control sequence",
    r"LaTeX Warning: Reference .* undefined",
    r"LaTeX Warning: Citation .* undefined",
    r"Overfull \\hbox",
    r"! Emergency stop",
    r"Fatal error",
]


def find_matches(text: str, patterns: list[str]) -> list[tuple[int, str, str]]:
    out: list[tuple[int, str, str]] = []
    lines = text.splitlines()
    for i, line in enumerate(lines, 1):
        for pat in patterns:
            if re.search(pat, line, flags=re.IGNORECASE):
                out.append((i, pat, line.strip()))
    return out


def count_tables(text: str) -> tuple[int, int, list[str]]:
    table_env = len(re.findall(r"\\begin\{table\}", text))
    refstep = len(re.findall(r"\\refstepcounter\{table\}", text))
    labels = re.findall(r"\\label\{(tab:[^}]+)\}", text)
    return table_env, refstep, labels


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("tex", type=Path, help="Path to main .tex file")
    ap.add_argument("--log", type=Path, help="Optional LaTeX build log")
    ap.add_argument(
        "--forbid",
        action="append",
        default=[],
        help="Additional forbidden regex pattern; can be repeated",
    )
    args = ap.parse_args()

    tex = args.tex.read_text(errors="replace")
    forbidden = DEFAULT_FORBIDDEN + args.forbid

    print(f"# LaTeX paper audit: {args.tex}")
    table_env, refstep, labels = count_tables(tex)
    print(f"table environments: {table_env}")
    print(f"manual refstep tables: {refstep}")
    print(f"tab labels: {len(labels)}")
    if labels:
        for label in labels:
            print(f"  - {label}")

    print("\n## Forbidden/stale-label scan")
    matches = find_matches(tex, forbidden)
    if matches:
        for line, pat, snippet in matches:
            print(f"FAIL line {line}: /{pat}/ :: {snippet}")
    else:
        print("OK: no forbidden patterns found")

    print("\n## Risky wording scan")
    risky = find_matches(tex, RISKY_WORDING)
    if risky:
        for line, pat, snippet in risky:
            print(f"WARN line {line}: /{pat}/ :: {snippet}")
    else:
        print("OK: no risky wording patterns found")

    if args.log:
        log = args.log.read_text(errors="replace")
        print(f"\n## Build log scan: {args.log}")
        log_matches = find_matches(log, LOG_PATTERNS)
        if log_matches:
            for line, pat, snippet in log_matches[:80]:
                print(f"WARN log line {line}: /{pat}/ :: {snippet}")
            if len(log_matches) > 80:
                print(f"... {len(log_matches) - 80} more log matches omitted")
        else:
            print("OK: no major log patterns found")

    return 1 if matches else 0


if __name__ == "__main__":
    raise SystemExit(main())
