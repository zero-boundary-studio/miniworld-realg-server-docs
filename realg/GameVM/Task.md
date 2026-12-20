# GameVM.Task — 任务

> realG 访问路径：`GameVM.Task`；源码：`luascript/ugc/logic/api/task.lua`。

任务注册/反注册、任务回调与 Python 任务桥。

- 官方 UGC 模块：`ServiceEnv.Task` → [`ugc/modules/Task.md`](../../ugc/modules/Task.md)

## 调用方式

```lua
local Task = GameVM.Task
-- 之后用 Task:方法名(参数) 调用
```

- 方法名以 lowCamelCase 为主（个别历史方法为 PascalCase），与 UGC 上层的 PascalCase 命名不同。
- `GameVM` 在触发/逻辑 VM 初始化后可用；若为 `nil`，说明当前运行环境尚未初始化触发器 VM。
- 也可用 `require("luascript.ugc.logic.api.<file>").new()` 创建独立实例，但一般直接使用 `GameVM.<Module>` 单例。

## 属性/字段

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `TaskID` | `number` | 任务 ID 计数器；`newTaskID()` 会自增并返回新 ID。 |
| `TaskCount` | `number` | 自动任务名计数器；`createTaskName()` 使用。 |
| `TASK_TYPE` | `table` | 任务类型枚举：`{LUA = 1, PY = 2}`。 |
| `Pool` | `table` | 任务池：`taskid -> {taskid, taskname, tasktype, func, count}`。 |
| `PoolCategory` | `table` | 按任务名分类的 taskid 列表：`taskname -> {taskid, ...}`。 |

这些字段由类定义或 constructor 初始化；直接读写可能影响运行时状态，修改前请确认语义。

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`createTaskName`](#createtaskname) | `—` | 创建任务名称 |
| [`makeCallback`](#makecallback) | `func` | 生成回调 |
| [`makePyCallback`](#makepycallback) | `taskname` | 生成Python回调 |
| [`newTaskID`](#newtaskid) | `—` | new任务ID |
| [`receive`](#receive) | `taskname, ...` | 接收 |
| [`receiveAndClear`](#receiveandclear) | `taskname, ...` | 接收And清空 |
| [`reg`](#reg) | `taskname, callback, tasktype, count` | reg |
| [`registerEvent`](#registerevent) | `eventname, taskname` | 注册事件 |
| [`regOnce`](#regonce) | `taskname, callback` | regOnce |
| [`regPython`](#regpython) | `taskname` | regPython |
| [`regPythonOnce`](#regpythononce) | `taskname` | regPythonOnce |
| [`send`](#send) | `taskname` | 发送 |
| [`unreg`](#unreg) | `taskid` | 注销 |

## 方法详情

### `createTaskName`

`GameVM.Task:createTaskName()`

- **参数**：无
- **返回值**（源码返回表达式）：`ErrorCode.OK, "AutoTask_" .. tostring(self.TaskCount)`
- **说明**：生成 AutoTask_<n> 形式的任务名，返回 ErrorCode.OK 与任务名。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.Task:createTaskName()
```

### `makeCallback`

`GameVM.Task:makeCallback(func)`

- **参数**：
  - `func`: `function` — 回调函数
- **返回值**（源码返回表达式）：`ret`
- **说明**：把回调包装成 pcall 安全函数。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.Task:makeCallback(function(...) end)
```

### `makePyCallback`

`GameVM.Task:makePyCallback(taskname)`

- **参数**：
  - `taskname`: `string` — 任务名
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：把 Python 任务回调包装成 JSON 发送函数。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.Task:makePyCallback("test")
```

### `newTaskID`

`GameVM.Task:newTaskID()`

- **参数**：无
- **返回值**（源码返回表达式）：`self.TaskID`
- **说明**：递增并返回新的任务 ID。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.Task:newTaskID()
```

### `receive`

`GameVM.Task:receive(taskname, ...)`

- **参数**：
  - `taskname`: `string` — 任务名
  - `...`: `any` — 额外的不定参数
- **返回值**（源码返回表达式）：`ErrorCode.FAILED`；`ErrorCode.OK, value`
- **说明**：派发指定任务名的全部已注册回调，返回值取最后一个回调的结果；次数用尽的任务会被反注册。*（来源：按源码语义整理）*

- **示例**：

```lua
-- `...` 按需传入额外参数
GameVM.Task:receive("test")
```

### `receiveAndClear`

`GameVM.Task:receiveAndClear(taskname, ...)`

- **参数**：
  - `taskname`: `string` — 任务名
  - `...`: `any` — 额外的不定参数
- **返回值**（源码返回表达式）：`ErrorCode.FAILED`；`ErrorCode.OK, value`
- **说明**：派发指定任务名的回调并清空该任务名下的回调。*（来源：按源码语义整理）*

- **示例**：

```lua
-- `...` 按需传入额外参数
GameVM.Task:receiveAndClear("test")
```

### `reg`

`GameVM.Task:reg(taskname, callback, tasktype, count)`

- **参数**：
  - `taskname`: `string` — 任务名
  - `callback`: `function` — 回调函数
  - `tasktype`: `number` — 参数（按实际语义填写）
  - `count`: `number` — 数量
- **返回值**（源码返回表达式）：`ErrorCode.FAILED`；`ErrorCode.OK`
- **说明**：注册任务：taskname 任务名、callback Lua 回调、tasktype 类型（TASK_TYPE.LUA/PY）、count 次数（默认 -1 不限）；返回 ErrorCode。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.Task:reg("test", function(...) end, 0, 0)
```

### `registerEvent`

`GameVM.Task:registerEvent(eventname, taskname)`

- **参数**：
  - `eventname`: `string` — 事件名
  - `taskname`: `string` — 任务名
- **返回值**（源码返回表达式）：`ErrorCode.FAILED`；`ErrorCode.OK`
- **说明**：把指定事件绑定到任务名：事件触发时调用 GameVM.Task:receive(taskname, param)。*（来源：按源码语义整理）*
- **实现**：源码中调用 `GameVM.ScriptSupportEvent:registerEvent`。

- **示例**：

```lua
GameVM.Task:registerEvent("Game.Start", "test")
```

### `regOnce`

`GameVM.Task:regOnce(taskname, callback)`

- **参数**：
  - `taskname`: `string` — 任务名
  - `callback`: `function` — 回调函数
- **返回值**（源码返回表达式）：`self:reg(taskname, callback, nil, 1)`
- **说明**：注册只执行一次的任务。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.Task:regOnce("test", function(...) end)
```

### `regPython`

`GameVM.Task:regPython(taskname)`

- **参数**：
  - `taskname`: `string` — 任务名
- **返回值**（源码返回表达式）：`self:reg(taskname, nil, self.TASK_TYPE.PY, -1)`
- **说明**：注册 Python 任务（通过 scriptsupport.send_task2python 回调）。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.Task:regPython("test")
```

### `regPythonOnce`

`GameVM.Task:regPythonOnce(taskname)`

- **参数**：
  - `taskname`: `string` — 任务名
- **返回值**（源码返回表达式）：`self:reg(taskname, nil, self.TASK_TYPE.PY, 1)`
- **说明**：注册只执行一次的 Python 任务。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.Task:regPythonOnce("test")
```

### `send`

`GameVM.Task:send(taskname)`

- **参数**：
  - `taskname`: `string` — 任务名
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：触发/通知指定任务名（当前实现为空）。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.Task:send("test")
```

### `unreg`

`GameVM.Task:unreg(taskid)`

- **参数**：
  - `taskid`: `number` — 任务 ID
- **返回值**（源码返回表达式）：`ErrorCode.FAILED`；`ErrorCode.OK`
- **说明**：按任务 ID 反注册任务。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.Task:unreg(0)
```

