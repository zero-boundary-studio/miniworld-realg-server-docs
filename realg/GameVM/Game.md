# GameVM.Game — 游戏

> realG 访问路径：`GameVM.Game`；源码：`luascript/ugc/logic/api/game.lua`。

游戏流程、脚本变量、全局效果、消息框。

- 官方 UGC 模块：`ServiceEnv.Game` → [`ugc/modules/Game.md`](../../ugc/modules/Game.md)

## 调用方式

```lua
local Game = GameVM.Game
-- 之后用 Game:方法名(参数) 调用
```

- 方法名以 lowCamelCase 为主（个别历史方法为 PascalCase），与 UGC 上层的 PascalCase 命名不同。
- `GameVM` 在触发/逻辑 VM 初始化后可用；若为 `nil`，说明当前运行环境尚未初始化触发器 VM。
- 也可用 `require("luascript.ugc.logic.api.<file>").new()` 创建独立实例，但一般直接使用 `GameVM.<Module>` 单例。

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`addRenderGlobalEffect`](#addrenderglobaleffect) | `path, effectid` | 新增全局效果 |
| [`dispatchEvent`](#dispatchevent) | `msgid, params` | 广播消息 |
| [`doGameEnd`](#dogameend) | `—` | 结束比赛 |
| [`getDefString`](#getdefstring) | `id, ...` | 获取默认字符串 |
| [`getScriptVar`](#getscriptvar) | `index` | 获取脚本参数，自定义使用 |
| [`getStringInJson`](#getstringinjson) | `str, key` | 获取StringInJson |
| [`msgBox`](#msgbox) | `msg` | 设置弹框提示 |
| [`removeRenderGlobalEffect`](#removerenderglobaleffect) | `effectid` | 移除全局效果 |
| [`reportActivateDataForUin`](#reportactivatedataforuin) | `uin, ...` | 上报玩家活动数据 |
| [`sendScriptVars2Client`](#sendscriptvars2client) | `—` | 上传设置好的脚本参数 |
| [`setRenderGlobalEffectPos`](#setrenderglobaleffectpos) | `effectid, x, y, z` | 设置全局效果位置 |
| [`setRenderGlobalEffectScale`](#setrenderglobaleffectscale) | `effectid, scalex, scaley, scalez` | 设置全局效果缩放 |
| [`setScriptVar`](#setscriptvar) | `index, val` | 设置脚本参数，供自定义使用 |
| [`splitStr`](#splitstr) | `str, mark` | splitStr |

## 方法详情

### `addRenderGlobalEffect`

`GameVM.Game:addRenderGlobalEffect(path, effectid)`

- **参数**：
  - `path`: `string` — 参数（按实际语义填写）
  - `effectid`: `number` — 特效 ID
- **返回值**：`ErrorCode.OK, effectid:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：新增全局效果。*（来源：GameVMConfig 底层 SS 接口定义（`game.addRenderGlobalEffect`））*
- **实现**：源码中调用 `self.Mini.game.addRenderGlobalEffect`。

- **示例**：

```lua
local ret, effectid = GameVM.Game:addRenderGlobalEffect("test", 0)
print(ret, effectid)
```

### `dispatchEvent`

`GameVM.Game:dispatchEvent(msgid, params)`

- **参数**：
  - `msgid`: `number` — ID
  - `params`: `table` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`self.Mini.game.dispatchEvent(msgid, params)`
- **说明**：广播消息。*（来源：GameVMConfig 底层 SS 接口定义（`game.dispatchEvent`））*
- **实现**：源码中调用 `self.Mini.game.dispatchEvent`。

- **示例**：

```lua
GameVM.Game:dispatchEvent(0, {})
```

### `doGameEnd`

`GameVM.Game:doGameEnd()`

- **参数**：无
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：结束比赛。*（来源：GameVMConfig 底层 SS 接口定义（`game.doGameEnd`））*
- **实现**：源码中调用 `self.Mini.game.doGameEnd`。

- **示例**：

```lua
GameVM.Game:doGameEnd()
```

### `getDefString`

`GameVM.Game:getDefString(id, ...)`

- **参数**：
  - `id`: `number` — ID
  - `...`: `any` — 额外的不定参数
- **返回值**：`ErrorCode.OK, ret:string`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取默认字符串。*（来源：GameVMConfig 底层 SS 接口定义（`game.getDefString`））*
- **实现**：源码中调用 `self.Mini.game.getDefString`。

- **示例**：

```lua
-- `...` 按需传入额外参数
GameVM.Game:getDefString(0)
```

### `getScriptVar`

`GameVM.Game:getScriptVar(index)`

- **参数**：
  - `index`: `number` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK, val:number:自定义的值`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取脚本参数，自定义使用。*（来源：GameVMConfig 底层 SS 接口定义（`game.getScriptVar`））*
- **实现**：源码中调用 `self.Mini.game.getScriptVar`。

- **示例**：

```lua
local ret, val = GameVM.Game:getScriptVar(0)
print(ret, val)
```

### `getStringInJson`

`GameVM.Game:getStringInJson(str, key)`

- **参数**：
  - `str`: `string` — 参数（按实际语义填写）
  - `key`: `string` — 键名
- **返回值**（源码返回表达式）：`ErrorCode.OK, a[key]`；`ErrorCode.FAILED`
- **说明**：获取StringInJson。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.Game:getStringInJson("test", "test")
```

### `msgBox`

`GameVM.Game:msgBox(msg)`

- **参数**：
  - `msg`: `string` — 消息内容
- **返回值**（源码返回表达式）：`self.Mini.game.msgBox(msg)`
- **说明**：设置弹框提示。*（来源：GameVMConfig 底层 SS 接口定义（`game.msgBox`））*
- **实现**：源码中调用 `self.Mini.game.msgBox`。

- **示例**：

```lua
GameVM.Game:msgBox("test")
```

### `removeRenderGlobalEffect`

`GameVM.Game:removeRenderGlobalEffect(effectid)`

- **参数**：
  - `effectid`: `number` — 特效 ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：移除全局效果。*（来源：GameVMConfig 底层 SS 接口定义（`game.removeRenderGlobalEffect`））*
- **实现**：源码中调用 `self.Mini.game.removeRenderGlobalEffect`。

- **示例**：

```lua
GameVM.Game:removeRenderGlobalEffect(0)
```

### `reportActivateDataForUin`

`GameVM.Game:reportActivateDataForUin(uin, ...)`

- **参数**：
  - `uin`: `number` — 要上报的玩家迷你号(Uin)
  - `...`: `any` — 额外的不定参数
- **返回值**（参考 UGC 上层接口）：
  - `result`: `boolean` — 是否成功上报（GeneralTaskReported 不可用时返回 false）
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：上报玩家活动数据。*（来源：GameVMConfig 底层 SS 接口定义（`game.reportActivateDataForUin`））*
- **实现**：源码中调用 `self.Mini.game.reportActivateDataForUin`。
- **对应 UGC 接口**：`ServiceEnv.OfficeUtils:ReportActivateDataForUin` —— 见 [`OfficeUtils`](../../ugc/modules/OfficeUtils.md#reportactivatedataforuin)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
-- `...` 按需传入额外参数
GameVM.Game:reportActivateDataForUin(hostUin)
```

### `sendScriptVars2Client`

`GameVM.Game:sendScriptVars2Client()`

- **参数**：无
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：上传设置好的脚本参数。*（来源：GameVMConfig 底层 SS 接口定义（`game.sendScriptVars2Client`））*
- **实现**：源码中调用 `self.Mini.game.sendScriptVars2Client`。

- **示例**：

```lua
GameVM.Game:sendScriptVars2Client()
```

### `setRenderGlobalEffectPos`

`GameVM.Game:setRenderGlobalEffectPos(effectid, x, y, z)`

- **参数**：
  - `effectid`: `number` — 特效 ID
  - `x`: `number` — X 坐标
  - `y`: `number` — Y 坐标
  - `z`: `number` — Z 坐标
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置全局效果位置。*（来源：GameVMConfig 底层 SS 接口定义（`game.setRenderGlobalEffectPos`））*
- **实现**：源码中调用 `self.Mini.game.setRenderGlobalEffectPos`。

- **示例**：

```lua
GameVM.Game:setRenderGlobalEffectPos(0, 0, 64, 0)
```

### `setRenderGlobalEffectScale`

`GameVM.Game:setRenderGlobalEffectScale(effectid, scalex, scaley, scalez)`

- **参数**：
  - `effectid`: `number` — 特效 ID
  - `scalex`: `number` — 参数（按实际语义填写）
  - `scaley`: `number` — 参数（按实际语义填写）
  - `scalez`: `number` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置全局效果缩放。*（来源：GameVMConfig 底层 SS 接口定义（`game.setRenderGlobalEffectScale`））*
- **实现**：源码中调用 `self.Mini.game.setRenderGlobalEffectScale`。

- **示例**：

```lua
GameVM.Game:setRenderGlobalEffectScale(0, 0, 0, 0)
```

### `setScriptVar`

`GameVM.Game:setScriptVar(index, val)`

- **参数**：
  - `index`: `number` — 参数（按实际语义填写）
  - `val`: `number` — 数值
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置脚本参数，供自定义使用。*（来源：GameVMConfig 底层 SS 接口定义（`game.setScriptVar`））*
- **实现**：源码中调用 `self.Mini.game.setScriptVar`。

- **示例**：

```lua
GameVM.Game:setScriptVar(0, 0)
```

### `splitStr`

`GameVM.Game:splitStr(str, mark)`

- **参数**：
  - `str`: `string` — 参数（按实际语义填写）
  - `mark`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`ErrorCode.OK, a`；`ErrorCode.FAILED`
- **说明**：splitStr。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.Game:splitStr("test", 0)
```

