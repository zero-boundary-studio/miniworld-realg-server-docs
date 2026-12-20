# GameVM.Team — 队伍

> realG 访问路径：`GameVM.Team`；源码：`luascript/ugc/logic/api/team.lua`。

队伍创建、成员、胜负与队伍属性。

- 官方 UGC 模块：`ServiceEnv.Team` → [`ugc/modules/Team.md`](../../ugc/modules/Team.md)

## 调用方式

```lua
local Team = GameVM.Team
-- 之后用 Team:方法名(参数) 调用
```

- 方法名以 lowCamelCase 为主（个别历史方法为 PascalCase），与 UGC 上层的 PascalCase 命名不同。
- `GameVM` 在触发/逻辑 VM 初始化后可用；若为 `nil`，说明当前运行环境尚未初始化触发器 VM。
- 也可用 `require("luascript.ugc.logic.api.<file>").new()` 创建独立实例，但一般直接使用 `GameVM.<Module>` 单例。

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`addTeamDieTimes`](#addteamdietimes) | `teamid` | 增加队伍总死亡数 |
| [`addTeamScore`](#addteamscore) | `teamid, score` | 增加队伍分数 |
| [`changePlayerTeam`](#changeplayerteam) | `playerid, teamid, resetAttr` | 改变玩家队伍 |
| [`getNumTeam`](#getnumteam) | `—` | 获取队伍数量 |
| [`getTeamCreatures`](#getteamcreatures) | `teamid` | 获取指定队伍生物 |
| [`getTeamDieTimes`](#getteamdietimes) | `teamid` | 获取队伍总死亡数 |
| [`getTeamPlayerNum`](#getteamplayernum) | `teamid, alive` | 获取指定队伍玩家 |
| [`getTeamPlayers`](#getteamplayers) | `teamid, alive` | 获取指定队伍玩家 |
| [`getTeamResults`](#getteamresults) | `teamid` | 获取当前队伍胜负 |
| [`getTeamScore`](#getteamscore) | `teamid` | 获取组队分数 |
| [`randomTeamPlayer`](#randomteamplayer) | `teamid, alive` | 随机一名玩家 |
| [`setTeamDieTimes`](#setteamdietimes) | `teamid, times` | 设置队伍总死亡数 |
| [`setTeamPlayersResults`](#setteamplayersresults) | `teamid, result` | 设置队伍PlayersResults |
| [`setTeamResults`](#setteamresults) | `teamid, result` | 设置队伍胜负 |
| [`setTeamScore`](#setteamscore) | `teamid, score` | 设置组队分数 |

## 方法详情

### `addTeamDieTimes`

`GameVM.Team:addTeamDieTimes(teamid)`

- **参数**：
  - `teamid`: `number` — 队伍ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：增加队伍总死亡数。*（来源：GameVMConfig 底层 SS 接口定义（`team.addTeamDieTimes`））*
- **实现**：源码中调用 `self.Mini.team.addTeamDieTimes`。
- **对应 UGC 接口**：`ServiceEnv.Team:AddTeamDieTimes` —— 见 [`Team`](../../ugc/modules/Team.md#addteamdietimes)。

- **示例**：

```lua
GameVM.Team:addTeamDieTimes(0)
```

### `addTeamScore`

`GameVM.Team:addTeamScore(teamid, score)`

- **参数**：
  - `teamid`: `number` — 队伍ID
  - `score`: `number` — 要累加的分数值（可为负）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：增加队伍分数。*（来源：GameVMConfig 底层 SS 接口定义（`team.addTeamScore`））*
- **实现**：源码中调用 `self.Mini.team.addTeamScore`。
- **对应 UGC 接口**：`ServiceEnv.Team:AddTeamScore` —— 见 [`Team`](../../ugc/modules/Team.md#addteamscore)。

- **示例**：

```lua
GameVM.Team:addTeamScore(0, 0)
```

### `changePlayerTeam`

`GameVM.Team:changePlayerTeam(playerid, teamid, resetAttr)`

- **参数**：
  - `playerid`: `number` — 对象id(迷你号/实体id)
  - `teamid`: `number` — 目标队伍ID（999 为特殊值，由引擎解释）
  - `resetAttr`: `boolean` — 是否重置玩家属性（源码默认 true）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：改变玩家队伍。*（来源：GameVMConfig 底层 SS 接口定义（`team.changePlayerTeam`））*
- **实现**：源码中调用 `self.Mini.team.changePlayerTeam`。
- **对应 UGC 接口**：`ServiceEnv.Team:ChangePlayerTeam` —— 见 [`Team`](../../ugc/modules/Team.md#changeplayerteam)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Team:changePlayerTeam(hostUin, 0, 0)
```

### `getNumTeam`

`GameVM.Team:getNumTeam()`

- **参数**：无
- **返回值**：`ErrorCode.OK, num:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取队伍数量。*（来源：GameVMConfig 底层 SS 接口定义（`team.getNumTeam`））*
- **实现**：源码中调用 `self.Mini.team.getNumTeam`。
- **对应 UGC 接口**：`ServiceEnv.Team:GetNumTeam` —— 见 [`Team`](../../ugc/modules/Team.md#getnumteam)。

- **示例**：

```lua
local ret, num = GameVM.Team:getNumTeam()
print(ret, num)
```

### `getTeamCreatures`

`GameVM.Team:getTeamCreatures(teamid)`

- **参数**：
  - `teamid`: `number` — 队伍ID
- **返回值**：`ErrorCode.OK, array:table:objid数组`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取指定队伍生物。*（来源：GameVMConfig 底层 SS 接口定义（`team.getTeamCreatures`））*
- **实现**：源码中调用 `self.Mini.team.getTeamCreatures`。
- **对应 UGC 接口**：`ServiceEnv.Team:GetTeamCreatures` —— 见 [`Team`](../../ugc/modules/Team.md#getteamcreatures)。

- **示例**：

```lua
local ret, array = GameVM.Team:getTeamCreatures(0)
print(ret, array)
```

### `getTeamDieTimes`

`GameVM.Team:getTeamDieTimes(teamid)`

- **参数**：
  - `teamid`: `number` — 队伍ID
- **返回值**：`ErrorCode.OK, times:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取队伍总死亡数。*（来源：GameVMConfig 底层 SS 接口定义（`team.getTeamDieTimes`））*
- **实现**：源码中调用 `self.Mini.team.getTeamDieTimes`。
- **对应 UGC 接口**：`ServiceEnv.Team:GetTeamDieTimes` —— 见 [`Team`](../../ugc/modules/Team.md#getteamdietimes)。

- **示例**：

```lua
local ret, times = GameVM.Team:getTeamDieTimes(0)
print(ret, times)
```

### `getTeamPlayerNum`

`GameVM.Team:getTeamPlayerNum(teamid, alive)`

- **参数**：
  - `teamid`: `number` — 队伍ID
  - `alive`: `boolean` — 是否仅统计存活玩家
- **返回值**：`ErrorCode.OK, num:number:队伍玩家数量`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取指定队伍玩家。*（来源：GameVMConfig 底层 SS 接口定义（`team.getTeamPlayerNum`））*
- **实现**：源码中调用 `self.Mini.team.getTeamPlayerNum`。
- **对应 UGC 接口**：`ServiceEnv.Team:GetTeamPlayerNum` —— 见 [`Team`](../../ugc/modules/Team.md#getteamplayernum)。

- **示例**：

```lua
local ret, num = GameVM.Team:getTeamPlayerNum(0, 0)
print(ret, num)
```

### `getTeamPlayers`

`GameVM.Team:getTeamPlayers(teamid, alive)`

- **参数**：
  - `teamid`: `number` — 队伍ID
  - `alive`: `boolean` — 是否仅统计存活玩家
- **返回值**：`ErrorCode.OK, num:number:队伍玩家数量, array:table:成员uin数组`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取指定队伍玩家。*（来源：GameVMConfig 底层 SS 接口定义（`team.getTeamPlayers`））*
- **实现**：源码中调用 `self.Mini.team.getTeamPlayers`。
- **对应 UGC 接口**：`ServiceEnv.Team:GetTeamPlayers` —— 见 [`Team`](../../ugc/modules/Team.md#getteamplayers)。

- **示例**：

```lua
local ret, num, array = GameVM.Team:getTeamPlayers(0, 0)
print(ret, num, array)
```

### `getTeamResults`

`GameVM.Team:getTeamResults(teamid)`

- **参数**：
  - `teamid`: `number` — 队伍ID
- **返回值**：`ErrorCode.OK, teamresult:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取当前队伍胜负。*（来源：GameVMConfig 底层 SS 接口定义（`team.getTeamResults`））*
- **实现**：源码中调用 `self.Mini.team.getTeamResults`。
- **对应 UGC 接口**：`ServiceEnv.Team:GetTeamResults` —— 见 [`Team`](../../ugc/modules/Team.md#getteamresults)。

- **示例**：

```lua
local ret, teamresult = GameVM.Team:getTeamResults(0)
print(ret, teamresult)
```

### `getTeamScore`

`GameVM.Team:getTeamScore(teamid)`

- **参数**：
  - `teamid`: `number` — 队伍ID
- **返回值**：`ErrorCode.OK, score:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取组队分数。*（来源：GameVMConfig 底层 SS 接口定义（`team.getTeamScore`））*
- **实现**：源码中调用 `self.Mini.team.getTeamScore`。
- **对应 UGC 接口**：`ServiceEnv.Team:GetTeamScore` —— 见 [`Team`](../../ugc/modules/Team.md#getteamscore)。

- **示例**：

```lua
local ret, score = GameVM.Team:getTeamScore(0)
print(ret, score)
```

### `randomTeamPlayer`

`GameVM.Team:randomTeamPlayer(teamid, alive)`

- **参数**：
  - `teamid`: `number` — 队伍ID
  - `alive`: `boolean` — 是否仅在存活玩家中随机
- **返回值**：`ErrorCode.OK, uin:number:随机出玩家的uin`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：随机一名玩家。*（来源：GameVMConfig 底层 SS 接口定义（`team.randomTeamPlayer`））*
- **实现**：源码中调用 `self.Mini.team.randomTeamPlayer`。
- **对应 UGC 接口**：`ServiceEnv.Team:RandomTeamPlayer` —— 见 [`Team`](../../ugc/modules/Team.md#randomteamplayer)。

- **示例**：

```lua
local ret, uin = GameVM.Team:randomTeamPlayer(0, 0)
print(ret, uin)
```

### `setTeamDieTimes`

`GameVM.Team:setTeamDieTimes(teamid, times)`

- **参数**：
  - `teamid`: `number` — 队伍ID
  - `times`: `number` — 要设置的阵亡次数
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置队伍总死亡数。*（来源：GameVMConfig 底层 SS 接口定义（`team.setTeamDieTimes`））*
- **实现**：源码中调用 `self.Mini.team.setTeamDieTimes`。
- **对应 UGC 接口**：`ServiceEnv.Team:SetTeamDieTimes` —— 见 [`Team`](../../ugc/modules/Team.md#setteamdietimes)。

- **示例**：

```lua
GameVM.Team:setTeamDieTimes(0, 0)
```

### `setTeamPlayersResults`

`GameVM.Team:setTeamPlayersResults(teamid, result)`

- **参数**：
  - `teamid`: `number` — 队伍 ID
  - `result`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`ErrorCode.FAILED`
- **说明**：设置队伍PlayersResults。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.Team:setTeamPlayersResults(0, 0)
```

### `setTeamResults`

`GameVM.Team:setTeamResults(teamid, result)`

- **参数**：
  - `teamid`: `number` — 队伍ID
  - `result`: `number/string/table` — 队伍结算结果值（任意类型，缺省按 0 处理）；取值见[枚举参考 · `TeamResults`](../../ugc/enums.md#cmpenv-teamresults)（共 4 项，如 `TeamResults.Win`）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置队伍胜负。*（来源：GameVMConfig 底层 SS 接口定义（`team.setTeamResults`））*
- **实现**：源码中调用 `self.Mini.team.setTeamResults`。
- **对应 UGC 接口**：`ServiceEnv.Team:SetTeamResults` —— 见 [`Team`](../../ugc/modules/Team.md#setteamresults)。

- **示例**：

```lua
GameVM.Team:setTeamResults(0, 0)
```

### `setTeamScore`

`GameVM.Team:setTeamScore(teamid, score)`

- **参数**：
  - `teamid`: `number` — 队伍ID
  - `score`: `number` — 要设置的队伍分数值
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置组队分数。*（来源：GameVMConfig 底层 SS 接口定义（`team.setTeamScore`））*
- **实现**：源码中调用 `self.Mini.team.setTeamScore`。
- **对应 UGC 接口**：`ServiceEnv.Team:SetTeamScore` —— 见 [`Team`](../../ugc/modules/Team.md#setteamscore)。

- **示例**：

```lua
GameVM.Team:setTeamScore(0, 0)
```

