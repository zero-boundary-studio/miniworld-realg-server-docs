# -*- coding: utf-8 -*-
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from parse_gamem import MODULE_SOURCES, SRC_ROOT

for mod, (rel, cls) in MODULE_SOURCES.items():
    path = os.path.join(SRC_ROOT, rel)
    if not os.path.exists(path):
        continue
    lines = open(path, encoding="utf-8", errors="replace").read().splitlines()
    fields = []
    for i, l in enumerate(lines):
        m = re.match(r"^\t([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.*)$", l)
        if m and not m.group(2).startswith("function"):
            # collect until matching one-tab close; rough
            val = m.group(2)
            kind = "table" if val.startswith("{") else "value"
            fields.append((m.group(1), kind, val[:60]))
    if fields:
        print("==", mod, rel)
        for f in fields[:80]:
            print("   ", f[1], f[0], f[2])
