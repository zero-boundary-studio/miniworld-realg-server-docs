# DisplayBoard 显示板接口

> **realG 环境调用方式**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。
> 在 realG 中，请把调用前缀 `DisplayBoard:` 替换为 `ServiceEnv.DisplayBoard:`（推荐，带框架包装与限频/日志）；也可用未包装的 `Service.DisplayBoard:`。
> 方法签名末尾的参数列表、返回值、说明与示例均保持官方 UGC 环境写法，参数语义不变。

---


> 本页方法**签名以 3.0 引擎源码 `services/DisplayBoard.lua` 为准**；**说明优先采用官方 Wiki**，官方未收录的接口由源码推断生成。
> **调用前缀**：`DisplayBoard` （即源码中的 `local DisplayBoard = {}` 类）。
> 说明来源约定：标注「（来源：官方 Wiki）」的为官方文档原文；标注「由源码推断」的为基于引擎源码的推断，请以游戏内实际表现为准。

### 显示板是什么

3.0 新增的**网络同步 3D 显示板**：把一块「文本 / 图片 / 进度条 / 自定义界面」面板挂在实体上，
对指定玩家显示，并随关卡存档一起保存。

- 显示板本质是一个挂了 `UIBillboard` 组件的**实体对象**，不是特效。`CreateByPos` 返回的 `objId`
  就是这个实体ID，后续所有 `Set*` / `Get*` 都传它。
- 与 `Graphics` 的悬浮文字/进度条（纯客户端特效、不入存档）不同，显示板的写操作用
  **同步包（`SyncPack`）** 下发，并按实体存档（见 `RefreshComponent`）。
- 读取类接口（`GetText` / `GetImage` / `GetNumberAttr` / `GetColor` / `IsVisible` / `GetType` /
  `GetInterface`）是 **`ClientData`**：参数里带一个 `reportid`，由引擎在「条件判断」类节点中传入，
  把结果上报给主机。手写脚本里通常不需要它们——直接 `GetBillboard(objId)` 拿组件读属性更直接。

### 四种内容类型

| 内容类型 | `DisplayBoardContentType` | 配置接口 | 生成预制体 |
| --- | ---: | --- | --- |
| 文本 | `Text`（1） | `GenTxtBoardCfg(txt, autoSize, fontSize, color, richText)` | `Text3DUI` |
| 图片 | `Image`（0） | `GenImgBoardCfg(image, fillMode)` | `Image3DUI` |
| 进度条 | `Progress`（2） | `GenProgressBoardCfg(minVal, maxVal, curVal, progressColor, progressBgColor, progressBgColorType, direction)` | `Progress3DUI` |
| 自定义界面 | `Interface`（3） | `GenCustomUIBoardCfg(CustomUi)` | `UI3DUI` |

内容类型由配置里的 `contentType` 决定，**创建后不能更换**：`ReplaceByCfg` 只替换同类型的内容
（配置里的 `prefab` 字段一律被忽略，预制体由内容类型决定）。

### 标准流程

1. 用 `Gen*BoardCfg` 生成配置表；
2. `objId = DisplayBoard:CreateByPos(pos, cfg, offset, rot, absoluteScale)` 创建
   （`offset` / `rot` / `absoluteScale` 都可省略）；
3. 用 `SetText` / `SetImage` / `SetNumberAttr` / `SetColor` 改内容，`SetVisible` 控制显隐；
4. 需要整体换形态时用 `ReplaceByCfg` 整块替换配置。

```lua
-- 文本显示板：创建后随时改文字
local cfg = DisplayBoard:GenTxtBoardCfg("你好", CmpEnvEnum.DisplayBoardAutoSize.ScaleText, 16, 0xFFFFFFFF, false)
local objId = DisplayBoard:CreateByPos({ x = 0, y = 10, z = 0 }, cfg, { x = 0, y = 1.5, z = 0 })

if objId then
    DisplayBoard:SetText(0, objId, "剩余 30 秒")
    DisplayBoard:SetColor(0, objId, CmpEnvEnum.DisplayBoardColorAttr.Text, 0xFF0000)
end
```

### 属性族怎么选

`property` 必须用**与接口对应那一族**的枚举，不同族里的同名常量含义不同：

| 接口 | 枚举 | 说明 |
| --- | --- | --- |
| `SetImage` / `GetImage` | [`DisplayBoardImgAttr`](../enums.md#cmpenv-displayboardimgattr) | `Image` 图片、`ProgressImg` 进度图、`ProgressBackground` 进度背景图 |
| `SetNumberAttr` / `GetNumberAttr` / `SmoothChangeAttr` | [`DisplayBoardNumAttr`](../enums.md#cmpenv-displayboardnumattr) | 见下表 |
| `SetColor` / `GetColor` | [`DisplayBoardColorAttr`](../enums.md#cmpenv-displayboardcolorattr) | `Text` 只对文本生效，`Progress` / `ProgressBackground` 只对进度条生效 |

`DisplayBoardNumAttr` 各属性的作用对象：

| 属性 | 作用对象 | 说明 |
| --- | --- | --- |
| `ProgressCurVal` / `ProgressMinVal` / `ProgressMaxVal` | 进度条 | 当前值 / 最小值 / 最大值 |
| `ProgressCurAnaMaxVal` | 进度条 | 一次性设置「当前值/最大值」（透传内部 `ProgressVal.CurAndMax`） |
| `FontSize` | 文本 | 字号 |
| `Width` / `Height` | 底板 | 宽高 |
| `AllAlpha` / `BackgroundAlpha` | 底板 | 整体 / 底板不透明度 |
| `Light` | 底板 | 发光强度 |
| `VisibleLen` | 底板 | 可见距离（夹紧到 1~64） |
| `ResponseDistance` | 底板 | 响应距离 |

`SmoothChangeAttr` 只支持 `ProgressCurVal`、`AllAlpha`、`BackgroundAlpha`、`Light`
（`ptype`：1 增加 / 2 减小 / 3 变化至），其余属性传它会直接返回 `false`。

### 玩家范围

`Set*` 的 `playerid` 传 **0 表示对所有玩家生效**（触发器封装 `Trigger.DisplayBoard:ReplaceByCfg`
内部就是传 0），也可传玩家数组。

### 存档与恢复

显示板实体随关卡存档保存，恢复时引擎会回调 `RefreshComponent(objId, snapshot, version)`：
`snapshot` 为表时按存档数据复用/重建 `UIBillboard` 组件，传 `false` 则移除组件。
正常玩法**不需要手写调用**，只有自定义存档流程需要手动还原时才用。

本类共提取 **22** 个公开方法（其中 **0** 个有官方 Wiki 说明）。

> API 可用性（DevApiCfg）：可调用 **19** ｜ 🔒 仅 services **3** ｜ 🚫 未登记 **0**。
> 调用限制（DevApiCfg）：🔐 白名单 **0** ｜ ⏱ 限频 **0** ｜ 🔁 同步参数/重发 **0**（逐条写在每个接口的「调用限制」里）。
> 标记说明：**无标记** = 登记于 `devServices`，组件脚本可直接调用；🔒 = 仅在 `services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）；🚫 = `services` / `devServices` 均未登记；🔐 = 带 `[DevApiRType.WhiteList]` 白名单限制（需命中白名单才可调用）；⏱ = 带 `TimeLimit` / `Uin_TimeLimit` 限频。标记可叠加，如 `🔒🔐`、`🔐⏱`。

## 方法列表

| 方法 | 简介 |
| --- | --- |
| [GetBillboard](#getbillboard) 🔒 | 💡 获取显示板组件对象 |
| [GetColor](#getcolor) | 💡 获取显示板颜色 |
| [SetColor](#setcolor) | 💡 设置显示板颜色 |
| [GetElementID](#getelementid) 🔒 | 💡 获取内部元件ID |
| [GetImage](#getimage) | 💡 获取显示板图片 |
| [SetImage](#setimage) | 💡 设置显示板图片 |
| [GetInterface](#getinterface) | 💡 获取显示板界面工程ID |
| [GetNumberAttr](#getnumberattr) | 💡 获取显示板数值属性 |
| [SetNumberAttr](#setnumberattr) | 💡 设置显示板数值属性 |
| [GetText](#gettext) | 💡 获取显示板文本 |
| [SetText](#settext) | 💡 设置显示板文本 |
| [GetType](#gettype) | 💡 获取显示板内容类型 |
| [IsVisible](#isvisible) | 💡 显示板是否可见 |
| [SetVisible](#setvisible) | 💡 设置显示板显隐 |
| [CreateByPos](#createbypos) | 💡 按坐标创建显示板 |
| [GenCustomUIBoardCfg](#gencustomuiboardcfg) | 💡 生成自定义界面显示板配置 |
| [GenImgBoardCfg](#genimgboardcfg) | 💡 生成图片显示板配置 |
| [GenProgressBoardCfg](#genprogressboardcfg) | 💡 生成进度条显示板配置 |
| [GenTxtBoardCfg](#gentxtboardcfg) | 💡 生成文本显示板配置 |
| [ReplaceByCfg](#replacebycfg) | 💡 按配置替换显示板内容 |
| [RefreshComponent](#refreshcomponent) 🔒 | 💡 刷新/恢复显示板组件 |
| [SmoothChangeAttr](#smoothchangeattr) | 💡 平滑改变显示板属性 |

## 详细接口

## GetBillboard [​](#getbillboard)

`DisplayBoard:GetBillboard(objId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objId: [**`number`**](../enums.md#lua_type) 显示板对象ID（`CreateByPos` 的返回值）

- 返回值及类型：
  - result: [**`object`**](../enums.md#lua_type) 显示板对应的 `UIBillboard` 组件对象；对象无效或无该组件返回 nil

- 该方法的其他说明：
  取显示板实体上的 `UIBillboard` 组件对象。拿到后可直接调用组件方法
  （`SetWidth` / `SetVisible` / `SmoothChangeAttr` / `ApplyBoardCfg` 等），是脚本里读写显示板状态最直接的方式；
  对象不存在或没挂该组件时返回 nil。
  *（说明来源：AI校订，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取显示板组件对象
    local result = DisplayBoard:GetBillboard(objId)
    print(result)
```


## GetColor [​](#getcolor)

`DisplayBoard:GetColor(reportid, playerid, objId, property)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：客户端数据

- 参数及类型：
  - reportid: [**`number`**](../enums.md#lua_type) 上报ID：由引擎在「条件判断」类节点传入，客户端把读取结果经它上报主机
  - playerid: [**`number`**](../enums.md#lua_type) 发起查询的玩家迷你号
  - objId: [**`number`**](../enums.md#lua_type) 显示板对象ID（`CreateByPos` 的返回值）
  - property: [**`number`**](../enums.md#lua_type) 要读取的颜色属性（`DisplayBoardColorAttr`）；取值见[枚举参考 · `DisplayBoardColorAttr`](../enums.md#cmpenv-displayboardcolorattr)（共 5 项，如 `DisplayBoardColorAttr.Background`）

- 返回值及类型：
  - result: [**`number/boolean`**](../enums.md#lua_type) 颜色数值（已归一化为 0xAARRGGBB）；`property` 非法或取不到返回 false

- 该方法的其他说明：
  读取显示板颜色：`Text` 取内部元件的 `ElementAttr.Color`，
  其余读 `UIBillboard` 组件的 `backgroundColor` / `overallColor` / `progressColor` / `progressBackgroundColor`，
  返回前统一归一化为数字。
  *（说明来源：AI校订，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取显示板颜色
    local result = DisplayBoard:GetColor(1, Player:GetHostUin(), objId, CmpEnvEnum.DisplayBoardColorAttr.Text)
    print(result)
```


## SetColor [​](#setcolor)

`DisplayBoard:SetColor(playerid, objId, property, color)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - playerid: [**`number/table`**](../enums.md#lua_type) 目标玩家迷你号，可传玩家数组；0 表示对所有玩家生效
  - objId: [**`number`**](../enums.md#lua_type) 显示板对象ID（`CreateByPos` 的返回值）
  - property: [**`number`**](../enums.md#lua_type) 要设置的颜色属性（`DisplayBoardColorAttr`）；取值见[枚举参考 · `DisplayBoardColorAttr`](../enums.md#cmpenv-displayboardcolorattr)（共 5 项，如 `DisplayBoardColorAttr.Background`）
  - color: [**`number/string`**](../enums.md#lua_type) 颜色（0xRRGGBB / "0xRRGGBB" / 颜色名）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置显示板颜色：`property` 取 `DisplayBoardColorAttr`。
  `Text` 走 `CustomUI:SetColor`（只对文本显示板有效）；`Background` / `All` / `Progress` / `ProgressBackground`
  直接改 `UIBillboard` 组件。颜色会先归一化成数字，`0xRRGGBB`、`"0xRRGGBB"`、颜色名都支持。
  *（说明来源：AI校订，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置显示板颜色
    local result = DisplayBoard:SetColor(0, objId, CmpEnvEnum.DisplayBoardColorAttr.Text, 0xFF0000)
    print(result)
```


## GetElementID [​](#getelementid)

`DisplayBoard:GetElementID(objId, property)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objId: [**`number`**](../enums.md#lua_type) 显示板对象ID（`CreateByPos` 的返回值）
  - property: [**`number`**](../enums.md#lua_type) 内部元件类型：0 图片 / 1 文本 / 2 进度条

- 返回值及类型：
  - result: [**`string/nil`**](../enums.md#lua_type) 内部元件ID（如 `DisplayBoard@<objId>_text1`）；`property` 非法返回 nil

- 该方法的其他说明：
  返回显示板内部自定义 UI 元件的固定命名：`property` 为 1 → `DisplayBoard@<objId>_text1`、
  0 → `_image1`、2 → `_progress1`；其它值返回 nil。文本/进度条属性实际都作用在这些内部元件上。
  *（说明来源：AI校订，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取内部元件ID
    local result = DisplayBoard:GetElementID(objId, 1)
    print(result)
```


## GetImage [​](#getimage)

`DisplayBoard:GetImage(reportid, playerid, objId, property)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：客户端数据

- 参数及类型：
  - reportid: [**`number`**](../enums.md#lua_type) 上报ID：由引擎在「条件判断」类节点传入，客户端把读取结果经它上报主机
  - playerid: [**`number`**](../enums.md#lua_type) 发起查询的玩家迷你号
  - objId: [**`number`**](../enums.md#lua_type) 显示板对象ID（`CreateByPos` 的返回值）
  - property: [**`number`**](../enums.md#lua_type) 要读取的图片属性（`DisplayBoardImgAttr`）；取值见[枚举参考 · `DisplayBoardImgAttr`](../enums.md#cmpenv-displayboardimgattr)（共 3 项，如 `DisplayBoardImgAttr.ProgressBackground`）

- 返回值及类型：
  - result: [**`string/boolean`**](../enums.md#lua_type) 图片资源ID；`property` 非法或 `objId` 无效返回 false

- 该方法的其他说明：
  读取图片资源ID：`Image` → `ElementAttr.Texture`，
  `ProgressImg` → `ElementAttr.ProgressImg`，`ProgressBackground` → `ElementAttr.ProgressBackground`。
  `property` 非法或 `objId` 无效返回 false。
  *（说明来源：AI校订，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取显示板图片
    local result = DisplayBoard:GetImage(1, Player:GetHostUin(), objId, CmpEnvEnum.DisplayBoardImgAttr.Image)
    print(result)
```


## SetImage [​](#setimage)

`DisplayBoard:SetImage(playerid, objId, property, image)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - playerid: [**`number/table`**](../enums.md#lua_type) 目标玩家迷你号，可传玩家数组；0 表示对所有玩家生效
  - objId: [**`number`**](../enums.md#lua_type) 显示板对象ID（`CreateByPos` 的返回值）
  - property: [**`number`**](../enums.md#lua_type) 要设置的图片属性（`DisplayBoardImgAttr`）；取值见[枚举参考 · `DisplayBoardImgAttr`](../enums.md#cmpenv-displayboardimgattr)（共 3 项，如 `DisplayBoardImgAttr.ProgressBackground`）
  - image: [**`string`**](../enums.md#lua_type) 图片资源ID

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置图片类显示板的图：`property` 取 `DisplayBoardImgAttr`。
  `Image` 走 `CustomUI:SetTexture`；`ProgressImg` / `ProgressBackground` 走 `CustomUI:SetProgressBarResId`
  （分别对应进度图和背景图）。`objId` 或 `image` 类型不符返回 false。
  *（说明来源：AI校订，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置显示板图片
    local result = DisplayBoard:SetImage(0, objId, CmpEnvEnum.DisplayBoardImgAttr.Image, "0_10041")
    print(result)
```


## GetInterface [​](#getinterface)

`DisplayBoard:GetInterface(reportid, playerid, objid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：客户端数据

- 参数及类型：
  - reportid: [**`number`**](../enums.md#lua_type) 上报ID：由引擎在「条件判断」类节点传入，客户端把读取结果经它上报主机
  - playerid: [**`number`**](../enums.md#lua_type) 发起查询的玩家迷你号
  - objid: [**`number`**](../enums.md#lua_type) 显示板对象ID（`CreateByPos` 的返回值）

- 返回值及类型：
  - result: [**`number/string`**](../enums.md#lua_type) 自定义界面工程ID（仅 Interface 类型显示板有值）；不存在返回 false

- 该方法的其他说明：
  返回自定义界面显示板的界面工程ID（`UIBillboard:GetInterface`）；
  非 Interface 类型或显示板不存在时返回 false。
  *（说明来源：AI校订，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取显示板界面工程ID
    local result = DisplayBoard:GetInterface(1, Player:GetHostUin(), objId)
    print(result)
```


## GetNumberAttr [​](#getnumberattr)

`DisplayBoard:GetNumberAttr(reportid, playerid, objId, property)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：客户端数据

- 参数及类型：
  - reportid: [**`number`**](../enums.md#lua_type) 上报ID：由引擎在「条件判断」类节点传入，客户端把读取结果经它上报主机
  - playerid: [**`number`**](../enums.md#lua_type) 发起查询的玩家迷你号
  - objId: [**`number`**](../enums.md#lua_type) 显示板对象ID（`CreateByPos` 的返回值）
  - property: [**`number`**](../enums.md#lua_type) 要读取的数值属性（`DisplayBoardNumAttr`）；取值见[枚举参考 · `DisplayBoardNumAttr`](../enums.md#cmpenv-displayboardnumattr)（共 12 项，如 `DisplayBoardNumAttr.ProgressCurVal`）

- 返回值及类型：
  - result: [**`number/boolean`**](../enums.md#lua_type) 属性数值；`property` 非法或取不到返回 false

- 该方法的其他说明：
  读取显示板数值属性：进度条分量与 `FontSize` 从内部元件读
  （`ElementAttr.ProgressCurrentValue` 等），其余直接读 `UIBillboard` 组件的同名字段
  （`width` / `height` / `overallOpacity` / `backgroundOpacity` / `emissionIntensity` / `responseDistance` / `displayDistance`）。
  *（说明来源：AI校订，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取显示板数值属性
    local result = DisplayBoard:GetNumberAttr(1, Player:GetHostUin(), objId, CmpEnvEnum.DisplayBoardNumAttr.ProgressCurVal)
    print(result)
```


## SetNumberAttr [​](#setnumberattr)

`DisplayBoard:SetNumberAttr(playerid, objId, property, value)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - playerid: [**`number/table`**](../enums.md#lua_type) 目标玩家迷你号，可传玩家数组；0 表示对所有玩家生效
  - objId: [**`number`**](../enums.md#lua_type) 显示板对象ID（`CreateByPos` 的返回值）
  - property: [**`number`**](../enums.md#lua_type) 要设置的数值属性（`DisplayBoardNumAttr`）；取值见[枚举参考 · `DisplayBoardNumAttr`](../enums.md#cmpenv-displayboardnumattr)（共 12 项，如 `DisplayBoardNumAttr.ProgressCurVal`）
  - value: [**`number`**](../enums.md#lua_type) 数值（`VisibleLen` 会被夹紧到 1~64）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置显示板数值属性：`property` 取 `DisplayBoardNumAttr`。
  进度条数值（`ProgressCurVal` / `ProgressMinVal` / `ProgressMaxVal` / `ProgressCurAnaMaxVal`）与 `FontSize`
  走内部自定义 UI 元件；`Width` / `Height` / `AllAlpha` / `BackgroundAlpha` / `Light` / `ResponseDistance` /
  `VisibleLen` 直接改 `UIBillboard` 组件，其中 `VisibleLen` 会被夹紧到 `1~64`。
  *（说明来源：AI校订，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
-- 改进度条当前值
DisplayBoard:SetNumberAttr(0, objId, CmpEnvEnum.DisplayBoardNumAttr.ProgressCurVal, 60)

-- 改字号 / 宽高 / 可见距离（1~64）
DisplayBoard:SetNumberAttr(0, objId, CmpEnvEnum.DisplayBoardNumAttr.FontSize, 20)
DisplayBoard:SetNumberAttr(0, objId, CmpEnvEnum.DisplayBoardNumAttr.VisibleLen, 32)
```


## GetText [​](#gettext)

`DisplayBoard:GetText(reportid, playerid, objId)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：客户端数据

- 参数及类型：
  - reportid: [**`number`**](../enums.md#lua_type) 上报ID：由引擎在「条件判断」类节点传入，客户端把读取结果经它上报主机
  - playerid: [**`number`**](../enums.md#lua_type) 发起查询的玩家迷你号
  - objId: [**`number`**](../enums.md#lua_type) 显示板对象ID（`CreateByPos` 的返回值）

- 返回值及类型：
  - result: [**`string/boolean`**](../enums.md#lua_type) 文本内容；`objId` 非法返回 false

- 该方法的其他说明：
  读取文本显示板的文本内容（内部 `CustomUI:GetElementAttrValue(..., ElementAttr.Text)`）。
  `reportid` 由引擎在条件判断类节点传入，客户端把结果上报主机；`objId` 非法返回 false。
  *（说明来源：AI校订，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取显示板文本
    local result = DisplayBoard:GetText(1, Player:GetHostUin(), objId)
    print(result)
```


## SetText [​](#settext)

`DisplayBoard:SetText(playerid, objId, text)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - playerid: [**`number/table`**](../enums.md#lua_type) 目标玩家迷你号，可传玩家数组；0 表示对所有玩家生效
  - objId: [**`number`**](../enums.md#lua_type) 显示板对象ID（`CreateByPos` 的返回值）
  - text: [**`string`**](../enums.md#lua_type) 要显示的文本

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置显示板文本，内部转发 `CustomUI:SetText`。`playerid` 传 0 表示对所有玩家生效
  （也可传玩家数组）；`objId` 非数字或 `text` 非字符串时返回 false。
  *（说明来源：AI校订，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
-- playerid 传 0 表示对所有玩家生效
DisplayBoard:SetText(0, objId, "剩余 30 秒")
```


## GetType [​](#gettype)

`DisplayBoard:GetType(reportid, playerid, objid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：客户端数据

- 参数及类型：
  - reportid: [**`number`**](../enums.md#lua_type) 上报ID：由引擎在「条件判断」类节点传入，客户端把读取结果经它上报主机
  - playerid: [**`number`**](../enums.md#lua_type) 发起查询的玩家迷你号
  - objid: [**`number`**](../enums.md#lua_type) 显示板对象ID（`CreateByPos` 的返回值）

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 内容类型，取值见 `DisplayBoardContentType`；显示板不存在返回 false；取值见[枚举参考 · `DisplayBoardContentType`](../enums.md#cmpenv-displayboardcontenttype)（共 4 项，如 `DisplayBoardContentType.Image`）

- 该方法的其他说明：
  返回显示板内容类型，取值见 `DisplayBoardContentType`：0 图片 / 1 文本 / 2 进度条 / 3 自定义界面。
  *（说明来源：AI校订，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取显示板内容类型
    local result = DisplayBoard:GetType(1, Player:GetHostUin(), objId)
    print(result)
```


## IsVisible [​](#isvisible)

`DisplayBoard:IsVisible(reportid, playerid, objid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：客户端数据

- 参数及类型：
  - reportid: [**`number`**](../enums.md#lua_type) 上报ID：由引擎在「条件判断」类节点传入，客户端把读取结果经它上报主机
  - playerid: [**`number`**](../enums.md#lua_type) 发起查询的玩家迷你号
  - objid: [**`number`**](../enums.md#lua_type) 显示板对象ID（`CreateByPos` 的返回值）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否可见；显示板不存在返回 false

- 该方法的其他说明：
  查询显示板是否可见（走 `UIBillboard:IsVisible`）。`reportid` 由引擎在条件判断类节点传入，
  客户端把结果上报主机；显示板不存在返回 false。
  *（说明来源：AI校订，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 显示板是否可见
    local result = DisplayBoard:IsVisible(1, Player:GetHostUin(), objId)
    print(result)
```


## SetVisible [​](#setvisible)

`DisplayBoard:SetVisible(playerid, objid, visible)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - playerid: [**`number/table`**](../enums.md#lua_type) 目标玩家迷你号，可传玩家数组；0 表示对所有玩家生效
  - objid: [**`number`**](../enums.md#lua_type) 显示板对象ID（`CreateByPos` 的返回值）
  - visible: [**`boolean`**](../enums.md#lua_type) true 显示、false 隐藏

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  显示/隐藏显示板，直接调 `UIBillboard:SetVisible`；显示板不存在返回 false。
  *（说明来源：AI校订，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置显示板显隐
    local result = DisplayBoard:SetVisible(0, objId, true)
    print(result)
```


## CreateByPos [​](#createbypos)

`DisplayBoard:CreateByPos(pos, cfg, offset, rot, absoluteScale)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - pos: [**`table`**](../enums.md#lua_type) 显示板的世界坐标
  - cfg: [**`table`**](../enums.md#lua_type) 显示板配置表，由 `GenTxtBoardCfg` / `GenImgBoardCfg` / `GenProgressBoardCfg` / `GenCustomUIBoardCfg` 生成
  - offset: [**`table`**](../enums.md#lua_type) 相对位置偏移（可省略）
  - rot: [**`table`**](../enums.md#lua_type) 相对旋转欧拉角（可省略，单位度）
  - absoluteScale: [**`table`**](../enums.md#lua_type) 绝对缩放（可省略）

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 创建成功的显示板对象ID；`cfg` 非法或组件初始化失败返回 nil

- 该方法的其他说明：
  创建显示板实体：先按内容类型挑一个 `Gen*BoardCfg` 造配置，再传世界坐标创建。
  内部以 `GameObject:CreatePrefabObject(ObjType.Entity, cfg.prefab, ...)` 生成实体，
  再把配置交给实体上的 `UIBillboard:ApplyBoardCfg`。`offset` / `rot` / `absoluteScale` 是相对偏移、
  相对旋转与绝对缩放（都是 `{x=,y=,z=}` 表，可省略）；配置里的 `prefab` 字段会被忽略，
  预制体只由内容类型决定。任一步失败返回 nil。
  *（说明来源：AI校订，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
-- 文本显示板：先造配置，再按坐标创建
local cfg = DisplayBoard:GenTxtBoardCfg(
    "你好，迷你世界",                               -- 文本
    CmpEnvEnum.DisplayBoardAutoSize.ScaleText,     -- 自动缩放
    16,                                            -- 字号
    0xFFFFFFFF,                                    -- 颜色（白）
    false                                          -- 关闭富文本
)

local objId = DisplayBoard:CreateByPos(
    { x = 0, y = 10, z = 0 },     -- 世界坐标
    cfg,                          -- 配置表
    { x = 0, y = 1.5, z = 0 },    -- 相对偏移（可省略）
    { x = 0, y = 0, z = 0 },      -- 相对旋转（可省略）
    { x = 1, y = 1, z = 1 }       -- 绝对缩放（可省略）
)

if objId then
    print("显示板对象ID:", objId)
end
```


## GenCustomUIBoardCfg [​](#gencustomuiboardcfg)

`DisplayBoard:GenCustomUIBoardCfg(CustomUi)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - CustomUi: [**`number/string`**](../enums.md#lua_type) 自定义界面工程ID（即 UIBillboard 的 `uiProjectId`）

- 返回值及类型：
  - result: [**`table`**](../enums.md#lua_type) 自定义界面显示板配置表（可直接传给 `CreateByPos` / `ReplaceByCfg`）

- 该方法的其他说明：
  生成**自定义界面显示板**配置：`contentType = 3`、`prefab = "UI3DUI"`，
  字段为 `uiProjectId`（传自定义界面工程ID）。
  *（说明来源：AI校订，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 生成自定义界面显示板配置
    local result = DisplayBoard:GenCustomUIBoardCfg("0")
    print(result)
```


## GenImgBoardCfg [​](#genimgboardcfg)

`DisplayBoard:GenImgBoardCfg(image, fillMode)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - image: [**`string`**](../enums.md#lua_type) 图片资源ID
  - fillMode: [**`number`**](../enums.md#lua_type) 填充方式（`ImageFillType`）；取值见[枚举参考 · `ImageFillType`](../enums.md#cmpenv-imagefilltype)（共 4 项，如 `ImageFillType.Fill`）

- 返回值及类型：
  - result: [**`table`**](../enums.md#lua_type) 图片显示板配置表（可直接传给 `CreateByPos` / `ReplaceByCfg`）

- 该方法的其他说明：
  生成**图片显示板**配置：`contentType = 0`、`prefab = "Image3DUI"`，
  字段为 `image`（图片资源ID）与 `imageFill`（`ImageFillType`：Fill/Fit/Stretch/Tile）。
  *（说明来源：AI校订，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 生成图片显示板配置
    local result = DisplayBoard:GenImgBoardCfg("0_10041", CmpEnvEnum.ImageFillType.Fit)
    print(result)
```


## GenProgressBoardCfg [​](#genprogressboardcfg)

`DisplayBoard:GenProgressBoardCfg(minVal, maxVal, curVal, progressColor, progressBgColor, progressBgColorType, direction)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - minVal: [**`number`**](../enums.md#lua_type) 进度条最小值
  - maxVal: [**`number`**](../enums.md#lua_type) 进度条最大值
  - curVal: [**`number`**](../enums.md#lua_type) 进度条初始当前值
  - progressColor: [**`number/string`**](../enums.md#lua_type) 进度条颜色（缺省红 `16711680`）
  - progressBgColor: [**`number/string`**](../enums.md#lua_type) 进度条背景颜色（缺省白 `4294967295`）
  - progressBgColorType: [**`number`**](../enums.md#lua_type) 进度条形态（`UIProgressType`：`Bar` 条状 / `Ring` 环形；1 走环形分支）；取值见[枚举参考 · `UIProgressType`](../enums.md#cmpenv-uiprogresstype)（共 2 项，如 `UIProgressType.Bar`）
  - direction: [**`number`**](../enums.md#lua_type) 填充方向：条状用 `UIBarProgressDirection`，环形用 `UIRowProgressDirection`；取值见[枚举参考 · `UIBarProgressDirection`](../enums.md#cmpenv-uibarprogressdirection)（共 4 项，如 `UIBarProgressDirection.LeftToRight`）

- 返回值及类型：
  - result: [**`table`**](../enums.md#lua_type) 进度条显示板配置表（可直接传给 `CreateByPos` / `ReplaceByCfg`）

- 该方法的其他说明：
  生成**进度条显示板**配置：`contentType = 2`、`prefab = "Progress3DUI"`，
  字段为 `minValue` / `maxValue` / `currentValue`、`progressColor`（缺省红 `16711680`）、
  `progressBackgroundColor`（缺省白）与 `progressType`。`progressBgColorType` 为 1 时按**环形**处理
  （写 `ringProgressDirection`），否则按**条状**处理（写 `barProgressDirection`）；进度图与背景图被固定为
  `"0_23002"`，需要换图请创建后用 `SetImage` 改。
  *（说明来源：AI校订，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
-- 条状进度条：最小值 0、最大值 100、当前 30
local cfg = DisplayBoard:GenProgressBoardCfg(
    0, 100, 30,
    0x00FF00,                                                    -- 进度条颜色
    0x333333,                                                    -- 背景颜色
    CmpEnvEnum.UIProgressType.Bar,                               -- 条状
    CmpEnvEnum.UIBarProgressDirection.LeftToRight                -- 从左到右
)

local objId = DisplayBoard:CreateByPos({ x = 0, y = 10, z = 0 }, cfg)
```


## GenTxtBoardCfg [​](#gentxtboardcfg)

`DisplayBoard:GenTxtBoardCfg(txt, autoSize, fontSize, color, richText)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - txt: [**`string`**](../enums.md#lua_type) 文本内容
  - autoSize: [**`number`**](../enums.md#lua_type) 自动缩放方式（`DisplayBoardAutoSize`：`ScaleText` 按文字缩放 / `None` 固定字号）；取值见[枚举参考 · `DisplayBoardAutoSize`](../enums.md#cmpenv-displayboardautosize)（共 2 项，如 `DisplayBoardAutoSize.ScaleText`）
  - fontSize: [**`number`**](../enums.md#lua_type) 字号
  - color: [**`number/string`**](../enums.md#lua_type) 文字颜色（缺省白色 `0xFFFFFFFF`）
  - richText: [**`boolean`**](../enums.md#lua_type) 是否按富文本解析（支持 `<color>` 等标签）

- 返回值及类型：
  - result: [**`table`**](../enums.md#lua_type) 文本显示板配置表（可直接传给 `CreateByPos` / `ReplaceByCfg`）

- 该方法的其他说明：
  生成**文本显示板**配置：`contentType = 1`、`prefab = "Text3DUI"`，
  字段为 `inputContent`（文本）、`textAutoSize`、`textFontSize`、`textColor`（缺省白色 `4294967295`）、`richText`。
  *（说明来源：AI校订，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 生成文本显示板配置
    local result = DisplayBoard:GenTxtBoardCfg("你好，迷你世界", CmpEnvEnum.DisplayBoardAutoSize.ScaleText, 16, 0xFFFFFFFF, false)
    print(result)
```


## ReplaceByCfg [​](#replacebycfg)

`DisplayBoard:ReplaceByCfg(playerid, objId, cfg)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - playerid: [**`number/table`**](../enums.md#lua_type) 目标玩家迷你号，可传玩家数组；0 表示对所有玩家生效
  - objId: [**`number`**](../enums.md#lua_type) 显示板对象ID（`CreateByPos` 的返回值）
  - cfg: [**`table`**](../enums.md#lua_type) 新的显示板配置表（与 `CreateByPos` 的 `cfg` 同构，`prefab` 字段被忽略）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否替换成功（`cfg` 非法或显示板不存在返回 false）

- 该方法的其他说明：
  用新配置整块替换显示板内容（内部 `UIBillboard:ApplyBoardCfg(cfg, true)`）。
  `cfg` 与 `CreateByPos` 的配置同构、`prefab` 字段被忽略；**内容类型不能变**，`cfg` 非法或显示板不存在返回 false。
  *（说明来源：AI校订，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
-- 整块换成另一份配置（内容类型不能变）
local cfg = DisplayBoard:GenTxtBoardCfg("第 2 阶段", CmpEnvEnum.DisplayBoardAutoSize.ScaleText, 24, 0xFFD700, false)

DisplayBoard:ReplaceByCfg(0, objId, cfg)
```


## RefreshComponent [​](#refreshcomponent)

`DisplayBoard:RefreshComponent(objId, snapshot, version)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objId: [**`number`**](../enums.md#lua_type) 显示板对象ID（`CreateByPos` 的返回值）
  - snapshot: [**`table/boolean`**](../enums.md#lua_type) 组件存档数据（table，用于恢复）；`false` 表示移除显示板组件
  - version: [**`number`**](../enums.md#lua_type) 存档版本号

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否处理成功

- 该方法的其他说明：
  存档恢复用：`snapshot` 为**表**时把存档数据交给
  `LoadComponentSaveData` 后补挂 `UIBillboard` 组件（已挂则直接返回 true）；`snapshot` 传 `false` 时清除
  3D 状态并移除 `UIBillboard` 组件。正常玩法由引擎调用，一般不需要手写。
  *（说明来源：AI校订，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 刷新/恢复显示板组件
    local result = DisplayBoard:RefreshComponent(objId, false, 1)
    print(result)
```


## SmoothChangeAttr [​](#smoothchangeattr)

`DisplayBoard:SmoothChangeAttr(playerid, objid, property, time, ptype, value)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - playerid: [**`number/table`**](../enums.md#lua_type) 目标玩家迷你号，可传玩家数组；0 表示对所有玩家生效
  - objid: [**`number`**](../enums.md#lua_type) 显示板对象ID（`CreateByPos` 的返回值）
  - property: [**`number`**](../enums.md#lua_type) 要平滑变化的数值属性（仅 `ProgressCurVal` / `AllAlpha` / `BackgroundAlpha` / `Light` 有效）；取值见[枚举参考 · `DisplayBoardNumAttr`](../enums.md#cmpenv-displayboardnumattr)（共 12 项，如 `DisplayBoardNumAttr.ProgressCurVal`）
  - time: [**`number`**](../enums.md#lua_type) 过渡时长
  - ptype: [**`number`**](../enums.md#lua_type) 变化方式：1 增加 / 2 减小 / 3 变化至；取值见[枚举参考 · `PixelUnits`](../enums.md#cmpenv-pixelunits)（共 2 项，如 `PixelUnits.Percentage`）
  - value: [**`number`**](../enums.md#lua_type) 目标值（ptype=3）或变化量（ptype=1/2）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否设置成功（属性不支持平滑变化时返回 false）

- 该方法的其他说明：
  让显示板属性在 `time` 秒内平滑变化，只支持四类属性：
  `ProgressCurVal`（走 `CustomUI:SmoothIncreaseProgress`）、`AllAlpha` / `BackgroundAlpha` / `Light`
  （走 `UIBillboard:SmoothChangeAttr`）。`ptype`：1 增加 / 2 减小 / 3 变化至；其它属性直接返回 false。
  *（说明来源：AI校订，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 平滑改变显示板属性
    local result = DisplayBoard:SmoothChangeAttr(0, objId, CmpEnvEnum.DisplayBoardNumAttr.AllAlpha, 1, 3, 100)
    print(result)
```
