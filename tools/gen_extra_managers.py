# -*- coding: utf-8 -*-
"""Generate realg/managers/*.md for the supplementary internal classes."""
import os, re, json

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "realg", "managers")
os.makedirs(OUT, exist_ok=True)
DATA = json.load(open(os.path.join(HERE, "extra_classes.json"), encoding="utf-8"))

CLASS_INFO = {
    "PlanetMgr": {
        "cn": "星球管理器", "group": "管理器",
        "purpose": "星球运行时管理：维护星球对象、世界预制件缓存、星球进入/退出、编辑/运行模式与 Host 判断。",
        "access": "getinst", "args": "",
        "note": "星球/世界流程内部使用；直接修改 `objects`、`prefabCache` 等字段可能影响星球加载与进出。",
    },
    "UnloadedChunkMutationMgr": {
        "cn": "未加载区块变更管理器", "group": "管理器",
        "purpose": "处理未加载区块上的变更：实体生成/删除、快照/票据、区块结算与存档回放。",
        "access": "getinst", "args": "",
        "note": "区块流式加载内部状态机；除非在做未加载区块/存档兼容调试，否则不要直接调用。",
    },
    "UGCResourceServer": {
        "cn": "云资源服务器（V1/V2）", "group": "资源",
        "purpose": "云资源下载/上传队列、资源列表查询、资源商店、授权（Auth V1/V2）与资源黑名单。",
        "access": "getinst", "args": "",
        "note": "涉及网络/账号资源；上传下载会消耗云资源或受账号限制，调用前确认当前地图状态与权限。",
    },
    "UGCResourceServerV3": {
        "cn": "云资源服务器 V3", "group": "资源",
        "purpose": "V3 云资源：文件上传/进度、模型包上传与调试、云文件夹、资源移动/复制、上传限额。",
        "access": "getinst", "args": "",
        "note": "V3 上传/资源修改会影响云端资源；仅在确认权限和资源归属后调用。",
    },
    "UGCResourceCopyTaskMgr": {
        "cn": "资源复制任务管理器", "group": "资源",
        "purpose": "资源复制计划：依赖解析、材质/特效依赖链、批量复制任务与结果。",
        "access": "getinst", "args": "",
        "note": "复制任务会创建新资源；取消/清理不当可能留下未引用的资源。",
    },
    "UGCResourceFolder": {
        "cn": "资源文件夹", "group": "资源",
        "purpose": "资源文件夹的名称列表：增删改查文件夹名。",
        "access": "instance", "args": "resType, nameList",
        "note": "通常作为 UGCMapResource 的文件夹数据使用；也可通过 UGCClassList.UGCResourceFolder.instance(...) 构造。",
    },
    "UGCResourceStatic": {
        "cn": "资源静态统计", "group": "资源",
        "purpose": "收集/统计地图资源（UGC2/UGC3、场景节点、显示板、脚本触发器等）并生成报告。",
        "access": "getinst", "args": "",
        "note": "主要供资源统计/报告工具使用；会遍历并缓存地图资源信息。",
    },
    "UGCMapResource": {
        "cn": "地图资源", "group": "资源",
        "purpose": "单张地图的资源集合：资源信息/文件夹/依赖、模型来源引用、存档与资源快照。",
        "access": "instance", "args": "mapId, localOwid, enterType, path",
        "note": "一般通过 `UGCGetInst(\"UGCMapResourceMgr\"):GetMapResource(owid)` 取得，不要随意重复构造。",
    },
    "UGCMapResourceMgr": {
        "cn": "地图资源管理器", "group": "资源",
        "purpose": "地图资源的加载/保存、资源读写/导入/删除、逻辑 ID 生成、资源缓存与上传上报。",
        "access": "getinst", "args": "",
        "note": "地图资源落盘的核心管理器；保存/删除/导入会直接修改地图资源文件。",
    },
    "UGCMapResourceUpload": {
        "cn": "地图资源上传", "group": "资源",
        "purpose": "地图资源上传队列、V3 上传进度与资源列表更新。",
        "access": "getinst", "args": "",
        "note": "上传会消耗云资源/账号额度；调试时避免重复入队。",
    },
    "UGCMapResourceImport": {
        "cn": "地图资源导入", "group": "资源",
        "purpose": "导入资源（图片/模型/音频）与选择文件/音频的界面流程。",
        "access": "getinst", "args": "",
        "note": "依赖编辑器 UI/文件选择器；在 realG 直接调用可能打开界面或等待用户选择文件。",
    },
    "ActionBase": {
        "cn": "动作基类", "group": "动作/运动",
        "purpose": "运动器动作基类：配置、开始/暂停/恢复/停止、周期回调、事件与存档。",
        "access": "call", "args": "cfg, center, gameObject, transform, index, callback",
        "note": "由 `ActionGroup` 组件按 `Mini.Action.ActionType` 创建；一般不要手动 new，除非在扩展动作类型。",
    },
    "ActionPath": {
        "cn": "路径动作", "group": "动作/运动",
        "purpose": "沿路径点移动的动作（继承 ActionBase）。",
        "access": "call", "args": "cfg, center, gameObject, transform, index, callback",
        "note": "由 `ActionGroup` 在 `ActionType.Path` 时创建。",
    },
    "ActionCircle": {
        "cn": "圆周动作", "group": "动作/运动",
        "purpose": "绕圆心旋转的动作（继承 ActionBase）。",
        "access": "call", "args": "cfg, center, gameObject, transform, index, callback",
        "note": "由 `ActionGroup` 在 `ActionType.Circle` 时创建。",
    },
    "ActionLine": {
        "cn": "直线动作", "group": "动作/运动",
        "purpose": "沿直线移动的动作（继承 ActionBase）。",
        "access": "call", "args": "cfg, center, gameObject, transform, index, callback",
        "note": "由 `ActionGroup` 在 `ActionType.Line` 时创建。",
    },
    "ActionPendulum": {
        "cn": "摆动动作", "group": "动作/运动",
        "purpose": "来回摆动的动作（继承 ActionBase）。",
        "access": "call", "args": "cfg, center, gameObject, transform, index, callback",
        "note": "由 `ActionGroup` 在 `ActionType.Pendulum` 时创建。",
    },
    "ActionScale": {
        "cn": "缩放动作", "group": "动作/运动",
        "purpose": "缩放动作（继承 ActionBase）。",
        "access": "call", "args": "cfg, center, gameObject, transform, index, callback",
        "note": "由 `ActionGroup` 在 `ActionType.Scale` / `ScaleAll` 时创建。",
    },
    "MotionTask": {
        "cn": "运动任务", "group": "动作/运动",
        "purpose": "运动器组件的单个运动任务：运动配置、开始/停止、存档与事件。",
        "access": "call", "args": "cfg, index, motionGroup",
        "note": "由 `MotionGroup:CreateMotionTask` 创建；通常通过运动器组件使用。",
    },
    "TerrainLogicSubMap": {
        "cn": "地形逻辑子地图", "group": "地形逻辑",
        "purpose": "地形逻辑树中的子地图节点：房间 ID、群系、范围、边与连通性。",
        "access": "instance", "args": "taskid, mapConfig",
        "note": "由 TerrainLogicTreeNode:SubMapInit 创建；直接构造需提供 mapConfig。",
    },
    "TerrainLogicTree": {
        "cn": "地形逻辑树", "group": "地形逻辑",
        "purpose": "地形逻辑树：根据配置/随机数创建任务节点并连接。",
        "access": "instance", "args": "",
        "note": "地形生成流程内部使用；Begin 依赖全局 treeConfig/random 与配置结构。",
    },
    "TerrainLogicTreeNode": {
        "cn": "地形逻辑树节点", "group": "地形逻辑",
        "purpose": "地形逻辑树的任务节点：锁/钥匙、子地图列表、起止子地图与连通。",
        "access": "instance", "args": "config, random",
        "note": "由 TerrainLogicTree:Begin 创建；直接构造需提供配置与随机对象。",
    },
}

MANUAL_DESC = {
    "GetInst": "获取该管理器单例（`UGCGetInst` 内部调用）。",
    "Init": "初始化实例状态（构造/进入世界时调用）。",
    "ResetState": "重置未加载区块变更管理器的全部运行时状态。",
    "OnSave": "把当前动作/任务状态序列化为表返回。",
    "OnLoad": "从存档表恢复动作/任务状态。",
    "OnStart": "动作/任务开始时的回调。",
    "OnUpdate": "每帧更新动作/任务。",
    "OnFinish": "动作/任务结束时的回调。",
    "OnEvent": "处理动作/任务事件。",
    "Start": "开始动作/任务。",
    "Stop": "停止动作/任务。",
    "Pause": "暂停动作/任务。",
    "Resume": "恢复动作/任务。",
    "Pause": "暂停动作/任务。",
    "OnActionUpdate": "动作每帧更新入口（由动作组驱动）。",
    "OnOneCycleStop": "动作单次周期结束时的清理/回调。",
    "OnStop": "动作停止回调。",
    "GetBeginType": "获取动作/任务的开始类型。",
    "IsRuning": "判断动作/任务是否正在运行。",
    "IsNeedSave": "判断是否需要保存。",
    "IsNeedSave": "判断是否需要保存。",
    "StartTimeTask": "启动定时任务。",
    "BaseLoad": "动作基类读档。",
    "BaseSave": "动作基类存档。",
    "SetToBegin": "把动作状态重置到起始。",
    "Move": "按位移量移动动作对象。",
    "Rotation": "按角度旋转动作对象。",
    "Scale": "执行缩放。",
    "SetScale": "设置缩放值。",
    "GetScale": "获取当前缩放值。",
    "CreateMotion": "根据运动配置创建原生运动对象。",
    "MarkBackData": "标记回退/返回数据。",
    "CallMotionFn": "调用运动对象的方法。",
    "Connect": "连接两个子地图（在双方 edges 中登记）。",
    "CanConnect": "判断子地图是否还能连接（边数未达到上限）。",
    "Begin": "按配置和随机数创建任务节点并开始连接。",
    "SubMapInit": "根据配置创建子地图列表。",
    "RandomSubMap": "随机选择一个子地图。",
    "GetStartSubMap": "获取起始子地图。",
    "GetEndSubMap": "获取结束子地图。",
    "GetSubMapById": "按 subId 获取子地图。",
    "InitFromTable": "从表数据恢复文件夹名称列表。",
    "Update": "更新文件夹名称列表。",
    "GetFolderList": "获取文件夹名称列表。",
    "AddNewFolder": "新增文件夹名。",
    "RemoveFolderByIndex": "按下标移除文件夹（内部索引从 1 开始，接口参数从 0 开始）。",
    "ModifyFolderName": "按下标修改文件夹名。",
    "GetNameByIdx": "按下标获取文件夹名。",
}

TOKEN = {
    "get": "获取", "set": "设置", "add": "添加", "remove": "移除", "del": "删除", "delete": "删除",
    "clear": "清空", "is": "判断是否", "has": "判断是否有", "can": "判断能否", "on": "处理",
    "save": "保存", "load": "加载", "read": "读取", "write": "写入", "upload": "上传",
    "download": "下载", "down": "下载", "copy": "复制", "import": "导入", "export": "导出",
    "create": "创建", "destroy": "销毁", "start": "开始", "stop": "停止", "reset": "重置",
    "update": "更新", "refresh": "刷新", "sync": "同步", "check": "检查", "find": "查找",
    "collect": "收集", "build": "构建", "prepare": "准备", "finish": "完成", "cancel": "取消",
    "apply": "应用", "handle": "处理", "request": "请求", "report": "上报", "gen": "生成",
    "generate": "生成", "verify": "校验", "to": "转", "from": "从", "with": "带", "by": "按",
    "of": "的", "and": "和", "or": "或", "no": "无", "max": "最大", "min": "最小",
    "id": "ID", "uid": "UID", "uin": "Uin", "uuid": "UUID", "path": "路径", "file": "文件",
    "dir": "目录", "folder": "文件夹", "resource": "资源", "res": "资源", "map": "地图",
    "world": "世界", "planet": "星球", "actor": "角色", "mob": "生物", "chunk": "区块",
    "node": "节点", "tree": "树", "sub": "子", "action": "动作", "motion": "运动",
    "task": "任务", "event": "事件", "data": "数据", "info": "信息", "config": "配置",
    "cfg": "配置", "list": "列表", "name": "名称", "type": "类型", "status": "状态",
    "state": "状态", "progress": "进度", "queue": "队列", "error": "错误", "debug": "调试",
    "temp": "临时", "cache": "缓存", "version": "版本", "module": "模组", "mod": "模组",
    "scene": "场景", "prefab": "预制体", "model": "模型", "material": "材料", "script": "脚本",
    "trigger": "触发器", "terrain": "地形", "logic": "逻辑", "region": "区域", "content": "内容",
    "local": "本地", "cloud": "云端", "server": "服务器", "url": "URL", "auth": "授权",
    "limit": "限额", "asset": "资源", "instance": "实例", "serial": "序号", "batch": "批",
    "plan": "计划", "context": "上下文", "ticket": "票据", "snapshot": "快照", "snap": "快照",
    "archive": "存档", "spawn": "生成", "settle": "结算", "settlement": "结算", "overlay": "覆盖",
    "mutation": "变更", "active": "活动", "pending": "待处理", "dirty": "脏", "known": "已知",
    "main": "主", "player": "玩家", "scale": "缩放", "circle": "圆周", "line": "直线",
    "pendulum": "摆动", "move": "移动", "rotation": "旋转", "begin": "开始", "end": "结束",
    "depth": "深度", "random": "随机", "connect": "连接", "edge": "边", "room": "房间",
    "battle": "战斗", "flush": "刷新", "foreign": "外部", "workset": "工作集", "worksets": "工作集",
    "hot": "热数据", "upsert": "更新插入", "ghost": "幽灵", "abort": "中止", "consume": "消费",
    "receipt": "回执", "freeze": "冻结", "retire": "回收", "prune": "清理", "materialize": "实体化",
    "ancestor": "祖先", "subtree": "子树", "revoke": "撤销", "retain": "保留", "resume": "恢复",
    "confirm": "确认", "confirmation": "确认", "schedule": "调度", "repeat": "重复",
    "navigation": "导航", "native": "原生", "live": "实时", "flow": "流程", "icon": "图标",
    "music": "音乐", "audio": "音频", "pic": "图片", "picture": "图片", "image": "图片",
    "model": "模型", "stage": "阶段", "bundle": "包", "package": "包", "depend": "依赖",
    "depend": "依赖", "reference": "引用", "ref": "引用", "owner": "所有者", "source": "来源",
    "target": "目标", "dest": "目标", "src": "来源", "new": "新", "old": "旧",
    "all": "全部", "one": "单个", "next": "下一个", "first": "第一个", "last": "最后一个",
    "num": "数量", "count": "数量", "size": "大小", "len": "长度", "length": "长度",
    "time": "时间", "tick": "Tick", "frame": "帧", "second": "秒", "ms": "毫秒",
    "msec": "毫秒", "flag": "标志", "enable": "启用", "disable": "禁用", "valid": "有效",
    "support": "支持", "supported": "支持", "available": "可用", "ready": "就绪", "load": "加载",
    "loaded": "已加载", "loading": "加载中", "unload": "卸载", "unloaded": "未加载",
    "cache": "缓存", "cached": "缓存", "refresh": "刷新", "report": "上报", "statistic": "统计",
    "static": "静态", "dynamic": "动态", "resource": "资源", "asset": "资源", "shop": "商店",
    "goods": "商品", "order": "订单", "price": "价格", "buy": "购买", "pay": "支付",
    "reward": "奖励", "gift": "礼物", "tag": "标签", "tags": "标签", "group": "分组",
    "team": "队伍", "member": "成员", "friend": "好友", "room": "房间", "owner": "房主",
    "host": "主机", "client": "客户端", "server": "服务器", "local": "本地", "remote": "远端",
    "head": "头", "body": "身体", "hand": "手", "skill": "技能", "effect": "特效",
    "sound": "音效", "particle": "粒子", "anim": "动画", "act": "动作", "frame": "帧",
    "callback": "回调", "cb": "回调", "func": "函数", "fn": "函数", "handler": "处理器",
    "log": "日志", "trace": "追踪", "record": "记录", "history": "历史", "queue": "队列",
    "limit": "限制", "quota": "配额", "permission": "权限", "permit": "许可", "auth": "授权",
    "token": "令牌", "sign": "签名", "md5": "MD5", "hash": "哈希", "encode": "编码",
    "decode": "解码", "escape": "转义", "url": "URL", "http": "HTTP", "https": "HTTPS",
    "rpc": "RPC", "api": "API", "v1": "V1", "v2": "V2", "v3": "V3", "lua": "Lua",
    "py": "Python", "ui": "界面", "view": "视图", "frame": "帧", "panel": "面板",
    "board": "显示板", "mark": "标记", "mapmark": "地图标记", "spawnport": "传送点",
    "trigger": "触发器", "mini": "迷你", "code": "代码", "mini_code": "迷你代码",
}


TOKEN.update({
    "wait": "等待", "enter": "进入", "exit": "退出", "quit": "退出", "editor": "编辑器",
    "edit": "编辑", "run": "运行", "runtime": "运行时", "rebuild": "重建",
    "invalidate": "使失效", "manifest": "清单", "in": "按", "order": "顺序", "pack": "包",
    "packs": "包", "component": "组件", "components": "组件", "match": "匹配", "root": "根",
    "struct": "结构", "supported": "支持", "tool": "工具", "cmp": "组件", "objects": "对象表",
    "ids": "ID列表", "tmp": "临时", "point": "点", "points": "点", "dis": "距离",
    "dt": "增量时间", "pos": "位置", "target": "目标", "transform": "变换", "delay": "延迟",
    "selected": "选中", "child": "子", "coord": "坐标", "section": "段", "op": "操作",
    "cm": "厘米", "should": "判断是否应该", "skip": "跳过", "recursive": "递归",
    "exist": "存在", "exists": "存在", "normalize": "规范化", "fail": "失败",
    "failure": "失败", "failures": "失败", "selected": "选中", "exist": "存在",
    "members": "成员", "serialize": "序列化", "unserialize": "反序列化", "match": "匹配",
    "inorder": "按顺序", "recursive": "递归", "result": "结果", "results": "结果",
    "reason": "原因", "left": "剩余", "right": "右", "top": "顶", "bottom": "底",
    "scene": "场景", "node": "节点", "prefab": "预制体", "project": "项目",
    "entity": "实体", "entities": "实体", "group": "分组", "groups": "分组",
    "permission": "权限", "permissions": "权限", "limit": "限制", "limits": "限制",
    "strategy": "策略", "policy": "策略", "mode": "模式", "modes": "模式",
    "flow": "流程", "flows": "流程", "phase": "阶段", "phases": "阶段",
    "category": "分类", "categories": "分类", "category": "分类", "level": "等级",
    "levels": "等级", "rank": "排名", "score": "分数", "time": "时间", "times": "时间",
    "frame": "帧", "frames": "帧", "tick": "Tick", "ticks": "Tick", "second": "秒",
    "seconds": "秒", "minute": "分钟", "hour": "小时", "day": "天", "days": "天",
    "week": "周", "month": "月", "year": "年", "size": "大小", "sizes": "大小",
    "width": "宽度", "height": "高度", "depth": "深度", "length": "长度",
    "radius": "半径", "range": "范围", "ranges": "范围", "offset": "偏移",
    "start": "开始", "startPos": "起始位置", "endPos": "结束位置", "center": "中心",
    "position": "位置", "positions": "位置", "location": "位置", "locations": "位置",
    "velocity": "速度", "speed": "速度", "speeds": "速度", "direction": "方向",
    "angle": "角度", "angles": "角度", "rotation": "旋转", "scale": "缩放",
    "begin": "开始", "end": "结束", "from": "从", "to": "到", "into": "到",
    "out": "出", "up": "上", "down": "下", "left": "左", "right": "右",
    "front": "前", "back": "后", "inside": "内部", "outside": "外部",
    "inner": "内部", "outer": "外部", "parent": "父", "parents": "父",
    "default": "默认", "defaults": "默认", "custom": "自定义", "customs": "自定义",
    "official": "官方", "officials": "官方", "user": "用户", "users": "用户",
    "author": "作者", "authors": "作者", "owner": "所有者", "owners": "所有者",
    "member": "成员", "members": "成员", "friend": "好友", "friends": "好友",
    "message": "消息", "messages": "消息", "msg": "消息", "msgs": "消息",
    "content": "内容", "contents": "内容", "text": "文本", "texts": "文本",
    "title": "标题", "titles": "标题", "desc": "描述", "description": "描述",
    "icon": "图标", "icons": "图标", "image": "图片", "images": "图片",
    "picture": "图片", "pictures": "图片", "photo": "照片", "photos": "照片",
    "audio": "音频", "musics": "音乐", "music": "音乐", "sound": "音效",
    "sounds": "音效", "video": "视频", "videos": "视频", "model": "模型",
    "models": "模型", "material": "材质", "materials": "材质", "mesh": "网格",
    "meshes": "网格", "texture": "贴图", "textures": "贴图", "shader": "着色器",
    "body": "身体", "bodies": "身体", "head": "头", "heads": "头", "skin": "皮肤",
    "skins": "皮肤", "avatar": "头像", "avatars": "头像", "outfit": "装扮",
    "outfits": "装扮", "item": "道具", "items": "道具", "block": "方块", "blocks": "方块",
    "unit": "单位", "units": "单位", "value": "值", "values": "值", "data": "数据",
    "params": "参数", "param": "参数", "option": "选项", "options": "选项",
    "property": "属性", "properties": "属性", "props": "属性", "pro": "属性",
    "info": "信息", "infos": "信息", "detail": "详情", "details": "详情",
    "state": "状态", "states": "状态", "status": "状态", "statuses": "状态",
    "result": "结果", "results": "结果", "ret": "结果", "return": "返回",
    "error": "错误", "errors": "错误", "warn": "警告", "warns": "警告",
    "log": "日志", "logs": "日志", "record": "记录", "records": "记录",
    "history": "历史", "cache": "缓存", "caches": "缓存", "pool": "池",
    "pools": "池", "queue": "队列", "queues": "队列", "stack": "栈",
    "stacks": "栈", "list": "列表", "lists": "列表", "array": "数组",
    "arrays": "数组", "map": "映射", "maps": "地图", "table": "表",
    "tables": "表", "key": "键", "keys": "键", "name": "名称", "names": "名称",
    "id": "ID", "uid": "UID", "uuid": "UUID", "index": "下标", "indices": "下标",
    "number": "编号", "numbers": "编号", "serial": "序号", "serials": "序号",
    "count": "数量", "counts": "数量", "total": "总数", "totals": "总数",
    "all": "全部", "any": "任意", "some": "一些", "none": "无", "empty": "空",
    "new": "新", "old": "旧", "current": "当前", "cur": "当前", "now": "当前",
    "next": "下一个", "prev": "上一个", "previous": "上一个", "last": "最后一个",
    "first": "第一个", "second": "第二个", "third": "第三个", "final": "最终",
})


TOKEN.update({
    "init": "初始化", "inst": "实例", "pick": "选择", "need": "需要", "owid": "世界ID",
    "base": "基础", "cycle": "周期", "string": "字符串", "call": "调用", "class": "类",
    "conver": "转换", "ensure": "确保", "for": "用于", "leave": "离开", "saveing": "保存中",
    "dif": "差异", "modify": "修改", "object": "对象", "tab": "表", "uploading": "上传中",
    "blocked": "阻塞", "def": "定义", "diff": "差异", "ex": "扩展", "generation": "代",
    "go": "前往", "home": "归属", "idx": "下标", "initialization": "初始化", "late": "延迟",
    "register": "注册", "release": "释放", "relocation": "重定位", "remember": "记住",
    "rename": "重命名", "retry": "重试", "saved": "已保存", "tool3": "工具3", "try": "尝试",
    "as": "作为", "assign": "分配", "attach": "附加", "black": "黑名单", "cancelled": "已取消",
    "change": "更改", "classify": "分类", "complete": "完成", "consumed": "已消费",
    "created": "已创建", "dispatch": "分发", "display": "显示", "div": "划分", "failed": "失败",
    "finsh": "完成", "format": "格式", "lib": "库", "obj": "对象", "ok": "成功",
    "picked": "已选择", "preparation": "准备", "replay": "回放", "resolve": "解析",
    "retained": "保留", "runing": "运行中", "seq": "序号", "session": "会话", "show": "显示",
    "taskid": "任务ID", "un": "未", "aborted": "已中止", "acceleration": "加速度",
    "after": "之后", "alloc": "分配", "art": "资源", "at": "在", "batches": "批",
    "before": "之前", "biome": "群系", "biomeid": "群系ID", "birth": "出生", "bucket": "桶",
    "calculate": "计算", "capture": "捕获", "captures": "捕获", "changed": "已更改",
    "checker": "检查器", "cleanup": "清理", "connnect": "连接", "consumer": "消费者",
    "contains": "包含", "creation": "创建", "crossed": "跨越", "deferred": "延迟",
    "dependency": "依赖", "discard": "丢弃", "disk": "磁盘", "diverged": "分叉", "drop": "丢弃",
    "encrypt": "加密", "epoch": "纪元", "extension": "扩展名", "filename": "文件名",
    "flushed": "已刷新", "flushing": "刷新中", "force": "强制", "forget": "遗忘", "full": "完整",
    "game": "游戏", "global": "全局", "guard": "保护", "if": "如果", "incomplete": "未完成",
    "initial": "初始", "install": "安装", "invalid": "无效", "json": "JSON", "kept": "保留",
    "latest": "最新", "libdef": "库定义", "locks": "锁", "logicid": "逻辑ID",
    "materialized": "实体化", "merge": "合并", "mgr": "管理器", "missing": "缺失",
    "nested": "嵌套", "newer": "更新", "numeric": "数值", "open": "打开", "orphan": "孤立",
    "own": "自身", "parse": "解析", "pause": "暂停", "persist": "持久化", "placement": "放置",
    "prepared": "已准备", "preserve": "保留", "print": "打印", "re": "重新", "rebind": "重绑定",
    "reconcile": "协调", "recorded": "已记录", "recording": "记录", "refer": "引用",
    "reload": "重载", "relocate": "重定位", "repairs": "修复", "reparent": "重设父级",
    "resoruce": "资源", "restore": "恢复", "retrying": "重试", "roomid": "房间ID",
    "route": "路由", "safe": "安全", "says": "表示", "scheduled": "已调度", "search": "搜索",
    "seed": "种子", "select": "选择", "special": "特殊", "stash": "暂存", "succ": "成功",
    "success": "成功", "switching": "切换", "t": "时间", "tear": "拆除", "this": "此",
    "thumbnail": "缩略图", "txt": "文本", "type1": "类型1", "type2": "类型2", "type3": "类型3",
    "ugc2": "UGC2", "ugc3": "UGC3", "unconsumed": "未消费", "unregister": "注销",
    "unsettled": "未结算", "updateing": "更新中", "uploaded": "已上传", "use": "使用",
    "used": "已使用", "ver": "版本", "want": "需要", "x": "X", "y": "Y", "z": "Z",
    "yaw": "偏航角", "zip": "压缩包", "zipdir": "压缩目录", "map": "地图",
    "same": "相同", "different": "不同", "data": "数据", "item": "道具", "in": "在",
    "down": "下载", "used": "使用", "unused": "未使用", "back": "返回", "applying": "正在应用",
})


def split_camel(name):
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", name)
    s = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1 \2", s)
    return [t for t in re.split(r"[\s_]+", s) if t]


def gloss(name):
    out = []
    name = name.replace("CallBack", "Callback").replace("GoBack", "Return")
    toks = split_camel(name)
    if name.lower().endswith("inorder"):
        toks = toks[:-2] + ["按顺序"]
    for t in toks:
        if t == "按顺序":
            out.append(t)
            continue
        tl = t.lower()
        if tl in TOKEN:
            out.append(TOKEN[tl])
        elif tl.endswith("s") and tl[:-1] in TOKEN:
            out.append(TOKEN[tl[:-1]])
        elif re.match(r"^v\d+$", tl):
            out.append(t.upper())
        else:
            out.append(t)
    return "".join(out)


TYPE_CN = {"number": "数值", "string": "字符串", "boolean": "布尔值", "table": "表",
           "function": "函数", "any": "任意", "userdata": "userdata", "nil": "nil"}


def param_type(name):
    n = name.lower()
    if name == "...":
        return "any"
    if n in ("func", "f", "callback", "cb", "fn", "handler") or n.endswith("func") or n.endswith("callback"):
        return "function"
    if n.startswith(("is", "has", "can", "enable", "disable", "force", "sync", "ignore")):
        return "boolean"
    if n in ("cfg", "config", "mapconfig", "params", "data", "info", "list", "table", "tbl",
             "options", "objects", "objs", "random", "folder", "map", "node", "source", "res",
             "resource", "context", "batch", "ticket", "plan", "explain", "task", "tasks",
             "sourceRes", "mapResource", "worldtree", "eventdata", "reftable"):
        return "table"
    if n in ("name", "path", "file", "url", "folder", "folderName", "fileName", "key", "str",
             "text", "msg", "content", "type", "resType", "assetType", "enterType", "taskid",
             "taskname", "mapId", "owid", "uin", "uuid", "modId", "modUuid", "dir", "stage",
             "md5", "hash", "json", "reason", "title", "desc"):
        return "string"
    if re.search(r"(cx|cy|cz)$", n) or re.match(r"^(from|to)[xyz]$", n):
        return "number"
    if (n.endswith("id") or n.endswith("uin") or "num" in n or n.endswith("count") or n in
            ("index", "idx", "count", "num", "time", "tick", "delay", "timeout", "interval",
             "duration", "size", "scale", "progress", "percent", "seed", "serial", "depth",
             "x", "y", "z", "speed", "len", "length", "value", "val", "level", "lv",
             "max", "min", "version", "ver", "status", "type", "mode", "state", "priority",
             "limit", "width", "height", "timeoutMs", "msec", "ms")):
        return "number"
    return "any"


PARAM_DESC = {
    "cfg": "配置表", "config": "配置表", "mapconfig": "地图/子地图配置", "params": "参数表",
    "data": "数据表", "info": "信息表", "list": "表/列表", "table": "表", "tbl": "表",
    "options": "选项表", "objects": "对象表", "objs": "对象表", "random": "随机对象",
    "folder": "文件夹", "map": "地图", "node": "节点", "source": "资源/来源对象",
    "res": "资源对象", "resource": "资源对象", "context": "上下文", "batch": "批数据",
    "ticket": "票据", "plan": "计划", "task": "任务", "tasks": "任务列表",
    "worldtree": "世界树数据", "eventdata": "事件数据", "name": "名称", "path": "路径",
    "file": "文件", "url": "URL", "folderName": "文件夹名", "fileName": "文件名",
    "key": "键", "str": "字符串", "text": "文本", "msg": "消息", "content": "内容",
    "type": "类型/枚举", "resType": "资源类型", "assetType": "资源类型", "enterType": "进入类型",
    "taskid": "任务 ID", "taskname": "任务名", "mapId": "地图 ID", "owid": "世界 ID",
    "uin": "玩家 Uin", "uuid": "UUID", "modId": "模组 ID", "modUuid": "模组 UUID",
    "index": "下标/序号", "idx": "下标", "count": "数量", "num": "数量", "time": "时间",
    "tick": "Tick", "delay": "延迟", "timeout": "超时时间", "interval": "间隔", "duration": "持续时间",
    "size": "大小", "scale": "缩放", "progress": "进度", "percent": "百分比", "seed": "随机种子",
    "serial": "序号", "depth": "深度", "x": "X 坐标", "y": "Y 坐标", "z": "Z 坐标",
    "speed": "速度", "len": "长度", "length": "长度", "value": "值", "val": "值",
    "level": "等级", "max": "最大值", "min": "最小值", "version": "版本", "ver": "版本",
    "status": "状态", "mode": "模式", "state": "状态", "priority": "优先级", "limit": "限制",
    "func": "回调函数", "callback": "回调函数", "cb": "回调函数", "fn": "函数", "handler": "处理器",
    "isactive": "是否激活", "enable": "是否启用", "flag": "标志",
}


def field_type(rhs):
    r = rhs.strip()
    if r.startswith("{}") or r.startswith("{"):
        return "table"
    if r in ("true", "false"):
        return "boolean"
    if re.match(r"^-?\d+(\.\d+)?$", r):
        return "number"
    if r.startswith('"') or r.startswith("'"):
        return "string"
    if r.startswith("function"):
        return "function"
    if r in ("nil", ""):
        return "any"
    if "{}" in r:
        return "table"
    return "any"


def manual_desc(name, default):
    if name in MANUAL_DESC:
        return MANUAL_DESC[name]
    return default


def prelude_for(name, info):
    kind = info["access"]
    if kind == "getinst":
        return 'local obj = UGCGetInst("%s")' % name
    if kind == "instance":
        return "local obj = UGCClassList.%s.instance(%s)" % (name, info["args"])
    return "local obj = UGCClassList.%s(%s)" % (name, info["args"])


def choose_arg(p):
    n = p.lower()
    if n == "...":
        return None
    if n.startswith(("is", "has", "can")) or n in ("enable", "disable", "flag", "sync", "force"):
        return "false"
    if n in ("cfg", "config", "mapconfig", "params", "data", "info", "list", "table", "tbl", "options",
             "objects", "objs", "random", "folder", "node", "source", "res", "resource", "context",
             "batch", "ticket", "plan", "task", "tasks", "sourceRes", "mapResource", "worldtree",
             "eventdata", "reftable", "map", "timeout", "resType", "assetType", "firstClassType"):
        return "{}"
    if n in ("name", "path", "file", "url", "folderName", "fileName", "key", "str", "text", "msg",
             "content", "type", "taskname", "mapId", "owid", "uin", "uuid", "modId", "modUuid",
             "stage", "md5", "hash", "json", "reason", "title", "desc", "dir", "enterType"):
        return '"test"'
    if n in ("func", "f", "callback", "cb", "fn", "handler") or n.endswith("func") or n.endswith("callback"):
        return "function(...) end"
    t = param_type(p)
    if t == "boolean":
        return "false"
    if t == "table":
        return "{}"
    if t == "string":
        return '"test"'
    if t == "function":
        return "function(...) end"
    return "0"


def make_example(name, info, m):
    lines = [prelude_for(name, info)]
    call = "obj:%s(%s)" % (m["name"], ", ".join([a for a in (choose_arg(p) for p in m["params"]) if a is not None]))
    if "..." in m["params"]:
        lines.append("-- `...` 按需传入额外参数")
    if m["returns"]:
        lines.append("local ret = " + call)
    else:
        lines.append(call)
    return "```lua\n" + "\n".join(lines) + "\n```"


def render_page(name, data):
    info = CLASS_INFO[name]
    methods = sorted(data["methods"], key=lambda m: (m["name"] != "GetInst", m["line"]))
    fields = sorted(data["fields"].items(), key=lambda kv: kv[1]["line"])
    out = []
    out.append("# %s — %s" % (name, info["cn"]))
    out.append("")
    out.append("> realG 类：`UGCClassList.%s`；源码：`luascript/ugc/%s`。" % (name, data["rel"]))
    out.append("> " + info["purpose"])
    out.append("")
    if info["note"]:
        out.append("> ⚠️ " + info["note"])
        out.append("")
    out.append("## 获取/构造")
    out.append("")
    if info["access"] == "getinst":
        out.append("该类实现了 `GetInst`，用单例获取：")
        out.append("")
        out.append("```lua")
        out.append('local obj = UGCGetInst("%s")' % name)
        out.append("```")
    elif info["access"] == "instance":
        out.append("该类没有单例 `GetInst`，用类工厂构造：")
        out.append("")
        out.append("```lua")
        out.append("local obj = UGCClassList.%s.instance(%s)" % (name, info["args"]))
        out.append("```")
    else:
        out.append("该类没有单例 `GetInst`，由动作/运动组件按配置直接构造（`UGCClassList` 类表可调用）：")
        out.append("")
        out.append("```lua")
        out.append("local obj = UGCClassList.%s(%s)" % (name, info["args"]))
        out.append("```")
    out.append("")
    if info["access"] != "getinst":
        out.append("> 以上构造参数仅为签名形式；实际使用时应由组件/管理器传入有效配置、对象和回调。")
        out.append("")
    # fields
    if fields:
        out.append("## 属性/字段")
        out.append("")
        out.append("以下字段由源码中 `self.<字段> = ...` 赋值提取；类型按赋值表达式推断（`any` 表示无法从源码直接确定）。")
        out.append("")
        out.append("| 字段 | 类型 | 说明 | 源码行 |")
        out.append("| --- | --- | --- | --- |")
        for f, v in fields:
            typ = field_type(v["rhs"])
            desc = gloss(f)
            out.append("| `%s` | `%s` | %s | %d |" % (f, typ, desc.replace("|", "\\|"), v["line"]))
        out.append("")
    # inherited ActionBase fields for subclasses
    if name in ("ActionPath", "ActionCircle", "ActionLine", "ActionPendulum", "ActionScale"):
        base_fields = sorted(DATA["ActionBase"]["fields"].items(), key=lambda kv: kv[1]["line"])
        own = set(data["fields"].keys())
        out.append("### 继承自 ActionBase 的字段")
        out.append("")
        out.append("| 字段 | 类型 | 说明 |")
        out.append("| --- | --- | --- |")
        for f, v in base_fields:
            if f in own:
                continue
            typ = field_type(v["rhs"])
            out.append("| `%s` | `%s` | %s |" % (f, typ, gloss(f).replace("|", "\\|")))
        out.append("")
    # method index
    out.append("## 方法列表")
    out.append("")
    out.append("| 方法 | 参数 | 说明 |")
    out.append("| --- | --- | --- |")
    for m in methods:
        ps = ", ".join(m["params"]) if m["params"] else "—"
        desc = manual_desc(m["name"], gloss(m["name"])).rstrip("。")
        out.append("| [`%s`](#%s) | `%s` | %s |" % (m["name"], m["name"].lower(), ps, desc.replace("|", "\\|")))
    out.append("")
    if name in ("ActionPath", "ActionCircle", "ActionLine", "ActionPendulum", "ActionScale"):
        own_methods = set(m["name"] for m in methods)
        out.append("### 继承自 ActionBase 的方法")
        out.append("")
        out.append("以下方法由基类提供，调用方式相同；详细说明见 [`ActionBase.md`](ActionBase.md)。")
        out.append("")
        out.append("| 方法 | 参数 | 说明 |")
        out.append("| --- | --- | --- |")
        for bm in sorted(DATA["ActionBase"]["methods"], key=lambda x: x["line"]):
            if bm["name"] in own_methods:
                continue
            ps = ", ".join(bm["params"]) if bm["params"] else "—"
            d = manual_desc(bm["name"], gloss(bm["name"])).rstrip("。")
            out.append("| [`%s`](ActionBase.md#%s) | `%s` | %s |" % (bm["name"], bm["name"].lower(), ps, d.replace("|", "\\|")))
        out.append("")
    out.append("## 方法详情")
    out.append("")
    for m in methods:
        out.append("### `%s`" % m["name"])
        out.append("")
        out.append("`%s:%s(%s)`" % (name, m["name"], ", ".join(m["params"])))
        out.append("")
        if not m["params"]:
            out.append("- **参数**：无")
        else:
            out.append("- **参数**：")
            for p in m["params"]:
                if p == "...":
                    out.append("  - `...`: `any` — 额外的不定参数")
                else:
                    t = param_type(p)
                    d = PARAM_DESC.get(p.lower(), PARAM_DESC.get(p, "参数（按实际语义填写）"))
                    out.append("  - `%s`: `%s` — %s" % (p, t, d))
        if m["returns"]:
            out.append("- **返回值**（源码返回表达式）：%s" % "；".join("`%s`" % r[:80] for r in m["returns"][:3]))
        else:
            out.append("- **返回值**：无返回值（或仅执行副作用）。")
        desc = manual_desc(m["name"], gloss(m["name"])).rstrip("。")
        out.append("- **说明**：%s。*（按方法名与源码调用推断）*" % desc)
        out.append("- **源码**：`luascript/ugc/%s:%d`" % (data["rel"], m["line"]))
        out.append("")
        out.append("- **示例**：")
        out.append("")
        out.append(make_example(name, info, m))
        out.append("")
    return "\n".join(out) + "\n"


def main():
    # index
    groups = [("管理器", "管理器"), ("资源", "资源类"), ("动作/运动", "动作/运动类"), ("地形逻辑", "地形逻辑类")]
    lines = []
    lines.append("# realG 补充类（管理器 / 资源 / 动作 / 地形逻辑）")
    lines.append("")
    lines.append("本目录补充 [`../managers.md`](../managers.md) 中只列了名称的内部类。它们大多是引擎内部管理器/资源/动作/地形逻辑的底层实现，**不是 UGC 官方玩法 API**；直接调用可能改变运行时状态或写资源。")
    lines.append("")
    lines.append("获取方式分两类：")
    lines.append("")
    lines.append("- 有 `GetInst` 的类：`UGCGetInst(\"ClassName\")` 返回单例。")
    lines.append("- 没有 `GetInst` 的类：用 `UGCClassList.ClassName.instance(...)` 或 `UGCClassList.ClassName(...)`（动作/运动类）构造；`UGCGetInst` 对它们会报错。")
    lines.append("")
    for group, title in groups:
        lines.append("## " + title)
        lines.append("")
        lines.append("| 类 | 用途 | 获取方式 | 方法数 |")
        lines.append("| --- | --- | --- | --- |")
        for name, info in CLASS_INFO.items():
            if info["group"] != group:
                continue
            d = DATA[name]
            if info["access"] == "getinst":
                access = 'UGCGetInst("%s")' % name
            elif info["access"] == "instance":
                access = "UGCClassList.%s.instance(%s)" % (name, info["args"])
            else:
                access = "UGCClassList.%s(%s)" % (name, info["args"])
            lines.append("| [`%s`](%s.md) | %s | `%s` | %d |" % (name, name, info["purpose"], access, len(d["methods"])))
        lines.append("")
    lines.append("## 说明")
    lines.append("")
    lines.append("- 方法列表来自源码 `function Class:Name(...)`；返回值为源码中的 `return` 表达式，未做运行时验证。")
    lines.append("- 描述由方法名/字段名与源码调用推断；源码行号已标注，遇到语义不明的方法请直接看对应源码。")
    lines.append("- 字段表由 `self.<字段> =` 提取；未列出的局部变量或临时表不属于字段。")
    lines.append("")
    open(os.path.join(OUT, "README.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    for name, info in CLASS_INFO.items():
        txt = render_page(name, DATA[name])
        open(os.path.join(OUT, name + ".md"), "w", encoding="utf-8").write(txt)
    print("generated", len(CLASS_INFO), "pages", sum(len(DATA[n]["methods"]) for n in CLASS_INFO), "methods")


if __name__ == "__main__":
    main()
