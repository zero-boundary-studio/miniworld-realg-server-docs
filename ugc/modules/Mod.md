# Mod 模组资源接口

> **realG 环境调用方式**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。
> 在 realG 中，请把调用前缀 `Mod:` 替换为 `ServiceEnv.Mod:`（推荐，带框架包装与限频/日志）；也可用未包装的 `Service.Mod:`。
> 方法签名末尾的参数列表、返回值、说明与示例均保持官方 UGC 环境写法，参数语义不变。

---


> 本页方法**签名以 3.0 引擎源码 `services/Mod.lua` 为准**；**说明优先采用官方 Wiki**，官方未收录的接口由源码推断生成。
> **调用前缀**：`Mod` （即源码中的 `local Mod = {}` 类）。
> 说明来源约定：标注「（来源：官方 Wiki）」的为官方文档原文；标注「由源码推断」的为基于引擎源码的推断，请以游戏内实际表现为准。

本类共提取 **8** 个公开方法（其中 **0** 个有官方 Wiki 说明）。

> API 可用性（DevApiCfg）：可调用 **1** ｜ 🔒 仅 services **7** ｜ 🚫 未登记 **0**。
> 调用限制（DevApiCfg）：🔐 白名单 **0** ｜ ⏱ 限频 **0** ｜ 🔁 同步参数/重发 **0**（逐条写在每个接口的「调用限制」里）。
> 标记说明：**无标记** = 登记于 `devServices`，组件脚本可直接调用；🔒 = 仅在 `services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）；🚫 = `services` / `devServices` 均未登记；🔐 = 带 `[DevApiRType.WhiteList]` 白名单限制（需命中白名单才可调用）；⏱ = 带 `TimeLimit` / `Uin_TimeLimit` 限频。标记可叠加，如 `🔒🔐`、`🔐⏱`。

## 方法列表

| 方法 | 简介 |
| --- | --- |
| [GetAssetIdByCfg](#getassetidbycfg) 🔒 | 💡 根据配置获取资源ID |
| [GetAssetIdByObjId](#getassetidbyobjid) 🔒 | 💡 根据对象ID获取资源ID |
| [GetAvatarHeadInfo](#getavatarheadinfo) 🔒 | 💡 获取外观头部信息 |
| [GetCfgIdByAssetId](#getcfgidbyassetid) | 💡 根据资源ID获取配置ID |
| [GetCustomAssetId](#getcustomassetid) 🔒 | 💡 获取自定义资源ID |
| [GetCustomAssetIdByObjId](#getcustomassetidbyobjid) 🔒 | 💡 根据对象ID获取自定义资源ID |
| [GetDefIdByCfg](#getdefidbycfg) 🔒 | 💡 根据配置获取配置ID |
| [SetWeatherType](#setweathertype) 🔒 | 💡 设置天气类型 |

## 详细接口

## GetAssetIdByCfg [​](#getassetidbycfg)

`Mod:GetAssetIdByCfg(objType, cfgId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objType: [**`number`**](../enums.md#lua_type) 对象类型（ObjType 枚举，需能映射到模组类型）；取值见[枚举参考 · `ObjType`](../enums.md#todev-objtype)（共 20 项，如 `ObjType.StatusEffect`）
  - cfgId: [**`number`**](../enums.md#lua_type) 配置ID（须为数字；Item 实为方块时会改用 Block 查询）

- 返回值及类型：
  - result: [**`string/nil`**](../enums.md#lua_type) 查到的资源ID（字符串）；cfgId 非数字、类型无法映射或未命中时返回 nil

- 该方法的其他说明：
  根据配置获取资源ID。objType 为对象类型（ObjType 枚举，需能映射到模组类型），cfgId 须为数字；当 objType 为 Item 且该 cfgId 实为方块时会改用 Block 类型查询。经 `ModPackMgr:GetResIdByCfgId` 取得资源ID（字符串），取不到返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据配置获取资源ID
    local result = Mod:GetAssetIdByCfg(ObjType.Item, 0)
    print(result)
```


## GetAssetIdByObjId [​](#getassetidbyobjid)

`Mod:GetAssetIdByObjId(objid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`string/nil`**](../enums.md#lua_type) 该对象的资源ID（字符串）；objid 为空或未命中时返回 nil

- 该方法的其他说明：
  根据对象ID获取资源ID。经 `ModPackMgr:GetAssetIdByObjId` 取得该对象的资源ID（字符串）；objid 为空或返回空串时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据对象ID获取资源ID
    local result = Mod:GetAssetIdByObjId(Player:GetHostUin())
    print(result)
```


## GetAvatarHeadInfo [​](#getavatarheadinfo)

`Mod:GetAvatarHeadInfo(avatarInfo, cacheId, filename)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - avatarInfo: [**`table`**](../enums.md#lua_type) 外观信息表（透传给 UIActorBodyManager:GetAvatarHeadInfoByMod）
  - cacheId: [**`number`**](../enums.md#lua_type) 缓存ID
  - filename: [**`string`**](../enums.md#lua_type) 头像文件名（相对 data/ugc/local/avatar/）

- 参数结构说明：

  **`avatarInfo`**

  `avatarInfo` 为外观信息表（一般来自玩家外观数据），`cacheId` 为缓存标识、`filename` 为输出文件名：

  ```lua
  local info = Mod:GetAvatarHeadInfo({ uin = Player:GetHostUin() }, "cache1", "head1")
  ```

- 返回值及类型：
  - result: [**`any/nil`**](../enums.md#lua_type) UIActorBodyManager 返回的头部信息；avatarInfo 为空或管理器不可用时返回 nil

- 该方法的其他说明：
  获取外观头部信息。确保本地 avatar 目录存在后，经 `UIActorBodyManager:GetAvatarHeadInfoByMod` 按外观信息、缓存ID与文件名生成/取得头部信息；avatarInfo 为空或 UIActorBodyManager 不可用时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取外观头部信息
    local result = Mod:GetAvatarHeadInfo({}, "cache1", "head.png")
    print(result)
```


## GetCfgIdByAssetId [​](#getcfgidbyassetid)

`Mod:GetCfgIdByAssetId(assetId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - assetId: [**`string`**](../enums.md#lua_type) 资源id

- 返回值及类型：
  - cfgId: [**`number`**](../enums.md#lua_type) defid

- 该方法的其他说明：
  根据资源ID获取配置ID。assetId 须为字符串；经 `ModPackMgr:GetAllocatedId` 取得配置ID（defID）；类型不符或 ModPackMgr 不可用时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local cfgId = Mod:GetCfgIdByAssetId("asset_1")

if cfgId then
    print("配置ID:", cfgId)
    print("反向查资源ID:", Mod:GetAssetIdByCfg(1, cfgId))
end
```


## GetCustomAssetId [​](#getcustomassetid)

`Mod:GetCustomAssetId(objType, cfgId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objType: [**`number`**](../enums.md#lua_type) 对象类型（ObjType 枚举，需能映射到模组类型）；取值见[枚举参考 · `ObjType`](../enums.md#todev-objtype)（共 20 项，如 `ObjType.StatusEffect`）
  - cfgId: [**`number`**](../enums.md#lua_type) 配置ID（须为正数）

- 返回值及类型：
  - result: [**`string/nil`**](../enums.md#lua_type) 自定义资源ID（字符串）；非自定义资源或未命中时返回 nil

- 该方法的其他说明：
  获取自定义资源ID。objType 为对象类型、cfgId 须为正数；当 objType 为 Item 且该 cfgId 实为方块时改用 Block。仅当 `ModPackMgr:CheckIfCustomForLua` 判定为自定义资源时，经 `GetResIdByCfgId` 取得资源ID（字符串），否则返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取自定义资源ID
    local result = Mod:GetCustomAssetId(ObjType.Item, 1)
    print(result)
```


## GetCustomAssetIdByObjId [​](#getcustomassetidbyobjid)

`Mod:GetCustomAssetIdByObjId(objid, objType)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - objType: [**`number`**](../enums.md#lua_type) 对象类型（ObjType 枚举；Projectile/DropItem 会归并为 Item）；取值见[枚举参考 · `ObjType`](../enums.md#todev-objtype)（共 20 项，如 `ObjType.StatusEffect`）

- 返回值及类型：
  - result: [**`string/number/nil`**](../enums.md#lua_type) 自定义资源ID（字符串）；非自定义资源时返回对象 defID（number）；取不到对象返回 nil

- 该方法的其他说明：
  根据对象ID获取自定义资源ID。经 `Actor:GetActorByObjid` 取到对象后读取其 defID（Projectile/DropItem 类型改用 GetItemId 并归并到 Item），再走 GetCustomAssetId；非自定义资源时返回其 defID（number），取不到对象返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据对象ID获取自定义资源ID
    local result = Mod:GetCustomAssetIdByObjId(Player:GetHostUin(), ObjType.Item)
    print(result)
```

**返回值说明**：先在 `Service.Actor:GetActorByObjid` 取到对象并读取其 `defID`（当 `objType` 为 `Projectile`/`DropItem` 时改用 `GetItemId` 并把类型归并为 `Item`），再走 `GetCustomAssetId`：

- 属自定义资源 → 返回其资源ID（字符串）；
- 非自定义资源 → 返回对象自身的 `defID`（number）；
- 找不到对象或 `objid` 为空 → 返回 nil。

```lua
local assetId = Mod:GetCustomAssetIdByObjId(objId, ObjType.Item)
```

> ⚠️ 未登记于 DevApiCfg；返回可能是字符串资源ID或数字 defID，使用前请判空并注意区分。


## GetDefIdByCfg [​](#getdefidbycfg)

`Mod:GetDefIdByCfg(inputId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - inputId: [**`number`**](../enums.md#lua_type) 数值

- 返回值及类型：
  - result: [**`number/nil`**](../enums.md#lua_type) 配置ID；inputId 可转数字时返回该数字，否则按资源ID经 GetCfgIdByAssetId 转换

- 该方法的其他说明：
  根据配置获取配置ID。inputId 可转数字时直接返回该数字；否则当作资源ID经 `GetCfgIdByAssetId` 转换为配置ID；两者都取不到时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据配置获取配置ID
    local result = Mod:GetDefIdByCfg(1)
    print(result)
```

**说明**：先把 `inputId` 尝试 `tonumber` 转成数字，成功则直接返回该数字；否则把它当作资源ID（字符串）经 `GetCfgIdByAssetId` 转换为配置ID。

```lua
local defId = Mod:GetDefIdByCfg("assetId")  -- 资源ID -> 配置ID
local same  = Mod:GetDefIdByCfg(10001)      -- 数字原样返回
```

> ⚠️ 未登记于 DevApiCfg；两者都取不到时返回 nil。


## SetWeatherType [​](#setweathertype)

`Mod:SetWeatherType(wtype)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - wtype: [**`number`**](../enums.md#lua_type) 天气类型（GroupWeatherType 枚举）；取值见[枚举参考 · `GroupWeatherType`](../enums.md#cmpenv-groupweathertype)（共 12 项，如 `GroupWeatherType.ShineAndRain`）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 设置结果；ModPackMgr 不可用时直接返回 true

- 该方法的其他说明：
  设置天气类型。经 `ModPackMgr:setWeatherType` 设置房间天气，wtype 为 GroupWeatherType 枚举；ModPackMgr 不可用时返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
Mod:SetWeatherType(1)   -- 切换天气类型
```
