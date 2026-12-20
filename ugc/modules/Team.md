# Team 队伍管理接口

> **realG 环境调用方式**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。
> 在 realG 中，请把调用前缀 `Team:` 替换为 `ServiceEnv.Team:`（推荐，带框架包装与限频/日志）；也可用未包装的 `Service.Team:`。
> 方法签名末尾的参数列表、返回值、说明与示例均保持官方 UGC 环境写法，参数语义不变。

---


> 本页方法**签名以 3.0 引擎源码 `services/Team.lua` 为准**；**说明优先采用官方 Wiki**，官方未收录的接口由源码推断生成。
> **调用前缀**：`Team` （即源码中的 `local Team = {}` 类）。
> 说明来源约定：标注「（来源：官方 Wiki）」的为官方文档原文；标注「由源码推断」的为基于引擎源码的推断，请以游戏内实际表现为准。

本类共提取 **17** 个公开方法（其中 **0** 个有官方 Wiki 说明）。

> API 可用性（DevApiCfg）：可调用 **0** ｜ 🔒 仅 services **17** ｜ 🚫 未登记 **0**。
> 调用限制（DevApiCfg）：🔐 白名单 **0** ｜ ⏱ 限频 **0** ｜ 🔁 同步参数/重发 **0**（逐条写在每个接口的「调用限制」里）。
> 标记说明：**无标记** = 登记于 `devServices`，组件脚本可直接调用；🔒 = 仅在 `services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）；🚫 = `services` / `devServices` 均未登记；🔐 = 带 `[DevApiRType.WhiteList]` 白名单限制（需命中白名单才可调用）；⏱ = 带 `TimeLimit` / `Uin_TimeLimit` 限频。标记可叠加，如 `🔒🔐`、`🔐⏱`。

## 方法列表

| 方法 | 简介 |
| --- | --- |
| [GetNumTeam](#getnumteam) 🔒 | 💡 获取当前对局的队伍总数 |
| [GetRelativeActor](#getrelativeactor) 🔒 | 💡 搜索与指定玩家存在相对关系的角色对象ID |
| [GetTeamCreatures](#getteamcreatures) 🔒 | 💡 获取指定队伍内生物(怪物)的对象ID数组 |
| [GetTeamDieTimes](#getteamdietimes) 🔒 | 💡 获取指定队伍的阵亡次数 |
| [SetTeamDieTimes](#setteamdietimes) 🔒 | 💡 设置指定队伍的阵亡次数 |
| [GetTeamMobs](#getteammobs) 🔒 | 💡 通过触发器全局数据管理器搜索指定队伍内的怪物对象ID |
| [GetTeamPlayerNum](#getteamplayernum) 🔒 | 💡 获取指定队伍内的玩家人数 |
| [GetTeamPlayers](#getteamplayers) 🔒 | 💡 获取指定队伍内的玩家列表 |
| [GetTeamResults](#getteamresults) 🔒 | 💡 获取指定队伍的结算结果 |
| [SetTeamResults](#setteamresults) 🔒 | 💡 设置指定队伍的结算结果 |
| [GetTeamScore](#getteamscore) 🔒 | 💡 获取指定队伍的当前分数 |
| [SetTeamScore](#setteamscore) 🔒 | 💡 设置指定队伍的分数 |
| [AddTeamDieTimes](#addteamdietimes) 🔒 | 💡 为指定队伍的阵亡次数累加 1 |
| [AddTeamScore](#addteamscore) 🔒 | 💡 为指定队伍累加分数（在原有分数基础上增加 score） |
| [InitTriggerGlobalData](#inittriggerglobaldata) 🔒 | 💡 初始化触发器全局数据管理器 |
| [ChangePlayerTeam](#changeplayerteam) 🔒 | 💡 将指定玩家切换到目标队伍（teamid=999 为特殊值，由引擎解释，如移出队伍） |
| [RandomTeamPlayer](#randomteamplayer) 🔒 | 💡 从指定队伍中随机取一名玩家的迷你号(Uin) |

## 详细接口

## GetNumTeam [​](#getnumteam)

`Team:GetNumTeam()`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 当前对局中的队伍总数；ClientCurGame 不可用时返回 nil

- 该方法的其他说明：
  获取当前对局的队伍总数。内部调用 `ClientCurGame:getNumTeam`，环境不支持时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取当前对局的队伍总数
    Team:GetNumTeam()
```


## GetRelativeActor [​](#getrelativeactor)

`Team:GetRelativeActor(uin, relativing, actortype)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - relativing: [**`number`**](../enums.md#lua_type) 相对关系类型ID（引擎内部关系枚举）；取值见[枚举参考 · `RelativeCampType`](../enums.md#cmpenv-relativecamptype)（共 4 项，如 `RelativeCampType.Friendly`）
  - actortype: [**`number`**](../enums.md#lua_type) 对象类型（ObjType：Player/Mob/Role）；取值见[枚举参考 · `ObjType`](../enums.md#todev-objtype)（共 20 项，如 `ObjType.StatusEffect`）

- 返回值及类型：
  - result: [**`number/table`**](../enums.md#lua_type) 依次返回 数量、对象ID(objid)数组（多返回值）；参数类型不符或类型非法时无返回

- 返回表字段：

  返回两个值：数量 + 对象 ID 数组（按 `relativing` 决定同队/异队）：

  ```lua
  local num, objids = Team:GetRelativeActor(Player:GetHostUin(), true, 1)
  ```

- 该方法的其他说明：
  搜索与指定玩家存在相对关系的角色对象ID。`relativing` 表示相对关系，`actortype` 用 ObjType(Player/Mob/Role) 指定筛选类型；返回 数量 与 对象ID数组（多返回值），参数类型不符或类型非法时无返回。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 搜索与指定玩家存在相对关系的角色对象ID
    local result = Team:GetRelativeActor(Player:GetHostUin(), 0, 0)
    print(result)
```

**参数 `relativing` 与 `actortype`**

- `relativing`：相对关系的数值标识（引擎内部关系枚举），描述目标与 `uin` 的关系。
- `actortype`：需为 `ObjType` 枚举值（Player=玩家 / Mob=怪物 / Role=角色）；源码仅接受这三类映射，其余类型直接返回空。

依赖 `InitTriggerGlobalData` 已就绪的 `GlobalDataMgr`。返回 **数量 + 对象ID(objid)数组**（多返回值）。

```lua
local num, actors = Team:GetRelativeActor(uin, relativing, ObjType.Player)
```

> ⚠️ 三个参数均须为 `number`，否则无返回值。


## GetTeamCreatures [​](#getteamcreatures)

`Team:GetTeamCreatures(teamid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - teamid: [**`number`**](../enums.md#lua_type) 队伍ID

- 返回值及类型：
  - result: [**`table`**](../enums.md#lua_type) 队伍内生物的对象ID(objid)数组；队伍无生物或世界管理器不可用时返回 nil

- 返回表字段：

  返回队伍内生物的对象 ID 数组（无生物返回 `nil`）：

  ```lua
  local objids = Team:GetTeamCreatures(1)
  ```

- 该方法的其他说明：
  获取指定队伍内生物(怪物)的对象ID数组。内部通过世界角色管理器 `getTeamAllMobs` / `getTeamMobByIndex` 遍历；队伍无生物或世界管理器不可用返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定队伍内生物(怪物)的对象ID数组
    local result = Team:GetTeamCreatures(1)
    print(result)
```


## GetTeamDieTimes [​](#getteamdietimes)

`Team:GetTeamDieTimes(teamid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - teamid: [**`number`**](../enums.md#lua_type) 队伍ID

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 返回获取到的队伍阵亡次数（类型：number）

- 该方法的其他说明：
  获取指定队伍的阵亡次数。teamid 越界或 GameMakerMgr 不可用返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定队伍的阵亡次数
    local result = Team:GetTeamDieTimes(1)
    print(result)
```


## SetTeamDieTimes [​](#setteamdietimes)

`Team:SetTeamDieTimes(teamid, times)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - teamid: [**`number`**](../enums.md#lua_type) 队伍ID
  - times: [**`number`**](../enums.md#lua_type) 要设置的阵亡次数

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置指定队伍的阵亡次数。成功 true；teamid 越界、times 非数值或 GameMakerMgr 不可用返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置指定队伍的阵亡次数
    local result = Team:SetTeamDieTimes(1, 0)
    print(result)
```


## GetTeamMobs [​](#getteammobs)

`Team:GetTeamMobs(teamid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - teamid: [**`number`**](../enums.md#lua_type) 队伍ID

- 返回值及类型：
  - result: [**`number/table`**](../enums.md#lua_type) 依次返回 怪物数量、怪物对象ID(objid)数组（多返回值）；teamid 非 number 时无返回

- 返回表字段：

  返回两个值：怪物数量 + 怪物对象 ID 数组：

  ```lua
  local num, objids = Team:GetTeamMobs(1)
  ```

- 该方法的其他说明：
  通过触发器全局数据管理器搜索指定队伍内的怪物对象ID。返回 怪物数量 与 对象ID(objid)数组（多返回值）；teamid 非 number 时无返回。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 通过触发器全局数据管理器搜索指定队伍内的怪物对象ID
    local result = Team:GetTeamMobs(1)
    print(result)
```

**与 `GetTeamCreatures` 的区别**

- `GetTeamMobs`：经触发器全局数据管理器（`SearchInTeamActors`）搜索，返回 **怪物数量 + objid 数组**（多返回值）。
- `GetTeamCreatures`：经世界角色管理器（`getTeamAllMobs` / `getTeamMobByIndex`）遍历，仅返回 **objid 列表**（table），无生物时返回 nil。

两者仅数据来源不同，可按运行环境择一使用。

> ⚠️ `GetTeamMobs` 依赖 `InitTriggerGlobalData`；`teamid` 非 `number` 时函数直接结束、无返回值。


## GetTeamPlayerNum [​](#getteamplayernum)

`Team:GetTeamPlayerNum(teamid, alive)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - teamid: [**`number`**](../enums.md#lua_type) 队伍ID
  - alive: [**`boolean`**](../enums.md#lua_type) 是否仅统计存活玩家

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 队伍内玩家人数（alive=true 时仅统计存活玩家）；teamid 越界或环境不支持返回 nil

- 该方法的其他说明：
  获取指定队伍内的玩家人数。内部调用 `ClientCurGame:requireArrayOfPlayers`，`alive` 为 true 时仅统计存活玩家；teamid 越界或环境不支持返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定队伍内的玩家人数
    local result = Team:GetTeamPlayerNum(1, true)
    print(result)
```


## GetTeamPlayers [​](#getteamplayers)

`Team:GetTeamPlayers(teamid, alive)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - teamid: [**`number`**](../enums.md#lua_type) 队伍ID
  - alive: [**`boolean`**](../enums.md#lua_type) 是否仅统计存活玩家

- 返回值及类型：
  - result: [**`number/table`**](../enums.md#lua_type) 依次返回 玩家数量、玩家迷你号(Uin)数组（多返回值）；teamid 越界或环境不支持返回 nil

- 返回表字段：

  返回两个值：玩家数量 + 玩家 Uin 数组（队伍越界返回 `nil`）：

  ```lua
  local num, uins = Team:GetTeamPlayers(1, true)
  for _, uin in ipairs(uins or {}) do print(uin) end
  ```

- 该方法的其他说明：
  获取指定队伍内的玩家列表。内部遍历 `requireArrayOfPlayers` / `getIthPlayerInArray`，返回 玩家数量 与 玩家迷你号(Uin)数组（多返回值）；`alive` 为 true 时仅取存活玩家，teamid 越界或环境不支持返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local teamid = 1
local num, uins = Team:GetTeamPlayers(teamid, true)   -- alive = true 只取存活玩家

print("队伍人数:", num)

if uins then
    for _, uin in ipairs(uins) do
        print(uin)
    end
end
```

**多返回值**

返回 **玩家数量 + 玩家迷你号(Uin)数组**：

```lua
local num, uins = Team:GetTeamPlayers(0, true)  -- alive=true 仅统计存活玩家
for i = 1, num do
    print(uins[i])  -- 玩家迷你号
end
```

> ⚠️ `teamid` 越界（< 0 或 ≥ MAX_GAME_TEAMS）或环境不支持时返回 nil。


## GetTeamResults [​](#getteamresults)

`Team:GetTeamResults(teamid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - teamid: [**`number`**](../enums.md#lua_type) 队伍ID

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 返回获取到的队伍结果（类型：number）；取值见[枚举参考 · `TeamResults`](../enums.md#cmpenv-teamresults)（共 4 项，如 `TeamResults.Win`）

- 该方法的其他说明：
  获取指定队伍的结算结果。teamid 越界或环境不支持返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定队伍的结算结果
    local result = Team:GetTeamResults(1)
    print(result)
```


## SetTeamResults [​](#setteamresults)

`Team:SetTeamResults(teamid, result)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - teamid: [**`number`**](../enums.md#lua_type) 队伍ID
  - result: [**`number/string/table`**](../enums.md#lua_type) 队伍结算结果值（任意类型，缺省按 0 处理）；取值见[枚举参考 · `TeamResults`](../enums.md#cmpenv-teamresults)（共 4 项，如 `TeamResults.Win`）

- 参数结构说明：

  **`result`**

  `result` 为队伍结果数据（数组），写入后按队伍维度保存：

  ```lua
  Team:SetTeamResults(1, { 100, 200 })
  ```

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置指定队伍的结算结果。通过 `ScriptSupportTask:sendTaskToPlayer` 上报 TEAM_RESULTS 消息，result 缺省按 0 处理；成功 true，teamid 越界或上报失败 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
Team:SetTeamResults(1, { 100 })   -- 队伍1 的结果数据
```


## GetTeamScore [​](#getteamscore)

`Team:GetTeamScore(teamid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - teamid: [**`number`**](../enums.md#lua_type) 队伍ID

- 返回值及类型：
  - result: [**`nil/number`**](../enums.md#lua_type) 返回获取到的队伍分数（类型：nil/number）

- 该方法的其他说明：
  获取指定队伍的当前分数。teamid 越界或环境不支持返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定队伍的当前分数
    local result = Team:GetTeamScore(1)
    print(result)
```


## SetTeamScore [​](#setteamscore)

`Team:SetTeamScore(teamid, score)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - teamid: [**`number`**](../enums.md#lua_type) 队伍ID
  - score: [**`number`**](../enums.md#lua_type) 要设置的队伍分数值

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置指定队伍的分数。成功返回 true；teamid 越界、score 非数值或环境不支持返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置指定队伍的分数
    local result = Team:SetTeamScore(1, 0)
    print(result)
```


## AddTeamDieTimes [​](#addteamdietimes)

`Team:AddTeamDieTimes(teamid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - teamid: [**`number`**](../enums.md#lua_type) 队伍ID

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  为指定队伍的阵亡次数累加 1。成功 true；teamid 越界或 GameMakerMgr 不可用返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 为指定队伍的阵亡次数累加 1
    local result = Team:AddTeamDieTimes(1)
    print(result)
```


## AddTeamScore [​](#addteamscore)

`Team:AddTeamScore(teamid, score)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - teamid: [**`number`**](../enums.md#lua_type) 队伍ID
  - score: [**`number`**](../enums.md#lua_type) 要累加的分数值（可为负）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  为指定队伍累加分数（在原有分数基础上增加 score）。成功 true；teamid 越界、score 非数值或 GameMakerMgr 不可用返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 为指定队伍累加分数（在原有分数基础上增加 score）
    local result = Team:AddTeamScore(1, 0)
    print(result)
```


## InitTriggerGlobalData [​](#inittriggerglobaldata)

`Team:InitTriggerGlobalData()`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) （无返回值）

- 该方法的其他说明：
  初始化触发器全局数据管理器。从 `TriggerScriptMgr` 单例取出 `GlobalDataMgr` 并缓存到服务内部，供 GetTeamMobs / GetRelativeActor 等接口搜索角色使用。无返回值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 初始化触发器全局数据管理器
    Team:InitTriggerGlobalData()
```

**关于 `triggerglobaldata`**

该方法从 `TriggerScriptMgr` 单例取出 `GlobalDataMgr` 并缓存到服务内部的 `self.triggerglobaldata`，供 `GetTeamMobs`、`GetRelativeActor` 等接口搜索队伍/相对角色使用。**无返回值**。属服务内部依赖，上述接口会在调用前自动执行；也可手动调用以确保管理器就绪。

```lua
Team:InitTriggerGlobalData()
```


## ChangePlayerTeam [​](#changeplayerteam)

`Team:ChangePlayerTeam(playerid, teamid, resetAttr)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - teamid: [**`number`**](../enums.md#lua_type) 目标队伍ID（999 为特殊值，由引擎解释）
  - resetAttr: [**`boolean`**](../enums.md#lua_type) 是否重置玩家属性（源码默认 true）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  将指定玩家切换到目标队伍（teamid=999 为特殊值，由引擎解释，如移出队伍）。resetAttr 控制是否重置玩家属性（默认 true）；成功 true，失败 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 将指定玩家切换到目标队伍（teamid=999 为特殊值，由引擎解释，如移出队伍）
    local result = Team:ChangePlayerTeam(Player:GetHostUin(), 0, true)
    print(result)
```

**参数语义**

- `teamid`：目标队伍ID；`999` 为特殊值（由引擎解释，通常表示移出队伍/无队伍）。
- `resetAttr`：是否重置玩家属性，**源码默认 `true`**（传入 nil 时按 true 处理）。

需要客户端对局（`ClientCurGame:changePlayerTeam`）支持，且 `playerid > 0`。

```lua
local ok = Team:ChangePlayerTeam(playerid, 1, true)
```


## RandomTeamPlayer [​](#randomteamplayer)

`Team:RandomTeamPlayer(teamid, alive)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - teamid: [**`number`**](../enums.md#lua_type) 队伍ID
  - alive: [**`boolean`**](../enums.md#lua_type) 是否仅在存活玩家中随机

- 返回值及类型：
  - result: [**`nil/number`**](../enums.md#lua_type) 返回随机队伍玩家（类型：nil/number）

- 该方法的其他说明：
  从指定队伍中随机取一名玩家的迷你号(Uin)。`alive` 为 true 时仅在存活玩家中随机；队伍无玩家或环境不支持返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 从指定队伍中随机取一名玩家的迷你号(Uin)
    local result = Team:RandomTeamPlayer(1, true)
    print(result)
```
