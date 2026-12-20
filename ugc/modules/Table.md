# Table 二维表接口

> **realG 环境调用方式**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。
> 在 realG 中，请把调用前缀 `Data.Table:` 替换为 `ServiceEnv.Data.Table:`（推荐，带框架包装与限频/日志）；也可用未包装的 `Service.Data.Table:`。
> 方法签名末尾的参数列表、返回值、说明与示例均保持官方 UGC 环境写法，参数语义不变。

---


> 本页方法**签名以 3.0 引擎源码 `services/Table.lua` 为准**；**说明优先采用官方 Wiki**，官方未收录的接口由源码推断生成。
> **调用前缀**：`Data.Table` （即源码中的 `local Table = {}` 类）。
> 说明来源约定：标注「（来源：官方 Wiki）」的为官方文档原文；标注「由源码推断」的为基于引擎源码的推断，请以游戏内实际表现为准。

> ⚠️ 该接口通过 `Data` 服务访问，例如 `Data.Table:方法(...)`。Table 为二维表（行 × 列结构）。

本类共提取 **17** 个公开方法（其中 **15** 个有官方 Wiki 说明）。

> API 可用性（DevApiCfg）：可调用 **15** ｜ 🔒 仅 services **2** ｜ 🚫 未登记 **0**。
> 调用限制（DevApiCfg）：🔐 白名单 **0** ｜ ⏱ 限频 **0** ｜ 🔁 同步参数/重发 **0**（逐条写在每个接口的「调用限制」里）。
> 标记说明：**无标记** = 登记于 `devServices`，组件脚本可直接调用；🔒 = 仅在 `services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）；🚫 = `services` / `devServices` 均未登记；🔐 = 带 `[DevApiRType.WhiteList]` 白名单限制（需命中白名单才可调用）；⏱ = 带 `TimeLimit` / `Uin_TimeLimit` 限频。标记可叠加，如 `🔒🔐`、`🔐⏱`。
## 方法列表

| 方法 | 简介 |
| --- | --- |
| [GetAllValue](#getallvalue) | 📘 获取整张表数据 |
| [GetColIndex](#getcolindex) | 📘 根据列名或 key 查列号是第几列 |
| [GetColItemType](#getcolitemtype) 🔒 | 💡 获取二维表指定列声明的参数类型ID |
| [GetCols](#getcols) | 📘 获取当前表有多少列 |
| [GetRowIndex](#getrowindex) | 📘 在某一列里找第一个和 value 匹配的行号（默认同 ==，可自写比较函数） |
| [GetRowIndexs](#getrowindexs) | 📘 在某一列里找出所有和 value 匹配的行号 |
| [GetRows](#getrows) | 📘 获取当前表有多少行 |
| [GetTableColKeys](#gettablecolkeys) | 📘 获取整张表的列名列表 |
| [GetValue](#getvalue) | 📘 获取表格数据，不写 col 时返回整行（表）。 |
| [SetValue](#setvalue) | 📘 设置单元格或整行数据,不写 col 时可以把 value 当成整行一次性写入 |
| [GetValuesByCol](#getvaluesbycol) | 📘 获取指定列所有行的数据 |
| [InsertValue](#insertvalue) | 📘 在表末尾追加一行，各列按参数从左到右依次填入不可传nil |
| [InsertValueByRow](#insertvaluebyrow) | 📘 在指定行号插入一行；列可用数字下标或列名做 key，如{[1] = xx,... |
| [RemoveRow](#removerow) | 📘 按行号删除一行或多行数据 |
| [UpdateAllValue](#updateallvalue) | 📘 更新整张表 |
| [UpdateLineValues](#updatelinevalues) 🔒 | 💡 更新二维表指定行的数值 |
| [Clear](#clear) | 📘 清空表格 |

## 详细接口

## GetAllValue [​](#getallvalue)

`Data.Table:GetAllValue(varId, playerId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 表ID
  - playerId: [**`number / nil`**](../enums.md#lua_type) 玩家Uin（全局表传nil）

- 返回值及类型：
  - value: [**`table / nil`**](../enums.md#lua_type) 整张表数据

- 返回表字段：

  返回整张二维表（失败返回 `nil`）：

  | 结构 | 类型 | 说明 |
  | --- | --- | --- |
  | `value[行号]` | table | 该行的各列数据（下标从 1 开始） |

  ```lua
  local value = Data.Table:GetAllValue("tableVar", Player:GetHostUin())
  for row, cols in pairs(value or {}) do print(row, cols[1]) end
  ```

- 该方法的其他说明：
  获取整张表数据  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 获取后的数据格式是

-- {

--     {10, "RRR", 0},-- 第一行    

--     {9, "sss", 0}, -- 第二行

--     {0, "fff", 0}, -- 第三行

-- }

local allValues = Data.Table:GetAllValue(varId)

if allValues then

    print("获取表格所有值", allValues)

end

local playerAllValues = Data.Table:GetAllValue(playerVarId, Player:GetHostUin())

if playerAllValues then

    print("获取玩家表格所有值", playerAllValues)

end
```


## GetColIndex [​](#getcolindex)

`Data.Table:GetColIndex(varId, playerId, key)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 表ID
  - playerId: [**`number / nil`**](../enums.md#lua_type) 玩家Uin（全局表传nil）
  - key: [**`any`**](../enums.md#lua_type) 列名或列 key

- 返回值及类型：
  - ret: [**`number / nil`**](../enums.md#lua_type) 列索引

- 该方法的其他说明：
  根据列名或 key 查列号是第几列  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local colIndex = Data.Table:GetColIndex(varId, nil, "名称")

if colIndex then

    print("获取表格列索引", colIndex)

end

local playerColIndex = Data.Table:GetColIndex(playerVarId, Player:GetHostUin(), "分数")

if playerColIndex then

    print("获取玩家表格列索引", playerColIndex)

end
```


## GetColItemType [​](#getcolitemtype)

`Data.Table:GetColItemType(varId, playerId, col)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 表ID
  - playerId: [**`number/nil`**](../enums.md#lua_type) 玩家Uin（全局表传 nil）
  - col: [**`number/string`**](../enums.md#lua_type) 列序号或列名

- 返回值及类型：
  - result: [**`number/nil`**](../enums.md#lua_type) 该列声明的配置类型ID（1005 数值 / 1014 布尔 / 1002 坐标 等）；表或列不存在返回 nil

- 该方法的其他说明：
  读取二维表某一列**建表时声明的配置类型ID**（内部 `VarTable.baseinfo[col][3]`），
  引擎按它在 `VarTable:CheckItemValue` 里分派校验规则。常见取值（见 `TriggerVarLib2.CFGTOVARTYPE`）：
  `1005` 数值、`1014` 布尔、`1010` 字符串、`1002` 坐标、`1018` 玩家、`1019` 玩家组、`1025` 方块类型、
  `1028` 道具类型、`1031` 生物、`1032` 角色ID、`1033` 生物组、`1040` 计时器、`1045` 特效类型。
  `col` 可传列序号或列名；表或列不存在返回 nil。
  *（说明来源：AI校订，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
-- 列可以传列名或列序号
local itype = Data.Table:GetColItemType("myTable", nil, "score")

if itype == 1005 then
    print("该列是数值列")
end
```


## GetCols [​](#getcols)

`Data.Table:GetCols(varId, playerId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 表ID
  - playerId: [**`number / nil`**](../enums.md#lua_type) 玩家Uin（全局表传nil）

- 返回值及类型：
  - ret: [**`number / nil`**](../enums.md#lua_type) 列数

- 该方法的其他说明：
  获取当前表有多少列  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local cols = Data.Table:GetCols(varId)

if cols then

    print("获取表格列数",cols)

end

local num = Data.Table:GetCols(playerVarId, Player:GetHostUin())

if num then

    print("获取玩家表格列数",num)

end
```


## GetRowIndex [​](#getrowindex)

`Data.Table:GetRowIndex(varId, playerId, col, value, cmp)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 表ID
  - playerId: [**`number / nil`**](../enums.md#lua_type) 玩家Uin（全局表传nil）
  - col: [**`number / string`**](../enums.md#lua_type) 列号或列名
  - value: [**`any`**](../enums.md#lua_type) 要匹配的值
  - cmp: [**`function / nil`**](../enums.md#lua_type) 比较函数(可为nil，function(a,value) return a == value end)，默认判断值相等

- 返回值及类型：
  - ret: [**`number / nil`**](../enums.md#lua_type) 行号

- 该方法的其他说明：
  在某一列里找第一个和 value 匹配的行号（默认同 ==，可自写比较函数）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local rowIndex = Data.Table:GetRowIndex(varId, nil, 2, "sss")

if rowIndex then

    print("获取表格行索引", rowIndex)

end

local playerRowIndex = Data.Table:GetRowIndex(playerVarId, Player:GetHostUin(), 3, true)

if playerRowIndex then

    print("获取玩家表格行索引", playerRowIndex)

end
```


## GetRowIndexs [​](#getrowindexs)

`Data.Table:GetRowIndexs(varId, playerId, col, value, cmp)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 表ID
  - playerId: [**`number / nil`**](../enums.md#lua_type) 玩家Uin（全局表传nil）
  - col: [**`number / string`**](../enums.md#lua_type) 列号或列名
  - value: [**`any`**](../enums.md#lua_type) 要匹配的值
  - cmp: [**`function / nil`**](../enums.md#lua_type) 比较函数(可为nil，function(a,value) return a == value end)，默认判断值相等

- 返回值及类型：
  - ret: [**`table / nil`**](../enums.md#lua_type) 行号列表

- 返回表字段：

  返回满足条件的行号数组（失败返回 `nil`）：

  ```lua
  local rows = Data.Table:GetRowIndexs("tableVar", Player:GetHostUin(), 1, 10, 0)
  for _, row in ipairs(rows or {}) do print(row) end
  ```

- 该方法的其他说明：
  在某一列里找出所有和 value 匹配的行号  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local rowIndexs = Data.Table:GetRowIndexs(varId, nil, 2, "sss")

if rowIndexs then

    for key, value in pairs(rowIndexs) do

        print("获取表格行索引", value )

    end

end

local playerRowIndexs = Data.Table:GetRowIndexs(playerVarId, Player:GetHostUin(), 3, false)

if playerRowIndexs then

    for key, value in pairs(playerRowIndexs) do

        print("获取玩家表格行索引", value )

    end

end
```


## GetRows [​](#getrows)

`Data.Table:GetRows(varId, playerId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 表ID
  - playerId: [**`number / nil`**](../enums.md#lua_type) 玩家Uin（全局表传nil）

- 返回值及类型：
  - ret: [**`number / nil`**](../enums.md#lua_type) 行数

- 该方法的其他说明：
  获取当前表有多少行  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local rows = Data.Table:GetRows(varId)

if rows then

    print("获取表格行数",rows)

end

local size = Data.Table:GetRows(playerVarId, Player:GetHostUin())

if size then

    print("获取玩家表格行数",size)

end
```


## GetTableColKeys [​](#gettablecolkeys)

`Data.Table:GetTableColKeys(varId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 表ID

- 返回值及类型：
  - ret: [**`table / nil`**](../enums.md#lua_type) 列名列表，失败为 nil

- 返回表字段：

  返回列名列表（失败返回 `nil`）：

  ```lua
  local keys = Data.Table:GetTableColKeys("tableVar")
  for i, name in ipairs(keys or {}) do print(i, name) end
  ```

- 该方法的其他说明：
  获取整张表的列名列表  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local colKeys = Data.Table:GetTableColKeys(varId)
```


## GetValue [​](#getvalue)

`Data.Table:GetValue(varId, playerId, row, col)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 表ID
  - playerId: [**`number / nil`**](../enums.md#lua_type) 玩家Uin（全局表传nil）
  - row: [**`number`**](../enums.md#lua_type) 行号
  - col: [**`number / string / nil`**](../enums.md#lua_type) 列号或列名（可省略）

- 返回值及类型：
  - value: [**`any / nil`**](../enums.md#lua_type) 单元格值或整行表

- 该方法的其他说明：
  获取表格数据，不写 col 时返回整行（表）。  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local value = Data.Table:GetValue(varId, nil, 2, 2)

if value then

    print("获取表格值", value)

end

local playerValue = Data.Table:GetValue(playerVarId, Player:GetHostUin(), 2, 1)

if playerValue then

    print("获取玩家表格值", playerValue)

end
```


## SetValue [​](#setvalue)

`Data.Table:SetValue(varId, playerId, row, col, value)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 表ID
  - playerId: [**`number / nil`**](../enums.md#lua_type) 玩家Uin（全局表传nil）
  - row: [**`number / table`**](../enums.md#lua_type) 行号或行号数组
  - col: [**`number / string / nil`**](../enums.md#lua_type) 列号或列名（可省略）
  - value: [**`any`**](../enums.md#lua_type) 新值或整行表

- 返回值及类型：
  - ret: [**`boolean / nil`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  设置单元格或整行数据,不写 col 时可以把 value 当成整行一次性写入  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local ret = Data.Table:SetValue(varId, playerId, row, col, value)
```


## GetValuesByCol [​](#getvaluesbycol)

`Data.Table:GetValuesByCol(varId, playerId, col)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 表ID
  - playerId: [**`number / nil`**](../enums.md#lua_type) 玩家Uin（全局表传nil）
  - col: [**`number / string`**](../enums.md#lua_type) 列号或列名

- 返回值及类型：
  - ret: [**`table / nil`**](../enums.md#lua_type) 该列所有行数据

- 返回表字段：

  返回指定列在各行的取值（失败返回 `nil`），以行号为键：

  ```lua
  local list = Data.Table:GetValuesByCol("tableVar", Player:GetHostUin(), 1)
  for row, v in pairs(list or {}) do print(row, v) end
  ```

- 该方法的其他说明：
  获取指定列所有行的数据  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()
local col = Data.Table:GetColIndex("tableVar", playerid, "id")

if col then
    local list = Data.Table:GetValuesByCol("tableVar", playerid, col)

    for row, v in pairs(list or {}) do
        print(row, v)
    end
end
```


## InsertValue [​](#insertvalue)

`Data.Table:InsertValue(varId, playerId, ...)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 表ID
  - playerId: [**`number / nil`**](../enums.md#lua_type) 玩家Uin（全局表传nil）
  - ...: [**`any`**](../enums.md#lua_type) 列值依次传入（中间不可传 nil）

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  在表末尾追加一行，各列按参数从左到右依次填入不可传nil  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 传参规则(变量id , 玩家uin（全局传nil）, 第一列填充数据, 第二列填充数据, 第三列填充数据，...)

local isSuccess = Data.Table:InsertValue(varId, nil, 2, "aa", false)

if isSuccess then

    print("插入表格值成功")

end

-- 传参规则(变量id , 玩家uin（全局传nil）, 第一列填充数据, 第二列填充数据, 第三列填充数据，...)

local isSuccessPlayer = Data.Table:InsertValue(playerVarId, Player:GetHostUin(), 2, "aaa", false)

if isSuccessPlayer then

    print("插入玩家表格值成功")

end
```


## InsertValueByRow [​](#insertvaluebyrow)

`Data.Table:InsertValueByRow(varId, playerId, value, row)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 表ID
  - playerId: [**`number / nil`**](../enums.md#lua_type) 玩家Uin（全局表传nil）
  - value: [**`table`**](../enums.md#lua_type) 列值
  - row: [**`number / nil`**](../enums.md#lua_type) 插入位置（nil 表示插到末尾）

- 参数结构说明：

  **`value`**

  `value` 为要写入的一行数据（数组，按列顺序）：

  ```lua
  Data.Table:InsertValueByRow("tableVar", Player:GetHostUin(), { 3, "弓", 300 }, 3)
  ```

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  在指定行号插入一行；列可用数字下标或列名做 key，如{[1] = xx,...} or {[key] = xx,...}。（列值不能传空表，至少要有一列数据）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local data = {

    [1] = 2,  -- 第一列填充的数据

    [2] = "sss3", -- 第二列填充的数据

    [3] = false, -- 第三列填充的数据

    -- [4] = {x = 1,y = 7,z = 1}, -- 第四列填充的数据

    -- 。。。。。 根据实际变量的列类型填充

}

local isSuccess = Data.Table:InsertValueByRow(varId, nil, data, 1) -- 在第一行插入一行数据

if isSuccess then

    print("按行插入表格值成功")

end

local data2 = {

    [1] = 2, -- 第一列填充的数据

    [2] = "sssa", -- 第二列填充的数据

    [3] = false, -- 第三列填充的数据

    -- [4] = {x = 1,y = 7,z = 1}, -- 第四列填充的数据

    -- 。。。。。 根据实际变量的列类型填充

}

local isSuccessPlayer = Data.Table:InsertValueByRow(playerVarId, Player:GetHostUin(), data2) -- 在最后一行插入一行数据

if isSuccessPlayer then

    print("按行插入玩家表格值成功")

end
```


## RemoveRow [​](#removerow)

`Data.Table:RemoveRow(varId, playerId, row)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 表ID
  - playerId: [**`number / nil`**](../enums.md#lua_type) 玩家Uin（全局表传nil）
  - row: [**`number / table`**](../enums.md#lua_type) 行号或行号列表

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  按行号删除一行或多行数据  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = Data.Table:RemoveRow(varId, nil, 1) -- 移除第一行

if isSuccess then

    print("移除表格行成功")

end

local isSuccessPlayer = Data.Table:RemoveRow(playerVarId, Player:GetHostUin(), {2, 4}) -- 移除第二行和第四行

if isSuccessPlayer then

    print("移除玩家表格行成功")

end
```


## UpdateAllValue [​](#updateallvalue)

`Data.Table:UpdateAllValue(varId, playerId, value)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 表ID
  - playerId: [**`number / nil`**](../enums.md#lua_type) 玩家Uin（全局表传nil）
  - value: [**`table`**](../enums.md#lua_type) 新表数据

- 参数结构说明：

  **`value`**

  `value` 为整张表的二维数据（外层下标 = 行号，内层数组 = 该行各列）：

  ```lua
  Data.Table:UpdateAllValue("tableVar", Player:GetHostUin(), {
      { 1, "剑", 100 },
      { 2, "盾", 200 },
  })
  ```

- 返回值及类型：
  - ret: [**`boolean / nil`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  更新整张表  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local ret = Data.Table:UpdateAllValue(varId, playerId, value)
```


## UpdateLineValues [​](#updatelinevalues)

`Data.Table:UpdateLineValues(varId, playerId, value)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 表ID
  - playerId: [**`number/nil`**](../enums.md#lua_type) 玩家Uin（全局表传nil）
  - value: [**`table`**](../enums.md#lua_type) 按行更新的数值表

- 参数结构说明：

  **`value`**

  `value` 为「行号 → 新值」的映射表，只更新给出的行：

  | 键 | 类型 | 说明 |
  | --- | --- | --- |
  | `[行号]` | number / 数组 | 该行更新的值；给数字时表示第 1 列 |

  ```lua
  Data.Table:UpdateLineValues("tableVar", Player:GetHostUin(), { [1] = 10, [2] = 20 })
  ```

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否更新成功；表对象不存在时返回 nil

- 该方法的其他说明：
  更新二维表指定行的数值。经变量管理器取到表对象后调用其 UpdateLineValues(value)；表不存在时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

-- 按行号更新：{[行号] = 新值}
Data.Table:UpdateLineValues("tableVar", playerid, { [1] = 10, [2] = 20 })

local value = Data.Table:GetAllValue("tableVar", playerid)

if value then
    for row, cols in pairs(value) do
        print("行", row)
    end
end
```

**说明**

更新二维表指定行的数值：经变量管理器 `GetTableValue(varId, playerId)` 取到表对象后调用其 `UpdateLineValues(value)`；取不到表对象时返回 nil。

```lua
Data.Table:UpdateLineValues(varId, Player:GetHostUin(), { [1] = 10, [3] = 0 })
```

> ⚠️ 未登记于 DevApiCfg；`varId` 对应表不存在时返回 nil。


## Clear [​](#clear)

`Data.Table:Clear(varId, playerId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 表ID
  - playerId: [**`number / nil`**](../enums.md#lua_type) 玩家Uin（全局表传nil）

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  清空表格  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = Data.Table:Clear(varId)

if isSuccess then

    print("清除表格成功")

end

local isSuccessPlayer = Data.Table:Clear(playerVarId, Player:GetHostUin())

if isSuccessPlayer then

    print("清除玩家表格成功")

end
```
