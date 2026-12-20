# GameVM.WorldContainer — 容器

> realG 访问路径：`GameVM.WorldContainer`；源码：`luascript/ugc/logic/api/worldcontainer.lua`。

箱子等世界容器的道具读写与容量。

- 官方 UGC 模块：`ServiceEnv.WorldContainer` → [`ugc/modules/WorldContainer.md`](../../ugc/modules/WorldContainer.md)

## 调用方式

```lua
local WorldContainer = GameVM.WorldContainer
-- 之后用 WorldContainer:方法名(参数) 调用
```

- 方法名以 lowCamelCase 为主（个别历史方法为 PascalCase），与 UGC 上层的 PascalCase 命名不同。
- `GameVM` 在触发/逻辑 VM 初始化后可用；若为 `nil`，说明当前运行环境尚未初始化触发器 VM。
- 也可用 `require("luascript.ugc.logic.api.<file>").new()` 创建独立实例，但一般直接使用 `GameVM.<Module>` 单例。

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`addFurnace`](#addfurnace) | `x, y, z, blockid` | 新增熔炉 |
| [`addItemToContainer`](#additemtocontainer) | `x, y, z, itemid, num` | 将一定数量道具添加到储物容器中 |
| [`addStorageBox`](#addstoragebox) | `x, y, z, blockid` | 新增仓库 |
| [`addStorageItem`](#addstorageitem) | `x, y, z, itemid, num` | 给储物箱添加一定数量道具 |
| [`checkFurnace`](#checkfurnace) | `x, y, z` | 检测是否是熔炉 |
| [`checkStorage`](#checkstorage) | `x, y, z` | 坚持是否是仓库 |
| [`checkStorageEmptyGrid`](#checkstorageemptygrid) | `x, y, z, itemid` | 检测仓库空余格子，传入道具ID则同时检测已存该道具的格子 |
| [`clearContainer`](#clearcontainer) | `x, y, z` | 清空指定位置的储物容器 |
| [`clearStorageBox`](#clearstoragebox) | `x, y, z` | 清空储物箱 |
| [`getFurnaceHeatPercent`](#getfurnaceheatpercent) | `x, y, z, lev` | 获取熔炉热度百分比 |
| [`getFurnaceMeltPercent`](#getfurnacemeltpercent) | `x, y, z` | 获取熔炉融化百分比 |
| [`getStorageItem`](#getstorageitem) | `x, y, z, offset` | 获取储物箱道具 |
| [`removeContainerItemByID`](#removecontaineritembyid) | `x, y, z, itemid, num` | 移除储物容器内一定数量道具 |
| [`removeFurnace`](#removefurnace) | `x, y, z` | 移除熔炉 |
| [`removeStorageBox`](#removestoragebox) | `x, y, z` | 移除仓库 |
| [`removeStorageItemByID`](#removestorageitembyid) | `x, y, z, itemid, num` | 移除储物箱内指定类型的道具 |
| [`removeStorageItemByIndex`](#removestorageitembyindex) | `x, y, z, offset, num` | 移除储物箱内指定格子的道具 |
| [`setStorageItem`](#setstorageitem) | `x, y, z, offset, itemid, num` | 设置仓库道具 |

## 方法详情

### `addFurnace`

`GameVM.WorldContainer:addFurnace(x, y, z, blockid)`

- **参数**：
  - `x`: `number` — 坐标分量
  - `y`: `number` — 坐标分量
  - `z`: `number` — 坐标分量
  - `blockid`: `number/string` — 方块类型ID或资源ID字符串
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：新增熔炉。*（来源：GameVMConfig 底层 SS 接口定义（`worldcontainer.addFurnace`））*
- **实现**：源码中调用 `self.Mini.worldcontainer.addFurnace`。
- **对应 UGC 接口**：`ServiceEnv.WorldContainer:AddFurnace` —— 见 [`WorldContainer`](../../ugc/modules/WorldContainer.md#addfurnace)。

- **示例**：

```lua
GameVM.WorldContainer:addFurnace(0, 64, 0, 0)
```

### `addItemToContainer`

`GameVM.WorldContainer:addItemToContainer(x, y, z, itemid, num)`

- **参数**：
  - `x`: `number` — 坐标x
  - `y`: `number` — 坐标y
  - `z`: `number` — 坐标z
  - `itemid`: `number / string` — 道具类型ID或资源ID
  - `num`: `number` — 数量
- **返回值**：`ErrorCode.OK, relNum:number:成功添加数量`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：将一定数量道具添加到储物容器中。*（来源：GameVMConfig 底层 SS 接口定义（`worldcontainer.addItemToContainer`））*
- **实现**：源码中调用 `self.Mini.worldcontainer.addItemToContainer`。
- **对应 UGC 接口**：`ServiceEnv.WorldContainer:AddItemToContainer` —— 见 [`WorldContainer`](../../ugc/modules/WorldContainer.md#additemtocontainer)。

- **示例**：

```lua
local ret, relNum = GameVM.WorldContainer:addItemToContainer(0, 64, 0, 0, 0)
print(ret, relNum)
```

### `addStorageBox`

`GameVM.WorldContainer:addStorageBox(x, y, z, blockid)`

- **参数**：
  - `x`: `number` — 坐标分量
  - `y`: `number` — 坐标分量
  - `z`: `number` — 坐标分量
  - `blockid`: `number/string` — 方块类型ID或资源ID字符串
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：新增仓库。*（来源：GameVMConfig 底层 SS 接口定义（`worldcontainer.addStorageBox`））*
- **实现**：源码中调用 `self.Mini.worldcontainer.addStorageBox`。
- **对应 UGC 接口**：`ServiceEnv.WorldContainer:AddStorageBox` —— 见 [`WorldContainer`](../../ugc/modules/WorldContainer.md#addstoragebox)。

- **示例**：

```lua
GameVM.WorldContainer:addStorageBox(0, 64, 0, 0)
```

### `addStorageItem`

`GameVM.WorldContainer:addStorageItem(x, y, z, itemid, num)`

- **参数**：
  - `x`: `number` — 坐标x
  - `y`: `number` — 坐标y
  - `z`: `number` — 坐标z
  - `itemid`: `number / string` — 道具类型ID或资源ID
  - `num`: `number` — 数量
- **返回值**：`ErrorCode.OK, relNum:number:成功添加数量`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：给储物箱添加一定数量道具。*（来源：GameVMConfig 底层 SS 接口定义（`worldcontainer.addStorageItem`））*
- **实现**：源码中调用 `self.Mini.worldcontainer.addStorageItem`。
- **对应 UGC 接口**：`ServiceEnv.WorldContainer:AddStorageItem` —— 见 [`WorldContainer`](../../ugc/modules/WorldContainer.md#addstorageitem)。

- **示例**：

```lua
local ret, relNum = GameVM.WorldContainer:addStorageItem(0, 64, 0, 0, 0)
print(ret, relNum)
```

### `checkFurnace`

`GameVM.WorldContainer:checkFurnace(x, y, z)`

- **参数**：
  - `x`: `number` — 坐标分量
  - `y`: `number` — 坐标分量
  - `z`: `number` — 坐标分量
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：检测是否是熔炉。*（来源：GameVMConfig 底层 SS 接口定义（`worldcontainer.checkFurnace`））*
- **实现**：源码中调用 `self.Mini.worldcontainer.checkFurnace`。
- **对应 UGC 接口**：`ServiceEnv.WorldContainer:CheckFurnace` —— 见 [`WorldContainer`](../../ugc/modules/WorldContainer.md#checkfurnace)。

- **示例**：

```lua
GameVM.WorldContainer:checkFurnace(0, 64, 0)
```

### `checkStorage`

`GameVM.WorldContainer:checkStorage(x, y, z)`

- **参数**：
  - `x`: `number` — 坐标x
  - `y`: `number` — 坐标y
  - `z`: `number` — 坐标z
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：坚持是否是仓库。*（来源：GameVMConfig 底层 SS 接口定义（`worldcontainer.checkStorage`））*
- **实现**：源码中调用 `self.Mini.worldcontainer.checkStorage`。
- **对应 UGC 接口**：`ServiceEnv.WorldContainer:CheckStorage` —— 见 [`WorldContainer`](../../ugc/modules/WorldContainer.md#checkstorage)。

- **示例**：

```lua
GameVM.WorldContainer:checkStorage(0, 64, 0)
```

### `checkStorageEmptyGrid`

`GameVM.WorldContainer:checkStorageEmptyGrid(x, y, z, itemid)`

- **参数**：
  - `x`: `number` — 坐标x
  - `y`: `number` — 坐标y
  - `z`: `number` — 坐标z
  - `itemid`: `number / string` — 道具类型ID或资源ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：检测仓库空余格子，传入道具ID则同时检测已存该道具的格子。*（来源：GameVMConfig 底层 SS 接口定义（`worldcontainer.checkStorageEmptyGrid`））*
- **实现**：源码中调用 `self.Mini.worldcontainer.checkStorageEmptyGrid`。
- **对应 UGC 接口**：`ServiceEnv.WorldContainer:CheckStorageEmptyGrid` —— 见 [`WorldContainer`](../../ugc/modules/WorldContainer.md#checkstorageemptygrid)。

- **示例**：

```lua
GameVM.WorldContainer:checkStorageEmptyGrid(0, 64, 0, 0)
```

### `clearContainer`

`GameVM.WorldContainer:clearContainer(x, y, z)`

- **参数**：
  - `x`: `number` — 坐标x
  - `y`: `number` — 坐标y
  - `z`: `number` — 坐标z
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：清空指定位置的储物容器。*（来源：GameVMConfig 底层 SS 接口定义（`worldcontainer.clearContainer`））*
- **实现**：源码中调用 `self.Mini.worldcontainer.clearContainer`。
- **对应 UGC 接口**：`ServiceEnv.WorldContainer:ClearContainer` —— 见 [`WorldContainer`](../../ugc/modules/WorldContainer.md#clearcontainer)。

- **示例**：

```lua
GameVM.WorldContainer:clearContainer(0, 64, 0)
```

### `clearStorageBox`

`GameVM.WorldContainer:clearStorageBox(x, y, z)`

- **参数**：
  - `x`: `number` — 坐标x
  - `y`: `number` — 坐标y
  - `z`: `number` — 坐标z
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：清空储物箱。*（来源：GameVMConfig 底层 SS 接口定义（`worldcontainer.clearStorageBox`））*
- **实现**：源码中调用 `self.Mini.worldcontainer.clearStorageBox`。
- **对应 UGC 接口**：`ServiceEnv.WorldContainer:ClearStorageBox` —— 见 [`WorldContainer`](../../ugc/modules/WorldContainer.md#clearstoragebox)。

- **示例**：

```lua
GameVM.WorldContainer:clearStorageBox(0, 64, 0)
```

### `getFurnaceHeatPercent`

`GameVM.WorldContainer:getFurnaceHeatPercent(x, y, z, lev)`

- **参数**：
  - `x`: `number` — 坐标分量
  - `y`: `number` — 坐标分量
  - `z`: `number` — 坐标分量
  - `lev`: `number` — 热度/送风档位（缺省 1）
- **返回值**：`ErrorCode.OK, val:number:百分比`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取熔炉热度百分比。*（来源：GameVMConfig 底层 SS 接口定义（`worldcontainer.getFurnaceHeatPercent`））*
- **实现**：源码中调用 `self.Mini.worldcontainer.getFurnaceHeatPercent`。
- **对应 UGC 接口**：`ServiceEnv.WorldContainer:GetFurnaceHeatPercent` —— 见 [`WorldContainer`](../../ugc/modules/WorldContainer.md#getfurnaceheatpercent)。

- **示例**：

```lua
local ret, val = GameVM.WorldContainer:getFurnaceHeatPercent(0, 64, 0, 0)
print(ret, val)
```

### `getFurnaceMeltPercent`

`GameVM.WorldContainer:getFurnaceMeltPercent(x, y, z)`

- **参数**：
  - `x`: `number` — 坐标分量
  - `y`: `number` — 坐标分量
  - `z`: `number` — 坐标分量
- **返回值**：`ErrorCode.OK, val:number:百分比`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取熔炉融化百分比。*（来源：GameVMConfig 底层 SS 接口定义（`worldcontainer.getFurnaceMeltPercent`））*
- **实现**：源码中调用 `self.Mini.worldcontainer.getFurnaceMeltPercent`。
- **对应 UGC 接口**：`ServiceEnv.WorldContainer:GetFurnaceMeltPercent` —— 见 [`WorldContainer`](../../ugc/modules/WorldContainer.md#getfurnacemeltpercent)。

- **示例**：

```lua
local ret, val = GameVM.WorldContainer:getFurnaceMeltPercent(0, 64, 0)
print(ret, val)
```

### `getStorageItem`

`GameVM.WorldContainer:getStorageItem(x, y, z, offset)`

- **参数**：
  - `x`: `number` — 坐标x
  - `y`: `number` — 坐标y
  - `z`: `number` — 坐标z
  - `offset`: `number` — 格子索引(从1开始)
- **返回值**：`ErrorCode.OK, itemid:number:道具ID, itemNum:number:道具数量`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取储物箱道具。*（来源：GameVMConfig 底层 SS 接口定义（`worldcontainer.getStorageItem`））*
- **实现**：源码中调用 `self.Mini.worldcontainer.getStorageItem`。
- **对应 UGC 接口**：`ServiceEnv.WorldContainer:GetStorageItem` —— 见 [`WorldContainer`](../../ugc/modules/WorldContainer.md#getstorageitem)。

- **示例**：

```lua
local ret, itemid, itemNum = GameVM.WorldContainer:getStorageItem(0, 64, 0, 0)
print(ret, itemid, itemNum)
```

### `removeContainerItemByID`

`GameVM.WorldContainer:removeContainerItemByID(x, y, z, itemid, num)`

- **参数**：
  - `x`: `number` — 坐标x
  - `y`: `number` — 坐标y
  - `z`: `number` — 坐标z
  - `itemid`: `number / string` — 道具类型ID或资源ID
  - `num`: `number` — 数量
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：移除储物容器内一定数量道具。*（来源：GameVMConfig 底层 SS 接口定义（`worldcontainer.removeContainerItemByID`））*
- **实现**：源码中调用 `self.Mini.worldcontainer.removeContainerItemByID`。
- **对应 UGC 接口**：`ServiceEnv.WorldContainer:RemoveContainerItemByID` —— 见 [`WorldContainer`](../../ugc/modules/WorldContainer.md#removecontaineritembyid)。

- **示例**：

```lua
GameVM.WorldContainer:removeContainerItemByID(0, 64, 0, 0, 0)
```

### `removeFurnace`

`GameVM.WorldContainer:removeFurnace(x, y, z)`

- **参数**：
  - `x`: `number` — 坐标分量
  - `y`: `number` — 坐标分量
  - `z`: `number` — 坐标分量
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：移除熔炉。*（来源：GameVMConfig 底层 SS 接口定义（`worldcontainer.removeFurnace`））*
- **实现**：源码中调用 `self.Mini.worldcontainer.removeFurnace`。
- **对应 UGC 接口**：`ServiceEnv.WorldContainer:RemoveFurnace` —— 见 [`WorldContainer`](../../ugc/modules/WorldContainer.md#removefurnace)。

- **示例**：

```lua
GameVM.WorldContainer:removeFurnace(0, 64, 0)
```

### `removeStorageBox`

`GameVM.WorldContainer:removeStorageBox(x, y, z)`

- **参数**：
  - `x`: `number` — 坐标分量
  - `y`: `number` — 坐标分量
  - `z`: `number` — 坐标分量
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：移除仓库。*（来源：GameVMConfig 底层 SS 接口定义（`worldcontainer.removeStorageBox`））*
- **实现**：源码中调用 `self.Mini.worldcontainer.removeStorageBox`。
- **对应 UGC 接口**：`ServiceEnv.WorldContainer:RemoveStorageBox` —— 见 [`WorldContainer`](../../ugc/modules/WorldContainer.md#removestoragebox)。

- **示例**：

```lua
GameVM.WorldContainer:removeStorageBox(0, 64, 0)
```

### `removeStorageItemByID`

`GameVM.WorldContainer:removeStorageItemByID(x, y, z, itemid, num)`

- **参数**：
  - `x`: `number` — 坐标x
  - `y`: `number` — 坐标y
  - `z`: `number` — 坐标z
  - `itemid`: `number / string` — 道具类型ID或资源ID
  - `num`: `number / nil` — 移除数量
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：移除储物箱内指定类型的道具。*（来源：GameVMConfig 底层 SS 接口定义（`worldcontainer.removeStorageItemByID`））*
- **实现**：源码中调用 `self.Mini.worldcontainer.removeStorageItemByID`。
- **对应 UGC 接口**：`ServiceEnv.WorldContainer:RemoveStorageItemByID` —— 见 [`WorldContainer`](../../ugc/modules/WorldContainer.md#removestorageitembyid)。

- **示例**：

```lua
GameVM.WorldContainer:removeStorageItemByID(0, 64, 0, 0, 0)
```

### `removeStorageItemByIndex`

`GameVM.WorldContainer:removeStorageItemByIndex(x, y, z, offset, num)`

- **参数**：
  - `x`: `number` — 坐标x
  - `y`: `number` — 坐标y
  - `z`: `number` — 坐标z
  - `offset`: `number` — 格子索引(从1开始)
  - `num`: `number / nil` — 移除数量
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：移除储物箱内指定格子的道具。*（来源：GameVMConfig 底层 SS 接口定义（`worldcontainer.removeStorageItemByIndex`））*
- **实现**：源码中调用 `self.Mini.worldcontainer.removeStorageItemByIndex`。
- **对应 UGC 接口**：`ServiceEnv.WorldContainer:RemoveStorageItemByIndex` —— 见 [`WorldContainer`](../../ugc/modules/WorldContainer.md#removestorageitembyindex)。

- **示例**：

```lua
GameVM.WorldContainer:removeStorageItemByIndex(0, 64, 0, 0, 0)
```

### `setStorageItem`

`GameVM.WorldContainer:setStorageItem(x, y, z, offset, itemid, num)`

- **参数**：
  - `x`: `number` — 坐标x
  - `y`: `number` — 坐标y
  - `z`: `number` — 坐标z
  - `offset`: `number` — 格子索引(从1开始)
  - `itemid`: `number / string` — 道具类型ID或资源ID
  - `num`: `number` — 数量
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置仓库道具。*（来源：GameVMConfig 底层 SS 接口定义（`worldcontainer.setStorageItem`））*
- **实现**：源码中调用 `self.Mini.worldcontainer.setStorageItem`。
- **对应 UGC 接口**：`ServiceEnv.WorldContainer:SetStorageItem` —— 见 [`WorldContainer`](../../ugc/modules/WorldContainer.md#setstorageitem)。

- **示例**：

```lua
GameVM.WorldContainer:setStorageItem(0, 64, 0, 0, 0, 0)
```

