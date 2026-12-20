# CloudSever 云服务器接口

> **realG 环境调用方式**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。
> 在 realG 中，请把调用前缀 `CloudSever:` 替换为 `ServiceEnv.CloudSever:`（推荐，带框架包装与限频/日志）；也可用未包装的 `Service.CloudSever:`。
> 方法签名末尾的参数列表、返回值、说明与示例均保持官方 UGC 环境写法，参数语义不变。

---


> 本页方法**签名以 3.0 引擎源码 `services/CloudSever.lua` 为准**；**说明优先采用官方 Wiki**，官方未收录的接口由源码推断生成。
> **调用前缀**：`CloudSever` （即源码中的 `local CloudSever = {}` 类）。
> 说明来源约定：标注「（来源：官方 Wiki）」的为官方文档原文；标注「由源码推断」的为基于引擎源码的推断，请以游戏内实际表现为准。

本类共提取 **31** 个公开方法（其中 **0** 个有官方 Wiki 说明）。

> API 可用性（DevApiCfg）：可调用 **8** ｜ 🔒 仅 services **23** ｜ 🚫 未登记 **0**。
> 调用限制（DevApiCfg）：🔐 白名单 **5** ｜ ⏱ 限频 **5** ｜ 🔁 同步参数/重发 **0**（逐条写在每个接口的「调用限制」里）。
> 标记说明：**无标记** = 登记于 `devServices`，组件脚本可直接调用；🔒 = 仅在 `services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）；🚫 = `services` / `devServices` 均未登记；🔐 = 带 `[DevApiRType.WhiteList]` 白名单限制（需命中白名单才可调用）；⏱ = 带 `TimeLimit` / `Uin_TimeLimit` 限频。标记可叠加，如 `🔒🔐`、`🔐⏱`。

## 方法列表

| 方法 | 简介 |
| --- | --- |
| [GetAnyValueByIndex](#getanyvaluebyindex) 🔒 | 💡 按序号获取云端变量的任意值 |
| [GetAnyValueByKey](#getanyvaluebykey) 🔒 | 💡 按键获取云端变量的任意值 |
| [GetDataListByKey](#getdatalistbykey) | 💡 按键获取云端变量的数据列表（异步回调） |
| [SetDataListBykey](#setdatalistbykey) | 💡 按键设置云端变量数据列表的值 |
| [SetDataListValue](#setdatalistvalue) | 💡 设置云端变量中指定键的值 |
| [SetForbidJoin](#setforbidjoin) 🔒 | 💡 设置当前房间禁止加入的时长 |
| [GetOrderDataByKey](#getorderdatabykey) 🔒 | 💡 按键获取云端变量的顺序数据（异步回调） |
| [SetOrderDataBykey](#setorderdatabykey) 🔒 | 💡 按键设置云端变量顺序数据的值 |
| [GetOrderDataIndexArea](#getorderdataindexarea) 🔒 | 💡 获取顺序数据在某序号区段内的内容（异步回调） |
| [GetOrderDataIndexValue](#getorderdataindexvalue) 🔒 | 💡 按序号获取云端变量的顺序数据值（异步回调） |
| [GetOrderDataValueArea](#getorderdatavaluearea) 🔒 | 💡 在指定数值区间内获取顺序数据（异步回调） |
| [GetRoomCategory](#getroomcategory) 🔐 | 💡 获取当前房间的分类标签 |
| [SetRoomCategory](#setroomcategory) 🔐⏱ | 💡 设置当前房间的分类标签 |
| [GetRoomID](#getroomid) | 💡 获取当前房间ID |
| [CheckVarable](#checkvarable) 🔒 | 💡 校验并解析云端变量ID |
| [CloseCurRoom](#closecurroom) 🔒 | 💡 关闭当前房间 |
| [ClearDataList](#cleardatalist) 🔒 | 💡 清空云端变量的整份数据列表 |
| [RemoveDataListByKey](#removedatalistbykey) 🔒 | 💡 按键移除云端变量数据列表中的值 |
| [RemoveDataListValue](#removedatalistvalue) 🔒 | 💡 移除云端变量中指定键的值 |
| [ClearList](#clearlist) 🔒 | 💡 清空指定云端变量的列表数据 |
| [ClearOrderData](#clearorderdata) 🔒 | 💡 清除云端变量的顺序数据 |
| [RemoveOrderDataByKey](#removeorderdatabykey) 🔒 | 💡 按键移除云端变量顺序数据中的值 |
| [SendSeverMsg](#sendsevermsg) 🔒🔐⏱ | 💡 发送服务器（云端）消息 |
| [UpdateDataListByKey](#updatedatalistbykey) 🔒 | 💡 按键更新云端变量的数据列表（异步订阅回调） |
| [TransmitOtherRoom](#transmitotherroom) 🔒 | 💡 把指定玩家传送到「其它房间」 |
| [TransmitToCategoryRoom](#transmittocategoryroom) 🔐⏱ | 💡 把玩家传送到指定地图下某一分类的房间 |
| [TransmitToCurMapCategoryRoom](#transmittocurmapcategoryroom) 🔐⏱ | 💡 把玩家传送到当前地图下某一分类的房间 |
| [TransmitToMap](#transmittomap) 🔒⏱ | 💡 把玩家传送到指定地图 |
| [TransmitToRoom](#transmittoroom) 🔒 | 💡 把玩家传送到指定房间 |
| [AutomaticByKey](#automaticbykey) 🔒 | 💡 按键对云端变量执行自动处理逻辑 |
| [NotifyPlayerTransmitMsg](#notifyplayertransmitmsg) 🔒 | 💡 向指定玩家列表逐个发送传送提示消息 |

## 详细接口

## GetAnyValueByIndex [​](#getanyvaluebyindex)

`CloudSever:GetAnyValueByIndex(libvar, index, eventname, globaldata)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - libvar: [**`number`**](../enums.md#lua_type) 云端变量ID
  - index: [**`number`**](../enums.md#lua_type) 索引/列行号
  - eventname: [**`string`**](../enums.md#lua_type) 回调事件名（作为 callbackevent.name 传入）
  - globaldata: [**`table`**](../enums.md#lua_type) 回调事件的参数定义表（作为 callbackevent.params.def 传给触发回调）

- 返回值及类型：
  - result: [**`boolean/nil`**](../enums.md#lua_type) 是否成功发起异步取值；变量无效或调用失败返回 nil

- 该方法的其他说明：
  按序号获取云端变量的任意值。构造回调事件后调用 mgr:getValueByIndex(libvar, index, callbackevent, true)；成功返回 true，变量无效或调用失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 按序号获取云端变量的任意值
    local result = CloudSever:GetAnyValueByIndex(1, 1, "onCloudValue", {})
    print(result)
```


## GetAnyValueByKey [​](#getanyvaluebykey)

`CloudSever:GetAnyValueByKey(libvarid, key, eventname, globaldata)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - libvarid: [**`number`**](../enums.md#lua_type) 云端变量ID
  - key: [**`string`**](../enums.md#lua_type) 字符串内容
  - eventname: [**`string`**](../enums.md#lua_type) 回调事件名（作为 callbackevent.name 传入）
  - globaldata: [**`table`**](../enums.md#lua_type) 回调事件的参数定义表（作为 callbackevent.params.def 传给触发回调）

- 参数结构说明：

  **`globaldata`**

  `globaldata` 为取到值后回调事件时附带的 `def` 数据（原样透传）：

  ```lua
  CloudSever:GetAnyValueByKey(1, "key1", "OnCloudValue", { from = "rank" })
  ```

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否成功发起异步取值；变量无效或调用失败返回 false

- 该方法的其他说明：
  按键获取云端变量的任意值。构造回调事件（eventname 为回调事件名、globaldata 作为回调参数 def）后调用 mgr:getValueByKey；成功返回 true，变量无效或调用失败返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 按键获取云端变量的任意值
    local result = CloudSever:GetAnyValueByKey(1, "key1", "onCloudValue", {})
    print(result)
```


## GetDataListByKey [​](#getdatalistbykey)

`CloudSever:GetDataListByKey(libvarid, key, callback)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - libvarid: [**`number`**](../enums.md#lua_type) 云端变量ID
  - key: [**`string`**](../enums.md#lua_type) 字符串内容
  - callback: [**`function`**](../enums.md#lua_type) 回调函数

- 返回值及类型：
  - result: [**`boolean/number`**](../enums.md#lua_type) 是否成功发起异步取值；失败返回 false，Task:createTaskName 失败时返回其错误码

- 该方法的其他说明：
  按键获取云端变量的数据列表（异步回调）。经 Task:createTaskName 建任务、Task:regOnce 注册 callback 后调用 mgr:getValueByKey(libvarid, key, newTaskName, true)；成功返回 true，失败返回 false（建任务失败时直接返回其错误码）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 按键获取云端变量的数据列表（异步回调）
    local result = CloudSever:GetDataListByKey(1, "key1", function(result) print(result) end)
    print(result)
```


## SetDataListBykey [​](#setdatalistbykey)

`CloudSever:SetDataListBykey(libvarid, key, value)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - libvarid: [**`number`**](../enums.md#lua_type) 云端变量ID
  - key: [**`string`**](../enums.md#lua_type) 字符串内容
  - value: [**`any`**](../enums.md#lua_type) 值

- 返回值及类型：
  - result: [**`boolean/number`**](../enums.md#lua_type) 是否写入成功（等价 SetDataListValue）；变量无效返回 false

- 该方法的其他说明：
  按键设置云端变量数据列表的值。等价于 SetDataListValue(libvarid, key, value)。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 按键设置云端变量数据列表的值
    local result = CloudSever:SetDataListBykey(1, "key1", "示例数据")
    print(result)
```


## SetDataListValue [​](#setdatalistvalue)

`CloudSever:SetDataListValue(libvarid, key, value)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - libvarid: [**`number`**](../enums.md#lua_type) 云端变量ID
  - key: [**`string`**](../enums.md#lua_type) 字符串内容
  - value: [**`any`**](../enums.md#lua_type) 值

- 参数结构说明：

  **`value`**

  `value` 支持数字 / 字符串 / 表（表会被序列化存储），读取时按原类型还原：

  ```lua
  CloudSever:SetDataListValue(1, "key1", "示例数据")
  CloudSever:SetDataListValue(1, "key2", { level = 1 })
  ```

- 返回值及类型：
  - result: [**`boolean/number`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置云端变量中指定键的值。先经 CheckVarable 解析变量，成功则转调 mgr:setValueByKey(libvarid, key, value)；变量无效返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
-- libvarid 为云变量库中该变量的 ID
CloudSever:SetDataListValue(1, "key1", "示例数据")
CloudSever:SetDataListValue(1, "key2", 100)

local value = CloudSever:GetDataListValue(1, "key1")
print("读取:", value)
```


## SetForbidJoin [​](#setforbidjoin)

`CloudSever:SetForbidJoin(seconds)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - seconds: [**`number`**](../enums.md#lua_type) 禁止加入时长（缺省 0）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否设置成功；zmqMgr_ 不存在返回 false

- 该方法的其他说明：
  设置当前房间禁止加入的时长。seconds 为时长（缺省 0）；经 zmqMgr_:SetForbidJoin 执行，zmqMgr_ 不存在返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置当前房间禁止加入的时长
    local result = CloudSever:SetForbidJoin(0)
    print(result)
```


## GetOrderDataByKey [​](#getorderdatabykey)

`CloudSever:GetOrderDataByKey(libvarid, key, callback)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - libvarid: [**`number`**](../enums.md#lua_type) 云端变量ID
  - key: [**`string`**](../enums.md#lua_type) 字符串内容
  - callback: [**`function`**](../enums.md#lua_type) 回调函数

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否成功发起异步取值；建任务失败或变量无效返回 false

- 该方法的其他说明：
  按键获取云端变量的顺序数据（异步回调）。经 Task:createTaskName 建任务、Task:regOnce 注册 callback 后调用 mgr:getValueByKey(libvarid, key, newTaskName, true)；成功返回 true，建任务失败或变量无效返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 按键获取云端变量的顺序数据（异步回调）
    local result = CloudSever:GetOrderDataByKey(1, "key1", function(result) print(result) end)
    print(result)
```


## SetOrderDataBykey [​](#setorderdatabykey)

`CloudSever:SetOrderDataBykey(libvarid, Key, value)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - libvarid: [**`number`**](../enums.md#lua_type) 云端变量ID
  - Key: [**`string`**](../enums.md#lua_type) 字符串内容
  - value: [**`any`**](../enums.md#lua_type) 值

- 返回值及类型：
  - result: [**`boolean/number`**](../enums.md#lua_type) 是否写入成功（等价 SetDataListValue）；变量无效返回 false

- 该方法的其他说明：
  按键设置云端变量顺序数据的值。等价于 SetDataListValue(libvarid, key, value)（转调同名字段逻辑）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 按键设置云端变量顺序数据的值
    local result = CloudSever:SetOrderDataBykey(1, "key1", 100)
    print(result)
```


## GetOrderDataIndexArea [​](#getorderdataindexarea)

`CloudSever:GetOrderDataIndexArea(libvarid, icount, callback)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - libvarid: [**`number`**](../enums.md#lua_type) 云端变量ID
  - icount: [**`number`**](../enums.md#lua_type) 要获取的条数（向下取整）
  - callback: [**`function`**](../enums.md#lua_type) 回调函数

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 成功时返回 true 与缓存 cache 两值（多返回值）；参数非法或失败返回 false

- 该方法的其他说明：
  获取顺序数据在某序号区段内的内容（异步回调）。要求变量ID非空且 icount 为数字（向下取整），经 Task:createTaskName/regOnce 注册回调后调用 mgr:getOrderDataIndexArea；成功时返回 true 与缓存 cache，参数非法/失败返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取顺序数据在某序号区段内的内容（异步回调）
    local result = CloudSever:GetOrderDataIndexArea(1, 0, function(result) print(result) end)
    print(result)
```


## GetOrderDataIndexValue [​](#getorderdataindexvalue)

`CloudSever:GetOrderDataIndexValue(libvarid, index, callback)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - libvarid: [**`number`**](../enums.md#lua_type) 云端变量ID
  - index: [**`number`**](../enums.md#lua_type) 索引/列行号
  - callback: [**`function`**](../enums.md#lua_type) 回调函数

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否成功发起异步取值；参数非法/建任务失败/变量无效返回 false

- 该方法的其他说明：
  按序号获取云端变量的顺序数据值（异步回调）。要求变量ID非空，经 Task:createTaskName/regOnce 注册回调后调用 mgr:getValueByIndex(libvarid, index, newTaskName, true)；成功返回 true，参数非法/建任务失败/变量无效返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 按序号获取云端变量的顺序数据值（异步回调）
    local result = CloudSever:GetOrderDataIndexValue(1, 1, function(result) print(result) end)
    print(result)
```


## GetOrderDataValueArea [​](#getorderdatavaluearea)

`CloudSever:GetOrderDataValueArea(libvarid, icount, minvalue, maxvalue, callback)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - libvarid: [**`number`**](../enums.md#lua_type) 云端变量ID
  - icount: [**`number`**](../enums.md#lua_type) 要获取的条数（向下取整）
  - minvalue: [**`number`**](../enums.md#lua_type) 数值下限（向下取整）
  - maxvalue: [**`number`**](../enums.md#lua_type) 数值上限（向下取整；小于下限时自动交换）
  - callback: [**`function`**](../enums.md#lua_type) 回调函数

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 成功时返回 true 与缓存 cache 两值（多返回值）；参数非法或失败返回 false

- 该方法的其他说明：
  在指定数值区间内获取顺序数据（异步回调）。要求变量ID非空且 icount、minvalue、maxvalue 均为数字；icount 向下取整，minvalue/maxvalue 取整后若 maxvalue<minvalue 会自动交换；经 mgr:getOrderDataValueArea 查询，成功返回 true 与 cache，参数非法/失败返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 在指定数值区间内获取顺序数据（异步回调）
    local result = CloudSever:GetOrderDataValueArea(1, 0, 0, 0, function(result) print(result) end)
    print(result)
```


## GetRoomCategory [​](#getroomcategory)

`CloudSever:GetRoomCategory()`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"trigger_api3_MapTagTransfer"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`string/nil`**](../enums.md#lua_type) URL 解码后的房间分类标签；zmqMgr_ 不存在时返回 nil

- 该方法的其他说明：
  获取当前房间的分类标签。读取客户端进入参数 tag 并 URL 解码（ns_http.func.url_decode）；zmqMgr_ 不存在时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取当前房间的分类标签
    CloudSever:GetRoomCategory()
```

**房间分类标签**

读取客户端进入参数 `tag` 并做 URL 解码（`ns_http.func.url_decode`）后返回；`zmqMgr_` 不存在（非房间云服环境）时返回 `nil`。

该方法在 `DevApiCfg` 中登记于白名单 `trigger_api3_MapTagTransfer`（普通调用类型），常与 `SetRoomCategory` 配合做房间分类切换。

```lua
local tag = CloudSever:GetRoomCategory()
print("当前房间分类:", tag)
```


## SetRoomCategory [​](#setroomcategory)

`CloudSever:SetRoomCategory(category)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（2 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"trigger_api3_MapTagTransfer"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。
- ⏱ **调用间隔限制**（`[DevApiRType.TimeLimit]`）：`5` —— 两次调用之间的最小间隔，由引擎侧校验；Lua 源码里只有配置、没有校验逻辑，单位与判定细节以引擎为准。

- 参数及类型：
  - category: [**`string`**](../enums.md#lua_type) 目标房间分类标签（非空字符串，且需与当前标签不同才会写入）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 恒返回 false（仅执行 setTag/心跳上报副作用，返回 false 不代表失败）

- 该方法的其他说明：
  设置当前房间的分类标签。category 须为非空字符串且与当前标签不同时才经 GetClientInfo:setTag 写入并触发 zmqMgr_:HeartbeatToDataServer 上报；尾部恒返回 false（仅执行副作用，不表示成功与否）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置当前房间的分类标签
    local result = CloudSever:SetRoomCategory("dailylife")
    print(result)
```

**分类切换语义**

仅当 `category` 为**非空字符串**且与**当前标签不同**时才会生效：调用 `GetClientInfo():setTag(category)` 写入，并触发 `zmqMgr_:HeartbeatToDataServer("", "", "", 0)` 向数据服上报心跳。

> ⚠️ 函数**尾部恒返回 `false`**：该返回值不代表失败，调用方不应据此判断是否设置成功；条件不满足（`category` 为空 / 与当前相同 / `zmqMgr_` 不存在）时不做任何处理，同样返回 `false`。

```lua
CloudSever:SetRoomCategory("dailylife")
print(CloudSever:GetRoomCategory())
```


## GetRoomID [​](#getroomid)

`CloudSever:GetRoomID()`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`string`**](../enums.md#lua_type) 形如 "account_room_id" 的房间ID；参数取不到时返回空串

- 该方法的其他说明：
  获取当前房间ID。读取客户端进入参数 account 与 room_id 并拼接为 "account_room_id"；取不到时返回空串。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取当前房间ID
    CloudSever:GetRoomID()
```

**房间ID构成**

返回值由客户端进入参数拼接：`account`（账号）与 `room_id`，格式为 `account_room_id`。两者任一取不到时（`account` 缺省 0、`room_id` 缺省空串）返回空串。

```lua
local roomid = CloudSever:GetRoomID()
if roomid ~= "" then
    print("当前房间ID:", roomid)
end
```


## CheckVarable [​](#checkvarable)

`CloudSever:CheckVarable(libvarid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - libvarid: [**`number`**](../enums.md#lua_type) 云端变量ID

- 返回值及类型：
  - result: [**`string/nil`**](../enums.md#lua_type) 解析出的云端变量名；变量ID为空、VarMgr 不可用或解析失败时返回 nil（注意非布尔值）

- 该方法的其他说明：
  校验并解析云端变量ID。把传入的变量ID经 varMgr:GetDataListVal 解析为实际变量名并缓存到内部表 tdata（同时以 varid、varname 双向缓存）；变量ID为空、VarMgr 不可用或解析失败时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 校验并解析云端变量ID
    local result = CloudSever:CheckVarable(1)
    print(result)
```

**关于变量ID解析**

- 内部维护缓存表 `tdata`：首次解析成功后同时以 `varid` 与 `varname` 为键写入，后续调用命中缓存直接返回。
- 解析走 `varMgr:GetDataListVal(libvarid)`（`varMgr` 由 `UGCGetInst("VarMgr")` 取得）。

> ⚠️ **返回类型是解析出的变量名字符串，而非布尔值**：当 `libvarid` 为 `nil`、`varMgr` 不可用或解析失败时返回 `nil`。因此判断成功与否请用 `if v ~= nil then`，不要直接写 `if CloudSever:CheckVarable(...) then`（非空字符串恒为真）。

> ⚠️ 属内部/未登记接口（`DevApiCfg.services.CloudSever` 未收录），是否对 Mod 脚本开放取决于运行环境 / 版本，调用前宜判空。


## CloseCurRoom [​](#closecurroom)

`CloudSever:CloseCurRoom(countdown, msg)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - countdown: [**`number`**](../enums.md#lua_type) 关闭倒计时（缺省 0）
  - msg: [**`string`**](../enums.md#lua_type) 关闭提示文案（缺省空串）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否已发起关闭；zmqMgr_ 不存在返回 false

- 该方法的其他说明：
  关闭当前房间。countdown 为倒计时（缺省 0），msg 为提示文案（缺省空串）；经 zmqMgr_:CloseRoom 执行，zmqMgr_ 不存在返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 关闭当前房间
    local result = CloudSever:CloseCurRoom(0, "房间即将关闭")
    print(result)
```


## ClearDataList [​](#cleardatalist)

`CloudSever:ClearDataList(libvarid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - libvarid: [**`number`**](../enums.md#lua_type) 云端变量ID

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否清空成功（等价 ClearList）；变量无效返回 false

- 该方法的其他说明：
  清空云端变量的整份数据列表。等价于 ClearList(libvarid)。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 清空云端变量的整份数据列表
    local result = CloudSever:ClearDataList(1)
    print(result)
```


## RemoveDataListByKey [​](#removedatalistbykey)

`CloudSever:RemoveDataListByKey(libvarid, key)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - libvarid: [**`number`**](../enums.md#lua_type) 云端变量ID
  - key: [**`string`**](../enums.md#lua_type) 字符串内容

- 返回值及类型：
  - result: [**`boolean/number`**](../enums.md#lua_type) 是否移除成功（等价 RemoveDataListValue）；变量无效返回 false

- 该方法的其他说明：
  按键移除云端变量数据列表中的值。等价于 RemoveDataListValue(libvarid, key)。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 按键移除云端变量数据列表中的值
    local result = CloudSever:RemoveDataListByKey(1, "key1")
    print(result)
```


## RemoveDataListValue [​](#removedatalistvalue)

`CloudSever:RemoveDataListValue(libvarid, key)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - libvarid: [**`number`**](../enums.md#lua_type) 云端变量ID
  - key: [**`string`**](../enums.md#lua_type) 字符串内容

- 返回值及类型：
  - result: [**`boolean/number`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  移除云端变量中指定键的值。先经 CheckVarable 解析变量，成功则转调 mgr:setValueByKey(libvarid, key)（不传 value 即删除该键）；变量无效返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 移除云端变量中指定键的值
    local result = CloudSever:RemoveDataListValue(1, "key1")
    print(result)
```


## ClearList [​](#clearlist)

`CloudSever:ClearList(libvarid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - libvarid: [**`number`**](../enums.md#lua_type) 云端变量ID

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否清空成功；变量无效或调用失败返回 false

- 该方法的其他说明：
  清空指定云端变量的列表数据。先经 CheckVarable 解析变量，成功则调用 mgr:ClearList(libvarid)；成功返回 true，变量无效或调用失败返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 清空指定云端变量的列表数据
    local result = CloudSever:ClearList(1)
    print(result)
```


## ClearOrderData [​](#clearorderdata)

`CloudSever:ClearOrderData(libvarid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - libvarid: [**`number`**](../enums.md#lua_type) 云端变量ID

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否清空成功（等价 ClearList）；变量无效返回 false

- 该方法的其他说明：
  清除云端变量的顺序数据。等价于 ClearList(libvarid)（内部同样走 mgr:ClearList）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 清除云端变量的顺序数据
    local result = CloudSever:ClearOrderData(1)
    print(result)
```


## RemoveOrderDataByKey [​](#removeorderdatabykey)

`CloudSever:RemoveOrderDataByKey(libvarid, key)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - libvarid: [**`number`**](../enums.md#lua_type) 云端变量ID
  - key: [**`string`**](../enums.md#lua_type) 字符串内容

- 返回值及类型：
  - result: [**`boolean/number`**](../enums.md#lua_type) 是否移除成功（等价 RemoveDataListValue）；变量无效返回 false

- 该方法的其他说明：
  按键移除云端变量顺序数据中的值。等价于 RemoveDataListValue(libvarid, key)。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 按键移除云端变量顺序数据中的值
    local result = CloudSever:RemoveOrderDataByKey(1, "key1")
    print(result)
```


## SendSeverMsg [​](#sendsevermsg)

`CloudSever:SendSeverMsg(msg, customdata, roomids)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）
- **调用限制**（2 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"message_trigger"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。
- ⏱ **调用间隔限制**（`[DevApiRType.TimeLimit]`）：`15` —— 两次调用之间的最小间隔，由引擎侧校验；Lua 源码里只有配置、没有校验逻辑，单位与判定细节以引擎为准。

- 参数及类型：
  - msg: [**`string`**](../enums.md#lua_type) 消息ID（非空字符串，目标房间通过同名云端消息事件接收）
  - customdata: [**`table`**](../enums.md#lua_type) 自定义数据表（键值任意，引擎以 table2json 序列化后随消息下发，目标房间通过云端消息事件接收）
  - roomids: [**`string/table`**](../enums.md#lua_type) 目标房间ID，或房间ID列表；不传表示向本图所有房间广播

- 参数结构说明：

  **`customdata`**

  `customdata` 为自定义数据表，内部 `table2json` 后随消息下发；`nil` 视作 `{}`：

  ```lua
  CloudSever:SendSeverMsg("PlayerJoin", { roleLevel = 1, score = 100 }, { "room1" })
  ```

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否发送成功；msg 非字符串或为空返回 false

- 该方法的其他说明：
  发送服务器（云端）消息。要求 msg 为非空字符串（否则返回 false）；customdata 为随消息下发的自定义数据（缺省空表，序列化为 JSON）；roomids 为目标房间ID或ID列表（字符串会被包成单元素表），不传表示向本图所有房间广播。租用云服（ROOM_SERVER_RENT）时经 zmqMgr_:BroadcastMsgToMapRoom 广播到指定房间，否则触发本机 OnCloudMsgTriggerEvent。成功返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
-- 给指定房间发消息，customdata 会序列化后随消息下发
CloudSever:SendSeverMsg("PlayerJoin", {
    roleLevel = 1,
    score = 100,
}, { "room1" })
```

**广播范围与投递路径**

- `msg` 为**消息ID**（非空字符串），写入 `content.msgId`；`customdata` 经 `table2json` 序列化后放入 `content.content`；`itype` 固定为 0。
- `roomids` 支持单个字符串或字符串数组：传入字符串时自动包成单元素表；**不传**则向本图所有房间广播。
- 投递路径取决于房间主机类型：
  - 租用云服（`GetGameInfo():GetRoomHostType() == ROOM_SERVER_RENT`）经 `zmqMgr_:BroadcastMsgToMapRoom(0, json, vec_roomids)` 广播到指定房间（`roomids` 会被转成 `std.vector_std__string_`）。
  - 否则调用本机 `OnCloudMsgTriggerEvent(json)` 触发云端消息事件。
- 目标房间通过**云端消息事件**（消息ID 即 `msgId`）接收，`customdata` 在事件参数中还原为表。

```lua
CloudSever:SendSeverMsg("MyMsg", { score = 100 }, "1100000000_1")
```


## UpdateDataListByKey [​](#updatedatalistbykey)

`CloudSever:UpdateDataListByKey(libvarid, key, callback)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - libvarid: [**`number`**](../enums.md#lua_type) 云端变量ID
  - key: [**`string`**](../enums.md#lua_type) 字符串内容
  - callback: [**`function`**](../enums.md#lua_type) 回调函数

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否成功注册回调并订阅更新；参数缺失或注册失败返回 false

- 该方法的其他说明：
  按键更新云端变量的数据列表（异步订阅回调）。要求 GameVM.Task 存在且 libvarid、key 均非空（key 转字符串后非空）；以 "libvarid&key" 为任务键经 GameVM.Task:reg 注册持久回调 callback，并调用 mgr:UpdateAsync(libvarid, key, tKey)；注册成功且订阅成功返回 true，否则 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 按键更新云端变量的数据列表（异步订阅回调）
    local result = CloudSever:UpdateDataListByKey(1, "key1", function(result) print(result) end)
    print(result)
```


## TransmitOtherRoom [​](#transmitotherroom)

`CloudSever:TransmitOtherRoom(playerid, msg, notFollow)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - msg: [**`string`**](../enums.md#lua_type) 字符串内容
  - notFollow: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) 无返回值（内部经 TransmitToRoom 完成传送，结果不外传）

- 该方法的其他说明：
  把指定玩家传送到「其它房间」。等价于 TransmitToRoom(playerid, "other", msg, notFollow)；本身不返回结果（无返回值）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 把指定玩家传送到「其它房间」
    CloudSever:TransmitOtherRoom(Player:GetHostUin(), "提示消息", false)
```


## TransmitToCategoryRoom [​](#transmittocategoryroom)

`CloudSever:TransmitToCategoryRoom(playerids, mapid, categorys, teleportmsg, notFollow)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（2 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"trigger_api3_MapTagTransfer"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。
- ⏱ **调用间隔限制**（`[DevApiRType.TimeLimit]`）：`30` —— 两次调用之间的最小间隔，由引擎侧校验；Lua 源码里只有配置、没有校验逻辑，单位与判定细节以引擎为准。

- 参数及类型：
  - playerids: [**`number/table`**](../enums.md#lua_type) 玩家迷你号，或迷你号列表
  - mapid: [**`number`**](../enums.md#lua_type) 目标地图ID（源码经 tonumber 转换）
  - categorys: [**`string/table`**](../enums.md#lua_type) 目标房间分类标签，或标签列表
  - teleportmsg: [**`string`**](../enums.md#lua_type) 传送提示文案
  - notFollow: [**`boolean`**](../enums.md#lua_type) 是否不跟随队伍(默认false)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 异步传送流程是否已提交；参数非法/地图不可传送/作者不匹配/分类为空返回 false

- 该方法的其他说明：
  把玩家传送到指定地图下某一分类的房间。playerids 支持单个迷你号或迷你号表（过滤非正数）；mapid 经 tonumber 转换（非法则提示并返回 false）；先从内部缓存 m_mapinfo 查目标地图信息，未命中则异步经 __GetMapInfo 拉取（CheckTransmitToMap 校验可否传送 + ReqMapInfo 取人数/作者），并校验目标地图作者与当前房主一致；随后按房间人数上限分批经 ReqPlayersSeat 预约座位，成功后用 ScriptSupportTask:sendTaskToPlayer 下发 PLAYER_TRANSMIT 任务。参数非法、地图不可传送、作者不匹配或分类为空时返回 false，异步流程已提交返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 把玩家传送到指定地图下某一分类的房间
    local result = CloudSever:TransmitToCategoryRoom(0, 0, "tag", "text", true)
    print(result)
```

**异步传送流程**

1. 归一化 `playerids`（单个正数迷你号或迷你号表，过滤非正数）与 `mapid`（`tonumber`，非法则提示并返回 `false`）。
2. 查内部缓存 `m_mapinfo[mapid]`：未命中则经 `__GetMapInfo` 异步拉取目标地图信息（`GetInst("UGCCommon"):CheckTransmitToMap` 校验可否传送、`GameVmSeversList.TriggerHttp:ReqMapInfo` 取人数上限与作者），通过 `threadpool:wait("transmap"..mapid, 10)` 等待结果。
3. 校验：地图不可传送 / 拉取失败 / **目标地图作者与当前房主（`WorldMgr:getRealOwnerUin`）不一致** 均提示并返回 `false`。
4. 分类 `categorys` 归一化为标签列表（空则返回 `false`）；按目标房间人数上限 `room_user_count` 把玩家分批，经 `GameVmSeversList.TriggerHttp:ReqPlayersSeat` 预约座位，成功后向每个玩家 `ScriptSupportTask:sendTaskToPlayer(_, SSTASKID.PLAYER_TRANSMIT, ret)`。

> ⚠️ 返回 `true` 仅表示**异步流程已提交**（`threadpool:work` 已启动），不代表最终传送成功；座位预约结果通过玩家侧传送任务 / 提示反馈。

```lua
CloudSever:TransmitToCategoryRoom(playerid, mapid, "dailylife", "前往分类房间", false)
```


## TransmitToCurMapCategoryRoom [​](#transmittocurmapcategoryroom)

`CloudSever:TransmitToCurMapCategoryRoom(playerids, categorys)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（2 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"trigger_api3_MapTagTransfer"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。
- ⏱ **调用间隔限制**（`[DevApiRType.TimeLimit]`）：`30` —— 两次调用之间的最小间隔，由引擎侧校验；Lua 源码里只有配置、没有校验逻辑，单位与判定细节以引擎为准。

- 参数及类型：
  - playerids: [**`table`**](../enums.md#lua_type) 表/数据
  - categorys: [**`string/table`**](../enums.md#lua_type) 目标房间分类标签，或标签列表

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否成功转调 TransmitToCategoryRoom；取不到当前地图ID返回 false

- 该方法的其他说明：
  把玩家传送到当前地图下某一分类的房间。取 WorldMgr:getFromWorldID 作为地图ID后转调 TransmitToCategoryRoom；取不到地图ID返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 把玩家传送到当前地图下某一分类的房间
    local result = CloudSever:TransmitToCurMapCategoryRoom({ Player:GetHostUin() }, "tag")
    print(result)
```


## TransmitToMap [​](#transmittomap)

`CloudSever:TransmitToMap(playerid, mapid, msg, reportData, noConfirm, notFollow)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）
- **调用限制**（1 条）：
- ⏱ **调用间隔限制**（`[DevApiRType.TimeLimit]`）：`30` —— 两次调用之间的最小间隔，由引擎侧校验；Lua 源码里只有配置、没有校验逻辑，单位与判定细节以引擎为准。

- 参数及类型：
  - playerid: [**`number/table`**](../enums.md#lua_type) 玩家迷你号，或迷你号列表
  - mapid: [**`number`**](../enums.md#lua_type) 目标地图ID
  - msg: [**`string`**](../enums.md#lua_type) 字符串内容
  - reportData: [**`string/table`**](../enums.md#lua_type) 随传送下发给客户端的上报数据（透传到传送反馈的 reportData，默认空串）
  - noConfirm: [**`boolean`**](../enums.md#lua_type) true=需房主确认（走 ReqPlayersSeat 排队）；false=直接下发传送任务
  - notFollow: [**`boolean`**](../enums.md#lua_type) 是否不跟随队伍(默认false)

- 参数结构说明：

  **`reportData`**

  `reportData` 为随传送一并上报的数据表：

  ```lua
  CloudSever:TransmitToMap(Player:GetHostUin(), 0, "跨图传送", { score = 100 })
  ```

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 传送是否下发成功（cloudapi 返回 ErrorCode.OK）；参数非法或玩家处于冷却中返回 false

- 该方法的其他说明：
  把玩家传送到指定地图。playerid 支持单个迷你号或迷你号表（过滤 0/非数字）；对每个玩家做 m_TransmitTime（15 秒）传送冷却，冷却中仅给该玩家提示 GetS(300430)；实际经 cloudapi:TransmitToMap 下发，返回码为 ErrorCode.OK 时返回 true，参数非法或全员处于冷却时返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

-- 把玩家传送到 mapid 对应的地图，reportData 会随传送上报
local ok = CloudSever:TransmitToMap(playerid, 0, "跨图传送", { score = 100 }, false, true)
print("传送请求:", ok)
```

**传送冷却与批量处理**

- `playerid` 支持单个迷你号或迷你号表：表中非数字或等于 0 的项会被忽略；单个迷你号为 0 时直接返回 `false`。
- 每个玩家维护 15 秒（`self.m_TransmitTime`）传送冷却，记录在 `self.m_TransmitPlayer[playerid]`；处于冷却中的玩家仅收到 `GetS(300430)` 提示，不计入本次下发。
- 实际传送经 `cloudapi:TransmitToMap(...)` 下发，仅当返回码为 `ErrorCode.OK` 时返回 `true`。

| 参数 | 说明 |
| --- | --- |
| `playerid` | 玩家迷你号，或迷你号列表 |
| `mapid` | 目标地图ID |
| `msg` | 传送提示文案 |
| `reportData` | 随传送下发给客户端的上报数据（默认空串） |
| `noConfirm` | `true`=需房主确认；`false`=直接下发传送任务 |
| `notFollow` | 是否不跟随队伍（默认 false） |

```lua
local ok = CloudSever:TransmitToMap(playerid, mapid, "前往新地图", nil, false, false)
print("传送是否下发:", ok)
```


## TransmitToRoom [​](#transmittoroom)

`CloudSever:TransmitToRoom(playerid, roomid, msg, notFollow)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number/table`**](../enums.md#lua_type) 玩家迷你号，或迷你号列表
  - roomid: [**`string`**](../enums.md#lua_type) 目标房间ID
  - msg: [**`string`**](../enums.md#lua_type) 字符串内容
  - notFollow: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 传送是否下发成功（cloudapi 返回 ErrorCode.OK）；roomid 非法或玩家处于冷却中返回 false

- 该方法的其他说明：
  把玩家传送到指定房间。要求 roomid 为非空字符串（否则返回 false）；playerid 支持单个迷你号或迷你号表（过滤 0/非数字）；对每个玩家做 m_TransmitTime（15 秒）传送冷却，冷却中仅提示 GetS(300430)；实际经 cloudapi:TransmitToRoom 下发，返回码为 ErrorCode.OK 时返回 true，否则 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 把玩家传送到指定房间
    local result = CloudSever:TransmitToRoom(0, "1100000000_1", "提示消息", false)
    print(result)
```

**传送冷却与批量处理**

- `roomid` 须为**非空字符串**（否则直接返回 `false`）。
- `playerid` 支持单个迷你号或迷你号表（过滤 0/非数字）。
- 每个玩家维护 15 秒（`self.m_TransmitTime`）传送冷却；处于冷却中的玩家仅收到 `GetS(300430)` 提示。
- 实际传送经 `cloudapi:TransmitToRoom(playerid, roomid, msg, notFollow)` 下发，仅当返回码为 `ErrorCode.OK` 时返回 `true`。

```lua
local ok = CloudSever:TransmitToRoom(playerid, "1100000000_1", "前往目标房间", false)
print("传送是否下发:", ok)
```


## AutomaticByKey [​](#automaticbykey)

`CloudSever:AutomaticByKey(libvarid, key, value)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - libvarid: [**`number`**](../enums.md#lua_type) 云端变量ID
  - key: [**`string`**](../enums.md#lua_type) 字符串内容
  - value: [**`any`**](../enums.md#lua_type) 值

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否执行成功；变量无效或 mgr 调用失败返回 false

- 该方法的其他说明：
  按键对云端变量执行自动处理逻辑。先经 CheckVarable 解析变量，成功则调用 mgr:automaticByKey(libvarid, key, value)；成功返回 true，变量无效或调用失败返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 按键对云端变量执行自动处理逻辑
    local result = CloudSever:AutomaticByKey(1, "key1", 1)
    print(result)
```


## NotifyPlayerTransmitMsg [​](#notifyplayertransmitmsg)

`CloudSever:NotifyPlayerTransmitMsg(players, msg)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - players: [**`table`**](../enums.md#lua_type) 玩家迷你号列表
  - msg: [**`string`**](../enums.md#lua_type) 字符串内容

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否发送成功；players 非表或 msg 为空返回 false

- 该方法的其他说明：
  向指定玩家列表逐个发送传送提示消息。要求 players 为表、msg 为非空字符串（否则返回 false），逐个经 ServiceEnv.Player:NotifyGameInfo2Self 发送；成功返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 向指定玩家列表逐个发送传送提示消息
    local result = CloudSever:NotifyPlayerTransmitMsg({0}, "提示消息")
    print(result)
```
