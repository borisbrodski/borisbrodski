#!/usr/bin/env python3
"""Fail if a private component id appears anywhere in this repository.

The id list itself is the only file allowed to contain those strings.
Public names such as KONSENS, IDScript, MDSD and 7-Zip-JBinding are not on the list.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
LIST = ROOT / "scripts" / "private-ids.txt"
SKIP = {
    "scripts/private-ids.txt",
    "scripts/check-private-ids.py",
}
SKIP_SUFFIXES = {".pdf", ".jpg", ".jpeg", ".png", ".gif", ".webp", ".ico", ".woff", ".woff2"}
ids = [line.strip() for line in LIST.read_text(encoding="utf-8").splitlines() if line.strip()]
pattern = re.compile(
    r"(?<![A-Za-z0-9])(" + "|".join(re.escape(i) for i in ids) + r")(?![A-Za-z0-9])"
)

bad = []
for path in ROOT.rglob("*"):
    if not path.is_file():
        continue
    rel = path.relative_to(ROOT).as_posix()
    if rel.startswith(".git/") or rel.startswith("_site/") or rel in SKIP:
        continue
    if path.suffix.lower() in SKIP_SUFFIXES:
        continue
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        continue
    for match in pattern.finditer(text):
        line = text.count("\n", 0, match.start()) + 1
        bad.append(f"{rel}:{line}: {match.group(1)}")

if bad:
    print("Private component ids found:")
    print("\n".join(bad))
    sys.exit(1)
print(f"No private component ids ({len(ids)} ids checked).")
