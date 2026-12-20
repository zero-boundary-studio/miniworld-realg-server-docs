# Array 数组接口

> **realG 环境调用方式**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。
> 在 realG 中，请把调用前缀 `Data.Array:` 替换为 `ServiceEnv.Data.Array:`（推荐，带框架包装与限频/日志）；也可用未包装的 `Service.Data.Array:`。
> 方法签名末尾的参数列表、返回值、说明与示例均保持官方 UGC 环境写法，参数语义不变。

---


> 本页方法**签名以 3.0 引擎源码 `services/Array.lua` 为准**；**说明优先采用官方 Wiki**，官方未收录的接口由源码推断生成。
> **调用前缀**：`Data.Array` （即源码中的 `local Array = {}` 类）。
> 说明来源约定：标注「（来源：官方 Wiki）」的为官方文档原文；标注「由源码推断」的为基于引擎源码的推断，请以游戏内实际表现为准。

> ⚠️ 该接口通过 `Data` 服务访问，例如 `Data.Array:方法(...)`。Array 为一维数组（顺序存储）。

本类共提取 **26** 个公开方法（其中 **20** 个有官方 Wiki 说明）。

> API 可用性（DevApiCfg）：可调用 **22** ｜ 🔒 仅 services **4** ｜ 🚫 未登记 **0**。
> 调用限制（DevApiCfg）：🔐 白名单 **0** ｜ ⏱ 限频 **0** ｜ 🔁 同步参数/重发 **0**（逐条写在每个接口的「调用限制」里）。
> 标记说明：**无标记** = 登记于 `devServices`，组件脚本可直接调用；🔒 = 仅在 `services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）；🚫 = `services` / `devServices` 均未登记；🔐 = 带 `[DevApiRType.WhiteList]` 白名单限制（需命中白名单才可调用）；⏱ = 带 `TimeLimit` / `Uin_TimeLimit` 限频。标记可叠加，如 `🔒🔐`、`🔐⏱`。
## 方法列表

| 方法 | 简介 |
| --- | --- |
| [GetAllValue](#getallvalue) | 📘 获取数组中的所有元素，返回完整的数组数据 |
| [GetCountByValue](#getcountbyvalue) | 📘 统计数组中指定值出现的次数 |
| [GetIndexByValue](#getindexbyvalue) | 📘 在数组中查找指定值的索引位置，如果有多个则返回第一个 |
| [HasIntersectionByTags](#hasintersectionbytags) | 💡 根据标签判定交集 |
| [GetMax](#getmax) | 📘 获取数组中的最大值，仅适用于数值类型数组 |
| [GetMin](#getmin) | 📘 获取数组中的最小值，仅适用于数值类型数组，其它类型的数组返回nil |
| [GetSize](#getsize) | 📘 获取数组的元素数量 |
| [GetValue](#getvalue) | 📘 获取数组指定索引位置的值 |
| [HasValue](#hasvalue) | 📘 检测数组中是否包含指定值 |
| [SetValue](#setvalue) | 📘 设置数组指定索引位置的值，索引值不允许大于数组当前大小 |
| [HasValueByNo](#hasvaluebyno) | 📘 检测数组指定索引位置是否有值 |
| [CreateTmpArray](#createtmparray) | 💡 创建临时数组 |
| [InsertValue](#insertvalue) | 📘 在数组指定索引位置插入数据，如果索引为空则添加到数组末尾 |
| [InsertValues](#insertvalues) | 📘 将源数组的所有元素插入到目标数组的指定索引位置，如果索引为空则添加到末尾 |
| [RemoveByValue](#removebyvalue) | 📘 删除数组中所有匹配指定值的元素 |
| [RemoveByValues](#removebyvalues) | 📘 根据目标数组的值删除源数组中出现的相同值 |
| [ClearNilValue](#clearnilvalue) 🔒 | 💡 清除空(nil)值 |
| [DealArrayData](#dealarraydata) 🔒 | 💡 处理（校验）数组数据 |
| [ConvertNomalArray](#convertnomalarray) 🔒 | 💡 将普通数组（源码错拼 Nomal，实为 Normal）转换为通用数组 |
| [DealTagToArrayData](#dealtagtoarraydata) 🔒 | 💡 将标签转换为数组数据 |
| [ReplaceValue](#replacevalue) | 📘 在数组中查找并替换指定旧值为新值 |
| [Clear](#clear) | 📘 清空数组中的所有数据 |
| [IncreasesValue](#increasesvalue) | 📘 将数组指定索引位置的数值增加指定值，仅适用于数值类型数组，其它类型的数组返回fa |
| [RandomValue](#randomvalue) | 📘 从数组中随机获取一个数值 |
| [Remove](#remove) | 📘 删除数组指定索引位置的值 |
| [Sort](#sort) | 📘 对数组进行排序，支持升序和降序 |

## 详细接口

## GetAllValue [​](#getallvalue)

`Data.Array:GetAllValue(varId, playerId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 数组ID
  - playerId: [**`number`**](../enums.md#lua_type) 玩家uin(全局数组传nil)

- 返回值及类型：
  - values: [**`table`**](../enums.md#lua_type) 数组所有值(失败返回空表{})

- 返回表字段：

  返回数组全部元素（失败返回空表）：

  | 下标 | 类型 | 说明 |
  | --- | --- | --- |
  | `[1..n]` | 变量元素类型 | 按数组声明的类型返回 |

  ```lua
  local values = Data.Array:GetAllValue("var1", Player:GetHostUin())
  ```

- 该方法的其他说明：
  获取数组中的所有元素，返回完整的数组数据  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local allValues = Data.Array:GetAllValue(arrayId)

local allValues2 = Data.Array:GetAllValue(arrayPlayerId, Player:GetHostUin())
```


## GetCountByValue [​](#getcountbyvalue)

`Data.Array:GetCountByValue(varId, playerId, value)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 数组ID
  - playerId: [**`number`**](../enums.md#lua_type) 玩家uin(全局数组传nil)
  - value: [**`any`**](../enums.md#lua_type) 具体值

- 返回值及类型：
  - num: [**`number`**](../enums.md#lua_type) 值出现的次数(失败返回0)

- 该方法的其他说明：
  统计数组中指定值出现的次数  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local countByValue = Data.Array:GetCountByValue(arrayId, nil, 5)
```


## GetIndexByValue [​](#getindexbyvalue)

`Data.Array:GetIndexByValue(varId, playerId, value)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 数组ID
  - playerId: [**`number`**](../enums.md#lua_type) 玩家uin(全局数组传nil)
  - value: [**`any`**](../enums.md#lua_type) 具体值

- 返回值及类型：
  - num: [**`number`**](../enums.md#lua_type) 索引位置(失败返回nil)

- 该方法的其他说明：
  在数组中查找指定值的索引位置，如果有多个则返回第一个  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local indexByValue = Data.Array:GetIndexByValue(arrayId, nil, 5)
```


## HasIntersectionByTags [​](#hasintersectionbytags)

`Data.Array:HasIntersectionByTags(strsA, mathcmode, strsB, bexactmatch)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - strsA: [**`string`**](../enums.md#lua_type) 标签集合 A（字符串或数组）
  - mathcmode: [**`number`**](../enums.md#lua_type) 匹配模式（MatchMode：All 全匹配 / Any 任一匹配）；取值见[枚举参考 · `MatchMode`](../enums.md#cmpenv-matchmode)（共 2 项，如 `MatchMode.Any`）
  - strsB: [**`string`**](../enums.md#lua_type) 标签集合 B（字符串或数组）
  - bexactmatch: [**`boolean`**](../enums.md#lua_type) 是否精确匹配（true 完全相等，false 前缀匹配）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回布尔值（true/false）表示判定结果

- 该方法的其他说明：
  根据标签判定交集。strsA/strsB 各自先经 DealTagToArrayData 归一为数组；mathcmode 为 MatchMode.All 时要求 B 中每个标签都能匹配到 A，为 MatchMode.Any 时只要有一个匹配即返回 true。bexactmatch 为 true 时要求完全相等，否则按前缀匹配。参数类型不合规或无匹配时返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据标签判定交集
    local result = Data.Array:HasIntersectionByTags("tagA", 0, "tagB", false)
    print(result)
```

**说明**

判定两组标签是否存在交集。`strsA`/`strsB` 各自先经 `DealTagToArrayData` 归一为数组，再逐个比对：

- `mathcmode` 为 `MatchMode.All`：要求 B 中每个标签都能在 A 中匹配，否则返回 false；
- `mathcmode` 为 `MatchMode.Any`：只要有一个标签匹配即返回 true；
- `bexactmatch` 为 true 时要求**完全相等**，否则按**前缀匹配**（`string.find` 命中位置为 1）。

**参数说明**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `strsA` | string | 标签集合 A（字符串或数组） |
| `mathcmode` | number | 匹配模式（`MatchMode`：All/Any） |
| `strsB` | string | 标签集合 B（字符串或数组） |
| `bexactmatch` | boolean | 是否精确匹配 |

> ⚠️ `mathcmode` 非 number 或 `bexactmatch` 非 boolean 时返回 false。


## GetMax [​](#getmax)

`Data.Array:GetMax(varId, playerId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 数组ID
  - playerId: [**`number`**](../enums.md#lua_type) 玩家uin(全局数组传nil)

- 返回值及类型：
  - num: [**`number`**](../enums.md#lua_type) 最大值(失败返回nil)

- 该方法的其他说明：
  获取数组中的最大值，仅适用于数值类型数组  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local max = Data.Array:GetMax(arrayId)
```


## GetMin [​](#getmin)

`Data.Array:GetMin(varId, playerId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 数组ID
  - playerId: [**`number`**](../enums.md#lua_type) 玩家uin(全局数组传nil)

- 返回值及类型：
  - num: [**`number`**](../enums.md#lua_type) 最小值(失败返回nil)

- 该方法的其他说明：
  获取数组中的最小值，仅适用于数值类型数组，其它类型的数组返回nil  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local min = Data.Array:GetMin(arrayId)
```


## GetSize [​](#getsize)

`Data.Array:GetSize(varId, playerId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 数组ID
  - playerId: [**`number`**](../enums.md#lua_type) 玩家uin(全局数组传nil)

- 返回值及类型：
  - num: [**`number`**](../enums.md#lua_type) 数组元素数量(失败返回0)

- 该方法的其他说明：
  获取数组的元素数量  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local num = Data.Array:GetSize(varId, playerId)
```


## GetValue [​](#getvalue)

`Data.Array:GetValue(varId, playerId, index)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 数组ID
  - playerId: [**`number`**](../enums.md#lua_type) 玩家uin(全局数组传nil)
  - index: [**`number`**](../enums.md#lua_type) 索引

- 返回值及类型：
  - value: [**`any`**](../enums.md#lua_type) 数组值(失败返回nil)

- 该方法的其他说明：
  获取数组指定索引位置的值  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local value = Data.Array:GetValue(arrayId, nil, 1)
```


## HasValue [​](#hasvalue)

`Data.Array:HasValue(varId, playerId, value)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 数组ID
  - playerId: [**`number`**](../enums.md#lua_type) 玩家uin(全局数组传nil)
  - value: [**`any`**](../enums.md#lua_type) 具体值

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否包含该值

- 该方法的其他说明：
  检测数组中是否包含指定值  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local hasValue = Data.Array:HasValue(arrayId, nil, 5)
```


## SetValue [​](#setvalue)

`Data.Array:SetValue(varId, playerId, value, index)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 数组ID
  - playerId: [**`number`**](../enums.md#lua_type) 玩家uin(全局数组传nil)
  - value: [**`any`**](../enums.md#lua_type) 具体值
  - index: [**`number`**](../enums.md#lua_type) 索引

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置数组指定索引位置的值，索引值不允许大于数组当前大小  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

Data.Array:SetValue("var1", playerid, 100, 1)   -- 第 1 个元素设为 100
Data.Array:InsertValue("var1", playerid, 200, 2) -- 第 2 个位置插入 200

local all = Data.Array:GetAllValue("var1", playerid)

if all then
    for i, v in ipairs(all) do
        print(i, v)
    end
end
```


## HasValueByNo [​](#hasvaluebyno)

`Data.Array:HasValueByNo(varId, playerId, ix)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 数组ID
  - playerId: [**`number`**](../enums.md#lua_type) 玩家uin(全局数组传nil)
  - ix: [**`number`**](../enums.md#lua_type) 索引

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 该索引位置是否有值

- 该方法的其他说明：
  检测数组指定索引位置是否有值  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local hasValueByNo = Data.Array:HasValueByNo(arrayId, nil, 1)
```


## CreateTmpArray [​](#createtmparray)

`Data.Array:CreateTmpArray(varType, data)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varType: [**`number`**](../enums.md#lua_type) 数组元素类型（VarType）；取值见[枚举参考 · `VarType`](../enums.md#cmpenv-vartype)（共 51 项，如 `VarType.Pos`）
  - data: [**`table`**](../enums.md#lua_type) 临时数组的初始数据

- 参数结构说明：

  **`data`**

  `data` 为初始值的普通 Lua 数组（元素类型需与 `varType` 匹配）：

  | 下标 | 类型 | 说明 |
  | --- | --- | --- |
  | `[1..n]` | 与 `varType` 一致 | 数组元素，索引从 1 开始 |

  ```lua
  local arr = Data.Array:CreateTmpArray(1, { 1, 2, 3 })
  ```

- 返回值及类型：
  - result: [**`table`**](../enums.md#lua_type) 返回创建出的临时数组（失败为 nil）

- 该方法的其他说明：
  创建临时数组。按 varType 指定的元素类型，以初始数据 data 构造一个临时数组（经 UGCClassList.VarArray 创建）。返回创建出的临时数组。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
-- varType 见 CmpEnvEnum 的变量类型；data 为初始数组
local arr = Data.Array:CreateTmpArray(1, { 1, 2, 3 })

if arr then
    print("临时数组元素数:", #Data.Array:GetAllValue(arr))
end
```

**说明**

创建临时数组：按 `varType` 指定的元素类型，以初始数据 `data` 构造临时数组（经 `UGCClassList.VarArray(nil, data, varType)`）。

**参数说明**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `varType` | number | 数组元素类型（`VarType`） |
| `data` | table | 临时数组的初始数据 |

```lua
local arr = Data.Array:CreateTmpArray(0, {1, 2, 3})
```

> ⚠️ 返回创建出的临时数组。


## InsertValue [​](#insertvalue)

`Data.Array:InsertValue(varId, playerId, value, index)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 数组ID
  - playerId: [**`number`**](../enums.md#lua_type) 玩家uin(全局数组传nil)
  - value: [**`any`**](../enums.md#lua_type) 具体值
  - index: [**`number`**](../enums.md#lua_type) 索引(可选，为空则添加到末尾)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否插入成功

- 该方法的其他说明：
  在数组指定索引位置插入数据，如果索引为空则添加到数组末尾  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 末尾插入数字5

Data.Array:InsertValue(arrayId, nil, 5)

-- 在索引1位置插入数字4

Data.Array:InsertValue(arrayId, nil, 4, 1)
```


## InsertValues [​](#insertvalues)

`Data.Array:InsertValues(varId1, playerId1, index, varId2, playerId2)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId1: [**`string`**](../enums.md#lua_type) 目标数组ID
  - playerId1: [**`number`**](../enums.md#lua_type) 目标数组玩家uin(全局数组传nil)
  - index: [**`number`**](../enums.md#lua_type) 插入索引(可选，为空则添加到末尾)
  - varId2: [**`string`**](../enums.md#lua_type) 源数组ID
  - playerId2: [**`number`**](../enums.md#lua_type) 源数组玩家uin(全局数组传nil)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否插入成功

- 该方法的其他说明：
  将源数组的所有元素插入到目标数组的指定索引位置，如果索引为空则添加到末尾  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local size = Data.Array:GetSize(arrayId)
```


## RemoveByValue [​](#removebyvalue)

`Data.Array:RemoveByValue(varId, playerId, value)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 数组ID
  - playerId: [**`number`**](../enums.md#lua_type) 玩家uin(全局数组传nil)
  - value: [**`any`**](../enums.md#lua_type) 具体值

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否删除成功

- 该方法的其他说明：
  删除数组中所有匹配指定值的元素  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
Data.Array:RemoveByValue(arrayId, nil, 55)
```


## RemoveByValues [​](#removebyvalues)

`Data.Array:RemoveByValues(varId1, playerId1, varId2, playerId2)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId1: [**`string`**](../enums.md#lua_type) 目标数组ID
  - playerId1: [**`number`**](../enums.md#lua_type) 目标数组玩家uin(全局数组传nil)
  - varId2: [**`string`**](../enums.md#lua_type) 源数组ID
  - playerId2: [**`number`**](../enums.md#lua_type) 源数组玩家uin(全局数组传nil)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否删除成功

- 该方法的其他说明：
  根据目标数组的值删除源数组中出现的相同值  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 将玩家私有变量组arrayPlayerId的全部值从数值组arrayId中删除

Data.Array:RemoveByValues(arrayId, nil, arrayPlayerId, Player:GetHostUin())
```


## ClearNilValue [​](#clearnilvalue)

`Data.Array:ClearNilValue(varId, playerId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - varId: [**`number`**](../enums.md#lua_type) 数组/变量 ID
  - playerId: [**`number`**](../enums.md#lua_type) 玩家 uin（全局数组传 nil）

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) （无返回值）

- 该方法的其他说明：
  清除空(nil)值。未登记于 DevApiCfg，且源码中为空实现（不做任何处理、无返回值），调用不会产生实际效果。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 清除空(nil)值
    Data.Array:ClearNilValue(0, Player:GetHostUin())
```

**说明**

清除数组中的空(nil)值。**源码中为空实现**（函数体为空，不做任何处理），调用不会产生实际效果。

> ⚠️ 未登记于 DevApiCfg；无返回值。


## DealArrayData [​](#dealarraydata)

`Data.Array:DealArrayData(data, itemType)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - data: [**`table`**](../enums.md#lua_type) 待校验的数组数据
  - itemType: [**`number`**](../enums.md#lua_type) 目标元素类型（VarType）；取值见[枚举参考 · `VarType`](../enums.md#cmpenv-vartype)（共 51 项，如 `VarType.Pos`）

- 参数结构说明：

  **`data`**

  `data` 为待校验的普通数组，`itemType` 为元素类型标识：

  ```lua
  local arr = Data.Array:DealArrayData({ 1, 2, 3 }, 1)   -- 类型不符返回 nil
  ```

- 返回值及类型：
  - result: [**`table/nil`**](../enums.md#lua_type) 校验通过时返回该数组；类型不符或参数无效返回 nil

- 该方法的其他说明：
  处理（校验）数组数据。itemType 与 data 都有效时：属性数组校验其 IsValid() 且 GetItemType() 等于 itemType，通过返回该数组，否则返回 nil；变量数组分支源码为空（不处理）；参数无效时同样返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 处理（校验）数组数据
    local result = Data.Array:DealArrayData({}, 0)
    print(result)
```

**说明**

处理（校验）数组数据。当 `itemType` 与 `data` 都有效时：

| 分支 | 处理 |
| --- | --- |
| 属性数组 | 校验 `IsValid()` 且 `GetItemType() == itemType`，通过则返回该数组，否则返回 nil |
| 变量数组 | 源码为空（不处理） |
| 参数无效 | 返回 nil |

> ⚠️ 未登记于 DevApiCfg；主要用于类型校验，返回值可能为数组或 nil。


## ConvertNomalArray [​](#convertnomalarray)

`Data.Array:ConvertNomalArray(array)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - array: [**`table`**](../enums.md#lua_type) 待转换的数组（属性数组 / 变量数组 / 普通表）

- 返回值及类型：
  - result: [**`table`**](../enums.md#lua_type) 返回普通数组（类型：table）

- 返回表字段：

  返回**普通 Lua 数组**：属性数组 / 变量数组会转成 `GetAllValue()` 的结果，其他值原样返回：

  | 下标 | 类型 | 说明 |
  | --- | --- | --- |
  | `[1..n]` | 变量元素类型 | 索引从 1 开始，元素类型与数组声明一致 |

  ```lua
  local arr = Data.Array:ConvertNomalArray(Data.Array:CreateTmpArray(1, { 1, 2, 3 }))
  for _, v in ipairs(arr or {}) do print(v) end
  ```

- 该方法的其他说明：
  将普通数组（源码错拼 Nomal，实为 Normal）转换为通用数组。若为属性数组则返回其 GetAllValue 结果；若为变量数组且带 GetAllValue 也返回其 GetAllValue 结果；其它情况原样返回入参。用于把不同来源的数组统一为普通 Lua 表。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 将普通数组（源码错拼 Nomal，实为 Normal）转换为通用数组
    local result = Data.Array:ConvertNomalArray(Data.Array:GetAllValue(arrayId))
    print(result)
```

**说明**

把普通数组（源码方法名错拼 `Nomal`，实为 Normal）转换为通用 Lua 表：

| 入参 | 处理 |
| --- | --- |
| 属性数组 | 返回其 `GetAllValue()` 结果 |
| 变量数组且带 `GetAllValue` | 返回其 `GetAllValue()` 结果 |
| 其它 | 原样返回入参 |

```lua
local plain = Data.Array:ConvertNomalArray(Data.Array:GetAllValue(arrayId))
```

> ⚠️ 未登记于 DevApiCfg；用于把不同来源的数组统一为普通表。


## DealTagToArrayData [​](#dealtagtoarraydata)

`Data.Array:DealTagToArrayData(tags, isToC, varType, outval)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - tags: [**`table`**](../enums.md#lua_type) 标签（字符串 / 字符串数组 / 属性数组）
  - isToC: [**`boolean`**](../enums.md#lua_type) 是否转换为面向 C 端的字符串向量
  - varType: [**`number`**](../enums.md#lua_type) 目标元素类型（VarType，可选；非 nil 时跳过向量分支）；取值见[枚举参考 · `VarType`](../enums.md#cmpenv-vartype)（共 51 项，如 `VarType.Pos`）
  - outval: [**`any`**](../enums.md#lua_type) 输出向量（可选，缺省新建 std::vector<string>）

- 返回值及类型：
  - result: [**`table/userdata/nil`**](../enums.md#lua_type) 归一后的标签数组；isToC 为 true 时返回 std::vector<string>（userdata），空标签返回 nil

- 返回表字段：

  返回归一后的标签数组（`isToC = true` 时返回引擎 `std::vector<string>`，空标签返回 `nil`）：

  ```lua
  local arr = Data.Array:DealTagToArrayData({ "a", "b" }, false, 1, { })
  ```

- 该方法的其他说明：
  将标签转换为数组数据。tags 为 nil 时返回 outval 或 nil；为属性数组时按 isToC 决定返回 std::vector<string>（逐项 push_back）或原数组；为字符串时空串返回 nil，否则按 isToC/varType 返回单元素表或向量；为 table 时按 isToC 返回字符串向量或原表。用于统一「标签」的多种输入形态。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 将标签转换为数组数据
    local result = Data.Array:DealTagToArrayData({}, false, 0, nil)
    print(result)
```

**说明**

把「标签」的多种输入形态归一为数组数据：

| `tags` 形态 | 处理 |
| --- | --- |
| nil | 返回 `outval`（若提供）否则 nil |
| 属性数组 | `isToC` 时逐项 push 进 `std::vector<string>` 返回，否则原样返回数组 |
| 字符串 | 空串返回 nil；否则 `isToC`（且 `varType` 为 nil）时返回单元素向量，否则返回单元素表 |
| table | `isToC` 时返回字符串向量，否则原样返回该表 |

**参数说明**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `tags` | table | 标签（字符串/字符串数组/属性数组） |
| `isToC` | boolean | 是否转换为面向 C 端的字符串向量 |
| `varType` | number | 目标元素类型（`VarType`，可选） |
| `outval` | any | 输出向量（可选，缺省新建） |

> ⚠️ 未登记于 DevApiCfg；`isToC` 为 true 时返回的是 `std::vector`（userdata）而非普通表。


## ReplaceValue [​](#replacevalue)

`Data.Array:ReplaceValue(varId, playerId, value, oldValue)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 数组ID
  - playerId: [**`number`**](../enums.md#lua_type) 玩家uin(全局数组传nil)
  - value: [**`any`**](../enums.md#lua_type) 新值
  - oldValue: [**`any`**](../enums.md#lua_type) 旧值

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否替换成功

- 该方法的其他说明：
  在数组中查找并替换指定旧值为新值  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 将数值组的全部5替换为55

Data.Array:ReplaceValue(arrayId, nil, 55, 5)
```


## Clear [​](#clear)

`Data.Array:Clear(varId, playerId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 数组ID
  - playerId: [**`number`**](../enums.md#lua_type) 玩家uin(全局数组传nil)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否清空成功

- 该方法的其他说明：
  清空数组中的所有数据  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
Data.Array:Clear(arrayId)
```


## IncreasesValue [​](#increasesvalue)

`Data.Array:IncreasesValue(varId, playerId, value, index)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 数组ID
  - playerId: [**`number`**](../enums.md#lua_type) 玩家uin(全局数组传nil)
  - value: [**`number`**](../enums.md#lua_type) 增加值
  - index: [**`number`**](../enums.md#lua_type) 索引

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否增加成功

- 该方法的其他说明：
  将数组指定索引位置的数值增加指定值，仅适用于数值类型数组，其它类型的数组返回false  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 将数值组的索引1位置的值增加10

local isSuccess = Data.Array:IncreasesValue(arrayId, nil, 10, 1)
```


## RandomValue [​](#randomvalue)

`Data.Array:RandomValue(varId, playerId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 数组ID
  - playerId: [**`number`**](../enums.md#lua_type) 玩家uin(全局数组传nil)

- 返回值及类型：
  - value: [**`any`**](../enums.md#lua_type) 随机元素值(失败返回nil)

- 该方法的其他说明：
  从数组中随机获取一个数值  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local randomValue = Data.Array:RandomValue(arrayId)
```


## Remove [​](#remove)

`Data.Array:Remove(varId, playerId, index)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 数组ID
  - playerId: [**`number`**](../enums.md#lua_type) 玩家uin(全局数组传nil)
  - index: [**`number`**](../enums.md#lua_type) 索引

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否删除成功

- 该方法的其他说明：
  删除数组指定索引位置的值  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = Data.Array:Remove(arrayId, nil, 1)
```


## Sort [​](#sort)

`Data.Array:Sort(varId, playerId, isUp)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 数组ID
  - playerId: [**`number`**](../enums.md#lua_type) 玩家uin(全局数组传nil)
  - isUp: [**`number`**](../enums.md#lua_type) 排序方式(SortType) SortType；取值见[枚举参考 · `SortType`](../enums.md#cmpenv-sorttype)（共 2 项，如 `SortType.Up`）

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否排序成功

- 该方法的其他说明：
  对数组进行排序，支持升序和降序  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 将数值组arrayId按升序排序

local isSuccess = Data.Array:Sort(arrayId, nil, SortType.Up)
```
