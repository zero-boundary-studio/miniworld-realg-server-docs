# Monster 怪物管理接口

> **realG 环境调用方式**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。
> 在 realG 中，请把调用前缀 `Monster:` 替换为 `ServiceEnv.Monster:`（推荐，带框架包装与限频/日志）；也可用未包装的 `Service.Monster:`。
> 方法签名末尾的参数列表、返回值、说明与示例均保持官方 UGC 环境写法，参数语义不变。

---


> 本页方法**签名以 3.0 引擎源码 `services/Monster.lua` 为准**；**说明优先采用官方 Wiki**，官方未收录的接口由源码推断生成。
> **调用前缀**：`Monster` （即源码中的 `local Monster = {}` 类）。
> 说明来源约定：标注「（来源：官方 Wiki）」的为官方文档原文；标注「由源码推断」的为基于引擎源码的推断，请以游戏内实际表现为准。

本类共提取 **28** 个公开方法（其中 **14** 个有官方 Wiki 说明）。

> API 可用性（DevApiCfg）：可调用 **16** ｜ 🔒 仅 services **11** ｜ 🚫 未登记 **1**。
> 调用限制（DevApiCfg）：🔐 白名单 **1** ｜ ⏱ 限频 **0** ｜ 🔁 同步参数/重发 **0**（逐条写在每个接口的「调用限制」里）。
> 标记说明：**无标记** = 登记于 `devServices`，组件脚本可直接调用；🔒 = 仅在 `services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）；🚫 = `services` / `devServices` 均未登记；🔐 = 带 `[DevApiRType.WhiteList]` 白名单限制（需命中白名单才可调用）；⏱ = 带 `TimeLimit` / `Uin_TimeLimit` 限频。标记可叠加，如 `🔒🔐`、`🔐⏱`。

## 方法列表

| 方法 | 简介 |
| --- | --- |
| [GetActorID](#getactorid) | 📘 获取生物类型ID |
| [GetActorName](#getactorname) | 📘 获取生物类型名称 |
| [SetAIActive](#setaiactive) | 💡 激活或停用指定怪物的 AI |
| [GetAttr](#getattr) 🔒 | 💡 获取怪物指定属性值 |
| [SetAttr](#setattr) 🔒 | 💡 设置怪物指定属性值 |
| [GetBaseApi](#getbaseapi) 🚫 | 💡 获取底层怪物 API 对象 |
| [GetDropItemInfo](#getdropiteminfo) | 📘 获取生物的掉落物信息列表（道具ID/数量/概率） |
| [GetFacade](#getfacade) | 📘 根据生物类型id或预制ID生成外观名（用于UI/选择器显示，如果是prefab资 |
| [GetMonsterDefDesc](#getmonsterdefdesc) 🔒 | 💡 获取怪物定义中的描述文本 |
| [GetMonsterDefLevelExp](#getmonsterdeflevelexp) | 📘 获取击杀生物的掉落经验 |
| [SetMonsterDefLevelExp](#setmonsterdeflevelexp) | 📘 设置击杀生物的掉落经验 |
| [GetMonsterDefName](#getmonsterdefname) | 📘 获取生物名称 |
| [GetMonsterIcon](#getmonstericon) 🔒 | 💡 获取怪物定义中的图标 ID |
| [GetMonsterMass](#getmonstermass) 🔒 | 💡 获取怪物定义中的质量 |
| [GetMonsterType](#getmonstertype) 🔒 | 💡 获取怪物定义中的类型 |
| [SetPersistance](#setpersistance) 🔐 | 💡 设置持久化 |
| [CanSee](#cansee) | 📘 判断怪物是否能看见目标 |
| [GetTags](#gettags) | 📘 获取生物定义中的标签组 |
| [GetTamedOwnerID](#gettamedownerid) | 📘 获取生物的驯养主对象ID |
| [SetTameTarget](#settametarget) | 📘 使生物被指定对象驯服 |
| [GetTickForever](#gettickforever) 🔒 | 💡 获取怪物是否永久计时 |
| [SetTickForever](#settickforever) 🔒 | 💡 设置怪物是否永久计时 |
| [ReplaceActor](#replaceactor) | 📘 将源生物替换为目标类型生物，并同步队伍/图文信息/变量引用（可选同步血量比例） |
| [ChangeAI](#changeai) | 📘 切换生物AI行为树 |
| [ChangeTree](#changetree) 🔒 | 💡 切换怪物的行为树 |
| [AquaticMobAISet](#aquaticmobaiset) 🔒 | 💡 将指定怪物设置为水生型 AI |
| [RandomActorID](#randomactorid) | 📘 从可触发类型的生物定义中随机取一个生物类型id |
| [RandomName](#randomname) 🔒 | 💡 从野人（生物）名字库中随机返回一个名字 |

## 详细接口

## GetActorID [​](#getactorid)

`Monster:GetActorID(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 生物objid

- 返回值及类型：
  - actorid: [**`number / nil`**](../enums.md#lua_type) 生物defId

- 该方法的其他说明：
  获取生物类型ID  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local actorid = Monster:GetActorID(objid)
```


## GetActorName [​](#getactorname)

`Monster:GetActorName(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 生物objid

- 返回值及类型：
  - name: [**`string / nil`**](../enums.md#lua_type) 生物类型名称

- 该方法的其他说明：
  获取生物类型名称  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local actorName = Monster:GetActorName(objId)
```


## SetAIActive [​](#setaiactive)

`Monster:SetAIActive(objid, active)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 怪物对象ID
  - active: [**`boolean`**](../enums.md#lua_type) 是否激活 AI（true 激活 / false 停用）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否设置成功；参数类型不符或对象不存在返回 false

- 该方法的其他说明：
  激活或停用指定怪物的 AI。要求 objid 为 number、active 为 boolean，成功后经 actor:setAIActive 应用并返回 true，否则 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 激活或停用指定怪物的 AI
    local result = Monster:SetAIActive(objId, true)
    print(result)
```


## GetAttr [​](#getattr)

`Monster:GetAttr(objid, atttype)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 怪物对象ID
  - atttype: [**`number`**](../enums.md#lua_type) 属性类型（枚举，如 RoleAttr）；取值见[枚举参考 · `CreatureAttr`](../enums.md#cmpenv-creatureattr)（共 40 项，如 `CreatureAttr.EnableMove`）

- 返回值及类型：
  - result: [**`any`**](../enums.md#lua_type) 读取到的属性值；取不到返回 nil

- 该方法的其他说明：
  获取怪物指定属性值。经底层 `monsterApi:getAtt(objid, atttype)` 读取；atttype 为属性类型枚举，取不到返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取怪物指定属性值
    local result = Monster:GetAttr(objId, RoleAttr.MaxHp)
    print(result)
```


## SetAttr [​](#setattr)

`Monster:SetAttr(objid, atttype, val)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 怪物对象ID
  - atttype: [**`number`**](../enums.md#lua_type) 属性类型（枚举）；取值见[枚举参考 · `CreatureAttr`](../enums.md#cmpenv-creatureattr)（共 40 项，如 `CreatureAttr.EnableMove`）
  - val: [**`any`**](../enums.md#lua_type) 要设置的属性值

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否设置成功；底层返回非 OK 时返回 false

- 该方法的其他说明：
  设置怪物指定属性值。经底层 `monsterApi:setAtt(objid, val, atttype)` 写入；atttype 为属性类型枚举，成功返回 true，否则 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置怪物指定属性值
    local result = Monster:SetAttr(objId, RoleAttr.MaxHp, 100)
    print(result)
```


## GetBaseApi [​](#getbaseapi)

`Monster:GetBaseApi()`

- **API 信息**：🚫 未注入全局服务（`DevApiCfg.services` / `devServices` 均未登记）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`object`**](../enums.md#lua_type) 底层怪物 API 对象（class.Mob.new()）

- 该方法的其他说明：
  获取底层怪物 API 对象。返回 OnInit 时创建的 `class.Mob.new()` 实例，可用于调用未封装的 C++ 侧原始接口（例如 ChangeTree）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取底层怪物 API 对象
    Monster:GetBaseApi()
```

**说明**

返回引擎初始化时创建的底层怪物 API 实例（C++ 侧 `class.Mob.new()`），可借此调用服务层未封装的原生方法（例如 `ChangeTree`）。

> ⚠️ 返回的是引擎对象而非 number；仅在 `Monster` 服务初始化完成后有效。


## GetDropItemInfo [​](#getdropiteminfo)

`Monster:GetDropItemInfo(actorid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - actorid: [**`number / string`**](../enums.md#lua_type) 生物类型id或生物预制ID

- 返回值及类型：
  - ret: [**`table / nil`**](../enums.md#lua_type) 掉落物信息数组（{itemId,num,odds}）

- 返回表字段：

  返回掉落物信息数组（无掉落返回 `nil`）：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `itemId` | number | 掉落道具 ID |
  | `num` | number | 数量 |
  | `odds` | number | 概率 |

  ```lua
  local list = Monster:GetDropItemInfo(mobid)
  for _, v in ipairs(list or {}) do print(v.itemId, v.num, v.odds) end
  ```

- 该方法的其他说明：
  获取生物的掉落物信息列表（道具ID/数量/概率）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local mobid = World:SpawnCreature(0, 50, 0, 3400, 1, false, 0)

if mobid and mobid[1] then
    local info = Monster:GetDropItemInfo(mobid[1])

    if info then
        for _, v in ipairs(info) do
            print("掉落:", v.itemId, "数量:", v.num, "概率:", v.odds)
        end
    end
end
```


## GetFacade [​](#getfacade)

`Monster:GetFacade(monsterid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - monsterid: [**`number / string`**](../enums.md#lua_type) 生物类型id或生物预制ID

- 返回值及类型：
  - model: [**`string / nil`**](../enums.md#lua_type) 外观名

- 该方法的其他说明：
  根据生物类型id或预制ID生成外观名（用于UI/选择器显示，如果是prefab资源会带有子部件信息，选择器选择不带子部件信息）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local model = Monster:GetFacade(monsterid)
```


## GetMonsterDefDesc [​](#getmonsterdefdesc)

`Monster:GetMonsterDefDesc(actorid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - actorid: [**`number/string`**](../enums.md#lua_type) 怪物定义ID（数字）或预制资源ID（字符串）

- 返回值及类型：
  - result: [**`string/nil`**](../enums.md#lua_type) 怪物定义描述文本（mobdef.Desc）；条件不满足返回 nil

- 该方法的其他说明：
  获取怪物定义中的描述文本。actorid 可传数字定义ID或资源ID字符串，内部经 `Mod:GetCfgIdByAssetId` 转换后由 `DefMgr:getMonsterDef` 读取 `Desc` 字段；条件不满足返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取怪物定义中的描述文本
    local result = Monster:GetMonsterDefDesc(3400)
    print(result)
```


## GetMonsterDefLevelExp [​](#getmonsterdeflevelexp)

`Monster:GetMonsterDefLevelExp(actorid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - actorid: [**`number / string`**](../enums.md#lua_type) 生物类型id或生物预制ID

- 返回值及类型：
  - exp: [**`number / nil`**](../enums.md#lua_type) 掉落经验

- 该方法的其他说明：
  获取击杀生物的掉落经验  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local levelExp = Monster:GetMonsterDefLevelExp(3400)
```


## SetMonsterDefLevelExp [​](#setmonsterdeflevelexp)

`Monster:SetMonsterDefLevelExp(actorid, levelExp)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - actorid: [**`number / string`**](../enums.md#lua_type) 生物类型id或生物预制ID
  - levelExp: [**`number`**](../enums.md#lua_type) 掉落经验

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  设置击杀生物的掉落经验  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Monster:SetMonsterDefLevelExp(3400, 100)
```


## GetMonsterDefName [​](#getmonsterdefname)

`Monster:GetMonsterDefName(actorid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - actorid: [**`number / string`**](../enums.md#lua_type) 生物类型ID或生物预制ID

- 返回值及类型：
  - name: [**`string / nil`**](../enums.md#lua_type) 生物类型名字

- 该方法的其他说明：
  获取生物名称  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local name = Monster:GetMonsterDefName(actorid)
```


## GetMonsterIcon [​](#getmonstericon)

`Monster:GetMonsterIcon(monsterid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - monsterid: [**`number/string`**](../enums.md#lua_type) 怪物定义ID或预制资源ID

- 返回值及类型：
  - result: [**`number/nil`**](../enums.md#lua_type) 怪物图标 ID（mobdef.Icon）；条件不满足返回 nil

- 该方法的其他说明：
  获取怪物定义中的图标 ID。参数经 `Mod:GetCfgIdByAssetId` 转换后由 `DefMgr:getMonsterDef` 读取 `Icon` 字段；条件不满足返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取怪物定义中的图标 ID
    local result = Monster:GetMonsterIcon(3400)
    print(result)
```


## GetMonsterMass [​](#getmonstermass)

`Monster:GetMonsterMass(actorid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - actorid: [**`number/string`**](../enums.md#lua_type) 怪物定义ID或预制资源ID

- 返回值及类型：
  - result: [**`number/nil`**](../enums.md#lua_type) 怪物质量（mobdef.Mass）；条件不满足返回 nil

- 该方法的其他说明：
  获取怪物定义中的质量。actorid 可传数字定义ID或资源ID字符串，内部由 `DefMgr:getMonsterDef` 读取 `Mass` 字段；条件不满足返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取怪物定义中的质量
    local result = Monster:GetMonsterMass(3400)
    print(result)
```


## GetMonsterType [​](#getmonstertype)

`Monster:GetMonsterType(monsterid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - monsterid: [**`number/string`**](../enums.md#lua_type) 怪物定义ID或预制资源ID

- 返回值及类型：
  - result: [**`number/nil`**](../enums.md#lua_type) 怪物类型（mobdef.Type）；条件不满足返回 nil

- 该方法的其他说明：
  获取怪物定义中的类型。actorid 可传数字或资源ID字符串，内部由 `DefMgr:getMonsterDef` 读取 `Type` 字段；条件不满足返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取怪物定义中的类型
    local result = Monster:GetMonsterType(3400)
    print(result)
```


## SetPersistance [​](#setpersistance)

`Monster:SetPersistance(objid, b)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_InternalApi"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - b: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置持久化。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置持久化
    local result = Monster:SetPersistance(Player:GetHostUin(), true)
    print(result)
```


## CanSee [​](#cansee)

`Monster:CanSee(objid, targetObjid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 怪物对象ID
  - targetObjid: [**`number`**](../enums.md#lua_type) 目标对象ID

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否可见

- 该方法的其他说明：
  判断怪物是否能看见目标  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = Monster:CanSee(objId, Player:GetHostUin())
```


## GetTags [​](#gettags)

`Monster:GetTags(actorid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - actorid: [**`number / string`**](../enums.md#lua_type) 生物类型id或生物预制ID

- 返回值及类型：
  - ret: [**`table / nil`**](../enums.md#lua_type) 标签组

- 返回表字段：

  返回怪物标签组（失败返回 `nil`）：

  ```lua
  local tags = Monster:GetTags(mobid)
  ```

- 该方法的其他说明：
  获取生物定义中的标签组  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local mobid = World:SpawnCreature(0, 50, 0, 3400, 1, false, 0)

if mobid and mobid[1] then
    local tags = Monster:GetTags(mobid[1])

    for _, tag in ipairs(tags or {}) do
        print(tag)
    end
end
```


## GetTamedOwnerID [​](#gettamedownerid)

`Monster:GetTamedOwnerID(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 生物对象ID

- 返回值及类型：
  - ownerId: [**`number / nil`**](../enums.md#lua_type) 驯养主对象ID

- 该方法的其他说明：
  获取生物的驯养主对象ID  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local ownerID = Monster:GetTamedOwnerID(objId)
```


## SetTameTarget [​](#settametarget)

`Monster:SetTameTarget(objidA, objidB)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objidA: [**`number`**](../enums.md#lua_type) 生物对象ID
  - objidB: [**`number`**](../enums.md#lua_type) 玩家对象ID

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  使生物被指定对象驯服  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
--设置生物A被房主驯服

local result = Monster:SetTameTarget(objIdA, Player:GetHostUin())
```


## GetTickForever [​](#gettickforever)

`Monster:GetTickForever(objid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 怪物对象ID

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 恒为 true（占位实现，未反映实际状态）

- 该方法的其他说明：
  获取怪物是否永久计时。当前为占位实现（源码函数体直接返回 true），尚不反映实际状态。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取怪物是否永久计时
    local result = Monster:GetTickForever(objId)
    print(result)
```


## SetTickForever [​](#settickforever)

`Monster:SetTickForever(objid, tickForever)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 怪物对象ID
  - tickForever: [**`boolean`**](../enums.md#lua_type) 是否永久计时

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 恒为 true（占位实现，未实际写入）

- 该方法的其他说明：
  设置怪物是否永久计时。当前为占位实现（源码函数体直接返回 true），实际未写入状态。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置怪物是否永久计时
    local result = Monster:SetTickForever(objId, true)
    print(result)
```

**说明**

源码函数体为空壳，**恒返回 true，并未真正写入任何永久计时状态**；配套的 `GetTickForever` 同样恒返回 true。

> ⚠️ 当前为占位实现，调用不产生实际效果，请以游戏内实际表现为准。


## ReplaceActor [​](#replaceactor)

`Monster:ReplaceActor(objidSrc, actorid, replacehp)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objidSrc: [**`number`**](../enums.md#lua_type) 源对象ID
  - actorid: [**`number / string`**](../enums.md#lua_type) 目标生物defId或资源id
  - replacehp: [**`boolean / nil`**](../enums.md#lua_type) 是否替换血量

- 返回值及类型：
  - ret: [**`number / nil`**](../enums.md#lua_type) 替换后的生物objid

- 该方法的其他说明：
  将源生物替换为目标类型生物，并同步队伍/图文信息/变量引用（可选同步血量比例）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local newObjId = Monster:ReplaceActor(objId, 3812)
```


## ChangeAI [​](#changeai)

`Monster:ChangeAI(objid, treeid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 生物objid
  - treeid: [**`string`**](../enums.md#lua_type) 行为树ID

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  切换生物AI行为树  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local ret = Monster:ChangeAI(objid, treeid)
```


## ChangeTree [​](#changetree)

`Monster:ChangeTree(objid, treeid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 怪物对象ID
  - treeid: [**`number`**](../enums.md#lua_type) 行为树ID

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 底层 ChangeTree 的执行结果（成功 true / 失败 false）

- 该方法的其他说明：
  切换怪物的行为树。直接调用底层怪物对象（class.Mob）的 ChangeTree(objid, treeid) 并透传其结果；treeid 为行为树 ID。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 切换怪物的行为树
    local result = Monster:ChangeTree(objId, 0)
    print(result)
```

**说明**

透传底层怪物对象（`class.Mob`）的 `ChangeTree(objid, treeid)`，用于切换怪物的行为树。

```lua
local ok = Monster:ChangeTree(objId, btreeId)
```

> ⚠️ `treeid` 为 number；`monsterApi` 在 `OnInit` 时创建。与官方 `Monster:ChangeAI`（按行为树 UUID 换树）不同，本方法直接走底层接口。


## AquaticMobAISet [​](#aquaticmobaiset)

`Monster:AquaticMobAISet(objid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 怪物对象ID

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否设置成功（对象不存在返回 false）

- 该方法的其他说明：
  将指定怪物设置为水生型 AI。内部关闭其避水（setAvoidWater=false）、开启游泳（setCanSwimming=true），并依次添加随机游动（addAiTaskRandSwim）、躲避玩家（addAiTaskFearPlayer）与鱼群（addAIFishSwarm）行为；对象不存在时返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 将指定怪物设置为水生型 AI
    local result = Monster:AquaticMobAISet(objId)
    print(result)
```

**说明**

将指定怪物切换为「水生」行为：关闭避水（`setAvoidWater=false`）、开启游泳（`setCanSwimming=true`），并叠加随机游动 / 躲避玩家 / 鱼群三类 AI 任务（依次对应 `addAiTaskRandSwim`、`addAiTaskFearPlayer`、`addAIFishSwarm`）。

```lua
-- objId 为怪物对象ID
local ok = Monster:AquaticMobAISet(objId)
print("set aquatic AI:", ok)
```

> ⚠️ 仅对 `ObjType.Mob` 生效；对象不存在返回 false。本方法未登记于 DevApiCfg，属内部接口。


## RandomActorID [​](#randomactorid)

`Monster:RandomActorID()`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - ret: [**`number / nil`**](../enums.md#lua_type) 随机生物类型ID

- 该方法的其他说明：
  从可触发类型的生物定义中随机取一个生物类型id  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local actorTypeId = Monster:RandomActorID()
```


## RandomName [​](#randomname)

`Monster:RandomName()`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`string/nil`**](../enums.md#lua_type) 随机选中的生物名字（DefMgr:getWildmanNameDef）；名字库为空时可能返回 nil

- 该方法的其他说明：
  从野人（生物）名字库中随机返回一个名字。内部按 `DefMgr:getWildmanNameDefNum()` 取总数后随机取一条 `DefMgr:getWildmanNameDef`。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 从野人（生物）名字库中随机返回一个名字
    Monster:RandomName()
```
