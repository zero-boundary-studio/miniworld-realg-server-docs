# GameVM.Backpack — 背包

> realG 访问路径：`GameVM.Backpack`；源码：`luascript/ugc/logic/api/backpack.lua`。

玩家背包与快捷栏道具的读取、增删、附魔等操作。

- 官方 UGC 模块：`ServiceEnv.Backpack` → [`ugc/modules/Backpack.md`](../../ugc/modules/Backpack.md)

## 调用方式

```lua
local Backpack = GameVM.Backpack
-- 之后用 Backpack:方法名(参数) 调用
```

- 方法名以 lowCamelCase 为主（个别历史方法为 PascalCase），与 UGC 上层的 PascalCase 命名不同。
- `GameVM` 在触发/逻辑 VM 初始化后可用；若为 `nil`，说明当前运行环境尚未初始化触发器 VM。
- 也可用 `require("luascript.ugc.logic.api.<file>").new()` 创建独立实例，但一般直接使用 `GameVM.<Module>` 单例。

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`actCreateEquip`](#actcreateequip) | `playerid, itemid` | 创建装备 |
| [`actDestructEquip`](#actdestructequip) | `playerid, equipid` | 销毁装备 |
| [`actEquipOffByEquipID`](#actequipoffbyequipid) | `playerid, equipid` | 玩家脱下装备栏中装备 |
| [`actEquipUpByResID`](#actequipupbyresid) | `playerid, itemid` | 玩家穿上装备 |
| [`addItem`](#additem) | `playerid, itemid, num` | 添加道具到背包 |
| [`calcSpaceNumForItem`](#calcspacenumforitem) | `playerid, itemid` | 计算背包(包含背包栏、快捷栏)能存放的道具剩余总数量 |
| [`clearAllPack`](#clearallpack) | `playerid` | 清空全部背包(包含背包栏、快捷栏、装备栏) |
| [`clearPack`](#clearpack) | `playerid, bartype` | 清空指定背包栏 |
| [`discardItem`](#discarditem) | `playerid, gridid, num` | 丢弃背包道具 |
| [`enoughSpaceForItem`](#enoughspaceforitem) | `playerid, itemid, num` | 背包(包含背包栏、快捷栏)是否有足够的空间存放一定数量的道具 |
| [`getBackpackBarIDRange`](#getbackpackbaridrange) | `bartype` | 获取道具背包栏ID范围(起始ID~结束ID) |
| [`getBackpackBarItemList`](#getbackpackbaritemlist) | `playerid, bartype` | 获取道具背包栏已拥有道具，道具ID数组 |
| [`getBackpackBarSize`](#getbackpackbarsize) | `bartype` | 获取道具背包栏大小 |
| [`getBackpackBarValidList`](#getbackpackbarvalidlist) | `playerid, bartype` | 获取道具背包栏有效格ID列表(道具已存在)，背包格ID数组 |
| [`getGridDurability`](#getgriddurability) | `playerid, gridid` | 获取背包格道具耐久度和最大耐久度 |
| [`getGridEnchantList`](#getgridenchantlist) | `playerid, gridid` | 获取背包格道具附魔，返回附魔id数组 |
| [`getGridItemID`](#getgriditemid) | `playerid, gridid` | 获取背包格道具ID和数量 |
| [`getGridItemName`](#getgriditemname) | `playerid, gridid` | 获取背包格道具名称 |
| [`getGridNum`](#getgridnum) | `playerid, gridid` | 获取背包某个格子的道具数量 |
| [`getGridStack`](#getgridstack) | `playerid, gridid` | 获取背包格道具数量和最大堆叠数 |
| [`getGridToolType`](#getgridtooltype) | `playerid, gridid` | 获取背包道具工具类型(<0表示非工具) |
| [`getItemNumByBackpackBar`](#getitemnumbybackpackbar) | `playerid, bartype, itemid` | 获取背包持有某个道具总数量，同时返回装有道具的背包格数组 |
| [`hasItemByBackpackBar`](#hasitembybackpackbar) | `playerid, bartype, itemid` | 检测背包是否持有某个道具 |
| [`moveGridItem`](#movegriditem) | `playerid, gridsrc, griddst, num` | 移动背包道具，默认全部转移 |
| [`PlayShortCutItemEffect`](#playshortcutitemeffect) | `playerid, itemid, effectid, scale` | 设置手持道具特效大小 |
| [`PlayShortCutIxEffect`](#playshortcutixeffect) | `playerid, effectid, scale` | 在手持道具上播放特效 |
| [`removeGridItem`](#removegriditem) | `playerid, gridid, num` | 移除背包格内一定数量道具，通过道具格移除，默认全部移除 |
| [`removeGridItemByItemID`](#removegriditembyitemid) | `playerid, itemid, num` | 移除背包内一定数量道具，通过道具ID移除，默认全部移除 |
| [`setGridItem`](#setgriditem) | `playerid, gridid, itemid, num, durability` | 设置背包格道具 |
| [`StopShortCutItemEffect`](#stopshortcutitemeffect) | `playerid, itemid, effectid` | 设置手持道具特效大小 |
| [`StopShortCutIxEffect`](#stopshortcutixeffect) | `playerid, effectid` | 停止手持道具上播放特效 |
| [`swapGridItem`](#swapgriditem) | `playerid, gridsrc, griddst` | 交换背包道具 |

## 方法详情

### `actCreateEquip`

`GameVM.Backpack:actCreateEquip(playerid, itemid)`

- **参数**：
  - `playerid`: `number` — 对象id(迷你号/实体id)
  - `itemid`: `number/string` — 道具ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：创建装备。*（来源：GameVMConfig 底层 SS 接口定义（`backpack.actCreateEquip`））*
- **实现**：源码中调用 `self.Mini.backpack.actCreateEquip`。
- **对应 UGC 接口**：`ServiceEnv.Backpack:ActCreateEquip` —— 见 [`Backpack`](../../ugc/modules/Backpack.md#actcreateequip)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Backpack:actCreateEquip(hostUin, 0)
```

### `actDestructEquip`

`GameVM.Backpack:actDestructEquip(playerid, equipid)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `equipid`: `number` — ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：销毁装备。*（来源：GameVMConfig 底层 SS 接口定义（`backpack.actDestructEquip`））*
- **实现**：源码中调用 `self.Mini.backpack.actDestructEquip`。
- **对应 UGC 接口**：`ServiceEnv.Backpack:ActDestructEquip` —— 见 [`Backpack`](../../ugc/modules/Backpack.md#actdestructequip)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Backpack:actDestructEquip(hostUin, 0)
```

### `actEquipOffByEquipID`

`GameVM.Backpack:actEquipOffByEquipID(playerid, equipid)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `equipid`: `number` — ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：玩家脱下装备栏中装备。*（来源：GameVMConfig 底层 SS 接口定义（`backpack.actEquipOffByEquipID`））*
- **实现**：源码中调用 `self.Mini.backpack.actEquipOffByEquipID`。
- **对应 UGC 接口**：`ServiceEnv.Backpack:ActEquipOffByEquipID` —— 见 [`Backpack`](../../ugc/modules/Backpack.md#actequipoffbyequipid)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Backpack:actEquipOffByEquipID(hostUin, 0)
```

### `actEquipUpByResID`

`GameVM.Backpack:actEquipUpByResID(playerid, itemid)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `itemid`: `number / string` — 道具类型
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：玩家穿上装备。*（来源：GameVMConfig 底层 SS 接口定义（`backpack.actEquipUpByResID`））*
- **实现**：源码中调用 `self.Mini.backpack.actEquipUpByResID`。
- **对应 UGC 接口**：`ServiceEnv.Backpack:ActEquipUpByResID` —— 见 [`Backpack`](../../ugc/modules/Backpack.md#actequipupbyresid)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Backpack:actEquipUpByResID(hostUin, 0)
```

### `addItem`

`GameVM.Backpack:addItem(playerid, itemid, num)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `itemid`: `number / string` — 道具类型
  - `num`: `number` — 道具数量
- **返回值**：`ErrorCode.OK, successNum:number:成功添加的数量`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：添加道具到背包。*（来源：GameVMConfig 底层 SS 接口定义（`backpack.addItem`））*
- **实现**：源码中调用 `self.Mini.backpack.addItem`。
- **对应 UGC 接口**：`ServiceEnv.Backpack:AddItem` —— 见 [`Backpack`](../../ugc/modules/Backpack.md#additem)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, successNum = GameVM.Backpack:addItem(hostUin, 0, 0)
print(ret, successNum)
```

### `calcSpaceNumForItem`

`GameVM.Backpack:calcSpaceNumForItem(playerid, itemid)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `itemid`: `number / string` — 道具类型
- **返回值**：`ErrorCode.OK, num:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：计算背包(包含背包栏、快捷栏)能存放的道具剩余总数量。*（来源：GameVMConfig 底层 SS 接口定义（`backpack.calcSpaceNumForItem`））*
- **实现**：源码中调用 `self.Mini.backpack.calcSpaceNumForItem`。
- **对应 UGC 接口**：`ServiceEnv.Backpack:CalcSpaceNumForItem` —— 见 [`Backpack`](../../ugc/modules/Backpack.md#calcspacenumforitem)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, num = GameVM.Backpack:calcSpaceNumForItem(hostUin, 0)
print(ret, num)
```

### `clearAllPack`

`GameVM.Backpack:clearAllPack(playerid)`

- **参数**：
  - `playerid`: `number` — 玩家ID
- **返回值**（参考 UGC 上层接口）：
  - `bool`: `boolean` — 是否成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：清空全部背包(包含背包栏、快捷栏、装备栏)。*（来源：GameVMConfig 底层 SS 接口定义（`backpack.clearAllPack`））*
- **实现**：源码中调用 `self.Mini.backpack.clearAllPack`。
- **对应 UGC 接口**：`ServiceEnv.Backpack:ClearAllPack` —— 见 [`Backpack`](../../ugc/modules/Backpack.md#clearallpack)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Backpack:clearAllPack(hostUin)
```

### `clearPack`

`GameVM.Backpack:clearPack(playerid, bartype)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `bartype`: `number` — 快捷栏枚举(BackpackType) BackpackType；取值见[枚举参考 · `BackpackType`](../../ugc/enums.md#cmpenv-backpacktype)（共 4 项，如 `BackpackType.Shortcut`）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：清空指定背包栏。*（来源：GameVMConfig 底层 SS 接口定义（`backpack.clearPack`））*
- **实现**：源码中调用 `self.Mini.backpack.clearPack`。
- **对应 UGC 接口**：`ServiceEnv.Backpack:ClearPack` —— 见 [`Backpack`](../../ugc/modules/Backpack.md#clearpack)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Backpack:clearPack(hostUin, 0)
```

### `discardItem`

`GameVM.Backpack:discardItem(playerid, gridid, num)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `gridid`: `number` — 格子ID
  - `num`: `number` — 道具数量
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：丢弃背包道具。*（来源：GameVMConfig 底层 SS 接口定义（`backpack.discardItem`））*
- **实现**：源码中调用 `self.Mini.backpack.discardItem`。
- **对应 UGC 接口**：`ServiceEnv.Backpack:DiscardItem` —— 见 [`Backpack`](../../ugc/modules/Backpack.md#discarditem)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Backpack:discardItem(hostUin, 0, 0)
```

### `enoughSpaceForItem`

`GameVM.Backpack:enoughSpaceForItem(playerid, itemid, num)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `itemid`: `number / string` — 道具类型
  - `num`: `number` — 道具数量(默认1)
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：背包(包含背包栏、快捷栏)是否有足够的空间存放一定数量的道具。*（来源：GameVMConfig 底层 SS 接口定义（`backpack.enoughSpaceForItem`））*
- **实现**：源码中调用 `self.Mini.backpack.enoughSpaceForItem`。
- **对应 UGC 接口**：`ServiceEnv.Backpack:EnoughSpaceForItem` —— 见 [`Backpack`](../../ugc/modules/Backpack.md#enoughspaceforitem)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Backpack:enoughSpaceForItem(hostUin, 0, 0)
```

### `getBackpackBarIDRange`

`GameVM.Backpack:getBackpackBarIDRange(bartype)`

- **参数**：
  - `bartype`: `number` — 类型/枚举；取值见[枚举参考 · `BackpackType`](../../ugc/enums.md#cmpenv-backpacktype)（共 4 项，如 `BackpackType.Shortcut`）
- **返回值**：`ErrorCode.OK, begid:number:道具格起始ID, endid:number:道具格末尾ID`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取道具背包栏ID范围(起始ID~结束ID)。*（来源：GameVMConfig 底层 SS 接口定义（`backpack.getBackpackBarIDRange`））*
- **实现**：源码中调用 `self.Mini.backpack.getBackpackBarIDRange`。
- **对应 UGC 接口**：`ServiceEnv.Backpack:GetBackpackBarIDRange` —— 见 [`Backpack`](../../ugc/modules/Backpack.md#getbackpackbaridrange)。

- **示例**：

```lua
local ret, begid, endid = GameVM.Backpack:getBackpackBarIDRange(0)
print(ret, begid, endid)
```

### `getBackpackBarItemList`

`GameVM.Backpack:getBackpackBarItemList(playerid, bartype)`

- **参数**：
  - `playerid`: `number` — 对象id(迷你号/实体id)
  - `bartype`: `number` — 类型/枚举；取值见[枚举参考 · `BackpackType`](../../ugc/enums.md#cmpenv-backpacktype)（共 4 项，如 `BackpackType.Shortcut`）
- **返回值**：`ErrorCode.OK, num:number:数量, arr:table:道具ID数组`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取道具背包栏已拥有道具，道具ID数组。*（来源：GameVMConfig 底层 SS 接口定义（`backpack.getBackpackBarItemList`））*
- **实现**：源码中调用 `self.Mini.backpack.getBackpackBarItemList`。
- **对应 UGC 接口**：`ServiceEnv.Backpack:GetBackpackBarItemList` —— 见 [`Backpack`](../../ugc/modules/Backpack.md#getbackpackbaritemlist)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, num, arr = GameVM.Backpack:getBackpackBarItemList(hostUin, 0)
print(ret, num, arr)
```

### `getBackpackBarSize`

`GameVM.Backpack:getBackpackBarSize(bartype)`

- **参数**：
  - `bartype`: `number` — 类型/枚举；取值见[枚举参考 · `BackpackType`](../../ugc/enums.md#cmpenv-backpacktype)（共 4 项，如 `BackpackType.Shortcut`）
- **返回值**：`ErrorCode.OK, size:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取道具背包栏大小。*（来源：GameVMConfig 底层 SS 接口定义（`backpack.getBackpackBarSize`））*
- **实现**：源码中调用 `self.Mini.backpack.getBackpackBarSize`。
- **对应 UGC 接口**：`ServiceEnv.Backpack:GetBackpackBarSize` —— 见 [`Backpack`](../../ugc/modules/Backpack.md#getbackpackbarsize)。

- **示例**：

```lua
local ret, size = GameVM.Backpack:getBackpackBarSize(0)
print(ret, size)
```

### `getBackpackBarValidList`

`GameVM.Backpack:getBackpackBarValidList(playerid, bartype)`

- **参数**：
  - `playerid`: `number` — 对象id(迷你号/实体id)
  - `bartype`: `number` — 类型/枚举；取值见[枚举参考 · `BackpackType`](../../ugc/enums.md#cmpenv-backpacktype)（共 4 项，如 `BackpackType.Shortcut`）
- **返回值**：`ErrorCode.OK, num:number:数量, array:table:背包格ID数组`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取道具背包栏有效格ID列表(道具已存在)，背包格ID数组。*（来源：GameVMConfig 底层 SS 接口定义（`backpack.getBackpackBarValidList`））*
- **实现**：源码中调用 `self.Mini.backpack.getBackpackBarValidList`。
- **对应 UGC 接口**：`ServiceEnv.Backpack:GetBackpackBarValidList` —— 见 [`Backpack`](../../ugc/modules/Backpack.md#getbackpackbarvalidlist)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, num, array = GameVM.Backpack:getBackpackBarValidList(hostUin, 0)
print(ret, num, array)
```

### `getGridDurability`

`GameVM.Backpack:getGridDurability(playerid, gridid)`

- **参数**：
  - `playerid`: `number` — 对象id(迷你号/实体id)
  - `gridid`: `number` — 格子ID
- **返回值**：`ErrorCode.OK, durcur:number, durmax:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取背包格道具耐久度和最大耐久度。*（来源：GameVMConfig 底层 SS 接口定义（`backpack.getGridDurability`））*
- **实现**：源码中调用 `self.Mini.backpack.getGridDurability`。
- **对应 UGC 接口**：`ServiceEnv.Backpack:GetGridDurability` —— 见 [`Backpack`](../../ugc/modules/Backpack.md#getgriddurability)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, durcur, durmax = GameVM.Backpack:getGridDurability(hostUin, 0)
print(ret, durcur, durmax)
```

### `getGridEnchantList`

`GameVM.Backpack:getGridEnchantList(playerid, gridid)`

- **参数**：
  - `playerid`: `number` — 对象id(迷你号/实体id)
  - `gridid`: `number` — 格子ID
- **返回值**：`ErrorCode.OK, num:number:数量, arr:table:附魔ID数组`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取背包格道具附魔，返回附魔id数组。*（来源：GameVMConfig 底层 SS 接口定义（`backpack.getGridEnchantList`））*
- **实现**：源码中调用 `self.Mini.backpack.getGridEnchantList`。
- **对应 UGC 接口**：`ServiceEnv.Backpack:GetGridEnchantList` —— 见 [`Backpack`](../../ugc/modules/Backpack.md#getgridenchantlist)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, num, arr = GameVM.Backpack:getGridEnchantList(hostUin, 0)
print(ret, num, arr)
```

### `getGridItemID`

`GameVM.Backpack:getGridItemID(playerid, gridid)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `gridid`: `number` — 格子ID (BackpackBeginIndex.Shortcut + 0 是快捷栏第一个格子) BackpackBeginIndex
- **返回值**：`ErrorCode.OK, itemid:number, num:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取背包格道具ID和数量。*（来源：GameVMConfig 底层 SS 接口定义（`backpack.getGridItemID`））*
- **实现**：源码中调用 `self.Mini.backpack.getGridItemID`。
- **对应 UGC 接口**：`ServiceEnv.Backpack:GetGridItemID` —— 见 [`Backpack`](../../ugc/modules/Backpack.md#getgriditemid)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, itemid, num = GameVM.Backpack:getGridItemID(hostUin, 0)
print(ret, itemid, num)
```

### `getGridItemName`

`GameVM.Backpack:getGridItemName(playerid, gridid)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `gridid`: `number` — 格子ID
- **返回值**：`ErrorCode.OK, name:string`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取背包格道具名称。*（来源：GameVMConfig 底层 SS 接口定义（`backpack.getGridItemName`））*
- **实现**：源码中调用 `self.Mini.backpack.getGridItemName`。
- **对应 UGC 接口**：`ServiceEnv.Backpack:GetGridItemName` —— 见 [`Backpack`](../../ugc/modules/Backpack.md#getgriditemname)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, name = GameVM.Backpack:getGridItemName(hostUin, 0)
print(ret, name)
```

### `getGridNum`

`GameVM.Backpack:getGridNum(playerid, gridid)`

- **参数**：
  - `playerid`: `number` — 对象id(迷你号/实体id)
  - `gridid`: `number` — 格子ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取背包某个格子的道具数量。*（来源：GameVMConfig 底层 SS 接口定义（`backpack.getGridNum`））*
- **实现**：源码中调用 `self.Mini.backpack.getGridNum`。
- **对应 UGC 接口**：`ServiceEnv.Backpack:GetGridNum` —— 见 [`Backpack`](../../ugc/modules/Backpack.md#getgridnum)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Backpack:getGridNum(hostUin, 0)
```

### `getGridStack`

`GameVM.Backpack:getGridStack(playerid, gridid)`

- **参数**：
  - `playerid`: `number` — 对象id(迷你号/实体id)
  - `gridid`: `number` — 格子ID
- **返回值**：`ErrorCode.OK, num:number, maxstack:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取背包格道具数量和最大堆叠数。*（来源：GameVMConfig 底层 SS 接口定义（`backpack.getGridStack`））*
- **实现**：源码中调用 `self.Mini.backpack.getGridStack`。
- **对应 UGC 接口**：`ServiceEnv.Backpack:GetGridStack` —— 见 [`Backpack`](../../ugc/modules/Backpack.md#getgridstack)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, num, maxstack = GameVM.Backpack:getGridStack(hostUin, 0)
print(ret, num, maxstack)
```

### `getGridToolType`

`GameVM.Backpack:getGridToolType(playerid, gridid)`

- **参数**：
  - `playerid`: `number` — 对象id(迷你号/实体id)
  - `gridid`: `number` — 格子ID
- **返回值**：`ErrorCode.OK, type:number:工具类型`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取背包道具工具类型(<0表示非工具)。*（来源：GameVMConfig 底层 SS 接口定义（`backpack.getGridToolType`））*
- **实现**：源码中调用 `self.Mini.backpack.getGridToolType`。
- **对应 UGC 接口**：`ServiceEnv.Backpack:GetGridToolType` —— 见 [`Backpack`](../../ugc/modules/Backpack.md#getgridtooltype)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, type = GameVM.Backpack:getGridToolType(hostUin, 0)
print(ret, type)
```

### `getItemNumByBackpackBar`

`GameVM.Backpack:getItemNumByBackpackBar(playerid, bartype, itemid)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `bartype`: `number` — 快捷栏枚举(BackpackType) BackpackType；取值见[枚举参考 · `BackpackType`](../../ugc/enums.md#cmpenv-backpacktype)（共 4 项，如 `BackpackType.Shortcut`）
  - `itemid`: `number / string` — 道具类型
- **返回值**：`ErrorCode.OK, num:number:道具总数量, arr:table:道具格ID数组`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取背包持有某个道具总数量，同时返回装有道具的背包格数组。*（来源：GameVMConfig 底层 SS 接口定义（`backpack.getItemNumByBackpackBar`））*
- **实现**：源码中调用 `self.Mini.backpack.getItemNumByBackpackBar`。
- **对应 UGC 接口**：`ServiceEnv.Backpack:GetItemNumByBackpackBar` —— 见 [`Backpack`](../../ugc/modules/Backpack.md#getitemnumbybackpackbar)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, num, arr = GameVM.Backpack:getItemNumByBackpackBar(hostUin, 0, 0)
print(ret, num, arr)
```

### `hasItemByBackpackBar`

`GameVM.Backpack:hasItemByBackpackBar(playerid, bartype, itemid)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `bartype`: `number` — 快捷栏枚举(BackpackType) BackpackType；取值见[枚举参考 · `BackpackType`](../../ugc/enums.md#cmpenv-backpacktype)（共 4 项，如 `BackpackType.Shortcut`）
  - `itemid`: `number / string` — 道具类型
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
  - 判断类接口：通常只返回 `ret`，`0` 表示条件成立，非 0 表示不成立/失败；UGC 上层接口会转成 boolean。
- **说明**：检测背包是否持有某个道具。*（来源：GameVMConfig 底层 SS 接口定义（`backpack.hasItemByBackpackBar`））*
- **实现**：源码中调用 `self.Mini.backpack.hasItemByBackpackBar`。
- **对应 UGC 接口**：`ServiceEnv.Backpack:HasItemByBackpackBar` —— 见 [`Backpack`](../../ugc/modules/Backpack.md#hasitembybackpackbar)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret = GameVM.Backpack:hasItemByBackpackBar(hostUin, 0, 0)
print(ret == ErrorCode.OK)
```

### `moveGridItem`

`GameVM.Backpack:moveGridItem(playerid, gridsrc, griddst, num)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `gridsrc`: `number` — 源格子ID
  - `griddst`: `number` — 目标格子ID
  - `num`: `number` — 道具数量(默认全部)
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：移动背包道具，默认全部转移。*（来源：GameVMConfig 底层 SS 接口定义（`backpack.moveGridItem`））*
- **实现**：源码中调用 `self.Mini.backpack.moveGridItem`。
- **对应 UGC 接口**：`ServiceEnv.Backpack:MoveGridItem` —— 见 [`Backpack`](../../ugc/modules/Backpack.md#movegriditem)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Backpack:moveGridItem(hostUin, 0, 0, 0)
```

### `PlayShortCutItemEffect`

`GameVM.Backpack:PlayShortCutItemEffect(playerid, itemid, effectid, scale)`

- **参数**：
  - `playerid`: `number` — 对象id(迷你号/实体id)
  - `itemid`: `number/string` — 道具ID
  - `effectid`: `number` — 特效ID
  - `scale`: `number` — 数值参数
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置手持道具特效大小。*（来源：GameVMConfig 底层 SS 接口定义（`backpack.PlayShortCutItemEffect`））*
- **实现**：源码中调用 `self.Mini.backpack.PlayShortCutItemEffect`。
- **对应 UGC 接口**：`ServiceEnv.Backpack:PlayShortCutItemEffect` —— 见 [`Backpack`](../../ugc/modules/Backpack.md#playshortcutitemeffect)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Backpack:PlayShortCutItemEffect(hostUin, 0, 0, 0)
```

### `PlayShortCutIxEffect`

`GameVM.Backpack:PlayShortCutIxEffect(playerid, effectid, scale)`

- **参数**：
  - `playerid`: `number` — 对象id(迷你号/实体id)
  - `effectid`: `number` — 特效ID
  - `scale`: `number` — 数值参数
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：在手持道具上播放特效。*（来源：GameVMConfig 底层 SS 接口定义（`backpack.PlayShortCutIxEffect`））*
- **实现**：源码中调用 `self.Mini.backpack.PlayShortCutIxEffect`。
- **对应 UGC 接口**：`ServiceEnv.Backpack:PlayShortCutIxEffect` —— 见 [`Backpack`](../../ugc/modules/Backpack.md#playshortcutixeffect)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Backpack:PlayShortCutIxEffect(hostUin, 0, 0)
```

### `removeGridItem`

`GameVM.Backpack:removeGridItem(playerid, gridid, num)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `gridid`: `number` — 格子ID
  - `num`: `number` — 道具数量(默认全部移除)
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：移除背包格内一定数量道具，通过道具格移除，默认全部移除。*（来源：GameVMConfig 底层 SS 接口定义（`backpack.removeGridItem`））*
- **实现**：源码中调用 `self.Mini.backpack.removeGridItem`。
- **对应 UGC 接口**：`ServiceEnv.Backpack:RemoveGridItem` —— 见 [`Backpack`](../../ugc/modules/Backpack.md#removegriditem)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Backpack:removeGridItem(hostUin, 0, 0)
```

### `removeGridItemByItemID`

`GameVM.Backpack:removeGridItemByItemID(playerid, itemid, num)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `itemid`: `number / string` — 道具类型
  - `num`: `number` — 道具数量
- **返回值**：`ErrorCode.OK, num:number:成功移除数量`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：移除背包内一定数量道具，通过道具ID移除，默认全部移除。*（来源：GameVMConfig 底层 SS 接口定义（`backpack.removeGridItemByItemID`））*
- **实现**：源码中调用 `self.Mini.backpack.removeGridItemByItemID`。
- **对应 UGC 接口**：`ServiceEnv.Backpack:RemoveGridItemByItemID` —— 见 [`Backpack`](../../ugc/modules/Backpack.md#removegriditembyitemid)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, num = GameVM.Backpack:removeGridItemByItemID(hostUin, 0, 0)
print(ret, num)
```

### `setGridItem`

`GameVM.Backpack:setGridItem(playerid, gridid, itemid, num, durability)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `gridid`: `number` — 格子ID
  - `itemid`: `number / string` — 道具类型
  - `num`: `number` — 道具数量(默认1)
  - `durability`: `number` — 耐久值(默认1)
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置背包格道具。*（来源：GameVMConfig 底层 SS 接口定义（`backpack.setGridItem`））*
- **实现**：源码中调用 `self.Mini.backpack.setGridItem`。
- **对应 UGC 接口**：`ServiceEnv.Backpack:SetGridItem` —— 见 [`Backpack`](../../ugc/modules/Backpack.md#setgriditem)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Backpack:setGridItem(hostUin, 0, 0, 0, 0)
```

### `StopShortCutItemEffect`

`GameVM.Backpack:StopShortCutItemEffect(playerid, itemid, effectid)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `itemid`: `number` — 道具类型
  - `effectid`: `number` — 特效 ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置手持道具特效大小。*（来源：GameVMConfig 底层 SS 接口定义（`backpack.StopShortCutItemEffect`））*
- **实现**：源码中调用 `self.Mini.backpack.StopShortCutItemEffect`。
- **对应 UGC 接口**：`ServiceEnv.Backpack:StopShortCutItemEffect` —— 见 [`Backpack`](../../ugc/modules/Backpack.md#stopshortcutitemeffect)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Backpack:StopShortCutItemEffect(hostUin, 0, 0)
```

### `StopShortCutIxEffect`

`GameVM.Backpack:StopShortCutIxEffect(playerid, effectid)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `effectid`: `number` — 特效 ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：停止手持道具上播放特效。*（来源：GameVMConfig 底层 SS 接口定义（`backpack.StopShortCutIxEffect`））*
- **实现**：源码中调用 `self.Mini.backpack.StopShortCutIxEffect`。
- **对应 UGC 接口**：`ServiceEnv.Backpack:StopShortCutIxEffect` —— 见 [`Backpack`](../../ugc/modules/Backpack.md#stopshortcutixeffect)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Backpack:StopShortCutIxEffect(hostUin, 0)
```

### `swapGridItem`

`GameVM.Backpack:swapGridItem(playerid, gridsrc, griddst)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `gridsrc`: `number` — 源格子ID
  - `griddst`: `number` — 目标格子ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：交换背包道具。*（来源：GameVMConfig 底层 SS 接口定义（`backpack.swapGridItem`））*
- **实现**：源码中调用 `self.Mini.backpack.swapGridItem`。
- **对应 UGC 接口**：`ServiceEnv.Backpack:SwapGridItem` —— 见 [`Backpack`](../../ugc/modules/Backpack.md#swapgriditem)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Backpack:swapGridItem(hostUin, 0, 0)
```

