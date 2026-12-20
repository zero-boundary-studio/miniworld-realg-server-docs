# Timeline 剧情动画模块管理接口

> **realG 环境调用方式**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。
> 在 realG 中，请把调用前缀 `Timeline:` 替换为 `ServiceEnv.Timeline:`（推荐，带框架包装与限频/日志）；也可用未包装的 `Service.Timeline:`。
> 方法签名末尾的参数列表、返回值、说明与示例均保持官方 UGC 环境写法，参数语义不变。

---


> 本页方法**签名以 3.0 引擎源码 `services/Timeline.lua` 为准**；**说明优先采用官方 Wiki**，官方未收录的接口由源码推断生成。
> **调用前缀**：`Timeline` （即源码中的 `local Timeline = {}` 类）。
> 说明来源约定：标注「（来源：官方 Wiki）」的为官方文档原文；标注「由源码推断」的为基于引擎源码的推断，请以游戏内实际表现为准。

本类共提取 **8** 个公开方法（其中 **0** 个有官方 Wiki 说明）。

> API 可用性（DevApiCfg）：可调用 **7** ｜ 🔒 仅 services **1** ｜ 🚫 未登记 **0**。
> 调用限制（DevApiCfg）：🔐 白名单 **0** ｜ ⏱ 限频 **0** ｜ 🔁 同步参数/重发 **0**（逐条写在每个接口的「调用限制」里）。
> 标记说明：**无标记** = 登记于 `devServices`，组件脚本可直接调用；🔒 = 仅在 `services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）；🚫 = `services` / `devServices` 均未登记；🔐 = 带 `[DevApiRType.WhiteList]` 白名单限制（需命中白名单才可调用）；⏱ = 带 `TimeLimit` / `Uin_TimeLimit` 限频。标记可叠加，如 `🔒🔐`、`🔐⏱`。

## 方法列表

| 方法 | 简介 |
| --- | --- |
| [IsAllFinished](#isallfinished) | 💡 判断指定的剧情动画是否已全部播放完成 |
| [GetPlayerState](#getplayerstate) | 💡 获取玩家状态 |
| [PlayForAll](#playforall) | 💡 为房间内所有玩家播放指定ID的剧情动画 |
| [PlayForPlayer](#playforplayer) | 💡 为指定玩家播放剧情动画 |
| [PauseForPlayer](#pauseforplayer) 🔒 | 💡 暂停或恢复指定玩家的剧情动画播放 |
| [Pause](#pause) | 💡 暂停指定玩家正在播放的剧情动画 |
| [Resume](#resume) | 💡 恢复指定玩家已暂停的剧情动画播放 |
| [SkipForPlayer](#skipforplayer) | 💡 为指定玩家跳过当前剧情动画（直接播放到结尾） |

## 详细接口

## IsAllFinished [​](#isallfinished)

`Timeline:IsAllFinished(timelineId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - timelineId: [**`string`**](../enums.md#lua_type) Timeline 资源 id

- 返回值及类型：
  - code: [**`boolean`**](../enums.md#lua_type) 全部完成(true)

- 该方法的其他说明：
  判断指定的剧情动画是否已全部播放完成。经 `TimelineTriggerActionMgr:IsAllFinished` 查询，全部播放完成返回 true；参数非法时返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local code = Timeline:IsAllFinished(timelineId)
```


## GetPlayerState [​](#getplayerstate)

`Timeline:GetPlayerState(uin, timelineId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家UIN
  - timelineId: [**`string`**](../enums.md#lua_type) Timeline 资源id

- 返回值及类型：
  - state: [**`number`**](../enums.md#lua_type) 播放状态(0空闲 1播放中 2暂停)

- 该方法的其他说明：
  获取玩家状态。经 `TimelineTriggerActionMgr:GetPlayerState` 查询指定玩家在指定剧情动画中的播放状态，返回 0=空闲、1=播放中、2=暂停；参数非法时返回 0。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local state = Timeline:GetPlayerState(uin, timelineId)
```


## PlayForAll [​](#playforall)

`Timeline:PlayForAll(timelineId, refKind, anchorPos, anchorYaw)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - timelineId: [**`string`**](../enums.md#lua_type) Timeline 资源id

- 返回值及类型：
  - code: [**`boolean`**](../enums.md#lua_type) 成功(true)

- 该方法的其他说明：
  为房间内所有玩家播放指定ID的剧情动画。经 `TimelineTriggerActionMgr:ActionPlayTimelineForAll` 下发，refKind 为参考系、anchorPos 为锚点坐标、anchorYaw 为锚点朝向角（均可省略，默认 0）；成功返回底层结果，参数非法时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
Timeline:PlayForAll(1, 0, { x = 0, y = 0, z = 0 }, 0)

if Timeline:IsAllFinished(1) then
    print("所有玩家播放完毕")
end
```


## PlayForPlayer [​](#playforplayer)

`Timeline:PlayForPlayer(uin, timelineId, reverse, playToEnd, refKind, anchorPos, anchorYaw)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家UIN
  - timelineId: [**`string`**](../enums.md#lua_type) Timeline 资源id
  - reverse: [**`boolean`**](../enums.md#lua_type) 是否反向播放
  - playToEnd: [**`boolean`**](../enums.md#lua_type) 是否播放到结尾

- 返回值及类型：
  - code: [**`boolean`**](../enums.md#lua_type) 成功(true)

- 该方法的其他说明：
  为指定玩家播放剧情动画。经 `TimelineTriggerActionMgr:ActionPlayTimelineForPlayer` 下发，reverse 是否反向播放、playToEnd 是否播放到结尾、refKind 为参考系、anchorPos 锚点坐标、anchorYaw 锚点朝向角（默认 0/false）；成功返回底层结果，参数非法时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

Timeline:PlayForPlayer(
    playerid,
    1,                          -- timelineId
    false,                      -- reverse 是否倒放
    true,                       -- playToEnd 是否播到结尾
    0,                          -- refKind 参考系
    { x = 0, y = 0, z = 0 },    -- anchorPos 锚点
    0                           -- anchorYaw 锚点朝向
)

Timeline:PauseForPlayer(playerid, 1, true)   -- 暂停；false = 继续
```

**补充参数**：官方仅列出 `uin / timelineId / reverse / playToEnd`；源码签名还支持后三个可选参数 `refKind`（参考系，默认 0）、`anchorPos`（锚点坐标 `{x=,y=,z=}` 或数组，默认原点）、`anchorYaw`（锚点朝向角，默认 0）。

```lua
Timeline:PlayForPlayer(uin, timelineId, false, true, 0, {x=0, y=0, z=0}, 0)
```

> ⚠️ 官方 Wiki 未填写说明文本；`TimelineTriggerActionMgr` 不可用或 `uin`/`timelineId` 缺失时返回 nil。


## PauseForPlayer [​](#pauseforplayer)

`Timeline:PauseForPlayer(uin, timelineId, pause)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家迷你号（UIN）
  - timelineId: [**`string`**](../enums.md#lua_type) Timeline 剧情动画资源ID
  - pause: [**`boolean`**](../enums.md#lua_type) true 暂停 / false 恢复

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否执行成功；TimelineTriggerActionMgr 不可用或 uin/timelineId 缺失时返回 false

- 该方法的其他说明：
  暂停或恢复指定玩家的剧情动画播放。经 `TimelineTriggerActionMgr:ActionPauseTimelineForPlayer` 下发：pause 为 true 暂停、false 恢复；执行成功返回 true，参数非法时返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 暂停或恢复指定玩家的剧情动画播放
    local result = Timeline:PauseForPlayer(0, "timelineId", true)
    print(result)
```

**说明**：`Pause` / `Resume` 是对本方法的封装——`Pause(uin, timelineId)` 等价于 `pause=true`，`Resume(uin, timelineId)` 等价于 `pause=false`。

```lua
Timeline:PauseForPlayer(uin, timelineId, true)   -- 暂停
Timeline:PauseForPlayer(uin, timelineId, false)  -- 恢复
```

> ⚠️ 官方 Wiki 未单独收录本方法；须在主机（`TimelineTriggerActionMgr` 可用）且 `uin`、`timelineId` 均有效时才会执行，否则返回 false。


## Pause [​](#pause)

`Timeline:Pause(uin, timelineId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家UIN
  - timelineId: [**`string`**](../enums.md#lua_type) Timeline 资源id

- 返回值及类型：
  - code: [**`boolean`**](../enums.md#lua_type) 成功(true)

- 该方法的其他说明：
  暂停指定玩家正在播放的剧情动画。等价于 `PauseForPlayer(uin, timelineId, true)`；执行成功返回 true，参数非法时返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local code = Timeline:Pause(uin, timelineId)
```


## Resume [​](#resume)

`Timeline:Resume(uin, timelineId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家UIN
  - timelineId: [**`string`**](../enums.md#lua_type) Timeline 资源id

- 返回值及类型：
  - code: [**`boolean`**](../enums.md#lua_type) 成功(true)

- 该方法的其他说明：
  恢复指定玩家已暂停的剧情动画播放。等价于 `PauseForPlayer(uin, timelineId, false)`；执行成功返回 true，参数非法时返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local code = Timeline:Resume(uin, timelineId)
```


## SkipForPlayer [​](#skipforplayer)

`Timeline:SkipForPlayer(uin)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家UIN

- 返回值及类型：
  - code: [**`boolean`**](../enums.md#lua_type) 成功(true)

- 该方法的其他说明：
  为指定玩家跳过当前剧情动画（直接播放到结尾）。经 `TimelineTriggerActionMgr:ActionSkipTimelineForPlayer` 下发，成功返回 true，参数非法时返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local code = Timeline:SkipForPlayer(uin)
```
