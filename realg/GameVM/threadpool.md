# GameVM.threadpool — 线程池

> realG 访问路径：`GameVM.threadpool`；源码：`luascript/ugc/logic/GameVMThreadpool.lua`。

触发器 VM 的协程/异步线程池：work、wait、timer、delay、tick 等。

- 官方 UGC 模块：无直接对应页面（或需通过其他模块间接实现）。

`threadpool` 的方法分 `:`（实例方法，需要 self）和 `.`（静态方法，无 self）两种调用形式。

## 调用方式

```lua
local threadpool = GameVM.threadpool
-- 实例方法用 threadpool:方法名(参数)，静态方法用 threadpool.方法名(参数)
```

- 方法名以 lowCamelCase 为主（个别历史方法为 PascalCase），与 UGC 上层的 PascalCase 命名不同。
- `GameVM` 在触发/逻辑 VM 初始化后可用；若为 `nil`，说明当前运行环境尚未初始化触发器 VM。
- 也可用 `require("luascript.ugc.logic.api.<file>").new()` 创建独立实例，但一般直接使用 `GameVM.<Module>` 单例。

## 属性/字段

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `env` | `table` | 线程池运行环境（线程栈、计时器、帧回调、协程上下文等）。 |
| `status` | `table` | 线程池状态表。 |

这些字段由类定义或 constructor 初始化；直接读写可能影响运行时状态，修改前请确认语义。

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`add_thread`](#add_thread) | `num` | 增加thread |
| [`check_timeout`](#check_timeout) | `—` | 检查timeout |
| [`count`](#count) | `—` | 数量 |
| [`ctx`](#ctx) | `—` | ctx |
| [`dbg`](#dbg) | `—` | dbg |
| [`del_thread`](#del_thread) | `num` | 删除thread |
| [`delay`](#delay) | `timeout, func` | delay |
| [`exit`](#exit) | `—` | exit |
| [`exitByTag`](#exitbytag) | `tag` | exitBy标签 |
| [`free_count`](#free_count) | `—` | free数量 |
| [`get_thread`](#get_thread) | `id` | 获取thread |
| [`init`](#init) | `msec, num` | init |
| [`kick`](#kick) | `seq` | kick |
| [`msec`](#msec) | `—` | msec |
| [`notify`](#notify) | `event, ...` | 通知 |
| [`now`](#now) | `—` | now |
| [`pop_thread`](#pop_thread) | `—` | popthread |
| [`reset`](#reset) | `seq` | 重置 |
| [`sec`](#sec) | `—` | sec |
| [`setenableoutprint`](#setenableoutprint) | `enable` | setenableoutprint |
| [`setfixTime`](#setfixtime) | `msec` | setfix时间 |
| [`tick`](#tick) | `func, ...` | 刻 |
| [`tid`](#tid) | `—` | tid |
| [`timer`](#timer) | `duration, interval, tick_func, finish_func` | 计时器 |
| [`update`](#update) | `local_msec` | 更新 |
| [`wait`](#wait) | `event, time, frame_func` | 等待 |
| [`waitting`](#waitting) | `event` | waitting |
| [`work`](#work) | `f, ...` | work |
| [`workCmp`](#workcmp) | `cmp, f, ...` | workCmp |
| [`wrap`](#wrap) | `func, callback_index, timeout` | wrap |

## 方法详情

### `add_thread`

`GameVM.threadpool:add_thread(num)`

- **参数**：
  - `num`: `number` — 数量
- **返回值**（源码返回表达式）：`false, "num cannot be nil"`；`true, "add thread ok, env.free_thread_stack len = " .. env.free_thread_stack_len`
- **说明**：增加 num 个线程。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.threadpool:add_thread(0)
```

### `check_timeout`

`GameVM.threadpool:check_timeout()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：检查超时线程并回收。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.threadpool:check_timeout()
```

### `count`

`GameVM.threadpool.count()`

- **参数**：无
- **返回值**（源码返回表达式）：`#env.threadid2thread`
- **说明**：返回线程总数。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.threadpool.count()
```

### `ctx`

`GameVM.threadpool:ctx()`

- **参数**：无
- **返回值**（源码返回表达式）：`threadpool.running and threadpool.running.ctx`
- **说明**：返回当前线程的上下文表。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.threadpool:ctx()
```

### `dbg`

`GameVM.threadpool:dbg()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：打印线程池调试信息。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.threadpool:dbg()
```

### `del_thread`

`GameVM.threadpool:del_thread(num)`

- **参数**：
  - `num`: `number` — 数量
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：删除 num 个线程。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.threadpool:del_thread(0)
```

### `delay`

`GameVM.threadpool:delay(timeout, func)`

- **参数**：
  - `timeout`: `number` — 超时时间
  - `func`: `function` — 回调函数
- **返回值**（源码返回表达式）：`threadpool:timer(timeout, timeout, nil, func)`
- **说明**：延迟 timeout 秒后执行 func。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.threadpool:delay(0, function(...) end)
```

### `exit`

`GameVM.threadpool:exit()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：退出线程池并清理所有线程。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.threadpool:exit()
```

### `exitByTag`

`GameVM.threadpool:exitByTag(tag)`

- **参数**：
  - `tag`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：按标签终止线程。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.threadpool:exitByTag(0)
```

### `free_count`

`GameVM.threadpool.free_count()`

- **参数**：无
- **返回值**（源码返回表达式）：`env.free_thread_stack_len`
- **说明**：返回当前空闲线程数量。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.threadpool.free_count()
```

### `get_thread`

`GameVM.threadpool:get_thread(id)`

- **参数**：
  - `id`: `number` — ID
- **返回值**（源码返回表达式）：`env.threadid2thread[id]`
- **说明**：按线程 ID 获取线程对象。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.threadpool:get_thread(0)
```

### `init`

`GameVM.threadpool:init(msec, num)`

- **参数**：
  - `msec`: `number` — 参数（按实际语义填写）
  - `num`: `number` — 数量
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：初始化线程池（线程数量 num，帧间隔 msec）。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.threadpool:init(0, 0)
```

### `kick`

`GameVM.threadpool:kick(seq)`

- **参数**：
  - `seq`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：kick。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.threadpool:kick(0)
```

### `msec`

`GameVM.threadpool:msec()`

- **参数**：无
- **返回值**（源码返回表达式）：`env.msec`
- **说明**：返回当前线程池时间（毫秒）。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.threadpool:msec()
```

### `notify`

`GameVM.threadpool:notify(event, ...)`

- **参数**：
  - `event`: `string` — 参数（按实际语义填写）
  - `...`: `any` — 额外的不定参数
- **返回值**（源码返回表达式）：`thread:resume(ErrorCode.OK, ...)`；`false`
- **说明**：唤醒指定事件上等待的协程。*（来源：按源码语义整理）*

- **示例**：

```lua
-- `...` 按需传入额外参数
GameVM.threadpool:notify("test")
```

### `now`

`GameVM.threadpool:now()`

- **参数**：无
- **返回值**（源码返回表达式）：`env.sec`
- **说明**：返回当前线程池时间（毫秒）。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.threadpool:now()
```

### `pop_thread`

`GameVM.threadpool:pop_thread()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：弹出一个空闲线程。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.threadpool:pop_thread()
```

### `reset`

`GameVM.threadpool:reset(seq)`

- **参数**：
  - `seq`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：重置。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.threadpool:reset(0)
```

### `sec`

`GameVM.threadpool:sec()`

- **参数**：无
- **返回值**（源码返回表达式）：`env.sec`
- **说明**：返回当前线程池时间（秒）。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.threadpool:sec()
```

### `setenableoutprint`

`GameVM.threadpool:setenableoutprint(enable)`

- **参数**：
  - `enable`: `boolean` — 是否启用
- **返回值**（源码返回表达式）：`threadpool`
- **说明**：设置是否把调试输出打印到日志。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.threadpool:setenableoutprint(true)
```

### `setfixTime`

`GameVM.threadpool:setfixTime(msec)`

- **参数**：
  - `msec`: `number` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：设置固定帧时间 msec。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.threadpool:setfixTime(0)
```

### `tick`

`GameVM.threadpool:tick(func, ...)`

- **参数**：
  - `func`: `function` — 回调函数
  - `...`: `any` — 额外的不定参数
- **返回值**（源码返回表达式）：`seq`
- **说明**：在后续 tick 执行 func。*（来源：按源码语义整理）*

- **示例**：

```lua
-- `...` 按需传入额外参数
GameVM.threadpool:tick(function(...) end)
```

### `tid`

`GameVM.threadpool:tid()`

- **参数**：无
- **返回值**（源码返回表达式）：`self.running.id`
- **说明**：tid。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.threadpool:tid()
```

### `timer`

`GameVM.threadpool:timer(duration, interval, tick_func, finish_func)`

- **参数**：
  - `duration`: `number` — 参数（按实际语义填写）
  - `interval`: `number` — 间隔时间
  - `tick_func`: `function` — 参数（按实际语义填写）
  - `finish_func`: `function` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`seq`
- **说明**：创建计时器：duration 总时长、interval 间隔、tick_func 每间隔回调、finish_func 结束回调。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.threadpool:timer(0, 0, function(...) end, function(...) end)
```

### `update`

`GameVM.threadpool:update(local_msec)`

- **参数**：
  - `local_msec`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：更新。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.threadpool:update(0)
```

### `wait`

`GameVM.threadpool:wait(event, time, frame_func)`

- **参数**：
  - `event`: `string` — 参数（按实际语义填写）
  - `time`: `number` — 时间（秒）
  - `frame_func`: `function` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`ErrorCode.NOT_IN_THREAD`；`coroutine.yield()`
- **说明**：让当前协程等待：event 可为事件名或数字秒数，time 为等待秒数，frame_func 可传逐帧回调或 {tick=,update=}；必须在 work 创建的线程中调用，否则返回 ErrorCode.NOT_IN_THREAD。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.threadpool:wait("test", 0, function(...) end)
```

### `waitting`

`GameVM.threadpool:waitting(event)`

- **参数**：
  - `event`: `string` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`event and thread and thread._event_ and thread._event_ == event or false`
- **说明**：判断是否有协程正在等待指定事件。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.threadpool:waitting("test")
```

### `work`

`GameVM.threadpool:work(f, ...)`

- **参数**：
  - `f`: `function` — 参数（按实际语义填写）
  - `...`: `any` — 额外的不定参数
- **返回值**（源码返回表达式）：`unpack(a, 2)`；`tmp_thread:call(func, ...)`；`false, "not a func"`
- **说明**：在空闲线程/协程上执行函数 f，返回函数结果；内部用 pcall 捕获错误，无空闲线程时自动扩容。*（来源：按源码语义整理）*

- **示例**：

```lua
-- `...` 按需传入额外参数
GameVM.threadpool:work(function(...) end)
```

### `workCmp`

`GameVM.threadpool:workCmp(cmp, f, ...)`

- **参数**：
  - `cmp`: `any` — 参数（按实际语义填写）
  - `f`: `function` — 参数（按实际语义填写）
  - `...`: `any` — 额外的不定参数
- **返回值**（源码返回表达式）：`unpack(a, 2)`；`tmp_thread:call(func, ...)`；`false, "not a func"`
- **说明**：绑定组件上下文 cmp 在线程池执行函数 f。*（来源：按源码语义整理）*

- **示例**：

```lua
-- `...` 按需传入额外参数
GameVM.threadpool:workCmp(0, function(...) end)
```

### `wrap`

`GameVM.threadpool:wrap(func, callback_index, timeout)`

- **参数**：
  - `func`: `function` — 回调函数
  - `callback_index`: `any` — 参数（按实际语义填写）
  - `timeout`: `number` — 超时时间
- **返回值**（源码返回表达式）：`unpack(ret)`；`nil`
- **说明**：wrap。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.threadpool:wrap(function(...) end, 0, 0)
```

