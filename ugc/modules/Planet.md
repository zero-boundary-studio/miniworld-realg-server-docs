# Planet 星球接口

> **realG 环境调用方式**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。
> 在 realG 中，请把调用前缀 `Planet:` 替换为 `ServiceEnv.Planet:`（推荐，带框架包装与限频/日志）；也可用未包装的 `Service.Planet:`。
> 方法签名末尾的参数列表、返回值、说明与示例均保持官方 UGC 环境写法，参数语义不变。

---


> 本页方法**签名以 3.0 引擎源码 `services/Planet.lua` 为准**；**说明优先采用官方 Wiki**，官方未收录的接口由源码推断生成。
> **调用前缀**：`Planet` （即源码中的 `local Planet = {}` 类）。
> 说明来源约定：标注「（来源：官方 Wiki）」的为官方文档原文；标注「由源码推断」的为基于引擎源码的推断，请以游戏内实际表现为准。

本模块用于**创建/复用“星球”（独立子世界）、预加载并保持区块加载、把玩家传送进星球**，并登记/释放所有被保持加载的区块。

- 返回约定：创建 / 传送类方法返回 `状态码, mapId`，**成功状态码为 1**，失败为负值；区块操作类方法返回布尔。
- 环境限制：需 `IsPlanetRuntimeSupported()` 为 true；创建与传送**仅主机有效**（非主机返回 -2）；同局最多创建 **16** 个星球；**同一 `prefabId` 复用同一 `mapId`**。

### 状态码

创建 / 预载 / 传送类方法返回的数字状态码：**成功为 1，失败为负值**。完整取值表见
[枚举参考 · `PlanetStatus`](../enums.md#service-planetstatus)（共 11 项）。

### 典型调用流程

```lua
-- 1) 先确认支持（且为房主）
if not Planet:IsPlanetRuntimeSupported() then return end

-- 2) 创建（或复用已有同预制体星球），保持出生区块 60 秒
local status, mapId = Planet:CreatePlanet(prefabId, {x=0, y=50, z=0}, 60)
if status ~= 1 then return status end

-- 3) 把玩家传进星球（pos 的 y 必填；uin 支持数值或数组）
Planet:TeleportToPlanet(uin, prefabId, {x=0, y=50, z=0})

-- 4) 玩家离开后释放；整局结束可一键全清
Planet:ReleaseKeptChunk(mapId, {x=0, z=0})
-- Planet:ReleaseAllKeptChunks()
```

### 注意事项（读码推断，请以游戏内表现为准）

- `ttlSec` 会被钳制到 **5~3600 秒**；非数值或 ≤0 视为非法（-11）；不传表示**永久保持**。
- 区块登记以 `(x, z)` 为键（**不区分 y**）：同一 (x,z) 重复登记仅递增内部 token。
- 区块一旦先“永久登记”，之后再补 ttl 续期也不会自动释放（永久登记优先）。
- 传送坐标 `pos.y` 必填；区块保持 / 登记的 `pos.y` 可省略（默认 0）。
- `CreatePlanet` 的 `pos` 可省略（只建世界不保持区块）；`PreloadPlanet` 的 `pos` 必填（同步预载）。

本类共提取 **11** 个公开方法（其中 **0** 个有官方 Wiki 说明）。

> API 可用性（DevApiCfg）：可调用 **4** ｜ 🔒 仅 services **0** ｜ 🚫 未登记 **7**。
> 调用限制（DevApiCfg）：🔐 白名单 **0** ｜ ⏱ 限频 **0** ｜ 🔁 同步参数/重发 **0**（逐条写在每个接口的「调用限制」里）。
> 标记说明：**无标记** = 登记于 `devServices`，组件脚本可直接调用；🔒 = 仅在 `services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）；🚫 = `services` / `devServices` 均未登记；🔐 = 带 `[DevApiRType.WhiteList]` 白名单限制（需命中白名单才可调用）；⏱ = 带 `TimeLimit` / `Uin_TimeLimit` 限频。标记可叠加，如 `🔒🔐`、`🔐⏱`。

## 方法列表

| 方法 | 简介 |
| --- | --- |
| [GetOrCreatePlanetWorld](#getorcreateplanetworld) 🚫 | 💡 获取或创建指定预制体ID对应的星球世界（按 prefabId） |
| [IsPlanetRuntimeSupported](#isplanetruntimesupported) 🚫 | 💡 检测当前运行环境是否支持星球玩法 |
| [RegisterKeptChunk](#registerkeptchunk) 🚫 | 💡 登记指定星球区块保持加载 |
| [CreatePlanet](#createplanet) | 💡 创建指定预制体ID对应的星球世界，并在目标坐标保持区块加载 |
| [ReleaseAllKeptChunks](#releaseallkeptchunks) 🚫 | 💡 释放当前所有已登记保持加载的星球区块 |
| [ReleaseKeptChunk](#releasekeptchunk) 🚫 | 💡 释放指定星球地图上已登记保持加载的区块 |
| [ReleasePreloadedPlanet](#releasepreloadedplanet) | 💡 释放指定星球坐标处预加载（保持加载）的区块，取消其持续加载 |
| [TeleportToPlanet](#teleporttoplanet) | 💡 把指定玩家传送到预制体ID对应的星球世界 |
| [KeepChunkLoaded](#keepchunkloaded) 🚫 | 💡 保持指定星球地图的区块持续加载 |
| [PreloadChunk](#preloadchunk) 🚫 | 💡 预加载指定星球世界中某地图坐标处的区块并保持其加载 |
| [PreloadPlanet](#preloadplanet) | 💡 预加载一个星球：获取/创建预制体星球世界并同步预加载目标坐标区块 |

## 详细接口

## GetOrCreatePlanetWorld [​](#getorcreateplanetworld)

`Planet:GetOrCreatePlanetWorld(prefabId)`

- **API 信息**：🚫 未注入全局服务（`DevApiCfg.services` / `devServices` 均未登记）

- 参数及类型：
  - prefabId: [**`number/string`**](../enums.md#lua_type) 预制体ID（数字配置ID或资源ID字符串）

- 返回值及类型：
  - result: [**`table`**](../enums.md#lua_type) 星球世界对象；同时返回 mapId 与状态码，失败返回 nil

- 返回表字段：

  返回星球世界对象，并附带 `mapId` 与状态码（失败返回 `nil`）：

  ```lua
  local world, mapId, code = Planet:GetOrCreatePlanetWorld(1001)
  if code == 1 then print(mapId) end
  ```

- 该方法的其他说明：
  获取或创建指定预制体ID对应的星球世界（按 prefabId）。首次创建时返回世界对象、地图ID与状态码；非主机或环境不支持时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取或创建指定预制体ID对应的星球世界（按 prefabId）
    local result = Planet:GetOrCreatePlanetWorld(0)
    print(result)
```

**说明**

按 `prefabId` 获取或创建星球世界。同一 prefabId 复用同一 mapId；返回世界对象、mapId 与状态码，非主机或环境不支持时返回 nil。

> ⚠️ 被引擎禁用（DevApiCfg.dismethods），仅供研究参考。


## IsPlanetRuntimeSupported [​](#isplanetruntimesupported)

`Planet:IsPlanetRuntimeSupported()`

- **API 信息**：🚫 未注入全局服务（`DevApiCfg.services` / `devServices` 均未登记）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否支持星球玩法

- 该方法的其他说明：
  检测当前运行环境是否支持星球玩法。支持返回 true，否则返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 检测当前运行环境是否支持星球玩法
    Planet:IsPlanetRuntimeSupported()
```

**说明**

检测当前运行环境是否支持星球玩法（内部转调 `PlanetMgr:IsPlanetRuntimeSupported`）。支持返回 true，否则返回 false。

> ⚠️ 被引擎禁用（DevApiCfg.dismethods）。


## RegisterKeptChunk [​](#registerkeptchunk)

`Planet:RegisterKeptChunk(mapId, blockPos, ttlSec)`

- **API 信息**：🚫 未注入全局服务（`DevApiCfg.services` / `devServices` 均未登记）

- 参数及类型：
  - mapId: [**`number`**](../enums.md#lua_type) 地图ID
  - blockPos: [**`table`**](../enums.md#lua_type) 坐标/对象
  - ttlSec: [**`number`**](../enums.md#lua_type) 保持加载秒数（5~3600，越界自动钳制；不传永久保持）

- 参数结构说明：

  **`blockPos`**

  `blockPos` 为区块坐标（`y` 可省略，默认 0）：

  ```lua
  Planet:RegisterKeptChunk(0, { x = 0, y = 0, z = 0 }, 60)
  ```

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否登记成功（无法调度延迟时返回 false）

- 该方法的其他说明：
  登记指定星球区块保持加载。ttlSec 为存活秒数，到期自动释放；不传则永久保持。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 登记指定星球区块保持加载
    local result = Planet:RegisterKeptChunk(0, { x = 0, y = 0, z = 0 }, 60)
    print(result)
```

**说明**

登记指定星球区块保持加载。`ttlSec` 为存活秒数，到期自动释放；不传表示永久保持（永久登记后补 ttl 也不会被自动释放）。

> ⚠️ 被引擎禁用（DevApiCfg.dismethods）。


## CreatePlanet [​](#createplanet)

`Planet:CreatePlanet(prefabId, pos, ttlSec)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - prefabId: [**`number/string`**](../enums.md#lua_type) 预制体ID（数字配置ID或资源ID字符串）
  - pos: [**`table`**](../enums.md#lua_type) 目标区块坐标 {x=,y=,z=}（可省略；省略则只建世界不保持区块）
  - ttlSec: [**`number`**](../enums.md#lua_type) 区块保持加载秒数（5~3600，越界自动钳制；不传表示永久保持）

- 参数结构说明：

  **`pos`**

  `pos` 为**区块坐标**（整数格坐标），可省略：

  | 键 | 类型 | 说明 |
  | --- | --- | --- |
  | `x` / `y` / `z` | number | 目标区块坐标；`y` 可省略（默认 0） |

  - 省略 `pos`：只创建星球世界，不保持任何区块加载；
  - 给出 `pos`：创建后保持该区块加载（时长由 `ttlSec` 控制）。

  ```lua
  local code, mapId = Planet:CreatePlanet(1001, { x = 0, y = 50, z = 0 }, 60)
  ```

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 状态码（1 成功、负值为失败码）；成功时另返回 mapId（星球地图ID）；取值见[枚举参考 · `PlanetStatus`](../enums.md#service-planetstatus)（共 11 项）

- 该方法的其他说明：
  创建指定预制体ID对应的星球世界，并在目标坐标保持区块加载。返回状态码与地图ID，ttlSec 可选；同一 prefabId 复用同一 mapId，仅主机有效。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
-- 返回 状态码, mapId；成功状态码为 1
local code, mapId = Planet:CreatePlanet(
    1001,                        -- prefabId 星球预制体
    { x = 0, y = 50, z = 0 },    -- pos 可省略（省略则只建世界）
    60                           -- ttlSec 区块保持秒数
)

if code == 1 then
    print("星球创建成功，mapId =", mapId)
end
```

**说明**

创建（或复用）指定 `prefabId` 对应的星球世界，并在目标坐标保持区块加载。返回 `状态码, mapId`：1 为成功、负值为失败码。

**参数说明**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `prefabId` | number/string | 预制体ID（数字配置ID或资源ID字符串） |
| `pos` | table | 目标区块坐标 `{x=,y=,z=}`（可省略；省略则只建世界不保持区块） |
| `ttlSec` | number | 区块保持加载秒数（5~3600，越界自动钳制；不传表示永久保持） |

```lua
local status, mapId = Planet:CreatePlanet(prefabId, {x=0, y=50, z=0}, 60)
```

> ⚠️ 仅主机有效（非主机返回 -2）；需 `IsPlanetRuntimeSupported()`；同一局最多创建 16 个星球，同一 prefabId 复用同一 mapId。


## ReleaseAllKeptChunks [​](#releaseallkeptchunks)

`Planet:ReleaseAllKeptChunks()`

- **API 信息**：🚫 未注入全局服务（`DevApiCfg.services` / `devServices` 均未登记）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) 无返回值

- 该方法的其他说明：
  释放当前所有已登记保持加载的星球区块。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 释放当前所有已登记保持加载的星球区块
    Planet:ReleaseAllKeptChunks()
```

**说明**

释放当前所有已登记保持加载的星球区块（通常在整局结束时调用）。

> ⚠️ 被引擎禁用（DevApiCfg.dismethods）。


## ReleaseKeptChunk [​](#releasekeptchunk)

`Planet:ReleaseKeptChunk(mapId, blockPosOrKey, token)`

- **API 信息**：🚫 未注入全局服务（`DevApiCfg.services` / `devServices` 均未登记）

- 参数及类型：
  - mapId: [**`number`**](../enums.md#lua_type) 地图ID
  - blockPosOrKey: [**`string/table`**](../enums.md#lua_type) 
  - token: [**`any`**](../enums.md#lua_type) 

- 参数结构说明：

  **`blockPosOrKey`**

  `blockPosOrKey` 可为区块坐标表，或登记时返回的字符串 key：

  ```lua
  Planet:ReleaseKeptChunk(0, { x = 0, y = 0, z = 0 }, 1)
  ```

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否释放成功

- 该方法的其他说明：
  释放指定星球地图上已登记保持加载的区块。blockPosOrKey 可为区块坐标或内部键，token 为登记凭据（可空）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 释放指定星球地图上已登记保持加载的区块
    local result = Planet:ReleaseKeptChunk(0, { x = 0, y = 0, z = 0 }, 1)
    print(result)
```

**说明**

释放指定星球地图上已登记保持加载的区块。`blockPosOrKey` 可为区块坐标表或内部键字符串，`token` 为登记凭据（可空）。

> ⚠️ 被引擎禁用（DevApiCfg.dismethods）。


## ReleasePreloadedPlanet [​](#releasepreloadedplanet)

`Planet:ReleasePreloadedPlanet(mapId, pos)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - mapId: [**`number`**](../enums.md#lua_type) 地图ID
  - pos: [**`table`**](../enums.md#lua_type) 表/数据结构

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否释放成功（坐标/地图非法或未登记返回 false）

- 该方法的其他说明：
  释放指定星球坐标处预加载（保持加载）的区块，取消其持续加载。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 释放指定星球坐标处预加载（保持加载）的区块，取消其持续加载
    local result = Planet:ReleasePreloadedPlanet(0, { x = 0, y = 50, z = 0 })
    print(result)
```

**说明**

释放指定星球坐标处已登记的保持加载区块（取消其持续加载）。

```lua
Planet:ReleasePreloadedPlanet(mapId, {x=0, y=0, z=0})
```

> ⚠️ 未登记于 DevApiCfg；`mapId`/`pos` 非法返回 false。


## TeleportToPlanet [​](#teleporttoplanet)

`Planet:TeleportToPlanet(uin, prefabId, pos)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - uin: [**`number/table`**](../enums.md#lua_type) 目标玩家 Uin 或 Uin 数组
  - prefabId: [**`number/string`**](../enums.md#lua_type) 预制体ID（数字配置ID或资源ID字符串）
  - pos: [**`table`**](../enums.md#lua_type) 星球内目标坐标 {x=,y=,z=}（y 必填；可空表示仅传送入星球）

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 状态码（1 成功、负值为失败码）；成功时另返回 mapId（星球地图ID）；取值见[枚举参考 · `PlanetStatus`](../enums.md#service-planetstatus)（共 11 项）

- 该方法的其他说明：
  把指定玩家传送到预制体ID对应的星球世界。pos 为星球内目标坐标（y 必填），可空表示仅传送入该星球；uin 支持数值或数组。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local code, mapId = Planet:TeleportToPlanet(
    Player:GetHostUin(),
    1001,
    { x = 0, y = 50, z = 0 }     -- y 必填
)

print("传送状态码:", code, "目标世界:", mapId)
```

**说明**

把指定玩家传送到指定 `prefabId` 的星球世界。`uin` 支持单个数值或 Uin 数组；`pos` 为星球内目标坐标（`y` 必填），可空表示仅传送入该星球。

```lua
Planet:TeleportToPlanet(Player:GetHostUin(), prefabId, {x=0, y=50, z=0})
```

> ⚠️ 仅主机有效（非主机返回 -2）；存在未被传走的玩家时返回 -7。


## KeepChunkLoaded [​](#keepchunkloaded)

`Planet:KeepChunkLoaded(mapId, blockPos, keepLoaded)`

- **API 信息**：🚫 未注入全局服务（`DevApiCfg.services` / `devServices` 均未登记）

- 参数及类型：
  - mapId: [**`number`**](../enums.md#lua_type) 地图ID
  - blockPos: [**`table`**](../enums.md#lua_type) 坐标/对象
  - keepLoaded: [**`boolean`**](../enums.md#lua_type) true/缺省=保持加载；false=取消保持

- 参数结构说明：

  **`blockPos`**

  `blockPos` 为区块坐标（`y` 可省略，默认 0）；`keepLoaded` 为 `true` 表示保持、`false` 表示取消：

  ```lua
  Planet:KeepChunkLoaded(0, { x = 0, y = 0, z = 0 }, true)
  ```

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  保持指定星球地图的区块持续加载。keepLoaded 传 false 时取消保持。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local mapId = 0
local blockPos = { x = 0, y = 0, z = 0 }

Planet:KeepChunkLoaded(mapId, blockPos, true)    -- 开始保持区块加载
-- 用完取消保持
Planet:KeepChunkLoaded(mapId, blockPos, false)
```

**说明**

保持指定星球地图的区块持续加载（内部调用 `Service.World:SetChunkRectAlwaysLoaded`）。`keepLoaded` 传 false 时取消保持。

> ⚠️ 被引擎禁用（DevApiCfg.dismethods）。


## PreloadChunk [​](#preloadchunk)

`Planet:PreloadChunk(world, mapId, blockPos)`

- **API 信息**：🚫 未注入全局服务（`DevApiCfg.services` / `devServices` 均未登记）

- 参数及类型：
  - world: [**`table`**](../enums.md#lua_type) 
  - mapId: [**`number`**](../enums.md#lua_type) 地图ID
  - blockPos: [**`table`**](../enums.md#lua_type) 坐标/对象

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否预加载成功

- 该方法的其他说明：
  预加载指定星球世界中某地图坐标处的区块并保持其加载。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 预加载指定星球世界中某地图坐标处的区块并保持其加载
    local result = Planet:PreloadChunk(world, 0, { x = 0, y = 0, z = 0 })
    print(result)
```

**说明**

预加载指定星球世界中某地图坐标处的区块并保持其加载（先保持加载，再 `world:syncLoadChunk`）。

> ⚠️ 被引擎禁用（DevApiCfg.dismethods）。


## PreloadPlanet [​](#preloadplanet)

`Planet:PreloadPlanet(prefabId, pos, ttlSec)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - prefabId: [**`number/string`**](../enums.md#lua_type) 预制体ID（数字配置ID或资源ID字符串）
  - pos: [**`table`**](../enums.md#lua_type) 目标区块坐标 {x=,y=,z=}（必填）
  - ttlSec: [**`number`**](../enums.md#lua_type) 区块保持加载秒数（5~3600，不传永久保持）

- 参数结构说明：

  **`pos`**

  `pos` 为区块坐标且**必填**（同步预载需要明确目标区块）：

  ```lua
  local code, mapId = Planet:PreloadPlanet(1001, { x = 0, y = 50, z = 0 }, 60)
  ```

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 状态码（1 成功、负值为失败码）；成功时另返回 mapId（星球地图ID）；取值见[枚举参考 · `PlanetStatus`](../enums.md#service-planetstatus)（共 11 项）

- 该方法的其他说明：
  预加载一个星球：获取/创建预制体星球世界并同步预加载目标坐标区块。返回状态码与地图ID，ttlSec 可选。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 预加载一个星球：获取/创建预制体星球世界并同步预加载目标坐标区块
    local result = Planet:PreloadPlanet(0, {x=0, y=50, z=0}, 60)
    print(result)
```

**说明**

预加载一个星球：获取/创建预制体星球世界并同步预加载目标坐标区块（保持加载）。返回 `状态码, mapId`。

**参数说明**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `prefabId` | number/string | 预制体ID |
| `pos` | table | 目标区块坐标 `{x=,y=,z=}`（必填） |
| `ttlSec` | number | 保持加载秒数（5~3600，不传永久保持） |

```lua
local status, mapId = Planet:PreloadPlanet(prefabId, {x=0, y=50, z=0}, 60)
```

> ⚠️ 仅主机有效；`pos` 必填，预载失败返回 -5。
