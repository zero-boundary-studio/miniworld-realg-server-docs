# GameVM.Dynamic — 动态接口

> realG 访问路径：`GameVM.Dynamic`；源码：`luascript/ugc/logic/api/dynamic.lua`。

按名称动态调用 API（`dynamic.apiCall`）。

- 官方 UGC 模块：无直接对应页面（或需通过其他模块间接实现）。

## 调用方式

```lua
local Dynamic = GameVM.Dynamic
-- 之后用 Dynamic:方法名(参数) 调用
```

- 方法名以 lowCamelCase 为主（个别历史方法为 PascalCase），与 UGC 上层的 PascalCase 命名不同。
- `GameVM` 在触发/逻辑 VM 初始化后可用；若为 `nil`，说明当前运行环境尚未初始化触发器 VM。
- 也可用 `require("luascript.ugc.logic.api.<file>").new()` 创建独立实例，但一般直接使用 `GameVM.<Module>` 单例。

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`apis`](#apis) | `token, objId, cmd, ...` | apis |
| [`call`](#call) | `name, ...` | 调用 |
| [`destroy`](#destroy) | `—` | 销毁指定ID的游戏对象（玩家、方块、世界、UI对象不可删除） （来源：官方 Wiki） |

## 方法详情

### `apis`

`GameVM.Dynamic:apis(token, objId, cmd, ...)`

- **参数**：
  - `token`: `any` — 参数（按实际语义填写）
  - `objId`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `cmd`: `string` — 参数（按实际语义填写）
  - `...`: `any` — 额外的不定参数
- **返回值**（源码返回表达式）：`self.Mini.dynamic.apiCall(token, objId, cmd, ...)`
- **说明**：apis。*（来源：由方法名与源码调用推断）*
- **实现**：源码中调用 `self.Mini.dynamic.apiCall`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
-- `...` 按需传入额外参数
GameVM.Dynamic:apis(0, hostUin, "test")
```

### `call`

`GameVM.Dynamic:call(name, ...)`

- **参数**：
  - `name`: `string` — 名称/字符串
  - `...`: `any` — 额外的不定参数
- **返回值**（源码返回表达式）：`self.Mini.dynamic[name](...)`；`ErrorCode.FAILED`
- **说明**：调用。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
-- `...` 按需传入额外参数
GameVM.Dynamic:call("test")
```

### `destroy`

`GameVM.Dynamic:destroy()`

- **参数**：无
- **返回值**（参考 UGC 上层接口）：
  - `bool`: `boolean` — 是否删除成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：销毁指定ID的游戏对象（玩家、方块、世界、UI对象不可删除） （来源：官方 Wiki）。*（来源：UGC 官方接口 `GameObjectService.Destroy` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.GameObject:Destroy` —— 见 [`GameObjectService`](../../ugc/modules/GameObjectService.md#destroy)。

- **示例**：

```lua
local ret, bool = GameVM.Dynamic:destroy()
print(ret, bool)
```

