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
