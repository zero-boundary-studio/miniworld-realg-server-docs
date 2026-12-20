# Area 区域接口

> **realG 环境调用方式**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。
> 在 realG 中，请把调用前缀 `Area:` 替换为 `ServiceEnv.Area:`（推荐，带框架包装与限频/日志）；也可用未包装的 `Service.Area:`。
> 方法签名末尾的参数列表、返回值、说明与示例均保持官方 UGC 环境写法，参数语义不变。

---


> 本页方法**签名以 3.0 引擎源码 `services/AreaService.lua` 为准**；**说明优先采用官方 Wiki**，官方未收录的接口由源码推断生成。
> **调用前缀**：`Area` （即源码中的 `local Area = {}` 类）。
> 说明来源约定：标注「（来源：官方 Wiki）」的为官方文档原文；标注「由源码推断」的为基于引擎源码的推断，请以游戏内实际表现为准。

本类共提取 **42** 个公开方法（其中 **29** 个有官方 Wiki 说明）。

> API 可用性（DevApiCfg）：可调用 **30** ｜ 🔒 仅 services **11** ｜ 🚫 未登记 **1**。
> 调用限制（DevApiCfg）：🔐 白名单 **0** ｜ ⏱ 限频 **0** ｜ 🔁 同步参数/重发 **0**（逐条写在每个接口的「调用限制」里）。
> 标记说明：**无标记** = 登记于 `devServices`，组件脚本可直接调用；🔒 = 仅在 `services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）；🚫 = `services` / `devServices` 均未登记；🔐 = 带 `[DevApiRType.WhiteList]` 白名单限制（需命中白名单才可调用）；⏱ = 带 `TimeLimit` / `Uin_TimeLimit` 限频。标记可叠加，如 `🔒🔐`、`🔐⏱`。

## 方法列表

| 方法 | 简介 |
| --- | --- |
| [GetActorsByTags](#getactorsbytags) 🔒 | 💡 按标签匹配获取范围内的角色 |
| [GetAllCreaturesInAreaRange](#getallcreaturesinarearange) | 📘 获取指定位置范围内的所有生物对象ID列表 |
| [GetAllObjsInAreaRangByTypes](#getallobjsinarearangbytypes) 🔒 | 💡 按对象类型索引列表获取范围内全部对象 |
| [GetAllObjsInAreaRange](#getallobjsinarearange) | 📘 获取指定位置范围内指定类型的所有对象ID列表 |
| [GetAllObjsInAreaRangeByObjTypes](#getallobjsinarearangebyobjtypes) 🔒 | 💡 按对象类型列表获取范围内全部对象 |
| [GetAllPlayersInAreaRange](#getallplayersinarearange) | 📘 获取指定位置范围内的所有玩家对象ID列表 |
| [GetAreaBlockTypes](#getareablocktypes) | 📘 获取指定区域内所有不同的方块类型ID列表 |
| [GetAreaByPos](#getareabypos) 🔒 | 💡 查找包含指定坐标的区域 |
| [GetAreaCenter](#getareacenter) | 📘 获取指定区域的中心点坐标位置 |
| [GetAreaCreatures](#getareacreatures) | 📘 获取指定区域内的所有生物对象ID列表，注意当帧创建的生物无法获取 |
| [GetAreaPlayers](#getareaplayers) | 📘 获取指定区域内的所有玩家对象ID列表 |
| [GetAreaRectLength](#getarearectlength) | 📘 获取指定区域在三个轴向上的长度尺寸 |
| [GetAreaRectRange](#getarearectrange) | 📘 获取指定区域的边界范围，返回起始坐标、结束坐标和所在星球ID |
| [GetAreaUuidByObjId](#getareauuidbyobjid) | 📘 根据区域对象ID获取对应的区域唯一标识符(uuid) |
| [GetBlockNum](#getblocknum) | 📘 统计指定区域内指定类型方块的数量 |
| [GetObjInstanceID](#getobjinstanceid) 🚫 | 💡 获取对象实例ID |
| [GetPosOffset](#getposoffset) 🔒 | 💡 计算两坐标逐分量相加得到的新坐标 |
| [GetRandomAirPos](#getrandomairpos) | 📘 在指定位置范围内随机获取一个空气方块的坐标位置 |
| [GetRandomPos](#getrandompos) | 📘 在指定区域内随机获取一个坐标位置 |
| [CheckRangeCanPlace](#checkrangecanplace) | 📘 检查指定位置范围内是否可以放置指定类型的方块 |
| [GetRelativeActors](#getrelativeactors) | 📘 获取指定位置范围内与指定玩家具有特定关系的角色对象，返回数量和ID列表 |
| [CloneAreaBlock](#cloneareablock) | 📘 将指定区域内的方块复制到目标位置的另一个区域 |
| [CreateAreaPrefab](#createareaprefab) | 📘 创建区域预制体对象，设置区域大小和位置，返回区域对象和对象ID |
| [CloneAreaRange](#clonearearange) | 📘 将指定位置范围内的方块复制到目标位置的另一个区域，支持指定操作类型 |
| [CreateAreaRect](#createarearect) 🔒 | 💡 以「底部中心坐标 + 尺寸」创建矩形区域 |
| [CreateAreaRectByLen](#createarearectbylen) | 💡 以「底部中心坐标 + 各轴长度」创建矩形区域 |
| [CreateAreaRectByRange](#createarearectbyrange) | 📘 根据起始和结束坐标创建矩形区域，通过范围定义区域边界 |
| [ClearAllBlock](#clearallblock) | 📘 清空指定区域内的所有方块，可指定方块类型和最大清除数量，支持触发事件 |
| [DestroyAllBlock](#destroyallblock) | 📘 破坏指定区域内的方块，可指定方块类型、销毁数量、是否掉落物品和是否触发事件 |
| [ClearAllBlockAreaRange](#clearallblockarearange) | 📘 清空指定位置范围内的方块，可指定方块类型和是否触发事件 |
| [DestroyArea](#destroyarea) | 📘 销毁指定ID的区域，释放区域资源 |
| [DestroyBlockAreaRange](#destroyblockarearange) 🔒 | 💡 销毁指定坐标范围内的方块 |
| [DestroyRangeBlock](#destroyrangeblock) 🔒 | 💡 销毁坐标范围内指定方块并按其掉落物品 |
| [ExpandArea](#expandarea) 🔒 | 💡 沿 x/y/z 方向扩展指定区域的尺寸 |
| [OffsetArea](#offsetarea) 🔒 | 💡 将指定区域整体按 x/y/z 偏移平移 |
| [ReplaceAreaBlock](#replaceareablock) | 📘 将区域内指定类型的方块替换为新的方块类型，支持设置朝向和颜色 |
| [ReplaceAreaRangeBlock](#replacearearangeblock) | 📘 将指定位置范围内的源方块类型替换为目标方块类型，支持设置朝向和是否包括空气方块 |
| [BlockInArea](#blockinarea) | 📘 检测指定区域内是否存在指定类型的方块 |
| [BlockInAreaRange](#blockinarearange) 🔒 | 💡 检测指定坐标范围内是否存在指定类型的方块 |
| [FillBlockAreaRange](#fillblockarearange) | 📘 用指定方块填充位置范围，支持设置朝向、颜色和填充类型，分帧处理当前帧无法操作填充 |
| [ObjInArea](#objinarea) | 📘 检测指定对象是否位于指定区域内 |
| [PosInArea](#posinarea) | 📘 检测指定位置坐标是否位于指定区域内 |

## 详细接口

## GetActorsByTags [​](#getactorsbytags)

`Area:GetActorsByTags(posbeg, posend, tags, actortype, mathcmode, bexactmatch, worldId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - posbeg: [**`table`**](../enums.md#lua_type) 坐标表{x=,y=,z=}
  - posend: [**`table`**](../enums.md#lua_type) 坐标表{x=,y=,z=}
  - tags: [**`table`**](../enums.md#lua_type) 标签数组（字符串列表）
  - actortype: [**`number`**](../enums.md#lua_type) 角色类别 ObjType（Player / Mob / Role）；取值见[枚举参考 · `ObjType`](../enums.md#todev-objtype)（共 20 项，如 `ObjType.StatusEffect`）
  - mathcmode: [**`number`**](../enums.md#lua_type) 标签匹配模式；取值见[枚举参考 · `MatchMode`](../enums.md#cmpenv-matchmode)（共 2 项，如 `MatchMode.Any`）
  - bexactmatch: [**`boolean`**](../enums.md#lua_type) 是否精确匹配
  - worldId: [**`number`**](../enums.md#lua_type) 星球/世界id(默认当前主机所在星球)

- 参数结构说明：

  **`tags`**

  `tags` 为标签字符串数组，配合 `mathcmode` 决定匹配规则：

  | 下标 | 类型 | 说明 |
  | --- | --- | --- |
  | `[1..n]` | string | 对象标签（由 `Actor:AddTags` 添加） |

  `mathcmode`：`0` = 命中任意一个即可，`1` = 需全部命中；`bexactmatch` 为 `true` 时标签需完全相等。

  ```lua
  local num, ids = Area:GetActorsByTags(
      { x = 0, y = 0, z = 0 }, { x = 30, y = 30, z = 30 }, { "Boss", "Flying" }, 1, 0, true, 0)
  ```

- 返回值及类型：
  - result: [**`number/table`**](../enums.md#lua_type) 依次返回 匹配数量、对象ID列表（多返回值）；条件不满足时返回 nil

- 返回表字段：

  返回两个值：匹配数量 + 对象 ID 数组（无匹配返回 `nil`）：

  ```lua
  local num, ids = Area:GetActorsByTags({ x = 0, y = 0, z = 0 }, { x = 30, y = 30, z = 30 },
      { "Boss" }, 1, 0, true, 0)
  ```

- 该方法的其他说明：
  按标签匹配获取范围内的角色。tags 为标签数组，actortype 指定角色类别（Player/Mob/Role），mathcmode 为匹配模式、bexactmatch 为是否精确匹配；返回匹配数量与对象ID列表，条件不满足时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local posbeg = { x = 0, y = 0, z = 0 }
local posend = { x = 30, y = 30, z = 30 }

local num, ids = Area:GetActorsByTags(posbeg, posend, { "Boss" }, 1, 0, true, 0)
print("命中对象数:", num)

if ids then
    for _, objid in ipairs(ids) do
        print(objid)
    end
end
```

**说明**

按标签向量匹配范围内的角色，返回 **多返回值**：匹配数量 `num` 与对象ID列表 `objs`。

| 参数 | 说明 |
| --- | --- |
| `tags` | 标签数组（字符串） |
| `actortype` | 角色类别 `ObjType`：`Player` / `Mob` / `Role` |
| `mathcmode` | 匹配模式 |
| `bexactmatch` | 是否精确匹配 |

> ⚠️ `actortype` 仅接受上述三类；标签为空或不匹配时返回 nil。


## GetAllCreaturesInAreaRange [​](#getallcreaturesinarearange)

`Area:GetAllCreaturesInAreaRange(posbeg, posend, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - posbeg: [**`table`**](../enums.md#lua_type) 起始位置
  - posend: [**`table`**](../enums.md#lua_type) 末点位置
  - worldId: [**`number`**](../enums.md#lua_type) 星球id(默认当前主机所在星球)

- 返回值及类型：
  - objids: [**`table`**](../enums.md#lua_type) 对象ID组

- 返回表字段：

  返回范围内的**生物对象 ID 数组**：

  ```lua
  local objids = Area:GetAllCreaturesInAreaRange({ x = 0, y = 0, z = 0 }, { x = 20, y = 20, z = 20 }, 0)
  ```

- 该方法的其他说明：
  获取指定位置范围内的所有生物对象ID列表  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local posBeg, posEnd = Area:GetAreaRectRange(areaId)

local creatures = Area:GetAllCreaturesInAreaRange(posBeg, posEnd, WorldId)
```


## GetAllObjsInAreaRangByTypes [​](#getallobjsinarearangbytypes)

`Area:GetAllObjsInAreaRangByTypes(posbeg, posend, objtypeidxs)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - posbeg: [**`table`**](../enums.md#lua_type) 坐标表{x=,y=,z=}
  - posend: [**`table`**](../enums.md#lua_type) 坐标表{x=,y=,z=}
  - objtypeidxs: [**`number/table`**](../enums.md#lua_type) 对象类型索引（或索引数组）；由 AreaManager:GetAreaObjIndex 取得；取值见[枚举参考 · `ObjType`](../enums.md#todev-objtype)（共 20 项，如 `ObjType.StatusEffect`）

- 返回值及类型：
  - result: [**`table/nil`**](../enums.md#lua_type) 范围内指定类型索引的对象ID列表；失败时返回 nil

- 返回表字段：

  返回指定类型索引对象的 ID 数组（参数无效返回 `nil`）：

  ```lua
  local objids = Area:GetAllObjsInAreaRangByTypes({ x = 0, y = 0, z = 0 }, { x = 20, y = 20, z = 20 }, { 1 })
  ```

- 该方法的其他说明：
  按对象类型索引列表获取范围内全部对象。objtypeidxs 为对象类型索引（由 AreaManager:GetAreaObjIndex 取得）；经底层 areaApi 读取，失败时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 按对象类型索引列表获取范围内全部对象
    local result = Area:GetAllObjsInAreaRangByTypes({ x = 0, y = 0, z = 0 }, { x = 10, y = 10, z = 10 }, 0)
    print(result)
```

**说明**

方法名中的 **`Rang` 为源码原拼写（少一个 e）**，勿误写成 `Range`。按对象类型索引（`objtypeidxs`，可由 `AreaManager:GetAreaObjIndex` 取得）取回范围内对象。

> ⚠️ 走底层 `areaApi:getAllObjsInAreaRangByTypes`，失败返回 nil。若只需按 `ObjType` 取对象，优先使用 `GetAllObjsInAreaRangeByObjTypes`。


## GetAllObjsInAreaRange [​](#getallobjsinarearange)

`Area:GetAllObjsInAreaRange(posbeg, posend, objtype, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - posbeg: [**`table`**](../enums.md#lua_type) 起始位置
  - posend: [**`table`**](../enums.md#lua_type) 末点位置
  - objtype: [**`number`**](../enums.md#lua_type) 对象类型(ObjType) ObjType；取值见[枚举参考 · `ObjType`](../enums.md#todev-objtype)（共 20 项，如 `ObjType.StatusEffect`）
  - worldId: [**`number`**](../enums.md#lua_type) 星球id(默认当前主机所在星球)

- 返回值及类型：
  - objids: [**`table`**](../enums.md#lua_type) 对象ID组

- 返回表字段：

  返回范围内的**对象 ID 数组**（索引从 1 开始）：

  | 下标 | 类型 | 说明 |
  | --- | --- | --- |
  | `[1..n]` | number | 对象 ID / 玩家 Uin |

  ```lua
  local objids = Area:GetAllObjsInAreaRange({ x = 0, y = 0, z = 0 }, { x = 20, y = 20, z = 20 }, 1, 0)
  for _, objid in ipairs(objids or {}) do print(objid) end
  ```

- 该方法的其他说明：
  获取指定位置范围内指定类型的所有对象ID列表  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 获取区域中的全部玩家

local posBeg, posEnd = Area:GetAreaRectRange(areaId)

local objects = Area:GetAllObjsInAreaRange(posBeg, posEnd, ObjType.Player, WorldId)
```


## GetAllObjsInAreaRangeByObjTypes [​](#getallobjsinarearangebyobjtypes)

`Area:GetAllObjsInAreaRangeByObjTypes(posbeg, posend, objtypes, worldId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - posbeg: [**`table`**](../enums.md#lua_type) 坐标表{x=,y=,z=}
  - posend: [**`table`**](../enums.md#lua_type) 坐标表{x=,y=,z=}
  - objtypes: [**`table`**](../enums.md#lua_type) 对象类型值数组（ObjType 列表）；取值见[枚举参考 · `ObjType`](../enums.md#todev-objtype)（共 20 项，如 `ObjType.StatusEffect`）
  - worldId: [**`number`**](../enums.md#lua_type) 星球/世界id(默认当前主机所在星球)

- 参数结构说明：

  **`objtypes`**

  `objtypes` 为对象类型数组，仅返回这些类型的对象：

  | 下标 | 类型 | 说明 |
  | --- | --- | --- |
  | `[1..n]` | number | 对象类型枚举值（见 `ObjType` 等） |

  ```lua
  local objids = Area:GetAllObjsInAreaRangeByObjTypes(
      { x = 0, y = 0, z = 0 }, { x = 20, y = 20, z = 20 }, { 1, 2 }, 0)
  ```

- 返回值及类型：
  - result: [**`table/nil`**](../enums.md#lua_type) 范围内指定类型的对象ID列表；条件不满足时返回 nil

- 返回表字段：

  返回指定类型对象的 ID 数组（失败返回 `nil`）：

  ```lua
  local objids = Area:GetAllObjsInAreaRangeByObjTypes(
      { x = 0, y = 0, z = 0 }, { x = 20, y = 20, z = 20 }, { 1, 2 }, 0)
  ```

- 该方法的其他说明：
  按对象类型列表获取范围内全部对象。objtypes 为 ObjType 值数组（如 {ObjType.Player}），worldId 缺省当前星球；返回对象ID列表，条件不满足时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 按对象类型列表获取范围内全部对象
    local result = Area:GetAllObjsInAreaRangeByObjTypes({ x = 0, y = 0, z = 0 }, { x = 10, y = 10, z = 10 }, {ObjType.Player}, 0)
    print(result)
```


## GetAllPlayersInAreaRange [​](#getallplayersinarearange)

`Area:GetAllPlayersInAreaRange(posbeg, posend, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - posbeg: [**`table`**](../enums.md#lua_type) 起始位置
  - posend: [**`table`**](../enums.md#lua_type) 末点位置
  - worldId: [**`number`**](../enums.md#lua_type) 星球id(默认当前主机所在星球)

- 返回值及类型：
  - objids: [**`table`**](../enums.md#lua_type) 对象ID组

- 返回表字段：

  返回范围内的**玩家 Uin 数组**：

  ```lua
  local uins = Area:GetAllPlayersInAreaRange({ x = 0, y = 0, z = 0 }, { x = 20, y = 20, z = 20 }, 0)
  print(uins and #uins or 0)
  ```

- 该方法的其他说明：
  获取指定位置范围内的所有玩家对象ID列表  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local posbeg = { x = 0, y = 0, z = 0 }
local posend = { x = 20, y = 20, z = 20 }

local objids = Area:GetAllPlayersInAreaRange(posbeg, posend, 0)

if objids then
    print("范围内玩家数:", #objids)

    for _, uin in ipairs(objids) do
        print("玩家:", uin)
    end
end
```


## GetAreaBlockTypes [​](#getareablocktypes)

`Area:GetAreaBlockTypes(areaid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - areaid: [**`number`**](../enums.md#lua_type) 区域ID

- 返回值及类型：
  - ids: [**`table`**](../enums.md#lua_type) 方块类型ID组

- 返回表字段：

  返回区域内方块类型 ID 数组（索引从 1 开始）：

  ```lua
  local ids = Area:GetAreaBlockTypes(1)
  ```

- 该方法的其他说明：
  获取指定区域内所有不同的方块类型ID列表  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 获取区域内所有方块类型

local blockTypes = Area:GetAreaBlockTypes(areaId)
```


## GetAreaByPos [​](#getareabypos)

`Area:GetAreaByPos(pos, worldId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - pos: [**`table`**](../enums.md#lua_type) 坐标 {x=,y=,z=}
  - worldId: [**`number`**](../enums.md#lua_type) 星球/世界id(默认当前主机所在星球)

- 返回值及类型：
  - result: [**`table/boolean`**](../enums.md#lua_type) 命中的区域信息；未找到或参数无效时返回 false

- 该方法的其他说明：
  查找包含指定坐标的区域。pos 为 {x=,y=,z=}，worldId 缺省当前星球；返回命中的区域信息，未找到或参数无效时返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 查找包含指定坐标的区域
    local result = Area:GetAreaByPos({x=0, y=0, z=0}, 0)
    print(result)
```


## GetAreaCenter [​](#getareacenter)

`Area:GetAreaCenter(areaid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - areaid: [**`number`**](../enums.md#lua_type) 区域ID

- 返回值及类型：
  - pos: [**`table`**](../enums.md#lua_type) 区域中心位置

- 返回表字段：

  返回区域中心坐标：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `x` / `y` / `z` | number | 中心点世界坐标 |

  ```lua
  local pos = Area:GetAreaCenter(1)
  print(pos and pos.x)
  ```

- 该方法的其他说明：
  获取指定区域的中心点坐标位置  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 获取区域中心点

local centerPos = Area:GetAreaCenter(areaId)
```


## GetAreaCreatures [​](#getareacreatures)

`Area:GetAreaCreatures(areaid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - areaid: [**`number`**](../enums.md#lua_type) 区域唯一ID

- 返回值及类型：
  - objids: [**`table`**](../enums.md#lua_type) 生物ID组

- 返回表字段：

  返回区域内的**生物对象 ID 数组**（区域不存在返回 `nil`）：

  | 下标 | 类型 | 说明 |
  | --- | --- | --- |
  | `[1..n]` | number | 生物对象 ID（`ObjType.Mob`） |

  ```lua
  local objids = Area:GetAreaCreatures(1)
  for _, objid in ipairs(objids or {}) do print(objid) end
  ```

- 该方法的其他说明：
  获取指定区域内的所有生物对象ID列表，注意当帧创建的生物无法获取  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 获取区域内的所有生物

local creatures = Area:GetAreaCreatures(areaId)
```


## GetAreaPlayers [​](#getareaplayers)

`Area:GetAreaPlayers(areaid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - areaid: [**`number`**](../enums.md#lua_type) 区域唯一ID

- 返回值及类型：
  - objids: [**`table`**](../enums.md#lua_type) 玩家ID组

- 返回表字段：

  返回区域内的**玩家对象 ID 数组**（区域不存在返回 `nil`）：

  | 下标 | 类型 | 说明 |
  | --- | --- | --- |
  | `[1..n]` | number | 玩家对象 ID（`ObjType.Player`） |

  ```lua
  local objids = Area:GetAreaPlayers(1)
  for _, objid in ipairs(objids or {}) do print(objid) end
  ```

- 该方法的其他说明：
  获取指定区域内的所有玩家对象ID列表  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 获取区域内所有玩家

local players = Area:GetAreaPlayers(areaId)
```


## GetAreaRectLength [​](#getarearectlength)

`Area:GetAreaRectLength(areaid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - areaid: [**`number`**](../enums.md#lua_type) 区域ID

- 返回值及类型：
  - lenx: [**`number`**](../enums.md#lua_type) x轴向长度
  - leny: [**`number`**](../enums.md#lua_type) y轴向长度
  - lenz: [**`number`**](../enums.md#lua_type) z轴向长度

- 该方法的其他说明：
  获取指定区域在三个轴向上的长度尺寸  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 获取矩形区域的长度

local lengthX, lengthY, lengthZ = Area:GetAreaRectLength(areaId)
```


## GetAreaRectRange [​](#getarearectrange)

`Area:GetAreaRectRange(areaid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - areaid: [**`number`**](../enums.md#lua_type) 区域ID

- 返回值及类型：
  - posBeg: [**`table`**](../enums.md#lua_type) 区域起始坐标
  - posEnd: [**`table`**](../enums.md#lua_type) 区域结束坐标
  - worldId: [**`number`**](../enums.md#lua_type) 星球id

- 返回表字段：

  返回三个值（不是单个表）：`posBeg`（区域起始坐标表）、`posEnd`（结束坐标表）、`worldId`（星球 ID）：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `posBeg.x/y/z` | number | 起始坐标 |
  | `posEnd.x/y/z` | number | 结束坐标 |

  ```lua
  local posBeg, posEnd, worldId = Area:GetAreaRectRange(1)
  print(posBeg.x, posEnd.x, worldId)
  ```

- 该方法的其他说明：
  获取指定区域的边界范围，返回起始坐标、结束坐标和所在星球ID  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 获取矩形区域的范围

local startPos, endPos = Area:GetAreaRectRange(areaId)
```


## GetAreaUuidByObjId [​](#getareauuidbyobjid)

`Area:GetAreaUuidByObjId(objId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objId: [**`number`**](../enums.md#lua_type) 区域对象ID

- 返回值及类型：
  - id: [**`number`**](../enums.md#lua_type) 区域uuid

- 该方法的其他说明：
  根据区域对象ID获取对应的区域唯一标识符(uuid)  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local id = Area:GetAreaUuidByObjId(objId)
```


## GetBlockNum [​](#getblocknum)

`Area:GetBlockNum(areaid, blockid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - areaid: [**`number`**](../enums.md#lua_type) 区域ID
  - blockid: [**`string / number`**](../enums.md#lua_type) 方块ID

- 返回值及类型：
  - num: [**`number`**](../enums.md#lua_type) 方块数量

- 该方法的其他说明：
  统计指定区域内指定类型方块的数量  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 获取区域内方块数量

local blockNum = Area:GetBlockNum(areaId, 202)
```


## GetObjInstanceID [​](#getobjinstanceid)

`Area:GetObjInstanceID(orginid)`

- **API 信息**：🚫 未注入全局服务（`DevApiCfg.services` / `devServices` 均未登记）

- 参数及类型：
  - orginid: [**`number`**](../enums.md#lua_type) 原始ID

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 返回获取到的对象实例ID（类型：number）

- 该方法的其他说明：
  获取对象实例ID。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取对象实例ID
    local result = Area:GetObjInstanceID(0)
    print(result)
```


## GetPosOffset [​](#getposoffset)

`Area:GetPosOffset(srcpos, dim)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - srcpos: [**`table`**](../enums.md#lua_type) 起始坐标 {x=,y=,z=}
  - dim: [**`table`**](../enums.md#lua_type) 偏移量 {x=,y=,z=}

- 参数结构说明：

  **`dim`**

  `dim` 为逐分量偏移量表，仅需给出要偏移的轴：

  | 键 | 类型 | 说明 |
  | --- | --- | --- |
  | `x` / `y` / `z` | number | 对应轴偏移量，缺省按 0 处理 |

  ```lua
  local pos = Area:GetPosOffset({ x = 0, y = 50, z = 0 }, { x = 1, y = 0, z = 1 })
  print(pos.x, pos.y, pos.z)   -- 1  50  1
  ```

- 返回值及类型：
  - result: [**`table/nil`**](../enums.md#lua_type) 逐分量相加得到的新坐标 {x=,y=,z=}；缺分量时返回 nil

- 返回表字段：

  返回逐分量相加后的新坐标（缺分量返回 `nil`）：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `x` / `y` / `z` | number | 偏移后的坐标 |

  ```lua
  local pos = Area:GetPosOffset({ x = 0, y = 50, z = 0 }, { x = 1, y = 0, z = 1 })
  ```

- 该方法的其他说明：
  计算两坐标逐分量相加得到的新坐标。srcpos 与 dim 均为含 x/y/z 的表，返回 {x=srcpos.x+dim.x, y=srcpos.y+dim.y, z=srcpos.z+dim.z}；任一参数缺分量时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local srcpos = { x = 0, y = 50, z = 0 }
local dim = { x = 1, y = 0, z = 1 }

local pos = Area:GetPosOffset(srcpos, dim)

if pos then
    print(string.format("偏移后坐标: %.1f, %.1f, %.1f", pos.x, pos.y, pos.z))
end
```


## GetRandomAirPos [​](#getrandomairpos)

`Area:GetRandomAirPos(posbeg, posend, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - posbeg: [**`table`**](../enums.md#lua_type) 区域起始位置
  - posend: [**`table`**](../enums.md#lua_type) 区域结束位置
  - worldId: [**`number`**](../enums.md#lua_type) 星球id(默认当前主机所在星球)

- 返回值及类型：
  - pos: [**`table`**](../enums.md#lua_type) 随机空气位置(x,y,z)

- 返回表字段：

  返回范围内随机空气位置：

  ```lua
  local pos = Area:GetRandomAirPos({ x = 0, y = 50, z = 0 }, { x = 20, y = 60, z = 20 }, 0)
  ```

- 该方法的其他说明：
  在指定位置范围内随机获取一个空气方块的坐标位置  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 获取区域内随机空气位置

local posBeg, posEnd = Area:GetAreaRectRange(areaId)

local pos = Area:GetRandomAirPos(posBeg, posEnd, WorldId)
```


## GetRandomPos [​](#getrandompos)

`Area:GetRandomPos(areaid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - areaid: [**`number`**](../enums.md#lua_type) 区域ID

- 返回值及类型：
  - pos: [**`table`**](../enums.md#lua_type) 随机坐标

- 返回表字段：

  返回区域内随机坐标：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `x` / `y` / `z` | number | 随机点坐标 |

  ```lua
  local pos = Area:GetRandomPos(1)
  ```

- 该方法的其他说明：
  在指定区域内随机获取一个坐标位置  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 获取区域内随机位置

local pos = Area:GetRandomPos(areaId)
```


## CheckRangeCanPlace [​](#checkrangecanplace)

`Area:CheckRangeCanPlace(posbeg, posend, blockid, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - posbeg: [**`table`**](../enums.md#lua_type) 区域起始位置
  - posend: [**`table`**](../enums.md#lua_type) 区域结束位置
  - blockid: [**`string / number`**](../enums.md#lua_type) 方块ID
  - worldId: [**`number`**](../enums.md#lua_type) 星球id(默认当前主机所在星球)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否可以放置方块

- 该方法的其他说明：
  检查指定位置范围内是否可以放置指定类型的方块  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local startPos = {x = x + 5, y = y, z = z}

local endPos = {x = x + 6, y = y + 2, z = z + 1}

-- 检查范围是否可以放置

local result = Area:CheckRangeCanPlace(startPos, endPos, 105, WorldId)
```


## GetRelativeActors [​](#getrelativeactors)

`Area:GetRelativeActors(posbeg, posend, uin, relativing, actortype, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - posbeg: [**`table`**](../enums.md#lua_type) 区域起始位置
  - posend: [**`table`**](../enums.md#lua_type) 区域结束位置
  - uin: [**`number`**](../enums.md#lua_type) 玩家ID
  - relativing: [**`number`**](../enums.md#lua_type) 关系类型(RelativeCampType) RelativeCampType；取值见[枚举参考 · `RelativeCampType`](../enums.md#cmpenv-relativecamptype)（共 4 项，如 `RelativeCampType.Friendly`）
  - actortype: [**`number`**](../enums.md#lua_type) 角色(ObjType) ObjType；取值见[枚举参考 · `ObjType`](../enums.md#todev-objtype)（共 20 项，如 `ObjType.StatusEffect`）
  - worldId: [**`number`**](../enums.md#lua_type) 星球id(默认当前主机所在星球)

- 返回值及类型：
  - num: [**`number`**](../enums.md#lua_type) 数量
  - ids: [**`table`**](../enums.md#lua_type) ID数组

- 返回表字段：

  返回两个值：数量 + 对象 ID 数组：

  ```lua
  local num, ids = Area:GetRelativeActors({ x = 0, y = 0, z = 0 }, { x = 20, y = 20, z = 20 },
      Player:GetHostUin(), true, 1, 0)
  ```

- 该方法的其他说明：
  获取指定位置范围内与指定玩家具有特定关系的角色对象，返回数量和ID列表  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local posBeg, posEnd = Area:GetAreaRectRange(areaId)

local num, objs = Area:GetRelativeActors(posBeg, posEnd, Player:GetHostUin(), RelativeCampType.Friendly, ObjType.Mob, WorldId)
```


## CloneAreaBlock [​](#cloneareablock)

`Area:CloneAreaBlock(areaid, pos)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - areaid: [**`number`**](../enums.md#lua_type) 区域唯一ID
  - pos: [**`table`**](../enums.md#lua_type) 目标起始位置

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  将指定区域内的方块复制到目标位置的另一个区域  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 克隆区域内的方块

local isSuccess = Area:CloneAreaBlock(areaId, {x = x + 10, y = y, z = z - 10})
```


## CreateAreaPrefab [​](#createareaprefab)

`Area:CreateAreaPrefab(pos, size, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - pos: [**`table`**](../enums.md#lua_type) 区域底部中心位置
  - size: [**`table`**](../enums.md#lua_type) 区域大小
  - worldId: [**`number`**](../enums.md#lua_type) 星球id(默认当前主机所在星球)

- 返回值及类型：
  - obj: [**`table`**](../enums.md#lua_type) 区域对象
  - id: [**`number`**](../enums.md#lua_type) 区域对象ID

- 该方法的其他说明：
  创建区域预制体对象，设置区域大小和位置，返回区域对象和对象ID  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 在玩家位置下方上创建一个20*20*20 尺寸的区域对象， 玩家在整个区域包围盒底面正中心

local area = Area:CreateAreaPrefab({x = x, y = y, z = z}, {x = 21, y = 21, z = 21}, WorldId)

--区域对象也是对象，可以挂载组件等

if area then

    local areaId = area:GetId() -- 获取区域对象的id

    -- area:AddComponent("组件id")

end

local startPos, endPos = Area:GetAreaRectRange(area:GetId())
```


## CloneAreaRange [​](#clonearearange)

`Area:CloneAreaRange(posbeg, posend, deststartpos, itype, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - posbeg: [**`table`**](../enums.md#lua_type) 起始位置
  - posend: [**`table`**](../enums.md#lua_type) 末点位置
  - deststartpos: [**`table`**](../enums.md#lua_type) 目标起始位置
  - itype: [**`number`**](../enums.md#lua_type) 操作类型；取值见[枚举参考 · `AreaCloneType`](../enums.md#cmpenv-areaclonetype)（共 4 项，如 `AreaCloneType.ExcludeAir`）
  - worldId: [**`number`**](../enums.md#lua_type) 星球id(默认当前主机所在星球)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 操作是否成功

- 该方法的其他说明：
  将指定位置范围内的方块复制到目标位置的另一个区域，支持指定操作类型  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local stPos = {x = x - 10, y = y, z = z - 10}

local ePos = {x = x + 10, y = y + 10, z = z + 10}

-- 克隆区域范围

local isSuccess = Area:CloneAreaRange(stPos, ePos, {x = x + 10, y = y, z = z - 10}, nil, WorldId)
```


## CreateAreaRect [​](#createarearect)

`Area:CreateAreaRect(pos, dim, btmp, worldId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - pos: [**`table`**](../enums.md#lua_type) 区域底部中心坐标 {x=,y=,z=}
  - dim: [**`table`**](../enums.md#lua_type) 区域尺寸 {x=,y=,z=}
  - btmp: [**`boolean`**](../enums.md#lua_type) 是否临时区域（缺省 true）
  - worldId: [**`number`**](../enums.md#lua_type) 星球/世界id(默认当前主机所在星球)

- 参数结构说明：

  **`dim`**

  `dim` 为区域尺寸表（各轴长度，单位：格）：

  | 键 | 类型 | 说明 |
  | --- | --- | --- |
  | `x` | number | X 轴长度（须 > 0） |
  | `y` | number | Y 轴高度（须 > 0） |
  | `z` | number | Z 轴长度（须 > 0） |

  ```lua
  local area = Area:CreateAreaRect({ x = 0, y = 50, z = 0 }, { x = 10, y = 5, z = 10 }, false, 0)
  ```

- 返回值及类型：
  - result: [**`table/number`**](../enums.md#lua_type) 创建出的区域对象或区域ID；pos/dim 非表或星球无效时返回 false

- 返回表字段：

  返回**区域对象（table）或区域 ID（number）**，失败返回 `false`；后续可用 `Area:GetAreaCenter` / `Area:GetAreaPlayers` 等按该返回值查询：

  ```lua
  local area = Area:CreateAreaRect({ x = 0, y = 50, z = 0 }, { x = 10, y = 10, z = 10 }, false, 0)
  ```

- 该方法的其他说明：
  以「底部中心坐标 + 尺寸」创建矩形区域。pos 为底部中心 {x=,y=,z=}、dim 为尺寸 {x=,y=,z=}，btmp 缺省为 true（临时区域），worldId 缺省当前星球；返回创建结果，pos/dim 非表或星球无效时返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local area = Area:CreateAreaRect(
    { x = 0, y = 50, z = 0 },      -- pos 起点
    { x = 10, y = 10, z = 10 },    -- dim 长宽高
    false,                          -- btmp 是否创建临时区域
    0                               -- worldId（0 = 当前世界）
)

if area ~= false then
    print("区域中心:", Area:GetAreaCenter(area))
end
```


## CreateAreaRectByLen [​](#createarearectbylen)

`Area:CreateAreaRectByLen(pos, lenx, leny, lenz, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - pos: [**`table`**](../enums.md#lua_type) 区域底部中心坐标 {x=,y=,z=}
  - lenx: [**`number`**](../enums.md#lua_type) x 轴向长度
  - leny: [**`number`**](../enums.md#lua_type) y 轴向长度
  - lenz: [**`number`**](../enums.md#lua_type) z 轴向长度
  - worldId: [**`number`**](../enums.md#lua_type) 星球/世界id(默认当前主机所在星球)

- 返回值及类型：
  - result: [**`table/number`**](../enums.md#lua_type) 创建出的区域对象或区域ID；失败时返回 false（与 CreateAreaRect 一致）

- 该方法的其他说明：
  以「底部中心坐标 + 各轴长度」创建矩形区域。pos 为底部中心 {x=,y=,z=}，lenx/leny/lenz 为三轴长度，worldId 缺省当前星球；内部转调 CreateAreaRect，返回值与之一致。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 以「底部中心坐标 + 各轴长度」创建矩形区域
    local result = Area:CreateAreaRectByLen({x=0, y=0, z=0}, 10, 10, 10, 0)
    print(result)
```


## CreateAreaRectByRange [​](#createarearectbyrange)

`Area:CreateAreaRectByRange(posBeg, posEnd, btmp, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - posBeg: [**`table`**](../enums.md#lua_type) 区域起始坐标
  - posEnd: [**`table`**](../enums.md#lua_type) 区域结束坐标
  - btmp: [**`boolean`**](../enums.md#lua_type) 是否是临时区域
  - worldId: [**`number`**](../enums.md#lua_type) 星球id(默认当前主机所在星球)

- 返回值及类型：
  - id: [**`number`**](../enums.md#lua_type) 区域ID

- 该方法的其他说明：
  根据起始和结束坐标创建矩形区域，通过范围定义区域边界  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 以玩家为底面中心位置 创建一个矩形区域，指定起始点和终点

local startPos = {x = x - 10, y = y , z = z - 10}

local endPos = {x = x + 10, y = y + 20, z = z + 10}

local areaId = Area:CreateAreaRectByRange(startPos, endPos, false, WorldId)
```


## ClearAllBlock [​](#clearallblock)

`Area:ClearAllBlock(areaid, blockid, num, btriggerevent)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - areaid: [**`number`**](../enums.md#lua_type) 区域唯一ID
  - blockid: [**`number / string`**](../enums.md#lua_type) 方块类型ID
  - num: [**`number`**](../enums.md#lua_type) 最大清除数量
  - btriggerevent: [**`boolean`**](../enums.md#lua_type) 是否触发事件(默认false)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  清空指定区域内的所有方块，可指定方块类型和最大清除数量，支持触发事件  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 清除区域内的所有201方块

local result = Area:ClearAllBlock(areaId, 201)
```


## DestroyAllBlock [​](#destroyallblock)

`Area:DestroyAllBlock(areaid, blockid, n, candrop, btriggerevent)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - areaid: [**`number`**](../enums.md#lua_type) 区域ID
  - blockid: [**`string / number`**](../enums.md#lua_type) 方块ID或资产ID
  - n: [**`number`**](../enums.md#lua_type) 销毁数量(不填或者0则全部销毁)
  - candrop: [**`boolean`**](../enums.md#lua_type) 是否掉落物品
  - btriggerevent: [**`boolean`**](../enums.md#lua_type) 是否触发事件

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 操作是否成功

- 该方法的其他说明：
  破坏指定区域内的方块，可指定方块类型、销毁数量、是否掉落物品和是否触发事件  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 销毁区域内的所有105方块

local result = Area:DestroyAllBlock(areaId, 105)
```


## ClearAllBlockAreaRange [​](#clearallblockarearange)

`Area:ClearAllBlockAreaRange(posbeg, posend, blockid, btriggerevent, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - posbeg: [**`table`**](../enums.md#lua_type) 起始位置
  - posend: [**`table`**](../enums.md#lua_type) 末点位置
  - blockid: [**`number / string`**](../enums.md#lua_type) 方块类型
  - btriggerevent: [**`boolean`**](../enums.md#lua_type) 是否触发事件
  - worldId: [**`number`**](../enums.md#lua_type) 星球id(默认当前主机所在星球)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  清空指定位置范围内的方块，可指定方块类型和是否触发事件  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local posBeg, posEnd = Area:GetAreaRectRange(areaId)

local result = Area:ClearAllBlockAreaRange(posBeg, posEnd, 205, nil, WorldId)
```


## DestroyArea [​](#destroyarea)

`Area:DestroyArea(areaid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - areaid: [**`number`**](../enums.md#lua_type) 区域ID

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  销毁指定ID的区域，释放区域资源  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 销毁区域

local result = Area:DestroyArea(areaId)
```


## DestroyBlockAreaRange [​](#destroyblockarearange)

`Area:DestroyBlockAreaRange(posbeg, posend, blockid, n, candrop, btriggerevent, worldId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - posbeg: [**`table`**](../enums.md#lua_type) 范围起始坐标 {x=,y=,z=}
  - posend: [**`table`**](../enums.md#lua_type) 范围结束坐标 {x=,y=,z=}
  - blockid: [**`number/string`**](../enums.md#lua_type) 方块类型ID或资源ID字符串
  - n: [**`number`**](../enums.md#lua_type) 销毁数量（0 表示全部）
  - candrop: [**`boolean`**](../enums.md#lua_type) 是否掉落物品（缺省 false）
  - btriggerevent: [**`boolean`**](../enums.md#lua_type) 是否触发事件
  - worldId: [**`number`**](../enums.md#lua_type) 星球/世界id(默认当前主机所在星球)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否销毁成功；参数或星球无效时返回 false

- 该方法的其他说明：
  销毁指定坐标范围内的方块。按 blockid、数量 n 销毁，candrop 控制是否掉落物品、btriggerevent 控制是否触发事件，worldId 缺省当前星球；返回是否成功。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 销毁指定坐标范围内的方块
    local result = Area:DestroyBlockAreaRange({x=0, y=0, z=0}, {x=0, y=0, z=0}, 200, 0, false, false, 0)
    print(result)
```


## DestroyRangeBlock [​](#destroyrangeblock)

`Area:DestroyRangeBlock(posbeg, posend, blockid, n, dropCount, btriggerevent, worldId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - posbeg: [**`table`**](../enums.md#lua_type) 范围起始坐标 {x=,y=,z=}
  - posend: [**`table`**](../enums.md#lua_type) 范围结束坐标 {x=,y=,z=}
  - blockid: [**`number/string`**](../enums.md#lua_type) 方块类型ID或资源ID字符串
  - n: [**`number`**](../enums.md#lua_type) 销毁数量
  - dropCount: [**`number`**](../enums.md#lua_type) 掉落物品数量
  - btriggerevent: [**`boolean`**](../enums.md#lua_type) 是否触发事件
  - worldId: [**`number`**](../enums.md#lua_type) 星球/世界id(默认当前主机所在星球)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否销毁成功；参数或星球无效时返回 false

- 该方法的其他说明：
  销毁坐标范围内指定方块并按其掉落物品。posbeg/posend 为范围，blockid 为方块类型，n 为销毁数量、dropCount 为掉落数量，btriggerevent 控制是否触发事件；返回是否成功。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 销毁坐标范围内指定方块并按其掉落物品
    local result = Area:DestroyRangeBlock({x=0, y=0, z=0}, {x=0, y=0, z=0}, 200, 0, 0, false, 0)
    print(result)
```


## ExpandArea [​](#expandarea)

`Area:ExpandArea(areaid, x, y, z)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - areaid: [**`number`**](../enums.md#lua_type) 区域ID
  - x: [**`number`**](../enums.md#lua_type) x 方向扩展量（单位格）
  - y: [**`number`**](../enums.md#lua_type) y 方向扩展量（单位格）
  - z: [**`number`**](../enums.md#lua_type) z 方向扩展量（单位格）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否扩展成功；参数非法或区域不存在时返回 false

- 该方法的其他说明：
  沿 x/y/z 方向扩展指定区域的尺寸。areaid 为区域ID，x/y/z 为各方向扩展量（number）；成功返回 true，参数非法或区域不存在时返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 沿 x/y/z 方向扩展指定区域的尺寸
    local result = Area:ExpandArea(areaId, 0, 0, 0)
    print(result)
```

**说明**

沿 x/y/z 三轴扩展区域尺寸，x、y、z 同样为独立 number 参数（单位格），与 `OffsetArea`（整体平移）相互对应。

```lua
local ok = Area:ExpandArea(areaId, 2, 0, 2)
```

> ⚠️ 未登记于 DevApiCfg；参数非法或区域不存在时返回 false。


## OffsetArea [​](#offsetarea)

`Area:OffsetArea(areaid, x, y, z)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - areaid: [**`number`**](../enums.md#lua_type) 区域ID
  - x: [**`number`**](../enums.md#lua_type) x 轴偏移量（单位格）
  - y: [**`number`**](../enums.md#lua_type) y 轴偏移量（单位格）
  - z: [**`number`**](../enums.md#lua_type) z 轴偏移量（单位格）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否平移成功；参数非法或区域不存在时返回 false

- 该方法的其他说明：
  将指定区域整体按 x/y/z 偏移平移。areaid 为区域ID，x/y/z 为各轴偏移量（number）；成功返回 true，参数非法或区域不存在时返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 将指定区域整体按 x/y/z 偏移平移
    local result = Area:OffsetArea(areaId, 0, 0, 0)
    print(result)
```

**说明**

把区域沿 x/y/z 三轴整体平移。注意 **x、y、z 是三个独立的 number 参数**，而非 `{x=,y=,z=}` 坐标表。

```lua
local ok = Area:OffsetArea(areaId, 5, 0, -5)
```

> ⚠️ 未登记于 DevApiCfg；参数非 number 或区域不存在时返回 false。


## ReplaceAreaBlock [​](#replaceareablock)

`Area:ReplaceAreaBlock(areaid, srcblockid, destblockid, face, color)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - areaid: [**`number`**](../enums.md#lua_type) 区域唯一ID
  - srcblockid: [**`number / string`**](../enums.md#lua_type) 区域内的方块类型
  - destblockid: [**`number / string`**](../enums.md#lua_type) 替换的方块类型
  - face: [**`number`**](../enums.md#lua_type) 方块朝向；取值见[枚举参考 · `FaceDir`](../enums.md#cmpenv-facedir)（共 7 项，如 `FaceDir.NegX`）
  - color: [**`string / number`**](../enums.md#lua_type) 颜色

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  将区域内指定类型的方块替换为新的方块类型，支持设置朝向和颜色  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 替换区域内的方块, 200 替换为 203

local result = Area:ReplaceAreaBlock(areaId, 200, 203)  -- 将方块ID为1的替换为2
```


## ReplaceAreaRangeBlock [​](#replacearearangeblock)

`Area:ReplaceAreaRangeBlock(posbeg, posend, srcblockid, destblockid, face, inair, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - posbeg: [**`table`**](../enums.md#lua_type) 起始位置
  - posend: [**`table`**](../enums.md#lua_type) 末点位置
  - srcblockid: [**`number / string`**](../enums.md#lua_type) 方块类型
  - destblockid: [**`number / string`**](../enums.md#lua_type) 目标方块类型
  - face: [**`number`**](../enums.md#lua_type) 朝向；取值见[枚举参考 · `FaceDir`](../enums.md#cmpenv-facedir)（共 7 项，如 `FaceDir.NegX`）
  - inair: [**`boolean`**](../enums.md#lua_type) 是否包括空气方块
  - worldId: [**`number`**](../enums.md#lua_type) 星球id(默认当前主机所在星球)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 操作是否成功

- 该方法的其他说明：
  将指定位置范围内的源方块类型替换为目标方块类型，支持设置朝向和是否包括空气方块  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 替换区域范围内的方块

local posBeg, posEnd = Area:GetAreaRectRange(areaId)

local result = Area:ReplaceAreaRangeBlock(posBeg, posEnd, 202, 205, nil, nil, WorldId)
```


## BlockInArea [​](#blockinarea)

`Area:BlockInArea(areaid, blockid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - areaid: [**`number`**](../enums.md#lua_type) 区域ID
  - blockid: [**`number / string`**](../enums.md#lua_type) 方块类型ID

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否在区域内

- 该方法的其他说明：
  检测指定区域内是否存在指定类型的方块  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 检查指定位置的方块是否在区域内

local isInArea = Area:BlockInArea(areaId, 200)
```


## BlockInAreaRange [​](#blockinarearange)

`Area:BlockInAreaRange(blockid, posbeg, posend, worldId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - blockid: [**`number/string`**](../enums.md#lua_type) 方块类型ID或资源ID字符串
  - posbeg: [**`table`**](../enums.md#lua_type) 范围起始坐标 {x=,y=,z=}
  - posend: [**`table`**](../enums.md#lua_type) 范围结束坐标 {x=,y=,z=}
  - worldId: [**`number`**](../enums.md#lua_type) 星球/世界id(默认当前主机所在星球)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 范围内是否存在该方块；参数或星球无效时返回 false

- 该方法的其他说明：
  检测指定坐标范围内是否存在指定类型的方块。blockid 可传方块类型ID或资源ID字符串，posbeg/posend 为 {x=,y=,z=} 坐标范围，worldId 缺省为当前主机所在星球；参数或星球无效时返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 检测指定坐标范围内是否存在指定类型的方块
    local result = Area:BlockInAreaRange(200, {x=0, y=0, z=0}, {x=0, y=0, z=0}, 0)
    print(result)
```

**说明**

检测坐标范围内是否含指定方块。范围由两个 `{x=,y=,z=}` 坐标表给出；`blockid` 支持资源ID字符串（内部经 `Mod:GetCfgIdByAssetId` 转换为配置ID）。

> ⚠️ 本方法未在 DevApiCfg 注册；参数或星球无效时返回 false。


## FillBlockAreaRange [​](#fillblockarearange)

`Area:FillBlockAreaRange(posbeg, posend, blockid, face, color, switch, filltype, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - posbeg: [**`table`**](../enums.md#lua_type) 起始位置
  - posend: [**`table`**](../enums.md#lua_type) 末点位置
  - blockid: [**`number / string`**](../enums.md#lua_type) 方块类型
  - face: [**`number`**](../enums.md#lua_type) 朝向；取值见[枚举参考 · `FaceDir`](../enums.md#cmpenv-facedir)（共 7 项，如 `FaceDir.NegX`）
  - color: [**`string / number`**](../enums.md#lua_type) 颜色
  - switch: [**`boolean`**](../enums.md#lua_type) 是否开启
  - filltype: [**`number`**](../enums.md#lua_type) 填充类型(AreaFillType) AreaFillType；取值见[枚举参考 · `AreaFillType`](../enums.md#cmpenv-areafilltype)（共 2 项，如 `AreaFillType.Delete`）
  - worldId: [**`number`**](../enums.md#lua_type) 星球id(默认当前主机所在星球)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  用指定方块填充位置范围，支持设置朝向、颜色和填充类型，分帧处理当前帧无法操作填充的方块  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local startPos = {x = x + 5, y = y, z = z}

local endPos = {x = x + 6, y = y + 2, z = z + 1}

-- 填充区域内的方块

local result = Area:FillBlockAreaRange(startPos, endPos, 105, nil, nil, nil,nil, WorldId)
```


## ObjInArea [​](#objinarea)

`Area:ObjInArea(areaid, objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - areaid: [**`number`**](../enums.md#lua_type) 区域ID
  - objid: [**`number`**](../enums.md#lua_type) 对象ID

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否在区域内

- 该方法的其他说明：
  检测指定对象是否位于指定区域内  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 检查对象是否在区域内

local result = Area:ObjInArea(areaId, Player:GetHostUin())
```


## PosInArea [​](#posinarea)

`Area:PosInArea(areaid, pos, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - areaid: [**`number`**](../enums.md#lua_type) 区域唯一ID
  - pos: [**`table`**](../enums.md#lua_type) 位置(x|y|z)
  - worldId: [**`number`**](../enums.md#lua_type) 星球id(默认当前主机所在星球)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否在区域内

- 该方法的其他说明：
  检测指定位置坐标是否位于指定区域内  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 检查位置是否在区域内

local result = Area:PosInArea(areaId, {x = x, y = y, z = z}, WorldId)
```
