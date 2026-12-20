# GameVM.Actor — 角色

> realG 访问路径：`GameVM.Actor`；源码：`luascript/ugc/logic/api/actor.lua`。

角色（玩家/生物）的位置、属性、动作、战斗、外观、声音等。

- 官方 UGC 模块：`ServiceEnv.Actor` → [`ugc/modules/Actor.md`](../../ugc/modules/Actor.md)

## 调用方式

```lua
local Actor = GameVM.Actor
-- 之后用 Actor:方法名(参数) 调用
```

- 方法名以 lowCamelCase 为主（个别历史方法为 PascalCase），与 UGC 上层的 PascalCase 命名不同。
- `GameVM` 在触发/逻辑 VM 初始化后可用；若为 `nil`，说明当前运行环境尚未初始化触发器 VM。
- 也可用 `require("luascript.ugc.logic.api.<file>").new()` 创建独立实例，但一般直接使用 `GameVM.<Module>` 单例。

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`actorHurt`](#actorhurt) | `objidA, objidB, hp, attackType` | 使生物对xx造成伤害 |
| [`actorHurtArea`](#actorhurtarea) | `objidA, areaid, hp, attackType` | 对指定区域内的对象造成伤害（预留接口）。注意：当前源码版本该函数体为空，调用不产生任何效果并直接返回 nil，仅作占位。 |
| [`addBuff`](#addbuff) | `objid, buffid, bufflv, customticks` | 给对象附加效果 |
| [`addEnchant`](#addenchant) | `objid, slot, enchantId, enchantLevel` | 增加相关装备的附魔 |
| [`addHP`](#addhp) | `objid, hp` | 增加当前血量 |
| [`addOxygen`](#addoxygen) | `objid, oxygen` | 增加氧气值 |
| [`appendSpeed`](#appendspeed) | `objid, x, y, z` | 附加一个速度 |
| [`calcDirectionByAngle`](#calcdirectionbyangle) | `objid, yaw, pitch` | 通过局部球坐标方向计算绝对方向 |
| [`calcDirectionByDirection`](#calcdirectionbydirection) | `objid, x, y, z` | 通过局部坐标方向计算绝对方向 |
| [`calcDirectionByYawAngle`](#calcdirectionbyyawangle) | `objid, yaw, pitch` | 通过局部球坐标方向计算绝对正方向(忽略视角仰角) |
| [`calcDirectionByYawDirection`](#calcdirectionbyyawdirection) | `objid, x, y, z` | 通过局部坐标方向计算绝对正方向(忽略视角仰角) |
| [`changeCustomModel`](#changecustommodel) | `objid, modleName` | 改变生物外观为modename |
| [`ChangePlayerSkin`](#changeplayerskin) | `objid, uin` | 修改玩家皮肤 |
| [`clearActorWithId`](#clearactorwithid) | `actorid, bkill` | 清除生物ID为actorid的生物 |
| [`clearAllBadBuff`](#clearallbadbuff) | `objid` | 为对象清除所有负面效果 |
| [`clearAllBuff`](#clearallbuff) | `objid` | 给对象清除所有效果 |
| [`findNearestBlock`](#findnearestblock) | `objid, blockid, blockRange` | 寻找距离最近方块id |
| [`getActionAttrState`](#getactionattrstate) | `objid, actionattr` | 获取生物特殊属性的状态 |
| [`getActorFacade`](#getactorfacade) | `objid` | 获取生物当前modename |
| [`getBodySize`](#getbodysize) | `objid` | 获取身体尺寸 |
| [`GetBoundSzie`](#getboundszie) | `objid` | 获取指定角色对象的模型边界大小，返回长、高、宽三个维度的尺寸 （来源：官方 Wiki） |
| [`getBuffLeftTick`](#getbufflefttick) | `objid, buffid` | 获取对象身上指定效果剩余时间 |
| [`getBuffList`](#getbufflist) | `objid` | 获取对象身上效果列表 |
| [`getCurPlaceDir`](#getcurplacedir) | `objid` | 获取当前朝向 |
| [`getEyeHeight`](#geteyeheight) | `objid` | 获取眼睛高度 |
| [`getEyePosition`](#geteyeposition) | `objid` | 获取眼睛位置 |
| [`getFaceDirection`](#getfacedirection) | `objid` | 获取朝向 |
| [`getFacePitch`](#getfacepitch) | `objid` | 获取actor视角仰望角度 |
| [`getFaceYaw`](#getfaceyaw) | `objid` | 获取actor视角横向偏移角度 |
| [`getHP`](#gethp) | `objid` | 获取当前血量 |
| [`getMaxHP`](#getmaxhp) | `objid` | 获取当前最大血量 |
| [`getObjType`](#getobjtype) | `objid` | 获取actor类型:生物/玩家... |
| [`getOxygen`](#getoxygen) | `objid` | 获取氧气值 |
| [`getPosition`](#getposition) | `objid` | 获取actor位置 |
| [`getPositionV2`](#getpositionv2) | `objid` | 获取actor位置 |
| [`getRidingActorObjId`](#getridingactorobjid) | `objid` | 获取骑乘生物的objid |
| [`hasBuff`](#hasbuff) | `objid, buffid` | 判断对象身上是否有指定效果 |
| [`isInAir`](#isinair) | `objid` | 是否是飞行状态 |
| [`isMob`](#ismob) | `objid` | 检测是否是怪物 |
| [`isPlayer`](#isplayer) | `objid` | 检测是否是玩家 |
| [`jump`](#jump) | `objid` | 跳跃 |
| [`killSelf`](#killself) | `objid` | 杀死自己 |
| [`mountActor`](#mountactor) | `objid, mountobjid, posindex` | 登上、脱离载具 |
| [`playAct`](#playact) | `objid, actid` | 玩家播放动画 |
| [`playBodyEffect`](#playbodyeffect) | `objid, type` | 播放特效 |
| [`playBodyEffectByFile`](#playbodyeffectbyfile) | `objid, filename, sync` | 播放文件特效 |
| [`playBodyEffectById`](#playbodyeffectbyid) | `objid, particleId, scale, ptme` | 播放文件特效根据id |
| [`playerHurt`](#playerhurt) | `objidA, objidB, hp, attackType` | 使玩家对xx造成伤害 |
| [`playerHurtArea`](#playerhurtarea) | `objidA, areaid, hp, attackType` | 玩家伤害区域 |
| [`playSound`](#playsound) | `objid, name, volume, pitch, flag` | 播放声音 |
| [`playSoundEffectById`](#playsoundeffectbyid) | `objid, soundId, volume, pitch, isLoop` | 在指定Actor身上播放指定音效 |
| [`playSoundSpecial`](#playsoundspecial) | `objid, name, type` | 播放声音(特定类型:GSOUND_TYPE) |
| [`randomActorID`](#randomactorid) | `—` | 在资源库里随机创建一个生物 |
| [`randomFacadeID`](#randomfacadeid) | `—` | 获取随机外观id字符串 |
| [`recoverinitialModel`](#recoverinitialmodel) | `objid` | 恢复生物外观到原始外观 |
| [`removeBuff`](#removebuff) | `objid, buffid` | 给对象移除指定效果 |
| [`removeEnchant`](#removeenchant) | `objid, slot, enchantId` | 去掉相关装备的附魔 |
| [`setActionAttrState`](#setactionattrstate) | `objid, actionattr, switch` | 设置生物特殊属性的状态（例如可移动，可掉落等） |
| [`setAttackType`](#setattacktype) | `objid, attacktype` | 设置伤害类型 |
| [`setBodyEffectScale`](#setbodyeffectscale) | `objid, particleId, scale` | 设置特效大小 |
| [`setFaceDirection`](#setfacedirection) | `objid, x, y, z` | 设置朝向 |
| [`setFacePitch`](#setfacepitch) | `objid, pitch` | 设置actor视角仰望角度 |
| [`setFaceYaw`](#setfaceyaw) | `objid, yaw` | 设置actor视角横向偏移角度 |
| [`setImmuneType`](#setimmunetype) | `objid, immunetype, enable` | 设置免疫伤害类型 |
| [`setnickname`](#setnickname) | `objid, nickname` | 设置昵称 |
| [`setPosition`](#setposition) | `objid, x, y, z` | 设置actor位置 |
| [`shownickname`](#shownickname) | `objid, bshow` | 显示昵称 |
| [`stopBodyEffect`](#stopbodyeffect) | `objid, type` | 停止特效 |
| [`stopBodyEffectByFile`](#stopbodyeffectbyfile) | `objid, filename` | 停止文件特效 |
| [`stopBodyEffectById`](#stopbodyeffectbyid) | `objid, particleId` | 停止文件特效根据id |
| [`stopSoundEffectById`](#stopsoundeffectbyid) | `objid, soundId` | 停止指定Actor身上的指定音效 |
| [`tryMoveToActor`](#trymovetoactor) | `self_objid, target_objid, speed` | 向目标actor移动 |
| [`tryMoveToPos`](#trymovetopos) | `objid, x, y, z, speed` | 向目标位置移动 |
| [`tryNavigationToPos`](#trynavigationtopos) | `objid, x, y, z, cancontrol, bshowtip` | 寻路到目标位置 |
| [`turnFacePitch`](#turnfacepitch) | `objid, offset` | 转动actor仰望偏移角度 |
| [`turnFaceYaw`](#turnfaceyaw) | `objid, offset` | 转动actor横向偏移角度 |

## 方法详情

### `actorHurt`

`GameVM.Actor:actorHurt(objidA, objidB, hp, attackType)`

- **参数**：
  - `objidA`: `number` — 对象 A 的 ID
  - `objidB`: `number` — 对象 B 的 ID
  - `hp`: `number` — 生命值
  - `attackType`: `number` — 伤害类型枚举(HurtType) HurtType；取值见[枚举参考 · `HurtType`](../../ugc/enums.md#cmpenv-hurttype)（共 21 项，如 `HurtType.Antiinjury`）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：使生物对xx造成伤害。*（来源：GameVMConfig 底层 SS 接口定义（`actor.actorHurt`））*
- **实现**：源码中调用 `self.Mini.actor.actorHurt`。
- **对应 UGC 接口**：`ServiceEnv.Actor:ActorHurt` —— 见 [`Actor`](../../ugc/modules/Actor.md#actorhurt)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:actorHurt(hostUin, hostUin, 0, 0)
```

### `actorHurtArea`

`GameVM.Actor:actorHurtArea(objidA, areaid, hp, attackType)`

- **参数**：
  - `objidA`: `any` — 对象 A 的 ID
  - `areaid`: `number` — 区域ID
  - `hp`: `number` — 生命值
  - `attackType`: `number` — 类型/枚举；取值见[枚举参考 · `HurtType`](../../ugc/enums.md#cmpenv-hurttype)（共 21 项，如 `HurtType.Antiinjury`）
- **返回值**（参考 UGC 上层接口）：
  - `result`: `nil` — 无返回值（当前源码函数体为空，调用无任何效果）
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：对指定区域内的对象造成伤害（预留接口）注意：当前源码版本该函数体为空，调用不产生任何效果并直接返回 nil，仅作占位。*（来源：UGC 官方接口 `Actor.ActorHurtArea` 的说明（参考））*
- **实现**：源码中调用 `GameVM.Trigger:Area`。
- **对应 UGC 接口**：`ServiceEnv.Actor:ActorHurtArea` —— 见 [`Actor`](../../ugc/modules/Actor.md#actorhurtarea)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, result = GameVM.Actor:actorHurtArea(hostUin, 0, 0, 0)
print(ret, result)
```

### `addBuff`

`GameVM.Actor:addBuff(objid, buffid, bufflv, customticks)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `buffid`: `number` — Buff/状态 ID
  - `bufflv`: `number` — 参数（按实际语义填写）
  - `customticks`: `number` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：给对象附加效果。*（来源：GameVMConfig 底层 SS 接口定义（`Buff:addBuff`））*
- **实现**：源码中调用 `GameVM.Buff:addBuff`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:addBuff(hostUin, 0, 0, 0)
```

### `addEnchant`

`GameVM.Actor:addEnchant(objid, slot, enchantId, enchantLevel)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `slot`: `number` — 参数（按实际语义填写）
  - `enchantId`: `number` — ID
  - `enchantLevel`: `number` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：增加相关装备的附魔。*（来源：GameVMConfig 底层 SS 接口定义（`actor.addEnchant`））*
- **实现**：源码中调用 `self.Mini.actor.addEnchant`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:addEnchant(hostUin, 0, 0, 0)
```

### `addHP`

`GameVM.Actor:addHP(objid, hp)`

- **参数**：
  - `objid`: `number` — 角色对象ID
  - `hp`: `number` — 血量值(hp>0增加血量,hp<0减少血量)
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：增加当前血量。*（来源：GameVMConfig 底层 SS 接口定义（`actor.addHP`））*
- **实现**：源码中调用 `self.Mini.actor.addHP`。
- **对应 UGC 接口**：`ServiceEnv.Actor:AddHp` —— 见 [`Actor`](../../ugc/modules/Actor.md#addhp)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:addHP(hostUin, 0)
```

### `addOxygen`

`GameVM.Actor:addOxygen(objid, oxygen)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `oxygen`: `number` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：增加氧气值。*（来源：GameVMConfig 底层 SS 接口定义（`actor.addOxygen`））*
- **实现**：源码中调用 `self.Mini.actor.addOxygen`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:addOxygen(hostUin, 0)
```

### `appendSpeed`

`GameVM.Actor:appendSpeed(objid, x, y, z)`

- **参数**：
  - `objid`: `number` — 对象ID
  - `x`: `number` — X 坐标
  - `y`: `number` — Y 坐标
  - `z`: `number` — Z 坐标
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：附加一个速度。*（来源：GameVMConfig 底层 SS 接口定义（`player.appendSpeed`））*
- **实现**：源码中调用 `self.Mini.player.appendSpeed`。
- **对应 UGC 接口**：`ServiceEnv.Actor:AppendSpeed` —— 见 [`Actor`](../../ugc/modules/Actor.md#appendspeed)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:appendSpeed(hostUin, 0, 64, 0)
```

### `calcDirectionByAngle`

`GameVM.Actor:calcDirectionByAngle(objid, yaw, pitch)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `yaw`: `number` — 水平角(度制)
  - `pitch`: `number` — 俯仰角(度制)
- **返回值**：`ErrorCode.OK, dir:table:{x=number, y=number, z=number}`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：通过局部球坐标方向计算绝对方向。*（来源：GameVMConfig 底层 SS 接口定义（`actor.calcDirectionByAngle`））*
- **实现**：源码中调用 `self.Mini.actor.calcDirectionByAngle`。
- **对应 UGC 接口**：`ServiceEnv.World:CalcDirectionByAngle` —— 见 [`World`](../../ugc/modules/World.md#calcdirectionbyangle)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, dir = GameVM.Actor:calcDirectionByAngle(hostUin, 0, 0)
print(ret, dir)
```

### `calcDirectionByDirection`

`GameVM.Actor:calcDirectionByDirection(objid, x, y, z)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `x`: `number` — X 坐标
  - `y`: `number` — Y 坐标
  - `z`: `number` — Z 坐标
- **返回值**：`ErrorCode.OK, dir:table:{x=number, y=number, z=number}`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：通过局部坐标方向计算绝对方向。*（来源：GameVMConfig 底层 SS 接口定义（`actor.calcDirectionByDirection`））*
- **实现**：源码中调用 `self.Mini.actor.calcDirectionByDirection`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, dir = GameVM.Actor:calcDirectionByDirection(hostUin, 0, 64, 0)
print(ret, dir)
```

### `calcDirectionByYawAngle`

`GameVM.Actor:calcDirectionByYawAngle(objid, yaw, pitch)`

- **参数**：
  - `objid`: `number` — 对象ID
  - `yaw`: `number` — 水平角(度制)
  - `pitch`: `number` — 俯仰角(度制)
- **返回值**：`ErrorCode.OK, dir:table:{x=number, y=number, z=number}`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：通过局部球坐标方向计算绝对正方向(忽略视角仰角)。*（来源：GameVMConfig 底层 SS 接口定义（`actor.calcDirectionByYawAngle`））*
- **实现**：源码中调用 `self.Mini.actor.calcDirectionByYawAngle`。
- **对应 UGC 接口**：`ServiceEnv.World:CalcDirectionByYawAngle` —— 见 [`World`](../../ugc/modules/World.md#calcdirectionbyyawangle)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, dir = GameVM.Actor:calcDirectionByYawAngle(hostUin, 0, 0)
print(ret, dir)
```

### `calcDirectionByYawDirection`

`GameVM.Actor:calcDirectionByYawDirection(objid, x, y, z)`

- **参数**：
  - `objid`: `number` — 对象ID
  - `x`: `number` — X 坐标
  - `y`: `number` — Y 坐标
  - `z`: `number` — Z 坐标
- **返回值**：`ErrorCode.OK, dir:table:{x=number, y=number, z=number}`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：通过局部坐标方向计算绝对正方向(忽略视角仰角)。*（来源：GameVMConfig 底层 SS 接口定义（`actor.calcDirectionByYawDirection`））*
- **实现**：源码中调用 `self.Mini.actor.calcDirectionByYawDirection`。
- **对应 UGC 接口**：`ServiceEnv.World:CalcDirectionByYawDirection` —— 见 [`World`](../../ugc/modules/World.md#calcdirectionbyyawdirection)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, dir = GameVM.Actor:calcDirectionByYawDirection(hostUin, 0, 64, 0)
print(ret, dir)
```

### `changeCustomModel`

`GameVM.Actor:changeCustomModel(objid, modleName)`

- **参数**：
  - `objid`: `number` — 对象ID
  - `modleName`: `string` — 对象外观描述
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：改变生物外观为modename。*（来源：GameVMConfig 底层 SS 接口定义（`actor.changeCustomModel`））*
- **实现**：源码中调用 `self.Mini.actor.changeCustomModel`。
- **对应 UGC 接口**：`ServiceEnv.Actor:ChangeCustomModel` —— 见 [`Actor`](../../ugc/modules/Actor.md#changecustommodel)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:changeCustomModel(hostUin, 0)
```

### `ChangePlayerSkin`

`GameVM.Actor:ChangePlayerSkin(objid, uin)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `uin`: `number` — 玩家 Uin
- **返回值**（源码返回表达式）：`self.Mini.actor.ChangePlayerSkin(objid, uin)`
- **说明**：修改玩家皮肤。*（来源：由方法名与源码调用推断）*
- **实现**：源码中调用 `self.Mini.actor.ChangePlayerSkin`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:ChangePlayerSkin(hostUin, hostUin)
```

### `clearActorWithId`

`GameVM.Actor:clearActorWithId(actorid, bkill)`

- **参数**：
  - `actorid`: `number / string` — 生物类型ID
  - `bkill`: `boolean` — 是否杀死生物(默认false，影响是否产生掉落物)
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：清除生物ID为actorid的生物。*（来源：GameVMConfig 底层 SS 接口定义（`actor.clearActorWithId`））*
- **实现**：源码中调用 `self.Mini.actor.clearActorWithId`。
- **对应 UGC 接口**：`ServiceEnv.Actor:ClearActorWithId` —— 见 [`Actor`](../../ugc/modules/Actor.md#clearactorwithid)。

- **示例**：

```lua
GameVM.Actor:clearActorWithId(0, 0)
```

### `clearAllBadBuff`

`GameVM.Actor:clearAllBadBuff(objid)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：为对象清除所有负面效果。*（来源：GameVMConfig 底层 SS 接口定义（`Buff:clearAllBadBuff`））*
- **实现**：源码中调用 `GameVM.Buff:clearAllBadBuff`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:clearAllBadBuff(hostUin)
```

### `clearAllBuff`

`GameVM.Actor:clearAllBuff(objid)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：给对象清除所有效果。*（来源：GameVMConfig 底层 SS 接口定义（`Buff:clearAllBuff`））*
- **实现**：源码中调用 `GameVM.Buff:clearAllBuff`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:clearAllBuff(hostUin)
```

### `findNearestBlock`

`GameVM.Actor:findNearestBlock(objid, blockid, blockRange)`

- **参数**：
  - `objid`: `number` — 对象ID
  - `blockid`: `number / string` — 查找的方块类型ID
  - `blockRange`: `number` — 查找范围(传1表示1格方块距离)
- **返回值**：`ErrorCode.OK, x|y|z:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：寻找距离最近方块id。*（来源：GameVMConfig 底层 SS 接口定义（`actor.findNearestBlock`））*
- **实现**：源码中调用 `self.Mini.actor.findNearestBlock`。
- **对应 UGC 接口**：`ServiceEnv.Actor:FindNearestBlock` —— 见 [`Actor`](../../ugc/modules/Actor.md#findnearestblock)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, x, y, z = GameVM.Actor:findNearestBlock(hostUin, 0, 0)
print(ret, x, y, z)
```

### `getActionAttrState`

`GameVM.Actor:getActionAttrState(objid, actionattr)`

- **参数**：
  - `objid`: `number` — 对象id(迷你号/实体id)
  - `actionattr`: `number` — 动作属性类型（PlayerAttr）；取值见[枚举参考 · `CreatureAttr`](../../ugc/enums.md#cmpenv-creatureattr)（共 40 项，如 `CreatureAttr.EnableMove`）
- **返回值**：`ErrorCode.OK, switch:boolean`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取生物特殊属性的状态。*（来源：GameVMConfig 底层 SS 接口定义（`actor.getActionAttrState`））*
- **实现**：源码中调用 `self.Mini.actor.getActionAttrState`。
- **对应 UGC 接口**：`ServiceEnv.Actor:GetActionAttrState` —— 见 [`Actor`](../../ugc/modules/Actor.md#getactionattrstate)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, switch = GameVM.Actor:getActionAttrState(hostUin, 0)
print(ret, switch)
```

### `getActorFacade`

`GameVM.Actor:getActorFacade(objid)`

- **参数**：
  - `objid`: `number` — 对象ID
- **返回值**：`ErrorCode.OK, name:string`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取生物当前modename。*（来源：GameVMConfig 底层 SS 接口定义（`actor.getActorFacade`））*
- **实现**：源码中调用 `self.Mini.actor.getActorFacade`。
- **对应 UGC 接口**：`ServiceEnv.Actor:GetActorFacade` —— 见 [`Actor`](../../ugc/modules/Actor.md#getactorfacade)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, name = GameVM.Actor:getActorFacade(hostUin)
print(ret, name)
```

### `getBodySize`

`GameVM.Actor:getBodySize(objid)`

- **参数**：
  - `objid`: `number` — 对象id(迷你号/实体id)
- **返回值**：`ErrorCode.OK, w:number, h:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取身体尺寸。*（来源：GameVMConfig 底层 SS 接口定义（`actor.getBodySize`））*
- **实现**：源码中调用 `self.Mini.actor.getBodySize`。
- **对应 UGC 接口**：`ServiceEnv.Actor:GetBodySize` —— 见 [`Actor`](../../ugc/modules/Actor.md#getbodysize)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, w, h = GameVM.Actor:getBodySize(hostUin)
print(ret, w, h)
```

### `GetBoundSzie`

`GameVM.Actor:GetBoundSzie(objid)`

- **参数**：
  - `objid`: `number` — 角色对象ID
- **返回值**（参考 UGC 上层接口）：
  - `vec`: `table` — 模型大小{x=长,y=高,z=宽}(失败返回nil)
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：获取指定角色对象的模型边界大小，返回长、高、宽三个维度的尺寸 （来源：官方 Wiki）。*（来源：UGC 官方接口 `Actor.GetBoundSzie` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.actor.GetBoundSzie`。
- **对应 UGC 接口**：`ServiceEnv.Actor:GetBoundSzie` —— 见 [`Actor`](../../ugc/modules/Actor.md#getboundszie)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, vec = GameVM.Actor:GetBoundSzie(hostUin)
print(ret, vec)
```

### `getBuffLeftTick`

`GameVM.Actor:getBuffLeftTick(objid, buffid)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `buffid`: `number` — Buff/状态 ID
- **返回值**：`ErrorCode.OK, ticks:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取对象身上指定效果剩余时间。*（来源：GameVMConfig 底层 SS 接口定义（`Buff:getBuffLeftTick`））*
- **实现**：源码中调用 `GameVM.Buff:getBuffLeftTick`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, ticks = GameVM.Actor:getBuffLeftTick(hostUin, 0)
print(ret, ticks)
```

### `getBuffList`

`GameVM.Actor:getBuffList(objid)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
- **返回值**：`ErrorCode.OK, num:number, array:table`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取对象身上效果列表。*（来源：GameVMConfig 底层 SS 接口定义（`Buff:getBuffList`））*
- **实现**：源码中调用 `GameVM.Buff:getBuffList`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, num, array = GameVM.Actor:getBuffList(hostUin)
print(ret, num, array)
```

### `getCurPlaceDir`

`GameVM.Actor:getCurPlaceDir(objid)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
- **返回值**：`ErrorCode.OK, dir:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取当前朝向。*（来源：GameVMConfig 底层 SS 接口定义（`actor.getCurPlaceDir`））*
- **实现**：源码中调用 `self.Mini.actor.getCurPlaceDir`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, dir = GameVM.Actor:getCurPlaceDir(hostUin)
print(ret, dir)
```

### `getEyeHeight`

`GameVM.Actor:getEyeHeight(objid)`

- **参数**：
  - `objid`: `number` — 角色对象ID
- **返回值**：`ErrorCode.OK, height:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取眼睛高度。*（来源：GameVMConfig 底层 SS 接口定义（`actor.getEyeHeight`））*
- **实现**：源码中调用 `self.Mini.actor.getEyeHeight`。
- **对应 UGC 接口**：`ServiceEnv.Actor:GetEyeHeight` —— 见 [`Actor`](../../ugc/modules/Actor.md#geteyeheight)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, height = GameVM.Actor:getEyeHeight(hostUin)
print(ret, height)
```

### `getEyePosition`

`GameVM.Actor:getEyePosition(objid)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
- **返回值**：`ErrorCode.OK, x,y,z:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取眼睛位置。*（来源：GameVMConfig 底层 SS 接口定义（`actor.getEyePosition`））*
- **实现**：源码中调用 `self.Mini.actor.getEyePosition`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, x, y, z = GameVM.Actor:getEyePosition(hostUin)
print(ret, x, y, z)
```

### `getFaceDirection`

`GameVM.Actor:getFaceDirection(objid)`

- **参数**：
  - `objid`: `number` — 对象ID
- **返回值**：`ErrorCode.OK,dirx|diry|dirz:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取朝向。*（来源：GameVMConfig 底层 SS 接口定义（`actor.getFaceDirection`））*
- **实现**：源码中调用 `self.Mini.actor.getFaceDirection`。
- **对应 UGC 接口**：`ServiceEnv.Actor:GetFaceDirection` —— 见 [`Actor`](../../ugc/modules/Actor.md#getfacedirection)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, dirx, diry, dirz = GameVM.Actor:getFaceDirection(hostUin)
print(ret, dirx, diry, dirz)
```

### `getFacePitch`

`GameVM.Actor:getFacePitch(objid)`

- **参数**：
  - `objid`: `number` — 生物对象ID
- **返回值**：`ErrorCode.OK, pitch:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取actor视角仰望角度。*（来源：GameVMConfig 底层 SS 接口定义（`actor.getFacePitch`））*
- **实现**：源码中调用 `self.Mini.actor.getFacePitch`。
- **对应 UGC 接口**：`ServiceEnv.Actor:GetFacePitch` —— 见 [`Actor`](../../ugc/modules/Actor.md#getfacepitch)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, pitch = GameVM.Actor:getFacePitch(hostUin)
print(ret, pitch)
```

### `getFaceYaw`

`GameVM.Actor:getFaceYaw(objid)`

- **参数**：
  - `objid`: `number` — 生物对象ID
- **返回值**：`ErrorCode.OK, yaw:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取actor视角横向偏移角度。*（来源：GameVMConfig 底层 SS 接口定义（`actor.getFaceYaw`））*
- **实现**：源码中调用 `self.Mini.actor.getFaceYaw`。
- **对应 UGC 接口**：`ServiceEnv.Actor:GetFaceYaw` —— 见 [`Actor`](../../ugc/modules/Actor.md#getfaceyaw)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, yaw = GameVM.Actor:getFaceYaw(hostUin)
print(ret, yaw)
```

### `getHP`

`GameVM.Actor:getHP(objid)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
- **返回值**：`ErrorCode.OK, value:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取当前血量。*（来源：GameVMConfig 底层 SS 接口定义（`actor.getHP`））*
- **实现**：源码中调用 `self.Mini.actor.getHP`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, value = GameVM.Actor:getHP(hostUin)
print(ret, value)
```

### `getMaxHP`

`GameVM.Actor:getMaxHP(objid)`

- **参数**：
  - `objid`: `number` — 角色对象ID
- **返回值**：`ErrorCode.OK, value:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取当前最大血量。*（来源：GameVMConfig 底层 SS 接口定义（`actor.getMaxHP`））*
- **实现**：源码中调用 `self.Mini.actor.getMaxHP`。
- **对应 UGC 接口**：`ServiceEnv.Actor:GetMaxHP` —— 见 [`Actor`](../../ugc/modules/Actor.md#getmaxhp)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, value = GameVM.Actor:getMaxHP(hostUin)
print(ret, value)
```

### `getObjType`

`GameVM.Actor:getObjType(objid)`

- **参数**：
  - `objid`: `number` — 对象ID
- **返回值**：`ErrorCode.OK, objtype:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取actor类型:生物/玩家...。*（来源：GameVMConfig 底层 SS 接口定义（`actor.getObjType`））*
- **实现**：源码中调用 `self.Mini.actor.getObjType`。
- **对应 UGC 接口**：`ServiceEnv.Actor:GetObjType` —— 见 [`Actor`](../../ugc/modules/Actor.md#getobjtype)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, objtype = GameVM.Actor:getObjType(hostUin)
print(ret, objtype)
```

### `getOxygen`

`GameVM.Actor:getOxygen(objid)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
- **返回值**：`ErrorCode.OK, value:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取氧气值。*（来源：GameVMConfig 底层 SS 接口定义（`actor.getOxygen`））*
- **实现**：源码中调用 `self.Mini.actor.getOxygen`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, value = GameVM.Actor:getOxygen(hostUin)
print(ret, value)
```

### `getPosition`

`GameVM.Actor:getPosition(objid)`

- **参数**：
  - `objid`: `number` — 对象ID
- **返回值**：`ErrorCode.OK, x|y|z:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取actor位置。*（来源：GameVMConfig 底层 SS 接口定义（`actor.getPosition`））*
- **实现**：源码中调用 `self.Mini.actor.getPosition`。
- **对应 UGC 接口**：`ServiceEnv.Actor:GetPosition` —— 见 [`Actor`](../../ugc/modules/Actor.md#getposition)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, x, y, z = GameVM.Actor:getPosition(hostUin)
print(ret, x, y, z)
```

### `getPositionV2`

`GameVM.Actor:getPositionV2(objid)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
- **返回值**：`ErrorCode.OK, x|y|z:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
  - 源码会把原生返回的多个值组装成 table 返回。
- **说明**：获取actor位置。*（来源：GameVMConfig 底层 SS 接口定义（`actor.getPosition`））*
- **实现**：源码中调用 `self.Mini.actor.getPosition`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, pos = GameVM.Actor:getPositionV2(hostUin)
print(ret, pos)
```

### `getRidingActorObjId`

`GameVM.Actor:getRidingActorObjId(objid)`

- **参数**：
  - `objid`: `number` — 角色对象ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取骑乘生物的objid。*（来源：GameVMConfig 底层 SS 接口定义（`actor.getRidingActorObjId`））*
- **实现**：源码中调用 `self.Mini.actor.getRidingActorObjId`。
- **对应 UGC 接口**：`ServiceEnv.Actor:GetRidingActorObjId` —— 见 [`Actor`](../../ugc/modules/Actor.md#getridingactorobjid)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:getRidingActorObjId(hostUin)
```

### `hasBuff`

`GameVM.Actor:hasBuff(objid, buffid)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `buffid`: `number` — Buff/状态 ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
  - 判断类接口：通常只返回 `ret`，`0` 表示条件成立，非 0 表示不成立/失败；UGC 上层接口会转成 boolean。
- **说明**：判断对象身上是否有指定效果。*（来源：GameVMConfig 底层 SS 接口定义（`Buff:hasBuff`））*
- **实现**：源码中调用 `GameVM.Buff:hasBuff`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret = GameVM.Actor:hasBuff(hostUin, 0)
print(ret == ErrorCode.OK)
```

### `isInAir`

`GameVM.Actor:isInAir(objid)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
  - 判断类接口：通常只返回 `ret`，`0` 表示条件成立，非 0 表示不成立/失败；UGC 上层接口会转成 boolean。
- **说明**：是否是飞行状态。*（来源：GameVMConfig 底层 SS 接口定义（`actor.getFlying`））*
- **实现**：源码中调用 `self.Mini.actor.getFlying`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret = GameVM.Actor:isInAir(hostUin)
print(ret == ErrorCode.OK)
```

### `isMob`

`GameVM.Actor:isMob(objid)`

- **参数**：
  - `objid`: `number` — 对象id(迷你号/实体id)
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
  - 判断类接口：通常只返回 `ret`，`0` 表示条件成立，非 0 表示不成立/失败；UGC 上层接口会转成 boolean。
- **说明**：检测是否是怪物。*（来源：GameVMConfig 底层 SS 接口定义（`actor.isMob`））*
- **实现**：源码中调用 `self.Mini.actor.isMob`。
- **对应 UGC 接口**：`ServiceEnv.Actor:IsMob` —— 见 [`Actor`](../../ugc/modules/Actor.md#ismob)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret = GameVM.Actor:isMob(hostUin)
print(ret == ErrorCode.OK)
```

### `isPlayer`

`GameVM.Actor:isPlayer(objid)`

- **参数**：
  - `objid`: `number` — 对象ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
  - 判断类接口：通常只返回 `ret`，`0` 表示条件成立，非 0 表示不成立/失败；UGC 上层接口会转成 boolean。
- **说明**：检测是否是玩家。*（来源：GameVMConfig 底层 SS 接口定义（`actor.isPlayer`））*
- **实现**：源码中调用 `self.Mini.actor.isPlayer`。
- **对应 UGC 接口**：`ServiceEnv.Actor:IsPlayer` —— 见 [`Actor`](../../ugc/modules/Actor.md#isplayer)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret = GameVM.Actor:isPlayer(hostUin)
print(ret == ErrorCode.OK)
```

### `jump`

`GameVM.Actor:jump(objid)`

- **参数**：
  - `objid`: `number` — 对象ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：跳跃。*（来源：GameVMConfig 底层 SS 接口定义（`actor.jumpOnce`））*
- **实现**：源码中调用 `self.Mini.actor.jumpOnce`。
- **对应 UGC 接口**：`ServiceEnv.Actor:Jump` —— 见 [`Actor`](../../ugc/modules/Actor.md#jump)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:jump(hostUin)
```

### `killSelf`

`GameVM.Actor:killSelf(objid)`

- **参数**：
  - `objid`: `number` — 生物对象ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：杀死自己。*（来源：GameVMConfig 底层 SS 接口定义（`actor.killSelf`））*
- **实现**：源码中调用 `self.Mini.actor.killSelf`。
- **对应 UGC 接口**：`ServiceEnv.Actor:KillSelf` —— 见 [`Actor`](../../ugc/modules/Actor.md#killself)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:killSelf(hostUin)
```

### `mountActor`

`GameVM.Actor:mountActor(objid, mountobjid, posindex)`

- **参数**：
  - `objid`: `number` — 对象ID
  - `mountobjid`: `number` — ID
  - `posindex`: `number` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：登上、脱离载具。*（来源：GameVMConfig 底层 SS 接口定义（`actor.mountActor`））*
- **实现**：源码中调用 `self.Mini.actor.mountActor`。
- **对应 UGC 接口**：`ServiceEnv.Actor:MountActor` —— 见 [`Actor`](../../ugc/modules/Actor.md#mountactor)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:mountActor(hostUin, 0, 0)
```

### `playAct`

`GameVM.Actor:playAct(objid, actid)`

- **参数**：
  - `objid`: `number` — 对象id(迷你号/实体id)
  - `actid`: `number` — 动作ID（触发器动作定义）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：玩家播放动画。*（来源：GameVMConfig 底层 SS 接口定义（`player.playAct`））*
- **实现**：源码中调用 `self.Mini.player.playAct`。
- **对应 UGC 接口**：`ServiceEnv.Actor:PlayAct` —— 见 [`Actor`](../../ugc/modules/Actor.md#playact)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:playAct(hostUin, 0)
```

### `playBodyEffect`

`GameVM.Actor:playBodyEffect(objid, type)`

- **参数**：
  - `objid`: `number` — 对象id(迷你号/实体id)
  - `type`: `number` — 类型/枚举
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：播放特效。*（来源：GameVMConfig 底层 SS 接口定义（`actor.playBodyEffect`））*
- **实现**：源码中调用 `self.Mini.actor.playBodyEffect`。
- **对应 UGC 接口**：`ServiceEnv.Actor:PlayBodyEffect` —— 见 [`Actor`](../../ugc/modules/Actor.md#playbodyeffect)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:playBodyEffect(hostUin, 0)
```

### `playBodyEffectByFile`

`GameVM.Actor:playBodyEffectByFile(objid, filename, sync)`

- **参数**：
  - `objid`: `number` — 对象id(迷你号/实体id)
  - `filename`: `string` — 特效文件名（资源名）
  - `sync`: `boolean` — 是否同步到客户端（默认 true）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：播放文件特效。*（来源：GameVMConfig 底层 SS 接口定义（`actor.playBodyEffectByFile`））*
- **实现**：源码中调用 `self.Mini.actor.playBodyEffectByFile`。
- **对应 UGC 接口**：`ServiceEnv.Actor:PlayBodyEffectByFile` —— 见 [`Actor`](../../ugc/modules/Actor.md#playbodyeffectbyfile)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:playBodyEffectByFile(hostUin, 0, true)
```

### `playBodyEffectById`

`GameVM.Actor:playBodyEffectById(objid, particleId, scale, ptme)`

- **参数**：
  - `objid`: `number` — 对象id(迷你号/实体id)
  - `particleId`: `number/table` — 粒子（特效）ID，或 ID 数组
  - `scale`: `number` — 缩放比例（默认 1）
  - `ptme`: `number` — 播放时长（秒）；省略时按特效定义或 -1（持续播放）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：播放文件特效根据id。*（来源：GameVMConfig 底层 SS 接口定义（`actor.playBodyEffectById`））*
- **实现**：源码中调用 `self.Mini.actor.playBodyEffectById`。
- **对应 UGC 接口**：`ServiceEnv.Actor:PlayBodyEffectById` —— 见 [`Actor`](../../ugc/modules/Actor.md#playbodyeffectbyid)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:playBodyEffectById(hostUin, 0, 0, 0)
```

### `playerHurt`

`GameVM.Actor:playerHurt(objidA, objidB, hp, attackType)`

- **参数**：
  - `objidA`: `number` — 对象 A 的 ID
  - `objidB`: `number` — 对象 B 的 ID
  - `hp`: `number` — 生命值
  - `attackType`: `number` — 攻击类型（默认 ATTACK_FIXED）；取值见[枚举参考 · `HurtType`](../../ugc/enums.md#cmpenv-hurttype)（共 21 项，如 `HurtType.Antiinjury`）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：使玩家对xx造成伤害。*（来源：GameVMConfig 底层 SS 接口定义（`actor.playerHurt`））*
- **实现**：源码中调用 `self.Mini.actor.playerHurt`。
- **对应 UGC 接口**：`ServiceEnv.Actor:PlayerHurt` —— 见 [`Actor`](../../ugc/modules/Actor.md#playerhurt)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:playerHurt(hostUin, hostUin, 0, 0)
```

### `playerHurtArea`

`GameVM.Actor:playerHurtArea(objidA, areaid, hp, attackType)`

- **参数**：
  - `objidA`: `any` — 对象 A 的 ID
  - `areaid`: `number` — 区域 ID
  - `hp`: `number` — 生命值
  - `attackType`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`ErrorCode.OK`
- **说明**：玩家伤害区域。*（来源：由方法名与源码调用推断）*
- **实现**：源码中调用 `GameVM.Trigger:Area`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:playerHurtArea(hostUin, 0, 0, 0)
```

### `playSound`

`GameVM.Actor:playSound(objid, name, volume, pitch, flag)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `name`: `string` — 名称/字符串
  - `volume`: `number` — 参数（按实际语义填写）
  - `pitch`: `number` — 参数（按实际语义填写）
  - `flag`: `number` — 标志/开关
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：播放声音。*（来源：GameVMConfig 底层 SS 接口定义（`actor.playSound`））*
- **实现**：源码中调用 `self.Mini.actor.playSound`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:playSound(hostUin, "test", 0, 0, 0)
```

### `playSoundEffectById`

`GameVM.Actor:playSoundEffectById(objid, soundId, volume, pitch, isLoop)`

- **参数**：
  - `objid`: `number` — 角色对象ID
  - `soundId`: `number` — 声音ID
  - `volume`: `number` — 音量(0-100，实际会转换为0-1)
  - `pitch`: `number` — 音调(默认1.0)
  - `isLoop`: `boolean` — 是否循环播放(默认false)
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：在指定Actor身上播放指定音效。*（来源：GameVMConfig 底层 SS 接口定义（`actor.playSoundEffectById`））*
- **实现**：源码中调用 `self.Mini.actor.playSoundEffectById`。
- **对应 UGC 接口**：`ServiceEnv.Actor:PlaySoundEffectById` —— 见 [`Actor`](../../ugc/modules/Actor.md#playsoundeffectbyid)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:playSoundEffectById(hostUin, 0, 0, 0, true)
```

### `playSoundSpecial`

`GameVM.Actor:playSoundSpecial(objid, name, type)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `name`: `string` — 名称/字符串
  - `type`: `number` — 类型/枚举
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：播放声音(特定类型:GSOUND_TYPE)。*（来源：GameVMConfig 底层 SS 接口定义（`actor.playSoundSpecial`））*
- **实现**：源码中调用 `self.Mini.actor.playSoundSpecial`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:playSoundSpecial(hostUin, "test", 0)
```

### `randomActorID`

`GameVM.Actor:randomActorID()`

- **参数**：无
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：在资源库里随机创建一个生物。*（来源：GameVMConfig 底层 SS 接口定义（`actor.randomActorID`））*
- **实现**：源码中调用 `self.Mini.actor.randomActorID`。
- **对应 UGC 接口**：`ServiceEnv.Monster:RandomActorID` —— 见 [`Monster`](../../ugc/modules/Monster.md#randomactorid)。

- **示例**：

```lua
GameVM.Actor:randomActorID()
```

### `randomFacadeID`

`GameVM.Actor:randomFacadeID()`

- **参数**：无
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取随机外观id字符串。*（来源：GameVMConfig 底层 SS 接口定义（`actor.randomFacadeID`））*
- **实现**：源码中调用 `self.Mini.actor.randomFacadeID`。
- **对应 UGC 接口**：`ServiceEnv.Actor:RandomFacadeID` —— 见 [`Actor`](../../ugc/modules/Actor.md#randomfacadeid)。

- **示例**：

```lua
GameVM.Actor:randomFacadeID()
```

### `recoverinitialModel`

`GameVM.Actor:recoverinitialModel(objid)`

- **参数**：
  - `objid`: `number` — 对象ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：恢复生物外观到原始外观。*（来源：GameVMConfig 底层 SS 接口定义（`actor.recoverinitialModel`））*
- **实现**：源码中调用 `self.Mini.actor.recoverinitialModel`。
- **对应 UGC 接口**：`ServiceEnv.Actor:RecoverinitialModel` —— 见 [`Actor`](../../ugc/modules/Actor.md#recoverinitialmodel)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:recoverinitialModel(hostUin)
```

### `removeBuff`

`GameVM.Actor:removeBuff(objid, buffid)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `buffid`: `number` — Buff/状态 ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：给对象移除指定效果。*（来源：GameVMConfig 底层 SS 接口定义（`Buff:removeBuff`））*
- **实现**：源码中调用 `GameVM.Buff:removeBuff`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:removeBuff(hostUin, 0)
```

### `removeEnchant`

`GameVM.Actor:removeEnchant(objid, slot, enchantId)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `slot`: `number` — 参数（按实际语义填写）
  - `enchantId`: `number` — ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：去掉相关装备的附魔。*（来源：GameVMConfig 底层 SS 接口定义（`actor.removeEnchant`））*
- **实现**：源码中调用 `self.Mini.actor.removeEnchant`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:removeEnchant(hostUin, 0, 0)
```

### `setActionAttrState`

`GameVM.Actor:setActionAttrState(objid, actionattr, switch)`

- **参数**：
  - `objid`: `number` — 对象id(迷你号/实体id)
  - `actionattr`: `number` — 动作属性类型（PlayerAttr，如 EnableBeAttacked=64、EnableBeKilled=128、EnableDeathDropItem=512）；取值见[枚举参考 · `CreatureAttr`](../../ugc/enums.md#cmpenv-creatureattr)（共 40 项，如 `CreatureAttr.EnableMove`）
  - `switch`: `boolean` — 开关（true 开启/允许）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置生物特殊属性的状态（例如可移动，可掉落等）。*（来源：GameVMConfig 底层 SS 接口定义（`actor.setActionAttrState`））*
- **实现**：源码中调用 `self.Mini.actor.setActionAttrState`。
- **对应 UGC 接口**：`ServiceEnv.Actor:SetActionAttrState` —— 见 [`Actor`](../../ugc/modules/Actor.md#setactionattrstate)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:setActionAttrState(hostUin, 0, 0)
```

### `setAttackType`

`GameVM.Actor:setAttackType(objid, attacktype)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `attacktype`: `number` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置伤害类型。*（来源：GameVMConfig 底层 SS 接口定义（`actor.setAttackType`））*
- **实现**：源码中调用 `self.Mini.actor.setAttackType`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:setAttackType(hostUin, 0)
```

### `setBodyEffectScale`

`GameVM.Actor:setBodyEffectScale(objid, particleId, scale)`

- **参数**：
  - `objid`: `number` — 对象id(迷你号/实体id)
  - `particleId`: `number` — 粒子特效ID
  - `scale`: `number` — 数值参数
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置特效大小。*（来源：GameVMConfig 底层 SS 接口定义（`actor.setBodyEffectScale`））*
- **实现**：源码中调用 `self.Mini.actor.setBodyEffectScale`。
- **对应 UGC 接口**：`ServiceEnv.Actor:SetBodyEffectScale` —— 见 [`Actor`](../../ugc/modules/Actor.md#setbodyeffectscale)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:setBodyEffectScale(hostUin, 0, 0)
```

### `setFaceDirection`

`GameVM.Actor:setFaceDirection(objid, x, y, z)`

- **参数**：
  - `objid`: `number` — 对象ID
  - `x`: `number` — 轴向方向X
  - `y`: `number` — 轴向方向Y
  - `z`: `number` — 轴向方向Z
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置朝向。*（来源：GameVMConfig 底层 SS 接口定义（`actor.setFaceDirection`））*
- **实现**：源码中调用 `self.Mini.actor.setFaceDirection`。
- **对应 UGC 接口**：`ServiceEnv.Actor:SetFaceDirection` —— 见 [`Actor`](../../ugc/modules/Actor.md#setfacedirection)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:setFaceDirection(hostUin, 0, 64, 0)
```

### `setFacePitch`

`GameVM.Actor:setFacePitch(objid, pitch)`

- **参数**：
  - `objid`: `number` — 生物对象ID
  - `pitch`: `number` — 仰望角度
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置actor视角仰望角度。*（来源：GameVMConfig 底层 SS 接口定义（`actor.setFacePitch`））*
- **实现**：源码中调用 `self.Mini.actor.setFacePitch`。
- **对应 UGC 接口**：`ServiceEnv.Actor:SetFacePitch` —— 见 [`Actor`](../../ugc/modules/Actor.md#setfacepitch)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:setFacePitch(hostUin, 0)
```

### `setFaceYaw`

`GameVM.Actor:setFaceYaw(objid, yaw)`

- **参数**：
  - `objid`: `number` — 生物对象ID
  - `yaw`: `number` — 面朝角度
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置actor视角横向偏移角度。*（来源：GameVMConfig 底层 SS 接口定义（`actor.setFaceYaw`））*
- **实现**：源码中调用 `self.Mini.actor.setFaceYaw`。
- **对应 UGC 接口**：`ServiceEnv.Actor:SetFaceYaw` —— 见 [`Actor`](../../ugc/modules/Actor.md#setfaceyaw)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:setFaceYaw(hostUin, 0)
```

### `setImmuneType`

`GameVM.Actor:setImmuneType(objid, immunetype, enable)`

- **参数**：
  - `objid`: `number` — 对象ID
  - `immunetype`: `number` — 伤害类型枚举(HurtType，-1表示免疫所有伤害) HurtType；取值见[枚举参考 · `HurtType`](../../ugc/enums.md#cmpenv-hurttype)（共 21 项，如 `HurtType.Antiinjury`）
  - `enable`: `boolean` — 是否启用
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置免疫伤害类型。*（来源：GameVMConfig 底层 SS 接口定义（`actor.setImmuneType`））*
- **实现**：源码中调用 `self.Mini.actor.setImmuneType`。
- **对应 UGC 接口**：`ServiceEnv.Actor:SetImmuneType` —— 见 [`Actor`](../../ugc/modules/Actor.md#setimmunetype)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:setImmuneType(hostUin, 0, true)
```

### `setnickname`

`GameVM.Actor:setnickname(objid, nickname)`

- **参数**：
  - `objid`: `number` — 角色对象ID
  - `nickname`: `string` — 昵称
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置昵称。*（来源：GameVMConfig 底层 SS 接口定义（`actor.setnickname`））*
- **实现**：源码中调用 `self.Mini.actor.setnickname`。
- **对应 UGC 接口**：`ServiceEnv.Actor:SetNickName` —— 见 [`Actor`](../../ugc/modules/Actor.md#setnickname)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:setnickname(hostUin, "test")
```

### `setPosition`

`GameVM.Actor:setPosition(objid, x, y, z)`

- **参数**：
  - `objid`: `number` — 角色对象ID
  - `x`: `number` — 目标X坐标
  - `y`: `number` — 目标Y坐标
  - `z`: `number` — 目标Z坐标
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置actor位置。*（来源：GameVMConfig 底层 SS 接口定义（`actor.setPosition`））*
- **实现**：源码中调用 `self.Mini.actor.setPosition`。
- **对应 UGC 接口**：`ServiceEnv.Actor:SetPosition` —— 见 [`Actor`](../../ugc/modules/Actor.md#setposition)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:setPosition(hostUin, 0, 64, 0)
```

### `shownickname`

`GameVM.Actor:shownickname(objid, bshow)`

- **参数**：
  - `objid`: `number` — 角色对象ID
  - `bshow`: `boolean` — 是否显示昵称
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：显示昵称。*（来源：GameVMConfig 底层 SS 接口定义（`actor.shownickname`））*
- **实现**：源码中调用 `self.Mini.actor.shownickname`。
- **对应 UGC 接口**：`ServiceEnv.Actor:ShowNickName` —— 见 [`Actor`](../../ugc/modules/Actor.md#shownickname)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:shownickname(hostUin, 0)
```

### `stopBodyEffect`

`GameVM.Actor:stopBodyEffect(objid, type)`

- **参数**：
  - `objid`: `number` — 对象id(迷你号/实体id)
  - `type`: `number` — 类型/枚举
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：停止特效。*（来源：GameVMConfig 底层 SS 接口定义（`actor.stopBodyEffect`））*
- **实现**：源码中调用 `self.Mini.actor.stopBodyEffect`。
- **对应 UGC 接口**：`ServiceEnv.Actor:StopBodyEffect` —— 见 [`Actor`](../../ugc/modules/Actor.md#stopbodyeffect)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:stopBodyEffect(hostUin, 0)
```

### `stopBodyEffectByFile`

`GameVM.Actor:stopBodyEffectByFile(objid, filename)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `filename`: `string` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：停止文件特效。*（来源：GameVMConfig 底层 SS 接口定义（`actor.stopBodyEffectByFile`））*
- **实现**：源码中调用 `self.Mini.actor.stopBodyEffectByFile`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:stopBodyEffectByFile(hostUin, 0)
```

### `stopBodyEffectById`

`GameVM.Actor:stopBodyEffectById(objid, particleId)`

- **参数**：
  - `objid`: `number` — 生物对象ID
  - `particleId`: `number / string / table` — 粒子特效ID或ID数组
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：停止文件特效根据id。*（来源：GameVMConfig 底层 SS 接口定义（`actor.stopBodyEffectById`））*
- **实现**：源码中调用 `self.Mini.actor.stopBodyEffectById`。
- **对应 UGC 接口**：`ServiceEnv.Actor:StopBodyEffectById` —— 见 [`Actor`](../../ugc/modules/Actor.md#stopbodyeffectbyid)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:stopBodyEffectById(hostUin, 0)
```

### `stopSoundEffectById`

`GameVM.Actor:stopSoundEffectById(objid, soundId)`

- **参数**：
  - `objid`: `number` — 角色对象ID
  - `soundId`: `number` — 声音ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：停止指定Actor身上的指定音效。*（来源：GameVMConfig 底层 SS 接口定义（`actor.stopSoundEffectById`））*
- **实现**：源码中调用 `self.Mini.actor.stopSoundEffectById`。
- **对应 UGC 接口**：`ServiceEnv.Actor:StopSoundEffectById` —— 见 [`Actor`](../../ugc/modules/Actor.md#stopsoundeffectbyid)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:stopSoundEffectById(hostUin, 0)
```

### `tryMoveToActor`

`GameVM.Actor:tryMoveToActor(self_objid, target_objid, speed)`

- **参数**：
  - `self_objid`: `number` — 发起对象 ID
  - `target_objid`: `number` — 目标对象 ID
  - `speed`: `number` — 移动速度
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：向目标actor移动。*（来源：GameVMConfig 底层 SS 接口定义（`actor.tryMoveToActor`））*
- **实现**：源码中调用 `self.Mini.actor.tryMoveToActor`。
- **对应 UGC 接口**：`ServiceEnv.Actor:TryMoveToActor` —— 见 [`Actor`](../../ugc/modules/Actor.md#trymovetoactor)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:tryMoveToActor(hostUin, hostUin, 0)
```

### `tryMoveToPos`

`GameVM.Actor:tryMoveToPos(objid, x, y, z, speed)`

- **参数**：
  - `objid`: `number` — 角色对象ID
  - `x`: `number` — 目标X坐标
  - `y`: `number` — 目标Y坐标
  - `z`: `number` — 目标Z坐标
  - `speed`: `number` — 速度
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：向目标位置移动。*（来源：GameVMConfig 底层 SS 接口定义（`actor.tryMoveToPos`））*
- **实现**：源码中调用 `self.Mini.actor.tryMoveToPos`。
- **对应 UGC 接口**：`ServiceEnv.Actor:TryMoveToPos` —— 见 [`Actor`](../../ugc/modules/Actor.md#trymovetopos)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:tryMoveToPos(hostUin, 0, 64, 0, 0)
```

### `tryNavigationToPos`

`GameVM.Actor:tryNavigationToPos(objid, x, y, z, cancontrol, bshowtip)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `x`: `number` — X 坐标
  - `y`: `number` — Y 坐标
  - `z`: `number` — Z 坐标
  - `cancontrol`: `boolean` — 参数（按实际语义填写）
  - `bshowtip`: `boolean` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：寻路到目标位置。*（来源：GameVMConfig 底层 SS 接口定义（`actor.tryNavigationToPos`））*
- **实现**：源码中调用 `self.Mini.actor.tryNavigationToPos`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:tryNavigationToPos(hostUin, 0, 64, 0, true, 0)
```

### `turnFacePitch`

`GameVM.Actor:turnFacePitch(objid, offset)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `offset`: `number` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：转动actor仰望偏移角度。*（来源：GameVMConfig 底层 SS 接口定义（`actor.turnFacePitch`））*
- **实现**：源码中调用 `self.Mini.actor.turnFacePitch`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:turnFacePitch(hostUin, 0)
```

### `turnFaceYaw`

`GameVM.Actor:turnFaceYaw(objid, offset)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `offset`: `number` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：转动actor横向偏移角度。*（来源：GameVMConfig 底层 SS 接口定义（`actor.turnFaceYaw`））*
- **实现**：源码中调用 `self.Mini.actor.turnFaceYaw`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Actor:turnFaceYaw(hostUin, 0)
```

