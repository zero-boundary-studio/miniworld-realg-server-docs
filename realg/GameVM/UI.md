# GameVM.UI — 界面

> realG 访问路径：`GameVM.UI`；源码：`luascript/ugc/logic/api/ui.lua`。

内置界面/自定义界面的打开、关闭、控件操作。

- 官方 UGC 模块：`ServiceEnv.CustomUI` → [`ugc/modules/CustomUI.md`](../../ugc/modules/CustomUI.md)

## 调用方式

```lua
local UI = GameVM.UI
-- 之后用 UI:方法名(参数) 调用
```

- 方法名以 lowCamelCase 为主（个别历史方法为 PascalCase），与 UGC 上层的 PascalCase 命名不同。
- `GameVM` 在触发/逻辑 VM 初始化后可用；若为 `nil`，说明当前运行环境尚未初始化触发器 VM。
- 也可用 `require("luascript.ugc.logic.api.<file>").new()` 创建独立实例，但一般直接使用 `GameVM.<Module>` 单例。

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`block`](#block) | `key` | 方块 |
| [`hide`](#hide) | `name` | 关闭UI. |
| [`InitPrintData`](#initprintdata) | `—` | 初始化print数据缓存 |
| [`list`](#list) | `opt` | 列表 |
| [`load`](#load) | `path` | load |
| [`makedummy`](#makedummy) | `name` | makedummy |
| [`Print2Wnd`](#print2wnd) | `...` | 打印信息输出到窗口 |
| [`Print2WndWithTag`](#print2wndwithtag) | `tag, ...` | 打印信息输出到窗口, 带tag |
| [`reg`](#reg) | `name` | reg |
| [`setGBattleUI`](#setgbattleui) | `name, value` | 设置战斗总结UI |
| [`setMinimapRenderMode`](#setminimaprendermode) | `mode` | 设置小地图模式。1：45度旋转视角；2：全图俯视角 |
| [`setShapeCircle`](#setshapecircle) | `uiname, x, y, radius` | 地图标记形状设置，设置成圆 |
| [`setShapeLine`](#setshapeline) | `uiname, p1x, p1y, p2x, p2y` | 地图标记形状设置，设置成线条 |
| [`show`](#show) | `name` | 打开UI. |
| [`ShowScreenEffect`](#showscreeneffect) | `type, isloop, incspeed, bshow` | 显示屏幕效果 |
| [`world2RadarDist`](#world2radardist) | `length` | 世界长度转换到小地图 |
| [`world2RadarPos`](#world2radarpos) | `x, y` | 世界坐标转换到小地图 |
| [`xmllist`](#xmllist) | `—` | 加载的xml列表 load UI. |

## 方法详情

### `block`

`GameVM.UI:block(key)`

- **参数**：
  - `key`: `string` — 键名
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：方块。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.UI:block("test")
```

### `hide`

`GameVM.UI:hide(name)`

- **参数**：
  - `name`: `string` — 名称/字符串
- **返回值**：`nil`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：关闭UI.。*（来源：GameVMConfig 底层 SS 接口定义（`ui.hide`））*
- **实现**：源码中调用 `self.Mini.ui.hide`。

- **示例**：

```lua
GameVM.UI:hide("test")
```

### `InitPrintData`

`GameVM.UI:InitPrintData()`

- **参数**：无
- **返回值**：` ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：初始化print数据缓存。*（来源：GameVMConfig 底层 SS 接口定义（`ui.InitPrintData`））*
- **实现**：源码中调用 `self.Mini.ui.InitPrintData`。

- **示例**：

```lua
GameVM.UI:InitPrintData()
```

### `list`

`GameVM.UI:list(opt)`

- **参数**：
  - `opt`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`ErrorCode.OK, list`
- **说明**：列表。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.UI:list(0)
```

### `load`

`GameVM.UI:load(path)`

- **参数**：
  - `path`: `string` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：load。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.UI:load("test")
```

### `makedummy`

`GameVM.UI:makedummy(name)`

- **参数**：
  - `name`: `string` — 名称/字符串
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：makedummy。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.UI:makedummy("test")
```

### `Print2Wnd`

`GameVM.UI:Print2Wnd(...)`

- **参数**：
  - `...`: `any` — 额外的不定参数
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：打印信息输出到窗口。*（来源：GameVMConfig 底层 SS 接口定义（`ui.Print2Wnd`））*
- **实现**：源码中调用 `self.Mini.ui.Print2Wnd`。

- **示例**：

```lua
-- `...` 按需传入额外参数
GameVM.UI:Print2Wnd()
```

### `Print2WndWithTag`

`GameVM.UI:Print2WndWithTag(tag, ...)`

- **参数**：
  - `tag`: `any` — 参数（按实际语义填写）
  - `...`: `any` — 额外的不定参数
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：打印信息输出到窗口, 带tag。*（来源：GameVMConfig 底层 SS 接口定义（`ui.Print2WndWithTag`））*
- **实现**：源码中调用 `self.Mini.ui.Print2WndWithTag`。

- **示例**：

```lua
-- `...` 按需传入额外参数
GameVM.UI:Print2WndWithTag(0)
```

### `reg`

`GameVM.UI:reg(name)`

- **参数**：
  - `name`: `string` — 名称/字符串
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：reg。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.UI:reg("test")
```

### `setGBattleUI`

`GameVM.UI:setGBattleUI(name, value)`

- **参数**：
  - `name`: `string` — 名称/字符串
  - `value`: `string` — 数值
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置战斗总结UI。*（来源：GameVMConfig 底层 SS 接口定义（`ui.setGBattleUI`））*
- **实现**：源码中调用 `self.Mini.ui.setGBattleUI`。

- **示例**：

```lua
GameVM.UI:setGBattleUI("test", 0)
```

### `setMinimapRenderMode`

`GameVM.UI:setMinimapRenderMode(mode)`

- **参数**：
  - `mode`: `number` — 模式
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置小地图模式1：45度旋转视角；2：全图俯视角。*（来源：GameVMConfig 底层 SS 接口定义（`ui.setMinimapRenderMode`））*
- **实现**：源码中调用 `self.Mini.ui.setMinimapRenderMode`。

- **示例**：

```lua
GameVM.UI:setMinimapRenderMode(0)
```

### `setShapeCircle`

`GameVM.UI:setShapeCircle(uiname, x, y, radius)`

- **参数**：
  - `uiname`: `string` — 参数（按实际语义填写）
  - `x`: `number` — X 坐标
  - `y`: `number` — Y 坐标
  - `radius`: `number` — 半径
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：地图标记形状设置，设置成圆。*（来源：GameVMConfig 底层 SS 接口定义（`ui.setShapeCircle`））*
- **实现**：源码中调用 `self.Mini.ui.setShapeCircle`。

- **示例**：

```lua
GameVM.UI:setShapeCircle(0, 0, 64, 0)
```

### `setShapeLine`

`GameVM.UI:setShapeLine(uiname, p1x, p1y, p2x, p2y)`

- **参数**：
  - `uiname`: `string` — 参数（按实际语义填写）
  - `p1x`: `number` — 参数（按实际语义填写）
  - `p1y`: `number` — 参数（按实际语义填写）
  - `p2x`: `number` — 参数（按实际语义填写）
  - `p2y`: `number` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：地图标记形状设置，设置成线条。*（来源：GameVMConfig 底层 SS 接口定义（`ui.setShapeLine`））*
- **实现**：源码中调用 `self.Mini.ui.setShapeLine`。

- **示例**：

```lua
GameVM.UI:setShapeLine(0, 0, 0, 0, 0)
```

### `show`

`GameVM.UI:show(name)`

- **参数**：
  - `name`: `string` — 名称/字符串
- **返回值**：`nil`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：打开UI.。*（来源：GameVMConfig 底层 SS 接口定义（`ui.show`））*
- **实现**：源码中调用 `self.Mini.ui.show`。

- **示例**：

```lua
GameVM.UI:show("test")
```

### `ShowScreenEffect`

`GameVM.UI:ShowScreenEffect(type, isloop, incspeed, bshow)`

- **参数**：
  - `type`: `number` — 类型/枚举
  - `isloop`: `boolean` — 开关/是否(默认false)
  - `incspeed`: `number` — 递增速度（默认约 0.04）
  - `bshow`: `boolean` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：显示屏幕效果。*（来源：GameVMConfig 底层 SS 接口定义（`ui.ShowScreenEffect`））*
- **实现**：源码中调用 `self.Mini.ui.ShowScreenEffect`。
- **对应 UGC 接口**：`ServiceEnv.GameEffect:ShowScreenEffect` —— 见 [`GameEffect`](../../ugc/modules/GameEffect.md#showscreeneffect)。

- **示例**：

```lua
GameVM.UI:ShowScreenEffect(0, true, 0, 0)
```

### `world2RadarDist`

`GameVM.UI:world2RadarDist(length)`

- **参数**：
  - `length`: `number` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK, length:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：世界长度转换到小地图。*（来源：GameVMConfig 底层 SS 接口定义（`ui.world2RadarDist`））*
- **实现**：源码中调用 `self.Mini.ui.world2RadarDist`。

- **示例**：

```lua
local ret, length = GameVM.UI:world2RadarDist(0)
print(ret, length)
```

### `world2RadarPos`

`GameVM.UI:world2RadarPos(x, y)`

- **参数**：
  - `x`: `number` — X 坐标
  - `y`: `number` — Y 坐标
- **返回值**：`ErrorCode.OK, x:number, z:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：世界坐标转换到小地图。*（来源：GameVMConfig 底层 SS 接口定义（`ui.world2RadarPos`））*
- **实现**：源码中调用 `self.Mini.ui.world2RadarPos`。

- **示例**：

```lua
local ret, x, z = GameVM.UI:world2RadarPos(0, 64)
print(ret, x, z)
```

### `xmllist`

`GameVM.UI:xmllist()`

- **参数**：无
- **返回值**：`ErrorCode.OK, list`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：加载的xml列表 load UI.。*（来源：GameVMConfig 底层 SS 接口定义（`ui.xmllist`））*
- **实现**：源码中调用 `self.Mini.ui.xmllist`。

- **示例**：

```lua
local ret, list = GameVM.UI:xmllist()
print(ret, list)
```

