# Listen 事件监听接口

> **realG 环境调用方式**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。
> 在 realG 中，请把调用前缀 `Listen:` 替换为 `ServiceEnv.Listen:`（推荐，带框架包装与限频/日志）；也可用未包装的 `Service.Listen:`。
> 方法签名末尾的参数列表、返回值、说明与示例均保持官方 UGC 环境写法，参数语义不变。

---


> 本页方法**签名以 3.0 引擎源码 `services/Listen.lua` 为准**；**说明优先采用官方 Wiki**，官方未收录的接口由源码推断生成。
> **调用前缀**：`Listen` （即源码中的 `local Listen = {}` 类）。
> 说明来源约定：标注「（来源：官方 Wiki）」的为官方文档原文；标注「由源码推断」的为基于引擎源码的推断，请以游戏内实际表现为准。

本类共提取 **9** 个公开方法（其中 **0** 个有官方 Wiki 说明）。

> API 可用性（DevApiCfg）：可调用 **1** ｜ 🔒 仅 services **8** ｜ 🚫 未登记 **0**。
> 调用限制（DevApiCfg）：🔐 白名单 **0** ｜ ⏱ 限频 **0** ｜ 🔁 同步参数/重发 **0**（逐条写在每个接口的「调用限制」里）。
> 标记说明：**无标记** = 登记于 `devServices`，组件脚本可直接调用；🔒 = 仅在 `services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）；🚫 = `services` / `devServices` 均未登记；🔐 = 带 `[DevApiRType.WhiteList]` 白名单限制（需命中白名单才可调用）；⏱ = 带 `TimeLimit` / `Uin_TimeLimit` 限频。标记可叠加，如 `🔒🔐`、`🔐⏱`。

## 方法列表

| 方法 | 简介 |
| --- | --- |
| [IsListen](#islisten) 🔒 | 💡 判断指定变量ID是否已被监听 |
| [GetVarRunDataForInnerUI](#getvarrundataforinnerui) 🔒 | 💡 获取变量运行数据（供内部界面使用） |
| [GetVarTabColID](#getvartabcolid) 🔒 | 💡 获取变量页签的列ID |
| [AddGraphicsListenParam](#addgraphicslistenparam) | 💡 添加图形参数监听 |
| [InsertVarLinsten](#insertvarlinsten) 🔒 | 💡 插入变量监听 |
| [RemoveVarLinsten](#removevarlinsten) 🔒 | 💡 移除变量监听 |
| [OnGraphicsParamParamChange](#ongraphicsparamparamchange) 🔒 | 💡 图形参数变化回调（内部） |
| [SnycGraphicsInfo2Client](#snycgraphicsinfo2client) 🔒 | 💡 同步图形信息到客户端 |
| [VarRunDataRecord](#varrundatarecord) 🔒 | 💡 运行变量数据记录（内部数据分发） |

## 详细接口

## IsListen [​](#islisten)

`Listen:IsListen(varid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - varid: [**`number`**](../enums.md#lua_type) 变量ID

- 返回值及类型：
  - result: [**`boolean/table`**](../enums.md#lua_type) 是否已在监听；已监听返回 true（列表型变量随后附带返回列ID列表 colids），未监听返回 nil

- 返回表字段：

  已监听返回 `true`（列表型变量随后附带返回列 ID 数组 `colids`），未监听返回 `nil`：

  ```lua
  local ok, colids = Listen:IsListen("var1")
  print(ok, colids and #colids)
  ```

- 该方法的其他说明：
  判断指定变量ID是否已被监听。已监听返回 true（列表型变量还会附带返回列ID列表 colids），未监听返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 判断指定变量ID是否已被监听
    local result = Listen:IsListen("var1")
    print(result)
```


## GetVarRunDataForInnerUI [​](#getvarrundataforinnerui)

`Listen:GetVarRunDataForInnerUI(varid, playerid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - varid: [**`number`**](../enums.md#lua_type) 变量ID
  - playerid: [**`number`**](../enums.md#lua_type) 玩家迷你号；0 表示公共（全局）数据

- 返回值及类型：
  - result: [**`table/nil`**](../enums.md#lua_type) 该变量最近一次记录的运行数据（列表型变量以列ID为键）；varid 未注册监听或无数据时返回 nil

- 返回表字段：

  返回该变量最近一次记录的运行数据（列表型变量以列 ID 为键；未注册或无数据返回 `nil`）：

  ```lua
  local data = Listen:GetVarRunDataForInnerUI("var1", Player:GetHostUin())
  for k, v in pairs(data or {}) do print(k, v) end
  ```

- 该方法的其他说明：
  获取变量运行数据（供内部界面使用）。返回该变量最近一次记录的运行数据；列表型变量（itype=2）会把以列为键的数据转换为以列ID为键返回。varid 未注册监听时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取变量运行数据（供内部界面使用）
    local result = Listen:GetVarRunDataForInnerUI("var1", 0)
    print(result)
```


## GetVarTabColID [​](#getvartabcolid)

`Listen:GetVarTabColID(varid, index)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - varid: [**`number`**](../enums.md#lua_type) 变量ID
  - index: [**`number`**](../enums.md#lua_type) 索引/列行号

- 返回值及类型：
  - result: [**`number/nil`**](../enums.md#lua_type) 该列对应的列ID（colID）；varid 未注册监听或列序号越界时返回 nil

- 该方法的其他说明：
  获取变量页签的列ID。按 varid 与列序号 index 取该列的 colID；varid 未注册监听或该列越界时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取变量页签的列ID
    local result = Listen:GetVarTabColID("var1", 1)
    print(result)
```


## AddGraphicsListenParam [​](#addgraphicslistenparam)

`Listen:AddGraphicsListenParam(objid, funcs, param)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - funcs: [**`table`**](../enums.md#lua_type) 关注的图形参数回调函数表（透传给 ScriptSupportListenMgr:addScriptListen）
  - param: [**`table`**](../enums.md#lua_type) 透传给脚本监听管理器的参数表

- 参数结构说明：

  **`funcs`**

  `funcs` 为需要监听的函数名数组，`param` 为附加参数表：

  ```lua
  Listen:AddGraphicsListenParam(Player:GetHostUin(), { "func1", "func2" }, { { 1, 2 } })
  ```

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否登记成功；objid 或 funcs 为空返回 false，否则返回 true

- 该方法的其他说明：
  添加图形参数监听。把 objid（单个对象ID或对象ID数组）注册到脚本监听管理器 `ScriptSupportListenMgr`，当对应图形的参数变化时回调内部的 `OnGraphicsParamParamChange`；funcs 为关注的图形函数名列表，param 为透传参数。objid 或 funcs 为空返回 false，成功返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 添加图形参数监听
    local result = Listen:AddGraphicsListenParam(Player:GetHostUin(), {}, {})
    print(result)
```


## InsertVarLinsten [​](#insertvarlinsten)

`Listen:InsertVarLinsten(varid, callback, colids, sync, filtertxtcolids)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - varid: [**`number`**](../enums.md#lua_type) 变量ID
  - callback: [**`function`**](../enums.md#lua_type) 变量运行数据变化回调，入参形如 (code, value/rundata, row, col)
  - colids: [**`table`**](../enums.md#lua_type) 列ID列表；传入即按「列表型变量」登记，不传则按「单值型变量」登记
  - sync: [**`boolean`**](../enums.md#lua_type) 该列是否参与同步（随包下发客户端）
  - filtertxtcolids: [**`table`**](../enums.md#lua_type) 需要经 DefMgr:filterString 做文本过滤的列ID列表

- 参数结构说明：

  **`colids`**

  `colids` 为只监听变更的列号数组（`nil` 表示整表监听），`filtertxtcolids` 为参与文本过滤的列：

  | 参数 | 类型 | 说明 |
  | --- | --- | --- |
  | `colids` | table/nil | 列号数组，如 `{ 1, 2 }`；`nil` = 全部列 |
  | `sync` | boolean | 是否把变更同步到客户端 |
  | `filtertxtcolids` | table/nil | 需要做敏感词过滤的文本列 |

  ```lua
  Listen:InsertVarLinsten("var1", function() print("changed") end, { 1 }, true, { 1 })
  ```

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否登记成功；varid 为空返回 false，否则返回 true

- 该方法的其他说明：
  插入变量监听。varid 为空返回 false。传 colids（列ID列表）时登记为列表型变量（filtertxtcolids 指定需文本过滤的列，sync 控制该列是否同步），不传则登记为单值型变量；callback 去重后并入回调列表，并把监听信息登记到 VarMgr。已暂存的同步消息会在登记后补发，成功返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local ok = Listen:InsertVarLinsten(
    "var1",
    function()
        print("变量 var1 发生变化")
    end,
    { 1 },     -- 只监听这些列的变更（nil = 全部）
    true,      -- sync 是否同步到客户端
    { 1 }      -- filtertxtcolids 参与文本过滤的列
)

print("注册监听:", ok, "是否已监听:", Listen:IsListen("var1"))
```

**参数说明**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `varid` | number | 变量ID |
| `callback` | function | 变量运行数据变化时的回调，入参形如 `(code, value/rundata, row, col)` |
| `colids` | table | 列ID列表；**传入即按「列表型变量」登记**，不传则按「单值型变量」登记 |
| `sync` | boolean | 该列是否参与同步（随包下发客户端） |
| `filtertxtcolids` | table | 需要经 `DefMgr:filterString` 做文本过滤的列ID列表 |

```lua
local ok = Listen:InsertVarLinsten(varid, function(code, data, row, col)
    print("var changed", code, row, col)
end, { 1, 2, 3 }, true, { 3 })
```

> ⚠️ 未登记于 DevApiCfg；`varid` 为空返回 false，登记成功返回 true。登记后会把先前暂存在 SyncMsgPool 中同变量的消息补发一遍。


## RemoveVarLinsten [​](#removevarlinsten)

`Listen:RemoveVarLinsten(varid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - varid: [**`number`**](../enums.md#lua_type) 变量ID

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否移除成功；该监听存在并清除成功返回 true，否则返回 false

- 该方法的其他说明：
  移除变量监听。清除该 varid 的全部监听登记（回调与列信息）；已存在并移除成功返回 true，否则返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 移除变量监听
    local result = Listen:RemoveVarLinsten("var1")
    print(result)
```


## OnGraphicsParamParamChange [​](#ongraphicsparamparamchange)

`Listen:OnGraphicsParamParamChange(objid, data)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - data: [**`table`**](../enums.md#lua_type) 表/数据结构

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) （无返回值）

- 该方法的其他说明：
  图形参数变化回调（内部）。data[1] 为字符串时调用 `Graphics:UpdateGraphicsTextById` 更新图形文本，为数字时调用 `Graphics:UpdateGraphicsProgressById` 更新图形进度。无返回值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 图形参数变化回调（内部）
    Listen:OnGraphicsParamParamChange(Player:GetHostUin(), { value = 1 })
```


## SnycGraphicsInfo2Client [​](#snycgraphicsinfo2client)

`Listen:SnycGraphicsInfo2Client()`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) （无返回值）

- 该方法的其他说明：
  同步图形信息到客户端。直接转发到 `Graphics:SnycGraphicsInfo2Client`。无返回值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 同步图形信息到客户端
    Listen:SnycGraphicsInfo2Client()
```


## VarRunDataRecord [​](#varrundatarecord)

`Listen:VarRunDataRecord(playerId, varid, code, value, index1, index2)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerId: [**`number`**](../enums.md#lua_type) 玩家迷你号；0 或省略表示公共（全局）数据
  - varid: [**`number`**](../enums.md#lua_type) 变量ID
  - code: [**`number`**](../enums.md#lua_type) 操作码：0=删除/清空、1=插入行、2=更新、3=全量同步
  - value: [**`table`**](../enums.md#lua_type) 数据内容；code=3 的列表型变量用 { info=列映射, data=二维数据 }，单值型变量用 { data=值 }
  - index1: [**`number`**](../enums.md#lua_type) 行序号（code=1 插入 / code=0 删除时使用）
  - index2: [**`number`**](../enums.md#lua_type) 列序号（code=2 更新单格时使用）

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) （无返回值）

- 该方法的其他说明：
  运行变量数据记录（内部数据分发）。varid 已注册监听时按 code 更新运行数据并回调监听函数：3=全量同步、2=更新、1=插入行、0=删除/清空；列表型变量对需过滤的列经 `DefMgr:filterString` 处理文本。若 varid 尚未注册监听，则把该条消息暂存 SyncMsgPool，待 `InsertVarLinsten` 后补发。无返回值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 运行变量数据记录（内部数据分发）
    Listen:VarRunDataRecord(0, "var1", 2, {data={}}, 1, 1)
```

**`code` 操作码含义**（读源码推断）

| code | 含义 |
| --- | --- |
| 0 | 删除：`index1` 为空时清空整表，否则删除该行 |
| 1 | 插入行（列表型变量） |
| 2 | 更新：`index1`/`index2` 同时给出时更新单格，否则整表更新 |
| 3 | 全量同步：列表型变量用 `value.info` 重建列映射、`value.data` 覆盖数据 |

```lua
Listen:VarRunDataRecord(0, varid, 2, value, 3, 2)
```

> ⚠️ 未登记于 DevApiCfg；仅在 `varid` 已由 `InsertVarLinsten` 登记时会即时更新并回调，否则该条消息被暂存等待补发。
