# GameVM.DisPlayBoard — 显示板

> realG 访问路径：`GameVM.DisPlayBoard`；源码：`luascript/ugc/logic/api/displayboard.lua`。

显示板的创建/更新/读取。

- 官方 UGC 模块：`ServiceEnv.DisplayBoard` → [`ugc/modules/DisplayBoard.md`](../../ugc/modules/DisplayBoard.md)

## 调用方式

```lua
local DisPlayBoard = GameVM.DisPlayBoard
-- 之后用 DisPlayBoard:方法名(参数) 调用
```

- 方法名以 lowCamelCase 为主（个别历史方法为 PascalCase），与 UGC 上层的 PascalCase 命名不同。
- `GameVM` 在触发/逻辑 VM 初始化后可用；若为 `nil`，说明当前运行环境尚未初始化触发器 VM。
- 也可用 `require("luascript.ugc.logic.api.<file>").new()` 创建独立实例，但一般直接使用 `GameVM.<Module>` 单例。

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`hideBoard`](#hideboard) | `playerid, boardid` | 玩家隐藏指定显示板 |
| [`setBoardCustomUI`](#setboardcustomui) | `playerid, boardid, uiid` | 设置显示板内容为自定义UI |
| [`setBoardPicture`](#setboardpicture) | `playerid, boardid, pictureid` | 设置显示板内容为图片 |
| [`setBoardVideoUrl`](#setboardvideourl) | `playerid, boardid, url` | 设置显示板内容为视频 |
| [`setNetViedo`](#setnetviedo) | `playerid, boardid, url` | 设置显示板内容为网络视频 |
| [`setViedoPlayMode`](#setviedoplaymode) | `playerid, boardid, playmode` | 设置显示板视频播放模式 |
| [`showBoard`](#showboard) | `playerid, boardid` | 玩家显示指定显示板 |

## 方法详情

### `hideBoard`

`GameVM.DisPlayBoard:hideBoard(playerid, boardid)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `boardid`: `string` — ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：玩家隐藏指定显示板。*（来源：GameVMConfig 底层 SS 接口定义（`DisPlayBoard.hideBoard`））*
- **实现**：源码中调用 `self.Mini.DisPlayBoard.hideBoard`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.DisPlayBoard:hideBoard(hostUin, 0)
```

### `setBoardCustomUI`

`GameVM.DisPlayBoard:setBoardCustomUI(playerid, boardid, uiid)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `boardid`: `number` — ID
  - `uiid`: `number` — ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置显示板内容为自定义UI。*（来源：GameVMConfig 底层 SS 接口定义（`DisPlayBoard.setBoardCustomUI`））*
- **实现**：源码中调用 `self.Mini.DisPlayBoard.setBoardCustomUI`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.DisPlayBoard:setBoardCustomUI(hostUin, 0, 0)
```

### `setBoardPicture`

`GameVM.DisPlayBoard:setBoardPicture(playerid, boardid, pictureid)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `boardid`: `number` — ID
  - `pictureid`: `number` — ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置显示板内容为图片。*（来源：GameVMConfig 底层 SS 接口定义（`DisPlayBoard.setBoardPicture`））*
- **实现**：源码中调用 `self.Mini.DisPlayBoard.setBoardPicture`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.DisPlayBoard:setBoardPicture(hostUin, 0, 0)
```

### `setBoardVideoUrl`

`GameVM.DisPlayBoard:setBoardVideoUrl(playerid, boardid, url)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `boardid`: `number` — ID
  - `url`: `string` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置显示板内容为视频。*（来源：GameVMConfig 底层 SS 接口定义（`DisPlayBoard.setBoardVideoUrl`））*
- **实现**：源码中调用 `self.Mini.DisPlayBoard.setBoardVideoUrl`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.DisPlayBoard:setBoardVideoUrl(hostUin, 0, "test")
```

### `setNetViedo`

`GameVM.DisPlayBoard:setNetViedo(playerid, boardid, url)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `boardid`: `number` — ID
  - `url`: `string` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置显示板内容为网络视频。*（来源：GameVMConfig 底层 SS 接口定义（`DisPlayBoard.setNetViedo`））*
- **实现**：源码中调用 `self.Mini.DisPlayBoard.setNetViedo`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.DisPlayBoard:setNetViedo(hostUin, 0, "test")
```

### `setViedoPlayMode`

`GameVM.DisPlayBoard:setViedoPlayMode(playerid, boardid, playmode)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `boardid`: `number` — ID
  - `playmode`: `any` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置显示板视频播放模式。*（来源：GameVMConfig 底层 SS 接口定义（`DisPlayBoard.setViedoPlayMode`））*
- **实现**：源码中调用 `self.Mini.DisPlayBoard.setViedoPlayMode`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.DisPlayBoard:setViedoPlayMode(hostUin, 0, 0)
```

### `showBoard`

`GameVM.DisPlayBoard:showBoard(playerid, boardid)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `boardid`: `string` — ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：玩家显示指定显示板。*（来源：GameVMConfig 底层 SS 接口定义（`DisPlayBoard.showBoard`））*
- **实现**：源码中调用 `self.Mini.DisPlayBoard.showBoard`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.DisPlayBoard:showBoard(hostUin, 0)
```

