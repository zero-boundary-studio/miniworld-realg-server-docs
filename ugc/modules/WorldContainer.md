# WorldContainer 世界容器接口

> **realG 环境调用方式**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。
> 在 realG 中，请把调用前缀 `WorldContainer:` 替换为 `ServiceEnv.WorldContainer:`（推荐，带框架包装与限频/日志）；也可用未包装的 `Service.WorldContainer:`。
> 方法签名末尾的参数列表、返回值、说明与示例均保持官方 UGC 环境写法，参数语义不变。

---


> 本页方法**签名以 3.0 引擎源码 `services/WorldContainer.lua` 为准**；**说明优先采用官方 Wiki**，官方未收录的接口由源码推断生成。
> **调用前缀**：`WorldContainer` （即源码中的 `local WorldContainer = {}` 类）。
> 说明来源约定：标注「（来源：官方 Wiki）」的为官方文档原文；标注「由源码推断」的为基于引擎源码的推断，请以游戏内实际表现为准。

本类共提取 **27** 个公开方法（其中 **16** 个有官方 Wiki 说明）。

> API 可用性（DevApiCfg）：可调用 **16** ｜ 🔒 仅 services **11** ｜ 🚫 未登记 **0**。
> 调用限制（DevApiCfg）：🔐 白名单 **0** ｜ ⏱ 限频 **0** ｜ 🔁 同步参数/重发 **0**（逐条写在每个接口的「调用限制」里）。
> 标记说明：**无标记** = 登记于 `devServices`，组件脚本可直接调用；🔒 = 仅在 `services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）；🚫 = `services` / `devServices` 均未登记；🔐 = 带 `[DevApiRType.WhiteList]` 白名单限制（需命中白名单才可调用）；⏱ = 带 `TimeLimit` / `Uin_TimeLimit` 限频。标记可叠加，如 `🔒🔐`、`🔐⏱`。

## 方法列表

| 方法 | 简介 |
| --- | --- |
| [GetAllStorageItemInstanceIds](#getallstorageiteminstanceids) | 📘 枚举储物箱内所有带实例ID的格子，收集实例ID列表（仅含通过接口创建的实例道具） |
| [CheckFurnace](#checkfurnace) 🔒 | 💡 检测熔炉 |
| [GetFurnaceHeatPercent](#getfurnaceheatpercent) 🔒 | 💡 获取熔炉热度百分比 |
| [GetFurnaceMeltPercent](#getfurnacemeltpercent) 🔒 | 💡 获取熔炉熔炼百分比 |
| [GetGridAttr](#getgridattr) | 📘 获取格子属性 |
| [SetGridAttr](#setgridattr) 🔒 | 💡 设置格子属性 |
| [CheckStorage](#checkstorage) | 📘 检测指定坐标是否为储物箱或 MOD 容器；是则返回方块资源ID或配置ID |
| [CheckStorageEmptyGrid](#checkstorageemptygrid) | 📘 检测储物箱是否还有空位或可叠加存放指定道具 |
| [GetStorageItem](#getstorageitem) | 📘 读取储物箱指定格子的道具ID与数量 |
| [SetStorageItem](#setstorageitem) | 📘 按格子索引直接设置储物箱内道具与数量 |
| [GetStorageItemInstanceId](#getstorageiteminstanceid) | 📘 读取储物箱某格道具的实例ID字符串（仅当格子含实例数据时有效） |
| [SetSummoner](#setsummoner) 🔒 | 💡 设置召唤者 |
| [SetSummonerLevel](#setsummonerlevel) 🔒 | 💡 设置召唤者等级 |
| [AddFurnace](#addfurnace) 🔒 | 💡 添加熔炉 |
| [AddItemToContainer](#additemtocontainer) | 📘 向储物箱添加道具；成功返回本次实际加入数量 |
| [AddStorageBox](#addstoragebox) 🔒 | 💡 添加存储箱 |
| [AddStorageItem](#addstorageitem) | 📘 向储物箱按堆叠规则添加道具，返回实际加入的数量 |
| [AddWorldStorageItems](#addworldstorageitems) | 📘 批量向储物箱添加多组道具（每项含 itemId、itemNum），返回累计成功添 |
| [ClearContainer](#clearcontainer) | 📘 清空指定坐标上通用容器内所有物品 |
| [RemoveContainerItemByID](#removecontaineritembyid) | 📘 移除储物箱中一定数量道具 |
| [RemoveFurnace](#removefurnace) 🔒 | 💡 移除熔炉 |
| [RemoveStorageBox](#removestoragebox) 🔒 | 💡 移除存储箱 |
| [ClearStorageBox](#clearstoragebox) | 📘 清空指定坐标储物箱内所有物品 |
| [RemoveStorageItemByID](#removestorageitembyid) | 📘 从储物箱中按道具类型移除指定数量（num 缺省或极大时表示尽量清空该类型） |
| [RemoveStorageItemByIndex](#removestorageitembyindex) | 📘 从储物箱指定格子移除一定数量道具 |
| [Is2Sizeblock](#is2sizeblock) 🔒 | 💡 判定是否为两格方块 |
| [SwapContainerItem](#swapcontaineritem) | 📘 在玩家背包与指定坐标的储物箱或熔炉之间移动或交换道具 |

## 详细接口

## GetAllStorageItemInstanceIds [​](#getallstorageiteminstanceids)

`WorldContainer:GetAllStorageItemInstanceIds(x, y, z, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标x
  - y: [**`number`**](../enums.md#lua_type) 坐标y
  - z: [**`number`**](../enums.md#lua_type) 坐标z
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID(默认当前主机所在星球)

- 返回值及类型：
  - ret: [**`table / nil`**](../enums.md#lua_type) 实例ID字符串数组（失败返回nil）

- 返回表字段：

  返回容器内道具实例 ID 字符串数组（失败返回 `nil`）：

  ```lua
  local ids = WorldContainer:GetAllStorageItemInstanceIds(0, 50, 0, 0)
  for _, instId in ipairs(ids or {}) do print(instId) end
  ```

- 该方法的其他说明：
  枚举储物箱内所有带实例ID的格子，收集实例ID列表（仅含通过接口创建的实例道具）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local ret = WorldContainer:GetAllStorageItemInstanceIds(x, y, z, worldId)
```


## CheckFurnace [​](#checkfurnace)

`WorldContainer:CheckFurnace(x, y, z)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量

- 返回值及类型：
  - result: [**`boolean/number`**](../enums.md#lua_type) 是否检测到熔炉；检测到返回 true 与熔炉方块ID（第二个返回值），否则 false

- 该方法的其他说明：
  检测熔炉。检测指定坐标是否存在熔炉；是则返回 true 及该熔炉方块ID（第二个返回值），否则返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 检测熔炉
    local result = WorldContainer:CheckFurnace(0, 0, 0)
    print(result)
```

**说明**

检测 `(x, y, z)` 坐标是否存在熔炉。命中时返回 **多返回值**：`true` 与该熔炉的方块ID；未命中返回 `false`。

```lua
local ok, blockid = WorldContainer:CheckFurnace(0, 0, 0)
```

> ⚠️ 未登记于 DevApiCfg；第二个返回值仅在命中时有效。


## GetFurnaceHeatPercent [​](#getfurnaceheatpercent)

`WorldContainer:GetFurnaceHeatPercent(x, y, z, lev)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量
  - lev: [**`number`**](../enums.md#lua_type) 热度/送风档位（缺省 1）

- 返回值及类型：
  - result: [**`number/nil`**](../enums.md#lua_type) 熔炉热度百分比；取不到返回 nil

- 该方法的其他说明：
  获取熔炉热度百分比。lev 为热度/送风档位（缺省 1）；取到返回热度百分比数值，失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取熔炉热度百分比
    local result = WorldContainer:GetFurnaceHeatPercent(0, 0, 0, 1)
    print(result)
```


## GetFurnaceMeltPercent [​](#getfurnacemeltpercent)

`WorldContainer:GetFurnaceMeltPercent(x, y, z)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量

- 返回值及类型：
  - result: [**`number/nil`**](../enums.md#lua_type) 熔炉熔炼百分比；取不到返回 nil

- 该方法的其他说明：
  获取熔炉熔炼百分比。取到返回熔炼进度百分比数值，失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取熔炉熔炼百分比
    local result = WorldContainer:GetFurnaceMeltPercent(0, 0, 0)
    print(result)
```


## GetGridAttr [​](#getgridattr)

`WorldContainer:GetGridAttr(x, y, z, gridid, attr, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标x
  - y: [**`number`**](../enums.md#lua_type) 坐标y
  - z: [**`number`**](../enums.md#lua_type) 坐标z
  - gridid: [**`number`**](../enums.md#lua_type) 格子ID
  - attr: [**`number`**](../enums.md#lua_type) 属性枚举(GridAttr)；取值见[枚举参考 · `GridAttr`](../enums.md#cmpenv-gridattr)（共 3 项，如 `GridAttr.ItemNum`）
  - worldId: [**`number`**](../enums.md#lua_type) 星球id(默认当前主机所在星球)

- 返回值及类型：
  - ret: [**`number`**](../enums.md#lua_type) 属性值

- 该方法的其他说明：
  获取格子属性  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local num = WorldContainer:GetGridAttr(x, y, z, 1, GridAttr.ItemNum)
```


## SetGridAttr [​](#setgridattr)

`WorldContainer:SetGridAttr(x, y, z, gridid, attr, value, worldId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量
  - gridid: [**`number`**](../enums.md#lua_type) 格子序号（从 1 开始）
  - attr: [**`number`**](../enums.md#lua_type) 属性枚举 GridAttr（ItemNum/Durable/Toughness）；取值见[枚举参考 · `GridAttr`](../enums.md#cmpenv-gridattr)（共 3 项，如 `GridAttr.ItemNum`）
  - value: [**`number`**](../enums.md#lua_type) 属性值（按 attr 种类解释）
  - worldId: [**`number`**](../enums.md#lua_type) 星球/世界id(默认当前主机所在星球)

- 返回值及类型：
  - result: [**`boolean/number`**](../enums.md#lua_type) ItemNum 且 value≤0 时清空格子返回 0；其余设置成功返回 true，失败返回 false

- 该方法的其他说明：
  设置格子属性。向储物箱/熔炉的指定格子写入属性（ItemNum/Durable/Toughness）；ItemNum 且 value≤0 时清空格子并返回 0，其余成功返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置格子属性
    local result = WorldContainer:SetGridAttr(0, 0, 0, 1, GridAttr.ItemNum, 10, 0)
    print(result)
```

**说明**

向储物箱 / 熔炉的指定格子写入属性值。容器类型由坐标处对象决定（储物箱 `WorldStorageBox`、熔炉 `WorldFurnace`，否则返回 false）。`attr` 取值与写入行为如下：

| attr（`GridAttr`） | 写入行为 |
| --- | --- |
| `ItemNum` | `value ≤ 0` 时清空格子并返回 `0`；否则按该格最大堆叠数钳制后写入，返回 `true` |
| `Durable` | 最大耐久 ≤ 0 时返回 false；否则把 `value` 钳制到 0~最大耐久后写入，返回 `true` |
| `Toughness` | 最大坚固 ≤ 0 时返回 false；否则把 `value` 钳制到 0~最大坚固后写入，返回 `true` |

```lua
local ok = WorldContainer:SetGridAttr(0, 0, 0, 1, GridAttr.ItemNum, 10)
```

> ⚠️ 未登记于 DevApiCfg；`gridid` 从 1 开始，空白格子返回 false。


## CheckStorage [​](#checkstorage)

`WorldContainer:CheckStorage(x, y, z, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标x
  - y: [**`number`**](../enums.md#lua_type) 坐标y
  - z: [**`number`**](../enums.md#lua_type) 坐标z
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID(默认当前主机所在星球)

- 返回值及类型：
  - result: [**`boolean/number`**](../enums.md#lua_type) 返回布尔值（true/false）表示判定结果

- 该方法的其他说明：
  检测指定坐标是否为储物箱或 MOD 容器；是则返回方块资源ID或配置ID  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isStorage = WorldContainer:CheckStorage(x, y, z, WorldId)
```


## CheckStorageEmptyGrid [​](#checkstorageemptygrid)

`WorldContainer:CheckStorageEmptyGrid(x, y, z, itemid, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标x
  - y: [**`number`**](../enums.md#lua_type) 坐标y
  - z: [**`number`**](../enums.md#lua_type) 坐标z
  - itemid: [**`number / string`**](../enums.md#lua_type) 道具类型ID或资源ID
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID(默认当前主机所在星球)

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否有可用格子

- 该方法的其他说明：
  检测储物箱是否还有空位或可叠加存放指定道具  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isEmpty = WorldContainer:CheckStorageEmptyGrid(x, y, z, 100, WorldId)
```


## GetStorageItem [​](#getstorageitem)

`WorldContainer:GetStorageItem(x, y, z, offset, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标x
  - y: [**`number`**](../enums.md#lua_type) 坐标y
  - z: [**`number`**](../enums.md#lua_type) 坐标z
  - offset: [**`number`**](../enums.md#lua_type) 格子索引(从1开始)
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID(默认当前主机所在星球)

- 返回值及类型：
  - result: [**`nil/number`**](../enums.md#lua_type) 返回获取到的存储道具（类型：nil/number）

- 该方法的其他说明：
  读取储物箱指定格子的道具ID与数量  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local itemId, num = WorldContainer:GetStorageItem(x, y, z, 1, WorldId)
```


## SetStorageItem [​](#setstorageitem)

`WorldContainer:SetStorageItem(x, y, z, offset, itemid, num, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标x
  - y: [**`number`**](../enums.md#lua_type) 坐标y
  - z: [**`number`**](../enums.md#lua_type) 坐标z
  - offset: [**`number`**](../enums.md#lua_type) 格子索引(从1开始)
  - itemid: [**`number / string`**](../enums.md#lua_type) 道具类型ID或资源ID
  - num: [**`number`**](../enums.md#lua_type) 数量
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID(默认当前主机所在星球)

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  按格子索引直接设置储物箱内道具与数量  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local success = WorldContainer:SetStorageItem(x, y, z, 3, 12500, 10, WorldId)
```


## GetStorageItemInstanceId [​](#getstorageiteminstanceid)

`WorldContainer:GetStorageItemInstanceId(x, y, z, offset, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标x
  - y: [**`number`**](../enums.md#lua_type) 坐标y
  - z: [**`number`**](../enums.md#lua_type) 坐标z
  - offset: [**`number`**](../enums.md#lua_type) 格子索引(从1开始)
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID(默认当前主机所在星球)

- 返回值及类型：
  - ret: [**`string / nil`**](../enums.md#lua_type) 实例ID（无则返回nil）

- 该方法的其他说明：
  读取储物箱某格道具的实例ID字符串（仅当格子含实例数据时有效）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local ret = WorldContainer:GetStorageItemInstanceId(x, y, z, offset, worldId)
```


## SetSummoner [​](#setsummoner)

`WorldContainer:SetSummoner(x, y, z, changeCD, CD, CDType)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量
  - changeCD: [**`boolean`**](../enums.md#lua_type) 是否写入冷却时长 CD
  - CD: [**`number`**](../enums.md#lua_type) 冷却时长（毫秒），仅 changeCD 为 true 时生效
  - CDType: [**`number`**](../enums.md#lua_type) 冷却类型（总会写入）

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 1 表示设置成功，0 表示世界或容器无效未设置

- 该方法的其他说明：
  设置召唤者。设置刷怪箱（召唤者）的冷却：changeCD 为 true 时写入冷却时长 CD（毫秒），CDType 指定冷却类型（总会写入）；成功返回 1，世界或容器无效返回 0。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置召唤者
    local result = WorldContainer:SetSummoner(0, 0, 0, true, 1000, 0)
    print(result)
```

**说明**

设置刷怪箱（召唤者）的冷却。**使用当前世界 `CurWorld`**，无 worldId 参数。

| 参数 | 说明 |
| --- | --- |
| `changeCD` | 为 `true` 时才写入冷却时长 `CD` |
| `CD` | 冷却时长（毫秒），仅当 `changeCD == true` 生效 |
| `CDType` | 冷却类型，**总会写入** |

```lua
-- 写入冷却时长并设置冷却类型
local ok = WorldContainer:SetSummoner(0, 0, 0, true, 1000, 0)
```

> ⚠️ 需 `CurWorld` 与 `containerMgr` 均可用、且 `(x,y,z)` 处能取到容器；否则返回 `0`。成功返回 `1`。


## SetSummonerLevel [​](#setsummonerlevel)

`WorldContainer:SetSummonerLevel(x, y, z, level)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量
  - level: [**`number`**](../enums.md#lua_type) 召唤者等级

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 1 表示设置成功，0 表示世界或容器无效未设置

- 该方法的其他说明：
  设置召唤者等级。写入刷怪箱（召唤者）等级 level；成功返回 1，世界或容器无效返回 0。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置召唤者等级
    local result = WorldContainer:SetSummonerLevel(0, 0, 0, 1)
    print(result)
```

**说明**

设置刷怪箱（召唤者）等级，**使用当前世界 `CurWorld`**（无 worldId 参数）。

```lua
local ok = WorldContainer:SetSummonerLevel(0, 0, 0, 1)
```

> ⚠️ 需 `CurWorld` 与 `containerMgr` 均可用且坐标处能取到容器，否则返回 `0`；成功返回 `1`。


## AddFurnace [​](#addfurnace)

`WorldContainer:AddFurnace(x, y, z, blockid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量
  - blockid: [**`number/string`**](../enums.md#lua_type) 方块类型ID或资源ID字符串

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  添加熔炉。在指定坐标放置熔炉；blockid 可传方块类型ID或资源ID字符串（字符串经 Mod:GetCfgIdByAssetId 转换，失败返回 false），底层成功时返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 添加熔炉
    local result = WorldContainer:AddFurnace(0, 0, 0, 390008)
    print(result)
```

**说明**

在 `(x, y, z)` 坐标放置熔炉。`blockid` 为方块类型ID；传入字符串时按资源ID经 `Mod:GetCfgIdByAssetId` 转换为配置ID，转换失败直接返回 false。底层 `addFurnace` 返回 `ErrorCode.OK` 时返回 true。

```lua
local ok  = WorldContainer:AddFurnace(0, 0, 0, 390008)    -- 数值ID
local ok2 = WorldContainer:AddFurnace(0, 0, 0, "assetId") -- 资源ID字符串
```

> ⚠️ 未登记于 DevApiCfg，属内部 / 隐藏接口。


## AddItemToContainer [​](#additemtocontainer)

`WorldContainer:AddItemToContainer(x, y, z, itemid, num, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标x
  - y: [**`number`**](../enums.md#lua_type) 坐标y
  - z: [**`number`**](../enums.md#lua_type) 坐标z
  - itemid: [**`number / string`**](../enums.md#lua_type) 道具类型ID或资源ID
  - num: [**`number`**](../enums.md#lua_type) 数量
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID(默认当前主机所在星球)

- 返回值及类型：
  - ret: [**`number / boolean`**](../enums.md#lua_type) 实际添加数量（失败返回false）

- 该方法的其他说明：
  向储物箱添加道具；成功返回本次实际加入数量  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local addNum = WorldContainer:AddItemToContainer(x, y, z, 12500, 10, WorldId)
```


## AddStorageBox [​](#addstoragebox)

`WorldContainer:AddStorageBox(x, y, z, blockid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量
  - blockid: [**`number/string`**](../enums.md#lua_type) 方块类型ID或资源ID字符串

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  添加存储箱。在指定坐标放置存储箱；blockid 可传方块类型ID或资源ID字符串（转换失败返回 false），底层成功时返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 添加存储箱
    local result = WorldContainer:AddStorageBox(0, 0, 0, 390008)
    print(result)
```


## AddStorageItem [​](#addstorageitem)

`WorldContainer:AddStorageItem(x, y, z, itemid, num, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标x
  - y: [**`number`**](../enums.md#lua_type) 坐标y
  - z: [**`number`**](../enums.md#lua_type) 坐标z
  - itemid: [**`number / string`**](../enums.md#lua_type) 道具类型ID或资源ID
  - num: [**`number`**](../enums.md#lua_type) 数量
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID(默认当前主机所在星球)

- 返回值及类型：
  - ret: [**`number / boolean / nil`**](../enums.md#lua_type) 实际添加数量（锁定商品返回false，失败返回nil）

- 该方法的其他说明：
  向储物箱按堆叠规则添加道具，返回实际加入的数量  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local addNum = WorldContainer:AddStorageItem(x, y, z, 12507, 10, WorldId)
```


## AddWorldStorageItems [​](#addworldstorageitems)

`WorldContainer:AddWorldStorageItems(x, y, z, itemids, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标x
  - y: [**`number`**](../enums.md#lua_type) 坐标y
  - z: [**`number`**](../enums.md#lua_type) 坐标z
  - itemids: [**`table`**](../enums.md#lua_type) 道具列表({itemId,itemNum}...)
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID(默认当前主机所在星球)

- 参数结构说明：

  **`itemids`**

  `itemids` 为要放入世界容器的道具 ID 数组：

  ```lua
  WorldContainer:AddWorldStorageItems(0, 50, 0, { 11203, 11204 }, 0)
  ```

- 返回值及类型：
  - ret: [**`number`**](../enums.md#lua_type) 累计成功添加数量

- 该方法的其他说明：
  批量向储物箱添加多组道具（每项含 itemId、itemNum），返回累计成功添加的总数量  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 往 (0,50,0) 处的世界容器里放道具
WorldContainer:AddWorldStorageItems(0, 50, 0, { 11203 }, 0)

local ids = WorldContainer:GetAllStorageItemInstanceIds(0, 50, 0, 0)

if ids then
    for _, instId in ipairs(ids) do
        print("容器道具实例:", instId)
    end
end
```


## ClearContainer [​](#clearcontainer)

`WorldContainer:ClearContainer(x, y, z, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标x
  - y: [**`number`**](../enums.md#lua_type) 坐标y
  - z: [**`number`**](../enums.md#lua_type) 坐标z
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID(默认当前主机所在星球)

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否清空成功

- 该方法的其他说明：
  清空指定坐标上通用容器内所有物品  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local success = WorldContainer:ClearContainer(x, y, z, WorldId)
```


## RemoveContainerItemByID [​](#removecontaineritembyid)

`WorldContainer:RemoveContainerItemByID(x, y, z, itemid, num, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标x
  - y: [**`number`**](../enums.md#lua_type) 坐标y
  - z: [**`number`**](../enums.md#lua_type) 坐标z
  - itemid: [**`number / string`**](../enums.md#lua_type) 道具类型ID或资源ID
  - num: [**`number`**](../enums.md#lua_type) 数量
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID(默认当前主机所在星球)

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否移除成功

- 该方法的其他说明：
  移除储物箱中一定数量道具  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = WorldContainer:RemoveContainerItemByID(x, y, z, 12500, 5, WorldId)
```


## RemoveFurnace [​](#removefurnace)

`WorldContainer:RemoveFurnace(x, y, z)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  移除熔炉。移除指定坐标上的熔炉；底层成功返回 true，失败返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 移除熔炉
    local result = WorldContainer:RemoveFurnace(0, 0, 0)
    print(result)
```


## RemoveStorageBox [​](#removestoragebox)

`WorldContainer:RemoveStorageBox(x, y, z)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  移除存储箱。移除指定坐标上的存储箱；底层成功返回 true，失败返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 移除存储箱
    local result = WorldContainer:RemoveStorageBox(0, 0, 0)
    print(result)
```


## ClearStorageBox [​](#clearstoragebox)

`WorldContainer:ClearStorageBox(x, y, z, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标x
  - y: [**`number`**](../enums.md#lua_type) 坐标y
  - z: [**`number`**](../enums.md#lua_type) 坐标z
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID(默认当前主机所在星球)

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否清空成功

- 该方法的其他说明：
  清空指定坐标储物箱内所有物品  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local success = WorldContainer:ClearStorageBox(x, y, z, WorldId)
```


## RemoveStorageItemByID [​](#removestorageitembyid)

`WorldContainer:RemoveStorageItemByID(x, y, z, itemid, num, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标x
  - y: [**`number`**](../enums.md#lua_type) 坐标y
  - z: [**`number`**](../enums.md#lua_type) 坐标z
  - itemid: [**`number / string`**](../enums.md#lua_type) 道具类型ID或资源ID
  - num: [**`number / nil`**](../enums.md#lua_type) 移除数量
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID(默认当前主机所在星球)

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否执行成功

- 该方法的其他说明：
  从储物箱中按道具类型移除指定数量（num 缺省或极大时表示尽量清空该类型）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = WorldContainer:RemoveStorageItemByID(x, y, z, 12507, 3, WorldId)
```


## RemoveStorageItemByIndex [​](#removestorageitembyindex)

`WorldContainer:RemoveStorageItemByIndex(x, y, z, offset, num, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标x
  - y: [**`number`**](../enums.md#lua_type) 坐标y
  - z: [**`number`**](../enums.md#lua_type) 坐标z
  - offset: [**`number`**](../enums.md#lua_type) 格子索引(从1开始)
  - num: [**`number / nil`**](../enums.md#lua_type) 移除数量
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID(默认当前主机所在星球)

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否移除成功

- 该方法的其他说明：
  从储物箱指定格子移除一定数量道具  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = WorldContainer:RemoveStorageItemByIndex(x, y, z, 1, 5, WorldId)
```


## Is2Sizeblock [​](#is2sizeblock)

`WorldContainer:Is2Sizeblock(blockid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - blockid: [**`number/string`**](../enums.md#lua_type) 待判定的方块类型ID或资源ID字符串

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否为两格方块

- 该方法的其他说明：
  判定是否为两格方块。仅当 blockid 命中内建的两格方块（ID 1180、390103、1181、390105、390008）之一时返回 true，否则 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 判定是否为两格方块
    local result = WorldContainer:Is2Sizeblock(1180)
    print(result)
```

**说明**

判定给定方块ID是否为「两格方块」（占地两格的大箱子 / 大熔炉等容器方块）。源码内置判定集合：`1180`、`390103`、`1181`、`390105`、`390008`，命中任一返回 true，否则 false。

```lua
local isBig = WorldContainer:Is2Sizeblock(1180)
```

> ⚠️ 未登记于 DevApiCfg；判定集合为源码硬编码，随版本可能变动。


## SwapContainerItem [​](#swapcontaineritem)

`WorldContainer:SwapContainerItem(x, y, z, grid, uin, grid2)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标x
  - y: [**`number`**](../enums.md#lua_type) 坐标y
  - z: [**`number`**](../enums.md#lua_type) 坐标z
  - grid: [**`number`**](../enums.md#lua_type) 容器格子索引(从1开始，熔炉为约定槽位)
  - uin: [**`number`**](../enums.md#lua_type) 玩家objid
  - grid2: [**`number`**](../enums.md#lua_type) 背包格子索引(从1开始)

- 返回值及类型：
  - ret: [**`boolean / nil`**](../enums.md#lua_type) 是否成功（坐标无方块等可能返回nil）

- 该方法的其他说明：
  在玩家背包与指定坐标的储物箱或熔炉之间移动或交换道具  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local ret = WorldContainer:SwapContainerItem(x, y, z, 1,uin, BackpackBeginIndex.Shortcut)
```
