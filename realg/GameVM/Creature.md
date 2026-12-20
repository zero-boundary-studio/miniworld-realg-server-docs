# GameVM.Creature — 生物

> realG 访问路径：`GameVM.Creature`；源码：`luascript/ugc/logic/api/creature.lua`。

生物属性、AI、驯服、骑乘、掉落等触发器层接口。

- 官方 UGC 模块：`ServiceEnv.Monster` → [`ugc/modules/Monster.md`](../../ugc/modules/Monster.md)

## 调用方式

```lua
local Creature = GameVM.Creature
-- 之后用 Creature:方法名(参数) 调用
```

- 方法名以 lowCamelCase 为主（个别历史方法为 PascalCase），与 UGC 上层的 PascalCase 命名不同。
- `GameVM` 在触发/逻辑 VM 初始化后可用；若为 `nil`，说明当前运行环境尚未初始化触发器 VM。
- 也可用 `require("luascript.ugc.logic.api.<file>").new()` 创建独立实例，但一般直接使用 `GameVM.<Module>` 单例。

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`addModAttrib`](#addmodattrib) | `objid, attrtype, value` | 增加怪物ModAttrib值 |
| [`getActorID`](#getactorid) | `objid` | 获取怪物资源ID |
| [`getActorName`](#getactorname) | `objid` | 获取怪物资源ID |
| [`getAttr`](#getattr) | `objid, attrtype` | 获取生物属性 |
| [`getDodge`](#getdodge) | `objid` | 获取生物属性 |
| [`getFood`](#getfood) | `objid` | 获取生物属性 |
| [`getHpRecover`](#gethprecover) | `objid` | 获取生物属性 |
| [`getJumpPower`](#getjumppower) | `objid` | 获取生物属性 |
| [`getMass`](#getmass) | `objid` | 获取生物属性 |
| [`getMaxFood`](#getmaxfood) | `objid` | 获取生物属性 |
| [`getMaxOxygen`](#getmaxoxygen) | `objid` | 获取生物属性 |
| [`getModAttrib`](#getmodattrib) | `objid, attrtype` | 获取怪物ModAttrib值 |
| [`GetMonsterDefDesc`](#getmonsterdefdesc) | `actorid` | 获取生物定义描述 |
| [`GetMonsterDefName`](#getmonsterdefname) | `actorid` | 获取生物定义名 |
| [`getPunchAttack`](#getpunchattack) | `objid` | 获取生物属性 |
| [`getPunchDefense`](#getpunchdefense) | `objid` | 获取生物属性 |
| [`getRangeAttack`](#getrangeattack) | `objid` | 获取生物属性 |
| [`getRangeDefense`](#getrangedefense) | `objid` | 获取生物属性 |
| [`getSwimSpeed`](#getswimspeed) | `objid` | 获取生物属性 |
| [`getTamedOwnerID`](#gettamedownerid) | `objid` | 获取驯服主的ID |
| [`getTeam`](#getteam) | `objid` | 获取生物队伍 |
| [`getWalkSpeed`](#getwalkspeed) | `objid` | 获取生物属性 |
| [`isAdult`](#isadult) | `objid` | 是否已经成年 |
| [`replaceActor`](#replaceactor) | `objidSrc, actorid, replacehp` | 将src相关的所有图文信息，转移到des身上,srcObjid:number ,desObjid:number |
| [`setAIActive`](#setaiactive) | `objid, v` | 设置AI是否生效 |
| [`setAttr`](#setattr) | `objid, attrtype, val` | 设置生物属性 |
| [`setDodge`](#setdodge) | `objid, val` | 设置生物属性 |
| [`setFood`](#setfood) | `objid, val` | 设置生物属性 |
| [`setHP`](#sethp) | `objid, val` | 设置生物属性 |
| [`setHpRecover`](#sethprecover) | `objid, val` | 设置生物属性 |
| [`setJumpPower`](#setjumppower) | `objid, val` | 设置生物属性 |
| [`setMaxHp`](#setmaxhp) | `objid, val` | 设置生物属性 |
| [`setOxygen`](#setoxygen) | `objid, val` | 设置生物属性 |
| [`setOxygenNeed`](#setoxygenneed) | `objid, v` | 设置是否依赖氧气 |
| [`setPanic`](#setpanic) | `objid, v` | 设置是否恐慌 |
| [`setPunchAttack`](#setpunchattack) | `objid, val` | 设置生物属性 |
| [`setPunchDefense`](#setpunchdefense) | `objid, val` | 设置生物属性 |
| [`setRangeAttack`](#setrangeattack) | `objid, val` | 设置生物属性 |
| [`setRangeDefense`](#setrangedefense) | `objid, val` | 设置生物属性 |
| [`setSwimSpeed`](#setswimspeed) | `objid, val` | 设置生物属性 |
| [`SetTameTarget`](#settametarget) | `objidA, uin` | 使生物被指定对象驯服 （来源：官方 Wiki） |
| [`setTeam`](#setteam) | `objids, teamid` | 设置生物队伍 |
| [`setWalkSpeed`](#setwalkspeed) | `objid, val` | 设置生物属性 |

## 方法详情

### `addModAttrib`

`GameVM.Creature:addModAttrib(objid, attrtype, value)`

- **参数**：
  - `objid`: `number` — 对象id(迷你号/实体id)
  - `attrtype`: `number` — 修正属性类型；取值见[枚举参考 · `ModAttribType`](../../ugc/enums.md#cmpenv-modattribtype)（共 37 项，如 `ModAttribType.MoveSpeed`）
  - `value`: `number` — 增量值
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：增加怪物ModAttrib值。*（来源：GameVMConfig 底层 SS 接口定义（`actor.addModAttrib`））*
- **实现**：源码中调用 `self.Mini.actor.addModAttrib`。
- **对应 UGC 接口**：`ServiceEnv.Actor:AddModAttrib` —— 见 [`Actor`](../../ugc/modules/Actor.md#addmodattrib)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Creature:addModAttrib(hostUin, 0, 0)
```

### `getActorID`

`GameVM.Creature:getActorID(objid)`

- **参数**：
  - `objid`: `number` — 生物objid
- **返回值**：`ErrorCode.OK, actorid:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取怪物资源ID。*（来源：GameVMConfig 底层 SS 接口定义（`mob.getActorID`））*
- **实现**：源码中调用 `self.Mini.mob.getActorID`。
- **对应 UGC 接口**：`ServiceEnv.Monster:GetActorID` —— 见 [`Monster`](../../ugc/modules/Monster.md#getactorid)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, actorid = GameVM.Creature:getActorID(hostUin)
print(ret, actorid)
```

### `getActorName`

`GameVM.Creature:getActorName(objid)`

- **参数**：
  - `objid`: `number` — 生物objid
- **返回值**：`ErrorCode.OK, name:string`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取怪物资源ID。*（来源：GameVMConfig 底层 SS 接口定义（`mob.getActorName`））*
- **实现**：源码中调用 `self.Mini.mob.getActorName`。
- **对应 UGC 接口**：`ServiceEnv.Monster:GetActorName` —— 见 [`Monster`](../../ugc/modules/Monster.md#getactorname)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, name = GameVM.Creature:getActorName(hostUin)
print(ret, name)
```

### `getAttr`

`GameVM.Creature:getAttr(objid, attrtype)`

- **参数**：
  - `objid`: `number` — 怪物对象ID
  - `attrtype`: `number` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK, value:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取生物属性。*（来源：GameVMConfig 底层 SS 接口定义（`mob.getAtt`））*
- **实现**：源码中调用 `self.Mini.mob.getAtt`。
- **对应 UGC 接口**：`ServiceEnv.Monster:GetAttr` —— 见 [`Monster`](../../ugc/modules/Monster.md#getattr)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, value = GameVM.Creature:getAttr(hostUin, 0)
print(ret, value)
```

### `getDodge`

`GameVM.Creature:getDodge(objid)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
- **返回值**：`ErrorCode.OK, value:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取生物属性。*（来源：GameVMConfig 底层 SS 接口定义（`mob.getAtt`））*
- **实现**：源码中调用 `self.Mini.mob.getAtt`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, value = GameVM.Creature:getDodge(hostUin)
print(ret, value)
```

### `getFood`

`GameVM.Creature:getFood(objid)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
- **返回值**：`ErrorCode.OK, value:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取生物属性。*（来源：GameVMConfig 底层 SS 接口定义（`mob.getAtt`））*
- **实现**：源码中调用 `self.Mini.mob.getAtt`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, value = GameVM.Creature:getFood(hostUin)
print(ret, value)
```

### `getHpRecover`

`GameVM.Creature:getHpRecover(objid)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
- **返回值**：`ErrorCode.OK, value:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取生物属性。*（来源：GameVMConfig 底层 SS 接口定义（`mob.getAtt`））*
- **实现**：源码中调用 `self.Mini.mob.getAtt`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, value = GameVM.Creature:getHpRecover(hostUin)
print(ret, value)
```

### `getJumpPower`

`GameVM.Creature:getJumpPower(objid)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
- **返回值**：`ErrorCode.OK, value:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取生物属性。*（来源：GameVMConfig 底层 SS 接口定义（`mob.getAtt`））*
- **实现**：源码中调用 `self.Mini.mob.getAtt`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, value = GameVM.Creature:getJumpPower(hostUin)
print(ret, value)
```

### `getMass`

`GameVM.Creature:getMass(objid)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
- **返回值**：`ErrorCode.OK, value:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取生物属性。*（来源：GameVMConfig 底层 SS 接口定义（`mob.getAtt`））*
- **实现**：源码中调用 `self.Mini.mob.getAtt`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, value = GameVM.Creature:getMass(hostUin)
print(ret, value)
```

### `getMaxFood`

`GameVM.Creature:getMaxFood(objid)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
- **返回值**：`ErrorCode.OK, value:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取生物属性。*（来源：GameVMConfig 底层 SS 接口定义（`mob.getAtt`））*
- **实现**：源码中调用 `self.Mini.mob.getAtt`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, value = GameVM.Creature:getMaxFood(hostUin)
print(ret, value)
```

### `getMaxOxygen`

`GameVM.Creature:getMaxOxygen(objid)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
- **返回值**：`ErrorCode.OK, value:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取生物属性。*（来源：GameVMConfig 底层 SS 接口定义（`mob.getAtt`））*
- **实现**：源码中调用 `self.Mini.mob.getAtt`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, value = GameVM.Creature:getMaxOxygen(hostUin)
print(ret, value)
```

### `getModAttrib`

`GameVM.Creature:getModAttrib(objid, attrtype)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `attrtype`: `MODATTRIB_TYPE` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK, value:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取怪物ModAttrib值。*（来源：GameVMConfig 底层 SS 接口定义（`actor.getModAttrib`））*
- **实现**：源码中调用 `self.Mini.actor.getModAttrib`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, value = GameVM.Creature:getModAttrib(hostUin, 0)
print(ret, value)
```

### `GetMonsterDefDesc`

`GameVM.Creature:GetMonsterDefDesc(actorid)`

- **参数**：
  - `actorid`: `number/string` — 怪物定义ID（数字）或预制资源ID（字符串）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取生物定义描述。*（来源：GameVMConfig 底层 SS 接口定义（`mob.GetMonsterDefDesc`））*
- **实现**：源码中调用 `self.Mini.mob.GetMonsterDefDesc`。
- **对应 UGC 接口**：`ServiceEnv.Monster:GetMonsterDefDesc` —— 见 [`Monster`](../../ugc/modules/Monster.md#getmonsterdefdesc)。

- **示例**：

```lua
GameVM.Creature:GetMonsterDefDesc(0)
```

### `GetMonsterDefName`

`GameVM.Creature:GetMonsterDefName(actorid)`

- **参数**：
  - `actorid`: `number / string` — 生物类型ID或生物预制ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取生物定义名。*（来源：GameVMConfig 底层 SS 接口定义（`mob.GetMonsterDefName`））*
- **实现**：源码中调用 `self.Mini.mob.GetMonsterDefName`。
- **对应 UGC 接口**：`ServiceEnv.Monster:GetMonsterDefName` —— 见 [`Monster`](../../ugc/modules/Monster.md#getmonsterdefname)。

- **示例**：

```lua
GameVM.Creature:GetMonsterDefName(0)
```

### `getPunchAttack`

`GameVM.Creature:getPunchAttack(objid)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
- **返回值**：`ErrorCode.OK, value:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取生物属性。*（来源：GameVMConfig 底层 SS 接口定义（`mob.getAtt`））*
- **实现**：源码中调用 `self.Mini.mob.getAtt`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, value = GameVM.Creature:getPunchAttack(hostUin)
print(ret, value)
```

### `getPunchDefense`

`GameVM.Creature:getPunchDefense(objid)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
- **返回值**：`ErrorCode.OK, value:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取生物属性。*（来源：GameVMConfig 底层 SS 接口定义（`mob.getAtt`））*
- **实现**：源码中调用 `self.Mini.mob.getAtt`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, value = GameVM.Creature:getPunchDefense(hostUin)
print(ret, value)
```

### `getRangeAttack`

`GameVM.Creature:getRangeAttack(objid)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
- **返回值**：`ErrorCode.OK, value:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取生物属性。*（来源：GameVMConfig 底层 SS 接口定义（`mob.getAtt`））*
- **实现**：源码中调用 `self.Mini.mob.getAtt`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, value = GameVM.Creature:getRangeAttack(hostUin)
print(ret, value)
```

### `getRangeDefense`

`GameVM.Creature:getRangeDefense(objid)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
- **返回值**：`ErrorCode.OK, value:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取生物属性。*（来源：GameVMConfig 底层 SS 接口定义（`mob.getAtt`））*
- **实现**：源码中调用 `self.Mini.mob.getAtt`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, value = GameVM.Creature:getRangeDefense(hostUin)
print(ret, value)
```

### `getSwimSpeed`

`GameVM.Creature:getSwimSpeed(objid)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
- **返回值**：`ErrorCode.OK, value:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取生物属性。*（来源：GameVMConfig 底层 SS 接口定义（`mob.getAtt`））*
- **实现**：源码中调用 `self.Mini.mob.getAtt`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, value = GameVM.Creature:getSwimSpeed(hostUin)
print(ret, value)
```

### `getTamedOwnerID`

`GameVM.Creature:getTamedOwnerID(objid)`

- **参数**：
  - `objid`: `number` — 生物对象ID
- **返回值**：`ErrorCode.OK, uin:number:0表示未驯服`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取驯服主的ID。*（来源：GameVMConfig 底层 SS 接口定义（`mob.getTamedOwnerID`））*
- **实现**：源码中调用 `self.Mini.mob.getTamedOwnerID`。
- **对应 UGC 接口**：`ServiceEnv.Monster:GetTamedOwnerID` —— 见 [`Monster`](../../ugc/modules/Monster.md#gettamedownerid)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, uin = GameVM.Creature:getTamedOwnerID(hostUin)
print(ret, uin)
```

### `getTeam`

`GameVM.Creature:getTeam(objid)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
- **返回值**：`ErrorCode.OK, teamid:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取生物队伍。*（来源：GameVMConfig 底层 SS 接口定义（`actor.getTeam`））*
- **实现**：源码中调用 `self.Mini.actor.getTeam`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, teamid = GameVM.Creature:getTeam(hostUin)
print(ret, teamid)
```

### `getWalkSpeed`

`GameVM.Creature:getWalkSpeed(objid)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
- **返回值**：`ErrorCode.OK, value:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取生物属性。*（来源：GameVMConfig 底层 SS 接口定义（`mob.getAtt`））*
- **实现**：源码中调用 `self.Mini.mob.getAtt`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, value = GameVM.Creature:getWalkSpeed(hostUin)
print(ret, value)
```

### `isAdult`

`GameVM.Creature:isAdult(objid)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
- **返回值**：`ErrorCode.OK:已经成年`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
  - 判断类接口：通常只返回 `ret`，`0` 表示条件成立，非 0 表示不成立/失败；UGC 上层接口会转成 boolean。
- **说明**：是否已经成年。*（来源：GameVMConfig 底层 SS 接口定义（`mob.isAdult`））*
- **实现**：源码中调用 `self.Mini.mob.isAdult`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret = GameVM.Creature:isAdult(hostUin)
print(ret == ErrorCode.OK)
```

### `replaceActor`

`GameVM.Creature:replaceActor(objidSrc, actorid, replacehp)`

- **参数**：
  - `objidSrc`: `number` — 源对象ID
  - `actorid`: `number / string` — 目标生物defId或资源id
  - `replacehp`: `boolean / nil` — 是否替换血量
- **返回值**：` ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：将src相关的所有图文信息，转移到des身上,srcObjid:number ,desObjid:number。*（来源：GameVMConfig 底层 SS 接口定义（`graphics.replaceAllGraphics`））*
- **实现**：源码中调用 `self.Mini.graphics.replaceAllGraphics`、`GameVM.Actor:getPosition`。
- **对应 UGC 接口**：`ServiceEnv.Monster:ReplaceActor` —— 见 [`Monster`](../../ugc/modules/Monster.md#replaceactor)。

- **示例**：

```lua
GameVM.Creature:replaceActor(0, 0, 0)
```

### `setAIActive`

`GameVM.Creature:setAIActive(objid, v)`

- **参数**：
  - `objid`: `number` — 怪物对象ID
  - `v`: `boolean` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置AI是否生效。*（来源：GameVMConfig 底层 SS 接口定义（`mob.setAIActive`））*
- **实现**：源码中调用 `self.Mini.mob.setAIActive`。
- **对应 UGC 接口**：`ServiceEnv.Monster:SetAIActive` —— 见 [`Monster`](../../ugc/modules/Monster.md#setaiactive)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Creature:setAIActive(hostUin, 0)
```

### `setAttr`

`GameVM.Creature:setAttr(objid, attrtype, val)`

- **参数**：
  - `objid`: `number` — 怪物对象ID
  - `attrtype`: `number` — 参数（按实际语义填写）
  - `val`: `any` — 要设置的属性值
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置生物属性。*（来源：GameVMConfig 底层 SS 接口定义（`mob.setAtt`））*
- **实现**：源码中调用 `self.Mini.mob.setAtt`。
- **对应 UGC 接口**：`ServiceEnv.Monster:SetAttr` —— 见 [`Monster`](../../ugc/modules/Monster.md#setattr)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Creature:setAttr(hostUin, 0, 0)
```

### `setDodge`

`GameVM.Creature:setDodge(objid, val)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `val`: `number` — 数值
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置生物属性。*（来源：GameVMConfig 底层 SS 接口定义（`mob.setAtt`））*
- **实现**：源码中调用 `self.Mini.mob.setAtt`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Creature:setDodge(hostUin, 0)
```

### `setFood`

`GameVM.Creature:setFood(objid, val)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `val`: `number` — 数值
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置生物属性。*（来源：GameVMConfig 底层 SS 接口定义（`mob.setAtt`））*
- **实现**：源码中调用 `self.Mini.mob.setAtt`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Creature:setFood(hostUin, 0)
```

### `setHP`

`GameVM.Creature:setHP(objid, val)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `val`: `number` — 数值
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置生物属性。*（来源：GameVMConfig 底层 SS 接口定义（`mob.setAtt`））*
- **实现**：源码中调用 `self.Mini.mob.setAtt`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Creature:setHP(hostUin, 0)
```

### `setHpRecover`

`GameVM.Creature:setHpRecover(objid, val)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `val`: `number` — 数值
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置生物属性。*（来源：GameVMConfig 底层 SS 接口定义（`mob.setAtt`））*
- **实现**：源码中调用 `self.Mini.mob.setAtt`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Creature:setHpRecover(hostUin, 0)
```

### `setJumpPower`

`GameVM.Creature:setJumpPower(objid, val)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `val`: `number` — 数值
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置生物属性。*（来源：GameVMConfig 底层 SS 接口定义（`mob.setAtt`））*
- **实现**：源码中调用 `self.Mini.mob.setAtt`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Creature:setJumpPower(hostUin, 0)
```

### `setMaxHp`

`GameVM.Creature:setMaxHp(objid, val)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `val`: `number` — 数值
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置生物属性。*（来源：GameVMConfig 底层 SS 接口定义（`mob.setAtt`））*
- **实现**：源码中调用 `self.Mini.mob.setAtt`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Creature:setMaxHp(hostUin, 0)
```

### `setOxygen`

`GameVM.Creature:setOxygen(objid, val)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `val`: `number` — 数值
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置生物属性。*（来源：GameVMConfig 底层 SS 接口定义（`mob.setAtt`））*
- **实现**：源码中调用 `self.Mini.mob.setAtt`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Creature:setOxygen(hostUin, 0)
```

### `setOxygenNeed`

`GameVM.Creature:setOxygenNeed(objid, v)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `v`: `boolean` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置是否依赖氧气。*（来源：GameVMConfig 底层 SS 接口定义（`mob.setOxygenNeed`））*
- **实现**：源码中调用 `self.Mini.mob.setOxygenNeed`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Creature:setOxygenNeed(hostUin, 0)
```

### `setPanic`

`GameVM.Creature:setPanic(objid, v)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `v`: `boolean` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置是否恐慌。*（来源：GameVMConfig 底层 SS 接口定义（`mob.setPanic`））*
- **实现**：源码中调用 `self.Mini.mob.setPanic`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Creature:setPanic(hostUin, 0)
```

### `setPunchAttack`

`GameVM.Creature:setPunchAttack(objid, val)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `val`: `number` — 数值
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置生物属性。*（来源：GameVMConfig 底层 SS 接口定义（`mob.setAtt`））*
- **实现**：源码中调用 `self.Mini.mob.setAtt`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Creature:setPunchAttack(hostUin, 0)
```

### `setPunchDefense`

`GameVM.Creature:setPunchDefense(objid, val)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `val`: `number` — 数值
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置生物属性。*（来源：GameVMConfig 底层 SS 接口定义（`mob.setAtt`））*
- **实现**：源码中调用 `self.Mini.mob.setAtt`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Creature:setPunchDefense(hostUin, 0)
```

### `setRangeAttack`

`GameVM.Creature:setRangeAttack(objid, val)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `val`: `number` — 数值
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置生物属性。*（来源：GameVMConfig 底层 SS 接口定义（`mob.setAtt`））*
- **实现**：源码中调用 `self.Mini.mob.setAtt`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Creature:setRangeAttack(hostUin, 0)
```

### `setRangeDefense`

`GameVM.Creature:setRangeDefense(objid, val)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `val`: `number` — 数值
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置生物属性。*（来源：GameVMConfig 底层 SS 接口定义（`mob.setAtt`））*
- **实现**：源码中调用 `self.Mini.mob.setAtt`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Creature:setRangeDefense(hostUin, 0)
```

### `setSwimSpeed`

`GameVM.Creature:setSwimSpeed(objid, val)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `val`: `number` — 数值
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置生物属性。*（来源：GameVMConfig 底层 SS 接口定义（`mob.setAtt`））*
- **实现**：源码中调用 `self.Mini.mob.setAtt`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Creature:setSwimSpeed(hostUin, 0)
```

### `SetTameTarget`

`GameVM.Creature:SetTameTarget(objidA, uin)`

- **参数**：
  - `objidA`: `number` — 生物对象ID
  - `uin`: `number` — 玩家 Uin
- **返回值**（参考 UGC 上层接口）：
  - `ret`: `boolean` — 是否成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：使生物被指定对象驯服 （来源：官方 Wiki）。*（来源：UGC 官方接口 `Monster.SetTameTarget` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.mob.SetTameTarget`。
- **对应 UGC 接口**：`ServiceEnv.Monster:SetTameTarget` —— 见 [`Monster`](../../ugc/modules/Monster.md#settametarget)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Creature:SetTameTarget(hostUin, hostUin)
```

### `setTeam`

`GameVM.Creature:setTeam(objids, teamid)`

- **参数**：
  - `objids`: `number` — 参数（按实际语义填写）
  - `teamid`: `number` — 队伍 ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置生物队伍。*（来源：GameVMConfig 底层 SS 接口定义（`actor.setTeam`））*
- **实现**：源码中调用 `self.Mini.actor.setTeam`。

- **示例**：

```lua
GameVM.Creature:setTeam(0, 0)
```

### `setWalkSpeed`

`GameVM.Creature:setWalkSpeed(objid, val)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `val`: `number` — 数值
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置生物属性。*（来源：GameVMConfig 底层 SS 接口定义（`mob.setAtt`））*
- **实现**：源码中调用 `self.Mini.mob.setAtt`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Creature:setWalkSpeed(hostUin, 0)
```

