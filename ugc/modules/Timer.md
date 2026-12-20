# Timer 计时器接口

> **realG 环境调用方式**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。
> 在 realG 中，请把调用前缀 `Timer:` 替换为 `ServiceEnv.Timer:`（推荐，带框架包装与限频/日志）；也可用未包装的 `Service.Timer:`。
> 方法签名末尾的参数列表、返回值、说明与示例均保持官方 UGC 环境写法，参数语义不变。

---


> 本页方法**签名以 3.0 引擎源码 `services/Timer.lua` 为准**；**说明优先采用官方 Wiki**，官方未收录的接口由源码推断生成。
> **调用前缀**：`Timer` （即源码中的 `local Timer = {}` 类）。
> 说明来源约定：标注「（来源：官方 Wiki）」的为官方文档原文；标注「由源码推断」的为基于引擎源码的推断，请以游戏内实际表现为准。

本类共提取 **14** 个公开方法（其中 **12** 个有官方 Wiki 说明）。

> API 可用性（DevApiCfg）：可调用 **12** ｜ 🔒 仅 services **2** ｜ 🚫 未登记 **0**。
> 调用限制（DevApiCfg）：🔐 白名单 **0** ｜ ⏱ 限频 **0** ｜ 🔁 同步参数/重发 **0**（逐条写在每个接口的「调用限制」里）。
> 标记说明：**无标记** = 登记于 `devServices`，组件脚本可直接调用；🔒 = 仅在 `services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）；🚫 = `services` / `devServices` 均未登记；🔐 = 带 `[DevApiRType.WhiteList]` 白名单限制（需命中白名单才可调用）；⏱ = 带 `TimeLimit` / `Uin_TimeLimit` 限频。标记可叠加，如 `🔒🔐`、`🔐⏱`。

## 方法列表

| 方法 | 简介 |
| --- | --- |
| [IsExist](#isexist) | 📘 判断计时器ID是否存在 |
| [IsPause](#ispause) 🔒 | 💡 判断指定计时器ID是否处于暂停状态 |
| [IsPlaying](#isplaying) 🔒 | 💡 判断指定计时器ID是否正在运行（播放中） |
| [GetTimerTime](#gettimertime) | 📘 获取计时器当前时间（正向/倒计时都适用） |
| [CreateTimer](#createtimer) | 📘 创建一个计时器并返回ID |
| [DeleteTimer](#deletetimer) | 📘 删除一个计时器 |
| [StartBackwardTimer](#startbackwardtimer) | 📘 启动倒计时（从 interval 开始往下走） |
| [StartForwardTimer](#startforwardtimer) | 📘 启动正向计时（从0往上走） |
| [PauseTimer](#pausetimer) | 📘 暂停一个正在运行的计时器 |
| [ResumeTimer](#resumetimer) | 📘 恢复一个已暂停的计时器 |
| [StopTimer](#stoptimer) | 📘 停止一个正在运行的计时器 |
| [ShowTimerWnd](#showtimerwnd) | 📘 给指定玩家显示计时器窗口（已显示则替换） |
| [HideTimerWnd](#hidetimerwnd) | 📘 隐藏指定玩家的计时器窗口 |
| [ChangeTimerTime](#changetimertime) | 📘 把计时器当前时间改成指定秒数 |

## 详细接口

## IsExist [​](#isexist)

`Timer:IsExist(id)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - id: [**`number`**](../enums.md#lua_type) 计时器ID

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否存在

- 该方法的其他说明：
  判断计时器ID是否存在  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isExist = Timer:IsExist(timerId)
```


## IsPause [​](#ispause)

`Timer:IsPause(id)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - id: [**`number/string`**](../enums.md#lua_type) ID

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回布尔值（true/false）表示判定结果

- 该方法的其他说明：
  判断指定计时器ID是否处于暂停状态。id 为空或 TimerMgr 不可用时返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 判断指定计时器ID是否处于暂停状态
    local result = Timer:IsPause(1)
    print(result)
```

**说明**

判断指定计时器ID是否处于暂停状态（内部转调 `TimerMgr:IsPause`）。

```lua
local paused = Timer:IsPause(timerId)
```

> ⚠️ 未登记于 DevApiCfg；`id` 为空或 `TimerMgr` 不可用时返回 false。


## IsPlaying [​](#isplaying)

`Timer:IsPlaying(id)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - id: [**`number/string`**](../enums.md#lua_type) ID

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回布尔值（true/false）表示判定结果

- 该方法的其他说明：
  判断指定计时器ID是否正在运行（播放中）。id 为空或 TimerMgr 不可用时返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 判断指定计时器ID是否正在运行（播放中）
    local result = Timer:IsPlaying(1)
    print(result)
```

**说明**

判断指定计时器ID是否正在运行（播放中，内部转调 `TimerMgr:IsPlaying`）。

```lua
local playing = Timer:IsPlaying(timerId)
```

> ⚠️ 未登记于 DevApiCfg；`id` 为空或 `TimerMgr` 不可用时返回 false。


## GetTimerTime [​](#gettimertime)

`Timer:GetTimerTime(id)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - id: [**`number`**](../enums.md#lua_type) 计时器ID

- 返回值及类型：
  - runtime: [**`number / nil`**](../enums.md#lua_type) 当前秒数

- 该方法的其他说明：
  获取计时器当前时间（正向/倒计时都适用）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local time = Timer:GetTimerTime(timerId)
```


## CreateTimer [​](#createtimer)

`Timer:CreateTimer(name)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - name: [**`string`**](../enums.md#lua_type) 计时器名称

- 返回值及类型：
  - timerid: [**`number / nil`**](../enums.md#lua_type) 计时器ID

- 该方法的其他说明：
  创建一个计时器并返回ID  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local id = Timer:CreateTimer("timer1")

if id then
    Timer:StartForwardTimer(id)   -- 正计时
    print("已计时:", Timer:GetTimerTime(id), "秒")

    -- Timer:StopTimer(id)
    -- Timer:DeleteTimer(id)
end
```


## DeleteTimer [​](#deletetimer)

`Timer:DeleteTimer(id)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - id: [**`number`**](../enums.md#lua_type) 计时器ID

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  删除一个计时器  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local success = Timer:DeleteTimer(timerId)
```


## StartBackwardTimer [​](#startbackwardtimer)

`Timer:StartBackwardTimer(id, interval, repeated)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - id: [**`number`**](../enums.md#lua_type) 计时器ID
  - interval: [**`number`**](../enums.md#lua_type) 起始秒数
  - repeated: [**`boolean / nil`**](../enums.md#lua_type) 是否循环

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  启动倒计时（从 interval 开始往下走）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local id = Timer:CreateTimer("countdown")

Timer:StartBackwardTimer(id, 1, false)   -- 每秒递减一次，不重复
Timer:ShowTimerWnd({ Player:GetHostUin() }, id, "倒计时")
```


## StartForwardTimer [​](#startforwardtimer)

`Timer:StartForwardTimer(id)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - id: [**`number`**](../enums.md#lua_type) 计时器ID

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  启动正向计时（从0往上走）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local success = Timer:StartForwardTimer(timerId)
```


## PauseTimer [​](#pausetimer)

`Timer:PauseTimer(id)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - id: [**`number`**](../enums.md#lua_type) 计时器ID

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  暂停一个正在运行的计时器  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local success = Timer:PauseTimer(timerId)
```


## ResumeTimer [​](#resumetimer)

`Timer:ResumeTimer(id)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - id: [**`number`**](../enums.md#lua_type) 计时器ID

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  恢复一个已暂停的计时器  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local success = Timer:ResumeTimer(timerId)
```


## StopTimer [​](#stoptimer)

`Timer:StopTimer(id)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - id: [**`number`**](../enums.md#lua_type) 计时器ID

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  停止一个正在运行的计时器  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local success = Timer:StopTimer(timerId)
```


## ShowTimerWnd [​](#showtimerwnd)

`Timer:ShowTimerWnd(playerids, timerid, title)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerids: [**`number / table`**](../enums.md#lua_type) 玩家Uin或Uin数组
  - timerid: [**`number`**](../enums.md#lua_type) 计时器ID
  - title: [**`string / nil`**](../enums.md#lua_type) 标题

- 参数结构说明：

  **`playerids`**

  `playerids` 为要显示计时器窗口的玩家 Uin 数组：

  ```lua
  Timer:ShowTimerWnd({ Player:GetHostUin() }, 1, "倒计时")
  ```

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  给指定玩家显示计时器窗口（已显示则替换）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local success = Timer:ShowTimerWnd(Player:GetHostUin(), timerId, "计时器标题")
```


## HideTimerWnd [​](#hidetimerwnd)

`Timer:HideTimerWnd(playerids)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerids: [**`number / table`**](../enums.md#lua_type) 玩家Uin或Uin数组

- 参数结构说明：

  **`playerids`**

  `playerids` 为要关闭计时器窗口的玩家 Uin 数组：

  ```lua
  Timer:HideTimerWnd({ Player:GetHostUin() })
  ```

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  隐藏指定玩家的计时器窗口  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local success = Timer:HideTimerWnd(Player:GetHostUin())
```


## ChangeTimerTime [​](#changetimertime)

`Timer:ChangeTimerTime(id, curtime)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - id: [**`number`**](../enums.md#lua_type) 计时器ID
  - curtime: [**`number`**](../enums.md#lua_type) 当前秒数

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  把计时器当前时间改成指定秒数  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local success = Timer:ChangeTimerTime(timerId, 60)
```
