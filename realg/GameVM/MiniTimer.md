# GameVM.MiniTimer — 计时器

> realG 访问路径：`GameVM.MiniTimer`；源码：`luascript/ugc/logic/api/minitimer.lua`。

触发器计时器的创建、启停、剩余时间。

- 官方 UGC 模块：`ServiceEnv.Timer` → [`ugc/modules/Timer.md`](../../ugc/modules/Timer.md)

## 调用方式

```lua
local MiniTimer = GameVM.MiniTimer
-- 之后用 MiniTimer:方法名(参数) 调用
```

- 方法名以 lowCamelCase 为主（个别历史方法为 PascalCase），与 UGC 上层的 PascalCase 命名不同。
- `GameVM` 在触发/逻辑 VM 初始化后可用；若为 `nil`，说明当前运行环境尚未初始化触发器 VM。
- 也可用 `require("luascript.ugc.logic.api.<file>").new()` 创建独立实例，但一般直接使用 `GameVM.<Module>` 单例。

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`changeTimeInterval`](#changetimeinterval) | `id, interval` | 修改时间Interval |
| [`changeTimerTime`](#changetimertime) | `id, curtime` | 改变计时器计时 |
| [`createTimer`](#createtimer) | `name` | 添加计时器 |
| [`createTimerWithParentID`](#createtimerwithparentid) | `id, owid` | 创建计时器WithParentID |
| [`deleteTimer`](#deletetimer) | `id` | 删除计时器 |
| [`exitGame`](#exitgame) | `owid` | exit游戏 |
| [`getTimerTime`](#gettimertime) | `id` | 获取计时器时间 |
| [`hideTimerWnd`](#hidetimerwnd) | `playerids, timerid` | 隐藏指定玩家的计时器窗口 （来源：官方 Wiki） |
| [`isExist`](#isexist) | `id` | 计时器是否存在 |
| [`loadTimerCache`](#loadtimercache) | `owid, reset` | load计时器Cache |
| [`pauseTimer`](#pausetimer) | `id` | 暂停对应计时器 |
| [`resumeTimer`](#resumetimer) | `id` | 恢复计时器计时 |
| [`saveTimerCache`](#savetimercache) | `owid` | save计时器Cache |
| [`showTimerTips`](#showtimertips) | `playerids, timerid, text, show` | 显示计时器提示窗 |
| [`showTimerWnd`](#showtimerwnd) | `playerids, timerid, title` | 给指定玩家显示计时器窗口（已显示则替换） （来源：官方 Wiki） |
| [`startBackwardTimer`](#startbackwardtimer) | `id, interval, repeated` | 启动倒计时类型计时器 |
| [`startForwardTimer`](#startforwardtimer) | `id` | 启动正向计时器 |
| [`stopTimer`](#stoptimer) | `id` | 停止计时器 |
| [`transPlayersid`](#transplayersid) | `playerids` | 获取全部玩家,可限制存活情况 |
| [`updateTick`](#updatetick) | `—` | 更新刻 |

## 方法详情

### `changeTimeInterval`

`GameVM.MiniTimer:changeTimeInterval(id, interval)`

- **参数**：
  - `id`: `number` — ID
  - `interval`: `number` — 间隔时间
- **返回值**（源码返回表达式）：`ErrorCode.FAILED`
- **说明**：修改时间Interval。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.MiniTimer:changeTimeInterval(0, 0)
```

### `changeTimerTime`

`GameVM.MiniTimer:changeTimerTime(id, curtime)`

- **参数**：
  - `id`: `number` — 计时器ID
  - `curtime`: `number` — 当前秒数
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：改变计时器计时。*（来源：GameVMConfig 底层 SS 接口定义（`minitimer2.changeTimerTime`））*
- **实现**：源码中调用 `self.Mini.minitimer2.changeTimerTime`。
- **对应 UGC 接口**：`ServiceEnv.Timer:ChangeTimerTime` —— 见 [`Timer`](../../ugc/modules/Timer.md#changetimertime)。

- **示例**：

```lua
GameVM.MiniTimer:changeTimerTime(0, 0)
```

### `createTimer`

`GameVM.MiniTimer:createTimer(name)`

- **参数**：
  - `name`: `string` — 计时器名称
- **返回值**：`ErrorCode.OK, id:int:计时器索引`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：添加计时器。*（来源：GameVMConfig 底层 SS 接口定义（`minitimer2.createTimer`））*
- **实现**：源码中调用 `self.Mini.minitimer2.createTimer`。
- **对应 UGC 接口**：`ServiceEnv.Timer:CreateTimer` —— 见 [`Timer`](../../ugc/modules/Timer.md#createtimer)。

- **示例**：

```lua
local ret, id = GameVM.MiniTimer:createTimer("test")
print(ret, id)
```

### `createTimerWithParentID`

`GameVM.MiniTimer:createTimerWithParentID(id, owid)`

- **参数**：
  - `id`: `number` — ID
  - `owid`: `number` — ID
- **返回值**（源码返回表达式）：`ErrorCode.FAILED`
- **说明**：创建计时器WithParentID。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.MiniTimer:createTimerWithParentID(0, 0)
```

### `deleteTimer`

`GameVM.MiniTimer:deleteTimer(id)`

- **参数**：
  - `id`: `number` — 计时器ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：删除计时器。*（来源：GameVMConfig 底层 SS 接口定义（`minitimer2.deleteTimer`））*
- **实现**：源码中调用 `self.Mini.minitimer2.deleteTimer`。
- **对应 UGC 接口**：`ServiceEnv.Timer:DeleteTimer` —— 见 [`Timer`](../../ugc/modules/Timer.md#deletetimer)。

- **示例**：

```lua
GameVM.MiniTimer:deleteTimer(0)
```

### `exitGame`

`GameVM.MiniTimer:exitGame(owid)`

- **参数**：
  - `owid`: `number` — ID
- **返回值**（源码返回表达式）：`ErrorCode.FAILED`
- **说明**：exit游戏。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.MiniTimer:exitGame(0)
```

### `getTimerTime`

`GameVM.MiniTimer:getTimerTime(id)`

- **参数**：
  - `id`: `number` — 计时器ID
- **返回值**：`ErrorCode.OK, second:int:计时器运行时间`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取计时器时间。*（来源：GameVMConfig 底层 SS 接口定义（`minitimer2.getTimerTime`））*
- **实现**：源码中调用 `self.Mini.minitimer2.getTimerTime`。
- **对应 UGC 接口**：`ServiceEnv.Timer:GetTimerTime` —— 见 [`Timer`](../../ugc/modules/Timer.md#gettimertime)。

- **示例**：

```lua
local ret, second = GameVM.MiniTimer:getTimerTime(0)
print(ret, second)
```

### `hideTimerWnd`

`GameVM.MiniTimer:hideTimerWnd(playerids, timerid)`

- **参数**：
  - `playerids`: `number / table` — 玩家Uin或Uin数组
  - `timerid`: `number` — ID
- **返回值**（参考 UGC 上层接口）：
  - `ret`: `boolean` — 是否成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：隐藏指定玩家的计时器窗口 （来源：官方 Wiki）。*（来源：UGC 官方接口 `Timer.HideTimerWnd` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.Timer:HideTimerWnd` —— 见 [`Timer`](../../ugc/modules/Timer.md#hidetimerwnd)。

- **示例**：

```lua
GameVM.MiniTimer:hideTimerWnd(0, 0)
```

### `isExist`

`GameVM.MiniTimer:isExist(id)`

- **参数**：
  - `id`: `number` — 计时器ID
- **返回值**：`result:bool`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
  - 判断类接口：通常只返回 `ret`，`0` 表示条件成立，非 0 表示不成立/失败；UGC 上层接口会转成 boolean。
- **说明**：计时器是否存在。*（来源：GameVMConfig 底层 SS 接口定义（`minitimer2.isExist`））*
- **实现**：源码中调用 `self.Mini.minitimer2.isExist`。
- **对应 UGC 接口**：`ServiceEnv.Timer:IsExist` —— 见 [`Timer`](../../ugc/modules/Timer.md#isexist)。

- **示例**：

```lua
local ret = GameVM.MiniTimer:isExist(0)
print(ret == ErrorCode.OK)
```

### `loadTimerCache`

`GameVM.MiniTimer:loadTimerCache(owid, reset)`

- **参数**：
  - `owid`: `number` — ID
  - `reset`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`ErrorCode.FAILED`
- **说明**：load计时器Cache。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.MiniTimer:loadTimerCache(0, 0)
```

### `pauseTimer`

`GameVM.MiniTimer:pauseTimer(id)`

- **参数**：
  - `id`: `number` — 计时器ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：暂停对应计时器。*（来源：GameVMConfig 底层 SS 接口定义（`minitimer2.pauseTimer`））*
- **实现**：源码中调用 `self.Mini.minitimer2.pauseTimer`。
- **对应 UGC 接口**：`ServiceEnv.Timer:PauseTimer` —— 见 [`Timer`](../../ugc/modules/Timer.md#pausetimer)。

- **示例**：

```lua
GameVM.MiniTimer:pauseTimer(0)
```

### `resumeTimer`

`GameVM.MiniTimer:resumeTimer(id)`

- **参数**：
  - `id`: `number` — 计时器ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：恢复计时器计时。*（来源：GameVMConfig 底层 SS 接口定义（`minitimer2.resumeTimer`））*
- **实现**：源码中调用 `self.Mini.minitimer2.resumeTimer`。
- **对应 UGC 接口**：`ServiceEnv.Timer:ResumeTimer` —— 见 [`Timer`](../../ugc/modules/Timer.md#resumetimer)。

- **示例**：

```lua
GameVM.MiniTimer:resumeTimer(0)
```

### `saveTimerCache`

`GameVM.MiniTimer:saveTimerCache(owid)`

- **参数**：
  - `owid`: `number` — ID
- **返回值**（源码返回表达式）：`ErrorCode.FAILED`
- **说明**：save计时器Cache。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.MiniTimer:saveTimerCache(0)
```

### `showTimerTips`

`GameVM.MiniTimer:showTimerTips(playerids, timerid, text, show)`

- **参数**：
  - `playerids`: `table` — 参数（按实际语义填写）
  - `timerid`: `number` — ID
  - `text`: `string` — 参数（按实际语义填写）
  - `show`: `boolean` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：显示计时器提示窗。*（来源：GameVMConfig 底层 SS 接口定义（`minitimer2.showTimerTips`））*
- **实现**：源码中调用 `self.Mini.minitimer2.showTimerTips`。

- **示例**：

```lua
GameVM.MiniTimer:showTimerTips(0, 0, "test", true)
```

### `showTimerWnd`

`GameVM.MiniTimer:showTimerWnd(playerids, timerid, title)`

- **参数**：
  - `playerids`: `number / table` — 玩家Uin或Uin数组
  - `timerid`: `number` — 计时器ID
  - `title`: `string / nil` — 标题
- **返回值**（参考 UGC 上层接口）：
  - `ret`: `boolean` — 是否成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：给指定玩家显示计时器窗口（已显示则替换） （来源：官方 Wiki）。*（来源：UGC 官方接口 `Timer.ShowTimerWnd` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.Timer:ShowTimerWnd` —— 见 [`Timer`](../../ugc/modules/Timer.md#showtimerwnd)。

- **示例**：

```lua
GameVM.MiniTimer:showTimerWnd(0, 0, "test")
```

### `startBackwardTimer`

`GameVM.MiniTimer:startBackwardTimer(id, interval, repeated)`

- **参数**：
  - `id`: `number` — 计时器ID
  - `interval`: `number` — 起始秒数
  - `repeated`: `boolean / nil` — 是否循环
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：启动倒计时类型计时器。*（来源：GameVMConfig 底层 SS 接口定义（`minitimer2.startBackwardTimer`））*
- **实现**：源码中调用 `self.Mini.minitimer2.startBackwardTimer`。
- **对应 UGC 接口**：`ServiceEnv.Timer:StartBackwardTimer` —— 见 [`Timer`](../../ugc/modules/Timer.md#startbackwardtimer)。

- **示例**：

```lua
GameVM.MiniTimer:startBackwardTimer(0, 0, 0)
```

### `startForwardTimer`

`GameVM.MiniTimer:startForwardTimer(id)`

- **参数**：
  - `id`: `number` — 计时器ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：启动正向计时器。*（来源：GameVMConfig 底层 SS 接口定义（`minitimer2.startForwardTimer`））*
- **实现**：源码中调用 `self.Mini.minitimer2.startForwardTimer`。
- **对应 UGC 接口**：`ServiceEnv.Timer:StartForwardTimer` —— 见 [`Timer`](../../ugc/modules/Timer.md#startforwardtimer)。

- **示例**：

```lua
GameVM.MiniTimer:startForwardTimer(0)
```

### `stopTimer`

`GameVM.MiniTimer:stopTimer(id)`

- **参数**：
  - `id`: `number` — 计时器ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：停止计时器。*（来源：GameVMConfig 底层 SS 接口定义（`minitimer2.stopTimer`））*
- **实现**：源码中调用 `self.Mini.minitimer2.stopTimer`。
- **对应 UGC 接口**：`ServiceEnv.Timer:StopTimer` —— 见 [`Timer`](../../ugc/modules/Timer.md#stoptimer)。

- **示例**：

```lua
GameVM.MiniTimer:stopTimer(0)
```

### `transPlayersid`

`GameVM.MiniTimer:transPlayersid(playerids)`

- **参数**：
  - `playerids`: `number` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK, num:number:数量, array:table:玩家ID数组`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取全部玩家,可限制存活情况。*（来源：GameVMConfig 底层 SS 接口定义（`World:getAllPlayers`））*
- **实现**：源码中调用 `GameVM.World:getAllPlayers`。

- **示例**：

```lua
local ret, num, array = GameVM.MiniTimer:transPlayersid(0)
print(ret, num, array)
```

### `updateTick`

`GameVM.MiniTimer:updateTick()`

- **参数**：无
- **返回值**（源码返回表达式）：`ErrorCode.FAILED`
- **说明**：更新刻。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.MiniTimer:updateTick()
```

