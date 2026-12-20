# GameVM.CreatureGroup — 生物组

> realG 访问路径：`GameVM.CreatureGroup`；源码：`luascript/ugc/logic/api/creaturegroup.lua`。

生物分组的创建、增删、遍历。

- 官方 UGC 模块：无直接对应页面（或需通过其他模块间接实现）。

## 调用方式

```lua
local CreatureGroup = GameVM.CreatureGroup
-- 之后用 CreatureGroup:方法名(参数) 调用
```

- 方法名以 lowCamelCase 为主（个别历史方法为 PascalCase），与 UGC 上层的 PascalCase 命名不同。
- `GameVM` 在触发/逻辑 VM 初始化后可用；若为 `nil`，说明当前运行环境尚未初始化触发器 VM。
- 也可用 `require("luascript.ugc.logic.api.<file>").new()` 创建独立实例，但一般直接使用 `GameVM.<Module>` 单例。

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`addCreatureToGroup`](#addcreaturetogroup) | `cobjid, cgroupid` | 添加对象到对象组 |
| [`clearCreatureGroup`](#clearcreaturegroup) | `cgroupid` | 清空对象组 |
| [`createGroup`](#creategroup) | `creatureids` | 创建对象组 |
| [`createGroupForTemp`](#creategroupfortemp) | `creatureids` | 创建临时对象组 |
| [`createGroupsWithPlayerId`](#creategroupswithplayerid) | `playerid, groups` | 创建GroupsWith玩家ID |
| [`createGroupWithPlayerId`](#creategroupwithplayerid) | `playerid, groupid` | 创建组With玩家ID |
| [`destroyGroup`](#destroygroup) | `cgroupid` | 销毁对象组 |
| [`execTriggerWithGroup`](#exectriggerwithgroup) | `cgroupid, trigger, isOff` | 执行触发With组 |
| [`getAllCreatures`](#getallcreatures) | `cgroupid` | 获取对象组内所有的对象(不重复) |
| [`getCreatureByIdx`](#getcreaturebyidx) | `cgroupid, index` | 获取指定编号的对象 |
| [`getCreatureIdx`](#getcreatureidx) | `cgroupid, cobjid` | 获取对象编号 |
| [`getCreatureNum`](#getcreaturenum) | `cgroupid` | 获取对象组中的对象数量(对象不重复统计) |
| [`isCreatureInGroup`](#iscreatureingroup) | `cobjid, cgroupid` | 检测对象是否在对象组内 |
| [`loadArchive`](#loadarchive) | `owid, reset` | loadArchive |
| [`randomCreature`](#randomcreature) | `cgroupid` | 获取对象组内的随机对象 |
| [`removeCreatureFromGroup`](#removecreaturefromgroup) | `cobjid, cgroupid` | 从对象组删除对象 |
| [`resetGroupData`](#resetgroupdata) | `owid, reset` | 重置组数据 |
| [`setCreatureByIdx`](#setcreaturebyidx) | `cgroupid, index, cobjid` | 设置指定编号的对象 |

## 方法详情

### `addCreatureToGroup`

`GameVM.CreatureGroup:addCreatureToGroup(cobjid, cgroupid)`

- **参数**：
  - `cobjid`: `number` — ID
  - `cgroupid`: `number` — ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：添加对象到对象组。*（来源：GameVMConfig 底层 SS 接口定义（`creaturegroup2.addObjToGroup`））*
- **实现**：源码中调用 `self.Mini.creaturegroup2.addObjToGroup`。

- **示例**：

```lua
GameVM.CreatureGroup:addCreatureToGroup(0, 0)
```

### `clearCreatureGroup`

`GameVM.CreatureGroup:clearCreatureGroup(cgroupid)`

- **参数**：
  - `cgroupid`: `number` — ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：清空对象组。*（来源：GameVMConfig 底层 SS 接口定义（`creaturegroup2.clearObjGroup`））*
- **实现**：源码中调用 `self.Mini.creaturegroup2.clearObjGroup`。

- **示例**：

```lua
GameVM.CreatureGroup:clearCreatureGroup(0)
```

### `createGroup`

`GameVM.CreatureGroup:createGroup(creatureids)`

- **参数**：
  - `creatureids`: `table` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK, groupid:number:对象组ID`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：创建对象组。*（来源：GameVMConfig 底层 SS 接口定义（`creaturegroup2.createGroup`））*
- **实现**：源码中调用 `self.Mini.creaturegroup2.createGroup`。

- **示例**：

```lua
local ret, groupid = GameVM.CreatureGroup:createGroup(0)
print(ret, groupid)
```

### `createGroupForTemp`

`GameVM.CreatureGroup:createGroupForTemp(creatureids)`

- **参数**：
  - `creatureids`: `table` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK, groupid:number:对象组ID`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：创建临时对象组。*（来源：GameVMConfig 底层 SS 接口定义（`creaturegroup2.createGroupForTemp`））*
- **实现**：源码中调用 `self.Mini.creaturegroup2.createGroupForTemp`。

- **示例**：

```lua
local ret, groupid = GameVM.CreatureGroup:createGroupForTemp(0)
print(ret, groupid)
```

### `createGroupsWithPlayerId`

`GameVM.CreatureGroup:createGroupsWithPlayerId(playerid, groups)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `groups`: `table` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`ErrorCode.FAILED`
- **说明**：创建GroupsWith玩家ID。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.CreatureGroup:createGroupsWithPlayerId(hostUin, {})
```

### `createGroupWithPlayerId`

`GameVM.CreatureGroup:createGroupWithPlayerId(playerid, groupid)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `groupid`: `number` — 分组 ID
- **返回值**（源码返回表达式）：`ErrorCode.FAILED`
- **说明**：创建组With玩家ID。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.CreatureGroup:createGroupWithPlayerId(hostUin, 0)
```

### `destroyGroup`

`GameVM.CreatureGroup:destroyGroup(cgroupid)`

- **参数**：
  - `cgroupid`: `number` — ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：销毁对象组。*（来源：GameVMConfig 底层 SS 接口定义（`creaturegroup2.destroyGroup`））*
- **实现**：源码中调用 `self.Mini.creaturegroup2.destroyGroup`。

- **示例**：

```lua
GameVM.CreatureGroup:destroyGroup(0)
```

### `execTriggerWithGroup`

`GameVM.CreatureGroup:execTriggerWithGroup(cgroupid, trigger, isOff)`

- **参数**：
  - `cgroupid`: `number` — ID
  - `trigger`: `any` — 参数（按实际语义填写）
  - `isOff`: `boolean` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`ErrorCode.FAILED`
- **说明**：执行触发With组。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.CreatureGroup:execTriggerWithGroup(0, 0, true)
```

### `getAllCreatures`

`GameVM.CreatureGroup:getAllCreatures(cgroupid)`

- **参数**：
  - `cgroupid`: `number` — ID
- **返回值**：`ErrorCode.OK, objs:table:对象数组`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取对象组内所有的对象(不重复)。*（来源：GameVMConfig 底层 SS 接口定义（`creaturegroup2.getAllObjs`））*
- **实现**：源码中调用 `self.Mini.creaturegroup2.getAllObjs`。

- **示例**：

```lua
local ret, objs = GameVM.CreatureGroup:getAllCreatures(0)
print(ret, objs)
```

### `getCreatureByIdx`

`GameVM.CreatureGroup:getCreatureByIdx(cgroupid, index)`

- **参数**：
  - `cgroupid`: `number` — ID
  - `index`: `number` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK, objid:number:对象ID`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取指定编号的对象。*（来源：GameVMConfig 底层 SS 接口定义（`creaturegroup2.getObjByIdx`））*
- **实现**：源码中调用 `self.Mini.creaturegroup2.getObjByIdx`。

- **示例**：

```lua
local ret, objid = GameVM.CreatureGroup:getCreatureByIdx(0, 0)
print(ret, objid)
```

### `getCreatureIdx`

`GameVM.CreatureGroup:getCreatureIdx(cgroupid, cobjid)`

- **参数**：
  - `cgroupid`: `number` — ID
  - `cobjid`: `number` — ID
- **返回值**：`ErrorCode.OK, idx:number:编号`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取对象编号。*（来源：GameVMConfig 底层 SS 接口定义（`creaturegroup2.getObjIdx`））*
- **实现**：源码中调用 `self.Mini.creaturegroup2.getObjIdx`。

- **示例**：

```lua
local ret, idx = GameVM.CreatureGroup:getCreatureIdx(0, 0)
print(ret, idx)
```

### `getCreatureNum`

`GameVM.CreatureGroup:getCreatureNum(cgroupid)`

- **参数**：
  - `cgroupid`: `number` — ID
- **返回值**：`ErrorCode.OK, count:number:数量`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取对象组中的对象数量(对象不重复统计)。*（来源：GameVMConfig 底层 SS 接口定义（`creaturegroup2.getObjNum`））*
- **实现**：源码中调用 `self.Mini.creaturegroup2.getObjNum`。

- **示例**：

```lua
local ret, count = GameVM.CreatureGroup:getCreatureNum(0)
print(ret, count)
```

### `isCreatureInGroup`

`GameVM.CreatureGroup:isCreatureInGroup(cobjid, cgroupid)`

- **参数**：
  - `cobjid`: `number` — ID
  - `cgroupid`: `number` — ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
  - 判断类接口：通常只返回 `ret`，`0` 表示条件成立，非 0 表示不成立/失败；UGC 上层接口会转成 boolean。
- **说明**：检测对象是否在对象组内。*（来源：GameVMConfig 底层 SS 接口定义（`creaturegroup2.isObjInGroup`））*
- **实现**：源码中调用 `self.Mini.creaturegroup2.isObjInGroup`。

- **示例**：

```lua
local ret = GameVM.CreatureGroup:isCreatureInGroup(0, 0)
print(ret == ErrorCode.OK)
```

### `loadArchive`

`GameVM.CreatureGroup:loadArchive(owid, reset)`

- **参数**：
  - `owid`: `number` — ID
  - `reset`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`ErrorCode.FAILED`
- **说明**：loadArchive。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.CreatureGroup:loadArchive(0, 0)
```

### `randomCreature`

`GameVM.CreatureGroup:randomCreature(cgroupid)`

- **参数**：
  - `cgroupid`: `number` — ID
- **返回值**：`ErrorCode.OK, objid:number:对象ID`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取对象组内的随机对象。*（来源：GameVMConfig 底层 SS 接口定义（`creaturegroup2.randomObj`））*
- **实现**：源码中调用 `self.Mini.creaturegroup2.randomObj`。

- **示例**：

```lua
local ret, objid = GameVM.CreatureGroup:randomCreature(0)
print(ret, objid)
```

### `removeCreatureFromGroup`

`GameVM.CreatureGroup:removeCreatureFromGroup(cobjid, cgroupid)`

- **参数**：
  - `cobjid`: `number` — ID
  - `cgroupid`: `number` — ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：从对象组删除对象。*（来源：GameVMConfig 底层 SS 接口定义（`creaturegroup2.removeObjFromGroup`））*
- **实现**：源码中调用 `self.Mini.creaturegroup2.removeObjFromGroup`。

- **示例**：

```lua
GameVM.CreatureGroup:removeCreatureFromGroup(0, 0)
```

### `resetGroupData`

`GameVM.CreatureGroup:resetGroupData(owid, reset)`

- **参数**：
  - `owid`: `number` — ID
  - `reset`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`ErrorCode.FAILED`
- **说明**：重置组数据。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.CreatureGroup:resetGroupData(0, 0)
```

### `setCreatureByIdx`

`GameVM.CreatureGroup:setCreatureByIdx(cgroupid, index, cobjid)`

- **参数**：
  - `cgroupid`: `number` — ID
  - `index`: `number` — 参数（按实际语义填写）
  - `cobjid`: `number` — ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置指定编号的对象。*（来源：GameVMConfig 底层 SS 接口定义（`creaturegroup2.setObjByIdx`））*
- **实现**：源码中调用 `self.Mini.creaturegroup2.setObjByIdx`。

- **示例**：

```lua
GameVM.CreatureGroup:setCreatureByIdx(0, 0, 0)
```

