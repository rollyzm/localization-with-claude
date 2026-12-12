"""Fail if any relative markdown link in the repo points to a missing file."""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LINK = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")
missing = []
for md in ROOT.rglob("*.md"):
    if ".git" in md.parts:
        continue
    for target in LINK.findall(md.read_text(encoding="utf-8")):
        if re.match(r"^[a-z]+:", target):
            continue  # http(s), mailto
        if not (md.parent / target).exists():
            missing.append(f"{md.relative_to(ROOT)} -> {target}")
print("\n".join(missing) if missing else "all links resolve")
sys.exit(1 if missing else 0)
