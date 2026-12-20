# -*- coding: utf-8 -*-
import os, re, sys
DOCS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
missing = {}
for root, dirs, files in os.walk(DOCS):
    if "tools" in root.split(os.sep):
        continue
    for fn in files:
        if not fn.endswith(".md"):
            continue
        path = os.path.join(root, fn)
        text = open(path, encoding="utf-8", errors="replace").read()
        for m in re.finditer(r"\]\(([^)]+)\)", text):
            target = m.group(1).strip()
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target_path = target.split("#", 1)[0]
            if not target_path:
                continue
            full = os.path.normpath(os.path.join(root, target_path))
            if not os.path.exists(full):
                missing.setdefault(path, []).append(target)
for p, targets in missing.items():
    print(os.path.relpath(p, DOCS), len(targets), targets[:5])
print("files with missing links:", len(missing))
