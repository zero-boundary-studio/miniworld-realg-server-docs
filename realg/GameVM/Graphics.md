# GameVM.Graphics — 图形特效

> realG 访问路径：`GameVM.Graphics`；源码：`luascript/ugc/logic/api/graphics.lua`。

粒子、悬浮文字、进度条、箭头、连线、面、天空盒等图形特效。

- 官方 UGC 模块：`ServiceEnv.Graphics` → [`ugc/modules/Graphics.md`](../../ugc/modules/Graphics.md)

## 调用方式

```lua
local Graphics = GameVM.Graphics
-- 之后用 Graphics:方法名(参数) 调用
```

- 方法名以 lowCamelCase 为主（个别历史方法为 PascalCase），与 UGC 上层的 PascalCase 命名不同。
- `GameVM` 在触发/逻辑 VM 初始化后可用；若为 `nil`，说明当前运行环境尚未初始化触发器 VM。
- 也可用 `require("luascript.ugc.logic.api.<file>").new()` 创建独立实例，但一般直接使用 `GameVM.<Module>` 单例。

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`createflotageTextByActor`](#createflotagetextbyactor) | `objid, graphicInfo, dir, offest, x2, y2` | 在生物身上创建漂浮文字 |
| [`createflotageTextByPos`](#createflotagetextbypos) | `x, y, z, graphicInfo, x2, y2` | 在位置上创建漂浮文字 |
| [`createGraphicsArrowByActorToActor`](#creategraphicsarrowbyactortoactor) | `objid, info, dir, offset` | 创建生物指向生物的引导箭头 |
| [`createGraphicsArrowByActorToPos`](#creategraphicsarrowbyactortopos) | `objid, info, dir, offset` | 创建生物指向位置的箭头 |
| [`createGraphicsArrowByPosToActor`](#creategraphicsarrowbypostoactor) | `x, y, z, info` | 创建位置指向生物的引导箭头 |
| [`createGraphicsArrowByPosToPos`](#creategraphicsarrowbypostopos) | `x, y, z, info` | 创建位置指向位置的引导箭头 |
| [`createGraphicsImageByActor`](#creategraphicsimagebyactor) | `objid, info, dir, offest, x2, y2` | 创建文字板信息 |
| [`createGraphicsImageByPos`](#creategraphicsimagebypos) | `x, y, z, info, x2, y2` | 将src相关的所有图文信息，转移到des身上,srcObjid:number ,desObjid:number |
| [`createGraphicsLineByActorToActor`](#creategraphicslinebyactortoactor) | `objid, info, dir, offset` | 创建生物指向生物的线 |
| [`createGraphicsLineByActorToPos`](#creategraphicslinebyactortopos) | `objid, info, dir, offset` | 创建生物指向位置的线 |
| [`createGraphicsLineByPosToActor`](#creategraphicslinebypostoactor) | `x, y, z, info` | 创建位置指向生物的线 |
| [`createGraphicsLineByPosToPos`](#creategraphicslinebypostopos) | `x, y, z, info` | 创建位置指向位置的线 |
| [`createGraphicsProgressByActor`](#creategraphicsprogressbyactor) | `objid, graphicInfo, dir, offest, x2, y2` | 在生物身上创建进度条 |
| [`createGraphicsProgressByPos`](#creategraphicsprogressbypos) | `x, y, z, graphicInfo, x2, y2` | 在位置上创建进度条 |
| [`createGraphicsSurfaceByActorToActor`](#creategraphicssurfacebyactortoactor) | `objid, info, dir, offset` | 创建生物指向生物的面 |
| [`createGraphicsSurfaceByActorToPos`](#creategraphicssurfacebyactortopos) | `objid, info, dir, offset` | 创建生物指向位置的面 |
| [`createGraphicsSurfaceByPosToActor`](#creategraphicssurfacebypostoactor) | `x, y, z, info` | 创建位置指向生物的面 |
| [`createGraphicsSurfaceByPosToPos`](#creategraphicssurfacebypostopos) | `x, y, z, info` | 创建位置指向位置的面 |
| [`createGraphicsTxtByActor`](#creategraphicstxtbyactor) | `objid, graphicInfo, dir, offest, x2, y2` | 在生物身上创建文字板 |
| [`createGraphicsTxtByPos`](#creategraphicstxtbypos) | `x, y, z, graphicInfo, x2, y2` | 在位置上创建文字板 |
| [`findGraphics`](#findgraphics) | `x, y, z, playerid, itype` | 获取图文信息 |
| [`GetInnerGraphicsOffset`](#getinnergraphicsoffset) | `objid, itype` | 获取玩家昵称/称号的偏移高度并通过回调返回（玩家脚本调用） （来源：官方 Wiki） |
| [`makeflotageText`](#makeflotagetext) | `title, font, itype` | 创建漂浮文字图文信息数据（供创建接口使用） （来源：官方 Wiki） |
| [`makeGraphicsArrowToActor`](#makegraphicsarrowtoactor) | `objid, size, color, itype` | 生成指向对象的箭头图文信息数据（供创建接口使用） （来源：官方 Wiki） |
| [`makeGraphicsArrowToPos`](#makegraphicsarrowtopos) | `x, y, z, size, color, itype` | 生成指向位置的箭头图文信息数据（供创建接口使用） （来源：官方 Wiki） |
| [`makeGraphicsImage`](#makegraphicsimage) | `imgid, scale, apha, itype` | 生成图片图文信息数据（供创建接口使用） （来源：官方 Wiki） |
| [`makeGraphicsLineToActor`](#makegraphicslinetoactor) | `objid, size, color, itype` | 生成指向角色的线图文信息数据（供创建接口使用）。缺少 color 时返回 nil；否则以 objid、size（默认 1）、颜色、线ID(itype) 构造… |
| [`makeGraphicsLineToPos`](#makegraphicslinetopos) | `x, y, z, size, color, itype` | 生成指向位置的线图文信息数据（供创建接口使用） （来源：官方 Wiki） |
| [`makeGraphicsProgress`](#makegraphicsprogress) | `v1, v2, color, itype` | 创建进度条图文信息数据（供创建接口使用） （来源：官方 Wiki） |
| [`makeGraphicsSurfaceToActor`](#makegraphicssurfacetoactor) | `objid, size, color, itype` | 生成指向角色的面图文信息数据（供创建接口使用）。缺少 color 时返回 nil；否则以 objid、size（默认 1）、颜色、面ID(itype) 构造… |
| [`makeGraphicsSurfaceToPos`](#makegraphicssurfacetopos) | `x, y, z, size, color, itype` | 生成指向位置的面图文信息数据（供创建接口使用） （来源：官方 Wiki） |
| [`makeGraphicsText`](#makegraphicstext) | `title, font, apha, itype, autoWrap` | 创建文字板图文信息数据（供创建接口使用） （来源：官方 Wiki） |
| [`removeGraphicsByObjID`](#removegraphicsbyobjid) | `objid, itype, graphType` | 删除生物的图文信息 |
| [`removeGraphicsByPos`](#removegraphicsbypos) | `x, y, z, itype, graphType` | 删除位置上的图文信息 |
| [`snycGraphicsInfo2Client`](#snycgraphicsinfo2client) | `—` | 同步消息至客机 |
| [`updateGraphicsProgressById`](#updategraphicsprogressbyid) | `graphid, val1, val2` | 更新进度条的进度 |
| [`updateGraphicsTextById`](#updategraphicstextbyid) | `graphid, title, fontsize, apha` | 更新图文信息的文字内容 |

## 方法详情

### `createflotageTextByActor`

`GameVM.Graphics:createflotageTextByActor(objid, graphicInfo, dir, offest, x2, y2)`

- **参数**：
  - `objid`: `number` — 对象ID
  - `graphicInfo`: `table` — 参数（按实际语义填写）
  - `dir`: `table` — 方向{x,y,z}
  - `offest`: `number` — 方向偏移距离
  - `x2`: `number` — X偏移(可选)
  - `y2`: `number` — Y偏移(可选)
- **返回值**：`ErrorCode.OK,graphid:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：在生物身上创建漂浮文字。*（来源：GameVMConfig 底层 SS 接口定义（`graphics.createflotageTextByActor`））*
- **实现**：源码中调用 `self.Mini.graphics.createflotageTextByActor`。
- **对应 UGC 接口**：`ServiceEnv.Graphics:CreateflotageTextByActor` —— 见 [`Graphics`](../../ugc/modules/Graphics.md#createflotagetextbyactor)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, graphid = GameVM.Graphics:createflotageTextByActor(hostUin, 0, 0, 0, 0, 0)
print(ret, graphid)
```

### `createflotageTextByPos`

`GameVM.Graphics:createflotageTextByPos(x, y, z, graphicInfo, x2, y2)`

- **参数**：
  - `x`: `number` — 方块X
  - `y`: `number` — 方块Y
  - `z`: `number` — 方块Z
  - `graphicInfo`: `table` — 参数（按实际语义填写）
  - `x2`: `number` — X偏移(可选)
  - `y2`: `number` — Y偏移(可选)
- **返回值**：`ErrorCode.OK,graphid:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：在位置上创建漂浮文字。*（来源：GameVMConfig 底层 SS 接口定义（`graphics.createflotageTextByPos`））*
- **实现**：源码中调用 `self.Mini.graphics.createflotageTextByPos`。
- **对应 UGC 接口**：`ServiceEnv.Graphics:CreateflotageTextByPos` —— 见 [`Graphics`](../../ugc/modules/Graphics.md#createflotagetextbypos)。

- **示例**：

```lua
local ret, graphid = GameVM.Graphics:createflotageTextByPos(0, 64, 0, 0, 0, 0)
print(ret, graphid)
```

### `createGraphicsArrowByActorToActor`

`GameVM.Graphics:createGraphicsArrowByActorToActor(objid, info, dir, offset)`

- **参数**：
  - `objid`: `number` — 对象ID
  - `info`: `table` — 图文信息
  - `dir`: `table` — 方向{x,y,z}
  - `offset`: `number` — 方向偏移距离
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：创建生物指向生物的引导箭头。*（来源：GameVMConfig 底层 SS 接口定义（`graphics.createGraphicsArrowByActorToActor`））*
- **实现**：源码中调用 `self.Mini.graphics.createGraphicsArrowByActorToActor`。
- **对应 UGC 接口**：`ServiceEnv.Graphics:CreateGraphicsArrowByActorToActor` —— 见 [`Graphics`](../../ugc/modules/Graphics.md#creategraphicsarrowbyactortoactor)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Graphics:createGraphicsArrowByActorToActor(hostUin, {}, 0, 0)
```

### `createGraphicsArrowByActorToPos`

`GameVM.Graphics:createGraphicsArrowByActorToPos(objid, info, dir, offset)`

- **参数**：
  - `objid`: `number` — 对象ID
  - `info`: `table` — 图文信息(MakeGraphicsArrowToPos等) Graphics
  - `dir`: `table` — 方向{x,y,z}
  - `offset`: `number` — 方向偏移距离
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：创建生物指向位置的箭头。*（来源：GameVMConfig 底层 SS 接口定义（`graphics.createGraphicsArrowByActorToPos`））*
- **实现**：源码中调用 `self.Mini.graphics.createGraphicsArrowByActorToPos`。
- **对应 UGC 接口**：`ServiceEnv.Graphics:CreateGraphicsArrowByActorToPos` —— 见 [`Graphics`](../../ugc/modules/Graphics.md#creategraphicsarrowbyactortopos)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Graphics:createGraphicsArrowByActorToPos(hostUin, {}, 0, 0)
```

### `createGraphicsArrowByPosToActor`

`GameVM.Graphics:createGraphicsArrowByPosToActor(x, y, z, info)`

- **参数**：
  - `x`: `number` — X 坐标
  - `y`: `number` — Y 坐标
  - `z`: `number` — Z 坐标
  - `info`: `table` — 图文信息
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：创建位置指向生物的引导箭头。*（来源：GameVMConfig 底层 SS 接口定义（`graphics.createGraphicsArrowByPosToActor`））*
- **实现**：源码中调用 `self.Mini.graphics.createGraphicsArrowByPosToActor`。
- **对应 UGC 接口**：`ServiceEnv.Graphics:CreateGraphicsArrowByPosToActor` —— 见 [`Graphics`](../../ugc/modules/Graphics.md#creategraphicsarrowbypostoactor)。

- **示例**：

```lua
GameVM.Graphics:createGraphicsArrowByPosToActor(0, 64, 0, {})
```

### `createGraphicsArrowByPosToPos`

`GameVM.Graphics:createGraphicsArrowByPosToPos(x, y, z, info)`

- **参数**：
  - `x`: `number` — X 坐标
  - `y`: `number` — Y 坐标
  - `z`: `number` — Z 坐标
  - `info`: `table` — 图文信息
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：创建位置指向位置的引导箭头。*（来源：GameVMConfig 底层 SS 接口定义（`graphics.createGraphicsArrowByPosToPos`））*
- **实现**：源码中调用 `self.Mini.graphics.createGraphicsArrowByPosToPos`。
- **对应 UGC 接口**：`ServiceEnv.Graphics:CreateGraphicsArrowByPosToPos` —— 见 [`Graphics`](../../ugc/modules/Graphics.md#creategraphicsarrowbypostopos)。

- **示例**：

```lua
GameVM.Graphics:createGraphicsArrowByPosToPos(0, 64, 0, {})
```

### `createGraphicsImageByActor`

`GameVM.Graphics:createGraphicsImageByActor(objid, info, dir, offest, x2, y2)`

- **参数**：
  - `objid`: `number` — 对象ID
  - `info`: `table` — 图文信息
  - `dir`: `table` — 方向{x,y,z}
  - `offest`: `number` — 方向偏移距离
  - `x2`: `number` — X偏移(可选)
  - `y2`: `number` — Y偏移(可选)
- **返回值**：`array:table`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：创建文字板信息。*（来源：GameVMConfig 底层 SS 接口定义（`graphics.createGraphicsImageByActor`））*
- **实现**：源码中调用 `self.Mini.graphics.createGraphicsImageByActor`。
- **对应 UGC 接口**：`ServiceEnv.Graphics:CreateGraphicsImageByActor` —— 见 [`Graphics`](../../ugc/modules/Graphics.md#creategraphicsimagebyactor)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, array = GameVM.Graphics:createGraphicsImageByActor(hostUin, {}, 0, 0, 0, 0)
print(ret, array)
```

### `createGraphicsImageByPos`

`GameVM.Graphics:createGraphicsImageByPos(x, y, z, info, x2, y2)`

- **参数**：
  - `x`: `number` — 方块X
  - `y`: `number` — 方块Y
  - `z`: `number` — 方块Z
  - `info`: `table` — 图文信息(MakeGraphicsImage) Graphics
  - `x2`: `number` — X偏移(可选)
  - `y2`: `number` — Y偏移(可选)
- **返回值**：` ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：将src相关的所有图文信息，转移到des身上,srcObjid:number ,desObjid:number。*（来源：GameVMConfig 底层 SS 接口定义（`graphics.createGraphicsImageByPos`））*
- **实现**：源码中调用 `self.Mini.graphics.createGraphicsImageByPos`。
- **对应 UGC 接口**：`ServiceEnv.Graphics:CreateGraphicsImageByPos` —— 见 [`Graphics`](../../ugc/modules/Graphics.md#creategraphicsimagebypos)。

- **示例**：

```lua
GameVM.Graphics:createGraphicsImageByPos(0, 64, 0, {}, 0, 0)
```

### `createGraphicsLineByActorToActor`

`GameVM.Graphics:createGraphicsLineByActorToActor(objid, info, dir, offset)`

- **参数**：
  - `objid`: `number` — 对象ID
  - `info`: `table` — 图文信息
  - `dir`: `table` — 方向{x,y,z}
  - `offset`: `number` — 方向偏移距离
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：创建生物指向生物的线。*（来源：GameVMConfig 底层 SS 接口定义（`graphics.createGraphicsLineByActorToActor`））*
- **实现**：源码中调用 `self.Mini.graphics.createGraphicsLineByActorToActor`。
- **对应 UGC 接口**：`ServiceEnv.Graphics:CreateGraphicsLineByActorToActor` —— 见 [`Graphics`](../../ugc/modules/Graphics.md#creategraphicslinebyactortoactor)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Graphics:createGraphicsLineByActorToActor(hostUin, {}, 0, 0)
```

### `createGraphicsLineByActorToPos`

`GameVM.Graphics:createGraphicsLineByActorToPos(objid, info, dir, offset)`

- **参数**：
  - `objid`: `number` — 对象ID
  - `info`: `table` — 图文信息
  - `dir`: `table` — 方向{x,y,z}
  - `offset`: `number` — 方向偏移距离
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：创建生物指向位置的线。*（来源：GameVMConfig 底层 SS 接口定义（`graphics.createGraphicsLineByActorToPos`））*
- **实现**：源码中调用 `self.Mini.graphics.createGraphicsLineByActorToPos`。
- **对应 UGC 接口**：`ServiceEnv.Graphics:CreateGraphicsLineByActorToPos` —— 见 [`Graphics`](../../ugc/modules/Graphics.md#creategraphicslinebyactortopos)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Graphics:createGraphicsLineByActorToPos(hostUin, {}, 0, 0)
```

### `createGraphicsLineByPosToActor`

`GameVM.Graphics:createGraphicsLineByPosToActor(x, y, z, info)`

- **参数**：
  - `x`: `number` — X 坐标
  - `y`: `number` — Y 坐标
  - `z`: `number` — Z 坐标
  - `info`: `table` — 图文信息
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：创建位置指向生物的线。*（来源：GameVMConfig 底层 SS 接口定义（`graphics.createGraphicsLineByPosToActor`））*
- **实现**：源码中调用 `self.Mini.graphics.createGraphicsLineByPosToActor`。
- **对应 UGC 接口**：`ServiceEnv.Graphics:CreateGraphicsLineByPosToActor` —— 见 [`Graphics`](../../ugc/modules/Graphics.md#creategraphicslinebypostoactor)。

- **示例**：

```lua
GameVM.Graphics:createGraphicsLineByPosToActor(0, 64, 0, {})
```

### `createGraphicsLineByPosToPos`

`GameVM.Graphics:createGraphicsLineByPosToPos(x, y, z, info)`

- **参数**：
  - `x`: `number` — X 坐标
  - `y`: `number` — Y 坐标
  - `z`: `number` — Z 坐标
  - `info`: `table` — 图文信息
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：创建位置指向位置的线。*（来源：GameVMConfig 底层 SS 接口定义（`graphics.createGraphicsLineByPosToPos`））*
- **实现**：源码中调用 `self.Mini.graphics.createGraphicsLineByPosToPos`。
- **对应 UGC 接口**：`ServiceEnv.Graphics:CreateGraphicsLineByPosToPos` —— 见 [`Graphics`](../../ugc/modules/Graphics.md#creategraphicslinebypostopos)。

- **示例**：

```lua
GameVM.Graphics:createGraphicsLineByPosToPos(0, 64, 0, {})
```

### `createGraphicsProgressByActor`

`GameVM.Graphics:createGraphicsProgressByActor(objid, graphicInfo, dir, offest, x2, y2)`

- **参数**：
  - `objid`: `number` — 对象ID
  - `graphicInfo`: `table` — 参数（按实际语义填写）
  - `dir`: `table` — 方向{x,y,z}
  - `offest`: `number` — 方向偏移距离
  - `x2`: `number` — X偏移(可选)
  - `y2`: `number` — Y偏移(可选)
- **返回值**：`ErrorCode.OK,graphid:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：在生物身上创建进度条。*（来源：GameVMConfig 底层 SS 接口定义（`graphics.createGraphicsProgressByActor`））*
- **实现**：源码中调用 `self.Mini.graphics.createGraphicsProgressByActor`。
- **对应 UGC 接口**：`ServiceEnv.Graphics:CreateGraphicsProgressByActor` —— 见 [`Graphics`](../../ugc/modules/Graphics.md#creategraphicsprogressbyactor)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, graphid = GameVM.Graphics:createGraphicsProgressByActor(hostUin, 0, 0, 0, 0, 0)
print(ret, graphid)
```

### `createGraphicsProgressByPos`

`GameVM.Graphics:createGraphicsProgressByPos(x, y, z, graphicInfo, x2, y2)`

- **参数**：
  - `x`: `number` — 方块X
  - `y`: `number` — 方块Y
  - `z`: `number` — 方块Z
  - `graphicInfo`: `table` — 参数（按实际语义填写）
  - `x2`: `number` — X偏移(可选)
  - `y2`: `number` — Y偏移(可选)
- **返回值**：`ErrorCode.OK,graphid:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：在位置上创建进度条。*（来源：GameVMConfig 底层 SS 接口定义（`graphics.createGraphicsProgressByPos`））*
- **实现**：源码中调用 `self.Mini.graphics.createGraphicsProgressByPos`。
- **对应 UGC 接口**：`ServiceEnv.Graphics:CreateGraphicsProgressByPos` —— 见 [`Graphics`](../../ugc/modules/Graphics.md#creategraphicsprogressbypos)。

- **示例**：

```lua
local ret, graphid = GameVM.Graphics:createGraphicsProgressByPos(0, 64, 0, 0, 0, 0)
print(ret, graphid)
```

### `createGraphicsSurfaceByActorToActor`

`GameVM.Graphics:createGraphicsSurfaceByActorToActor(objid, info, dir, offset)`

- **参数**：
  - `objid`: `number` — 对象ID
  - `info`: `table` — 图文信息
  - `dir`: `table` — 方向{x,y,z}
  - `offset`: `number` — 方向偏移距离
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：创建生物指向生物的面。*（来源：GameVMConfig 底层 SS 接口定义（`graphics.createGraphicsSurfaceByActorToActor`））*
- **实现**：源码中调用 `self.Mini.graphics.createGraphicsSurfaceByActorToActor`。
- **对应 UGC 接口**：`ServiceEnv.Graphics:CreateGraphicsSurfaceByActorToActor` —— 见 [`Graphics`](../../ugc/modules/Graphics.md#creategraphicssurfacebyactortoactor)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Graphics:createGraphicsSurfaceByActorToActor(hostUin, {}, 0, 0)
```

### `createGraphicsSurfaceByActorToPos`

`GameVM.Graphics:createGraphicsSurfaceByActorToPos(objid, info, dir, offset)`

- **参数**：
  - `objid`: `number` — 对象ID
  - `info`: `table` — 图文信息
  - `dir`: `table` — 方向{x,y,z}
  - `offset`: `number` — 方向偏移距离
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：创建生物指向位置的面。*（来源：GameVMConfig 底层 SS 接口定义（`graphics.createGraphicsSurfaceByActorToPos`））*
- **实现**：源码中调用 `self.Mini.graphics.createGraphicsSurfaceByActorToPos`。
- **对应 UGC 接口**：`ServiceEnv.Graphics:CreateGraphicsSurfaceByActorToPos` —— 见 [`Graphics`](../../ugc/modules/Graphics.md#creategraphicssurfacebyactortopos)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Graphics:createGraphicsSurfaceByActorToPos(hostUin, {}, 0, 0)
```

### `createGraphicsSurfaceByPosToActor`

`GameVM.Graphics:createGraphicsSurfaceByPosToActor(x, y, z, info)`

- **参数**：
  - `x`: `number` — X 坐标
  - `y`: `number` — Y 坐标
  - `z`: `number` — Z 坐标
  - `info`: `table` — 图文信息
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：创建位置指向生物的面。*（来源：GameVMConfig 底层 SS 接口定义（`graphics.createGraphicsSurfaceByPosToActor`））*
- **实现**：源码中调用 `self.Mini.graphics.createGraphicsSurfaceByPosToActor`。
- **对应 UGC 接口**：`ServiceEnv.Graphics:CreateGraphicsSurfaceByPosToActor` —— 见 [`Graphics`](../../ugc/modules/Graphics.md#creategraphicssurfacebypostoactor)。

- **示例**：

```lua
GameVM.Graphics:createGraphicsSurfaceByPosToActor(0, 64, 0, {})
```

### `createGraphicsSurfaceByPosToPos`

`GameVM.Graphics:createGraphicsSurfaceByPosToPos(x, y, z, info)`

- **参数**：
  - `x`: `number` — X 坐标
  - `y`: `number` — Y 坐标
  - `z`: `number` — Z 坐标
  - `info`: `table` — 图文信息
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：创建位置指向位置的面。*（来源：GameVMConfig 底层 SS 接口定义（`graphics.createGraphicsSurfaceByPosToPos`））*
- **实现**：源码中调用 `self.Mini.graphics.createGraphicsSurfaceByPosToPos`。
- **对应 UGC 接口**：`ServiceEnv.Graphics:CreateGraphicsSurfaceByPosToPos` —— 见 [`Graphics`](../../ugc/modules/Graphics.md#creategraphicssurfacebypostopos)。

- **示例**：

```lua
GameVM.Graphics:createGraphicsSurfaceByPosToPos(0, 64, 0, {})
```

### `createGraphicsTxtByActor`

`GameVM.Graphics:createGraphicsTxtByActor(objid, graphicInfo, dir, offest, x2, y2)`

- **参数**：
  - `objid`: `number` — 对象ID
  - `graphicInfo`: `table` — 参数（按实际语义填写）
  - `dir`: `table` — 方向{x,y,z}
  - `offest`: `number` — 方向偏移距离
  - `x2`: `number` — X偏移(可选)
  - `y2`: `number` — Y偏移(可选)
- **返回值**：`ErrorCode.OK ,graphid:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：在生物身上创建文字板。*（来源：GameVMConfig 底层 SS 接口定义（`graphics.createGraphicsTxtByActor`））*
- **实现**：源码中调用 `self.Mini.graphics.createGraphicsTxtByActor`。
- **对应 UGC 接口**：`ServiceEnv.Graphics:CreateGraphicsTxtByActor` —— 见 [`Graphics`](../../ugc/modules/Graphics.md#creategraphicstxtbyactor)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, graphid = GameVM.Graphics:createGraphicsTxtByActor(hostUin, 0, 0, 0, 0, 0)
print(ret, graphid)
```

### `createGraphicsTxtByPos`

`GameVM.Graphics:createGraphicsTxtByPos(x, y, z, graphicInfo, x2, y2)`

- **参数**：
  - `x`: `number` — 方块X
  - `y`: `number` — 方块Y
  - `z`: `number` — 方块Z
  - `graphicInfo`: `table` — 图文信息(MakeGraphicsText等) GraphicsT
  - `x2`: `number` — X偏移(可选)
  - `y2`: `number` — Y偏移(可选)
- **返回值**：`ErrorCode.OK ,graphid:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：在位置上创建文字板。*（来源：GameVMConfig 底层 SS 接口定义（`graphics.createGraphicsTxtByPos`））*
- **实现**：源码中调用 `self.Mini.graphics.createGraphicsTxtByPos`。
- **对应 UGC 接口**：`ServiceEnv.Graphics:CreateGraphicsTxtByPos` —— 见 [`Graphics`](../../ugc/modules/Graphics.md#creategraphicstxtbypos)。

- **示例**：

```lua
local ret, graphid = GameVM.Graphics:createGraphicsTxtByPos(0, 64, 0, 0, 0, 0)
print(ret, graphid)
```

### `findGraphics`

`GameVM.Graphics:findGraphics(x, y, z, playerid, itype)`

- **参数**：
  - `x`: `number` — 坐标分量
  - `y`: `number` — 坐标分量
  - `z`: `number` — 坐标分量
  - `playerid`: `number` — 玩家/对象 ID
  - `itype`: `number` — 图形类型（GraphicsType）；取值见[枚举参考 · `GRAPHICS`](../../ugc/enums.md#worldenum-graphics)（共 12 项，如 `GRAPHICS.GRAPHICS_HORNBOOK`）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取图文信息。*（来源：GameVMConfig 底层 SS 接口定义（`graphics.findGraphics`））*
- **实现**：源码中调用 `self.Mini.graphics.findGraphics`。
- **对应 UGC 接口**：`ServiceEnv.Graphics:FindGraphics` —— 见 [`Graphics`](../../ugc/modules/Graphics.md#findgraphics)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Graphics:findGraphics(0, 64, 0, hostUin, 0)
```

### `GetInnerGraphicsOffset`

`GameVM.Graphics:GetInnerGraphicsOffset(objid, itype)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `itype`: `number` — 类型(PlayerNameType) PlayerNameType；取值见[枚举参考 · `PlayerNameType`](../../ugc/enums.md#cmpenv-playernametype)（共 3 项，如 `PlayerNameType.Nick`）
- **返回值**（参考 UGC 上层接口）：
  - `result`: `nil` — （无返回值）
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：获取玩家昵称/称号的偏移高度并通过回调返回（玩家脚本调用） （来源：官方 Wiki）。*（来源：UGC 官方接口 `Graphics.GetInnerGraphicsOffset` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.graphics.GetInnerGraphicsOffset`。
- **对应 UGC 接口**：`ServiceEnv.Graphics:GetInnerGraphicsOffset` —— 见 [`Graphics`](../../ugc/modules/Graphics.md#getinnergraphicsoffset)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, result = GameVM.Graphics:GetInnerGraphicsOffset(hostUin, 0)
print(ret, result)
```

### `makeflotageText`

`GameVM.Graphics:makeflotageText(title, font, itype)`

- **参数**：
  - `title`: `string` — 文本内容
  - `font`: `number` — 字体大小
  - `itype`: `number` — 漂浮文字ID
- **返回值**（参考 UGC 上层接口）：
  - `obj`: `table` — 漂浮文字信息表；失败返回nil
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：创建漂浮文字图文信息数据（供创建接口使用） （来源：官方 Wiki）。*（来源：UGC 官方接口 `Graphics.MakeflotageText` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.Graphics:MakeflotageText` —— 见 [`Graphics`](../../ugc/modules/Graphics.md#makeflotagetext)。

- **示例**：

```lua
local ret, obj = GameVM.Graphics:makeflotageText("test", 0, 0)
print(ret, obj)
```

### `makeGraphicsArrowToActor`

`GameVM.Graphics:makeGraphicsArrowToActor(objid, size, color, itype)`

- **参数**：
  - `objid`: `number` — 对象ID
  - `size`: `number` — 缩放值(可选)
  - `color`: `number / string` — 颜色值(0xFFFFFF)
  - `itype`: `number` — 箭头ID
- **返回值**（参考 UGC 上层接口）：
  - `obj`: `table` — 箭头信息表；失败返回nil
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：生成指向对象的箭头图文信息数据（供创建接口使用） （来源：官方 Wiki）。*（来源：UGC 官方接口 `Graphics.MakeGraphicsArrowToActor` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.Graphics:MakeGraphicsArrowToActor` —— 见 [`Graphics`](../../ugc/modules/Graphics.md#makegraphicsarrowtoactor)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, obj = GameVM.Graphics:makeGraphicsArrowToActor(hostUin, 0, 0, 0)
print(ret, obj)
```

### `makeGraphicsArrowToPos`

`GameVM.Graphics:makeGraphicsArrowToPos(x, y, z, size, color, itype)`

- **参数**：
  - `x`: `number` — 方块X
  - `y`: `number` — 方块Y
  - `z`: `number` — 方块Z
  - `size`: `number` — 缩放值(可选)
  - `color`: `number / string` — 颜色值(0xFFFFFF)
  - `itype`: `number` — 箭头ID
- **返回值**（参考 UGC 上层接口）：
  - `obj`: `table` — 箭头信息表；失败返回nil
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：生成指向位置的箭头图文信息数据（供创建接口使用） （来源：官方 Wiki）。*（来源：UGC 官方接口 `Graphics.MakeGraphicsArrowToPos` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.Graphics:MakeGraphicsArrowToPos` —— 见 [`Graphics`](../../ugc/modules/Graphics.md#makegraphicsarrowtopos)。

- **示例**：

```lua
local ret, obj = GameVM.Graphics:makeGraphicsArrowToPos(0, 64, 0, 0, 0, 0)
print(ret, obj)
```

### `makeGraphicsImage`

`GameVM.Graphics:makeGraphicsImage(imgid, scale, apha, itype)`

- **参数**：
  - `imgid`: `string` — 图片资源ID
  - `scale`: `number` — 缩放值(可选)
  - `apha`: `number` — 透明度(0~100,可选)
  - `itype`: `number` — 图片ID
- **返回值**（参考 UGC 上层接口）：
  - `obj`: `table` — 图片信息表；参数无效返回nil
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：生成图片图文信息数据（供创建接口使用） （来源：官方 Wiki）。*（来源：UGC 官方接口 `Graphics.MakeGraphicsImage` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.Graphics:MakeGraphicsImage` —— 见 [`Graphics`](../../ugc/modules/Graphics.md#makegraphicsimage)。

- **示例**：

```lua
local ret, obj = GameVM.Graphics:makeGraphicsImage(0, 0, 0, 0)
print(ret, obj)
```

### `makeGraphicsLineToActor`

`GameVM.Graphics:makeGraphicsLineToActor(objid, size, color, itype)`

- **参数**：
  - `objid`: `number` — 目标对象 ID
  - `size`: `number` — 缩放值（可选，默认 1）
  - `color`: `string` — 颜色（十六进制，如 0xF44336）
  - `itype`: `number` — 线 ID
- **返回值**（参考 UGC 上层接口）：
  - `info`: `table` — 线信息内容
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：生成指向角色的线图文信息数据（供创建接口使用）缺少 color 时返回 nil；否则以 objid、size（默认 1）、颜色、线ID(itype) 构造一条 Type 为 GRAPHICS_LINE_ACTOR 的线信息表返回。*（来源：UGC 官方接口 `Graphics.MakeGraphicsLineToActor` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.Graphics:MakeGraphicsLineToActor` —— 见 [`Graphics`](../../ugc/modules/Graphics.md#makegraphicslinetoactor)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, info = GameVM.Graphics:makeGraphicsLineToActor(hostUin, 0, 0, 0)
print(ret, info)
```

### `makeGraphicsLineToPos`

`GameVM.Graphics:makeGraphicsLineToPos(x, y, z, size, color, itype)`

- **参数**：
  - `x`: `number` — 方块X
  - `y`: `number` — 方块Y
  - `z`: `number` — 方块Z
  - `size`: `number` — 缩放值(可选)
  - `color`: `number / string` — 颜色值(0xFFFFFF)
  - `itype`: `number` — 线ID
- **返回值**（参考 UGC 上层接口）：
  - `obj`: `table` — 线信息表；失败返回nil
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：生成指向位置的线图文信息数据（供创建接口使用） （来源：官方 Wiki）。*（来源：UGC 官方接口 `Graphics.MakeGraphicsLineToPos` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.Graphics:MakeGraphicsLineToPos` —— 见 [`Graphics`](../../ugc/modules/Graphics.md#makegraphicslinetopos)。

- **示例**：

```lua
local ret, obj = GameVM.Graphics:makeGraphicsLineToPos(0, 64, 0, 0, 0, 0)
print(ret, obj)
```

### `makeGraphicsProgress`

`GameVM.Graphics:makeGraphicsProgress(v1, v2, color, itype)`

- **参数**：
  - `v1`: `number` — 当前值
  - `v2`: `number` — 最大值
  - `color`: `number / string` — 颜色值(0xFFFFFF)
  - `itype`: `number` — 进度条ID
- **返回值**（参考 UGC 上层接口）：
  - `obj`: `table` — 进度条信息表；失败返回nil
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：创建进度条图文信息数据（供创建接口使用） （来源：官方 Wiki）。*（来源：UGC 官方接口 `Graphics.MakeGraphicsProgress` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.Graphics:MakeGraphicsProgress` —— 见 [`Graphics`](../../ugc/modules/Graphics.md#makegraphicsprogress)。

- **示例**：

```lua
local ret, obj = GameVM.Graphics:makeGraphicsProgress(0, 0, 0, 0)
print(ret, obj)
```

### `makeGraphicsSurfaceToActor`

`GameVM.Graphics:makeGraphicsSurfaceToActor(objid, size, color, itype)`

- **参数**：
  - `objid`: `number` — 目标对象 ID
  - `size`: `number` — 缩放值（可选，默认 1）
  - `color`: `string` — 颜色（十六进制，如 0xF44336）
  - `itype`: `number` — 面 ID
- **返回值**（参考 UGC 上层接口）：
  - `info`: `table` — 面信息内容
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：生成指向角色的面图文信息数据（供创建接口使用）缺少 color 时返回 nil；否则以 objid、size（默认 1）、颜色、面ID(itype) 构造一条 Type 为 GRAPHICS_SURFACE_ACTOR 的面信息表返回。*（来源：UGC 官方接口 `Graphics.MakeGraphicsSurfaceToActor` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.Graphics:MakeGraphicsSurfaceToActor` —— 见 [`Graphics`](../../ugc/modules/Graphics.md#makegraphicssurfacetoactor)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, info = GameVM.Graphics:makeGraphicsSurfaceToActor(hostUin, 0, 0, 0)
print(ret, info)
```

### `makeGraphicsSurfaceToPos`

`GameVM.Graphics:makeGraphicsSurfaceToPos(x, y, z, size, color, itype)`

- **参数**：
  - `x`: `number` — 方块X
  - `y`: `number` — 方块Y
  - `z`: `number` — 方块Z
  - `size`: `number` — 缩放值(可选)
  - `color`: `number / string` — 颜色值(0xFFFFFF)
  - `itype`: `number` — 面ID
- **返回值**（参考 UGC 上层接口）：
  - `obj`: `table` — 面信息表；失败返回nil
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：生成指向位置的面图文信息数据（供创建接口使用） （来源：官方 Wiki）。*（来源：UGC 官方接口 `Graphics.MakeGraphicsSurfaceToPos` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.Graphics:MakeGraphicsSurfaceToPos` —— 见 [`Graphics`](../../ugc/modules/Graphics.md#makegraphicssurfacetopos)。

- **示例**：

```lua
local ret, obj = GameVM.Graphics:makeGraphicsSurfaceToPos(0, 64, 0, 0, 0, 0)
print(ret, obj)
```

### `makeGraphicsText`

`GameVM.Graphics:makeGraphicsText(title, font, apha, itype, autoWrap)`

- **参数**：
  - `title`: `string` — 文本内容
  - `font`: `number` — 字体大小
  - `apha`: `number` — 不透明度
  - `itype`: `number` — 文字板ID
  - `autoWrap`: `number` — 是否自动换行(默认1)
- **返回值**（参考 UGC 上层接口）：
  - `obj`: `table` — 文字板信息表；失败返回nil
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：创建文字板图文信息数据（供创建接口使用） （来源：官方 Wiki）。*（来源：UGC 官方接口 `Graphics.MakeGraphicsText` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.Graphics:MakeGraphicsText` —— 见 [`Graphics`](../../ugc/modules/Graphics.md#makegraphicstext)。

- **示例**：

```lua
local ret, obj = GameVM.Graphics:makeGraphicsText("test", 0, 0, 0, 0)
print(ret, obj)
```

### `removeGraphicsByObjID`

`GameVM.Graphics:removeGraphicsByObjID(objid, itype, graphType)`

- **参数**：
  - `objid`: `number` — 对象ID
  - `itype`: `number` — 图文实例ID
  - `graphType`: `number` — 图文类型枚举(Graphics) Graphics；取值见[枚举参考 · `GRAPHICS`](../../ugc/enums.md#worldenum-graphics)（共 12 项，如 `GRAPHICS.GRAPHICS_HORNBOOK`）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：删除生物的图文信息。*（来源：GameVMConfig 底层 SS 接口定义（`graphics.removeGraphicsByObjID`））*
- **实现**：源码中调用 `self.Mini.graphics.removeGraphicsByObjID`。
- **对应 UGC 接口**：`ServiceEnv.Graphics:RemoveGraphicsByObjID` —— 见 [`Graphics`](../../ugc/modules/Graphics.md#removegraphicsbyobjid)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Graphics:removeGraphicsByObjID(hostUin, 0, 0)
```

### `removeGraphicsByPos`

`GameVM.Graphics:removeGraphicsByPos(x, y, z, itype, graphType)`

- **参数**：
  - `x`: `number` — 方块X
  - `y`: `number` — 方块Y
  - `z`: `number` — 方块Z
  - `itype`: `number` — 图文实例ID
  - `graphType`: `number` — 图文类型枚举(Graphics) Graphics；取值见[枚举参考 · `GRAPHICS`](../../ugc/enums.md#worldenum-graphics)（共 12 项，如 `GRAPHICS.GRAPHICS_HORNBOOK`）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：删除位置上的图文信息。*（来源：GameVMConfig 底层 SS 接口定义（`graphics.removeGraphicsByPos`））*
- **实现**：源码中调用 `self.Mini.graphics.removeGraphicsByPos`。
- **对应 UGC 接口**：`ServiceEnv.Graphics:RemoveGraphicsByPos` —— 见 [`Graphics`](../../ugc/modules/Graphics.md#removegraphicsbypos)。

- **示例**：

```lua
GameVM.Graphics:removeGraphicsByPos(0, 64, 0, 0, 0)
```

### `snycGraphicsInfo2Client`

`GameVM.Graphics:snycGraphicsInfo2Client()`

- **参数**：无
- **返回值**：` ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：同步消息至客机。*（来源：GameVMConfig 底层 SS 接口定义（`graphics.snycGraphicsInfo2Client`））*
- **实现**：源码中调用 `self.Mini.graphics.snycGraphicsInfo2Client`。
- **对应 UGC 接口**：`ServiceEnv.Graphics:SnycGraphicsInfo2Client` —— 见 [`Graphics`](../../ugc/modules/Graphics.md#snycgraphicsinfo2client)。

- **示例**：

```lua
GameVM.Graphics:snycGraphicsInfo2Client()
```

### `updateGraphicsProgressById`

`GameVM.Graphics:updateGraphicsProgressById(graphid, val1, val2)`

- **参数**：
  - `graphid`: `number` — 图文实例ID；取值见[枚举参考 · `GraphicsType`](../../ugc/enums.md#cmpenv-graphicstype)（共 13 项，如 `GraphicsType.Hornbook`）
  - `val1`: `number` — 当前值
  - `val2`: `number` — 最大值
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：更新进度条的进度。*（来源：GameVMConfig 底层 SS 接口定义（`graphics.updateGraphicsProgressById`））*
- **实现**：源码中调用 `self.Mini.graphics.updateGraphicsProgressById`。
- **对应 UGC 接口**：`ServiceEnv.Graphics:UpdateGraphicsProgressById` —— 见 [`Graphics`](../../ugc/modules/Graphics.md#updategraphicsprogressbyid)。

- **示例**：

```lua
GameVM.Graphics:updateGraphicsProgressById(0, 0, 0)
```

### `updateGraphicsTextById`

`GameVM.Graphics:updateGraphicsTextById(graphid, title, fontsize, apha)`

- **参数**：
  - `graphid`: `number` — 图文实例ID；取值见[枚举参考 · `GraphicsType`](../../ugc/enums.md#cmpenv-graphicstype)（共 13 项，如 `GraphicsType.Hornbook`）
  - `title`: `string` — 文本内容
  - `fontsize`: `number` — 字体大小
  - `apha`: `number` — 不透明度
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：更新图文信息的文字内容。*（来源：GameVMConfig 底层 SS 接口定义（`graphics.updateGraphicsTextById`））*
- **实现**：源码中调用 `self.Mini.graphics.updateGraphicsTextById`。
- **对应 UGC 接口**：`ServiceEnv.Graphics:UpdateGraphicsTextById` —— 见 [`Graphics`](../../ugc/modules/Graphics.md#updategraphicstextbyid)。

- **示例**：

```lua
GameVM.Graphics:updateGraphicsTextById(0, "test", 0, 0)
```

