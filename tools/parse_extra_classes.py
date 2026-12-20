import os, re, json
BASE = r"C:\Users\dnlsa\Desktop\script\script\luascript\ugc"
CLASSES = [
    ("PlanetMgr", "framework/mgr/PlanetMgr.lua", True, "planet"),
    ("UnloadedChunkMutationMgr", "framework/mgr/UnloadedChunkMutationMgr.lua", True, "chunk"),
    ("UGCResourceServer", "resource/UGCResourceServer.lua", True, "resource"),
    ("UGCResourceServerV3", "resource/UGCResourceServerV3.lua", True, "resource"),
    ("UGCResourceCopyTaskMgr", "resource/UGCResourceCopyTaskMgr.lua", True, "resource"),
    ("UGCResourceFolder", "resource/UGCResourceFolder.lua", False, "resource"),
    ("UGCResourceStatic", "resource/UGCResourceStatic.lua", True, "resource"),
    ("UGCMapResource", "resource/UGCMapResource.lua", False, "resource"),
    ("UGCMapResourceMgr", "resource/UGCMapResourceMgr.lua", True, "resource"),
    ("UGCMapResourceUpload", "resource/UGCMapResourceUpload.lua", True, "resource"),
    ("UGCMapResourceImport", "resource/UGCMapResourceImport.lua", True, "resource"),
    ("ActionBase", "framework/actions/ActionBase.lua", False, "action"),
    ("ActionPath", "framework/actions/ActionPath.lua", False, "action"),
    ("ActionCircle", "framework/actions/ActionCircle.lua", False, "action"),
    ("ActionLine", "framework/actions/ActionLine.lua", False, "action"),
    ("ActionPendulum", "framework/actions/ActionPendulum.lua", False, "action"),
    ("ActionScale", "framework/actions/ActionScale.lua", False, "action"),
    ("MotionTask", "framework/base/MotionTask.lua", False, "action"),
    ("TerrainLogicSubMap", "terrain/SubMap.lua", False, "terrain"),
    ("TerrainLogicTree", "terrain/LogicTree.lua", False, "terrain"),
    ("TerrainLogicTreeNode", "terrain/TreeNode.lua", False, "terrain"),
]

def method_heads(lines):
    heads = []
    for i, l in enumerate(lines):
        m = re.match(r'^function\s+([A-Za-z_][A-Za-z0-9_]*)[:.]\s*([A-Za-z_][A-Za-z0-9_]*)\s*\(([^)]*)\)', l)
        if m:
            heads.append((i, m.group(1), m.group(2), m.group(3)))
    return heads

def parse_class(name, rel):
    p = os.path.join(BASE, rel)
    lines = open(p, encoding="utf-8", errors="replace").read().splitlines()
    heads = method_heads(lines)
    methods = []
    for idx, (i, cls, mname, params) in enumerate(heads):
        # end at next method head or next top-level statement that is not part of this function
        end = heads[idx + 1][0] if idx + 1 < len(heads) else len(lines)
        for k in range(i + 1, end):
            if re.match(r'^(function\s|local\s+function\s|local\s+[A-Za-z_][A-Za-z0-9_]*\s*=)', lines[k]):
                end = k
                break
        body = "\n".join(lines[i:end])
        ps = [x.strip() for x in params.split(",") if x.strip()]
        if ps and ps[0] == "self":
            ps = ps[1:]
        rets = []
        for l in lines[i + 1:end]:
            s = l.strip()
            if s.startswith("return ") or s == "return":
                rets.append(s[7:].strip() if s.startswith("return ") else "")
        rets = [r for r in rets if r]
        # filter nested-function-ish returns
        rets = [r for r in rets if not re.match(r'^(function\s*\(|func\(|callback\(|cb\()', r)]
        methods.append({"name": mname, "params": ps, "body": body, "returns": rets[:5],
                        "line": i + 1, "head": lines[i].strip()})
    # fields from all self.X = assignments
    fields = {}
    for i, l in enumerate(lines):
        m = re.search(r'self\.([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.*)$', l)
        if m:
            f, rhs = m.group(1), m.group(2).strip()
            if f not in fields:
                fields[f] = {"rhs": rhs[:80], "line": i + 1}
    return methods, fields

data = {}
for name, rel, has_getinst, group in CLASSES:
    methods, fields = parse_class(name, rel)
    data[name] = {"rel": rel, "has_getinst": has_getinst, "group": group, "methods": methods, "fields": fields}
    print("%-32s methods=%3d fields=%3d" % (name, len(methods), len(fields)))
json.dump(data, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "extra_classes.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
