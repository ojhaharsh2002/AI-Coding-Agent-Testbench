#!/usr/bin/env python3
"""Stand-in 'agent' that applies the checked-in reference solution for a case.

It exists to prove the harness end to end. Its results are not an evaluation of
any real coding agent.
"""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

REFERENCE_ROOT = Path(__file__).resolve().parents[1] / "reference-solutions"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", required=True)
    args = parser.parse_args()
    source = REFERENCE_ROOT / args.case
    if not source.is_dir():
        print(f"no reference solution for '{args.case}'", file=sys.stderr)
        return 1
    for path in sorted(source.iterdir()):
        if path.name == "explanation.txt":
            print(path.read_text(encoding="utf-8"))
        elif path.is_file():
            shutil.copyfile(path, Path.cwd() / path.name)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
