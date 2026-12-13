#!/usr/bin/env python3
"""Fail if any Lean file uses sorry, admit or native_decide as code (string literals and comments are stripped first,
since the law's own words contain "admitido")."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
bad = []
files = []
for lib in ("BrConst", "BrReview", "BrCross"):
    files.extend(sorted((ROOT / lib).rglob("*.lean")))
    files.append(ROOT / (lib + ".lean"))
for f in files:
    s = f.read_text(encoding="utf-8")
    s = re.sub(r'"(?:[^"\\]|\\.)*"', '""', s)          # string literals
    s = re.sub(r"/-.*?-/", "", s, flags=re.S)           # block and doc comments
    s = re.sub(r"--[^\n]*", "", s)                      # line comments
    for m in re.finditer(r"\b(sorry|admit|native_decide)\b", s):
        bad.append(f"{f.relative_to(ROOT)}: {m.group(1)}")
print("\n".join(bad) if bad else "no sorry, admit or native_decide")
sys.exit(1 if bad else 0)
