# -*- coding: utf-8 -*-
"""Parse GameVM API method definitions from the game script source."""
import os, re, json, sys

SRC_ROOT = r"C:\Users\dnlsa\Desktop\script\script\luascript\ugc"
API_DIR = os.path.join(SRC_ROOT, "logic", "api")

# GameVM module name -> (source relative path, class name)
MODULE_SOURCES = {
    "Actor": ("logic/api/actor.lua", "ApiActor"),
    "Area": ("logic/api/area.lua", "ApiArea"),
    "Backpack": ("logic/api/backpack.lua", "ApiBackpack"),
    "Block": ("logic/api/block.lua", "ApiBlock"),
    "Buff": ("logic/api/buff.lua", "ApiBuff"),
    "Chat": ("logic/api/chat.lua", "ApiChat"),
    "CloudSever": ("logic/api/cloudsever.lua", "ApiCloudSever"),
    "Creature": ("logic/api/creature.lua", "ApiCreature"),
    "CreatureGroup": ("logic/api/creaturegroup.lua", "ApiCreatureGroup"),
    "Customui": ("logic/api/customui.lua", "ApiCustomui"),
    "Debug": ("logic/api/debug.lua", "ApiDebug"),
    "DisPlayBoard": ("logic/api/displayboard.lua", "ApiDisplayBoard"),
    "Dynamic": ("logic/api/dynamic.lua", "ApiDynamic"),
    "Game": ("logic/api/game.lua", "ApiGame"),
    "GameEventQue": ("logic/api/gameeventque.lua", "ApiGameEventQue"),
    "GameRule": ("logic/api/gamerule.lua", "ApiGameRule"),
    "Graphics": ("logic/api/graphics.lua", "ApiGraphics"),
    "Item": ("logic/api/item.lua", "ApiItem"),
    "ListenParam": ("logic/api/listenParam.lua", "ApiListenParam"),
    "MapMark": ("logic/api/mapmark.lua", "ApiMapMark"),
    "MiniCode": ("logic/api/minicode.lua", "ApiMiniCode"),
    "MiniTimer": ("logic/api/minitimer.lua", "ApiMiniTimer"),
    "ObjectLib": ("logic/api/objectlib.lua", "ApiObjectLib"),
    "Player": ("logic/api/player.lua", "ApiPlayer"),
    "PlayerGroup": ("logic/api/playergroup.lua", "ApiPlayerGroup"),
    "Spawnport": ("logic/api/spawnport.lua", "ApiSpawnport"),
    "Task": ("logic/api/task.lua", "ApiTask"),
    "Team": ("logic/api/team.lua", "ApiTeam"),
    "UI": ("logic/api/ui.lua", "ApiUI"),
    "Valuegroup": ("logic/api/valuegroup.lua", "ApiValuegroup"),
    "VarLib2": ("logic/api/variablelib2.lua", "ApiVarLib2"),
    "World": ("logic/api/world.lua", "ApiWorld"),
    "WorldContainer": ("logic/api/worldcontainer.lua", "ApiWorldContainer"),
    # class-based modules outside logic/api
    "ScriptSupportEvent": ("logic/GameVmSupportEvent.lua", "ScriptSupportEvent"),
    "ScriptSupportListenMgr": ("logic/GameVmListenMgr.lua", "ScriptSupportListenMgr"),
    "Trigger": ("logic/trigger/Trigger.lua", "Trigger"),
    "threadpool": ("logic/GameVMThreadpool.lua", None),
}

METHOD_HEAD = re.compile(r"^\t([A-Za-z_][A-Za-z0-9_]*)\s*=\s*function\s*\(([^)]*)\)")
FUNC_HEAD = re.compile(r"^function\s+([A-Za-z_][A-Za-z0-9_]*)\s*\(([^)]*)\)")


def parse_class_methods(text):
    """Split class-defined methods at one-tab function headers."""
    lines = text.splitlines()
    heads = []
    for i, line in enumerate(lines):
        m = METHOD_HEAD.match(line)
        if m:
            heads.append((i, m.group(1), m.group(2), 'method'))
    out = []
    for idx, (i, name, params, kind) in enumerate(heads):
        end = heads[idx + 1][0] if idx + 1 < len(heads) else len(lines)
        body = "\n".join(lines[i:end])
        # trim trailing table close lines
        body = re.sub(r"\n\t?[},]+\s*(class\.Base\))?\s*$", "", body)
        out.append((name, params, body, kind))
    return out


def parse_threadpool(text):
    """threadpool functions are declared as `function threadpool:name(...)` / `threadpool.name(...)`."""
    lines = text.splitlines()
    heads = []
    for i, line in enumerate(lines):
        m = re.match(r"^function\s+threadpool([:.])([A-Za-z_][A-Za-z0-9_]*)\s*\(([^)]*)\)", line)
        if m:
            heads.append((i, m.group(2), m.group(3), m.group(1)))
    out = []
    for idx, (i, name, params, sep) in enumerate(heads):
        end = heads[idx + 1][0] if idx + 1 < len(heads) else len(lines)
        out.append((name, params, "\n".join(lines[i:end]), sep))
    return out


def clean_params(params):
    ps = [p.strip() for p in params.split(',') if p.strip()]
    if ps and ps[0] == 'self':
        ps = ps[1:]
    return ps


def extract_returns(body):
    """Collect top-level return expressions, ignoring nested function bodies roughly."""
    rets = []
    depth = 0
    lines = body.splitlines()
    # simple approach: any line whose stripped form starts with 'return '
    for line in lines:
        s = line.strip()
        if s.startswith('return ') or s == 'return':
            rets.append(s[len('return'):].strip())
    # dedupe preserving order
    seen = set()
    uniq = []
    for r in rets:
        if r not in seen:
            seen.add(r)
            uniq.append(r)
    return uniq


def extract_calls(body):
    natives = re.findall(r"self\.Mini\.([A-Za-z0-9_]+)\.([A-Za-z0-9_]+)", body)
    gm = re.findall(r"GameVM\.([A-Za-z0-9_]+)[:\.]([A-Za-z0-9_]+)", body)
    return {
        "native": ["%s.%s" % (a, b) for a, b in natives],
        "gamevm": ["%s:%s" % (a, b) for a, b in gm],
    }


def load_module(mod):
    rel, cls = MODULE_SOURCES[mod]
    path = os.path.join(SRC_ROOT, rel)
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        text = f.read()
    if mod == "threadpool":
        methods = parse_threadpool(text)
    else:
        methods = parse_class_methods(text)
    results = []
    for name, params, body, kind in methods:
        if name == 'constructor':
            continue
        ps = clean_params(params)
        results.append({
            "name": name,
            "params": ps,
            "returns": extract_returns(body),
            "calls": extract_calls(body),
            "body": body,
            "call": "dot" if (mod == "threadpool" and kind == ".") else "colon",
            "decl": kind,
        })
    return results


def main():
    data = {}
    for mod in MODULE_SOURCES:
        try:
            data[mod] = load_module(mod)
        except Exception as e:
            print("ERROR", mod, e, file=sys.stderr)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gamem_methods.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    total = sum(len(v) for v in data.values())
    print("modules", len(data), "methods", total)
    for mod, ms in sorted(data.items()):
        print("%-24s %4d" % (mod, len(ms)))


if __name__ == '__main__':
    main()
