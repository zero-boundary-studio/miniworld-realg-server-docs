# GameVM.ListenParam — 监听参数

> realG 访问路径：`GameVM.ListenParam`；源码：`luascript/ugc/logic/api/listenParam.lua`。

触发器监听参数相关查询。

- 官方 UGC 模块：`ServiceEnv.Listen` → [`ugc/modules/Listen.md`](../../ugc/modules/Listen.md)

## 调用方式

```lua
local ListenParam = GameVM.ListenParam
-- 之后用 ListenParam:方法名(参数) 调用
```

- 方法名以 lowCamelCase 为主（个别历史方法为 PascalCase），与 UGC 上层的 PascalCase 命名不同。
- `GameVM` 在触发/逻辑 VM 初始化后可用；若为 `nil`，说明当前运行环境尚未初始化触发器 VM。
- 也可用 `require("luascript.ugc.logic.api.<file>").new()` 创建独立实例，但一般直接使用 `GameVM.<Module>` 单例。

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`AddGraphicsListenParam`](#addgraphicslistenparam) | `objid, funcs, param` | 添加图形参数监听。把 objid（单个对象ID或对象ID数组）注册到脚本监听管理器 `ScriptSupportListenMgr`，当对应图形的参数变化时… |
| [`OnGraphicsParamParamChange`](#ongraphicsparamparamchange) | `objid, data` | 图形参数变化回调（内部）。data[1] 为字符串时调用 `Graphics:UpdateGraphicsTextById` 更新图形文本，为数字时调用 `… |
| [`snycGraphicsInfo2Client`](#snycgraphicsinfo2client) | `—` | 同步图形信息到客户端。直接转发到 `Graphics:SnycGraphicsInfo2Client`。无返回值。 |

## 方法详情

### `AddGraphicsListenParam`

`GameVM.ListenParam:AddGraphicsListenParam(objid, funcs, param)`

- **参数**：
  - `objid`: `number` — 对象id(迷你号/实体id)
  - `funcs`: `table` — 关注的图形参数回调函数表（透传给 ScriptSupportListenMgr:addScriptListen）
  - `param`: `table` — 透传给脚本监听管理器的参数表
- **返回值**（参考 UGC 上层接口）：
  - `result`: `boolean` — 是否登记成功；objid 或 funcs 为空返回 false，否则返回 true
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：添加图形参数监听把 objid（单个对象ID或对象ID数组）注册到脚本监听管理器 `ScriptSupportListenMgr`，当对应图形的参数变化时回调内部的 `OnGraphicsParamParamChange`；funcs 为关注的图形函数名列表，param 为透传参数objid 或 funcs 为空返回 false，成功返回 true。*（来源：UGC 官方接口 `Listen.AddGraphicsListenParam` 的说明（参考））*
- **实现**：源码中调用 `GameVM.ScriptSupportListenMgr:addScriptListen`。
- **对应 UGC 接口**：`ServiceEnv.Listen:AddGraphicsListenParam` —— 见 [`Listen`](../../ugc/modules/Listen.md#addgraphicslistenparam)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, result = GameVM.ListenParam:AddGraphicsListenParam(hostUin, {}, 0)
print(ret, result)
```

### `OnGraphicsParamParamChange`

`GameVM.ListenParam:OnGraphicsParamParamChange(objid, data)`

- **参数**：
  - `objid`: `number` — 对象id(迷你号/实体id)
  - `data`: `table` — 表/数据结构
- **返回值**（参考 UGC 上层接口）：
  - `result`: `nil` — （无返回值）
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：图形参数变化回调（内部）data[1] 为字符串时调用 `Graphics:UpdateGraphicsTextById` 更新图形文本，为数字时调用 `Graphics:UpdateGraphicsProgressById` 更新图形进度无返回值。*（来源：UGC 官方接口 `Listen.OnGraphicsParamParamChange` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.Listen:OnGraphicsParamParamChange` —— 见 [`Listen`](../../ugc/modules/Listen.md#ongraphicsparamparamchange)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, result = GameVM.ListenParam:OnGraphicsParamParamChange(hostUin, {})
print(ret, result)
```

### `snycGraphicsInfo2Client`

`GameVM.ListenParam:snycGraphicsInfo2Client()`

- **参数**：无
- **返回值**（参考 UGC 上层接口）：
  - `result`: `nil` — （无返回值）
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：同步图形信息到客户端直接转发到 `Graphics:SnycGraphicsInfo2Client`无返回值。*（来源：UGC 官方接口 `Listen.SnycGraphicsInfo2Client` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.Listen:SnycGraphicsInfo2Client` —— 见 [`Listen`](../../ugc/modules/Listen.md#snycgraphicsinfo2client)。

- **示例**：

```lua
local ret, result = GameVM.ListenParam:snycGraphicsInfo2Client()
print(ret, result)
```

