# Item 道具管理接口

> **realG 环境调用方式**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。
> 在 realG 中，请把调用前缀 `Item:` 替换为 `ServiceEnv.Item:`（推荐，带框架包装与限频/日志）；也可用未包装的 `Service.Item:`。
> 方法签名末尾的参数列表、返回值、说明与示例均保持官方 UGC 环境写法，参数语义不变。

---


> 本页方法**签名以 3.0 引擎源码 `services/Item.lua` 为准**；**说明优先采用官方 Wiki**，官方未收录的接口由源码推断生成。
> **调用前缀**：`Item` （即源码中的 `local Item = {}` 类）。
> 说明来源约定：标注「（来源：官方 Wiki）」的为官方文档原文；标注「由源码推断」的为基于引擎源码的推断，请以游戏内实际表现为准。

本类共提取 **97** 个公开方法（其中 **32** 个有官方 Wiki 说明）。

> API 可用性（DevApiCfg）：可调用 **45** ｜ 🔒 仅 services **52** ｜ 🚫 未登记 **0**。
> 调用限制（DevApiCfg）：🔐 白名单 **12** ｜ ⏱ 限频 **0** ｜ 🔁 同步参数/重发 **0**（逐条写在每个接口的「调用限制」里）。
> 标记说明：**无标记** = 登记于 `devServices`，组件脚本可直接调用；🔒 = 仅在 `services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）；🚫 = `services` / `devServices` 均未登记；🔐 = 带 `[DevApiRType.WhiteList]` 白名单限制（需命中白名单才可调用）；⏱ = 带 `TimeLimit` / `Uin_TimeLimit` 限频。标记可叠加，如 `🔒🔐`、`🔐⏱`。

## 方法列表

| 方法 | 简介 |
| --- | --- |
| [GetArrayCustomData](#getarraycustomdata) | 📘 读取道具实例自定义数组字段 |
| [SetArrayCustomData](#setarraycustomdata) | 📘 写入/覆盖道具实例自定义数组字段（会被序列化保存） |
| [GetArrayData](#getarraydata) 🔒 | 💡 获取道具实例指定 key 的自定义数组数据 |
| [SetArrayData](#setarraydata) 🔒 | 💡 设置道具实例指定 key 的自定义数组数据 |
| [GetArrayDataByGrid](#getarraydatabygrid) 🔒 | 💡 根据背包格子序号获取道具的自定义数组数据 |
| [SetArrayDataByGrid](#setarraydatabygrid) 🔒 | 💡 根据背包格子序号设置道具的自定义数组数据 |
| [GetAttr](#getattr) | 📘 获取道具属性 |
| [IsBindItem](#isbinditem) 🔐 | 💡 判断指定道具是否为绑定道具 |
| [GetBoolCustomData](#getboolcustomdata) | 📘 读取道具实例自定义布尔字段 |
| [SetBoolCustomData](#setboolcustomdata) | 📘 写入/覆盖道具实例自定义布尔字段 |
| [GetBoolData](#getbooldata) 🔒 | 💡 获取道具实例指定 key 的自定义布尔数据 |
| [SetBoolData](#setbooldata) 🔒 | 💡 设置道具实例指定 key 的自定义布尔数据 |
| [GetBoolDataByGrid](#getbooldatabygrid) 🔒 | 💡 根据背包格子序号获取道具的自定义布尔数据 |
| [SetBoolDataByGrid](#setbooldatabygrid) 🔒 | 💡 根据背包格子序号设置道具的自定义布尔数据 |
| [GetCraftDef](#getcraftdef) 🔒 | 💡 获取指定合成配方定义表 |
| [GetCraftDefByIndex](#getcraftdefbyindex) 🔒 | 💡 按序号获取合成配方定义表 |
| [GetCraftDefCount](#getcraftdefcount) 🔒 | 💡 获取当前合成配方定义总数 |
| [GetCraftIDNum](#getcraftidnum) | 📘 获取道具配方的数量 |
| [GetCraftMaterialAndNum](#getcraftmaterialandnum) | 📘 获取道具的配方材料和数量 |
| [GetCustomGunAttr](#getcustomgunattr) | 📘 获取自定义枪械的属性(仅自定义枪械有效) |
| [GetDropItemNum](#getdropitemnum) 🔒 | 💡 获取掉落物对象携带的道具数量 |
| [GetEquipBaseDesc](#getequipbasedesc) 🔒 | 💡 获取自定义装备的基础属性描述 |
| [GetEquipItemGridID](#getequipitemgridid) | 📘 根据装备道具ID计算其对应的装备栏网格索引 |
| [GetFacade](#getfacade) | 📘 获取道具类型外观 |
| [GetFoodAddFoodVal](#getfoodaddfoodval) 🔒 | 💡 获取食物道具恢复的饱食度数值 |
| [GetGridAttr](#getgridattr) | 📘 读取掉落物/投掷物的指定格子属性 |
| [SetGridAttr](#setgridattr) 🔒 | 💡 设置掉落物或投掷物的指定格子属性 |
| [GetGridIndexByInstId](#getgridindexbyinstid) 🔒 | 💡 根据道具实例ID获取其在玩家背包中的格子序号 |
| [GetGunAttr](#getgunattr) 🔒 | 💡 获取枪械实例指定属性值 |
| [GetGunAttrByGrid](#getgunattrbygrid) 🔒 | 💡 根据背包格子序号获取枪械实例属性 |
| [GetGunAttribute](#getgunattribute) | 📘 读取枪械道具实例属性（key 指定） |
| [GetGunBaseDesc](#getgunbasedesc) 🔐 | 💡 获取枪械基础属性描述 |
| [GetGunGridIndexInBackpack](#getgungridindexinbackpack) 🔒 | 💡 获取玩家背包中所有枪械所在的格子序号列表 |
| [GetGunInstIdInBackpack](#getguninstidinbackpack) 🔒 | 💡 获取玩家背包中所有枪械的实例ID列表 |
| [GetGunPrefabAttr](#getgunprefabattr) 🔒 | 💡 读取枪械实例的预制体（定义原始）属性值 |
| [GetGunPrefabAttrByGrid](#getgunprefabattrbygrid) 🔒 | 💡 根据背包格子序号读取枪械预制体属性 |
| [GetGunPrefabAttribute](#getgunprefabattribute) | 📘 读取枪预制属性（key 指定） |
| [GetInstIdByGridIndex](#getinstidbygridindex) 🔒 | 💡 根据玩家背包格子序号获取道具实例ID |
| [GetItemDesc](#getitemdesc) | 📘 获取道具描述 |
| [GetItemId](#getitemid) 🔒 | 💡 获取掉落物对象对应的道具ID |
| [GetItemIdByGrid](#getitemidbygrid) 🔒 | 💡 根据玩家背包格子序号获取道具ID |
| [GetItemIdByInstanceId](#getitemidbyinstanceid) | 📘 根据道具实例id获取道具ID；若存在自定义资源则使用自定义资源ID，否则使用原道 |
| [GetItemIdByInstId](#getitemidbyinstid) 🔒 | 💡 根据道具实例ID获取道具ID |
| [GetItemInstFacade](#getiteminstfacade) | 📘 根据道具实例id生成道具外观名 |
| [GetItemModelComp](#getitemmodelcomp) 🔐 | 💡 获取道具模型组件 |
| [GetItemName](#getitemname) | 📘 获取道具名称 |
| [GetItemStackMax](#getitemstackmax) 🔒 | 💡 获取指定道具的最大堆叠数量 |
| [GetItemType](#getitemtype) 🔒 | 💡 获取道具的类型枚举值 |
| [GetNumberCustomData](#getnumbercustomdata) | 📘 读取道具实例自定义数值字段 |
| [SetNumberCustomData](#setnumbercustomdata) | 📘 写入/覆盖道具实例自定义数值字段 |
| [GetNumberData](#getnumberdata) 🔒 | 💡 获取道具实例指定 key 的自定义数值数据 |
| [SetNumberData](#setnumberdata) 🔒 | 💡 设置道具实例指定 key 的自定义数值数据 |
| [GetNumberDataByGrid](#getnumberdatabygrid) 🔒 | 💡 根据背包格子序号获取道具的自定义数值数据 |
| [SetNumberDataByGrid](#setnumberdatabygrid) 🔒 | 💡 根据背包格子序号设置道具的自定义数值数据 |
| [GetObjCustomData](#getobjcustomdata) | 📘 读取道具实例自定义对象字段 |
| [SetObjCustomData](#setobjcustomdata) | 📘 写入/覆盖道具实例自定义对象字段（会被序列化保存） |
| [GetObjData](#getobjdata) 🔐 | 💡 获取对象数据 |
| [SetObjData](#setobjdata) 🔐 | 💡 设置对象数据 |
| [GetObjDataByGrid](#getobjdatabygrid) 🔐 | 💡 根据格子获取对象数据 |
| [SetObjDataByGrid](#setobjdatabygrid) 🔐 | 💡 根据格子设置对象数据 |
| [GetPrefabModelPart](#getprefabmodelpart) 🔒 | 💡 获取道具实例的预制体模型部位列表 |
| [GetPrefabModelPartByGrid](#getprefabmodelpartbygrid) 🔒 | 💡 根据背包格子序号获取道具的预制体模型部位列表 |
| [GetResIdByGrid](#getresidbygrid) 🔒 | 💡 根据玩家背包格子序号获取道具资源ID |
| [GetResIdByInstanceId](#getresidbyinstanceid) | 💡 根据道具实例ID获取其资源ID |
| [GetResIdByInstId](#getresidbyinstid) 🔒 | 💡 根据玩家与道具实例ID获取资源ID |
| [GetStringCustomData](#getstringcustomdata) | 📘 读取道具实例自定义字符串字段 |
| [SetStringCustomData](#setstringcustomdata) | 📘 写入/覆盖道具实例自定义字符串字段 |
| [GetStringData](#getstringdata) 🔒 | 💡 获取道具实例指定 key 的自定义字符串数据 |
| [SetStringData](#setstringdata) 🔒 | 💡 设置道具实例指定 key 的自定义字符串数据 |
| [GetStringDataByGrid](#getstringdatabygrid) 🔒 | 💡 根据背包格子序号获取道具的自定义字符串数据 |
| [SetStringDataByGrid](#setstringdatabygrid) 🔒 | 💡 根据背包格子序号设置道具的自定义字符串数据 |
| [GetTags](#gettags) | 📘 根据道具定义ID或道具预制ID获取标签组 |
| [GetToolBaseDesc](#gettoolbasedesc) 🔒 | 💡 获取工具/装备道具的基础属性描述表 |
| [GetToolType](#gettooltype) 🔒 | 💡 获取工具道具的类型枚举值 |
| [CreateBindItemInBackpack](#createbinditeminbackpack) 🔐 | 💡 在玩家背包中创建绑定道具 |
| [CreateGunInBackpack](#createguninbackpack) 🔒 | 💡 在玩家背包中创建枪械实例 |
| [CreateGunInWorld](#createguninworld) | 📘 在位置上创建枪械道具实例的掉落物 |
| [CreateItemInstInBackpack](#createiteminstinbackpack) 🔐 | 💡 在背包中创建道具实例 |
| [CreateItemInstInWorld](#createiteminstinworld) | 📘 在位置上创建道具实例的掉落物 |
| [AddModelPart](#addmodelpart) 🔒 | 💡 添加道具实例模型部位 |
| [AddModelPartByGrid](#addmodelpartbygrid) 🔒 | 💡 根据背包格子序号添加道具模型部位 |
| [AddSubModelPart](#addsubmodelpart) | 📘 给道具实例添加模型子部件；返回最终的部件名字；若界面依赖实例模型，需约0.5秒等 |
| [DeleteModelPart](#deletemodelpart) 🔒 | 💡 删除道具实例的指定模型部位 |
| [DeleteModelPartByGrid](#deletemodelpartbygrid) 🔒 | 💡 根据背包格子序号删除道具模型部位 |
| [DeleteSubModelPart](#deletesubmodelpart) | 📘 删除道具实例的指定模型子部件 |
| [PlayAct](#playact) 🔒 | 💡 让对象播放指定动作 |
| [ModifyGunAttr](#modifygunattr) 🔒 | 💡 修改枪械实例的指定属性 |
| [ModifyGunAttrByGrid](#modifygunattrbygrid) 🔒 | 💡 根据背包格子序号修改枪械实例属性 |
| [ModifyGunAttribute](#modifygunattribute) | 📘 通过道具实例id修改枪械属性（key 指定）；value 类型需与该属性枚举匹配 |
| [ModifyModelPart](#modifymodelpart) 🔒 | 💡 修改道具实例已有模型部位的属性 |
| [ModifyModelPartByGrid](#modifymodelpartbygrid) 🔒 | 💡 根据背包格子序号修改已有模型部位 |
| [ReplaceSubModelPart](#replacesubmodelpart) | 📘 修改/替换道具实例的指定模型子部件（通过子部件名、挂点等信息） |
| [EmpowerEquipOrGunForPlayer](#empowerequiporgunforplayer) 🔐 | 💡 为指定玩家的装备或枪械注入模组强化词条（gridIndex 为格子索引，data 为词条配置表） |
| [FreshPowerEquipOrGunForPlayer](#freshpowerequiporgunforplayer) 🔐 | 💡 刷新指定玩家装备或枪械的能量（按背包格子索引 gridIndex） |
| [LevelUpEquipOrGunForPlayer](#levelupequiporgunforplayer) 🔐 | 💡 升级指定玩家的装备或枪械（按背包格子索引 gridIndex） |
| [RandomItemID](#randomitemid) | 📘 在资源库里随机获取一个道具ID |
| [RandomProjectileID](#randomprojectileid) | 📘 在资源库里随机获取一个投掷物ID |

## 详细接口

## GetArrayCustomData [​](#getarraycustomdata)

`Item:GetArrayCustomData(instId, key)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - instId: [**`string`**](../enums.md#lua_type) 道具实例id
  - key: [**`string`**](../enums.md#lua_type) 键

- 返回值及类型：
  - value: [**`table / nil`**](../enums.md#lua_type) 值

- 返回表字段：

  返回该道具实例自定义数组槽中 `key` 对应的**普通 Lua 数组**（`jsonxxArray:toTable()`；无数据或参数非法返回 `nil`）：

  | 下标 | 类型 | 说明 |
  | --- | --- | --- |
  | `[1..n]` | any | 结构与顺序同写入时 `SetArrayCustomData` / `SetArrayData` 传入的数组 |

  ```lua
  local arr = Item:GetArrayCustomData(1, "buffs")
  for _, v in ipairs(arr or {}) do print(v) end
  ```

- 该方法的其他说明：
  读取道具实例自定义数组字段  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local value = Item:GetArrayCustomData(instId, key)
```


## SetArrayCustomData [​](#setarraycustomdata)

`Item:SetArrayCustomData(instId, key, value)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - instId: [**`string`**](../enums.md#lua_type) 道具实例id
  - key: [**`string`**](../enums.md#lua_type) 键
  - value: [**`table`**](../enums.md#lua_type) 数组

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  写入/覆盖道具实例自定义数组字段（会被序列化保存）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local bool = Item:SetArrayCustomData(instId, key, value)
```


## GetArrayData [​](#getarraydata)

`Item:GetArrayData(playerid, instId, key)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - instId: [**`string`**](../enums.md#lua_type) 道具实例ID
  - key: [**`string`**](../enums.md#lua_type) 自定义数据键名

- 返回值及类型：
  - result: [**`table/nil`**](../enums.md#lua_type) 自定义数组数据表；失败返回 nil

- 该方法的其他说明：
  获取道具实例指定 key 的自定义数组数据。先由 instId 换算出背包格子序号，再转调 GetArrayDataByGrid；成功返回经 jsonxxArray:toTable() 还原的数组表，失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取道具实例指定 key 的自定义数组数据
    local result = Item:GetArrayData(Player:GetHostUin(), "instId", "key")
    print(result)
```


## SetArrayData [​](#setarraydata)

`Item:SetArrayData(playerid, instId, key, value)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - instId: [**`string`**](../enums.md#lua_type) 道具实例ID
  - key: [**`string`**](../enums.md#lua_type) 自定义数据键名
  - value: [**`table`**](../enums.md#lua_type) 要写入的数组数据表

- 参数结构说明：

  **`value`**

  `value` 为普通数组（元素顺序会被保留）：

  ```lua
  Item:SetArrayData(Player:GetHostUin(), 1, "buffs", { 4001, 4002 })
  ```

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置道具实例指定 key 的自定义数组数据。先由 instId 换算出背包格子序号，再转调 SetArrayDataByGrid，value 须为 table。成功返回 true，失败返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()
local instId = 1

Item:SetArrayData(playerid, instId, "buffs", { 4001, 4002 })

local arr = Item:GetArrayData(playerid, instId, "buffs")

if arr then
    for i, v in ipairs(arr) do
        print(i, v)
    end
end
```


## GetArrayDataByGrid [​](#getarraydatabygrid)

`Item:GetArrayDataByGrid(playerid, gridIndex, key)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - gridIndex: [**`number`**](../enums.md#lua_type) 索引/列行号
  - key: [**`string`**](../enums.md#lua_type) 自定义数据键名

- 返回值及类型：
  - result: [**`table/nil`**](../enums.md#lua_type) 自定义数组数据表；失败返回 nil

- 该方法的其他说明：
  根据背包格子序号获取道具的自定义数组数据。经 _BeginModifyItemByGridIndex 定位格子，用 jsonxxArray 接收 GunSmithMgr:GetArrayData 并在成功后 toTable() 还原，最后 EndModifyItem。成功返回数组表，失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据背包格子序号获取道具的自定义数组数据
    local result = Item:GetArrayDataByGrid(Player:GetHostUin(), 0, "key")
    print(result)
```


## SetArrayDataByGrid [​](#setarraydatabygrid)

`Item:SetArrayDataByGrid(playerid, gridIndex, key, value)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - gridIndex: [**`number`**](../enums.md#lua_type) 索引/列行号
  - key: [**`string`**](../enums.md#lua_type) 自定义数据键名
  - value: [**`table`**](../enums.md#lua_type) 要写入的数组数据表

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  根据背包格子序号设置道具的自定义数组数据。校验 key 为字符串、value 为 table 后经 _BeginModifyItemByGridIndex 定位格子，用 jsonxxArray.toJsonxx 序列化并调用 GunSmithMgr:SetArrayData。成功返回 true，失败返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据背包格子序号设置道具的自定义数组数据
    local result = Item:SetArrayDataByGrid(Player:GetHostUin(), 0, "key", { 1, 2, 3 })
    print(result)
```


## GetAttr [​](#getattr)

`Item:GetAttr(itemid, attr)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - itemid: [**`number / string`**](../enums.md#lua_type) 道具ID
  - attr: [**`number`**](../enums.md#lua_type) 属性类型枚举(ItemAttr) ItemAttr；取值见[枚举参考 · `ItemAttr`](../enums.md#cmpenv-itemattr)（共 13 项，如 `ItemAttr.Attack`）

- 返回值及类型：
  - num: [**`number`**](../enums.md#lua_type) 属性值

- 该方法的其他说明：
  获取道具属性  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local itemid = 'r0_7495946400275515402_23048' --自定义道具

local stackmax = Item:GetAttr(itemid, ItemAttr.Stackmax)

if stackmax then

    print("获取堆叠最大数量", stackmax)

end
```


## IsBindItem [​](#isbinditem)

`Item:IsBindItem(itemid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_Item_IsBindItem"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - itemid: [**`number/string`**](../enums.md#lua_type) 道具ID

- 返回值及类型：
  - result: [**`boolean/nil`**](../enums.md#lua_type) 是否为绑定道具；参数非法返回 nil

- 该方法的其他说明：
  判断指定道具是否为绑定道具。itemid 支持资源ID字符串；校验类型后转调 ItemUtils.IsBindItem 返回其结果。参数非法时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 判断指定道具是否为绑定道具
    local result = Item:IsBindItem(11203)
    print(result)
```


## GetBoolCustomData [​](#getboolcustomdata)

`Item:GetBoolCustomData(instId, key)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - instId: [**`string`**](../enums.md#lua_type) 道具实例id
  - key: [**`string`**](../enums.md#lua_type) 键

- 返回值及类型：
  - value: [**`boolean / nil`**](../enums.md#lua_type) 值

- 该方法的其他说明：
  读取道具实例自定义布尔字段  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local value = Item:GetBoolCustomData(instId, key)
```


## SetBoolCustomData [​](#setboolcustomdata)

`Item:SetBoolCustomData(instId, key, value)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - instId: [**`string`**](../enums.md#lua_type) 道具实例id
  - key: [**`string`**](../enums.md#lua_type) 键
  - value: [**`boolean`**](../enums.md#lua_type) 值

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  写入/覆盖道具实例自定义布尔字段  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local bool = Item:SetBoolCustomData(instId, key, value)
```


## GetBoolData [​](#getbooldata)

`Item:GetBoolData(playerid, instId, key)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - instId: [**`string`**](../enums.md#lua_type) 道具实例ID
  - key: [**`string`**](../enums.md#lua_type) 自定义数据键名

- 返回值及类型：
  - result: [**`boolean/nil`**](../enums.md#lua_type) 自定义布尔数据；失败返回 nil

- 该方法的其他说明：
  获取道具实例指定 key 的自定义布尔数据。先由 instId 换算出背包格子序号，再转调 GetBoolDataByGrid；成功返回布尔值，失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取道具实例指定 key 的自定义布尔数据
    local result = Item:GetBoolData(Player:GetHostUin(), "instId", "key")
    print(result)
```


## SetBoolData [​](#setbooldata)

`Item:SetBoolData(playerid, instId, key, value)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - instId: [**`string`**](../enums.md#lua_type) 道具实例ID
  - key: [**`string`**](../enums.md#lua_type) 自定义数据键名
  - value: [**`boolean`**](../enums.md#lua_type) 要写入的布尔值

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置道具实例指定 key 的自定义布尔数据。先由 instId 换算出背包格子序号，再转调 SetBoolDataByGrid，value 须为布尔值。成功返回 true，失败返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置道具实例指定 key 的自定义布尔数据
    local result = Item:SetBoolData(Player:GetHostUin(), "instId", "key", true)
    print(result)
```


## GetBoolDataByGrid [​](#getbooldatabygrid)

`Item:GetBoolDataByGrid(playerid, gridIndex, key)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - gridIndex: [**`number`**](../enums.md#lua_type) 索引/列行号
  - key: [**`string`**](../enums.md#lua_type) 自定义数据键名

- 返回值及类型：
  - result: [**`boolean/nil`**](../enums.md#lua_type) 自定义布尔数据；失败返回 nil

- 该方法的其他说明：
  根据背包格子序号获取道具的自定义布尔数据。经 _BeginModifyItemByGridIndex 定位格子后调用 GunSmithMgr:GetBoolData（以 false 为初值），成功返回其布尔结果，失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据背包格子序号获取道具的自定义布尔数据
    local result = Item:GetBoolDataByGrid(Player:GetHostUin(), 0, "key")
    print(result)
```


## SetBoolDataByGrid [​](#setbooldatabygrid)

`Item:SetBoolDataByGrid(playerid, gridIndex, key, value)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - gridIndex: [**`number`**](../enums.md#lua_type) 索引/列行号
  - key: [**`string`**](../enums.md#lua_type) 自定义数据键名
  - value: [**`boolean`**](../enums.md#lua_type) 要写入的布尔值

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  根据背包格子序号设置道具的自定义布尔数据。校验 key 为字符串、value 为布尔值后经 _BeginModifyItemByGridIndex 定位格子并调用 GunSmithMgr:SetBoolData。成功返回 true，失败返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据背包格子序号设置道具的自定义布尔数据
    local result = Item:SetBoolDataByGrid(Player:GetHostUin(), 0, "key", true)
    print(result)
```


## GetCraftDef [​](#getcraftdef)

`Item:GetCraftDef(idCraft)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - idCraft: [**`number/string`**](../enums.md#lua_type) 合成配方ID（也支持资源ID字符串）

- 返回值及类型：
  - result: [**`table/nil`**](../enums.md#lua_type) 合成配方表（id/rid/rc/craftingItemId/type/aMaterials）；失败返回 nil

- 返回表字段：

  返回合成配方表（配方不存在 / 材料数 ≤ 0 返回 `nil`）：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `id` | number | 配方 ID |
  | `rid` | number | 产出道具 ID |
  | `rc` | number | 产出数量（默认 1） |
  | `craftingItemId` | number | 合成台道具 ID |
  | `aMaterials` | table | 材料数组，元素 `{ id = 材料ID, c = 数量 }` |

  ```lua
  local def = Item:GetCraftDef(1)
  for _, m in ipairs(def and def.aMaterials or {}) do print(m.id, m.c) end
  ```

- 该方法的其他说明：
  获取指定合成配方定义表。idCraft 支持资源ID字符串（转 Mod:GetCfgIdByAssetId）；经 DefMgr:getCraftingDef 取定义并转成 Lua 表（字段 id/rid/rc/craftingItemId/type/aMaterials）。定义不存在或无有效材料时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local def = Item:GetCraftDef(1)

if def then
    print("配方ID:", def.id, "产出:", def.rid, "数量:", def.rc)

    for _, m in ipairs(def.aMaterials) do
        print("材料:", m.id, "需要:", m.c)
    end
end
```

**返回表字段**

| 字段 | 说明 |
| --- | --- |
| `id` | 配方定义ID |
| `rid` | 产物道具ID |
| `rc` | 产物数量（缺省 1） |
| `craftingItemId` | 合成道具 / 合成台ID |
| `type` | 配方类型（取 `Type[0]`，无则 nil） |
| `aMaterials` | 材料数组，每项 `{ id = 材料ID, c = 数量 }` |

> 仅当定义存在且材料数 > 0 时才返回表，否则返回 `nil`。


## GetCraftDefByIndex [​](#getcraftdefbyindex)

`Item:GetCraftDefByIndex(iCraft)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - iCraft: [**`number`**](../enums.md#lua_type) 合成配方序号（从 1 开始）

- 返回值及类型：
  - result: [**`table/nil`**](../enums.md#lua_type) 合成配方表（字段同 GetCraftDef）；失败返回 nil

- 返回表字段：

  返回配方表（字段同 `GetCraftDef`：`id` / `rid` / `rc` / `craftingItemId` / `aMaterials`）：

  ```lua
  local def = Item:GetCraftDefByIndex(1)
  ```

- 该方法的其他说明：
  按序号获取合成配方定义表。序号从 1 开始，内部以 iCraft-1 转调 DefMgr:getCraftingDefByIndex 并转成 Lua 表（字段同 GetCraftDef）。序号非数字或取不到定义时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 按序号获取合成配方定义表
    local result = Item:GetCraftDefByIndex(1)
    print(result)
```

**用法要点**

- 序号 `iCraft` 从 **1** 开始，内部以 `iCraft - 1` 转调 `DefMgr:getCraftingDefByIndex`。
- 返回表字段与 [`GetCraftDef`](#getcraftdef) 一致（`id/rid/rc/craftingItemId/type/aMaterials`）。
- 常与 `GetCraftDefCount()` 搭配遍历全部配方。

```lua
local n = Item:GetCraftDefCount()
for i = 1, n do
    local def = Item:GetCraftDefByIndex(i)
    if def then
        print(i, def.id, def.rid, def.rc)
    end
end
```


## GetCraftDefCount [​](#getcraftdefcount)

`Item:GetCraftDefCount()`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 合成配方总数；DefMgr 不可用时返回 0

- 该方法的其他说明：
  获取当前合成配方定义总数。转调 DefMgr:getCraftingDefNum()，DefMgr 不可用时返回 0。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取当前合成配方定义总数
    Item:GetCraftDefCount()
```


## GetCraftIDNum [​](#getcraftidnum)

`Item:GetCraftIDNum(itemid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - itemid: [**`number / string`**](../enums.md#lua_type) 道具ID

- 返回值及类型：
  - num: [**`number`**](../enums.md#lua_type) 配方数量

- 该方法的其他说明：
  获取道具配方的数量  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
--能够合成木板的数量

local craftIDNum = Item:GetCraftIDNum(206)

if craftIDNum then

    print("获取物品可合成的配方数量", craftIDNum)

end
```


## GetCraftMaterialAndNum [​](#getcraftmaterialandnum)

`Item:GetCraftMaterialAndNum(itemid, index)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - itemid: [**`number / string`**](../enums.md#lua_type) 道具ID

- 返回值及类型：
  - obj: [**`table`**](../enums.md#lua_type) 原料信息{{itemid
  - num}}: [**`any`**](../enums.md#lua_type) 

- 返回表字段：

  返回材料数组（每个元素为 `{ itemid, num }` 形式的下标数组）：

  | 下标 | 类型 | 说明 |
  | --- | --- | --- |
  | `[n][1]` | number | 材料道具 ID |
  | `[n][2]` | number | 材料数量 |

  ```lua
  local list = Item:GetCraftMaterialAndNum(11203, 1)
  for _, m in ipairs(list or {}) do print(m[1], m[2]) end
  ```

- 该方法的其他说明：
  获取道具的配方材料和数量  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local resultid = 206

--获取制作物品的材料和数量

local num = Item:GetCraftIDNum(resultid)

if num then

    for i = 1, num do

        local tab = Item:GetCraftMaterialAndNum(resultid,i)

        if tab then

            print("获取制作物品的材料和数量", tab)

            for k,v in pairs(tab) do

                print("材料索引", k, "材料ID", v[1], "数量", v[2])

            end

        end

    end

end
```


## GetCustomGunAttr [​](#getcustomgunattr)

`Item:GetCustomGunAttr(itemid, attrname)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - itemid: [**`number / string`**](../enums.md#lua_type) 道具ID
  - attrname: [**`string`**](../enums.md#lua_type) 属性名(GunAttr) GunAttr；取值见[枚举参考 · `GunAttr`](../enums.md#cmpenv-gunattr)（共 63 项，如 `GunAttr.AdsMoveSpeedBonus`）

- 返回值及类型：
  - obj: [**`any`**](../enums.md#lua_type) 属性值

- 该方法的其他说明：
  获取自定义枪械的属性(仅自定义枪械有效)  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local obj = Item:GetCustomGunAttr(itemid, attrname)
```


## GetDropItemNum [​](#getdropitemnum)

`Item:GetDropItemNum(objid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 掉落物或投掷物的对象ID

- 返回值及类型：
  - result: [**`number/nil`**](../enums.md#lua_type) 掉落物携带的道具数量

- 该方法的其他说明：
  获取掉落物对象携带的道具数量。转调 Service.Actor:GetDropItemNum(objid) 并直接返回其结果，失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取掉落物对象携带的道具数量
    local result = Item:GetDropItemNum(objid)
    print(result)
```


## GetEquipBaseDesc [​](#getequipbasedesc)

`Item:GetEquipBaseDesc(itemid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - itemid: [**`number/string`**](../enums.md#lua_type) 道具ID

- 返回值及类型：
  - result: [**`table/nil`**](../enums.md#lua_type) 装备基础属性描述字符串表；失败返回 nil

- 返回表字段：

  返回装备基础属性描述**字符串数组**（失败返回 `nil`）：每项是一条可直接展示的属性文案：

  ```lua
  local desc = Item:GetEquipBaseDesc(11203)
  for _, line in ipairs(desc or {}) do print(line) end
  ```

- 该方法的其他说明：
  获取自定义装备的基础属性描述。itemid 支持资源ID字符串；经 GunSmithMgr:GetEquipCustomDef 取定义后，把非零的生命(hpAddition)、伤害(damageAddition)、僵尸防御(zombieDeffence)、移速(speedAddition) 加成拼成字符串表返回。定义不存在或 GunSmithMgr 不可用时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取自定义装备的基础属性描述
    local result = Item:GetEquipBaseDesc(11203)
    print(result)
```

**返回值说明**

返回一个字符串数组，仅列出**非零**的装备加成项，内容为「名称+数值」，依次可能包含：生命上限(hpAddition)、伤害加成(damageAddition，百分比)、僵尸防御(zombieDeffence，百分比)、移动速度(speedAddition，百分比)。

> 需要 `GunSmithMgr` 提供 `GetEquipCustomDef`；未取到装备定义返回 `nil`。


## GetEquipItemGridID [​](#getequipitemgridid)

`Item:GetEquipItemGridID(itemid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - itemid: [**`number / string`**](../enums.md#lua_type) 装备道具ID

- 返回值及类型：
  - num: [**`number`**](../enums.md#lua_type) 装备栏位置 BackpackBeginIndex.Equip + (EquipSlotType)；取值见[枚举参考 · `EquipSlotType`](../enums.md#cmpenv-equipslottype)（共 10 项，如 `EquipSlotType.Head`）

- 该方法的其他说明：
  根据装备道具ID计算其对应的装备栏网格索引  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 官方默认道具示例

local grid =  Item:GetEquipItemGridID(12201)

if grid == (EquipSlotType.Head + BackpackBeginIndex.Equip )  then

    print("皮头盔的装备栏是 8000")

end
```


## GetFacade [​](#getfacade)

`Item:GetFacade(itemid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - itemid: [**`number / string`**](../enums.md#lua_type) 道具类型ID或道具预制ID

- 返回值及类型：
  - name: [**`string`**](../enums.md#lua_type) 道具类型外观

- 该方法的其他说明：
  获取道具类型外观  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 官方默认道具示例

local facade1 = Item:GetFacade(12002)

if facade1 == nil then

    print("facade1 is nil")

end

-- 自定义道具示例

local facade2 = Item:GetFacade('r2_7495945919239178250_23010')

if facade2 == nil then

    print("facade2 is nil")

end
```


## GetFoodAddFoodVal [​](#getfoodaddfoodval)

`Item:GetFoodAddFoodVal(itemid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - itemid: [**`number/string`**](../enums.md#lua_type) 道具ID

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 食物恢复的饱食度；失败返回 0

- 该方法的其他说明：
  获取食物道具恢复的饱食度数值。itemid 支持资源ID字符串；经 DefMgr:getFoodDef 取食物定义并返回 AddFood。参数非法或定义缺失时返回 0。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取食物道具恢复的饱食度数值
    local result = Item:GetFoodAddFoodVal(11203)
    print(result)
```


## GetGridAttr [​](#getgridattr)

`Item:GetGridAttr(objid, attr)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID
  - attr: [**`number`**](../enums.md#lua_type) 属性枚举(GridAttr) GridAttr；取值见[枚举参考 · `GridAttr`](../enums.md#cmpenv-gridattr)（共 3 项，如 `GridAttr.ItemNum`）

- 返回值及类型：
  - num: [**`number / nil`**](../enums.md#lua_type) 属性值

- 该方法的其他说明：
  读取掉落物/投掷物的指定格子属性  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local num = Item:GetGridAttr(objId,GridAttr.ItemNum)

print("获取格子属性", num)
```


## SetGridAttr [​](#setgridattr)

`Item:SetGridAttr(objid, attr, value)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 掉落物或投掷物的对象ID
  - attr: [**`number`**](../enums.md#lua_type) 格子属性枚举（GridAttr：ItemNum 数量 / Durable 耐久 / Toughness 韧性）；取值见[枚举参考 · `GridAttr`](../enums.md#cmpenv-gridattr)（共 3 项，如 `GridAttr.ItemNum`）
  - value: [**`number`**](../enums.md#lua_type) 属性目标值

- 返回值及类型：
  - result: [**`boolean/number/nil`**](../enums.md#lua_type) 掉落物成功 true、清空数量返回 0；投掷物耐久设置返回 true/false；不支持返回 nil

- 该方法的其他说明：
  设置掉落物或投掷物的指定格子属性。按对象类型分派：掉落物可设数量（≤0 时清空格子并返回 0）、耐久、韧性（并对超范围值做钳制），投掷物仅可设耐久。设置成功返回 true，对象或属性不支持时返回 nil/false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置掉落物或投掷物的指定格子属性
    local result = Item:SetGridAttr(objid, GridAttr.ItemNum, 1)
    print(result)
```

**行为说明**

按目标对象类型分派：

- **掉落物（DropItem）**：
  - `GridAttr.ItemNum`（数量）：`value <= 0` 时清空格子并返回 `0`；超过最大堆叠会被钳制到上限，成功返回 `true`；
  - `GridAttr.Durable`（耐久）/ `GridAttr.Toughness`（韧性）：负值归零、超过上限则钳制，成功返回 `true`。
- **投掷物（Projectile）**：仅 `Durable` 可设置并透传 `SetDuration` 的结果；`ItemNum` 返回 `false`，`Toughness` 返回 `nil`。

> 对象不存在或属性不支持时返回 `nil`。


## GetGridIndexByInstId [​](#getgridindexbyinstid)

`Item:GetGridIndexByInstId(playerid, instId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - instId: [**`string`**](../enums.md#lua_type) 道具实例ID

- 返回值及类型：
  - result: [**`number/nil`**](../enums.md#lua_type) 背包格子序号；失败返回 nil

- 该方法的其他说明：
  根据道具实例ID获取其在玩家背包中的格子序号。先由 WorldMgr:GetPlayerByUin 取玩家，再调 GunSmithMgr:GetGridIndexByInstId。成功返回格子序号，玩家或实例无效时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据道具实例ID获取其在玩家背包中的格子序号
    local result = Item:GetGridIndexByInstId(Player:GetHostUin(), "instId")
    print(result)
```


## GetGunAttr [​](#getgunattr)

`Item:GetGunAttr(playerid, instId, key)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - instId: [**`string`**](../enums.md#lua_type) 道具实例ID
  - key: [**`string`**](../enums.md#lua_type) GunAttr 枪械属性名（见枚举 GunAttr）；取值见[枚举参考 · `GunAttr`](../enums.md#cmpenv-gunattr)（共 63 项，如 `GunAttr.AdsMoveSpeedBonus`）

- 返回值及类型：
  - result: [**`number/string/boolean/nil`**](../enums.md#lua_type) 枪械属性值；失败返回 nil

- 该方法的其他说明：
  获取枪械实例指定属性值。先由 instId 换算出背包格子序号，再转调 GetGunAttrByGrid，key 为 GunAttr 属性名。按其类型返回数值/字符串/布尔值，失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取枪械实例指定属性值
    local result = Item:GetGunAttr(Player:GetHostUin(), "instId", GunAttr.BulletId)
    print(result)
```


## GetGunAttrByGrid [​](#getgunattrbygrid)

`Item:GetGunAttrByGrid(playerid, gridIndex, key)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - gridIndex: [**`number`**](../enums.md#lua_type) 索引/列行号
  - key: [**`string`**](../enums.md#lua_type) GunAttr 枪械属性名（见枚举 GunAttr）；取值见[枚举参考 · `GunAttr`](../enums.md#cmpenv-gunattr)（共 63 项，如 `GunAttr.AdsMoveSpeedBonus`）

- 返回值及类型：
  - result: [**`number/string/boolean/nil`**](../enums.md#lua_type) 枪械属性值；失败返回 nil

- 该方法的其他说明：
  根据背包格子序号获取枪械实例属性。经 _BeginModifyItemByGridIndex 定位格子，按 GunAttrCfg[key] 判定类型后分别调用 GunSmithMgr:GetGunAttrNumber/GetGunAttrStr/GetGunAttrBool，最后 EndModifyItem。成功返回属性值，类型非法或取不到时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据背包格子序号获取枪械实例属性
    local result = Item:GetGunAttrByGrid(Player:GetHostUin(), 0, GunAttr.BulletId)
    print(result)
```


## GetGunAttribute [​](#getgunattribute)

`Item:GetGunAttribute(instId, key)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - instId: [**`string`**](../enums.md#lua_type) 道具实例id
  - key: [**`string`**](../enums.md#lua_type) 属性的枚举(GunAttr) GunAttr；取值见[枚举参考 · `GunAttr`](../enums.md#cmpenv-gunattr)（共 63 项，如 `GunAttr.AdsMoveSpeedBonus`）

- 返回值及类型：
  - value: [**`number / string / boolean / nil`**](../enums.md#lua_type) 值

- 该方法的其他说明：
  读取枪械道具实例属性（key 指定）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local value = Item:GetGunAttribute(instId, key)
```


## GetGunBaseDesc [​](#getgunbasedesc)

`Item:GetGunBaseDesc(itemid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_Item_GetGunBaseDesc"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - itemid: [**`number/string`**](../enums.md#lua_type) 道具ID

- 返回值及类型：
  - result: [**`table/nil`**](../enums.md#lua_type) 枪械基础属性描述字符串表；失败返回 nil

- 返回表字段：

  返回枪械**属性描述文案数组**（枪械不存在返回 `nil`），每项可直接展示：

  | 下标 | 类型 | 说明 |
  | --- | --- | --- |
  | `[1..n]` | string | 固定 6 项，依次为伤害、子弹速度、精准度、稳定性、弹药量、装填时间（由 `GunSmithMgr` 计算后拼接本地化文本） |

  ```lua
  local desc = Item:GetGunBaseDesc(11203)
  for _, line in ipairs(desc or {}) do print(line) end
  ```

- 该方法的其他说明：
  获取枪械基础属性描述。itemid 为数字时先转资源ID（Mod:GetAssetIdByCfg），再经 GunSmithMgr 计算基础伤害/子弹速度/精度/稳定/弹匣容量/装填时间并拼成字符串表返回。取不到枪械定义时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取枪械基础属性描述
    local result = Item:GetGunBaseDesc(11203)
    print(result)
```

**返回值说明**

返回一个字符串数组，每项为一条已本地化的属性描述（数值由 `GunSmithMgr` 实时计算），顺序大致为：

| 序号 | 内容 |
| --- | --- |
| 1 | 基础伤害（`CalculateBaseDamage`） |
| 2 | 子弹速度（`CalculateBulletSpeed`，带上 `/s`） |
| 3 | 精度（`CalculateAccuracy`，百分比） |
| 4 | 稳定性（`CalculateStability`，百分比） |
| 5 | 弹匣容量（`maxAmmo`） |
| 6 | 装填时间（`CalculateReloadTime`，带上 `s`） |

> `itemid` 传数字时内部会 `Mod:GetAssetIdByCfg` 转成资源ID；取不到枪械定义返回 `nil`。


## GetGunGridIndexInBackpack [​](#getgungridindexinbackpack)

`Item:GetGunGridIndexInBackpack(playerid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`table/nil`**](../enums.md#lua_type) 枪械格子序号列表；无枪械或玩家无效返回 nil

- 该方法的其他说明：
  获取玩家背包中所有枪械所在的格子序号列表。经 GunSmithMgr:VisitBackpackForGun 遍历背包，逐个取 GunSmithMgr:GetGunGridIndex 后 ClearVisitBackpack。无枪械或玩家无效时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取玩家背包中所有枪械所在的格子序号列表
    local result = Item:GetGunGridIndexInBackpack(Player:GetHostUin())
    print(result)
```


## GetGunInstIdInBackpack [​](#getguninstidinbackpack)

`Item:GetGunInstIdInBackpack(playerid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`table/nil`**](../enums.md#lua_type) 枪械实例ID列表；无枪械或玩家无效返回 nil

- 返回表字段：

  返回枪械实例 ID 数组（无枪械或玩家无效返回 `nil`）：

  ```lua
  local ids = Item:GetGunInstIdInBackpack(Player:GetHostUin())
  ```

- 该方法的其他说明：
  获取玩家背包中所有枪械的实例ID列表。经 GunSmithMgr:VisitBackpackForGun 遍历背包，逐个取 GunSmithMgr:GetGunInstId 后 ClearVisitBackpack。无枪械或玩家无效时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取玩家背包中所有枪械的实例ID列表
    local result = Item:GetGunInstIdInBackpack(Player:GetHostUin())
    print(result)
```

**配套接口**

与 [`GetGunGridIndexInBackpack`](#getgungridindexinbackpack) 一一对应（同一次遍历的同一顺序）：前者返回实例ID列表，后者返回对应格子序号列表。两者都会在遍历结束后自动 `ClearVisitBackpack`；背包中没有枪械时返回 `nil`。

```lua
local instIds = Item:GetGunInstIdInBackpack(playerid)
local grids = Item:GetGunGridIndexInBackpack(playerid)
if instIds and grids then
    for i, instId in ipairs(instIds) do
        print(i, instId, grids[i])
    end
end
```


## GetGunPrefabAttr [​](#getgunprefabattr)

`Item:GetGunPrefabAttr(playerid, instId, key)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - instId: [**`string`**](../enums.md#lua_type) 道具实例ID
  - key: [**`string`**](../enums.md#lua_type) GunAttr 枪械属性名（见枚举 GunAttr）；取值见[枚举参考 · `GunAttr`](../enums.md#cmpenv-gunattr)（共 63 项，如 `GunAttr.AdsMoveSpeedBonus`）

- 返回值及类型：
  - result: [**`number/string/boolean/nil`**](../enums.md#lua_type) 枪械预制体属性值；失败返回 nil

- 该方法的其他说明：
  读取枪械实例的预制体（定义原始）属性值。先由 instId 换算出背包格子序号，再转调 GetGunPrefabAttrByGrid；成功按类型返回值，失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 读取枪械实例的预制体（定义原始）属性值
    local result = Item:GetGunPrefabAttr(Player:GetHostUin(), "instId", GunAttr.BulletId)
    print(result)
```


## GetGunPrefabAttrByGrid [​](#getgunprefabattrbygrid)

`Item:GetGunPrefabAttrByGrid(playerid, gridIndex, key)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - gridIndex: [**`number`**](../enums.md#lua_type) 索引/列行号
  - key: [**`string`**](../enums.md#lua_type) GunAttr 枪械属性名（见枚举 GunAttr）；取值见[枚举参考 · `GunAttr`](../enums.md#cmpenv-gunattr)（共 63 项，如 `GunAttr.AdsMoveSpeedBonus`）

- 返回值及类型：
  - result: [**`number/string/boolean/nil`**](../enums.md#lua_type) 枪械预制体属性值；失败返回 nil

- 该方法的其他说明：
  根据背包格子序号读取枪械预制体属性。取到格子与道具ID后经 GetCustomGunAttr 读取定义原始值，并用 GunAttrCfg 校验类型/枚举（不合规置 nil），最后 EndModifyItem。成功返回属性值，失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据背包格子序号读取枪械预制体属性
    local result = Item:GetGunPrefabAttrByGrid(Player:GetHostUin(), 0, GunAttr.BulletId)
    print(result)
```


## GetGunPrefabAttribute [​](#getgunprefabattribute)

`Item:GetGunPrefabAttribute(instId, key)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - instId: [**`string`**](../enums.md#lua_type) 道具实例id
  - key: [**`string`**](../enums.md#lua_type) 属性的枚举(GunAttr) GunAttr；取值见[枚举参考 · `GunAttr`](../enums.md#cmpenv-gunattr)（共 63 项，如 `GunAttr.AdsMoveSpeedBonus`）

- 返回值及类型：
  - value: [**`number / string / boolean / nil`**](../enums.md#lua_type) 值

- 该方法的其他说明：
  读取枪预制属性（key 指定）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local value = Item:GetGunPrefabAttribute(instId, key)
```


## GetInstIdByGridIndex [​](#getinstidbygridindex)

`Item:GetInstIdByGridIndex(playerid, gridIndex)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - gridIndex: [**`number`**](../enums.md#lua_type) 索引/列行号

- 返回值及类型：
  - result: [**`string/nil`**](../enums.md#lua_type) 道具实例ID；失败返回 nil

- 该方法的其他说明：
  根据玩家背包格子序号获取道具实例ID。先由 WorldMgr:GetPlayerByUin 取玩家，再调 GunSmithMgr:GetInstIdByGridIndex。成功返回实例ID字符串，失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据玩家背包格子序号获取道具实例ID
    local result = Item:GetInstIdByGridIndex(Player:GetHostUin(), 0)
    print(result)
```


## GetItemDesc [​](#getitemdesc)

`Item:GetItemDesc(itemid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - itemid: [**`number / string`**](../enums.md#lua_type) 道具ID

- 返回值及类型：
  - name: [**`string`**](../enums.md#lua_type) 道具描述

- 该方法的其他说明：
  获取道具描述  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local itemDesc = Item:GetItemDesc(12005)

if itemDesc then

    print("获取物品描述", itemDesc)

end
```


## GetItemId [​](#getitemid)

`Item:GetItemId(objid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 掉落物或投掷物的对象ID

- 返回值及类型：
  - result: [**`number/nil`**](../enums.md#lua_type) 掉落物对应的道具ID

- 该方法的其他说明：
  获取掉落物对象对应的道具ID。转调 Service.Actor:GetItemId(objid) 并直接返回其结果。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取掉落物对象对应的道具ID
    local result = Item:GetItemId(objid)
    print(result)
```


## GetItemIdByGrid [​](#getitemidbygrid)

`Item:GetItemIdByGrid(playerid, gridIndex)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - gridIndex: [**`number`**](../enums.md#lua_type) 索引/列行号

- 返回值及类型：
  - result: [**`number/nil`**](../enums.md#lua_type) 道具ID；失败返回 nil

- 该方法的其他说明：
  根据玩家背包格子序号获取道具ID。经 _BeginModifyItemByGridIndex 定位格子后调用 GunSmithMgr:GetItemId，最后 EndModifyItem。成功返回道具ID，失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据玩家背包格子序号获取道具ID
    local result = Item:GetItemIdByGrid(Player:GetHostUin(), 0)
    print(result)
```


## GetItemIdByInstanceId [​](#getitemidbyinstanceid)

`Item:GetItemIdByInstanceId(instId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - instId: [**`string`**](../enums.md#lua_type) 道具实例id

- 返回值及类型：
  - itemId: [**`number / string / nil`**](../enums.md#lua_type) 道具id

- 该方法的其他说明：
  根据道具实例id获取道具ID；若存在自定义资源则使用自定义资源ID，否则使用原道具id  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local itemId = Item:GetItemIdByInstanceId(instId)
```


## GetItemIdByInstId [​](#getitemidbyinstid)

`Item:GetItemIdByInstId(playerid, instId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - instId: [**`string`**](../enums.md#lua_type) 道具实例ID

- 返回值及类型：
  - result: [**`number/nil`**](../enums.md#lua_type) 道具ID；失败返回 nil

- 该方法的其他说明：
  根据道具实例ID获取道具ID。先由 instId 换算出背包格子序号，再转调 GetItemIdByGrid 返回其结果；失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据道具实例ID获取道具ID
    local result = Item:GetItemIdByInstId(Player:GetHostUin(), "instId")
    print(result)
```


## GetItemInstFacade [​](#getiteminstfacade)

`Item:GetItemInstFacade(instId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - instId: [**`string`**](../enums.md#lua_type) 道具实例ID

- 返回值及类型：
  - name: [**`string / nil`**](../enums.md#lua_type) 道具实例外观

- 该方法的其他说明：
  根据道具实例id生成道具外观名  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local facade = Item:GetItemInstFacade(instId)

if facade then

    print("获取物品实例外观", facade)

end
```


## GetItemModelComp [​](#getitemmodelcomp)

`Item:GetItemModelComp(itemid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_InternalApi"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - itemid: [**`number/string`**](../enums.md#lua_type) 道具ID

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) 返回获取到的道具模型组件（类型：nil）

- 该方法的其他说明：
  获取道具模型组件。内部通过调用 `Mod:GetCfgIdByAssetId`、`DefMgr:getItemDef` 等接口完成。注意：当条件不满足时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取道具模型组件
    local result = Item:GetItemModelComp(11203)
    print(result)
```


## GetItemName [​](#getitemname)

`Item:GetItemName(itemid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - itemid: [**`number / string`**](../enums.md#lua_type) 道具ID

- 返回值及类型：
  - name: [**`string`**](../enums.md#lua_type) 道具名称

- 该方法的其他说明：
  获取道具名称  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local itemName = Item:GetItemName(12005)

if itemName then

    print("获取物品名称", itemName)

end
```


## GetItemStackMax [​](#getitemstackmax)

`Item:GetItemStackMax(itemid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - itemid: [**`number/string`**](../enums.md#lua_type) 道具ID

- 返回值及类型：
  - result: [**`number/nil`**](../enums.md#lua_type) 最大堆叠数量；失败返回 nil

- 该方法的其他说明：
  获取指定道具的最大堆叠数量。itemid 支持资源ID字符串；经 DefMgr:getItemDef 取定义并返回 StackMax。参数非法或定义缺失时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定道具的最大堆叠数量
    local result = Item:GetItemStackMax(11203)
    print(result)
```


## GetItemType [​](#getitemtype)

`Item:GetItemType(itemid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - itemid: [**`number/string`**](../enums.md#lua_type) 道具ID

- 返回值及类型：
  - result: [**`number/nil`**](../enums.md#lua_type) 道具类型枚举值；失败返回 nil；取值见[枚举参考 · `ItemType`](../enums.md#native-itemtype)（共 20 项，如 `1`（ITEM_TYPE_BLOCK））

- 该方法的其他说明：
  获取道具的类型枚举值。itemid 支持资源ID字符串；经 DefMgr:getItemDef 取定义并返回 Type。参数非法或定义缺失时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取道具的类型枚举值
    local result = Item:GetItemType(11203)
    print(result)
```


## GetNumberCustomData [​](#getnumbercustomdata)

`Item:GetNumberCustomData(instId, key)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - instId: [**`string`**](../enums.md#lua_type) 道具实例id
  - key: [**`string`**](../enums.md#lua_type) 键

- 返回值及类型：
  - value: [**`number / nil`**](../enums.md#lua_type) 值

- 该方法的其他说明：
  读取道具实例自定义数值字段  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local value = Item:GetNumberCustomData(instId, key)
```


## SetNumberCustomData [​](#setnumbercustomdata)

`Item:SetNumberCustomData(instId, key, value)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - instId: [**`string`**](../enums.md#lua_type) 道具实例id
  - key: [**`string`**](../enums.md#lua_type) 键
  - value: [**`number`**](../enums.md#lua_type) 值

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  写入/覆盖道具实例自定义数值字段  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local bool = Item:SetNumberCustomData(instId, key, value)
```


## GetNumberData [​](#getnumberdata)

`Item:GetNumberData(playerid, instId, key)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - instId: [**`string`**](../enums.md#lua_type) 道具实例ID
  - key: [**`string`**](../enums.md#lua_type) 自定义数据键名

- 返回值及类型：
  - result: [**`number/nil`**](../enums.md#lua_type) 自定义数值数据；失败返回 nil

- 该方法的其他说明：
  获取道具实例指定 key 的自定义数值数据。先由 instId 换算出背包格子序号，再转调 GetNumberDataByGrid；成功返回数值，失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取道具实例指定 key 的自定义数值数据
    local result = Item:GetNumberData(Player:GetHostUin(), "instId", "key")
    print(result)
```


## SetNumberData [​](#setnumberdata)

`Item:SetNumberData(playerid, instId, key, value)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - instId: [**`string`**](../enums.md#lua_type) 道具实例ID
  - key: [**`string`**](../enums.md#lua_type) 自定义数据键名
  - value: [**`number`**](../enums.md#lua_type) 要写入的数值

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置道具实例指定 key 的自定义数值数据。先由 instId 换算出背包格子序号，再转调 SetNumberDataByGrid，value 须为数字。成功返回 true，失败返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置道具实例指定 key 的自定义数值数据
    local result = Item:SetNumberData(Player:GetHostUin(), "instId", "key", 0)
    print(result)
```


## GetNumberDataByGrid [​](#getnumberdatabygrid)

`Item:GetNumberDataByGrid(playerid, gridIndex, key)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - gridIndex: [**`number`**](../enums.md#lua_type) 索引/列行号
  - key: [**`string`**](../enums.md#lua_type) 自定义数据键名

- 返回值及类型：
  - result: [**`number/nil`**](../enums.md#lua_type) 自定义数值数据；失败返回 nil

- 该方法的其他说明：
  根据背包格子序号获取道具的自定义数值数据。经 _BeginModifyItemByGridIndex 定位格子后调用 GunSmithMgr:GetNumberData（以 0 为初值），成功返回数值，失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据背包格子序号获取道具的自定义数值数据
    local result = Item:GetNumberDataByGrid(Player:GetHostUin(), 0, "key")
    print(result)
```


## SetNumberDataByGrid [​](#setnumberdatabygrid)

`Item:SetNumberDataByGrid(playerid, gridIndex, key, value)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - gridIndex: [**`number`**](../enums.md#lua_type) 索引/列行号
  - key: [**`string`**](../enums.md#lua_type) 自定义数据键名
  - value: [**`number`**](../enums.md#lua_type) 要写入的数值

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  根据背包格子序号设置道具的自定义数值数据。校验 playerid/gridIndex/value 为数字、key 为字符串后经 _BeginModifyItemByGridIndex 定位格子并调用 GunSmithMgr:SetNumberData。成功返回 true，失败返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据背包格子序号设置道具的自定义数值数据
    local result = Item:SetNumberDataByGrid(Player:GetHostUin(), 0, "key", 0)
    print(result)
```


## GetObjCustomData [​](#getobjcustomdata)

`Item:GetObjCustomData(instId, key)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - instId: [**`string`**](../enums.md#lua_type) 道具实例id
  - key: [**`string`**](../enums.md#lua_type) 键

- 返回值及类型：
  - value: [**`table / nil`**](../enums.md#lua_type) 值

- 返回表字段：

  返回该道具实例自定义对象槽中 `key` 对应的**键值表**（`jsonxxObject:toTable()`；无数据或参数非法返回 `nil`）：

  | 结构 | 类型 | 说明 |
  | --- | --- | --- |
  | `result[字段名]` | any | 结构与写入时 `SetObjCustomData` / `SetObjData` 传入的表一致 |

  ```lua
  local data = Item:GetObjCustomData(1, "gunAttr")
  print(data and data.attack)
  ```

- 该方法的其他说明：
  读取道具实例自定义对象字段  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local value = Item:GetObjCustomData(instId, key)
```


## SetObjCustomData [​](#setobjcustomdata)

`Item:SetObjCustomData(instId, key, value)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - instId: [**`string`**](../enums.md#lua_type) 道具实例id
  - key: [**`string`**](../enums.md#lua_type) 键
  - value: [**`table`**](../enums.md#lua_type) 值

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  写入/覆盖道具实例自定义对象字段（会被序列化保存）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local bool = Item:SetObjCustomData(instId, key, value)
```


## GetObjData [​](#getobjdata)

`Item:GetObjData(playerid, instId, key)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_InternalApi"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - instId: [**`number`**](../enums.md#lua_type) 实例ID
  - key: [**`string`**](../enums.md#lua_type) 字符串内容

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 返回获取到的对象数据（类型：number）

- 该方法的其他说明：
  获取对象数据。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取对象数据
    local result = Item:GetObjData(Player:GetHostUin(), 1, "key1")
    print(result)
```


## SetObjData [​](#setobjdata)

`Item:SetObjData(playerid, instId, key, value)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_InternalApi"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - instId: [**`number`**](../enums.md#lua_type) 实例ID
  - key: [**`string`**](../enums.md#lua_type) 字符串内容
  - value: [**`any`**](../enums.md#lua_type) 值

- 参数结构说明：

  **`value`**

  `value` 为任意键值表，按道具实例的自定义对象槽保存：

  ```lua
  Item:SetObjData(Player:GetHostUin(), 1, "gunAttr", { attack = 10, defense = 5 })
  ```

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置对象数据。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置对象数据
    local result = Item:SetObjData(Player:GetHostUin(), 1, "key1", { attack = 10, defense = 5 })
    print(result)
```


## GetObjDataByGrid [​](#getobjdatabygrid)

`Item:GetObjDataByGrid(playerid, gridIndex, key)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_InternalApi"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - gridIndex: [**`number`**](../enums.md#lua_type) 索引/列行号
  - key: [**`string`**](../enums.md#lua_type) 字符串内容

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) 返回获取到的对象数据格子（类型：nil）

- 该方法的其他说明：
  根据格子获取对象数据。内部通过调用 `GunSmithMgr:GetObjData`、`GunSmithMgr:EndModifyItem` 等接口完成。注意：当条件不满足时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据格子获取对象数据
    local result = Item:GetObjDataByGrid(Player:GetHostUin(), 0, "key1")
    print(result)
```


## SetObjDataByGrid [​](#setobjdatabygrid)

`Item:SetObjDataByGrid(playerid, gridIndex, key, value)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_InternalApi"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - gridIndex: [**`number`**](../enums.md#lua_type) 索引/列行号
  - key: [**`string`**](../enums.md#lua_type) 字符串内容
  - value: [**`table`**](../enums.md#lua_type) 值

- 返回值及类型：
  - result: [**`boolean/table`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  根据格子设置对象数据。内部通过调用 `GunSmithMgr:SetObjData`、`GunSmithMgr:EndModifyItem` 等接口完成。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据格子设置对象数据
    local result = Item:SetObjDataByGrid(Player:GetHostUin(), 0, "key1", 1)
    print(result)
```


## GetPrefabModelPart [​](#getprefabmodelpart)

`Item:GetPrefabModelPart(playerid, instId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - instId: [**`string`**](../enums.md#lua_type) 道具实例ID

- 返回值及类型：
  - result: [**`table/nil`**](../enums.md#lua_type) 预制体模型部位表；无部位返回 nil

- 该方法的其他说明：
  获取道具实例的预制体模型部位列表。先由 instId 换算出背包格子序号，再转调 GetPrefabModelPartByGrid；成功返回部位表，失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取道具实例的预制体模型部位列表
    local result = Item:GetPrefabModelPart(Player:GetHostUin(), "instId")
    print(result)
```


## GetPrefabModelPartByGrid [​](#getprefabmodelpartbygrid)

`Item:GetPrefabModelPartByGrid(playerid, gridIndex)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - gridIndex: [**`number`**](../enums.md#lua_type) 索引/列行号

- 返回值及类型：
  - result: [**`table/nil`**](../enums.md#lua_type) 预制体模型部位表（每项含 boneName/modelStr/offset/rot/scale）；无部位返回 nil

- 返回表字段：

  返回预制体模型部位表（无部位返回 `nil`）：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `boneName` | string | 挂点骨骼名 |
  | `modelStr` | string | 模型资源 |
  | `offset` | table | 偏移 `{ x, y, z }` |
  | `rot` | table | 旋转 `{ x, y, z }` |
  | `scale` | table | 缩放 `{ x, y, z }` |

  ```lua
  local parts = Item:GetPrefabModelPartByGrid(Player:GetHostUin(), 0)
  for _, p in ipairs(parts or {}) do print(p.boneName, p.modelStr) end
  ```

- 该方法的其他说明：
  根据背包格子序号获取道具的预制体模型部位列表。经 _BeginModifyItemByGridIndex 定位格子，按原始组成部分数量（GunSmithMgr:GetModelPartSize(true)）逐个汇总 {boneName, modelStr, offset, rot, scale} 成表返回；无部位时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据背包格子序号获取道具的预制体模型部位列表
    local result = Item:GetPrefabModelPartByGrid(Player:GetHostUin(), 0)
    print(result)
```

**返回表结构**

返回一个部位数组，每一项为：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `boneName` | string | 挂点骨骼名 |
| `modelStr` | string | 模型资源字符串 |
| `offset` | table | 位置 `{x,y,z}` |
| `rot` | table | 旋转 `{x,y,z}` |
| `scale` | table | 缩放 `{x,y,z}` |

> 读取的是**预制体原始模型部位**（内部 `GetModelPartSize(true)`），与经 `AddModelPart` / `ModifyModelPart` 改动后的运行时部件可能不同；无部位时返回 `nil`。


## GetResIdByGrid [​](#getresidbygrid)

`Item:GetResIdByGrid(playerid, gridIndex)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - gridIndex: [**`number`**](../enums.md#lua_type) 索引/列行号

- 返回值及类型：
  - result: [**`string/nil`**](../enums.md#lua_type) 道具资源ID字符串；失败返回 nil

- 该方法的其他说明：
  根据玩家背包格子序号获取道具资源ID。经 _BeginModifyItemByGridIndex 定位格子后调用 GunSmithMgr:GetResId，最后 EndModifyItem。成功返回资源ID字符串，失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据玩家背包格子序号获取道具资源ID
    local result = Item:GetResIdByGrid(Player:GetHostUin(), 0)
    print(result)
```


## GetResIdByInstanceId [​](#getresidbyinstanceid)

`Item:GetResIdByInstanceId(instId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - instId: [**`string`**](../enums.md#lua_type) 道具实例ID

- 返回值及类型：
  - result: [**`string/nil`**](../enums.md#lua_type) 道具资源ID字符串；失败返回 nil

- 该方法的其他说明：
  根据道具实例ID获取其资源ID。经 _GetGridByInstId 定位格子后转调 _GetResIdByGrid 返回其结果；失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据道具实例ID获取其资源ID
    local result = Item:GetResIdByInstanceId("instId")
    print(result)
```


## GetResIdByInstId [​](#getresidbyinstid)

`Item:GetResIdByInstId(playerid, instId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - instId: [**`string`**](../enums.md#lua_type) 道具实例ID

- 返回值及类型：
  - result: [**`string/nil`**](../enums.md#lua_type) 道具资源ID字符串；失败返回 nil

- 该方法的其他说明：
  根据玩家与道具实例ID获取资源ID。先由 instId 换算出背包格子序号，再转调 GetResIdByGrid 返回其结果；失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据玩家与道具实例ID获取资源ID
    local result = Item:GetResIdByInstId(Player:GetHostUin(), "instId")
    print(result)
```


## GetStringCustomData [​](#getstringcustomdata)

`Item:GetStringCustomData(instId, key)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - instId: [**`string`**](../enums.md#lua_type) 道具实例id
  - key: [**`string`**](../enums.md#lua_type) 键

- 返回值及类型：
  - value: [**`string / nil`**](../enums.md#lua_type) 值

- 该方法的其他说明：
  读取道具实例自定义字符串字段  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local value = Item:GetStringCustomData(instId, key)
```


## SetStringCustomData [​](#setstringcustomdata)

`Item:SetStringCustomData(instId, key, value)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - instId: [**`string`**](../enums.md#lua_type) 道具实例id
  - key: [**`string`**](../enums.md#lua_type) 键
  - value: [**`string`**](../enums.md#lua_type) 值

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  写入/覆盖道具实例自定义字符串字段  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local bool = Item:SetStringCustomData(instId, key, value)
```


## GetStringData [​](#getstringdata)

`Item:GetStringData(playerid, instId, key)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - instId: [**`string`**](../enums.md#lua_type) 道具实例ID
  - key: [**`string`**](../enums.md#lua_type) 自定义数据键名

- 返回值及类型：
  - result: [**`string/nil`**](../enums.md#lua_type) 自定义字符串数据；失败返回 nil

- 该方法的其他说明：
  获取道具实例指定 key 的自定义字符串数据。先由 instId 换算出背包格子序号，再转调 GetStringDataByGrid；成功返回字符串，失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取道具实例指定 key 的自定义字符串数据
    local result = Item:GetStringData(Player:GetHostUin(), "instId", "key")
    print(result)
```


## SetStringData [​](#setstringdata)

`Item:SetStringData(playerid, instId, key, value)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - instId: [**`string`**](../enums.md#lua_type) 道具实例ID
  - key: [**`string`**](../enums.md#lua_type) 自定义数据键名
  - value: [**`string`**](../enums.md#lua_type) 要写入的字符串

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置道具实例指定 key 的自定义字符串数据。先由 instId 换算出背包格子序号，再转调 SetStringDataByGrid，value 须为字符串。成功返回 true，失败返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置道具实例指定 key 的自定义字符串数据
    local result = Item:SetStringData(Player:GetHostUin(), "instId", "key", "value")
    print(result)
```


## GetStringDataByGrid [​](#getstringdatabygrid)

`Item:GetStringDataByGrid(playerid, gridIndex, key)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - gridIndex: [**`number`**](../enums.md#lua_type) 索引/列行号
  - key: [**`string`**](../enums.md#lua_type) 自定义数据键名

- 返回值及类型：
  - result: [**`string/nil`**](../enums.md#lua_type) 自定义字符串数据；失败返回 nil

- 该方法的其他说明：
  根据背包格子序号获取道具的自定义字符串数据。经 _BeginModifyItemByGridIndex 定位格子后调用 GunSmithMgr:GetStringData（以空字符串为初值），成功返回字符串，失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据背包格子序号获取道具的自定义字符串数据
    local result = Item:GetStringDataByGrid(Player:GetHostUin(), 0, "key")
    print(result)
```


## SetStringDataByGrid [​](#setstringdatabygrid)

`Item:SetStringDataByGrid(playerid, gridIndex, key, value)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - gridIndex: [**`number`**](../enums.md#lua_type) 索引/列行号
  - key: [**`string`**](../enums.md#lua_type) 自定义数据键名
  - value: [**`string`**](../enums.md#lua_type) 要写入的字符串

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  根据背包格子序号设置道具的自定义字符串数据。校验 key 与 value 均为字符串后经 _BeginModifyItemByGridIndex 定位格子并调用 GunSmithMgr:SetStringData。成功返回 true，失败返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据背包格子序号设置道具的自定义字符串数据
    local result = Item:SetStringDataByGrid(Player:GetHostUin(), 0, "key", "value")
    print(result)
```


## GetTags [​](#gettags)

`Item:GetTags(itemid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - itemid: [**`number / string`**](../enums.md#lua_type) 道具定义ID或道具预制ID

- 返回值及类型：
  - obj: [**`table / nil`**](../enums.md#lua_type) 标签组

- 返回表字段：

  返回道具标签组（失败返回 `nil`）：

  ```lua
  local tags = Item:GetTags(11203)
  for _, tag in ipairs(tags or {}) do print(tag) end
  ```

- 该方法的其他说明：
  根据道具定义ID或道具预制ID获取标签组  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local itemid = "r2_7569576541013954344_36524" --自定义道具

local tags = Item:GetTags(itemid)

if tags then

    print("道具定义中的标签：", tags)

end
```


## GetToolBaseDesc [​](#gettoolbasedesc)

`Item:GetToolBaseDesc(itemid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - itemid: [**`number/string`**](../enums.md#lua_type) 道具ID

- 返回值及类型：
  - result: [**`table/nil`**](../enums.md#lua_type) 工具基础属性描述字符串表；失败返回 nil

- 返回表字段：

  返回道具/装备**属性描述文案数组**（道具不存在返回 `nil`），仅包含配置值大于 0 的属性：

  | 下标 | 类型 | 说明 |
  | --- | --- | --- |
  | `[1..n]` | string | 攻击力、各类护甲、反伤、移动/游泳速度、温度防御等文案，条目数随道具配置变化（可能为空表） |

  ```lua
  local desc = Item:GetToolBaseDesc(11203)
  for _, line in ipairs(desc or {}) do print(line) end
  ```

- 该方法的其他说明：
  获取工具/装备道具的基础属性描述表。itemid 支持资源ID字符串；经 DefMgr:getToolDef 取定义后，把攻击力、各类护甲、抗性(RepelRes)、移速(MoveSpeed)、温度防护(TemperatureDefense)、游泳速度(SwimSpeed) 等非零项拼成字符串表返回。定义不存在时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取工具/装备道具的基础属性描述表
    local result = Item:GetToolBaseDesc(11203)
    print(result)
```

**返回值说明**

返回一个字符串数组，仅列出**非零**的工具/装备属性项，可能包含：攻击力、各类护甲值、抗性(RepelRes)、移动速度(MoveSpeed)、温度防护(TemperatureDefense)，游泳速度(SwimSpeed) 等。

> 特殊的投射手（`toolDef.Type == 14`）改用 `DefMgr:getProjectileDef` 计算攻击力；取不到工具定义返回 `nil`。


## GetToolType [​](#gettooltype)

`Item:GetToolType(itemid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - itemid: [**`number/string`**](../enums.md#lua_type) 道具ID

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 工具类型枚举值；失败返回 0

- 该方法的其他说明：
  获取工具道具的类型枚举值。itemid 支持资源ID字符串；经 DefMgr:getToolDef 取定义并返回 Type。参数非法或定义缺失时返回 0。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取工具道具的类型枚举值
    local result = Item:GetToolType(11203)
    print(result)
```


## CreateBindItemInBackpack [​](#createbinditeminbackpack)

`Item:CreateBindItemInBackpack(playerid, itemid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_Item_CreateBindItemInBackpack"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - itemid: [**`number/string`**](../enums.md#lua_type) 道具ID

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 创建后背包中的道具数量；玩家无效或失败返回 0

- 该方法的其他说明：
  在玩家背包中创建绑定道具。itemid 支持资源ID字符串（转 Mod:GetCfgIdByAssetId）；经 WorldMgr:GetPlayerByUin 取得玩家与其背包后调用 backpack:AddBindItem(itemid)。成功返回创建后的数量，玩家无效、非脚本道具或结果非数字时返回 0。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 在玩家背包中创建绑定道具
    local result = Item:CreateBindItemInBackpack(Player:GetHostUin(), 11203)
    print(result)
```


## CreateGunInBackpack [​](#createguninbackpack)

`Item:CreateGunInBackpack(playerid, itemid, gridIndex)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - itemid: [**`number/string`**](../enums.md#lua_type) 道具ID
  - gridIndex: [**`number`**](../enums.md#lua_type) 放置的背包格子序号；缺省 -1 由系统决定

- 返回值及类型：
  - result: [**`string/nil`**](../enums.md#lua_type) 创建出的枪械实例ID字符串；失败返回 nil

- 该方法的其他说明：
  在玩家背包中创建枪械实例。itemid 支持资源ID字符串（转 Mod:GetCfgIdByAssetId）；校验玩家与 CheckItemScriptUse 后经 GunSmithMgr:CreateGunInBackpack 创建，gridIndex 指定放置格子（缺省 -1 由系统决定）。成功返回实例ID字符串，失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 在玩家背包中创建枪械实例
    local result = Item:CreateGunInBackpack(Player:GetHostUin(), 11203, 0)
    print(result)
```


## CreateGunInWorld [​](#createguninworld)

`Item:CreateGunInWorld(itemid, pos, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - itemid: [**`number / string`**](../enums.md#lua_type) 道具ID
  - pos: [**`table`**](../enums.md#lua_type) 掉落物位置{x,y,z}
  - worldId: [**`number`**](../enums.md#lua_type) 星球ID(默认当前主机所在星球)

- 返回值及类型：
  - id: [**`number / nil`**](../enums.md#lua_type) 对象ID

- 该方法的其他说明：
  在位置上创建枪械道具实例的掉落物  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local id = Item:CreateGunInWorld(itemid, pos, worldId)
```


## CreateItemInstInBackpack [​](#createiteminstinbackpack)

`Item:CreateItemInstInBackpack(playerid, itemid, gridIndex)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_InternalApi"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - itemid: [**`number/string`**](../enums.md#lua_type) 道具ID
  - gridIndex: [**`number`**](../enums.md#lua_type) 索引/列行号

- 返回值及类型：
  - result: [**`nil/table`**](../enums.md#lua_type) 返回创建出的道具实例In背包（失败为 nil）

- 该方法的其他说明：
  在背包中创建道具实例。内部通过调用 `Mod:GetCfgIdByAssetId`、`WorldMgr:GetPlayerByUin`、`GunSmithMgr:CreateItemInstInBackpack` 等接口完成。注意：当条件不满足时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 在背包中创建道具实例
    local result = Item:CreateItemInstInBackpack(Player:GetHostUin(), 11203, 0)
    print(result)
```


## CreateItemInstInWorld [​](#createiteminstinworld)

`Item:CreateItemInstInWorld(itemid, pos, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - itemid: [**`number / string`**](../enums.md#lua_type) 道具ID
  - pos: [**`table`**](../enums.md#lua_type) 掉落物位置{x,y,z}
  - worldId: [**`number`**](../enums.md#lua_type) 星球ID(默认当前主机所在星球)

- 返回值及类型：
  - id: [**`number / nil`**](../enums.md#lua_type) 对象ID

- 该方法的其他说明：
  在位置上创建道具实例的掉落物  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local id = Item:CreateItemInstInWorld(itemid, pos, worldId)
```


## AddModelPart [​](#addmodelpart)

`Item:AddModelPart(playerid, instId, partName, boneName, modelStr, offset, rot, scale)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - instId: [**`string`**](../enums.md#lua_type) 道具实例ID
  - partName: [**`string`**](../enums.md#lua_type) 模型部件名
  - boneName: [**`string`**](../enums.md#lua_type) 挂点骨骼名
  - modelStr: [**`string`**](../enums.md#lua_type) 模型资源字符串
  - offset: [**`table`**](../enums.md#lua_type) 位置偏移表 {x,y,z}（内部 ×100）
  - rot: [**`table`**](../enums.md#lua_type) 旋转表 {x,y,z}（角度）
  - scale: [**`table`**](../enums.md#lua_type) 缩放表 {x,y,z}

- 参数结构说明：

  **`offset`**

  `offset` / `rot` / `scale` 为三分量表：

  | 键 | 类型 | 说明 |
  | --- | --- | --- |
  | `x` / `y` / `z` | number | 偏移（格）/ 旋转（度）/ 缩放倍数 |

  ```lua
  Item:AddModelPart(Player:GetHostUin(), 1, "part_head", "bone_head", "models/part_head",
      { x = 0, y = 0, z = 0 }, { x = 0, y = 0, z = 0 }, { x = 1, y = 1, z = 1 })
  ```

- 返回值及类型：
  - result: [**`string/nil`**](../enums.md#lua_type) 最终生成的部件名；参数非法或取不到格子时返回 nil

- 该方法的其他说明：
  添加道具实例模型部位。先由 instId 换算出背包格子序号，再转调 AddModelPartByGrid：partName 为部件名、boneName 为挂点骨骼名、modelStr 为模型资源字符串；offset/rot/scale 缺省分别为 {x=0,y=0,z=0}、{x=0,y=0,z=0}、{x=1,y=1,z=1}，且位置会乘 100 转为内部单位。成功返回最终部件名，参数非法或取不到格子时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

Item:AddModelPart(
    playerid,
    1,                        -- instId 道具实例ID
    "part_head",              -- partName 部位名
    "bone_head",              -- boneName 挂点骨骼
    "models/part_head",       -- modelStr 模型资源
    { x = 0, y = 0, z = 0 },  -- offset
    { x = 0, y = 0, z = 0 },  -- rot
    { x = 1, y = 1, z = 1 }   -- scale
)
```

**参数含义**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `playerid` | number | 玩家迷你号 |
| `instId` | string | 道具实例ID（可先用 `GetInstIdByGridIndex` 由背包格子取到） |
| `partName` | string | 部件名（返回的可能是系统重命名后的名字） |
| `boneName` | string | 挂点骨骼名 |
| `modelStr` | string | 模型资源字符串 |
| `offset` | table | 相对位置 `{x,y,z}`，内部会 ×100，缺省 `{0,0,0}` |
| `rot` | table | 旋转 `{x,y,z}`，缺省 `{0,0,0}` |
| `scale` | table | 缩放 `{x,y,z}`，缺省 `{1,1,1}` |

> 本接口本质是把 `instId` 换算成背包格子序号后调 `AddModelPartByGrid`；如需按格子直接操作可用 `AddModelPartByGrid`。模型部位一般用于自定义枪械 / 装备实例。

```lua
local instId = Item:GetInstIdByGridIndex(playerid, gridIndex)
local partName = Item:AddModelPart(playerid, instId, "part1", "root", "newModel_11000005",
    { x = 0, y = 0, z = 0 }, { x = 0, y = 0, z = 0 }, { x = 1, y = 1, z = 1 })
if partName then
    print("添加成功", partName)
end
```


## AddModelPartByGrid [​](#addmodelpartbygrid)

`Item:AddModelPartByGrid(playerid, gridIndex, partName, boneName, modelStr, offset, rot, scale)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - gridIndex: [**`number`**](../enums.md#lua_type) 索引/列行号
  - partName: [**`string`**](../enums.md#lua_type) 模型部件名
  - boneName: [**`string`**](../enums.md#lua_type) 挂点骨骼名
  - modelStr: [**`string`**](../enums.md#lua_type) 模型资源字符串
  - offset: [**`table`**](../enums.md#lua_type) 位置偏移表 {x,y,z}（内部 ×100）
  - rot: [**`table`**](../enums.md#lua_type) 旋转表 {x,y,z}（角度）
  - scale: [**`table`**](../enums.md#lua_type) 缩放表 {x,y,z}

- 参数结构说明：

  **`offset`**

  `offset` / `rot` / `scale` 为三分量表（写法同 `Item:AddModelPart`）：

  ```lua
  Item:AddModelPartByGrid(Player:GetHostUin(), 0, "part_head", "bone_head", "models/part_head",
      { x = 0, y = 0, z = 0 }, { x = 0, y = 0, z = 0 }, { x = 1, y = 1, z = 1 })
  ```

- 返回值及类型：
  - result: [**`string/nil`**](../enums.md#lua_type) 最终生成的部件名（可能与传入不同）；失败返回 nil

- 该方法的其他说明：
  根据背包格子序号添加道具模型部位。经 _BeginModifyItemByGridIndex 定位格子，用 GunSmithMgr:BeginAddModelPart 构建部位并设置骨骼/模型/位置(×100)/旋转/缩放，再由 EndAddModelPart 提交，最后 EndModifyItem。成功返回最终部件名（可能与传入 partName 不同），失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据背包格子序号添加道具模型部位
    local result = Item:AddModelPartByGrid(Player:GetHostUin(), 0, "part1", "root", "newModel_11000005", { x = 0, y = 0, z = 0 }, { x = 0, y = 0, z = 0 }, { x = 1, y = 1, z = 1 })
    print(result)
```

**参数含义**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `playerid` | number | 玩家迷你号 |
| `gridIndex` | number | 目标背包格子序号 |
| `partName` | string | 部件名 |
| `boneName` | string | 挂点骨骼名 |
| `modelStr` | string | 模型资源字符串 |
| `offset` / `rot` / `scale` | table | 位置(×100) / 旋转 / 缩放，缺省 `{0,0,0}`、`{0,0,0}`、`{1,1,1}` |

> 该接口直接按格子定位道具（内部 `_BeginModifyItemByGridIndex`），无需先取实例ID；添加后返回最终部件名，失败返回 `nil`。


## AddSubModelPart [​](#addsubmodelpart)

`Item:AddSubModelPart(instId, partName, boneName, modelStr, offset, rot, scale)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - instId: [**`string`**](../enums.md#lua_type) 道具实例id
  - partName: [**`string`**](../enums.md#lua_type) 子部件名字
  - boneName: [**`string`**](../enums.md#lua_type) 挂点
  - modelStr: [**`string`**](../enums.md#lua_type) 模型
  - offset: [**`table`**](../enums.md#lua_type) 位置偏移
  - rot: [**`table`**](../enums.md#lua_type) 旋转
  - scale: [**`table`**](../enums.md#lua_type) 缩放

- 返回值及类型：
  - partName: [**`string / nil`**](../enums.md#lua_type) 部件名字

- 该方法的其他说明：
  给道具实例添加模型子部件；返回最终的部件名字；若界面依赖实例模型，需约0.5秒等待同步后再刷新  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local ret = Item:AddSubModelPart(instId, "gun1", "muzzle", "newModel_11000005", {x = 0, y = 0, z = 0}, {x = 0, y = 0, z = 0}, {x = 1, y = 1, z = 1})

if ret then

    print("添加子部件成功",ret)

end
```


## DeleteModelPart [​](#deletemodelpart)

`Item:DeleteModelPart(playerid, instId, partName)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - instId: [**`string`**](../enums.md#lua_type) 道具实例ID
  - partName: [**`string`**](../enums.md#lua_type) 要删除的模型部件名

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否删除成功

- 该方法的其他说明：
  删除道具实例的指定模型部位。先由 instId 换算出背包格子序号，再转调 DeleteModelPartByGrid；partName 为目标部件名。成功返回 true，失败返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 删除道具实例的指定模型部位
    local result = Item:DeleteModelPart(Player:GetHostUin(), "instId", "part1")
    print(result)
```


## DeleteModelPartByGrid [​](#deletemodelpartbygrid)

`Item:DeleteModelPartByGrid(playerid, gridIndex, partName)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - gridIndex: [**`number`**](../enums.md#lua_type) 索引/列行号
  - partName: [**`string`**](../enums.md#lua_type) 要删除的模型部件名

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否删除成功

- 该方法的其他说明：
  根据背包格子序号删除道具模型部位。经 _BeginModifyItemByGridIndex 定位格子后调用 GunSmithMgr:DeleteModelPart(partName)，最后 EndModifyItem。成功返回 true，参数非法或删除失败时返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据背包格子序号删除道具模型部位
    local result = Item:DeleteModelPartByGrid(Player:GetHostUin(), 0, "part1")
    print(result)
```


## DeleteSubModelPart [​](#deletesubmodelpart)

`Item:DeleteSubModelPart(instId, partName)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - instId: [**`string`**](../enums.md#lua_type) 道具实例id
  - partName: [**`string`**](../enums.md#lua_type) 子部件名字

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  删除道具实例的指定模型子部件  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local bool = Item:DeleteSubModelPart(instId, partName)
```


## PlayAct [​](#playact)

`Item:PlayAct(objid, animid, playmode)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 目标对象的对象ID
  - animid: [**`number`**](../enums.md#lua_type) 动作ID
  - playmode: [**`number`**](../enums.md#lua_type) 播放模式；取值见[枚举参考 · `AnimMode`](../enums.md#cmpenv-animmode)（共 4 项，如 `AnimMode.Loop`）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否播放成功（返回码为 ErrorCode.OK 时为 true）

- 该方法的其他说明：
  让对象播放指定动作。转调 itemApi:playAct(objid, animid, playmode)，当返回码为 ErrorCode.OK 时返回 true，否则返回 false（itemApi 未初始化时同样返回 false）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 让对象播放指定动作
    local result = Item:PlayAct(objid, 1, 0)
    print(result)
```

**参数含义**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `objid` | number | 目标对象ID |
| `animid` | number | 动作 / 动画ID |
| `playmode` | number | 播放模式 |

> 内部转调 `itemApi:playAct`，仅当返回码为 `ErrorCode.OK` 时返回 `true`；`itemApi` 未初始化（未 `OnInit`）时一律返回 `false`。


## ModifyGunAttr [​](#modifygunattr)

`Item:ModifyGunAttr(playerid, instId, key, value)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - instId: [**`string`**](../enums.md#lua_type) 道具实例ID
  - key: [**`string`**](../enums.md#lua_type) GunAttr 枪械属性名（见枚举 GunAttr）；取值见[枚举参考 · `GunAttr`](../enums.md#cmpenv-gunattr)（共 63 项，如 `GunAttr.AdsMoveSpeedBonus`）
  - value: [**`number/string/boolean`**](../enums.md#lua_type) 新属性值（类型须与 key 相匹配）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否修改成功

- 该方法的其他说明：
  修改枪械实例的指定属性。先由 instId 换算出背包格子序号，再转调 ModifyGunAttrByGrid，key 为 GunAttr 属性名、value 为新值。成功返回 true，失败返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 修改枪械实例的指定属性
    local result = Item:ModifyGunAttr(Player:GetHostUin(), "instId", GunAttr.BulletId, 0)
    print(result)
```


## ModifyGunAttrByGrid [​](#modifygunattrbygrid)

`Item:ModifyGunAttrByGrid(playerid, gridIndex, key, value)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - gridIndex: [**`number`**](../enums.md#lua_type) 索引/列行号
  - key: [**`string`**](../enums.md#lua_type) GunAttr 枪械属性名（见枚举 GunAttr）；取值见[枚举参考 · `GunAttr`](../enums.md#cmpenv-gunattr)（共 63 项，如 `GunAttr.AdsMoveSpeedBonus`）
  - value: [**`number/string/boolean`**](../enums.md#lua_type) 新属性值（类型须与 key 相匹配）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否修改成功

- 该方法的其他说明：
  根据背包格子序号修改枪械实例属性。先用 GunAttrCfg 校验 key 与 value 的类型/枚举，再经 _BeginModifyItemByGridIndex 定位格子并按值类型调用 GunSmithMgr:ModifyGunAttrNumber/Str/Bool。成功返回 true，失败返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据背包格子序号修改枪械实例属性
    local result = Item:ModifyGunAttrByGrid(Player:GetHostUin(), 0, GunAttr.BulletId, 0)
    print(result)
```

**行为说明**

- `key` 必须是 `GunAttrCfg` 中登记的 `GunAttr` 属性名；`value` 的类型须与配置一致（`enum` 会经 `GunAttrCfg.EnumCheck` 校验）。
- 校验通过后经 `_BeginModifyItemByGridIndex` 定位格子，按值类型分别调用 `ModifyGunAttrNumber` / `ModifyGunAttrStr` / `ModifyGunAttrBool`。
- 任一校验或调用失败即返回 `false`，成功返回 `true`。


## ModifyGunAttribute [​](#modifygunattribute)

`Item:ModifyGunAttribute(instId, key, value)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - instId: [**`string`**](../enums.md#lua_type) 道具实例id
  - key: [**`string`**](../enums.md#lua_type) 属性的枚举(GunAttr) GunAttr；取值见[枚举参考 · `GunAttr`](../enums.md#cmpenv-gunattr)（共 63 项，如 `GunAttr.AdsMoveSpeedBonus`）
  - value: [**`number / string / boolean`**](../enums.md#lua_type) 值

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  通过道具实例id修改枪械属性（key 指定）；value 类型需与该属性枚举匹配  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local bool = Item:ModifyGunAttribute(instId, key, value)
```


## ModifyModelPart [​](#modifymodelpart)

`Item:ModifyModelPart(playerid, instId, partName, boneName, modelStr, offset, rot, scale)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - instId: [**`string`**](../enums.md#lua_type) 道具实例ID
  - partName: [**`string`**](../enums.md#lua_type) 要修改的模型部件名
  - boneName: [**`string`**](../enums.md#lua_type) 新的挂点骨骼名（不传则不改）
  - modelStr: [**`string`**](../enums.md#lua_type) 新的模型资源字符串（不传则不改）
  - offset: [**`table`**](../enums.md#lua_type) 新的位置偏移表 {x,y,z}（不传则不改，内部 ×100）
  - rot: [**`table`**](../enums.md#lua_type) 新的旋转表 {x,y,z}（不传则不改）
  - scale: [**`table`**](../enums.md#lua_type) 新的缩放表 {x,y,z}（不传则不改）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否修改成功

- 该方法的其他说明：
  修改道具实例已有模型部位的属性。先由 instId 换算出背包格子序号，再转调 ModifyModelPartByGrid；仅对传入非空的 boneName/modelStr/offset/rot/scale 生效。成功返回 true，失败返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 修改道具实例已有模型部位的属性
    local result = Item:ModifyModelPart(Player:GetHostUin(), "instId", "part1", "root", "newModel_11000005", { x = 0, y = 0, z = 0 }, { x = 0, y = 0, z = 0 }, { x = 1, y = 1, z = 1 })
    print(result)
```


## ModifyModelPartByGrid [​](#modifymodelpartbygrid)

`Item:ModifyModelPartByGrid(playerid, gridIndex, partName, boneName, modelStr, offset, rot, scale)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - gridIndex: [**`number`**](../enums.md#lua_type) 索引/列行号
  - partName: [**`string`**](../enums.md#lua_type) 要修改的模型部件名
  - boneName: [**`string`**](../enums.md#lua_type) 新的挂点骨骼名（不传则不改）
  - modelStr: [**`string`**](../enums.md#lua_type) 新的模型资源字符串（不传则不改）
  - offset: [**`table`**](../enums.md#lua_type) 新的位置偏移表 {x,y,z}（不传则不改，内部 ×100）
  - rot: [**`table`**](../enums.md#lua_type) 新的旋转表 {x,y,z}（不传则不改）
  - scale: [**`table`**](../enums.md#lua_type) 新的缩放表 {x,y,z}（不传则不改）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否修改成功

- 该方法的其他说明：
  根据背包格子序号修改已有模型部位。经 _BeginModifyItemByGridIndex 定位格子后按部件名取部位，对传入的 boneName/modelStr/offset(×100)/rot/scale 分别设置并标记改动，最后 EndModifyItem。成功返回 true，部件不存在或无部位时返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据背包格子序号修改已有模型部位
    local result = Item:ModifyModelPartByGrid(Player:GetHostUin(), 0, "part1", "root", "newModel_11000005", { x = 0, y = 0, z = 0 }, { x = 0, y = 0, z = 0 }, { x = 1, y = 1, z = 1 })
    print(result)
```


## ReplaceSubModelPart [​](#replacesubmodelpart)

`Item:ReplaceSubModelPart(instId, partName, boneName, modelStr, offset, rot, scale)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - instId: [**`string`**](../enums.md#lua_type) 道具实例id
  - partName: [**`string`**](../enums.md#lua_type) 子部件名字
  - boneName: [**`string`**](../enums.md#lua_type) 挂点
  - modelStr: [**`string`**](../enums.md#lua_type) 模型
  - offset: [**`table`**](../enums.md#lua_type) 位置偏移
  - rot: [**`table`**](../enums.md#lua_type) 旋转
  - scale: [**`table`**](../enums.md#lua_type) 缩放

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  修改/替换道具实例的指定模型子部件（通过子部件名、挂点等信息）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local bool = Item:ReplaceSubModelPart(instId, partName, boneName, modelStr, offset, rot, scale)
```


## EmpowerEquipOrGunForPlayer [​](#empowerequiporgunforplayer)

`Item:EmpowerEquipOrGunForPlayer(playerid, gridIndex, data)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_InternalApi"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - gridIndex: [**`number`**](../enums.md#lua_type) 索引/列行号
  - data: [**`table`**](../enums.md#lua_type) 表/数据结构

- 参数结构说明：

  **`data`**

  `data` 为词条数组，每个元素结构：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `entryID` | number | 词条 ID |
  | `quality` | number | 词条品质 |
  | `lock` | boolean | 是否锁定（锁定后不会被洗炼替换） |

  ```lua
  Item:EmpowerEquipOrGunForPlayer(Player:GetHostUin(), 0, {
      { entryID = 1, quality = 2, lock = false },
  })
  ```

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回Empower枪械玩家（类型：boolean）

- 该方法的其他说明：
  为指定玩家的装备或枪械注入模组强化词条（`gridIndex` 为格子索引，`data` 为词条配置表）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

-- data 为「词条」数组：entryID 词条ID / quality 品质 / lock 是否锁定
local ok = Item:EmpowerEquipOrGunForPlayer(playerid, 0, {
    { entryID = 1, quality = 2, lock = false },
    { entryID = 2, quality = 1, lock = true },
})
print("赋能结果:", ok)
```


## FreshPowerEquipOrGunForPlayer [​](#freshpowerequiporgunforplayer)

`Item:FreshPowerEquipOrGunForPlayer(playerid, gridIndex)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_InternalApi"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - gridIndex: [**`number`**](../enums.md#lua_type) 索引/列行号

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回Power装备枪械玩家（类型：boolean）

- 该方法的其他说明：
  刷新指定玩家装备或枪械的能量（按背包格子索引 `gridIndex`）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 刷新指定玩家装备或枪械的能量（按背包格子索引 gridIndex）
    local result = Item:FreshPowerEquipOrGunForPlayer(Player:GetHostUin(), 0)
    print(result)
```


## LevelUpEquipOrGunForPlayer [​](#levelupequiporgunforplayer)

`Item:LevelUpEquipOrGunForPlayer(playerid, gridIndex)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_InternalApi"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - gridIndex: [**`number`**](../enums.md#lua_type) 索引/列行号

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回等级Up枪械玩家（类型：boolean）

- 该方法的其他说明：
  升级指定玩家的装备或枪械（按背包格子索引 `gridIndex`）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 升级指定玩家的装备或枪械（按背包格子索引 gridIndex）
    local result = Item:LevelUpEquipOrGunForPlayer(Player:GetHostUin(), 0)
    print(result)
```


## RandomItemID [​](#randomitemid)

`Item:RandomItemID()`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - num: [**`number`**](../enums.md#lua_type) 道具ID

- 该方法的其他说明：
  在资源库里随机获取一个道具ID  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local itemID = Item:RandomItemID()

if itemID then

    print("随机生成的物品ID", itemID)

end
```


## RandomProjectileID [​](#randomprojectileid)

`Item:RandomProjectileID()`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - num: [**`number`**](../enums.md#lua_type) 道具ID

- 该方法的其他说明：
  在资源库里随机获取一个投掷物ID  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local projectileID = Item:RandomProjectileID()

if projectileID then

    print("随机生成的投射物ID", projectileID)

end
```
