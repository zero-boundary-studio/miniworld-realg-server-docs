# GameVM.Block — 方块

> realG 访问路径：`GameVM.Block`；源码：`luascript/ugc/logic/api/block.lua`。

方块读写、方块数据/状态、功能方块开关、方块事件监听。

- 官方 UGC 模块：`ServiceEnv.Block` → [`ugc/modules/Block.md`](../../ugc/modules/Block.md)

## 调用方式

```lua
local Block = GameVM.Block
-- 之后用 Block:方法名(参数) 调用
```

- 方法名以 lowCamelCase 为主（个别历史方法为 PascalCase），与 UGC 上层的 PascalCase 命名不同。
- `GameVM` 在触发/逻辑 VM 初始化后可用；若为 `nil`，说明当前运行环境尚未初始化触发器 VM。
- 也可用 `require("luascript.ugc.logic.api.<file>").new()` 创建独立实例，但一般直接使用 `GameVM.<Module>` 单例。

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`convertBlockDirToData`](#convertblockdirtodata) | `blockid, data, dir` | 通过方向获取方块的数据 |
| [`destroyBlock`](#destroyblock) | `x, y, z, dropitem` | 销毁方块 |
| [`getBlockData`](#getblockdata) | `x, y, z` | 获得blockdata |
| [`getBlockDataByDir`](#getblockdatabydir) | `blockid, dir` | 通过方向获取方块的数据 |
| [`GetBlockDefDesc`](#getblockdefdesc) | `blockid` | 获取方块描述 |
| [`GetBlockDefName`](#getblockdefname) | `blockid` | 获取方块名称 |
| [`GetBlockFacade`](#getblockfacade) | `blockid` | 获取方块Facade |
| [`getBlockID`](#getblockid) | `x, y, z` | 获取block对应id |
| [`getBlockPowerStatus`](#getblockpowerstatus) | `pos` | 获取方块的通电状态 |
| [`getBlockSettingAttState`](#getblocksettingattstate) | `blockid, attrtype` | 获取方块设置属性状态 |
| [`getBlockSwitchStatus`](#getblockswitchstatus) | `pos` | 获取功能方块的开关状态 |
| [`isAirBlock`](#isairblock) | `x, y, z` | 方块是否是空气 |
| [`isLiquidBlock`](#isliquidblock) | `x, y, z` | 方块是否是流体 |
| [`isSolidBlock`](#issolidblock) | `x, y, z` | 方块是否是实体 |
| [`listento`](#listento) | `eid, func` | listento |
| [`placeBlock`](#placeblock) | `blockid, x, y, z, face, color` | 放置方块 |
| [`PlayAct`](#playact) | `x, y, z, animid, playmode` | 播放动画 |
| [`randomBlockID`](#randomblockid) | `—` | 获取随机方块id |
| [`replaceBlock`](#replaceblock) | `blockid, x, y, z, face, color` | 替换方块 |
| [`ReplaceBluePrint`](#replaceblueprint) | `x, y, z, blueprint, angle, mirror, placeMode` | 放置蓝图 |
| [`setBlockAll`](#setblockall) | `x, y, z, blockid, data` | 设置blockalldata 更新+通知 |
| [`setBlockAllForNotify`](#setblockallfornotify) | `x, y, z, blockid` | 设置blockalldata 更新+通知 |
| [`setBlockAllForUpdate`](#setblockallforupdate) | `x, y, z, blockid` | 设置blockalldata 更新+通知 |
| [`setBlockSettingAttState`](#setblocksettingattstate) | `blockid, attrtype, switch` | 设置方块设置属性状态 |
| [`setBlockSwitchStatus`](#setblockswitchstatus) | `pos, isactive` | 设置功能方块的开关状态 |

## 方法详情

### `convertBlockDirToData`

`GameVM.Block:convertBlockDirToData(blockid, data, dir)`

- **参数**：
  - `blockid`: `number/string` — 方块类型ID
  - `data`: `number` — 基础 data 值（透传，部分方块需要）
  - `dir`: `number` — 方块朝向/角度；取值见[枚举参考 · `FaceDir`](../../ugc/enums.md#cmpenv-facedir)（共 7 项，如 `FaceDir.NegX`）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：通过方向获取方块的数据。*（来源：GameVMConfig 底层 SS 接口定义（`block.convertBlockDirToData`））*
- **实现**：源码中调用 `self.Mini.block.convertBlockDirToData`。
- **对应 UGC 接口**：`ServiceEnv.Block:ConvertBlockDirToData` —— 见 [`Block`](../../ugc/modules/Block.md#convertblockdirtodata)。

- **示例**：

```lua
GameVM.Block:convertBlockDirToData(0, {}, 0)
```

### `destroyBlock`

`GameVM.Block:destroyBlock(x, y, z, dropitem)`

- **参数**：
  - `x`: `number` — 位置X坐标
  - `y`: `number` — 位置Y坐标
  - `z`: `number` — 位置Z坐标
  - `dropitem`: `boolean` — 是否掉落物品(默认false)
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：销毁方块。*（来源：GameVMConfig 底层 SS 接口定义（`block.destroyBlock`））*
- **实现**：源码中调用 `self.Mini.block.destroyBlock`。
- **对应 UGC 接口**：`ServiceEnv.Block:DestroyBlock` —— 见 [`Block`](../../ugc/modules/Block.md#destroyblock)。

- **示例**：

```lua
GameVM.Block:destroyBlock(0, 64, 0, 0)
```

### `getBlockData`

`GameVM.Block:getBlockData(x, y, z)`

- **参数**：
  - `x`: `number` — 位置X坐标
  - `y`: `number` — 位置Y坐标
  - `z`: `number` — 位置Z坐标
- **返回值**：`ErrorCode.OK, data:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获得blockdata。*（来源：GameVMConfig 底层 SS 接口定义（`block.getBlockData`））*
- **实现**：源码中调用 `self.Mini.block.getBlockData`。
- **对应 UGC 接口**：`ServiceEnv.Block:GetBlockData` —— 见 [`Block`](../../ugc/modules/Block.md#getblockdata)。

- **示例**：

```lua
local ret, data = GameVM.Block:getBlockData(0, 64, 0)
print(ret, data)
```

### `getBlockDataByDir`

`GameVM.Block:getBlockDataByDir(blockid, dir)`

- **参数**：
  - `blockid`: `number/string` — 方块类型ID
  - `dir`: `number` — 方块朝向/角度；取值见[枚举参考 · `FaceDir`](../../ugc/enums.md#cmpenv-facedir)（共 7 项，如 `FaceDir.NegX`）
- **返回值**：`ErrorCode.OK, data:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：通过方向获取方块的数据。*（来源：GameVMConfig 底层 SS 接口定义（`block.getBlockDataByDir`））*
- **实现**：源码中调用 `self.Mini.block.getBlockDataByDir`。
- **对应 UGC 接口**：`ServiceEnv.Block:GetBlockDataByDir` —— 见 [`Block`](../../ugc/modules/Block.md#getblockdatabydir)。

- **示例**：

```lua
local ret, data = GameVM.Block:getBlockDataByDir(0, 0)
print(ret, data)
```

### `GetBlockDefDesc`

`GameVM.Block:GetBlockDefDesc(blockid)`

- **参数**：
  - `blockid`: `number / string` — 方块类型ID
- **返回值**：`ErrorCode.OK,str`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取方块描述。*（来源：GameVMConfig 底层 SS 接口定义（`block.GetBlockDefDesc`））*
- **实现**：源码中调用 `self.Mini.block.GetBlockDefDesc`。
- **对应 UGC 接口**：`ServiceEnv.Block:GetBlockDefDesc` —— 见 [`Block`](../../ugc/modules/Block.md#getblockdefdesc)。

- **示例**：

```lua
local ret, str = GameVM.Block:GetBlockDefDesc(0)
print(ret, str)
```

### `GetBlockDefName`

`GameVM.Block:GetBlockDefName(blockid)`

- **参数**：
  - `blockid`: `number / string` — 方块类型ID
- **返回值**：`ErrorCode.OK ,str`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取方块名称。*（来源：GameVMConfig 底层 SS 接口定义（`block.GetBlockDefName`））*
- **实现**：源码中调用 `self.Mini.block.GetBlockDefName`。
- **对应 UGC 接口**：`ServiceEnv.Block:GetBlockDefName` —— 见 [`Block`](../../ugc/modules/Block.md#getblockdefname)。

- **示例**：

```lua
local ret, str = GameVM.Block:GetBlockDefName(0)
print(ret, str)
```

### `GetBlockFacade`

`GameVM.Block:GetBlockFacade(blockid)`

- **参数**：
  - `blockid`: `number` — 方块 ID
- **返回值**（源码返回表达式）：`ErrorCode.OK, "block_" .. blockid`；`ErrorCode.FAILED`
- **说明**：获取方块Facade。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.Block:GetBlockFacade(0)
```

### `getBlockID`

`GameVM.Block:getBlockID(x, y, z)`

- **参数**：
  - `x`: `number` — 位置X坐标
  - `y`: `number` — 位置Y坐标
  - `z`: `number` — 位置Z坐标
- **返回值**：`ErrorCode.OK, id:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取block对应id。*（来源：GameVMConfig 底层 SS 接口定义（`block.getBlockID`））*
- **实现**：源码中调用 `self.Mini.block.getBlockID`。
- **对应 UGC 接口**：`ServiceEnv.Block:GetBlockID` —— 见 [`Block`](../../ugc/modules/Block.md#getblockid)。

- **示例**：

```lua
local ret, id = GameVM.Block:getBlockID(0, 64, 0)
print(ret, id)
```

### `getBlockPowerStatus`

`GameVM.Block:getBlockPowerStatus(pos)`

- **参数**：
  - `pos`: `table` — 位置（table）
- **返回值**：`ErrorCode.OK, isactive:boolean`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取方块的通电状态。*（来源：GameVMConfig 底层 SS 接口定义（`block.getBlockPowerStatus`））*
- **实现**：源码中调用 `self.Mini.block.getBlockPowerStatus`。
- **对应 UGC 接口**：`ServiceEnv.Block:GetBlockPowerStatus` —— 见 [`Block`](../../ugc/modules/Block.md#getblockpowerstatus)。

- **示例**：

```lua
local ret, isactive = GameVM.Block:getBlockPowerStatus({x = 0, y = 64, z = 0})
print(ret, isactive)
```

### `getBlockSettingAttState`

`GameVM.Block:getBlockSettingAttState(blockid, attrtype)`

- **参数**：
  - `blockid`: `number / string` — 方块类型ID
  - `attrtype`: `BLOCKATTR_ENABLE` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK, switch:boolean`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取方块设置属性状态。*（来源：GameVMConfig 底层 SS 接口定义（`block.getBlockSettingAttState`））*
- **实现**：源码中调用 `self.Mini.block.getBlockSettingAttState`。
- **对应 UGC 接口**：`ServiceEnv.Block:GetBlockSettingAttState` —— 见 [`Block`](../../ugc/modules/Block.md#getblocksettingattstate)。

- **示例**：

```lua
local ret, switch = GameVM.Block:getBlockSettingAttState(0, 0)
print(ret, switch)
```

### `getBlockSwitchStatus`

`GameVM.Block:getBlockSwitchStatus(pos)`

- **参数**：
  - `pos`: `table` — 位置（table）
- **返回值**：`ErrorCode.OK, isactive:boolean`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取功能方块的开关状态。*（来源：GameVMConfig 底层 SS 接口定义（`block.getBlockSwitchStatus`））*
- **实现**：源码中调用 `self.Mini.block.getBlockSwitchStatus`。
- **对应 UGC 接口**：`ServiceEnv.Block:GetBlockSwitchStatus` —— 见 [`Block`](../../ugc/modules/Block.md#getblockswitchstatus)。

- **示例**：

```lua
local ret, isactive = GameVM.Block:getBlockSwitchStatus({x = 0, y = 64, z = 0})
print(ret, isactive)
```

### `isAirBlock`

`GameVM.Block:isAirBlock(x, y, z)`

- **参数**：
  - `x`: `number` — 位置X坐标
  - `y`: `number` — 位置Y坐标
  - `z`: `number` — 位置Z坐标
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
  - 判断类接口：通常只返回 `ret`，`0` 表示条件成立，非 0 表示不成立/失败；UGC 上层接口会转成 boolean。
- **说明**：方块是否是空气。*（来源：GameVMConfig 底层 SS 接口定义（`block.isAirBlock`））*
- **实现**：源码中调用 `self.Mini.block.isAirBlock`。
- **对应 UGC 接口**：`ServiceEnv.Block:IsAirBlock` —— 见 [`Block`](../../ugc/modules/Block.md#isairblock)。

- **示例**：

```lua
local ret = GameVM.Block:isAirBlock(0, 64, 0)
print(ret == ErrorCode.OK)
```

### `isLiquidBlock`

`GameVM.Block:isLiquidBlock(x, y, z)`

- **参数**：
  - `x`: `number` — 位置X坐标
  - `y`: `number` — 位置Y坐标
  - `z`: `number` — 位置Z坐标
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
  - 判断类接口：通常只返回 `ret`，`0` 表示条件成立，非 0 表示不成立/失败；UGC 上层接口会转成 boolean。
- **说明**：方块是否是流体。*（来源：GameVMConfig 底层 SS 接口定义（`block.isLiquidBlock`））*
- **实现**：源码中调用 `self.Mini.block.isLiquidBlock`。
- **对应 UGC 接口**：`ServiceEnv.Block:IsLiquidBlock` —— 见 [`Block`](../../ugc/modules/Block.md#isliquidblock)。

- **示例**：

```lua
local ret = GameVM.Block:isLiquidBlock(0, 64, 0)
print(ret == ErrorCode.OK)
```

### `isSolidBlock`

`GameVM.Block:isSolidBlock(x, y, z)`

- **参数**：
  - `x`: `number` — 位置X坐标
  - `y`: `number` — 位置Y坐标
  - `z`: `number` — 位置Z坐标
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
  - 判断类接口：通常只返回 `ret`，`0` 表示条件成立，非 0 表示不成立/失败；UGC 上层接口会转成 boolean。
- **说明**：方块是否是实体。*（来源：GameVMConfig 底层 SS 接口定义（`block.isSolidBlock`））*
- **实现**：源码中调用 `self.Mini.block.isSolidBlock`。
- **对应 UGC 接口**：`ServiceEnv.Block:IsSolidBlock` —— 见 [`Block`](../../ugc/modules/Block.md#issolidblock)。

- **示例**：

```lua
local ret = GameVM.Block:isSolidBlock(0, 64, 0)
print(ret == ErrorCode.OK)
```

### `listento`

`GameVM.Block:listento(eid, func)`

- **参数**：
  - `eid`: `number` — ID
  - `func`: `function` — 回调函数
- **返回值**：`ret`（`ErrorCode`）—— 0 表示条件成立/成功，非 0 表示失败。
- **说明**：listento。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
local ret = GameVM.Block:listento(0, function(...) end)
print(ret == ErrorCode.OK)
```

### `placeBlock`

`GameVM.Block:placeBlock(blockid, x, y, z, face, color)`

- **参数**：
  - `blockid`: `number / string` — 方块类型ID
  - `x`: `number` — 位置X坐标
  - `y`: `number` — 位置Y坐标
  - `z`: `number` — 位置Z坐标
  - `face`: `number` — 朝向(默认0)；取值见[枚举参考 · `FaceDir`](../../ugc/enums.md#cmpenv-facedir)（共 7 项，如 `FaceDir.NegX`）
  - `color`: `number / string` — 十六进制颜色值(0XFFFFFF 颜色方块类型才生效，默认-1)
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：放置方块。*（来源：GameVMConfig 底层 SS 接口定义（`block.placeBlock`））*
- **实现**：源码中调用 `self.Mini.block.placeBlock`。
- **对应 UGC 接口**：`ServiceEnv.Block:PlaceBlock` —— 见 [`Block`](../../ugc/modules/Block.md#placeblock)。

- **示例**：

```lua
GameVM.Block:placeBlock(0, 0, 64, 0, 0, 0)
```

### `PlayAct`

`GameVM.Block:PlayAct(x, y, z, animid, playmode)`

- **参数**：
  - `x`: `number` — 坐标分量
  - `y`: `number` — 坐标分量
  - `z`: `number` — 坐标分量
  - `animid`: `number` — 动画ID
  - `playmode`: `number` — 模式；取值见[枚举参考 · `AnimMode`](../../ugc/enums.md#cmpenv-animmode)（共 4 项，如 `AnimMode.Loop`）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：播放动画。*（来源：GameVMConfig 底层 SS 接口定义（`block.PlayAct`））*
- **实现**：源码中调用 `self.Mini.block.PlayAct`。
- **对应 UGC 接口**：`ServiceEnv.Block:PlayAct` —— 见 [`Block`](../../ugc/modules/Block.md#playact)。

- **示例**：

```lua
GameVM.Block:PlayAct(0, 64, 0, 0, 0)
```

### `randomBlockID`

`GameVM.Block:randomBlockID()`

- **参数**：无
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取随机方块id。*（来源：GameVMConfig 底层 SS 接口定义（`block.randomBlockID`））*
- **实现**：源码中调用 `self.Mini.block.randomBlockID`。
- **对应 UGC 接口**：`ServiceEnv.Block:RandomBlockID` —— 见 [`Block`](../../ugc/modules/Block.md#randomblockid)。

- **示例**：

```lua
GameVM.Block:randomBlockID()
```

### `replaceBlock`

`GameVM.Block:replaceBlock(blockid, x, y, z, face, color)`

- **参数**：
  - `blockid`: `number / string` — 方块类型ID
  - `x`: `number` — 位置X坐标
  - `y`: `number` — 位置Y坐标
  - `z`: `number` — 位置Z坐标
  - `face`: `number` — 朝向(默认0)；取值见[枚举参考 · `FaceDir`](../../ugc/enums.md#cmpenv-facedir)（共 7 项，如 `FaceDir.NegX`）
  - `color`: `number / string` — 十六进制颜色值(0XFFFFFF 颜色方块类型才生效，默认-1)
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：替换方块。*（来源：GameVMConfig 底层 SS 接口定义（`block.replaceBlock`））*
- **实现**：源码中调用 `self.Mini.block.replaceBlock`。
- **对应 UGC 接口**：`ServiceEnv.Block:ReplaceBlock` —— 见 [`Block`](../../ugc/modules/Block.md#replaceblock)。

- **示例**：

```lua
GameVM.Block:replaceBlock(0, 0, 64, 0, 0, 0)
```

### `ReplaceBluePrint`

`GameVM.Block:ReplaceBluePrint(x, y, z, blueprint, angle, mirror, placeMode)`

- **参数**：
  - `x`: `number` — 位置X坐标
  - `y`: `number` — 位置Y坐标
  - `z`: `number` — 位置Z坐标
  - `blueprint`: `string` — 蓝图资源ID
  - `angle`: `number` — 旋转角度
  - `mirror`: `boolean` — 是否镜像
  - `placeMode`: `boolean` — 是否蓝图区域全部覆盖
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：放置蓝图。*（来源：GameVMConfig 底层 SS 接口定义（`block.ReplaceBluePrint`））*
- **实现**：源码中调用 `self.Mini.block.ReplaceBluePrint`。
- **对应 UGC 接口**：`ServiceEnv.Block:ReplaceBluePrint` —— 见 [`Block`](../../ugc/modules/Block.md#replaceblueprint)。

- **示例**：

```lua
GameVM.Block:ReplaceBluePrint(0, 64, 0, 0, 0, 0, 0)
```

### `setBlockAll`

`GameVM.Block:setBlockAll(x, y, z, blockid, data)`

- **参数**：
  - `x`: `number` — 坐标分量
  - `y`: `number` — 坐标分量
  - `z`: `number` — 坐标分量
  - `blockid`: `number/string` — 方块类型ID
  - `data`: `number` — 方块 data 值（默认 0）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置blockalldata 更新+通知。*（来源：GameVMConfig 底层 SS 接口定义（`block.setBlockAll`））*
- **实现**：源码中调用 `self.Mini.block.setBlockAll`。
- **对应 UGC 接口**：`ServiceEnv.Block:SetBlockAll` —— 见 [`Block`](../../ugc/modules/Block.md#setblockall)。

- **示例**：

```lua
GameVM.Block:setBlockAll(0, 64, 0, 0, {})
```

### `setBlockAllForNotify`

`GameVM.Block:setBlockAllForNotify(x, y, z, blockid)`

- **参数**：
  - `x`: `number` — X 坐标
  - `y`: `number` — Y 坐标
  - `z`: `number` — Z 坐标
  - `blockid`: `number` — 方块 ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置blockalldata 更新+通知。*（来源：GameVMConfig 底层 SS 接口定义（`block.setBlockAll`））*
- **实现**：源码中调用 `self.Mini.block.setBlockAll`。

- **示例**：

```lua
GameVM.Block:setBlockAllForNotify(0, 64, 0, 0)
```

### `setBlockAllForUpdate`

`GameVM.Block:setBlockAllForUpdate(x, y, z, blockid)`

- **参数**：
  - `x`: `number` — X 坐标
  - `y`: `number` — Y 坐标
  - `z`: `number` — Z 坐标
  - `blockid`: `number` — 方块 ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置blockalldata 更新+通知。*（来源：GameVMConfig 底层 SS 接口定义（`block.setBlockAll`））*
- **实现**：源码中调用 `self.Mini.block.setBlockAll`。

- **示例**：

```lua
GameVM.Block:setBlockAllForUpdate(0, 64, 0, 0)
```

### `setBlockSettingAttState`

`GameVM.Block:setBlockSettingAttState(blockid, attrtype, switch)`

- **参数**：
  - `blockid`: `number / string` — 方块类型ID
  - `attrtype`: `BLOCKATTR_ENABLE` — 参数（按实际语义填写）
  - `switch`: `boolean` — 是否开启
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置方块设置属性状态。*（来源：GameVMConfig 底层 SS 接口定义（`block.setBlockSettingAttState`））*
- **实现**：源码中调用 `self.Mini.block.setBlockSettingAttState`。
- **对应 UGC 接口**：`ServiceEnv.Block:SetBlockSettingAttState` —— 见 [`Block`](../../ugc/modules/Block.md#setblocksettingattstate)。

- **示例**：

```lua
GameVM.Block:setBlockSettingAttState(0, 0, 0)
```

### `setBlockSwitchStatus`

`GameVM.Block:setBlockSwitchStatus(pos, isactive)`

- **参数**：
  - `pos`: `table` — 位置（table）
  - `isactive`: `boolean` — 是否开启
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置功能方块的开关状态。*（来源：GameVMConfig 底层 SS 接口定义（`block.setBlockSwitchStatus`））*
- **实现**：源码中调用 `self.Mini.block.setBlockSwitchStatus`。
- **对应 UGC 接口**：`ServiceEnv.Block:SetBlockSwitchStatus` —— 见 [`Block`](../../ugc/modules/Block.md#setblockswitchstatus)。

- **示例**：

```lua
GameVM.Block:setBlockSwitchStatus({x = 0, y = 64, z = 0}, true)
```

