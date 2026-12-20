# GameVM.MapMark — 地图标记

> realG 访问路径：`GameVM.MapMark`；源码：`luascript/ugc/logic/api/mapmark.lua`。

小地图标记、圆形/方形/线段/点标记。

- 官方 UGC 模块：无直接对应页面（或需通过其他模块间接实现）。

## 调用方式

```lua
local MapMark = GameVM.MapMark
-- 之后用 MapMark:方法名(参数) 调用
```

- 方法名以 lowCamelCase 为主（个别历史方法为 PascalCase），与 UGC 上层的 PascalCase 命名不同。
- `GameVM` 在触发/逻辑 VM 初始化后可用；若为 `nil`，说明当前运行环境尚未初始化触发器 VM。
- 也可用 `require("luascript.ugc.logic.api.<file>").new()` 创建独立实例，但一般直接使用 `GameVM.<Module>` 单例。

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`deleteShape`](#deleteshape) | `shapeid` | 删除一个形状 |
| [`newShape`](#newshape) | `type, isshow, r, g, b, a, shapeid` | 新增一个形状(线，矩形，圆形) |
| [`setShapeColor`](#setshapecolor) | `shapeid, r, g, b` | 设置形状颜色 |
| [`showShape`](#showshape) | `shapeid, showflag` | 设置形状显示or隐藏 |
| [`updateCircle`](#updatecircle) | `shapeid, cx, cz, r` | 更新形状(圆形)，传入圆心坐标和半径 |
| [`updateLine`](#updateline) | `shapeid, sx, sz, ex, ez` | 更新形状(线形)，传入起始坐标和末尾坐标 |
| [`updateRectangle`](#updaterectangle) | `shapeid, sx, sz, w, h` | 更新形状(矩形)，传入起始坐标和尺寸 |

## 方法详情

### `deleteShape`

`GameVM.MapMark:deleteShape(shapeid)`

- **参数**：
  - `shapeid`: `number` — ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：删除一个形状。*（来源：GameVMConfig 底层 SS 接口定义（`mapmark.deleteShape`））*
- **实现**：源码中调用 `self.Mini.mapmark.deleteShape`。

- **示例**：

```lua
GameVM.MapMark:deleteShape(0)
```

### `newShape`

`GameVM.MapMark:newShape(type, isshow, r, g, b, a, shapeid)`

- **参数**：
  - `type`: `number` — 类型/枚举
  - `isshow`: `boolean` — 参数（按实际语义填写）
  - `r`: `number` — 参数（按实际语义填写）
  - `g`: `number` — 参数（按实际语义填写）
  - `b`: `number` — 参数（按实际语义填写）
  - `a`: `any` — 参数（按实际语义填写）
  - `shapeid`: `number` — ID
- **返回值**：`ErrorCode.OK, shapeid:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：新增一个形状(线，矩形，圆形)。*（来源：GameVMConfig 底层 SS 接口定义（`mapmark.newShape`））*
- **实现**：源码中调用 `self.Mini.mapmark.newShape`。

- **示例**：

```lua
local ret, shapeid = GameVM.MapMark:newShape(0, true, 0, 0, true, 0, 0)
print(ret, shapeid)
```

### `setShapeColor`

`GameVM.MapMark:setShapeColor(shapeid, r, g, b)`

- **参数**：
  - `shapeid`: `number` — ID
  - `r`: `number` — 参数（按实际语义填写）
  - `g`: `number` — 参数（按实际语义填写）
  - `b`: `number` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置形状颜色。*（来源：GameVMConfig 底层 SS 接口定义（`mapmark.setShapeColor`））*
- **实现**：源码中调用 `self.Mini.mapmark.setShapeColor`。

- **示例**：

```lua
GameVM.MapMark:setShapeColor(0, 0, 0, true)
```

### `showShape`

`GameVM.MapMark:showShape(shapeid, showflag)`

- **参数**：
  - `shapeid`: `number` — ID
  - `showflag`: `boolean` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置形状显示or隐藏。*（来源：GameVMConfig 底层 SS 接口定义（`mapmark.showShape`））*
- **实现**：源码中调用 `self.Mini.mapmark.showShape`。

- **示例**：

```lua
GameVM.MapMark:showShape(0, true)
```

### `updateCircle`

`GameVM.MapMark:updateCircle(shapeid, cx, cz, r)`

- **参数**：
  - `shapeid`: `number` — ID
  - `cx`: `number` — 参数（按实际语义填写）
  - `cz`: `number` — 参数（按实际语义填写）
  - `r`: `number` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：更新形状(圆形)，传入圆心坐标和半径。*（来源：GameVMConfig 底层 SS 接口定义（`mapmark.updateCircle`））*
- **实现**：源码中调用 `self.Mini.mapmark.updateCircle`。

- **示例**：

```lua
GameVM.MapMark:updateCircle(0, 0, 0, 0)
```

### `updateLine`

`GameVM.MapMark:updateLine(shapeid, sx, sz, ex, ez)`

- **参数**：
  - `shapeid`: `number` — ID
  - `sx`: `number` — 参数（按实际语义填写）
  - `sz`: `number` — 参数（按实际语义填写）
  - `ex`: `number` — 参数（按实际语义填写）
  - `ez`: `number` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：更新形状(线形)，传入起始坐标和末尾坐标。*（来源：GameVMConfig 底层 SS 接口定义（`mapmark.updateLine`））*
- **实现**：源码中调用 `self.Mini.mapmark.updateLine`。

- **示例**：

```lua
GameVM.MapMark:updateLine(0, 0, 0, 0, 0)
```

### `updateRectangle`

`GameVM.MapMark:updateRectangle(shapeid, sx, sz, w, h)`

- **参数**：
  - `shapeid`: `number` — ID
  - `sx`: `number` — 参数（按实际语义填写）
  - `sz`: `number` — 参数（按实际语义填写）
  - `w`: `number` — 参数（按实际语义填写）
  - `h`: `number` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：更新形状(矩形)，传入起始坐标和尺寸。*（来源：GameVMConfig 底层 SS 接口定义（`mapmark.updateRectangle`））*
- **实现**：源码中调用 `self.Mini.mapmark.updateRectangle`。

- **示例**：

```lua
GameVM.MapMark:updateRectangle(0, 0, 0, 0, 0)
```

