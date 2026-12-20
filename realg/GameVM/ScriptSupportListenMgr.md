# GameVM.ScriptSupportListenMgr — 监听管理

> realG 访问路径：`GameVM.ScriptSupportListenMgr`；源码：`luascript/ugc/logic/GameVmListenMgr.lua`。

UI/变量监听与主机-客户端数据同步（触发器 VM）。

- 官方 UGC 模块：无直接对应页面（或需通过其他模块间接实现）。

监听管理主要用于 UI 事件/变量监听和主机-客户端数据同步，普通事件请用 `GameVM.ScriptSupportEvent`。

## 调用方式

```lua
local ScriptSupportListenMgr = GameVM.ScriptSupportListenMgr
-- 之后用 ScriptSupportListenMgr:方法名(参数) 调用
```

- 方法名以 lowCamelCase 为主（个别历史方法为 PascalCase），与 UGC 上层的 PascalCase 命名不同。
- `GameVM` 在触发/逻辑 VM 初始化后可用；若为 `nil`，说明当前运行环境尚未初始化触发器 VM。
- 也可用 `require("luascript.ugc.logic.api.<file>").new()` 创建独立实例，但一般直接使用 `GameVM.<Module>` 单例。

## 属性/字段

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `spacedt` | `number` | 监听刷新间隔（秒），默认 1。 |
| `curdt` | `number` | 当前累计时间。 |
| `events` | `table` | 已注册的监听对象列表（含 graphid、回调、参数）。 |
| `curtime` | `number` | 监听计时器当前 tick。 |

这些字段由类定义或 constructor 初始化；直接读写可能影响运行时状态，修改前请确认语义。

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`addChangeVarCount`](#addchangevarcount) | `info, playerid` | 增加修改Var数量 |
| [`addScriptListen`](#addscriptlisten) | `objid, reffunc, funcs, param` | 增加ScriptListen |
| [`ClearnAllLIsten`](#clearnalllisten) | `objid` | Clearn全部LIsten |
| [`ClearPlayerUserdataCaChe`](#clearplayeruserdatacache) | `uin` | 清空玩家UserdataCaChe |
| [`GetPlayerUserDataCache`](#getplayeruserdatacache) | `playerid, key` | 获取玩家User数据Cache |
| [`HasPlayerUserData`](#hasplayeruserdata) | `playerid, key` | 判断是否有玩家User数据 |
| [`OnLeaveWorld`](#onleaveworld) | `—` | OnLeave世界 |
| [`OnPlayerLeave`](#onplayerleave) | `uin` | On玩家Leave |
| [`RankSyncCallBack`](#ranksynccallback) | `code, rankname` | 排名Sync调用Back |
| [`removeAllListenObjs`](#removealllistenobjs) | `—` | 移除全部ListenObjs |
| [`removeListenObjs`](#removelistenobjs) | `objids` | 移除ListenObjs |
| [`setGraphicsCheckFinshFunc`](#setgraphicscheckfinshfunc) | `func` | 设置Graphics检查Finsh函数 |
| [`SetPlayerUserDataCache`](#setplayeruserdatacache) | `playerid, key, value` | 设置玩家User数据Cache |
| [`Tick`](#tick) | `—` | 刻 |
| [`UpLoadRankData`](#uploadrankdata) | `curtime, bforce` | UpLoad排名数据 |

## 方法详情

### `addChangeVarCount`

`GameVM.ScriptSupportListenMgr:addChangeVarCount(info, playerid)`

- **参数**：
  - `info`: `table` — 参数（按实际语义填写）
  - `playerid`: `number` — 玩家 Uin
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：变量变化计数（内部）。*（来源：按源码语义整理）*

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.ScriptSupportListenMgr:addChangeVarCount({}, hostUin)
```

### `addScriptListen`

`GameVM.ScriptSupportListenMgr:addScriptListen(objid, reffunc, funcs, param)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `reffunc`: `function` — 参数（按实际语义填写）
  - `funcs`: `table` — 参数（按实际语义填写）
  - `param`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：注册脚本监听：objid 监听 ID、reffunc 引用函数/标识、funcs 为函数或函数表、param 为附带参数；监听管理器按周期比较 CurVal 并回调。*（来源：按源码语义整理）*

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.ScriptSupportListenMgr:addScriptListen(hostUin, function(...) end, {}, 0)
```

### `ClearnAllLIsten`

`GameVM.ScriptSupportListenMgr:ClearnAllLIsten(objid)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：清空全部监听（objid 参数当前未使用）。*（来源：按源码语义整理）*

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.ScriptSupportListenMgr:ClearnAllLIsten(hostUin)
```

### `ClearPlayerUserdataCaChe`

`GameVM.ScriptSupportListenMgr:ClearPlayerUserdataCaChe(uin)`

- **参数**：
  - `uin`: `number` — 玩家 Uin
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：清空指定玩家的用户数据缓存。*（来源：按源码语义整理）*

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.ScriptSupportListenMgr:ClearPlayerUserdataCaChe(hostUin)
```

### `GetPlayerUserDataCache`

`GameVM.ScriptSupportListenMgr:GetPlayerUserDataCache(playerid, key)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `key`: `string` — 键名
- **返回值**（源码返回表达式）：`ErrorCode.OK, value`；`ErrorCode.OK, self.m_PlayerUserDataCache[playerid][key]`；`ErrorCode.FAILED`
- **说明**：读取玩家用户数据缓存。*（来源：按源码语义整理）*

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.ScriptSupportListenMgr:GetPlayerUserDataCache(hostUin, "test")
```

### `HasPlayerUserData`

`GameVM.ScriptSupportListenMgr:HasPlayerUserData(playerid, key)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `key`: `string` — 键名
- **返回值**：`ret`（`ErrorCode`）—— 0 表示条件成立/成功，非 0 表示失败。
- **说明**：判断玩家用户数据缓存是否存在。*（来源：按源码语义整理）*

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret = GameVM.ScriptSupportListenMgr:HasPlayerUserData(hostUin, "test")
print(ret == ErrorCode.OK)
```

### `OnLeaveWorld`

`GameVM.ScriptSupportListenMgr:OnLeaveWorld()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：离开世界时的清理回调。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.ScriptSupportListenMgr:OnLeaveWorld()
```

### `OnPlayerLeave`

`GameVM.ScriptSupportListenMgr:OnPlayerLeave(uin)`

- **参数**：
  - `uin`: `number` — 玩家 Uin
- **返回值**（源码返回表达式）：`true`；`false`
- **说明**：玩家离开时的清理回调。*（来源：按源码语义整理）*

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.ScriptSupportListenMgr:OnPlayerLeave(hostUin)
```

### `RankSyncCallBack`

`GameVM.ScriptSupportListenMgr:RankSyncCallBack(code, rankname)`

- **参数**：
  - `code`: `any` — 参数（按实际语义填写）
  - `rankname`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：排行榜同步回调（内部）。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.ScriptSupportListenMgr:RankSyncCallBack(0, 0)
```

### `removeAllListenObjs`

`GameVM.ScriptSupportListenMgr:removeAllListenObjs()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：清空全部脚本监听。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.ScriptSupportListenMgr:removeAllListenObjs()
```

### `removeListenObjs`

`GameVM.ScriptSupportListenMgr:removeListenObjs(objids)`

- **参数**：
  - `objids`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：按 '|' 分隔的 ID 字符串移除监听。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.ScriptSupportListenMgr:removeListenObjs(0)
```

### `setGraphicsCheckFinshFunc`

`GameVM.ScriptSupportListenMgr:setGraphicsCheckFinshFunc(func)`

- **参数**：
  - `func`: `function` — 回调函数
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：设置图形参数检查完成回调。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.ScriptSupportListenMgr:setGraphicsCheckFinshFunc(function(...) end)
```

### `SetPlayerUserDataCache`

`GameVM.ScriptSupportListenMgr:SetPlayerUserDataCache(playerid, key, value)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `key`: `string` — 键名
  - `value`: `number` — 数值
- **返回值**（源码返回表达式）：`ErrorCode.FAILED`；`ErrorCode.OK`
- **说明**：写入玩家用户数据缓存。*（来源：按源码语义整理）*

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.ScriptSupportListenMgr:SetPlayerUserDataCache(hostUin, "test", 0)
```

### `Tick`

`GameVM.ScriptSupportListenMgr:Tick()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：监听管理器每 tick 驱动，按间隔检查并触发回调。*（来源：按源码语义整理）*

- **示例**：

```lua
GameVM.ScriptSupportListenMgr:Tick()
```

### `UpLoadRankData`

`GameVM.ScriptSupportListenMgr:UpLoadRankData(curtime, bforce)`

- **参数**：
  - `curtime`: `any` — 参数（按实际语义填写）
  - `bforce`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：上传排行榜数据（内部）。*（来源：按源码语义整理）*
- **实现**：源码中调用 `GameVM.ScriptSupportListenMgr:RankSyncCallBack`。

- **示例**：

```lua
GameVM.ScriptSupportListenMgr:UpLoadRankData(0, 0)
```

