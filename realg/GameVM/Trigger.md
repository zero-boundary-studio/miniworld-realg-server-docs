# GameVM.Trigger — 触发器运行时

> realG 访问路径：`GameVM.Trigger`；源码：`luascript/ugc/logic/trigger/Trigger.lua`。

触发器执行环境：等待、中断、触发器函数/实例管理。

- 官方 UGC 模块：无直接对应页面（或需通过其他模块间接实现）。

`GameVM.Trigger` 是触发器运行时对象，除方法外还有大量触发器子对象字段（`Trigger.Timer`、`Trigger.World` 等）。

## 调用方式

```lua
local Trigger = GameVM.Trigger
-- 之后用 Trigger:方法名(参数) 调用
```

- 方法名以 lowCamelCase 为主（个别历史方法为 PascalCase），与 UGC 上层的 PascalCase 命名不同。
- `GameVM` 在触发/逻辑 VM 初始化后可用；若为 `nil`，说明当前运行环境尚未初始化触发器 VM。
- 也可用 `require("luascript.ugc.logic.api.<file>").new()` 创建独立实例，但一般直接使用 `GameVM.<Module>` 单例。

## 属性/字段

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `Timer` | `table` | 触发器计时器子对象（TriggerTimer）。 |
| `Buff` | `table` | 触发器 Buff 子对象（TriggerBuff）。 |
| `Quest` | `table` | 触发器任务子对象（TriggerQuest）。 |
| `PlayerGroupIns` | `table` | 玩家组子对象（TriggerPlayerGroup）。 |
| `Group` | `table` | 触发器组子对象（TriggerGroup）。 |
| `Item` | `table` | 触发器道具子对象（TriggerItem）。 |
| `ListenPram` | `table` | 触发器监听参数子对象（TriggerListenPram）。 |
| `CreatureGroupIns` | `table` | 生物组子对象（TriggerCreatureGroup）。 |
| `Graphics` | `table` | 触发器图形子对象（TriggerGraphics）。 |
| `Creature` | `table` | 触发器生物子对象（TriggerCreature）。 |
| `ObjLib` | `table` | 触发器对象库子对象（TriggerObjLib）。 |
| `UI` | `table` | 触发器界面子对象（TriggerUI）。 |
| `VarLib2` | `table` | 触发器变量库子对象（TriggerVarLib2）。 |
| `DisPlayBoard` | `table` | 触发器显示板子对象（TriggerDisplayBoard）。 |
| `Area` | `table` | 触发器区域子对象（TriggerArea）。 |
| `VCCommon` | `table` | 可视化代码公共对象（VCCommon）。 |
| `Tool` | `table` | 触发器工具子对象（TriggerTool）。 |
| `Debug` | `table` | 触发器调试子对象（TriggerDebug）。 |
| `Block` | `table` | 触发器方块子对象（TriggerBlock）。 |
| `MiniCode` | `table` | 触发器迷你代码子对象（TriggerMiniCode）。 |
| `Sound` | `table` | 触发器音效子对象（TriggerSound）。 |
| `Player` | `table` | 触发器玩家子对象（TriggerPlayer）。 |
| `Actor` | `table` | 触发器角色子对象（TriggerActor）。 |
| `Team` | `table` | 触发器队伍子对象（TriggerTeam）。 |
| `VCMathLogic` | `table` | 可视化代码数学逻辑对象（VCMathLogic）。 |
| `World` | `table` | 触发器世界子对象（TriggerWorld）。 |
| `CloudSever` | `table` | 触发器云服子对象（TriggerCloudSever）。 |
| `PlayerGroup` | `table` | 当前玩家组实例（constructor 中创建）。 |
| `CreatureGroup` | `table` | 当前生物组实例（constructor 中创建）。 |
| `triggerList` | `table` | 触发器实例列表。 |
| `triggerFunc` | `table` | 触发器函数表：`triggerid -> func`。 |
| `triggerInstanceID` | `table` | 触发器实例 ID 记录。 |
| `lastCreateEffectId` | `number` | 最近创建的全局特效 ID。 |
| `lastCreateItemId` | `number` | 最近创建的道具 ID。 |
| `triggerCache` | `table` | 触发器缓存。 |

这些字段由类定义或 constructor 初始化；直接读写可能影响运行时状态，修改前请确认语义。

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`AnyValue2Str`](#anyvalue2str) | `value` | AnyValue2Str |
| [`checkOriginIdInMap`](#checkoriginidinmap) | `typename, pluginid` | 检查OriginIDIn地图 |
| [`checkOriginIdInMap_actor`](#checkoriginidinmap_actor) | `pluginid` | 检查OriginIDIn地图角色 |
| [`checkOriginIdInMap_block`](#checkoriginidinmap_block) | `pluginid` | 检查OriginIDIn地图方块 |
| [`checkOriginIdInMap_item`](#checkoriginidinmap_item) | `pluginid` | 检查OriginIDIn地图道具 |
| [`checkOriginIdInMap_status`](#checkoriginidinmap_status) | `pluginid` | 检查OriginIDIn地图状态 |
| [`checkTriggerInsID`](#checktriggerinsid) | `insid` | 检查触发InsID |
| [`clearTriggerActor`](#cleartriggeractor) | `—` | 清空触发角色 |
| [`clearTriggerInsID`](#cleartriggerinsid) | `—` | 清空触发InsID |
| [`createNewEventName`](#createneweventname) | `—` | 创建New事件名称 |
| [`defaultMethod`](#defaultmethod) | `...` | defaultMethod |
| [`delTriggerInsID`](#deltriggerinsid) | `insid` | 删除触发InsID |
| [`exeTrigger`](#exetrigger) | `triggerid, reqenable, data, logidx` | exe触发 |
| [`exeTriggerTimes`](#exetriggertimes) | `begv, endv, triggerid, data, insid` | exe触发Times |
| [`getApiList`](#getapilist) | `—` | 获取Api列表 |
| [`getLastCreateEffectId`](#getlastcreateeffectid) | `—` | 获取Last创建特效ID |
| [`getLastCreateItemId`](#getlastcreateitemid) | `—` | 获取Last创建道具ID |
| [`getStringInJson`](#getstringinjson) | `str, key` | 获取StringInJson |
| [`getTriggerActive`](#gettriggeractive) | `triggerid` | 获取触发Active |
| [`getTriggerFunc`](#gettriggerfunc) | `triggerid` | 获取触发函数 |
| [`newTriggerInsID`](#newtriggerinsid) | `—` | new触发InsID |
| [`regOnceTrigger`](#regoncetrigger) | `eventname, triggerid, reqenable` | regOnce触发 |
| [`setLastCreateEffectId`](#setlastcreateeffectid) | `id` | 设置Last创建特效ID |
| [`setLastCreateItemId`](#setlastcreateitemid) | `id` | 设置Last创建道具ID |
| [`setTriggerActive`](#settriggeractive) | `triggerid, toggle` | 设置触发Active |
| [`setTriggerActiveAndFunc`](#settriggeractiveandfunc) | `triggerid, toggle, func` | 设置触发ActiveAnd函数 |
| [`setTriggerFunc`](#settriggerfunc) | `triggerid, func` | 设置触发函数 |
| [`setTriggerListActive`](#settriggerlistactive) | `triggerids, toggle` | 设置触发列表Active |
| [`spliceModpacketID`](#splicemodpacketid) | `triggerid` | spliceModpacketID |
| [`SplitStr`](#splitstr) | `str, mark, index` | SplitStr |
| [`stop`](#stop) | `—` | 停止 |
| [`Str2Obj`](#str2obj) | `itype, str` | Str2Obj |
| [`tick`](#tick) | `—` | 刻 |
| [`unregTrigger`](#unregtrigger) | `eventname, eventins` | 注销触发 |
| [`wait`](#wait) | `second` | 等待 |

## 方法详情

### `AnyValue2Str`

`GameVM.Trigger:AnyValue2Str(value)`

- **参数**：
  - `value`: `number` — 数值
- **返回值**（源码返回表达式）：`tostring(value.val.id * 1000 + value.val.lvl)`；`tostring(value.val)`；`value`
- **说明**：AnyValue2Str。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.Trigger:AnyValue2Str(0)
```

### `checkOriginIdInMap`

`GameVM.Trigger:checkOriginIdInMap(typename, pluginid)`

- **参数**：
  - `typename`: `any` — 参数（按实际语义填写）
  - `pluginid`: `number` — ID
- **返回值**（源码返回表达式）：`pluginid`
- **说明**：检查OriginIDIn地图。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.Trigger:checkOriginIdInMap(0, 0)
```

### `checkOriginIdInMap_actor`

`GameVM.Trigger:checkOriginIdInMap_actor(pluginid)`

- **参数**：
  - `pluginid`: `number` — ID
- **返回值**（源码返回表达式）：`id > 0 and pluginid or nil`
- **说明**：检查OriginIDIn地图角色。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.Trigger:checkOriginIdInMap_actor(0)
```

### `checkOriginIdInMap_block`

`GameVM.Trigger:checkOriginIdInMap_block(pluginid)`

- **参数**：
  - `pluginid`: `number` — ID
- **返回值**（源码返回表达式）：`id > 0 and pluginid or nil`
- **说明**：检查OriginIDIn地图方块。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.Trigger:checkOriginIdInMap_block(0)
```

### `checkOriginIdInMap_item`

`GameVM.Trigger:checkOriginIdInMap_item(pluginid)`

- **参数**：
  - `pluginid`: `number` — ID
- **返回值**（源码返回表达式）：`id > 0 and pluginid or nil`
- **说明**：检查OriginIDIn地图道具。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.Trigger:checkOriginIdInMap_item(0)
```

### `checkOriginIdInMap_status`

`GameVM.Trigger:checkOriginIdInMap_status(pluginid)`

- **参数**：
  - `pluginid`: `number` — ID
- **返回值**（源码返回表达式）：`pluginid`；`nil`
- **说明**：检查OriginIDIn地图状态。*（来源：由方法名与源码调用推断）*
- **实现**：源码中调用 `GameVM.Buff:getBuffData`。

- **示例**：

```lua
GameVM.Trigger:checkOriginIdInMap_status(0)
```

### `checkTriggerInsID`

`GameVM.Trigger:checkTriggerInsID(insid)`

- **参数**：
  - `insid`: `number` — ID
- **返回值**（源码返回表达式）：`self.triggerInstanceID[insid]`
- **说明**：检查触发器实例 ID 是否存在/有效。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.Trigger:checkTriggerInsID(0)
```

### `clearTriggerActor`

`GameVM.Trigger:clearTriggerActor()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：清空触发角色。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.Trigger:clearTriggerActor()
```

### `clearTriggerInsID`

`GameVM.Trigger:clearTriggerInsID()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：清空全部触发器实例 ID。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.Trigger:clearTriggerInsID()
```

### `createNewEventName`

`GameVM.Trigger:createNewEventName()`

- **参数**：无
- **返回值**（源码返回表达式）：`name`
- **说明**：创建New事件名称。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.Trigger:createNewEventName()
```

### `defaultMethod`

`GameVM.Trigger:defaultMethod(...)`

- **参数**：
  - `...`: `any` — 额外的不定参数
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：触发器默认执行入口（触发器调度器调用）。*（来源：按源码语义整理）*

- **示例**：

```lua
-- `...` 按需传入额外参数
GameVM.Trigger:defaultMethod()
```

### `delTriggerInsID`

`GameVM.Trigger:delTriggerInsID(insid)`

- **参数**：
  - `insid`: `number` — ID
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：删除指定触发器实例 ID。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.Trigger:delTriggerInsID(0)
```

### `exeTrigger`

`GameVM.Trigger:exeTrigger(triggerid, reqenable, data, logidx)`

- **参数**：
  - `triggerid`: `number` — ID
  - `reqenable`: `any` — 参数（按实际语义填写）
  - `data`: `table` — 数据表
  - `logidx`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false`
- **说明**：执行指定触发器（需要启用标记、参数数据和日志索引）。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.Trigger:exeTrigger(0, 0, {}, 0)
```

### `exeTriggerTimes`

`GameVM.Trigger:exeTriggerTimes(begv, endv, triggerid, data, insid)`

- **参数**：
  - `begv`: `any` — 参数（按实际语义填写）
  - `endv`: `any` — 参数（按实际语义填写）
  - `triggerid`: `number` — ID
  - `data`: `table` — 数据表
  - `insid`: `number` — ID
- **返回值**（源码返回表达式）：`false`
- **说明**：按起止值批量执行触发器。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.Trigger:exeTriggerTimes(0, 0, 0, {}, 0)
```

### `getApiList`

`GameVM.Trigger:getApiList()`

- **参数**：无
- **返回值**（源码返回表达式）：`list`
- **说明**：返回触发器子对象映射表（apiKey -> 类名）。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.Trigger:getApiList()
```

### `getLastCreateEffectId`

`GameVM.Trigger:getLastCreateEffectId()`

- **参数**：无
- **返回值**（源码返回表达式）：`self.lastCreateEffectId`
- **说明**：获取最近一次创建的特效 ID。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.Trigger:getLastCreateEffectId()
```

### `getLastCreateItemId`

`GameVM.Trigger:getLastCreateItemId()`

- **参数**：无
- **返回值**（源码返回表达式）：`self.lastCreateItemId`
- **说明**：获取最近一次创建的道具 ID。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.Trigger:getLastCreateItemId()
```

### `getStringInJson`

`GameVM.Trigger:getStringInJson(str, key)`

- **参数**：
  - `str`: `string` — 参数（按实际语义填写）
  - `key`: `string` — 键名
- **返回值**（源码返回表达式）：`rstr`
- **说明**：获取StringInJson。*（来源：由方法名与源码调用推断）*
- **实现**：源码中调用 `GameVM.Game:getStringInJson`。

- **示例**：

```lua
GameVM.Trigger:getStringInJson("test", "test")
```

### `getTriggerActive`

`GameVM.Trigger:getTriggerActive(triggerid)`

- **参数**：
  - `triggerid`: `number` — ID
- **返回值**（源码返回表达式）：`self.triggerList[tmpid]`
- **说明**：获取触发器是否处于激活状态。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.Trigger:getTriggerActive(0)
```

### `getTriggerFunc`

`GameVM.Trigger:getTriggerFunc(triggerid)`

- **参数**：
  - `triggerid`: `number` — ID
- **返回值**（源码返回表达式）：`self.triggerFunc[tmpid]`
- **说明**：按触发器 ID（经 spliceModpacketID 处理）获取触发器函数。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.Trigger:getTriggerFunc(0)
```

### `newTriggerInsID`

`GameVM.Trigger:newTriggerInsID()`

- **参数**：无
- **返回值**（源码返回表达式）：`insid`
- **说明**：分配新的触发器实例 ID。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.Trigger:newTriggerInsID()
```

### `regOnceTrigger`

`GameVM.Trigger:regOnceTrigger(eventname, triggerid, reqenable)`

- **参数**：
  - `eventname`: `string` — 事件名
  - `triggerid`: `number` — ID
  - `reqenable`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`eventins`
- **说明**：regOnce触发。*（来源：由方法名与源码调用推断）*
- **实现**：源码中调用 `GameVM.ScriptSupportEvent:regDynamicEventOnce`。

- **示例**：

```lua
GameVM.Trigger:regOnceTrigger("Game.Start", 0, 0)
```

### `setLastCreateEffectId`

`GameVM.Trigger:setLastCreateEffectId(id)`

- **参数**：
  - `id`: `number` — ID
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：记录最近一次创建的特效 ID。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.Trigger:setLastCreateEffectId(0)
```

### `setLastCreateItemId`

`GameVM.Trigger:setLastCreateItemId(id)`

- **参数**：
  - `id`: `number` — ID
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：记录最近一次创建的道具 ID。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.Trigger:setLastCreateItemId(0)
```

### `setTriggerActive`

`GameVM.Trigger:setTriggerActive(triggerid, toggle)`

- **参数**：
  - `triggerid`: `number` — ID
  - `toggle`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：设置触发器激活开关。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.Trigger:setTriggerActive(0, 0)
```

### `setTriggerActiveAndFunc`

`GameVM.Trigger:setTriggerActiveAndFunc(triggerid, toggle, func)`

- **参数**：
  - `triggerid`: `number` — ID
  - `toggle`: `any` — 参数（按实际语义填写）
  - `func`: `function` — 回调函数
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：设置触发ActiveAnd函数。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.Trigger:setTriggerActiveAndFunc(0, 0, function(...) end)
```

### `setTriggerFunc`

`GameVM.Trigger:setTriggerFunc(triggerid, func)`

- **参数**：
  - `triggerid`: `number` — ID
  - `func`: `function` — 回调函数
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：设置触发器 ID 对应的函数。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.Trigger:setTriggerFunc(0, function(...) end)
```

### `setTriggerListActive`

`GameVM.Trigger:setTriggerListActive(triggerids, toggle)`

- **参数**：
  - `triggerids`: `any` — 参数（按实际语义填写）
  - `toggle`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：设置触发列表Active。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.Trigger:setTriggerListActive(0, 0)
```

### `spliceModpacketID`

`GameVM.Trigger:spliceModpacketID(triggerid)`

- **参数**：
  - `triggerid`: `number` — ID
- **返回值**（源码返回表达式）：`triggerid .. "_" .. __modpacketid__`；`triggerid`
- **说明**：把模组触发器 ID 拼接/转换为当前运行时 ID。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.Trigger:spliceModpacketID(0)
```

### `SplitStr`

`GameVM.Trigger:SplitStr(str, mark, index)`

- **参数**：
  - `str`: `string` — 参数（按实际语义填写）
  - `mark`: `any` — 参数（按实际语义填写）
  - `index`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`rstr[index]`；`""`
- **说明**：SplitStr。*（来源：由方法名与源码调用推断）*
- **实现**：源码中调用 `GameVM.Game:splitStr`。

- **示例**：

```lua
GameVM.Trigger:SplitStr("test", 0, 0)
```

### `stop`

`GameVM.Trigger:stop()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：停止当前触发器执行（中断当前触发器协程并清理运行态）。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.Trigger:stop()
```

### `Str2Obj`

`GameVM.Trigger:Str2Obj(itype, str)`

- **参数**：
  - `itype`: `any` — 参数（按实际语义填写）
  - `str`: `string` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`tonumber(str)`；`str`
- **说明**：Str2Obj。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.Trigger:Str2Obj(0, "test")
```

### `tick`

`GameVM.Trigger:tick()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：刻。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.Trigger:tick()
```

### `unregTrigger`

`GameVM.Trigger:unregTrigger(eventname, eventins)`

- **参数**：
  - `eventname`: `string` — 事件名
  - `eventins`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：注销触发。*（来源：由方法名与源码调用推断）*
- **实现**：源码中调用 `GameVM.ScriptSupportEvent:unregEvent`。

- **示例**：

```lua
GameVM.Trigger:unregTrigger("Game.Start", 0)
```

### `wait`

`GameVM.Trigger:wait(second)`

- **参数**：
  - `second`: `number` — 时间（秒）
- **返回值**（源码返回表达式）：`true`
- **说明**：在当前触发器协程中等待指定秒数（内部转 GameVM.threadpool:wait），返回 true。*（来源：按源码语义整理）*
- **实现**：源码中调用 `GameVM.threadpool:wait`。

- **示例**：

```lua
GameVM.Trigger:wait(0)
```

