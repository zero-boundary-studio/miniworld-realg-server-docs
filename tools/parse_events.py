# -*- coding: utf-8 -*-
import re, json, os
HERE = os.path.dirname(os.path.abspath(__file__))

# --- trigger factor event names ---
F = r"C:\Users\dnlsa\Desktop\script\script\luascript\ugc\scriptsupport\ScriptSupportTriggerFactor.lua"
lines = open(F, encoding="utf-8", errors="replace").read().splitlines()
start = next(i for i, l in enumerate(lines) if l.startswith("_G.TriggerFactorToEvent"))
end = next(i for i, l in enumerate(lines) if i > start and l.startswith("_G."))
vm_names = set()
for l in lines[start:end]:
    m = re.match(r'^\t\[(\d+)\]\s*=\s*"([^"]+)"', l)
    if m:
        vm_names.add(m.group(2))
    else:
        m = re.match(r'^\t\t"([^"]+)",', l)
        if m and (m.group(1)[:1].isupper() or "." in m.group(1) or "_" in m.group(1)):
            vm_names.add(m.group(1))

# --- system event names used by GameVmSupportEvent.register / addEvent ---
E = r"C:\Users\dnlsa\Desktop\script\script\luascript\ugc\logic\GameVmSupportEvent.lua"
evsrc = open(E, encoding="utf-8", errors="replace").read()
for m in re.finditer(r'registerEvent_NoSSMod\("([^"]+)"', evsrc):
    vm_names.add(m.group(1))
for m in re.finditer(r'addEvent\("([^"]+)"', evsrc):
    vm_names.add(m.group(1))

# --- component TriggerEvent enum (enum reference) ---
ref = open(r"C:\Users\dnlsa\Desktop\迷你世界API大全v1.2\进阶指南\接口的枚举参考.md", encoding="utf-8", errors="replace").read().splitlines()
i0 = next(i for i, l in enumerate(ref) if "### TriggerEvent（触发器事件）" in l)
i1 = next((i for i in range(i0 + 1, len(ref)) if ref[i].startswith("### ")), len(ref))
enums = {}
for l in ref[i0:i1]:
    m = re.match(r"\s*\|\s*`([^`]+)`\s*\|\s*`?([^`|]+)`?\s*\|\s*(.*?)\s*\|", l)
    if m:
        key, val, cn = m.group(1), m.group(2).strip(), m.group(3).strip()
        if val.startswith('"') and val.endswith('"'):
            val = val[1:-1]
        enums[key] = (val, cn)
print("component enum rows", len(enums))


def norm(s):
    s = re.sub(r"<[^>]*>", "", s)
    return re.sub(r"[._\s]", "", s).lower()


# dotted enum values are usually valid VM event names too
for key, (val, cn) in enums.items():
    if "." in val:
        vm_names.add(val)

by_norm = {}
for key, (val, cn) in enums.items():
    by_norm.setdefault(norm(val), []).append((key, val, cn))

rows = []
for n in sorted(vm_names, key=lambda x: x.lower()):
    cand = by_norm.get(norm(n))
    if cand:
        key, val, cn = cand[0]
        cn = re.sub(r"^[^\u4e00-\u9fffA-Za-z0-9]+", "", cn).strip()
        rows.append({"vm_event": n, "key": key, "component_value": val, "cn": cn})
    else:
        rows.append({"vm_event": n, "key": "", "component_value": "", "cn": ""})
print("vm events", len(rows), "with cn", sum(1 for r in rows if r["cn"]))
json.dump({"vm_events": rows, "enum": {k: {"value": v, "cn": c} for k, (v, c) in enums.items()}},
          open(os.path.join(HERE, "events_map.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for r in rows[:20]:
    print(r)
