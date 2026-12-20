# GameVM.ScriptSupportEvent — 事件支持

> realG 访问路径：`GameVM.ScriptSupportEvent`；源码：`luascript/ugc/logic/GameVmSupportEvent.lua`。

realG 触发器事件系统的注册、监听、分发与自定义事件。

- 官方 UGC 模块：无直接对应页面（或需通过其他模块间接实现）。

事件注册请优先使用 `GameVM.ScriptSupportEvent:registerEvent(eventname, func)`；事件名见 `Utils/TriggerEvent` 枚举（realG 全局 `TriggerEvent`）。

## 调用方式

```lua
local ScriptSupportEvent = GameVM.ScriptSupportEvent
-- 之后用 ScriptSupportEvent:方法名(参数) 调用
```

- 方法名以 lowCamelCase 为主（个别历史方法为 PascalCase），与 UGC 上层的 PascalCase 命名不同。
- `GameVM` 在触发/逻辑 VM 初始化后可用；若为 `nil`，说明当前运行环境尚未初始化触发器 VM。
- 也可用 `require("luascript.ugc.logic.api.<file>").new()` 创建独立实例，但一般直接使用 `GameVM.<Module>` 单例。

## 属性/字段

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `eventFuncId` | `number` | 事件函数 ID 计数器，`addEvent` 每次自增。 |
| `events` | `table` | 事件注册表（静态字段）。 |
| `customEventFunc` | `table` | 自定义事件回调表（constructor 初始化）。 |
| `EventMsg` | `table` | 事件消息缓存（constructor 初始化）。 |
| `AiCustomTriggerEvent` | `table` | AI 自定义触发器事件表（constructor 初始化）。 |

这些字段由类定义或 constructor 初始化；直接读写可能影响运行时状态，修改前请确认语义。

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`addAICustomEventFunc`](#addaicustomeventfunc) | `eventname, func` | 增加AICustom事件函数 |
| [`addBoardCustomEventFunc`](#addboardcustomeventfunc) | `eventname, func` | 增加BoardCustom事件函数 |
| [`addCompentMergeEvent`](#addcompentmergeevent) | `msg, eventdata` | 增加CompentMerge事件 |
| [`addCustomEventFunc`](#addcustomeventfunc) | `eventname, func` | 增加Custom事件函数 |
| [`addDynamicEvent`](#adddynamicevent) | `msg, eventdata` | 增加Dynamic事件 |
| [`addDynamicEventOnce`](#adddynamiceventonce) | `msg, eventdata` | 增加Dynamic事件Once |
| [`addEvent`](#addevent) | `msg, eventdata` | 增加事件 |
| [`clearAllCustomEventFuncList`](#clearallcustomeventfunclist) | `—` | 清空全部Custom事件函数列表 |
| [`clearCustomEventFuncList`](#clearcustomeventfunclist) | `eventname` | 清空Custom事件函数列表 |
| [`getCustomEventFuncList`](#getcustomeventfunclist) | `eventname` | 获取Custom事件函数列表 |
| [`IsCustomEvent`](#iscustomevent) | `event` | 判断是否Custom事件 |
| [`listenEvent`](#listenevent) | `msg, event` | listen事件 |
| [`listenEventList`](#listeneventlist) | `—` | listen事件列表 |
| [`regDynamicEventOnce`](#regdynamiceventonce) | `eventname, func` | regDynamic事件Once |
| [`register`](#register) | `eventdata` | 注册 |
| [`registerEvent`](#registerevent) | `eventname, func` | 注册事件 |
| [`registerEvent_Block`](#registerevent_block) | `eventname, func, conditions` | 注册事件方块 |
| [`registerEvent_NoError`](#registerevent_noerror) | `eventname, func` | 注册事件NoError |
| [`registerEvent_NoSSMod`](#registerevent_nossmod) | `eventname, func` | 注册事件NoSSMod |
| [`removeAllEvent`](#removeallevent) | `—` | 移除全部事件 |
| [`removeCustomEventFunc`](#removecustomeventfunc) | `msgid, func` | 移除Custom事件函数 |
| [`removeEvent`](#removeevent) | `msg, funcid` | 移除事件 |
| [`removeEventByMsg`](#removeeventbymsg) | `msg` | 移除事件ByMsg |
| [`transEventParam`](#transeventparam) | `eventname, ...` | trans事件Param |
| [`triggerCustomEvent`](#triggercustomevent) | `eventname, eventparams` | 触发Custom事件 |
| [`triggerEvent`](#triggerevent) | `eventname, param_def` | 触发事件 |
| [`unregAllEvent`](#unregallevent) | `—` | 注销全部事件 |
| [`unregEvent`](#unregevent) | `eventname, funcid` | 注销事件 |
| [`WaitNotifyClient`](#waitnotifyclient) | `event, filterEvent` | 等待通知客户端 |

## 方法详情

### `addAICustomEventFunc`

`GameVM.ScriptSupportEvent:addAICustomEventFunc(eventname, func)`

- **参数**：
  - `eventname`: `string` — 事件名
  - `func`: `function` — 回调函数
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：注册 AI 自定义事件回调。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.ScriptSupportEvent:addAICustomEventFunc("Game.Start", function(...) end)
```

### `addBoardCustomEventFunc`

`GameVM.ScriptSupportEvent:addBoardCustomEventFunc(eventname, func)`

- **参数**：
  - `eventname`: `string` — 事件名
  - `func`: `function` — 回调函数
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：注册显示板自定义事件回调。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.ScriptSupportEvent:addBoardCustomEventFunc("Game.Start", function(...) end)
```

### `addCompentMergeEvent`

`GameVM.ScriptSupportEvent:addCompentMergeEvent(msg, eventdata)`

- **参数**：
  - `msg`: `string` — 消息内容
  - `eventdata`: `table` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`self:addDynamicEvent(msg, eventdata)`；`retid`
- **说明**：注册组件合并事件。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.ScriptSupportEvent:addCompentMergeEvent("test", {})
```

### `addCustomEventFunc`

`GameVM.ScriptSupportEvent:addCustomEventFunc(eventname, func)`

- **参数**：
  - `eventname`: `string` — 事件名
  - `func`: `function` — 回调函数
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：注册自定义事件回调（eventname 为事件名，func 为回调）。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.ScriptSupportEvent:addCustomEventFunc("Game.Start", function(...) end)
```

### `addDynamicEvent`

`GameVM.ScriptSupportEvent:addDynamicEvent(msg, eventdata)`

- **参数**：
  - `msg`: `string` — 消息内容
  - `eventdata`: `table` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`funcid`
- **说明**：注册动态事件（持续触发），事件数据格式同 addEvent。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.ScriptSupportEvent:addDynamicEvent("test", {})
```

### `addDynamicEventOnce`

`GameVM.ScriptSupportEvent:addDynamicEventOnce(msg, eventdata)`

- **参数**：
  - `msg`: `string` — 消息内容
  - `eventdata`: `table` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`funcid`
- **说明**：注册一次性动态事件。*（来源：按源码语义整理）*
- **实现**：源码中调用 `GameVM.ScriptSupportEvent:removeEvent`。

- **示例**：

```lua
GameVM.ScriptSupportEvent:addDynamicEventOnce("test", {})
```

### `addEvent`

`GameVM.ScriptSupportEvent:addEvent(msg, eventdata)`

- **参数**：
  - `msg`: `string` — 消息内容
  - `eventdata`: `table` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`funcid`
- **说明**：把事件处理数据加入监听表并返回 funcid；eventdata 通常为 {callback=function(param) ... end, ...}。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.ScriptSupportEvent:addEvent("test", {})
```

### `clearAllCustomEventFuncList`

`GameVM.ScriptSupportEvent:clearAllCustomEventFuncList()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：清空全部自定义事件回调。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.ScriptSupportEvent:clearAllCustomEventFuncList()
```

### `clearCustomEventFuncList`

`GameVM.ScriptSupportEvent:clearCustomEventFuncList(eventname)`

- **参数**：
  - `eventname`: `string` — 事件名
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：清空指定自定义事件名的回调列表。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.ScriptSupportEvent:clearCustomEventFuncList("Game.Start")
```

### `getCustomEventFuncList`

`GameVM.ScriptSupportEvent:getCustomEventFuncList(eventname)`

- **参数**：
  - `eventname`: `string` — 事件名
- **返回值**（源码返回表达式）：`self.customEventFunc[eventname]`
- **说明**：获取指定自定义事件名的回调列表。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.ScriptSupportEvent:getCustomEventFuncList("Game.Start")
```

### `IsCustomEvent`

`GameVM.ScriptSupportEvent:IsCustomEvent(event)`

- **参数**：
  - `event`: `string` — 参数（按实际语义填写）
- **返回值**：`ret`（`ErrorCode`）—— 0 表示条件成立/成功，非 0 表示失败。
- **说明**：判断事件名是否为自定义事件。*（来源：按源码语义整理）*

- **示例**：

```lua
local ret = GameVM.ScriptSupportEvent:IsCustomEvent("test")
print(ret == ErrorCode.OK)
```

### `listenEvent`

`GameVM.ScriptSupportEvent:listenEvent(msg, event)`

- **参数**：
  - `msg`: `string` — 消息内容
  - `event`: `string` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：监听并分发消息到事件回调表，构造 CurEventParam 并逐个调用回调。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.ScriptSupportEvent:listenEvent("test", "test")
```

### `listenEventList`

`GameVM.ScriptSupportEvent:listenEventList()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：返回当前监听的事件列表。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.ScriptSupportEvent:listenEventList()
```

### `regDynamicEventOnce`

`GameVM.ScriptSupportEvent:regDynamicEventOnce(eventname, func)`

- **参数**：
  - `eventname`: `string` — 事件名
  - `func`: `function` — 回调函数
- **返回值**（源码返回表达式）：`self:addDynamicEventOnce(...)`
- **说明**：注册一次性动态事件（registerEvent 变体）。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.ScriptSupportEvent:regDynamicEventOnce("Game.Start", function(...) end)
```

### `register`

`GameVM.ScriptSupportEvent:register(eventdata)`

- **参数**：
  - `eventdata`: `table` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：按 eventdata 一次性注册一组常用事件（Game.Load/Game.Start/Player.Die/Block.Add 等）。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.ScriptSupportEvent:register({})
```

### `registerEvent`

`GameVM.ScriptSupportEvent:registerEvent(eventname, func)`

- **参数**：
  - `eventname`: `string` — 事件名
  - `func`: `function` — 回调函数
- **返回值**（源码返回表达式）：`self:addEvent(...)`
- **说明**：注册触发器事件监听：把 func 加入 eventname 的监听表，返回事件函数 ID（由 addEvent 返回）；回调参数为事件参数 table。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.ScriptSupportEvent:registerEvent("Game.Start", function(...) end)
```

### `registerEvent_Block`

`GameVM.ScriptSupportEvent:registerEvent_Block(eventname, func, conditions)`

- **参数**：
  - `eventname`: `string` — 事件名
  - `func`: `function` — 回调函数
  - `conditions`: `table` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：按方块条件注册事件：conditions 可为方块 ID 或递归数组，仅当事件参数 blockid 命中时调用 func。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.ScriptSupportEvent:registerEvent_Block("Game.Start", function(...) end, {})
```

### `registerEvent_NoError`

`GameVM.ScriptSupportEvent:registerEvent_NoError(eventname, func)`

- **参数**：
  - `eventname`: `string` — 事件名
  - `func`: `function` — 回调函数
- **返回值**（源码返回表达式）：`self:addEvent(...)`
- **说明**：注册事件但不做错误提示（内部变体）。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.ScriptSupportEvent:registerEvent_NoError("Game.Start", function(...) end)
```

### `registerEvent_NoSSMod`

`GameVM.ScriptSupportEvent:registerEvent_NoSSMod(eventname, func)`

- **参数**：
  - `eventname`: `string` — 事件名
  - `func`: `function` — 回调函数
- **返回值**（源码返回表达式）：`self:addEvent(...)`
- **说明**：注册事件且不附加当前模组过滤参数（内部变体，用于系统级监听）。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.ScriptSupportEvent:registerEvent_NoSSMod("Game.Start", function(...) end)
```

### `removeAllEvent`

`GameVM.ScriptSupportEvent:removeAllEvent()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：清空全部事件监听。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.ScriptSupportEvent:removeAllEvent()
```

### `removeCustomEventFunc`

`GameVM.ScriptSupportEvent:removeCustomEventFunc(msgid, func)`

- **参数**：
  - `msgid`: `number` — ID
  - `func`: `function` — 回调函数
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：移除自定义事件回调（按事件名/消息 ID 与函数）。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.ScriptSupportEvent:removeCustomEventFunc(0, function(...) end)
```

### `removeEvent`

`GameVM.ScriptSupportEvent:removeEvent(msg, funcid)`

- **参数**：
  - `msg`: `string` — 消息内容
  - `funcid`: `number` — ID
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：按事件名与函数 ID 移除事件监听，与 unregEvent 等价。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.ScriptSupportEvent:removeEvent("test", 0)
```

### `removeEventByMsg`

`GameVM.ScriptSupportEvent:removeEventByMsg(msg)`

- **参数**：
  - `msg`: `string` — 消息内容
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：移除某个事件名下的全部监听。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.ScriptSupportEvent:removeEventByMsg("test")
```

### `transEventParam`

`GameVM.ScriptSupportEvent:transEventParam(eventname, ...)`

- **参数**：
  - `eventname`: `string` — 事件名
  - `...`: `any` — 额外的不定参数
- **返回值**（源码返回表达式）：`eventname .. "?" .. param`；`eventname`
- **说明**：把事件参数转换为回调可用的格式。*（来源：按源码语义整理）*

- **示例**：

```lua
-- `...` 按需传入额外参数
GameVM.ScriptSupportEvent:transEventParam("Game.Start")
```

### `triggerCustomEvent`

`GameVM.ScriptSupportEvent:triggerCustomEvent(eventname, eventparams)`

- **参数**：
  - `eventname`: `string` — 事件名
  - `eventparams`: `table` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：派发自定义事件，触发通过 addCustomEventFunc 注册的回调。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.ScriptSupportEvent:triggerCustomEvent("Game.Start", {})
```

### `triggerEvent`

`GameVM.ScriptSupportEvent:triggerEvent(eventname, param_def)`

- **参数**：
  - `eventname`: `string` — 事件名
  - `param_def`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：派发一个事件：按 eventname 找到监听表，构造事件参数 table 并依次调用回调；参数定义先经 SSTParseParam 转换。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.ScriptSupportEvent:triggerEvent("Game.Start", 0)
```

### `unregAllEvent`

`GameVM.ScriptSupportEvent:unregAllEvent()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：清空全部事件监听（注销所有事件）。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.ScriptSupportEvent:unregAllEvent()
```

### `unregEvent`

`GameVM.ScriptSupportEvent:unregEvent(eventname, funcid)`

- **参数**：
  - `eventname`: `string` — 事件名
  - `funcid`: `number` — ID
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：按事件函数 ID 移除已注册的事件监听（eventname + registerEvent/addEvent 返回的 funcid）。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.ScriptSupportEvent:unregEvent("Game.Start", 0)
```

### `WaitNotifyClient`

`GameVM.ScriptSupportEvent:WaitNotifyClient(event, filterEvent)`

- **参数**：
  - `event`: `string` — 参数（按实际语义填写）
  - `filterEvent`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：等待/通知客户端同步某类事件（UI 同步用）。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.ScriptSupportEvent:WaitNotifyClient("test", 0)
```

