# GameVM.GameRule — 游戏规则

> realG 访问路径：`GameVM.GameRule`；源码：`luascript/ugc/logic/api/gamerule.lua`。

游戏规则值的读取/设置，以及 43 个规则属性。

- 官方 UGC 模块：`ServiceEnv.GameRule` → [`ugc/modules/GameRules.md`](../../ugc/modules/GameRules.md)

该模块除 `get`/`set` 方法外，还提供 43 个**规则属性**（`GameVM.GameRule.CurTime` 等），属性直接读写，详见本页「属性」一节。

## 调用方式

```lua
local GameRule = GameVM.GameRule
-- 之后用 GameRule:方法名(参数) 调用
```

- 方法名以 lowCamelCase 为主（个别历史方法为 PascalCase），与 UGC 上层的 PascalCase 命名不同。
- `GameVM` 在触发/逻辑 VM 初始化后可用；若为 `nil`，说明当前运行环境尚未初始化触发器 VM。
- 也可用 `require("luascript.ugc.logic.api.<file>").new()` 创建独立实例，但一般直接使用 `GameVM.<Module>` 单例。

## 属性

`GameVM.GameRule` 通过类系统的 `get`/`set` 表字段提供规则属性。用法：读取 `local v = GameVM.GameRule.<属性名>`，写入 `GameVM.GameRule.<属性名> = 新值`。

| 属性 | 类型 | 说明 | 规则常量 | 官方 UGC 接口 |
| --- | --- | --- | --- | --- |
| `CurTime` | `number` | 获取当前时间；写入：设置当前时间 | `GMRULE_CURTIME` | — |
| `TimeLocked` | `number` | 获取时间锁；写入：设置时间锁 | `GMRULE_TIMELOCKED` | — |
| `Weather` | `number` | 获取天气；写入：设置天气 | `GMRULE_WEATHER` | — |
| `MaxPlayers` | `number` | 获取最大玩家数；写入：设置最大玩家数 | `GMRULE_MAXPLAYERS` | — |
| `BlockDestroy` | `number` | 获取方块能被摧毁；写入：设置方块能被摧毁 | `GMRULE_BLOCKDESTROY` | — |
| `BlockPlace` | `number` | 获取方块能被设置；写入：设置方块能被放置 | `GMRULE_BLOCKPLACE` | — |
| `BlockUse` | `number` | 获取方块能被使用；写入：设置方块能被使用 | `GMRULE_BLOCKUSE` | — |
| `GravityFactor` | `number` | 获取重力因素起效；写入：设置重力因素起效 | `GMRULE_GRAVITYFACTOR` | — |
| `CameraDir` | `number` | 获取相机视角；写入：设置相机视角 | `GMRULE_CAMERA` | — |
| `StartMode` | `number` | 获取比赛开启方式；写入：设置比赛开启方式 | `GMRULE_STARTMODE` | — |
| `StartPlayers` | `number` | 获取比赛开启需要的人数；写入：设置比赛开启需要的玩家人数 | `GMRULE_STARTPLAYERS` | — |
| `TeamNum` | `number` | 获取比赛队伍数量；写入：设置比赛队伍数量 | `GMRULE_TEAMNUM` | — |
| `AttackPlayerMode` | `number` | 获取玩家攻击模式；写入：设置玩家攻击模式 | `GMRULE_ATTACKPLAYER` | — |
| `EndTime` | `number` | 获取比赛时长，超时自动结束；写入：设置比赛时长，超时自动结束 | `GMRULE_ENDTIME` | — |
| `EndScore` | `number` | 获取比赛胜利分数，队伍分数达到自动结束比赛；写入：设置比赛胜利分数，队伍分数达到自动结束比赛 | `GMRULE_ENDSCORE` | — |
| `ScoreKillPlayer` | `number` | 获取击杀玩家得分；写入：设置击杀玩家得分 | `GMRULE_SCORE_KILLPLAYER` | — |
| `ScoreKillMob` | `number` | 获取击杀怪物得分；写入：设置击杀怪物得分 | `GMRULE_SCORE_KILLMOB` | — |
| `ScoreCollectStar` | `number` | 获取收集星星方块获得的分数；写入：设置收集星星方块获得的分数 | `GMRULE_SCORE_COLLECTSTAR` | — |
| `ReviveMode` | `number` | 获取复活模式；写入：设置复活模式 | `GMRULE_REVIVE_MODE` | — |
| `ReviveInvulnerable` | `number` | 获取带复活无敌BUFF状态；写入：设置带复活无敌BUFF状态 | `GMRULE_REVIVE_INVULNERABLE` | — |
| `DisplayName` | `number` | 获取设置名字模式；写入：设置显示名字模式 | `GMRULE_DISPLAY_NAME` | — |
| `WinLoseEndTime` | `number` | 获取时间结束的胜负判定；写入：设置时间结束的胜负判定 | `GMRULE_ENDTIME_WINLOSE` | — |
| `SaveMode` | `number` | 获取保存模式；写入：设置保存模式 | `GMRULE_SAVEMODE` | — |
| `KillNotify` | `number` | 获取显示击杀提示；写入：设置显示击杀提示 | `GMRULE_KILLNOTIFY` | [`GameRules:GetKillNotify`](../../ugc/modules/GameRules.md#getkillnotify) / [`SetKillNotify`](../../ugc/modules/GameRules.md#setkillnotify) |
| `BgMusicMode` | `number` | 获取背景音乐模式；写入：设置背景音乐模式 | `GMRULE_BGMUSICMODE` | — |
| `MobGen` | `number` | 获取刷怪模式；写入：设置刷怪模式 | `GMRULE_MOBGEN` | [`GameRules:GetMobGen`](../../ugc/modules/GameRules.md#getmobgen) / [`SetMobGen`](../../ugc/modules/GameRules.md#setmobgen) |
| `SpawnPtMode` | `number` | 获取复活点模式；写入：设置复活点模式 | `GMRULE_SPAWNPTMODE` | — |
| `MinimapTeams` | `number` | 获取小地图队伍显示模式；写入：设置小地图队伍显示模式 | `GMRULE_MINIMAP_TEAMS` | — |
| `PlayerDieDrops` | `number` | 获取玩家死亡掉落物品模式；写入：设置玩家死亡掉落物品模式 | `GMRULE_PLAYERDIE_DROPS` | — |
| `DisplayScore` | `number` | 获取显示比分和时间；写入：设置显示比分和时间 | `GMRULE_DISPLAY_SCORE` | [`GameRules:GetDisplayScore`](../../ugc/modules/GameRules.md#getdisplayscore) / [`SetDisplayScore`](../../ugc/modules/GameRules.md#setdisplayscore) |
| `LifeNum` | `number` | 获取生命数，死亡次数达到，则直接失败；写入：设置生命数，死亡次数达到，则直接失败 | `GMRULE_LIFE_NUM` | [`GameRules:GetLifeNum`](../../ugc/modules/GameRules.md#getlifenum) / [`SetLifeNum`](../../ugc/modules/GameRules.md#setlifenum) |
| `ShowSight` | `number` | 获取显示准星；写入：设置显示准星 | `GMRULE_SHOW_SIGHT` | — |
| `ScoreColorChange` | `number` | 获取变色计分规则，每次变色消耗分数；写入：设置变色计分规则，每次变色消耗分数 | `GMRULE_SCORE_COLORCHANGE` | — |
| `GPoisonSwitch` | `number` | 获取开启全局毒圈；写入：设置开启全局毒圈 | `GMRULE_GPOISON_SWITCH` | — |
| `GPoisonSafeD0` | `number` | 获取第一个安全区直径；写入：设置第一个安全区直径 | `GMRULE_GPOISON_SAFE_D0` | — |
| `GPoisonSafeT0` | `number` | 获取第一个安全区生成时间；写入：设置第一个安全区生成时间 | `GMRULE_GPOISON_SAFE_T0` | — |
| `AllowMidwayJoin` | `number` | 获取允许中途加入；写入：设置允许中途加入 | `GMRULE_ALLOW_MIDWAYJOIN` | [`GameRules:GetAllowMidwayJoin`](../../ugc/modules/GameRules.md#getallowmidwayjoin) / [`SetAllowMidwayJoin`](../../ugc/modules/GameRules.md#setallowmidwayjoin) |
| `LifeNumTeamShare` | `number` | 获取队伍共享生命；写入：设置队伍共享生命 | `GMRULE_LIFENUM_TEAMSHARE` | — |
| `ViewMode` | `number` | 获取开启失败观战；写入：设置开启失败观战 | `GMRULE_SET_VIEWMODE` | — |
| `ViewType` | `number` | 获取观战模式；写入：设置观战模式 | `GMRULE_SET_VIEWTYPE` | — |
| `CountDown` | `number` | 获取倒计时时长；写入：设置倒计时时长 | `GMRULE_COUNTDOWN` | [`GameRules:GetCountDown`](../../ugc/modules/GameRules.md#getcountdown) / [`SetCountDown`](../../ugc/modules/GameRules.md#setcountdown) |
| `ScoreResetRound` | `number` | 获取得分到了重置本回合状态；写入：设置得分到了重置本回合状态 | `GMRULE_SCORERESETROUND` | — |
| `ResetScore` | `number` | 按分数重置本回合，获取分数；写入：按分数重置本回合，设置分数 | `GMRULE_RESETSCORE` | — |

属性读写示例：

```lua
local t = GameVM.GameRule.CurTime      -- 读取当前时间
GameVM.GameRule.CurTime = 12           -- 设置为 12 点
local weather = GameVM.GameRule.Weather -- 读取天气
GameVM.GameRule.Weather = 1             -- 写入天气
GameVM.GameRule.BlockDestroy = 0        -- 禁止方块被破坏
```

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`get`](#get) | `key` | 获取ruleId对应的值 |
| [`set`](#set) | `key, value` | 设置ruleId的值 |

## 方法详情

### `get`

`GameVM.GameRule:get(key)`

- **参数**：
  - `key`: `number` — 键名
- **返回值**：`val:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取ruleId对应的值。*（来源：GameVMConfig 底层 SS 接口定义（`gamerule.getGameRuleValue`））*
- **实现**：源码中调用 `self.Mini.gamerule.getGameRuleValue`。

- **示例**：

```lua
local ret, val = GameVM.GameRule:get("test")
print(ret, val)
```

### `set`

`GameVM.GameRule:set(key, value)`

- **参数**：
  - `key`: `number` — 键名
  - `value`: `number` — 数值
- **返回值**：`nil`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置ruleId的值。*（来源：GameVMConfig 底层 SS 接口定义（`gamerule.setGameRuleValue`））*
- **实现**：源码中调用 `self.Mini.gamerule.setGameRuleValue`。

- **示例**：

```lua
GameVM.GameRule:set("test", 0)
```

