# 模块导入与调用方式（realG）

本页说明在 realG 里如何拿到 UGC API、触发器 VM API 和内部管理器。

## 1. UGC 服务模块

### 1.1 推荐：`ServiceEnv.<Module>`

`ServiceEnv` 是框架构建的 UGC API 包装表（由 `ScriptEnvMgr` 初始化），带权限/限频/日志包装，与 UGC 环境里直接使用的 `Actor`、`World` 等行为最接近。

```lua
-- 直接调用
local hour = ServiceEnv.World:GetHours()
ServiceEnv.World:SetHours(12)

local host = ServiceEnv.Player:GetHostUin()
local x, y, z = ServiceEnv.Actor:GetPosition(host)

-- 也可以先取模块
local World = ServiceEnv.World
World:SetHours(6)
```

### 1.2 原始服务表：`Service.<Module>`

`Service` 是框架服务模块本体（例如 `Service.Chat` 就是 `luascript.ugc.framework.services.Chat` 返回的同一个表），不做 `ServiceEnv` 的包装。

```lua
Service.Chat:SendSystemMsg("hello")
Service.World:SetHours(12)
```

> 仅当需要绕过 `ServiceEnv` 包装、或排查框架问题时使用。注意 `Service` 会绕过部分限频/权限/日志，可能触发警告或未定义行为。

### 1.3 变量模块 `Data.Array` / `Data.Map` / `Data.Table`

UGC 环境里 `Data.Array`、`Data.Map`、`Data.Table` 是 `Data` 的子表；realG 中同样如此：

```lua
local Array = ServiceEnv.Data.Array
local Map   = ServiceEnv.Data.Map
local Table = ServiceEnv.Data.Table

-- 与官方文档 Array:GetValue 等写法等价：
-- Array:GetValue(key)
```

## 2. 触发器 VM 模块：`GameVM.<Module>`

`GameVM` 是触发器/逻辑 VM 的服务端 API：

```lua
local Actor = GameVM.Actor
local ret, x, y, z = Actor:getPosition(ServiceEnv.Player:GetHostUin())
if ret == ErrorCode.OK then
    print(x, y, z)
end
```

- 模块清单与方法详见 [`GameVM/README.md`](GameVM/README.md)。
- `GameVM.<Module>` 是运行时单例，通常不要重新创建。
- `require("luascript.ugc.logic.api.<file>")` 返回的是 `Api*` 类表，可以 `.new()` 创建独立实例，但会失去与当前触发器 VM 的状态关联，除非你明确需要：

```lua
local ApiActor = require("luascript.ugc.logic.api.actor")
local actorApi = ApiActor.new()
local ret, x, y, z = actorApi:getPosition(host)
```

## 3. 管理器单例：`UGCGetInst`

`UGCGetInst(name)` 从 `UGCClassList` 取单例：

```lua
local envMgr  = UGCGetInst("ScriptEnvMgr")
local objMgr  = UGCGetInst("GameObjectMgr")
local goMgr   = UGCGetInst("ComponentsMgr")
local ugcMgr  = UGCGetInst("UGCMgr") -- 与全局 UGCLuaMgr 是同一实例
```

- 管理器目录与常用方法见 [`managers.md`](managers.md)。
- 同名类没有 `GetInst` 方法时，`UGCGetInst` 会报错（不是返回 nil）；可先用 `UGCClassList[name]` 检查是否存在，或直接用 `UGCClassList[name].instance()`（如果该类提供）。
- `UGCGetInst("NoSuchName")` 返回 nil，并打印 `======GetInst--NoSuchName is nil =======`。

## 4. 内部模块 `require`

realG 的 `require` 可以按虚线路径加载已打包模块：

```lua
local Chat = require("luascript.ugc.framework.services.Chat")
-- Chat == Service.Chat

local World = require("luascript.ugc.framework.services.World")
-- World == Service.World

local cjson = require("cjson")
local s = cjson.encode({ a = 1, b = "x" })
local t = cjson.decode(s)
```

常用路径：

| 路径 | 返回 |
| --- | --- |
| `luascript.ugc.framework.services.<Module>` | 该服务模块表（与 `Service.<Module>` 相同） |
| `luascript.ugc.framework.services.Services` | 加载服务定义的文件（副作用为主） |
| `luascript.ugc.logic.api.<file>` | `Api*` 类表（`actor.lua`、`player.lua` 等） |
| `luascript.ugc.logic.GameVmSupportEvent` | 事件支持的类定义文件 |
| `luascript.ugc.logic.GameVmListenMgr` | 监听管理类定义文件 |
| `luascript.ugc.logic.trigger.Trigger` | Trigger 类定义文件 |
| `cjson` | CJSON 编解码模块 |

- `package.loaded` 中有约 3,000 个已加载模块；`require` 已加载的模块会直接返回缓存。
- `loadwwwcache(path)` 也可用于加载游戏内部缓存模块（例如 `loadwwwcache("config")`、`loadwwwcache("debugger")`），它返回缓存中的模块表。一般优先 `require`。

## 5. JSON / 序列化

realG 没有 UGC 环境里的 `json` 全局：

```lua
local cjson = require("cjson")
local text = cjson.encode({ a = 1, b = { 2, 3 } })
local tab  = cjson.decode(text)

-- 全局辅助函数
local text2 = table2json({ a = 1 })
local tab2  = json2table(text2)
```

- `json2table` 支持 `table` 输入：若传入的 table 带 `CustomEventParams` 会原样返回（见触发事件参数处理）。
- 需要把 userdata 转成普通表时，优先用对象自身方法（如 `:ToTable()`、`:GetAllValue()`），不要直接 `cjson.encode`。

## 6. 枚举与常量

- `ErrorCode`：`ErrorCode.OK == 0`。
- `TriggerEvent`（260 项）：UGC 组件脚本/触发器事件常量；大多数值是点分字符串，少数是无点分的组件名（如 `GameStart`）。realG 触发器 VM 使用点分事件名（如 `"Game.Start"`），对照表见 [`events.md`](events.md)。
- `ObjectEvent`（183 项）：UGC 组件对象事件常量。
- `ObjType`、`GAMEMAKER_RULE`、`VARTYPE`、`ROLEATTR` 等：见 `ugc/enums.md`（官方枚举参考）；realG 中这些枚举通常作为全局表存在。

## 7. 不工作 / 需要替换的写法

| UGC 环境写法 | realG 替换 |
| --- | --- |
| `Actor:GetPosition(host)` | `ServiceEnv.Actor:GetPosition(host)` |
| `World:SetHours(12)` | `ServiceEnv.World:SetHours(12)` |
| `json.encode(t)` | `require("cjson").encode(t)` 或 `table2json(t)` |
| `json.decode(s)` | `require("cjson").decode(s)` 或 `json2table(s)` |
| `GetWorld()` | `UGCGetInst("GameObjectMgr"):GetWorld()` |
| `GetModId()` | realG 中没有该全局；它由 UGC 脚本环境注入。realG 直接脚本处于当前地图上下文，不要依赖“所属模组 ID”的脚本语义 |
| `Export(name, data)` / `Import(name, modId)` | UGC 脚本环境专有；realG 可直接共享全局表或通过 `require` 共享模块 |
| `printError(...)` | `print(...)`，或 `ServiceEnv.Log:PrintLog(...)` |
| `Chat:SendSystemMsg(msg)` | `ServiceEnv.Chat:SendSystemMsg(msg)` |
| `self:AddTriggerEvent(...)`（组件脚本内） | `GameVM.ScriptSupportEvent:registerEvent(eventname, func)`（事件名用点分 VM 名） |
| `self:AddEvent(...)`（组件脚本内） | 组件对象事件；realG 可用 `GameObjectMgr` 的对象事件注册/分发，或继续在组件脚本里写 |
