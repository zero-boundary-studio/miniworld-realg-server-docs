# realG 管理器（UGCGetInst）

realG 服务端通过 `UGCGetInst("<ClassName>")` 访问框架管理器单例。管理器比 `ServiceEnv.*` 更底层，适合做脚本环境、对象、事件、资源等运行时集成；直接修改其内部字段可能破坏运行状态。

## 1. 管理器目录

`UGCClassList` 当前注册约 72 个类。下表中“常用”表示服务端玩法/脚本集成中较常接触的类；未列出或标为内部的类，多数是编辑器、资源上传、动作/运动或变量内部实现，按需在源码中查。

> 注意：本表是“类/管理器”目录，不是所有类都能用 `UGCGetInst` 取单例。只有实现了 `GetInst` 的类才支持 `UGCGetInst`；变量类（如 `VarArray`、`VarMap`、`VarTable`）、`Action*` 等通常没有 `GetInst`，需用 `UGCClassList.X.instance()`（若该类提供）或按源码构造。

| 管理器/类名 | 用途 | 备注 |
| --- | --- | --- |
| `ScriptEnvMgr` | 脚本环境、服务 API 包装、枚举注入、脚本/组件加载 | 常用 |
| `ComponentsMgr` | 组件定义/脚本加载、组件信息与属性结构 | 常用 |
| `GameObjectMgr` | 对象注册、对象/方块/UI 查询、事件分发、自定义事件 | 常用 |
| `DataSycMgr` | 主机-客户端数据同步、结果回传 | 常用 |
| `UGCEventMgr` | 事件适配与实例方法调用 | 常用 |
| `LogicTriggerMgr` | 道具/UI 等触发器事件注册与处理 | 常用 |
| `UGCMgr` | UGC 运行时状态（当前地图、编辑/运行模式、安全模式） | 与全局 `UGCLuaMgr` 同一实例 |
| `UGCRunTime` | 运行时初始化、Host 判断、运动同步追踪 | 常用 |
| `WorldRuleMgr` | 世界规则与世界对象 | 常用 |
| `ScriptLog` | 脚本日志/调试日志 | 常用 |
| `UIObjectMgr` | UI 对象管理 | 常用 |
| `RankingMgr` | 排行榜 | 云服玩法 |
| `VarMgr` / `VarArray` / `VarMap` / `VarTable` | 变量数据管理（对应 Data/Array/Map/Table） | 常用 |
| `AreaMgr` / `TimerMgr` / `SaveDataMgr` | 区域/计时器/存档数据 | 常用 |
| [`PlanetMgr`](managers/PlanetMgr.md) | 星球对象、世界预制件缓存、进出星球/编辑运行模式 | 多星球地图 |
| `RuleMgr` / `ComponentMountRule` | 组件挂载/规则 | 内部 |
| [`UnloadedChunkMutationMgr`](managers/UnloadedChunkMutationMgr.md) | 未加载区块的变更任务、生成/删除与存档结算 | 内部 |
| [`UGCResourceServer`](managers/UGCResourceServer.md) / [`UGCResourceServerV3`](managers/UGCResourceServerV3.md) / [`UGCResourceCopyTaskMgr`](managers/UGCResourceCopyTaskMgr.md) / [`UGCResourceFolder`](managers/UGCResourceFolder.md) / [`UGCResourceStatic`](managers/UGCResourceStatic.md) | 云资源上传/下载/复制、文件夹与静态统计 | 内部 |
| [`UGCMapResource`](managers/UGCMapResource.md) / [`UGCMapResourceMgr`](managers/UGCMapResourceMgr.md) / [`UGCMapResourceUpload`](managers/UGCMapResourceUpload.md) / [`UGCMapResourceImport`](managers/UGCMapResourceImport.md) | 地图资源、资源管理/上传/导入 | 内部 |
| `McpServer` / `ToolRegistry` / `HttpListener` / `JsonRpcRouter` / `SchemaExporter` | 编辑器 MCP / JSON-RPC / Schema 导出 | 工具链 |
| [`ActionBase`](managers/ActionBase.md) / [`ActionPath`](managers/ActionPath.md) / [`ActionCircle`](managers/ActionCircle.md) / [`ActionLine`](managers/ActionLine.md) / [`ActionPendulum`](managers/ActionPendulum.md) / [`ActionScale`](managers/ActionScale.md) / [`MotionTask`](managers/MotionTask.md) | 动作/运动任务 | 组件运动器 |
| [`TerrainLogicSubMap`](managers/TerrainLogicSubMap.md) / [`TerrainLogicTree`](managers/TerrainLogicTree.md) / [`TerrainLogicTreeNode`](managers/TerrainLogicTreeNode.md) | 地形逻辑 | 内部 |
| `VarBase` / `VarNum` / `VarStrNum` / `VarBool` / `VarPos` / `VarTimer` / `VarArea` / `VarAreaArray` / `VarBlueprint` | 变量类 | 变量内部 |
| `GameTask` / `GameTaskMgr` / `GameTaskClientCtrl` | 游戏任务 | 任务内部 |
| `GameObject` / `WorldObject` / `BlockObject` / `PlanetObject` / `EffectBase` / `Task` | 对象/组件基类 | 类定义 |
| `Scheduler` / `Area` / `AutoTestLogMgr` / `ReportBluePrintMgr` / `GameBaseSetLoad` / `ResourceDataMgr` / `ResourceCloudData` / `UGCRemoteConfig` | 其他运行时/编辑器内部类 | 按需查源码 |

> 以 `UGCClassList` 实际内容为准；版本更新可能增删类。`UGCGetInst` 找不到类时返回 `nil`；类没有 `GetInst` 时会报错。


## 2. ScriptEnvMgr

- 获取：`local envMgr = UGCGetInst("ScriptEnvMgr")`
- 职责：维护 `scriptEnvList`（按模组/运行环境缓存的脚本环境）、`services`/`servicesDev`（`ServiceEnv` 的来源）、枚举注入、组件/脚本加载和调试信息。
- 关键字段：`services`、`servicesDev`、`scriptEnvList`、`scriptEnum`、`envOfficial`、`exportData`、`worldObject`。

### 常用方法

| 方法 | 参数 | 返回 | 说明 |
| --- | --- | --- | --- |
| `GetInst(isNotCreate)` | `isNotCreate:boolean` | `table/nil` | 取单例；`isNotCreate=true` 时不存在则返回 nil |
| `GetServices(name)` | `name:string` | `table/nil` | 取 `ServiceEnv` 的某个模块（包装 API 表） |
| `GetScriptFenv(modId, scriptSourceType, evnType)` | `modId:string/nil`、`scriptSourceType`、`evnType` | `table` | 取/创建脚本环境（脚本里看到的只读 fenv）；`modId=nil` 表示本图 |
| `GetScriptFenvEnv(scriptEnv)` | `scriptEnv:table` | `table/nil` | 由脚本环境反查内部 env 表 |
| `CompileScript(content, name)` | `content:string`、`name:string` | `function/nil, err` | 编译脚本（内部走 `SecurityMgr:CompileUgcScript`） |
| `LoadLuaScript(luascript, name, scriptSourceType, modId)` | 脚本源码/名称等 | 无 | 编译并在 UGC 脚本环境中执行 |
| `LoadComponent(componentName, luascript, displayName, scriptSourceType, modId, evnType)` | 组件名/源码/显示名等 | `table/nil` | 加载组件定义，返回组件表 |
| `AddEnums(name, enums, modId, isOfficial, evnType)` | 名称/枚举表/模组/是否官方/环境 | `table` | 注入枚举到脚本环境；也被 `ScriptEnvMgr:AddEnumToFenv` 使用 |
| `RemoveEnum(name, modId, evnType)` | 名称/模组/环境 | 无 | 从脚本环境移除枚举 |
| `SetWorldObject(worldObject)` | 世界对象 | 无 | 设置当前世界对象（`GetWorld()` 返回值） |
| `GetThreadPool()` | 无 | `table` | 触发器线程池 |
| `IsOpenDebug()` | 无 | `boolean` | 调试是否开启 |
| `OnClear()` | 无 | 无 | 清空脚本环境（切图/重载时）；会重建环境并清空导出数据 |

### 示例

```lua
local envMgr = UGCGetInst("ScriptEnvMgr")

-- 取本图（local map）的脚本环境
local scriptEnv = envMgr:GetScriptFenv(nil, nil)
local env = envMgr:GetScriptFenvEnv(scriptEnv)

print(type(scriptEnv), type(env))

-- 直接取包装后的 Chat 服务
local Chat = envMgr:GetServices("Chat")
Chat:SendSystemMsg("hello from envMgr")
```

```lua
-- 在 realG 中编译一段组件脚本源码，并在 UGC 脚本环境里执行
local envMgr = UGCGetInst("ScriptEnvMgr")
local env = envMgr:GetScriptFenv(nil, nil)
local fn, err = envMgr:CompileScript("return { ok = true }", "=demo")
if fn then
    setfenv(fn, env)
    local ok, tbl = pcall(fn)
    print(ok, type(tbl), tbl and tbl.ok)
else
    print(err)
end
```

> `GetScriptFenv` 返回的 `scriptEnv` 本身带只读元表；`GetScriptFenvEnv` 返回内部 env（可写），写入内部 env 会改变该脚本环境的全局表。此操作属于底层行为，修改前请确认影响范围。


## 3. UGCEventMgr

- 获取：`local evMgr = UGCGetInst("UGCEventMgr")`
- 职责：把触发器/事件配置中的“实例 + 方法名”适配成函数调用。

| 方法 | 参数 | 返回 | 说明 |
| --- | --- | --- | --- |
| `UGCInstFuncCall(InstName, membFuncName, ...)` | 实例类名、方法名、变参 | 方法返回值 | 通过 `UGCGetInst(InstName)` 取单例并调用其方法 |
| `InstFuncCall(InstName, membFuncName, ...)` | 实例名、方法名、变参 | 方法返回值 | 先 `GetInst(InstName)`，再查 `_G[InstName]`；适合旧式全局实例 |
| `AdaptEmit(tMsgHandlerInfo, tMsg, tParam)` | 处理器信息表、消息路径、参数 | 无 | 按 `tMsgHandlerInfo` 的实例/方法链和 `tMsg` 的全局字段路径调用事件处理器（内部事件配置用） |
| `GetInst()` / `Init()` / `RegEvent()` | 无 | 实例/无 | 生命周期方法，一般由框架调用 |

```lua
local evMgr = UGCGetInst("UGCEventMgr")

-- 通过单例调用方法
print(evMgr.UGCInstFuncCall("ScriptEnvMgr", "IsOpenDebug"))

-- 等价于 UGCGetInst("UGCMgr"):GetCurOwid()
print(evMgr.UGCInstFuncCall("UGCMgr", "GetCurOwid"))
```

> `AdaptEmit` 没有在游戏脚本中找到直接调用点，属于事件系统内部适配；业务脚本不建议手动构造它的参数。

## 4. LogicTriggerMgr

- 获取：`local ltm = UGCGetInst("LogicTriggerMgr")`
- 职责：处理道具使用、UI 显示/隐藏、投掷物命中等触发器逻辑（`registEvents` 表）。

| 方法/字段 | 参数 | 返回 | 说明 |
| --- | --- | --- | --- |
| `isRun` | — | `boolean` | 是否运行事件处理 |
| `registEvents` | — | `table` | 事件名到处理函数的映射，当前包括 `UI.Show`、`UI.Hide`、`Player.UseItem`、`Actor.UseItem`、`Player.EatItem`、`Projectile.HitActor`、`Emitter.HitActor`、`Projectile.HitBlock`、`ItemUseEffect.Charge`、`Timeline.StatusScript`、`Item.HitBlock` |
| `SetIsRun(isRun)` | `boolean` | 无 | 设置处理开关 |
| `OnTriggerEvent(objid, event, ...)` | 对象 ID、事件名、事件参数 | 无 | 按 `registEvents[event]` 调用处理函数 |
| `RegistEvent()` | 无 | 无 | 重建/注册 `registEvents`（需要先设置 `isRun`） |
| `OnEnterWorld/OnLeaveWorld/OnDestroyWorld` | 无 | 无 | 世界生命周期 |

```lua
local ltm = UGCGetInst("LogicTriggerMgr")
ltm:SetIsRun(true)

-- 手动触发一次“显示 UI”的内部事件（请替换为真实 uiid 后再执行）
-- ltm:OnTriggerEvent(ServiceEnv.Player:GetHostUin(), "UI.Show", "shop_panel")
```

> 这些事件主要供触发器/组件运行时的“使用道具”“显示界面”等节点使用；普通玩法事件请用 `GameVM.ScriptSupportEvent`。

## 5. UGCMgr（UGCLuaMgr）

- 获取：`local ugcMgr = UGCGetInst("UGCMgr")`
- 同一个实例也暴露为全局 `UGCLuaMgr`（`UGCGetInst("UGCMgr") == UGCLuaMgr` 实测为 true）。
- 字段：`curWid`、`hasEnterWorld`、`remoteIsTool3`、`isSafeMode`、`lastTime`、`mgrList`、`mcpTickDisabled`、`rankingMgr`、`worldBluePrintMgr`。

| 方法 | 参数 | 返回 | 说明 |
| --- | --- | --- | --- |
| `GetCurOwid()` | 无 | `number` | 当前地图/世界 ID |
| `GetCurWorldOpenCode()` | 无 | `number` | 当前地图开放码 |
| `CurWorldIsTool3(SwitchForceFalse)` | `boolean/nil` | `boolean` | 当前地图是否 UGC 3.0 工具地图 |
| `SetRemoteIsTool3(isTool3)` | `boolean` | 无 | 设置远端工具标志 |
| `GetWorldUin(wdesc)` | 世界描述 | `number` | 世界/地图的 Uin |
| `IsTempMap(wdesc)` | 世界描述 | `boolean` | 是否临时地图 |
| `GetIsRunScriptInEditMode()` | 无 | `boolean` | 编辑模式是否运行脚本 |
| `SetIsSafeMode(flag)` | `boolean` | 无 | 设置安全模式 |
| `IsInternalUgcTest()` | 无 | `boolean` | 是否内部 UGC 测试 |
| `EditorToolOpen()` | 无 | 无 | 编辑器工具打开处理 |
| `OnToEditEnter()` / `OnToEditLeave()` | 无 | 无 | 编辑模式切换回调 |

```lua
local ugcMgr = UGCGetInst("UGCMgr")
print(ugcMgr:GetCurOwid(), ugcMgr:CurWorldIsTool3(), ugcMgr.hasEnterWorld)
```

## 6. GameObjectMgr

- 获取：`local goMgr = UGCGetInst("GameObjectMgr")`
- 职责：对象注册/查询、对象事件与自定义事件分发。

| 方法 | 参数 | 返回 | 说明 |
| --- | --- | --- | --- |
| `GetGameObject(id)` | 对象 ID | `GameObject/nil` | 取 UGC 对象（世界对象/实体等）；实测主机玩家 Uin 可取得 table |
| `GetBlockObject(id)` | 方块对象 ID | `GameObject/nil` | 取方块对象 |
| `GetUIObject(id)` | UI 对象 ID | `GameObject/nil` | 取 UI 对象 |
| `GetPlanetObject(id)` | 星球对象 ID | `GameObject/nil` | 取星球对象 |
| `GetWorld()` | 无 | `WorldObject/nil` | 取当前世界对象 |
| `IsHost()` | 无 | `boolean` | 当前是否主机 |
| `IsSafeMode()` | 无 | `boolean` | 是否安全模式 |
| `IsRunMode()` | 无 | `boolean` | 是否运行模式 |
| `IsNotResetScene()` | 无 | `boolean` | 是否不重置场景 |
| `RegTriggerEvent(eventType, obj, isActorEvent, exparam)` | 事件名、对象、是否 Actor 事件、额外参数 | 无 | 为对象注册触发器事件监听 |
| `OnTriggerEvent(eventType, params, isRef)` | 事件名、参数表、是否引用 | 无 | 分发一次触发器事件（引擎/触发器调用） |
| `PushCustomEvent(eventType, ...)` | 事件名、变参 | 无 | 发送自定义事件（异步） |
| `PushCustomEventSync(eventType, ...)` | 事件名、变参 | 无 | 发送自定义事件（同步） |
| `TriggerCustomEvent(eventType, msg, isAsync)` | 事件名、消息数据、是否异步 | 无 | 触发自定义事件监听 |
| `RemoveObjEvents(obj)` | 对象 | 无 | 移除对象的全部事件 |
| `GetChildrenRecursive(gameObj, list)` | 对象、结果表 | `table` | 递归收集子对象 |

```lua
local goMgr = UGCGetInst("GameObjectMgr")
local host  = ServiceEnv.Player:GetHostUin()

local go = goMgr:GetGameObject(host)
print(goMgr:IsHost(), type(go), type(goMgr:GetWorld()))

-- 自定义事件：用 ScriptSupportEvent 监听，GameObjectMgr 发送
local ev = GameVM.ScriptSupportEvent
ev:addCustomEventFunc("MyEvent", function(msg)
    print("custom event:", msg)
end)
goMgr:PushCustomEvent("MyEvent", 1, 2)
```

> `PushCustomEvent` 的监听端使用 `ScriptSupportEvent` 的自定义事件表（`addCustomEventFunc` / `triggerCustomEvent`）；普通触发器事件请用 `ScriptSupportEvent:registerEvent`。

## 7. ComponentsMgr

- 获取：`local cmpMgr = UGCGetInst("ComponentsMgr")`
- 职责：组件/脚本定义加载、组件信息与属性结构、脚本保存/导出、组件删除等。

| 方法 | 参数 | 返回 | 说明 |
| --- | --- | --- | --- |
| `GetComponentInfo(name)` | 组件 ID | `table/nil` | 取组件的 `scriptInfo` 元数据 |
| `GetAllComponentInfo()` | 无 | `table` | 全部组件信息 |
| `GetComponentDefault(name)` | 组件 ID | `table/nil` | 组件各属性的默认值表 |
| `GetComponentPropertyInfo(cmpName, property, isIgnoreArray, isIgnoreRead)` | 组件名、属性名、忽略数组、忽略只读 | `table/nil` | 取单个属性信息（`property` 为 nil 时返回属性列表） |
| `GetComponentFnInfo(cmpName, fnName, isIgnoreVoidReturn, isIgnoreReadOnly)` | 组件名、函数名、忽略无返回、忽略只读 | `table/nil` | 取组件函数信息 |
| `GetScriptCode(name)` | 脚本组件 ID | `string/nil` | 读取 ScriptDev 组件的源码 |
| `CheckCmpCode(codeStr)` | 源码字符串 | `boolean, string` | 编译并在 UGC 脚本环境试跑，返回是否通过及错误信息 |
| `RemoveComponent(name)` | 组件名 | 无 | 删除可删除的组件（同时处理资源引用） |
| `SaveScript(name, code, selectType, displayName)` | 组件名、源码、选择类型、显示名 | 无 | 保存 ScriptDev 组件源码（编辑器用） |
| `IsCanEdit(name)` | 组件名 | `boolean` | 是否可编辑 |
| `IsCanRunOnRemote(cmpName)` | 组件名 | `boolean` | 是否可在远端运行 |
| `IsOfficeCmp(cmpName)` | 组件名 | `boolean` | 是否官方组件 |

```lua
local cmpMgr = UGCGetInst("ComponentsMgr")

local info = cmpMgr:GetComponentInfo("MyComponent")
print(type(info), info and info.displayName)

local ok, err = cmpMgr:CheckCmpCode([[
local Script = {}
function Script:OnStart() end
return Script
]])
print(ok, err)

local code = cmpMgr:GetScriptCode("MyComponent")
print(type(code))
```

> 这些接口主要用于编辑器/脚本资源管理。运行中的玩法脚本修改组件源码或删除组件前，请确认当前地图的存档/运行状态允许。

## 8. UGCRunTime

- 获取：`local rt = UGCGetInst("UGCRunTime")`
- 字段：`serverTimeDiff`、`syncList`、`syncTimeSuccess`、`checkServerNum`、`motionSessionEpoch`。

| 方法 | 参数 | 返回 | 说明 |
| --- | --- | --- | --- |
| `IsHost()` | 无 | `boolean` | 当前是否主机（实测为 true） |
| `GetLocalTime()` | 无 | `number` | 本地时间 |
| `IsMotionSyncTraceEnabled()` | 无 | `boolean` | 是否开启动同步追踪 |
| `Load()` / `Unload()` | 无 | 无 | 运行时加载/卸载 |
| `OnTick(sec)` / `OnUpdate(dt)` | 时间 | 无 | 运行时 tick/update |

```lua
local rt = UGCGetInst("UGCRunTime")
print(rt:IsHost(), rt:GetLocalTime())
```

## 9. UGCGetInst 的错误用法

```lua
-- UGCGetInst 只对实现了 GetInst 的类有效
local varArray = UGCGetInst("VarArray")   -- 报错：attempt to call method 'GetInst' (a nil value)
```

此时可以检查类表：

```lua
local cls = UGCClassList.VarArray
print(type(cls), type(cls and cls.instance))
-- 需要实例时：
local arr = cls and cls.instance and cls.instance()
```

## 10. 补充类详情

以下类已展开为单独页面，包含字段、方法列表、参数、返回值、源码行号与调用示例：

- 管理器：`PlanetMgr`、`UnloadedChunkMutationMgr`
- 资源：`UGCResourceServer`、`UGCResourceServerV3`、`UGCResourceCopyTaskMgr`、`UGCResourceFolder`、`UGCResourceStatic`、`UGCMapResource`、`UGCMapResourceMgr`、`UGCMapResourceUpload`、`UGCMapResourceImport`
- 动作/运动：`ActionBase`、`ActionPath`、`ActionCircle`、`ActionLine`、`ActionPendulum`、`ActionScale`、`MotionTask`
- 地形逻辑：`TerrainLogicSubMap`、`TerrainLogicTree`、`TerrainLogicTreeNode`

索引与获取方式见 [`managers/README.md`](managers/README.md)。这些页面以源码中的方法名/字段名和调用关系推断说明，并标注了源码行号；属于内部接口，直接调用前请先确认运行时状态。
