# -*- coding: utf-8 -*-
import re, sys
sys.path.insert(0, r"C:\Users\dnlsa\Documents\deepseek-harness\default-workspace")
from grab import extract

t = extract("GameVM")
mods = {}
cur = None
for line in t.splitlines():
    if re.match(r'^    \["[^"]+"\] = \{', line):
        cur = re.match(r'^    \["([^"]+)"\] = \{', line).group(1)
        mods[cur] = []
    elif cur and re.match(r'^      \["[^"]+"\] = function', line):
        mods[cur].append(re.match(r'^      \["([^"]+)"\]', line).group(1))
for k in sorted(mods):
    print("%-24s %4d" % (k, len(mods[k])))
print("total", sum(len(v) for v in mods.values()))
print("Sample Actor:", ", ".join(mods.get("Actor", [])[:80]))
