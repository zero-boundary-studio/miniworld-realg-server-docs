# 隐藏全局函数（源码挖掘）

官方 Wiki《全局函数》只收录 **8** 个函数；本页是从**脚本环境构造代码**中挖掘出的、官方未收录但脚本运行时确实存在的全局函数 / 工具表。

!!! warning "使用注意"
    这些接口属于引擎实现细节，**未在官方 Wiki 收录**，可能随版本变化或被收回；请在真机上验证后再用于正式作品。

**挖掘来源**

| 环境 | 构造代码 | 说明 |
| --- | --- | --- |
| 组件脚本环境 | `ScriptEnvMgr:CreateBaseScriptFenv()` | 组件脚本（`Component`）可用的全局环境 |
| 逻辑 / 触发器脚本环境 | `GameVmSupport.lua` 的 `InitScriptFenv()` + `_ScriptFenv_G_` 白名单 | 脚本沙箱 `_GScriptFenv_` / `_UScriptFenv_` |
| 类型增强 | `GetDevLuaBaseAPI()` | 注入到 `table` / `string` 的扩展方法 |
| 组件环境白名单 | `DevApiCfg.ScriptFenvG` | 允许复制进组件环境的全局名 |

**开放级别图例**：✅ 已确认导出（脚本环境构造时代码中显式注入）；🔒 白名单登记（`ScriptFenvG` / `_ScriptFenv_G_`，随引擎版本可能变化）；🧩 条件可用（仅特定脚本环境，如自定义 UI / 控制台环境）；🚫 未开放（引擎内部使用，模组脚本不可调用）。

---

## 函数列表

| 函数 | 开放级别 | 简介 |
| --- | --- | --- |
| [GetS](#gets) | ✅ 已确认导出 | 按文本ID取本地化（多语言）字符串 |
| [getServerTime](#getservertime) | 🔒 白名单登记 | 获取服务器时间戳（秒） |
| [copy_table](#copy_table) | ✅ 已确认导出 | 递归深拷贝表（嵌套子表也会被复制） |
| [json2table](#json2table) | ✅ 已确认导出 | 把 JSON 字符串解析成 table（带容错，失败不报错而是返回空表） |
| [StringSplit](#stringsplit) | 🔒 白名单登记 | 按分隔符拆分字符串，返回数组 |
| [isTypeError](#istypeerror) | ✅ 已确认导出 | 参数类型校验 |
| [gen_gid](#gen_gid) | ✅ 已确认导出 | 生成自增唯一ID（线程池内部种子，取值 1 ~ 2^32） |
| [delegate](#delegate) | ✅ 已确认导出 | 安全调用函数：内部用 `pcall` 包裹，出错不会中断脚本，只记录日志并返回 nil |
| [`_adjust_now_`](#_adjust_now_) | 🔒 白名单登记 | 校准线程池的时间基准（服务器时间 vs 本地时间） |
| [SetDebugInfo](#setdebuginfo) | ✅ 已确认导出 | 可视化编程（触发器 / 组件逻辑）的**调试数据上报接口**，不是通用日志函数 |
| [LuaPanda.BP](#luapandabp) | 🧩 条件可用 | 触发 Lua 断点（需 `DevComponentDebug` 打开且已接入 LuaPanda 调试器，否则空转） |
| [LoadLuaScript](#loadluascript) | 🔒 白名单登记 | 把一段 Lua 源码字符串编译成函数并返回（等价于被禁用的 `loadstring`，但走引擎的脚本环境） |
| [DoLuaScriptFunction](#doluascriptfunction) | 🔒 白名单登记 | 在脚本沙箱环境（`_GScriptFenv_` / `_UScriptFenv_`）中执行函数，并注入 `__FILE__` / `__ssmod__` / `__modpacketid__` |
| [TransfomStatusCurrent2Origin](#transfomstatuscurrent2origin) | 🔒 白名单登记 | 状态ID 转换：把模组打包后的「当前ID」还原成制作时登记的「原始ID」 |
| [TransfomPluginOrigin2Current](#transfompluginorigin2current) | 🔒 白名单登记 | 状态ID 转换：把原始ID 换算成打包后的当前ID（与上面函数互为反向） |
| [printtag](#printtag) | 🧩 条件可用 | 带标签打印到脚本控制台 |
| [warn / error / print_console](#warn-error-print_console) | 🧩 条件可用 | 由 `SSTPrintInit` 动态安装：`warn` 以 `warning` 标签输出、`error` 以 `error` 标签输出、`print_console` 保留原生 `print` |

## 详细说明

### GetS

`GetS(id, ...)`

- 开放级别：✅ 已确认导出（脚本环境构造时代码中显式注入）
- 参数及类型：
  - id: [**`number`**](enums.md#lua_type) 文本ID（引擎 DefMgr 中登记的字符串编号）
  - ...: [**`any`**](enums.md#lua_type) 可选，替换文案中的格式化占位符

- 返回值及类型：
  - result: [**`string`**](enums.md#lua_type) 本地化文本；id 非数字或未登记时返回空串

- 说明：
  按文本ID取本地化（多语言）字符串。展示名称、提示、描述等文案时使用，避免把文案写死。

- 来源（源码）：`ScriptEnvMgr:CreateBaseScriptFenv()` 中显式 `GetS = GetS`；实现见 `ugc/utils/UGCTools.lua`（`DefMgr:getStringDef(id)`）

- 示例：

```lua
local title = GetS(1001)
print(title)
```

---

### getServerTime

`getServerTime()`

- 开放级别：🔒 白名单登记（`ScriptFenvG` / `_ScriptFenv_G_`，随引擎版本可能变化）
- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`number`**](enums.md#lua_type) 服务器当前时间戳（单位：秒）

- 说明：
  获取服务器时间戳（秒）。做活动时间、存档时间判断时使用，比 `os.time()` 更可靠（不受本机时间影响）。

- 来源（源码）：`DevApiCfg.ScriptFenvG` 与 `GameVmApiConfig._ScriptFenv_G_` 白名单

- 示例：

```lua
local now = getServerTime()
if now > 1700000000 then
    print("活动已开始")
end
```

---

### copy_table

`copy_table(ori_tab)`

- 开放级别：✅ 已确认导出（脚本环境构造时代码中显式注入）
- 参数及类型：
  - ori_tab: [**`table`**](enums.md#lua_type) 要拷贝的表

- 返回值及类型：
  - result: [**`table`**](enums.md#lua_type) 递归拷贝后的新表；入参不是 table 时返回 nil

- 说明：
  递归深拷贝表（嵌套子表也会被复制）。需要复制数据又不想改动原表时使用。

- 来源（源码）：`ugc/logic/GameVmSupport.lua`（`function copy_table`），并在两个白名单中登记

- 示例：

```lua
local cfg = { hp = 100, sub = { atk = 5 } }
local copy = copy_table(cfg)
copy.sub.atk = 99
print(cfg.sub.atk)  -- 5，原表不受影响
```

---

### json2table

`json2table(json)`

- 开放级别：✅ 已确认导出（脚本环境构造时代码中显式注入）
- 参数及类型：
  - json: [**`string`**](enums.md#lua_type) JSON 字符串

- 返回值及类型：
  - result: [**`table`**](enums.md#lua_type) 解析后的表；解析失败或入参非法时返回空表 `{}`

- 说明：
  把 JSON 字符串解析成 table（带容错，失败不报错而是返回空表）。等价于官方 `json.decode` 的安全版。

- 来源（源码）：`luascript/scriptsupport.lua`（`_G.json2table`）；`ugc/logic/GameVmSupport.lua` 的 `InitScriptFenv` 又包了一层容错

- 示例：

```lua
local cfg = json2table('{"hp":100,"name":"boss"}')
print(cfg.hp)   -- 100
print(cfg.name) -- boss
```

---

### StringSplit

`StringSplit(str, sep)`

- 开放级别：🔒 白名单登记（`ScriptFenvG` / `_ScriptFenv_G_`，随引擎版本可能变化）
- 参数及类型：
  - str: [**`string`**](enums.md#lua_type) 待拆分的字符串
  - sep: [**`string`**](enums.md#lua_type) 分隔符

- 返回值及类型：
  - result: [**`table`**](enums.md#lua_type) 拆分后的字符串数组

- 说明：
  按分隔符拆分字符串，返回数组。用于解析 `"a,b,c"` 这类配置串。

- 来源（源码）：`GameVmApiConfig._ScriptFenv_G_` 白名单；用例见 `ugc/scriptsupport/ScriptSupportCtrl.lua`

- 示例：

```lua
local arr = StringSplit("a,b,c", ",")
print(arr[1])  -- a
print(arr[3])  -- c
```

---

### isTypeError

`isTypeError(typeName, ...)`

- 开放级别：✅ 已确认导出（脚本环境构造时代码中显式注入）
- 参数及类型：
  - typeName: [**`string`**](enums.md#lua_type) 期望的类型名，如 `"number"` / `"string"`
  - ...: [**`any`**](enums.md#lua_type) 待校验的参数（可传多个）

- 返回值及类型：
  - result: [**`boolean`**](enums.md#lua_type) 有任一参数类型不符时返回 `true`

- 说明：
  参数类型校验。引擎内部 API 的入参前置检查用的就是它。

- 来源（源码）：`ugc/logic/GameVmSupport.lua` 的 `InitScriptFenv`（`_ScriptFenv_base_.isTypeError`）；用例见 `services/customui.lua`

- 示例：

```lua
if isTypeError("number", playerid) then
    printError("playerid 必须是数字")
    return
end
```

---

### gen_gid

`gen_gid()`

- 开放级别：✅ 已确认导出（脚本环境构造时代码中显式注入）
- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`number`**](enums.md#lua_type) 自增的唯一ID

- 说明：
  生成自增唯一ID（线程池内部种子，取值 1 ~ 2^32）。用于定时器/事件的唯一标识。

- 来源（源码）：`luascript/threadpool.lua`（`_G.gen_gid`），并在 `_ScriptFenv_G_` 中登记

- 示例：

```lua
local id = gen_gid()
print(id)
```

---

### delegate

`delegate(func, ...)`

- 开放级别：✅ 已确认导出（脚本环境构造时代码中显式注入）
- 参数及类型：
  - func: [**`function`**](enums.md#lua_type) 要调用的函数
  - ...: [**`any`**](enums.md#lua_type) 传给函数的参数

- 返回值及类型：
  - result: [**`any`**](enums.md#lua_type) 函数返回值；执行出错时返回 nil（内部 pcall 并打日志）

- 说明：
  安全调用函数：内部用 `pcall` 包裹，出错不会中断脚本，只记录日志并返回 nil。

- 来源（源码）：`luascript/threadpool.lua`（`_G.delegate`），并在 `_ScriptFenv_G_` 中登记

- 示例：

```lua
delegate(function ()
    print("即使这里报错也不会中断外层逻辑")
end)
```

---

### `_adjust_now_`

`_adjust_now_(srv_msec, local_msec)`

- 开放级别：🔒 白名单登记（`ScriptFenvG` / `_ScriptFenv_G_`，随引擎版本可能变化）
- 参数及类型：
  - srv_msec: [**`number`**](enums.md#lua_type) 服务器毫秒时间戳（可选，默认 `os.time()*1000`）
  - local_msec: [**`number`**](enums.md#lua_type) 本地毫秒时间戳（可选，默认 `os.time()*1000`）

- 返回值及类型：
  - result: [**`nil`**](enums.md#lua_type) （无返回值）

- 说明：
  校准线程池的时间基准（服务器时间 vs 本地时间）。影响 `threadpool:wait/timer` 的计时。

- 来源（源码）：`luascript/threadpool.lua`（`_G._adjust_now_`），并在 `_ScriptFenv_G_` 中登记

- 示例：

```lua
_adjust_now_(getServerTime() * 1000, os.time() * 1000)
```

---

### SetDebugInfo

`SetDebugInfo(cmp, funcid, blockid, defid, func, extparam)`

- 开放级别：✅ 已确认导出（脚本环境构造时代码中显式注入）
- 参数及类型：
  - cmp: [**`table`**](enums.md#lua_type) 组件对象（需具备 `GetGameObjectId()` / `GetName()`，通常就是生成代码里的 `self`）
  - funcid: [**`string`**](enums.md#lua_type) 功能ID；`Custom` 前缀表示自定义功能
  - blockid: [**`table`**](enums.md#lua_type) 传 table 时视为「本次执行的实际参数表」，写入 `curparam`；传数值时视为当前逻辑块ID，写入 `curblockid`
  - defid: [**`number`**](enums.md#lua_type) 功能定义ID（取值范围/类型；`number` 或 `Custom*` 字符串）
  - func: [**`string`**](enums.md#lua_type) 函数名；`prop` 前缀表示读取组件属性，会顺带取属性值
  - extparam: [**`any`**](enums.md#lua_type) 扩展参数

- 返回值及类型：
  - result: [**`nil`**](enums.md#lua_type) （无返回值）

- 说明：
  可视化编程（触发器 / 组件逻辑）的**调试数据上报接口**，不是通用日志函数。由引擎为逻辑图生成的脚本代码在运行时回调，把「哪个对象的哪个组件、执行到哪个逻辑块、当次入参/属性值」写入 `ScriptLog.DebugCache`，供编辑器脚本调试面板读取展示。普通日志请用 `print` / `printError` / `printtag`。

- 来源（源码）：`ScriptEnvMgr:CreateBaseScriptFenv()` → `ScriptEnvMgr:SetDebugInfo`（转发到 `UGCGetInst("ScriptLog")`）→ 实现见 `ugc/framework/mgr/ScriptLog.lua`（`function ScriptLog:SetDebugInfo`）

- 示例：

```lua
-- 由引擎/可视化编程生成的脚本自动调用（形似如下），手写调用需要 cmp 是带
-- GetGameObjectId()/GetName() 的组件对象，否则实现里会直接 return
-- SetDebugInfo(self, "Custom123", { 参数1, 参数2 }, defid, "propHp", extparam)

-- 缓存结构（ScriptLog.DebugCache[objid][cmpid][funcid]）：
-- { curparam = <本次参数表>, curblockid = <逻辑块ID>, fname = ..., defid = ...,
--   extparam = ..., name = <功能显示名>, history = { ... } }
```

---

### LuaPanda.BP

`LuaPanda.BP()`

- 开放级别：🧩 条件可用（仅特定脚本环境，如自定义 UI / 控制台环境）
- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`nil`**](enums.md#lua_type) （无返回值）

- 说明：
  触发 Lua 断点（需 `DevComponentDebug` 打开且已接入 LuaPanda 调试器，否则空转）。

- 来源（源码）：`ScriptEnvMgr:CreateBaseScriptFenv()`（`LuaPanda = { BP = ... }`）

- 示例：

```lua
LuaPanda.BP()
```

---

### LoadLuaScript

`LoadLuaScript(luascript, scriptname)`

- 开放级别：🔒 白名单登记（`ScriptFenvG` / `_ScriptFenv_G_`，随引擎版本可能变化）
- 参数及类型：
  - luascript: [**`string`**](enums.md#lua_type) Lua 源码字符串
  - scriptname: [**`string`**](enums.md#lua_type) 脚本名（用于报错定位，可选）

- 返回值及类型：
  - result: [**`function`**](enums.md#lua_type) 可直接调用的函数；源码为空或编译失败时返回 nil

- 说明：
  把一段 Lua 源码字符串编译成函数并返回（等价于被禁用的 `loadstring`，但走引擎的脚本环境）。

- 来源（源码）：`ugc/logic/GameVmSupport.lua`（`function LoadLuaScript`），并在两个白名单中登记

- 示例：

```lua
local f = LoadLuaScript("return 1 + 1", "demo")
if f then
    print(f())  -- 2
end
```

---

### DoLuaScriptFunction

`DoLuaScriptFunction(f, scriptname, mod, modpacketid)`

- 开放级别：🔒 白名单登记（`ScriptFenvG` / `_ScriptFenv_G_`，随引擎版本可能变化）
- 参数及类型：
  - f: [**`function`**](enums.md#lua_type) 要执行的函数（一般来自 `LoadLuaScript`）
  - scriptname: [**`string`**](enums.md#lua_type) 脚本名
  - mod: [**`table`**](enums.md#lua_type) 脚本所属模组信息（可选）
  - modpacketid: [**`any`**](enums.md#lua_type) 模组包 ID（可选）

- 返回值及类型：
  - result: [**`any`**](enums.md#lua_type) 被调用函数的返回值

- 说明：
  在脚本沙箱环境（`_GScriptFenv_` / `_UScriptFenv_`）中执行函数，并注入 `__FILE__` / `__ssmod__` / `__modpacketid__`。`LoadLuaScript` 返回的函数最终就是调它。

- 来源（源码）：`ugc/logic/GameVmSupport.lua`（`function DoLuaScriptFunction`）

- 示例：

```lua
local f = LoadLuaScript("print(__FILE__)", "demo")
if f then
    DoLuaScriptFunction(f, "demo")
end
```

---

### TransfomStatusCurrent2Origin

`TransfomStatusCurrent2Origin(modpacketid, buffid, bufflv)`

- 开放级别：🔒 白名单登记（`ScriptFenvG` / `_ScriptFenv_G_`，随引擎版本可能变化）
- 参数及类型：
  - modpacketid: [**`string`**](enums.md#lua_type) 模组包 ID
  - buffid: [**`number`**](enums.md#lua_type) 当前（打包后）状态ID
  - bufflv: [**`number`**](enums.md#lua_type) 状态等级（可选，默认 1）

- 返回值及类型：
  - code: [**`number`**](enums.md#lua_type) 错误码，`ErrorCode.OK`(0) 表示成功
  - buffid: [**`number`**](enums.md#lua_type) 转换出的原始状态ID
  - bufflv: [**`number`**](enums.md#lua_type) 状态等级

- 说明：
  状态ID 转换：把模组打包后的「当前ID」还原成制作时登记的「原始ID」。

- 来源（源码）：`ugc/logic/GameVmSupport.lua`（`function TransfomStatusCurrent2Origin`）

- 示例：

```lua
local code, id, lv = TransfomStatusCurrent2Origin("mod-uuid", 1001, 1)
if code == ErrorCode.OK then
    print(id, lv)
end
```

---

### TransfomPluginOrigin2Current

`TransfomPluginOrigin2Current(modpacketid, buffid, bufflv)`

- 开放级别：🔒 白名单登记（`ScriptFenvG` / `_ScriptFenv_G_`，随引擎版本可能变化）
- 参数及类型：
  - modpacketid: [**`string`**](enums.md#lua_type) 模组包 ID
  - buffid: [**`number`**](enums.md#lua_type) 制作时登记的原始状态ID
  - bufflv: [**`number`**](enums.md#lua_type) 状态等级（可选，默认 1）

- 返回值及类型：
  - code: [**`number`**](enums.md#lua_type) 错误码，`ErrorCode.OK`(0) 表示成功
  - buffid: [**`number`**](enums.md#lua_type) 转换出的当前（打包后）状态ID
  - bufflv: [**`number`**](enums.md#lua_type) 状态等级

- 说明：
  状态ID 转换：把原始ID 换算成打包后的当前ID（与上面函数互为反向）。

- 来源（源码）：`ugc/logic/GameVmSupport.lua`（`function TransfomPluginOrigin2Current`）

- 示例：

```lua
local code, id, lv = TransfomPluginOrigin2Current("mod-uuid", 1, 1)
```

---

### printtag

`printtag(tag, ...)`

- 开放级别：🧩 条件可用（仅特定脚本环境，如自定义 UI / 控制台环境）
- 参数及类型：
  - tag: [**`string`**](enums.md#lua_type) 日志标签
  - ...: [**`any`**](enums.md#lua_type) 打印内容

- 返回值及类型：
  - result: [**`nil`**](enums.md#lua_type) （无返回值）

- 说明：
  带标签打印到脚本控制台。由 `SSTPrintInit` 在带打印窗口的脚本环境（如 `_GScriptFenv_`）中动态安装。

- 来源（源码）：`ugc/logic/GameVmSupport.lua`（`SSTPrintInit`）

- 示例：

```lua
printtag("demo", "带标签的日志")
```

---

### warn / error / print_console

`warn(...) / error(...) / print_console(...)`

- 开放级别：🧩 条件可用（仅特定脚本环境，如自定义 UI / 控制台环境）
- 参数及类型：
  - ...: [**`any`**](enums.md#lua_type) 打印内容

- 返回值及类型：
  - result: [**`nil`**](enums.md#lua_type) （无返回值）

- 说明：
  由 `SSTPrintInit` 动态安装：`warn` 以 `warning` 标签输出、`error` 以 `error` 标签输出、`print_console` 保留原生 `print`。⚠️ 脚本环境中的 `error` 已被改写为「打印」而非抛异常。

- 来源（源码）：`ugc/logic/GameVmSupport.lua`（`SSTPrintInit`，仅在 `GameVM.UI.Print2Wnd` 可用时安装）

- 示例：

```lua
warn("这是一条警告")
error("这是一条错误")
print_console("原生打印")
```

---

## 全局工具表 / 对象

以下不是单个函数，而是引擎注入的全局对象，功能较多、实用度高。

### threadpool

- 开放级别：🔒 白名单登记（`ScriptFenvG` / `_ScriptFenv_G_`，随引擎版本可能变化）
- 说明：协程线程池 + 定时器。提供等待、周期定时、取消等能力（所有延时/周期逻辑都基于它）。
- 来源（源码）：`luascript/threadpool.lua`（`_G.threadpool`），并在 `_ScriptFenv_G_` 中登记
- 成员：
  - `threadpool:work(f, ...)` — 在线程池中执行函数 f
  - `threadpool:wait(event, time, frame_func)` — 挂起当前线程，等待事件或超时（秒）
  - `threadpool:notify(event, ...)` — 唤醒等待中的线程
  - `threadpool:timer(duration, interval, tick_func, finish_func)` — 创建定时器，返回 seq
  - `threadpool:delay(timeout, func)` — 延时 timeout 秒后执行 func，返回 seq
  - `threadpool:tick(func, ...)` — 注册每帧回调，返回 seq
  - `threadpool:kick(seq)` — 取消定时器 / 帧回调
  - `threadpool:reset(seq)` — 重置定时器下次触发时间
  - `threadpool:now() / sec() / msec()` — 取当前服务器秒 / 毫秒时间
  - `threadpool:ctx()` — 取当前线程上下文
  - `threadpool:waitting(event)` — 事件是否正在等待
  - `threadpool:tid()` — 当前线程ID

- 示例：

```lua
-- 延迟 2 秒执行
threadpool:delay(2, function ()
    print("2 秒后触发")
end)

-- 周期定时：每 1 秒 tick，共 10 秒
local seq = threadpool:timer(10, 1, function (v, tick)
    print("tick", tick)
end, function (v)
    print("计时结束")
end)

-- 取消
threadpool:kick(seq)
```

---

### Mini

- 开放级别：✅ 已确认导出（脚本环境构造时代码中显式注入）
- 说明：参数 / 属性类型定义表（`CreateParamsDef()` 生成），组件与场景数据定义属性类型时使用，例如 `Mini.Enum`、`Mini.Number`、`Mini.String`、`Mini.Bool`、`Mini.Vec3`、`Mini.Color`、`Mini.Array`、`Mini.Model`、`Mini.Item`、`Mini.Block` 等。
- 来源（源码）：`ScriptEnvMgr:AddEnumToFenv()`（`fenv.Mini = CreateParamsDef()`）；定义见 `ugc/framework/base/ParamsTypeDef.lua`
- 成员：
  - `Mini.Enum(tab)` — 定义枚举类型（编辑器下拉选项）
  - `Mini.Number(value) / Mini.String(value) / Mini.Bool(value)` — 定义基础类型，带默认值
  - `Mini.Vec2 / Mini.Vec3 / Mini.Color / Mini.Scale / Mini.Rotation` — 定义向量 / 颜色 / 缩放 / 旋转类型
  - `Mini.Array / Mini.CheckList` — 定义数组 / 多选列表
  - `Mini.Item / Mini.Block / Mini.Model / Mini.Buff / Mini.Sound` — 定义资源引用类型

- 示例：

```lua
local ColliderType = Mini.Enum({
    Air   = { value = 0, displayName = "空气", sort = 1 },
    Solid = { value = 1, displayName = "固体", sort = 2 },
})
```

---

### bit

- 开放级别：✅ 已确认导出（脚本环境构造时代码中显式注入）
- 说明：位运算库（`require("bit")` 中的函数集合），用于标志位运算。
- 来源（源码）：`ScriptEnvMgr:CreateBaseScriptFenv()`（`bit = virBit`）
- 成员：
  - `bit.band(a, b) / bit.bor(a, b) / bit.bxor(a, b) / bit.bnot(a)` — 按位与 / 或 / 异或 / 取反
  - `bit.lshift(a, n) / bit.rshift(a, n) / bit.arshift(a, n)` — 左移 / 逻辑右移 / 算术右移
  - `bit.tobit(x) / bit.tohex(x, n)` — 转 32 位整型 / 转十六进制字符串

- 示例：

```lua
local flags = bit.bor(1, 4)   -- 5
print(bit.band(flags, 4))    -- 4
```

---

### JSON / wrapper / ErrorCode / ScriptSupportEvent / CurEventParam / EVENTDATE

- 开放级别：🔒 白名单登记（`ScriptFenvG` / `_ScriptFenv_G_`，随引擎版本可能变化）
- 说明：引擎注入的全局对象与常量表：`JSON`（`decode/encode`）、`wrapper`（内部包装表）、`ErrorCode`（`OK=0`、`TIMEOUT=1000`、`NOT_IN_THREAD=1006`）、`ScriptSupportEvent`（脚本支持的事件枚举）、`CurEventParam`（当前触发事件的参数表）、`EVENTDATE`（事件相关常量）。
- 来源（源码）：`GameVmApiConfig._ScriptFenv_G_` 白名单；`GameVmSupport.lua` 的 `wrapper`/`ErrorCode`

- 示例：

```lua
local data = json2table('{"a":1}')   -- 等价 JSON.decode
print(ErrorCode.OK)                  -- 0
```

---

## 类型增强方法（table / string）

`GetDevLuaBaseAPI()` 会把下列方法注入脚本环境的 `table` / `string`，其中 `table.equal`、`table.clone`、`string.split`、`string.Trim` 是标准库没有的。

| 方法 | 返回 | 说明 | 开放级别 |
| --- | --- | --- | --- |
| `table.equal(t1, t2)` | [**`boolean`**](enums.md#lua_type) | 深比较两个表是否相等（标准库没有） | ✅ 已确认导出 |
| `table.clone(t)` | [**`table`**](enums.md#lua_type) | 拷贝表（浅拷贝） | ✅ 已确认导出 |
| `table.maxn(t) / table.getn(t)` | [**`number`**](enums.md#lua_type) | 取表最大数字下标 / 长度（Lua 5.1 兼容函数） | ✅ 已确认导出 |
| `string.split(str, sep)` | [**`table`**](enums.md#lua_type) | 按分隔符拆分为数组 | ✅ 已确认导出 |
| `string.Trim(str)` | [**`string`**](enums.md#lua_type) | 去掉首尾空白 | ✅ 已确认导出 |

```lua
local a = { 1, 2, 3 }
local b = table.clone(a)
print(table.equal(a, b))      -- true
print(string.split("a|b", "|")[2])  -- b
print(string.Trim("  hi  "))  -- hi
```

---

## 被禁用 / 受限的全局

脚本沙箱对这些标准全局做了屏蔽或改写，避免脚本逃逸出沙箱。

| 全局 | 处理 | 说明 |
| --- | --- | --- |
| `io = {}` | 空表 | 禁止访问文件系统 |
| `package = {}` | 空表 | 禁止访问模块系统 |
| `require / loadfile / dofile / loadstring` | 空函数 | 禁止动态加载；`loadstring` 会提示改用 `LoadLuaScript` |
| `debug.traceback()` | 恒返回 `""` | 禁止通过 traceback 暴露引擎调用栈 |
| `getmetatable(t)` | 受限 | 仅当 t 为 table 时返回元表，其余返回 nil |
| `os` | 裁剪 | 仅保留 `os.time` / `os.date`，组件环境额外提供 `os.timeMs()`，其余 os 接口不可用 |

---

## 其它登记在全局白名单中的枚举 / 常量表

以下标识符登记在 `ScriptFenvG` / `_ScriptFenv_G_` 白名单中，绝大多数是**枚举常量表**（用于给接口传参），少量为引擎工具函数。

| 分类 | 标识符 |
| --- | --- |
| 天气与天空盒 | SKYBOXFILTERSWITCH、SKYBOXSWITCH、SKYBOXFILTER、SKYBOXPARTICLE、SkyboxAttrNoTime、SKYBOXATTR、SKYBOXCOLOR、SKYBOXMAP、WEATHERGROUP、WEATHERSTATUS |
| 相机 | CameraRotate、CameraModel、CameraEditState、ABSOLUTECAMPTYPE、VIEWPORTTYPE |
| 移动 / 动作 | MOVETYPE、PLAYERMOTION、CREATUREMOTION、ANIMMODE、FACE_DIRECTION、WOKESTAGE |
| 方块 / 地形 | BLOCKSTATUS、BLOCKATTR、BLOCKID、TerrainType、WorldType |
| 道具 / 背包 | ITEMATTR、BACKPACK_TYPE、EQUIP_SLOT_TYPE、STORAGEID、FURNACEID、DROPMODE、VIEDOPLAYMODE |
| 战斗 / 属性 | HURTTYPE、PLAYERATTR、CREATUREATTR、TEAMATTR、TEAM_RESULTS、MODATTRIB_TYPE、GameActorType、GameActorTypeToObjType、OBJ_TYPE、ACTORBODY_EFFECT、GSOUND_TYPE |
| 地图标记 / 规则 | MAPMARK_TYPE、GAMEMAKER_RULE、SORT、VARTYPE、KEYSTYPE、RESLIBTYPE、GRAPHICS、LinearTransformation、QQMUSICOP |
| 功能系统 | MiniCurrency、MiniShopPage、PlayerRelations、AreaSimilarity、MinicodeCourseJudgment、MinicodeCourseVisible |
| 背包 / 快捷栏起始下标 | EQUIP_START_INDEX、STORAGE_START_INDEX、SHORTCUTEX_START_INDEX、SHORTCUT_START_INDEX、BACKPACK_START_INDEX |
