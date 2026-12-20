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
