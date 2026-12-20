# Log 日志接口

> **realG 环境调用方式**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。
> 在 realG 中，请把调用前缀 `Log:` 替换为 `ServiceEnv.Log:`（推荐，带框架包装与限频/日志）；也可用未包装的 `Service.Log:`。
> 方法签名末尾的参数列表、返回值、说明与示例均保持官方 UGC 环境写法，参数语义不变。

---


> 本页方法**签名以 3.0 引擎源码 `services/Log.lua` 为准**；**说明优先采用官方 Wiki**，官方未收录的接口由源码推断生成。
> **调用前缀**：`Log` （即源码中的 `local Log = {}` 类）。
> 说明来源约定：标注「（来源：官方 Wiki）」的为官方文档原文；标注「由源码推断」的为基于引擎源码的推断，请以游戏内实际表现为准。

本类共提取 **15** 个公开方法（其中 **0** 个有官方 Wiki 说明）。

> API 可用性（DevApiCfg）：可调用 **0** ｜ 🔒 仅 services **6** ｜ 🚫 未登记 **9**。
> 调用限制（DevApiCfg）：🔐 白名单 **0** ｜ ⏱ 限频 **0** ｜ 🔁 同步参数/重发 **0**（逐条写在每个接口的「调用限制」里）。
> 标记说明：**无标记** = 登记于 `devServices`，组件脚本可直接调用；🔒 = 仅在 `services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）；🚫 = `services` / `devServices` 均未登记；🔐 = 带 `[DevApiRType.WhiteList]` 白名单限制（需命中白名单才可调用）；⏱ = 带 `TimeLimit` / `Uin_TimeLimit` 限频。标记可叠加，如 `🔒🔐`、`🔐⏱`。

## 方法列表

| 方法 | 简介 |
| --- | --- |
| [GetAllMessage](#getallmessage) 🔒 | 💡 获取全部消息并拼接为字符串 |
| [IsOpenLog](#isopenlog) 🚫 | 💡 判定日志 |
| [GetStrFromLine](#getstrfromline) 🚫 | 💡 从线获取字符串 |
| [DealLog](#deallog) 🚫 | 💡 处理日志 |
| [RefreshOpenLog](#refreshopenlog) 🔒 | 💡 刷新「开启日志」状态 |
| [ModLoad](#modload) 🚫 | 💡 加载Mod |
| [PcallError](#pcallerror) 🚫 | 💡 输出一条 Lua 运行错误信息（记录日志并上报） |
| [PcallErrorInfo](#pcallerrorinfo) 🚫 | 💡 记录并输出 Lua 运行错误信息（含堆栈回溯，可关联触发组件） |
| [Print](#print) 🔒 | 💡 打印 |
| [PrintDevLog](#printdevlog) 🚫 | 💡 打印开发版本日志 |
| [PrintLog](#printlog) 🚫 | 💡 打印日志 |
| [PrintRunInfo](#printruninfo) 🚫 | 💡 打印信息 |
| [PrintTable](#printtable) 🔒 | 💡 打印表 |
| [ReportError](#reporterror) 🔒 | 💡 上报错误 |
| [TableToString](#tabletostring) 🔒 | 💡 将表转换为字符串（格式化输出） |

## 详细接口

## GetAllMessage [​](#getallmessage)

`Log:GetAllMessage(...)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - ...: [**`any`**](../enums.md#lua_type) 任意数量的待拼接消息（表 / 数组 / 其它值）

- 返回值及类型：
  - result: [**`string`**](../enums.md#lua_type) 返回获取到的全部消息（类型：string）

- 该方法的其他说明：
  获取全部消息并拼接为字符串。逐个处理变参：表用 TableToString 序列化；userdata 先经 Service.Data.Array:ConvertNomalArray 归一后再序列化或 tostring；其它值直接 tostring，最终用逗号连接返回。常用于把一组日志参数合并成一条文本。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取全部消息并拼接为字符串
    local result = Log:GetAllMessage(...)
    print(result)
```

**说明**

获取全部消息并拼接为字符串：逐个处理变参——表用 `TableToString` 序列化；userdata 先经 `Service.Data.Array:ConvertNomalArray` 归一后再序列化或 `tostring`；其它值直接 `tostring`，最终用逗号连接。

```lua
local msg = Log:GetAllMessage("a", {k = 1}, 123)
```

> ⚠️ 未登记于 DevApiCfg；返回拼接后的字符串。


## IsOpenLog [​](#isopenlog)

`Log:IsOpenLog()`

- **API 信息**：🚫 未注入全局服务（`DevApiCfg.services` / `devServices` 均未登记）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回布尔值（true/false）表示判定结果

- 该方法的其他说明：
  判定日志。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 判定日志
    Log:IsOpenLog()
```


## GetStrFromLine [​](#getstrfromline)

`Log:GetStrFromLine(str, n)`

- **API 信息**：🚫 未注入全局服务（`DevApiCfg.services` / `devServices` 均未登记）

- 参数及类型：
  - str: [**`string`**](../enums.md#lua_type) 字符串内容
  - n: [**`number`**](../enums.md#lua_type) 槽位/数量

- 返回值及类型：
  - result: [**`nil/table`**](../enums.md#lua_type) 返回获取到的字符串线（类型：nil/table）

- 该方法的其他说明：
  从线获取字符串。注意：涉及遍历或批量处理；当条件不满足时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local str = "line1,line2,line3"

for i = 1, 3 do
    print(i, Log:GetStrFromLine(str, i))
end
```


## DealLog [​](#deallog)

`Log:DealLog(logLevel, error, info)`

- **API 信息**：🚫 未注入全局服务（`DevApiCfg.services` / `devServices` 均未登记）

- 参数及类型：
  - logLevel: [**`number`**](../enums.md#lua_type) 数值参数；取值见[枚举参考 · `LogLevel`](../enums.md#cmpenv-loglevel)（共 3 项，如 `LogLevel.Print`）
  - error: [**`string`**](../enums.md#lua_type) 错误信息
  - info: [**`table`**](../enums.md#lua_type) 表/数据结构

- 返回值及类型：
  - result: [**`string`**](../enums.md#lua_type) 返回日志（类型：string）

- 该方法的其他说明：
  处理日志。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 处理日志
    local result = Log:DealLog(LogLevel.Print, "错误信息", { })
    print(result)
```


## RefreshOpenLog [​](#refreshopenlog)

`Log:RefreshOpenLog(isOpen)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - isOpen: [**`boolean`**](../enums.md#lua_type) 是否开启日志

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) （无返回值）

- 该方法的其他说明：
  刷新「开启日志」状态。把内部标志 isOpenDevLog 设置为传入的 isOpen，用于控制 PrintDevLog 等开发日志是否输出。无返回值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 刷新「开启日志」状态
    Log:RefreshOpenLog(true)
```

**说明**

刷新「开启日志」状态：把内部标志 `isOpenDevLog` 设为传入的 `isOpen`，用于控制 `PrintDevLog` 等开发日志是否输出。

```lua
Log:RefreshOpenLog(true)
```

> ⚠️ 未登记于 DevApiCfg；无返回值。


## ModLoad [​](#modload)

`Log:ModLoad(...)`

- **API 信息**：🚫 未注入全局服务（`DevApiCfg.services` / `devServices` 均未登记）

- 参数及类型：
  - ...: [**`any`**](../enums.md#lua_type) 可变参数

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) （无返回值）

- 该方法的其他说明：
  加载Mod。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 加载Mod
    Log:ModLoad(...)
```


## PcallError [​](#pcallerror)

`Log:PcallError(message)`

- **API 信息**：🚫 未注入全局服务（`DevApiCfg.services` / `devServices` 均未登记）

- 参数及类型：
  - message: [**`string`**](../enums.md#lua_type) 文本内容

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) （无返回值）

- 该方法的其他说明：
  输出一条 Lua 运行错误信息（记录日志并上报）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 输出一条 Lua 运行错误信息（记录日志并上报）
    Log:PcallError("提示消息")
```


## PcallErrorInfo [​](#pcallerrorinfo)

`Log:PcallErrorInfo(cmp, message)`

- **API 信息**：🚫 未注入全局服务（`DevApiCfg.services` / `devServices` 均未登记）

- 参数及类型：
  - cmp: [**`table`**](../enums.md#lua_type) 表/数据
  - message: [**`string`**](../enums.md#lua_type) 文本内容

- 返回值及类型：
  - result: [**`boolean/nil/table`**](../enums.md#lua_type) 返回报错信息信息（类型：boolean/nil/table）

- 该方法的其他说明：
  记录并输出 Lua 运行错误信息（含堆栈回溯，可关联触发组件）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 记录并输出 Lua 运行错误信息（含堆栈回溯，可关联触发组件）
    local result = Log:PcallErrorInfo(nil, "提示消息")
    print(result)
```


## Print [​](#print)

`Log:Print(...)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - ...: [**`any`**](../enums.md#lua_type) 任意数量的打印内容

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) （无返回值）

- 该方法的其他说明：
  打印。仅在日志开启(isOpenLog)时输出：经 _G.FormatPrint(3, ...) 格式化后调用 MiniLog，移动端改调 MiniLogError。内容为变参可变。无返回值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
Log:Print("玩家进入:", Player:GetHostUin())
```

**说明**

打印。仅在日志开启（`isOpenLog`）时输出：经 `_G.FormatPrint(3, ...)` 格式化后调用 `MiniLog`，移动端改调 `MiniLogError`。

```lua
Log:Print("hello", 123)
```

> ⚠️ 无返回值；日志关闭时不输出。


## PrintDevLog [​](#printdevlog)

`Log:PrintDevLog(logType, logLevel, error, info, isNotPrintMiniLog)`

- **API 信息**：🚫 未注入全局服务（`DevApiCfg.services` / `devServices` 均未登记）

- 参数及类型：
  - logType: [**`number`**](../enums.md#lua_type) 日志类型；取值见[枚举参考 · `LogLevel`](../enums.md#cmpenv-loglevel)（共 3 项，如 `LogLevel.Print`）
  - logLevel: [**`number`**](../enums.md#lua_type) 数值参数；取值见[枚举参考 · `LogLevel`](../enums.md#cmpenv-loglevel)（共 3 项，如 `LogLevel.Print`）
  - error: [**`string`**](../enums.md#lua_type) 错误信息
  - info: [**`table`**](../enums.md#lua_type) 表/数据结构
  - isNotPrintMiniLog: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) （无返回值）

- 该方法的其他说明：
  打印开发版本日志。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 打印开发版本日志
    Log:PrintDevLog(1, LogLevel.Print, "text", { name = "测试", value = 1 }, true)
```


## PrintLog [​](#printlog)

`Log:PrintLog(logLevel, error, info, isNeedTrace)`

- **API 信息**：🚫 未注入全局服务（`DevApiCfg.services` / `devServices` 均未登记）

- 参数及类型：
  - logLevel: [**`number`**](../enums.md#lua_type) 数值参数；取值见[枚举参考 · `LogLevel`](../enums.md#cmpenv-loglevel)（共 3 项，如 `LogLevel.Print`）
  - error: [**`string`**](../enums.md#lua_type) 错误信息
  - info: [**`table`**](../enums.md#lua_type) 表/数据结构
  - isNeedTrace: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) （无返回值）

- 该方法的其他说明：
  打印日志。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 打印日志
    Log:PrintLog(LogLevel.Print, "text", { name = "测试", value = 1 }, true)
```


## PrintRunInfo [​](#printruninfo)

`Log:PrintRunInfo(...)`

- **API 信息**：🚫 未注入全局服务（`DevApiCfg.services` / `devServices` 均未登记）

- 参数及类型：
  - ...: [**`any`**](../enums.md#lua_type) 可变参数

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) （无返回值）

- 该方法的其他说明：
  打印信息。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 打印信息
    Log:PrintRunInfo(...)
```


## PrintTable [​](#printtable)

`Log:PrintTable(...)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - ...: [**`any`**](../enums.md#lua_type) 任意数量的待打印表

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) （无返回值）

- 该方法的其他说明：
  打印表。源码中为空实现（不做任何处理、无返回值）。未登记于 DevApiCfg。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
Log:PrintTable({ hp = 100, mp = 50 }, 10, 2)   -- 打印表，最多 10 项，缩进 2
```

**说明**

打印表。**源码中为空实现**（函数体为空，不做任何处理）。

> ⚠️ 未登记于 DevApiCfg；无返回值。


## ReportError [​](#reporterror)

`Log:ReportError(modId, msg)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - modId: [**`number`**](../enums.md#lua_type) 模组 ID
  - msg: [**`string`**](../enums.md#lua_type) 错误信息

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) （无返回值）

- 该方法的其他说明：
  上报错误。源码中为空实现（不做任何处理、无返回值），参数 modId、msg 未被使用。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 上报错误
    Log:ReportError(0, "error")
```

**说明**

上报错误。**源码中为空实现**（函数体为空，参数 `modId`、`msg` 均未被使用）。

> ⚠️ 未登记于 DevApiCfg；无返回值。


## TableToString [​](#tabletostring)

`Log:TableToString(value, maxItems, indent)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - value: [**`table`**](../enums.md#lua_type) 待序列化的表
  - maxItems: [**`number`**](../enums.md#lua_type) 最大输出条目数（默认 100）
  - indent: [**`number`**](../enums.md#lua_type) 缩进层级（默认 0）

- 返回值及类型：
  - result: [**`string`**](../enums.md#lua_type) 序列化后的表字符串

- 该方法的其他说明：
  将表转换为字符串（格式化输出）。默认 maxItems=100、indent=0；递归遍历 table 键值，字符串用 %q 转义、数字/布尔用 tostring、其它类型输出类型名，超过 maxItems 时以 ... 截断，并按 indent 缩进。返回序列化后的字符串。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 将表转换为字符串（格式化输出）
    local result = Log:TableToString({}, 100, 0)
    print(result)
```

**说明**

将表转换为字符串（格式化输出）。默认 `maxItems=100`、`indent=0`；递归遍历 table 键值——字符串用 `%q` 转义、数字/布尔用 `tostring`、其它类型输出类型名；超过 `maxItems` 时以 `...` 截断，并按 `indent` 缩进。

**参数说明**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `value` | table | 待序列化的表 |
| `maxItems` | number | 最大输出条目数（默认 100） |
| `indent` | number | 缩进层级（默认 0） |

```lua
print(Log:TableToString({a = 1, b = "x"}))
```

> ⚠️ 返回序列化后的字符串。
