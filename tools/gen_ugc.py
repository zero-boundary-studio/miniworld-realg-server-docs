# -*- coding: utf-8 -*-
"""Generate the ugc/ tree: official UGC 3.0 docs copied with realG adapter banners."""
import os, re, shutil, json

DOC_ROOT = r"C:\Users\dnlsa\Desktop\迷你世界API大全v1.2"
DETAIL = os.path.join(DOC_ROOT, "更详细的接口使用说明")
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "ugc")
WIKI_TXT = os.path.join(DOC_ROOT, "迷你世界3.0_api_1.54", "迷你世界3.0_api_1.54.txt")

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

# GameVM module counterpart (for the mapping table)
PAGE_GAMEM = {
    "Actor": "Actor", "AreaService": "Area", "Backpack": "Backpack", "Block": "Block",
    "Buff": "Buff", "Chat": "Chat", "CloudSever": "CloudSever", "CustomUI": "Customui",
    "DisplayBoard": "DisPlayBoard", "Game": "Game", "GameRules": "GameRule",
    "Graphics": "Graphics", "Item": "Item", "Monster": "Creature", "ObjectLib": "ObjectLib",
    "Player": "Player", "Task": "Task", "Team": "Team", "World": "World",
    "WorldContainer": "WorldContainer", "Data": "VarLib2", "Array": "Valuegroup",
    "Map": "Valuegroup", "Table": "Valuegroup",
}

CN_NAME = {
    "Actor": "角色", "AreaService": "区域", "Array": "数组变量", "Backpack": "背包",
    "Biome": "生物群系", "Block": "方块", "Buff": "状态/Buff", "Chat": "消息",
    "ClientPositive": "客户端正向接口", "CloudSever": "云服", "CustomUI": "自定义界面",
    "Data": "变量数据", "DisplayBoard": "显示板", "Game": "游戏", "GameEffect": "游戏特效",
    "GameObjectService": "游戏对象", "GameRules": "游戏规则", "Graphics": "图文信息",
    "Item": "道具", "Listen": "事件监听", "Log": "日志", "Map": "KV表变量",
    "Mod": "资源", "Monster": "生物", "ObjectLib": "对象库", "OfficeUtils": "Office工具",
    "Planet": "星球", "Player": "玩家", "Status": "状态", "Table": "二维表变量",
    "Task": "任务", "Team": "队伍", "Timeline": "剧情动画", "Timer": "计时器",
    "World": "世界", "WorldContainer": "容器",
}


def ensure(dirpath):
    os.makedirs(dirpath, exist_ok=True)


def banner(page, original):
    realg = PAGE_TO_REALG.get(page, "ServiceEnv." + page)
    prefix = None
    m = re.search(r"\*\*调用前缀\*\*：`([^`]+)`", original)
    if m:
        prefix = m.group(1)
    if not prefix:
        # fall back to first signature e.g. `Actor:GetPosition`
        m = re.search(r"`([A-Za-z0-9_]+):[A-Za-z0-9_]+\(", original)
        if m:
            prefix = m.group(1)
    old = (prefix + ":") if prefix else "模块:"
    lines = [
        "> **realG 环境调用方式**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。",
        "> 在 realG 中，请把调用前缀 `%s` 替换为 `%s:`（推荐，带框架包装与限频/日志）；也可用未包装的 `%s:`。" % (old, realg, realg.replace("ServiceEnv.", "Service.", 1)),
        "> 方法签名末尾的参数列表、返回值、说明与示例均保持官方 UGC 环境写法，参数语义不变。",
        "",
        "---",
        "",
    ]
    return "\n".join(lines)


def simple_banner(note):
    return "\n".join([
        "> **说明**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。",
        "> " + note,
        "",
        "---",
        "",
    ])


def copy_module_pages():
    moddir = os.path.join(OUT, "modules")
    ensure(moddir)
    rows = []
    for fn in sorted(os.listdir(DETAIL)):
        if not fn.endswith(".md"):
            continue
        page = fn[:-3]
        with open(os.path.join(DETAIL, fn), encoding="utf-8", errors="replace") as f:
            txt = f.read()
        title = next((l[2:].strip() for l in txt.splitlines() if l.startswith("# ")), page)
        lines_txt = txt.splitlines()
        h1 = lines_txt[0] if lines_txt and lines_txt[0].startswith("# ") else ""
        body = "\n".join(lines_txt[1:]) if h1 else txt
        out = (h1 + "\n\n" if h1 else "") + banner(page, txt) + "\n" + body
        with open(os.path.join(moddir, fn), "w", encoding="utf-8") as f:
            f.write(out)
        pm = re.search(r"\*\*调用前缀\*\*：`([^`]+)`", txt)
        prefix = pm.group(1) if pm else page
        rows.append((page, title, PAGE_TO_REALG.get(page, "ServiceEnv." + page), cnt_methods(txt), prefix))
    return rows


def cnt_methods(txt):
    m = re.search(r"本类共提取 \*\*(\d+)\*\* 个公开方法", txt)
    return int(m.group(1)) if m else ""


def wiki_labels(line):
    labels = {
        "参数及类型：": "**参数及类型：**",
        "返回值及类型：": "**返回值及类型：**",
        "该方法的主要作用：": "**该方法的主要作用：**",
        "具体使用案例如下：": "**具体使用案例如下：**",
        "属性配置举例：": "**属性配置举例：**",
        "用法配置举例：": "**用法配置举例：**",
        "具体函数名及描述如下:": "具体函数名及描述如下：",
        "组件上的API函数名及描述如下:": "组件上的 API 函数名及描述如下：",
        "组件属性的类型及说明如下：": "组件属性的类型及说明如下：",
    }
    s = line.strip()
    for k, v in labels.items():
        if not v:
            continue
        if s.startswith(k):
            return v + s[len(k):]
    return None


def convert_wiki(lines, heading_re):
    out = []
    i = 0
    pending_table = False
    while i < len(lines):
        line = lines[i]
        s = line.strip()
        if s == "lua":
            code = []
            i += 1
            while i < len(lines):
                l = lines[i]
                s2 = l.strip()
                if s2.startswith(("参数及类型：", "返回值及类型：", "该方法的主要作用：", "具体使用案例如下：",
                                  "属性配置举例：", "用法配置举例：", "Last updated:", "Pager",
                                  "Previous page", "Next page")):
                    break
                if heading_re.match(s2) or s2 == "lua" or s2.startswith("序号\t"):
                    break
                code.append(l)
                i += 1
            while code and code[-1].strip() == "":
                code.pop()
            # strip common indentation
            nonblank = [c for c in code if c.strip()]
            m = min((len(c) - len(c.lstrip(" \t")) for c in nonblank), default=0)
            code = [c[m:] if c.strip() else "" for c in code]
            if out and out[-1].strip() != "":
                out.append("")
            out.append("```lua")
            out.extend(code)
            out.append("```")
            out.append("")
            pending_table = False
            continue
        if "\t" in line and s:
            cells = [c.strip() for c in line.split("\t")]
            out.append("| " + " | ".join(cells) + " |")
            if cells and (cells[0] == "序号" or cells[0] == "名称"):
                out.append("| " + " | ".join(["---"] * len(cells)) + " |")
            i += 1
            continue
        lab = wiki_labels(line)
        if lab:
            out.append(lab)
            i += 1
            continue
        if not line.startswith((" ", "\t")) and heading_re.match(s):
            if out and out[-1].strip() != "":
                out.append("")
            out.append("## " + s)
            out.append("")
            i += 1
            continue
        out.append(line)
        i += 1
    # collapse >2 blank lines
    res = []
    blank = 0
    for l in out:
        if l.strip() == "":
            blank += 1
            if blank <= 2:
                res.append("")
        else:
            blank = 0
            res.append(l)
    return "\n".join(res).strip() + "\n"


def main():
    ensure(OUT)
    rows = copy_module_pages()

    wiki = open(WIKI_TXT, encoding="utf-8", errors="replace").read().splitlines()

    def section(start, end):
        return wiki[start - 1:end]

    # Global functions (1-based 13344..13431)
    gf = section(13344, 13431)
    heading = re.compile(r"^(json\.decode|json\.encode|GetWorld|print|printError|Class|Instance|GetInst)$")
    md = "# 全局函数（UGC 环境原文）\n\n" + simple_banner("在 realG 中这些全局函数大多**不存在**（例如 `json`、`GetWorld`、`printError` 均为 nil）；对应替代方式见 `realg/global-functions.md`。") + "\n" + convert_wiki(gf, heading) + "\n"
    open(os.path.join(OUT, "global-functions.md"), "w", encoding="utf-8").write(md)

    # Component functions (869..1482 - exclude "Previous page"/"Next page" header lines)
    cf = section(869, 1482)
    # find summary names from table
    names = set()
    for l in cf:
        if "\t" in l:
            cells = [c.strip() for c in l.split("\t")]
            if len(cells) >= 2 and re.match(r"^[A-Za-z_][A-Za-z0-9_]*", cells[1]):
                names.add(re.sub(r"\(.*\)$", "", cells[1]))
    heading = re.compile(r"^(" + "|".join(re.escape(n) for n in sorted(names, key=len, reverse=True)) + ")$") if names else re.compile(r"^$")
    md = "# 组件函数（UGC 环境原文）\n\n" + simple_banner("这些函数是 UGC 组件脚本（`local Script = {} ... return Script`）里 `self:` 的方法；realG 中直接操作组件/对象时通常改用 `ServiceEnv.*` 或引擎对象方法。") + "\n" + convert_wiki(cf, heading) + "\n"
    open(os.path.join(OUT, "component-functions.md"), "w", encoding="utf-8").write(md)

    # Component properties (1488..1693). The wiki page mixes tab-indented code with
    # tables, so keep the raw section as a .txt and generate a clean Markdown index.
    cp = section(1488, 1693)
    open(os.path.join(OUT, "component-properties-wiki.txt"), "w", encoding="utf-8").write("\n".join(cp) + "\n")
    types = []
    for l in cp:
        m = re.match(r"^\s+(Mini\.[A-Za-z_][A-Za-z0-9_.]*)\s+--\s*(.*)$", l)
        if m:
            types.append((m.group(1), m.group(2).strip()))
    md = ["# 组件属性（UGC 环境原文摘要）", "",
          "> 本页对应 3.0 Wiki《组件属性》：UGC 组件脚本 `propertys` 声明可用的 `Mini.*` 属性类型。",
          "> realG 中一般通过 `ServiceEnv.*` / `GameVM.*` 操作对象，不涉及组件 `propertys` 声明；组件脚本写法见 `component-propertys-guide.md`。",
          "", "## 属性类型一览", "", "| 类型 | 说明 |", "| --- | --- |"]
    for t, d in types:
        md.append("| `%s` | %s |" % (t, d))
    md += ["", "完整原文（含每种类型的参数与配置举例）见 [`component-properties-wiki.txt`](component-properties-wiki.txt)。", ""]
    open(os.path.join(OUT, "component-properties.md"), "w", encoding="utf-8").write("\n".join(md))

    # Event pages (wiki sections) parsed into a clean list + parameter tables, raw text kept.
    def parse_event_section(sec):
        rows = []  # (category, event, desc)
        cat = ""
        for line in sec:
            m = re.match(r"^(\d+)\t((?:TriggerEvent|ObjectEvent)\.[A-Za-z0-9_]+)\t(.*)$", line)
            if m:
                rows.append((cat, m.group(2), m.group(3).strip()))
                continue
            s = line.strip()
            if s and "\t" not in line and not s.startswith(("序号", "事件名", "事件传参", "参数名")):
                # Avoid treating detail titles as categories after summary; harmless for grouping.
                cat = s
        details = []
        for i, line in enumerate(sec):
            if not line.startswith("事件名："):
                continue
            ev = line.split("：", 1)[1].strip()
            j = i - 1
            while j >= 0 and not sec[j].strip():
                j -= 1
            title = sec[j].strip() if j >= 0 else ""
            if title.startswith(("事件传参", "参数名", "序号")):
                title = ""
            params = []
            k = i + 1
            while k < len(sec):
                if sec[k].startswith("事件名："):
                    break
                if sec[k].strip() == "参数名\t说明":
                    k += 1
                    while k < len(sec) and "\t" in sec[k] and sec[k].strip():
                        cells = sec[k].split("\t")
                        if len(cells) >= 2:
                            params.append((cells[0].strip(), cells[1].strip()))
                        k += 1
                    break
                if sec[k].strip() and not sec[k].startswith(("事件传参", "参数名")):
                    # Unexpected content before params; stop scanning this event.
                    break
                k += 1
            details.append((ev, title, params))
        return rows, details

    for start, end, fname, title, note, event_kind in [
        (1699, 3477, "events-trigger.md", "触发器事件管理（UGC 环境原文）",
         "UGC 组件脚本通过 `self:AddTriggerEvent(TriggerEvent.XXX, handler)` 监听；realG 中的等价入口见 `realg/events.md`（`GameVM.ScriptSupportEvent:registerEvent`）。", "TriggerEvent"),
        (3483, 4255, "events-component.md", "组件事件管理（UGC 环境原文）",
         "UGC 组件脚本通过 `self:AddEvent(ObjectEvent.XXX, handler)` 监听对象事件；realG 中的等价入口见 `realg/events.md`。", "ObjectEvent"),
    ]:
        sec = section(start, end)
        open(os.path.join(OUT, fname.replace(".md", ".txt")), "w", encoding="utf-8").write("\n".join(sec) + "\n")
        ev_rows, details = parse_event_section(sec)
        md = ["# " + title, "", simple_banner(note), "",
              "> 完整原文（含 CurEventParam 字段说明、过滤示例与触发脚本示例）见 [`%s`](%s)。" % (fname.replace(".md", ".txt"), fname.replace(".md", ".txt")), ""]
        md += ["## 事件列表", ""]
        cats = []
        for c, e, d in ev_rows:
            if c not in cats:
                cats.append(c)
        for c in cats:
            rows_c = [r for r in ev_rows if r[0] == c]
            if not rows_c:
                continue
            md += ["### " + (c or "未分类"), "", "| 序号 | 事件 | 说明 |", "| --- | --- | --- |"]
            idx = 0
            for c2, e, d in rows_c:
                md.append("| %d | `%s` | %s |" % (idx, e, d))
                idx += 1
            md.append("")
        md += ["## 事件参数详情", "", "| 事件 | 说明 | 参数 |", "| --- | --- | --- |"]
        seen = set()
        for ev, t, params in details:
            if ev in seen:
                continue
            seen.add(ev)
            p = "; ".join("%s: %s" % (a, b) for a, b in params) if params else "无"
            p = p.replace("|", "\\|")
            t = t.replace("|", "\\|")
            md.append("| `%s` | %s | %s |" % (ev, t, p))
        md.append("")
        open(os.path.join(OUT, fname), "w", encoding="utf-8").write("\n".join(md) + "\n")

    # Trigger-script interaction: keep the raw text, add a small Markdown pointer page.
    sec = section(14642, 14780)
    open(os.path.join(OUT, "trigger-script-interaction.txt"), "w", encoding="utf-8").write("\n".join(sec) + "\n")
    md = "# 触发器脚本交互（UGC 环境原文）\n\n" + simple_banner("触发器与脚本之间通过广播/自定义事件互通的官方说明。") + "\n完整原文见 [`trigger-script-interaction.txt`](trigger-script-interaction.txt)。\n"
    open(os.path.join(OUT, "trigger-script-interaction.md"), "w", encoding="utf-8").write(md)

    # Copy guides / enum / hidden functions / quick reference / raw wiki
    copies = [
        (os.path.join(DOC_ROOT, "进阶指南", "组件生命周期.md"), "component-lifecycle.md"),
        (os.path.join(DOC_ROOT, "进阶指南", "组件propertys填写指南.md"), "component-propertys-guide.md"),
        (os.path.join(DOC_ROOT, "进阶指南", "接口的枚举参考.md"), "enums.md"),
        (os.path.join(DOC_ROOT, "进阶指南", "隐藏函数&隐藏接口.md"), "hidden-functions.md"),
        (os.path.join(DOC_ROOT, "迷你世界API全集.txt"), "api-quick-reference.txt"),
        (WIKI_TXT, "official-wiki-3.0.txt"),
    ]
    for src, dst in copies:
        if os.path.exists(src):
            shutil.copyfile(src, os.path.join(OUT, dst))
            print("copied", dst)
        else:
            print("MISSING", src)
    # Add a small note for official pages whose cross-links point outside this package.
    for dst in ("enums.md", "component-propertys-guide.md"):
        p = os.path.join(OUT, dst)
        if os.path.exists(p):
            txt = open(p, encoding="utf-8", errors="replace").read()
            note = ("> **链接说明**：本页为官方原文照搬。文中指向 `component_*.md`、`trigger/*.md`、`services/*.md`、"
                    "`componentattr.md` 等的链接，是官方 Wiki 的组件/服务/属性页面；本资料包未包含这些文件（服务模块页面在 `modules/` 下）。\n\n")
            open(p, "w", encoding="utf-8").write(note + txt)

    # README
    lines = []
    lines.append("# UGC API（3.0，服务端/主机端）——官方文档照搬\n")
    lines.append("本目录收集《迷你世界API大全 v1.2》中 **UGC 3.0 环境**的官方接口文档，供 realG 环境对照使用：服务模块页（`modules/*.md`）逐字照搬；事件页提供结构化摘要并保留原文 `.txt`；其余页面保留官方原文或由官方 Wiki 文本转换而来。\n")
    lines.append("> ⚠️ API大全 描述的是 **UGC 环境**（`miniworld_lua_exec` 的 `default`，即 `Actor`/`Player`/`World` 直接可用的沙箱环境）。realG 环境不是这个环境；realG 中请使用本目录各页顶部横幅标注的 `ServiceEnv.*` 路径。\n")
    lines.append("## realG 中的调用前缀\n")
    lines.append("| UGC 环境写法 | realG 推荐写法（带包装） | realG 原始服务表 | 本目录页面 |")
    lines.append("| --- | --- | --- | --- |")
    for page, title, realg, cnt, prefix in rows:
        raw = realg.replace("ServiceEnv.", "Service.", 1)
        lines.append("| `%s:` | `%s:` | `%s:` | [%s](modules/%s.md) |" % (prefix, realg, raw, title, page))
    lines.append("")
    lines.append("`Array` / `Map` / `Table` 在 UGC 环境中通过 `Data.Array` / `Data.Map` / `Data.Table` 访问；realG 中为 `ServiceEnv.Data.Array` 等。")
    lines.append("")
    lines.append("## 收录的官方文档\n")
    lines.append("- `modules/*.md` — 36 个服务模块的《更详细的接口使用说明》原文（每页顶部加了 realG 调用横幅）。")
    lines.append("- `global-functions.md` — 3.0 Wiki《全局函数》原文。")
    lines.append("- `component-functions.md` — 3.0 Wiki《组件函数》原文。")
    lines.append("- `component-properties.md` — 3.0 Wiki《组件属性》摘要；完整原文见 `component-properties-wiki.txt`。")
    lines.append("- `events-trigger.md` — 触发器事件管理（事件名、参数与过滤）结构化摘要；原文在 `events-trigger.txt`。")
    lines.append("- `events-component.md` — 组件事件管理（`ObjectEvent` 事件与过滤）结构化摘要；原文在 `events-component.txt`。")
    lines.append("- `trigger-script-interaction.md` — 触发器脚本交互（广播消息/自定义事件）说明页；原文在 `trigger-script-interaction.txt`。")
    lines.append("- `component-lifecycle.md` — 组件生命周期（12 个回调）官方指南。")
    lines.append("- `component-propertys-guide.md` — 组件 `propertys` 属性声明填写指南。")
    lines.append("- `enums.md` — 枚举参考（200 个枚举 / 2534 个常量，含中文说明）。")
    lines.append("- `hidden-functions.md` — 隐藏函数与隐藏接口。")
    lines.append("- `api-quick-reference.txt` — 《迷你世界API全集》原文（897 个脚本可调用接口速查，含组件模块）。")
    lines.append("- `official-wiki-3.0.txt` — 3.0 Wiki 全文原文（1.55 版），作为兜底参考。")
    lines.append("")
    lines.append("## 说明\n")
    lines.append("- 官方页面中带 🔒 / 🚫 / 🔐 / ⏱ 的标记表示 API 可用性或调用限制，含义见每页开头的说明；realG 中 `ServiceEnv.*` 仍受相同框架限制，`Service.*` 是未包装的原始服务实现，可能绕过部分限制但更危险。")
    lines.append("- 官方页面里的“主机端/客户端/客户端数据”标注是方法执行端说明；realG 服务端脚本应优先使用主机端方法。")
    lines.append("- 与 GameVM 的对应关系见 `realg/GameVM/README.md` 的模块索引。")
    open(os.path.join(OUT, "README.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("ugc pages", len(rows))


if __name__ == "__main__":
    main()
