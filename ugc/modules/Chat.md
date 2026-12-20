# Chat 聊天接口

> **realG 环境调用方式**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。
> 在 realG 中，请把调用前缀 `Chat:` 替换为 `ServiceEnv.Chat:`（推荐，带框架包装与限频/日志）；也可用未包装的 `Service.Chat:`。
> 方法签名末尾的参数列表、返回值、说明与示例均保持官方 UGC 环境写法，参数语义不变。

---


> 本页方法**签名以 3.0 引擎源码 `services/Chat.lua` 为准**；**说明优先采用官方 Wiki**，官方未收录的接口由源码推断生成。
> **调用前缀**：`Chat` （即源码中的 `local Chat = {}` 类）。
> 说明来源约定：标注「（来源：官方 Wiki）」的为官方文档原文；标注「由源码推断」的为基于引擎源码的推断，请以游戏内实际表现为准。

本类共提取 **3** 个公开方法（其中 **0** 个有官方 Wiki 说明）。

> API 可用性（DevApiCfg）：可调用 **2** ｜ 🔒 仅 services **0** ｜ 🚫 未登记 **1**。
> 调用限制（DevApiCfg）：🔐 白名单 **0** ｜ ⏱ 限频 **0** ｜ 🔁 同步参数/重发 **0**（逐条写在每个接口的「调用限制」里）。
> 标记说明：**无标记** = 登记于 `devServices`，组件脚本可直接调用；🔒 = 仅在 `services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）；🚫 = `services` / `devServices` 均未登记；🔐 = 带 `[DevApiRType.WhiteList]` 白名单限制（需命中白名单才可调用）；⏱ = 带 `TimeLimit` / `Uin_TimeLimit` 限频。标记可叠加，如 `🔒🔐`、`🔐⏱`。

## 方法列表

| 方法 | 简介 |
| --- | --- |
| [SendChat](#sendchat) | 💡 发送一条聊天频道消息 |
| [SendMsg](#sendmsg) 🚫 | 💡 发送消息 |
| [SendSystemMsg](#sendsystemmsg) | 💡 发送一条系统消息 |

## 详细接口

## SendChat [​](#sendchat)

`Chat:SendChat(content, playerID)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - content: [**`string`**](../enums.md#lua_type) 聊天内容（非空字符串）
  - playerID: [**`number`**](../enums.md#lua_type) 目标玩家 Uin（0 表示发给所有人）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否发送成功

- 该方法的其他说明：
  发送一条聊天频道消息。内部转调 SendMsg(content, 1, playerID)；content 不是非空字符串或 ClientCurGame 不可用时返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

Chat:SendChat("大家好", playerid)          -- 只发给指定玩家
Chat:SendSystemMsg("活动即将开始", 0)      -- playerID = 0 表示广播
```

**说明**

发送一条聊天频道消息，内部转调 `Chat:SendMsg(content, 1, playerID)`。

```lua
Chat:SendChat("大家好", Player:GetHostUin())
```

> ⚠️ 未登记于 DevApiCfg；`content` 不是非空字符串或 `ClientCurGame` 不可用时返回 false。


## SendMsg [​](#sendmsg)

`Chat:SendMsg(content, itype, targetuin)`

- **API 信息**：🚫 未注入全局服务（`DevApiCfg.services` / `devServices` 均未登记）

- 参数及类型：
  - content: [**`string`**](../enums.md#lua_type) 字符串内容
  - itype: [**`number`**](../enums.md#lua_type) 类型/枚举
  - targetuin: [**`number`**](../enums.md#lua_type) 目标玩家 Uin（0 表示发给所有人）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否发送成功

- 该方法的其他说明：
  发送消息。经 ReplaceFilterString 过滤敏感词后调用 ClientCurGame:sendChat(content, itype, targetuin)；content 不是非空字符串或 targetuin 不是数值时返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 发送消息
    local result = Chat:SendMsg("大家好", 1, 0)
    print(result)
```

**说明**

发送消息：先经 `ReplaceFilterString` 过滤敏感词，再调用 `ClientCurGame:sendChat(content, itype, targetuin)`。`itype` 缺省 0、`targetuin` 缺省 0（0 表示发给所有人）。

```lua
Chat:SendMsg("内容", 1, Player:GetHostUin())
```

> ⚠️ 被引擎禁用（DevApiCfg.dismethods）；`content` 不是非空字符串或 `targetuin` 不是数值时返回 false。


## SendSystemMsg [​](#sendsystemmsg)

`Chat:SendSystemMsg(content, playerID)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - content: [**`string`**](../enums.md#lua_type) 消息
  - playerID: [**`number`**](../enums.md#lua_type) 玩家ID 0表示发给所有玩家

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 成功(true)

- 该方法的其他说明：
  发送一条系统消息。内部同样转调 SendMsg(content, 1, playerID)（与 SendChat 的通道参数一致）；成功返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
Chat:SendSystemMsg("系统消息")
```

**说明**

发送一条系统消息，内部同样转调 `Chat:SendMsg(content, 1, playerID)`（与 `SendChat` 的通道参数一致）。

```lua
Chat:SendSystemMsg("系统提示")
```

> ⚠️ 源码中与 `SendChat` 实现相同；`content` 不是非空字符串时返回 false。
