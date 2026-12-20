# 属性与字段

“属性”在本项目里有两层含义：UGC 组件脚本的 `propertys` 属性声明，以及 realG 对象/模块的字段与 `get`/`set` 属性。本页分别说明。

## 1. UGC 组件脚本的 `propertys`

UGC 3.0 组件脚本通过 `local Script = {}` 的 `propertys` 字段声明编辑器可配置属性，例如数字、字符串、布尔值、`Mini.Vec3`、`Mini.Block` 等。

- 官方填写指南已照搬：[`ugc/component-propertys-guide.md`](../ugc/component-propertys-guide.md)
- 3.0 Wiki《组件属性》摘要：[`ugc/component-properties.md`](../ugc/component-properties.md)（完整原文 `ugc/component-properties-wiki.txt`）
- 典型写法（来自官方指南）：

```lua
local Script = {}

Script.propertys = {
    Speed = {
        type = Mini.Number,
        default = 10,
        displayName = "速度",
        sort = 1,
        minValue = 0,
        maxValue = 100,
        style = ComponentUIStyle.NumberSlider,
    },
    Enabled = {
        type = Mini.Bool,
        default = true,
        displayName = "启用",
        sort = 2,
    },
}

function Script:OnStart()
    print(self.Speed, self.Enabled)
end

return Script
```

> realG 直接执行代码时通常不涉及组件 `propertys`；它属于 UGC 组件脚本的声明式属性。要在 realG 里读取组件属性，用 `ComponentsMgr:GetComponentInfo` / `GetComponentDefault` 或 `ServiceEnv.GameObject` 的组件接口。

## 2. realG 的属性和字段

### 2.1 GameVM.GameRule 的规则属性

`GameVM.GameRule` 通过类系统的 `get`/`set` 表字段提供 43 个属性；读取/写入即可，不需要调用方法：

```lua
local curTime = GameVM.GameRule.CurTime      -- 读取当前时间
GameVM.GameRule.CurTime = 12                 -- 设置当前时间
local mode = GameVM.GameRule.ReviveMode
GameVM.GameRule.ReviveMode = 0
```

属性列表、类型、说明与官方 UGC 对应接口见 [`GameVM/GameRule.md`](GameVM/GameRule.md) 的“属性”一节。

### 2.2 类系统的 `get`/`set` 属性机制

realG 的 `class` 系统把“带 `get`/`set` 函数的表字段”转成属性：

- 定义：`template.X = { get = function(self) ..., set = function(self, v) ... end }`
- 读取：`obj.X` 自动调用 getter。
- 写入：`obj.X = v` 自动调用 setter。
- 只读属性写入会报错。

`GameVM.GameRule` 的 43 个规则属性就是这样实现的；`GetRule`/`SetRule` 之类的模块方法也保留（`get`/`set`）。

### 2.3 GameVM 的运行时字段

| 模块 | 字段 | 说明 |
| --- | --- | --- |
| `GameVM.Task` | `TaskID`、`TaskCount`、`TASK_TYPE`、`Pool`、`PoolCategory` | 任务计数/任务池 |
| `GameVM.ScriptSupportEvent` | `eventFuncId`、`events`、`customEventFunc`、`EventMsg`、`AiCustomTriggerEvent` | 事件注册/自定义事件表 |
| `GameVM.ScriptSupportListenMgr` | `spacedt`、`curdt`、`events`、`curtime` 等 | 监听管理状态 |
| `GameVM.Trigger` | `Timer`、`Buff`、`World` 等子对象字段；`triggerList`、`triggerFunc`、`triggerInstanceID`、`triggerCache` | 触发器运行时 |
| `GameVM.threadpool` | `env`、`status` | 线程池环境/状态 |

### 2.4 UGC 管理器/运行时字段

```lua
-- UGCMgr / UGCLuaMgr（同一实例）
local ugcMgr = UGCGetInst("UGCMgr")
print(ugcMgr.curWid, ugcMgr.hasEnterWorld, ugcMgr.isSafeMode,
      ugcMgr.remoteIsTool3, ugcMgr.mcpTickDisabled, ugcMgr.lastTime)

-- 触发器 VM 全局
print(_Active_, _owid_, type(_LoadMode_), type(_GameVMSupport_))
```

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `UGCMgr.curWid` | number | 当前世界/地图 ID |
| `UGCMgr.hasEnterWorld` | boolean | 是否已进入世界 |
| `UGCMgr.isSafeMode` | boolean | 安全模式 |
| `UGCMgr.remoteIsTool3` | boolean | 远端是否 UGC 3.0 工具地图 |
| `UGCMgr.mcpTickDisabled` | boolean | MCP tick 是否禁用 |
| `UGCMgr.mgrList` | table | 子管理器列表 |
| `UGCMgr.rankingMgr` / `worldBluePrintMgr` | table | 排行榜/世界蓝图管理器 |
| `_Active_` | boolean | 触发器 VM 是否已激活 |
| `_owid_` | number | 当前触发器 VM 的世界 ID（由 `GameVmTriggerInit` 设置） |
| `_LoadMode_` | table | 触发器 VM 加载模式 |
| `_GameVMSupport_` | table | 触发器 VM 支持数据 |

> 直接写这些字段属于内部修改：例如修改 `_Active_`、`UGCMgr.curWid` 可能导致脚本环境、地图状态不一致。只读查询是安全的。

## 3. 枚举作为“属性/常量”

realG 中的 `ErrorCode`、`TriggerEvent`、`ObjectEvent`、`ObjType`、`GAMEMAKER_RULE` 等枚举表本身是全局常量表。完整清单见 [`ugc/enums.md`](../ugc/enums.md)。

```lua
print(ErrorCode.OK, TriggerEvent.PlayerClickBlock, ObjType.Mob)
print(GAMEMAKER_RULE.GMRULE_CURTIME)
```
