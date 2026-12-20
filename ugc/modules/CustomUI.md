# CustomUI 自定义UI接口

> **realG 环境调用方式**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。
> 在 realG 中，请把调用前缀 `CustomUI:` 替换为 `ServiceEnv.CustomUI:`（推荐，带框架包装与限频/日志）；也可用未包装的 `Service.CustomUI:`。
> 方法签名末尾的参数列表、返回值、说明与示例均保持官方 UGC 环境写法，参数语义不变。

---


> 本页方法**签名以 3.0 引擎源码 `services/CustomUI.lua` 为准**；**说明优先采用官方 Wiki**，官方未收录的接口由源码推断生成。
> **调用前缀**：`CustomUI` （即源码中的 `local CustomUI = {}` 类）。
> 说明来源约定：标注「（来源：官方 Wiki）」的为官方文档原文；标注「由源码推断」的为基于引擎源码的推断，请以游戏内实际表现为准。

本类共提取 **85** 个公开方法（其中 **57** 个有官方 Wiki 说明）。

> API 可用性（DevApiCfg）：可调用 **67** ｜ 🔒 仅 services **16** ｜ 🚫 未登记 **2**。
> 调用限制（DevApiCfg）：🔐 白名单 **4** ｜ ⏱ 限频 **0** ｜ 🔁 同步参数/重发 **23**（逐条写在每个接口的「调用限制」里）。
> 标记说明：**无标记** = 登记于 `devServices`，组件脚本可直接调用；🔒 = 仅在 `services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）；🚫 = `services` / `devServices` 均未登记；🔐 = 带 `[DevApiRType.WhiteList]` 白名单限制（需命中白名单才可调用）；⏱ = 带 `TimeLimit` / `Uin_TimeLimit` 限频。标记可叠加，如 `🔒🔐`、`🔐⏱`。

## 方法列表

| 方法 | 简介 |
| --- | --- |
| [SetAlpha](#setalpha) | 📘 设置指定元件的透明度 |
| [GetAvatarPartColors](#getavatarpartcolors) 🔒 | 💡 获取指定外观部位的颜色数据 |
| [SetBeaconBandPos](#setbeaconbandpos) | 📘 设置信标绑定位置坐标 |
| [SetBeaconClampType](#setbeaconclamptype) | 📘 设置信标限制范围类型 |
| [SetBeaconMapType](#setbeaconmaptype) | 💡 设置信标元件的地图（显示）类型 |
| [SetBeaconMargin](#setbeaconmargin) | 📘 设置信标矩形限制范围 |
| [SetBeaconObjId](#setbeaconobjid) | 📘 设置信标绑定的对象ID |
| [SetBeaconOffset](#setbeaconoffset) | 📘 设置信标偏移量 |
| [SetBeaconRadius](#setbeaconradius) | 📘 设置信标显示半径 |
| [GetBlockIcon](#getblockicon) | 📘 根据方块类型ID/预制ID生成方块图标标识字符串 |
| [SetBounceback](#setbounceback) 🔒 | 💡 设置元件是否开启动画回弹 |
| [SetColor](#setcolor) | 📘 设置指定文本元件的颜色 |
| [GetElementAttrValue](#getelementattrvalue) 🔐 | 💡 获取界面元件的属性值并上报给主机 |
| [SetFloatDamageTxt](#setfloatdamagetxt) | 📘 在对象屏幕坐标附近显示浮动伤害文本，并按参数播放移动/渐隐效果 |
| [SetFloatDamageTxtEx](#setfloatdamagetxtex) 🔒 | 💡 在屏幕指定坐标弹出浮点伤害文本（Ex 版） |
| [SetFontSize](#setfontsize) | 📘 设置指定文本元件的字体大小 |
| [GetHorsePreviewIcon](#gethorsepreviewicon) 🔒 | 💡 根据坐骑ID生成「坐骑预览图标」资源标识字符串 |
| [GetItemIcon](#getitemicon) | 📘 根据道具类型ID/预制ID获取道具图标 |
| [SetLoaderModel](#setloadermodel) | 📘 设置装载器元件显示的模型（支持按约定格式解析模型来源） |
| [SetLoaderModelAct](#setloadermodelact) | 📘 设置装载器元件模型播放的动画 |
| [SetLoaderModelDir](#setloadermodeldir) | 📘 设置装载器元件模型的水平旋转角度 |
| [SetLoaderModelPosition](#setloadermodelposition) | 📘 设置装载器元件模型的位置坐标 |
| [SetLoaderModelScale](#setloadermodelscale) | 📘 设置装载器元件模型缩放大小 |
| [GetMonsterIcon](#getmonstericon) | 📘 根据生物类型ID/预制ID生成生物图标标识字符串 |
| [GetMonsterObjIcon](#getmonsterobjicon) | 📘 根据生物对象ID获取对应的生物图标标识字符串 |
| [GetPlayerByUin](#getplayerbyuin) 🔒 | 💡 根据玩家账号（Uin）获取对应的玩家对象 |
| [SetPosition](#setposition) | 📘 设置指定元件在界面上的坐标位置 |
| [SetPositionBandBlock](#setpositionbandblock) | 💡 让界面元件按世界坐标绑定到指定波段方块位置 |
| [SetPositionBindActor](#setpositionbindactor) | 💡 让界面元件跟随指定角色移动（位置绑定） |
| [SetProgressBarData](#setprogressbardata) | 💡 设置进度栏的最小值、最大值与当前值 |
| [SetProgressBarResId](#setprogressbarresid) | 📘 设置进度条元件的纹理资源（背景/进度等，按类型枚举生效） |
| [GetProgressBarValue](#getprogressbarvalue) | 📘 获取进度条元件的最小值/最大值/当前值，并通过reportid上报给主机 |
| [SetProgressBarValue](#setprogressbarvalue) | 📘 设置进度条元件的数值（最小/最大/当前等，按类型枚举生效） |
| [SetRelationPosition](#setrelationposition) | 📘 设置元件相对锚点/单位的偏移位置 |
| [SetRelationSize](#setrelationsize) | 📘 设置元件相对单位的宽高大小 |
| [GetRoleHeadIcon](#getroleheadicon) | 📘 根据玩家ID生成默认头像图标标识字符串 |
| [GetRoleIcon](#getroleicon) | 📘 获取玩家当前角色的图标标识字符串 |
| [SetScale](#setscale) | 📘 设置指定元件的缩放比例 |
| [GetScreenSize](#getscreensize) | 📘 获取客机屏幕分辨率 |
| [EnableSetGunMagazine](#enablesetgunmagazine) 🔒 | 💡 开关「设置枪械弹匣」功能 |
| [GetShortcutIcon](#getshortcuticon) | 📘 获取玩家快捷栏指定格子的道具图标标识字符串 |
| [SetSize](#setsize) | 📘 设置指定元件的尺寸（宽高） |
| [GetSkinDefIcon](#getskindeficon) 🔒 | 💡 根据皮肤ID生成「皮肤定义图标」资源标识字符串 |
| [GetSkinPreviewIcon](#getskinpreviewicon) 🔒 | 💡 根据皮肤ID生成「皮肤预览图标」资源标识字符串 |
| [SetSliderBarImg](#setsliderbarimg) | 📘 设置滑动条/滑动列表滑块的图案资源 |
| [SetSliderDir](#setsliderdir) | 📘 设置滑动列表的滑动方向限制 |
| [SetSpineAnimID](#setspineanimid) | 📘 设置动画元件的动画ID/序列/播放模式 |
| [SetSpineTouch](#setspinetouch) 🔒 | 💡 设置 Spine（骨骼动画）元件是否可点击触摸 |
| [SetState](#setstate) | 📘 设置界面状态，可指定缓动类型与过渡时长 |
| [GetStatusIcon](#getstatusicon) | 📘 根据状态ID/预制ID获取状态图标标识字符串 |
| [SetSysSettingBtnVisible](#setsyssettingbtnvisible) 🔐 | 💡 设置系统设置按钮是否可见 |
| [SetText](#settext) | 📘 设置指定文本元件的内容，可选带动画效果（打字机等） |
| [SetTexture](#settexture) | 📘 设置指定元件的图案纹理（使用纹理资源ID） |
| [GetUIViewAttrValue](#getuiviewattrvalue) 🔐 | 💡 获取整个界面视图的属性值并上报给主机 |
| [SetUrlIcon](#seturlicon) 🔐 | 💡 设置链接图标 |
| [IsValidTarget](#isvalidtarget) 🔒 | 💡 判断传入的目标账号/对象是否有效 |
| [CreateElement](#createelement) | 📘 动态创建元件并返回新元件ID，创建元件的子节点用 A.B 操作。 |
| [CloneElement](#cloneelement) | 📘 克隆指定元件，并返回克隆后的新元件ID |
| [CreateElementId](#createelementid) 🚫 | 💡 创建元素ID |
| [CloneElementId](#cloneelementid) 🚫 | 💡 克隆元素ID |
| [AddLoaderModelAvatarPart](#addloadermodelavatarpart) 🔒 | 💡 为加载器模型添加一个外观部位 |
| [DeleteElement](#deleteelement) | 📘 删除UI元件 |
| [RemovePositionBandBlock](#removepositionbandblock) | 💡 解除界面元件与波段方块位置的绑定 |
| [RemovePositionBindActor](#removepositionbindactor) | 💡 解除界面元件与角色的位置绑定 |
| [StopAnim](#stopanim) | 📘 停止元件动画（可停止全部动效或指定元件动效） |
| [ShowElement](#showelement) | 📘 显示指定元件，可选播放显示动画 |
| [HideElement](#hideelement) | 📘 隐藏指定元件，可选播放隐藏动画 |
| [PlayElementAnim](#playelementanim) | 📘 播放元件动画（动效/缓动/延迟等参数按配置生效） |
| [SyncPicCheckStatus](#syncpiccheckstatus) 🔒 | 💡 同步花海地图照片的审核/开放状态 |
| [ChangeAvatorModel](#changeavatormodel) 🔒 | 💡 根据外观模型ID取回对应的外观配置 JSON 字符串（源码拼写为 Avator） |
| [ChangeParent](#changeparent) | 📘 修改元件的父元件（调整层级结构） |
| [AlterLoaderModelAvatarPartColor](#alterloadermodelavatarpartcolor) 🔒 | 💡 修改加载器模型指定外观部位的颜色 |
| [GlobalToLocal](#globaltolocal) 🔒 | 💡 把全局坐标（屏幕坐标）转换为指定元件的局部坐标 |
| [RotateElement](#rotateelement) | 📘 设置指定元件的旋转角度 |
| [SmoothChangeProgress](#smoothchangeprogress) | 📘 让进度条文本在指定时间内从起始值平滑变化到结束值 |
| [SmoothIncreaseProgress](#smoothincreaseprogress) | 📘 让进度条文本在指定时间内按类型平滑变化（增加/减少/变化至） |
| [SmoothMoveBy](#smoothmoveby) | 📘 让元件在指定时间内按相对距离平滑移动 |
| [SmoothMoveTo](#smoothmoveto) | 📘 让元件在指定时间内平滑移动到绝对坐标位置 |
| [SmoothRotateBy](#smoothrotateby) | 📘 让元件在指定时间内按相对角度平滑旋转 |
| [SmoothRotateTo](#smoothrotateto) | 📘 让元件在指定时间内平滑旋转到指定角度 |
| [SmoothScaleBy](#smoothscaleby) | 📘 让元件在指定时间内按相对增量平滑改变宽度和高度 |
| [SmoothScaleByEx](#smoothscalebyex) | 📘 让元件在指定时间内平滑改变相对缩放大小（子节点也会改变大小）<1.47+> |
| [SmoothScaleTo](#smoothscaleto) | 📘 让元件在指定时间内平滑改变到指定宽度和高度 |
| [TurnSliderToIndex](#turnslidertoindex) 🔒 | 💡 让滑动列表跳转到指定序号 |
| [TurnSliderToPos](#turnslidertopos) | 📘 让滑动列表跳转到指定坐标位置 |

## 详细接口

## SetAlpha [​](#setalpha)

`CustomUI:SetAlpha(objid, uiid, elementid, alpha)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包
- **调用限制**（1 条）：
- 🔁 **参数比较**（`[DevApiRType.CompareParam]`）：`{ 3 }` —— 同步消息按这些参数位做比较，与上一次相同则视为重复消息（`DataSycMgr:Init` 收集，`framework/mgr/datasycmgr.lua`）。

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家/对象ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - alpha: [**`number`**](../enums.md#lua_type) 透明度(0~100)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置指定元件的透明度  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = CustomUI:SetAlpha(Player:GetHostUin(),"7482986899365911542-22886","7482986899365911542-22886_1", 0.5)
```


## GetAvatarPartColors [​](#getavatarpartcolors)

`CustomUI:GetAvatarPartColors(ePart)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - ePart: [**`number`**](../enums.md#lua_type) 外观部位枚举（源码要求为数字）；取值见[枚举参考 · `AvtPart`](../enums.md#cmpenv-avtpart)（共 30 项，如 `AvtPart.Body`）

- 返回值及类型：
  - result: [**`table/boolean/nil`**](../enums.md#lua_type) 外观部位的颜色数据；ePart 非数字时返回 false，CustomUIApi 未初始化时返回 nil

- 返回表字段：

  返回外观部位的颜色数据表（`ePart` 非法返回 `false`，接口未初始化返回 `nil`）：

  ```lua
  local colors = CustomUI:GetAvatarPartColors(1)
  if colors then for k, v in pairs(colors) do print(k, v) end end
  ```

- 该方法的其他说明：
  获取指定外观部位的颜色数据。要求 ePart 为数字，否则返回 false；随后转调 CustomUIApi:GetAvatarPartColors(ePart)，CustomUIApi 未初始化时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定外观部位的颜色数据
    local result = CustomUI:GetAvatarPartColors(0)
    print(result)
```


## SetBeaconBandPos [​](#setbeaconbandpos)

`CustomUI:SetBeaconBandPos(playerid, elementid, bandPosX, bandPosY, bandPosZ, uiid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - bandPosX: [**`number`**](../enums.md#lua_type) x坐标
  - bandPosY: [**`number`**](../enums.md#lua_type) y坐标
  - bandPosZ: [**`number`**](../enums.md#lua_type) z坐标

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置信标绑定位置坐标  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local bool = CustomUI:SetBeaconBandPos(playerid, elementid, bandPosX, bandPosY, bandPosZ)
```


## SetBeaconClampType [​](#setbeaconclamptype)

`CustomUI:SetBeaconClampType(playerid, elementid, clampType, uiid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - clampRange: [**`number`**](../enums.md#lua_type) 限制类型

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置信标限制范围类型  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local bool = CustomUI:SetBeaconClampType(playerid, elementid, clampType)
```


## SetBeaconMapType [​](#setbeaconmaptype)

`CustomUI:SetBeaconMapType(playerid, elementid, mapType, uiid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - elementid: [**`string`**](../enums.md#lua_type) 界面/元件ID
  - mapType: [**`number`**](../enums.md#lua_type) 信标地图类型枚举（透传给引擎信标接口）
  - uiid: [**`string`**](../enums.md#lua_type) 界面/元件ID

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置信标元件的地图（显示）类型。源码函数体为空，直接返回 true（实际设置由引擎侧处理）；playerid、elementid、mapType 均不做校验。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置信标元件的地图（显示）类型
    local result = CustomUI:SetBeaconMapType(Player:GetHostUin(), "MyButton", 0, 1)
    print(result)
```


## SetBeaconMargin [​](#setbeaconmargin)

`CustomUI:SetBeaconMargin(playerid, elementid, horizontalMargin, verticalMargin, uiid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - rectMinX: [**`number`**](../enums.md#lua_type) minX
  - rectMinY: [**`number`**](../enums.md#lua_type) minY
  - rectMaxX: [**`number`**](../enums.md#lua_type) maxX
  - rectMaxY: [**`number`**](../enums.md#lua_type) maxY

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置信标矩形限制范围  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local bool = CustomUI:SetBeaconMargin(playerid, elementid, horizontalMargin, verticalMargin)
```


## SetBeaconObjId [​](#setbeaconobjid)

`CustomUI:SetBeaconObjId(playerid, elementid, objId, uiid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - objId: [**`number`**](../enums.md#lua_type) 对象ID

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置信标绑定的对象ID  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local bool = CustomUI:SetBeaconObjId(playerid, elementid, objId)
```


## SetBeaconOffset [​](#setbeaconoffset)

`CustomUI:SetBeaconOffset(playerid, elementid, offsetX, offsetY, offsetZ, uiid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - offsetX: [**`number`**](../enums.md#lua_type) x偏移
  - offsetY: [**`number`**](../enums.md#lua_type) y偏移
  - offsetZ: [**`number`**](../enums.md#lua_type) z偏移

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置信标偏移量  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local bool = CustomUI:SetBeaconOffset(playerid, elementid, offsetX, offsetY, offsetZ)
```


## SetBeaconRadius [​](#setbeaconradius)

`CustomUI:SetBeaconRadius(playerid, elementid, radius, uiid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - radius: [**`number`**](../enums.md#lua_type) 半径

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置信标显示半径  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local bool = CustomUI:SetBeaconRadius(playerid, elementid, radius)
```


## GetBlockIcon [​](#getblockicon)

`CustomUI:GetBlockIcon(blockid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - blockid: [**`number / string`**](../enums.md#lua_type) 方块类型ID/预制ID

- 返回值及类型：
  - icon: [**`string`**](../enums.md#lua_type) 方块图标标识；无效返回""

- 该方法的其他说明：
  根据方块类型ID/预制ID生成方块图标标识字符串  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local icon = CustomUI:GetBlockIcon(200)

if icon and icon ~= "" then

    print("获取方块图标成功")

end
```


## SetBounceback [​](#setbounceback)

`CustomUI:SetBounceback(playerid, uiid, elementid, bOpen)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - uiid: [**`string`**](../enums.md#lua_type) 界面/元件ID
  - elementid: [**`string`**](../enums.md#lua_type) 界面/元件ID
  - bOpen: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置元件是否开启动画回弹。要求 elementid 为字符串、bOpen 为布尔值，否则返回 false；随后调用 UIEditorDef:setBounceback(elementid, bOpen)，只要该调用未返回 false 即返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置元件是否开启动画回弹
    local result = CustomUI:SetBounceback(Player:GetHostUin(), 1, "MyButton", true)
    print(result)
```


## SetColor [​](#setcolor)

`CustomUI:SetColor(objid, uiid, elementid, color)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包
- **调用限制**（1 条）：
- 🔁 **参数比较**（`[DevApiRType.CompareParam]`）：`{ 3 }` —— 同步消息按这些参数位做比较，与上一次相同则视为重复消息（`DataSycMgr:Init` 收集，`framework/mgr/datasycmgr.lua`）。

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家/对象ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - color: [**`number`**](../enums.md#lua_type) 颜色值(0xFFFFFF)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置指定文本元件的颜色  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = CustomUI:SetColor(Player:GetHostUin(),"7482986899365911542-22886","7482986899365911542-22886_1", "0xf44336")
```


## GetElementAttrValue [​](#getelementattrvalue)

`CustomUI:GetElementAttrValue(reportid, objid, elementid, attrIdx)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：客户端数据
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_CustomUI_GetElementAttrValue"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - reportid: [**`number`**](../enums.md#lua_type) 上报ID
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - elementid: [**`string`**](../enums.md#lua_type) 界面/元件ID
  - attrIdx: [**`number`**](../enums.md#lua_type) 要读取的元件属性序号（DevUI 属性索引）；取值见[枚举参考 · `ElementAttr`](../enums.md#cmpenv-elementattr)（共 27 项，如 `ElementAttr.Name`）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 上报结果；读取到的属性值经 reportid 回传主机，不包含在此返回值中

- 该方法的其他说明：
  获取界面元件的属性值并上报给主机。要求 elementid 为字符串、attrIdx 为数字，否则直接上报失败并返回 false；随后经 g_developerUI.devUINode 打开对应 UI 并读取该属性值，通过 DataSycMgr:ReportResultToHost(reportid, { value }) 把结果回传主机，返回其上报结果。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取界面元件的属性值并上报给主机
    local result = CustomUI:GetElementAttrValue(1, Player:GetHostUin(), "MyButton", 0)
    print(result)
```

**上报机制**

- `reportid` 由「客户端数据（ClientData）」机制注入，用于把结果回传主机。
- 参数非法（`elementid` 非字符串或 `attrIdx` 非数字）时**直接上报失败并返回 `false`**。
- 成功路径：经 `g_developerUI.devUINode:confirmUIOpen` 打开 UI 后读取属性值，并以 `ReportResultToHost(reportid, { value })` 回传。

```lua
-- reportid 由引擎注入，脚本侧通常无需手动传
CustomUI:GetElementAttrValue(reportid, 0, "my_element", 0)
```


## SetFloatDamageTxt [​](#setfloatdamagetxt)

`CustomUI:SetFloatDamageTxt(playerid, elementid, objid, text, color, offsetx, offsety, movex, movey, showtime, movex2, movey2, showtime2)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - objid: [**`number`**](../enums.md#lua_type) 对象ID
  - text: [**`string`**](../enums.md#lua_type) 文本
  - color: [**`number`**](../enums.md#lua_type) 颜色(可选)
  - offsetx: [**`number`**](../enums.md#lua_type) X偏移(可选)
  - offsety: [**`number`**](../enums.md#lua_type) Y偏移(可选)
  - movex: [**`number`**](../enums.md#lua_type) 移动X(可选)
  - movey: [**`number`**](../enums.md#lua_type) 移动Y(可选)
  - showtime: [**`number`**](../enums.md#lua_type) 显示时长(可选)
  - movex2: [**`number`**](../enums.md#lua_type) 移动X2(可选)
  - movey2: [**`number`**](../enums.md#lua_type) 移动Y2(可选)
  - showtime2: [**`number`**](../enums.md#lua_type) 显示时长2(可选)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  在对象屏幕坐标附近显示浮动伤害文本，并按参数播放移动/渐隐效果  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local bool = CustomUI:SetFloatDamageTxt(playerid, elementid, objid, text, color, offsetx, offsety, movex, movey, showtime, movex2, movey2, showtime2)
```


## SetFloatDamageTxtEx [​](#setfloatdamagetxtex)

`CustomUI:SetFloatDamageTxtEx(playerid, elementid, x, y, text, offsetx, offsety, movex, movey, showtime, movex2, movey2, showtime2)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - elementid: [**`string`**](../enums.md#lua_type) 界面/元件ID
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - text: [**`string`**](../enums.md#lua_type) 字符串内容
  - offsetx: [**`number`**](../enums.md#lua_type) 坐标/偏移分量
  - offsety: [**`number`**](../enums.md#lua_type) 坐标/偏移分量
  - movex: [**`number`**](../enums.md#lua_type) 坐标/偏移分量
  - movey: [**`number`**](../enums.md#lua_type) 坐标/偏移分量
  - showtime: [**`number`**](../enums.md#lua_type) 第一段显示时长（秒，默认 0.2）
  - movex2: [**`number`**](../enums.md#lua_type) 坐标/偏移分量
  - movey2: [**`number`**](../enums.md#lua_type) 坐标/偏移分量
  - showtime2: [**`number`**](../enums.md#lua_type) 第二段显示时长（秒，默认 0.5）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  在屏幕指定坐标弹出浮点伤害文本（Ex 版）。UIEditorDef 不存在时返回 false；否则在协程中把 x/y 按 UIFrameMgr 屏幕缩放换算后，依次设置文本、位置、显示并播放出现动画（30003），再按 showtime/movex/movey 播放位移动画（50002）、按 showtime2/movex2/movey2 播放第二段位移，最后播放消失动画（20001），成功返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 在屏幕指定坐标弹出浮点伤害文本（Ex 版）
    local result = CustomUI:SetFloatDamageTxtEx(Player:GetHostUin(), "MyButton", 0, 0, "文本内容", 0, 0, 0, 50, 0.2, 0, 50, 0.5)
    print(result)
```

**参数**

| 参数 | 默认 | 说明 |
| --- | --- | --- |
| elementid | — | 承载伤害文本的元件ID |
| x / y | — | 屏幕坐标（内部按 `UIFrameMgr` 缩放换算） |
| text | — | 显示的文本 |
| offsetx / offsety | 0 | 相对坐标偏移 |
| movex / movey | 0 | 第一段位移量 |
| showtime | 0.2 | 第一段显示时长（秒） |
| movex2 / movey2 | 0 | 第二段位移量 |
| showtime2 | 0.5 | 第二段显示时长（秒） |

> ⚠️ 动画在 `threadpool:work` 协程中播放：出现(30003) → 位移(50002) → 第二段位移(50002) → 消失(20001)。传入的 `x`/`y` 会被 `UIFrameMgr:GetScreenScaleX/Y` 除算。

```lua
CustomUI:SetFloatDamageTxtEx(0, "dmg_txt", 500, 300, "999", 0, 0, 0, -100, 0.2, 0, 0, 0.5)
```


## SetFontSize [​](#setfontsize)

`CustomUI:SetFontSize(objid, uiid, elementid, size)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包
- **调用限制**（1 条）：
- 🔁 **参数比较**（`[DevApiRType.CompareParam]`）：`{ 3 }` —— 同步消息按这些参数位做比较，与上一次相同则视为重复消息（`DataSycMgr:Init` 收集，`framework/mgr/datasycmgr.lua`）。

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家/对象ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - size: [**`number`**](../enums.md#lua_type) 字体大小

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置指定文本元件的字体大小  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = CustomUI:SetFontSize(Player:GetHostUin(),"7482986899365911542-22886","7482986899365911542-22886_2", 20)
```


## GetHorsePreviewIcon [​](#gethorsepreviewicon)

`CustomUI:GetHorsePreviewIcon(horseid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - horseid: [**`number`**](../enums.md#lua_type) 坐骑ID

- 返回值及类型：
  - result: [**`string`**](../enums.md#lua_type) 返回获取到的坐骑预览图标（类型：string）

- 该方法的其他说明：
  根据坐骑ID生成「坐骑预览图标」资源标识字符串。要求 horseid 为数字，否则返回空串；返回图标类型常量 DEVUI_ICONRES_TYPE_HORSEPRE 与 horseid 以 "_" 拼接的字符串。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据坐骑ID生成「坐骑预览图标」资源标识字符串
    local result = CustomUI:GetHorsePreviewIcon(1)
    print(result)
```


## GetItemIcon [​](#getitemicon)

`CustomUI:GetItemIcon(itemid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - itemid: [**`number / string`**](../enums.md#lua_type) 道具类型ID/预制ID

- 返回值及类型：
  - icon: [**`string`**](../enums.md#lua_type) 道具图标标识；失败返回""

- 该方法的其他说明：
  根据道具类型ID/预制ID获取道具图标  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local icon = CustomUI:GetItemIcon(12004)

if icon and icon ~= "" then

    print("获取图标成功")

end
```


## SetLoaderModel [​](#setloadermodel)

`CustomUI:SetLoaderModel(playerid, uiid, elementid, modleName)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：主机与客户端（源码首个 `ishost` 由框架自动传 `true`，开发者无需传）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - modleName: [**`string`**](../enums.md#lua_type) 模型名称(如ItemInstance_xxx/avator_xxx等) stance

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置装载器元件显示的模型（支持按约定格式解析模型来源）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = CustomUI:SetLoaderModel(Player:GetHostUin(),"7482986899365911542-22886","7482986899365911542-22886_5", "mob_3419")
```


## SetLoaderModelAct [​](#setloadermodelact)

`CustomUI:SetLoaderModelAct(playerid, uiid, elementid, animid, playmode, speed)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - animid: [**`number / string`**](../enums.md#lua_type) 动画ID
  - playmode: [**`number`**](../enums.md#lua_type) 播放模式(AnimMode) AnimMode；取值见[枚举参考 · `AnimMode`](../enums.md#cmpenv-animmode)（共 4 项，如 `AnimMode.Loop`）
  - speed: [**`number`**](../enums.md#lua_type) 播放速度(0~1)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置装载器元件模型播放的动画  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = CustomUI:SetLoaderModelAct(Player:GetHostUin(),"7482986899365911542-22886","7482986899365911542-22886_5", "100100", AnimMode.Default,1)
```


## SetLoaderModelDir [​](#setloadermodeldir)

`CustomUI:SetLoaderModelDir(playerid, uiid, elementid, yaw)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - yaw: [**`number`**](../enums.md#lua_type) 水平角度(角度制)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置装载器元件模型的水平旋转角度  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = CustomUI:SetLoaderModelDir(Player:GetHostUin(),"7482986899365911542-22886","7482986899365911542-22886_5", 90)
```


## SetLoaderModelPosition [​](#setloadermodelposition)

`CustomUI:SetLoaderModelPosition(playerid, uiid, elementid, x, y, z)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - x: [**`number`**](../enums.md#lua_type) x坐标
  - y: [**`number`**](../enums.md#lua_type) y坐标
  - z: [**`number`**](../enums.md#lua_type) z坐标

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置装载器元件模型的位置坐标  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = CustomUI:SetLoaderModelPosition(Player:GetHostUin(),"7482986899365911542-22886","7482986899365911542-22886_5", 100, 200, 300)
```


## SetLoaderModelScale [​](#setloadermodelscale)

`CustomUI:SetLoaderModelScale(playerid, uiid, elementid, modlescale)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包
- **调用限制**（1 条）：
- 🔁 **参数比较**（`[DevApiRType.CompareParam]`）：`{ 3 }` —— 同步消息按这些参数位做比较，与上一次相同则视为重复消息（`DataSycMgr:Init` 收集，`framework/mgr/datasycmgr.lua`）。

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - modlescale: [**`number`**](../enums.md#lua_type) 缩放大小

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置装载器元件模型缩放大小  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = CustomUI:SetLoaderModelScale(Player:GetHostUin(),"7482986899365911542-22886","7482986899365911542-22886_5", 1.5)
```


## GetMonsterIcon [​](#getmonstericon)

`CustomUI:GetMonsterIcon(actorid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - actorid: [**`number / string`**](../enums.md#lua_type) 生物类型ID/预制ID

- 返回值及类型：
  - icon: [**`string`**](../enums.md#lua_type) 生物图标标识；无效返回""

- 该方法的其他说明：
  根据生物类型ID/预制ID生成生物图标标识字符串  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local icon = CustomUI:GetMonsterIcon(3400)

if icon and icon ~= "" then

    print("获取怪物图标成功")

end
```


## GetMonsterObjIcon [​](#getmonsterobjicon)

`CustomUI:GetMonsterObjIcon(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID

- 返回值及类型：
  - icon: [**`string`**](../enums.md#lua_type) 生物图标标识；无效返回""

- 该方法的其他说明：
  根据生物对象ID获取对应的生物图标标识字符串  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local obj = GameObject:CreatePrefabInst("r1_7482990429829028854_22890", nil, 10,8,10)

if obj then

    local icon = CustomUI:GetMonsterObjIcon(obj:GetId())

    if icon and icon ~= "" then

        print("获取怪物图标成功")

    end

end
```


## GetPlayerByUin [​](#getplayerbyuin)

`CustomUI:GetPlayerByUin(objid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家账号 Uin（迷你号）

- 返回值及类型：
  - result: [**`table/nil`**](../enums.md#lua_type) 查找到的玩家对象；CustomUIApi 未初始化或返回码非 ErrorCode.OK 时返回 nil

- 该方法的其他说明：
  根据玩家账号（Uin）获取对应的玩家对象。内部转调 CustomUIApi:getPlayerByUin(objid)，仅当返回码为 ErrorCode.OK 时返回该玩家对象；CustomUIApi 未初始化或查找失败时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据玩家账号（Uin）获取对应的玩家对象
    local result = CustomUI:GetPlayerByUin(0)
    print(result)
```

**说明**

- `objid` 实为**玩家账号（Uin）**，内部转调 `CustomUIApi:getPlayerByUin(objid)`。
- 仅当返回码 `ret == ErrorCode.OK` 时返回玩家对象，否则返回 `nil`（`CustomUIApi` 未初始化时直接返回 `nil`）。

```lua
local player = CustomUI:GetPlayerByUin(30000999)
if player then
    -- 已取得玩家对象
end
```


## SetPosition [​](#setposition)

`CustomUI:SetPosition(objid, uiid, elementid, x, y)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包
- **调用限制**（2 条）：
- 🔁 **参数比较**（`[DevApiRType.CompareParam]`）：`{ 3 }` —— 同步消息按这些参数位做比较，与上一次相同则视为重复消息（`DataSycMgr:Init` 收集，`framework/mgr/datasycmgr.lua`）。
- 🔁 **比较参数重置**（`[DevApiRType.ResetCompareParam]`）：`{ 3, "SetRelationPosition", "SmoothMoveTo", "SmoothMoveBy" }` —— 首项为本方法，其余是同一服务下的方法名；`datasycmgr` 会把方法名换成消息 ID 再登记。

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家/对象ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - x: [**`number`**](../enums.md#lua_type) X坐标值
  - y: [**`number`**](../enums.md#lua_type) Y坐标值

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置指定元件在界面上的坐标位置  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = CustomUI:SetPosition(Player:GetHostUin(),"7482986899365911542-22886","7482986899365911542-22886_1", 600, 200)
```


## SetPositionBandBlock [​](#setpositionbandblock)

`CustomUI:SetPositionBandBlock(objid, uiid, elementid, blockPos)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - uiid: [**`string`**](../enums.md#lua_type) 界面/元件ID
  - elementid: [**`string`**](../enums.md#lua_type) 界面/元件ID
  - blockPos: [**`table`**](../enums.md#lua_type) 目标波段方块坐标表 { x=, y=, z= }（源码把三分量各乘以 100 后传给引擎）

- 参数结构说明：

  **`blockPos`**

  `blockPos` 为绑定的方块坐标：

  | 键 | 类型 | 说明 |
  | --- | --- | --- |
  | `x` / `y` / `z` | number | 方块整数坐标 |

  ```lua
  CustomUI:SetPositionBandBlock(Player:GetHostUin(), 1, "MyPanel", { x = 0, y = 50, z = 0 })
  ```

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 定位是否成功（转调 setElementPositionBindActor 的结果）；参数非法返回 false

- 该方法的其他说明：
  让界面元件按世界坐标绑定到指定波段方块位置。要求 elementid 为字符串、blockPos 为含 x/y/z 数值的表，否则返回 false；校验通过后把分量各乘以 100，转调 UIEditorDef:setElementPositionBindActor(elementid, nil, temp)（角色参数为 nil）完成定位，返回其执行结果。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 让界面元件按世界坐标绑定到指定波段方块位置
    local result = CustomUI:SetPositionBandBlock(Player:GetHostUin(), 1, "MyButton", { x = 0, y = 0, z = 0 })
    print(result)
```

**参数**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| objid | number | 对象ID（源码未使用） |
| uiid | string | 界面ID |
| elementid | string | 元件ID |
| blockPos | table | 目标波段方块坐标表 `{ x=, y=, z= }`，源码会乘以 100 |

> ⚠️ 源码把 `blockPos` 乘以 100 后以 **`actorId = nil`** 调用 `setElementPositionBindActor`，即按世界坐标定位元件。

```lua
CustomUI:SetPositionBandBlock(0, "", "my_element", { x = 100, y = 0, z = 200 })
```


## SetPositionBindActor [​](#setpositionbindactor)

`CustomUI:SetPositionBindActor(objid, uiid, elementid, actorId, offset)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - uiid: [**`string`**](../enums.md#lua_type) 界面/元件ID
  - elementid: [**`string`**](../enums.md#lua_type) 界面/元件ID
  - actorId: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - offset: [**`table`**](../enums.md#lua_type) 相对角色的位置偏移表 { x=, y=, z= }（源码把三分量各乘以 100 后传给引擎）

- 参数结构说明：

  **`offset`**

  `offset` 为相对绑定对象的偏移量（单位：格）：

  ```lua
  CustomUI:SetPositionBindActor(Player:GetHostUin(), 1, "MyPanel", Player:GetHostUin(), { x = 0, y = 2, z = 0 })
  ```

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 绑定是否成功（转调 setElementPositionBindActor 的结果）；参数非法返回 false

- 该方法的其他说明：
  让界面元件跟随指定角色移动（位置绑定）。要求 elementid 为字符串、actorId 为数字、offset 为含 x/y/z 数值的表，否则返回 false；校验通过后把 offset 三个分量各乘以 100，转调 UIEditorDef:setElementPositionBindActor(elementid, actorId, temp) 完成绑定，返回其执行结果。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 让界面元件跟随指定角色移动（位置绑定）
    local result = CustomUI:SetPositionBindActor(Player:GetHostUin(), 1, "MyButton", Player:GetHostUin(), { x = 0, y = 0, z = 0 })
    print(result)
```

**参数**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| objid | number | 对象ID（源码未使用） |
| uiid | string | 界面ID |
| elementid | string | 元件ID |
| actorId | number | 要绑定的角色ID |
| offset | table | 相对角色的偏移表 `{ x=, y=, z= }`，源码会乘以 100 |

> ⚠️ `offset` 为**必填表**（含 x/y/z 数值），否则直接返回 `false`；绑定后元件将跟随 `actorId` 移动。

```lua
CustomUI:SetPositionBindActor(0, "", "my_element", 1001, { x = 0, y = 1, z = 0 })
```


## SetProgressBarData [​](#setprogressbardata)

`CustomUI:SetProgressBarData(playerid, uiid, elementid, min, max, value)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包
- **调用限制**（2 条）：
- 🔁 **参数比较**（`[DevApiRType.CompareParam]`）：`{ 3 }` —— 同步消息按这些参数位做比较，与上一次相同则视为重复消息（`DataSycMgr:Init` 收集，`framework/mgr/datasycmgr.lua`）。
- 🔁 **比较参数重置**（`[DevApiRType.ResetCompareParam]`）：`{ 3, "SetProgressBarValue", "SmoothIncreaseProgress" }` —— 首项为本方法，其余是同一服务下的方法名；`datasycmgr` 会把方法名换成消息 ID 再登记。

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - uiid: [**`string`**](../enums.md#lua_type) 界面/元件ID
  - elementid: [**`string`**](../enums.md#lua_type) 界面/元件ID
  - min: [**`number`**](../enums.md#lua_type) 进度条最小值（须小于 max，否则返回 false）
  - max: [**`number`**](../enums.md#lua_type) 进度条最大值（须大于 min）
  - value: [**`number`**](../enums.md#lua_type) 进度条当前值（源码会 clamp 到 [min, max]）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置进度栏的最小值、最大值与当前值。要求 elementid 为字符串且 min/max/value 均为数字、min<max，否则返回 false；随后把 value 收敛（clamp）到 [min, max]，依次调用 UIEditorDef:setProgressBarValue(elementid, 0, min)、(elementid, 1, max)、(elementid, 2, value)，三者均成功才返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置进度栏的最小值、最大值与当前值
    local result = CustomUI:SetProgressBarData(Player:GetHostUin(), 1, "MyButton", 0, 100, 0)
    print(result)
```

**行为**

- `value` 会被 `clamp` 到 `[min, max]`。
- 依次调用 `setProgressBarValue(elementid, 0, min)`、`(elementid, 1, max)`、`(elementid, 2, value)`，三者都成功才返回 `true`。
- 要求 `min < max`，否则返回 `false`。

```lua
CustomUI:SetProgressBarData(0, "", "my_progress", 0, 100, 60)
```


## SetProgressBarResId [​](#setprogressbarresid)

`CustomUI:SetProgressBarResId(playerid, uiid, elementid, itype, url)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - itype: [**`number`**](../enums.md#lua_type) 类型枚举(ProgressImg) ProgressImg；取值见[枚举参考 · `ProgressImg`](../enums.md#cmpenv-progressimg)（共 2 项，如 `ProgressImg.Background`）
  - url: [**`string`**](../enums.md#lua_type) 图片资源ID

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置进度条元件的纹理资源（背景/进度等，按类型枚举生效）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = CustomUI:SetProgressBarResId(Player:GetHostUin(), "7482986899365911542-22886", "7482986899365911542-22886_7", ProgressImg.Background, 10100)
```


## GetProgressBarValue [​](#getprogressbarvalue)

`CustomUI:GetProgressBarValue(reportid, playerid, uiid, elementid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：客户端数据

- 参数及类型：
  - reportid: [**`number`**](../enums.md#lua_type) 上报ID
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否上报成功

- 该方法的其他说明：
  获取进度条元件的最小值/最大值/当前值，并通过reportid上报给主机  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local min,max,value = CustomUI:GetProgressBarValue(Player:GetHostUin(), "7482986899365911542-22886","7482986899365911542-22886_7")
```


## SetProgressBarValue [​](#setprogressbarvalue)

`CustomUI:SetProgressBarValue(playerid, uiid, elementid, itype, value)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包
- **调用限制**（2 条）：
- 🔁 **参数比较**（`[DevApiRType.CompareParam]`）：`{ 3 }` —— 同步消息按这些参数位做比较，与上一次相同则视为重复消息（`DataSycMgr:Init` 收集，`framework/mgr/datasycmgr.lua`）。
- 🔁 **比较参数重置**（`[DevApiRType.ResetCompareParam]`）：`{ 3, "SetProgressBarData", "SmoothIncreaseProgress" }` —— 首项为本方法，其余是同一服务下的方法名；`datasycmgr` 会把方法名换成消息 ID 再登记。

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - itype: [**`number`**](../enums.md#lua_type) 类型枚举(ProgressVal) ProgressVal；取值见[枚举参考 · `ProgressVal`](../enums.md#cmpenv-progressval)（共 4 项，如 `ProgressVal.Current`）
  - value: [**`number`**](../enums.md#lua_type) 设定值

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置进度条元件的数值（最小/最大/当前等，按类型枚举生效）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = CustomUI:SetProgressBarValue(Player:GetHostUin(), "7482986899365911542-22886","7482986899365911542-22886_7", ProgressVal.Current, 100)
```


## SetRelationPosition [​](#setrelationposition)

`CustomUI:SetRelationPosition(playerid, uiid, elementid, v, xOffset, xUnits, h, yOffset, yUnits)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包
- **调用限制**（2 条）：
- 🔁 **参数比较**（`[DevApiRType.CompareParam]`）：`{ 3 }` —— 同步消息按这些参数位做比较，与上一次相同则视为重复消息（`DataSycMgr:Init` 收集，`framework/mgr/datasycmgr.lua`）。
- 🔁 **比较参数重置**（`[DevApiRType.ResetCompareParam]`）：`{ 3, "SetPosition", "SmoothMoveBy", "SmoothMoveTo" }` —— 首项为本方法，其余是同一服务下的方法名；`datasycmgr` 会把方法名换成消息 ID 再登记。

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - v: [**`number`**](../enums.md#lua_type) 水平偏移枚举(HorizontalOffset) HorizontalOffset；取值见[枚举参考 · `HorizontalOffset`](../enums.md#cmpenv-horizontaloffset)（共 3 项，如 `HorizontalOffset.Left`）
  - xOffset: [**`number`**](../enums.md#lua_type) X偏移值
  - xUnits: [**`number`**](../enums.md#lua_type) 单位枚举(PixelUnits) PixelUnits；取值见[枚举参考 · `PixelUnits`](../enums.md#cmpenv-pixelunits)（共 2 项，如 `PixelUnits.Percentage`）
  - h: [**`number`**](../enums.md#lua_type) 垂直偏移枚举(VerticalOffset) VerticalOffset；取值见[枚举参考 · `VerticalOffset`](../enums.md#cmpenv-verticaloffset)（共 3 项，如 `VerticalOffset.Top`）
  - yOffset: [**`number`**](../enums.md#lua_type) Y偏移值
  - yUnits: [**`number`**](../enums.md#lua_type) 单位枚举(PixelUnits) PixelUnits；取值见[枚举参考 · `PixelUnits`](../enums.md#cmpenv-pixelunits)（共 2 项，如 `PixelUnits.Percentage`）

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置元件相对锚点/单位的偏移位置  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = CustomUI:SetRelationPosition(Player:GetHostUin(), "7482986899365911542-22886", "7482986899365911542-22886_1", HorizontalOffset.Left, 10, PixelUnits.Percentage, VerticalOffset.Top, 10, PixelUnits.Percentage)
```


## SetRelationSize [​](#setrelationsize)

`CustomUI:SetRelationSize(playerid, uiid, elementid, width, widthUnits, height, heightUnits)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包
- **调用限制**（2 条）：
- 🔁 **参数比较**（`[DevApiRType.CompareParam]`）：`{ 3 }` —— 同步消息按这些参数位做比较，与上一次相同则视为重复消息（`DataSycMgr:Init` 收集，`framework/mgr/datasycmgr.lua`）。
- 🔁 **比较参数重置**（`[DevApiRType.ResetCompareParam]`）：`{ 3, "SetSize", "SetScale", "SmoothScaleBy", "SmoothScaleTo" }` —— 首项为本方法，其余是同一服务下的方法名；`datasycmgr` 会把方法名换成消息 ID 再登记。

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - width: [**`number`**](../enums.md#lua_type) 宽度值
  - widthUnits: [**`number`**](../enums.md#lua_type) 单位枚举(PixelUnits) PixelUnits；取值见[枚举参考 · `PixelUnits`](../enums.md#cmpenv-pixelunits)（共 2 项，如 `PixelUnits.Percentage`）
  - height: [**`number`**](../enums.md#lua_type) 高度值
  - heightUnits: [**`number`**](../enums.md#lua_type) 单位枚举(PixelUnits) PixelUnits；取值见[枚举参考 · `PixelUnits`](../enums.md#cmpenv-pixelunits)（共 2 项，如 `PixelUnits.Percentage`）

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置元件相对单位的宽高大小  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = CustomUI:SetRelationSize(Player:GetHostUin(), "7482986899365911542-22886","7482986899365911542-22886_7", 100, PixelUnits.Percentage, 100, PixelUnits.Percentage)
```


## GetRoleHeadIcon [​](#getroleheadicon)

`CustomUI:GetRoleHeadIcon(playerid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID

- 返回值及类型：
  - icon: [**`string`**](../enums.md#lua_type) 头像图标标识

- 该方法的其他说明：
  根据玩家ID生成默认头像图标标识字符串  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local icon = CustomUI:GetRoleHeadIcon(Player:GetHostUin())

if icon and icon ~= "" then

    print("获取角色头像成功")

end
```


## GetRoleIcon [​](#getroleicon)

`CustomUI:GetRoleIcon(playerid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID

- 返回值及类型：
  - icon: [**`string`**](../enums.md#lua_type) 角色图标标识；失败返回nil

- 该方法的其他说明：
  获取玩家当前角色的图标标识字符串  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local icon = CustomUI:GetRoleIcon(Player:GetHostUin())

if icon and icon ~= "" then

    print("获取角色图标成功")

end
```


## SetScale [​](#setscale)

`CustomUI:SetScale(objid, uiid, elementid, x, y)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家/对象ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - x: [**`number`**](../enums.md#lua_type) X缩放
  - y: [**`number`**](../enums.md#lua_type) Y缩放

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置指定元件的缩放比例  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = CustomUI:SetScale(Player:GetHostUin(),"7482986899365911542-22886","7482986899365911542-22886_1", 2, 2)
```


## GetScreenSize [​](#getscreensize)

`CustomUI:GetScreenSize(reportid, playerid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：客户端数据

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID

- 返回值及类型：
  - Width: [**`number`**](../enums.md#lua_type) 屏幕宽度
  - Height: [**`number`**](../enums.md#lua_type) 屏幕高度

- 该方法的其他说明：
  获取客机屏幕分辨率  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local width, height = CustomUI:GetScreenSize(Player:GetHostUin())
```


## EnableSetGunMagazine [​](#enablesetgunmagazine)

`CustomUI:EnableSetGunMagazine(playerid, b)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - b: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  开关「设置枪械弹匣」功能。直接调用全局函数 EnableSetGunMagazine(b) 并恒返回 true（源码不校验 b 的类型）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 开关「设置枪械弹匣」功能
    local result = CustomUI:EnableSetGunMagazine(Player:GetHostUin(), true)
    print(result)
```


## GetShortcutIcon [​](#getshortcuticon)

`CustomUI:GetShortcutIcon(playerid, ix)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - ix: [**`number`**](../enums.md#lua_type) 快捷栏索引(1-8)

- 返回值及类型：
  - icon: [**`string`**](../enums.md#lua_type) 道具图标标识；失败返回nil

- 该方法的其他说明：
  获取玩家快捷栏指定格子的道具图标标识字符串  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local icon = CustomUI:GetShortcutIcon(Player:GetHostUin(), 1)
```


## SetSize [​](#setsize)

`CustomUI:SetSize(objid, uiid, elementid, width, height)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包
- **调用限制**（2 条）：
- 🔁 **参数比较**（`[DevApiRType.CompareParam]`）：`{ 3 }` —— 同步消息按这些参数位做比较，与上一次相同则视为重复消息（`DataSycMgr:Init` 收集，`framework/mgr/datasycmgr.lua`）。
- 🔁 **比较参数重置**（`[DevApiRType.ResetCompareParam]`）：`{ 3, "SetRelationSize", "SetScale", "SmoothScaleBy", "SmoothScaleTo" }` —— 首项为本方法，其余是同一服务下的方法名；`datasycmgr` 会把方法名换成消息 ID 再登记。

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家/对象ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - width: [**`number`**](../enums.md#lua_type) 元件宽度
  - height: [**`number`**](../enums.md#lua_type) 元件高度

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置指定元件的尺寸（宽高）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = CustomUI:SetSize(Player:GetHostUin(),"7482986899365911542-22886","7482986899365911542-22886_3", 200, 100)
```


## GetSkinDefIcon [​](#getskindeficon)

`CustomUI:GetSkinDefIcon(skinid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - skinid: [**`number`**](../enums.md#lua_type) 数值

- 返回值及类型：
  - result: [**`string`**](../enums.md#lua_type) 返回获取到的皮肤定义图标（类型：string）

- 该方法的其他说明：
  根据皮肤ID生成「皮肤定义图标」资源标识字符串。要求 skinid 为数字，否则返回空串；返回图标类型常量 DEVUI_ICONRES_TYPE_ROLESKIN 与 skinid 以 "_" 拼接的字符串。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据皮肤ID生成「皮肤定义图标」资源标识字符串
    local result = CustomUI:GetSkinDefIcon(1001)
    print(result)
```


## GetSkinPreviewIcon [​](#getskinpreviewicon)

`CustomUI:GetSkinPreviewIcon(skinid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - skinid: [**`number`**](../enums.md#lua_type) 数值

- 返回值及类型：
  - result: [**`string`**](../enums.md#lua_type) 返回获取到的皮肤预览图标（类型：string）

- 该方法的其他说明：
  根据皮肤ID生成「皮肤预览图标」资源标识字符串。要求 skinid 为数字，否则返回空串；返回图标类型常量 DEVUI_ICONRES_TYPE_SKINPRE 与 skinid 以 "_" 拼接的字符串。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据皮肤ID生成「皮肤预览图标」资源标识字符串
    local result = CustomUI:GetSkinPreviewIcon(1001)
    print(result)
```


## SetSliderBarImg [​](#setsliderbarimg)

`CustomUI:SetSliderBarImg(playerid, uiid, elementid, url)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包
- **调用限制**（1 条）：
- 🔁 **参数比较**（`[DevApiRType.CompareParam]`）：`{ 3 }` —— 同步消息按这些参数位做比较，与上一次相同则视为重复消息（`DataSycMgr:Init` 收集，`framework/mgr/datasycmgr.lua`）。

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - url: [**`string`**](../enums.md#lua_type) 图片资源ID/链接

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置滑动条/滑动列表滑块的图案资源  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = CustomUI:SetSliderBarImg(Player:GetHostUin(), "7482986899365911542-22886","7482986899365911542-22886_6", 10100)
```


## SetSliderDir [​](#setsliderdir)

`CustomUI:SetSliderDir(playerid, uiid, elementid, dir)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包
- **调用限制**（1 条）：
- 🔁 **参数比较**（`[DevApiRType.CompareParam]`）：`{ 3 }` —— 同步消息按这些参数位做比较，与上一次相同则视为重复消息（`DataSycMgr:Init` 收集，`framework/mgr/datasycmgr.lua`）。

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - dir: [**`number`**](../enums.md#lua_type) 滑动方式(0仅左右/1仅上下/2自由滑动)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置滑动列表的滑动方向限制  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = CustomUI:SetSliderDir(Player:GetHostUin(), "7482986899365911542-22886","7482986899365911542-22886_6", 1)
```


## SetSpineAnimID [​](#setspineanimid)

`CustomUI:SetSpineAnimID(playerid, uiid, elementid, animid, animindex, playmode)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - animid: [**`number`**](../enums.md#lua_type) 内置动画ID
  - animindex: [**`number`**](../enums.md#lua_type) 动画序列
  - playmode: [**`number`**](../enums.md#lua_type) 播放模式(ViedoPlayMode) ViedoPlayMode；取值见[枚举参考 · `ViedoPlayMode`](../enums.md#cmpenv-viedoplaymode)（共 2 项，如 `ViedoPlayMode.Repeat`）

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置动画元件的动画ID/序列/播放模式  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = CustomUI:SetSpineAnimID(Player:GetHostUin(),"7482986899365911542-22886","7482986899365911542-22886_4", 10052, 1, ViedoPlayMode.Repeat)
```


## SetSpineTouch [​](#setspinetouch)

`CustomUI:SetSpineTouch(playerid, uiid, elementid, bOpen)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - uiid: [**`string`**](../enums.md#lua_type) 界面/元件ID
  - elementid: [**`string`**](../enums.md#lua_type) 界面/元件ID
  - bOpen: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置 Spine（骨骼动画）元件是否可点击触摸。要求 elementid 为字符串、bOpen 为布尔值，否则返回 false；随后调用 UIEditorDef:setSpineTouch(elementid, bOpen)，只要该调用未返回 false 即返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置 Spine（骨骼动画）元件是否可点击触摸
    local result = CustomUI:SetSpineTouch(Player:GetHostUin(), 1, "MyButton", true)
    print(result)
```


## SetState [​](#setstate)

`CustomUI:SetState(objid, uiid, pageIndex, easeType, time)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包
- **调用限制**（1 条）：
- 🔁 **比较参数重置**（`[DevApiRType.ResetCompareParam]`）：`{ 3 }` —— 首项为本方法，其余是同一服务下的方法名；`datasycmgr` 会把方法名换成消息 ID 再登记。

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家/对象ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - pageIndex: [**`string`**](../enums.md#lua_type) 状态ID
  - easeType: [**`number`**](../enums.md#lua_type) 缓动类型(Easing)(可选) Easing；取值见[枚举参考 · `Easing`](../enums.md#cmpenv-easing)（共 33 项，如 `Easing.Linear`）
  - time: [**`number`**](../enums.md#lua_type) 过渡时长(可选)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置界面状态，可指定缓动类型与过渡时长  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = CustomUI:SetState(Player:GetHostUin(),"7482986899365911542-22886","7482986899365911542-22886-状态2", Easing.Linear, 1)
```


## GetStatusIcon [​](#getstatusicon)

`CustomUI:GetStatusIcon(buffid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - buffid: [**`number / string`**](../enums.md#lua_type) 状态ID/预制ID

- 返回值及类型：
  - icon: [**`string`**](../enums.md#lua_type) 状态图标标识；无效返回""或nil

- 该方法的其他说明：
  根据状态ID/预制ID获取状态图标标识字符串  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local icon = CustomUI:GetStatusIcon(4001)

if icon and icon ~= "" then

    print("获取状态图标成功")

end
```


## SetSysSettingBtnVisible [​](#setsyssettingbtnvisible)

`CustomUI:SetSysSettingBtnVisible(objid, visible)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_CustomUI_SetSysSettingBtnVisible"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - visible: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置系统设置按钮是否可见。要求 visible 为布尔值，否则返回 false；随后转调 UIEditorDef:SetSysSettingBtnVisible(visible)，返回其执行结果。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置系统设置按钮是否可见
    local result = CustomUI:SetSysSettingBtnVisible(Player:GetHostUin(), true)
    print(result)
```


## SetText [​](#settext)

`CustomUI:SetText(objid, uiid, elementid, text, animid, time, mode, exstr)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：主机与客户端（源码首个 `ishost` 由框架自动传 `true`，开发者无需传）
- **调用限制**（1 条）：
- 🔁 **参数比较**（`[DevApiRType.CompareParam]`）：`{ 3, 5 }` —— 同步消息按这些参数位做比较，与上一次相同则视为重复消息（`DataSycMgr:Init` 收集，`framework/mgr/datasycmgr.lua`）。

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家/对象ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - text: [**`string`**](../enums.md#lua_type) 文本内容
  - animid: [**`number`**](../enums.md#lua_type) 动画ID(可选)
  - time: [**`number`**](../enums.md#lua_type) 动画时长(可选)
  - mode: [**`number`**](../enums.md#lua_type) 播放模式(可选)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置指定文本元件的内容，可选带动画效果（打字机等）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

-- objid / uiid / elementid / text / animid / time / mode / exstr
CustomUI:SetText(playerid, 1, "MyText", "分数：100", 0, 0, 0, "")
```


## SetTexture [​](#settexture)

`CustomUI:SetTexture(objid, uiid, elementid, url)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包
- **调用限制**（1 条）：
- 🔁 **参数比较**（`[DevApiRType.CompareParam]`）：`{ 3 }` —— 同步消息按这些参数位做比较，与上一次相同则视为重复消息（`DataSycMgr:Init` 收集，`framework/mgr/datasycmgr.lua`）。

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家/对象ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - url: [**`string`**](../enums.md#lua_type) 图案纹理ID

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置指定元件的图案纹理（使用纹理资源ID）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = CustomUI:SetTexture(Player:GetHostUin(),"7482986899365911542-22886","7482986899365911542-22886_3", "0_10103")
```


## GetUIViewAttrValue [​](#getuiviewattrvalue)

`CustomUI:GetUIViewAttrValue(reportid, objid, uiid, attrIdx)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：客户端数据
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_CustomUI_GetUIViewAttrValue"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - reportid: [**`number`**](../enums.md#lua_type) 上报ID
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - uiid: [**`string`**](../enums.md#lua_type) 界面/元件ID
  - attrIdx: [**`number`**](../enums.md#lua_type) 要读取的界面视图属性序号（DevUI 属性索引）；取值见[枚举参考 · `ElementAttr`](../enums.md#cmpenv-elementattr)（共 27 项，如 `ElementAttr.Name`）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 上报结果；读取到的视图属性值经 reportid 回传主机，不包含在此返回值中

- 该方法的其他说明：
  获取整个界面视图的属性值并上报给主机。要求 uiid 为字符串、attrIdx 为数字，否则直接上报失败并返回 false；随后经 g_developerUI.devUINode 打开对应界面并读取视图属性值，通过 DataSycMgr:ReportResultToHost(reportid, { value }) 把结果回传主机，返回其上报结果。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取整个界面视图的属性值并上报给主机
    local result = CustomUI:GetUIViewAttrValue(1, Player:GetHostUin(), 1, 0)
    print(result)
```

**上报机制**

- `reportid` 由「客户端数据（ClientData）」机制注入，用于把结果回传主机。
- 参数非法（`uiid` 非字符串或 `attrIdx` 非数字）时**直接上报失败并返回 `false`**。
- 与 `GetElementAttrValue` 的区别：本方法读取的是**整个界面视图**的属性（`uiid`），而非单个元件（`elementid`）。

```lua
-- reportid 由引擎注入，脚本侧通常无需手动传
CustomUI:GetUIViewAttrValue(reportid, 0, "my_ui", 0)
```


## SetUrlIcon [​](#seturlicon)

`CustomUI:SetUrlIcon(objid, uiid, elementid, url)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_InternalApi"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - uiid: [**`string`**](../enums.md#lua_type) 界面/元件ID
  - elementid: [**`string`**](../enums.md#lua_type) 界面/元件ID
  - url: [**`string`**](../enums.md#lua_type) 链接地址

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置链接图标。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置链接图标
    local result = CustomUI:SetUrlIcon(Player:GetHostUin(), 1, "MyImage", "textures/ui/icon.png")
    print(result)
```


## IsValidTarget [​](#isvalidtarget)

`CustomUI:IsValidTarget(objid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 待校验的目标账号 Uin 或对象ID

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回布尔值（true/false）表示判定结果

- 该方法的其他说明：
  判断传入的目标账号/对象是否有效。内部转调 CustomUIApi:isValidTarget(objid)，返回码为 ErrorCode.OK 时返回 true，否则返回 false；CustomUIApi 未初始化时直接返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 判断传入的目标账号/对象是否有效
    local result = CustomUI:IsValidTarget(0)
    print(result)
```


## CreateElement [​](#createelement)

`CustomUI:CreateElement(playerid, uiid, elementType, widget3DObjId)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：主机与客户端（源码首个 `ishost` 由框架自动传 `true`，开发者无需传）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementType: [**`number`**](../enums.md#lua_type) 元件类型枚举(ElementType) ElementType；取值见[枚举参考 · `ElementType`](../enums.md#cmpenv-elementtype)（共 6 项，如 `ElementType.Texture`）

- 返回值及类型：
  - elementid: [**`string`**](../enums.md#lua_type) 新建元件ID；失败返回nil/false

- 该方法的其他说明：
  动态创建元件并返回新元件ID，创建元件的子节点用 A.B 操作。  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local id = CustomUI:CreateElement(Player:GetHostUin(), "7482986899365911542-22886",ElementType.Texture)

if id ~= nil then

    print("创建元件成功")

end
```


## CloneElement [​](#cloneelement)

`CustomUI:CloneElement(playerid, uiid, elementid, widget3DObjId)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：主机与客户端（源码首个 `ishost` 由框架自动传 `true`，开发者无需传）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 被克隆元件ID

- 返回值及类型：
  - elementid: [**`string`**](../enums.md#lua_type) 克隆元件ID；失败返回nil/false

- 该方法的其他说明：
  克隆指定元件，并返回克隆后的新元件ID  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local id = CustomUI:CloneElement(Player:GetHostUin(), "7482986899365911542-22886", "7482986899365911542-22886_7")

if id ~= nil then

    print("克隆元件成功")

end
```


## CreateElementId [​](#createelementid)

`CustomUI:CreateElementId(playerid, uiid)`

- **API 信息**：🚫 未注入全局服务（`DevApiCfg.services` / `devServices` 均未登记）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - uiid: [**`string`**](../enums.md#lua_type) 界面/元件ID

- 返回值及类型：
  - result: [**`nil/table`**](../enums.md#lua_type) 返回创建出的元素ID（失败为 nil）

- 该方法的其他说明：
  创建元素ID。注意：当条件不满足时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 创建元素ID
    local result = CustomUI:CreateElementId(Player:GetHostUin(), 1)
    print(result)
```


## CloneElementId [​](#cloneelementid)

`CustomUI:CloneElementId(playerid, elementid)`

- **API 信息**：🚫 未注入全局服务（`DevApiCfg.services` / `devServices` 均未登记）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - elementid: [**`string`**](../enums.md#lua_type) 界面/元件ID

- 返回值及类型：
  - result: [**`nil/table`**](../enums.md#lua_type) 返回元素ID（类型：nil/table）

- 该方法的其他说明：
  克隆元素ID。注意：当条件不满足时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 克隆元素ID
    local result = CustomUI:CloneElementId(Player:GetHostUin(), "MyPanel")
    print(result)
```


## AddLoaderModelAvatarPart [​](#addloadermodelavatarpart)

`CustomUI:AddLoaderModelAvatarPart(playerid, uiid, elementid, idModel, ePart)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - uiid: [**`string`**](../enums.md#lua_type) 界面/元件ID
  - elementid: [**`string`**](../enums.md#lua_type) 界面/元件ID
  - idModel: [**`number`**](../enums.md#lua_type) 外观模型ID
  - ePart: [**`number`**](../enums.md#lua_type) 外观部位枚举（源码要求为数字）；取值见[枚举参考 · `AvtPart`](../enums.md#cmpenv-avtpart)（共 30 项，如 `AvtPart.Body`）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 添加是否成功（转调 UIEditorDef:AddLoaderModelAvatarPart 的结果）；参数非法返回 false

- 该方法的其他说明：
  为加载器模型添加一个外观部位。要求 playerid/idModel/ePart 均为数字、elementid 为非空字符串，否则返回 false；校验通过后转调 UIEditorDef:AddLoaderModelAvatarPart(elementid, idModel, ePart)，返回其执行结果。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 为加载器模型添加一个外观部位
    local result = CustomUI:AddLoaderModelAvatarPart(Player:GetHostUin(), 1, "MyButton", 0, 0)
    print(result)
```


## DeleteElement [​](#deleteelement)

`CustomUI:DeleteElement(playerid, uiid, elementid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否删除成功

- 该方法的其他说明：
  删除UI元件  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local bool = CustomUI:DeleteElement(playerid, uiid, elementid)
```


## RemovePositionBandBlock [​](#removepositionbandblock)

`CustomUI:RemovePositionBandBlock(objid, uiid, elementid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - uiid: [**`string`**](../enums.md#lua_type) 界面/元件ID
  - elementid: [**`string`**](../enums.md#lua_type) 界面/元件ID

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 解绑是否成功（转调 removeElementPositionBindActor 的结果）；elementid 非字符串返回 false

- 该方法的其他说明：
  解除界面元件与波段方块位置的绑定。要求 elementid 为字符串，否则返回 false；随后转调 UIEditorDef:removeElementPositionBindActor(elementid) 移除绑定，返回其执行结果。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 解除界面元件与波段方块位置的绑定
    local result = CustomUI:RemovePositionBandBlock(Player:GetHostUin(), 1, "MyButton")
    print(result)
```


## RemovePositionBindActor [​](#removepositionbindactor)

`CustomUI:RemovePositionBindActor(objid, uiid, elementid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - uiid: [**`string`**](../enums.md#lua_type) 界面/元件ID
  - elementid: [**`string`**](../enums.md#lua_type) 界面/元件ID

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 解绑是否成功（转调 removeElementPositionBindActor 的结果）；elementid 非字符串返回 false

- 该方法的其他说明：
  解除界面元件与角色的位置绑定。要求 elementid 为字符串，否则返回 false；随后转调 UIEditorDef:removeElementPositionBindActor(elementid) 移除绑定，返回其执行结果。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 解除界面元件与角色的位置绑定
    local result = CustomUI:RemovePositionBindActor(Player:GetHostUin(), 1, "MyButton")
    print(result)
```


## StopAnim [​](#stopanim)

`CustomUI:StopAnim(playerid, uiid, elementid, itype)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - itype: [**`number`**](../enums.md#lua_type) 停止类型(0全部/1指定元件)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  停止元件动画（可停止全部动效或指定元件动效）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = CustomUI:StopAnim(Player:GetHostUin(),"7482986899365911542-22886","7482986899365911542-22886_1", 0)
```


## ShowElement [​](#showelement)

`CustomUI:ShowElement(objid, uiid, elementid, effectid, time)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家/对象ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - effectid: [**`number`**](../enums.md#lua_type) 动画ID(可选)
  - time: [**`number`**](../enums.md#lua_type) 动画时长(可选)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  显示指定元件，可选播放显示动画  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = CustomUI:ShowElement(Player:GetHostUin(),"7482986899365911542-22886","7482986899365911542-22886_1")
```


## HideElement [​](#hideelement)

`CustomUI:HideElement(objid, uiid, elementid, effectid, time)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家/对象ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - effectid: [**`number`**](../enums.md#lua_type) 动画ID(可选)
  - time: [**`number`**](../enums.md#lua_type) 动画时长(可选)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  隐藏指定元件，可选播放隐藏动画  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = CustomUI:HideElement(Player:GetHostUin(),"7482986899365911542-22886","7482986899365911542-22886_1")
```


## PlayElementAnim [​](#playelementanim)

`CustomUI:PlayElementAnim(playerid, uiid, elementid, animid, time, mode, easetype, delaytime, endvalue)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - animid: [**`number`**](../enums.md#lua_type) 动画ID
  - time: [**`number`**](../enums.md#lua_type) 单次执行时间(需大于0)
  - mode: [**`number`**](../enums.md#lua_type) 播放模式(AnimMode) AnimMode；取值见[枚举参考 · `AnimMode`](../enums.md#cmpenv-animmode)（共 4 项，如 `AnimMode.Loop`）
  - easetype: [**`number`**](../enums.md#lua_type) 缓动类型(Easing,可选) Easing；取值见[枚举参考 · `Easing`](../enums.md#cmpenv-easing)（共 33 项，如 `Easing.Linear`）
  - delaytime: [**`number`**](../enums.md#lua_type) 延迟播放时间(可选)
  - endvalue: [**`number / table`**](../enums.md#lua_type) 动画结束值(可选)

- 参数结构说明：

  **`endvalue`**

  `endvalue` 为插值动画的终点值（仅当 `easetype` 为线性/缓动类型时生效）：

  ```lua
  CustomUI:PlayElementAnim(Player:GetHostUin(), 1, "MyPanel", 1, 0.5, 0, 1, 0, 1)
  ```

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  播放元件动画（动效/缓动/延迟等参数按配置生效）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

CustomUI:PlayElementAnim(
    playerid,
    1,            -- uiid
    "MyPanel",    -- elementid
    1,            -- animid
    0.5,          -- time 动画时长（秒）
    0,            -- mode 播放模式
    1,            -- easetype 缓动类型（LinearTransformation）
    0,            -- delaytime 延迟
    1             -- endvalue 插值终点
)
```


## SyncPicCheckStatus [​](#syncpiccheckstatus)

`CustomUI:SyncPicCheckStatus(playerid, uin, photoInfos)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - uin: [**`string`**](../enums.md#lua_type) 玩家账号 Uin（源码要求为字符串）
  - photoInfos: [**`table`**](../enums.md#lua_type) 信息/数据

- 参数结构说明：

  **`photoInfos`**

  `photoInfos` 为照片状态表：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `isClientEnterGame` | boolean | `true` 表示走「进入游戏时同步」分支 |
  | `photos` | table | 照片状态数组，元素为单张照片的状态数据 |

  ```lua
  CustomUI:SyncPicCheckStatus(Player:GetHostUin(), "uin_1", {
      isClientEnterGame = true,
      photos = { },
  })
  ```

- 返回值及类型：
  - result: [**`boolean/nil`**](../enums.md#lua_type) 参数非法或 FlowerSeaMapPhotoData 缺失/方法缺失时返回 false；正常执行无返回值（nil）

- 该方法的其他说明：
  同步花海地图照片的审核/开放状态。要求 playerid 为数字、uin 为字符串、photoInfos 为表，否则返回 false；取不到 FlowerSeaMapPhotoData 实例时直接返回。photoInfos.isClientEnterGame 为真时，遍历 photoInfos.photos 逐个调用 FlowerSeaMapPhotoData:SetFileStatus({ id = resId, open_svr = openSvr }, false)；否则调用 FlowerSeaMapPhotoData:ChangePicCheckStatus(uin, photoInfos.resId, photoInfos.openSvr)。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 同步花海地图照片的审核/开放状态
    local result = CustomUI:SyncPicCheckStatus(Player:GetHostUin(), "0", { isClientEnterGame = true, photos = { } })
    print(result)
```

**photoInfos 结构**

| 字段 | 说明 |
| --- | --- |
| isClientEnterGame | 是否为「刚进入游戏」的初始同步 |
| photos | 当 `isClientEnterGame` 为真时的照片列表，元素含 `resId` / `openSvr` |
| resId | 当 `isClientEnterGame` 为假时单张照片的资源ID |
| openSvr | 照片的开放状态 |

> ⚠️ `uin` 要求为**字符串**（与多数接口传数字不同）；依赖 `FlowerSeaMapPhotoData` 实例及其 `SetFileStatus` / `ChangePicCheckStatus` 方法，缺失时函数直接返回。

```lua
CustomUI:SyncPicCheckStatus(0, "30000999", { resId = "photo_1", openSvr = true })
```


## ChangeAvatorModel [​](#changeavatormodel)

`CustomUI:ChangeAvatorModel(avatorval)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - avatorval: [**`number`**](../enums.md#lua_type) 外观模型ID（与内部缓存外观数据的 data.id 比对）

- 返回值及类型：
  - result: [**`string/nil`**](../enums.md#lua_type) 命中外观的原始 JSON 配置字符串（其 data.id 等于 avatorval）；未命中返回 nil

- 该方法的其他说明：
  根据外观模型ID取回对应的外观配置 JSON 字符串（源码拼写为 Avator）。首次调用会遍历 ChangeModelManager:getAvatorCount/getAvatorData，把所有外观数据（JSON 解析为表）缓存到 self.avatorPlugins；随后查找 data.id 等于 avatorval 的条目，命中返回其原始 JSON 字符串，未命中返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据外观模型ID取回对应的外观配置 JSON 字符串（源码拼写为 Avator）
    local result = CustomUI:ChangeAvatorModel(1)
    print(result)
```

**缓存机制**

- 首次调用时遍历 `ChangeModelManager:getAvatorCount/getAvatorData`，把每个外观的 JSON 解析后缓存到 `self.avatorPlugins`。
- 之后按 `data.id == avatorval` 查找，命中返回该外观的**原始 JSON 字符串**，未命中返回 `nil`。

```lua
local json = CustomUI:ChangeAvatorModel(1)
```


## ChangeParent [​](#changeparent)

`CustomUI:ChangeParent(playerid, uiid, elementid, parentElementid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - parentElementid: [**`string`**](../enums.md#lua_type) 父元件ID

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  修改元件的父元件（调整层级结构）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = CustomUI:ChangeParent(Player:GetHostUin(), "7482986899365911542-22886", "7482986899365911542-22886_7", "7482986899365911542-22886_1")

if isSuccess then

    print("改变父节点成功")

end
```


## AlterLoaderModelAvatarPartColor [​](#alterloadermodelavatarpartcolor)

`CustomUI:AlterLoaderModelAvatarPartColor(playerid, uiid, elementid, idModel, ePart, aMaskToColors)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - uiid: [**`string`**](../enums.md#lua_type) 界面/元件ID
  - elementid: [**`string`**](../enums.md#lua_type) 界面/元件ID
  - idModel: [**`number`**](../enums.md#lua_type) 外观模型ID
  - ePart: [**`number`**](../enums.md#lua_type) 外观部位枚举（源码要求为数字）；取值见[枚举参考 · `AvtPart`](../enums.md#cmpenv-avtpart)（共 30 项，如 `AvtPart.Body`）
  - aMaskToColors: [**`table`**](../enums.md#lua_type) 遮罩到颜色的映射表（键为遮罩序号、值为颜色值）

- 参数结构说明：

  **`aMaskToColors`**

  `aMaskToColors` 为「遮罩序号 → 颜色」映射表：

  | 键 | 类型 | 说明 |
  | --- | --- | --- |
  | `[遮罩序号]` | number | 颜色值（`0xRRGGBB`），序号从 1 开始 |

  ```lua
  CustomUI:AlterLoaderModelAvatarPartColor(Player:GetHostUin(), 1, "MyModel", 1, 1, {
      [1] = 0xff0000,
      [2] = 0x00ff00,
  })
  ```

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 修改是否成功（转调 UIEditorDef:AlterLoaderModelAvatarPartColor 的结果）；参数非法返回 false

- 该方法的其他说明：
  修改加载器模型指定外观部位的颜色。要求 playerid/idModel/ePart 为数字、aMaskToColors 为表、elementid 为非空字符串，否则返回 false；校验通过后转调 UIEditorDef:AlterLoaderModelAvatarPartColor(elementid, idModel, ePart, aMaskToColors)，返回其执行结果。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
CustomUI:AlterLoaderModelAvatarPartColor(
    Player:GetHostUin(),
    1,                          -- uiid
    "MyModel",                  -- elementid
    1,                          -- idModel 模型ID
    1,                          -- ePart 外观部位（AvatarPart）
    { [1] = 0xff0000 }          -- 遮罩序号 -> 颜色
)
```

**参数**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| elementid | string | 承载加载器模型的元件ID（非空） |
| idModel | number | 外观模型ID |
| ePart | number | 外观部位枚举 |
| aMaskToColors | table | 遮罩到颜色的映射表（键为遮罩序号、值为颜色值） |

> ⚠️ `aMaskToColors` 须为**表**（源码以 `isTypeError("table", ...)` 校验），否则返回 `false`。

```lua
CustomUI:AlterLoaderModelAvatarPartColor(0, "", "model_el", 1, 0, { [0] = 0XFF0000 })
```


## GlobalToLocal [​](#globaltolocal)

`CustomUI:GlobalToLocal(reportid, playerid, uiid, elementid, x, y)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - reportid: [**`number`**](../enums.md#lua_type) 上报ID
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - uiid: [**`string`**](../enums.md#lua_type) 界面/元件ID
  - elementid: [**`string`**](../enums.md#lua_type) 界面/元件ID
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 转换流程是否执行完毕（局部坐标经 reportid 回传主机）；参数非法返回 false

- 该方法的其他说明：
  把全局坐标（屏幕坐标）转换为指定元件的局部坐标。要求 elementid 为字符串、x/y 为数字，否则返回 false；随后调用 UIEditorDef:globalToLocal(elementid, x, y) 完成转换，并通过 DataSycMgr:ReportResultToHost(reportid, { x, y }) 把局部坐标上报给主机（转换失败时上报空表）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 把全局坐标（屏幕坐标）转换为指定元件的局部坐标
    local result = CustomUI:GlobalToLocal(1, Player:GetHostUin(), 1, "MyButton", 0, 0)
    print(result)
```

**坐标转换**

- 把引擎全局（屏幕）坐标 `x`/`y` 转换为元件 `elementid` 的局部坐标。
- 转换结果经 `DataSycMgr:ReportResultToHost(reportid, { x, y })` 回传主机；转换失败时回传空表。
- 除参数非法返回 `false` 外，函数恒返回 `true`。

```lua
CustomUI:GlobalToLocal(reportid, 0, "", "my_element", 100, 200)
```


## RotateElement [​](#rotateelement)

`CustomUI:RotateElement(objid, uiid, elementid, rotate)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包
- **调用限制**（1 条）：
- 🔁 **参数比较**（`[DevApiRType.CompareParam]`）：`{ 3 }` —— 同步消息按这些参数位做比较，与上一次相同则视为重复消息（`DataSycMgr:Init` 收集，`framework/mgr/datasycmgr.lua`）。

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家/对象ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - rotate: [**`number`**](../enums.md#lua_type) 旋转角度

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置指定元件的旋转角度  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = CustomUI:RotateElement(Player:GetHostUin(),"7482986899365911542-22886","7482986899365911542-22886_1", 45)
```


## SmoothChangeProgress [​](#smoothchangeprogress)

`CustomUI:SmoothChangeProgress(playerid, uiid, elementid, bval, eval, time)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - bval: [**`number`**](../enums.md#lua_type) 开始值
  - eval: [**`number`**](../enums.md#lua_type) 结束值
  - time: [**`number`**](../enums.md#lua_type) 执行时间

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否触发成功(无显式返回值时为nil)

- 该方法的其他说明：
  让进度条文本在指定时间内从起始值平滑变化到结束值  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local bool = CustomUI:SmoothChangeProgress(playerid, uiid, elementid, bval, eval, time)
```


## SmoothIncreaseProgress [​](#smoothincreaseprogress)

`CustomUI:SmoothIncreaseProgress(playerid, uiid, elementid, time, ptype, value)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包
- **调用限制**（2 条）：
- 🔁 **参数比较**（`[DevApiRType.CompareParam]`）：`{ 3 }` —— 同步消息按这些参数位做比较，与上一次相同则视为重复消息（`DataSycMgr:Init` 收集，`framework/mgr/datasycmgr.lua`）。
- 🔁 **比较参数重置**（`[DevApiRType.ResetCompareParam]`）：`{ 3, "SetProgressBarValue", "SmoothIncreaseProgress" }` —— 首项为本方法，其余是同一服务下的方法名；`datasycmgr` 会把方法名换成消息 ID 再登记。

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - time: [**`number`**](../enums.md#lua_type) 时长
  - ptype: [**`number`**](../enums.md#lua_type) 类型(1增加/2减小/3变化至)；取值见[枚举参考 · `PixelUnits`](../enums.md#cmpenv-pixelunits)（共 2 项，如 `PixelUnits.Percentage`）
  - value: [**`number`**](../enums.md#lua_type) 变化值

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  让进度条文本在指定时间内按类型平滑变化（增加/减少/变化至）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = CustomUI:SmoothIncreaseProgress(Player:GetHostUin(), "7482986899365911542-22886","7482986899365911542-22886_7", 3, 1, 50)
```


## SmoothMoveBy [​](#smoothmoveby)

`CustomUI:SmoothMoveBy(playerid, uiid, elementid, time, x, y)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包
- **调用限制**（1 条）：
- 🔁 **比较参数重置**（`[DevApiRType.ResetCompareParam]`）：`{ 3, "SetPosition", "SetRelationPosition", "SmoothMoveTo" }` —— 首项为本方法，其余是同一服务下的方法名；`datasycmgr` 会把方法名换成消息 ID 再登记。

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - time: [**`number`**](../enums.md#lua_type) 执行时间(需大于0)
  - x: [**`number`**](../enums.md#lua_type) X方向距离
  - y: [**`number`**](../enums.md#lua_type) Y方向距离

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  让元件在指定时间内按相对距离平滑移动  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = CustomUI:SmoothMoveBy(Player:GetHostUin(),"7482986899365911542-22886","7482986899365911542-22886_1", 1, 100, 100)
```


## SmoothMoveTo [​](#smoothmoveto)

`CustomUI:SmoothMoveTo(playerid, uiid, elementid, time, x, y)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包
- **调用限制**（1 条）：
- 🔁 **比较参数重置**（`[DevApiRType.ResetCompareParam]`）：`{ 3, "SetPosition", "SetRelationPosition", "SmoothMoveBy" }` —— 首项为本方法，其余是同一服务下的方法名；`datasycmgr` 会把方法名换成消息 ID 再登记。

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - time: [**`number`**](../enums.md#lua_type) 执行时间(需大于0)
  - x: [**`number`**](../enums.md#lua_type) X坐标(可选)
  - y: [**`number`**](../enums.md#lua_type) Y坐标(可选)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  让元件在指定时间内平滑移动到绝对坐标位置  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = CustomUI:SmoothMoveTo(Player:GetHostUin(),"7482986899365911542-22886","7482986899365911542-22886_4", 1, 200, 300)
```


## SmoothRotateBy [​](#smoothrotateby)

`CustomUI:SmoothRotateBy(playerid, uiid, elementid, time, angle)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包
- **调用限制**（1 条）：
- 🔁 **比较参数重置**（`[DevApiRType.ResetCompareParam]`）：`{ 3, "RotateElement", "SmoothRotateTo" }` —— 首项为本方法，其余是同一服务下的方法名；`datasycmgr` 会把方法名换成消息 ID 再登记。

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - time: [**`number`**](../enums.md#lua_type) 执行时间(需大于0)
  - angle: [**`number`**](../enums.md#lua_type) 角度增量

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  让元件在指定时间内按相对角度平滑旋转  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = CustomUI:SmoothRotateBy(Player:GetHostUin(),"7482986899365911542-22886","7482986899365911542-22886_1", 1, 20)
```


## SmoothRotateTo [​](#smoothrotateto)

`CustomUI:SmoothRotateTo(playerid, uiid, elementid, time, angle)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包
- **调用限制**（1 条）：
- 🔁 **比较参数重置**（`[DevApiRType.ResetCompareParam]`）：`{ 3, "RotateElement", "SmoothRotateBy" }` —— 首项为本方法，其余是同一服务下的方法名；`datasycmgr` 会把方法名换成消息 ID 再登记。

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - time: [**`number`**](../enums.md#lua_type) 执行时间(需大于0)
  - angle: [**`number`**](../enums.md#lua_type) 角度值

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  让元件在指定时间内平滑旋转到指定角度  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = CustomUI:SmoothRotateTo(Player:GetHostUin(),"7482986899365911542-22886","7482986899365911542-22886_1", 1, 45)
```


## SmoothScaleBy [​](#smoothscaleby)

`CustomUI:SmoothScaleBy(playerid, uiid, elementid, time, w, h)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包
- **调用限制**（1 条）：
- 🔁 **比较参数重置**（`[DevApiRType.ResetCompareParam]`）：`{ 3, "SetSize", "SetRelationSize", "SetScale", "SmoothScaleTo" }` —— 首项为本方法，其余是同一服务下的方法名；`datasycmgr` 会把方法名换成消息 ID 再登记。

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - time: [**`number`**](../enums.md#lua_type) 执行时间(需大于0)
  - w: [**`number`**](../enums.md#lua_type) 宽度增量
  - h: [**`number`**](../enums.md#lua_type) 高度增量

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  让元件在指定时间内按相对增量平滑改变宽度和高度  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = CustomUI:SmoothScaleBy(Player:GetHostUin(),"7482986899365911542-22886","7482986899365911542-22886_1", 1, 30, 20)
```


## SmoothScaleByEx [​](#smoothscalebyex)

`CustomUI:SmoothScaleByEx(playerid, uiid, elementid, time, x, y, delayTime, easeType)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - time: [**`number`**](../enums.md#lua_type) 执行时间(需大于0)
  - x: [**`number`**](../enums.md#lua_type) X缩放值
  - y: [**`number`**](../enums.md#lua_type) Y缩放值
  - delayTime: [**`number`**](../enums.md#lua_type) 延迟时间(可选)
  - easeType: [**`number`**](../enums.md#lua_type) 缓动枚举(Easing,可选) Easing；取值见[枚举参考 · `Easing`](../enums.md#cmpenv-easing)（共 33 项，如 `Easing.Linear`）

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  让元件在指定时间内平滑改变相对缩放大小（子节点也会改变大小）<1.47+>  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = CustomUI:SmoothScaleByEx(Player:GetHostUin(),"7482986899365911542-22886","7482986899365911542-22886_1",5, 3, 3)
```


## SmoothScaleTo [​](#smoothscaleto)

`CustomUI:SmoothScaleTo(playerid, uiid, elementid, time, w, h)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包
- **调用限制**（1 条）：
- 🔁 **比较参数重置**（`[DevApiRType.ResetCompareParam]`）：`{ 3, "SetSize", "SetRelationSize", "SetScale", "SmoothScaleBy" }` —— 首项为本方法，其余是同一服务下的方法名；`datasycmgr` 会把方法名换成消息 ID 再登记。

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - time: [**`number`**](../enums.md#lua_type) 执行时间(需大于0)
  - w: [**`number`**](../enums.md#lua_type) 宽度(可选)
  - h: [**`number`**](../enums.md#lua_type) 高度(可选)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  让元件在指定时间内平滑改变到指定宽度和高度  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = CustomUI:SmoothScaleTo(Player:GetHostUin(),"7482986899365911542-22886","7482986899365911542-22886_1", 1, 100, 200)
```


## TurnSliderToIndex [​](#turnslidertoindex)

`CustomUI:TurnSliderToIndex(playerid, uiid, elementid, index)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - uiid: [**`string`**](../enums.md#lua_type) 界面/元件ID
  - elementid: [**`string`**](../enums.md#lua_type) 界面/元件ID
  - index: [**`number`**](../enums.md#lua_type) 索引/列行号

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 源码恒返回 false（仅执行跳转副作用，返回 false 不代表跳转失败）

- 该方法的其他说明：
  让滑动列表跳转到指定序号。要求 elementid 为非空字符串，否则返回 false；当 index 为数字且不小于 0 时调用 UIEditorDef:TurnSliderToIndex(elementid, index) 执行跳转。注意：源码在该分支之后仍恒返回 false（返回 false 不代表跳转失败）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 让滑动列表跳转到指定序号
    local result = CustomUI:TurnSliderToIndex(Player:GetHostUin(), 1, "MyButton", 1)
    print(result)
```


## TurnSliderToPos [​](#turnslidertopos)

`CustomUI:TurnSliderToPos(playerid, uiid, elementid, x, y)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - uiid: [**`string`**](../enums.md#lua_type) 界面ID
  - elementid: [**`string`**](../enums.md#lua_type) 元件ID
  - x: [**`number`**](../enums.md#lua_type) X坐标值
  - y: [**`number`**](../enums.md#lua_type) Y坐标值

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  让滑动列表跳转到指定坐标位置  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = CustomUI:TurnSliderToPos(Player:GetHostUin(), "7482986899365911542-22886","7482986899365911542-22886_6",0, 50)
```
