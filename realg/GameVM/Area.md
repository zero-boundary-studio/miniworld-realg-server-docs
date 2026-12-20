# GameVM.Area — 区域

> realG 访问路径：`GameVM.Area`；源码：`luascript/ugc/logic/api/area.lua`。

矩形/圆形/球形区域创建与区域内对象查询。

- 官方 UGC 模块：`ServiceEnv.Area` → [`ugc/modules/AreaService.md`](../../ugc/modules/AreaService.md)

## 调用方式

```lua
local Area = GameVM.Area
-- 之后用 Area:方法名(参数) 调用
```

- 方法名以 lowCamelCase 为主（个别历史方法为 PascalCase），与 UGC 上层的 PascalCase 命名不同。
- `GameVM` 在触发/逻辑 VM 初始化后可用；若为 `nil`，说明当前运行环境尚未初始化触发器 VM。
- 也可用 `require("luascript.ugc.logic.api.<file>").new()` 创建独立实例，但一般直接使用 `GameVM.<Module>` 单例。

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`blockInArea`](#blockinarea) | `areaid, blockid` | 检测区域内是否有某个方块 |
| [`blockInAreaRange`](#blockinarearange) | `blockid, posbeg, posend` | 区域范围内有方块 |
| [`clearAllBlock`](#clearallblock) | `areaid, blockid` | 清空区域内全部方块 |
| [`clearAllBlockAreaRange`](#clearallblockarearange) | `posbeg, posend, blockid` | 清空区域范围内方块 |
| [`cloneArea`](#clonearea) | `areaid, deststartpos` | 赋值区域内方块到另一个区域 |
| [`cloneAreaRange`](#clonearearange) | `posbeg, posend, deststartpos` | 克隆区域范围内方块 |
| [`createAreaRect`](#createarearect) | `pos, dim` | 创建矩形区域 |
| [`createAreaRectByRange`](#createarearectbyrange) | `posBeg, posEnd` | 创建矩形区域(通过范围) |
| [`createAreaRectForTemp`](#createarearectfortemp) | `posBeg, posEnd` | 创建临时区域 |
| [`destroyArea`](#destroyarea) | `areaid` | 销毁区域 |
| [`DestroyBlockAreaRange`](#destroyblockarearange) | `posbeg, posend, blockid` | 破坏区域范围方块 |
| [`expandArea`](#expandarea) | `areaid, x, y, z` | 扩大区域 |
| [`fillBlock`](#fillblock) | `areaid, blockid, face` | 用方块填充区域 |
| [`fillBlockAreaRange`](#fillblockarearange) | `posbeg, posend, blockid, face` | 用方块填充区域范围 |
| [`getAllCreaturesInAreaRange`](#getallcreaturesinarearange) | `posbeg, posend` | 获取指定位置范围内的所有生物对象ID列表 （来源：官方 Wiki） |
| [`getAllObjsInAreaRange`](#getallobjsinarearange) | `posbeg, posend, objtype` | 获取区域范围内全部对象 |
| [`getAllObjsInAreaRangeByObjTypes`](#getallobjsinarearangebyobjtypes) | `posbeg, posend, objtypes` | 获取区域范围内全部对象 |
| [`getAllPlayersInAreaRange`](#getallplayersinarearange) | `posbeg, posend` | 获取指定位置范围内的所有玩家对象ID列表 （来源：官方 Wiki） |
| [`getAreaByPos`](#getareabypos) | `pos` | 通过位置查找区域 |
| [`getAreaCenter`](#getareacenter) | `areaid` | 获取区域中间点 |
| [`getAreaCreatures`](#getareacreatures) | `areaid` | 获取区域中的所有生物 |
| [`getAreaPlayers`](#getareaplayers) | `areaid` | 获取区域中的所有玩家 |
| [`getAreaRectLength`](#getarearectlength) | `areaid` | 获取区域各边长 |
| [`getAreaRectRange`](#getarearectrange) | `areaid` | 获取区域范围 |
| [`getPosOffset`](#getposoffset) | `srcpos, dim` | 位置偏移 |
| [`getRandomPos`](#getrandompos) | `areaid` | 随机区域内位置 |
| [`objInArea`](#objinarea) | `areaid, objid` | 检测obj是否在区域内 |
| [`offsetArea`](#offsetarea) | `areaid, x, y, z` | 区域偏移 |
| [`posInArea`](#posinarea) | `pos, areaid` | 位置是否再区域内 |
| [`replaceAreaBlock`](#replaceareablock) | `areaid, srcblockid, destblockid, face` | 替换方块类型为新的方块类型 |
| [`replaceAreaRangeBlock`](#replacearearangeblock) | `posbeg, posend, srcblockid, destblockid, face, inair` | 替换区域范围方块 |

## 方法详情

### `blockInArea`

`GameVM.Area:blockInArea(areaid, blockid)`

- **参数**：
  - `areaid`: `number` — 区域ID
  - `blockid`: `number / string` — 方块类型ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：检测区域内是否有某个方块。*（来源：GameVMConfig 底层 SS 接口定义（`area.blockInArea`））*
- **实现**：源码中调用 `self.Mini.area.blockInArea`。
- **对应 UGC 接口**：`ServiceEnv.Area:BlockInArea` —— 见 [`AreaService`](../../ugc/modules/AreaService.md#blockinarea)。

- **示例**：

```lua
GameVM.Area:blockInArea(0, 0)
```

### `blockInAreaRange`

`GameVM.Area:blockInAreaRange(blockid, posbeg, posend)`

- **参数**：
  - `blockid`: `number/string` — 方块类型ID或资源ID字符串
  - `posbeg`: `table` — 范围起始坐标 {x=,y=,z=}
  - `posend`: `table` — 范围结束坐标 {x=,y=,z=}
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：区域范围内有方块。*（来源：GameVMConfig 底层 SS 接口定义（`area.blockInAreaRange`））*
- **实现**：源码中调用 `self.Mini.area.blockInAreaRange`。
- **对应 UGC 接口**：`ServiceEnv.Area:BlockInAreaRange` —— 见 [`AreaService`](../../ugc/modules/AreaService.md#blockinarearange)。

- **示例**：

```lua
GameVM.Area:blockInAreaRange(0, 0, 0)
```

### `clearAllBlock`

`GameVM.Area:clearAllBlock(areaid, blockid)`

- **参数**：
  - `areaid`: `number` — 区域唯一ID
  - `blockid`: `number / string` — 方块类型ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：清空区域内全部方块。*（来源：GameVMConfig 底层 SS 接口定义（`area.clearAllBlock`））*
- **实现**：源码中调用 `self.Mini.area.clearAllBlock`。
- **对应 UGC 接口**：`ServiceEnv.Area:ClearAllBlock` —— 见 [`AreaService`](../../ugc/modules/AreaService.md#clearallblock)。

- **示例**：

```lua
GameVM.Area:clearAllBlock(0, 0)
```

### `clearAllBlockAreaRange`

`GameVM.Area:clearAllBlockAreaRange(posbeg, posend, blockid)`

- **参数**：
  - `posbeg`: `table` — 起始位置
  - `posend`: `table` — 末点位置
  - `blockid`: `number / string` — 方块类型
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：清空区域范围内方块。*（来源：GameVMConfig 底层 SS 接口定义（`area.clearAllBlockAreaRange`））*
- **实现**：源码中调用 `self.Mini.area.clearAllBlockAreaRange`。
- **对应 UGC 接口**：`ServiceEnv.Area:ClearAllBlockAreaRange` —— 见 [`AreaService`](../../ugc/modules/AreaService.md#clearallblockarearange)。

- **示例**：

```lua
GameVM.Area:clearAllBlockAreaRange(0, 0, 0)
```

### `cloneArea`

`GameVM.Area:cloneArea(areaid, deststartpos)`

- **参数**：
  - `areaid`: `number` — 区域 ID
  - `deststartpos`: `table` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：赋值区域内方块到另一个区域。*（来源：GameVMConfig 底层 SS 接口定义（`area.cloneArea`））*
- **实现**：源码中调用 `self.Mini.area.cloneArea`。

- **示例**：

```lua
GameVM.Area:cloneArea(0, 0)
```

### `cloneAreaRange`

`GameVM.Area:cloneAreaRange(posbeg, posend, deststartpos)`

- **参数**：
  - `posbeg`: `table` — 起始位置
  - `posend`: `table` — 末点位置
  - `deststartpos`: `table` — 目标起始位置
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：克隆区域范围内方块。*（来源：GameVMConfig 底层 SS 接口定义（`area.cloneAreaRange`））*
- **实现**：源码中调用 `self.Mini.area.cloneAreaRange`。
- **对应 UGC 接口**：`ServiceEnv.Area:CloneAreaRange` —— 见 [`AreaService`](../../ugc/modules/AreaService.md#clonearearange)。

- **示例**：

```lua
GameVM.Area:cloneAreaRange(0, 0, 0)
```

### `createAreaRect`

`GameVM.Area:createAreaRect(pos, dim)`

- **参数**：
  - `pos`: `table` — 区域底部中心坐标 {x=,y=,z=}
  - `dim`: `table` — 区域尺寸 {x=,y=,z=}
- **返回值**：`ErrorCode.OK, areaid:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：创建矩形区域。*（来源：GameVMConfig 底层 SS 接口定义（`area.createAreaRect`））*
- **实现**：源码中调用 `self.Mini.area.createAreaRect`。
- **对应 UGC 接口**：`ServiceEnv.Area:CreateAreaRect` —— 见 [`AreaService`](../../ugc/modules/AreaService.md#createarearect)。

- **示例**：

```lua
local ret, areaid = GameVM.Area:createAreaRect({x = 0, y = 64, z = 0}, {})
print(ret, areaid)
```

### `createAreaRectByRange`

`GameVM.Area:createAreaRectByRange(posBeg, posEnd)`

- **参数**：
  - `posBeg`: `table` — 区域起始坐标
  - `posEnd`: `table` — 区域结束坐标
- **返回值**：`ErrorCode.OK, areaid:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：创建矩形区域(通过范围)。*（来源：GameVMConfig 底层 SS 接口定义（`area.createAreaRectByRange`））*
- **实现**：源码中调用 `self.Mini.area.createAreaRectByRange`。
- **对应 UGC 接口**：`ServiceEnv.Area:CreateAreaRectByRange` —— 见 [`AreaService`](../../ugc/modules/AreaService.md#createarearectbyrange)。

- **示例**：

```lua
local ret, areaid = GameVM.Area:createAreaRectByRange(0, 0)
print(ret, areaid)
```

### `createAreaRectForTemp`

`GameVM.Area:createAreaRectForTemp(posBeg, posEnd)`

- **参数**：
  - `posBeg`: `table` — 参数（按实际语义填写）
  - `posEnd`: `table` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK, areaid:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：创建临时区域。*（来源：GameVMConfig 底层 SS 接口定义（`area.createAreaRectForTemp`））*
- **实现**：源码中调用 `self.Mini.area.createAreaRectForTemp`。

- **示例**：

```lua
local ret, areaid = GameVM.Area:createAreaRectForTemp(0, 0)
print(ret, areaid)
```

### `destroyArea`

`GameVM.Area:destroyArea(areaid)`

- **参数**：
  - `areaid`: `number` — 区域ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：销毁区域。*（来源：GameVMConfig 底层 SS 接口定义（`area.destroyArea`））*
- **实现**：源码中调用 `self.Mini.area.destroyArea`。
- **对应 UGC 接口**：`ServiceEnv.Area:DestroyArea` —— 见 [`AreaService`](../../ugc/modules/AreaService.md#destroyarea)。

- **示例**：

```lua
GameVM.Area:destroyArea(0)
```

### `DestroyBlockAreaRange`

`GameVM.Area:DestroyBlockAreaRange(posbeg, posend, blockid)`

- **参数**：
  - `posbeg`: `table` — 范围起始坐标 {x=,y=,z=}
  - `posend`: `table` — 范围结束坐标 {x=,y=,z=}
  - `blockid`: `number/string` — 方块类型ID或资源ID字符串
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：破坏区域范围方块。*（来源：GameVMConfig 底层 SS 接口定义（`area.DestroyBlockAreaRange`））*
- **实现**：源码中调用 `self.Mini.area.DestroyBlockAreaRange`。
- **对应 UGC 接口**：`ServiceEnv.Area:DestroyBlockAreaRange` —— 见 [`AreaService`](../../ugc/modules/AreaService.md#destroyblockarearange)。

- **示例**：

```lua
GameVM.Area:DestroyBlockAreaRange(0, 0, 0)
```

### `expandArea`

`GameVM.Area:expandArea(areaid, x, y, z)`

- **参数**：
  - `areaid`: `number` — 区域ID
  - `x`: `number` — x 方向扩展量（单位格）
  - `y`: `number` — y 方向扩展量（单位格）
  - `z`: `number` — z 方向扩展量（单位格）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：扩大区域。*（来源：GameVMConfig 底层 SS 接口定义（`area.expandArea`））*
- **实现**：源码中调用 `self.Mini.area.expandArea`。
- **对应 UGC 接口**：`ServiceEnv.Area:ExpandArea` —— 见 [`AreaService`](../../ugc/modules/AreaService.md#expandarea)。

- **示例**：

```lua
GameVM.Area:expandArea(0, 0, 64, 0)
```

### `fillBlock`

`GameVM.Area:fillBlock(areaid, blockid, face)`

- **参数**：
  - `areaid`: `number` — 区域 ID
  - `blockid`: `number` — 方块 ID
  - `face`: `number` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：用方块填充区域。*（来源：GameVMConfig 底层 SS 接口定义（`area.fillBlock`））*
- **实现**：源码中调用 `self.Mini.area.fillBlock`。

- **示例**：

```lua
GameVM.Area:fillBlock(0, 0, 0)
```

### `fillBlockAreaRange`

`GameVM.Area:fillBlockAreaRange(posbeg, posend, blockid, face)`

- **参数**：
  - `posbeg`: `table` — 起始位置
  - `posend`: `table` — 末点位置
  - `blockid`: `number / string` — 方块类型
  - `face`: `number` — 朝向；取值见[枚举参考 · `FaceDir`](../../ugc/enums.md#cmpenv-facedir)（共 7 项，如 `FaceDir.NegX`）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：用方块填充区域范围。*（来源：GameVMConfig 底层 SS 接口定义（`area.fillBlockAreaRange`））*
- **实现**：源码中调用 `self.Mini.area.fillBlockAreaRange`。
- **对应 UGC 接口**：`ServiceEnv.Area:FillBlockAreaRange` —— 见 [`AreaService`](../../ugc/modules/AreaService.md#fillblockarearange)。

- **示例**：

```lua
GameVM.Area:fillBlockAreaRange(0, 0, 0, 0)
```

### `getAllCreaturesInAreaRange`

`GameVM.Area:getAllCreaturesInAreaRange(posbeg, posend)`

- **参数**：
  - `posbeg`: `table` — 起始位置
  - `posend`: `table` — 末点位置
- **返回值**（参考 UGC 上层接口）：
  - `objids`: `table` — 对象ID组
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：获取指定位置范围内的所有生物对象ID列表 （来源：官方 Wiki）。*（来源：UGC 官方接口 `AreaService.GetAllCreaturesInAreaRange` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.Area:GetAllCreaturesInAreaRange` —— 见 [`AreaService`](../../ugc/modules/AreaService.md#getallcreaturesinarearange)。

- **示例**：

```lua
local ret, objids = GameVM.Area:getAllCreaturesInAreaRange(0, 0)
print(ret, objids)
```

### `getAllObjsInAreaRange`

`GameVM.Area:getAllObjsInAreaRange(posbeg, posend, objtype)`

- **参数**：
  - `posbeg`: `table` — 起始位置
  - `posend`: `table` — 末点位置
  - `objtype`: `number` — 对象类型(ObjType) ObjType；取值见[枚举参考 · `ObjType`](../../ugc/enums.md#todev-objtype)（共 20 项，如 `ObjType.StatusEffect`）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取区域范围内全部对象。*（来源：GameVMConfig 底层 SS 接口定义（`area.getAllObjsInAreaRange`））*
- **实现**：源码中调用 `self.Mini.area.getAllObjsInAreaRange`。
- **对应 UGC 接口**：`ServiceEnv.Area:GetAllObjsInAreaRange` —— 见 [`AreaService`](../../ugc/modules/AreaService.md#getallobjsinarearange)。

- **示例**：

```lua
GameVM.Area:getAllObjsInAreaRange(0, 0, 0)
```

### `getAllObjsInAreaRangeByObjTypes`

`GameVM.Area:getAllObjsInAreaRangeByObjTypes(posbeg, posend, objtypes)`

- **参数**：
  - `posbeg`: `table` — 坐标表{x=,y=,z=}
  - `posend`: `table` — 坐标表{x=,y=,z=}
  - `objtypes`: `table` — 对象类型值数组（ObjType 列表）；取值见[枚举参考 · `ObjType`](../../ugc/enums.md#todev-objtype)（共 20 项，如 `ObjType.StatusEffect`）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取区域范围内全部对象。*（来源：GameVMConfig 底层 SS 接口定义（`area.getAllObjsInAreaRangByTypes`））*
- **实现**：源码中调用 `self.Mini.area.getAllObjsInAreaRangByTypes`。
- **对应 UGC 接口**：`ServiceEnv.Area:GetAllObjsInAreaRangeByObjTypes` —— 见 [`AreaService`](../../ugc/modules/AreaService.md#getallobjsinarearangebyobjtypes)。

- **示例**：

```lua
GameVM.Area:getAllObjsInAreaRangeByObjTypes(0, 0, 0)
```

### `getAllPlayersInAreaRange`

`GameVM.Area:getAllPlayersInAreaRange(posbeg, posend)`

- **参数**：
  - `posbeg`: `table` — 起始位置
  - `posend`: `table` — 末点位置
- **返回值**（参考 UGC 上层接口）：
  - `objids`: `table` — 对象ID组
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：获取指定位置范围内的所有玩家对象ID列表 （来源：官方 Wiki）。*（来源：UGC 官方接口 `AreaService.GetAllPlayersInAreaRange` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.Area:GetAllPlayersInAreaRange` —— 见 [`AreaService`](../../ugc/modules/AreaService.md#getallplayersinarearange)。

- **示例**：

```lua
local ret, objids = GameVM.Area:getAllPlayersInAreaRange(0, 0)
print(ret, objids)
```

### `getAreaByPos`

`GameVM.Area:getAreaByPos(pos)`

- **参数**：
  - `pos`: `table` — 坐标 {x=,y=,z=}
- **返回值**：`ErrorCode.OK, areaid:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：通过位置查找区域。*（来源：GameVMConfig 底层 SS 接口定义（`area.getAreaByPos`））*
- **实现**：源码中调用 `self.Mini.area.getAreaByPos`。
- **对应 UGC 接口**：`ServiceEnv.Area:GetAreaByPos` —— 见 [`AreaService`](../../ugc/modules/AreaService.md#getareabypos)。

- **示例**：

```lua
local ret, areaid = GameVM.Area:getAreaByPos({x = 0, y = 64, z = 0})
print(ret, areaid)
```

### `getAreaCenter`

`GameVM.Area:getAreaCenter(areaid)`

- **参数**：
  - `areaid`: `number` — 区域ID
- **返回值**：`ErrorCode.OK, pos:table:中心位置`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取区域中间点。*（来源：GameVMConfig 底层 SS 接口定义（`area.getAreaCenter`））*
- **实现**：源码中调用 `self.Mini.area.getAreaCenter`。
- **对应 UGC 接口**：`ServiceEnv.Area:GetAreaCenter` —— 见 [`AreaService`](../../ugc/modules/AreaService.md#getareacenter)。

- **示例**：

```lua
local ret, pos = GameVM.Area:getAreaCenter(0)
print(ret, pos)
```

### `getAreaCreatures`

`GameVM.Area:getAreaCreatures(areaid)`

- **参数**：
  - `areaid`: `number` — 区域唯一ID
- **返回值**：`ErrorCode.OK, creaturelist:table`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取区域中的所有生物。*（来源：GameVMConfig 底层 SS 接口定义（`area.getAreaCreatures`））*
- **实现**：源码中调用 `self.Mini.area.getAreaCreatures`。
- **对应 UGC 接口**：`ServiceEnv.Area:GetAreaCreatures` —— 见 [`AreaService`](../../ugc/modules/AreaService.md#getareacreatures)。

- **示例**：

```lua
local ret, creaturelist = GameVM.Area:getAreaCreatures(0)
print(ret, creaturelist)
```

### `getAreaPlayers`

`GameVM.Area:getAreaPlayers(areaid)`

- **参数**：
  - `areaid`: `number` — 区域唯一ID
- **返回值**：`ErrorCode.OK, playerlist:table`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取区域中的所有玩家。*（来源：GameVMConfig 底层 SS 接口定义（`area.getAreaPlayers`））*
- **实现**：源码中调用 `self.Mini.area.getAreaPlayers`。
- **对应 UGC 接口**：`ServiceEnv.Area:GetAreaPlayers` —— 见 [`AreaService`](../../ugc/modules/AreaService.md#getareaplayers)。

- **示例**：

```lua
local ret, playerlist = GameVM.Area:getAreaPlayers(0)
print(ret, playerlist)
```

### `getAreaRectLength`

`GameVM.Area:getAreaRectLength(areaid)`

- **参数**：
  - `areaid`: `number` — 区域ID
- **返回值**：`ErrorCode.OK, x,y,z:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取区域各边长。*（来源：GameVMConfig 底层 SS 接口定义（`area.getAreaRectLength`））*
- **实现**：源码中调用 `self.Mini.area.getAreaRectLength`。
- **对应 UGC 接口**：`ServiceEnv.Area:GetAreaRectLength` —— 见 [`AreaService`](../../ugc/modules/AreaService.md#getarearectlength)。

- **示例**：

```lua
local ret, x, y, z = GameVM.Area:getAreaRectLength(0)
print(ret, x, y, z)
```

### `getAreaRectRange`

`GameVM.Area:getAreaRectRange(areaid)`

- **参数**：
  - `areaid`: `number` — 区域ID
- **返回值**：`ErrorCode.OK, posBeg:table, posEnd:table`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取区域范围。*（来源：GameVMConfig 底层 SS 接口定义（`area.getAreaRectRange`））*
- **实现**：源码中调用 `self.Mini.area.getAreaRectRange`。
- **对应 UGC 接口**：`ServiceEnv.Area:GetAreaRectRange` —— 见 [`AreaService`](../../ugc/modules/AreaService.md#getarearectrange)。

- **示例**：

```lua
local ret, posBeg, posEnd = GameVM.Area:getAreaRectRange(0)
print(ret, posBeg, posEnd)
```

### `getPosOffset`

`GameVM.Area:getPosOffset(srcpos, dim)`

- **参数**：
  - `srcpos`: `table` — 起始坐标 {x=,y=,z=}
  - `dim`: `table` — 偏移量 {x=,y=,z=}
- **返回值**：`ErrorCode.OK, pos:table`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：位置偏移。*（来源：GameVMConfig 底层 SS 接口定义（`area.getPosOffset`））*
- **实现**：源码中调用 `self.Mini.area.getPosOffset`。
- **对应 UGC 接口**：`ServiceEnv.Area:GetPosOffset` —— 见 [`AreaService`](../../ugc/modules/AreaService.md#getposoffset)。

- **示例**：

```lua
local ret, pos = GameVM.Area:getPosOffset(0, {})
print(ret, pos)
```

### `getRandomPos`

`GameVM.Area:getRandomPos(areaid)`

- **参数**：
  - `areaid`: `number` — 区域ID
- **返回值**：`ErrorCode.OK, pos:table`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：随机区域内位置。*（来源：GameVMConfig 底层 SS 接口定义（`area.getRandomPos`））*
- **实现**：源码中调用 `self.Mini.area.getRandomPos`。
- **对应 UGC 接口**：`ServiceEnv.Area:GetRandomPos` —— 见 [`AreaService`](../../ugc/modules/AreaService.md#getrandompos)。

- **示例**：

```lua
local ret, pos = GameVM.Area:getRandomPos(0)
print(ret, pos)
```

### `objInArea`

`GameVM.Area:objInArea(areaid, objid)`

- **参数**：
  - `areaid`: `number` — 区域ID
  - `objid`: `number` — 对象ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：检测obj是否在区域内。*（来源：GameVMConfig 底层 SS 接口定义（`area.objInArea`））*
- **实现**：源码中调用 `self.Mini.area.objInArea`。
- **对应 UGC 接口**：`ServiceEnv.Area:ObjInArea` —— 见 [`AreaService`](../../ugc/modules/AreaService.md#objinarea)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Area:objInArea(0, hostUin)
```

### `offsetArea`

`GameVM.Area:offsetArea(areaid, x, y, z)`

- **参数**：
  - `areaid`: `number` — 区域ID
  - `x`: `number` — x 轴偏移量（单位格）
  - `y`: `number` — y 轴偏移量（单位格）
  - `z`: `number` — z 轴偏移量（单位格）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：区域偏移。*（来源：GameVMConfig 底层 SS 接口定义（`area.offsetArea`））*
- **实现**：源码中调用 `self.Mini.area.offsetArea`。
- **对应 UGC 接口**：`ServiceEnv.Area:OffsetArea` —— 见 [`AreaService`](../../ugc/modules/AreaService.md#offsetarea)。

- **示例**：

```lua
GameVM.Area:offsetArea(0, 0, 64, 0)
```

### `posInArea`

`GameVM.Area:posInArea(pos, areaid)`

- **参数**：
  - `pos`: `table` — 位置(x|y|z)
  - `areaid`: `number` — 区域唯一ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：位置是否再区域内。*（来源：GameVMConfig 底层 SS 接口定义（`area.posInArea`））*
- **实现**：源码中调用 `self.Mini.area.posInArea`。
- **对应 UGC 接口**：`ServiceEnv.Area:PosInArea` —— 见 [`AreaService`](../../ugc/modules/AreaService.md#posinarea)。

- **示例**：

```lua
GameVM.Area:posInArea({x = 0, y = 64, z = 0}, 0)
```

### `replaceAreaBlock`

`GameVM.Area:replaceAreaBlock(areaid, srcblockid, destblockid, face)`

- **参数**：
  - `areaid`: `number` — 区域唯一ID
  - `srcblockid`: `number / string` — 区域内的方块类型
  - `destblockid`: `number / string` — 替换的方块类型
  - `face`: `number` — 方块朝向；取值见[枚举参考 · `FaceDir`](../../ugc/enums.md#cmpenv-facedir)（共 7 项，如 `FaceDir.NegX`）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：替换方块类型为新的方块类型。*（来源：GameVMConfig 底层 SS 接口定义（`area.replaceAreaBlock`））*
- **实现**：源码中调用 `self.Mini.area.replaceAreaBlock`。
- **对应 UGC 接口**：`ServiceEnv.Area:ReplaceAreaBlock` —— 见 [`AreaService`](../../ugc/modules/AreaService.md#replaceareablock)。

- **示例**：

```lua
GameVM.Area:replaceAreaBlock(0, 0, 0, 0)
```

### `replaceAreaRangeBlock`

`GameVM.Area:replaceAreaRangeBlock(posbeg, posend, srcblockid, destblockid, face, inair)`

- **参数**：
  - `posbeg`: `table` — 起始位置
  - `posend`: `table` — 末点位置
  - `srcblockid`: `number / string` — 方块类型
  - `destblockid`: `number / string` — 目标方块类型
  - `face`: `number` — 朝向；取值见[枚举参考 · `FaceDir`](../../ugc/enums.md#cmpenv-facedir)（共 7 项，如 `FaceDir.NegX`）
  - `inair`: `boolean` — 是否包括空气方块
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：替换区域范围方块。*（来源：GameVMConfig 底层 SS 接口定义（`area.replaceAreaRangeBlock`））*
- **实现**：源码中调用 `self.Mini.area.replaceAreaRangeBlock`。
- **对应 UGC 接口**：`ServiceEnv.Area:ReplaceAreaRangeBlock` —— 见 [`AreaService`](../../ugc/modules/AreaService.md#replacearearangeblock)。

- **示例**：

```lua
GameVM.Area:replaceAreaRangeBlock(0, 0, 0, 0, 0, 0)
```

