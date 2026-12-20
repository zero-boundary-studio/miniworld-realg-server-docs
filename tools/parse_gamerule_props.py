# -*- coding: utf-8 -*-
import re, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(r"C:\Users\dnlsa\Desktop\script\script\luascript\ugc\logic\api\gamerule.lua", encoding="utf-8", errors="replace").read()
lines = src.splitlines()
props = []
for i, l in enumerate(lines):
    m = re.match(r"^\t([A-Za-z_][A-Za-z0-9_]*)\s*=\s*\{$", l)
    if not m:
        continue
    name = m.group(1)
    j = i
    get = None; set_ = None; const = None
    while j < len(lines):
        l2 = lines[j]
        if j > i and re.match(r"^\t\},?$", l2):
            break
        if "get = function" in l2 or "set = function" in l2:
            # collect until matching one-tab+? function end
            block = "\n".join(lines[j:j+8])
            cm = re.search(r"GAMEMAKER_RULE\.(GMRULE_[A-Z0-9_]+)", block)
            if cm:
                const = cm.group(1)
            if "get = function" in l2:
                get = True
            if "set = function" in l2:
                set_ = True
        j += 1
    props.append({"name": name, "get": bool(get), "set": bool(set_), "const": const})
config = json.load(open(os.path.join(HERE, "gamem_config.json"), encoding="utf-8"))
gr = config.get("gamerule", {})
print("props", len(props))
for p in props:
    print(p["name"], p["const"], p["get"], p["set"])
print("---- config keys ----")
print(", ".join(gr.keys()))
json.dump(props, open(os.path.join(HERE, "gamerule_props.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
