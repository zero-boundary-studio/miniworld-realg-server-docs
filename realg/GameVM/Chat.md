# GameVM.Chat — 消息

> realG 访问路径：`GameVM.Chat`；源码：`luascript/ugc/logic/api/chat.lua`。

发送聊天频道/系统消息。

- 官方 UGC 模块：`ServiceEnv.Chat` → [`ugc/modules/Chat.md`](../../ugc/modules/Chat.md)

## 调用方式

```lua
local Chat = GameVM.Chat
-- 之后用 Chat:方法名(参数) 调用
```

- 方法名以 lowCamelCase 为主（个别历史方法为 PascalCase），与 UGC 上层的 PascalCase 命名不同。
- `GameVM` 在触发/逻辑 VM 初始化后可用；若为 `nil`，说明当前运行环境尚未初始化触发器 VM。
- 也可用 `require("luascript.ugc.logic.api.<file>").new()` 创建独立实例，但一般直接使用 `GameVM.<Module>` 单例。

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`sendChat`](#sendchat) | `content, targetuin` | 发送聊天消息 |
| [`sendSystemMsg`](#sendsystemmsg) | `content, targetuin` | 发送聊天消息 |

## 方法详情

### `sendChat`

`GameVM.Chat:sendChat(content, targetuin)`

- **参数**：
  - `content`: `string` — 聊天内容（非空字符串）
  - `targetuin`: `number` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：发送聊天消息。*（来源：GameVMConfig 底层 SS 接口定义（`chat.sendChat`））*
- **实现**：源码中调用 `self.Mini.chat.sendChat`。
- **对应 UGC 接口**：`ServiceEnv.Chat:SendChat` —— 见 [`Chat`](../../ugc/modules/Chat.md#sendchat)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Chat:sendChat("test", hostUin)
```

### `sendSystemMsg`

`GameVM.Chat:sendSystemMsg(content, targetuin)`

- **参数**：
  - `content`: `string` — 消息
  - `targetuin`: `number` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：发送聊天消息。*（来源：GameVMConfig 底层 SS 接口定义（`chat.sendChat`））*
- **实现**：源码中调用 `self.Mini.chat.sendChat`。
- **对应 UGC 接口**：`ServiceEnv.Chat:SendSystemMsg` —— 见 [`Chat`](../../ugc/modules/Chat.md#sendsystemmsg)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Chat:sendSystemMsg("test", hostUin)
```

