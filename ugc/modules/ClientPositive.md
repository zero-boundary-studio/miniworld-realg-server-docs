# ClientPositive 客户端正向接口

> **realG 环境调用方式**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。
> 在 realG 中，请把调用前缀 `ClientPositive:` 替换为 `ServiceEnv.ClientPositive:`（推荐，带框架包装与限频/日志）；也可用未包装的 `Service.ClientPositive:`。
> 方法签名末尾的参数列表、返回值、说明与示例均保持官方 UGC 环境写法，参数语义不变。

---


> 本页方法**签名以 3.0 引擎源码 `services/ClientPositive.lua` 为准**；**说明优先采用官方 Wiki**，官方未收录的接口由源码推断生成。
> **调用前缀**：`ClientPositive` （即源码中的 `local EventSheet = {}` 类）。
> 说明来源约定：标注「（来源：官方 Wiki）」的为官方文档原文；标注「由源码推断」的为基于引擎源码的推断，请以游戏内实际表现为准。

本类共提取 **8** 个公开方法（其中 **0** 个有官方 Wiki 说明）。

> API 可用性（DevApiCfg）：可调用 **0** ｜ 🔒 仅 services **8** ｜ 🚫 未登记 **0**。
> 调用限制（DevApiCfg）：🔐 白名单 **0** ｜ ⏱ 限频 **0** ｜ 🔁 同步参数/重发 **0**（逐条写在每个接口的「调用限制」里）。
> 标记说明：**无标记** = 登记于 `devServices`，组件脚本可直接调用；🔒 = 仅在 `services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）；🚫 = `services` / `devServices` 均未登记；🔐 = 带 `[DevApiRType.WhiteList]` 白名单限制（需命中白名单才可调用）；⏱ = 带 `TimeLimit` / `Uin_TimeLimit` 限频。标记可叠加，如 `🔒🔐`、`🔐⏱`。

## 方法列表

| 方法 | 简介 |
| --- | --- |
| [DealAutoTestCmd](#dealautotestcmd) 🔒 | 💡 处理自动测试命令 |
| [ExportReportV2](#exportreportv2) 🔒 | 💡 导出（自动测试）报告V2 |
| [OnCheckServerTime](#oncheckservertime) 🔒 | 💡 检测（校准）服务器时间 |
| [OnDispathTriggerEvent](#ondispathtriggerevent) 🔒 | 💡 分发触发器事件 |
| [OnDispathTriggerNomalEvent](#ondispathtriggernomalevent) 🔒 | 💡 分发触发器普通事件 |
| [OnReportHostTriggerEvent](#onreporthosttriggerevent) 🔒 | 💡 上报（或处理）主机触发器事件 |
| [OnSyncInscriptionTableUnlockSpellList](#onsyncinscriptiontableunlockspelllist) 🔒 | 💡 把铭文台已解锁的技能列表同步到客户端界面 |
| [OnSyncServerTime](#onsyncservertime) 🔒 | 💡 同步服务器时间到客户端 |

## 详细接口

## DealAutoTestCmd [​](#dealautotestcmd)

`ClientPositive:DealAutoTestCmd(reportid, uin, cmpName, fnName, ...)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - reportid: [**`number`**](../enums.md#lua_type) 上报ID（结果回传用）
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - cmpName: [**`string`**](../enums.md#lua_type) 组件名（世界对象上按此名取或新建组件）
  - fnName: [**`string`**](../enums.md#lua_type) 组件上要调用的方法名
  - ...: [**`any`**](../enums.md#lua_type) 可变参数

- 返回值及类型：
  - result: [**`any`**](../enums.md#lua_type) 上报结果（由 DataSycMgr:ReportResultToHost 返回）；前置校验失败时上报空结果

- 该方法的其他说明：
  处理自动测试命令。仅在可开启自动测试时执行：取世界对象并按 cmpName 取/建组件，调用其 fnName 方法（追加可变参数）后把结果上报主机；多次前置校验失败时直接上报空结果。返回上报结果（由 DataSycMgr 返回）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 处理自动测试命令
    local result = ClientPositive:DealAutoTestCmd(0, Player:GetHostUin(), "MyComponent", "TestMethod", ...)
    print(result)
```

**说明**：自动测试命令入口——由主机调用组件方法并把返回值回传。

1. `ClientCurGame:IsCanOpenAutoTest()` 为 false → 直接上报空结果；
2. 取世界对象，按 `cmpName` 取或新建组件，调用其 `fnName` 方法（追加可变参数）；
3. 返回值为 table 时再包一层 `{ ret }`，最后经 `DataSycMgr:ReportResultToHost(reportid, ret)` 回传。

```lua
ClientPositive:DealAutoTestCmd(reportid, uin, "MyComponent", "TestMethod", arg1, arg2)
```

> ⚠️ 属引擎内部自动测试接口；未登记于常规 Lua API，仅供研究参考。


## ExportReportV2 [​](#exportreportv2)

`ClientPositive:ExportReportV2(uin, runResults, logs)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - runResults: [**`table/any`**](../enums.md#lua_type) 测试运行结果（透传给 AutoTestLogMgr:ExportReportV2）
  - logs: [**`table`**](../enums.md#lua_type) 日志数据（透传给 AutoTestLogMgr:ExportReportV2）

- 参数结构说明：

  **`runResults`**

  `runResults` / `logs` 均为数组，元素由上报端自行组织，导出时按序写入报告：

  ```lua
  ClientPositive:ExportReportV2(Player:GetHostUin(), { { name = "case1", ok = true } }, { "log1" })
  ```

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) （无返回值）

- 该方法的其他说明：
  导出（自动测试）报告V2。取 `AutoTestLogMgr` 后调用其 `ExportReportV2(runResults, logs)` 落盘导出。无返回值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 导出（自动测试）报告V2
    ClientPositive:ExportReportV2(Player:GetHostUin(), {}, {})
```


## OnCheckServerTime [​](#oncheckservertime)

`ClientPositive:OnCheckServerTime(uin, clientTime)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - clientTime: [**`number`**](../enums.md#lua_type) 客户端本地时间（毫秒）

- 返回值及类型：
  - result: [**`boolean/nil`**](../enums.md#lua_type) 非主机分支返回 true（已上报主机）；主机分支无返回值

- 该方法的其他说明：
  检测（校准）服务器时间。非主机时把 clientTime 上报主机并返回 true；主机时调用 `ClientPositive:OnSyncServerTime` 下发 {cn=2, st=本地时间, ct=客户端时间}，主机分支无返回值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 检测（校准）服务器时间
    local result = ClientPositive:OnCheckServerTime(Player:GetHostUin(), 0)
    print(result)
```


## OnDispathTriggerEvent [​](#ondispathtriggerevent)

`ClientPositive:OnDispathTriggerEvent(uin, eventname, data)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - eventname: [**`string`**](../enums.md#lua_type) 事件名（须已在 EventSheet 登记）
  - data: [**`table`**](../enums.md#lua_type) 事件参数（打包进事件数据）

- 参数结构说明：

  **`data`**

  `data` 为事件传参数组，会原样透传给触发器事件：

  | 下标 | 类型 | 说明 |
  | --- | --- | --- |
  | `[1..n]` | any | 事件参数，按顺序对应事件传参列表 |

  ```lua
  ClientPositive:OnDispathTriggerEvent(Player:GetHostUin(), "DevEvent", { 1, 2, 3 })
  ```

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否已分发；前置条件（游戏内、事件已登记、参数有效）不满足返回 false，成功返回 true

- 该方法的其他说明：
  分发触发器事件。仅允许 EventSheet 登记的事件：非主机时上报主机处理并返回 true；主机时把 data 打包为事件参数（含 eventobjid=uin）后经 `scriptsupport.ss_trigger_event` 触发。前置条件不满足返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
ClientPositive:OnDispathTriggerEvent(
    Player:GetHostUin(),
    "DevEvent",
    { 1, 2, 3 }
)
```

**说明**：仅允许 `EventSheet` 中登记过的 `eventname`（否则返回 false）。非主机（客户端）时经 `DataSycMgr:ReportEventToHost` 上报主机处理；主机时把 `data` 打包（`data[1]` 存在按参数表处理、类型为 1 的事件额外加 `param` 包裹），并补上 `eventobjid=uin` 后交 `scriptsupport.ss_trigger_event` 触发。

```lua
ClientPositive:OnDispathTriggerEvent(uin, "MyEvent", {1, 2})
```

> ⚠️ 属引擎内部事件分发接口；需在游戏内（`ClientCurGame:isInGame`）或云模式下调入，调用前请判空。


## OnDispathTriggerNomalEvent [​](#ondispathtriggernomalevent)

`ClientPositive:OnDispathTriggerNomalEvent(content)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - content: [**`table`**](../enums.md#lua_type) 事件数据表，须含 eventmsg 事件名字段

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否已分发；事件名为空或未登记返回 false，成功返回 true

- 该方法的其他说明：
  分发触发器普通事件。从 content.eventmsg 取事件名，仅允许 EventSheet 登记的事件，经 `scriptsupport.ss_trigger_event` 触发；事件名为空或未登记返回 false，成功返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 分发触发器普通事件
    local result = ClientPositive:OnDispathTriggerNomalEvent({eventmsg="eventName"})
    print(result)
```


## OnReportHostTriggerEvent [​](#onreporthosttriggerevent)

`ClientPositive:OnReportHostTriggerEvent(uin, eventname, params)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - eventname: [**`string`**](../enums.md#lua_type) 事件名（须在 EventSheet 中类型为 2）
  - params: [**`table`**](../enums.md#lua_type) 事件参数（自动补 eventobjid=uin 与 CurEventParam）

- 参数结构说明：

  **`params`**

  `params` 为上报到主机的事件参数数组：

  ```lua
  ClientPositive:OnReportHostTriggerEvent(Player:GetHostUin(), "DevEvent", { 1, 2, 3 })
  ```

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否已上报/处理；前置条件或参数不满足返回 false，成功返回 true

- 该方法的其他说明：
  上报（或处理）主机触发器事件。仅允许类型为 2 的事件：非主机时按 EventFilterCfg 过滤后上报主机并返回 true；主机时把 params 补上 eventobjid=uin 与 CurEventParam 后交 `GameObjectMgr:OnTriggerEvent` 处理，成功返回 true。前置条件不满足返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 上报（或处理）主机触发器事件
    local result = ClientPositive:OnReportHostTriggerEvent(Player:GetHostUin(), "eventName", {})
    print(result)
```

**说明**：仅允许 `EventSheet` 中类型为 **2** 的 `eventname`。非主机时按 `EventFilterCfg` 过滤（如 `Player_OpenInnerView` 会检查 `CustomUI` 字段）后上报主机；主机时把 `params` 补上 `eventobjid=uin` 与 `CurEventParam`（经 `SSTParseParam`）后交 `GameObjectMgr:OnTriggerEvent` 处理。

```lua
ClientPositive:OnReportHostTriggerEvent(uin, "InscriptionTableSync", { key = 1 })
```

> ⚠️ 属引擎内部上报接口；前置条件（游戏内、事件已登记、`uin`/`eventname` 有效）不满足返回 false。


## OnSyncInscriptionTableUnlockSpellList [​](#onsyncinscriptiontableunlockspelllist)

`ClientPositive:OnSyncInscriptionTableUnlockSpellList(uin, unlockSpellList)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - unlockSpellList: [**`table`**](../enums.md#lua_type) 已解锁技能列表（透传给铭文台界面的 OnUnlockSpellListSync）

- 参数结构说明：

  **`unlockSpellList`**

  `unlockSpellList` 为已解锁法术 ID 的数组：

  ```lua
  ClientPositive:OnSyncInscriptionTableUnlockSpellList(Player:GetHostUin(), { 1001, 1002 })
  ```

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否已同步；unlockSpellList 非 table 或 uin 非本地玩家返回 false；界面未打开返回 true（跳过），处理完成返回 true

- 该方法的其他说明：
  把铭文台已解锁的技能列表同步到客户端界面。unlockSpellList 须为 table，uin 非本地玩家直接返回 false；当铭文台界面未打开时返回 true（不处理），否则把列表交给界面的 `OnUnlockSpellListSync` 处理并返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
ClientPositive:OnSyncInscriptionTableUnlockSpellList(
    Player:GetHostUin(),
    { 1001, 1002 }
)
```


## OnSyncServerTime [​](#onsyncservertime)

`ClientPositive:OnSyncServerTime(uin, data)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - data: [**`table`**](../enums.md#lua_type) 服务器时间数据（含 st 服务器时间、cn 序号、ct 客户端时间等字段）

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) （无返回值）

- 该方法的其他说明：
  同步服务器时间到客户端。调用 `UGCRunTime:SetClientServerTime` 写入 data（含 st/cn/ct 等字段）。无返回值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 同步服务器时间到客户端
    ClientPositive:OnSyncServerTime(Player:GetHostUin(), {cn=2, st=0, ct=0})
```
