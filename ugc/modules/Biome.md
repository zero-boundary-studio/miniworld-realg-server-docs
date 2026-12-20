# Biome 生物群系接口

> **realG 环境调用方式**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。
> 在 realG 中，请把调用前缀 `Biome:` 替换为 `ServiceEnv.Biome:`（推荐，带框架包装与限频/日志）；也可用未包装的 `Service.Biome:`。
> 方法签名末尾的参数列表、返回值、说明与示例均保持官方 UGC 环境写法，参数语义不变。

---


> 本页方法**签名以 3.0 引擎源码 `services/Biome.lua` 为准**；**说明优先采用官方 Wiki**，官方未收录的接口由源码推断生成。
> **调用前缀**：`Biome` （即源码中的 `local Biome = {}` 类）。
> 说明来源约定：标注「（来源：官方 Wiki）」的为官方文档原文；标注「由源码推断」的为基于引擎源码的推断，请以游戏内实际表现为准。

本类共提取 **3** 个公开方法（其中 **0** 个有官方 Wiki 说明）。

> API 可用性（DevApiCfg）：可调用 **0** ｜ 🔒 仅 services **3** ｜ 🚫 未登记 **0**。
> 调用限制（DevApiCfg）：🔐 白名单 **0** ｜ ⏱ 限频 **0** ｜ 🔁 同步参数/重发 **0**（逐条写在每个接口的「调用限制」里）。
> 标记说明：**无标记** = 登记于 `devServices`，组件脚本可直接调用；🔒 = 仅在 `services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）；🚫 = `services` / `devServices` 均未登记；🔐 = 带 `[DevApiRType.WhiteList]` 白名单限制（需命中白名单才可调用）；⏱ = 带 `TimeLimit` / `Uin_TimeLimit` 限频。标记可叠加，如 `🔒🔐`、`🔐⏱`。

## 方法列表

| 方法 | 简介 |
| --- | --- |
| [GetBiomeId](#getbiomeid) 🔒 | 💡 获取指定世界坐标处的生物群系ID |
| [FindNearCity](#findnearcity) 🔒 | 💡 查找指定玩家附近的邻近城市 |
| [GenCityPrecious](#gencityprecious) 🔒 | 💡 为指定玩家生成城市宝藏 |

## 详细接口

## GetBiomeId [​](#getbiomeid)

`Biome:GetBiomeId(x, z, worldId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量
  - worldId: [**`number`**](../enums.md#lua_type) 星球/世界ID（不传时取当前世界）

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 生物群系ID；WorldMgr/世界无效或世界不支持时返回 -1

- 该方法的其他说明：
  获取指定世界坐标处的生物群系ID。WorldMgr 或世界无效、或世界不支持 getBiomeId 时返回 -1。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local x, z = 0, 0
local biomeId = Biome:GetBiomeId(x, z, 0)

print("坐标(" .. x .. "," .. z .. ") 的生物群系:", biomeId)
```

**说明**

获取指定世界坐标处的生物群系ID（经 `WorldMgr:getWorld(worldId):getBiomeId(x, z)`）。

```lua
local biomeId = Biome:GetBiomeId(x, z, worldId)
```

> ⚠️ 未登记于 DevApiCfg；`WorldMgr`/世界无效或世界不支持 `getBiomeId` 时返回 -1。


## FindNearCity [​](#findnearcity)

`Biome:FindNearCity(uin, range)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - range: [**`number`**](../enums.md#lua_type) 查找范围（以玩家坐标为基准的半径）

- 返回值及类型：
  - result: [**`any`**](../enums.md#lua_type) 邻近城市信息（由 cityMgr:findNearCity 返回）；玩家/世界/城市管理器无效时返回 false

- 该方法的其他说明：
  查找指定玩家附近的邻近城市。以玩家当前坐标为基准经城市管理器 findNearCity 查询；玩家或世界无效时返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

local city = Biome:FindNearCity(playerid, 50)

if city then
    print("找到附近城市")
end
```

**说明**

查找指定玩家附近的邻近城市：取玩家所在世界与城市管理器，以玩家当前坐标为基准调用 `cityMgr:findNearCity(uin, pos, range)`。

```lua
local city = Biome:FindNearCity(Player:GetHostUin(), 100)
```

> ⚠️ 未登记于 DevApiCfg；玩家/世界/城市管理器无效时返回 false。


## GenCityPrecious [​](#gencityprecious)

`Biome:GenCityPrecious(uin)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否成功生成并下发城市宝藏

- 该方法的其他说明：
  为指定玩家生成城市宝藏。生成成功后向该玩家下发宝藏坐标（本机房主直接打开宝图界面，其余经 SandboxLuaMsg 下发）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 为指定玩家生成城市宝藏
    local result = Biome:GenCityPrecious(Player:GetHostUin())
    print(result)
```

**说明**

为指定玩家生成城市宝藏。生成成功后向该玩家下发宝藏坐标：本机房主直接打开宝图界面（`TreasureMainMap`），其余玩家经 `SandboxLuaMsg` 下发；坐标为负时本机提示失败。

```lua
local ok = Biome:GenCityPrecious(Player:GetHostUin())
```

> ⚠️ 未登记于 DevApiCfg；玩家/世界/城市管理器无效时返回 false。
