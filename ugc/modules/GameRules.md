# GameRule 游戏规则接口

> **realG 环境调用方式**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。
> 在 realG 中，请把调用前缀 `GameRule:` 替换为 `ServiceEnv.GameRule:`（推荐，带框架包装与限频/日志）；也可用未包装的 `Service.GameRule:`。
> 方法签名末尾的参数列表、返回值、说明与示例均保持官方 UGC 环境写法，参数语义不变。

---


> 本页方法**签名以 3.0 引擎源码 `services/GameRules.lua` 为准**；**说明优先采用官方 Wiki**，官方未收录的接口由源码推断生成。
> **调用前缀**：`GameRule` （即源码中的 `local GameRules = {}` 类）。
> 说明来源约定：标注「（来源：官方 Wiki）」的为官方文档原文；标注「由源码推断」的为基于引擎源码的推断，请以游戏内实际表现为准。

本类共提取 **19** 个公开方法（其中 **0** 个有官方 Wiki 说明）。

> API 可用性（DevApiCfg）：可调用 **0** ｜ 🔒 仅 services **19** ｜ 🚫 未登记 **0**。
> 调用限制（DevApiCfg）：🔐 白名单 **0** ｜ ⏱ 限频 **0** ｜ 🔁 同步参数/重发 **0**（逐条写在每个接口的「调用限制」里）。
> 标记说明：**无标记** = 登记于 `devServices`，组件脚本可直接调用；🔒 = 仅在 `services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）；🚫 = `services` / `devServices` 均未登记；🔐 = 带 `[DevApiRType.WhiteList]` 白名单限制（需命中白名单才可调用）；⏱ = 带 `TimeLimit` / `Uin_TimeLimit` 限频。标记可叠加，如 `🔒🔐`、`🔐⏱`。

## 方法列表

| 方法 | 简介 |
| --- | --- |
| [GetAllowMidwayJoin](#getallowmidwayjoin) 🔒 | 💡 获取是否允许中途加入 |
| [SetAllowMidwayJoin](#setallowmidwayjoin) 🔒 | 💡 设置是否允许中途加入 |
| [GetCountDown](#getcountdown) 🔒 | 💡 获取倒计时 |
| [SetCountDown](#setcountdown) 🔒 | 💡 设置倒计时 |
| [IsDevBuild](#isdevbuild) 🔒 | 💡 判定当前是否为开发版本 |
| [GetDisplayScore](#getdisplayscore) 🔒 | 💡 获取是否显示分数 |
| [SetDisplayScore](#setdisplayscore) 🔒 | 💡 设置是否显示分数 |
| [GetGameRuleValue](#getgamerulevalue) 🔒 | 💡 获取指定游戏规则的值 |
| [SetGameRuleValue](#setgamerulevalue) 🔒 | 💡 设置指定游戏规则的值 |
| [GetKillNotify](#getkillnotify) 🔒 | 💡 获取是否开启击杀提示 |
| [SetKillNotify](#setkillnotify) 🔒 | 💡 设置是否开启击杀提示 |
| [GetLifeNum](#getlifenum) 🔒 | 💡 获取对局命数 |
| [SetLifeNum](#setlifenum) 🔒 | 💡 设置对局命数 |
| [GetMobGen](#getmobgen) 🔒 | 💡 获取是否开启怪物生成 |
| [SetMobGen](#setmobgen) 🔒 | 💡 设置是否开启怪物生成 |
| [SetPlayerAttrState](#setplayerattrstate) 🔒 | 💡 设置玩家属性状态 |
| [SetPlayerGamePermits](#setplayergamepermits) 🔒 | 💡 设置玩家的游戏权限 |
| [SetReviveCostBtnIcon](#setrevivecostbtnicon) 🔒 | 💡 设置复活消耗按钮的图标 |
| [RefreshLevelModeUI](#refreshlevelmodeui) 🔒 | 💡 刷新关卡/等级模式的界面显示 |

## 详细接口

## GetAllowMidwayJoin [​](#getallowmidwayjoin)

`GameRule:GetAllowMidwayJoin()`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 是否允许中途加入的规则值（0/1）；取不到返回 0

- 该方法的其他说明：
  获取是否允许中途加入。内部调用 `GetGameRuleValue(GMRULE_ALLOW_MIDWAYJOIN)` 读取 `GMRULE_ALLOW_MIDWAYJOIN` 规则值，返回该开关状态。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取是否允许中途加入
    GameRule:GetAllowMidwayJoin()
```


## SetAllowMidwayJoin [​](#setallowmidwayjoin)

`GameRule:SetAllowMidwayJoin(set)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - set: [**`boolean`**](../enums.md#lua_type) 是否允许中途加入

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否设置成功（ruleId 非法或 WorldMgr 不支持时返回 false）

- 该方法的其他说明：
  设置是否允许中途加入。内部调用 `SetGameRuleValue(GMRULE_ALLOW_MIDWAYJOIN, set)` 写入 `GMRULE_ALLOW_MIDWAYJOIN` 规则，返回写入是否成功。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置是否允许中途加入
    local result = GameRule:SetAllowMidwayJoin(true)
    print(result)
```


## GetCountDown [​](#getcountdown)

`GameRule:GetCountDown()`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 倒计时规则值（秒）；取不到返回 0

- 该方法的其他说明：
  获取倒计时。内部调用 `GetGameRuleValue(GMRULE_COUNTDOWN)` 读取 `GMRULE_COUNTDOWN` 规则值，返回倒计时（秒）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取倒计时
    GameRule:GetCountDown()
```


## SetCountDown [​](#setcountdown)

`GameRule:SetCountDown(val)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - val: [**`number`**](../enums.md#lua_type) 倒计时秒数

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否设置成功（ruleId 非法或 WorldMgr 不支持时返回 false）

- 该方法的其他说明：
  设置倒计时。内部调用 `SetGameRuleValue(GMRULE_COUNTDOWN, val)` 写入 `GMRULE_COUNTDOWN` 规则（倒计时秒数），返回写入是否成功。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置倒计时
    local result = GameRule:SetCountDown(0)
    print(result)
```


## IsDevBuild [​](#isdevbuild)

`GameRule:IsDevBuild()`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回布尔值（true/false）表示判定结果

- 该方法的其他说明：
  判定当前是否为开发版本。当 `GetClientInfo():getApiId()` 等于 999 时返回 true；否则返回 `PlatformUtility:isDevBuild()` 的结果。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 判定当前是否为开发版本
    GameRule:IsDevBuild()
```


## GetDisplayScore [​](#getdisplayscore)

`GameRule:GetDisplayScore()`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 是否显示分数的规则值（0/1）；取不到返回 0

- 该方法的其他说明：
  获取是否显示分数。内部调用 `GetGameRuleValue(GMRULE_DISPLAY_SCORE)` 读取 `GMRULE_DISPLAY_SCORE` 规则值（是否显示分数）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取是否显示分数
    GameRule:GetDisplayScore()
```


## SetDisplayScore [​](#setdisplayscore)

`GameRule:SetDisplayScore(set)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - set: [**`boolean`**](../enums.md#lua_type) 是否显示分数

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否设置成功（ruleId 非法或 WorldMgr 不支持时返回 false）

- 该方法的其他说明：
  设置是否显示分数。内部调用 `SetGameRuleValue(GMRULE_DISPLAY_SCORE, set)` 写入 `GMRULE_DISPLAY_SCORE` 规则，返回写入是否成功。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置是否显示分数
    local result = GameRule:SetDisplayScore(true)
    print(result)
```


## GetGameRuleValue [​](#getgamerulevalue)

`GameRule:GetGameRuleValue(ruleId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - ruleId: [**`number`**](../enums.md#lua_type) 数值；取值见[枚举参考 · `GAMEMAKER_RULE`](../enums.md#worldenum-gamemakerrule)（共 47 项，如 `GAMEMAKER_RULE.GMRULE_CURTIME`）

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 返回获取到的游戏规则数值（类型：number）

- 该方法的其他说明：
  获取指定游戏规则的值。ruleId 须为数字（否则返回 0）；内部调用 `WorldMgr:getGameRuleValue(ruleId, 0)`，取不到返回 0。ruleId 对应枚举 `GAMEMAKER_RULE`。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定游戏规则的值
    local result = GameRule:GetGameRuleValue(GAMEMAKER_RULE.GMRULE_CURTIME)
    print(result)
```

**关于 `ruleId`**

`ruleId` 对应枚举 [`GAMEMAKER_RULE`](../enums.md#worldenum-gamemakerrule)，须为数字（否则返回 `0`）；取值失败同样返回 `0`。

```lua
local v = GameRule:GetGameRuleValue(GMRULE_LIFE_NUM)
print(v)
```

> ⚠️ 内部接口；`Get/SetAllowMidwayJoin`、`Get/SetKillNotify`、`Get/SetMobGen`、`Get/SetDisplayScore`、`Get/SetLifeNum`、`Get/SetCountDown` 均是对本方法的封装（分别传入对应的 `GMRULE_*` 规则ID）。


## SetGameRuleValue [​](#setgamerulevalue)

`GameRule:SetGameRuleValue(ruleId, val)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - ruleId: [**`number`**](../enums.md#lua_type) 数值；取值见[枚举参考 · `GAMEMAKER_RULE`](../enums.md#worldenum-gamemakerrule)（共 47 项，如 `GAMEMAKER_RULE.GMRULE_CURTIME`）
  - val: [**`number/boolean/string`**](../enums.md#lua_type) 规则值（依 ruleId 对应规则的类型而定）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置指定游戏规则的值。ruleId 须为数字（否则返回 false）；内部调用 `WorldMgr:setGameRuleValue(ruleId, val)` 写入，成功返回 true。ruleId 对应枚举 `GAMEMAKER_RULE`。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置指定游戏规则的值
    local result = GameRule:SetGameRuleValue(GAMEMAKER_RULE.GMRULE_CURTIME, 0)
    print(result)
```

**关于 `ruleId`**

`ruleId` 对应枚举 [`GAMEMAKER_RULE`](../enums.md#worldenum-gamemakerrule)，须为数字（否则返回 `false`）；写入成功返回 `true`。

```lua
local ok = GameRule:SetGameRuleValue(GMRULE_LIFE_NUM, 3)
print(ok)
```


## GetKillNotify [​](#getkillnotify)

`GameRule:GetKillNotify()`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 是否开启击杀提示的规则值（0/1）；取不到返回 0

- 该方法的其他说明：
  获取是否开启击杀提示。内部调用 `GetGameRuleValue(GMRULE_KILLNOTIFY)` 读取 `GMRULE_KILLNOTIFY` 规则值（是否开启击杀提示）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取是否开启击杀提示
    GameRule:GetKillNotify()
```


## SetKillNotify [​](#setkillnotify)

`GameRule:SetKillNotify(set)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - set: [**`boolean`**](../enums.md#lua_type) 是否开启击杀提示

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) （无返回值）

- 该方法的其他说明：
  设置是否开启击杀提示。内部调用 `SetGameRuleValue(GMRULE_KILLNOTIFY, set)` 写入 `GMRULE_KILLNOTIFY` 规则。无返回值（结果不向上透传）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置是否开启击杀提示
    GameRule:SetKillNotify(true)
```


## GetLifeNum [​](#getlifenum)

`GameRule:GetLifeNum()`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 对局命数（可复活次数）规则值；取不到返回 0

- 该方法的其他说明：
  获取对局命数。内部调用 `GetGameRuleValue(GMRULE_LIFE_NUM)` 读取 `GMRULE_LIFE_NUM` 规则值，返回玩家可复活次数（命数）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取对局命数
    GameRule:GetLifeNum()
```


## SetLifeNum [​](#setlifenum)

`GameRule:SetLifeNum(lifenum)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - lifenum: [**`number`**](../enums.md#lua_type) 对局命数（可复活次数）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否设置成功（ruleId 非法或 WorldMgr 不支持时返回 false）

- 该方法的其他说明：
  设置对局命数。内部调用 `SetGameRuleValue(GMRULE_LIFE_NUM, lifenum)` 写入 `GMRULE_LIFE_NUM` 规则（玩家可复活次数），返回写入是否成功。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置对局命数
    local result = GameRule:SetLifeNum(0)
    print(result)
```


## GetMobGen [​](#getmobgen)

`GameRule:GetMobGen()`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 是否开启怪物生成的规则值（0/1）；取不到返回 0

- 该方法的其他说明：
  获取是否开启怪物生成。内部调用 `GetGameRuleValue(GMRULE_MOBGEN)` 读取 `GMRULE_MOBGEN` 规则值（是否允许怪物生成）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取是否开启怪物生成
    GameRule:GetMobGen()
```


## SetMobGen [​](#setmobgen)

`GameRule:SetMobGen(set)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - set: [**`boolean`**](../enums.md#lua_type) 是否开启怪物生成

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否设置成功（ruleId 非法或 WorldMgr 不支持时返回 false）

- 该方法的其他说明：
  设置是否开启怪物生成。内部调用 `SetGameRuleValue(GMRULE_MOBGEN, set)` 写入 `GMRULE_MOBGEN` 规则，返回写入是否成功。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置是否开启怪物生成
    local result = GameRule:SetMobGen(true)
    print(result)
```


## SetPlayerAttrState [​](#setplayerattrstate)

`GameRule:SetPlayerAttrState(option, value)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - option: [**`number`**](../enums.md#lua_type) 数值/枚举
  - value: [**`any`**](../enums.md#lua_type) 值

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) （无返回值）

- 该方法的其他说明：
  设置玩家属性状态。经 `WorldMgr:getGameMakerManager()` 取得规则管理器，存在时调用其 `setPlayerAttrState(option, value)`。无返回值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
-- option 为规则项，value 为开关值
local ok = GameRule:SetPlayerAttrState(1, false)
print("设置规则:", ok)
```


## SetPlayerGamePermits [​](#setplayergamepermits)

`GameRule:SetPlayerGamePermits(uin, mode, val)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - mode: [**`number`**](../enums.md#lua_type) 模式
  - val: [**`any`**](../enums.md#lua_type) 值

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) （无返回值）

- 该方法的其他说明：
  设置玩家的游戏权限。调用 `PermitsCallModuleScript("setPlayerGamePermits", uin, 2, mode, val)` 通过权限模块设置玩家 uin 的游戏权限。无返回值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()
local ok = GameRule:SetPlayerGamePermits(playerid, 1, true)
print("设置权限:", ok)
```


## SetReviveCostBtnIcon [​](#setrevivecostbtnicon)

`GameRule:SetReviveCostBtnIcon(url)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - url: [**`string`**](../enums.md#lua_type) 链接地址

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置复活消耗按钮的图标。在 `DeathFrameManager` 实例存在时调用其 `SetReviveCostBtnIcon(url)` 设置复活按钮图标，成功返回 true，否则 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置复活消耗按钮的图标
    local result = GameRule:SetReviveCostBtnIcon("textures/ui/icon.png")
    print(result)
```


## RefreshLevelModeUI [​](#refreshlevelmodeui)

`GameRule:RefreshLevelModeUI()`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) （无返回值）

- 该方法的其他说明：
  刷新关卡/等级模式的界面显示。服务器（租赁服务器）模式直接返回；否则在 `WorldMgr` 与 `MainInterfaceHelp` 实例都存在时，按 `WorldMgr:canOpenLevelMode()` 的结果调用 `ShowLevelExpBar(true/false)` 显示或隐藏等级经验条。无返回值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 刷新关卡/等级模式的界面显示
    GameRule:RefreshLevelModeUI()
```
