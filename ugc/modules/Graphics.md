# Graphics 特效图形接口

> **realG 环境调用方式**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。
> 在 realG 中，请把调用前缀 `Graphics:` 替换为 `ServiceEnv.Graphics:`（推荐，带框架包装与限频/日志）；也可用未包装的 `Service.Graphics:`。
> 方法签名末尾的参数列表、返回值、说明与示例均保持官方 UGC 环境写法，参数语义不变。

---


> 本页方法**签名以 3.0 引擎源码 `services/Graphics.lua` 为准**；**说明优先采用官方 Wiki**，官方未收录的接口由源码推断生成。
> **调用前缀**：`Graphics` （即源码中的 `local Graphics = {}` 类）。
> 说明来源约定：标注「（来源：官方 Wiki）」的为官方文档原文；标注「由源码推断」的为基于引擎源码的推断，请以游戏内实际表现为准。

### 图文信息构造方式总览

`GraphicsType`（[枚举参考 · `GraphicsType`](../enums.md#cmpenv-graphicstype)）共 13 个取值，
但**只有 12 个能造出来**（气泡完全没有构造接口），且寻路引导线只有一种起点：

| 类型 | 值 | 生成数据（Make） | 创建接口（Create） | 结论 |
| --- | ---: | --- | --- | --- |
| Hornbook 文字板 | 1 | `MakeGraphicsText` | `CreateGraphicsTxtByPos` / `CreateGraphicsTxtByActor` | ✅ |
| Suspendbook 漂浮文字 | 2 | `MakeflotageText` | `CreateflotageTextByPos` / `CreateflotageTextByActor` | ✅ |
| Progress 进度条 | 3 | `MakeGraphicsProgress` | `CreateGraphicsProgressByPos` / `CreateGraphicsProgressByActor` | ✅ |
| ArrowPos 箭头→位置 | 4 | `MakeGraphicsArrowToPos` | `CreateGraphicsArrowByPosToPos` / `ByPosToActor` | ✅ |
| ArrowActor 箭头→生物 | 5 | `MakeGraphicsArrowToActor` | `CreateGraphicsArrowByActorToPos` / `ByActorToActor` | ✅ |
| LinePos 线→位置 | 6 | `MakeGraphicsLineToPos` | `CreateGraphicsLineByPosToPos` / `ByPosToActor` | ✅ |
| LineActor 线→生物 | 7 | `MakeGraphicsLineToActor` | `CreateGraphicsLineByActorToPos` / `ByActorToActor` | ✅ |
| SurfacePos 面→位置 | 8 | `MakeGraphicsSurfaceToPos` | `CreateGraphicsSurfaceByPosToPos` / `ByPosToActor` | ✅ |
| SurfaceActor 面→生物 | 9 | `MakeGraphicsSurfaceToActor` | `CreateGraphicsSurfaceByActorToPos` / `ByActorToActor` | ✅ |
| Image 图片 | 10 | `MakeGraphicsImage` | `CreateGraphicsImageByPos` / `CreateGraphicsImageByActor` | ✅ |
| NavPathPos 寻路引导线 | 11 | `MakeGraphicsNavPathToPos` | **仅** `CreateGraphicsNavPathByActorToPos` | ⚠️ 起点只能是生物 |
| Brush 笔刷 | 12 | —（无需 Make） | `CreateBrushByPos` 直接传参 | ✅ |
| Bubble 气泡 | 13 | — | — | ❌ 无任何公开接口 |

### 缺的两类：气泡 与 坐标起点的寻路

**Bubble（气泡，13）**：`Graphics` 服务里既没有 `MakeBubble` 也没有 `CreateBubble`；
引擎内部的气泡由 `BubbleChatManager:ShowTextBubble / ShowBubble / ShowRandomBubbleByGroup` 负责，
它是 UI 管理器（`GetInst("BubbleChatManager")`），**不在开发者 API 里**（`DevApiCfg` 无任何登记）。
公开接口里没有等价物，本页**不提供替代实现**；若只是想在生物头顶显示一段文字，
直接用引擎自带的 `MakeGraphicsText` + `CreateGraphicsTxtByActor`（见下方方法说明）即可，无需包装。

**NavPathPos（寻路引导线，11）**：只有 `CreateGraphicsNavPathByActorToPos`，
**起点必须是生物**；没有「坐标 → 坐标」「生物 → 生物」「坐标 → 生物」的版本。
纯坐标起点只能用**直线**代替（遇墙不绕），见文末 `CreateNavPathFromPos`。

本类共提取 **43** 个公开方法（其中 **38** 个有官方 Wiki 说明）。

> API 可用性（DevApiCfg）：可调用 **40** ｜ 🔒 仅 services **3** ｜ 🚫 未登记 **0**。
> 调用限制（DevApiCfg）：🔐 白名单 **0** ｜ ⏱ 限频 **0** ｜ 🔁 同步参数/重发 **0**（逐条写在每个接口的「调用限制」里）。
> 标记说明：**无标记** = 登记于 `devServices`，组件脚本可直接调用；🔒 = 仅在 `services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）；🚫 = `services` / `devServices` 均未登记；🔐 = 带 `[DevApiRType.WhiteList]` 白名单限制（需命中白名单才可调用）；⏱ = 带 `TimeLimit` / `Uin_TimeLimit` 限频。标记可叠加，如 `🔒🔐`、`🔐⏱`。

## 方法列表

| 方法 | 简介 |
| --- | --- |
| [FindGraphics](#findgraphics) 🔒 | 💡 查找图形 |
| [GetInnerGraphicsOffset](#getinnergraphicsoffset) | 📘 获取玩家昵称/称号的偏移高度并通过回调返回（玩家脚本调用） |
| [GetInnerGraphicsOffset_OnClient](#getinnergraphicsoffset_onclient) 🔒 | 💡 在客户端获取玩家昵称/称号（内部图形）的偏移高度 |
| [CreateBrushByPos](#createbrushbypos) | 📘 在指定位置创建笔刷区域图文<1.54+> |
| [CreateGraphicsArrowByActorToActor](#creategraphicsarrowbyactortoactor) | 📘 创建从生物指向生物的箭头 |
| [CreateGraphicsArrowByActorToPos](#creategraphicsarrowbyactortopos) | 📘 创建从生物指向位置的箭头 |
| [CreateGraphicsArrowByPosToActor](#creategraphicsarrowbypostoactor) | 📘 创建从位置指向生物的箭头 |
| [CreateGraphicsArrowByPosToPos](#creategraphicsarrowbypostopos) | 📘 创建从位置指向位置的箭头 |
| [MakeGraphicsArrowToActor](#makegraphicsarrowtoactor) | 📘 生成指向对象的箭头图文信息数据（供创建接口使用） |
| [MakeGraphicsArrowToPos](#makegraphicsarrowtopos) | 📘 生成指向位置的箭头图文信息数据（供创建接口使用） |
| [MakeGraphicsImage](#makegraphicsimage) | 📘 生成图片图文信息数据（供创建接口使用） |
| [CreateGraphicsImageByActor](#creategraphicsimagebyactor) | 📘 在生物上创建图像图文 |
| [CreateGraphicsImageByPos](#creategraphicsimagebypos) | 📘 在指定位置创建图像图文 |
| [CreateGraphicsLineByActorToActor](#creategraphicslinebyactortoactor) | 📘 创建生物到生物的线 |
| [CreateGraphicsLineByActorToPos](#creategraphicslinebyactortopos) | 📘 创建生物到位置的线 |
| [CreateGraphicsLineByPosToActor](#creategraphicslinebypostoactor) | 📘 创建位置到生物的线 |
| [CreateGraphicsLineByPosToPos](#creategraphicslinebypostopos) | 📘 创建位置到位置的线 |
| [MakeGraphicsLineToActor](#makegraphicslinetoactor) | 💡 生成指向角色的线图文信息数据（供创建接口使用） |
| [MakeGraphicsLineToPos](#makegraphicslinetopos) | 📘 生成指向位置的线图文信息数据（供创建接口使用） |
| [CreateGraphicsNavPathByActorToPos](#creategraphicsnavpathbyactortopos) | 📘 创建生物到位置的寻路引导线 |
| [MakeGraphicsNavPathToPos](#makegraphicsnavpathtopos) | 📘 生成指向位置的寻路引导线图文信息数据（供创建接口使用） |
| [MakeGraphicsProgress](#makegraphicsprogress) | 📘 创建进度条图文信息数据（供创建接口使用） |
| [CreateGraphicsProgressByActor](#creategraphicsprogressbyactor) | 📘 在生物身上创建进度条 |
| [CreateGraphicsProgressByPos](#creategraphicsprogressbypos) | 📘 在指定位置创建进度条 |
| [CreateGraphicsSurfaceByActorToActor](#creategraphicssurfacebyactortoactor) | 📘 创建生物到生物的面 |
| [CreateGraphicsSurfaceByActorToPos](#creategraphicssurfacebyactortopos) | 📘 创建生物到位置的面 |
| [CreateGraphicsSurfaceByPosToActor](#creategraphicssurfacebypostoactor) | 📘 创建位置到生物的面 |
| [CreateGraphicsSurfaceByPosToPos](#creategraphicssurfacebypostopos) | 📘 创建位置到位置的面 |
| [MakeGraphicsSurfaceToActor](#makegraphicssurfacetoactor) | 💡 生成指向角色的面图文信息数据（供创建接口使用） |
| [MakeGraphicsSurfaceToPos](#makegraphicssurfacetopos) | 📘 生成指向位置的面图文信息数据（供创建接口使用） |
| [MakeGraphicsText](#makegraphicstext) | 📘 创建文字板图文信息数据（供创建接口使用） |
| [CreateGraphicsTxtByActor](#creategraphicstxtbyactor) | 📘 在生物身上创建文字板图文 |
| [CreateGraphicsTxtByPos](#creategraphicstxtbypos) | 📘 在指定位置创建图文信息（文字板等） |
| [RemoveGraphicsByGraphicsID](#removegraphicsbygraphicsid) | 📘 按图文实例ID删除图文信息 |
| [RemoveGraphicsByObjID](#removegraphicsbyobjid) | 📘 删除指定生物上指定类型与ID的图文信息 |
| [RemoveGraphicsByPos](#removegraphicsbypos) | 📘 删除指定位置上指定类型与ID的图文信息 |
| [ReplaceAllGraphics](#replaceallgraphics) | 📘 将源对象上的所有图文信息迁移到目标对象 |
| [UpdateGraphicsProgressById](#updategraphicsprogressbyid) | 📘 按实例ID更新进度条图文的当前值/最大值 |
| [UpdateGraphicsTextById](#updategraphicstextbyid) | 📘 按实例ID更新文字板图文的内容（字体、透明度等） |
| [CreateflotageTextByActor](#createflotagetextbyactor) | 📘 在生物身上创建漂浮文字 |
| [CreateflotageTextByPos](#createflotagetextbypos) | 📘 在指定位置创建漂浮文字 |
| [MakeflotageText](#makeflotagetext) | 📘 创建漂浮文字图文信息数据（供创建接口使用） |
| [SnycGraphicsInfo2Client](#snycgraphicsinfo2client) 🔒 | 💡 同步图形信息到客户端（源码方法名错拼 Snyc，实为 Sync） |

## 详细接口

## FindGraphics [​](#findgraphics)

`Graphics:FindGraphics(x, y, z, playerid, itype)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量
  - playerid: [**`number`**](../enums.md#lua_type) 玩家/对象 ID
  - itype: [**`number`**](../enums.md#lua_type) 图形类型（GraphicsType）；取值见[枚举参考 · `GRAPHICS`](../enums.md#worldenum-graphics)（共 12 项，如 `GRAPHICS.GRAPHICS_HORNBOOK`）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回获取到的图形（类型：boolean）

- 该方法的其他说明：
  查找图形。转调 GraphicsApi:findGraphics(x, y, z, playerid, itype) 按坐标、玩家与类型查找图形，成功(ErrorCode.OK)返回 true，否则（含 GraphicsApi 未初始化）返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 查找图形
    local result = Graphics:FindGraphics(0, 0, 0, Player:GetHostUin(), 0)
    print(result)
```

**说明**

查找图形：转调 `GraphicsApi:findGraphics(x, y, z, playerid, itype)` 按坐标、玩家与类型查找。

**参数说明**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `x`/`y`/`z` | number | 坐标分量 |
| `playerid` | number | 玩家/对象 ID |
| `itype` | number | 图形类型（`GraphicsType`） |

> ⚠️ 未登记于 DevApiCfg；成功返回 true，否则（含 `GraphicsApi` 未初始化）返回 false。


## GetInnerGraphicsOffset [​](#getinnergraphicsoffset)

`Graphics:GetInnerGraphicsOffset(tuin, itype, callback)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - tuin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - itype: [**`number`**](../enums.md#lua_type) 类型(PlayerNameType) PlayerNameType；取值见[枚举参考 · `PlayerNameType`](../enums.md#cmpenv-playernametype)（共 3 项，如 `PlayerNameType.Nick`）
  - callback: [**`function`**](../enums.md#lua_type) 回调函数(参数为高度值)

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) （无返回值）

- 该方法的其他说明：
  获取玩家昵称/称号的偏移高度并通过回调返回（玩家脚本调用）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
Graphics:GetInnerGraphicsOffset(Player:GetHostUin(), PlayerNameType.Nick, function (height)

    if height == 0 then

        print("未展示")

    else

        print("高度", height)

    end

end)
```


## GetInnerGraphicsOffset_OnClient [​](#getinnergraphicsoffset_onclient)

`Graphics:GetInnerGraphicsOffset_OnClient(reportid, objid, tuin, itype)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - reportid: [**`number`**](../enums.md#lua_type) 上报 ID（回调请求 ID）
  - objid: [**`number`**](../enums.md#lua_type) 对象 ID
  - tuin: [**`number`**](../enums.md#lua_type) 玩家 uin
  - itype: [**`number`**](../enums.md#lua_type) 昵称/称号类型（PlayerNameType）；取值见[枚举参考 · `PlayerNameType`](../enums.md#cmpenv-playernametype)（共 3 项，如 `PlayerNameType.Nick`）

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 内部图形（昵称/称号）偏移高度；未取到为 0

- 该方法的其他说明：
  在客户端获取玩家昵称/称号（内部图形）的偏移高度。经 WorldMgr:getPlayerByUin 取玩家、再取其 getBody():getInnerGraphicsOffest(itype)，结果大于 0 时减 100。若有 reportid，则经 DataSycMgr:ReportResultToHost 上报结果。返回偏移高度（number，未取到为 0）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 在客户端获取玩家昵称/称号（内部图形）的偏移高度
    local result = Graphics:GetInnerGraphicsOffset_OnClient(0, Player:GetHostUin(), Player:GetHostUin(), 0)
    print(result)
```

**说明**

在客户端获取玩家昵称/称号（内部图形）的偏移高度：经 `WorldMgr:getPlayerByUin(tuin)` 取玩家，再取其 `getBody():getInnerGraphicsOffest(itype)`；结果大于 0 时减 100。若传入 `reportid`，经 `DataSycMgr:ReportResultToHost` 上报结果。

**参数说明**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `reportid` | number | 上报 ID（回调请求 ID） |
| `objid` | number | 对象 ID |
| `tuin` | number | 玩家 uin |
| `itype` | number | 昵称/称号类型（`PlayerNameType`） |

> ⚠️ 返回偏移高度（number，未取到为 0）。


## CreateBrushByPos [​](#createbrushbypos)

`Graphics:CreateBrushByPos(pos, dim, color, showuin, itype, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - pos: [**`table`**](../enums.md#lua_type) 位置坐标{x,y,z}
  - dim: [**`table`**](../enums.md#lua_type) 尺寸{x,y,z}
  - color: [**`number / string`**](../enums.md#lua_type) 颜色值(0xFFFFFF)
  - showuin: [**`number`**](../enums.md#lua_type) 显示玩家Uin(0全部)
  - itype: [**`number`**](../enums.md#lua_type) 类别ID
  - worldId: [**`number`**](../enums.md#lua_type) 星球ID(可选)

- 返回值及类型：
  - id: [**`number`**](../enums.md#lua_type) 笔刷实例ID；失败返回false

- 该方法的其他说明：
  在指定位置创建笔刷区域图文<1.54+>  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x, y, z = Actor:GetPosition(Player:GetHostUin())

local pos = {x = x, y = y, z = z}

local dim = {x = 3, y = 3, z = 3}

local itype = 11

-- 在玩家位置创建一个3x3x3的方块预览

local graphicsid =  Graphics:CreateBrushByPos( pos, dim, 0xFF00ff, Player:GetHostUin(), itype)
```


## CreateGraphicsArrowByActorToActor [​](#creategraphicsarrowbyactortoactor)

`Graphics:CreateGraphicsArrowByActorToActor(objid, info, dir, offset)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID
  - info: [**`table`**](../enums.md#lua_type) 图文信息
  - dir: [**`table`**](../enums.md#lua_type) 方向{x,y,z}
  - offset: [**`number`**](../enums.md#lua_type) 方向偏移距离

- 参数结构说明：

  **`info`**

  `info` 由 `Graphics:MakeGraphicsArrowToActor` 生成；`dir` 为三分量方向向量：

  ```lua
  local info = Graphics:MakeGraphicsArrowToActor(Player:GetHostUin(), 1, [=[0xff9800]=], 1)
  Graphics:CreateGraphicsArrowByActorToActor(objid, info, { x = 0, y = 0, z = 1 }, { x = 0, y = 0, z = 0 })
  ```

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否创建成功

- 该方法的其他说明：
  创建从生物指向生物的箭头  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = Graphics:CreateGraphicsArrowByActorToActor(Player:GetHostUin(), Graphics:MakeGraphicsArrowToActor(Player:GetHostUin(), 1, [=[0xf44336]=], 1), {x = 0, y = 1, z = 0}, 20)
```


## CreateGraphicsArrowByActorToPos [​](#creategraphicsarrowbyactortopos)

`Graphics:CreateGraphicsArrowByActorToPos(objid, info, dir, offset)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID
  - info: [**`table`**](../enums.md#lua_type) 图文信息(MakeGraphicsArrowToPos等) Graphics
  - dir: [**`table`**](../enums.md#lua_type) 方向{x,y,z}
  - offset: [**`number`**](../enums.md#lua_type) 方向偏移距离

- 参数结构说明：

  **`info`**

  `info` 由 `Graphics:MakeGraphicsArrowToPos` 生成（`pos` / `size` / `color` / `id` / `Type`）：

  ```lua
  local info = Graphics:MakeGraphicsArrowToPos(10, 50, 10, 1, [=[0xff9800]=], 1)
  Graphics:CreateGraphicsArrowByActorToPos(objid, info, { x = 0, y = 0, z = 0 }, 0)
  ```

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否创建成功

- 该方法的其他说明：
  创建从生物指向位置的箭头  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x, y, z = Actor:GetPosition(Player:GetHostUin())

local isSuccess = Graphics:CreateGraphicsArrowByActorToPos(Player:GetHostUin(), Graphics:MakeGraphicsArrowToPos(x + 10, y, z, 1, [=[0xf44336]=], 1), {x = 0, y = 1, z = 0}, 20)
```


## CreateGraphicsArrowByPosToActor [​](#creategraphicsarrowbypostoactor)

`Graphics:CreateGraphicsArrowByPosToActor(pos, info, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - pos: [**`table`**](../enums.md#lua_type) 位置坐标{x,y,z}
  - info: [**`table`**](../enums.md#lua_type) 图文信息
  - worldId: [**`number`**](../enums.md#lua_type) 星球ID(可选)

- 参数结构说明：

  **`info`**

  `info` 由 `Graphics:MakeGraphicsArrowToActor` 生成（`objid` / `size` / `color` / `id` / `Type`）：

  ```lua
  local info = Graphics:MakeGraphicsArrowToActor(Player:GetHostUin(), 1, [=[0xff9800]=], 1)
  Graphics:CreateGraphicsArrowByPosToActor({ x = 0, y = 50, z = 0 }, info, 0)
  ```

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否创建成功

- 该方法的其他说明：
  创建从位置指向生物的箭头  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x, y, z = Actor:GetPosition(Player:GetHostUin())

y = y + 3

local isSuccess = Graphics:CreateGraphicsArrowByPosToActor({x = x, y = y, z = z}, Graphics:MakeGraphicsArrowToActor(Player:GetHostUin(), 1, [=[0xf44336]=], 1), WorldId)
```


## CreateGraphicsArrowByPosToPos [​](#creategraphicsarrowbypostopos)

`Graphics:CreateGraphicsArrowByPosToPos(pos, info, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - pos: [**`table`**](../enums.md#lua_type) 位置坐标{x,y,z}
  - info: [**`table`**](../enums.md#lua_type) 图文信息
  - worldId: [**`number`**](../enums.md#lua_type) 星球ID(可选)

- 参数结构说明：

  **`info`**

  `info` 由 `Graphics:MakeGraphicsArrowToPos` 生成（`pos` / `size` / `color` / `id` / `Type`）：

  ```lua
  local info = Graphics:MakeGraphicsArrowToPos(10, 50, 10, 1, [=[0xff9800]=], 1)
  Graphics:CreateGraphicsArrowByPosToPos({ x = 0, y = 50, z = 0 }, info, 0)
  ```

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否创建成功

- 该方法的其他说明：
  创建从位置指向位置的箭头  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x, y, z = Actor:GetPosition(Player:GetHostUin())

y = y + 3

local isSuccess = Graphics:CreateGraphicsArrowByPosToPos({x = x, y = y, z = z}, Graphics:MakeGraphicsArrowToPos(x + 10, y, z, 1, [=[0xf44336]=], 1), WorldId)
```


## MakeGraphicsArrowToActor [​](#makegraphicsarrowtoactor)

`Graphics:MakeGraphicsArrowToActor(objid, size, color, itype)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID
  - size: [**`number`**](../enums.md#lua_type) 缩放值(可选)
  - color: [**`number / string`**](../enums.md#lua_type) 颜色值(0xFFFFFF)
  - itype: [**`number`**](../enums.md#lua_type) 箭头ID

- 返回值及类型：
  - obj: [**`table`**](../enums.md#lua_type) 箭头信息表；失败返回nil

- 返回表字段：

  返回箭头信息表（`color` 为空返回 `nil`），字段：`objid` / `size` / `color` / `id` / `Type`（`GRAPHICS_ARROW_ACTOR`）：

  ```lua
  local info = Graphics:MakeGraphicsArrowToActor(Player:GetHostUin(), 1, [=[0xff9800]=], 1)
  ```

- 该方法的其他说明：
  生成指向对象的箭头图文信息数据（供创建接口使用）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local data = Graphics:MakeGraphicsArrowToActor(Player:GetHostUin(), 1, [=[0xf44336]=], 1)
```


## MakeGraphicsArrowToPos [​](#makegraphicsarrowtopos)

`Graphics:MakeGraphicsArrowToPos(x, y, z, size, color, itype)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 方块X
  - y: [**`number`**](../enums.md#lua_type) 方块Y
  - z: [**`number`**](../enums.md#lua_type) 方块Z
  - size: [**`number`**](../enums.md#lua_type) 缩放值(可选)
  - color: [**`number / string`**](../enums.md#lua_type) 颜色值(0xFFFFFF)
  - itype: [**`number`**](../enums.md#lua_type) 箭头ID

- 返回值及类型：
  - obj: [**`table`**](../enums.md#lua_type) 箭头信息表；失败返回nil

- 返回表字段：

  返回箭头信息表（`color` 为空返回 `nil`），字段：`pos` / `size` / `color` / `id` / `Type`（`GRAPHICS_ARROW_POS`）：

  ```lua
  local info = Graphics:MakeGraphicsArrowToPos(10, 50, 10, 1, [=[0xff9800]=], 1)
  ```

- 该方法的其他说明：
  生成指向位置的箭头图文信息数据（供创建接口使用）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x, y, z = Actor:GetPosition(Player:GetHostUin())

local data = Graphics:MakeGraphicsArrowToPos(x + 10, y, z, 1, [=[0xf44336]=], 1)
```


## MakeGraphicsImage [​](#makegraphicsimage)

`Graphics:MakeGraphicsImage(imgid, scale, apha, itype)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - imgid: [**`string`**](../enums.md#lua_type) 图片资源ID
  - scale: [**`number`**](../enums.md#lua_type) 缩放值(可选)
  - apha: [**`number`**](../enums.md#lua_type) 透明度(0~100,可选)
  - itype: [**`number`**](../enums.md#lua_type) 图片ID

- 返回值及类型：
  - obj: [**`table`**](../enums.md#lua_type) 图片信息表；参数无效返回nil

- 返回表字段：

  返回图片信息表（`imgid` / `itype` 缺失返回 `nil`）：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `imgid` | number | 图片资源 ID |
  | `scale` | number | 缩放（默认 1） |
  | `apha` | number | 透明度 |
  | `id` | number | 图形 ID |
  | `Type` | number | 图形类型常量（`GRAPHICS_IMAGE`） |

  ```lua
  local info = Graphics:MakeGraphicsImage(1, 1, 1, 1)
  ```

- 该方法的其他说明：
  生成图片图文信息数据（供创建接口使用）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local data = Graphics:MakeGraphicsImage([=[0_10004]=], 1, 100, 1)
```


## CreateGraphicsImageByActor [​](#creategraphicsimagebyactor)

`Graphics:CreateGraphicsImageByActor(objid, info, dir, offest, x2, y2)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID
  - info: [**`table`**](../enums.md#lua_type) 图文信息
  - dir: [**`table`**](../enums.md#lua_type) 方向{x,y,z}
  - offest: [**`number`**](../enums.md#lua_type) 方向偏移距离
  - x2: [**`number`**](../enums.md#lua_type) X偏移(可选)
  - y2: [**`number`**](../enums.md#lua_type) Y偏移(可选)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否创建成功

- 该方法的其他说明：
  在生物上创建图像图文  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = Graphics:CreateGraphicsImageByActor(Player:GetHostUin(), Graphics:MakeGraphicsImage([=[0_10004]=], 1, 100, 1), {x = 0, y = 1, z = 0}, 200)
```


## CreateGraphicsImageByPos [​](#creategraphicsimagebypos)

`Graphics:CreateGraphicsImageByPos(x, y, z, info, x2, y2, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 方块X
  - y: [**`number`**](../enums.md#lua_type) 方块Y
  - z: [**`number`**](../enums.md#lua_type) 方块Z
  - info: [**`table`**](../enums.md#lua_type) 图文信息(MakeGraphicsImage) Graphics
  - x2: [**`number`**](../enums.md#lua_type) X偏移(可选)
  - y2: [**`number`**](../enums.md#lua_type) Y偏移(可选)
  - worldId: [**`number`**](../enums.md#lua_type) 星球ID(可选)

- 参数结构说明：

  **`info`**

  `info` 由 `Graphics:MakeGraphicsImage` 生成：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `imgid` | number | 图片资源 ID |
  | `scale` | number | 缩放（默认 1） |
  | `apha` | number | 透明度 |
  | `id` | number | 图形 ID |
  | `Type` | number | 图形类型常量（`GRAPHICS_IMAGE`） |

  ```lua
  local info = Graphics:MakeGraphicsImage(1, 1, 1, 1)
  Graphics:CreateGraphicsImageByPos(0, 50, 0, info, 0, 0, 0)
  ```

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否创建成功

- 该方法的其他说明：
  在指定位置创建图像图文  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x, y, z = Actor:GetPosition(Player:GetHostUin())

y = y + 3

local isSuccess = Graphics:CreateGraphicsImageByPos(x, y, z, Graphics:MakeGraphicsImage([=[0_10004]=], 1, 100, 1), WorldId)
```


## CreateGraphicsLineByActorToActor [​](#creategraphicslinebyactortoactor)

`Graphics:CreateGraphicsLineByActorToActor(objid, info, dir, offset)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID
  - info: [**`table`**](../enums.md#lua_type) 图文信息
  - dir: [**`table`**](../enums.md#lua_type) 方向{x,y,z}
  - offset: [**`number`**](../enums.md#lua_type) 方向偏移距离

- 参数结构说明：

  **`info`**

  `info` 由 `Graphics:MakeGraphicsLineToActor` 生成：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `objid` | number | 目标对象 ID |
  | `size` | number | 线宽 |
  | `color` | number | 颜色（十六进制数值） |
  | `id` | number | 线 ID |
  | `Type` | number | 图形类型常量 |

  ```lua
  local info = Graphics:MakeGraphicsLineToActor(Player:GetHostUin(), 1, [=[0xff0000]=], 1)
  Graphics:CreateGraphicsLineByActorToActor(objid, info, { x = 0, y = 0, z = 0 }, 0)
  ```

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否创建成功

- 该方法的其他说明：
  创建生物到生物的线  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = Graphics:CreateGraphicsLineByActorToActor(Player:GetHostUin(), Graphics:MakeGraphicsLineToActor(Player:GetHostUin(), 1, [=[0xf44336]=], 1), {x = 0, y = 1, z = 0}, 500)
```


## CreateGraphicsLineByActorToPos [​](#creategraphicslinebyactortopos)

`Graphics:CreateGraphicsLineByActorToPos(objid, info, dir, offset)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID
  - info: [**`table`**](../enums.md#lua_type) 图文信息
  - dir: [**`table`**](../enums.md#lua_type) 方向{x,y,z}
  - offset: [**`number`**](../enums.md#lua_type) 方向偏移距离

- 参数结构说明：

  **`info`**

  `info` 由 `Graphics:MakeGraphicsLineToPos` 生成（字段：`pos` / `size` / `color` / `id` / `Type`），
  `dir` / `offset` 控制相对朝向与偏移：

  ```lua
  local info = Graphics:MakeGraphicsLineToPos(10, 50, 10, 1, [=[0xff0000]=], 1)
  Graphics:CreateGraphicsLineByActorToPos(Player:GetHostUin(), info, { x = 0, y = 0, z = 0 }, 0)
  ```

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否创建成功

- 该方法的其他说明：
  创建生物到位置的线  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x, y, z = Actor:GetPosition(Player:GetHostUin())

local isSuccess = Graphics:CreateGraphicsLineByActorToPos(Player:GetHostUin(), Graphics:MakeGraphicsLineToPos(x + 10, y, z, 1, [=[0xf44336]=], 1), {x = 0, y = 1, z = 0}, 20)
```


## CreateGraphicsLineByPosToActor [​](#creategraphicslinebypostoactor)

`Graphics:CreateGraphicsLineByPosToActor(pos, info, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - pos: [**`table`**](../enums.md#lua_type) 位置坐标{x,y,z}
  - info: [**`table`**](../enums.md#lua_type) 图文信息
  - worldId: [**`number`**](../enums.md#lua_type) 星球ID(可选)

- 参数结构说明：

  **`info`**

  `info` 由 `Graphics:MakeGraphicsLineToActor` 生成（`objid` / `size` / `color` / `id` / `Type`）：

  ```lua
  local info = Graphics:MakeGraphicsLineToActor(Player:GetHostUin(), 1, [=[0xff0000]=], 1)
  Graphics:CreateGraphicsLineByPosToActor({ x = 0, y = 50, z = 0 }, info, 0)
  ```

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否创建成功

- 该方法的其他说明：
  创建位置到生物的线  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x, y, z = Actor:GetPosition(Player:GetHostUin())

x = x + 3

local isSuccess = Graphics:CreateGraphicsLineByPosToActor({x = x, y = y, z = z}, Graphics:MakeGraphicsLineToActor(Player:GetHostUin(), 1, [=[0xf44336]=], 1), WorldId)
```


## CreateGraphicsLineByPosToPos [​](#creategraphicslinebypostopos)

`Graphics:CreateGraphicsLineByPosToPos(pos, info, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - pos: [**`table`**](../enums.md#lua_type) 位置坐标{x,y,z}
  - info: [**`table`**](../enums.md#lua_type) 图文信息
  - worldId: [**`number`**](../enums.md#lua_type) 星球ID(可选)

- 参数结构说明：

  **`info`**

  `info` **必须**由 `Graphics:MakeGraphicsLineToPos` 生成，其字段为：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `pos` | table | 目标点 `{ x, y, z }` |
  | `size` | number | 线宽（默认 1） |
  | `color` | number | 颜色（十六进制数值，缺省白色） |
  | `id` | number | 线 ID（用于后续更新/删除） |
  | `Type` | number | 图形类型常量（由 Make 函数写入，勿改） |

  ```lua
  local info = Graphics:MakeGraphicsLineToPos(10, 50, 10, 1, [=[0xff0000]=], 1)
  Graphics:CreateGraphicsLineByPosToPos({ x = 0, y = 50, z = 0 }, info, 0)
  ```

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否创建成功

- 该方法的其他说明：
  创建位置到位置的线  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- info 必须由 MakeGraphicsLineToPos 生成
local info = Graphics:MakeGraphicsLineToPos(10, 50, 10, 1, [=[0xff0000]=], 1)

local ok = Graphics:CreateGraphicsLineByPosToPos({ x = 0, y = 50, z = 0 }, info, 0)
print("创建连线:", ok)
```


## MakeGraphicsLineToActor [​](#makegraphicslinetoactor)

`Graphics:MakeGraphicsLineToActor(objid, size, color, itype)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 目标对象 ID
  - size: [**`number`**](../enums.md#lua_type) 缩放值（可选，默认 1）
  - color: [**`string`**](../enums.md#lua_type) 颜色（十六进制，如 0xF44336）
  - itype: [**`number`**](../enums.md#lua_type) 线 ID

- 返回值及类型：
  - info: [**`table`**](../enums.md#lua_type) 线信息内容

- 返回表字段：

  返回以「目标对象」定义的线信息表（`color` 为空返回 `nil`）：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `objid` | number | 目标对象 ID |
  | `size` | number | 线宽 |
  | `color` | number | 颜色数值 |
  | `id` | number | 线 ID |
  | `Type` | number | 图形类型常量（`GRAPHICS_LINE_ACTOR`） |

  ```lua
  local info = Graphics:MakeGraphicsLineToActor(Player:GetHostUin(), 1, [=[0xff0000]=], 1)
  ```

- 该方法的其他说明：
  生成指向角色的线图文信息数据（供创建接口使用）。缺少 color 时返回 nil；否则以 objid、size（默认 1）、颜色、线ID(itype) 构造一条 Type 为 GRAPHICS_LINE_ACTOR 的线信息表返回。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local data = Graphics:MakeGraphicsLineToActor(Player:GetHostUin(), 1, [=[0xf44336]=], 1)
```

**说明**

生成指向角色的线图文信息数据（供创建接口使用）：缺少 `color` 时返回 nil，否则以 `objid`、`size`、颜色、线ID 构造一条 `Type` 为 `GRAPHICS_LINE_ACTOR` 的线信息表。

**参数说明**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `objid` | number | 目标对象 ID |
| `size` | number | 缩放值（可选，默认 1） |
| `color` | string | 颜色（十六进制，如 `0xF44336`） |
| `itype` | number | 线 ID |

```lua
local info = Graphics:MakeGraphicsLineToActor(Player:GetHostUin(), 1, [=[0xf44336]=], 1)
local ok = Graphics:CreateGraphicsLineByActorToActor(Player:GetHostUin(), info, {x = 0, y = 1, z = 0}, 500)
```

> ⚠️ 未登记于 DevApiCfg；缺少 `color` 返回 nil。


## MakeGraphicsLineToPos [​](#makegraphicslinetopos)

`Graphics:MakeGraphicsLineToPos(x, y, z, size, color, itype)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 方块X
  - y: [**`number`**](../enums.md#lua_type) 方块Y
  - z: [**`number`**](../enums.md#lua_type) 方块Z
  - size: [**`number`**](../enums.md#lua_type) 缩放值(可选)
  - color: [**`number / string`**](../enums.md#lua_type) 颜色值(0xFFFFFF)
  - itype: [**`number`**](../enums.md#lua_type) 线ID

- 返回值及类型：
  - obj: [**`table`**](../enums.md#lua_type) 线信息表；失败返回nil

- 返回表字段：

  返回以「目标坐标」定义的线信息表（`color` 为空返回 `nil`）：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `pos` | table | 目标点 `{ x, y, z }` |
  | `size` | number | 线宽（默认 1） |
  | `color` | number | 颜色数值 |
  | `id` | number | 线 ID |
  | `Type` | number | 图形类型常量（`GRAPHICS_LINE_POS`） |

  ```lua
  local info = Graphics:MakeGraphicsLineToPos(10, 50, 10, 1, [=[0xff0000]=], 1)
  ```

- 该方法的其他说明：
  生成指向位置的线图文信息数据（供创建接口使用）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x, y, z = Actor:GetPosition(Player:GetHostUin())

local data = Graphics:MakeGraphicsLineToPos(x + 10, y, z, 1, [=[0xf44336]=], 1)
```


## CreateGraphicsNavPathByActorToPos [​](#creategraphicsnavpathbyactortopos)

`Graphics:CreateGraphicsNavPathByActorToPos(objid, info, dir, offset)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID
  - info: [**`table`**](../enums.md#lua_type) 图文信息(含pos、id、tCanSeePlayers等) Player
  - dir: [**`table`**](../enums.md#lua_type) 方向{x,y,z}
  - offset: [**`number`**](../enums.md#lua_type) 方向偏移距离

- 参数结构说明：

  **`info`**

  `info` 由 `Graphics:MakeGraphicsNavPathToPos` 生成：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `pos` | table | 目标点 `{ x, y, z }` |
  | `id` | number | 寻路图 ID |
  | `Type` | number | 图形类型常量（`GRAPHICS_NAVPATH_POS`） |
  | `tCanSeePlayers` | boolean | 是否只对指定玩家可见 |

  ```lua
  local info = Graphics:MakeGraphicsNavPathToPos(10, 50, 10, 1, true)
  Graphics:CreateGraphicsNavPathByActorToPos(Player:GetHostUin(), info, { x = 0, y = 0, z = 0 }, 0)
  ```

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否创建成功

- 该方法的其他说明：
  创建生物到位置的寻路引导线  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local bool = Graphics:CreateGraphicsNavPathByActorToPos(objid, info, dir, offset)
```


## MakeGraphicsNavPathToPos [​](#makegraphicsnavpathtopos)

`Graphics:MakeGraphicsNavPathToPos(x, y, z, itype, tCanSeePlayers)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 方块X
  - y: [**`number`**](../enums.md#lua_type) 方块Y
  - z: [**`number`**](../enums.md#lua_type) 方块Z
  - itype: [**`number`**](../enums.md#lua_type) 线ID

- 返回值及类型：
  - obj: [**`table`**](../enums.md#lua_type) 寻路线信息表

- 返回表字段：

  返回寻路线信息表：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `pos` | table | 终点 `{ x, y, z }` |
  | `id` | number | 寻路图 ID |
  | `Type` | number | 图形类型常量（`GRAPHICS_NAVPATH_POS`） |
  | `tCanSeePlayers` | boolean | 是否只对指定玩家可见 |

  ```lua
  local info = Graphics:MakeGraphicsNavPathToPos(10, 50, 10, 1, true)
  ```

- 该方法的其他说明：
  生成指向位置的寻路引导线图文信息数据（供创建接口使用）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local obj = Graphics:MakeGraphicsNavPathToPos(x, y, z, itype, tCanSeePlayers)
```


## MakeGraphicsProgress [​](#makegraphicsprogress)

`Graphics:MakeGraphicsProgress(v1, v2, color, itype)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - v1: [**`number`**](../enums.md#lua_type) 当前值
  - v2: [**`number`**](../enums.md#lua_type) 最大值
  - color: [**`number / string`**](../enums.md#lua_type) 颜色值(0xFFFFFF)
  - itype: [**`number`**](../enums.md#lua_type) 进度条ID

- 返回值及类型：
  - obj: [**`table`**](../enums.md#lua_type) 进度条信息表；失败返回nil

- 返回表字段：

  返回进度条信息表（`color` 为空返回 `nil`）：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `curvalue` | number | 当前值 |
  | `maxvalue` | number | 最大值 |
  | `color` | number | 颜色数值（非法颜色回落 `16777215`） |
  | `itype` | number | 类型 |
  | `Type` | number | 图形类型常量（`GRAPHICS_PROGRESS`） |

  ```lua
  local info = Graphics:MakeGraphicsProgress(50, 100, [=[0x00ff00]=], 1)
  ```

- 该方法的其他说明：
  创建进度条图文信息数据（供创建接口使用）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local info = Graphics:MakeGraphicsProgress(50, 100, [=[0x00ff00]=], 1)
print(info.curvalue, info.maxvalue, string.format("0x%x", info.color))

local objid = Graphics:CreateGraphicsProgressByPos(0, 50, 0, info, 0, 0, 0)
```


## CreateGraphicsProgressByActor [​](#creategraphicsprogressbyactor)

`Graphics:CreateGraphicsProgressByActor(objid, info, dir, offest, x2, y2)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID
  - info: [**`table`**](../enums.md#lua_type) 图文信息
  - dir: [**`table`**](../enums.md#lua_type) 方向{x,y,z}
  - offest: [**`number`**](../enums.md#lua_type) 方向偏移距离
  - x2: [**`number`**](../enums.md#lua_type) X偏移(可选)
  - y2: [**`number`**](../enums.md#lua_type) Y偏移(可选)

- 返回值及类型：
  - id: [**`number`**](../enums.md#lua_type) 图文实例ID；失败返回nil

- 该方法的其他说明：
  在生物身上创建进度条  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local data = Graphics:CreateGraphicsProgressByActor(Player:GetHostUin(), Graphics:MakeGraphicsProgress(99, 100, [=[0xf44336]=], 1), {x = 0, y = 1, z = 0}, 100)
```


## CreateGraphicsProgressByPos [​](#creategraphicsprogressbypos)

`Graphics:CreateGraphicsProgressByPos(x, y, z, info, x2, y2, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 方块X
  - y: [**`number`**](../enums.md#lua_type) 方块Y
  - z: [**`number`**](../enums.md#lua_type) 方块Z
  - info: [**`table`**](../enums.md#lua_type) 图文信息(MakeGraphicsProgress) Graphics
  - x2: [**`number`**](../enums.md#lua_type) X偏移(可选)
  - y2: [**`number`**](../enums.md#lua_type) Y偏移(可选)
  - worldId: [**`number`**](../enums.md#lua_type) 星球ID(可选)

- 参数结构说明：

  **`info`**

  `info` 由 `Graphics:MakeGraphicsProgress` 生成：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `curvalue` | number | 当前值 |
  | `maxvalue` | number | 最大值 |
  | `color` | number | 颜色（十六进制数值，缺省白色） |
  | `itype` | number | 进度条类型 |
  | `Type` | number | 图形类型常量（`GRAPHICS_PROGRESS`） |

  ```lua
  local info = Graphics:MakeGraphicsProgress(50, 100, [=[0x00ff00]=], 1)
  Graphics:CreateGraphicsProgressByPos(0, 50, 0, info, 0, 0, 0)
  ```

- 返回值及类型：
  - id: [**`number`**](../enums.md#lua_type) 图文实例ID；失败返回nil

- 该方法的其他说明：
  在指定位置创建进度条  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x, y, z = Actor:GetPosition(Player:GetHostUin())

local data = Graphics:CreateGraphicsProgressByPos(x, y, z, Graphics:MakeGraphicsProgress(100, 101, [=[0xf44336]=], 1), WorldId)
```


## CreateGraphicsSurfaceByActorToActor [​](#creategraphicssurfacebyactortoactor)

`Graphics:CreateGraphicsSurfaceByActorToActor(objid, info, dir, offset)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID
  - info: [**`table`**](../enums.md#lua_type) 图文信息
  - dir: [**`table`**](../enums.md#lua_type) 方向{x,y,z}
  - offset: [**`number`**](../enums.md#lua_type) 方向偏移距离

- 参数结构说明：

  **`info`**

  `info` 由 `Graphics:MakeGraphicsSurfaceToActor` 生成（`objid` / `size` / `color` / `id` / `Type`）：

  ```lua
  local info = Graphics:MakeGraphicsSurfaceToActor(Player:GetHostUin(), 1, [=[0x2196f3]=], 1)
  Graphics:CreateGraphicsSurfaceByActorToActor(objid, info, { x = 0, y = 0, z = 0 }, 0)
  ```

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否创建成功

- 该方法的其他说明：
  创建生物到生物的面  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = Graphics:CreateGraphicsSurfaceByActorToActor(Player:GetHostUin(), Graphics:MakeGraphicsSurfaceToActor(Player:GetHostUin(), 1, [=[0xf44336]=], 1), {x = -1, y = 0, z = 0}, 500)
```


## CreateGraphicsSurfaceByActorToPos [​](#creategraphicssurfacebyactortopos)

`Graphics:CreateGraphicsSurfaceByActorToPos(objid, info, dir, offset)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID
  - info: [**`table`**](../enums.md#lua_type) 图文信息
  - dir: [**`table`**](../enums.md#lua_type) 方向{x,y,z}
  - offset: [**`number`**](../enums.md#lua_type) 方向偏移距离

- 参数结构说明：

  **`info`**

  `info` 由 `Graphics:MakeGraphicsSurfaceToPos` 生成（同 `CreateGraphicsSurfaceByPosToPos`）：

  ```lua
  local info = Graphics:MakeGraphicsSurfaceToPos(10, 50, 10, 1, [=[0x2196f3]=], 1)
  Graphics:CreateGraphicsSurfaceByActorToPos(objid, info, { x = 0, y = 0, z = 0 }, 0)
  ```

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否创建成功

- 该方法的其他说明：
  创建生物到位置的面  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x, y, z = Actor:GetPosition(Player:GetHostUin())

local isSuccess = Graphics:CreateGraphicsSurfaceByActorToPos(Player:GetHostUin(), Graphics:MakeGraphicsSurfaceToPos(x + 10, y, z, 1, [=[0xf44336]=], 1), {x = 0, y = 1, z = 0}, 20)
```


## CreateGraphicsSurfaceByPosToActor [​](#creategraphicssurfacebypostoactor)

`Graphics:CreateGraphicsSurfaceByPosToActor(pos, info, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - pos: [**`table`**](../enums.md#lua_type) 位置坐标{x,y,z}
  - info: [**`table`**](../enums.md#lua_type) 图文信息
  - worldId: [**`number`**](../enums.md#lua_type) 星球ID(可选)

- 参数结构说明：

  **`info`**

  `info` 由 `Graphics:MakeGraphicsSurfaceToActor` 生成（同 `CreateGraphicsSurfaceByActorToActor`）：

  ```lua
  local info = Graphics:MakeGraphicsSurfaceToActor(Player:GetHostUin(), 1, [=[0x2196f3]=], 1)
  Graphics:CreateGraphicsSurfaceByPosToActor({ x = 0, y = 50, z = 0 }, info, 0)
  ```

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否创建成功

- 该方法的其他说明：
  创建位置到生物的面  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x, y, z = Actor:GetPosition(Player:GetHostUin())

y = y + 3

local isSuccess = Graphics:CreateGraphicsSurfaceByPosToActor({x = x, y = y, z = z}, Graphics:MakeGraphicsSurfaceToActor(Player:GetHostUin(), 1, [=[0xf44336]=], 1), WorldId)
```


## CreateGraphicsSurfaceByPosToPos [​](#creategraphicssurfacebypostopos)

`Graphics:CreateGraphicsSurfaceByPosToPos(pos, info, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - pos: [**`table`**](../enums.md#lua_type) 位置坐标{x,y,z}
  - info: [**`table`**](../enums.md#lua_type) 图文信息
  - worldId: [**`number`**](../enums.md#lua_type) 星球ID(可选)

- 参数结构说明：

  **`info`**

  `info` 由 `Graphics:MakeGraphicsSurfaceToPos` 生成（`pos` / `size` / `color` / `id` / `Type`）：

  ```lua
  local info = Graphics:MakeGraphicsSurfaceToPos(10, 50, 10, 1, [=[0x2196f3]=], 1)
  Graphics:CreateGraphicsSurfaceByPosToPos({ x = 0, y = 50, z = 0 }, info, 0)
  ```

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否创建成功

- 该方法的其他说明：
  创建位置到位置的面  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x, y, z = Actor:GetPosition(Player:GetHostUin())

y = y + 3

local isSuccess = Graphics:CreateGraphicsSurfaceByPosToPos({x = x, y = y, z = z}, Graphics:MakeGraphicsSurfaceToPos(x + 10, y, z, 1, [=[0xf44336]=], 1), WorldId)
```


## MakeGraphicsSurfaceToActor [​](#makegraphicssurfacetoactor)

`Graphics:MakeGraphicsSurfaceToActor(objid, size, color, itype)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 目标对象 ID
  - size: [**`number`**](../enums.md#lua_type) 缩放值（可选，默认 1）
  - color: [**`string`**](../enums.md#lua_type) 颜色（十六进制，如 0xF44336）
  - itype: [**`number`**](../enums.md#lua_type) 面 ID

- 返回值及类型：
  - info: [**`table`**](../enums.md#lua_type) 面信息内容

- 返回表字段：

  返回面信息表（`color` 为空返回 `nil`），字段：`objid` / `size` / `color` / `id` / `Type`（`GRAPHICS_SURFACE_ACTOR`）：

  ```lua
  local info = Graphics:MakeGraphicsSurfaceToActor(Player:GetHostUin(), 1, [=[0x2196f3]=], 1)
  ```

- 该方法的其他说明：
  生成指向角色的面图文信息数据（供创建接口使用）。缺少 color 时返回 nil；否则以 objid、size（默认 1）、颜色、面ID(itype) 构造一条 Type 为 GRAPHICS_SURFACE_ACTOR 的面信息表返回。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local data = Graphics:MakeGraphicsSurfaceToActor(Player:GetHostUin(), 1, [=[0xf44336]=], 1)
```

**说明**

生成指向角色的面图文信息数据（供创建接口使用）：缺少 `color` 时返回 nil，否则以 `objid`、`size`、颜色、面ID 构造一条 `Type` 为 `GRAPHICS_SURFACE_ACTOR` 的面信息表。

**参数说明**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `objid` | number | 目标对象 ID |
| `size` | number | 缩放值（可选，默认 1） |
| `color` | string | 颜色（十六进制，如 `0xF44336`） |
| `itype` | number | 面 ID |

> ⚠️ 未登记于 DevApiCfg；缺少 `color` 返回 nil。


## MakeGraphicsSurfaceToPos [​](#makegraphicssurfacetopos)

`Graphics:MakeGraphicsSurfaceToPos(x, y, z, size, color, itype)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 方块X
  - y: [**`number`**](../enums.md#lua_type) 方块Y
  - z: [**`number`**](../enums.md#lua_type) 方块Z
  - size: [**`number`**](../enums.md#lua_type) 缩放值(可选)
  - color: [**`number / string`**](../enums.md#lua_type) 颜色值(0xFFFFFF)
  - itype: [**`number`**](../enums.md#lua_type) 面ID

- 返回值及类型：
  - obj: [**`table`**](../enums.md#lua_type) 面信息表；失败返回nil

- 返回表字段：

  返回面信息表（`color` 为空返回 `nil`），字段：`pos` / `size` / `color` / `id` / `Type`（`GRAPHICS_SURFACE_POS`）：

  ```lua
  local info = Graphics:MakeGraphicsSurfaceToPos(10, 50, 10, 1, [=[0x2196f3]=], 1)
  ```

- 该方法的其他说明：
  生成指向位置的面图文信息数据（供创建接口使用）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x, y, z = Actor:GetPosition(Player:GetHostUin())

local data = Graphics:MakeGraphicsSurfaceToPos(x + 10, y, z, 1, [=[0xf44336]=], 1)
```


## MakeGraphicsText [​](#makegraphicstext)

`Graphics:MakeGraphicsText(title, font, apha, itype, autoWrap)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - title: [**`string`**](../enums.md#lua_type) 文本内容
  - font: [**`number`**](../enums.md#lua_type) 字体大小
  - apha: [**`number`**](../enums.md#lua_type) 不透明度
  - itype: [**`number`**](../enums.md#lua_type) 文字板ID
  - autoWrap: [**`number`**](../enums.md#lua_type) 是否自动换行(默认1)

- 返回值及类型：
  - obj: [**`table`**](../enums.md#lua_type) 文字板信息表；失败返回nil

- 返回表字段：

  返回文字板信息表（`title` 为空返回 `nil`）：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `title` | string | 文本（`\n` 已转义为换行） |
  | `fontsize` | number | 字号 |
  | `apha` | number | 透明度 |
  | `itype` | number | 文字板类型 |
  | `Type` | number | 图形类型常量（`GRAPHICS_HORNBOOK`） |
  | `autoWrap` | number | `1` 自动换行 / `0` 不换行 |

  ```lua
  local info = Graphics:MakeGraphicsText("公告", 14, 1, 1, false)
  print(info.Type, info.autoWrap)
  ```

- 该方法的其他说明：
  创建文字板图文信息数据（供创建接口使用）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local info = Graphics:MakeGraphicsText("公告文本", 14, 1, 1, false)

print("title =", info.title, "fontsize =", info.fontsize, "Type =", info.Type)

local objid = Graphics:CreateGraphicsTxtByPos(0, 50, 0, info, 0, 0, 0)
print("创建文字板:", objid)
```


## CreateGraphicsTxtByActor [​](#creategraphicstxtbyactor)

`Graphics:CreateGraphicsTxtByActor(objid, info, dir, offest, x2, y2)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID
  - info: [**`table`**](../enums.md#lua_type) 图文信息
  - dir: [**`table`**](../enums.md#lua_type) 方向{x,y,z}
  - offest: [**`number`**](../enums.md#lua_type) 方向偏移距离
  - x2: [**`number`**](../enums.md#lua_type) X偏移(可选)
  - y2: [**`number`**](../enums.md#lua_type) Y偏移(可选)

- 参数结构说明：

  **`info`**

  `info` 由 `Graphics:MakeGraphicsText` 生成（`title` / `fontsize` / `apha` / `itype` / `Type` / `autoWrap`）：

  ```lua
  local info = Graphics:MakeGraphicsText("跟随文字", 14, 1, 1, false)
  Graphics:CreateGraphicsTxtByActor(Player:GetHostUin(), info, { x = 0, y = 1, z = 0 }, 20, 0, 0)
  ```

- 返回值及类型：
  - id: [**`number`**](../enums.md#lua_type) 图文实例ID；失败返回nil

- 该方法的其他说明：
  在生物身上创建文字板图文  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local data = Graphics:CreateGraphicsTxtByActor(Player:GetHostUin(), Graphics:MakeGraphicsText([=[123 test]=], 16, 0, 1, true),  {x = 0, y = 1, z = 0}, 20)
```


## CreateGraphicsTxtByPos [​](#creategraphicstxtbypos)

`Graphics:CreateGraphicsTxtByPos(x, y, z, graphicInfo, x2, y2, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 方块X
  - y: [**`number`**](../enums.md#lua_type) 方块Y
  - z: [**`number`**](../enums.md#lua_type) 方块Z
  - graphicInfo: [**`table`**](../enums.md#lua_type) 图文信息(MakeGraphicsText等) GraphicsT
  - x2: [**`number`**](../enums.md#lua_type) X偏移(可选)
  - y2: [**`number`**](../enums.md#lua_type) Y偏移(可选)
  - worldId: [**`number`**](../enums.md#lua_type) 星球ID(可选)

- 参数结构说明：

  **`graphicInfo`**

  `graphicInfo` 由 `Graphics:MakeGraphicsText` 生成：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `title` | string | 文本（`\n` 会被转换为换行） |
  | `fontsize` | number | 字号 |
  | `apha` | number | 透明度（源码拼写为 `apha`） |
  | `itype` | number | 文字板类型 |
  | `Type` | number | 图形类型常量（`GRAPHICS_HORNBOOK`） |
  | `autoWrap` | number | `1` 自动换行 / `0` 不换行 |

  ```lua
  local info = Graphics:MakeGraphicsText("公告文本\n第二行", 14, 1, 1, false)
  Graphics:CreateGraphicsTxtByPos(0, 50, 0, info, 0, 0, 0)
  ```

- 返回值及类型：
  - id: [**`number`**](../enums.md#lua_type) 图文实例ID；失败返回nil

- 该方法的其他说明：
  在指定位置创建图文信息（文字板等）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x, y, z = Actor:GetPosition(Player:GetHostUin())

y = y + 1

local data = Graphics:CreateGraphicsTxtByPos(x, y, z, Graphics:MakeGraphicsText([=[123 test]=], 16, 0, 1, true), 0 , 100, WorldId)
```


## RemoveGraphicsByGraphicsID [​](#removegraphicsbygraphicsid)

`Graphics:RemoveGraphicsByGraphicsID(objid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：广播

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 图文实例ID

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否删除成功

- 该方法的其他说明：
  按图文实例ID删除图文信息  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x, y, z = Actor:GetPosition(Player:GetHostUin())

y = y + 2

local graphicsid = Graphics:CreateGraphicsTxtByPos(x, y, z, Graphics:MakeGraphicsText([=[123 test]=], 16, 0, 1, true), 0 , 100, WorldId)

self:ThreadWait(2)

local result = Graphics:RemoveGraphicsByGraphicsID(graphicsid)
```


## RemoveGraphicsByObjID [​](#removegraphicsbyobjid)

`Graphics:RemoveGraphicsByObjID(objid, itype, graphType)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID
  - itype: [**`number`**](../enums.md#lua_type) 图文实例ID
  - graphType: [**`number`**](../enums.md#lua_type) 图文类型枚举(Graphics) Graphics；取值见[枚举参考 · `GRAPHICS`](../enums.md#worldenum-graphics)（共 12 项，如 `GRAPHICS.GRAPHICS_HORNBOOK`）

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否删除成功

- 该方法的其他说明：
  删除指定生物上指定类型与ID的图文信息  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
self:ThreadWait(1)

local result = Graphics:RemoveGraphicsByObjID(Player:GetHostUin(), 11, GraphicsType.Progress)
```


## RemoveGraphicsByPos [​](#removegraphicsbypos)

`Graphics:RemoveGraphicsByPos(x, y, z, itype, graphType, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 方块X
  - y: [**`number`**](../enums.md#lua_type) 方块Y
  - z: [**`number`**](../enums.md#lua_type) 方块Z
  - itype: [**`number`**](../enums.md#lua_type) 图文实例ID
  - graphType: [**`number`**](../enums.md#lua_type) 图文类型枚举(Graphics) Graphics；取值见[枚举参考 · `GRAPHICS`](../enums.md#worldenum-graphics)（共 12 项，如 `GRAPHICS.GRAPHICS_HORNBOOK`）
  - worldId: [**`number`**](../enums.md#lua_type) 星球ID(可选)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否删除成功

- 该方法的其他说明：
  删除指定位置上指定类型与ID的图文信息  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
self:ThreadWait(1)

local result = Graphics:RemoveGraphicsByPos(x, y, z, 11, GraphicsType.Progress, WorldId)
```


## ReplaceAllGraphics [​](#replaceallgraphics)

`Graphics:ReplaceAllGraphics(srcObjid, desObjid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - srcObjid: [**`number`**](../enums.md#lua_type) 源对象ID
  - desObjid: [**`number`**](../enums.md#lua_type) 目标对象ID

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否迁移成功

- 该方法的其他说明：
  将源对象上的所有图文信息迁移到目标对象  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local objs = GameObject:CreatePrefab(ObjType.Mob, 3400, x + 1,y,z, 1) -- 创建两个游戏内生物

if objs and #objs > 0 then

    objid2 = objs[1]:GetId()

    result = Graphics:ReplaceAllGraphics(objid1,objid2)

    print("result", result)

end
```


## UpdateGraphicsProgressById [​](#updategraphicsprogressbyid)

`Graphics:UpdateGraphicsProgressById(graphid, val1, val2, isync)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - graphid: [**`number`**](../enums.md#lua_type) 图文实例ID；取值见[枚举参考 · `GraphicsType`](../enums.md#cmpenv-graphicstype)（共 13 项，如 `GraphicsType.Hornbook`）
  - val1: [**`number`**](../enums.md#lua_type) 当前值
  - val2: [**`number`**](../enums.md#lua_type) 最大值
  - isync: [**`boolean`**](../enums.md#lua_type) 是否同步到客机(可选)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否更新成功

- 该方法的其他说明：
  按实例ID更新进度条图文的当前值/最大值  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x, y, z = Actor:GetPosition(Player:GetHostUin())

   y = y + 1

   local prograhics1 = Graphics:CreateGraphicsProgressByPos(x, y, z, Graphics:MakeGraphicsProgress(90, 100, [=[0xf44336]=], 1), WorldId)

   local prograhics3 = Graphics:CreateGraphicsProgressByPos(x + 4, y, z, Graphics:MakeGraphicsProgress(89, 100, [=[0xf44336]=], 1), WorldId)

   if prograhics1 and prograhics3 then

       self:ThreadWait(1)

       Graphics:UpdateGraphicsProgressById(prograhics1, 10,200,false) -- 更新进度条的最小值和最大值

       Graphics:UpdateGraphicsProgressById(prograhics3, 30,40,true) -- 更新进度条的最小值和最大值 (最后一次传入true会同步到其他客户端)

   end

local prograhics2 = Graphics:CreateGraphicsProgressByPos(x-4, y, z, Graphics:MakeGraphicsProgress(10, 20, [=[0xf40000]=], 1, true), WorldId)

if prograhics2 then

	local extendparam = {1,2,3}

       -- 脚本添加自动刷新图文信息功能

       local function getvalues()

           return math.random(1, 20), math.random(20, 40) -- 最小值 最大值

       end

	Listen:AddGraphicsListenParam(prograhics2,{getvalues},extendparam) -- 添加自动刷新函数  extparam 扩展参数会传递到刷新函数里面

end
```


## UpdateGraphicsTextById [​](#updategraphicstextbyid)

`Graphics:UpdateGraphicsTextById(graphid, title, fontsize, apha, isync)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - graphid: [**`number`**](../enums.md#lua_type) 图文实例ID；取值见[枚举参考 · `GraphicsType`](../enums.md#cmpenv-graphicstype)（共 13 项，如 `GraphicsType.Hornbook`）
  - title: [**`string`**](../enums.md#lua_type) 文本内容
  - fontsize: [**`number`**](../enums.md#lua_type) 字体大小
  - apha: [**`number`**](../enums.md#lua_type) 不透明度
  - isync: [**`boolean`**](../enums.md#lua_type) 是否同步到客机(可选)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否更新成功

- 该方法的其他说明：
  按实例ID更新文字板图文的内容（字体、透明度等）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local info = Graphics:MakeGraphicsText("倒计时 10", 14, 1, 1, false)
local objid = Graphics:CreateGraphicsTxtByPos(0, 50, 0, info, 0, 0, 0)

if objid then
    Graphics:UpdateGraphicsTextById(objid, "倒计时 9", 14, 1, true)
end
```


## CreateflotageTextByActor [​](#createflotagetextbyactor)

`Graphics:CreateflotageTextByActor(objid, info, dir, offest, x2, y2)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID
  - info: [**`table`**](../enums.md#lua_type) 图文信息
  - dir: [**`table`**](../enums.md#lua_type) 方向{x,y,z}
  - offest: [**`number`**](../enums.md#lua_type) 方向偏移距离
  - x2: [**`number`**](../enums.md#lua_type) X偏移(可选)
  - y2: [**`number`**](../enums.md#lua_type) Y偏移(可选)

- 返回值及类型：
  - id: [**`number`**](../enums.md#lua_type) 图文实例ID；失败返回nil

- 该方法的其他说明：
  在生物身上创建漂浮文字  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local data = Graphics:CreateflotageTextByActor(Player:GetHostUin(), Graphics:MakeflotageText([=[123 floatage text 222]=], 16, 1), {x = 0, y = 1, z = 0}, 100)
```


## CreateflotageTextByPos [​](#createflotagetextbypos)

`Graphics:CreateflotageTextByPos(x, y, z, info, x2, y2, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 方块X
  - y: [**`number`**](../enums.md#lua_type) 方块Y
  - z: [**`number`**](../enums.md#lua_type) 方块Z
  - info: [**`table`**](../enums.md#lua_type) 图文信息(MakeflotageText)
  - x2: [**`number`**](../enums.md#lua_type) X偏移(可选)
  - y2: [**`number`**](../enums.md#lua_type) Y偏移(可选)
  - worldId: [**`number`**](../enums.md#lua_type) 星球ID(可选)

- 返回值及类型：
  - id: [**`number`**](../enums.md#lua_type) 图文实例ID；失败返回nil

- 该方法的其他说明：
  在指定位置创建漂浮文字  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x, y, z = Actor:GetPosition(Player:GetHostUin())

local data = Graphics:CreateflotageTextByPos(x, y, z, Graphics:MakeflotageText([=[123 floatage text 111]=], 16, 1), WorldId)
```


## MakeflotageText [​](#makeflotagetext)

`Graphics:MakeflotageText(title, font, itype)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - title: [**`string`**](../enums.md#lua_type) 文本内容
  - font: [**`number`**](../enums.md#lua_type) 字体大小
  - itype: [**`number`**](../enums.md#lua_type) 漂浮文字ID

- 返回值及类型：
  - obj: [**`table`**](../enums.md#lua_type) 漂浮文字信息表；失败返回nil

- 返回表字段：

  返回漂浮文字信息表（`title` 为空返回 `nil`）：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `title` | string | 文本 |
  | `fontsize` | number | 字号 |
  | `itype` | number | 类型 |
  | `Type` | number | 图形类型常量（`GRAPHICS_SUSPENDBOOK`） |

  ```lua
  local info = Graphics:MakeflotageText("漂浮", 14, 1)
  ```

- 该方法的其他说明：
  创建漂浮文字图文信息数据（供创建接口使用）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local data = Graphics:MakeflotageText([=[123]=], 16, 1)
```


## SnycGraphicsInfo2Client [​](#snycgraphicsinfo2client)

`Graphics:SnycGraphicsInfo2Client()`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回图形信息2客户端（类型：boolean）

- 该方法的其他说明：
  同步图形信息到客户端（源码方法名错拼 Snyc，实为 Sync）。转调 GraphicsApi:snycGraphicsInfo2Client()，成功(ErrorCode.OK)返回 true，否则（含 GraphicsApi 未初始化）返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 同步图形信息到客户端（源码方法名错拼 Snyc，实为 Sync）
    Graphics:SnycGraphicsInfo2Client()
```

**说明**

同步图形信息到客户端（源码方法名错拼 `Snyc`，实为 Sync）：转调 `GraphicsApi:snycGraphicsInfo2Client()`。

```lua
Graphics:SnycGraphicsInfo2Client()
```

> ⚠️ 未登记于 DevApiCfg；成功返回 true，否则（含 `GraphicsApi` 未初始化）返回 false。



## 附：寻路引导线自定义补全函数

### 补全库（整段复制到自己的脚本里）

> **API 信息**：以下函数全部是**自定义函数，需手动定义** —— 它们不是引擎接口，
> `DevApiCfg` 里查不到，`Graphics:` 上也没有同名方法；实现只用到本页的公开接口 + 纯 Lua，
> 不涉及任何内部 API。

```lua
--==============================================================
-- 图文信息补全库（自定义函数，需手动定义；只用 Lua + 开发者 API）
--==============================================================
GraphicsEx = GraphicsEx or {}

-- 1) 寻路引导线：官方只有「生物 → 坐标」，这里补两个入口
-- 1a) 起点是生物：省掉 Make + Create 两步，并把 dir/offset 填成合法默认值
function GraphicsEx.CreateNavPathByActor(objid, x, y, z, itype, tCanSeePlayers)
    local info = Graphics:MakeGraphicsNavPathToPos(x, y, z, itype or 1, tCanSeePlayers)

    if not info then
        return false
    end

    return Graphics:CreateGraphicsNavPathByActorToPos(objid, info, { x = 0, y = 0, z = 0 }, 0)
end

-- 1b) 起点是坐标：引擎没有这个接口，退化为「直线」（不是寻路，遇墙不会绕）
function GraphicsEx.CreateNavPathFromPos(from, to, itype, color, worldId)
    if type(from) ~= "table" or type(to) ~= "table" then
        return false
    end

    -- MakeGraphicsLineToPos 的第 2 个参数是 size、第 3 个是颜色（颜色不能不传，否则返回 nil）
    local info = Graphics:MakeGraphicsLineToPos(to.x, to.y, to.z, 1, color or 0x00ff00, itype or 1)

    if not info then
        return false
    end

    -- 这里 from 是起点，info.pos 才是终点
    return Graphics:CreateGraphicsLineByPosToPos(from, info, worldId)
end
```

### 补全函数说明

| 函数 | 参数 | 说明 |
| --- | --- | --- |
| `GraphicsEx.CreateNavPathByActor(objid, x, y, z, itype, tCanSeePlayers)` | `tCanSeePlayers` 仅这些玩家可见（数组，可省略） | 封装官方接口，默认 `dir={0,0,0}`、`offset=0` |
| `GraphicsEx.CreateNavPathFromPos(from, to, itype, color, worldId)` | `from` 起点表｜`to` 终点表｜`color` 缺省绿 `0x00ff00` | 用直线模拟，**不是寻路** |

### 注意事项

- **参数顺序陷阱**：所有 `*ByActor` 创建接口都是 `(objid, info, dir, offset)`，
  `dir` 必须是方向表（如 `{x = 0, y = 1, z = 0}`），`offset` 才是数字；
  写成 `(objid, info, 0, {x = 0, y = 1, z = 0})` 会直接被源码里的类型检查拒掉并返回 `false`。
- **两套枚举值不同**：脚本环境的 `GraphicsType` 是 `Brush = 12`、`Bubble = 13`；
  逻辑层的 `GRAPHICS` 是 `GRAPHICS_BUBBLE = 12`、没有 Brush。按你所在环境取，**不要混用**。
- **坐标会被取整到方块中心**：`CreateGraphicsNavPathByActorToPos` 内部会走 `BlockCenterCoord`，
  传入的小数坐标会被吸附；`CreateGraphicsLineByPosToPos` 的起点是 `floor` 取整。
- `CreateNavPathFromPos` 用的是线（`GRAPHICS_LINE_POS`），删除时要按线的类型删，不是按寻路类型。