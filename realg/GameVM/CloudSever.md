# GameVM.CloudSever — 云服

> realG 访问路径：`GameVM.CloudSever`；源码：`luascript/ugc/logic/api/cloudsever.lua`。

云服变量、排行榜、订单、跨服/跨房间传送与房间信息。

- 官方 UGC 模块：`ServiceEnv.CloudSever` → [`ugc/modules/CloudSever.md`](../../ugc/modules/CloudSever.md)

## 调用方式

```lua
local CloudSever = GameVM.CloudSever
-- 之后用 CloudSever:方法名(参数) 调用
```

- 方法名以 lowCamelCase 为主（个别历史方法为 PascalCase），与 UGC 上层的 PascalCase 命名不同。
- `GameVM` 在触发/逻辑 VM 初始化后可用；若为 `nil`，说明当前运行环境尚未初始化触发器 VM。
- 也可用 `require("luascript.ugc.logic.api.<file>").new()` 创建独立实例，但一般直接使用 `GameVM.<Module>` 单例。

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`automaticByKey`](#automaticbykey) | `libvarname, key, value` | 使排行榜中指定名称的值自运算 |
| [`ClearDataList`](#cleardatalist) | `libvarname` | 清空云端变量的整份数据列表。等价于 ClearList(libvarid)。 |
| [`ClearList`](#clearlist) | `libvar` | 清空排行榜 |
| [`ClearOrderData`](#clearorderdata) | `libvarname` | 清除云端变量的顺序数据。等价于 ClearList(libvarid)（内部同样走 mgr:ClearList）。 |
| [`CloseCurRoom`](#closecurroom) | `countdown, msg` | 关闭当前房间。countdown 为倒计时（缺省 0），msg 为提示文案（缺省空串）；经 zmqMgr_:CloseRoom 执行，zmqMgr_ 不存在… |
| [`getAnyValueByIndex`](#getanyvaluebyindex) | `libvar, index, eventname, globaldata` | 获取排行榜中指定排名的值 |
| [`getAnyValueByKey`](#getanyvaluebykey) | `libvar, key, eventname, globaldata` | 获取排行榜中指定名称的值 |
| [`getDataListByKey`](#getdatalistbykey) | `libvarname, key, callback, bcode` | 获取排行榜中指定名称的值 |
| [`getDataListByKeyEx`](#getdatalistbykeyex) | `libvarname, key, callback` | 获取数据列表ByKeyEx |
| [`getlistCache`](#getlistcache) | `libvarname` | 获取排行榜/表缓存所有缓存数据 |
| [`getOrderDataByKey`](#getorderdatabykey) | `libvarname, key, callback, bcode` | 获取排行榜中指定名称的值 |
| [`getOrderDataByKeyEx`](#getorderdatabykeyex) | `libvarname, key, callback` | 获取Order数据ByKeyEx |
| [`getOrderDataIndexArea`](#getorderdataindexarea) | `libvarname, icount, callback, bcode` | 获取排行榜前多少名数据 |
| [`getOrderDataIndexAreaEx`](#getorderdataindexareaex) | `libvarname, icount, callback` | 获取Order数据Index区域Ex |
| [`getOrderDataIndexValue`](#getorderdataindexvalue) | `libvarname, index, callback, bcode` | 获取排行榜中指定排名的值 |
| [`getOrderDataIndexValueEx`](#getorderdataindexvalueex) | `libvarname, index, callback` | 获取Order数据Index值Ex |
| [`getOrderDataValueArea`](#getorderdatavaluearea) | `libvarname, icount, minvalue, maxvalue, callback, bcode` | 获取排行榜区间值的前多少名 |
| [`getOrderDataValueAreaEx`](#getorderdatavalueareaex) | `libvarname, icount, minvalue, maxvalue, callback` | 获取Order数据值区域Ex |
| [`GetRoomCategory`](#getroomcategory) | `—` | 获取当前房间的分类标签。读取客户端进入参数 tag 并 URL 解码（ns_http.func.url_decode）；zmqMgr_ 不存在时返回 nil。 |
| [`GetRoomID`](#getroomid) | `—` | 获取当前房间ID。读取客户端进入参数 account 与 room_id 并拼接为 "account_room_id"；取不到时返回空串。 |
| [`GetUserData`](#getuserdata) | `playerid, key` | 获取User数据 |
| [`HasUserData`](#hasuserdata) | `playerid, key` | 判断是否有User数据 |
| [`removeDataListByKey`](#removedatalistbykey) | `libvarname, key` | 按键移除云端变量数据列表中的值。等价于 RemoveDataListValue(libvarid, key)。 |
| [`removeDataListValue`](#removedatalistvalue) | `libvar, key` | 在排行榜中删除指定名称的数值 |
| [`removeOrderDataByKey`](#removeorderdatabykey) | `libvarname, key` | 按键移除云端变量顺序数据中的值。等价于 RemoveDataListValue(libvarid, key)。 |
| [`SendSeverMsg`](#sendsevermsg) | `msg, customdata, roomid` | 对玩家显示飘窗文字 |
| [`setDataListBykey`](#setdatalistbykey) | `libvarname, Key, value` | 按键设置云端变量数据列表的值。等价于 SetDataListValue(libvarid, key, value)。 |
| [`setDataListValue`](#setdatalistvalue) | `libvar, Key, value` | 在排行榜中设置指定名称的数值 |
| [`SetForbidJoin`](#setforbidjoin) | `seconds` | 设置当前房间禁止加入的时长。seconds 为时长（缺省 0）；经 zmqMgr_:SetForbidJoin 执行，zmqMgr_ 不存在返回 false。 |
| [`setOrderDataBykey`](#setorderdatabykey) | `libvarname, Key, value` | 按键设置云端变量顺序数据的值。等价于 SetDataListValue(libvarid, key, value)（转调同名字段逻辑）。 |
| [`SetUserData`](#setuserdata) | `playerid, key, value` | 设置User数据 |
| [`TransmitOtherRoom`](#transmitotherroom) | `playerid, msg, notFollow` | 把指定玩家传送到「其它房间」。等价于 TransmitToRoom(playerid, "other", msg, notFollow)；本身不返回结果（无… |
| [`TransmitToCategoryRoom`](#transmittocategoryroom) | `playerid, roomtype, mapid, msg, reportData, notFollow` | 对玩家显示飘窗文字 |
| [`TransmitToMap`](#transmittomap) | `playerid, mapid, msg, reportData, noConfirm, notFollow` | 对玩家显示飘窗文字 |
| [`TransmitToRoom`](#transmittoroom) | `playerid, roomid, msg, reportData, notFollow` | 对玩家显示飘窗文字 |
| [`UpdateDataListByKey`](#updatedatalistbykey) | `libvarname, key, callback` | 更新排行榜数据 |

## 方法详情

### `automaticByKey`

`GameVM.CloudSever:automaticByKey(libvarname, key, value)`

- **参数**：
  - `libvarname`: `any` — 参数（按实际语义填写）
  - `key`: `string` — 字符串内容
  - `value`: `any` — 值
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：使排行榜中指定名称的值自运算。*（来源：GameVMConfig 底层 SS 接口定义（`CloudSever.automaticByKey`））*
- **实现**：源码中调用 `self.Mini.CloudSever.automaticByKey`。
- **对应 UGC 接口**：`ServiceEnv.CloudSever:AutomaticByKey` —— 见 [`CloudSever`](../../ugc/modules/CloudSever.md#automaticbykey)。

- **示例**：

```lua
GameVM.CloudSever:automaticByKey(0, "test", 0)
```

### `ClearDataList`

`GameVM.CloudSever:ClearDataList(libvarname)`

- **参数**：
  - `libvarname`: `any` — 参数（按实际语义填写）
- **返回值**（参考 UGC 上层接口）：
  - `result`: `boolean` — 是否清空成功（等价 ClearList）；变量无效返回 false
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：清空云端变量的整份数据列表等价于 ClearList(libvarid)。*（来源：UGC 官方接口 `CloudSever.ClearDataList` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.CloudSever:ClearDataList` —— 见 [`CloudSever`](../../ugc/modules/CloudSever.md#cleardatalist)。

- **示例**：

```lua
local ret, result = GameVM.CloudSever:ClearDataList(0)
print(ret, result)
```

### `ClearList`

`GameVM.CloudSever:ClearList(libvar)`

- **参数**：
  - `libvar`: `string` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：清空排行榜。*（来源：GameVMConfig 底层 SS 接口定义（`CloudSever.ClearList`））*
- **实现**：源码中调用 `self.Mini.CloudSever.ClearList`。
- **对应 UGC 接口**：`ServiceEnv.CloudSever:ClearList` —— 见 [`CloudSever`](../../ugc/modules/CloudSever.md#clearlist)。

- **示例**：

```lua
GameVM.CloudSever:ClearList(0)
```

### `ClearOrderData`

`GameVM.CloudSever:ClearOrderData(libvarname)`

- **参数**：
  - `libvarname`: `any` — 参数（按实际语义填写）
- **返回值**（参考 UGC 上层接口）：
  - `result`: `boolean` — 是否清空成功（等价 ClearList）；变量无效返回 false
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：清除云端变量的顺序数据等价于 ClearList(libvarid)（内部同样走 mgr:ClearList）。*（来源：UGC 官方接口 `CloudSever.ClearOrderData` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.CloudSever:ClearOrderData` —— 见 [`CloudSever`](../../ugc/modules/CloudSever.md#clearorderdata)。

- **示例**：

```lua
local ret, result = GameVM.CloudSever:ClearOrderData(0)
print(ret, result)
```

### `CloseCurRoom`

`GameVM.CloudSever:CloseCurRoom(countdown, msg)`

- **参数**：
  - `countdown`: `number` — 关闭倒计时（缺省 0）
  - `msg`: `string` — 关闭提示文案（缺省空串）
- **返回值**（参考 UGC 上层接口）：
  - `result`: `boolean` — 是否已发起关闭；zmqMgr_ 不存在返回 false
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：关闭当前房间countdown 为倒计时（缺省 0），msg 为提示文案（缺省空串）；经 zmqMgr_:CloseRoom 执行，zmqMgr_ 不存在返回 false。*（来源：UGC 官方接口 `CloudSever.CloseCurRoom` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.CloudSever.CloseCurRoom`。
- **对应 UGC 接口**：`ServiceEnv.CloudSever:CloseCurRoom` —— 见 [`CloudSever`](../../ugc/modules/CloudSever.md#closecurroom)。

- **示例**：

```lua
local ret, result = GameVM.CloudSever:CloseCurRoom(0, "test")
print(ret, result)
```

### `getAnyValueByIndex`

`GameVM.CloudSever:getAnyValueByIndex(libvar, index, eventname, globaldata)`

- **参数**：
  - `libvar`: `number` — 云端变量ID
  - `index`: `number` — 索引/列行号
  - `eventname`: `string` — 回调事件名（作为 callbackevent.name 传入）
  - `globaldata`: `table` — 回调事件的参数定义表（作为 callbackevent.params.def 传给触发回调）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取排行榜中指定排名的值。*（来源：GameVMConfig 底层 SS 接口定义（`CloudSever.getIndexValueForTrigger`））*
- **实现**：源码中调用 `self.Mini.CloudSever.getIndexValueForTrigger`。
- **对应 UGC 接口**：`ServiceEnv.CloudSever:GetAnyValueByIndex` —— 见 [`CloudSever`](../../ugc/modules/CloudSever.md#getanyvaluebyindex)。

- **示例**：

```lua
GameVM.CloudSever:getAnyValueByIndex(0, 0, "Game.Start", 0)
```

### `getAnyValueByKey`

`GameVM.CloudSever:getAnyValueByKey(libvar, key, eventname, globaldata)`

- **参数**：
  - `libvar`: `string` — 参数（按实际语义填写）
  - `key`: `string` — 字符串内容
  - `eventname`: `string` — 回调事件名（作为 callbackevent.name 传入）
  - `globaldata`: `table` — 回调事件的参数定义表（作为 callbackevent.params.def 传给触发回调）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取排行榜中指定名称的值。*（来源：GameVMConfig 底层 SS 接口定义（`CloudSever.getValueForTrigger`））*
- **实现**：源码中调用 `self.Mini.CloudSever.getValueForTrigger`。
- **对应 UGC 接口**：`ServiceEnv.CloudSever:GetAnyValueByKey` —— 见 [`CloudSever`](../../ugc/modules/CloudSever.md#getanyvaluebykey)。

- **示例**：

```lua
GameVM.CloudSever:getAnyValueByKey(0, "test", "Game.Start", 0)
```

### `getDataListByKey`

`GameVM.CloudSever:getDataListByKey(libvarname, key, callback, bcode)`

- **参数**：
  - `libvarname`: `any` — 参数（按实际语义填写）
  - `key`: `string` — 字符串内容
  - `callback`: `function` — 回调函数
  - `bcode`: `any` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取排行榜中指定名称的值。*（来源：GameVMConfig 底层 SS 接口定义（`CloudSever.getValueCallback`））*
- **实现**：源码中调用 `self.Mini.CloudSever.getValueCallback`、`GameVM.Task:createTaskName`。
- **对应 UGC 接口**：`ServiceEnv.CloudSever:GetDataListByKey` —— 见 [`CloudSever`](../../ugc/modules/CloudSever.md#getdatalistbykey)。

- **示例**：

```lua
GameVM.CloudSever:getDataListByKey(0, "test", function(...) end, 0)
```

### `getDataListByKeyEx`

`GameVM.CloudSever:getDataListByKeyEx(libvarname, key, callback)`

- **参数**：
  - `libvarname`: `any` — 参数（按实际语义填写）
  - `key`: `string` — 键名
  - `callback`: `function` — 回调函数
- **返回值**（源码返回表达式）：`self:getDataListByKey(libvarname, key, callback, true)`
- **说明**：获取数据列表ByKeyEx。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.CloudSever:getDataListByKeyEx(0, "test", function(...) end)
```

### `getlistCache`

`GameVM.CloudSever:getlistCache(libvarname)`

- **参数**：
  - `libvarname`: `string` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取排行榜/表缓存所有缓存数据。*（来源：GameVMConfig 底层 SS 接口定义（`CloudSever.getlistCache`））*
- **实现**：源码中调用 `self.Mini.CloudSever.getlistCache`。

- **示例**：

```lua
GameVM.CloudSever:getlistCache(0)
```

### `getOrderDataByKey`

`GameVM.CloudSever:getOrderDataByKey(libvarname, key, callback, bcode)`

- **参数**：
  - `libvarname`: `any` — 参数（按实际语义填写）
  - `key`: `string` — 字符串内容
  - `callback`: `function` — 回调函数
  - `bcode`: `any` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取排行榜中指定名称的值。*（来源：GameVMConfig 底层 SS 接口定义（`CloudSever.getValueCallback`））*
- **实现**：源码中调用 `self.Mini.CloudSever.getValueCallback`、`GameVM.Task:createTaskName`。
- **对应 UGC 接口**：`ServiceEnv.CloudSever:GetOrderDataByKey` —— 见 [`CloudSever`](../../ugc/modules/CloudSever.md#getorderdatabykey)。

- **示例**：

```lua
GameVM.CloudSever:getOrderDataByKey(0, "test", function(...) end, 0)
```

### `getOrderDataByKeyEx`

`GameVM.CloudSever:getOrderDataByKeyEx(libvarname, key, callback)`

- **参数**：
  - `libvarname`: `any` — 参数（按实际语义填写）
  - `key`: `string` — 键名
  - `callback`: `function` — 回调函数
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：获取Order数据ByKeyEx。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.CloudSever:getOrderDataByKeyEx(0, "test", function(...) end)
```

### `getOrderDataIndexArea`

`GameVM.CloudSever:getOrderDataIndexArea(libvarname, icount, callback, bcode)`

- **参数**：
  - `libvarname`: `any` — 参数（按实际语义填写）
  - `icount`: `number` — 要获取的条数（向下取整）
  - `callback`: `function` — 回调函数
  - `bcode`: `any` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取排行榜前多少名数据。*（来源：GameVMConfig 底层 SS 接口定义（`CloudSever.getOrderDataIndexArea`））*
- **实现**：源码中调用 `self.Mini.CloudSever.getOrderDataIndexArea`、`GameVM.Task:createTaskName`。
- **对应 UGC 接口**：`ServiceEnv.CloudSever:GetOrderDataIndexArea` —— 见 [`CloudSever`](../../ugc/modules/CloudSever.md#getorderdataindexarea)。

- **示例**：

```lua
GameVM.CloudSever:getOrderDataIndexArea(0, 0, function(...) end, 0)
```

### `getOrderDataIndexAreaEx`

`GameVM.CloudSever:getOrderDataIndexAreaEx(libvarname, icount, callback)`

- **参数**：
  - `libvarname`: `any` — 参数（按实际语义填写）
  - `icount`: `number` — 参数（按实际语义填写）
  - `callback`: `function` — 回调函数
- **返回值**（源码返回表达式）：`self:getOrderDataIndexArea(libvarname, icount, callback, true)`
- **说明**：获取Order数据Index区域Ex。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.CloudSever:getOrderDataIndexAreaEx(0, 0, function(...) end)
```

### `getOrderDataIndexValue`

`GameVM.CloudSever:getOrderDataIndexValue(libvarname, index, callback, bcode)`

- **参数**：
  - `libvarname`: `any` — 参数（按实际语义填写）
  - `index`: `number` — 索引/列行号
  - `callback`: `function` — 回调函数
  - `bcode`: `any` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取排行榜中指定排名的值。*（来源：GameVMConfig 底层 SS 接口定义（`CloudSever.getIndexValueCallback`））*
- **实现**：源码中调用 `self.Mini.CloudSever.getIndexValueCallback`、`GameVM.Task:createTaskName`。
- **对应 UGC 接口**：`ServiceEnv.CloudSever:GetOrderDataIndexValue` —— 见 [`CloudSever`](../../ugc/modules/CloudSever.md#getorderdataindexvalue)。

- **示例**：

```lua
GameVM.CloudSever:getOrderDataIndexValue(0, 0, function(...) end, 0)
```

### `getOrderDataIndexValueEx`

`GameVM.CloudSever:getOrderDataIndexValueEx(libvarname, index, callback)`

- **参数**：
  - `libvarname`: `any` — 参数（按实际语义填写）
  - `index`: `number` — 参数（按实际语义填写）
  - `callback`: `function` — 回调函数
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：获取Order数据Index值Ex。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.CloudSever:getOrderDataIndexValueEx(0, 0, function(...) end)
```

### `getOrderDataValueArea`

`GameVM.CloudSever:getOrderDataValueArea(libvarname, icount, minvalue, maxvalue, callback, bcode)`

- **参数**：
  - `libvarname`: `any` — 参数（按实际语义填写）
  - `icount`: `number` — 要获取的条数（向下取整）
  - `minvalue`: `number` — 数值下限（向下取整）
  - `maxvalue`: `number` — 数值上限（向下取整；小于下限时自动交换）
  - `callback`: `function` — 回调函数
  - `bcode`: `any` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取排行榜区间值的前多少名。*（来源：GameVMConfig 底层 SS 接口定义（`CloudSever.getOrderDataValueArea`））*
- **实现**：源码中调用 `self.Mini.CloudSever.getOrderDataValueArea`、`GameVM.Task:createTaskName`。
- **对应 UGC 接口**：`ServiceEnv.CloudSever:GetOrderDataValueArea` —— 见 [`CloudSever`](../../ugc/modules/CloudSever.md#getorderdatavaluearea)。

- **示例**：

```lua
GameVM.CloudSever:getOrderDataValueArea(0, 0, 0, 0, function(...) end, 0)
```

### `getOrderDataValueAreaEx`

`GameVM.CloudSever:getOrderDataValueAreaEx(libvarname, icount, minvalue, maxvalue, callback)`

- **参数**：
  - `libvarname`: `any` — 参数（按实际语义填写）
  - `icount`: `number` — 参数（按实际语义填写）
  - `minvalue`: `any` — 参数（按实际语义填写）
  - `maxvalue`: `any` — 参数（按实际语义填写）
  - `callback`: `function` — 回调函数
- **返回值**（源码返回表达式）：`self:getOrderDataValueArea(libvarname, icount, minvalue, maxvalue, callback, true)`
- **说明**：获取Order数据值区域Ex。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.CloudSever:getOrderDataValueAreaEx(0, 0, 0, 0, function(...) end)
```

### `GetRoomCategory`

`GameVM.CloudSever:GetRoomCategory()`

- **参数**：无
- **返回值**（参考 UGC 上层接口）：
  - `result`: `string/nil` — URL 解码后的房间分类标签；zmqMgr_ 不存在时返回 nil
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：获取当前房间的分类标签读取客户端进入参数 tag 并 URL 解码（ns_http.func.url_decode）；zmqMgr_ 不存在时返回 nil。*（来源：UGC 官方接口 `CloudSever.GetRoomCategory` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.CloudSever.GetRoomCategory`。
- **对应 UGC 接口**：`ServiceEnv.CloudSever:GetRoomCategory` —— 见 [`CloudSever`](../../ugc/modules/CloudSever.md#getroomcategory)。

- **示例**：

```lua
local ret, result = GameVM.CloudSever:GetRoomCategory()
print(ret, result)
```

### `GetRoomID`

`GameVM.CloudSever:GetRoomID()`

- **参数**：无
- **返回值**（参考 UGC 上层接口）：
  - `result`: `string` — 形如 "account_room_id" 的房间ID；参数取不到时返回空串
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：获取当前房间ID读取客户端进入参数 account 与 room_id 并拼接为 "account_room_id"；取不到时返回空串。*（来源：UGC 官方接口 `CloudSever.GetRoomID` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.CloudSever.GetRoomID`。
- **对应 UGC 接口**：`ServiceEnv.CloudSever:GetRoomID` —— 见 [`CloudSever`](../../ugc/modules/CloudSever.md#getroomid)。

- **示例**：

```lua
local ret, result = GameVM.CloudSever:GetRoomID()
print(ret, result)
```

### `GetUserData`

`GameVM.CloudSever:GetUserData(playerid, key)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `key`: `string` — 键名
- **返回值**（源码返回表达式）：`self.Mini.CloudSever.GetUserData(playerid, key)`
- **说明**：获取User数据。*（来源：由方法名与源码调用推断）*
- **实现**：源码中调用 `self.Mini.CloudSever.GetUserData`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.CloudSever:GetUserData(hostUin, "test")
```

### `HasUserData`

`GameVM.CloudSever:HasUserData(playerid, key)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `key`: `string` — 键名
- **返回值**：`ret`（`ErrorCode`）—— 0 表示条件成立/成功，非 0 表示失败。
- **说明**：判断是否有User数据。*（来源：由方法名与源码调用推断）*
- **实现**：源码中调用 `self.Mini.CloudSever.HasUserData`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret = GameVM.CloudSever:HasUserData(hostUin, "test")
print(ret == ErrorCode.OK)
```

### `removeDataListByKey`

`GameVM.CloudSever:removeDataListByKey(libvarname, key)`

- **参数**：
  - `libvarname`: `any` — 参数（按实际语义填写）
  - `key`: `string` — 字符串内容
- **返回值**（参考 UGC 上层接口）：
  - `result`: `boolean/number` — 是否移除成功（等价 RemoveDataListValue）；变量无效返回 false
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：按键移除云端变量数据列表中的值等价于 RemoveDataListValue(libvarid, key)。*（来源：UGC 官方接口 `CloudSever.RemoveDataListByKey` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.CloudSever:RemoveDataListByKey` —— 见 [`CloudSever`](../../ugc/modules/CloudSever.md#removedatalistbykey)。

- **示例**：

```lua
local ret, result = GameVM.CloudSever:removeDataListByKey(0, "test")
print(ret, result)
```

### `removeDataListValue`

`GameVM.CloudSever:removeDataListValue(libvar, key)`

- **参数**：
  - `libvar`: `string` — 参数（按实际语义填写）
  - `key`: `string` — 字符串内容
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：在排行榜中删除指定名称的数值。*（来源：GameVMConfig 底层 SS 接口定义（`CloudSever.removeDataListValue`））*
- **实现**：源码中调用 `self.Mini.CloudSever.removeDataListValue`。
- **对应 UGC 接口**：`ServiceEnv.CloudSever:RemoveDataListValue` —— 见 [`CloudSever`](../../ugc/modules/CloudSever.md#removedatalistvalue)。

- **示例**：

```lua
GameVM.CloudSever:removeDataListValue(0, "test")
```

### `removeOrderDataByKey`

`GameVM.CloudSever:removeOrderDataByKey(libvarname, key)`

- **参数**：
  - `libvarname`: `any` — 参数（按实际语义填写）
  - `key`: `string` — 字符串内容
- **返回值**（参考 UGC 上层接口）：
  - `result`: `boolean/number` — 是否移除成功（等价 RemoveDataListValue）；变量无效返回 false
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：按键移除云端变量顺序数据中的值等价于 RemoveDataListValue(libvarid, key)。*（来源：UGC 官方接口 `CloudSever.RemoveOrderDataByKey` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.CloudSever:RemoveOrderDataByKey` —— 见 [`CloudSever`](../../ugc/modules/CloudSever.md#removeorderdatabykey)。

- **示例**：

```lua
local ret, result = GameVM.CloudSever:removeOrderDataByKey(0, "test")
print(ret, result)
```

### `SendSeverMsg`

`GameVM.CloudSever:SendSeverMsg(msg, customdata, roomid)`

- **参数**：
  - `msg`: `string` — 消息ID（非空字符串，目标房间通过同名云端消息事件接收）
  - `customdata`: `table` — 自定义数据表（键值任意，引擎以 table2json 序列化后随消息下发，目标房间通过云端消息事件接收）
  - `roomid`: `number` — ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：对玩家显示飘窗文字。*（来源：GameVMConfig 底层 SS 接口定义（`player.notifyGameInfo2Self`））*
- **实现**：源码中调用 `self.Mini.CloudSever.SendSeverMsg`、`GameVM.Game:getDefString`。
- **对应 UGC 接口**：`ServiceEnv.CloudSever:SendSeverMsg` —— 见 [`CloudSever`](../../ugc/modules/CloudSever.md#sendsevermsg)。

- **示例**：

```lua
GameVM.CloudSever:SendSeverMsg("test", 0, 0)
```

### `setDataListBykey`

`GameVM.CloudSever:setDataListBykey(libvarname, Key, value)`

- **参数**：
  - `libvarname`: `any` — 参数（按实际语义填写）
  - `Key`: `string` — 字符串内容
  - `value`: `any` — 值
- **返回值**（参考 UGC 上层接口）：
  - `result`: `boolean/number` — 是否写入成功（等价 SetDataListValue）；变量无效返回 false
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：按键设置云端变量数据列表的值等价于 SetDataListValue(libvarid, key, value)。*（来源：UGC 官方接口 `CloudSever.SetDataListBykey` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.CloudSever:SetDataListBykey` —— 见 [`CloudSever`](../../ugc/modules/CloudSever.md#setdatalistbykey)。

- **示例**：

```lua
local ret, result = GameVM.CloudSever:setDataListBykey(0, "test", 0)
print(ret, result)
```

### `setDataListValue`

`GameVM.CloudSever:setDataListValue(libvar, Key, value)`

- **参数**：
  - `libvar`: `string` — 参数（按实际语义填写）
  - `Key`: `string` — 字符串内容
  - `value`: `any` — 值
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：在排行榜中设置指定名称的数值。*（来源：GameVMConfig 底层 SS 接口定义（`CloudSever.setDataListValue`））*
- **实现**：源码中调用 `self.Mini.CloudSever.setDataListValue`。
- **对应 UGC 接口**：`ServiceEnv.CloudSever:SetDataListValue` —— 见 [`CloudSever`](../../ugc/modules/CloudSever.md#setdatalistvalue)。

- **示例**：

```lua
GameVM.CloudSever:setDataListValue(0, "test", 0)
```

### `SetForbidJoin`

`GameVM.CloudSever:SetForbidJoin(seconds)`

- **参数**：
  - `seconds`: `number` — 禁止加入时长（缺省 0）
- **返回值**（参考 UGC 上层接口）：
  - `result`: `boolean` — 是否设置成功；zmqMgr_ 不存在返回 false
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：设置当前房间禁止加入的时长seconds 为时长（缺省 0）；经 zmqMgr_:SetForbidJoin 执行，zmqMgr_ 不存在返回 false。*（来源：UGC 官方接口 `CloudSever.SetForbidJoin` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.CloudSever.SetForbidJoin`。
- **对应 UGC 接口**：`ServiceEnv.CloudSever:SetForbidJoin` —— 见 [`CloudSever`](../../ugc/modules/CloudSever.md#setforbidjoin)。

- **示例**：

```lua
local ret, result = GameVM.CloudSever:SetForbidJoin(0)
print(ret, result)
```

### `setOrderDataBykey`

`GameVM.CloudSever:setOrderDataBykey(libvarname, Key, value)`

- **参数**：
  - `libvarname`: `any` — 参数（按实际语义填写）
  - `Key`: `string` — 字符串内容
  - `value`: `any` — 值
- **返回值**（参考 UGC 上层接口）：
  - `result`: `boolean/number` — 是否写入成功（等价 SetDataListValue）；变量无效返回 false
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：按键设置云端变量顺序数据的值等价于 SetDataListValue(libvarid, key, value)（转调同名字段逻辑）。*（来源：UGC 官方接口 `CloudSever.SetOrderDataBykey` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.CloudSever:SetOrderDataBykey` —— 见 [`CloudSever`](../../ugc/modules/CloudSever.md#setorderdatabykey)。

- **示例**：

```lua
local ret, result = GameVM.CloudSever:setOrderDataBykey(0, "test", 0)
print(ret, result)
```

### `SetUserData`

`GameVM.CloudSever:SetUserData(playerid, key, value)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `key`: `string` — 键名
  - `value`: `number` — 数值
- **返回值**（源码返回表达式）：`self.Mini.CloudSever.SetUserData(playerid, key, value)`
- **说明**：设置User数据。*（来源：由方法名与源码调用推断）*
- **实现**：源码中调用 `self.Mini.CloudSever.SetUserData`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.CloudSever:SetUserData(hostUin, "test", 0)
```

### `TransmitOtherRoom`

`GameVM.CloudSever:TransmitOtherRoom(playerid, msg, notFollow)`

- **参数**：
  - `playerid`: `number` — 对象id(迷你号/实体id)
  - `msg`: `string` — 字符串内容
  - `notFollow`: `boolean` — 开关/是否(默认false)
- **返回值**（参考 UGC 上层接口）：
  - `result`: `nil` — 无返回值（内部经 TransmitToRoom 完成传送，结果不外传）
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：把指定玩家传送到「其它房间」等价于 TransmitToRoom(playerid, "other", msg, notFollow)；本身不返回结果（无返回值）。*（来源：UGC 官方接口 `CloudSever.TransmitOtherRoom` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.CloudSever:TransmitOtherRoom` —— 见 [`CloudSever`](../../ugc/modules/CloudSever.md#transmitotherroom)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, result = GameVM.CloudSever:TransmitOtherRoom(hostUin, "test", 0)
print(ret, result)
```

### `TransmitToCategoryRoom`

`GameVM.CloudSever:TransmitToCategoryRoom(playerid, roomtype, mapid, msg, reportData, notFollow)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `roomtype`: `any` — 参数（按实际语义填写）
  - `mapid`: `number` — 目标地图ID（源码经 tonumber 转换）
  - `msg`: `string` — 消息内容
  - `reportData`: `any` — 参数（按实际语义填写）
  - `notFollow`: `boolean` — 是否不跟随队伍(默认false)
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：对玩家显示飘窗文字。*（来源：GameVMConfig 底层 SS 接口定义（`player.notifyGameInfo2Self`））*
- **实现**：源码中调用 `self.Mini.player.notifyGameInfo2Self`、`GameVM.Game:getDefString`。
- **对应 UGC 接口**：`ServiceEnv.CloudSever:TransmitToCategoryRoom` —— 见 [`CloudSever`](../../ugc/modules/CloudSever.md#transmittocategoryroom)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.CloudSever:TransmitToCategoryRoom(hostUin, 0, 0, "test", 0, 0)
```

### `TransmitToMap`

`GameVM.CloudSever:TransmitToMap(playerid, mapid, msg, reportData, noConfirm, notFollow)`

- **参数**：
  - `playerid`: `number/table` — 玩家迷你号，或迷你号列表
  - `mapid`: `number` — 目标地图ID
  - `msg`: `string` — 字符串内容
  - `reportData`: `string/table` — 随传送下发给客户端的上报数据（透传到传送反馈的 reportData，默认空串）
  - `noConfirm`: `boolean` — true=需房主确认（走 ReqPlayersSeat 排队）；false=直接下发传送任务
  - `notFollow`: `boolean` — 是否不跟随队伍(默认false)
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：对玩家显示飘窗文字。*（来源：GameVMConfig 底层 SS 接口定义（`player.notifyGameInfo2Self`））*
- **实现**：源码中调用 `self.Mini.CloudSever.TransmitToMap`、`GameVM.Game:getDefString`。
- **对应 UGC 接口**：`ServiceEnv.CloudSever:TransmitToMap` —— 见 [`CloudSever`](../../ugc/modules/CloudSever.md#transmittomap)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.CloudSever:TransmitToMap(hostUin, 0, "test", 0, 0, 0)
```

### `TransmitToRoom`

`GameVM.CloudSever:TransmitToRoom(playerid, roomid, msg, reportData, notFollow)`

- **参数**：
  - `playerid`: `number/table` — 玩家迷你号，或迷你号列表
  - `roomid`: `string` — 目标房间ID
  - `msg`: `string` — 字符串内容
  - `reportData`: `any` — 参数（按实际语义填写）
  - `notFollow`: `boolean` — 开关/是否(默认false)
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：对玩家显示飘窗文字。*（来源：GameVMConfig 底层 SS 接口定义（`player.notifyGameInfo2Self`））*
- **实现**：源码中调用 `self.Mini.CloudSever.TransmitToRoom`、`GameVM.Game:getDefString`。
- **对应 UGC 接口**：`ServiceEnv.CloudSever:TransmitToRoom` —— 见 [`CloudSever`](../../ugc/modules/CloudSever.md#transmittoroom)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.CloudSever:TransmitToRoom(hostUin, 0, "test", 0, 0)
```

### `UpdateDataListByKey`

`GameVM.CloudSever:UpdateDataListByKey(libvarname, key, callback)`

- **参数**：
  - `libvarname`: `string` — 参数（按实际语义填写）
  - `key`: `string` — 字符串内容
  - `callback`: `function` — 回调函数
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：更新排行榜数据。*（来源：GameVMConfig 底层 SS 接口定义（`CloudSever.UpdateAsync`））*
- **实现**：源码中调用 `self.Mini.CloudSever.UpdateAsync`、`GameVM.Task:reg`。
- **对应 UGC 接口**：`ServiceEnv.CloudSever:UpdateDataListByKey` —— 见 [`CloudSever`](../../ugc/modules/CloudSever.md#updatedatalistbykey)。

- **示例**：

```lua
GameVM.CloudSever:UpdateDataListByKey(0, "test", function(...) end)
```

