# -*- coding: utf-8 -*-
"""Parse official detailed API markdown pages (更详细的接口使用说明)."""
import os, re, json, sys

DOC_DIR = r"C:\Users\dnlsa\Desktop\迷你世界API大全v1.2\更详细的接口使用说明"

# official page -> realG access path
PAGE_TO_REALG = {
    "Actor": "ServiceEnv.Actor",
    "AreaService": "ServiceEnv.Area",
    "Array": "ServiceEnv.Data.Array",
    "Backpack": "ServiceEnv.Backpack",
    "Biome": "ServiceEnv.Biome",
    "Block": "ServiceEnv.Block",
    "Buff": "ServiceEnv.Buff",
    "Chat": "ServiceEnv.Chat",
    "ClientPositive": "ServiceEnv.ClientPositive",
    "CloudSever": "ServiceEnv.CloudSever",
    "CustomUI": "ServiceEnv.CustomUI",
    "Data": "ServiceEnv.Data",
    "DisplayBoard": "ServiceEnv.DisplayBoard",
    "Game": "ServiceEnv.Game",
    "GameEffect": "ServiceEnv.GameEffect",
    "GameObjectService": "ServiceEnv.GameObject",
    "GameRules": "ServiceEnv.GameRule",
    "Graphics": "ServiceEnv.Graphics",
    "Item": "ServiceEnv.Item",
    "Listen": "ServiceEnv.Listen",
    "Log": "ServiceEnv.Log",
    "Map": "ServiceEnv.Data.Map",
    "Mod": "ServiceEnv.Mod",
    "Monster": "ServiceEnv.Monster",
    "ObjectLib": "ServiceEnv.ObjectLib",
    "OfficeUtils": "ServiceEnv.OfficeUtils",
    "Planet": "ServiceEnv.Planet",
    "Player": "ServiceEnv.Player",
    "Status": "ServiceEnv.Status",
    "Table": "ServiceEnv.Data.Table",
    "Task": "ServiceEnv.Task",
    "Team": "ServiceEnv.Team",
    "Timeline": "ServiceEnv.Timeline",
    "Timer": "ServiceEnv.Timer",
    "World": "ServiceEnv.World",
    "WorldContainer": "ServiceEnv.WorldContainer",
}

HEAD_RE = re.compile(r"^##\s+([A-Za-z_][A-Za-z0-9_]*)\s*\[")
SIG_RE = re.compile(r"^`([^`]+)`\s*$")
PARAM_RE = re.compile(r"^\s*-\s+([A-Za-z0-9_]+):\s+\[\*\*`([^`]+)`\*\*\]\([^)]*\)\s*(.*)$")


def parse_file(path):
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        lines = f.read().splitlines()
    title = next((l[2:].strip() for l in lines if l.startswith("# ")), os.path.basename(path))
    heads = []
    for i, l in enumerate(lines):
        m = HEAD_RE.match(l)
        if m:
            heads.append((i, m.group(1)))
    methods = {}
    for idx, (i, name) in enumerate(heads):
        end = heads[idx + 1][0] if idx + 1 < len(heads) else len(lines)
        block = lines[i:end]
        sig = None
        for l in block:
            m = SIG_RE.match(l.strip())
            if m:
                sig = m.group(1)
                break
        params, returns = [], []
        section = None
        desc_lines = []
        api_info = None
        in_desc = False
        for l in block:
            s = l.strip()
            if s.startswith("- **API 信息**"):
                api_info = s.split("：", 1)[-1]
            if s.startswith("- 参数及类型"):
                section = 'params'; continue
            if s.startswith("- 返回值及类型"):
                section = 'returns'; continue
            if s.startswith("- 参数结构说明"):
                section = 'struct'; in_desc = False; continue
            if s.startswith("- 该方法的其他说明"):
                section = 'desc'; in_desc = True; continue
            if s.startswith("- 具体使用案例如下"):
                section = 'example'; in_desc = False; continue
            if in_desc:
                if s.startswith("- **") or s.startswith("- 返回值") or s.startswith("*（"):
                    in_desc = False
                elif s and not s.startswith("```"):
                    desc_lines.append(s)
                if s.startswith("*（说明来源"):
                    in_desc = False
            if section in ('params', 'returns'):
                m = PARAM_RE.match(l)
                if m:
                    item = {"name": m.group(1), "type": m.group(2).strip(), "desc": m.group(3).strip()}
                    (params if section == 'params' else returns).append(item)
        # first lua code block in example section
        code = None
        if '```lua' in "\n".join(block):
            part = "\n".join(block)
            m = re.search(r"```lua\n(.*?)```", part, re.S)
            if m:
                code = m.group(1).rstrip()
        methods[name] = {
            "name": name,
            "sig": sig,
            "params": params,
            "returns": returns,
            "desc": " ".join(desc_lines).strip(),
            "api_info": api_info,
            "example": code,
        }
    return {"title": title, "methods": methods}


def main():
    data = {}
    for fn in sorted(os.listdir(DOC_DIR)):
        if not fn.endswith(".md"):
            continue
        page = fn[:-3]
        info = parse_file(os.path.join(DOC_DIR, fn))
        info["page"] = page
        info["realg"] = PAGE_TO_REALG.get(page)
        data[page] = info
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "official_methods.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("pages", len(data))
    for p, v in data.items():
        print("%-20s %4d  %s" % (p, len(v["methods"]), v["realg"]))


if __name__ == '__main__':
    main()
