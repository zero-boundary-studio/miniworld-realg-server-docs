# GameVM（realG 服务端触发器/逻辑 VM 接口）

`GameVM` 是 realG 环境中触发器/逻辑层直接使用的服务端虚拟机接口，方法名为 lowerCamelCase（如 `getPosition`），与 UGC 上层 `ServiceEnv.*` 的 PascalCase（如 `GetPosition`）对应。

## 调用约定

- 访问方式：`GameVM.<Module>:<method>(...)`；`GameVM.threadpool` 的静态方法用 `.` 调用。
- 返回值：大多数方法透传底层 SS 接口，首个返回值为 `ret`（`ErrorCode`，`ErrorCode.OK == 0` 表示成功），其后是接口返回值。
- 判断类方法（`is*` / `has*` / `can*`）：通常只返回 `ret`，`ret == 0` 表示条件成立或成功，非 0 表示不成立/失败。UGC 上层 `ServiceEnv.*` 会把它转成 boolean。
- 参数中的对象 ID：玩家用 Uin（`ServiceEnv.Player:GetHostUin()`），生物/实体用对象 ID；按接口语义传入。
- 资源 ID 转换：部分方法内部会调用 `SSClassMainManager:TransfomOrigin2Current(__modpacketid__, ...)` 做模组资源 ID 转换；在 realG 中直接调用时 `__modpacketid__` 通常为 nil，传入原版/当前地图 ID。
- 需要与官方 UGC API 行为对齐时，优先用 `ServiceEnv.<Module>`（带框架包装、限流与日志）而不是 `GameVM`；GameVM 更适合触发器 VM 逻辑或底层集成。

## 错误码（常用）

| 值 | 名称 | 含义 |
| --- | --- | --- |
| 0 | `ErrorCode.OK` | 成功 |
| 1 | `ErrorCode.NOT_EXIST` | 对象/资源不存在 |
| 1000 | `ErrorCode.TIMEOUT` | 超时 |
| 1001 | `ErrorCode.FAILED` | 失败（判断类接口常用作“不成立”） |
| 1002 | `ErrorCode.NODE_NOT_VALID` | 节点/对象失效 |
| 1003 | `ErrorCode.OVERLOAD` | 过载 |
| 1005 | `ErrorCode.BUSY` | 忙 |
| 1006 | `ErrorCode.NOT_IN_THREAD` | 不在线程池线程中 |

## 模块索引

| 模块 | 说明 | 方法数 | 官方 UGC 对应 |
| --- | --- | --- | --- |
| [`GameVM.Actor`](Actor.md) | 角色（玩家/生物）的位置、属性、动作、战斗、外观、声音等。 | 76 | [`Actor`](../../ugc/modules/Actor.md) |
| [`GameVM.Area`](Area.md) | 矩形/圆形/球形区域创建与区域内对象查询。 | 31 | [`AreaService`](../../ugc/modules/AreaService.md) |
| [`GameVM.Backpack`](Backpack.md) | 玩家背包与快捷栏道具的读取、增删、附魔等操作。 | 32 | [`Backpack`](../../ugc/modules/Backpack.md) |
| [`GameVM.Block`](Block.md) | 方块读写、方块数据/状态、功能方块开关、方块事件监听。 | 25 | [`Block`](../../ugc/modules/Block.md) |
| [`GameVM.Buff`](Buff.md) | 目标 Buff 的添加、移除、查询与剩余时间。 | 19 | [`Buff`](../../ugc/modules/Buff.md) |
| [`GameVM.Chat`](Chat.md) | 发送聊天频道/系统消息。 | 2 | [`Chat`](../../ugc/modules/Chat.md) |
| [`GameVM.CloudSever`](CloudSever.md) | 云服变量、排行榜、订单、跨服/跨房间传送与房间信息。 | 36 | [`CloudSever`](../../ugc/modules/CloudSever.md) |
| [`GameVM.Creature`](Creature.md) | 生物属性、AI、驯服、骑乘、掉落等触发器层接口。 | 43 | [`Monster`](../../ugc/modules/Monster.md) |
| [`GameVM.CreatureGroup`](CreatureGroup.md) | 生物分组的创建、增删、遍历。 | 18 | — |
| [`GameVM.Customui`](Customui.md) | 自定义 UI 控件的创建、显示、位置/尺寸/动画与交互。 | 44 | [`CustomUI`](../../ugc/modules/CustomUI.md) |
| [`GameVM.Debug`](Debug.md) | 触发器 VM 断点调试。 | 4 | — |
| [`GameVM.DisPlayBoard`](DisPlayBoard.md) | 显示板的创建/更新/读取。 | 7 | [`DisplayBoard`](../../ugc/modules/DisplayBoard.md) |
| [`GameVM.Dynamic`](Dynamic.md) | 按名称动态调用 API（`dynamic.apiCall`）。 | 3 | — |
| [`GameVM.Game`](Game.md) | 游戏流程、脚本变量、全局效果、消息框。 | 14 | [`Game`](../../ugc/modules/Game.md) |
| [`GameVM.GameEventQue`](GameEventQue.md) | 向游戏事件队列发送/处理事件。 | 2 | — |
| [`GameVM.GameRule`](GameRule.md) | 游戏规则值的读取/设置，以及 43 个规则属性。 | 2 | [`GameRules`](../../ugc/modules/GameRules.md) |
| [`GameVM.Graphics`](Graphics.md) | 粒子、悬浮文字、进度条、箭头、连线、面、天空盒等图形特效。 | 37 | [`Graphics`](../../ugc/modules/Graphics.md) |
| [`GameVM.Item`](Item.md) | 道具名称/图标等查询与放置相关操作。 | 8 | [`Item`](../../ugc/modules/Item.md) |
| [`GameVM.ListenParam`](ListenParam.md) | 触发器监听参数相关查询。 | 3 | [`Listen`](../../ugc/modules/Listen.md) |
| [`GameVM.MapMark`](MapMark.md) | 小地图标记、圆形/方形/线段/点标记。 | 7 | — |
| [`GameVM.MiniCode`](MiniCode.md) | MiniCode 运行时相关操作。 | 2 | — |
| [`GameVM.MiniTimer`](MiniTimer.md) | 触发器计时器的创建、启停、剩余时间。 | 20 | [`Timer`](../../ugc/modules/Timer.md) |
| [`GameVM.ObjectLib`](ObjectLib.md) | 对象库/对象组库的查询与管理。 | 4 | [`ObjectLib`](../../ugc/modules/ObjectLib.md) |
| [`GameVM.Player`](Player.md) | 玩家属性、背包、界面、权限、房间与游戏结算（104 个方法）。 | 104 | [`Player`](../../ugc/modules/Player.md) |
| [`GameVM.PlayerGroup`](PlayerGroup.md) | 玩家分组的创建、增删、遍历。 | 19 | — |
| [`GameVM.ScriptSupportEvent`](ScriptSupportEvent.md) | realG 触发器事件系统的注册、监听、分发与自定义事件。 | 29 | — |
| [`GameVM.ScriptSupportListenMgr`](ScriptSupportListenMgr.md) | UI/变量监听与主机-客户端数据同步（触发器 VM）。 | 15 | — |
| [`GameVM.Spawnport`](Spawnport.md) | 出生点、传送点的设置与查询。 | 3 | — |
| [`GameVM.Task`](Task.md) | 任务注册/反注册、任务回调与 Python 任务桥。 | 13 | [`Task`](../../ugc/modules/Task.md) |
| [`GameVM.Team`](Team.md) | 队伍创建、成员、胜负与队伍属性。 | 15 | [`Team`](../../ugc/modules/Team.md) |
| [`GameVM.Trigger`](Trigger.md) | 触发器执行环境：等待、中断、触发器函数/实例管理。 | 35 | — |
| [`GameVM.UI`](UI.md) | 内置界面/自定义界面的打开、关闭、控件操作。 | 18 | [`CustomUI`](../../ugc/modules/CustomUI.md) |
| [`GameVM.Valuegroup`](Valuegroup.md) | 值组变量（任意组/私有组）的增删改查。 | 51 | — |
| [`GameVM.VarLib2`](VarLib2.md) | 变量库的读取/设置/监听。 | 12 | [`Data`](../../ugc/modules/Data.md) |
| [`GameVM.World`](World.md) | 世界时间/天气/重力/音效/粒子/实体生成/区块加载/天空盒。 | 68 | [`World`](../../ugc/modules/World.md) |
| [`GameVM.WorldContainer`](WorldContainer.md) | 箱子等世界容器的道具读写与容量。 | 18 | [`WorldContainer`](../../ugc/modules/WorldContainer.md) |
| [`GameVM.threadpool`](threadpool.md) | 触发器 VM 的协程/异步线程池：work、wait、timer、delay、tick 等。 | 30 | — |

## 说明

- 每页方法均来自游戏脚本源码 `luascript/ugc/logic/api/*.lua`、`GameVmSupportEvent.lua`、`GameVmListenMgr.lua`、`logic/trigger/Trigger.lua`、`GameVMThreadpool.lua`，并参考 `GameVmApiConfig.lua` 中底层 SS 接口的中文描述。
- 参数类型优先取 UGC 官方文档中的同名参数；没有时按参数名推断。详细语义请以游戏实际行为和对应 UGC 官方页为准。
- 每个方法的“对应 UGC 接口”链接指向 `ugc/modules/` 中官方文档的同功能接口；两者参数/返回值不一定完全一致，注意 GameVM 多出的 `ret`。

