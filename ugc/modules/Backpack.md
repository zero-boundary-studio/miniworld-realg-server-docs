# Backpack 背包接口

> **realG 环境调用方式**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。
> 在 realG 中，请把调用前缀 `Backpack:` 替换为 `ServiceEnv.Backpack:`（推荐，带框架包装与限频/日志）；也可用未包装的 `Service.Backpack:`。
> 方法签名末尾的参数列表、返回值、说明与示例均保持官方 UGC 环境写法，参数语义不变。

---


> 本页方法**签名以 3.0 引擎源码 `services/Backpack.lua` 为准**；**说明优先采用官方 Wiki**，官方未收录的接口由源码推断生成。
> **调用前缀**：`Backpack` （即源码中的 `local Backpack = {}` 类）。
> 说明来源约定：标注「（来源：官方 Wiki）」的为官方文档原文；标注「由源码推断」的为基于引擎源码的推断，请以游戏内实际表现为准。

本类共提取 **73** 个公开方法（其中 **40** 个有官方 Wiki 说明）。

> API 可用性（DevApiCfg）：可调用 **43** ｜ 🔒 仅 services **30** ｜ 🚫 未登记 **0**。
> 调用限制（DevApiCfg）：🔐 白名单 **1** ｜ ⏱ 限频 **0** ｜ 🔁 同步参数/重发 **0**（逐条写在每个接口的「调用限制」里）。
> 标记说明：**无标记** = 登记于 `devServices`，组件脚本可直接调用；🔒 = 仅在 `services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）；🚫 = `services` / `devServices` 均未登记；🔐 = 带 `[DevApiRType.WhiteList]` 白名单限制（需命中白名单才可调用）；⏱ = 带 `TimeLimit` / `Uin_TimeLimit` 限频。标记可叠加，如 `🔒🔐`、`🔐⏱`。

## 方法列表

| 方法 | 简介 |
| --- | --- |
| [GetAllBackPackInstanceIds](#getallbackpackinstanceids) | 📘 获取指定背包栏中所有道具实例的ID列表 |
| [GetBackpackBarEmptyGridList](#getbackpackbaremptygridlist) 🔒 | 💡 获取背包栏的空格子列表 |
| [GetBackpackBarIDRange](#getbackpackbaridrange) 🔒 | 💡 获取背包栏的格子ID范围（起始ID begid、结束ID endid，多返回值） |
| [GetBackpackBarItemList](#getbackpackbaritemlist) 🔒 | 💡 获取背包栏的道具列表 |
| [GetBackpackBarSize](#getbackpackbarsize) 🔒 | 💡 获取背包栏的格子数量 |
| [GetBackpackBarValidList](#getbackpackbarvalidlist) 🔒 | 💡 获取背包栏的有效道具列表 |
| [GetBackpackBarValidListExtend](#getbackpackbarvalidlistextend) 🔒 | 💡 获取背包栏的有效道具列表（扩展版，由源码逐格遍历统计） |
| [GetBackpackNum](#getbackpacknum) 🔒 | 💡 获取玩家背包（背包栏）的格子数量 |
| [SetBackPackNum](#setbackpacknum) | 📘 设置玩家背包的格子数量（范围0-100） |
| [GetGridAttr](#getgridattr) | 📘 获取背包格子的指定属性值（支持道具数量、耐久度、韧性） |
| [SetGridAttr](#setgridattr) | 📘 设置背包格子的指定属性值（支持道具数量、耐久度、韧性，会自动限制在有效范围内） |
| [GetGridDurability](#getgriddurability) 🔒 | 💡 获取格子道具的当前耐久度和最大耐久度（多返回值） |
| [GetGridEnchantList](#getgridenchantlist) 🔒 | 💡 获取格子上道具的附魔列表 |
| [GetGridGunInfo](#getgridguninfo) 🔐 | 💡 获取枪械道具的格子枪械信息（JSON 解码为 table） |
| [GetGridInfoByIndex](#getgridinfobyindex) 🔒 | 💡 根据格子序号获取格子信息（已解析为 table） |
| [SetGridInfoByIndex](#setgridinfobyindex) 🔒 | 💡 根据格子序号写入格子信息 |
| [GetGridInfoByItemidAndNum](#getgridinfobyitemidandnum) 🔒 | 💡 根据道具ID和数量构造一个格子信息模板表 |
| [GetGridInfos](#getgridinfos) | 📘 批量获取背包和快捷栏连续格子的信息数据（需要连续格子否则返回nil） |
| [LoadGridInfos](#loadgridinfos) | 📘 加载背包和快捷栏格子信息数据（需要相应格子没有道具否则会加载失败） |
| [SetGridItem](#setgriditem) | 📘 设置背包指定格子中的道具（对应UGC3.0版本） |
| [GetGridItemID](#getgriditemid) | 📘 获取指定背包格子中的道具ID和数量 |
| [GetGridItemName](#getgriditemname) | 📘 获取指定背包格子中道具的名称 |
| [GetGridNum](#getgridnum) 🔒 | 💡 获取指定格子中道具的数量 |
| [SetGridsLock](#setgridslock) | 📘 设置背包和快捷栏连续格子的锁定状态（需要连续格子否则返回失败） |
| [GetGridStack](#getgridstack) 🔒 | 💡 获取指定格子道具的当前数量和堆叠上限（多返回值） |
| [GetGridToolType](#getgridtooltype) 🔒 | 💡 获取格子道具的工具类型 |
| [GetGunInstIdInBackpack](#getguninstidinbackpack) | 📘 获取背包中所有实例化的枪械ID列表（仅返回未锁定格子的枪械） |
| [GetInstIdByGridIndex](#getinstidbygridindex) | 📘 根据背包索引获取道具实例ID（格子未锁定才能获取） |
| [HasItemByBackpackBar](#hasitembybackpackbar) | 📘 检测指定背包栏中是否持有指定道具 |
| [GetItemCountInNormalPack](#getitemcountinnormalpack) 🔒 | 💡 获取玩家普通背包（不含快捷栏）中指定道具的数量 |
| [GetItemNum](#getitemnum) | 📘 获取背包中指定道具的总数量，并返回装有该道具的格子ID数组（可选择是否包含装备栏 |
| [GetItemNumByBackpackBar](#getitemnumbybackpackbar) | 📘 获取指定背包栏中指定道具的总数量，并返回装有该道具的格子ID数组 |
| [GetItemUsrerExp](#getitemusrerexp) 🔒 | 💡 读取格子信息表中道具的自定义经验值 |
| [GetItemUsrerinfo](#getitemusrerinfo) 🔒 | 💡 读取格子信息表中道具的自定义名称、描述和经验值（多返回值） |
| [SetItemUsrerinfo](#setitemusrerinfo) 🔒 | 💡 设置格子信息表中道具的自定义名称、描述和经验值 |
| [IsLock](#islock) | 📘 获取背包格子是否锁定（1.48+版本，参数错误返回true） |
| [GetMouseAttchedGridId](#getmouseattchedgridid) 🔒 | 💡 获取鼠标当前吸附（拖拽拾取）的格子ID |
| [GetNotRodResIdGridId](#getnotrodresidgridid) 🔒 | 💡 获取背包栏中非鱼竿（工具类型≠31）的格子信息列表 |
| [GetRodResIdList](#getrodresidlist) 🔒 | 💡 获取背包栏中所有鱼竿（工具类型=31）的结果列表 |
| [CalcSpaceNumForItem](#calcspacenumforitem) | 📘 计算背包（包含背包栏、快捷栏）能存放指定道具的剩余总数量 |
| [GetUserDataByGridId](#getuserdatabygridid) 🔒 | 💡 根据格子序号读取该格道具的自定义数值数据（userdata_s，已解析为 table） |
| [SetUserDataByGridId](#setuserdatabygridid) 🔒 | 💡 根据格子序号写入该格道具的自定义数值数据（userdata_s，写入前 JSON 编码） |
| [CreateGunInBackpack](#createguninbackpack) | 📘 在玩家的背包内创建一把实例化的枪械（格子未锁定才能创建） |
| [CreateItem](#createitem) | 📘 创建指定数量的道具到玩家背包（可指定优先存放位置，背包满时生成掉落物） |
| [AddItem](#additem) | 📘 向玩家背包添加指定数量的道具（可指定优先存放位置） |
| [CreateItemInstInBackpack](#createiteminstinbackpack) | 📘 在玩家的背包内创建一个道具实例（格子未锁定才能创建） |
| [ClearAllPack](#clearallpack) | 📘 清空玩家所有背包栏中的道具（包含背包栏、快捷栏、装备栏） |
| [RemoveGridItem](#removegriditem) | 📘 移除背包格内一定数量道具 |
| [RemoveGridItemByItemID](#removegriditembyitemid) | 📘 移除背包内一定数量道具，通过道具ID移除，默认全部移除 |
| [ClearGrids](#cleargrids) | 📘 批量清理背包连续格子的数据（需要连续格子否则返回失败） |
| [ClearPack](#clearpack) | 📘 清空指定背包栏中的所有道具 |
| [PlayShortCutItemEffect](#playshortcutitemeffect) | 💡 在玩家手持指定道具时播放快捷键特效 |
| [StopShortCutItemEffect](#stopshortcutitemeffect) | 📘 停止玩家手持指定类型道具时播放的特效 |
| [PlayShortCutItemParticle](#playshortcutitemparticle) | 📘 在玩家手持指定道具时播放粒子特效（可设置偏移、旋转和缩放） |
| [PlayShortCutIxEffect](#playshortcutixeffect) | 💡 播放指定快捷键编号（Ix=编号）的特效 |
| [StopShortCutIxEffect](#stopshortcutixeffect) | 📘 停止玩家手持道具上播放的特效 |
| [PlayShortCutIxParticle](#playshortcutixparticle) | 📘 在玩家手持道具上播放粒子特效（可设置偏移、旋转和缩放） |
| [MoveGridItem](#movegriditem) | 📘 将指定格子的道具移动到目标格子，默认全部转移 |
| [SortPack](#sortpack) 🔒 | 💡 整理（排序）背包指定格子 |
| [ActCreateEquip](#actcreateequip) 🔒 | 💡 让玩家装备指定装备 |
| [ActDestructEquip](#actdestructequip) | 📘 销毁指定装备栏中的装备 |
| [ActEquipOffByEquipID](#actequipoffbyequipid) | 📘 让玩家脱下指定装备栏中的装备（可指定移动到目标格子，否则自动寻找空格子或丢弃） |
| [ActEquipUpByResID](#actequipupbyresid) | 📘 让玩家穿上指定装备（自动从背包或快捷栏查找并装备） |
| [AutoMoveGridItem](#automovegriditem) 🔒 | 💡 按目标背包栏类型自动移动格子道具 |
| [DecodeGridInfo](#decodegridinfo) | 📘 解析格子信息数据（将GetGridInfos返回的字符串解析为表格） |
| [DiscardItem](#discarditem) | 📘 丢弃指定背包格子中的道具，可设置是否允许拾取 |
| [DiscardItemByID](#discarditembyid) | 📘 通过道具ID丢弃背包中指定数量的道具 |
| [EncodeTableGridInfo](#encodetablegridinfo) | 📘 将解析的格子信息数据打包为字符串 |
| [EnoughGridForItemMaxNum](#enoughgridforitemmaxnum) 🔒 | 💡 计算背包与快捷栏还能存放指定道具的最大数量（按堆叠上限） |
| [EnoughSpaceForItem](#enoughspaceforitem) | 📘 检查背包（包含背包栏、快捷栏）是否有足够的空间存放指定数量的道具 |
| [GridInfoToString](#gridinfotostring) 🔒 | 💡 将格子信息表编码为 JSON 字符串 |
| [StringToGridInfo](#stringtogridinfo) 🔒 | 💡 将 JSON 字符串解析为格子信息表（table） |
| [SwapGridItem](#swapgriditem) | 📘 交换两个背包格子中的道具位置 |

## 详细接口

## GetAllBackPackInstanceIds [​](#getallbackpackinstanceids)

`Backpack:GetAllBackPackInstanceIds(playerid, bartype)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - bartype: [**`number`**](../enums.md#lua_type) 快捷栏枚举(BackpackType) BackpackType；取值见[枚举参考 · `BackpackType`](../enums.md#cmpenv-backpacktype)（共 4 项，如 `BackpackType.Shortcut`）

- 返回值及类型：
  - ids: [**`table`**](../enums.md#lua_type) 道具实例ID数组

- 返回表字段：

  返回背包内全部道具实例 ID 数组：

  ```lua
  local ids = Backpack:GetAllBackPackInstanceIds(Player:GetHostUin(), BackpackType.Inventory)
  ```

- 该方法的其他说明：
  获取指定背包栏中所有道具实例的ID列表  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local ids = Backpack:GetAllBackPackInstanceIds(playerid, bartype)
```


## GetBackpackBarEmptyGridList [​](#getbackpackbaremptygridlist)

`Backpack:GetBackpackBarEmptyGridList(playerid, bartype)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - bartype: [**`number`**](../enums.md#lua_type) 类型/枚举；取值见[枚举参考 · `BackpackType`](../enums.md#cmpenv-backpacktype)（共 4 项，如 `BackpackType.Shortcut`）

- 返回值及类型：
  - result: [**`number/table`**](../enums.md#lua_type) 依次返回 空格子数量、空格子ID数组；接口失败返回 nil

- 返回表字段：

  返回两个值：空格子数量 + 空格子 ID 数组：

  ```lua
  local num, ids = Backpack:GetBackpackBarEmptyGridList(Player:GetHostUin(), BackpackType.Inventory)
  ```

- 该方法的其他说明：
  获取背包栏的空格子列表。调用内部接口，成功时依次返回空格子数量 num 与空格子ID数组 arr，接口失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取背包栏的空格子列表
    local result = Backpack:GetBackpackBarEmptyGridList(Player:GetHostUin(), BackpackType.Inventory)
    print(result)
```


## GetBackpackBarIDRange [​](#getbackpackbaridrange)

`Backpack:GetBackpackBarIDRange(bartype, objid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - bartype: [**`number`**](../enums.md#lua_type) 类型/枚举；取值见[枚举参考 · `BackpackType`](../enums.md#cmpenv-backpacktype)（共 4 项，如 `BackpackType.Shortcut`）
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`number/nil`**](../enums.md#lua_type) 依次返回 起始格ID begid、结束格ID endid（多返回值）；类型无效或扩展栏未开启返回 nil

- 该方法的其他说明：
  获取背包栏的格子ID范围（起始ID begid、结束ID endid，多返回值）。按 bartype 分派：快捷栏固定 8 格、背包栏按玩家背包格数、装备栏到披风槽、扩展栏从 58000 起按扩展容量；类型无效或扩展栏未开启返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取背包栏的格子ID范围（起始ID begid、结束ID endid，多返回值）
    local result = Backpack:GetBackpackBarIDRange(BackpackType.Shortcut, Player:GetHostUin())
    print(result)
```


## GetBackpackBarItemList [​](#getbackpackbaritemlist)

`Backpack:GetBackpackBarItemList(playerid, bartype)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - bartype: [**`number`**](../enums.md#lua_type) 类型/枚举；取值见[枚举参考 · `BackpackType`](../enums.md#cmpenv-backpacktype)（共 4 项，如 `BackpackType.Shortcut`）

- 返回值及类型：
  - result: [**`number/table`**](../enums.md#lua_type) 依次返回 道具数量、道具列表；接口失败返回 nil

- 返回表字段：

  返回两个值：道具数量 + 道具列表（列表元素为道具 ID 序列，按格子顺序）：

  ```lua
  local num, list = Backpack:GetBackpackBarItemList(Player:GetHostUin(), BackpackType.Inventory)
  ```

- 该方法的其他说明：
  获取背包栏的道具列表。调用内部接口，成功时依次返回道具数量 num 与列表 arr，接口失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取背包栏的道具列表
    local result = Backpack:GetBackpackBarItemList(Player:GetHostUin(), BackpackType.Inventory)
    print(result)
```


## GetBackpackBarSize [​](#getbackpackbarsize)

`Backpack:GetBackpackBarSize(bartype, objid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - bartype: [**`number`**](../enums.md#lua_type) 类型/枚举；取值见[枚举参考 · `BackpackType`](../enums.md#cmpenv-backpacktype)（共 4 项，如 `BackpackType.Shortcut`）
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`number/nil`**](../enums.md#lua_type) 背包栏的格子数量（endid - begid + 1）；ID范围无效返回 nil

- 该方法的其他说明：
  获取背包栏的格子数量。基于 GetBackpackBarIDRange 得到的起止ID计算（endid - begid + 1）；ID范围无效时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取背包栏的格子数量
    local result = Backpack:GetBackpackBarSize(BackpackType.Shortcut, Player:GetHostUin())
    print(result)
```


## GetBackpackBarValidList [​](#getbackpackbarvalidlist)

`Backpack:GetBackpackBarValidList(playerid, bartype)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - bartype: [**`number`**](../enums.md#lua_type) 类型/枚举；取值见[枚举参考 · `BackpackType`](../enums.md#cmpenv-backpacktype)（共 4 项，如 `BackpackType.Shortcut`）

- 返回值及类型：
  - result: [**`number/table`**](../enums.md#lua_type) 依次返回 有效数量、有效列表；接口失败返回 nil

- 该方法的其他说明：
  获取背包栏的有效道具列表。调用内部接口，成功时依次返回有效数量 num 与列表 arr，接口失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取背包栏的有效道具列表
    local result = Backpack:GetBackpackBarValidList(Player:GetHostUin(), BackpackType.Inventory)
    print(result)
```


## GetBackpackBarValidListExtend [​](#getbackpackbarvalidlistextend)

`Backpack:GetBackpackBarValidListExtend(playerid, bartype)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - bartype: [**`number`**](../enums.md#lua_type) 类型/枚举；取值见[枚举参考 · `BackpackType`](../enums.md#cmpenv-backpacktype)（共 4 项，如 `BackpackType.Shortcut`）

- 返回值及类型：
  - result: [**`number/table`**](../enums.md#lua_type) 依次返回 有效项数量、有效项列表（每项含 gridid/itemid/itemnum）；无有效项返回 nil

- 返回表字段：

  返回两个值：有效项数量 + 列表；列表元素结构：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `gridid` | number | 格子 ID |
  | `itemid` | number | 道具 ID |
  | `itemnum` | number | 数量 |

  ```lua
  local num, list = Backpack:GetBackpackBarValidListExtend(Player:GetHostUin(), BackpackType.Inventory)
  for _, v in ipairs(list or {}) do print(v.gridid, v.itemid, v.itemnum) end
  ```

- 该方法的其他说明：
  获取背包栏的有效道具列表（扩展版，由源码逐格遍历统计）。跳过锁定格子，收集道具ID非空且数量大于 0 的格子，每项含 gridid/itemid/itemnum；装备栏会额外遍历自定义装备槽；无有效项返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()
local bartype = BackpackType.Inventory

local num, list = Backpack:GetBackpackBarValidListExtend(playerid, bartype)
print("有效道具数:", num)

if list then
    for i, v in ipairs(list) do
        print(i, v.gridid, v.itemid, v.itemnum)
    end
end
```

**返回值结构**

依次返回 有效项数量 `num` 与列表 `arr`；`arr` 每项为：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `gridid` | number | 格子ID |
| `itemid` | number | 该格道具配置ID |
| `itemnum` | number | 该格道具数量 |

仅统计**未锁定**、道具ID非空且数量 > 0 的格子；`bartype` 为装备栏时会额外遍历 `Custom1`~`Custom3` 自定义装备槽。无有效项时返回 `nil`。

```lua
local num, arr = Backpack:GetBackpackBarValidListExtend(Player:GetHostUin(), BackpackType.Inventory)
if arr then
    for i = 1, num do
        print(arr[i].gridid, arr[i].itemid, arr[i].itemnum)
    end
end
```


## GetBackpackNum [​](#getbackpacknum)

`Backpack:GetBackpackNum(playerid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`number/nil`**](../enums.md#lua_type) 玩家背包（背包栏）的格子数量；playerid 非法或背包不存在返回 nil

- 该方法的其他说明：
  获取玩家背包（背包栏）的格子数量。playerid 非数字或背包不存在返回 nil，否则返回背包实例的格数。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取玩家背包（背包栏）的格子数量
    local result = Backpack:GetBackpackNum(Player:GetHostUin())
    print(result)
```


## SetBackPackNum [​](#setbackpacknum)

`Backpack:SetBackPackNum(playerid, num)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - num: [**`number`**](../enums.md#lua_type) 背包格子数量（范围0-100）

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  设置玩家背包的格子数量（范围0-100）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Backpack:SetBackPackNum(Player:GetHostUin(),33);

return result
```


## GetGridAttr [​](#getgridattr)

`Backpack:GetGridAttr(playerid, gridid, attr)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - gridid: [**`number`**](../enums.md#lua_type) 格子ID
  - attr: [**`number`**](../enums.md#lua_type) 属性枚举(GridAttr) GridAttr；取值见[枚举参考 · `GridAttr`](../enums.md#cmpenv-gridattr)（共 3 项，如 `GridAttr.ItemNum`）

- 返回值及类型：
  - num: [**`number`**](../enums.md#lua_type) 属性值

- 该方法的其他说明：
  获取背包格子的指定属性值（支持道具数量、耐久度、韧性）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local ret = Backpack:SetGridAttr(playerid, gridid,GridAttr.ItemNum,2)

    print("设置格子道具数量", ret) --如果数量超过最大堆叠数 则取最大堆叠数

    local num1 = Backpack:SetGridAttr(playerid, gridid,GridAttr.Durable,100)

    print("设置格子耐久度", num1) --最大耐久为0，设置值直接返回false

    -- local num2 = Backpack:SetGridAttr(playerid, gridid,GridAttr.Toughness)

    -- print("设置格子韧性", num2) --最大韧性为0，设置值直接返回false

    return ret and num1

end

function BackpackTask:GetGridAttr()

    local playerid = Player:GetHostUin()

    local gridid = 2

    --Backpack:GetGridAttr

    local num = Backpack:GetGridAttr(playerid, gridid,GridAttr.ItemNum)

    print("获取格子属性", num)
```


## SetGridAttr [​](#setgridattr)

`Backpack:SetGridAttr(playerid, gridid, attr, value)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - gridid: [**`number`**](../enums.md#lua_type) 格子ID
  - attr: [**`number`**](../enums.md#lua_type) 属性枚举(GridAttr) GridAttr；取值见[枚举参考 · `GridAttr`](../enums.md#cmpenv-gridattr)（共 3 项，如 `GridAttr.ItemNum`）
  - value: [**`number`**](../enums.md#lua_type) 属性值

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  设置背包格子的指定属性值（支持道具数量、耐久度、韧性，会自动限制在有效范围内）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local bool = Backpack:SetGridAttr(playerid, gridid, attr, value)
```


## GetGridDurability [​](#getgriddurability)

`Backpack:GetGridDurability(playerid, gridid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - gridid: [**`number`**](../enums.md#lua_type) 格子ID

- 返回值及类型：
  - result: [**`number/nil`**](../enums.md#lua_type) 依次返回 当前耐久、最大耐久（多返回值）；非法输入或格子无效返回 nil

- 该方法的其他说明：
  获取格子道具的当前耐久度和最大耐久度（多返回值）。校验 playerid/gridid 为数字且格子未锁定后，读取格子实例的当前耐久与最大耐久；非法输入或格子无效返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取格子道具的当前耐久度和最大耐久度（多返回值）
    local result = Backpack:GetGridDurability(Player:GetHostUin(), 0)
    print(result)
```


## GetGridEnchantList [​](#getgridenchantlist)

`Backpack:GetGridEnchantList(playerid, gridid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - gridid: [**`number`**](../enums.md#lua_type) 格子ID

- 返回值及类型：
  - result: [**`number/table`**](../enums.md#lua_type) 依次返回 附魔数量、附魔列表；接口失败返回 nil

- 返回表字段：

  返回两个值：附魔数量 + 附魔列表（元素为附魔数据表）：

  ```lua
  local num, list = Backpack:GetGridEnchantList(Player:GetHostUin(), 0)
  ```

- 该方法的其他说明：
  获取格子上道具的附魔列表。调用内部接口，成功时依次返回附魔数量 num 与列表 arr，接口失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取格子上道具的附魔列表
    local result = Backpack:GetGridEnchantList(Player:GetHostUin(), 0)
    print(result)
```


## GetGridGunInfo [​](#getgridguninfo)

`Backpack:GetGridGunInfo(itemid, num)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_InternalApi"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - itemid: [**`number/string`**](../enums.md#lua_type) 道具ID
  - num: [**`number`**](../enums.md#lua_type) 数量

- 返回值及类型：
  - result: [**`nil/table`**](../enums.md#lua_type) 返回获取到的格子枪械信息（类型：nil/table）

- 返回表字段：

  返回枪械信息表（由 `AIFunctionMgr:GetGridGunInfo` 的 JSON 文本解析而来，字段随枪械配置）：

  ```lua
  local info = Backpack:GetGridGunInfo(11203, 1)
  if info then for k, v in pairs(info) do print(k, v) end end
  ```

- 该方法的其他说明：
  获取枪械道具的格子枪械信息（JSON 解码为 table）。字符串道具ID先转为配置ID，无效返回 nil；由 AIFunctionMgr 返回并解析，解析失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取枪械道具的格子枪械信息（JSON 解码为 table）
    local result = Backpack:GetGridGunInfo(11203, 1)
    print(result)
```


## GetGridInfoByIndex [​](#getgridinfobyindex)

`Backpack:GetGridInfoByIndex(playerid, gridid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - gridid: [**`number`**](../enums.md#lua_type) 格子ID

- 返回值及类型：
  - result: [**`nil/table`**](../enums.md#lua_type) 返回获取到的格子信息序号（类型：nil/table）

- 返回表字段：

  返回格子信息表（格子为空/被锁/解析失败返回 `nil`）：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `itemid` | number | 道具配置 ID |
  | `num` | number | 数量 |
  | `durable` | number | 耐久，`-1` 表示无耐久 |
  | `userdata` | number | 数字型自定义数据 |
  | `userdata_s` | string | 字符串型自定义数据（JSON 文本） |

  ```lua
  local info = Backpack:GetGridInfoByIndex(Player:GetHostUin(), 0)
  print(info and info.itemid, info and info.num)
  ```

- 该方法的其他说明：
  根据格子序号获取格子信息（已解析为 table）。要求背包存在、格子未锁定且格子信息非空，随后对 JSON 字符串解码；任一条件不满足或解码失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()
local gridid = BackpackBeginIndex.Inventory

local info = Backpack:GetGridInfoByIndex(playerid, gridid)

if info then
    print("道具ID:", info.itemid, "数量:", info.num, "耐久:", info.durable)
else
    print("该格子为空或已锁定")
end
```


## SetGridInfoByIndex [​](#setgridinfobyindex)

`Backpack:SetGridInfoByIndex(playerid, gridid, gridinfo)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - gridid: [**`number`**](../enums.md#lua_type) 格子ID
  - gridinfo: [**`table`**](../enums.md#lua_type) 格子信息表（结构同 GetGridInfoByIndex 返回值）

- 参数结构说明：

  **`gridinfo`**

  `gridinfo` 为格子信息表（字段与 `GetGridInfoByIndex` 返回值一致）：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `itemid` | number | 道具配置 ID |
  | `num` | number | 数量 |
  | `durable` | number | 耐久，`-1` 表示无耐久 |
  | `userdata` | number | 数字型自定义数据 |
  | `userdata_s` | string | 字符串型自定义数据（JSON 文本） |

  ```lua
  Backpack:SetGridInfoByIndex(Player:GetHostUin(), 0, {
      itemid = 11203, num = 1, durable = -1,
  })
  ```

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否写入成功（调用 setGridJsonxxInfo 的结果）；条件不满足返回 false

- 该方法的其他说明：
  根据格子序号写入格子信息。要求背包存在、格子未锁定且 gridinfo 为 table，转换为 jsonxx 对象后调用 setGridJsonxxInfo 写入并释放对象；条件不满足返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据格子序号写入格子信息
    local result = Backpack:SetGridInfoByIndex(Player:GetHostUin(), 0, Backpack:GetGridInfoByIndex(playerid, gridid))
    print(result)
```


## GetGridInfoByItemidAndNum [​](#getgridinfobyitemidandnum)

`Backpack:GetGridInfoByItemidAndNum(itemid, num)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - itemid: [**`number/string`**](../enums.md#lua_type) 道具ID
  - num: [**`number`**](../enums.md#lua_type) 数量

- 返回值及类型：
  - result: [**`nil/table`**](../enums.md#lua_type) 返回获取到的格子信息道具ID和数量（类型：nil/table）

- 返回表字段：

  返回按「道具ID + 数量」构造的格子信息模板：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `itemid` | number | 道具配置 ID（字符串入参会先转换） |
  | `num` | number | 道具数量 |
  | `durable` | number | 耐久，模板默认 `-1` |

  ```lua
  local info = Backpack:GetGridInfoByItemidAndNum(11203, 1)
  ```

- 该方法的其他说明：
  根据道具ID和数量构造一个格子信息模板表。字符串ID先转为配置ID，无效返回 nil；返回含 itemid、num、durable/toughness(-1)、userdata、sid 等预设字段的空模板，供 SetItemUsrerinfo 等组装使用。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据道具ID和数量构造一个格子信息模板表
    local result = Backpack:GetGridInfoByItemidAndNum(11203, 1)
    print(result)
```

**返回的格子信息模板字段**

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `itemid` | number | 道具配置ID（字符串入参会先转换） |
| `num` | number | 道具数量（原样透传） |
| `durable` | number | 耐久，模板默认 `-1` |
| `toughness` | number | 韧性，模板默认 `-1` |
| `userdata` | number | 自定义数值数据，模板默认 `0` |
| `userdata_s` | string | 自定义数据字符串（Mod 道具的 JSON），模板默认 `""` |
| `sid` | string | 序列号，模板默认 `""` |
| `unserdata_ex` | number | 扩展字段，模板默认 `0`（官方拼写为 `unserdata_ex`） |

该模板配合 [`SetItemUsrerinfo`](#setitemusrerinfo) 拼装 Mod 道具信息后，可用于 [`SetGridInfoByIndex`](#setgridinfobyindex) 写入格子。

```lua
local info = Backpack:GetGridInfoByItemidAndNum(100, 1)
Backpack:SetItemUsrerinfo(info, "神秘宝箱", "打开可获得随机奖励", 100)
print(Backpack:GridInfoToString(info))
```

> ⚠️ 本方法未出现在官方 API 白名单，属内部接口，请以游戏内实际表现为准。


## GetGridInfos [​](#getgridinfos)

`Backpack:GetGridInfos(playerid, begingridId, endgridId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - begingridId: [**`number`**](../enums.md#lua_type) 开始格子ID
  - endgridId: [**`number`**](../enums.md#lua_type) 结束格子ID

- 返回值及类型：
  - value: [**`string`**](../enums.md#lua_type) 格子信息字符串（nil表示失败，否则成功）

- 该方法的其他说明：
  批量获取背包和快捷栏连续格子的信息数据（需要连续格子否则返回nil）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Backpack:GetGridInfos(Player:GetHostUin(),BackpackBeginIndex.Inventory,BackpackBeginIndex.Inventory+29);
```


## LoadGridInfos [​](#loadgridinfos)

`Backpack:LoadGridInfos(playerid, gridinfo)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - gridinfo: [**`string`**](../enums.md#lua_type) 格子信息字符串（由GetGridInfos返回）

- 参数结构说明：

  **`gridinfo`**

  `gridinfo` 为**格子数组的 JSON 文本**（字符串，源码按 `string` 校验），
  格式与 `EncodeTableGridInfo` 的输出一致，可先编码再回填：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `index` | number | 目标格子 ID |
  | `gridinfo` | table | 格子信息，字段与 `GetGridInfoByIndex` 相同（`itemid` / `num` / `durable` / `userdata` / `userdata_s`） |

  ```lua
  local json = Backpack:EncodeTableGridInfo({
      { index = 0, info = { itemid = 11203, num = 1 } },
  })
  Backpack:LoadGridInfos(Player:GetHostUin(), json)
  ```

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  加载背包和快捷栏格子信息数据（需要相应格子没有道具否则会加载失败）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local sGridInfos = Backpack:GetGridInfos(Player:GetHostUin(),BackpackBeginIndex.Inventory,BackpackBeginIndex.Inventory+29);

if sGridInfos then

    local result = Backpack:LoadGridInfos(Player:GetHostUin(),sGridInfos);

    return result

end
```


## SetGridItem [​](#setgriditem)

`Backpack:SetGridItem(playerid, gridid, itemid, num, durability)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - gridid: [**`number`**](../enums.md#lua_type) 格子ID
  - itemid: [**`number / string`**](../enums.md#lua_type) 道具类型
  - num: [**`number`**](../enums.md#lua_type) 道具数量(默认1)
  - durability: [**`number`**](../enums.md#lua_type) 耐久值(默认1)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  设置背包指定格子中的道具（对应UGC3.0版本）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

-- 设置快捷栏第一个格子为100，数量为3

local result = Backpack:SetGridItem(playerid, BackpackBeginIndex.Shortcut, 100, 3)
```


## GetGridItemID [​](#getgriditemid)

`Backpack:GetGridItemID(playerid, gridid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - gridid: [**`number`**](../enums.md#lua_type) 格子ID (BackpackBeginIndex.Shortcut + 0 是快捷栏第一个格子) BackpackBeginIndex

- 返回值及类型：
  - itemid: [**`number / string`**](../enums.md#lua_type) 道具类型
  - num: [**`number`**](../enums.md#lua_type) 道具数量（无道具时数量为0，itemid为0）

- 该方法的其他说明：
  获取指定背包格子中的道具ID和数量  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

local gridItemID = Backpack:GetGridItemID(playerid, BackpackBeginIndex.Shortcut)
```


## GetGridItemName [​](#getgriditemname)

`Backpack:GetGridItemName(playerid, gridid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - gridid: [**`number`**](../enums.md#lua_type) 格子ID

- 返回值及类型：
  - name: [**`string`**](../enums.md#lua_type) 道具名称

- 该方法的其他说明：
  获取指定背包格子中道具的名称  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 获取快捷栏第一个格子物品名称

local gridItemName = Backpack:GetGridItemName(playerid, BackpackBeginIndex.Shortcut)
```


## GetGridNum [​](#getgridnum)

`Backpack:GetGridNum(playerid, gridid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - gridid: [**`number`**](../enums.md#lua_type) 格子ID

- 返回值及类型：
  - result: [**`nil/number`**](../enums.md#lua_type) 返回获取到的格子数量（类型：nil/number）

- 该方法的其他说明：
  获取指定格子中道具的数量。调用内部接口，成功返回数量，接口失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定格子中道具的数量
    local result = Backpack:GetGridNum(Player:GetHostUin(), 0)
    print(result)
```


## SetGridsLock [​](#setgridslock)

`Backpack:SetGridsLock(playerid, begingridId, endgridId, lock)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - begingridId: [**`number`**](../enums.md#lua_type) 开始格子ID
  - endgridId: [**`number`**](../enums.md#lua_type) 结束格子ID
  - lock: [**`boolean`**](../enums.md#lua_type) 是否锁定（true锁定，false解锁）

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  设置背包和快捷栏连续格子的锁定状态（需要连续格子否则返回失败）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Backpack:SetGridsLock(Player:GetHostUin(),BackpackBeginIndex.Inventory,BackpackBeginIndex.Inventory+29,true);
```


## GetGridStack [​](#getgridstack)

`Backpack:GetGridStack(playerid, gridid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - gridid: [**`number`**](../enums.md#lua_type) 格子ID

- 返回值及类型：
  - result: [**`number/nil`**](../enums.md#lua_type) 依次返回 当前数量、堆叠上限（多返回值）；非法输入或格子无效返回 nil

- 该方法的其他说明：
  获取指定格子道具的当前数量和堆叠上限（多返回值）。校验参数且格子未锁定后读取格对象的当前数量与堆叠上限；非法输入或格子无效返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定格子道具的当前数量和堆叠上限（多返回值）
    local result = Backpack:GetGridStack(Player:GetHostUin(), 0)
    print(result)
```


## GetGridToolType [​](#getgridtooltype)

`Backpack:GetGridToolType(playerid, gridid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - gridid: [**`number`**](../enums.md#lua_type) 格子ID

- 返回值及类型：
  - result: [**`number/nil`**](../enums.md#lua_type) 工具类型（如 31 表示鱼竿）；接口失败返回 nil

- 该方法的其他说明：
  获取格子道具的工具类型。调用内部接口，成功返回工具类型（如 31 表示鱼竿），接口失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取格子道具的工具类型
    local result = Backpack:GetGridToolType(Player:GetHostUin(), 0)
    print(result)
```


## GetGunInstIdInBackpack [​](#getguninstidinbackpack)

`Backpack:GetGunInstIdInBackpack(playerid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家Uin

- 返回值及类型：
  - ids: [**`table`**](../enums.md#lua_type) 枪械实例ID数组

- 返回表字段：

  返回该玩家背包内**未锁定格子上的枪械实例 ID 数组**（无枪械返回 `nil`）：

  | 下标 | 类型 | 说明 |
  | --- | --- | --- |
  | `[1..n]` | number | 枪械道具实例 ID（其持有者须为该玩家且格子未锁定） |

  ```lua
  local ids = Backpack:GetGunInstIdInBackpack(Player:GetHostUin())
  for _, instId in ipairs(ids or {}) do print(instId) end
  ```

- 该方法的其他说明：
  获取背包中所有实例化的枪械ID列表（仅返回未锁定格子的枪械）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local ids = Backpack:GetGunInstIdInBackpack(playerid)
```


## GetInstIdByGridIndex [​](#getinstidbygridindex)

`Backpack:GetInstIdByGridIndex(playerid, gridIndex)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - gridIndex: [**`number`**](../enums.md#lua_type) 背包索引

- 返回值及类型：
  - id: [**`string`**](../enums.md#lua_type) 道具实例ID

- 该方法的其他说明：
  根据背包索引获取道具实例ID（格子未锁定才能获取）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local id = Backpack:GetInstIdByGridIndex(playerid, gridIndex)
```


## HasItemByBackpackBar [​](#hasitembybackpackbar)

`Backpack:HasItemByBackpackBar(playerid, bartype, itemid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - bartype: [**`number`**](../enums.md#lua_type) 快捷栏枚举(BackpackType) BackpackType；取值见[枚举参考 · `BackpackType`](../enums.md#cmpenv-backpacktype)（共 4 项，如 `BackpackType.Shortcut`）
  - itemid: [**`number / string`**](../enums.md#lua_type) 道具类型

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否持有
  - id: [**`number`**](../enums.md#lua_type) 道具所在格子ID（如果持有）

- 该方法的其他说明：
  检测指定背包栏中是否持有指定道具  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 快捷栏是否有草块

local result = Backpack:HasItemByBackpackBar(playerid, BackpackType.Shortcut, 100)
```


## GetItemCountInNormalPack [​](#getitemcountinnormalpack)

`Backpack:GetItemCountInNormalPack(playerid, itemId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - itemId: [**`number/string`**](../enums.md#lua_type) 道具ID

- 返回值及类型：
  - result: [**`nil/number`**](../enums.md#lua_type) 返回获取到的道具数量In普通背包（类型：nil/number）

- 该方法的其他说明：
  获取玩家普通背包（不含快捷栏）中指定道具的数量。字符串ID转为配置ID（无效按 0 处理）；背包不存在返回 nil，否则返回数量。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取玩家普通背包（不含快捷栏）中指定道具的数量
    local result = Backpack:GetItemCountInNormalPack(Player:GetHostUin(), 11203)
    print(result)
```


## GetItemNum [​](#getitemnum)

`Backpack:GetItemNum(playerid, itemid, isAddEquip)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - itemid: [**`number / string`**](../enums.md#lua_type) 道具类型
  - isAddEquip: [**`boolean`**](../enums.md#lua_type) 是否包含装备栏(默认True)

- 返回值及类型：
  - num: [**`number`**](../enums.md#lua_type) 道具总数量
  - ids: [**`table`**](../enums.md#lua_type) 装有道具的格子ID数组

- 返回表字段：

  返回两个值：道具总数量 + 装有该道具的格子 ID 数组：

  ```lua
  local num, ids = Backpack:GetItemNum(Player:GetHostUin(), 11203)
  for _, gridid in ipairs(ids or {}) do print(gridid) end
  ```

- 该方法的其他说明：
  获取背包中指定道具的总数量，并返回装有该道具的格子ID数组（可选择是否包含装备栏）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

local num, ids = Backpack:GetItemNum(playerid, 11203)
print("道具总数:", num)

if ids then
    for _, gridid in ipairs(ids) do
        print("所在格子:", gridid)
    end
end
```


## GetItemNumByBackpackBar [​](#getitemnumbybackpackbar)

`Backpack:GetItemNumByBackpackBar(playerid, bartype, itemid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - bartype: [**`number`**](../enums.md#lua_type) 快捷栏枚举(BackpackType) BackpackType；取值见[枚举参考 · `BackpackType`](../enums.md#cmpenv-backpacktype)（共 4 项，如 `BackpackType.Shortcut`）
  - itemid: [**`number / string`**](../enums.md#lua_type) 道具类型

- 返回值及类型：
  - num: [**`number`**](../enums.md#lua_type) 道具总数量
  - ids: [**`table`**](../enums.md#lua_type) 装有道具的格子ID数组

- 返回表字段：

  返回两个值：道具总数量 + 装有该道具的格子 ID 数组（背包无效返回 `nil`）：

  | 返回值 | 类型 | 说明 |
  | --- | --- | --- |
  | 第 1 个 | number | 该道具在各格子中的数量总和 |
  | 第 2 个 | table | 格子 ID 数组（元素为 number）；`bartype` 为 `Equip` 时还会并入 `Custom1`~`Custom3` 槽位 |

  ```lua
  local num, gridids = Backpack:GetItemNumByBackpackBar(
      Player:GetHostUin(), BackpackType.Inventory, 11203)
  for _, gridid in ipairs(gridids or {}) do print(gridid) end
  ```

- 该方法的其他说明：
  获取指定背包栏中指定道具的总数量，并返回装有该道具的格子ID数组  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local itemNum, grids = Backpack:GetItemNumByBackpackBar(playerid, BackpackType.Shortcut, 100)
```


## GetItemUsrerExp [​](#getitemusrerexp)

`Backpack:GetItemUsrerExp(iteminfo)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - iteminfo: [**`table`**](../enums.md#lua_type) 格子信息表（须含 userdata_s 字段，否则解析会报错）

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 自定义经验值（ModeItemExp）；字段缺失或解析失败返回 0

- 该方法的其他说明：
  读取格子信息表中道具的自定义经验值。解析 iteminfo.userdata_s（JSON）后取 ModeItemExp 字段；字段缺失或解析失败返回 0。注意 iteminfo 必须为有效 table，否则会报错。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 读取格子信息表中道具的自定义经验值
    local result = Backpack:GetItemUsrerExp(Backpack:GetGridInfoByItemidAndNum(100, 1))
    print(result)
```


## GetItemUsrerinfo [​](#getitemusrerinfo)

`Backpack:GetItemUsrerinfo(iteminfo)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - iteminfo: [**`table`**](../enums.md#lua_type) 格子信息表（须含 userdata_s 字段）

- 参数结构说明：

  **`iteminfo`**

  `iteminfo` 为格子信息表，函数只读取其中的 `userdata_s` 字段：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `userdata_s` | string | 格子自定义数据（JSON 文本），写入方式见 `SetItemUsrerinfo` / `SetUserDataByGridId` |

  ```lua
  local name, desc, exp = Backpack:GetItemUsrerinfo(info)
  ```

- 返回值及类型：
  - result: [**`string/number`**](../enums.md#lua_type) 依次返回 ModItemName、ModItemDesc、ModeItemExp（多返回值）；解析失败无返回值

- 该方法的其他说明：
  读取格子信息表中道具的自定义名称、描述和经验值（多返回值）。解析 userdata_s 后依次返回 ModItemName、ModItemDesc、ModeItemExp；解析失败无返回值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 读取格子信息表中道具的自定义名称、描述和经验值（多返回值）
    local result = Backpack:GetItemUsrerinfo(Backpack:GetGridInfoByItemidAndNum(100, 1))
    print(result)
```


## SetItemUsrerinfo [​](#setitemusrerinfo)

`Backpack:SetItemUsrerinfo(iteminfo, name, desc, exp)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - iteminfo: [**`table`**](../enums.md#lua_type) 格子信息表（函数会把自定义字段写入其 userdata_s）
  - name: [**`string`**](../enums.md#lua_type) 道具自定义名称（写入 ModItemName）
  - desc: [**`string`**](../enums.md#lua_type) 道具自定义描述（写入 ModItemDesc）
  - exp: [**`number`**](../enums.md#lua_type) 自定义经验值（写入 ModeItemExp）

- 参数结构说明：

  **`iteminfo`**

  `iteminfo` 为格子信息表（通常是 `GetGridInfoByIndex` 的返回值），本方法会在其 `userdata_s`
  上拼接/覆盖 `ModItemName`、`ModItemDesc`、`ModeItemExp` 三个字段：

  ```lua
  local info = Backpack:GetGridInfoByIndex(Player:GetHostUin(), BackpackBeginIndex.Inventory)

  if info then
      Backpack:SetItemUsrerinfo(info, "神秘宝箱", "打开可获得随机奖励", 100)
      Backpack:SetGridInfoByIndex(Player:GetHostUin(), BackpackBeginIndex.Inventory, info)
  end
  ```

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) （无返回值）

- 该方法的其他说明：
  设置格子信息表中道具的自定义名称、描述和经验值。按 Mod 道具约定把传入字段拼装进 iteminfo.userdata_s（ModItemName/ModItemDesc/ModeItemExp）；iteminfo 为空时不处理，直接修改传入的表且无返回值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置格子信息表中道具的自定义名称、描述和经验值
    Backpack:SetItemUsrerinfo(Backpack:GetGridInfoByItemidAndNum(100, 1), "神秘宝箱", "打开可获得随机奖励", 100)
```

**关于 Mod 道具自定义字段**

本方法把传入的名称/描述/经验拼装为 JSON 写入 `iteminfo.userdata_s`，字段约定与官方一致：

| 字段 | 来源参数 | 类型 |
| --- | --- | --- |
| `ModItemName` | `name` | string |
| `ModItemDesc` | `desc` | string |
| `ModeItemExp` | `exp` | number |

只有传入的字段才会写入；参数传 `nil` 时对应字段省略。读取用 [`GetItemUsrerinfo`](#getitemusrerinfo) / [`GetItemUsrerExp`](#getitemusrerexp)。

```lua
local info = Backpack:GetGridInfoByItemidAndNum(100, 1)
Backpack:SetItemUsrerinfo(info, "神秘宝箱", "打开可获得随机奖励", 100)
local name, desc, exp = Backpack:GetItemUsrerinfo(info)
```

> ⚠️ 本方法未出现在官方 API 白名单，属内部接口，请以游戏内实际表现为准。


## IsLock [​](#islock)

`Backpack:IsLock(playerid, gridIndex)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - gridIndex: [**`number`**](../enums.md#lua_type) 格子索引

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否锁定（参数错误返回true）

- 该方法的其他说明：
  获取背包格子是否锁定（1.48+版本，参数错误返回true）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local bool = Backpack:IsLock(playerid, gridIndex)
```


## GetMouseAttchedGridId [​](#getmouseattchedgridid)

`Backpack:GetMouseAttchedGridId()`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`number/nil`**](../enums.md#lua_type) 鼠标吸附的格子ID；无吸附返回 nil

- 该方法的其他说明：
  获取鼠标当前吸附（拖拽拾取）的格子ID。取自全局 MOUSE_PICKITEM_INDEX；无鼠标吸附时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取鼠标当前吸附（拖拽拾取）的格子ID
    Backpack:GetMouseAttchedGridId()
```


## GetNotRodResIdGridId [​](#getnotrodresidgridid)

`Backpack:GetNotRodResIdGridId(playerid, bartype)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - bartype: [**`number`**](../enums.md#lua_type) 类型/枚举；取值见[枚举参考 · `BackpackType`](../enums.md#cmpenv-backpacktype)（共 4 项，如 `BackpackType.Shortcut`）

- 返回值及类型：
  - result: [**`nil/table`**](../enums.md#lua_type) 返回获取到的非鱼竿结果ID格子ID（类型：nil/table）

- 返回表字段：

  返回值按「鱼竿/非鱼竿」分组，元素为 `{ resId, gridId, userData }`（结构同 `GetRodResIdList`）：

  ```lua
  local result = Backpack:GetNotRodResIdGridId(Player:GetHostUin(), BackpackType.Shortcut)
  ```

- 该方法的其他说明：
  获取背包栏中非鱼竿（工具类型≠31）的格子信息列表。逐格读取工具类型，收集非鱼竿格子，每项含 gridId/itemId/itemNum；无匹配返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取背包栏中非鱼竿（工具类型≠31）的格子信息列表
    local result = Backpack:GetNotRodResIdGridId(Player:GetHostUin(), BackpackType.Shortcut)
    print(result)
```

**返回值结构**

返回列表（无匹配时返回 `nil`），每项为：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `gridId` | number | 格子ID |
| `itemId` | number | 该格道具配置ID |
| `itemNum` | number | 该格道具数量 |

与 [`GetRodResIdList`](#getrodresidlist) 相反：本方法收集**工具类型 ≠ 31**（非鱼竿）的格子，且**不校验格子是否锁定**。

```lua
local list = Backpack:GetNotRodResIdGridId(Player:GetHostUin(), BackpackType.Shortcut)
```


## GetRodResIdList [​](#getrodresidlist)

`Backpack:GetRodResIdList(playerid, bartype)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - bartype: [**`number`**](../enums.md#lua_type) 类型/枚举；取值见[枚举参考 · `BackpackType`](../enums.md#cmpenv-backpacktype)（共 4 项，如 `BackpackType.Shortcut`）

- 返回值及类型：
  - result: [**`nil/table`**](../enums.md#lua_type) 返回获取到的鱼竿结果ID列表（类型：nil/table）

- 返回表字段：

  返回鱼竿类道具的数组（无结果返回 `nil`），元素结构：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `resId` | string | 资源 ID（`Mod:GetAssetIdByCfg` 结果） |
  | `gridId` | number | 格子 ID |
  | `userData` | table | 该格子的自定义数据（JSON 解析结果） |

  ```lua
  local list = Backpack:GetRodResIdList(Player:GetHostUin(), BackpackType.Inventory)
  for _, v in ipairs(list or {}) do print(v.resId, v.gridId) end
  ```

- 该方法的其他说明：
  获取背包栏中所有鱼竿（工具类型=31）的结果列表。每项含 resId（结果资源ID）、gridId、userData（解码后的自定义数据）；无鱼竿返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取背包栏中所有鱼竿（工具类型=31）的结果列表
    local result = Backpack:GetRodResIdList(Player:GetHostUin(), BackpackType.Shortcut)
    print(result)
```

**返回值结构**

返回列表（无鱼竿时返回 `nil`），每项为：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `resId` | string | 道具自定义资源ID（由 `Service.Mod:GetAssetIdByCfg` 取得） |
| `gridId` | number | 格子ID |
| `userData` | table | 该格 `userdata_s` 解码后的自定义数据；无数据时为 `{}` |

仅收集工具类型为 `31`（鱼竿）的格子。

```lua
local list = Backpack:GetRodResIdList(Player:GetHostUin(), BackpackType.Inventory)
if list then
    for _, v in ipairs(list) do
        print(v.resId, v.gridId)
    end
end
```


## CalcSpaceNumForItem [​](#calcspacenumforitem)

`Backpack:CalcSpaceNumForItem(playerid, itemid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - itemid: [**`number / string`**](../enums.md#lua_type) 道具类型

- 返回值及类型：
  - num: [**`number`**](../enums.md#lua_type) 可以存放的数量

- 该方法的其他说明：
  计算背包（包含背包栏、快捷栏）能存放指定道具的剩余总数量  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

local spaceNum = Backpack:CalcSpaceNumForItem(playerid, 12005)
```


## GetUserDataByGridId [​](#getuserdatabygridid)

`Backpack:GetUserDataByGridId(playerid, gridId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - gridId: [**`number`**](../enums.md#lua_type) 格子ID

- 返回值及类型：
  - result: [**`nil/table`**](../enums.md#lua_type) 返回获取到的玩家数据格子ID（类型：nil/table）

- 返回表字段：

  返回该格子的自定义数据表（`userdata` JSON 解析结果；无数据返回 `nil`）。Mod 道具常见字段：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `ModItemName` | string | 自定义名称 |
  | `ModItemDesc` | string | 自定义描述 |
  | `ModeItemExp` | number | 自定义经验（拼写同官方约定） |

  ```lua
  local data = Backpack:GetUserDataByGridId(Player:GetHostUin(), 0)
  print(data and data.ModItemName)
  ```

- 该方法的其他说明：
  根据格子序号读取该格道具的自定义数值数据（userdata_s，已解析为 table）。gridId 为空、背包或格子不存在、或数据为空时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据格子序号读取该格道具的自定义数值数据（userdata_s，已解析为 table）
    local result = Backpack:GetUserDataByGridId(Player:GetHostUin(), 0)
    print(result)
```

**关于 `userdata_s`**

返回值即格子实例的自定义数据（已 `JSON:decode` 为 table）。Mod 道具常见字段：`ModItemName` / `ModItemDesc` / `ModeItemExp`（拼写同官方约定）。完整字段表与写入方式见 [`SetUserDataByGridId`](#setuserdatabygridid)。

```lua
local data = Backpack:GetUserDataByGridId(Player:GetHostUin(), BackpackBeginIndex.Inventory)
if data then
    print(data.ModItemName, data.ModItemDesc, data.ModeItemExp)
end
```


## SetUserDataByGridId [​](#setuserdatabygridid)

`Backpack:SetUserDataByGridId(playerid, gridId, userData)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - gridId: [**`number`**](../enums.md#lua_type) 格子ID
  - userData: [**`table`**](../enums.md#lua_type) 表/数据

- 参数结构说明：

  **`userData`**

  `userData` 为任意 Lua 表，内部会 `JSON.encode` 后写入格子的 `userdata` 字符串。
  官方对 **Mod 道具** 约定字段：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `ModItemName` | string | 道具自定义名称 |
  | `ModItemDesc` | string | 道具自定义描述 |
  | `ModeItemExp` | number | 自定义经验值（官方拼写为 `ModeItemExp`，注意不是 `ModItemExp`） |

  其他道具类型各自定义格式（染色方块为颜色数字、枪械为 `{ level = n }` 等）。

  ```lua
  Backpack:SetUserDataByGridId(Player:GetHostUin(), BackpackBeginIndex.Inventory, {
      ModItemName = "神秘宝箱",
      ModItemDesc = "打开可获得随机奖励",
      ModeItemExp = 100,
  })
  ```

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  根据格子序号写入该格道具的自定义数值数据（userdata_s，写入前 JSON 编码）。gridId 或 userData 为空、背包或格子不存在返回 false；成功写入会触发 afterChangeGrid 并返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()
local gridId = BackpackBeginIndex.Inventory

local ok = Backpack:SetUserDataByGridId(playerid, gridId, {
    ModItemName = "神秘宝箱",
    ModItemDesc = "打开可获得随机奖励",
    ModeItemExp = 100,
})
print("写入 userdata:", ok)

local data = Backpack:GetUserDataByGridId(playerid, gridId)

if data then
    print(data.ModItemName, data.ModItemDesc, data.ModeItemExp)
end
```

**关于 `userdata_s`**

`userdata_s` 是格子实例的**自定义数据字符串**（通常是 JSON 文本），与数字字段 `userdata`、以及 `sid`、`durable`、`toughness` 并列。官方对 **Mod 道具** 约定如下字段：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `ModItemName` | string | 道具自定义名称 |
| `ModItemDesc` | string | 道具自定义描述 |
| `ModeItemExp` | number | 自定义经验值（官方拼写为 `ModeItemExp`，非 `ModItemExp`） |

其余道具类型各自定义格式：染色方块为颜色数字、枪械为 `{ level = n }`、漂流瓶为一组业务字段等。

```lua
local playerid = Player:GetHostUin()
local gridId = BackpackBeginIndex.Inventory

local ok = Backpack:SetUserDataByGridId(playerid, gridId, {
    ModItemName = "神秘宝箱",
    ModItemDesc = "打开可获得随机奖励",
    ModeItemExp = 100,
})
print("set userdata_s:", ok)

local data = Backpack:GetUserDataByGridId(playerid, gridId)
if data then
    print(data.ModItemName, data.ModItemDesc, data.ModeItemExp)
end
```

> ⚠️ 本方法未出现在官方 API 白名单（`DevApiCfg.services.Backpack` / `devServices.Backpack`），属服务层存在但未登记的内部接口，是否对 Mod 脚本开放取决于运行环境 / 版本，建议调用前判空。


## CreateGunInBackpack [​](#createguninbackpack)

`Backpack:CreateGunInBackpack(playerid, itemid, gridIndex)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - itemid: [**`number / string`**](../enums.md#lua_type) 道具ID
  - gridIndex: [**`number / nil`**](../enums.md#lua_type) 格子索引（nil表示自动选择）

- 返回值及类型：
  - id: [**`string`**](../enums.md#lua_type) 道具实例ID

- 该方法的其他说明：
  在玩家的背包内创建一把实例化的枪械（格子未锁定才能创建）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local id = Backpack:CreateGunInBackpack(playerid, itemid, gridIndex)
```


## CreateItem [​](#createitem)

`Backpack:CreateItem(objid, itemid, itemnum, ipos)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家ID
  - itemid: [**`number / string`**](../enums.md#lua_type) 道具类型
  - itemnum: [**`number`**](../enums.md#lua_type) 道具数量
  - ipos: [**`number`**](../enums.md#lua_type) 优先存放的位置

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  创建指定数量的道具到玩家背包（可指定优先存放位置，背包满时生成掉落物）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

-- 创建物品，默认放快捷栏跟背包栏（放不下会掉落在地上）

Backpack:CreateItem(playerid, 100, 3)

-- 创建物品，默认放快捷栏（快捷栏放不下会掉落在地上）

Backpack:CreateItem(playerid, 100, 2, BackpackType.Shortcut)

-- 创建皮胸甲，直接装备上，装备不上会掉落

Backpack:CreateItem(playerid, 12202, 1, BackpackType.Equip)
```


## AddItem [​](#additem)

`Backpack:AddItem(playerid, itemid, num, prioritytype)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - itemid: [**`number / string`**](../enums.md#lua_type) 道具类型
  - num: [**`number`**](../enums.md#lua_type) 道具数量
  - prioritytype: [**`number`**](../enums.md#lua_type) 优先存放位置（1优先快捷栏，2优先背包栏，默认1）

- 返回值及类型：
  - num: [**`number`**](../enums.md#lua_type) 成功添加的数量

- 该方法的其他说明：
  向玩家背包添加指定数量的道具（可指定优先存放位置）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

-- 创建物品，只添加能放入的数量

local successNum = Backpack:AddItem(playerid, 100, 10)
```


## CreateItemInstInBackpack [​](#createiteminstinbackpack)

`Backpack:CreateItemInstInBackpack(playerid, itemid, gridIndex)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - itemid: [**`number / string`**](../enums.md#lua_type) 道具ID
  - gridIndex: [**`number / nil`**](../enums.md#lua_type) 格子索引（nil表示自动选择）

- 返回值及类型：
  - id: [**`string`**](../enums.md#lua_type) 道具实例ID

- 该方法的其他说明：
  在玩家的背包内创建一个道具实例（格子未锁定才能创建）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local itemid = 12005

local gridIndex = 2

local instId = Backpack:CreateItemInstInBackpack(playerid, itemid, gridIndex)

if instId then

    print("创建物品实例", instId)

end
```


## ClearAllPack [​](#clearallpack)

`Backpack:ClearAllPack(playerid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  清空玩家所有背包栏中的道具（包含背包栏、快捷栏、装备栏）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Backpack:ClearAllPack(Player:GetHostUin())
```


## RemoveGridItem [​](#removegriditem)

`Backpack:RemoveGridItem(playerid, gridid, num)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - gridid: [**`number`**](../enums.md#lua_type) 格子ID
  - num: [**`number`**](../enums.md#lua_type) 道具数量(默认全部移除)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  移除背包格内一定数量道具  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

-- 移除快捷栏第一个格内1个道具

local result = Backpack:RemoveGridItem(playerid, BackpackBeginIndex.Shortcut, 1)
```


## RemoveGridItemByItemID [​](#removegriditembyitemid)

`Backpack:RemoveGridItemByItemID(playerid, itemid, num)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - itemid: [**`number / string`**](../enums.md#lua_type) 道具类型
  - num: [**`number`**](../enums.md#lua_type) 道具数量

- 返回值及类型：
  - num: [**`number`**](../enums.md#lua_type) 移除数量（num and num> 0 成功）

- 该方法的其他说明：
  移除背包内一定数量道具，通过道具ID移除，默认全部移除  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

-- 移除背包内 5个草块

local result = Backpack:RemoveGridItemByItemID(playerid, 100, 5)

-- 移除背包内 全部草块

local resul2t = Backpack:RemoveGridItemByItemID(playerid, 100)
```


## ClearGrids [​](#cleargrids)

`Backpack:ClearGrids(playerid, begingridId, endgridId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - begingridId: [**`number`**](../enums.md#lua_type) 开始格子ID
  - endgridId: [**`number`**](../enums.md#lua_type) 结束格子ID

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  批量清理背包连续格子的数据（需要连续格子否则返回失败）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Backpack:ClearGrids(Player:GetHostUin(),BackpackBeginIndex.Inventory,BackpackBeginIndex.Inventory+29);

return result
```


## ClearPack [​](#clearpack)

`Backpack:ClearPack(playerid, bartype)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - bartype: [**`number`**](../enums.md#lua_type) 快捷栏枚举(BackpackType) BackpackType；取值见[枚举参考 · `BackpackType`](../enums.md#cmpenv-backpacktype)（共 4 项，如 `BackpackType.Shortcut`）

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  清空指定背包栏中的所有道具  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

-- 清除快捷栏全部道具

Backpack:ClearPack(playerid, BackpackType.Shortcut)
```


## PlayShortCutItemEffect [​](#playshortcutitemeffect)

`Backpack:PlayShortCutItemEffect(playerid, itemid, effectid, scale)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - itemid: [**`number/string`**](../enums.md#lua_type) 道具ID
  - effectid: [**`number`**](../enums.md#lua_type) 特效ID
  - scale: [**`number`**](../enums.md#lua_type) 数值参数

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  在玩家手持指定道具时播放快捷键特效。校验参数均为数字，经 DefMgr 取特效定义名后下发 SetPlayerShortcutItemEffect 任务；特效定义不存在或下发失败返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 在玩家手持指定道具时播放快捷键特效
    local result = Backpack:PlayShortCutItemEffect(Player:GetHostUin(), 11203, 1001, 1)
    print(result)
```


## StopShortCutItemEffect [​](#stopshortcutitemeffect)

`Backpack:StopShortCutItemEffect(playerid, itemid, effectids)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - itemid: [**`number`**](../enums.md#lua_type) 道具类型
  - effectids: [**`number / string / table`**](../enums.md#lua_type) 特效ID或特效名称或ID数组

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  停止玩家手持指定类型道具时播放的特效  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

-- 停止手持能量剑时候播放特效1011

local result = Backpack:StopShortCutItemEffect(playerid, 12005, 1011)
```


## PlayShortCutItemParticle [​](#playshortcutitemparticle)

`Backpack:PlayShortCutItemParticle(playerid, itemid, effectids, offset, rot, scale)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - itemid: [**`number`**](../enums.md#lua_type) 道具类型
  - effectids: [**`number / string / table`**](../enums.md#lua_type) 特效ID或特效名称或ID数组
  - offset: [**`table`**](../enums.md#lua_type) 偏移向量{x,y,z}
  - rot: [**`table`**](../enums.md#lua_type) 旋转向量{x,y,z}
  - scale: [**`table`**](../enums.md#lua_type) 缩放向量{x,y,z}

- 参数结构说明：

  **`offset`**

  `offset` / `rot` / `scale` 为三分量表：

  | 键 | 类型 | 说明 |
  | --- | --- | --- |
  | `x` / `y` / `z` | number | offset 相对偏移，rot 旋转角（度），scale 缩放 |

  ```lua
  Backpack:PlayShortCutItemParticle(Player:GetHostUin(), 11203, { 1001 },
      { x = 0, y = 1, z = 0 }, { x = 0, y = 0, z = 0 }, { x = 1, y = 1, z = 1 })
  ```

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  在玩家手持指定道具时播放粒子特效（可设置偏移、旋转和缩放）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

-- 播放手持能量剑时候播放特效1011， 不偏移量， 不旋转， 不缩放

local result = Backpack:PlayShortCutItemParticle(playerid, 12005, 1011)
```


## PlayShortCutIxEffect [​](#playshortcutixeffect)

`Backpack:PlayShortCutIxEffect(playerid, effectid, scale)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - effectid: [**`number`**](../enums.md#lua_type) 特效ID
  - scale: [**`number`**](../enums.md#lua_type) 数值参数

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  播放指定快捷键编号（Ix=编号）的特效。校验 playerid/scale 为数字；effectid 可为数字（经 DefMgr 取粒子定义名）或字符串（直接作为特效名），下发 SetPlayerShortcutIxEffect 任务；失败返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 播放指定快捷键编号（Ix=编号）的特效
    local result = Backpack:PlayShortCutIxEffect(Player:GetHostUin(), 1001, 1)
    print(result)
```


## StopShortCutIxEffect [​](#stopshortcutixeffect)

`Backpack:StopShortCutIxEffect(playerid, effectids)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - effectids: [**`number / string / table`**](../enums.md#lua_type) 特效ID或特效名称或ID数组

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  停止玩家手持道具上播放的特效  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

local result = Backpack:StopShortCutIxEffect(playerid, 1011)
```


## PlayShortCutIxParticle [​](#playshortcutixparticle)

`Backpack:PlayShortCutIxParticle(playerid, effectids, offset, rot, scale)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - effectids: [**`number / string / table`**](../enums.md#lua_type) 特效ID或特效名称或ID数组
  - offset: [**`table`**](../enums.md#lua_type) 偏移向量{x,y,z}
  - rot: [**`table`**](../enums.md#lua_type) 旋转向量{x,y,z}
  - scale: [**`table`**](../enums.md#lua_type) 缩放向量{x,y,z}

- 参数结构说明：

  **`offset`**

  `offset` / `rot` / `scale` 为三分量表（写法同 `PlayShortCutItemParticle`）：

  ```lua
  Backpack:PlayShortCutIxParticle(Player:GetHostUin(), { 1001 },
      { x = 0, y = 1, z = 0 }, { x = 0, y = 0, z = 0 }, { x = 1, y = 1, z = 1 })
  ```

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  在玩家手持道具上播放粒子特效（可设置偏移、旋转和缩放）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

-- 播放手持特效， 偏移量(0, 1, 0)， 不旋转， 缩放(2, 2, 2)

local result = Backpack:PlayShortCutIxParticle(playerid, 1011, {x = 0, y = 1, z = 0}, nil, {x = 2, y = 2, z = 2})
```


## MoveGridItem [​](#movegriditem)

`Backpack:MoveGridItem(playerid, gridsrc, griddst, num)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - gridsrc: [**`number`**](../enums.md#lua_type) 源格子ID
  - griddst: [**`number`**](../enums.md#lua_type) 目标格子ID
  - num: [**`number`**](../enums.md#lua_type) 道具数量(默认全部)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  将指定格子的道具移动到目标格子，默认全部转移  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 移动快捷栏第一个格子到第二个格子

local result = Backpack:MoveGridItem(playerid, BackpackBeginIndex.Shortcut, BackpackBeginIndex.Shortcut + 1)
```


## SortPack [​](#sortpack)

`Backpack:SortPack(playerid, gridid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - gridid: [**`number`**](../enums.md#lua_type) 格子ID

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否整理成功；校验失败返回 false

- 该方法的其他说明：
  整理（排序）背包指定格子。校验 playerid/gridid 为数字且背包存在，随后调用背包实例的 sortPack；校验失败返回 false，成功返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 整理（排序）背包指定格子
    local result = Backpack:SortPack(Player:GetHostUin(), 0)
    print(result)
```


## ActCreateEquip [​](#actcreateequip)

`Backpack:ActCreateEquip(playerid, itemid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - itemid: [**`number/string`**](../enums.md#lua_type) 道具ID

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否成功装备；配置无效或校验失败返回 false

- 该方法的其他说明：
  让玩家装备指定装备。校验 playerid/itemid 为数字且道具通过脚本可用校验，配置无效或校验失败返回 false；玩家已装备该装备时改为从背包新增，放不下则掉落到玩家脚下；否则先移走或丢弃目标装备格原道具再装上该装备。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 让玩家装备指定装备
    local result = Backpack:ActCreateEquip(Player:GetHostUin(), 11203)
    print(result)
```


## ActDestructEquip [​](#actdestructequip)

`Backpack:ActDestructEquip(playerid, grid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - grid: [**`number`**](../enums.md#lua_type) 装备栏ID（EquipStartIndex + EquipSlotType.Head是装备栏第一个格子，EquipSlotType.Weapon无效） EquipSlotType

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  销毁指定装备栏中的装备  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 销毁装备栏的皮胸甲

  local result = Backpack:ActDestructEquip(playerid, BackpackBeginIndex.Equip + 1)
```


## ActEquipOffByEquipID [​](#actequipoffbyequipid)

`Backpack:ActEquipOffByEquipID(playerid, grid, togrid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - grid: [**`number`**](../enums.md#lua_type) 装备栏ID（EquipStartIndex + EquipSlotType.Head是装备栏第一个格子，EquipSlotType.Weapon无效） EquipSlotType
  - togrid: [**`number`**](../enums.md#lua_type) 目标格子ID（可不传，如果不为nil则必须是空格子）

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  让玩家脱下指定装备栏中的装备（可指定移动到目标格子，否则自动寻找空格子或丢弃）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

-- 卸下装备的皮胸甲

-- 头盔1（BackpackBeginIndex.Equip），胸甲2，护腿3，靴子4，披风5

local result = Backpack:ActEquipOffByEquipID(playerid, BackpackBeginIndex.Equip + 1)
```


## ActEquipUpByResID [​](#actequipupbyresid)

`Backpack:ActEquipUpByResID(playerid, itemid, frompos)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - itemid: [**`number / string`**](../enums.md#lua_type) 道具类型
  - frompos: [**`number`**](../enums.md#lua_type) 格子ID（可不传，如果不为nil则必须和itemid一致）

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  让玩家穿上指定装备（自动从背包或快捷栏查找并装备）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

local result = Backpack:ActEquipUpByResID(playerid, 12202)
```


## AutoMoveGridItem [​](#automovegriditem)

`Backpack:AutoMoveGridItem(playerid, gridid, gridtype)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - gridid: [**`number`**](../enums.md#lua_type) 格子ID
  - gridtype: [**`number`**](../enums.md#lua_type) 目标背包栏类型（BackpackType：快捷栏/背包/装备/扩展）；取值见[枚举参考 · `BackpackType`](../enums.md#cmpenv-backpacktype)（共 4 项，如 `BackpackType.Shortcut`）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否自动移动成功；参数缺失或非法返回 false

- 该方法的其他说明：
  按目标背包栏类型自动移动格子道具。校验玩家背包存在、gridid/gridtype 为数字（任一缺失返回 false），随后调用背包实例的 shiftMoveItem 将格子道具按 gridtype 自动挪到对应背包栏。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 按目标背包栏类型自动移动格子道具
    local result = Backpack:AutoMoveGridItem(Player:GetHostUin(), 0, BackpackType.Inventory)
    print(result)
```


## DecodeGridInfo [​](#decodegridinfo)

`Backpack:DecodeGridInfo(str)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - str: [**`string`**](../enums.md#lua_type) GetGridInfos打包字符串

- 参数结构说明：

  **`str`**

  `str` 为**格子数组**的 JSON 文本，元素结构：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `index` | number | 格子 ID |
  | `gridinfo` | table | 格子信息（`itemid` / `num` / `durable` / `userdata` / `userdata_s`） |

  返回数组每项会被规整为 `{ index = 格子ID, info = gridinfo, itemid = 道具ID, num = 数量 }`。

  ```lua
  local infos = Backpack:DecodeGridInfo('[=[{"index":0,"gridinfo":{"itemid":11203,"num":1}}]=]')
  for _, v in ipairs(infos or {}) do print(v.index, v.itemid, v.num) end
  ```

- 返回值及类型：
  - obj: [**`table`**](../enums.md#lua_type) 解析后的数组（数组元素包含index格子ID、info格子详细信息、itemid物品ID、num数量，nil表示解析失败）

- 返回表字段：

  返回规整后的格子数组（解析失败返回 `nil`）：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `index` | number | 格子 ID |
  | `info` | table | 原始 gridinfo（`itemid` / `num` / `durable` / `userdata` / `userdata_s`） |
  | `itemid` | number | 冗余的道具 ID（仅当 gridinfo 含 itemid 时存在） |
  | `num` | number | 冗余的数量 |

  ```lua
  local infos = Backpack:DecodeGridInfo(json)
  for _, v in ipairs(infos or {}) do print(v.index, v.itemid, v.num) end
  ```

- 该方法的其他说明：
  解析格子信息数据（将GetGridInfos返回的字符串解析为表格）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local infos = {
    { index = 0, info = { itemid = 11203, num = 1 } },
    { index = 1, info = { itemid = 11204, num = 2 } },
}

local json = Backpack:EncodeTableGridInfo(infos)
print("编码结果:", json)

local decoded = Backpack:DecodeGridInfo(json)

for _, item in ipairs(decoded or {}) do
    print(item.index, item.itemid, item.num)
end
```


## DiscardItem [​](#discarditem)

`Backpack:DiscardItem(playerid, gridid, num, ablePick)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - gridid: [**`number`**](../enums.md#lua_type) 格子ID
  - num: [**`number`**](../enums.md#lua_type) 道具数量
  - ablePick: [**`boolean`**](../enums.md#lua_type) 是否允许拾取

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  丢弃指定背包格子中的道具，可设置是否允许拾取  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local bool = Backpack:DiscardItem(playerid, gridid, num, ablePick)
```


## DiscardItemByID [​](#discarditembyid)

`Backpack:DiscardItemByID(playerid, itemid, itemnum)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - itemid: [**`number / string`**](../enums.md#lua_type) 道具ID
  - itemnum: [**`number`**](../enums.md#lua_type) 道具数量

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  通过道具ID丢弃背包中指定数量的道具  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

local result = Backpack:DiscardItemByID(playerid, 12005)

local result2 = Backpack:DiscardItemByID(playerid, "r2_7485931052202679286_22924")
```


## EncodeTableGridInfo [​](#encodetablegridinfo)

`Backpack:EncodeTableGridInfo(infos)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - infos: [**`table`**](../enums.md#lua_type) DecodeGridInfo解析后的数据

- 参数结构说明：

  **`infos`**

  `infos` 为格子数组（与 `DecodeGridInfo` 的返回结构一致，读取 `index` 与 `info` 两个键），
  内部编码为 `[{ index = ..., gridinfo = ... }, ...]` 形式的 JSON 文本：

  ```lua
  local json = Backpack:EncodeTableGridInfo({
      { index = 0, info = { itemid = 11203, num = 1 } },
  })
  print(json)   -- [{"index":0,"gridinfo":{"itemid":11203,"num":1}}]
  ```

- 返回值及类型：
  - value: [**`string`**](../enums.md#lua_type) 打包后的字符串（nil表示打包失败，否则成功）

- 该方法的其他说明：
  将解析的格子信息数据打包为字符串  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local sGridInfos = Backpack:GetGridInfos(Player:GetHostUin(),BackpackBeginIndex.Inventory,BackpackBeginIndex.Inventory+29);

if sGridInfos then

    local infos = Backpack:DecodeGridInfo(sGridInfos);

    local result = Backpack:EncodeTableGridInfo(infos);

    return result

end
```


## EnoughGridForItemMaxNum [​](#enoughgridforitemmaxnum)

`Backpack:EnoughGridForItemMaxNum(playerid, itemid, num)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - itemid: [**`number/string`**](../enums.md#lua_type) 道具ID
  - num: [**`number`**](../enums.md#lua_type) 数量

- 返回值及类型：
  - result: [**`number/nil`**](../enums.md#lua_type) 可存放该道具的最大数量；参数非法、道具无效或背包不存在返回 nil

- 该方法的其他说明：
  计算背包与快捷栏还能存放指定道具的最大数量（按堆叠上限）。playerid/itemid/num 须为数字且 num、playerid 大于 0，否则返回 nil；道具配置无效或背包不存在同样返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 计算背包与快捷栏还能存放指定道具的最大数量（按堆叠上限）
    local result = Backpack:EnoughGridForItemMaxNum(Player:GetHostUin(), 11203, 1)
    print(result)
```


## EnoughSpaceForItem [​](#enoughspaceforitem)

`Backpack:EnoughSpaceForItem(playerid, itemid, num)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - itemid: [**`number / string`**](../enums.md#lua_type) 道具类型
  - num: [**`number`**](../enums.md#lua_type) 道具数量(默认1)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否有足够空间

- 该方法的其他说明：
  检查背包（包含背包栏、快捷栏）是否有足够的空间存放指定数量的道具  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

local result = Backpack:EnoughSpaceForItem(playerid, 12005, 1)
```


## GridInfoToString [​](#gridinfotostring)

`Backpack:GridInfoToString(gridinfo)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - gridinfo: [**`table`**](../enums.md#lua_type) 信息/数据

- 参数结构说明：

  **`gridinfo`**

  `gridinfo` 为任意格子信息表，直接 `JSON.encode` 为字符串（失败返回 `""`）：

  ```lua
  local str = Backpack:GridInfoToString({ itemid = 11203, num = 1, durable = -1 })
  ```

- 返回值及类型：
  - result: [**`string`**](../enums.md#lua_type) 返回格子信息字符串（类型：string）

- 该方法的其他说明：
  将格子信息表编码为 JSON 字符串。gridinfo 非 table 或编码失败时返回空字符串。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 将格子信息表编码为 JSON 字符串
    local result = Backpack:GridInfoToString({ itemid = 11203, num = 1, durable = -1 })
    print(result)
```


## StringToGridInfo [​](#stringtogridinfo)

`Backpack:StringToGridInfo(str)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - str: [**`string`**](../enums.md#lua_type) 字符串内容

- 参数结构说明：

  **`str`**

  `str` 为 JSON 文本，内部 `JSON.decode` 后返回 Lua 表（解析失败返回 nil）：

  ```lua
  local info = Backpack:StringToGridInfo('[=[{"ModItemName":"神秘宝箱","ModeItemExp":100}]=]')
  print(info and info.ModItemName)
  ```

- 返回值及类型：
  - result: [**`nil/table`**](../enums.md#lua_type) 返回字符串格子信息（类型：nil/table）

- 返回表字段：

  返回 `JSON.decode` 后的 Lua 表（解析失败返回 `nil`），字段取决于传入的 JSON 文本：

  | 文本来源 | 返回结构 |
  | --- | --- |
  | 格子信息（`GridInfoToString` 产物） | `itemid` / `num` / `durable` / `userdata` / `userdata_s`，见 `GetGridInfoByIndex` |
  | Mod 道具自定义数据 | `ModItemName` / `ModItemDesc` / `ModeItemExp`，见 `GetUserDataByGridId` |

  ```lua
  local info = Backpack:StringToGridInfo('[=[{"ModItemName":"神秘宝箱","ModeItemExp":100}]=]')
  print(info and info.ModItemName)
  ```

- 该方法的其他说明：
  将 JSON 字符串解析为格子信息表（table）。解析成功返回 table，失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 将 JSON 字符串解析为格子信息表（table）
    local result = Backpack:StringToGridInfo([=[{"index":0,"gridinfo":{"itemid":11203,"num":1}}]=])
    print(result)
```


## SwapGridItem [​](#swapgriditem)

`Backpack:SwapGridItem(playerid, gridsrc, griddst)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - gridsrc: [**`number`**](../enums.md#lua_type) 源格子ID
  - griddst: [**`number`**](../enums.md#lua_type) 目标格子ID

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  交换两个背包格子中的道具位置  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

-- 交换快捷栏第一个格子和第二个格子

local result = Backpack:SwapGridItem(playerid, BackpackBeginIndex.Shortcut, BackpackBeginIndex.Shortcut + 1)
```
