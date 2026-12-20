# GameVM.PlayerGroup — 玩家组

> realG 访问路径：`GameVM.PlayerGroup`；源码：`luascript/ugc/logic/api/playergroup.lua`。

玩家分组的创建、增删、遍历。

- 官方 UGC 模块：无直接对应页面（或需通过其他模块间接实现）。

## 调用方式

```lua
local PlayerGroup = GameVM.PlayerGroup
-- 之后用 PlayerGroup:方法名(参数) 调用
```

- 方法名以 lowCamelCase 为主（个别历史方法为 PascalCase），与 UGC 上层的 PascalCase 命名不同。
- `GameVM` 在触发/逻辑 VM 初始化后可用；若为 `nil`，说明当前运行环境尚未初始化触发器 VM。
- 也可用 `require("luascript.ugc.logic.api.<file>").new()` 创建独立实例，但一般直接使用 `GameVM.<Module>` 单例。

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`addPlayerToGroup`](#addplayertogroup) | `playerid, pgroupid` | 添加对象到对象组 |
| [`changPlayerMoveType`](#changplayermovetype) | `objid, moveType` | 改变玩家移动方式 |
| [`clearPlayerGroup`](#clearplayergroup) | `pgroupid` | 清空对象组 |
| [`createGroup`](#creategroup) | `playerids` | 创建对象组 |
| [`createGroupForTemp`](#creategroupfortemp) | `playerids` | 创建临时对象组 |
| [`createGroupsWithPlayerId`](#creategroupswithplayerid) | `playerid, groups` | 创建GroupsWith玩家ID |
| [`createGroupWithPlayerId`](#creategroupwithplayerid) | `playerid, groupid` | 创建组With玩家ID |
| [`destroyGroup`](#destroygroup) | `pgroupid` | 销毁对象组 |
| [`execTriggerWithGroup`](#exectriggerwithgroup) | `pgroupid, triggerid, isOff` | 执行触发With组 |
| [`getAllPlayers`](#getallplayers) | `pgroupid` | 获取对象组内所有的对象(不重复) |
| [`getPlayerByIdx`](#getplayerbyidx) | `pgroupid, index` | 获取指定编号的对象 |
| [`getPlayerIdx`](#getplayeridx) | `pgroupid, playerid` | 获取对象编号 |
| [`getPlayerNum`](#getplayernum) | `pgroupid` | 获取对象组中的对象数量(对象不重复统计) |
| [`isPlayerInGroup`](#isplayeringroup) | `playerid, cgroupid` | 检测对象是否在对象组内 |
| [`loadArchive`](#loadarchive) | `owid, reset` | loadArchive |
| [`randomPlayer`](#randomplayer) | `pgroupid` | 获取对象组内的随机对象 |
| [`removePlayerFromGroup`](#removeplayerfromgroup) | `playerid, pgroupid` | 从对象组删除对象 |
| [`resetGroupData`](#resetgroupdata) | `owid, reset` | 重置组数据 |
| [`setPlayerByIdx`](#setplayerbyidx) | `pgroupid, index, playerid` | 设置指定编号的对象 |

## 方法详情

### `addPlayerToGroup`

`GameVM.PlayerGroup:addPlayerToGroup(playerid, pgroupid)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `pgroupid`: `number` — ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：添加对象到对象组。*（来源：GameVMConfig 底层 SS 接口定义（`playergroup2.addObjToGroup`））*
- **实现**：源码中调用 `self.Mini.playergroup2.addObjToGroup`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.PlayerGroup:addPlayerToGroup(hostUin, 0)
```

### `changPlayerMoveType`

`GameVM.PlayerGroup:changPlayerMoveType(objid, moveType)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `moveType`: `number` — 移动方式枚举(MoveType) MoveType；取值见[枚举参考 · `MoveType`](../../ugc/enums.md#cmpenv-movetype)（共 4 项，如 `MoveType.Walking`）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：改变玩家移动方式。*（来源：GameVMConfig 底层 SS 接口定义（`player.changPlayerMoveType`））*
- **实现**：源码中调用 `self.Mini.player.changPlayerMoveType`。
- **对应 UGC 接口**：`ServiceEnv.Player:ChangPlayerMoveType` —— 见 [`Player`](../../ugc/modules/Player.md#changplayermovetype)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.PlayerGroup:changPlayerMoveType(hostUin, 0)
```

### `clearPlayerGroup`

`GameVM.PlayerGroup:clearPlayerGroup(pgroupid)`

- **参数**：
  - `pgroupid`: `number` — ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：清空对象组。*（来源：GameVMConfig 底层 SS 接口定义（`playergroup2.clearObjGroup`））*
- **实现**：源码中调用 `self.Mini.playergroup2.clearObjGroup`。

- **示例**：

```lua
GameVM.PlayerGroup:clearPlayerGroup(0)
```

### `createGroup`

`GameVM.PlayerGroup:createGroup(playerids)`

- **参数**：
  - `playerids`: `table` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK, groupid:number:对象组ID`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：创建对象组。*（来源：GameVMConfig 底层 SS 接口定义（`playergroup2.createGroup`））*
- **实现**：源码中调用 `self.Mini.playergroup2.createGroup`。

- **示例**：

```lua
local ret, groupid = GameVM.PlayerGroup:createGroup(0)
print(ret, groupid)
```

### `createGroupForTemp`

`GameVM.PlayerGroup:createGroupForTemp(playerids)`

- **参数**：
  - `playerids`: `table` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK, groupid:number:对象组ID`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：创建临时对象组。*（来源：GameVMConfig 底层 SS 接口定义（`playergroup2.createGroupForTemp`））*
- **实现**：源码中调用 `self.Mini.playergroup2.createGroupForTemp`。

- **示例**：

```lua
local ret, groupid = GameVM.PlayerGroup:createGroupForTemp(0)
print(ret, groupid)
```

### `createGroupsWithPlayerId`

`GameVM.PlayerGroup:createGroupsWithPlayerId(playerid, groups)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `groups`: `table` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`ErrorCode.FAILED`
- **说明**：创建GroupsWith玩家ID。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.PlayerGroup:createGroupsWithPlayerId(hostUin, {})
```

### `createGroupWithPlayerId`

`GameVM.PlayerGroup:createGroupWithPlayerId(playerid, groupid)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `groupid`: `number` — 分组 ID
- **返回值**（源码返回表达式）：`ErrorCode.FAILED`
- **说明**：创建组With玩家ID。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.PlayerGroup:createGroupWithPlayerId(hostUin, 0)
```

### `destroyGroup`

`GameVM.PlayerGroup:destroyGroup(pgroupid)`

- **参数**：
  - `pgroupid`: `number` — ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：销毁对象组。*（来源：GameVMConfig 底层 SS 接口定义（`playergroup2.destroyGroup`））*
- **实现**：源码中调用 `self.Mini.playergroup2.destroyGroup`。

- **示例**：

```lua
GameVM.PlayerGroup:destroyGroup(0)
```

### `execTriggerWithGroup`

`GameVM.PlayerGroup:execTriggerWithGroup(pgroupid, triggerid, isOff)`

- **参数**：
  - `pgroupid`: `number` — ID
  - `triggerid`: `number` — ID
  - `isOff`: `boolean` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`ErrorCode.FAILED`
- **说明**：执行触发With组。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.PlayerGroup:execTriggerWithGroup(0, 0, true)
```

### `getAllPlayers`

`GameVM.PlayerGroup:getAllPlayers(pgroupid)`

- **参数**：
  - `pgroupid`: `number` — ID
- **返回值**：`ErrorCode.OK, objs:table:对象数组`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取对象组内所有的对象(不重复)。*（来源：GameVMConfig 底层 SS 接口定义（`playergroup2.getAllObjs`））*
- **实现**：源码中调用 `self.Mini.playergroup2.getAllObjs`。
- **对应 UGC 接口**：`ServiceEnv.World:GetAllPlayers` —— 见 [`World`](../../ugc/modules/World.md#getallplayers)。

- **示例**：

```lua
local ret, objs = GameVM.PlayerGroup:getAllPlayers(0)
print(ret, objs)
```

### `getPlayerByIdx`

`GameVM.PlayerGroup:getPlayerByIdx(pgroupid, index)`

- **参数**：
  - `pgroupid`: `number` — ID
  - `index`: `number` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK, objid:number:对象ID`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取指定编号的对象。*（来源：GameVMConfig 底层 SS 接口定义（`playergroup2.getObjByIdx`））*
- **实现**：源码中调用 `self.Mini.playergroup2.getObjByIdx`。

- **示例**：

```lua
local ret, objid = GameVM.PlayerGroup:getPlayerByIdx(0, 0)
print(ret, objid)
```

### `getPlayerIdx`

`GameVM.PlayerGroup:getPlayerIdx(pgroupid, playerid)`

- **参数**：
  - `pgroupid`: `number` — ID
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK, idx:number:编号`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取对象编号。*（来源：GameVMConfig 底层 SS 接口定义（`playergroup2.getObjIdx`））*
- **实现**：源码中调用 `self.Mini.playergroup2.getObjIdx`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, idx = GameVM.PlayerGroup:getPlayerIdx(0, hostUin)
print(ret, idx)
```

### `getPlayerNum`

`GameVM.PlayerGroup:getPlayerNum(pgroupid)`

- **参数**：
  - `pgroupid`: `number` — ID
- **返回值**：`ErrorCode.OK, count:number:数量`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取对象组中的对象数量(对象不重复统计)。*（来源：GameVMConfig 底层 SS 接口定义（`playergroup2.getObjNum`））*
- **实现**：源码中调用 `self.Mini.playergroup2.getObjNum`。

- **示例**：

```lua
local ret, count = GameVM.PlayerGroup:getPlayerNum(0)
print(ret, count)
```

### `isPlayerInGroup`

`GameVM.PlayerGroup:isPlayerInGroup(playerid, cgroupid)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `cgroupid`: `number` — ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
  - 判断类接口：通常只返回 `ret`，`0` 表示条件成立，非 0 表示不成立/失败；UGC 上层接口会转成 boolean。
- **说明**：检测对象是否在对象组内。*（来源：GameVMConfig 底层 SS 接口定义（`playergroup2.isObjInGroup`））*
- **实现**：源码中调用 `self.Mini.playergroup2.isObjInGroup`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret = GameVM.PlayerGroup:isPlayerInGroup(hostUin, 0)
print(ret == ErrorCode.OK)
```

### `loadArchive`

`GameVM.PlayerGroup:loadArchive(owid, reset)`

- **参数**：
  - `owid`: `number` — ID
  - `reset`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`ErrorCode.FAILED`
- **说明**：loadArchive。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.PlayerGroup:loadArchive(0, 0)
```

### `randomPlayer`

`GameVM.PlayerGroup:randomPlayer(pgroupid)`

- **参数**：
  - `pgroupid`: `number` — ID
- **返回值**：`ErrorCode.OK, objid:number:对象ID`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取对象组内的随机对象。*（来源：GameVMConfig 底层 SS 接口定义（`playergroup2.randomObj`））*
- **实现**：源码中调用 `self.Mini.playergroup2.randomObj`。

- **示例**：

```lua
local ret, objid = GameVM.PlayerGroup:randomPlayer(0)
print(ret, objid)
```

### `removePlayerFromGroup`

`GameVM.PlayerGroup:removePlayerFromGroup(playerid, pgroupid)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `pgroupid`: `number` — ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：从对象组删除对象。*（来源：GameVMConfig 底层 SS 接口定义（`playergroup2.removeObjFromGroup`））*
- **实现**：源码中调用 `self.Mini.playergroup2.removeObjFromGroup`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.PlayerGroup:removePlayerFromGroup(hostUin, 0)
```

### `resetGroupData`

`GameVM.PlayerGroup:resetGroupData(owid, reset)`

- **参数**：
  - `owid`: `number` — ID
  - `reset`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`ErrorCode.FAILED`
- **说明**：重置组数据。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.PlayerGroup:resetGroupData(0, 0)
```

### `setPlayerByIdx`

`GameVM.PlayerGroup:setPlayerByIdx(pgroupid, index, playerid)`

- **参数**：
  - `pgroupid`: `number` — ID
  - `index`: `number` — 参数（按实际语义填写）
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置指定编号的对象。*（来源：GameVMConfig 底层 SS 接口定义（`playergroup2.setObjByIdx`））*
- **实现**：源码中调用 `self.Mini.playergroup2.setObjByIdx`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.PlayerGroup:setPlayerByIdx(0, 0, hostUin)
```

