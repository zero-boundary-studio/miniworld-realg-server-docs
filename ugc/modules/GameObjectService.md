# GameObject 对象创建接口

> **realG 环境调用方式**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。
> 在 realG 中，请把调用前缀 `GameObject:` 替换为 `ServiceEnv.GameObject:`（推荐，带框架包装与限频/日志）；也可用未包装的 `Service.GameObject:`。
> 方法签名末尾的参数列表、返回值、说明与示例均保持官方 UGC 环境写法，参数语义不变。

---


> 本页方法**签名以 3.0 引擎源码 `services/GameObjectService.lua` 为准**；**说明优先采用官方 Wiki**，官方未收录的接口由源码推断生成。
> **调用前缀**：`GameObject` （即源码中的 `local GameObject = {}` 类）。
> 说明来源约定：标注「（来源：官方 Wiki）」的为官方文档原文；标注「由源码推断」的为基于引擎源码的推断，请以游戏内实际表现为准。

本类共提取 **21** 个公开方法（其中 **7** 个有官方 Wiki 说明）。

> API 可用性（DevApiCfg）：可调用 **9** ｜ 🔒 仅 services **5** ｜ 🚫 未登记 **7**。
> 调用限制（DevApiCfg）：🔐 白名单 **0** ｜ ⏱ 限频 **0** ｜ 🔁 同步参数/重发 **0**（逐条写在每个接口的「调用限制」里）。
> 标记说明：**无标记** = 登记于 `devServices`，组件脚本可直接调用；🔒 = 仅在 `services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）；🚫 = `services` / `devServices` 均未登记；🔐 = 带 `[DevApiRType.WhiteList]` 白名单限制（需命中白名单才可调用）；⏱ = 带 `TimeLimit` / `Uin_TimeLimit` 限频。标记可叠加，如 `🔒🔐`、`🔐⏱`。

## 方法列表

| 方法 | 简介 |
| --- | --- |
| [FindBlockObject](#findblockobject) | 📘 根据方块类型ID查找方块类别对象 |
| [FindBlockObjectForInternal](#findblockobjectforinternal) 🔒 | 💡 查找方块对象内部 |
| [FindGameObject](#findgameobject) 🚫 | 💡 查找游戏对象 |
| [FindObject](#findobject) | 📘 根据ID查找游戏对象 |
| [GetObjectPrefab](#getobjectprefab) | 📘 获取对象的预制ID及对象类型（掉落物、投掷物、生物等可用） |
| [GetObjInstanceID](#getobjinstanceid) | 💡 获取对象实例ID |
| [GetObjType](#getobjtype) 🔒 | 💡 获取对象类型 |
| [FindPlanet](#findplanet) | 💡 按星球ID查找星球对象 |
| [FindUIObject](#finduiobject) | 📘 根据ID查找UI游戏对象 |
| [GetWorld](#getworld) 🔒 | 💡 获取世界 |
| [GetWorldObject](#getworldobject) 🚫 | 💡 获取世界对象 |
| [PushCustomEvent](#pushcustomevent) 🔒 | 💡 压入自定义事件 |
| [CreateEditActor](#createeditactor) 🚫 | 💡 创建角色 |
| [CreateEditEmptyActor](#createeditemptyactor) 🔒 | 💡 创建空角色 |
| [CreateGameObject](#creategameobject) 🚫 | 💡 创建游戏对象 |
| [CreateGameObjectDefault](#creategameobjectdefault) 🚫 | 💡 创建游戏对象默认 |
| [CreatePrefab](#createprefab) | 📘 在指定位置按类型与预制ID创建多个对象，返回对象列表，可用GetId()获取每个 |
| [CreatePrefabInst](#createprefabinst) | 📘 在指定世界坐标使用预制体ID创建单个对象，可通过GetId()获取objId |
| [CreatePrefabInstObject](#createprefabinstobject) 🚫 | 💡 创建预制体实例对象 |
| [CreatePrefabObject](#createprefabobject) 🚫 | 💡 创建预制体对象 |
| [Destroy](#destroy) | 📘 销毁指定ID的游戏对象（玩家、方块、世界、UI对象不可删除） |

## 详细接口

## FindBlockObject [​](#findblockobject)

`GameObject:FindBlockObject(id)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - id: [**`number / string`**](../enums.md#lua_type) 方块类型ID

- 返回值及类型：
  - obj: [**`object`**](../enums.md#lua_type) 方块类别对象；未找到返回nil

- 该方法的其他说明：
  根据方块类型ID查找方块类别对象  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 方块对象接口只能查找到编辑过的方块或是自定义的方块

--获取方块类型对象(场景中至少有个方块才能获取到)

local blockObj = GameObject:FindBlockObject("r0_7495946400275515402_23048") 

if blockObj then

    print("找到方块对象")

end
```


## FindBlockObjectForInternal [​](#findblockobjectforinternal)

`GameObject:FindBlockObjectForInternal(id)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - id: [**`number/string`**](../enums.md#lua_type) 方块类型ID（数字）或资源ID字符串

- 返回值及类型：
  - result: [**`object`**](../enums.md#lua_type) 方块游戏对象（原始对象，不做虚拟对象包装）；仅对编辑过的方块或自定义方块有效，未找到返回 nil

- 该方法的其他说明：
  查找方块对象内部。传入数字时先经 Mod:GetCustomAssetId 解析为自定义资源ID，再调用 GameObjectMgr:GetBlockObject 取方块对象（返回原始对象，不做虚拟对象包装）。与 FindBlockObject 相同，仅对编辑过的方块或自定义方块有效；未找到返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 查找方块对象内部
    local result = GameObject:FindBlockObjectForInternal("r0_7495946400275515402_23048")
    print(result)
```

**说明**

查找方块对象的内部实现：传入数字时先经 `Mod:GetCustomAssetId(ObjType.Block, id)` 解析为自定义资源ID，再调用 `GameObjectMgr:GetBlockObject(id)` 取方块对象。**返回原始方块对象（不做虚拟对象包装）**，与 `FindBlockObject`（返回虚拟游戏对象）区分。

**参数说明**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `id` | number/string | 方块类型ID（数字）或资源ID字符串 |

```lua
-- 仅能查找到编辑过的方块或自定义方块
local blockObj = GameObject:FindBlockObjectForInternal(23048)
```

> ⚠️ 未登记于 DevApiCfg；与 `FindBlockObject` 相同，仅对**编辑过/自定义方块**有效，未找到返回 nil。


## FindGameObject [​](#findgameobject)

`GameObject:FindGameObject(id)`

- **API 信息**：🚫 未注入全局服务（`DevApiCfg.services` / `devServices` 均未登记）

- 参数及类型：
  - id: [**`number/string`**](../enums.md#lua_type) ID

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 返回获取到的游戏对象（类型：number）

- 该方法的其他说明：
  查找游戏对象。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 查找游戏对象
    local result = GameObject:FindGameObject(1)
    print(result)
```


## FindObject [​](#findobject)

`GameObject:FindObject(id)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - id: [**`number / string`**](../enums.md#lua_type) 游戏对象唯一标识

- 返回值及类型：
  - obj: [**`object`**](../enums.md#lua_type) 游戏对象；未找到返回nil

- 该方法的其他说明：
  根据ID查找游戏对象  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local uiObj = GameObject:FindObject("7482986899365911542-22886")

if uiObj then

    print("找到ui界面对象")

end

local hostUin = Player:GetHostUin()

local player = GameObject:FindObject(hostUin)

if player then

    print("找到玩家对象")

end
```


## GetObjectPrefab [​](#getobjectprefab)

`GameObject:GetObjectPrefab(objId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objId: [**`number`**](../enums.md#lua_type) 对象ID

- 返回值及类型：
  - id: [**`number / string`**](../enums.md#lua_type) 预制ID
  - num: [**`number`**](../enums.md#lua_type) 对象类型(多返回值)；失败返回nil；取值见[枚举参考 · `ObjType`](../enums.md#todev-objtype)（共 20 项，如 `ObjType.StatusEffect`）

- 该方法的其他说明：
  获取对象的预制ID及对象类型（掉落物、投掷物、生物等可用）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local id,num = GameObject:GetObjectPrefab(objId)
```


## GetObjInstanceID [​](#getobjinstanceid)

`GameObject:GetObjInstanceID(uuid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - uuid: [**`number`**](../enums.md#lua_type) 对象 uuid（1 开头为区域实例、2 开头为坐标实例）

- 返回值及类型：
  - result: [**`table/number/nil`**](../enums.md#lua_type) 区域实例ID（数字）、坐标表 {x=,y=,z=}、或原样返回的 uuid；uuid 非 number 时返回 nil

- 返回表字段：

  按 `uuid` 除以 `10000000` 取整后的类型值分类返回（`uuid` 非 number 返回 `nil`）：

  | 类型值 | 返回 |
  | --- | --- |
  | `1` | 区域实例 ID（转 `Area:GetObjInstanceID` 查表，number） |
  | `2` | **坐标表** `{ x, y, z }`（引擎坐标除以 100，单位：格） |
  | 其他 | 原样返回传入的 `uuid` |

  ```lua
  local id = GameObject:GetObjInstanceID(uuid)

  if type(id) == "table" then
      print(id.x, id.y, id.z)
  else
      print(id)
  end
  ```

- 该方法的其他说明：
  获取对象实例ID。先按 uuid 除以 10000000 取整判断类型：为 1 时转调 Area:GetObjInstanceID 返回区域实例ID；为 2 时经 PosManager:getXYZByUUID 把坐标转成 {x=,y=,z=} 表返回；其它情况原样返回 uuid。uuid 非数字时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取对象实例ID
    local result = GameObject:GetObjInstanceID(0)
    print(result)
```

**说明**

获取对象实例ID。先按 `math.floor(uuid / 10000000)` 判断实例类型：

| itype | 处理 |
| --- | --- |
| `1` | 转调 `Area:GetObjInstanceID(uuid)` 返回区域实例ID（数字） |
| `2` | 经 `PosManager:getXYZByUUID` 把坐标转成 `{x=,y=,z=}` 表（各分量已除以 100）返回 |
| 其它 | 原样返回 `uuid` |

**参数说明**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `uuid` | number | 对象 uuid（如迷你号/实体 ID） |

> ⚠️ `uuid` 非 number 时直接返回 nil；返回值可能为**数字、坐标表或原 uuid**。


## GetObjType [​](#getobjtype)

`GameObject:GetObjType(objId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objId: [**`number`**](../enums.md#lua_type) 对象 ID

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 返回获取到的对象类型（类型：number）；取值见[枚举参考 · `ObjType`](../enums.md#todev-objtype)（共 20 项，如 `ObjType.StatusEffect`）

- 该方法的其他说明：
  获取对象类型。内部先经 FindGameObject 按 objId 取游戏对象，再调用其 GetObjType 返回对象类型（ObjType 数值）。未找到对象时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取对象类型
    local result = GameObject:GetObjType(Player:GetHostUin())
    print(result)
```

**说明**

获取对象类型：先经 `FindGameObject(objId)` 取游戏对象，再调用其 `GetObjType()` 返回对象类型（`ObjType` 数值）。

```lua
local objType = GameObject:GetObjType(Player:GetHostUin())
```

> ⚠️ 未找到对象时返回 nil。


## FindPlanet [​](#findplanet)

`GameObject:FindPlanet(id)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - id: [**`number/string`**](../enums.md#lua_type) 星球ID（数字）或资源ID字符串

- 返回值及类型：
  - result: [**`object`**](../enums.md#lua_type) 星球的虚拟游戏对象；未找到返回 nil

- 该方法的其他说明：
  按星球ID查找星球对象。传入字符串时先经 Mod:GetCfgIdByAssetId 解析为配置ID，再调用 GameObjectMgr:GetPlanetObject 取星球对象并返回其虚拟游戏对象。未找到返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 按星球ID查找星球对象
    local result = GameObject:FindPlanet(0)
    print(result)
```

**说明**

按星球ID查找星球对象并返回其**虚拟游戏对象**：传入字符串时先经 `Mod:GetCfgIdByAssetId(id)` 解析为配置ID，再调用 `GameObjectMgr:GetPlanetObject(id)`。

**参数说明**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `id` | number/string | 星球ID（数字）或资源ID字符串 |

```lua
local planet = GameObject:FindPlanet(WorldId)
if planet then
    print("找到星球对象")
end
```

> ⚠️ 未找到星球返回 nil。


## FindUIObject [​](#finduiobject)

`GameObject:FindUIObject(id)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - id: [**`number / string`**](../enums.md#lua_type) UI对象唯一标识

- 返回值及类型：
  - obj: [**`object`**](../enums.md#lua_type) UI游戏对象；未找到返回nil

- 该方法的其他说明：
  根据ID查找UI游戏对象  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local obj = GameObject:FindUIObject(id)
```


## GetWorld [​](#getworld)

`GameObject:GetWorld()`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`object`**](../enums.md#lua_type) 世界的虚拟游戏对象；世界对象不存在返回 nil

- 该方法的其他说明：
  获取世界。从 GameObjectMgr 取世界对象并返回其虚拟游戏对象。世界对象不存在时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取世界
    GameObject:GetWorld()
```

**说明**

获取世界：从 `GameObjectMgr` 取世界对象并返回其**虚拟游戏对象**。

```lua
local world = GameObject:GetWorld()
```

> ⚠️ 未登记于 DevApiCfg；世界对象不存在时返回 nil。


## GetWorldObject [​](#getworldobject)

`GameObject:GetWorldObject()`

- **API 信息**：🚫 未注入全局服务（`DevApiCfg.services` / `devServices` 均未登记）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`any`**](../enums.md#lua_type) 返回获取到的世界对象（类型：any）

- 该方法的其他说明：
  获取世界对象。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取世界对象
    GameObject:GetWorldObject()
```


## PushCustomEvent [​](#pushcustomevent)

`GameObject:PushCustomEvent(event, ...)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - event: [**`string`**](../enums.md#lua_type) 自定义事件名
  - ...: [**`any`**](../enums.md#lua_type) 随事件一并压入的可变参数

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) （无返回值）

- 该方法的其他说明：
  压入自定义事件。初始化完成且 event 非空时，把事件名与可变参数转交 GameObjectMgr:PushCustomEvent 处理。无返回值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 压入自定义事件
    GameObject:PushCustomEvent("myEvent", ...)
```

**说明**

压入自定义事件：初始化完成且 `event` 非空时，把事件名与可变参数转交 `GameObjectMgr:PushCustomEvent(event, ...)` 处理。

**参数说明**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `event` | string | 自定义事件名 |
| `...` | any | 随事件一并压入的可变参数 |

```lua
GameObject:PushCustomEvent("myEvent", 1, "arg")
```

> ⚠️ 无返回值；未初始化或事件名为空时不执行。


## CreateEditActor [​](#createeditactor)

`GameObject:CreateEditActor(objectType, copyId, fromPrefab, itemid)`

- **API 信息**：🚫 未注入全局服务（`DevApiCfg.services` / `devServices` 均未登记）

- 参数及类型：
  - objectType: [**`number`**](../enums.md#lua_type) 类型/枚举；取值见[枚举参考 · `ObjType`](../enums.md#todev-objtype)（共 20 项，如 `ObjType.StatusEffect`）
  - copyId: [**`number`**](../enums.md#lua_type) ID/类型
  - fromPrefab: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)
  - itemid: [**`number/string`**](../enums.md#lua_type) 道具ID

- 返回值及类型：
  - result: [**`any`**](../enums.md#lua_type) 返回创建出的角色（失败为 nil）

- 该方法的其他说明：
  创建角色。内部通过调用 `SGFramework:CreateActor`、`ItemDefCsv:get` 等接口完成。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 创建角色
    local result = GameObject:CreateEditActor(ObjType.StatusEffect, 1, false, 11203)
    print(result)
```


## CreateEditEmptyActor [​](#createeditemptyactor)

`GameObject:CreateEditEmptyActor()`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`any`**](../enums.md#lua_type) 返回创建出的空角色（失败为 nil）

- 该方法的其他说明：
  创建空角色。调用 SGFramework:CreateActor 创建一个不保存进区块的空角色，并把对象类型设为 ObjType.Empty。返回创建出的空角色对象，创建失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 创建空角色
    GameObject:CreateEditEmptyActor()
```

**说明**

创建一个**空角色**：内部经 `SGFramework:CreateActor("", 0, -1, true, false, true)` 创建，设置 `SetNeedSaveInChunk(false)`（不保存进区块），并把对象类型设为 `ObjType.Empty`。

| 返回 | 类型 | 说明 |
| --- | --- | --- |
| result | object | 创建出的空角色对象 |

```lua
local obj = GameObject:CreateEditEmptyActor()
if obj then
    print("空角色 objid:", obj:GetId())
end
```

> ⚠️ 未登记于 DevApiCfg（内部/隐藏接口）；创建失败返回 nil，请判空后使用。


## CreateGameObject [​](#creategameobject)

`GameObject:CreateGameObject(objectType, meshType, id, inprefab, mobDefId, parent)`

- **API 信息**：🚫 未注入全局服务（`DevApiCfg.services` / `devServices` 均未登记）

- 参数及类型：
  - objectType: [**`number`**](../enums.md#lua_type) 类型/枚举；取值见[枚举参考 · `ObjType`](../enums.md#todev-objtype)（共 20 项，如 `ObjType.StatusEffect`）
  - meshType: [**`number`**](../enums.md#lua_type) 类型/枚举
  - id: [**`number/string`**](../enums.md#lua_type) ID
  - inprefab: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)
  - mobDefId: [**`number`**](../enums.md#lua_type) 生物定义ID
  - parent: [**`table`**](../enums.md#lua_type) 表/数据

- 返回值及类型：
  - result: [**`any`**](../enums.md#lua_type) 返回创建出的游戏对象（失败为 nil）

- 该方法的其他说明：
  创建游戏对象。内部通过调用 `SGFramework:CreateActor`、`SGFramework:CreateCreature`、`SGFramework:CreateArea`、`SGFramework:CreatePos` 等接口完成。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 创建游戏对象
    local parent = {
        -- 该表直接透传给引擎原生接口，源码未暴露字段；请按实际需求填写
    }
    local result = GameObject:CreateGameObject(ObjType.StatusEffect, 0, 1, true, 3400, parent)
    print(result)
```


## CreateGameObjectDefault [​](#creategameobjectdefault)

`GameObject:CreateGameObjectDefault(objectType, meshType, copyId)`

- **API 信息**：🚫 未注入全局服务（`DevApiCfg.services` / `devServices` 均未登记）

- 参数及类型：
  - objectType: [**`number`**](../enums.md#lua_type) 类型/枚举；取值见[枚举参考 · `ObjType`](../enums.md#todev-objtype)（共 20 项，如 `ObjType.StatusEffect`）
  - meshType: [**`number`**](../enums.md#lua_type) 类型/枚举
  - copyId: [**`number`**](../enums.md#lua_type) ID/类型

- 返回值及类型：
  - result: [**`any`**](../enums.md#lua_type) 返回创建出的游戏对象默认（失败为 nil）

- 该方法的其他说明：
  创建游戏对象默认。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 创建游戏对象默认
    local result = GameObject:CreateGameObjectDefault(ObjType.StatusEffect, 0, 1)
    print(result)
```


## CreatePrefab [​](#createprefab)

`GameObject:CreatePrefab(objectType, prefabId, x, y, z, num, trigger, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objectType: [**`number`**](../enums.md#lua_type) 对象类型(ObjType) ObjType；取值见[枚举参考 · `ObjType`](../enums.md#todev-objtype)（共 20 项，如 `ObjType.StatusEffect`）
  - prefabId: [**`number / string`**](../enums.md#lua_type) 类型ID或预制ID
  - x: [**`number`**](../enums.md#lua_type) X坐标
  - y: [**`number`**](../enums.md#lua_type) Y坐标
  - z: [**`number`**](../enums.md#lua_type) Z坐标
  - num: [**`number`**](../enums.md#lua_type) 数量(可选)
  - trigger: [**`boolean`**](../enums.md#lua_type) 是否触发事件(可选)
  - worldId: [**`number`**](../enums.md#lua_type) 星球ID(可选)

- 返回值及类型：
  - objids: [**`table`**](../enums.md#lua_type) 创建对象列表(安全对象)；失败返回nil

- 返回表字段：

  返回**创建成功的对象数组**（一个都没创建成功时返回 `nil`）：

  | 下标 | 类型 | 说明 |
  | --- | --- | --- |
  | `[1..n]` | table | 虚拟 GameObject（`GetVirGameObject()` 的结果），数量不超过 `num` |

  ```lua
  local objs = GameObject:CreatePrefab(ObjType.Mob, 3400, 0, 50, 0, 1, true, 0)
  if objs then
      for _, obj in ipairs(objs) do print(obj) end
  end
  ```

- 该方法的其他说明：
  在指定位置按类型与预制ID创建多个对象，返回对象列表，可用GetId()获取每个对象的objId  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local objs = GameObject:CreatePrefab(
    1,       -- objectType 对象类型
    1001,    -- prefabId 预制体ID
    0, 50, 0,-- 坐标
    1,       -- num 数量
    false,   -- trigger 是否触发创建事件
    0        -- worldId
)

if objs then
    for _, objid in ipairs(objs) do
        print("创建对象:", objid)
    end
end
```


## CreatePrefabInst [​](#createprefabinst)

`GameObject:CreatePrefabInst(prefabId, worldId, x, y, z, trigger)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - prefabId: [**`string`**](../enums.md#lua_type) 预制体ID
  - worldId: [**`number`**](../enums.md#lua_type) 星球ID(可选)
  - x: [**`number`**](../enums.md#lua_type) X坐标
  - y: [**`number`**](../enums.md#lua_type) Y坐标
  - z: [**`number`**](../enums.md#lua_type) Z坐标
  - trigger: [**`boolean`**](../enums.md#lua_type) 是否触发事件(可选)

- 返回值及类型：
  - obj: [**`object`**](../enums.md#lua_type) 创建的游戏对象；失败返回nil

- 该方法的其他说明：
  在指定世界坐标使用预制体ID创建单个对象，可通过GetId()获取objId  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 创建场景中对象类型预制

local obj = GameObject:CreatePrefabInst("r1_7482990429829028854_22890", WorldId, 10,8,10)

if obj then

    local hpCmp = obj:GetComponent("HP") -- 获取血量组件

    if hpCmp then

        hpCmp.hp = 120 -- 设置血量

    end

    print("创建预制成功")

end
```


## CreatePrefabInstObject [​](#createprefabinstobject)

`GameObject:CreatePrefabInstObject(prefabId, worldId, x, y, z, trigger)`

- **API 信息**：🚫 未注入全局服务（`DevApiCfg.services` / `devServices` 均未登记）

- 参数及类型：
  - prefabId: [**`number`**](../enums.md#lua_type) 预制体ID
  - worldId: [**`number`**](../enums.md#lua_type) 星球/世界id(默认当前主机所在星球)
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量
  - trigger: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)

- 返回值及类型：
  - result: [**`nil/number`**](../enums.md#lua_type) 返回创建出的预制体实例对象（失败为 nil）

- 该方法的其他说明：
  创建预制体实例对象。内部通过调用 `UgcAssetMgr:CreatePrefabInst`、`WCoord:new_local` 等接口完成。注意：涉及遍历或批量处理；当条件不满足时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 创建预制体实例对象
    local result = GameObject:CreatePrefabInstObject(1001, 0, 0, 0, 0, true)
    print(result)
```


## CreatePrefabObject [​](#createprefabobject)

`GameObject:CreatePrefabObject(objectType, prefabId, x, y, z, num, trigger, worldId, isVir, isNotReturnData, isOnlyId)`

- **API 信息**：🚫 未注入全局服务（`DevApiCfg.services` / `devServices` 均未登记）

- 参数及类型：
  - objectType: [**`number`**](../enums.md#lua_type) 类型/枚举；取值见[枚举参考 · `ObjType`](../enums.md#todev-objtype)（共 20 项，如 `ObjType.StatusEffect`）
  - prefabId: [**`number`**](../enums.md#lua_type) 预制体ID
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量
  - num: [**`number`**](../enums.md#lua_type) 数量
  - trigger: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)
  - worldId: [**`number`**](../enums.md#lua_type) 星球/世界id(默认当前主机所在星球)
  - isVir: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)
  - isNotReturnData: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)
  - isOnlyId: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)

- 返回值及类型：
  - result: [**`boolean/nil/table`**](../enums.md#lua_type) 返回创建出的预制体对象（失败为 nil）

- 返回表字段：

  返回**创建成功的对象数组**（失败返回 `nil`；`isNotReturnData = true` 时改返回 `true` / `nil`）：

  | 下标 | 类型 | 说明 |
  | --- | --- | --- |
  | `[1..n]` | table / number | `isOnlyId = true` 时为对象 ID（number）；`isVir = true`（默认）时为虚拟 GameObject；`isVir = false` 时为真实 GameObject |

  `ObjType.DropItem` / `ObjType.Projectile` 分支只创建单个对象，返回 `{ 对象 }`（或 `{ 对象ID }`）。

  ```lua
  local objs = GameObject:CreatePrefabObject(ObjType.Mob, 3400, 0, 50, 0, 1, true, 0)
  if objs then
      for _, obj in ipairs(objs) do print(obj) end
  end
  ```

- 该方法的其他说明：
  创建预制体对象。内部通过调用 `World:GetWorldId`、`Mod:GetCfgIdByAssetId`、`World:SpawnItem`、`World:SpawnProjectile`、`ModPackMgr:GetResIdByCfgId`、`DefMgr:getMonsterDef` 等接口完成。注意：涉及遍历或批量处理；当条件不满足时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local obj = GameObject:CreatePrefabObject(
    1, 1001, 0, 50, 0, 1, false, 0,
    false,   -- isVir 是否虚拟对象
    false,   -- isNotReturnData
    false    -- isOnlyId
)

if obj then
    print("创建成功")
end
```


## Destroy [​](#destroy)

`GameObject:Destroy(objId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objId: [**`number / string`**](../enums.md#lua_type) 对象ID

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否删除成功

- 该方法的其他说明：
  销毁指定ID的游戏对象（玩家、方块、世界、UI对象不可删除）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local objid = nil

local obj = GameObject:CreatePrefabInst("r1_7482990429829028854_22890", nil, 10,8,10) --创建一个生物

if obj then

    -- 删除对象

    objid = obj:GetId()

    GameObject:Destroy(objid)

    -- obj:Destroy() 对象的也可以直接调用Destroy删除

end
```
