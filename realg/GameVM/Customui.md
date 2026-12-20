# GameVM.Customui — 自定义UI

> realG 访问路径：`GameVM.Customui`；源码：`luascript/ugc/logic/api/customui.lua`。

自定义 UI 控件的创建、显示、位置/尺寸/动画与交互。

- 官方 UGC 模块：`ServiceEnv.CustomUI` → [`ugc/modules/CustomUI.md`](../../ugc/modules/CustomUI.md)

## 调用方式

```lua
local Customui = GameVM.Customui
-- 之后用 Customui:方法名(参数) 调用
```

- 方法名以 lowCamelCase 为主（个别历史方法为 PascalCase），与 UGC 上层的 PascalCase 命名不同。
- `GameVM` 在触发/逻辑 VM 初始化后可用；若为 `nil`，说明当前运行环境尚未初始化触发器 VM。
- 也可用 `require("luascript.ugc.logic.api.<file>").new()` 创建独立实例，但一般直接使用 `GameVM.<Module>` 单例。

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`ChangeParent`](#changeparent) | `playerid, uiid, elementid, parentElementid` | 修改元件的父元件（调整层级结构） （来源：官方 Wiki） |
| [`CloneElement`](#cloneelement) | `playerid, uiid, elementid` | 克隆指定元件，并返回克隆后的新元件ID （来源：官方 Wiki） |
| [`CreateElement`](#createelement) | `playerid, uiid, elementType` | 动态创建元件并返回新元件ID，创建元件的子节点用 A.B 操作。 （来源：官方 Wiki） |
| [`getAngle`](#getangle) | `playerid, uiid, elementid` | 获取角度 |
| [`getBlockIcon`](#getblockicon) | `blockid` | 根据方块类型ID/预制ID生成方块图标标识字符串 （来源：官方 Wiki） |
| [`getItemIcon`](#getitemicon) | `itemid` | 根据道具类型ID/预制ID获取道具图标 （来源：官方 Wiki） |
| [`getMonsterIcon`](#getmonstericon) | `actorid` | 根据生物类型ID/预制ID生成生物图标标识字符串 （来源：官方 Wiki） |
| [`getMonsterObjIcon`](#getmonsterobjicon) | `objid` | 获取怪物资源ID |
| [`getRoleIcon`](#getroleicon) | `playerid` | 获取角色类型图标iconID objid:number:玩家对象ID |
| [`getShuctIcon`](#getshucticon) | `playerid, ix` | 获取玩家快捷栏道具图标iconID objid:number:玩家ID ,ix:快捷栏索引（1~8） |
| [`getSize`](#getsize) | `playerid, uiid, elementid` | 获取数组的元素数量 （来源：官方 Wiki） |
| [`getStatusIcon`](#getstatusicon) | `buffid, bufflv` | 根据状态ID/预制ID获取状态图标标识字符串 （来源：官方 Wiki） |
| [`hideElement`](#hideelement) | `playerid, uiid, elementid, effectid, time` | 隐藏元件 |
| [`PlayElementAnim`](#playelementanim) | `playerid, uiid, elementid, animid, time, mode` | 播放元件动画（动效/缓动/延迟等参数按配置生效） （来源：官方 Wiki） |
| [`rotateElement`](#rotateelement) | `playerid, uiid, elementid, rotate` | 旋转元件 |
| [`setAlpha`](#setalpha) | `playerid, uiid, elementid, alpha` | 设置透明度 |
| [`setColor`](#setcolor) | `playerid, uiid, elementid, color` | 设置文本元件颜色 |
| [`setFontSize`](#setfontsize) | `playerid, uiid, elementid, size` | 设置文本元件字体大小 |
| [`SetLoaderModel`](#setloadermodel) | `playerid, uiid, elementid, modleName` | 设置装载器元件显示的模型（支持按约定格式解析模型来源） （来源：官方 Wiki） |
| [`SetLoaderModelAct`](#setloadermodelact) | `playerid, uiid, elementid, animid, playmode` | 设置装载器元件模型播放的动画 （来源：官方 Wiki） |
| [`SetLoaderModelDir`](#setloadermodeldir) | `playerid, uiid, elementid, yaw` | 设置装载器元件模型的水平旋转角度 （来源：官方 Wiki） |
| [`SetLoaderModelScale`](#setloadermodelscale) | `playerid, uiid, elementid, modlescale` | 设置装载器元件模型缩放大小 （来源：官方 Wiki） |
| [`setPosition`](#setposition) | `playerid, uiid, elementid, x, y` | 设置位置 |
| [`SetProgressBarResId`](#setprogressbarresid) | `playerid, uiid, elementid, itype, url` | 设置进度条元件的纹理资源（背景/进度等，按类型枚举生效） （来源：官方 Wiki） |
| [`SetProgressBarValue`](#setprogressbarvalue) | `playerid, uiid, elementid, itype, value` | 设置进度条元件的数值（最小/最大/当前等，按类型枚举生效） （来源：官方 Wiki） |
| [`SetRelationPosition`](#setrelationposition) | `playerid, uiid, elementid, v, xOffset, xUnits, h, yOffset, yUnits` | 设置元件相对锚点/单位的偏移位置 （来源：官方 Wiki） |
| [`SetRelationSize`](#setrelationsize) | `playerid, uiid, elementid, width, widthUnits, height, heightUnits` | 设置元件相对单位的宽高大小 （来源：官方 Wiki） |
| [`setSize`](#setsize) | `playerid, uiid, elementid, width, height` | 设置元件大小 |
| [`SetSliderBarImg`](#setsliderbarimg) | `playerid, uiid, elementid, url` | 设置滑动条/滑动列表滑块的图案资源 （来源：官方 Wiki） |
| [`SetSliderDir`](#setsliderdir) | `playerid, uiid, elementid, dir` | 设置滑动列表的滑动方向限制 （来源：官方 Wiki） |
| [`SetSpineAnimID`](#setspineanimid) | `playerid, uiid, elementid, animid, animindex, playmode` | 设置动画元件的动画ID/序列/播放模式 （来源：官方 Wiki） |
| [`setState`](#setstate) | `playerid, uiid, pageIndex, effectid, time` | 设置状态 |
| [`setText`](#settext) | `playerid, uiid, elementid, text, animid, time, mode` | 设置文本元件内容 |
| [`setTexture`](#settexture) | `playerid, uiid, elementid, url` | 设置文本元件图案纹理 |
| [`showElement`](#showelement) | `playerid, uiid, elementid, effectid, time` | 显示元件 |
| [`SmoothIncreaseProgress`](#smoothincreaseprogress) | `playerid, uiid, elementid, time, ptype, value` | 让进度条文本在指定时间内按类型平滑变化（增加/减少/变化至） （来源：官方 Wiki） |
| [`SmoothMoveBy`](#smoothmoveby) | `playerid, uiid, elementid, time, x, y` | 让元件在指定时间内按相对距离平滑移动 （来源：官方 Wiki） |
| [`SmoothMoveTo`](#smoothmoveto) | `playerid, uiid, elementid, time, x, y` | 让元件在指定时间内平滑移动到绝对坐标位置 （来源：官方 Wiki） |
| [`SmoothRotateBy`](#smoothrotateby) | `playerid, uiid, elementid, time, angle` | 让元件在指定时间内按相对角度平滑旋转 （来源：官方 Wiki） |
| [`SmoothRotateTo`](#smoothrotateto) | `playerid, uiid, elementid, time, angle` | 让元件在指定时间内平滑旋转到指定角度 （来源：官方 Wiki） |
| [`SmoothScaleBy`](#smoothscaleby) | `playerid, uiid, elementid, time, w, h` | 让元件在指定时间内按相对增量平滑改变宽度和高度 （来源：官方 Wiki） |
| [`SmoothScaleTo`](#smoothscaleto) | `playerid, uiid, elementid, time, w, h` | 让元件在指定时间内平滑改变到指定宽度和高度 （来源：官方 Wiki） |
| [`StopAnim`](#stopanim) | `playerid, uiid, elementid` | 停止元件动画（可停止全部动效或指定元件动效） （来源：官方 Wiki） |
| [`TurnSliderToPos`](#turnslidertopos) | `playerid, uiid, elementid, x, y` | 让滑动列表跳转到指定坐标位置 （来源：官方 Wiki） |

## 方法详情

### `ChangeParent`

`GameVM.Customui:ChangeParent(playerid, uiid, elementid, parentElementid)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `uiid`: `string` — 界面ID
  - `elementid`: `string` — 元件ID
  - `parentElementid`: `string` — 父元件ID
- **返回值**（参考 UGC 上层接口）：
  - `bool`: `boolean` — 是否设置成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：修改元件的父元件（调整层级结构） （来源：官方 Wiki）。*（来源：UGC 官方接口 `CustomUI.ChangeParent` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.Customui.ChangeParent`。
- **对应 UGC 接口**：`ServiceEnv.CustomUI:ChangeParent` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#changeparent)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, bool = GameVM.Customui:ChangeParent(hostUin, 0, 0, 0)
print(ret, bool)
```

### `CloneElement`

`GameVM.Customui:CloneElement(playerid, uiid, elementid)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `uiid`: `string` — 界面ID
  - `elementid`: `string` — 被克隆元件ID
- **返回值**（参考 UGC 上层接口）：
  - `elementid`: `string` — 克隆元件ID；失败返回nil/false
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：克隆指定元件，并返回克隆后的新元件ID （来源：官方 Wiki）。*（来源：UGC 官方接口 `CustomUI.CloneElement` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.Customui.CloneElement`。
- **对应 UGC 接口**：`ServiceEnv.CustomUI:CloneElement` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#cloneelement)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, elementid = GameVM.Customui:CloneElement(hostUin, 0, 0)
print(ret, elementid)
```

### `CreateElement`

`GameVM.Customui:CreateElement(playerid, uiid, elementType)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `uiid`: `string` — 界面ID
  - `elementType`: `number` — 元件类型枚举(ElementType) ElementType；取值见[枚举参考 · `ElementType`](../../ugc/enums.md#cmpenv-elementtype)（共 6 项，如 `ElementType.Texture`）
- **返回值**（参考 UGC 上层接口）：
  - `elementid`: `string` — 新建元件ID；失败返回nil/false
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：动态创建元件并返回新元件ID，创建元件的子节点用 A.B 操作 （来源：官方 Wiki）。*（来源：UGC 官方接口 `CustomUI.CreateElement` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.Customui.CreateElement`。
- **对应 UGC 接口**：`ServiceEnv.CustomUI:CreateElement` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#createelement)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, elementid = GameVM.Customui:CreateElement(hostUin, 0, 0)
print(ret, elementid)
```

### `getAngle`

`GameVM.Customui:getAngle(playerid, uiid, elementid)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `uiid`: `number` — ID
  - `elementid`: `number` — ID
- **返回值**（源码返回表达式）：`self.Mini.Customui.getAngle(playerid, uiid, elementid)`
- **说明**：获取角度。*（来源：由方法名与源码调用推断）*
- **实现**：源码中调用 `self.Mini.Customui.getAngle`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Customui:getAngle(hostUin, 0, 0)
```

### `getBlockIcon`

`GameVM.Customui:getBlockIcon(blockid)`

- **参数**：
  - `blockid`: `number / string` — 方块类型ID/预制ID
- **返回值**（参考 UGC 上层接口）：
  - `icon`: `string` — 方块图标标识；无效返回""
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：根据方块类型ID/预制ID生成方块图标标识字符串 （来源：官方 Wiki）。*（来源：UGC 官方接口 `CustomUI.GetBlockIcon` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.CustomUI:GetBlockIcon` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#getblockicon)。

- **示例**：

```lua
local ret, icon = GameVM.Customui:getBlockIcon(0)
print(ret, icon)
```

### `getItemIcon`

`GameVM.Customui:getItemIcon(itemid)`

- **参数**：
  - `itemid`: `number / string` — 道具类型ID/预制ID
- **返回值**（参考 UGC 上层接口）：
  - `icon`: `string` — 道具图标标识；失败返回""
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：根据道具类型ID/预制ID获取道具图标 （来源：官方 Wiki）。*（来源：UGC 官方接口 `CustomUI.GetItemIcon` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.CustomUI:GetItemIcon` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#getitemicon)。

- **示例**：

```lua
local ret, icon = GameVM.Customui:getItemIcon(0)
print(ret, icon)
```

### `getMonsterIcon`

`GameVM.Customui:getMonsterIcon(actorid)`

- **参数**：
  - `actorid`: `number / string` — 生物类型ID/预制ID
- **返回值**（参考 UGC 上层接口）：
  - `icon`: `string` — 生物图标标识；无效返回""
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：根据生物类型ID/预制ID生成生物图标标识字符串 （来源：官方 Wiki）。*（来源：UGC 官方接口 `CustomUI.GetMonsterIcon` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.CustomUI:GetMonsterIcon` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#getmonstericon)。

- **示例**：

```lua
local ret, icon = GameVM.Customui:getMonsterIcon(0)
print(ret, icon)
```

### `getMonsterObjIcon`

`GameVM.Customui:getMonsterObjIcon(objid)`

- **参数**：
  - `objid`: `number` — 对象ID
- **返回值**：`ErrorCode.OK, actorid:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取怪物资源ID。*（来源：GameVMConfig 底层 SS 接口定义（`Creature:getActorID`））*
- **实现**：源码中调用 `GameVM.Creature:getActorID`。
- **对应 UGC 接口**：`ServiceEnv.CustomUI:GetMonsterObjIcon` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#getmonsterobjicon)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, actorid = GameVM.Customui:getMonsterObjIcon(hostUin)
print(ret, actorid)
```

### `getRoleIcon`

`GameVM.Customui:getRoleIcon(playerid)`

- **参数**：
  - `playerid`: `number` — 玩家ID
- **返回值**：` ErrorCode.OK ,iconid:number:角色图标ID`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取角色类型图标iconID objid:number:玩家对象ID。*（来源：GameVMConfig 底层 SS 接口定义（`Customui.getRoleIcon`））*
- **实现**：源码中调用 `self.Mini.Customui.getRoleIcon`。
- **对应 UGC 接口**：`ServiceEnv.CustomUI:GetRoleIcon` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#getroleicon)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, iconid = GameVM.Customui:getRoleIcon(hostUin)
print(ret, iconid)
```

### `getShuctIcon`

`GameVM.Customui:getShuctIcon(playerid, ix)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `ix`: `any` — 参数（按实际语义填写）
- **返回值**：` ErrorCode.OK ,iconid:number:道具图标ID`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取玩家快捷栏道具图标iconID objid:number:玩家ID ,ix:快捷栏索引（1~8）。*（来源：GameVMConfig 底层 SS 接口定义（`Customui.getShuctIcon`））*
- **实现**：源码中调用 `self.Mini.Customui.getShuctIcon`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, iconid = GameVM.Customui:getShuctIcon(hostUin, 0)
print(ret, iconid)
```

### `getSize`

`GameVM.Customui:getSize(playerid, uiid, elementid)`

- **参数**：
  - `playerid`: `number` — 玩家uin(全局数组传nil)
  - `uiid`: `number` — ID
  - `elementid`: `number` — ID
- **返回值**（参考 UGC 上层接口）：
  - `num`: `number` — 数组元素数量(失败返回0)
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：获取数组的元素数量 （来源：官方 Wiki）。*（来源：UGC 官方接口 `Array.GetSize` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.Customui.getSize`。
- **对应 UGC 接口**：`ServiceEnv.Data.Array:GetSize` —— 见 [`Array`](../../ugc/modules/Array.md#getsize)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, num = GameVM.Customui:getSize(hostUin, 0, 0)
print(ret, num)
```

### `getStatusIcon`

`GameVM.Customui:getStatusIcon(buffid, bufflv)`

- **参数**：
  - `buffid`: `number / string` — 状态ID/预制ID
  - `bufflv`: `any` — 参数（按实际语义填写）
- **返回值**（参考 UGC 上层接口）：
  - `icon`: `string` — 状态图标标识；无效返回""或nil
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：根据状态ID/预制ID获取状态图标标识字符串 （来源：官方 Wiki）。*（来源：UGC 官方接口 `CustomUI.GetStatusIcon` 的说明（参考））*
- **实现**：源码中调用 `GameVM.Buff:getBuffCfg`。
- **对应 UGC 接口**：`ServiceEnv.CustomUI:GetStatusIcon` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#getstatusicon)。

- **示例**：

```lua
local ret, icon = GameVM.Customui:getStatusIcon(0, 0)
print(ret, icon)
```

### `hideElement`

`GameVM.Customui:hideElement(playerid, uiid, elementid, effectid, time)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `uiid`: `string` — 界面ID
  - `elementid`: `string` — 元件ID
  - `effectid`: `number` — 动画ID(可选)
  - `time`: `number` — 动画时长(可选)
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：隐藏元件。*（来源：GameVMConfig 底层 SS 接口定义（`Customui.hideElement`））*
- **实现**：源码中调用 `self.Mini.Customui.hideElement`。
- **对应 UGC 接口**：`ServiceEnv.CustomUI:HideElement` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#hideelement)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Customui:hideElement(hostUin, 0, 0, 0, 0)
```

### `PlayElementAnim`

`GameVM.Customui:PlayElementAnim(playerid, uiid, elementid, animid, time, mode)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `uiid`: `string` — 界面ID
  - `elementid`: `string` — 元件ID
  - `animid`: `number` — 动画ID
  - `time`: `number` — 单次执行时间(需大于0)
  - `mode`: `number` — 播放模式(AnimMode) AnimMode；取值见[枚举参考 · `AnimMode`](../../ugc/enums.md#cmpenv-animmode)（共 4 项，如 `AnimMode.Loop`）
- **返回值**（参考 UGC 上层接口）：
  - `bool`: `boolean` — 是否设置成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：播放元件动画（动效/缓动/延迟等参数按配置生效） （来源：官方 Wiki）。*（来源：UGC 官方接口 `CustomUI.PlayElementAnim` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.Customui.PlayElementAnim`。
- **对应 UGC 接口**：`ServiceEnv.CustomUI:PlayElementAnim` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#playelementanim)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, bool = GameVM.Customui:PlayElementAnim(hostUin, 0, 0, 0, 0, 0)
print(ret, bool)
```

### `rotateElement`

`GameVM.Customui:rotateElement(playerid, uiid, elementid, rotate)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `uiid`: `string` — 界面ID
  - `elementid`: `string` — 元件ID
  - `rotate`: `number` — 旋转角度
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：旋转元件。*（来源：GameVMConfig 底层 SS 接口定义（`Customui.rotateElement`））*
- **实现**：源码中调用 `self.Mini.Customui.rotateElement`。
- **对应 UGC 接口**：`ServiceEnv.CustomUI:RotateElement` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#rotateelement)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Customui:rotateElement(hostUin, 0, 0, 0)
```

### `setAlpha`

`GameVM.Customui:setAlpha(playerid, uiid, elementid, alpha)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `uiid`: `string` — 界面ID
  - `elementid`: `string` — 元件ID
  - `alpha`: `number` — 透明度(0~100)
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置透明度。*（来源：GameVMConfig 底层 SS 接口定义（`Customui.setAlpha`））*
- **实现**：源码中调用 `self.Mini.Customui.setAlpha`。
- **对应 UGC 接口**：`ServiceEnv.CustomUI:SetAlpha` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#setalpha)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Customui:setAlpha(hostUin, 0, 0, 0)
```

### `setColor`

`GameVM.Customui:setColor(playerid, uiid, elementid, color)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `uiid`: `string` — 界面ID
  - `elementid`: `string` — 元件ID
  - `color`: `number` — 颜色值(0xFFFFFF)
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置文本元件颜色。*（来源：GameVMConfig 底层 SS 接口定义（`Customui.setColor`））*
- **实现**：源码中调用 `self.Mini.Customui.setColor`。
- **对应 UGC 接口**：`ServiceEnv.CustomUI:SetColor` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#setcolor)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Customui:setColor(hostUin, 0, 0, 0)
```

### `setFontSize`

`GameVM.Customui:setFontSize(playerid, uiid, elementid, size)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `uiid`: `string` — 界面ID
  - `elementid`: `string` — 元件ID
  - `size`: `number` — 字体大小
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置文本元件字体大小。*（来源：GameVMConfig 底层 SS 接口定义（`Customui.setFontSize`））*
- **实现**：源码中调用 `self.Mini.Customui.setFontSize`。
- **对应 UGC 接口**：`ServiceEnv.CustomUI:SetFontSize` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#setfontsize)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Customui:setFontSize(hostUin, 0, 0, 0)
```

### `SetLoaderModel`

`GameVM.Customui:SetLoaderModel(playerid, uiid, elementid, modleName)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `uiid`: `string` — 界面ID
  - `elementid`: `string` — 元件ID
  - `modleName`: `string` — 模型名称(如ItemInstance_xxx/avator_xxx等) stance
- **返回值**（参考 UGC 上层接口）：
  - `bool`: `boolean` — 是否设置成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：设置装载器元件显示的模型（支持按约定格式解析模型来源） （来源：官方 Wiki）。*（来源：UGC 官方接口 `CustomUI.SetLoaderModel` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.Customui.SetLoaderModel`。
- **对应 UGC 接口**：`ServiceEnv.CustomUI:SetLoaderModel` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#setloadermodel)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, bool = GameVM.Customui:SetLoaderModel(hostUin, 0, 0, 0)
print(ret, bool)
```

### `SetLoaderModelAct`

`GameVM.Customui:SetLoaderModelAct(playerid, uiid, elementid, animid, playmode)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `uiid`: `string` — 界面ID
  - `elementid`: `string` — 元件ID
  - `animid`: `number / string` — 动画ID
  - `playmode`: `number` — 播放模式(AnimMode) AnimMode；取值见[枚举参考 · `AnimMode`](../../ugc/enums.md#cmpenv-animmode)（共 4 项，如 `AnimMode.Loop`）
- **返回值**（参考 UGC 上层接口）：
  - `bool`: `boolean` — 是否设置成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：设置装载器元件模型播放的动画 （来源：官方 Wiki）。*（来源：UGC 官方接口 `CustomUI.SetLoaderModelAct` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.Customui.SetLoaderModelAct`。
- **对应 UGC 接口**：`ServiceEnv.CustomUI:SetLoaderModelAct` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#setloadermodelact)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, bool = GameVM.Customui:SetLoaderModelAct(hostUin, 0, 0, 0, 0)
print(ret, bool)
```

### `SetLoaderModelDir`

`GameVM.Customui:SetLoaderModelDir(playerid, uiid, elementid, yaw)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `uiid`: `string` — 界面ID
  - `elementid`: `string` — 元件ID
  - `yaw`: `number` — 水平角度(角度制)
- **返回值**（参考 UGC 上层接口）：
  - `bool`: `boolean` — 是否设置成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：设置装载器元件模型的水平旋转角度 （来源：官方 Wiki）。*（来源：UGC 官方接口 `CustomUI.SetLoaderModelDir` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.Customui.SetLoaderModelDir`。
- **对应 UGC 接口**：`ServiceEnv.CustomUI:SetLoaderModelDir` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#setloadermodeldir)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, bool = GameVM.Customui:SetLoaderModelDir(hostUin, 0, 0, 0)
print(ret, bool)
```

### `SetLoaderModelScale`

`GameVM.Customui:SetLoaderModelScale(playerid, uiid, elementid, modlescale)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `uiid`: `string` — 界面ID
  - `elementid`: `string` — 元件ID
  - `modlescale`: `number` — 缩放大小
- **返回值**（参考 UGC 上层接口）：
  - `bool`: `boolean` — 是否设置成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：设置装载器元件模型缩放大小 （来源：官方 Wiki）。*（来源：UGC 官方接口 `CustomUI.SetLoaderModelScale` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.Customui.SetLoaderModelScale`。
- **对应 UGC 接口**：`ServiceEnv.CustomUI:SetLoaderModelScale` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#setloadermodelscale)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, bool = GameVM.Customui:SetLoaderModelScale(hostUin, 0, 0, 0)
print(ret, bool)
```

### `setPosition`

`GameVM.Customui:setPosition(playerid, uiid, elementid, x, y)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `uiid`: `string` — 界面ID
  - `elementid`: `string` — 元件ID
  - `x`: `number` — X坐标值
  - `y`: `number` — Y坐标值
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置位置。*（来源：GameVMConfig 底层 SS 接口定义（`Customui.setPosition`））*
- **实现**：源码中调用 `self.Mini.Customui.setPosition`。
- **对应 UGC 接口**：`ServiceEnv.CustomUI:SetPosition` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#setposition)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Customui:setPosition(hostUin, 0, 0, 0, 64)
```

### `SetProgressBarResId`

`GameVM.Customui:SetProgressBarResId(playerid, uiid, elementid, itype, url)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `uiid`: `string` — 界面ID
  - `elementid`: `string` — 元件ID
  - `itype`: `number` — 类型枚举(ProgressImg) ProgressImg；取值见[枚举参考 · `ProgressImg`](../../ugc/enums.md#cmpenv-progressimg)（共 2 项，如 `ProgressImg.Background`）
  - `url`: `string` — 图片资源ID
- **返回值**（参考 UGC 上层接口）：
  - `bool`: `boolean` — 是否设置成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：设置进度条元件的纹理资源（背景/进度等，按类型枚举生效） （来源：官方 Wiki）。*（来源：UGC 官方接口 `CustomUI.SetProgressBarResId` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.Customui.SetProgressBarResId`。
- **对应 UGC 接口**：`ServiceEnv.CustomUI:SetProgressBarResId` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#setprogressbarresid)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, bool = GameVM.Customui:SetProgressBarResId(hostUin, 0, 0, 0, "test")
print(ret, bool)
```

### `SetProgressBarValue`

`GameVM.Customui:SetProgressBarValue(playerid, uiid, elementid, itype, value)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `uiid`: `string` — 界面ID
  - `elementid`: `string` — 元件ID
  - `itype`: `number` — 类型枚举(ProgressVal) ProgressVal；取值见[枚举参考 · `ProgressVal`](../../ugc/enums.md#cmpenv-progressval)（共 4 项，如 `ProgressVal.Current`）
  - `value`: `number` — 设定值
- **返回值**（参考 UGC 上层接口）：
  - `bool`: `boolean` — 是否设置成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：设置进度条元件的数值（最小/最大/当前等，按类型枚举生效） （来源：官方 Wiki）。*（来源：UGC 官方接口 `CustomUI.SetProgressBarValue` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.Customui.SetProgressBarValue`。
- **对应 UGC 接口**：`ServiceEnv.CustomUI:SetProgressBarValue` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#setprogressbarvalue)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, bool = GameVM.Customui:SetProgressBarValue(hostUin, 0, 0, 0, 0)
print(ret, bool)
```

### `SetRelationPosition`

`GameVM.Customui:SetRelationPosition(playerid, uiid, elementid, v, xOffset, xUnits, h, yOffset, yUnits)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `uiid`: `string` — 界面ID
  - `elementid`: `string` — 元件ID
  - `v`: `number` — 水平偏移枚举(HorizontalOffset) HorizontalOffset；取值见[枚举参考 · `HorizontalOffset`](../../ugc/enums.md#cmpenv-horizontaloffset)（共 3 项，如 `HorizontalOffset.Left`）
  - `xOffset`: `number` — X偏移值
  - `xUnits`: `number` — 单位枚举(PixelUnits) PixelUnits；取值见[枚举参考 · `PixelUnits`](../../ugc/enums.md#cmpenv-pixelunits)（共 2 项，如 `PixelUnits.Percentage`）
  - `h`: `number` — 垂直偏移枚举(VerticalOffset) VerticalOffset；取值见[枚举参考 · `VerticalOffset`](../../ugc/enums.md#cmpenv-verticaloffset)（共 3 项，如 `VerticalOffset.Top`）
  - `yOffset`: `number` — Y偏移值
  - `yUnits`: `number` — 单位枚举(PixelUnits) PixelUnits；取值见[枚举参考 · `PixelUnits`](../../ugc/enums.md#cmpenv-pixelunits)（共 2 项，如 `PixelUnits.Percentage`）
- **返回值**（参考 UGC 上层接口）：
  - `bool`: `boolean` — 是否设置成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：设置元件相对锚点/单位的偏移位置 （来源：官方 Wiki）。*（来源：UGC 官方接口 `CustomUI.SetRelationPosition` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.Customui.SetRelationPosition`。
- **对应 UGC 接口**：`ServiceEnv.CustomUI:SetRelationPosition` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#setrelationposition)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, bool = GameVM.Customui:SetRelationPosition(hostUin, 0, 0, 0, 0, 0, 0, 0, 0)
print(ret, bool)
```

### `SetRelationSize`

`GameVM.Customui:SetRelationSize(playerid, uiid, elementid, width, widthUnits, height, heightUnits)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `uiid`: `string` — 界面ID
  - `elementid`: `string` — 元件ID
  - `width`: `number` — 宽度值
  - `widthUnits`: `number` — 单位枚举(PixelUnits) PixelUnits；取值见[枚举参考 · `PixelUnits`](../../ugc/enums.md#cmpenv-pixelunits)（共 2 项，如 `PixelUnits.Percentage`）
  - `height`: `number` — 高度值
  - `heightUnits`: `number` — 单位枚举(PixelUnits) PixelUnits；取值见[枚举参考 · `PixelUnits`](../../ugc/enums.md#cmpenv-pixelunits)（共 2 项，如 `PixelUnits.Percentage`）
- **返回值**（参考 UGC 上层接口）：
  - `bool`: `boolean` — 是否设置成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：设置元件相对单位的宽高大小 （来源：官方 Wiki）。*（来源：UGC 官方接口 `CustomUI.SetRelationSize` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.Customui.SetRelationSize`。
- **对应 UGC 接口**：`ServiceEnv.CustomUI:SetRelationSize` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#setrelationsize)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, bool = GameVM.Customui:SetRelationSize(hostUin, 0, 0, 0, 0, 0, 0)
print(ret, bool)
```

### `setSize`

`GameVM.Customui:setSize(playerid, uiid, elementid, width, height)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `uiid`: `string` — 界面ID
  - `elementid`: `string` — 元件ID
  - `width`: `number` — 元件宽度
  - `height`: `number` — 元件高度
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置元件大小。*（来源：GameVMConfig 底层 SS 接口定义（`Customui.setSize`））*
- **实现**：源码中调用 `self.Mini.Customui.setSize`。
- **对应 UGC 接口**：`ServiceEnv.CustomUI:SetSize` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#setsize)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Customui:setSize(hostUin, 0, 0, 0, 0)
```

### `SetSliderBarImg`

`GameVM.Customui:SetSliderBarImg(playerid, uiid, elementid, url)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `uiid`: `string` — 界面ID
  - `elementid`: `string` — 元件ID
  - `url`: `string` — 图片资源ID/链接
- **返回值**（参考 UGC 上层接口）：
  - `bool`: `boolean` — 是否设置成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：设置滑动条/滑动列表滑块的图案资源 （来源：官方 Wiki）。*（来源：UGC 官方接口 `CustomUI.SetSliderBarImg` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.Customui.SetSliderBarImg`。
- **对应 UGC 接口**：`ServiceEnv.CustomUI:SetSliderBarImg` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#setsliderbarimg)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, bool = GameVM.Customui:SetSliderBarImg(hostUin, 0, 0, "test")
print(ret, bool)
```

### `SetSliderDir`

`GameVM.Customui:SetSliderDir(playerid, uiid, elementid, dir)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `uiid`: `string` — 界面ID
  - `elementid`: `string` — 元件ID
  - `dir`: `number` — 滑动方式(0仅左右/1仅上下/2自由滑动)
- **返回值**（参考 UGC 上层接口）：
  - `bool`: `boolean` — 是否设置成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：设置滑动列表的滑动方向限制 （来源：官方 Wiki）。*（来源：UGC 官方接口 `CustomUI.SetSliderDir` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.Customui.SetSliderDir`。
- **对应 UGC 接口**：`ServiceEnv.CustomUI:SetSliderDir` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#setsliderdir)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, bool = GameVM.Customui:SetSliderDir(hostUin, 0, 0, 0)
print(ret, bool)
```

### `SetSpineAnimID`

`GameVM.Customui:SetSpineAnimID(playerid, uiid, elementid, animid, animindex, playmode)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `uiid`: `string` — 界面ID
  - `elementid`: `string` — 元件ID
  - `animid`: `number` — 内置动画ID
  - `animindex`: `number` — 动画序列
  - `playmode`: `number` — 播放模式(ViedoPlayMode) ViedoPlayMode；取值见[枚举参考 · `ViedoPlayMode`](../../ugc/enums.md#cmpenv-viedoplaymode)（共 2 项，如 `ViedoPlayMode.Repeat`）
- **返回值**（参考 UGC 上层接口）：
  - `bool`: `boolean` — 是否设置成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：设置动画元件的动画ID/序列/播放模式 （来源：官方 Wiki）。*（来源：UGC 官方接口 `CustomUI.SetSpineAnimID` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.Customui.SetSpineAnimID`。
- **对应 UGC 接口**：`ServiceEnv.CustomUI:SetSpineAnimID` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#setspineanimid)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, bool = GameVM.Customui:SetSpineAnimID(hostUin, 0, 0, 0, 0, 0)
print(ret, bool)
```

### `setState`

`GameVM.Customui:setState(playerid, uiid, pageIndex, effectid, time)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `uiid`: `string` — 界面ID
  - `pageIndex`: `string` — 状态ID
  - `effectid`: `number` — 特效 ID
  - `time`: `number` — 过渡时长(可选)
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置状态。*（来源：GameVMConfig 底层 SS 接口定义（`Customui.setState`））*
- **实现**：源码中调用 `self.Mini.Customui.setState`。
- **对应 UGC 接口**：`ServiceEnv.CustomUI:SetState` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#setstate)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Customui:setState(hostUin, 0, 0, 0, 0)
```

### `setText`

`GameVM.Customui:setText(playerid, uiid, elementid, text, animid, time, mode)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `uiid`: `string` — 界面ID
  - `elementid`: `string` — 元件ID
  - `text`: `string` — 文本内容
  - `animid`: `number` — 动画ID(可选)
  - `time`: `number` — 动画时长(可选)
  - `mode`: `number` — 播放模式(可选)
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置文本元件内容。*（来源：GameVMConfig 底层 SS 接口定义（`Customui.setText`））*
- **实现**：源码中调用 `self.Mini.Customui.setText`。
- **对应 UGC 接口**：`ServiceEnv.CustomUI:SetText` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#settext)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Customui:setText(hostUin, 0, 0, "test", 0, 0, 0)
```

### `setTexture`

`GameVM.Customui:setTexture(playerid, uiid, elementid, url)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `uiid`: `string` — 界面ID
  - `elementid`: `string` — 元件ID
  - `url`: `string` — 图案纹理ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置文本元件图案纹理。*（来源：GameVMConfig 底层 SS 接口定义（`Customui.setTexture`））*
- **实现**：源码中调用 `self.Mini.Customui.setTexture`。
- **对应 UGC 接口**：`ServiceEnv.CustomUI:SetTexture` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#settexture)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Customui:setTexture(hostUin, 0, 0, "test")
```

### `showElement`

`GameVM.Customui:showElement(playerid, uiid, elementid, effectid, time)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `uiid`: `string` — 界面ID
  - `elementid`: `string` — 元件ID
  - `effectid`: `number` — 动画ID(可选)
  - `time`: `number` — 动画时长(可选)
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：显示元件。*（来源：GameVMConfig 底层 SS 接口定义（`Customui.showElement`））*
- **实现**：源码中调用 `self.Mini.Customui.showElement`。
- **对应 UGC 接口**：`ServiceEnv.CustomUI:ShowElement` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#showelement)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Customui:showElement(hostUin, 0, 0, 0, 0)
```

### `SmoothIncreaseProgress`

`GameVM.Customui:SmoothIncreaseProgress(playerid, uiid, elementid, time, ptype, value)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `uiid`: `string` — 界面ID
  - `elementid`: `string` — 元件ID
  - `time`: `number` — 时长
  - `ptype`: `number` — 类型(1增加/2减小/3变化至)；取值见[枚举参考 · `PixelUnits`](../../ugc/enums.md#cmpenv-pixelunits)（共 2 项，如 `PixelUnits.Percentage`）
  - `value`: `number` — 变化值
- **返回值**（参考 UGC 上层接口）：
  - `bool`: `boolean` — 是否设置成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：让进度条文本在指定时间内按类型平滑变化（增加/减少/变化至） （来源：官方 Wiki）。*（来源：UGC 官方接口 `CustomUI.SmoothIncreaseProgress` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.Customui.SmoothIncreaseProgress`。
- **对应 UGC 接口**：`ServiceEnv.CustomUI:SmoothIncreaseProgress` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#smoothincreaseprogress)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, bool = GameVM.Customui:SmoothIncreaseProgress(hostUin, 0, 0, 0, 0, 0)
print(ret, bool)
```

### `SmoothMoveBy`

`GameVM.Customui:SmoothMoveBy(playerid, uiid, elementid, time, x, y)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `uiid`: `string` — 界面ID
  - `elementid`: `string` — 元件ID
  - `time`: `number` — 执行时间(需大于0)
  - `x`: `number` — X方向距离
  - `y`: `number` — Y方向距离
- **返回值**（参考 UGC 上层接口）：
  - `bool`: `boolean` — 是否设置成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：让元件在指定时间内按相对距离平滑移动 （来源：官方 Wiki）。*（来源：UGC 官方接口 `CustomUI.SmoothMoveBy` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.Customui.SmoothMoveBy`。
- **对应 UGC 接口**：`ServiceEnv.CustomUI:SmoothMoveBy` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#smoothmoveby)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, bool = GameVM.Customui:SmoothMoveBy(hostUin, 0, 0, 0, 0, 64)
print(ret, bool)
```

### `SmoothMoveTo`

`GameVM.Customui:SmoothMoveTo(playerid, uiid, elementid, time, x, y)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `uiid`: `string` — 界面ID
  - `elementid`: `string` — 元件ID
  - `time`: `number` — 执行时间(需大于0)
  - `x`: `number` — X坐标(可选)
  - `y`: `number` — Y坐标(可选)
- **返回值**（参考 UGC 上层接口）：
  - `bool`: `boolean` — 是否设置成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：让元件在指定时间内平滑移动到绝对坐标位置 （来源：官方 Wiki）。*（来源：UGC 官方接口 `CustomUI.SmoothMoveTo` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.Customui.SmoothMoveTo`。
- **对应 UGC 接口**：`ServiceEnv.CustomUI:SmoothMoveTo` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#smoothmoveto)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, bool = GameVM.Customui:SmoothMoveTo(hostUin, 0, 0, 0, 0, 64)
print(ret, bool)
```

### `SmoothRotateBy`

`GameVM.Customui:SmoothRotateBy(playerid, uiid, elementid, time, angle)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `uiid`: `string` — 界面ID
  - `elementid`: `string` — 元件ID
  - `time`: `number` — 执行时间(需大于0)
  - `angle`: `number` — 角度增量
- **返回值**（参考 UGC 上层接口）：
  - `bool`: `boolean` — 是否设置成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：让元件在指定时间内按相对角度平滑旋转 （来源：官方 Wiki）。*（来源：UGC 官方接口 `CustomUI.SmoothRotateBy` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.Customui.SmoothRotateBy`。
- **对应 UGC 接口**：`ServiceEnv.CustomUI:SmoothRotateBy` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#smoothrotateby)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, bool = GameVM.Customui:SmoothRotateBy(hostUin, 0, 0, 0, 0)
print(ret, bool)
```

### `SmoothRotateTo`

`GameVM.Customui:SmoothRotateTo(playerid, uiid, elementid, time, angle)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `uiid`: `string` — 界面ID
  - `elementid`: `string` — 元件ID
  - `time`: `number` — 执行时间(需大于0)
  - `angle`: `number` — 角度值
- **返回值**（参考 UGC 上层接口）：
  - `bool`: `boolean` — 是否设置成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：让元件在指定时间内平滑旋转到指定角度 （来源：官方 Wiki）。*（来源：UGC 官方接口 `CustomUI.SmoothRotateTo` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.Customui.SmoothRotateTo`。
- **对应 UGC 接口**：`ServiceEnv.CustomUI:SmoothRotateTo` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#smoothrotateto)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, bool = GameVM.Customui:SmoothRotateTo(hostUin, 0, 0, 0, 0)
print(ret, bool)
```

### `SmoothScaleBy`

`GameVM.Customui:SmoothScaleBy(playerid, uiid, elementid, time, w, h)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `uiid`: `string` — 界面ID
  - `elementid`: `string` — 元件ID
  - `time`: `number` — 执行时间(需大于0)
  - `w`: `number` — 宽度增量
  - `h`: `number` — 高度增量
- **返回值**（参考 UGC 上层接口）：
  - `bool`: `boolean` — 是否设置成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：让元件在指定时间内按相对增量平滑改变宽度和高度 （来源：官方 Wiki）。*（来源：UGC 官方接口 `CustomUI.SmoothScaleBy` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.Customui.SmoothScaleBy`。
- **对应 UGC 接口**：`ServiceEnv.CustomUI:SmoothScaleBy` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#smoothscaleby)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, bool = GameVM.Customui:SmoothScaleBy(hostUin, 0, 0, 0, 0, 0)
print(ret, bool)
```

### `SmoothScaleTo`

`GameVM.Customui:SmoothScaleTo(playerid, uiid, elementid, time, w, h)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `uiid`: `string` — 界面ID
  - `elementid`: `string` — 元件ID
  - `time`: `number` — 执行时间(需大于0)
  - `w`: `number` — 宽度(可选)
  - `h`: `number` — 高度(可选)
- **返回值**（参考 UGC 上层接口）：
  - `bool`: `boolean` — 是否设置成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：让元件在指定时间内平滑改变到指定宽度和高度 （来源：官方 Wiki）。*（来源：UGC 官方接口 `CustomUI.SmoothScaleTo` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.Customui.SmoothScaleTo`。
- **对应 UGC 接口**：`ServiceEnv.CustomUI:SmoothScaleTo` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#smoothscaleto)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, bool = GameVM.Customui:SmoothScaleTo(hostUin, 0, 0, 0, 0, 0)
print(ret, bool)
```

### `StopAnim`

`GameVM.Customui:StopAnim(playerid, uiid, elementid)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `uiid`: `string` — 界面ID
  - `elementid`: `string` — 元件ID
- **返回值**（参考 UGC 上层接口）：
  - `bool`: `boolean` — 是否设置成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：停止元件动画（可停止全部动效或指定元件动效） （来源：官方 Wiki）。*（来源：UGC 官方接口 `CustomUI.StopAnim` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.Customui.StopAnim`。
- **对应 UGC 接口**：`ServiceEnv.CustomUI:StopAnim` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#stopanim)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, bool = GameVM.Customui:StopAnim(hostUin, 0, 0)
print(ret, bool)
```

### `TurnSliderToPos`

`GameVM.Customui:TurnSliderToPos(playerid, uiid, elementid, x, y)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `uiid`: `string` — 界面ID
  - `elementid`: `string` — 元件ID
  - `x`: `number` — X坐标值
  - `y`: `number` — Y坐标值
- **返回值**（参考 UGC 上层接口）：
  - `bool`: `boolean` — 是否设置成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：让滑动列表跳转到指定坐标位置 （来源：官方 Wiki）。*（来源：UGC 官方接口 `CustomUI.TurnSliderToPos` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.Customui.TurnSliderToPos`。
- **对应 UGC 接口**：`ServiceEnv.CustomUI:TurnSliderToPos` —— 见 [`CustomUI`](../../ugc/modules/CustomUI.md#turnslidertopos)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, bool = GameVM.Customui:TurnSliderToPos(hostUin, 0, 0, 0, 64)
print(ret, bool)
```

