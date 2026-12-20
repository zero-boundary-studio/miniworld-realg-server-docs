# UGC API（3.0，服务端/主机端）——官方文档照搬

本目录收集《迷你世界API大全 v1.2》中 **UGC 3.0 环境**的官方接口文档，供 realG 环境对照使用：服务模块页（`modules/*.md`）逐字照搬；事件页提供结构化摘要并保留原文 `.txt`；其余页面保留官方原文或由官方 Wiki 文本转换而来。

> ⚠️ API大全 描述的是 **UGC 环境**（`miniworld_lua_exec` 的 `default`，即 `Actor`/`Player`/`World` 直接可用的沙箱环境）。realG 环境不是这个环境；realG 中请使用本目录各页顶部横幅标注的 `ServiceEnv.*` 路径。

## realG 中的调用前缀

| UGC 环境写法 | realG 推荐写法（带包装） | realG 原始服务表 | 本目录页面 |
| --- | --- | --- | --- |
| `Actor:` | `ServiceEnv.Actor:` | `Service.Actor:` | [Actor 对象管理接口](modules/Actor.md) |
| `Area:` | `ServiceEnv.Area:` | `Service.Area:` | [Area 区域接口](modules/AreaService.md) |
| `Data.Array:` | `ServiceEnv.Data.Array:` | `Service.Data.Array:` | [Array 数组接口](modules/Array.md) |
| `Backpack:` | `ServiceEnv.Backpack:` | `Service.Backpack:` | [Backpack 背包接口](modules/Backpack.md) |
| `Biome:` | `ServiceEnv.Biome:` | `Service.Biome:` | [Biome 生物群系接口](modules/Biome.md) |
| `Block:` | `ServiceEnv.Block:` | `Service.Block:` | [Block 方块管理接口](modules/Block.md) |
| `Buff:` | `ServiceEnv.Buff:` | `Service.Buff:` | [Buff 增益接口](modules/Buff.md) |
| `Chat:` | `ServiceEnv.Chat:` | `Service.Chat:` | [Chat 聊天接口](modules/Chat.md) |
| `ClientPositive:` | `ServiceEnv.ClientPositive:` | `Service.ClientPositive:` | [ClientPositive 客户端正向接口](modules/ClientPositive.md) |
| `CloudSever:` | `ServiceEnv.CloudSever:` | `Service.CloudSever:` | [CloudSever 云服务器接口](modules/CloudSever.md) |
| `CustomUI:` | `ServiceEnv.CustomUI:` | `Service.CustomUI:` | [CustomUI 自定义UI接口](modules/CustomUI.md) |
| `Data:` | `ServiceEnv.Data:` | `Service.Data:` | [Data 数据接口](modules/Data.md) |
| `DisplayBoard:` | `ServiceEnv.DisplayBoard:` | `Service.DisplayBoard:` | [DisplayBoard 显示板接口](modules/DisplayBoard.md) |
| `Game:` | `ServiceEnv.Game:` | `Service.Game:` | [Game 游戏接口](modules/Game.md) |
| `GameEffect:` | `ServiceEnv.GameEffect:` | `Service.GameEffect:` | [GameEffect 游戏特效接口](modules/GameEffect.md) |
| `GameObject:` | `ServiceEnv.GameObject:` | `Service.GameObject:` | [GameObject 对象创建接口](modules/GameObjectService.md) |
| `GameRule:` | `ServiceEnv.GameRule:` | `Service.GameRule:` | [GameRule 游戏规则接口](modules/GameRules.md) |
| `Graphics:` | `ServiceEnv.Graphics:` | `Service.Graphics:` | [Graphics 特效图形接口](modules/Graphics.md) |
| `Item:` | `ServiceEnv.Item:` | `Service.Item:` | [Item 道具管理接口](modules/Item.md) |
| `Listen:` | `ServiceEnv.Listen:` | `Service.Listen:` | [Listen 事件监听接口](modules/Listen.md) |
| `Log:` | `ServiceEnv.Log:` | `Service.Log:` | [Log 日志接口](modules/Log.md) |
| `Data.Map:` | `ServiceEnv.Data.Map:` | `Service.Data.Map:` | [Map KV表接口](modules/Map.md) |
| `Mod:` | `ServiceEnv.Mod:` | `Service.Mod:` | [Mod 模组资源接口](modules/Mod.md) |
| `Monster:` | `ServiceEnv.Monster:` | `Service.Monster:` | [Monster 怪物管理接口](modules/Monster.md) |
| `ObjectLib:` | `ServiceEnv.ObjectLib:` | `Service.ObjectLib:` | [ObjectLib 对象库接口](modules/ObjectLib.md) |
| `OfficeUtils:` | `ServiceEnv.OfficeUtils:` | `Service.OfficeUtils:` | [OfficeUtils 工具接口](modules/OfficeUtils.md) |
| `Planet:` | `ServiceEnv.Planet:` | `Service.Planet:` | [Planet 星球接口](modules/Planet.md) |
| `Player:` | `ServiceEnv.Player:` | `Service.Player:` | [Player 玩家管理接口](modules/Player.md) |
| `Status:` | `ServiceEnv.Status:` | `Service.Status:` | [Status 状态接口](modules/Status.md) |
| `Data.Table:` | `ServiceEnv.Data.Table:` | `Service.Data.Table:` | [Table 二维表接口](modules/Table.md) |
| `Task:` | `ServiceEnv.Task:` | `Service.Task:` | [Task 任务接口](modules/Task.md) |
| `Team:` | `ServiceEnv.Team:` | `Service.Team:` | [Team 队伍管理接口](modules/Team.md) |
| `Timeline:` | `ServiceEnv.Timeline:` | `Service.Timeline:` | [Timeline 剧情动画模块管理接口](modules/Timeline.md) |
| `Timer:` | `ServiceEnv.Timer:` | `Service.Timer:` | [Timer 计时器接口](modules/Timer.md) |
| `World:` | `ServiceEnv.World:` | `Service.World:` | [World 世界管理接口](modules/World.md) |
| `WorldContainer:` | `ServiceEnv.WorldContainer:` | `Service.WorldContainer:` | [WorldContainer 世界容器接口](modules/WorldContainer.md) |

`Array` / `Map` / `Table` 在 UGC 环境中通过 `Data.Array` / `Data.Map` / `Data.Table` 访问；realG 中为 `ServiceEnv.Data.Array` 等。

## 收录的官方文档

- `modules/*.md` — 36 个服务模块的《更详细的接口使用说明》原文（每页顶部加了 realG 调用横幅）。
- `global-functions.md` — 3.0 Wiki《全局函数》原文。
- `component-functions.md` — 3.0 Wiki《组件函数》原文。
- `component-properties.md` — 3.0 Wiki《组件属性》摘要；完整原文见 `component-properties-wiki.txt`。
- `events-trigger.md` — 触发器事件管理（事件名、参数与过滤）结构化摘要；原文在 `events-trigger.txt`。
- `events-component.md` — 组件事件管理（`ObjectEvent` 事件与过滤）结构化摘要；原文在 `events-component.txt`。
- `trigger-script-interaction.md` — 触发器脚本交互（广播消息/自定义事件）说明页；原文在 `trigger-script-interaction.txt`。
- `component-lifecycle.md` — 组件生命周期（12 个回调）官方指南。
- `component-propertys-guide.md` — 组件 `propertys` 属性声明填写指南。
- `enums.md` — 枚举参考（200 个枚举 / 2534 个常量，含中文说明）。
- `hidden-functions.md` — 隐藏函数与隐藏接口。
- `api-quick-reference.txt` — 《迷你世界API全集》原文（897 个脚本可调用接口速查，含组件模块）。
- `official-wiki-3.0.txt` — 3.0 Wiki 全文原文（1.55 版），作为兜底参考。

## 说明

- 官方页面中带 🔒 / 🚫 / 🔐 / ⏱ 的标记表示 API 可用性或调用限制，含义见每页开头的说明；realG 中 `ServiceEnv.*` 仍受相同框架限制，`Service.*` 是未包装的原始服务实现，可能绕过部分限制但更危险。
- 官方页面里的“主机端/客户端/客户端数据”标注是方法执行端说明；realG 服务端脚本应优先使用主机端方法。
- 与 GameVM 的对应关系见 `realg/GameVM/README.md` 的模块索引。
