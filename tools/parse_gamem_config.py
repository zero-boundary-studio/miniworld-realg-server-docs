# -*- coding: utf-8 -*-
import re, json, os

PATH = r"C:\Users\dnlsa\Desktop\script\script\luascript\ugc\logic\GameVmApiConfig.lua"
with open(PATH, encoding="utf-8", errors="replace") as f:
    lines = f.read().splitlines()

sections = {}
cur = None
i = 0
section_re = re.compile(r"^\t([A-Za-z_][A-Za-z0-9_]*)\s*=\s*\{")
method_re = re.compile(r"^\t\t\t([A-Za-z_][A-Za-z0-9_]*)\s*=\s*\{")
while i < len(lines):
    line = lines[i]
    m = section_re.match(line)
    if m:
        cur = m.group(1)
        sections.setdefault(cur, {})
        i += 1
        continue
    if cur:
        m = method_re.match(line)
        if m:
            name = m.group(1)
            j = i
            # find closing at 3 tabs and desc within
            desc = None
            while j < len(lines):
                l2 = lines[j]
                dm = re.match(r'^\t\t\t\tdesc\s*=\s*"(.*)",?\s*$', l2)
                if dm and desc is None:
                    desc = dm.group(1)
                if j > i and re.match(r'^\t\t\t\},?\s*$', l2):
                    break
                j += 1
            sections[cur][name] = desc or ""
            i = j + 1
            continue
    i += 1

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gamem_config.json")
json.dump(sections, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for k, v in sections.items():
    print("%-14s %3d" % (k, len(v)))
print("total", sum(len(v) for v in sections.values()))
