# Map KV表接口

> **realG 环境调用方式**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。
> 在 realG 中，请把调用前缀 `Data.Map:` 替换为 `ServiceEnv.Data.Map:`（推荐，带框架包装与限频/日志）；也可用未包装的 `Service.Data.Map:`。
> 方法签名末尾的参数列表、返回值、说明与示例均保持官方 UGC 环境写法，参数语义不变。

---


> 本页方法**签名以 3.0 引擎源码 `services/Map.lua` 为准**；**说明优先采用官方 Wiki**，官方未收录的接口由源码推断生成。
> **调用前缀**：`Data.Map` （即源码中的 `local Map = {}` 类）。
> 说明来源约定：标注「（来源：官方 Wiki）」的为官方文档原文；标注「由源码推断」的为基于引擎源码的推断，请以游戏内实际表现为准。

> ⚠️ 该接口通过 `Data` 服务访问，例如 `Data.Map:方法(...)`。Map 为 KV 表（键值对存储，可用于排行榜等）。

本类共提取 **26** 个公开方法（其中 **16** 个有官方 Wiki 说明）。

> API 可用性（DevApiCfg）：可调用 **16** ｜ 🔒 仅 services **10** ｜ 🚫 未登记 **0**。
> 调用限制（DevApiCfg）：🔐 白名单 **0** ｜ ⏱ 限频 **0** ｜ 🔁 同步参数/重发 **0**（逐条写在每个接口的「调用限制」里）。
> 标记说明：**无标记** = 登记于 `devServices`，组件脚本可直接调用；🔒 = 仅在 `services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）；🚫 = `services` / `devServices` 均未登记；🔐 = 带 `[DevApiRType.WhiteList]` 白名单限制（需命中白名单才可调用）；⏱ = 带 `TimeLimit` / `Uin_TimeLimit` 限频。标记可叠加，如 `🔒🔐`、`🔐⏱`。
## 方法列表

| 方法 | 简介 |
| --- | --- |
| [GetAllValue](#getallvalue) 🔒 | 💡 获取全部数值 |
| [GetIndexValueAndBlock](#getindexvalueandblock) | 📘 同步路径按排名索引取排行榜项 |
| [GetIndexValueAndCallback](#getindexvalueandcallback) | 📘 异步按排名索引取排行榜项（升序/降序） |
| [GetMapValue](#getmapvalue) 🔒 | 💡 获取KV表数值 |
| [SetMapValue](#setmapvalue) 🔒 | 💡 设置KV表数值 |
| [GetNumValuesAndCallback](#getnumvaluesandcallback) | 📘 异步取排行榜前N条 |
| [GetRangeIndexsAndCallback](#getrangeindexsandcallback) | 📘 异步按名次区间拉取排行榜数据 |
| [GetRangeValuesAndCallback](#getrangevaluesandcallback) | 📘 异步按分数区间分页拉取排行榜数据 |
| [SetRankValueAndBlock](#setrankvalueandblock) | 📘 同步路径写入排行榜分数与扩展字段 |
| [GetShowRunData](#getshowrundata) 🔒 | 💡 获取数据 |
| [GetUserDataValue](#getuserdatavalue) 🔒 | 💡 获取玩家数据数值 |
| [SetUserDataValue](#setuserdatavalue) 🔒 | 💡 设置玩家数据数值 |
| [GetUserDataValueInMap](#getuserdatavalueinmap) 🔒 | 💡 在KV表中获取玩家数据数值 |
| [SetUserDataValueInMap](#setuserdatavalueinmap) 🔒 | 💡 在KV表中设置玩家数据数值 |
| [GetValueAndBlock](#getvalueandblock) | 📘 同步路径读取某键 |
| [SetValueAndBlock](#setvalueandblock) | 📘 同步路径设置KV |
| [GetValueAndCallBack](#getvalueandcallback) | 📘 异步读取某键的值并在回调中返回 |
| [SetValueAndCallBack](#setvalueandcallback) | 📘 异步设置KV并在完成后回调（键经校验；失败会走保护回调） |
| [CreateTmpMap](#createtmpmap) 🔒 | 💡 创建临时KV表 |
| [ClearData](#cleardata) | 📘 清空整张KV表或排行榜数据 |
| [RemoveMapValue](#removemapvalue) 🔒 | 💡 移除KV表数值 |
| [RemoveValueAndBlock](#removevalueandblock) | 📘 同步路径删除指定键 |
| [RemoveValueAndCallBack](#removevalueandcallback) | 📘 异步删除指定键并在完成后回调 |
| [UpdateValueAndCallback](#updatevalueandcallback) | 📘 异步触发KV值更新逻辑（全局云KV可用；由底层在回调中带回新值） |
| [IncreasesRankValueAndBlock](#increasesrankvalueandblock) | 📘 同步路径对排行榜分数做增量累加 |
| [IncreasesRankValueAndCallback](#increasesrankvalueandcallback) | 📘 异步对排行榜分数做增量累加 |

## 详细接口

## GetAllValue [​](#getallvalue)

`Data.Map:GetAllValue(varId, playerId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - varId: [**`number`**](../enums.md#lua_type) 变量ID
  - playerId: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`table/nil`**](../enums.md#lua_type) 该 KV 表的全部键值对；无对应表时返回 nil

- 返回表字段：

  返回该 KV 表的全部键值对（无表返回 `nil`）：

  ```lua
  local all = Data.Map:GetAllValue("mapVar", Player:GetHostUin())
  for k, v in pairs(all or {}) do print(k, v) end
  ```

- 该方法的其他说明：
  获取全部数值。由 varId/playerId 定位 KV 表并读取其全部键值对；无对应表时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取全部数值
    local result = Data.Map:GetAllValue("mapVar", Player:GetHostUin())
    print(result)
```


## GetIndexValueAndBlock [​](#getindexvalueandblock)

`Data.Map:GetIndexValueAndBlock(call_back, varId, playerId, index, ascending)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：阻塞

- 参数及类型：
  - call_back: [**`function`**](../enums.md#lua_type) 内部结果回调
  - varId: [**`string / userdata`**](../enums.md#lua_type) 排行榜变量或临时Map
  - playerId: [**`number`**](../enums.md#lua_type) 玩家Uin
  - index: [**`number`**](../enums.md#lua_type) 名次索引
  - ascending: [**`boolean`**](../enums.md#lua_type) 是否升序

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否已投递处理

- 该方法的其他说明：
  同步路径按排名索引取排行榜项  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
--获取升序排列的第一个数据

local code1 , curkey1 , curvalue1,index,ascending,extendinfo = Data.Map:GetIndexValueAndBlock(GlobalRank, nil, 1,true)

Chat:SendChat(table.concat({"GetIndexValueAndBlock code = ",tostring(code1), "key = ",tostring(curkey1), "value = ",tostring(curvalue1), "index =", tostring(index), "ascending =", tostring(ascending), "extendinfo =", json.encode(extendinfo) or tostring(extendinfo)}, " "))

print("code", code1 , "key", curkey1, "value", curvalue1, "index", index, "ascending", ascending, "extendinfo", extendinfo)

if code1 == ErrorCode.OK then

    print("获取成功")

else

    --获取失败 参数向前移动

    print("获取失败")

end
```


## GetIndexValueAndCallback [​](#getindexvalueandcallback)

`Data.Map:GetIndexValueAndCallback(varId, playerId, index, ascending, callback)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string / userdata`**](../enums.md#lua_type) 排行榜变量或临时Map
  - playerId: [**`number`**](../enums.md#lua_type) 玩家Uin
  - index: [**`number`**](../enums.md#lua_type) 名次索引
  - ascending: [**`boolean`**](../enums.md#lua_type) 是否升序
  - callback: [**`function`**](../enums.md#lua_type) 完成回调

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功发起调用

- 该方法的其他说明：
  异步按排名索引取排行榜项（升序/降序）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local function GlobalRankCallback(code,key,value,index,ascending,extendinfo)

    Chat:SendChat(table.concat({"GetIndexValueAndCallback code = ",tostring(code), "key = ",tostring(key), "value = ",tostring(value), "index =", tostring(index), "ascending =", tostring(ascending), "extendinfo =", json.encode(extendinfo) or tostring(extendinfo)}, " "))

    print("code", code , "key", key, "value", value, "index", index, "ascending", ascending, "extendinfo", extendinfo)

    if code == ErrorCode.OK then

        print("获取成功")

    else

        --获取失败 参数向前移动

        print("获取失败")

    end

end

--获取降序排列的第一个数据

local result =  Data.Map:GetIndexValueAndCallback(GlobalRank, nil, 1,false, GlobalRankCallback)

if result then

    print("调用成功")

end
```


## GetMapValue [​](#getmapvalue)

`Data.Map:GetMapValue(varId, playerId, key)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - varId: [**`number`**](../enums.md#lua_type) 变量ID
  - playerId: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - key: [**`string/number`**](../enums.md#lua_type) 键（数字会转为字符串）

- 返回值及类型：
  - result: [**`any`**](../enums.md#lua_type) 指定键对应的值；无表或键不存在时返回 nil

- 该方法的其他说明：
  获取KV表数值。由 varId/playerId 定位 KV 表，读取其中 key 对应的值；无表或键不存在时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取KV表数值
    local result = Data.Map:GetMapValue("mapVar", Player:GetHostUin(), "key1")
    print(result)
```


## SetMapValue [​](#setmapvalue)

`Data.Map:SetMapValue(varId, playerId, key, value)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - varId: [**`number`**](../enums.md#lua_type) 变量ID
  - playerId: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - key: [**`string/number`**](../enums.md#lua_type) 键（数字会转为字符串）
  - value: [**`any`**](../enums.md#lua_type) 要写入的值

- 返回值及类型：
  - result: [**`boolean/nil`**](../enums.md#lua_type) 底层写入结果；无对应表时返回 nil

- 该方法的其他说明：
  设置KV表数值。由 varId/playerId 定位 KV 表，将 key 写入为 value；返回底层写入结果，无表时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

Data.Map:SetMapValue("mapVar", playerid, "hp", 100)
Data.Map:SetMapValue("mapVar", playerid, "mp", 50)

local value = Data.Map:GetMapValue("mapVar", playerid, "hp")
print("hp =", value)

local all = Data.Map:GetAllValue("mapVar", playerid)

if all then
    for k, v in pairs(all) do
        print(k, v)
    end
end
```


## GetNumValuesAndCallback [​](#getnumvaluesandcallback)

`Data.Map:GetNumValuesAndCallback(varId, playerId, num, ascending, callback)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string / userdata`**](../enums.md#lua_type) 排行榜变量或临时Map
  - playerId: [**`number`**](../enums.md#lua_type) 玩家Uin
  - num: [**`number`**](../enums.md#lua_type) 条数
  - ascending: [**`boolean`**](../enums.md#lua_type) 是否升序
  - callback: [**`function`**](../enums.md#lua_type) 完成回调

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功发起调用

- 该方法的其他说明：
  异步取排行榜前N条  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local function GlobalRankCallback(code,num,ascending,datas)

    Chat:SendChat(table.concat({"GetNumValuesAndCallback code = ",tostring(code), "num =", tostring(num), "ascending =", tostring(ascending), "datas =", json.encode(datas) or tostring(datas)}, " "))

    print("code", code , "num", num, "ascending", ascending, datas)

    if code == ErrorCode.OK then

        for i = 1, #datas do

            print("key", datas[i].k, "value", datas[i].v , "extendinfo", datas[i].info and json.encode(datas[i].info) or "" )

        end

        print("获取成功")

    else

        print("获取失败")

    end

end

--获取降序排列的前20个数据

local result = Data.Map:GetNumValuesAndCallback(GlobalRank, nil,20,false,GlobalRankCallback)
```


## GetRangeIndexsAndCallback [​](#getrangeindexsandcallback)

`Data.Map:GetRangeIndexsAndCallback(varId, playerId, min, max, ascending, callback)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string / userdata`**](../enums.md#lua_type) 排行榜变量或临时Map
  - playerId: [**`number`**](../enums.md#lua_type) 玩家Uin
  - min: [**`number`**](../enums.md#lua_type) 最前名次
  - max: [**`number`**](../enums.md#lua_type) 最后名次
  - ascending: [**`boolean`**](../enums.md#lua_type) 是否升序
  - callback: [**`function`**](../enums.md#lua_type) 完成回调

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功发起调用

- 该方法的其他说明：
  异步按名次区间拉取排行榜数据  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local function GlobalRankCallback(code,min,max,ascending,datas)

    Chat:SendChat(table.concat({"GetRangeIndexsAndCallback code = ",tostring(code), "min =", tostring(min), "max =", tostring(max), "ascending =", tostring(ascending), "datas =", json.encode(datas) or tostring(datas)}, " "))

    print("code", code , "min", min, "max", max, "ascending", ascending, datas)

    if code == ErrorCode.OK then

        for i = 1, #datas do

            print("key", datas[i].k, "value", datas[i].v , "extendinfo", datas[i].info and json.encode(datas[i].info) or "" )

        end

        print("获取成功")

    else

        print("获取失败")

    end

end

--获取排行榜中降序排名为1-3名之间的数据，每次最大返回50条

local result = Data.Map:GetRangeIndexsAndCallback(GlobalRank, nil,1,3,true,GlobalRankCallback)
```


## GetRangeValuesAndCallback [​](#getrangevaluesandcallback)

`Data.Map:GetRangeValuesAndCallback(varId, playerId, min, max, ascending, pagesize, callback)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string / userdata`**](../enums.md#lua_type) 排行榜变量或临时Map
  - playerId: [**`number`**](../enums.md#lua_type) 玩家Uin
  - min: [**`number`**](../enums.md#lua_type) 最小分数
  - max: [**`number`**](../enums.md#lua_type) 最大分数
  - ascending: [**`boolean`**](../enums.md#lua_type) 是否升序
  - pagesize: [**`number`**](../enums.md#lua_type) 单页条数
  - callback: [**`function`**](../enums.md#lua_type) 完成回调

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功发起调用

- 该方法的其他说明：
  异步按分数区间分页拉取排行榜数据  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local function GlobalRankCallback(code,min,max,ascending,datas)

    Chat:SendChat(table.concat({"GetRangeValuesAndCallback code = ",tostring(code), "min =", tostring(min), "max =", tostring(max), "ascending =", tostring(ascending), "datas =", json.encode(datas) or tostring(datas)}, " "))

    print("code", code , "min", min, "max", max, "ascending", ascending, datas)

    if code == ErrorCode.OK then

        for i = 1, #datas do

            print("key", datas[i].k, "value", datas[i].v , "extendinfo", datas[i].info and json.encode(datas[i].info) or "" )

        end

        print("获取成功")

    else

        print("获取失败")

    end

end

--获取排行榜中降序排列值为1-1000名之间的数据，每次最大返回50条

local result = Data.Map:GetRangeValuesAndCallback(GlobalRank, nil,1,1000,true,50,GlobalRankCallback)
```


## SetRankValueAndBlock [​](#setrankvalueandblock)

`Data.Map:SetRankValueAndBlock(call_back, varId, playerId, key, value, extendvalue)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：阻塞

- 参数及类型：
  - call_back: [**`function`**](../enums.md#lua_type) 内部结果回调
  - varId: [**`string / userdata`**](../enums.md#lua_type) 排行榜变量或临时Map
  - playerId: [**`number`**](../enums.md#lua_type) 玩家Uin
  - key: [**`string / number`**](../enums.md#lua_type) 键
  - value: [**`number`**](../enums.md#lua_type) 分数
  - extendvalue: [**`string / number / boolean / nil`**](../enums.md#lua_type) 扩展信息（仅更新不删，删请用Remove接口）

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否已投递处理

- 该方法的其他说明：
  同步路径写入排行榜分数与扩展字段  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local uin = Player:GetHostUin()

local extendinfo = {

    uin = uin,

    name = Actor:GetNickName(uin),

    icon = CustomUI:GetRoleIcon(uin),

}

-- extendinfo 如果不需要更新内容，可以传nil ， 如果需要更新内容，则传入完整的信息

extendinfo = json.encode(extendinfo) -- 自定义table需要自己序列化结构

local code,key,curvalue = Data.Map:SetRankValueAndBlock(GlobalRank, nil, "GlobalRank_Key3", 200, extendinfo)

Chat:SendChat(table.concat({"SetRankValueAndBlock code = ",tostring(code), "key = ",tostring(key), "curvalue = ",json.encode(curvalue) or tostring(curvalue)}, " "))

print("code", code, "key", key, "curvalue", curvalue)

if code == ErrorCode.OK then

    print("调用成功")

end
```


## GetShowRunData [​](#getshowrundata)

`Data.Map:GetShowRunData(varId, playerId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - varId: [**`number`**](../enums.md#lua_type) 变量ID
  - playerId: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`table`**](../enums.md#lua_type) 「键=值」字符串数组（table 值经编码），最多 100 条；varId 无效时返回空表

- 返回表字段：

  返回「键=值」字符串数组（table 值会被编码），最多 100 条：

  ```lua
  local list = Data.Map:GetShowRunData("mapVar", Player:GetHostUin())
  for _, line in ipairs(list or {}) do print(line) end
  ```

- 该方法的其他说明：
  获取数据。读取 KV 表全部值并整理为「键=值」字符串数组（table 值经 EncodeData 编码），最多 100 条；varId 无效时返回空表。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取数据
    local result = Data.Map:GetShowRunData("var1", Player:GetHostUin())
    print(result)
```

**说明**

读取 KV 表全部值并整理为字符串数组，供调试 / 展示使用：每项形如 `"键=值"`，`table` 类型的值先经 `EncodeData(false, 3, v)` 编码，**最多取 100 条**。

```lua
local lines = Data.Map:GetShowRunData(varId, nil)
for _, line in ipairs(lines) do print(line) end
```

> ⚠️ 未登记于 DevApiCfg；`varId` 无效时返回空表（而非 nil）。


## GetUserDataValue [​](#getuserdatavalue)

`Data.Map:GetUserDataValue(key)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - key: [**`string/number`**](../enums.md#lua_type) 键（数字会转为字符串）

- 返回值及类型：
  - result: [**`any`**](../enums.md#lua_type) 该键对应的玩家数据值；无表或键不存在时返回 nil

- 该方法的其他说明：
  获取玩家数据数值。读取非副本全局 KV（GetGlobalKV(false)）中 key 对应的值；无表或键不存在时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取玩家数据数值
    local result = Data.Map:GetUserDataValue("key1")
    print(result)
```

**说明**

读写「玩家数据」全局 KV。`GetUserDataValue` / `SetUserDataValue` 使用 **非副本** 全局 KV（`GetGlobalKV(false)`）；`GetUserDataValueInMap` / `SetUserDataValueInMap` 使用 **副本** 全局 KV（`GetGlobalKV(true)`）。

```lua
local v = Data.Map:GetUserDataValue("key")
Data.Map:SetUserDataValue("key", 100)
```

> ⚠️ 未登记于 DevApiCfg；`varMgr` 不可用或键不存在时返回 `nil`。


## SetUserDataValue [​](#setuserdatavalue)

`Data.Map:SetUserDataValue(key, value)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - key: [**`string/number`**](../enums.md#lua_type) 键（数字会转为字符串）
  - value: [**`any`**](../enums.md#lua_type) 要写入的值

- 返回值及类型：
  - result: [**`boolean/nil`**](../enums.md#lua_type) 底层写入结果；无表时返回 nil

- 该方法的其他说明：
  设置玩家数据数值。将 key=value 写入非副本全局 KV（GetGlobalKV(false)）；返回底层写入结果，无表时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置玩家数据数值
    local result = Data.Map:SetUserDataValue("key1", "value1")
    print(result)
```


## GetUserDataValueInMap [​](#getuserdatavalueinmap)

`Data.Map:GetUserDataValueInMap(key)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - key: [**`string/number`**](../enums.md#lua_type) 键（数字会转为字符串）

- 返回值及类型：
  - result: [**`any`**](../enums.md#lua_type) 该键对应的玩家数据值（副本 KV）；无表或键不存在时返回 nil

- 该方法的其他说明：
  在KV表中获取玩家数据数值。读取副本全局 KV（GetGlobalKV(true)）中 key 对应的值；无表或键不存在时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 在KV表中获取玩家数据数值
    local result = Data.Map:GetUserDataValueInMap("key1")
    print(result)
```


## SetUserDataValueInMap [​](#setuserdatavalueinmap)

`Data.Map:SetUserDataValueInMap(key, value)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - key: [**`string/number`**](../enums.md#lua_type) 键（数字会转为字符串）
  - value: [**`any`**](../enums.md#lua_type) 要写入的值

- 返回值及类型：
  - result: [**`boolean/nil`**](../enums.md#lua_type) 底层写入结果；无表时返回 nil

- 该方法的其他说明：
  在KV表中设置玩家数据数值。将 key=value 写入副本全局 KV（GetGlobalKV(true)）；返回底层写入结果，无表时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 在KV表中设置玩家数据数值
    local result = Data.Map:SetUserDataValueInMap("key1", "value1")
    print(result)
```


## GetValueAndBlock [​](#getvalueandblock)

`Data.Map:GetValueAndBlock(call_back, varId, playerId, key)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：阻塞

- 参数及类型：
  - call_back: [**`function`**](../enums.md#lua_type) 内部结果回调
  - varId: [**`string / userdata`**](../enums.md#lua_type) 变量表或临时Map
  - playerId: [**`number`**](../enums.md#lua_type) 玩家Uin
  - key: [**`string / number`**](../enums.md#lua_type) 键

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否已投递处理

- 该方法的其他说明：
  同步路径读取某键  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local code1 , curkey1 , curvalue1 = Data.Map:GetValueAndBlock(GlobalKV, nil, "GlobalKV_Key2")

print("code", code1 , "key", curkey1, "value", curvalue1)

Chat:SendChat(table.concat({"GetValueAndBlock code = ",tostring(code1), "key = ",tostring(curkey1), "value = ",tostring(curvalue1)}, " "))

curvalue1 = json.decode(curvalue1) or curvalue1

if code1 == ErrorCode.OK then  

    print("获取成功")

elseif code1 == ErrorCode.KV_OP_NO_VAL then

    print("数据不存在")

else

    print("获取失败")

end

local code2 , curkey2 , curvalue2,index,ascending,extendinfo = Data.Map:GetValueAndBlock(GlobalRank, nil, "GlobalRank_Key2")   

Chat:SendChat(table.concat({"GetValueAndBlock code = ",tostring(code2), "key = ",tostring(curkey2), "value = ",tostring(curvalue2), "index =", tostring(index), "ascending =", tostring(ascending), "extendinfo =", tostring(extendinfo) or "" }, " "))

curvalue2 = json.decode(curvalue2) or curvalue2

extendinfo = json.decode(extendinfo) or extendinfo

-- 获取排行榜数据 不一定有value之后的参数 注意判断

if code2 == ErrorCode.OK then  

    print("code", code2 , "key", curkey2, "value", curvalue2, "index", index, "ascending", ascending, "extendinfo", extendinfo)

elseif code2 == ErrorCode.KV_OP_NO_VAL then

    print("数据不存在")

else

    print("获取失败")

end

local code3 , curkey3 , curvalue3 = Data.Map:GetValueAndBlock(UserKV, uin, "UserKV_Key2")

Chat:SendChat(table.concat({"GetValueAndBlock code = ",tostring(code3), "key = ",tostring(curkey3), "value = ",tostring(curvalue3)}, " "))

curvalue3 = json.decode(curvalue3) or curvalue3

if code3 == ErrorCode.OK then  

    print("code", code3 , "key", curkey3, "value", curvalue3)

elseif code3 == ErrorCode.KV_OP_NO_VAL then

    print("数据不存在")

else

    print("获取失败")

end
```


## SetValueAndBlock [​](#setvalueandblock)

`Data.Map:SetValueAndBlock(call_back, varId, playerId, key, value)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：阻塞

- 参数及类型：
  - call_back: [**`function`**](../enums.md#lua_type) 内部结果回调
  - varId: [**`string / userdata`**](../enums.md#lua_type) 变量表或临时Map
  - playerId: [**`number`**](../enums.md#lua_type) 玩家Uin
  - key: [**`string / number`**](../enums.md#lua_type) 键
  - value: [**`string / number / boolean`**](../enums.md#lua_type) 值

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否已投递处理

- 该方法的其他说明：
  同步路径设置KV  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
--不支持自定义table需要自己序列化结构

local globalvalue = json.encode({score = 200, name = Actor:GetNickName(uin) })

local code1 , curkey1 , curvalue1 = Data.Map:SetValueAndBlock(GlobalKV, nil, "GlobalKV_Key2", globalvalue)

print("code ", code1, "key ", curkey1, "value ", curvalue1)

Chat:SendChat(table.concat({"SetValueAndBlock code = ",tostring(code1), "key = ",tostring(curkey1), "value = ",tostring(curvalue1)}, " "))

if code1 ==  ErrorCode.OK then

    print("设置成功")

end

local code2 , curkey2 , curvalue2 = Data.Map:SetValueAndBlock(GlobalRank, nil, "GlobalRank_Key2", 200)

print("code ", code2, "key ", curkey2, "value ", curvalue2)

Chat:SendChat(table.concat({"SetValueAndBlock code = ",tostring(code2), "key = ",tostring(curkey2), "value = ", tostring(curvalue2)}, " "))

if code2 == ErrorCode.OK then

    print("设置成功")

end

--不支持自定义table需要自己序列化结构

local uservalue = json.encode({score = 200, name = Actor:GetNickName(uin) })

local code3 , curkey3 , curvalue3 = Data.Map:SetValueAndBlock(UserKV, uin, "UserKV_Key2", uservalue)

print("code ", code3, "key ", curkey3, "value ", curvalue3)

Chat:SendChat(table.concat({"SetValueAndBlock code = ",tostring(code3), "key = ",tostring(curkey3), "value = ", tostring(curvalue3) }, " "))

if code3 == ErrorCode.OK then

    print("设置成功")

end
```


## GetValueAndCallBack [​](#getvalueandcallback)

`Data.Map:GetValueAndCallBack(varId, playerId, key, callback)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string / userdata`**](../enums.md#lua_type) 变量表或临时Map
  - playerId: [**`number`**](../enums.md#lua_type) 玩家Uin
  - key: [**`string / number`**](../enums.md#lua_type) 键
  - callback: [**`function`**](../enums.md#lua_type) 完成回调

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功发起调用

- 该方法的其他说明：
  异步读取某键的值并在回调中返回  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local function GlobalKVCallback(code,key,value)

    Chat:SendChat(table.concat({"GetValueAndCallBack code = ",tostring(code), "key = ",tostring(key), "value = ", tostring(value)}, " "))

    value = json.decode(value) or value

    print("code", code , "key", key, "value", value)

    if code == ErrorCode.OK then

        print("获取成功")

        v1 = value

    elseif code == ErrorCode.KV_OP_NO_VAL then

        print("数据不存在")

    else

        print("获取失败")

    end

end

local result = Data.Map:GetValueAndCallBack(GlobalKV, nil, "GlobalKV_Key1", GlobalKVCallback)

local function GlobalRankCallback(code,key,value,index,ascending,extendinfo)

    Chat:SendChat(table.concat({"GetValueAndCallBack code = ",tostring(code), "key = ",tostring(key), "value = ",tostring(value), "index", index, "ascending", tostring(ascending), "extendinfo",tostring(extendinfo) or "" }, " "))

    print("code", code , "key", key, "value", value, "index", index, "ascending", ascending, "extendinfo", extendinfo)

   -- 获取排行榜数据 不一定有value之后的参数 注意判断

    if code == ErrorCode.OK then

        print("获取成功")

        v2 = value

    elseif code == ErrorCode.KV_OP_NO_VAL then

        print("数据不存在")

    else

        print("获取失败")

    end

end

local result2 = Data.Map:GetValueAndCallBack(GlobalRank, nil, "GlobalRank_Key1", GlobalRankCallback)

local function UserKVCallback(code,key,value)

    Chat:SendChat(table.concat({"GetValueAndCallBack code = ",tostring(code), "key = ",tostring(key), "value = ",tostring(value)}, " "))

    value = json.decode(value) or value

    print("code", code , "key", key, "value", value)

    if code == ErrorCode.OK then

        print("获取成功")

        v3 = value

    elseif code == ErrorCode.KV_OP_NO_VAL then

        print("数据不存在")

    else

        print("获取失败")

    end

end

local result3 = Data.Map:GetValueAndCallBack(UserKV, uin, "UserKV_Key1", UserKVCallback)
```


## SetValueAndCallBack [​](#setvalueandcallback)

`Data.Map:SetValueAndCallBack(varId, playerId, key, value, callback)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 变量表或排行榜ID
  - playerId: [**`number`**](../enums.md#lua_type) 玩家Uin
  - key: [**`string / number`**](../enums.md#lua_type) 键（数字会转字符串）
  - value: [**`string / number / boolean`**](../enums.md#lua_type) 值
  - callback: [**`function`**](../enums.md#lua_type) 完成回调

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功发起调用

- 该方法的其他说明：
  异步设置KV并在完成后回调（键经校验；失败会走保护回调）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local code1 = nil 

local function GlobalKVCallback(code,key,value)

    Chat:SendChat(table.concat({"SetValueAndCallBack code = ",tostring(code), "key = ",tostring(key), "value = ",value or ""}, " "))

    if value and type(value) == "string" then --自定义table需要自己序列化结构 反序列化需要自己处理

        value = json.decode(value) or value

    end

    print("code", code , "key", key, "value", value)

    if code == ErrorCode.OK then

        print("设置成功")

    end

    code1 = code

end

--不支持自定义table需要自己序列化结构

local globalvalue = json.encode({score = 100, name = Actor:GetNickName(uin) or "noname" })

local result = Data.Map:SetValueAndCallBack(GlobalKV, nil, "GlobalKV_Key1", globalvalue, GlobalKVCallback)

print("result", result and "调用成功" or "调用失败")

local code2 = nil 

local function GlobalRankCallback(code,key,value)

    Chat:SendChat(table.concat({"SetValueAndCallBack code = ",tostring(code), "key = ",tostring(key), "value = ",tostring(value)}, " "))

    print("code", code , "key", key, "value", value)

    if code == ErrorCode.OK then

        print("设置成功")

    end

    code2 = code

end

local result2 = Data.Map:SetValueAndCallBack(GlobalRank, nil, "GlobalRank_Key1", 100, GlobalRankCallback) and result

print("result", result2 and "调用成功" or "调用失败")

local code3 = nil 

local function UserKVCallback(code,key,value)

    Chat:SendChat(table.concat({"SetValueAndCallBack code = ",tostring(code), "key = ",tostring(key), "value = ",tostring(value)}, " "))

    if value and type(value) == "string" then

        value = json.decode(value) or value

    end

    print("code", code , "key", key, "value", value)

    if code == ErrorCode.OK then

        print("设置成功")

    end

    code3 = code

end

--不支持自定义table需要自己序列化结构 反序列化需要自己处理

local uservalue = json.encode({score = 100, name = Actor:GetNickName(uin) or "noname" })

local result3 = Data.Map:SetValueAndCallBack(UserKV, uin, "UserKV_Key1", uservalue, UserKVCallback) and result

print("result", result3 and "调用成功" or "调用失败")

self:ThreadWait(0.2)
```


## CreateTmpMap [​](#createtmpmap)

`Data.Map:CreateTmpMap(varType, data)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - varType: [**`number`**](../enums.md#lua_type) 变量类型（VarType 枚举）；取值见[枚举参考 · `VarType`](../enums.md#cmpenv-vartype)（共 51 项，如 `VarType.Pos`）
  - data: [**`table`**](../enums.md#lua_type) 初始数据表（透传给引擎 VarMap 构造）

- 参数结构说明：

  **`data`**

  `data` 为初始键值对（`string` 键）：

  ```lua
  local map = Data.Map:CreateTmpMap(1, { hp = 100, mp = 50 })
  ```

- 返回值及类型：
  - result: [**`table`**](../enums.md#lua_type) 创建出的临时 KV 表对象

- 返回表字段：

  返回创建出的临时 KV 表对象（失败返回 `nil`）：

  ```lua
  local map = Data.Map:CreateTmpMap(1, { hp = 100 })
  ```

- 该方法的其他说明：
  创建临时KV表。按 varType 指定的变量类型（VarType 枚举）与初始 data 表创建一张临时 KV 表；返回创建出的临时 KV 表对象。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local map = Data.Map:CreateTmpMap(1, { hp = 100, mp = 50 })

if map then
    print("临时 KV 表创建成功")
end
```

**说明**

按 `varType`（`VarType` 枚举）与初始 `data` 表创建一张临时 KV 表（`Map`），可用于本地构造排行榜 / KV 结构。

```lua
local tmp = Data.Map:CreateTmpMap(0, {})
```

> ⚠️ 未登记于 DevApiCfg；`data` 直接透传给引擎 `VarMap` 构造，字段以引擎约定为准。


## ClearData [​](#cleardata)

`Data.Map:ClearData(varId, playerId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string / userdata`**](../enums.md#lua_type) 变量表或临时Map
  - playerId: [**`number`**](../enums.md#lua_type) 玩家Uin

- 返回值及类型：
  - ret: [**`boolean / nil`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  清空整张KV表或排行榜数据  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Data.Map:ClearData(GlobalKV, nil)

Chat:SendChat(table.concat({"ClearData result = ",tostring(result)}, " "))

if result then

    print("清理成功")

end

result = Data.Map:ClearData(GlobalRank, nil) and result

Chat:SendChat(table.concat({"ClearData result = ",tostring(result)}, " "))

if result then

    print("清理成功")

end

result = Data.Map:ClearData(UserKV, uin) and result

Chat:SendChat(table.concat({"ClearData result = ",tostring(result)}, " "))

if result then

    print("清理成功")

end
```


## RemoveMapValue [​](#removemapvalue)

`Data.Map:RemoveMapValue(varId, playerId, key)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - varId: [**`number`**](../enums.md#lua_type) 变量ID
  - playerId: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - key: [**`string/number`**](../enums.md#lua_type) 键（数字会转为字符串）

- 返回值及类型：
  - result: [**`boolean/nil`**](../enums.md#lua_type) 底层删除结果；无对应表时返回 nil

- 该方法的其他说明：
  移除KV表数值。由 varId/playerId 定位 KV 表，移除其中 key；返回底层删除结果，无表时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 移除KV表数值
    local result = Data.Map:RemoveMapValue("var1", Player:GetHostUin(), "key1")
    print(result)
```


## RemoveValueAndBlock [​](#removevalueandblock)

`Data.Map:RemoveValueAndBlock(call_back, varId, playerId, key)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：阻塞

- 参数及类型：
  - call_back: [**`function`**](../enums.md#lua_type) 内部结果回调
  - varId: [**`string / userdata`**](../enums.md#lua_type) 变量表或临时Map
  - playerId: [**`number`**](../enums.md#lua_type) 玩家Uin
  - key: [**`string / number`**](../enums.md#lua_type) 键

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否已投递处理

- 该方法的其他说明：
  同步路径删除指定键  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local code1 , curkey1  = Data.Map:RemoveValueAndBlock(GlobalKV, nil, "GlobalKV_Key2")

Chat:SendChat(table.concat({"RemoveValueAndBlock code = ",tostring(code1), "key = ",tostring(curkey1)}, " "))

print("code ", code1, "key ", curkey1)

if code1 == 0 then

    print("设置成功")

end

local code2 , curkey2 = Data.Map:RemoveValueAndBlock(GlobalRank, nil, "GlobalRank_Key2")    

Chat:SendChat(table.concat({"RemoveValueAndBlock code = ",tostring(code2), "key = ",tostring(curkey2)}, " "))

print("code ", code2, "key ", curkey2)

if code2 == 0 then

    print("设置成功")

end

local code3 , curkey3 = Data.Map:RemoveValueAndBlock(UserKV, uin, "UserKV_Key2")

Chat:SendChat(table.concat({"RemoveValueAndBlock code = ",tostring(code3), "key = ",tostring(curkey3)}, " "))

print("code ", code3, "key ", curkey3)

if code3 == 0 then

    print("设置成功")

end
```


## RemoveValueAndCallBack [​](#removevalueandcallback)

`Data.Map:RemoveValueAndCallBack(varId, playerId, key, callback)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string / userdata`**](../enums.md#lua_type) 变量表或临时Map
  - playerId: [**`number`**](../enums.md#lua_type) 玩家Uin
  - key: [**`string / number`**](../enums.md#lua_type) 键
  - callback: [**`function`**](../enums.md#lua_type) 完成回调

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功发起调用

- 该方法的其他说明：
  异步删除指定键并在完成后回调  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local code1 = nil 

local function GlobalKVCallback(code,key)

    Chat:SendChat(table.concat({"RemoveValueAndCallBack code = ",tostring(code), "key = ",tostring(key)}, " "))

    print("code", code , "key", key)

    if code == ErrorCode.OK then

        print("设置成功")

    end

    code1 = code

end

local result = Data.Map:RemoveValueAndCallBack(GlobalKV, nil, "GlobalKV_Key1", GlobalKVCallback)

if result then

    print("调用成功")

end

local code2 = nil 

local function GlobalRankCallback(code,key)

    Chat:SendChat(table.concat({"RemoveValueAndCallBack code = ",tostring(code), "key = ",tostring(key)}, " "))

    print("code", code , "key", key)

    if code == ErrorCode.OK then

        print("设置成功")

    end

    code2 = code

end

local result2 = Data.Map:RemoveValueAndCallBack(GlobalRank, nil, "GlobalRank_Key1", GlobalRankCallback)

local code3 = nil 

local function UserKVCallback(code,key)   

    Chat:SendChat(table.concat({"RemoveValueAndCallBack code = ",tostring(code), "key = ",tostring(key)}, " "))

    print("code", code , "key", key)

    if code == ErrorCode.OK then

        print("设置成功")

    end

    code3 = code

end

local result3 = Data.Map:RemoveValueAndCallBack(UserKV, uin, "UserKV_Key1", UserKVCallback)
```


## UpdateValueAndCallback [​](#updatevalueandcallback)

`Data.Map:UpdateValueAndCallback(varId, playerId, key, callback)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string`**](../enums.md#lua_type) 变量表ID
  - playerId: [**`number`**](../enums.md#lua_type) 玩家Uin
  - key: [**`string / number`**](../enums.md#lua_type) 键
  - callback: [**`function`**](../enums.md#lua_type) 完成回调

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功发起调用

- 该方法的其他说明：
  异步触发KV值更新逻辑（全局云KV可用；由底层在回调中带回新值）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local function GlobalKVCallback(code,key,value)

    Chat:SendChat(table.concat({"UpdateValueAndCallback code = ",tostring(code), "key = ",tostring(key), "value = ",tostring(value)}, " "))

    value = json.decode(value) or value

    print("code", code , "key", key, "value", value)

    if code == ErrorCode.KV_UPDATE_SET then  -- 需要返回更新设置的最终值

        value = value or {} 

        value.updatevalue = 999

        return json.encode(value) -- 需要返回更新设置的最终值 并且序列化结构

    elseif code == ErrorCode.KV_UPDATE_GET then

        print("获取到的当前最新的值:", value)

    elseif code == ErrorCode.OK then

        print("更新完成")

    else 

        print("更新失败")

    end

end

local result = Data.Map:UpdateValueAndCallback(GlobalKV, nil, "GlobalKV_Key2", GlobalKVCallback)

if result then

    print("调用成功")

else

    print("调用失败")

end
```


## IncreasesRankValueAndBlock [​](#increasesrankvalueandblock)

`Data.Map:IncreasesRankValueAndBlock(call_back, varId, playerId, key, value, extendvalue)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：阻塞

- 参数及类型：
  - call_back: [**`function`**](../enums.md#lua_type) 内部结果回调
  - varId: [**`string / userdata`**](../enums.md#lua_type) 排行榜变量或临时Map
  - playerId: [**`number`**](../enums.md#lua_type) 玩家Uin
  - key: [**`string / number`**](../enums.md#lua_type) 键
  - value: [**`number`**](../enums.md#lua_type) 增量
  - extendvalue: [**`string / number / boolean / nil`**](../enums.md#lua_type) 扩展信息

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否已投递处理

- 该方法的其他说明：
  同步路径对排行榜分数做增量累加  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local extendinfo = {

    uin = uin,

    name = Actor:GetNickName(uin),

    icon = CustomUI:GetRoleIcon(uin),

}

-- extendinfo 如果不需要更新内容，可以传nil ， 如果需要更新内容，则传入完整的信息

extendinfo = json.encode(extendinfo) -- 自定义table需要自己序列化结构

--全局排行榜 GlobalRank_Key1 的key 增加值 ，extendinfo可不传，传入则更新extendinfo

local code,key = Data.Map:IncreasesRankValueAndBlock(GlobalRank, nil, "GlobalRank_Key2", 2, extendinfo)

print("key", key)

Chat:SendChat(table.concat({"IncreasesRankValueAndBlock code = ",tostring(code), "key = ",tostring(key)}, " "))

if code == ErrorCode.OK then

    print("增加成功",key)

else

    print("增加失败",key) -- 找不到对应的key也会失败

end
```


## IncreasesRankValueAndCallback [​](#increasesrankvalueandcallback)

`Data.Map:IncreasesRankValueAndCallback(varId, playerId, key, value, extendvalue, call_back)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - varId: [**`string / userdata`**](../enums.md#lua_type) 排行榜变量或临时Map
  - playerId: [**`number`**](../enums.md#lua_type) 玩家Uin
  - key: [**`string / number`**](../enums.md#lua_type) 键
  - value: [**`number`**](../enums.md#lua_type) 增量
  - extendvalue: [**`string / number / boolean / nil`**](../enums.md#lua_type) 扩展信息
  - call_back: [**`function`**](../enums.md#lua_type) 完成回调

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否已投递处理

- 该方法的其他说明：
  异步对排行榜分数做增量累加  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = true

local function GlobalRankCallback(code,key)

    Chat:SendChat(table.concat({"IncreasesRankValueAndCallback code = ",tostring(code), "key = ",tostring(key)}, " "))

    print("code", code , "key", key)

    if code == ErrorCode.OK then

        print("增加成功")

    else

        print("增加失败")

    end

end

local extendinfo = {

    uin = uin,

    name = Actor:GetNickName(uin),

    icon = CustomUI:GetRoleIcon(uin),

}

-- extendinfo 如果不需要更新内容，可以传nil ， 如果需要更新内容，则传入完整的信息

extendinfo = json.encode(extendinfo) -- 自定义table需要自己序列化结构

--全局排行榜 GlobalRank_Key1 的key 增加值 ，extendinfo可不传，传入则更新extendinfo

result = Data.Map:IncreasesRankValueAndCallback(GlobalRank, nil, "GlobalRank_Key1", 2, extendinfo, GlobalRankCallback) and result

print("result", result and "调用成功" or "调用失败")
```
