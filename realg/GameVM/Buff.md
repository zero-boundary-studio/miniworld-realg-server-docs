# GameVM.Buff — 状态

> realG 访问路径：`GameVM.Buff`；源码：`luascript/ugc/logic/api/buff.lua`。

目标 Buff 的添加、移除、查询与剩余时间。

- 官方 UGC 模块：`ServiceEnv.Buff` → [`ugc/modules/Buff.md`](../../ugc/modules/Buff.md)

## 调用方式

```lua
local Buff = GameVM.Buff
-- 之后用 Buff:方法名(参数) 调用
```

- 方法名以 lowCamelCase 为主（个别历史方法为 PascalCase），与 UGC 上层的 PascalCase 命名不同。
- `GameVM` 在触发/逻辑 VM 初始化后可用；若为 `nil`，说明当前运行环境尚未初始化触发器 VM。
- 也可用 `require("luascript.ugc.logic.api.<file>").new()` 创建独立实例，但一般直接使用 `GameVM.<Module>` 单例。

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`addBuff`](#addbuff) | `objid, buffid, bufflv, customticks` | 给对象附加效果 |
| [`clearAllBadBuff`](#clearallbadbuff) | `objid` | 为对象清除所有负面效果 |
| [`clearAllBuff`](#clearallbuff) | `objid` | 给对象清除所有效果 |
| [`clearAllGoodBuff`](#clearallgoodbuff) | `objid` | 为对象清除所有有益效果 |
| [`getBuffCfg`](#getbuffcfg) | `buff` | 获取Buff的配置ID。`buff` 支持数字、字符串（资源ID）或表 `{ id=, lvl= }`；先经 GetBuffData 解析出数字ID与等级，… |
| [`getBuffData`](#getbuffdata) | `buff` | 解析Buff标识为ID和等级。`buff` 支持数字、字符串（资源ID）或表 `{ id=, lvl= }`：数字按 `id=floor(buff/1000… |
| [`GetBuffDefDesc`](#getbuffdefdesc) | `buffid` | 获取状态效果描述 |
| [`GetBuffDefName`](#getbuffdefname) | `buffid` | 获取状态效果名称 |
| [`getBuffIndex`](#getbuffindex) | `objid, buffid` | 获取对象身上指定效果的索引位置(索引从1开始) |
| [`getBuffLeftTick`](#getbufflefttick) | `objid, buffid` | 获取对象身上指定效果剩余时间 |
| [`getBuffLeftTime`](#getbufflefttime) | `objid, buffid` | 获取对象身上指定效果的剩余时间 （来源：官方 Wiki） |
| [`getBuffList`](#getbufflist) | `objid` | 获取对象身上效果列表 |
| [`getBuffName`](#getbuffname) | `objid, buffid` | 获取状态效果名称 |
| [`getBuffNumByBuffid`](#getbuffnumbybuffid) | `objid, buffid` | 获取对象身上指定效果数量 |
| [`hasBuff`](#hasbuff) | `objid, buffid, bufflv` | 判断对象身上是否有指定效果 |
| [`isCustomBuff`](#iscustombuff) | `buffid` | 是否是插件库自定义效果 |
| [`removeBuff`](#removebuff) | `objid, buffid` | 给对象移除指定效果 |
| [`transfomPluginCurrent2Origin`](#transfomplugincurrent2origin) | `buffid, bufflv` | transfomPluginCurrent2Origin |
| [`transfomPluginOrigin2Current`](#transfompluginorigin2current) | `buffid, bufflv` | transfomPluginOrigin2Current |

## 方法详情

### `addBuff`

`GameVM.Buff:addBuff(objid, buffid, bufflv, customticks)`

- **参数**：
  - `objid`: `number` — 对象ID
  - `buffid`: `number / string` — 效果ID
  - `bufflv`: `number` — 参数（按实际语义填写）
  - `customticks`: `number` — 效果持续时间(-1表示默认配置，0表示无限)
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：给对象附加效果。*（来源：GameVMConfig 底层 SS 接口定义（`buff.addBuff`））*
- **实现**：源码中调用 `self.Mini.buff.addBuff`。
- **对应 UGC 接口**：`ServiceEnv.Buff:AddBuff` —— 见 [`Buff`](../../ugc/modules/Buff.md#addbuff)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Buff:addBuff(hostUin, 0, 0, 0)
```

### `clearAllBadBuff`

`GameVM.Buff:clearAllBadBuff(objid)`

- **参数**：
  - `objid`: `number` — 对象ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：为对象清除所有负面效果。*（来源：GameVMConfig 底层 SS 接口定义（`buff.clearAllBadBuff`））*
- **实现**：源码中调用 `self.Mini.buff.clearAllBadBuff`。
- **对应 UGC 接口**：`ServiceEnv.Buff:ClearAllBadBuff` —— 见 [`Buff`](../../ugc/modules/Buff.md#clearallbadbuff)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Buff:clearAllBadBuff(hostUin)
```

### `clearAllBuff`

`GameVM.Buff:clearAllBuff(objid)`

- **参数**：
  - `objid`: `number` — 对象ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：给对象清除所有效果。*（来源：GameVMConfig 底层 SS 接口定义（`buff.clearAllBuff`））*
- **实现**：源码中调用 `self.Mini.buff.clearAllBuff`。
- **对应 UGC 接口**：`ServiceEnv.Buff:ClearAllBuff` —— 见 [`Buff`](../../ugc/modules/Buff.md#clearallbuff)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Buff:clearAllBuff(hostUin)
```

### `clearAllGoodBuff`

`GameVM.Buff:clearAllGoodBuff(objid)`

- **参数**：
  - `objid`: `number` — 对象ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：为对象清除所有有益效果。*（来源：GameVMConfig 底层 SS 接口定义（`buff.clearAllGoodBuff`））*
- **实现**：源码中调用 `self.Mini.buff.clearAllGoodBuff`。
- **对应 UGC 接口**：`ServiceEnv.Buff:ClearAllGoodBuff` —— 见 [`Buff`](../../ugc/modules/Buff.md#clearallgoodbuff)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Buff:clearAllGoodBuff(hostUin)
```

### `getBuffCfg`

`GameVM.Buff:getBuffCfg(buff)`

- **参数**：
  - `buff`: `number/string/table` — Buff 标识：数字编码值、字符串资源ID 或表 `{ id=, lvl= }`
- **返回值**（参考 UGC 上层接口）：
  - `result`: `boolean/number` — 成功时依次返回 true 与 Buff 配置ID（number）；解析失败仅返回 false
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：获取Buff的配置ID`buff` 支持数字、字符串（资源ID）或表 `{ id=, lvl= }`；先经 GetBuffData 解析出数字ID与等级，再判断 `SSBuff:isCustomBuff(buffid)`——自定义 Buff 返回数字ID本身，普通 Buff 返回 `buffid*1000 + bufflv` 的编码值；解析失败返回 false。*（来源：UGC 官方接口 `Status.GetBuffCfg` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.Status:GetBuffCfg` —— 见 [`Status`](../../ugc/modules/Status.md#getbuffcfg)。

- **示例**：

```lua
local ret, result = GameVM.Buff:getBuffCfg(0)
print(ret, result)
```

### `getBuffData`

`GameVM.Buff:getBuffData(buff)`

- **参数**：
  - `buff`: `number/string/table` — Buff 标识：数字编码值、字符串资源ID 或表 `{ id=, lvl= }`
- **返回值**（参考 UGC 上层接口）：
  - `result`: `boolean/number` — 成功时依次返回 true、Buff 数字ID 与 Buff 等级（均为 number）；解析失败仅返回 false
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：解析Buff标识为ID和等级`buff` 支持数字、字符串（资源ID）或表 `{ id=, lvl= }`：数字按 `id=floor(buff/1000)`、`lv=buff%1000` 拆分；字符串先经 `Mod:GetCfgIdByAssetId` 转数字再拆分（转换失败返回 false）；表取其 `id`、`lvl`（`lvl` 缺省 1）成功依次返回 true、buffid、bufflv，失败返回 false。*（来源：UGC 官方接口 `Status.GetBuffData` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.Status:GetBuffData` —— 见 [`Status`](../../ugc/modules/Status.md#getbuffdata)。

- **示例**：

```lua
local ret, result = GameVM.Buff:getBuffData(0)
print(ret, result)
```

### `GetBuffDefDesc`

`GameVM.Buff:GetBuffDefDesc(buffid)`

- **参数**：
  - `buffid`: `number / string` — 效果ID
- **返回值**：`ErrorCode.OK, name:string`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取状态效果描述。*（来源：GameVMConfig 底层 SS 接口定义（`buff.GetBuffDefDesc`））*
- **实现**：源码中调用 `self.Mini.buff.GetBuffDefDesc`。
- **对应 UGC 接口**：`ServiceEnv.Buff:GetBuffDefDesc` —— 见 [`Buff`](../../ugc/modules/Buff.md#getbuffdefdesc)。

- **示例**：

```lua
local ret, name = GameVM.Buff:GetBuffDefDesc(0)
print(ret, name)
```

### `GetBuffDefName`

`GameVM.Buff:GetBuffDefName(buffid)`

- **参数**：
  - `buffid`: `number / string` — 效果ID
- **返回值**：`ErrorCode.OK, name:string`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取状态效果名称。*（来源：GameVMConfig 底层 SS 接口定义（`buff.GetBuffDefName`））*
- **实现**：源码中调用 `self.Mini.buff.GetBuffDefName`。
- **对应 UGC 接口**：`ServiceEnv.Buff:GetBuffDefName` —— 见 [`Buff`](../../ugc/modules/Buff.md#getbuffdefname)。

- **示例**：

```lua
local ret, name = GameVM.Buff:GetBuffDefName(0)
print(ret, name)
```

### `getBuffIndex`

`GameVM.Buff:getBuffIndex(objid, buffid)`

- **参数**：
  - `objid`: `number` — 对象id(迷你号/实体id)
  - `buffid`: `number/string` — Buff 数字ID或字符串资源ID（会经 `Mod:GetCfgIdByAssetId` 转数字）
- **返回值**：`ErrorCode.OK, index:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取对象身上指定效果的索引位置(索引从1开始)。*（来源：GameVMConfig 底层 SS 接口定义（`buff.getBuffIndex`））*
- **实现**：源码中调用 `self.Mini.buff.getBuffIndex`。
- **对应 UGC 接口**：`ServiceEnv.Status:GetBuffIndex` —— 见 [`Status`](../../ugc/modules/Status.md#getbuffindex)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, index = GameVM.Buff:getBuffIndex(hostUin, 0)
print(ret, index)
```

### `getBuffLeftTick`

`GameVM.Buff:getBuffLeftTick(objid, buffid)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `buffid`: `number` — Buff/状态 ID
- **返回值**：`ErrorCode.OK, ticks:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取对象身上指定效果剩余时间。*（来源：GameVMConfig 底层 SS 接口定义（`buff.getBuffLeftTick`））*
- **实现**：源码中调用 `self.Mini.buff.getBuffLeftTick`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, ticks = GameVM.Buff:getBuffLeftTick(hostUin, 0)
print(ret, ticks)
```

### `getBuffLeftTime`

`GameVM.Buff:getBuffLeftTime(objid, buffid)`

- **参数**：
  - `objid`: `number` — 对象ID
  - `buffid`: `number / string` — 效果ID
- **返回值**（参考 UGC 上层接口）：
  - `num`: `number` — 剩余时间(秒，0表示永久)
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：获取对象身上指定效果的剩余时间 （来源：官方 Wiki）。*（来源：UGC 官方接口 `Buff.GetBuffLeftTime` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.Buff:GetBuffLeftTime` —— 见 [`Buff`](../../ugc/modules/Buff.md#getbufflefttime)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, num = GameVM.Buff:getBuffLeftTime(hostUin, 0)
print(ret, num)
```

### `getBuffList`

`GameVM.Buff:getBuffList(objid)`

- **参数**：
  - `objid`: `number` — 对象ID
- **返回值**：`ErrorCode.OK, num:number, array:table`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取对象身上效果列表。*（来源：GameVMConfig 底层 SS 接口定义（`buff.getBuffList`））*
- **实现**：源码中调用 `self.Mini.buff.getBuffList`。
- **对应 UGC 接口**：`ServiceEnv.Buff:GetBuffList` —— 见 [`Buff`](../../ugc/modules/Buff.md#getbufflist)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, num, array = GameVM.Buff:getBuffList(hostUin)
print(ret, num, array)
```

### `getBuffName`

`GameVM.Buff:getBuffName(objid, buffid)`

- **参数**：
  - `objid`: `number` — 对象 ID
  - `buffid`: `number` — Buff ID（数字或资源ID字符串）
- **返回值**：`ErrorCode.OK, name:string`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取状态效果名称。*（来源：GameVMConfig 底层 SS 接口定义（`buff.getBuffName`））*
- **实现**：源码中调用 `self.Mini.buff.getBuffName`。
- **对应 UGC 接口**：`ServiceEnv.Buff:GetBuffName` —— 见 [`Buff`](../../ugc/modules/Buff.md#getbuffname)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, name = GameVM.Buff:getBuffName(hostUin, 0)
print(ret, name)
```

### `getBuffNumByBuffid`

`GameVM.Buff:getBuffNumByBuffid(objid, buffid)`

- **参数**：
  - `objid`: `number` — 对象ID
  - `buffid`: `number / string` — 效果ID
- **返回值**：`ErrorCode.OK, num:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取对象身上指定效果数量。*（来源：GameVMConfig 底层 SS 接口定义（`buff.getBuffNumByBuffid`））*
- **实现**：源码中调用 `self.Mini.buff.getBuffNumByBuffid`。
- **对应 UGC 接口**：`ServiceEnv.Buff:GetBuffNumByBuffid` —— 见 [`Buff`](../../ugc/modules/Buff.md#getbuffnumbybuffid)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, num = GameVM.Buff:getBuffNumByBuffid(hostUin, 0)
print(ret, num)
```

### `hasBuff`

`GameVM.Buff:hasBuff(objid, buffid, bufflv)`

- **参数**：
  - `objid`: `number` — 对象ID
  - `buffid`: `number / string` — 效果ID
  - `bufflv`: `any` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
  - 判断类接口：通常只返回 `ret`，`0` 表示条件成立，非 0 表示不成立/失败；UGC 上层接口会转成 boolean。
- **说明**：判断对象身上是否有指定效果。*（来源：GameVMConfig 底层 SS 接口定义（`buff.hasBuff`））*
- **实现**：源码中调用 `self.Mini.buff.hasBuff`。
- **对应 UGC 接口**：`ServiceEnv.Buff:HasBuff` —— 见 [`Buff`](../../ugc/modules/Buff.md#hasbuff)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret = GameVM.Buff:hasBuff(hostUin, 0, 0)
print(ret == ErrorCode.OK)
```

### `isCustomBuff`

`GameVM.Buff:isCustomBuff(buffid)`

- **参数**：
  - `buffid`: `number` — Buff/状态 ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
  - 判断类接口：通常只返回 `ret`，`0` 表示条件成立，非 0 表示不成立/失败；UGC 上层接口会转成 boolean。
- **说明**：是否是插件库自定义效果。*（来源：GameVMConfig 底层 SS 接口定义（`buff.isCustomBuff`））*
- **实现**：源码中调用 `self.Mini.buff.isCustomBuff`。

- **示例**：

```lua
local ret = GameVM.Buff:isCustomBuff(0)
print(ret == ErrorCode.OK)
```

### `removeBuff`

`GameVM.Buff:removeBuff(objid, buffid)`

- **参数**：
  - `objid`: `number` — 对象ID
  - `buffid`: `number / string` — 效果ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：给对象移除指定效果。*（来源：GameVMConfig 底层 SS 接口定义（`buff.removeBuff`））*
- **实现**：源码中调用 `self.Mini.buff.removeBuff`。
- **对应 UGC 接口**：`ServiceEnv.Buff:RemoveBuff` —— 见 [`Buff`](../../ugc/modules/Buff.md#removebuff)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Buff:removeBuff(hostUin, 0)
```

### `transfomPluginCurrent2Origin`

`GameVM.Buff:transfomPluginCurrent2Origin(buffid, bufflv)`

- **参数**：
  - `buffid`: `number` — Buff/状态 ID
  - `bufflv`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`TransfomStatusCurrent2Origin(__modpacketid__, buffid, bufflv)`
- **说明**：transfomPluginCurrent2Origin。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.Buff:transfomPluginCurrent2Origin(0, 0)
```

### `transfomPluginOrigin2Current`

`GameVM.Buff:transfomPluginOrigin2Current(buffid, bufflv)`

- **参数**：
  - `buffid`: `number` — Buff/状态 ID
  - `bufflv`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`TransfomPluginOrigin2Current(__modpacketid__, buffid, bufflv)`
- **说明**：transfomPluginOrigin2Current。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.Buff:transfomPluginOrigin2Current(0, 0)
```

