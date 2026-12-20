# Game 游戏接口

> **realG 环境调用方式**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。
> 在 realG 中，请把调用前缀 `Game:` 替换为 `ServiceEnv.Game:`（推荐，带框架包装与限频/日志）；也可用未包装的 `Service.Game:`。
> 方法签名末尾的参数列表、返回值、说明与示例均保持官方 UGC 环境写法，参数语义不变。

---


> 本页方法**签名以 3.0 引擎源码 `services/Game.lua` 为准**；**说明优先采用官方 Wiki**，官方未收录的接口由源码推断生成。
> **调用前缀**：`Game` （即源码中的 `local Game = {}` 类）。
> 说明来源约定：标注「（来源：官方 Wiki）」的为官方文档原文；标注「由源码推断」的为基于引擎源码的推断，请以游戏内实际表现为准。

本类共提取 **1** 个公开方法（其中 **0** 个有官方 Wiki 说明）。

> API 可用性（DevApiCfg）：可调用 **0** ｜ 🔒 仅 services **1** ｜ 🚫 未登记 **0**。
> 调用限制（DevApiCfg）：🔐 白名单 **0** ｜ ⏱ 限频 **0** ｜ 🔁 同步参数/重发 **0**（逐条写在每个接口的「调用限制」里）。
> 标记说明：**无标记** = 登记于 `devServices`，组件脚本可直接调用；🔒 = 仅在 `services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）；🚫 = `services` / `devServices` 均未登记；🔐 = 带 `[DevApiRType.WhiteList]` 白名单限制（需命中白名单才可调用）；⏱ = 带 `TimeLimit` / `Uin_TimeLimit` 限频。标记可叠加，如 `🔒🔐`、`🔐⏱`。

## 方法列表

| 方法 | 简介 |
| --- | --- |
| [ShowMsgBox](#showmsgbox) 🔒 | 💡 弹出游戏内消息框显示 msg |

## 详细接口

## ShowMsgBox [​](#showmsgbox)

`Game:ShowMsgBox(msg)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - msg: [**`any`**](../enums.md#lua_type) 消息内容（字符串会先过滤敏感词，其它类型 tostring）

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) （无返回值）

- 该方法的其他说明：
  弹出游戏内消息框显示 msg。msg 为字符串时先经 ReplaceFilterString 过滤、否则 tostring，内部以 MessageBox(4, msg, nil, nil, true) 弹出；无返回值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
Game:ShowMsgBox("游戏开始！")
```

**说明**

弹出游戏内消息框显示 `msg`：`msg` 为字符串时先经 `ReplaceFilterString` 过滤、否则 `tostring`，内部以 `MessageBox(4, msg, nil, nil, true)` 弹出。

```lua
Game:ShowMsgBox("提示内容")
```

> ⚠️ 未登记于 DevApiCfg；`MessageBox` 不存在时不执行任何操作，无返回值。
