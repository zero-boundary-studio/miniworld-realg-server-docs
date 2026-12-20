# -*- coding: utf-8 -*-
"""Generate realg/GameVM/*.md from the parsed GameVM methods + GameVMConfig + official UGC docs."""
import os, re, json, sys, collections

HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.dirname(HERE)
OUT = os.path.join(DOCS, "realg", "GameVM")

gamem = json.load(open(os.path.join(HERE, "gamem_methods.json"), encoding="utf-8"))
config = json.load(open(os.path.join(HERE, "gamem_config.json"), encoding="utf-8"))
official = json.load(open(os.path.join(HERE, "official_methods.json"), encoding="utf-8"))
gamerule_props = json.load(open(os.path.join(HERE, "gamerule_props.json"), encoding="utf-8"))

NS2SEC = {
    "actor": "actor", "player": "player", "mob": "mob", "world": "world", "block": "block",
    "item": "item", "team": "team", "chat": "chat", "ui": "ui", "mapmark": "mapmark",
    "gameeventque": "gameeventque", "worldcontainer": "worldcontainer", "backpack": "backpack",
    "spawnport": "spawnport", "area": "area", "objlib": "objlib", "account": "account",
    "debug": "debug", "buff": "buff", "graphics": "graphics", "listenparam": "listenParam",
    "valuegroup": "valuegroup", "customui": "Customui", "displayboard": "DisPlayBoard",
    "minicode": "minicode", "cloudsever": "CloudSever", "gamerule": "gamerule", "game": "game",
    "creaturegroup2": "creaturegroup2", "playergroup2": "playergroup2",
    "minitimer2": "minitimer2", "varlib2": "varlib2",
}
# case-insensitive native namespace lookup
NS2SEC_L = {k.lower(): v for k, v in NS2SEC.items()}

MOD_CFG_SECTION = {
    "Actor": "actor", "Area": "area", "Backpack": "backpack", "Block": "block", "Buff": "buff",
    "Chat": "chat", "CloudSever": "CloudSever", "Creature": "mob", "CreatureGroup": "creaturegroup2",
    "Customui": "Customui", "Debug": "debug", "DisPlayBoard": "DisPlayBoard", "Game": "game",
    "GameEventQue": "gameeventque", "GameRule": "gamerule", "Graphics": "graphics", "Item": "item",
    "ListenParam": "listenParam", "MapMark": "mapmark", "MiniCode": "minicode", "MiniTimer": "minitimer2",
    "ObjectLib": "objlib", "Player": "player", "PlayerGroup": "playergroup2", "Spawnport": "spawnport",
    "Task": "task", "Team": "team", "Trigger": "trigger", "UI": "ui", "Valuegroup": "valuegroup",
    "VarLib2": "varlib2", "World": "world", "WorldContainer": "worldcontainer",
}

MOD_PAGE = {
    "Actor": "Actor", "Area": "AreaService", "Backpack": "Backpack", "Block": "Block",
    "Buff": "Buff", "Chat": "Chat", "CloudSever": "CloudSever", "Creature": "Monster",
    "CreatureGroup": None, "Customui": "CustomUI", "Debug": None, "DisPlayBoard": "DisplayBoard",
    "Dynamic": None, "Game": "Game", "GameEventQue": None, "GameRule": "GameRules",
    "Graphics": "Graphics", "Item": "Item", "ListenParam": "Listen", "MapMark": None,
    "MiniCode": None, "MiniTimer": "Timer", "ObjectLib": "ObjectLib", "Player": "Player",
    "PlayerGroup": None, "ScriptSupportEvent": None, "ScriptSupportListenMgr": None,
    "Spawnport": None, "Task": "Task", "Team": "Team", "Trigger": None, "UI": "CustomUI",
    "Valuegroup": None, "VarLib2": "Data", "World": "World", "WorldContainer": "WorldContainer",
    "threadpool": None,
}

MOD_META = {
    "Actor": ("角色", "角色（玩家/生物）的位置、属性、动作、战斗、外观、声音等。", "Actor"),
    "Area": ("区域", "矩形/圆形/球形区域创建与区域内对象查询。", "AreaService"),
    "Backpack": ("背包", "玩家背包与快捷栏道具的读取、增删、附魔等操作。", "Backpack"),
    "Block": ("方块", "方块读写、方块数据/状态、功能方块开关、方块事件监听。", "Block"),
    "Buff": ("状态", "目标 Buff 的添加、移除、查询与剩余时间。", "Buff"),
    "Chat": ("消息", "发送聊天频道/系统消息。", "Chat"),
    "CloudSever": ("云服", "云服变量、排行榜、订单、跨服/跨房间传送与房间信息。", "CloudSever"),
    "Creature": ("生物", "生物属性、AI、驯服、骑乘、掉落等触发器层接口。", "Monster"),
    "CreatureGroup": ("生物组", "生物分组的创建、增删、遍历。", ""),
    "Customui": ("自定义UI", "自定义 UI 控件的创建、显示、位置/尺寸/动画与交互。", "CustomUI"),
    "Debug": ("调试", "触发器 VM 断点调试。", ""),
    "DisPlayBoard": ("显示板", "显示板的创建/更新/读取。", "DisplayBoard"),
    "Dynamic": ("动态接口", "按名称动态调用 API（`dynamic.apiCall`）。", ""),
    "Game": ("游戏", "游戏流程、脚本变量、全局效果、消息框。", "Game"),
    "GameEventQue": ("游戏事件队列", "向游戏事件队列发送/处理事件。", ""),
    "GameRule": ("游戏规则", "游戏规则值的读取/设置，以及 43 个规则属性。", "GameRules"),
    "Graphics": ("图形特效", "粒子、悬浮文字、进度条、箭头、连线、面、天空盒等图形特效。", "Graphics"),
    "Item": ("道具", "道具名称/图标等查询与放置相关操作。", "Item"),
    "ListenParam": ("监听参数", "触发器监听参数相关查询。", "Listen"),
    "MapMark": ("地图标记", "小地图标记、圆形/方形/线段/点标记。", ""),
    "MiniCode": ("迷你代码", "MiniCode 运行时相关操作。", ""),
    "MiniTimer": ("计时器", "触发器计时器的创建、启停、剩余时间。", "Timer"),
    "ObjectLib": ("对象库", "对象库/对象组库的查询与管理。", "ObjectLib"),
    "Player": ("玩家", "玩家属性、背包、界面、权限、房间与游戏结算（104 个方法）。", "Player"),
    "PlayerGroup": ("玩家组", "玩家分组的创建、增删、遍历。", ""),
    "ScriptSupportEvent": ("事件支持", "realG 触发器事件系统的注册、监听、分发与自定义事件。", ""),
    "ScriptSupportListenMgr": ("监听管理", "UI/变量监听与主机-客户端数据同步（触发器 VM）。", ""),
    "Spawnport": ("出生点/传送点", "出生点、传送点的设置与查询。", ""),
    "Task": ("任务", "任务注册/反注册、任务回调与 Python 任务桥。", "Task"),
    "Team": ("队伍", "队伍创建、成员、胜负与队伍属性。", "Team"),
    "Trigger": ("触发器运行时", "触发器执行环境：等待、中断、触发器函数/实例管理。", ""),
    "UI": ("界面", "内置界面/自定义界面的打开、关闭、控件操作。", "CustomUI"),
    "Valuegroup": ("值组", "值组变量（任意组/私有组）的增删改查。", ""),
    "VarLib2": ("变量库", "变量库的读取/设置/监听。", "Data"),
    "World": ("世界", "世界时间/天气/重力/音效/粒子/实体生成/区块加载/天空盒。", "World"),
    "WorldContainer": ("容器", "箱子等世界容器的道具读写与容量。", "WorldContainer"),
    "threadpool": ("线程池", "触发器 VM 的协程/异步线程池：work、wait、timer、delay、tick 等。", ""),
}

SPECIAL_NOTE = {
    "GameRule": "该模块除 `get`/`set` 方法外，还提供 43 个**规则属性**（`GameVM.GameRule.CurTime` 等），属性直接读写，详见本页「属性」一节。",
    "Trigger": "`GameVM.Trigger` 是触发器运行时对象，除方法外还有大量触发器子对象字段（`Trigger.Timer`、`Trigger.World` 等）。",
    "ScriptSupportEvent": "事件注册请优先使用 `GameVM.ScriptSupportEvent:registerEvent(eventname, func)`；事件名见 `Utils/TriggerEvent` 枚举（realG 全局 `TriggerEvent`）。",
    "ScriptSupportListenMgr": "监听管理主要用于 UI 事件/变量监听和主机-客户端数据同步，普通事件请用 `GameVM.ScriptSupportEvent`。",
    "threadpool": "`threadpool` 的方法分 `:`（实例方法，需要 self）和 `.`（静态方法，无 self）两种调用形式。",
    "GameRule2": "",
}

MANUAL_DESC = {
    # --- ScriptSupportEvent ---
    ("ScriptSupportEvent", "registerEvent"): "注册触发器事件监听：把 func 加入 eventname 的监听表，返回事件函数 ID（由 addEvent 返回）；回调参数为事件参数 table",
    ("ScriptSupportEvent", "unregEvent"): "按事件函数 ID 移除已注册的事件监听（eventname + registerEvent/addEvent 返回的 funcid）",
    ("ScriptSupportEvent", "removeEvent"): "按事件名与函数 ID 移除事件监听，与 unregEvent 等价",
    ("ScriptSupportEvent", "removeEventByMsg"): "移除某个事件名下的全部监听",
    ("ScriptSupportEvent", "removeAllEvent"): "清空全部事件监听",
    ("ScriptSupportEvent", "unregAllEvent"): "清空全部事件监听（注销所有事件）",
    ("ScriptSupportEvent", "addEvent"): "把事件处理数据加入监听表并返回 funcid；eventdata 通常为 {callback=function(param) ... end, ...}",
    ("ScriptSupportEvent", "triggerEvent"): "派发一个事件：按 eventname 找到监听表，构造事件参数 table 并依次调用回调；参数定义先经 SSTParseParam 转换",
    ("ScriptSupportEvent", "triggerCustomEvent"): "派发自定义事件，触发通过 addCustomEventFunc 注册的回调",
    ("ScriptSupportEvent", "addCustomEventFunc"): "注册自定义事件回调（eventname 为事件名，func 为回调）",
    ("ScriptSupportEvent", "removeCustomEventFunc"): "移除自定义事件回调（按事件名/消息 ID 与函数）",
    ("ScriptSupportEvent", "addAICustomEventFunc"): "注册 AI 自定义事件回调",
    ("ScriptSupportEvent", "addBoardCustomEventFunc"): "注册显示板自定义事件回调",
    ("ScriptSupportEvent", "addDynamicEvent"): "注册动态事件（持续触发），事件数据格式同 addEvent",
    ("ScriptSupportEvent", "addDynamicEventOnce"): "注册一次性动态事件",
    ("ScriptSupportEvent", "addCompentMergeEvent"): "注册组件合并事件",
    ("ScriptSupportEvent", "regDynamicEventOnce"): "注册一次性动态事件（registerEvent 变体）",
    ("ScriptSupportEvent", "clearCustomEventFuncList"): "清空指定自定义事件名的回调列表",
    ("ScriptSupportEvent", "clearAllCustomEventFuncList"): "清空全部自定义事件回调",
    ("ScriptSupportEvent", "getCustomEventFuncList"): "获取指定自定义事件名的回调列表",
    ("ScriptSupportEvent", "IsCustomEvent"): "判断事件名是否为自定义事件",
    ("ScriptSupportEvent", "listenEvent"): "监听并分发消息到事件回调表，构造 CurEventParam 并逐个调用回调",
    ("ScriptSupportEvent", "listenEventList"): "返回当前监听的事件列表",
    ("ScriptSupportEvent", "registerEvent_Block"): "按方块条件注册事件：conditions 可为方块 ID 或递归数组，仅当事件参数 blockid 命中时调用 func",
    ("ScriptSupportEvent", "registerEvent_NoError"): "注册事件但不做错误提示（内部变体）",
    ("ScriptSupportEvent", "registerEvent_NoSSMod"): "注册事件且不附加当前模组过滤参数（内部变体，用于系统级监听）",
    ("ScriptSupportEvent", "register"): "按 eventdata 一次性注册一组常用事件（Game.Load/Game.Start/Player.Die/Block.Add 等）",
    ("ScriptSupportEvent", "transEventParam"): "把事件参数转换为回调可用的格式",
    ("ScriptSupportEvent", "WaitNotifyClient"): "等待/通知客户端同步某类事件（UI 同步用）",
    # --- Trigger ---
    ("Trigger", "wait"): "在当前触发器协程中等待指定秒数（内部转 GameVM.threadpool:wait），返回 true",
    ("Trigger", "stop"): "停止当前触发器执行（中断当前触发器协程并清理运行态）",
    ("Trigger", "getTriggerFunc"): "按触发器 ID（经 spliceModpacketID 处理）获取触发器函数",
    ("Trigger", "setTriggerFunc"): "设置触发器 ID 对应的函数",
    ("Trigger", "getTriggerActive"): "获取触发器是否处于激活状态",
    ("Trigger", "setTriggerActive"): "设置触发器激活开关",
    ("Trigger", "newTriggerInsID"): "分配新的触发器实例 ID",
    ("Trigger", "delTriggerInsID"): "删除指定触发器实例 ID",
    ("Trigger", "checkTriggerInsID"): "检查触发器实例 ID 是否存在/有效",
    ("Trigger", "clearTriggerInsID"): "清空全部触发器实例 ID",
    ("Trigger", "spliceModpacketID"): "把模组触发器 ID 拼接/转换为当前运行时 ID",
    ("Trigger", "exeTrigger"): "执行指定触发器（需要启用标记、参数数据和日志索引）",
    ("Trigger", "exeTriggerTimes"): "按起止值批量执行触发器",
    ("Trigger", "defaultMethod"): "触发器默认执行入口（触发器调度器调用）",
    ("Trigger", "getApiList"): "返回触发器子对象映射表（apiKey -> 类名）",
    ("Trigger", "getLastCreateEffectId"): "获取最近一次创建的特效 ID",
    ("Trigger", "setLastCreateEffectId"): "记录最近一次创建的特效 ID",
    ("Trigger", "getLastCreateItemId"): "获取最近一次创建的道具 ID",
    ("Trigger", "setLastCreateItemId"): "记录最近一次创建的道具 ID",
    ("Trigger", "getLastCreateBlockId"): "获取最近一次创建的方块 ID",
    ("Trigger", "setLastCreateBlockId"): "记录最近一次创建的方块 ID",
    ("Trigger", "getLastCreateCreatureId"): "获取最近一次创建的生物类型 ID",
    ("Trigger", "setLastCreateCreatureId"): "记录最近一次创建的生物类型 ID",
    ("Trigger", "getLastCreateCreatureObjId"): "获取最近一次创建的生物对象 ID",
    ("Trigger", "setLastCreateCreatureObjId"): "记录最近一次创建的生物对象 ID",
    ("Trigger", "PrintTag"): "按标签打印调试信息（触发器日志）",
    # --- threadpool ---
    ("threadpool", "work"): "在空闲线程/协程上执行函数 f，返回函数结果；内部用 pcall 捕获错误，无空闲线程时自动扩容",
    ("threadpool", "workCmp"): "绑定组件上下文 cmp 在线程池执行函数 f",
    ("threadpool", "wait"): "让当前协程等待：event 可为事件名或数字秒数，time 为等待秒数，frame_func 可传逐帧回调或 {tick=,update=}；必须在 work 创建的线程中调用，否则返回 ErrorCode.NOT_IN_THREAD",
    ("threadpool", "timer"): "创建计时器：duration 总时长、interval 间隔、tick_func 每间隔回调、finish_func 结束回调",
    ("threadpool", "delay"): "延迟 timeout 秒后执行 func",
    ("threadpool", "tick"): "在后续 tick 执行 func",
    ("threadpool", "notify"): "唤醒指定事件上等待的协程",
    ("threadpool", "waitting"): "判断是否有协程正在等待指定事件",
    ("threadpool", "exit"): "退出线程池并清理所有线程",
    ("threadpool", "init"): "初始化线程池（线程数量 num，帧间隔 msec）",
    ("threadpool", "setfixTime"): "设置固定帧时间 msec",
    ("threadpool", "free_count"): "返回当前空闲线程数量",
    ("threadpool", "count"): "返回线程总数",
    ("threadpool", "add_thread"): "增加 num 个线程",
    ("threadpool", "get_thread"): "按线程 ID 获取线程对象",
    ("threadpool", "del_thread"): "删除 num 个线程",
    ("threadpool", "pop_thread"): "弹出一个空闲线程",
    ("threadpool", "setenableoutprint"): "设置是否把调试输出打印到日志",
    ("threadpool", "dbg"): "打印线程池调试信息",
    ("threadpool", "check_timeout"): "检查超时线程并回收",
    ("threadpool", "exitByTag"): "按标签终止线程",
    ("threadpool", "now"): "返回当前线程池时间（毫秒）",
    ("threadpool", "sec"): "返回当前线程池时间（秒）",
    ("threadpool", "msec"): "返回当前线程池时间（毫秒）",
    ("threadpool", "ctx"): "返回当前线程的上下文表",
    # --- Task ---
    ("Task", "reg"): "注册任务：taskname 任务名、callback Lua 回调、tasktype 类型（TASK_TYPE.LUA/PY）、count 次数（默认 -1 不限）；返回 ErrorCode",
    ("Task", "unreg"): "按任务 ID 反注册任务",
    ("Task", "regOnce"): "注册只执行一次的任务",
    ("Task", "regPython"): "注册 Python 任务（通过 scriptsupport.send_task2python 回调）",
    ("Task", "regPythonOnce"): "注册只执行一次的 Python 任务",
    ("Task", "send"): "触发/通知指定任务名（当前实现为空）",
    ("Task", "receive"): "派发指定任务名的全部已注册回调，返回值取最后一个回调的结果；次数用尽的任务会被反注册",
    ("Task", "receiveAndClear"): "派发指定任务名的回调并清空该任务名下的回调",
    ("Task", "registerEvent"): "把指定事件绑定到任务名：事件触发时调用 GameVM.Task:receive(taskname, param)",
    ("Task", "newTaskID"): "递增并返回新的任务 ID",
    ("Task", "makeCallback"): "把回调包装成 pcall 安全函数",
    ("Task", "makePyCallback"): "把 Python 任务回调包装成 JSON 发送函数",
    ("Task", "createTaskName"): "生成 AutoTask_<n> 形式的任务名，返回 ErrorCode.OK 与任务名",
    # --- ScriptSupportListenMgr ---
    ("ScriptSupportListenMgr", "addScriptListen"): "注册脚本监听：objid 监听 ID、reffunc 引用函数/标识、funcs 为函数或函数表、param 为附带参数；监听管理器按周期比较 CurVal 并回调",
    ("ScriptSupportListenMgr", "removeListenObjs"): "按 '|' 分隔的 ID 字符串移除监听",
    ("ScriptSupportListenMgr", "removeAllListenObjs"): "清空全部脚本监听",
    ("ScriptSupportListenMgr", "Tick"): "监听管理器每 tick 驱动，按间隔检查并触发回调",
    ("ScriptSupportListenMgr", "setGraphicsCheckFinshFunc"): "设置图形参数检查完成回调",
    ("ScriptSupportListenMgr", "ClearnAllLIsten"): "清空全部监听（objid 参数当前未使用）",
    ("ScriptSupportListenMgr", "OnSaveCloudVarlib"): "玩家离开前保存云变量运行数据（内部）",
    ("ScriptSupportListenMgr", "addChangeVarCount"): "变量变化计数（内部）",
    ("ScriptSupportListenMgr", "RankSyncCallBack"): "排行榜同步回调（内部）",
    ("ScriptSupportListenMgr", "UpLoadRankData"): "上传排行榜数据（内部）",
    ("ScriptSupportListenMgr", "OnLeaveWorld"): "离开世界时的清理回调",
    ("ScriptSupportListenMgr", "OnPlayerLeave"): "玩家离开时的清理回调",
    ("ScriptSupportListenMgr", "SetPlayerUserDataCache"): "写入玩家用户数据缓存",
    ("ScriptSupportListenMgr", "GetPlayerUserDataCache"): "读取玩家用户数据缓存",
    ("ScriptSupportListenMgr", "HasPlayerUserData"): "判断玩家用户数据缓存是否存在",
    ("ScriptSupportListenMgr", "ClearPlayerUserdataCaChe"): "清空指定玩家的用户数据缓存",
}


# ---------------- config desc parsing ----------------
CFG_PAT = re.compile(r"^(.*?)\s*参数[:：]\s*(.*?)\s*=>\s*(.*)$")


def parse_cfg(desc):
    if not desc:
        return None
    m = CFG_PAT.match(desc)
    if m:
        main, pspec, ret = m.group(1).strip(), m.group(2).strip(), m.group(3).strip()
    else:
        if "=>" in desc:
            left, ret = desc.split("=>", 1)
        else:
            left, ret = desc, ""
        left = re.sub(r"\s*参数[:：].*$", "", left)
        main = left.strip()
        pspec = ""
    if not main and not ret:
        return None
    ptypes = {}
    param_order = []
    if pspec and pspec.lower() not in ("nil", "none", "无", ""):
        for mm in re.finditer(r"([A-Za-z_][A-Za-z0-9_|]*)\s*:\s*([A-Za-z_][A-Za-z0-9_|]*)", pspec):
            for nm in mm.group(1).split("|"):
                ptypes[nm.lower()] = mm.group(2)
                param_order.append(mm.group(2))
    ret_names = []
    for tok in re.split(r",(?![^{]*\})", ret):
        tok = tok.strip()
        if not tok or tok.startswith("ErrorCode") or tok.startswith("nil"):
            continue
        nm = tok.split(":")[0].strip()
        if nm and re.match(r"^[A-Za-z_][A-Za-z0-9_|]*$", nm):
            for x in nm.split("|"):
                if x and x.lower() not in ("result",):
                    ret_names.append(x)
    return {"main": main, "pspec": pspec, "ret": ret, "ptypes": ptypes, "param_order": param_order, "ret_names": ret_names}


def cfg_hit(method):
    """Find a non-empty GameVMConfig desc via native or GameVM calls."""
    for c in method["calls"]["native"]:
        svc, fn = c.split(".", 1)
        sec = NS2SEC_L.get(svc.lower())
        if sec:
            d = config.get(sec, {}).get(fn)
            p = parse_cfg(d)
            if p:
                return p, sec + "." + fn
    for c in method["calls"]["gamevm"]:
        mod, fn = c.split(":", 1)
        sec = MOD_CFG_SECTION.get(mod)
        if sec:
            d = config.get(sec, {}).get(fn)
            p = parse_cfg(d)
            if p:
                return p, mod + ":" + fn
    return None, None


# ---------------- official index ----------------
official_lower = {}
for page, info in official.items():
    official_lower[page] = {k.lower(): (k, v) for k, v in info["methods"].items()}
global_index = collections.defaultdict(list)
for page, info in official.items():
    for k in info["methods"]:
        global_index[k.lower()].append((page, k))


def official_hit(mod, method):
    page = MOD_PAGE.get(mod)
    name = method["name"].lower()
    if page and name in official_lower.get(page, {}):
        k, v = official_lower[page][name]
        return page, k, v
    if name in global_index and len(global_index[name]) == 1:
        page, k = global_index[name][0]
        return page, k, official[page]["methods"][k]
    return None


# ---------------- gloss ----------------
TOKEN_CN = {
    "get": "获取", "set": "设置", "add": "增加", "remove": "移除", "del": "删除", "delete": "删除",
    "clear": "清空", "is": "判断是否", "has": "判断是否有", "can": "判断能否", "play": "播放",
    "stop": "停止", "start": "开始", "create": "创建", "destroy": "销毁", "spawn": "生成",
    "despawn": "移除", "find": "查找", "all": "全部", "random": "随机", "make": "生成",
    "change": "修改", "update": "更新", "refresh": "刷新", "show": "显示", "hide": "隐藏",
    "mount": "骑乘", "dismount": "卸下", "jump": "跳跃", "kill": "击杀", "hurt": "伤害",
    "open": "打开", "close": "关闭", "use": "使用", "reset": "重置", "check": "检查",
    "send": "发送", "receive": "接收", "register": "注册", "unregister": "注销", "unreg": "注销",
    "trigger": "触发", "wait": "等待", "tick": "刻", "timer": "计时器", "notify": "通知",
    "call": "调用", "exec": "执行", "force": "强制", "local": "本地", "server": "服务端",
    "client": "客户端", "player": "玩家", "actor": "角色", "mob": "生物", "creature": "生物",
    "world": "世界", "block": "方块", "item": "道具", "buff": "Buff", "team": "队伍",
    "group": "组", "area": "区域", "pos": "位置", "position": "位置", "hp": "生命值",
    "max": "最大", "min": "最小", "count": "数量", "num": "数量", "name": "名称", "id": "ID",
    "attr": "属性", "state": "状态", "status": "状态", "mode": "模式", "type": "类型",
    "time": "时间", "day": "天数", "hour": "小时", "weather": "天气", "sound": "音效",
    "effect": "特效", "particle": "粒子", "turn": "转动", "face": "朝向", "dir": "方向",
    "direction": "方向", "enchant": "附魔", "skill": "技能", "level": "等级", "exp": "经验",
    "score": "分数", "rank": "排名", "team": "队伍", "friend": "好友", "room": "房间",
    "map": "地图", "cloud": "云服", "storage": "容器", "container": "容器", "grid": "格子",
    "icon": "图标", "text": "文本", "size": "尺寸", "scale": "缩放", "angle": "角度",
    "switch": "开关", "flag": "标志", "value": "值", "data": "数据", "info": "信息",
    "cfg": "配置", "config": "配置", "list": "列表", "pool": "池", "event": "事件",
    "func": "函数", "callback": "回调", "task": "任务", "lua": "Lua", "py": "Python",
    "package": "包", "permission": "权限", "permissions": "权限", "tag": "标签", "tags": "标签",
    "skin": "皮肤", "model": "模型", "anim": "动画", "act": "动作", "move": "移动",
    "speed": "速度", "power": "力量", "oxygen": "氧气", "food": "饱食度", "life": "生命",
    "score": "分数", "round": "回合", "game": "游戏", "rule": "规则", "rules": "规则",
}


def split_camel(name):
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", name)
    s = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1 \2", s)
    return [t for t in re.split(r"[\s_]+", s) if t]


def gloss(name):
    toks = split_camel(name)
    out = []
    for t in toks:
        tl = t.lower()
        if tl in TOKEN_CN:
            out.append(TOKEN_CN[tl])
        elif re.match(r"^v\d+$", tl):
            out.append("V" + tl[1:])
        else:
            out.append(t)
    return "".join(out)


# ---------------- parameter heuristics ----------------
def guess_type(name):
    n = name.lower()
    if name == "...":
        return "any"
    if n in ("func", "f", "callback", "cb", "fn", "handler") or n.endswith("func") or n.endswith("callback"):
        return "function"
    if n.startswith(("is", "has", "can", "enable", "force", "sync", "ignore", "show", "hide", "only", "use")):
        return "boolean"
    if n in ("pos", "position", "vec3", "list", "tbl", "table", "data", "params", "cfg", "config", "info",
             "objs", "objects", "arr", "array", "keys", "values", "point", "points", "dim", "box", "rect",
             "range", "items", "groups", "enters", "exits", "eventdata", "eventparams", "conditions", "funcs"):
        return "table"
    if n in ("str", "name", "text", "msg", "message", "content", "key", "path", "file", "url", "cmd",
             "reason", "title", "desc", "nickname", "skin", "sound", "json", "tip", "tips", "format",
             "taskname", "libname", "eventname", "event", "eventname", "vartype", "functionname"):
        return "string"
    if (n.endswith("id") or n.endswith("uin") or "num" in n or n.endswith("count") or n in
            ("x", "y", "z", "px", "py", "pz", "cx", "cy", "cz", "dx", "dy", "dz", "hp", "damage", "val",
             "value", "speed", "time", "second", "tick", "interval", "duration", "level", "lv", "type",
             "mode", "state", "attr", "radius", "width", "height", "size", "scale", "angle", "score",
             "rank", "num", "count", "prioritytype", "tasktype", "cd", "chance", "prob", "flag", "offset",
             "index", "idx", "slot", "gridid", "worldid", "timeout", "duration", "msec", "num")):
        return "number"
    if n in ("flag", "b", "enable", "visible", "open", "close"):
        return "boolean"
    return "any"


PARAM_CN = {
    "objid": "对象 ID（玩家 Uin / 角色 ID）", "objida": "对象 A 的 ID", "objidb": "对象 B 的 ID",
    "targetid": "目标对象 ID", "self_objid": "发起对象 ID", "target_objid": "目标对象 ID",
    "actorid": "角色/生物 ID", "mobid": "生物 ID", "playerid": "玩家 Uin", "uin": "玩家 Uin",
    "worldid": "世界 ID", "areaid": "区域 ID", "blockid": "方块 ID", "itemid": "道具 ID",
    "buffid": "Buff/状态 ID", "effectid": "特效 ID", "teamid": "队伍 ID", "groupid": "分组 ID",
    "mapid": "地图 ID", "x": "X 坐标", "y": "Y 坐标", "z": "Z 坐标", "pos": "位置（table）",
    "posx": "X 坐标", "posy": "Y 坐标", "posz": "Z 坐标", "num": "数量", "count": "数量",
    "damage": "伤害值", "hp": "生命值", "val": "数值", "value": "数值", "speed": "速度",
    "time": "时间（秒）", "second": "时间（秒）", "tick": "Tick 数", "name": "名称/字符串",
    "msg": "消息内容", "content": "内容", "key": "键名", "type": "类型/枚举", "mode": "模式",
    "flag": "标志/开关", "enable": "是否启用", "func": "回调函数", "callback": "回调函数",
    "data": "数据表", "list": "列表", "eventname": "事件名", "taskname": "任务名",
    "taskid": "任务 ID", "group": "分组", "layer": "层", "reason": "原因", "percent": "百分比",
    "chance": "概率", "radius": "半径", "width": "宽度", "height": "高度", "size": "尺寸",
    "scale": "缩放", "angle": "角度", "dir": "方向", "cd": "冷却时间", "score": "分数",
    "rank": "排名", "level": "等级", "timeout": "超时时间", "interval": "间隔时间",
}


def param_desc(name):
    n = name.lower()
    if n in PARAM_CN:
        return PARAM_CN[n]
    if n.endswith("id"):
        return "ID"
    return "参数（按实际语义填写）"


# ---------------- examples ----------------
BOOL_PARAMS = {"enable", "flag", "ignore", "show", "sync", "force", "visible", "open", "close", "b"}


def choose_arg(name, values):
    n = name.lower()
    if name == "...":
        return None
    if n in ("objid", "objida", "objidb", "targetid", "self_objid", "target_objid", "playerid", "uin",
             "ownerid", "targetuin", "hostuin", "fromid", "toid"):
        values["hostUin"] = True
        return "hostUin"
    if n in ("x", "px", "cx", "dx", "posx"):
        return "0"
    if n in ("y", "py", "cy", "dy", "posy"):
        return "64"
    if n in ("z", "pz", "cz", "dz", "posz"):
        return "0"
    if n in ("pos", "position", "vec3", "point", "points"):
        return "{x = 0, y = 64, z = 0}"
    if n in ("func", "f", "callback", "cb", "fn", "handler") or n.endswith("func") or n.endswith("callback"):
        return "function(...) end"
    if n in ("str", "text", "msg", "message", "content", "name", "nickname", "key", "path", "file",
             "url", "cmd", "reason", "title", "desc", "json", "tip", "tips", "str", "taskname"):
        return '"test"'
    if n in ("eventname",):
        return '"Game.Start"'
    if n in ("data", "list", "table", "tbl", "objs", "objects", "params", "cfg", "config", "info", "arr", "array"):
        return "{}"
    if guess_type(name) == "boolean":
        return "true"
    if guess_type(name) == "function":
        return "function(...) end"
    if guess_type(name) == "table":
        return "{}"
    if guess_type(name) == "string":
        return '"test"'
    return "0"


def make_example(mod, method, cfgp, off):
    name = method["name"]
    if mod == "threadpool" and method.get("call") == "dot":
        callee = "GameVM.threadpool.%s" % name
    else:
        callee = "GameVM.%s:%s" % (mod, name)
    args = []
    values = {}
    for p in method["params"]:
        a = choose_arg(p, values)
        if a is None:
            continue
        args.append(a)
    call = "%s(%s)" % (callee, ", ".join(args))
    lines = []
    if values.get("hostUin"):
        lines.append("local hostUin = ServiceEnv.Player:GetHostUin()")
    if "..." in method["params"]:
        lines.append("-- `...` 按需传入额外参数")
    # return capture
    predicate = name.lower().startswith(("is", "has", "can")) or name.lower() in ("listento",)
    returns = method["returns"]
    ret_names = []
    if any("ErrorCode.OK, {" in r for r in returns):
        ret_names = ["pos"]
    elif cfgp and cfgp.get("ret_names"):
        ret_names = cfgp["ret_names"][:4]
    elif (not cfgp) and off and off[2].get("returns") and not predicate:
        ret_names = [r["name"] for r in off[2]["returns"][:4] if re.match(r"^[A-Za-z_][A-Za-z0-9_]*$", r["name"])]
    ret_names = [n for n in ret_names if n.lower() != "ret"]
    if predicate:
        lines.append("local ret = " + call)
        lines.append("print(ret == ErrorCode.OK)")
    elif ret_names:
        lines.append("local ret, %s = %s" % (", ".join(ret_names), call))
        lines.append("print(%s)" % ", ".join(["ret"] + ret_names))
    else:
        lines.append(call)
    return "```lua\n" + "\n".join(lines) + "\n```"


# ---------------- render method ----------------
def clean_ret_expr(expr):
    e = re.sub(r"\s+", " ", expr).strip()
    if not e:
        return ""
    # simplify call expressions that continue on the next line
    if e.endswith(",") or e.endswith("{"):
        if e.startswith("ErrorCode"):
            return "ErrorCode（+ 组装后的数据）"
        m = re.match(r"^(.*?\()", e)
        if m:
            return m.group(1) + "...)"
    if len(e) > 90:
        e = e[:88] + "…"
    return e


def norm_type(t):
    if not t:
        return t
    s = str(t).strip()
    fixes = {"numer": "number", "numbr": "number", "booleam": "boolean", "strng": "string",
             "tabel": "table", "int": "number", "float": "number", "bool": "boolean"}
    return fixes.get(s.lower(), s)


def render_method(mod, m, cfgp, cfghow, off):
    name = m["name"]
    params = m["params"]
    if mod == "threadpool" and m.get("call") == "dot":
        sig = "GameVM.threadpool.%s(%s)" % (name, ", ".join(params))
    else:
        sig = "GameVM.%s:%s(%s)" % (mod, name, ", ".join(params))
    out = ["### `%s`" % name, "", "`%s`" % sig, ""]
    # params
    if not params:
        out.append("- **参数**：无")
    else:
        out.append("- **参数**：")
        off_params = {}
        if off:
            for p in off[2].get("params", []):
                off_params[p["name"].lower()] = p
        for idx, p in enumerate(params):
            if p == "...":
                out.append("  - `...`: `any` — 额外的不定参数")
                continue
            typ = None
            desc = None
            if off and p.lower() in off_params:
                op = off_params[p.lower()]
                typ = op.get("type")
                desc = op.get("desc")
            if not typ and cfgp and p.lower() in cfgp["ptypes"]:
                typ = cfgp["ptypes"][p.lower()]
            if not typ and cfgp and len(cfgp.get("param_order", [])) == len(params):
                typ = cfgp["param_order"][idx]
            if not typ:
                typ = guess_type(p)
            typ = norm_type(typ)
            if not desc:
                desc = param_desc(p)
            desc = re.sub(r"\s+", " ", desc).strip()
            out.append("  - `%s`: `%s` — %s" % (p, typ, desc))
    # returns
    predicate = name.lower().startswith(("is", "has", "can"))
    ret_exprs = [clean_ret_expr(r) for r in m["returns"] if clean_ret_expr(r)]

    def _nested_return(e):
        return (e.startswith("function(") or e.startswith("function (")
                or re.match(r"^(func|callback|cb|tab\.func|eventdata\.callback)\s*\(", e) is not None)

    ret_exprs = [e for e in ret_exprs if not _nested_return(e)]
    if cfgp and cfgp.get("ret"):
        out.append("- **返回值**：`%s`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）" % cfgp["ret"])
        if predicate:
            out.append("  - 判断类接口：通常只返回 `ret`，`0` 表示条件成立，非 0 表示不成立/失败；UGC 上层接口会转成 boolean。")
    elif off and off[2].get("returns"):
        out.append("- **返回值**（参考 UGC 上层接口）：")
        for r in off[2]["returns"]:
            out.append("  - `%s`: `%s` — %s" % (r["name"], r["type"], r["desc"]))
        out.append("  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。")
    elif predicate or name == "listento":
        out.append("- **返回值**：`ret`（`ErrorCode`）—— 0 表示条件成立/成功，非 0 表示失败。")
    elif ret_exprs:
        out.append("- **返回值**（源码返回表达式）：`%s`" % "`；`".join(ret_exprs[:3]))
    else:
        out.append("- **返回值**：无返回值（或仅执行副作用）。")
    if "ErrorCode.OK, {" in " ".join(m["returns"]):
        out.append("  - 源码会把原生返回的多个值组装成 table 返回。")
    # description
    man = MANUAL_DESC.get((mod, name))
    if man:
        desc = man
        src = "按源码语义整理"
    elif cfgp and cfgp.get("main"):
        desc = cfgp["main"]
        src = "GameVMConfig 底层 SS 接口定义（`%s`）" % cfghow
    elif off and off[2].get("desc"):
        desc = off[2]["desc"]
        src = "UGC 官方接口 `%s.%s` 的说明（参考）" % (off[0], off[1])
    else:
        desc = gloss(name) or ("GameVM.%s.%s" % (mod, name))
        src = "由方法名与源码调用推断"
    desc = re.sub(r"\s+", " ", desc).strip()
    desc = desc.replace("。", "")
    out.append("- **说明**：%s。*（来源：%s）*" % (desc, src))
    # implementation note
    impl = []
    if m["calls"]["native"]:
        impl.append("`self.Mini.%s`" % m["calls"]["native"][0])
    if m["calls"]["gamevm"]:
        impl.append("`GameVM.%s`" % m["calls"]["gamevm"][0].replace(":", ":"))
    if impl:
        out.append("- **实现**：源码中调用 %s。" % "、".join(impl))
    # UGC link
    if off:
        page, k, v = off
        anch = k.lower()
        out.append("- **对应 UGC 接口**：`ServiceEnv.%s:%s` —— 见 [`%s`](../../ugc/modules/%s.md#%s)。" % (
            PAGE_TO_REALG_PREFIX.get(page, "ServiceEnv." + page), k, page, page, anch))
    out.append("")
    out.append("- **示例**：")
    out.append("")
    out.append(make_example(mod, m, cfgp, off))
    out.append("")
    return "\n".join(out)


PAGE_TO_REALG_PREFIX = {
    "Actor": "Actor", "AreaService": "Area", "Array": "Data.Array", "Backpack": "Backpack",
    "Biome": "Biome", "Block": "Block", "Buff": "Buff", "Chat": "Chat", "ClientPositive": "ClientPositive",
    "CloudSever": "CloudSever", "CustomUI": "CustomUI", "Data": "Data", "DisplayBoard": "DisplayBoard",
    "Game": "Game", "GameEffect": "GameEffect", "GameObjectService": "GameObject", "GameRules": "GameRule",
    "Graphics": "Graphics", "Item": "Item", "Listen": "Listen", "Log": "Log", "Map": "Data.Map",
    "Mod": "Mod", "Monster": "Monster", "ObjectLib": "ObjectLib", "OfficeUtils": "OfficeUtils",
    "Planet": "Planet", "Player": "Player", "Status": "Status", "Table": "Data.Table", "Task": "Task",
    "Team": "Team", "Timeline": "Timeline", "Timer": "Timer", "World": "World",
    "WorldContainer": "WorldContainer",
}


# ---------------- field / property sections ----------------
def render_fields(mod):
    out = []
    if mod == "GameRule":
        out += ["## 属性", "",
                "`GameVM.GameRule` 通过类系统的 `get`/`set` 表字段提供规则属性。用法：读取 `local v = GameVM.GameRule.<属性名>`，写入 `GameVM.GameRule.<属性名> = 新值`。",
                ""]
        # config gamerule keys
        gr = config.get("gamerule", {})
        keys = list(gr.keys())
        def find_key(prefix, prop):
            lprop = prop.lower()
            for k in keys:
                if k.lower() == prefix + lprop:
                    return k
            return None
        rows = []
        for p in gamerule_props:
            prop = p["name"]
            gk = find_key("get", prop)
            sk = find_key("set", prop)
            if not gk and prop == "TimeLocked":
                gk, sk = "getTimLocked", "setTimLocked"
            if not gk and prop == "CameraDir":
                gk, sk = "getCamera", "setCamera"
            gdesc = parse_cfg(gr.get(gk, "")) if gk else None
            sdesc = parse_cfg(gr.get(sk, "")) if sk else None
            # official GameRules Get/Set
            offg = None; offs = None
            grm = official.get("GameRules", {}).get("methods", {})
            for cand in ("Get" + prop, "Get" + prop[:1].upper() + prop[1:]):
                if cand in grm:
                    offg = cand; break
            for cand in ("Set" + prop, "Set" + prop[:1].upper() + prop[1:]):
                if cand in grm:
                    offs = cand; break
            desc = ""
            if gdesc and gdesc.get("main"):
                desc = gdesc["main"]
                if sdesc and sdesc.get("main") and sdesc["main"] != gdesc["main"]:
                    desc += "；写入：" + sdesc["main"]
            elif sdesc and sdesc.get("main"):
                desc = sdesc["main"]
            typ = guess_type(prop)
            if gdesc and gdesc.get("ret"):
                m = re.search(r"([A-Za-z]+):([A-Za-z]+)", gdesc["ret"])
                if m:
                    typ = norm_type(m.group(2))
            link = ""
            if offg:
                link = "[`GameRules:%s`](../../ugc/modules/GameRules.md#%s)" % (offg, offg.lower())
                if offs:
                    link += " / [`%s`](../../ugc/modules/GameRules.md#%s)" % (offs, offs.lower())
            rows.append((prop, typ, desc, p.get("const") or "", link, gk, sk))
        out += ["| 属性 | 类型 | 说明 | 规则常量 | 官方 UGC 接口 |", "| --- | --- | --- | --- | --- |"]
        for prop, typ, desc, const, link, gk, sk in rows:
            d = desc.replace("|", "\\|") if desc else ""
            out.append("| `%s` | `%s` | %s | `%s` | %s |" % (prop, typ, d, const, link or "—"))
        out.append("")
        # examples for a few + generic pattern
        out += ["属性读写示例：", "",
                "```lua",
                "local t = GameVM.GameRule.CurTime      -- 读取当前时间",
                "GameVM.GameRule.CurTime = 12           -- 设置为 12 点",
                "local weather = GameVM.GameRule.Weather -- 读取天气",
                "GameVM.GameRule.Weather = 1             -- 写入天气",
                "GameVM.GameRule.BlockDestroy = 0        -- 禁止方块被破坏",
                "```", ""]
        # get/set methods are rendered by the generic method section below
        return out, True
    fields = {
        "Task": [
            ("TaskID", "number", "任务 ID 计数器；`newTaskID()` 会自增并返回新 ID。"),
            ("TaskCount", "number", "自动任务名计数器；`createTaskName()` 使用。"),
            ("TASK_TYPE", "table", "任务类型枚举：`{LUA = 1, PY = 2}`。"),
            ("Pool", "table", "任务池：`taskid -> {taskid, taskname, tasktype, func, count}`。"),
            ("PoolCategory", "table", "按任务名分类的 taskid 列表：`taskname -> {taskid, ...}`。"),
        ],
        "ScriptSupportEvent": [
            ("eventFuncId", "number", "事件函数 ID 计数器，`addEvent` 每次自增。"),
            ("events", "table", "事件注册表（静态字段）。"),
            ("customEventFunc", "table", "自定义事件回调表（constructor 初始化）。"),
            ("EventMsg", "table", "事件消息缓存（constructor 初始化）。"),
            ("AiCustomTriggerEvent", "table", "AI 自定义触发器事件表（constructor 初始化）。"),
        ],
        "ScriptSupportListenMgr": [
            ("spacedt", "number", "监听刷新间隔（秒），默认 1。"),
            ("curdt", "number", "当前累计时间。"),
            ("events", "table", "已注册的监听对象列表（含 graphid、回调、参数）。"),
            ("curtime", "number", "监听计时器当前 tick。"),
        ],
        "Trigger": [
            ("Timer", "table", "触发器计时器子对象（TriggerTimer）。"),
            ("Buff", "table", "触发器 Buff 子对象（TriggerBuff）。"),
            ("Quest", "table", "触发器任务子对象（TriggerQuest）。"),
            ("PlayerGroupIns", "table", "玩家组子对象（TriggerPlayerGroup）。"),
            ("Group", "table", "触发器组子对象（TriggerGroup）。"),
            ("Item", "table", "触发器道具子对象（TriggerItem）。"),
            ("ListenPram", "table", "触发器监听参数子对象（TriggerListenPram）。"),
            ("CreatureGroupIns", "table", "生物组子对象（TriggerCreatureGroup）。"),
            ("Graphics", "table", "触发器图形子对象（TriggerGraphics）。"),
            ("Creature", "table", "触发器生物子对象（TriggerCreature）。"),
            ("ObjLib", "table", "触发器对象库子对象（TriggerObjLib）。"),
            ("UI", "table", "触发器界面子对象（TriggerUI）。"),
            ("VarLib2", "table", "触发器变量库子对象（TriggerVarLib2）。"),
            ("DisPlayBoard", "table", "触发器显示板子对象（TriggerDisplayBoard）。"),
            ("Area", "table", "触发器区域子对象（TriggerArea）。"),
            ("VCCommon", "table", "可视化代码公共对象（VCCommon）。"),
            ("Tool", "table", "触发器工具子对象（TriggerTool）。"),
            ("Debug", "table", "触发器调试子对象（TriggerDebug）。"),
            ("Block", "table", "触发器方块子对象（TriggerBlock）。"),
            ("MiniCode", "table", "触发器迷你代码子对象（TriggerMiniCode）。"),
            ("Sound", "table", "触发器音效子对象（TriggerSound）。"),
            ("Player", "table", "触发器玩家子对象（TriggerPlayer）。"),
            ("Actor", "table", "触发器角色子对象（TriggerActor）。"),
            ("Team", "table", "触发器队伍子对象（TriggerTeam）。"),
            ("VCMathLogic", "table", "可视化代码数学逻辑对象（VCMathLogic）。"),
            ("World", "table", "触发器世界子对象（TriggerWorld）。"),
            ("CloudSever", "table", "触发器云服子对象（TriggerCloudSever）。"),
            ("PlayerGroup", "table", "当前玩家组实例（constructor 中创建）。"),
            ("CreatureGroup", "table", "当前生物组实例（constructor 中创建）。"),
            ("triggerList", "table", "触发器实例列表。"),
            ("triggerFunc", "table", "触发器函数表：`triggerid -> func`。"),
            ("triggerInstanceID", "table", "触发器实例 ID 记录。"),
            ("lastCreateEffectId", "number", "最近创建的全局特效 ID。"),
            ("lastCreateItemId", "number", "最近创建的道具 ID。"),
            ("triggerCache", "table", "触发器缓存。"),
        ],
        "threadpool": [
            ("env", "table", "线程池运行环境（线程栈、计时器、帧回调、协程上下文等）。"),
            ("status", "table", "线程池状态表。"),
        ],
    }
    if mod in fields:
        out += ["## 属性/字段", "", "| 字段 | 类型 | 说明 |", "| --- | --- | --- |"]
        for nm, typ, d in fields[mod]:
            out.append("| `%s` | `%s` | %s |" % (nm, typ, d))
        out += ["", "这些字段由类定义或 constructor 初始化；直接读写可能影响运行时状态，修改前请确认语义。", ""]
    return out, False


def render_page(mod):
    methods = sorted(gamem[mod], key=lambda m: m["name"].lower())
    cn, desc, page = MOD_META.get(mod, (mod, "", MOD_PAGE.get(mod)))
    lines = ["# GameVM.%s — %s" % (mod, cn), ""]
    src = {"Actor": "logic/api/actor.lua", "Area": "logic/api/area.lua", "Backpack": "logic/api/backpack.lua",
           "Block": "logic/api/block.lua", "Buff": "logic/api/buff.lua", "Chat": "logic/api/chat.lua",
           "CloudSever": "logic/api/cloudsever.lua", "Creature": "logic/api/creature.lua",
           "CreatureGroup": "logic/api/creaturegroup.lua", "Customui": "logic/api/customui.lua",
           "Debug": "logic/api/debug.lua", "DisPlayBoard": "logic/api/displayboard.lua",
           "Dynamic": "logic/api/dynamic.lua", "Game": "logic/api/game.lua",
           "GameEventQue": "logic/api/gameeventque.lua", "GameRule": "logic/api/gamerule.lua",
           "Graphics": "logic/api/graphics.lua", "Item": "logic/api/item.lua",
           "ListenParam": "logic/api/listenParam.lua", "MapMark": "logic/api/mapmark.lua",
           "MiniCode": "logic/api/minicode.lua", "MiniTimer": "logic/api/minitimer.lua",
           "ObjectLib": "logic/api/objectlib.lua", "Player": "logic/api/player.lua",
           "PlayerGroup": "logic/api/playergroup.lua", "Spawnport": "logic/api/spawnport.lua",
           "Task": "logic/api/task.lua", "Team": "logic/api/team.lua", "UI": "logic/api/ui.lua",
           "Valuegroup": "logic/api/valuegroup.lua", "VarLib2": "logic/api/variablelib2.lua",
           "World": "logic/api/world.lua", "WorldContainer": "logic/api/worldcontainer.lua",
           "ScriptSupportEvent": "logic/GameVmSupportEvent.lua",
           "ScriptSupportListenMgr": "logic/GameVmListenMgr.lua",
           "Trigger": "logic/trigger/Trigger.lua", "threadpool": "logic/GameVMThreadpool.lua"}.get(mod, "")
    lines += ["> realG 访问路径：`GameVM.%s`；源码：`luascript/ugc/%s`。" % (mod, src), ""]
    lines += [desc, ""]
    if page:
        lines += ["- 官方 UGC 模块：`ServiceEnv.%s` → [`ugc/modules/%s.md`](../../ugc/modules/%s.md)" % (
            PAGE_TO_REALG_PREFIX.get(page, page), page, page), ""]
    else:
        lines += ["- 官方 UGC 模块：无直接对应页面（或需通过其他模块间接实现）。", ""]
    note = SPECIAL_NOTE.get(mod)
    if note:
        lines += [note, ""]
    if mod == "threadpool":
        call_note = "-- 实例方法用 %s:方法名(参数)，静态方法用 %s.方法名(参数)" % (mod, mod)
    else:
        call_note = "-- 之后用 %s:方法名(参数) 调用" % mod
    lines += ["## 调用方式", "",
              "```lua",
              "local %s = GameVM.%s" % (mod, mod),
              call_note,
              "```", "",
              "- 方法名以 lowCamelCase 为主（个别历史方法为 PascalCase），与 UGC 上层的 PascalCase 命名不同。",
              "- `GameVM` 在触发/逻辑 VM 初始化后可用；若为 `nil`，说明当前运行环境尚未初始化触发器 VM。",
              "- 也可用 `require(\"luascript.ugc.logic.api.<file>\").new()` 创建独立实例，但一般直接使用 `GameVM.<Module>` 单例。",
              ""]
    # property/fields section before methods
    fields_md, is_gamerule = render_fields(mod)
    if fields_md:
        lines += fields_md
    lines += ["## 方法列表", "", "| 方法 | 参数 | 说明 |", "| --- | --- | --- |"]
    for m in methods:
        cfgp, cfghow = cfg_hit(m)
        off = official_hit(mod, m)
        if cfgp and cfgp.get("main"):
            d = cfgp["main"]
        elif off and off[2].get("desc"):
            d = off[2]["desc"]
        else:
            d = gloss(m["name"]) or ""
        d = re.sub(r"\s+", " ", d).replace("|", "\\|")
        if len(d) > 80:
            d = d[:78] + "…"
        ps = ", ".join(m["params"]) if m["params"] else "—"
        lines.append("| [`%s`](#%s) | `%s` | %s |" % (m["name"], m["name"].lower(), ps, d))
    lines.append("")
    lines += ["## 方法详情", ""]
    for m in methods:
        cfgp, cfghow = cfg_hit(m)
        off = official_hit(mod, m)
        lines.append(render_method(mod, m, cfgp, cfghow, off))
    return "\n".join(lines) + "\n"


def main():
    os.makedirs(OUT, exist_ok=True)
    for mod in sorted(gamem):
        txt = render_page(mod).replace("../enums.md", "../../ugc/enums.md")
        with open(os.path.join(OUT, mod + ".md"), "w", encoding="utf-8") as f:
            f.write(txt)
    # README
    lines = ["# GameVM（realG 服务端触发器/逻辑 VM 接口）", "",
             "`GameVM` 是 realG 环境中触发器/逻辑层直接使用的服务端虚拟机接口，方法名为 lowerCamelCase（如 `getPosition`），与 UGC 上层 `ServiceEnv.*` 的 PascalCase（如 `GetPosition`）对应。",
             "", "## 调用约定", "",
             "- 访问方式：`GameVM.<Module>:<method>(...)`；`GameVM.threadpool` 的静态方法用 `.` 调用。",
             "- 返回值：大多数方法透传底层 SS 接口，首个返回值为 `ret`（`ErrorCode`，`ErrorCode.OK == 0` 表示成功），其后是接口返回值。",
             "- 判断类方法（`is*` / `has*` / `can*`）：通常只返回 `ret`，`ret == 0` 表示条件成立或成功，非 0 表示不成立/失败。UGC 上层 `ServiceEnv.*` 会把它转成 boolean。",
             "- 参数中的对象 ID：玩家用 Uin（`ServiceEnv.Player:GetHostUin()`），生物/实体用对象 ID；按接口语义传入。",
             "- 资源 ID 转换：部分方法内部会调用 `SSClassMainManager:TransfomOrigin2Current(__modpacketid__, ...)` 做模组资源 ID 转换；在 realG 中直接调用时 `__modpacketid__` 通常为 nil，传入原版/当前地图 ID。",
             "- 需要与官方 UGC API 行为对齐时，优先用 `ServiceEnv.<Module>`（带框架包装、限流与日志）而不是 `GameVM`；GameVM 更适合触发器 VM 逻辑或底层集成。",
             "", "## 错误码（常用）", "",
             "| 值 | 名称 | 含义 |", "| --- | --- | --- |",
             "| 0 | `ErrorCode.OK` | 成功 |", "| 1 | `ErrorCode.NOT_EXIST` | 对象/资源不存在 |",
             "| 1000 | `ErrorCode.TIMEOUT` | 超时 |", "| 1001 | `ErrorCode.FAILED` | 失败（判断类接口常用作“不成立”） |",
             "| 1002 | `ErrorCode.NODE_NOT_VALID` | 节点/对象失效 |", "| 1003 | `ErrorCode.OVERLOAD` | 过载 |",
             "| 1005 | `ErrorCode.BUSY` | 忙 |", "| 1006 | `ErrorCode.NOT_IN_THREAD` | 不在线程池线程中 |",
             "", "## 模块索引", "",
             "| 模块 | 说明 | 方法数 | 官方 UGC 对应 |", "| --- | --- | --- | --- |"]
    for mod in sorted(gamem):
        cn, desc, page = MOD_META.get(mod, (mod, "", None))
        link = "[`%s`](../../ugc/modules/%s.md)" % (page, page) if page else "—"
        lines.append("| [`GameVM.%s`](%s.md) | %s | %d | %s |" % (mod, mod, desc.replace("|", "\\|"), len(gamem[mod]), link))
    lines += ["", "## 说明", "",
              "- 每页方法均来自游戏脚本源码 `luascript/ugc/logic/api/*.lua`、`GameVmSupportEvent.lua`、`GameVmListenMgr.lua`、`logic/trigger/Trigger.lua`、`GameVMThreadpool.lua`，并参考 `GameVmApiConfig.lua` 中底层 SS 接口的中文描述。",
              "- 参数类型优先取 UGC 官方文档中的同名参数；没有时按参数名推断。详细语义请以游戏实际行为和对应 UGC 官方页为准。",
              "- 每个方法的“对应 UGC 接口”链接指向 `ugc/modules/` 中官方文档的同功能接口；两者参数/返回值不一定完全一致，注意 GameVM 多出的 `ret`。",
              ""]
    open(os.path.join(OUT, "README.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("generated", len(gamem), "pages,", sum(len(v) for v in gamem.values()), "methods")


if __name__ == "__main__":
    main()
