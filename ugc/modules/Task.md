# Task 任务接口

> **realG 环境调用方式**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。
> 在 realG 中，请把调用前缀 `Task:` 替换为 `ServiceEnv.Task:`（推荐，带框架包装与限频/日志）；也可用未包装的 `Service.Task:`。
> 方法签名末尾的参数列表、返回值、说明与示例均保持官方 UGC 环境写法，参数语义不变。

---


> 本页方法**签名以 3.0 引擎源码 `services/Task.lua` 为准**；**说明优先采用官方 Wiki**，官方未收录的接口由源码推断生成。
> **调用前缀**：`Task` （即源码中的 `local Task = {}` 类）。
> 说明来源约定：标注「（来源：官方 Wiki）」的为官方文档原文；标注「由源码推断」的为基于引擎源码的推断，请以游戏内实际表现为准。

本类共提取 **14** 个公开方法（其中 **0** 个有官方 Wiki 说明）。

> API 可用性（DevApiCfg）：可调用 **0** ｜ 🔒 仅 services **14** ｜ 🚫 未登记 **0**。
> 调用限制（DevApiCfg）：🔐 白名单 **0** ｜ ⏱ 限频 **0** ｜ 🔁 同步参数/重发 **0**（逐条写在每个接口的「调用限制」里）。
> 标记说明：**无标记** = 登记于 `devServices`，组件脚本可直接调用；🔒 = 仅在 `services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）；🚫 = `services` / `devServices` 均未登记；🔐 = 带 `[DevApiRType.WhiteList]` 白名单限制（需命中白名单才可调用）；⏱ = 带 `TimeLimit` / `Uin_TimeLimit` 限频。标记可叠加，如 `🔒🔐`、`🔐⏱`。

## 方法列表

| 方法 | 简介 |
| --- | --- |
| [GetIsHasSingPlayerGuide](#getishassingplayerguide) 🔒 | 💡 获取是否存在单人玩家引导 |
| [GetIsInSingPlayerGuide](#getisinsingplayerguide) 🔒 | 💡 获取当前是否正处于单人玩家引导中 |
| [SetSingPlayerGuide](#setsingplayerguide) 🔒 | 💡 设置单人玩家引导配置 |
| [SetTaskCfg](#settaskcfg) 🔒 | 💡 设置任务配置 |
| [SetTaskChainCfg](#settaskchaincfg) 🔒 | 💡 设置任务链配置 |
| [OpenMainTaskForTaskID](#openmaintaskfortaskid) 🔒 | 💡 打开主线任务追踪面板 |
| [AddPlayerInitTaskChain](#addplayerinittaskchain) 🔒 | 💡 添加玩家初始化任务链 |
| [CloseNativePlayerGuide](#closenativeplayerguide) 🔒 | 💡 关闭原生玩家引导 |
| [ShowPassGuideMessageBox](#showpassguidemessagebox) 🔒 | 💡 弹出引导通过确认框 |
| [StartTaskChain](#starttaskchain) 🔒 | 💡 开始任务链 |
| [StopTaskChain](#stoptaskchain) 🔒 | 💡 停止任务链 |
| [NextTask](#nexttask) 🔒 | 💡 使指定玩家推进到下一个任务 |
| [PassSingPlayerGuide](#passsingplayerguide) 🔒 | 💡 跳过单人玩家引导 |
| [PassTaskChain](#passtaskchain) 🔒 | 💡 通过（跳完）指定任务链 |

## 详细接口

## GetIsHasSingPlayerGuide [​](#getishassingplayerguide)

`Task:GetIsHasSingPlayerGuide()`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否存在单人玩家引导；GameTaskMgr 不可用时返回 false

- 该方法的其他说明：
  获取是否存在单人玩家引导。调用 `GameTaskMgr:GetIsHasSingPlayerGuide()` 判断当前关卡是否配置了单人引导，任务管理器不可用时返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取是否存在单人玩家引导
    Task:GetIsHasSingPlayerGuide()
```


## GetIsInSingPlayerGuide [​](#getisinsingplayerguide)

`Task:GetIsInSingPlayerGuide()`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 当前是否处于单人玩家引导中；GameTaskMgr 不可用时返回 false

- 该方法的其他说明：
  获取当前是否正处于单人玩家引导中。调用 `GameTaskMgr:GetIsInSingPlayerGuide()`，任务管理器不可用时返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取当前是否正处于单人玩家引导中
    Task:GetIsInSingPlayerGuide()
```


## SetSingPlayerGuide [​](#setsingplayerguide)

`Task:SetSingPlayerGuide(name, cfg)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - name: [**`string`**](../enums.md#lua_type) 单人玩家引导的名称
  - cfg: [**`table`**](../enums.md#lua_type) 单人引导配置表（透传给 GameTaskMgr）

- 参数结构说明：

  **`cfg`**

  `cfg` 为单人引导配置表（`GameTaskMgr:SetSingPlayerGuide` 解释）：

  ```lua
  Task:SetSingPlayerGuide("guide1", { })
  ```

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否成功设置（GameTaskMgr 不可用时返回 false）

- 该方法的其他说明：
  设置单人玩家引导配置。调用 `GameTaskMgr:SetSingPlayerGuide(name, cfg)` 写入单人引导配置；任务管理器可用即返回 true（不校验 `name`/`cfg` 是否为空）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置单人玩家引导配置
    local result = Task:SetSingPlayerGuide("guideName", {})
    print(result)
```

**参数说明**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `name` | string | 单人引导名称 |
| `cfg` | table | 单人引导配置表（透传给 `GameTaskMgr`） |

调用 `GameTaskMgr:SetSingPlayerGuide(name, cfg)` 写入**单人玩家引导**配置。源码只判断 `GameTaskMgr` 是否存在，**不校验 `name`/`cfg` 是否为空**，因此需自行保证参数有效。

```lua
local ok = Task:SetSingPlayerGuide("guide_1", { finish = true })
```

> ⚠️ 属未登记的内部接口；`cfg` 字段由引擎内部约定，源码未暴露，建议以实测为准。


## SetTaskCfg [​](#settaskcfg)

`Task:SetTaskCfg(name, cfg)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - name: [**`string`**](../enums.md#lua_type) 任务名称
  - cfg: [**`table`**](../enums.md#lua_type) 任务配置表（透传给 GameTaskMgr）

- 参数结构说明：

  **`cfg`**

  `cfg` 为任务配置表，由 `GameTaskMgr:SetTaskCfg` 解释，字段取决于任务类型
  （任务编辑器导出的配置即为该结构）；建议直接用编辑器导出结果，不要手写未知字段：

  ```lua
  local cfg = { }   -- 用任务编辑器导出的配置表替换
  Task:SetTaskCfg("task1", cfg)
  Task:StartTaskChain(Player:GetHostUin(), "chain1")
  ```

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否成功设置（name/cfg 为空或 GameTaskMgr 不可用时返回 false）

- 该方法的其他说明：
  设置任务配置。调用 `GameTaskMgr:SetTaskCfg(name, cfg)` 注册或覆盖名为 `name` 的任务配置；`name` 或 `cfg` 为空、任务管理器不可用时返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
-- cfg 由任务编辑器导出，字段随任务类型变化
local cfg = { }

if Task:SetTaskCfg("task1", cfg) then
    Task:StartTaskChain(Player:GetHostUin(), "chain1")
end
```


## SetTaskChainCfg [​](#settaskchaincfg)

`Task:SetTaskChainCfg(name, cfg)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - name: [**`string`**](../enums.md#lua_type) 任务链名称
  - cfg: [**`table`**](../enums.md#lua_type) 任务链配置表（可含 tasks 数组、type、varid 等字段）

- 参数结构说明：

  **`cfg`**

  `cfg` 为任务链配置表（`GameTaskMgr:SetTaskChainCfg` 解释），决定链内任务顺序与跳转：

  ```lua
  Task:SetTaskChainCfg("chain1", { })   -- 用编辑器导出的任务链配置替换
  ```

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否成功设置（name/cfg 为空或 GameTaskMgr 不可用时返回 false）

- 该方法的其他说明：
  设置任务链配置。调用 `GameTaskMgr:SetTaskChainCfg(name, cfg)` 注册或覆盖任务链配置（`cfg` 可含 tasks 数组、type、varid 等字段）；`name` 或 `cfg` 为空时返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置任务链配置
    local result = Task:SetTaskChainCfg("chainName", {tasks={}, type=0, varid=0})
    print(result)
```

**参数说明**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `name` | string | 任务链名称 |
| `cfg` | table | 任务链配置表，可含 `tasks`（数组）、`type`、`varid` 等字段 |

调用 `GameTaskMgr:SetTaskChainCfg(name, cfg)` 注册/覆盖任务链配置；`name` 或 `cfg` 为空时直接返回 false。

```lua
local ok = Task:SetTaskChainCfg("chain_1", {
    tasks = { "task_1", "task_2" },
    type = 0,
    varid = 0,
})
```

> ⚠️ 属未登记的内部接口；`cfg` 的完整字段由引擎内部约定，源码未暴露。


## OpenMainTaskForTaskID [​](#openmaintaskfortaskid)

`Task:OpenMainTaskForTaskID(taskID)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - taskID: [**`number`**](../enums.md#lua_type) 主线任务ID（源码中未实际使用，仅触发任务追踪面板）

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) 无返回值（触发主界面任务追踪按钮，taskID 参数未被使用）

- 该方法的其他说明：
  打开主线任务追踪面板。内部调用 `AdventureMode_OperCtrlPanel`（参数为 `1` 与 `TaskTrackCtrl_trackBtnClick`）触发主界面任务追踪按钮；`taskID` 参数在源码中实际未被使用。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 打开主线任务追踪面板
    Task:OpenMainTaskForTaskID(0)
```

打开主界面**任务追踪面板**（等价于点击任务追踪按钮）。源码函数体为 `AdventureMode_OperCtrlPanel(1, "TaskTrackCtrl_trackBtnClick")`，**`taskID` 参数并未被使用**——即无论传入哪个任务ID，表现相同。

```lua
Task:OpenMainTaskForTaskID(0)
```

> ⚠️ 属未登记的内部接口；`taskID` 为占位参数，切勿依赖其定位具体任务。


## AddPlayerInitTaskChain [​](#addplayerinittaskchain)

`Task:AddPlayerInitTaskChain(name)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - name: [**`string`**](../enums.md#lua_type) 玩家初始化任务链的名称/资源名

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否成功添加（name 为空或 GameTaskMgr 不可用时返回 false）

- 该方法的其他说明：
  添加玩家初始化任务链。向 `GameTaskMgr` 注册一条玩家初始化任务链，需传入任务链名称 `name`；`name` 为空或任务管理器不可用时返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 添加玩家初始化任务链
    local result = Task:AddPlayerInitTaskChain("PlayerInitTask")
    print(result)
```

**参数说明**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `name` | string | 玩家初始化任务链的名称（资源名），为空则直接返回 false |

向 `GameTaskMgr:AddPlayerInitTaskChain(name)` 注册一条「玩家初始化」任务链（玩家进服/初始化时自动执行的任务链）。

```lua
local ok = Task:AddPlayerInitTaskChain("PlayerInitTask")
print("add player init chain:", ok)
```

> ⚠️ 本方法未登记进官方 API 白名单（`DevApiCfg`），属服务层内部接口；调用前建议确认运行环境是否暴露 `Task` 服务。


## CloseNativePlayerGuide [​](#closenativeplayerguide)

`Task:CloseNativePlayerGuide()`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否成功关闭（GameTaskMgr 不可用时返回 false）

- 该方法的其他说明：
  关闭原生玩家引导。调用 `GameTaskMgr:CloseNativePlayerGuide()` 关闭引擎内置的新手引导流程，成功返回 true，任务管理器不可用时返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 关闭原生玩家引导
    Task:CloseNativePlayerGuide()
```

调用 `GameTaskMgr:CloseNativePlayerGuide()` 关闭引擎**原生（内置）玩家引导**流程，无参数；任务管理器存在即返回 true。

> ⚠️ 属未登记的内部接口，能否调用取决于运行环境 / 版本。


## ShowPassGuideMessageBox [​](#showpassguidemessagebox)

`Task:ShowPassGuideMessageBox(tips, okFn, cancellFn)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - tips: [**`string`**](../enums.md#lua_type) 确认框正文提示文本
  - okFn: [**`function`**](../enums.md#lua_type) 点击「确定」时执行的回调
  - cancellFn: [**`function`**](../enums.md#lua_type) 点击「取消」时执行的回调

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) 无返回值（结果通过 okFn / cancellFn 回调反馈）

- 该方法的其他说明：
  弹出引导通过确认框。内部调用 `MessageBox(5, tips, cb)`，`tips` 为提示文本；点「确定」执行 `okFn`，点「取消」执行 `cancellFn`（两回调均以 `pcall` 保护）。无返回值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
Task:ShowPassGuideMessageBox(
    "新手引导已完成，是否继续？",
    function() print("玩家选择继续") end,
    function() print("玩家取消") end
)
```

**参数说明**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `tips` | string | 确认框正文文本（为空按空串处理） |
| `okFn` | function | 点击「确定」时执行（以 `pcall` 保护） |
| `cancellFn` | function | 点击「取消」时执行（以 `pcall` 保护） |

内部调用 `MessageBox(5, tips, cb)` 弹出确认框；根据点击的按钮（`left`=确定 / `right`=取消）分别触发对应回调。**无返回值**，结果经回调反馈。

```lua
Task:ShowPassGuideMessageBox("是否跳过新手引导？", function()
    print("已确认")
end, function()
    print("已取消")
end)
```

> ⚠️ 属未登记的内部接口；`MessageBox` 类型 `5` 对应的按钮布局由引擎决定。


## StartTaskChain [​](#starttaskchain)

`Task:StartTaskChain(playerId, name)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerId: [**`number`**](../enums.md#lua_type) 目标玩家的迷你号(Uin)或对象ID
  - name: [**`string`**](../enums.md#lua_type) 要开始的任务链名称

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) 无返回值（转发给玩家 Task 组件的 StartTaskChain）

- 该方法的其他说明：
  开始任务链。取玩家 `Task` 组件（不存在则自动 `AddComponent(Task)`）调用 `StartTaskChain(name)` 开始指定任务链；玩家不存在时不生效。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

Task:StartTaskChain(playerid, "chain1")   -- 开始任务链
Task:NextTask(playerid, "chain1", true)   -- 推进到下一个任务（true = 视为完成）
```

**参数说明**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `playerId` | number | 目标玩家的迷你号(Uin)或对象ID |
| `name` | string | 要开始的任务链名称 |

取玩家对象上的 `Task` 组件，**若不存在会自动 `AddComponent("Task")`**，再调用其 `StartTaskChain(name)` 开始任务链。玩家不存在时不生效（无返回值）。

```lua
Task:StartTaskChain(playerId, "chain_1")
```

> ⚠️ 属未登记的内部接口；自动挂载组件是 `StartTaskChain` 独有的行为（`PassTaskChain`/`StopTaskChain` 不会自动挂载）。


## StopTaskChain [​](#stoptaskchain)

`Task:StopTaskChain(playerId, name)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerId: [**`number`**](../enums.md#lua_type) 目标玩家的迷你号(Uin)或对象ID
  - name: [**`string`**](../enums.md#lua_type) 要停止的任务链名称

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) 无返回值（转发给玩家 Task 组件的 StopTaskChain）

- 该方法的其他说明：
  停止任务链。取玩家 `Task` 组件调用 `StopTaskChain(name)` 停止指定任务链；玩家或任务组件不存在时不生效。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 停止任务链
    Task:StopTaskChain(0, "chainName")
```

**参数说明**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `playerId` | number | 目标玩家的迷你号(Uin)或对象ID |
| `name` | string | 要停止的任务链名称 |

取玩家 `Task` 组件调用 `StopTaskChain(name)`，停止该玩家身上的指定任务链。玩家或组件不存在时不生效（无返回值）。

> ⚠️ 属未登记的内部接口。


## NextTask [​](#nexttask)

`Task:NextTask(playerId, name, isFinish)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerId: [**`number`**](../enums.md#lua_type) 目标玩家的迷你号(Uin)或对象ID
  - name: [**`string`**](../enums.md#lua_type) 要推进到的目标任务名
  - isFinish: [**`boolean`**](../enums.md#lua_type) 是否把当前任务标记为已完成

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) 无返回值（转发给玩家 Task 组件的 NextTask）

- 该方法的其他说明：
  使指定玩家推进到下一个任务。按 `name` 指定的任务名，取玩家身上的 `Task` 组件调用其 `NextTask(name, isFinish)`；`isFinish` 表示当前任务是否已完成。玩家或任务组件不存在时不生效。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 使指定玩家推进到下一个任务
    Task:NextTask(0, "taskName", true)
```

**参数说明**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `playerId` | number | 目标玩家的迷你号(Uin)或对象ID |
| `name` | string | 要推进到的任务名 |
| `isFinish` | boolean | 是否把**当前**任务标记为已完成 |

内部经 `Service.GameObject:FindGameObject(playerId)` 取玩家，再调其 `Task` 组件的 `NextTask(name, isFinish)`。玩家或组件不存在时不生效（无返回值）。

```lua
Task:NextTask(playerId, "task_2", true)
```

> ⚠️ 属未登记的内部接口；`playerId`/`name` 任一为空时不执行。


## PassSingPlayerGuide [​](#passsingplayerguide)

`Task:PassSingPlayerGuide()`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否成功跳过（GameTaskMgr 不可用时返回 false）

- 该方法的其他说明：
  跳过单人玩家引导。调用 `GameTaskMgr:PassSingPlayerGuide()` 直接通过（跳过）单人引导流程，成功返回 true，任务管理器不可用时返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 跳过单人玩家引导
    Task:PassSingPlayerGuide()
```


## PassTaskChain [​](#passtaskchain)

`Task:PassTaskChain(playerId, name)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerId: [**`number`**](../enums.md#lua_type) 目标玩家的迷你号(Uin)或对象ID
  - name: [**`string`**](../enums.md#lua_type) 要跳过的任务链名称

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) 无返回值（转发给玩家 Task 组件的 PassTaskChain）

- 该方法的其他说明：
  通过（跳完）指定任务链。取玩家 `Task` 组件调用 `PassTaskChain(name)` 使该玩家跳完名为 `name` 的任务链；玩家或任务组件不存在时不生效。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 通过（跳完）指定任务链
    Task:PassTaskChain(0, "chainName")
```

**参数说明**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `playerId` | number | 目标玩家的迷你号(Uin)或对象ID |
| `name` | string | 要跳过的任务链名称 |

取玩家 `Task` 组件调用 `PassTaskChain(name)`，使该玩家**整体跳完**指定任务链。玩家或组件不存在时不生效（无返回值）。另有 `PassSingPlayerGuide` 用于跳过单人引导。

> ⚠️ 属未登记的内部接口。
