# -*- coding: utf-8 -*-
"""Generate the hand-written realG pages (environment, import, globals, managers, events, properties)."""
import os, json, re

HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.dirname(HERE)
REALG = os.path.join(DOCS, "realg")
os.makedirs(REALG, exist_ok=True)


def write(rel, text):
    path = os.path.join(REALG, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text.strip() + "\n")


ENVIRONMENT = r"""
# realG 环境概览

> 本文档面向 **UGC 3.0 服务端（主机端）** 在 realG 环境里的脚本开发与调试。
> 对照环境：API大全 描述的 **UGC 脚本环境**（`miniworld_lua_exec env="default"`，即 `Actor`、`Player`、`World` 直接可用的沙箱环境）。

## 1. 什么是 realG

- realG 是游戏进程里**真实的 LuaJIT 全局环境** `_G`，不是 UGC 组件脚本的沙箱 fenv。
- `_G_dump.lua` 是它的深遍历转储（约 15,600 个顶层键），其中同时包含客户端 UI 代码、引擎内部对象、UGC 服务实现和触发器 VM。
- 在 realG 里可以访问引擎内部全局、调用 `ServiceEnv.*` 的 UGC API、调用 `GameVM.*` 的触发器 VM API、通过 `UGCGetInst` 拿管理器单例，以及 `require` 内部模块。
- 本文档只筛选**服务端（主机端）可用且相对稳定**的部分：UGC API（`ServiceEnv`）与 realG 原生的触发器 VM（`GameVM`）及主要管理器。

## 2. 真实环境与 UGC 环境的差异

| 项目 | UGC 环境（default） | realG |
| --- | --- | --- |
| `_G` | 脚本沙箱环境（通过 fenv 注入白名单全局） | 游戏真实全局 `_G` |
| UGC 服务 | `Actor:`、`Player:`、`World:`、`Chat:`…直接可用 | 用 `ServiceEnv.Actor:`、`ServiceEnv.Player:`…；原始服务表是 `Service.Actor`… |
| 变量模块 | `Data.Array` / `Data.Map` / `Data.Table` | `ServiceEnv.Data.Array` / `ServiceEnv.Data.Map` / `ServiceEnv.Data.Table` |
| 触发器 VM | 无 | `GameVM.*`（37 个模块、约 869 个方法） |
| JSON | `json.encode` / `json.decode` | `json` 为 nil；用 `require("cjson")`、`table2json`、`json2table` |
| 世界对象 | `GetWorld()` | `GetWorld` 为 nil；用 `UGCGetInst("GameObjectMgr"):GetWorld()`、`ServiceEnv.World` 或 `WorldMgr` |
| 类系统 | `Class` / `Instance` / `GetInst` | `UGCClass` / `UGCGetInst` / `ModClass`；`Class`/`GetInst` 也存在，但来自旧 UI ClassEx，语义不同 |
| 日志 | `print` / `printError` | `print` 可用；`printError` 为 nil；也可用 `ServiceEnv.Log` |
| 模块导入 | 直接写全局名 | `ServiceEnv.*`、`Service.*`、`GameVM.*`、`require(...)`、`UGCGetInst(...)` |
| 动态加载代码 | 引擎编译 | `SecurityMgr.native.loadstring/loadfile`、`SecurityMgr:CompileUgcScript` |
| 事件 | 组件脚本 `self:AddEvent` / `self:AddTriggerEvent` | 触发器 VM 用 `GameVM.ScriptSupportEvent:registerEvent(eventname, func)` 等 |

### 2.1 同名陷阱（非常重要）

realG 里有几个**同名但不是 UGC 服务**的全局，直接写 `World:`、`Timer:`、`Trigger:` 会调用到引擎内部对象/常量，而不是 UGC API：

| realG 全局 | 实际类型 | 说明 |
| --- | --- | --- |
| `World` | table | 引擎内部 World 类（约 461 个成员，以方法为主），**不是** UGC 的 World 服务 |
| `WorldContainer` | table | 引擎内部容器表（75 个键），**不是** `ServiceEnv.WorldContainer` |
| `Timer` | table | 引擎计时器对象 |
| `Trigger` | number | 全局常量，不是 UGC 的 Trigger 服务 |
| `Log` | function | 全局函数，不是 UGC 的 Log 服务 |
| `Backpack`、`Graphics`、`Table`、`Actor`、`Player`、`Chat` 等 | nil | 这些名字在 realG 中**不存在** |

UGC 服务的唯一正确入口是 `ServiceEnv.<Module>`（框架包装）或 `Service.<Module>`（原始实现）。例如：

```lua
-- UGC 环境写法
-- Chat:SendSystemMsg("hello")

-- realG 写法
ServiceEnv.Chat:SendSystemMsg("hello")
```

### 2.2 实测为空或行为不同的 UGC 全局

以下名字在 realG 中实测为 `nil`：`Actor`、`Player`、`Chat`、`GetWorld`、`json`、`printError`、`GetModId`、`Export`、`Import`（`World` 是引擎内部类，见 2.1）。
替代写法见 `module-import.md` 和 `global-functions.md`。

## 3. realG 里有什么

- **Lua 标准库**：`math`、`string`、`table`、`os`、`io`、`debug`、`coroutine`、`package`、`require`、`setfenv`/`getfenv` 等完整可用；另有 LuaJIT 的 `bit`、`jit`。
- **UGC API**：`ServiceEnv`（34 个模块）和 `Service`（原始实现），模块清单见 `ugc/README.md`。
- **触发器 VM**：`GameVM`（37 个模块）、`GameVM.threadpool`、`GameVM.ScriptSupportEvent`、`GameVM.ScriptSupportListenMgr`、`GameVM.Trigger`，以及 `ErrorCode`、`TriggerEvent`、`ObjectEvent` 等枚举。
- **管理器单例**：`UGCGetInst("ScriptEnvMgr")`、`UGCGetInst("ComponentsMgr")`、`UGCGetInst("GameObjectMgr")`、`UGCGetInst("UGCMgr")` 等，见 `managers.md`。
- **引擎对象/管理器**：`WorldMgr`、`SGFramework`、`GameTickMgr`、`Scheduler`、`CurMainPlayer`、`CommonUtil`、`UGCLuaMgr`、`SecurityMgr`、`GetClientInfo()`、`ClientCurGame` 等。
- **工具函数**：`table2json`、`json2table`、`string.split`、`table.tostring`、`table.clone`、`getServerTime()`、`getServerTimeMs()`、`CommonUtil:GetTimeStampMS()` 等。

> `ClientCurGame` 等属于客户端/网络对象；服务端逻辑应优先使用 `ServiceEnv.*` 与 `GameVM.*`，不要直接改内部字段。

## 4. 运行方式与代码加载

### 4.1 通过 DSH / MCP 执行

```lua
-- miniworld_lua_exec, env = "realG"
local host = ServiceEnv.Player:GetHostUin()
local ret, x, y, z = GameVM.Actor:getPosition(host)
return { host = host, ret = ret, x = x, y = y, z = z }
```

`env="default"` 是 UGC 脚本环境（`Actor`/`Player`/`World` 可用）；`env="realG"` 是本文档描述的真实全局环境。

### 4.2 在 realG 中动态编译代码

`loadstring` / `loadfile` 全局已被 `SecurityMgr` 接管，直接调用可能进入严格策略（把源码当数据表达式，报 `data parse constant value expected`）。需要编译 UGC 脚本时，用原生编译器：

```lua
local source = [==[
local x = 1
return x + 1
]==]

-- 原生加载器（不经过安全策略的 strict_expr）
local fn, err = SecurityMgr.native.loadstring(source, "=my_chunk")
if not fn then
    error(err)
end

-- 默认在编译时的全局环境执行；需要指定环境时用 setfenv
-- setfenv(fn, ServiceEnv)  -- 只在脚本环境表可用时使用
local ok, result = pcall(fn)
print(ok, result)
```

- `SecurityMgr.native.loadstring(code, chunkname)`：原生编译器，返回 chunk 或 nil, err。
- `SecurityMgr.native.loadfile(path)`：原生文件加载器。
- `SecurityMgr:CompileUgcScript(code, chunkname)`：以 UGC 模式编译（内部使用 `LoadStringWithContext` 的 ugc 模式），返回 chunk 或 nil, err。
- `SecurityMgr.native.setfenv` / `getfenv`：原生环境操作。
- 不要把 `SecurityMgr.native.*` 的代码交给被接管的全局 `loadstring` 再编译。

## 5. 服务端/客户端边界

- 本目录的 UGC API 页面（`ugc/modules/*.md`）在方法级标有“主机端/客户端/客户端数据”；服务端脚本优先调用主机端方法。
- realG 进程同时跑客户端和主机端逻辑，`UGCRunTime:IsHost()` / `GameObjectMgr:IsHost()` 可判断当前是否主机。
- `ServiceEnv.CustomUI`、`ServiceEnv.Graphics` 等会通过主机同步到客户端；它们本身在主机端 API 表中可调用，但效果依赖客户端。
- 本文档不展开客户端 UI 全局（`UIEditor*`、`UIFrame*` 等）；这些不是服务端玩法接口。

## 6. 安全与稳定性建议

- realG 绕过 UGC 沙箱，可以直接访问引擎内部；修改 `ScriptEnvMgr`、`ComponentsMgr`、`GameObjectMgr` 等管理器的内部表可能导致脚本环境损坏或存档异常。
- 不要用 `Service` 绕过 `ServiceEnv` 的限频/权限/日志，除非明确需要底层行为。
- 事件回调保持短小；高频事件在回调内做过滤，避免每 tick 全量遍历。
- 不要在高频路径里 `print` 大对象；用 `table.tostring` 或 `table2json` 控制输出。
- realG 的修改是实时的，可能直接写入当前地图/存档；调试前先备份存档或使用临时地图。
"""

MODULE_IMPORT = r"""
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
"""

GLOBAL_FUNCTIONS = r"""
# realG 全局函数与辅助对象

本页记录 realG 服务端常用、且相对稳定的全局函数/辅助对象。方法与参数以游戏脚本源码和 realG 实测为准。

## UGCGetInst

`UGCGetInst(name, params)`

- 参数：
  - `name: string` — `UGCClassList` 中的类名，例如 `"ScriptEnvMgr"`、`"GameObjectMgr"`、`"UGCMgr"`。
  - `params: any` — 传给该类 `GetInst(params)` 的参数（多数类不使用）。
- 返回：`table/nil` — 单例实例；类不存在时返回 `nil` 并打印日志；类存在但没有 `GetInst` 方法时会报错。
- 说明：从 `UGCClassList[name]:GetInst(params)` 获取管理器单例。常用管理器见 `managers.md`。
- 示例：

```lua
local envMgr = UGCGetInst("ScriptEnvMgr")
local goMgr  = UGCGetInst("GameObjectMgr")
local host   = UGCGetInst("UGCMgr"):CurWorldIsTool3()
print(type(envMgr), type(goMgr), host)
```

## UGCClass / UGCClassList / ModClass

`UGCClass(className, super, defineMetTb, newMetTb)`

- 参数：`className: string` 类名；`super: table/nil` 父类；`defineMetTb/newMetTb: table/nil` 元表配置。
- 返回：class 表（同时注册到 `UGCClassList[className]`）。
- 说明：UGC 框架自己的类定义函数；`UGCClassList` 是全部 UGC 类的注册表（当前约 72 个类）。`ModClass(className, super)` 是不注册到 `UGCClassList` 的模组类定义版本。
- 示例：

```lua
local MyMgr = UGCClass("MyMgr")
function MyMgr:Hello() return "hello" end
print(type(UGCClassList.MyMgr), type(UGCClassList.MyMgr.instance))
```

> `UGCClassList` 里的类名只是“类表”，不是单例；要实例请用 `UGCGetInst`（有 `GetInst` 的类）或 `UGCClassList.X.instance()`（该类提供 `instance` 时）。

## GetInst / Class（旧版 UI ClassEx）

realG 里也存在全局 `Class`、`GetInst`，但它们来自旧版 `ui/mobile/ClassEx.lua`，和 UGC 文档里的 `Class` / `Instance` / `GetInst` 不是同一套。服务端 UGC 逻辑请优先用 `UGCClass` / `UGCGetInst` / `ModClass`。

- `GetInst(name)`：旧版 ClassEx 的实例获取函数。`UGCEventMgr.InstFuncCall` 会先调用它，取不到时再回退查找 `_G[name]`。
- `Class(name, super, isSingle)`：旧版 ClassEx 的类定义。

## GetDevLuaBaseAPI

`GetDevLuaBaseAPI()`

- 参数：无。
- 返回：`table` — 只包含 `table`、`string` 子集的 API 表（`table.maxn/insert/remove/concat/sort/getn/equal/clone`、`string.find/match/gmatch/gsub/format/split/sub/rep/len/byte/char/Trim/reverse/lower/upper`）。
- 说明：供脚本环境注入的安全基础库子集；在 realG 里一般不需要调用。
- 示例：

```lua
local base = GetDevLuaBaseAPI()
print(type(base.table), type(base.string), type(base.string.split))
```

## InitGameAPI

`InitGameAPI(scripttype, content, title, reqkey, reqval, modpacketid)`

- 参数：与触发器脚本加载相关的内部参数（通常由 `GameVmTriggerInit` 调用）。
- 返回：无。
- 说明：按 `GameVMConfig` 的 `isOpen` 方法表构建 `wrapper.stub`（`GameVM` 各模块的底层 SS 调用入口）。**不要随意重复调用**；正常由触发 VM 初始化流程调用。
- 示例：

```lua
-- 仅查看当前的 stub 结构；不建议手动重新初始化
print(type(wrapper), type(wrapper.stub))
```

## GameVmTriggerInit

`GameVmTriggerInit(owid, debugToggle, loadMode, msec)`

- 参数：
  - `owid: number` — 世界/地图 ID。
  - `debugToggle: boolean` — 是否开启调试。
  - `loadMode: table` — 加载模式表。
  - `msec: number` — 线程池帧间隔（毫秒）。
- 返回：无。
- 说明：初始化触发器 VM：设置 `_owid_`、`_LoadMode_`，调用 `InitGameAPI()`，创建 `GameVM` 的 37 个模块实例、`GameVM.Trigger`、线程池，并初始化脚本环境。游戏在进入玩法时已经调用，一般不需要手动调用。
- 示例：

```lua
-- 查看当前是否已初始化
print(_Active_, _owid_, type(GameVM), type(GameVM and GameVM.Actor))
```

## UNRegisterAllEvent

`UNRegisterAllEvent()`

- 参数：无。
- 返回：无。
- 说明：调用 `GameVM.ScriptSupportEvent:unregAllEvent()`，清空全部触发器事件监听，并重置内部云消息池状态。
- 示例：

```lua
-- 谨慎：会清空全部触发器事件监听，一般只在需要彻底重置时使用
-- UNRegisterAllEvent()
print(type(GameVM.ScriptSupportEvent))
```

## SSTReleaseAll / SSTReleaseTrigger

`SSTReleaseAll()` / `SSTReleaseTrigger()`

- 参数：无。
- 返回：无。
- 说明：释放触发器和脚本环境。`SSTReleaseAll` 会先取消全部事件监听（`UNRegisterAllEvent`），再清理监听对象和触发器；`SSTReleaseTrigger` 清理线程池、脚本环境、`GameVM` 各模块和 `Trigger`。
- 示例：

```lua
-- 仅在需要彻底停止触发器 VM 时使用；通常由游戏生命周期调用
-- SSTReleaseAll()
```

## table2json / json2table

`table2json(value)` / `json2table(text)`

- 参数：`value: table`；`text: string`。
- 返回：JSON 字符串 / Lua table。
- 说明：全局 JSON 辅助函数。`json2table` 若收到带 `CustomEventParams` 的 table 会原样返回（兼容事件参数）。也可以 `require("cjson")`。
- 示例：

```lua
local s = table2json({ a = 1, b = { 2, 3 } })
local t = json2table(s)
print(s, t.a, t.b[2])
```

## 时间相关

- `getServerTime()`：服务器时间（秒）。
- `getServerTimeMs()`：服务器时间（毫秒）。
- `CommonUtil:GetTimeStampMS()`：当前时间戳（毫秒）。
- `os.time()`、`os.date()`：Lua 标准时间函数。`os.timeMs()` 在 UGC 脚本环境里也存在；realG 里优先用上面的引擎函数。

```lua
print(getServerTime(), getServerTimeMs(), CommonUtil:GetTimeStampMS())
```

## loadwwwcache

`loadwwwcache(path)`

- 参数：`path: string` — 内部资源路径（如 `"config"`、`"debugger"`）。
- 返回：`table/nil` — 加载到的模块表。
- 说明：游戏内部的模块缓存加载函数，用于加载 `package.loaded` 之外的资源；不是通用文件 API，不要用来加载任意用户文件。
- 示例：

```lua
local cfg = loadwwwcache("config")
print(type(cfg))
```

## SecurityMgr

`SecurityMgr` 是安全/编译管理器（table，不是函数）。

- `SecurityMgr.native.loadstring(code, chunkname)` / `loadfile(path)` / `dofile(path)` / `setfenv(fn, env)` / `getfenv(fn)`：原生加载器与环境操作。
- `SecurityMgr:CompileUgcScript(code, chunkname)`：以 UGC 模式编译，返回 chunk 或 nil, err。
- `SecurityMgr:IsActive()`：安全运行时是否启用。
- `SecurityMgr:ValidateUgcSyntax(code, chunkname)`：校验 UGC 语法，返回 boolean, err。

```lua
local fn, err = SecurityMgr.native.loadstring("return 1 + 1", "=demo")
if fn then
    local ok, v = pcall(fn)
    print(ok, v)
else
    print(err)
end
```

## 其他常用

- `print(...)`：输出到日志/控制台。
- `type`、`tostring`、`tonumber`、`pcall`、`xpcall`、`select`、`unpack`、`pairs`、`ipairs` 等 Lua 标准函数。
- `CoroutinePool` / `threadpool`：协程/线程池，详见 `GameVM/threadpool.md`。
- `getmetatable`、`setmetatable`、`rawget`、`rawset`：完整可用；操作引擎对象元表要谨慎。
"""

# Managers page is built with a mix of manual text and generated method signature tables.
MANAGERS_HEAD = r"""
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
| `PlanetMgr` | 星球对象 | 多星球地图 |
| `RuleMgr` / `ComponentMountRule` | 组件挂载/规则 | 内部 |
| `UnloadedChunkMutationMgr` | 未加载区块的变更任务 | 内部 |
| `UGCResourceServer` / `UGCResourceServerV3` / `UGCResourceCopyTaskMgr` / `UGCResourceFolder` / `UGCResourceStatic` | 云资源上传/下载/复制 | 内部 |
| `UGCMapResource` / `UGCMapResourceMgr` / `UGCMapResourceUpload` / `UGCMapResourceImport` | 地图资源 | 内部 |
| `McpServer` / `ToolRegistry` / `HttpListener` / `JsonRpcRouter` / `SchemaExporter` | 编辑器 MCP / JSON-RPC / Schema 导出 | 工具链 |
| `ActionBase` / `ActionPath` / `ActionCircle` / `ActionLine` / `ActionPendulum` / `ActionScale` / `MotionTask` | 动作/运动任务 | 组件运动器 |
| `TerrainLogicSubMap` / `TerrainLogicTree` / `TerrainLogicTreeNode` | 地形逻辑 | 内部 |
| `VarBase` / `VarNum` / `VarStrNum` / `VarBool` / `VarPos` / `VarTimer` / `VarArea` / `VarAreaArray` / `VarBlueprint` | 变量类 | 变量内部 |
| `GameTask` / `GameTaskMgr` / `GameTaskClientCtrl` | 游戏任务 | 任务内部 |
| `GameObject` / `WorldObject` / `BlockObject` / `PlanetObject` / `EffectBase` / `Task` | 对象/组件基类 | 类定义 |
| `Scheduler` / `Area` / `AutoTestLogMgr` / `ReportBluePrintMgr` / `GameBaseSetLoad` / `ResourceDataMgr` / `ResourceCloudData` / `UGCRemoteConfig` | 其他运行时/编辑器内部类 | 按需查源码 |

> 以 `UGCClassList` 实际内容为准；版本更新可能增删类。`UGCGetInst` 找不到类时返回 `nil`；类没有 `GetInst` 时会报错。
"""

MANAGERS_SCRIPTENV = r"""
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
"""

MANAGERS_EVENT = r"""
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
"""

PROPERTIES = r"""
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
"""

README_REALG = None  # built in main


def gen_events():
    em = json.load(open(os.path.join(HERE, "events_map.json"), encoding="utf-8"))
    rows = em["vm_events"]
    lines = []
    lines.append("# 事件（realG 服务端）")
    lines.append("")
    lines.append("> UGC 环境的官方事件原文见 [`ugc/events-trigger.md`](../ugc/events-trigger.md)、[`ugc/events-component.md`](../ugc/events-component.md)；组件生命周期见 [`ugc/component-lifecycle.md`](../ugc/component-lifecycle.md)。")
    lines.append("")
    lines.append("## 1. 两套事件名，不要混用")
    lines.append("")
    lines.append("- **UGC 组件脚本事件**：`TriggerEvent.*`（全局 260 项）和 `ObjectEvent.*`（全局 183 项）。组件脚本里用 `self:AddTriggerEvent(TriggerEvent.X, handler, filter)` / `self:AddEvent(ObjectEvent.X, handler, filter)`。")
    lines.append("- **realG 触发器 VM 事件**：事件名是**点分字符串**（如 `\"Game.Start\"`、`\"Player.ClickBlock\"`、`\"Actor.Die\"`）。`GameVM.ScriptSupportEvent:registerEvent(eventname, func)` 使用这一套名字。")
    lines.append("- `TriggerEvent` 枚举的**值**有些已经是点分名（如 `Player.ClickBlock`），有些是组件名（如 `GameStart`）。组件名 `GameStart` 对应的 VM 事件是 `Game.Start`，不能直接拿 `TriggerEvent.GameStart` 去 `registerEvent`。")
    lines.append("")
    lines.append("## 2. 注册/取消事件（realG 触发器 VM）")
    lines.append("")
    lines.append("使用 `GameVM.ScriptSupportEvent`：")
    lines.append("")
    lines.append("| 方法 | 参数 | 返回值 | 说明 |")
    lines.append("| --- | --- | --- | --- |")
    lines.append("| `registerEvent(eventname, func)` | 事件名（点分字符串）、回调 | `number` 事件函数 ID | 注册事件；回调参数为事件参数 table |")
    lines.append("| `unregEvent(eventname, funcid)` | 事件名、注册返回的 ID | `nil` | 取消监听 |")
    lines.append("| `registerEvent_Block(eventname, func, conditions)` | 事件名、回调、方块 ID/递归数组 | 无 | 仅当 `blockid` 命中 conditions 时回调 |")
    lines.append("| `triggerEvent(eventname, param_def)` | 事件名、参数定义 table | 无 | 手动派发事件（供测试/内部用） |")
    lines.append("| `addCustomEventFunc(eventname, func)` | 自定义事件名、回调 | 无 | 注册自定义事件回调 |")
    lines.append("| `removeCustomEventFunc(eventname, func)` | 事件名、回调 | 无 | 移除自定义事件回调 |")
    lines.append("| `triggerCustomEvent(eventname, params)` | 事件名、参数 table | 无 | 派发自定义事件 |")
    lines.append("| `unregAllEvent()` | 无 | 无 | 清空全部监听 |")
    lines.append("")
    lines.append("```lua")
    lines.append("-- 玩家点击方块：把草块(100)替换成钛合金(452)")
    lines.append("local ev = GameVM.ScriptSupportEvent")
    lines.append("")
    lines.append("local funcid = ev:registerEvent(\"Player.ClickBlock\", function(param)")
    lines.append("    if param.blockid == 100 then")
    lines.append("        ServiceEnv.Block:ReplaceBlock(452, param.x, param.y, param.z)")
    lines.append("    end")
    lines.append("end)")
    lines.append("")
    lines.append("-- 取消监听（funcid 为 registerEvent 的返回值）")
    lines.append("if funcid then")
    lines.append("    ev:unregEvent(\"Player.ClickBlock\", funcid)")
    lines.append("end")
    lines.append("```")
    lines.append("")
    lines.append("> 事件回调的参数是 table。部分参数在 table 里可能为 nil，可用全局 `CurEventParam` 取值；字段见第 5 节。")
    lines.append("")
    lines.append("### 2.1 自定义事件")
    lines.append("")
    lines.append("```lua")
    lines.append("local ev = GameVM.ScriptSupportEvent")
    lines.append("")
    lines.append("ev:addCustomEventFunc(\"MyEvent\", function(msg)")
    lines.append("    print(msg and msg.info or \"no info\")")
    lines.append("end)")
    lines.append("")
    lines.append("-- 直接派发")
    lines.append("ev:triggerCustomEvent(\"MyEvent\", { info = \"hello\", value = 1 })")
    lines.append("")
    lines.append("-- 或通过 GameObjectMgr 发送（内部同样走自定义事件表）")
    lines.append("UGCGetInst(\"GameObjectMgr\"):PushCustomEvent(\"MyEvent\", \"hello\", 1)")
    lines.append("```")
    lines.append("")
    lines.append("### 2.2 事件过滤")
    lines.append("")
    lines.append("- UGC 组件脚本的 `AddTriggerEvent(TriggerEvent.X, func, filter)` / `AddEvent(ObjectEvent.X, func, filter)` 支持第三个过滤参数（如区域 ID、方块 ID、按键枚举）。")
    lines.append("- realG 的 `registerEvent(eventname, func)` 没有过滤参数；需要过滤时在回调里判断，或使用 `addEvent`/事件定义里的过滤字段（`ScriptSupportEvent` 内部按事件名拼接 `?key=val`）。")
    lines.append("")
    lines.append("## 3. 组件/对象事件")
    lines.append("")
    lines.append("- `ObjectEvent`（183 项）是 UGC 组件脚本 `self:AddEvent` 使用的事件枚举；官方列表与参数见 [`ugc/events-component.md`](../ugc/events-component.md)。")
    lines.append("- realG 中直接操作对象时，可用 `UGCGetInst(\"GameObjectMgr\"):RegTriggerEvent(eventType, obj, isActorEvent, exparam)` 注册，或用 `GameVM.ScriptSupportEvent` 监听触发事件；对象自身的组件事件仍可通过 UGC 组件脚本的 `self:AddEvent` 处理。")
    lines.append("- 组件生命周期回调（`OnStart`、`OnUpdate`、`OnTick`、`OnLoad`、`OnSave`、`OnDestroy` 等 12 个）见 [`ugc/component-lifecycle.md`](../ugc/component-lifecycle.md)。")
    lines.append("")
    lines.append("## 4. realG 触发器 VM 事件名对照表")
    lines.append("")
    lines.append("下表来自 `ScriptSupportTriggerFactor.lua` 的 `TriggerFactorToEvent`、`GameVmSupportEvent.lua` 的系统事件和 `TriggerEvent` 枚举，共 %d 个点分事件名。`UGC TriggerEvent 常量` 列给出对应的组件枚举键（如果有）。" % len(rows))
    lines.append("")
    lines.append("| VM 事件名 | UGC TriggerEvent 常量 | 中文 |")
    lines.append("| --- | --- | --- |")
    for r in rows:
        ev = r["vm_event"]
        key = ("`TriggerEvent.%s`" % r["key"]) if r.get("key") else "—"
        cn = r.get("cn") or "—"
        lines.append("| `%s` | %s | %s |" % (ev, key, cn))
    lines.append("")
    lines.append("## 5. 事件参数与 CurEventParam")
    lines.append("")
    lines.append("事件回调通常收到一个参数 table（如 `param.blockid`、`param.x`、`param.eventobjid`）。如果某个参数没进 table，可从全局 `CurEventParam` 取。常用字段：")
    lines.append("")
    lines.append("| 字段 | 含义 |")
    lines.append("| --- | --- |")
    for f, d in [
        ("EventTargetPos", "事件中的位置"), ("EventBuff", "事件中的状态效果"), ("EventTargetEffect", "事件中的特效"),
        ("EventTargetBlock", "事件中的方块类型"), ("EventShortCutIdx", "事件中的快捷栏"), ("EquipItemPos", "事件中的装备栏"),
        ("EventElementID", "事件中的元件"), ("EventUIID", "事件中的界面"), ("EventString", "事件中的字符串"),
        ("SelectUIID", "当前编辑的界面"), ("EventAreaid", "事件中的区域"), ("Hurtlv", "事件中伤害值"),
        ("TriggerByPlayer", "触发事件的玩家"), ("EventTargetPlayer", "事件中的目标玩家"), ("TriggerByCreature", "触发事件的生物"),
        ("EventTargetCreature", "事件中的目标生物"), ("Actorid", "触发事件的生物类型"), ("targetactorid", "事件中的目标生物类型"),
        ("EventTargetItemID", "事件中的道具类型"), ("TriggerByMissile", "事件中的投射物"), ("EventTargetDropItem", "事件中的掉落物"),
        ("Itemnum", "事件中的道具数量"), ("eventworldid", "事件中的星球"),
    ]:
        lines.append("| `%s` | %s |" % (f, d))
    lines.append("")
    lines.append("> 事件参数名/含义的完整表见 `ugc/events-trigger.md` 与 `ugc/events-trigger.txt`（官方原文）。")
    lines.append("")
    lines.append("## 6. 事件相关全局/管理器")
    lines.append("")
    lines.append("- `TriggerEvent`、`ObjectEvent`：组件事件枚举表。")
    lines.append("- `CurEventParam`：当前事件参数 table。")
    lines.append("- `GameVM.ScriptSupportListenMgr`：UI/变量监听与同步；方法见 [`GameVM/ScriptSupportListenMgr.md`](GameVM/ScriptSupportListenMgr.md)。")
    lines.append("- `GameObjectMgr:RegTriggerEvent` / `OnTriggerEvent` / `PushCustomEvent` / `TriggerCustomEvent`：底层事件注册与分发，见 [`managers.md`](managers.md)。")
    lines.append("- `UNRegisterAllEvent()`：清空全部触发器事件监听。")
    lines.append("")
    lines.append("## 7. 示例：事件监听 + 延迟执行")
    lines.append("")
    lines.append("```lua")
    lines.append("-- 玩家进入游戏后延迟 2 秒发系统消息")
    lines.append("local ev = GameVM.ScriptSupportEvent")
    lines.append("ev:registerEvent(\"Game.AnyPlayer.EnterGame\", function(param)")
    lines.append("    local uin = param and param.eventobjid or ServiceEnv.Player:GetHostUin()")
    lines.append("    GameVM.threadpool:work(function()")
    lines.append("        GameVM.threadpool:wait(2)")
    lines.append("        ServiceEnv.Chat:SendSystemMsg(\"欢迎 \" .. tostring(uin))")
    lines.append("    end)")
    lines.append("end)")
    lines.append("```")
    lines.append("")
    lines.append("> `GameVM.threadpool:work` 用于在协程中执行等待；`wait` 的用法见 [`GameVM/threadpool.md`](GameVM/threadpool.md)。")
    return "\n".join(lines) + "\n"


def gen_readme():
    lines = []
    lines.append("# UGC 3.0 realG 环境服务端文档")
    lines.append("")
    lines.append("本目录文档描述 **在 realG 环境（游戏真实 `_G`）里写 UGC 3.0 服务端/主机端脚本** 所需的模块导入方式、接口、属性、事件与代码示例。")
    lines.append("")
    lines.append("## 先读哪一页")
    lines.append("")
    lines.append("1. [`realg/environment.md`](realg/environment.md) — realG 与 UGC 环境的差异、同名陷阱、运行/加载方式。")
    lines.append("2. [`realg/module-import.md`](realg/module-import.md) — `ServiceEnv`、`Service`、`GameVM`、`require`、`UGCGetInst` 怎么用。")
    lines.append("3. [`realg/global-functions.md`](realg/global-functions.md) — 全局函数/辅助对象。")
    lines.append("4. [`realg/GameVM/README.md`](realg/GameVM/README.md) — 触发器 VM 37 个模块、869 个方法的索引。")
    lines.append("5. [`realg/events.md`](realg/events.md) — 事件注册、VM 事件名对照表、参数。")
    lines.append("6. [`realg/managers.md`](realg/managers.md) — `UGCGetInst` 管理器与常用方法。")
    lines.append("7. [`realg/properties.md`](realg/properties.md) — 组件 `propertys` 与 realG 属性/字段。")
    lines.append("8. [`ugc/README.md`](ugc/README.md) — UGC API（官方文档照搬）与 realG 调用前缀对照。")
    lines.append("")
    lines.append("## 两种环境一句话区分")
    lines.append("")
    lines.append("- **UGC 环境**（`miniworld_lua_exec env=\"default\"`）：API大全 描述的环境；`Actor`、`Player`、`World`、`Chat` 等直接可用。")
    lines.append("- **realG 环境**（`env=\"realG\"`）：游戏真实全局；UGC API 走 `ServiceEnv.*` / `Service.*`，触发器 VM 走 `GameVM.*`。")
    lines.append("")
    lines.append("```lua")
    lines.append("-- realG：获取主机玩家位置")
    lines.append("local host = ServiceEnv.Player:GetHostUin()")
    lines.append("local ret, x, y, z = GameVM.Actor:getPosition(host)")
    lines.append("if ret == ErrorCode.OK then")
    lines.append("    print(x, y, z)")
    lines.append("end")
    lines.append("```")
    lines.append("")
    lines.append("## 目录结构")
    lines.append("")
    lines.append("```text")
    lines.append("ugc3-realg-server-docs/")
    lines.append("├─ README.md")
    lines.append("├─ realg/")
    lines.append("│  ├─ environment.md / module-import.md / global-functions.md")
    lines.append("│  ├─ managers.md / events.md / properties.md")
    lines.append("│  └─ GameVM/  (README + 37 个模块页)")
    lines.append("└─ ugc/")
    lines.append("   ├─ README.md")
    lines.append("   ├─ modules/  (36 个官方服务模块页，照搬)")
    lines.append("   ├─ events-trigger.md / events-component.md / events-*.txt")
    lines.append("   ├─ global-functions.md / component-functions.md / component-properties.md")
    lines.append("   ├─ component-lifecycle.md / component-propertys-guide.md")
    lines.append("   ├─ enums.md / hidden-functions.md / trigger-script-interaction.md")
    lines.append("   ├─ api-quick-reference.txt / official-wiki-3.0.txt")
    lines.append("   └─ ...")
    lines.append("```")
    lines.append("")
    lines.append("## 生成与来源")
    lines.append("")
    lines.append("- realG 的全局清单、`Service`/`ServiceEnv`/`GameVM`/管理器结构来自 `_G_dump.lua`（2026-12-18 生成）和当前游戏进程的实测。")
    lines.append("- GameVM 方法来自 `script/luascript/ugc/logic/api/*.lua`、`GameVmSupportEvent.lua`、`GameVmListenMgr.lua`、`Trigger.lua`、`GameVMThreadpool.lua`；方法说明优先取 `GameVmApiConfig.lua` 的中文 SS 接口描述，其次取 UGC 官方文档，最后按命名推断。")
    lines.append("- UGC API 服务模块页（`ugc/modules/*.md`）来自《迷你世界API大全 v1.2》（UGC 3.0 环境），只加了 realG 调用前缀横幅，正文照搬；事件/全局函数/组件函数页由官方 Wiki 原文整理，原始文本保留在 `ugc/*.txt` 与 `ugc/official-wiki-3.0.txt`。")
    lines.append("- 生成脚本在 `tools/`；重新生成：`python tools/gen_ugc.py && python tools/gen_gamem.py && python tools/gen_realg.py`。")
    lines.append("")
    return "\n".join(lines) + "\n"


def main():
    write("environment.md", ENVIRONMENT)
    write("module-import.md", MODULE_IMPORT)
    write("global-functions.md", GLOBAL_FUNCTIONS)
    write("managers.md", MANAGERS_HEAD + "\n" + MANAGERS_SCRIPTENV + "\n" + MANAGERS_EVENT)
    write("properties.md", PROPERTIES)
    write("events.md", gen_events())
    idx = []
    idx.append("# realG 原生接口索引")
    idx.append("")
    idx.append("本目录记录 realG 环境（真实 `_G`）中**服务端**可用的 UGC 服务访问入口、触发器 VM（`GameVM`）和主要管理器。")
    idx.append("")
    idx.append("| 页面 | 内容 |")
    idx.append("| --- | --- |")
    idx.append("| [environment.md](environment.md) | realG 与 UGC 环境差异、全局布局、同名陷阱、代码加载 |")
    idx.append("| [module-import.md](module-import.md) | `ServiceEnv`/`Service`/`GameVM`/`require`/`UGCGetInst` 导入方式 |")
    idx.append("| [global-functions.md](global-functions.md) | 全局函数与辅助对象 |")
    idx.append("| [managers.md](managers.md) | 管理器单例与常用方法 |")
    idx.append("| [events.md](events.md) | 事件注册、VM 事件名对照、CurEventParam |")
    idx.append("| [properties.md](properties.md) | 组件 `propertys`、规则属性、运行字段 |")
    idx.append("| [GameVM/README.md](GameVM/README.md) | 触发器 VM 模块索引（37 页、869 个方法） |")
    idx.append("")
    idx.append("UGC API（`ServiceEnv.*`）的官方页面在 [`../ugc/`](../ugc/README.md)。")
    idx.append("")
    write("README.md", "\n".join(idx))
    # top-level README
    with open(os.path.join(DOCS, "README.md"), "w", encoding="utf-8") as f:
        f.write(gen_readme())
    print("realG pages generated")


if __name__ == "__main__":
    main()



