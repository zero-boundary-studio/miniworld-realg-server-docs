# Data 数据接口

> **realG 环境调用方式**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。
> 在 realG 中，请把调用前缀 `Data:` 替换为 `ServiceEnv.Data:`（推荐，带框架包装与限频/日志）；也可用未包装的 `Service.Data:`。
> 方法签名末尾的参数列表、返回值、说明与示例均保持官方 UGC 环境写法，参数语义不变。

---


> 本页方法**签名以 3.0 引擎源码 `services/Data.lua` 为准**；**说明优先采用官方 Wiki**，官方未收录的接口由源码推断生成。
> **调用前缀**：`Data` （即源码中的 `local Data = {}` 类）。
> 说明来源约定：标注「（来源：官方 Wiki）」的为官方文档原文；标注「由源码推断」的为基于引擎源码的推断，请以游戏内实际表现为准。

本类共提取 **14** 个公开方法（其中 **3** 个有官方 Wiki 说明）。

> API 可用性（DevApiCfg）：可调用 **4** ｜ 🔒 仅 services **10** ｜ 🚫 未登记 **0**。
> 调用限制（DevApiCfg）：🔐 白名单 **1** ｜ ⏱ 限频 **0** ｜ 🔁 同步参数/重发 **0**（逐条写在每个接口的「调用限制」里）。
> 标记说明：**无标记** = 登记于 `devServices`，组件脚本可直接调用；🔒 = 仅在 `services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）；🚫 = `services` / `devServices` 均未登记；🔐 = 带 `[DevApiRType.WhiteList]` 白名单限制（需命中白名单才可调用）；⏱ = 带 `TimeLimit` / `Uin_TimeLimit` 限频。标记可叠加，如 `🔒🔐`、`🔐⏱`。

## 方法列表

| 方法 | 简介 |
| --- | --- |
| [LoadCsv2Table](#loadcsv2table) 🔒 | 💡 CSV转表格 |
| [ReadPlayerData](#readplayerdata) 🔒 | 💡 读取玩家数据 |
| [ReadPlayerDataToMap](#readplayerdatatomap) 🔒 | 💡 读取玩家数据为KV表 |
| [GetRowByColIndex](#getrowbycolindex) 🔒 | 💡 按列序号匹配行 |
| [GetRowByColName](#getrowbycolname) 🔒 | 💡 按列名匹配行 |
| [GetRowByIndex](#getrowbyindex) 🔒 | 💡 按行序号取行 |
| [GetRows](#getrows) 🔒 | 💡 获取全部行 |
| [GetValue](#getvalue) | 📘 获取指定变量的值（支持全局变量或玩家变量） |
| [SetValue](#setvalue) | 📘 设置指定变量的值（支持全局变量或玩家变量） |
| [GetVarID](#getvarid) 🔒 | 💡 获取变量ID |
| [DoPackBluePrint](#dopackblueprint) 🔐 | 💡 执行背包蓝图 |
| [SavePlayerData](#saveplayerdata) 🔒 | 💡 保存玩家数据 |
| [SavePlayerDataToMap](#saveplayerdatatomap) 🔒 | 💡 保存玩家数据为KV表 |
| [IncreasesValue](#increasesvalue) | 📘 对数值变量增加指定增量 |

## 详细接口

## LoadCsv2Table [​](#loadcsv2table)

`Data:LoadCsv2Table(filename, colkey, istartrow, istartcol, ingnoremask)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - filename: [**`string`**](../enums.md#lua_type) 文件名
  - colkey: [**`string`**](../enums.md#lua_type) 作为键的列名
  - istartrow: [**`boolean`**](../enums.md#lua_type) 是否把首行当作表头（缺省 false）
  - istartcol: [**`boolean`**](../enums.md#lua_type) 是否把首列当作表头（缺省 false）
  - ingnoremask: [**`number`**](../enums.md#lua_type) 掩码忽略标记

- 返回值及类型：
  - result: [**`table/nil`**](../enums.md#lua_type) 加载得到的二维表；失败返回 nil（并向自身提示「<文件名> Load File」）

- 返回表字段：

  返回二维表（失败返回 `nil`）：

  | 结构 | 类型 | 说明 |
  | --- | --- | --- |
  | `result[行号]` | table | 该行数据，列下标从 1 开始（`colkey` 指定表头列） |

  ```lua
  local rows = Data:LoadCsv2Table("data1", "id", 1, 1, false)
  for i, row in ipairs(rows or {}) do print(i, row[1], row[2]) end
  ```

- 该方法的其他说明：
  CSV转表格。将 CSV 文件加载为二维表：colkey 指定作为键的列，istartrow/istartcol 控制是否把首行/首列当表头，ingnoremask 控制掩码；成功返回表，失败返回 nil 并向自身提示「<文件名> Load File」。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
-- filename 为「数据」编辑器里配置的文件名
local rows = Data:LoadCsv2Table("data1", "id", 1, 1, false)

if rows then
    print("总行数:", #rows)

    for i, row in ipairs(rows) do
        print(i, row[1], row[2])   -- 按列序取值
    end
else
    print("加载失败，请检查文件名")
end
```

**说明**

将 CSV 数据文件加载为二维表。`colkey` 指定作为键的列；`istartrow` / `istartcol` 控制是否把首行 / 首列当作表头；`ingnoremask` 为掩码忽略标记。

```lua
local tab = Data:LoadCsv2Table("data.csv", "id", true, false, 0)
```

> ⚠️ 未登记于 DevApiCfg；加载失败返回 nil，并在 filename 有效时向自身提示「<文件名> Load File」。


## ReadPlayerData [​](#readplayerdata)

`Data:ReadPlayerData(uin, filename)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - filename: [**`string`**](../enums.md#lua_type) 文件名

- 返回值及类型：
  - result: [**`table/nil`**](../enums.md#lua_type) 读取到的玩家数据；参数缺一或读取失败返回 nil

- 返回表字段：

  返回读取到的玩家数据键值表（参数缺失或读取失败返回 `nil`）：

  ```lua
  local data = Data:ReadPlayerData(Player:GetHostUin(), "playerData")
  print(data and data.level)
  ```

- 该方法的其他说明：
  读取玩家数据。读取指定玩家（uin）的存档文件 filename；uin 与 filename 缺一时不执行并返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 读取玩家数据
    local result = Data:ReadPlayerData(Player:GetHostUin(), "playerData")
    print(result)
```


## ReadPlayerDataToMap [​](#readplayerdatatomap)

`Data:ReadPlayerDataToMap(uin, filename)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - filename: [**`string`**](../enums.md#lua_type) 文件名

- 返回值及类型：
  - result: [**`table/nil`**](../enums.md#lua_type) 以 KV 表形式读取到的玩家数据；参数缺一或读取失败返回 nil

- 返回表字段：

  返回以 KV 表形式读取的玩家数据（失败返回 `nil`）：

  ```lua
  local data = Data:ReadPlayerDataToMap(Player:GetHostUin(), "mapData")
  ```

- 该方法的其他说明：
  读取玩家数据为KV表。以 KV 表（Map）形式读取指定玩家（uin）的存档文件 filename；uin 与 filename 缺一时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 读取玩家数据为KV表
    local result = Data:ReadPlayerDataToMap(Player:GetHostUin(), "mapData")
    print(result)
```


## GetRowByColIndex [​](#getrowbycolindex)

`Data:GetRowByColIndex(filename, col, value)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - filename: [**`string`**](../enums.md#lua_type) 文件名
  - col: [**`number`**](../enums.md#lua_type) 列序号
  - value: [**`any`**](../enums.md#lua_type) 该列的匹配值

- 返回值及类型：
  - result: [**`table/nil`**](../enums.md#lua_type) 列值匹配到的行数据；未命中或 varMgr 不可用时返回 nil

- 返回表字段：

  返回列值匹配到的行数据表（未命中返回 `nil`）：

  ```lua
  local row = Data:GetRowByColIndex("data1", 1, 1001)
  ```

- 该方法的其他说明：
  按列序号匹配行。给定数据文件 filename、列序号 col 与目标值 value，返回该列取值等于 value 的行数据；未命中或 varMgr 不可用时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 按列序号匹配行
    local result = Data:GetRowByColIndex("data1", 1, "1001")
    print(result)
```

**说明**

CSV 数据表的行检索系列（均基于 `varMgr`）：

| 方法 | 检索方式 |
| --- | --- |
| `GetRows(filename)` | 取全部行 |
| `GetRowByIndex(filename, row)` | 按行序号取行 |
| `GetRowByColIndex(filename, col, value)` | 按「列序号 + 列值」匹配行 |
| `GetRowByColName(filename, name, value)` | 按「列名 + 列值」匹配行 |

```lua
local row = Data:GetRowByColName("data.csv", "id", "1001")
```

> ⚠️ 未登记于 DevApiCfg；`varMgr` 不可用或未命中时返回 nil。


## GetRowByColName [​](#getrowbycolname)

`Data:GetRowByColName(filename, name, value)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - filename: [**`string`**](../enums.md#lua_type) 文件名
  - name: [**`string`**](../enums.md#lua_type) 列名
  - value: [**`any`**](../enums.md#lua_type) 该列的匹配值

- 返回值及类型：
  - result: [**`table/nil`**](../enums.md#lua_type) 列值匹配到的行数据；未命中或 varMgr 不可用时返回 nil

- 返回表字段：

  返回列值匹配到的行数据表（未命中返回 `nil`）：

  ```lua
  local row = Data:GetRowByColName("data1", "id", 1001)
  ```

- 该方法的其他说明：
  按列名匹配行。给定数据文件 filename、列名 name 与目标值 value，返回该列取值等于 value 的行数据；未命中或 varMgr 不可用时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local row = Data:GetRowByColName("data1", "id", 1001)

if row then
    for col, v in pairs(row) do
        print(col, v)
    end
end
```


## GetRowByIndex [​](#getrowbyindex)

`Data:GetRowByIndex(filename, row)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - filename: [**`string`**](../enums.md#lua_type) 文件名
  - row: [**`number`**](../enums.md#lua_type) 行序号

- 返回值及类型：
  - result: [**`table/nil`**](../enums.md#lua_type) 指定序号的行数据；越界或 varMgr 不可用时返回 nil

- 返回表字段：

  返回指定序号的行数据表（越界返回 `nil`）：

  ```lua
  local row = Data:GetRowByIndex("data1", 1)
  for col, v in pairs(row or {}) do print(col, v) end
  ```

- 该方法的其他说明：
  按行序号取行。给定数据文件 filename 与行序号 row，返回该行数据；越界或 varMgr 不可用时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 按行序号取行
    local result = Data:GetRowByIndex("data1", 1)
    print(result)
```


## GetRows [​](#getrows)

`Data:GetRows(filename)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - filename: [**`string`**](../enums.md#lua_type) 文件名

- 返回值及类型：
  - result: [**`table/nil`**](../enums.md#lua_type) 该数据文件的全部行；读取失败返回 nil

- 返回表字段：

  返回该数据文件的全部行（失败返回 `nil`）：

  ```lua
  local rows = Data:GetRows("data1")
  ```

- 该方法的其他说明：
  获取全部行。读取数据文件 filename 的全部行（二维结构）；读取失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取全部行
    local result = Data:GetRows("data1")
    print(result)
```


## GetValue [​](#getvalue)

`Data:GetValue(varId, playerId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 变量ID
  - playerId: [**`number`**](../enums.md#lua_type) 玩家ID(全局变量传nil)

- 返回值及类型：
  - value: [**`any`**](../enums.md#lua_type) 变量值；失败或无值返回nil

- 该方法的其他说明：
  获取指定变量的值（支持全局变量或玩家变量）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local value = Data:GetValue(varId)

local valuePlayer = Data:GetValue(playerVarId, Player:GetHostUin())
```


## SetValue [​](#setvalue)

`Data:SetValue(varId, playerId, value)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 变量ID
  - playerId: [**`number`**](../enums.md#lua_type) 玩家ID(全局变量传nil)
  - value: [**`any`**](../enums.md#lua_type) 设置的值

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置指定变量的值（支持全局变量或玩家变量）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Data:SetValue(varId, nil, 100)

if result then

    print("设置数据成功")

else

    print("设置数据失败")

end
```


## GetVarID [​](#getvarid)

`Data:GetVarID(varname)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - varname: [**`string`**](../enums.md#lua_type) 变量名

- 返回值及类型：
  - result: [**`number/nil`**](../enums.md#lua_type) 变量名对应的变量ID；找不到或 varMgr 不可用时返回 nil

- 该方法的其他说明：
  获取变量ID。按变量名 varname 查询变量ID；varMgr 不可用或变量不存在时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取变量ID
    local result = Data:GetVarID("myVar")
    print(result)
```


## DoPackBluePrint [​](#dopackblueprint)

`Data:DoPackBluePrint(varId, playerId, x, y, z, x2, y2, z2, worldId)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_InternalApi"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - varId: [**`number`**](../enums.md#lua_type) 变量ID
  - playerId: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量
  - x2: [**`number`**](../enums.md#lua_type) 坐标分量
  - y2: [**`number`**](../enums.md#lua_type) 坐标分量
  - z2: [**`number`**](../enums.md#lua_type) 坐标分量
  - worldId: [**`number`**](../enums.md#lua_type) 星球/世界id(默认当前主机所在星球)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回背包蓝图（类型：boolean）

- 该方法的其他说明：
  执行背包蓝图。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 执行背包蓝图
    local result = Data:DoPackBluePrint("var1", Player:GetHostUin(), 0, 0, 0, 10, 10, 10, 0)
    print(result)
```


## SavePlayerData [​](#saveplayerdata)

`Data:SavePlayerData(uin, filename, tabval)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - filename: [**`string`**](../enums.md#lua_type) 文件名
  - tabval: [**`table`**](../enums.md#lua_type) 表/数据

- 参数结构说明：

  **`tabval`**

  `tabval` 为要保存的键值表（键必须是字符串或数字，值支持嵌套表）：

  ```lua
  Data:SavePlayerData(Player:GetHostUin(), "playerData", {
      level = 1,
      score = 100,
      bag = { 11203, 11204 },
  })
  ```

- 返回值及类型：
  - result: [**`any`**](../enums.md#lua_type) 存档写入结果（由底层 SaveDataMgr 返回）；uin/filename/tabval 缺一时返回 nil

- 该方法的其他说明：
  保存玩家数据。将 tabval 写入指定玩家（uin）的存档文件 filename；uin/filename/tabval 缺一时不执行并返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

local ok = Data:SavePlayerData(playerid, "playerData", {
    level = 1,
    score = 100,
})

print("保存结果:", ok)

local data = Data:ReadPlayerData(playerid, "playerData")
print("读取等级:", data and data.level)
```


## SavePlayerDataToMap [​](#saveplayerdatatomap)

`Data:SavePlayerDataToMap(uin, filename, tabval)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - filename: [**`string`**](../enums.md#lua_type) 文件名
  - tabval: [**`table`**](../enums.md#lua_type) 表/数据

- 返回值及类型：
  - result: [**`any`**](../enums.md#lua_type) 存档写入结果（由底层 SaveDataMgr 返回）；uin/filename/tabval 缺一时返回 nil

- 该方法的其他说明：
  保存玩家数据为KV表。以 KV 表（Map）形式将 tabval 写入指定玩家（uin）的存档文件 filename；uin/filename/tabval 缺一时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 保存玩家数据为KV表
    local result = Data:SavePlayerDataToMap(Player:GetHostUin(), "mapData", { level = 1, score = 100 })
    print(result)
```


## IncreasesValue [​](#increasesvalue)

`Data:IncreasesValue(varId, playerId, value)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 变量ID
  - playerId: [**`number`**](../enums.md#lua_type) 玩家ID(全局变量传nil)
  - value: [**`number`**](../enums.md#lua_type) 增加的量

- 返回值及类型：
  - num: [**`number`**](../enums.md#lua_type) 增加后的值；参数错误返回nil

- 该方法的其他说明：
  对数值变量增加指定增量  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = Data:IncreasesValue(varId, nil, 1)
```
