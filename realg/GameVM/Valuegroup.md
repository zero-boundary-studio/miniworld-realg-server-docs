# GameVM.Valuegroup — 值组

> realG 访问路径：`GameVM.Valuegroup`；源码：`luascript/ugc/logic/api/valuegroup.lua`。

值组变量（任意组/私有组）的增删改查。

- 官方 UGC 模块：无直接对应页面（或需通过其他模块间接实现）。

## 调用方式

```lua
local Valuegroup = GameVM.Valuegroup
-- 之后用 Valuegroup:方法名(参数) 调用
```

- 方法名以 lowCamelCase 为主（个别历史方法为 PascalCase），与 UGC 上层的 PascalCase 命名不同。
- `GameVM` 在触发/逻辑 VM 初始化后可用；若为 `nil`，说明当前运行环境尚未初始化触发器 VM。
- 也可用 `require("luascript.ugc.logic.api.<file>").new()` 创建独立实例，但一般直接使用 `GameVM.<Module>` 单例。

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`addGroup`](#addgroup) | `vartype, libvarid, vartype2, libvarid2, playerid, playerid2` | 在任意组中添加一组值 |
| [`addGroupByName`](#addgroupbyname) | `vartype, libname, libname2, playerid, playerid2` | 在任意组中添加一组值 |
| [`clearGroup`](#cleargroup) | `vartype, libvarid, playerid` | 清空任意组 |
| [`clearGroupByName`](#cleargroupbyname) | `vartype, libname, playerid` | 清空任意组 |
| [`clearNoValue`](#clearnovalue) | `vartype, libvarid, playerid` | 从任意组删除指定编号的值 |
| [`clearNoValueByName`](#clearnovaluebyname) | `vartype, libname, playerid` | 从任意组删除指定编号的值 |
| [`deleteGroup`](#deletegroup) | `vartype, libvarid, vartype2, libvarid2, playerid, playerid2` | 在任意组中删除一组值 |
| [`deleteGroupByName`](#deletegroupbyname) | `vartype, libname, libname2, playerid, playerid2` | 在任意组中删除一组值 |
| [`deleteNoByName`](#deletenobyname) | `vartype, libname, no, playerid` | 从任意组删除指定编号的值 |
| [`deleteValue`](#deletevalue) | `vartype, libvarid, val, playerid` | 从任意组删除指定编号的值 |
| [`deleteValueByName`](#deletevaluebyname) | `vartype, libname, val, playerid` | 从任意组删除指定编号的值 |
| [`deleteValueByNo`](#deletevaluebyno) | `vartype, libvarid, no, playerid` | 从任意组删除指定编号的值 |
| [`getAllGroupItem`](#getallgroupitem) | `vartype, libname, playerid` | 获取任意组的长度 |
| [`getAllObjs`](#getallobjs) | `libvarid, playerid` | 获取所有值 |
| [`getCountByValue`](#getcountbyvalue) | `vartype, libvarid, val, playerid` | 获取任意组种任意值的数量 |
| [`getGrouplength`](#getgrouplength) | `vartype, libvarid, playerid` | 获取任意组的长度 |
| [`getGrouplengthByName`](#getgrouplengthbyname) | `vartype, libname, playerid` | 获取任意组的长度 |
| [`getGroupNoByValue`](#getgroupnobyvalue) | `vartype, libname, val, playerid` | 获取任意组种任意值的编号 |
| [`getGroupRandomValue`](#getgrouprandomvalue) | `vartype, libvarid` | 获取组中随机值 |
| [`getGroupValueByNo`](#getgroupvaluebyno) | `vartype, libvarid, index, playerid` | 获取组中指定索引的值 |
| [`getNoByValue`](#getnobyvalue) | `vartype, libvarid, val, playerid` | 获取任意组种任意值的编号 |
| [`getRandomValueByName`](#getrandomvaluebyname) | `vartype, libname, playerid` | 获取组中随机值 |
| [`getRunLibType`](#getrunlibtype) | `libvarid` | 获取运行变量的类型 |
| [`getSpcialValue`](#getspcialvalue) | `libvarid, type` | 获取数值组中最大最小值 |
| [`getSpcialValueByName`](#getspcialvaluebyname) | `libname, type, playerid` | 获取数值组中最大最小值 |
| [`getTempVarid`](#gettempvarid) | `libvarid, playerid` | 获取运行变量的类型 |
| [`getTempVaridByName`](#gettempvaridbyname) | `vartype, libname, playerid` | 获取TempVaridBy名称 |
| [`getValueCountByName`](#getvaluecountbyname) | `vartype, libname, val, playerid` | 获取任意组种任意值的数量 |
| [`getValueNoByName`](#getvaluenobyname) | `vartype, libname, index, playerid` | 获取组中指定索引的值 |
| [`hasNoByName`](#hasnobyname) | `vartype, libname, no, playerid` | 任意组是否有任意值 |
| [`hasValue`](#hasvalue) | `vartype, libvarid, val, playerid` | 任意组是否有任意值 |
| [`hasValueByName`](#hasvaluebyname) | `vartype, libname, val, playerid` | 任意组是否有任意值 |
| [`hasValueByNo`](#hasvaluebyno) | `vartype, libvarid, no, playerid` | 任意组是否有任意值 |
| [`insertAnyValue`](#insertanyvalue) | `vartype, libvarid, no, val, playerid` | 在任意组插入任意值 |
| [`insertGroup`](#insertgroup) | `vartype, libvarid, no, vartype2, libvarid2, playerid, playerid2` | 在任意组插入一组值 |
| [`insertGroupByName`](#insertgroupbyname) | `vartype, libname, no, libname2, playerid, playerid2` | 在任意组插入一组值 |
| [`insertInGroup`](#insertingroup) | `vartype, libvarid, value, playerid` | 添加任意值到任意组 |
| [`insertInGroupByName`](#insertingroupbyname) | `vartype, libname, value, playerid` | 添加任意值到任意组 |
| [`insertValueByName`](#insertvaluebyname) | `vartype, libname, no, val, playerid` | 在任意组插入任意值 |
| [`removeGroup`](#removegroup) | `vartype, libvarid, vartype2, libvarid2, playerid, playerid2` | 在任意组中将一组值设为空值 |
| [`removeGroupByName`](#removegroupbyname) | `vartype, libname, libname2, playerid, playerid2` | 在任意组中将一组值设为空值 |
| [`removeValueByIndex`](#removevaluebyindex) | `vartype, libvarid, indx, playerid` | 从任意组移除指定编号的值 |
| [`removeValueByName`](#removevaluebyname) | `vartype, libname, value, playerid` | 从任意组移除任意值 |
| [`removeValueByValue`](#removevaluebyvalue) | `vartype, libvarid, value, playerid` | 从任意组移除任意值 |
| [`removeValueIndexByName`](#removevalueindexbyname) | `vartype, libname, indx, playerid` | 从任意组移除指定编号的值 |
| [`replaceValue`](#replacevalue) | `vartype, libvarid, oldval, newval, playerid` | 替换任意组中的任意值 |
| [`replaceValueByName`](#replacevaluebyname) | `vartype, libname, oldval, newval, playerid` | 替换任意组中的任意值 |
| [`setGroupValueByNo`](#setgroupvaluebyno) | `vartype, libvarid, index, value, playerid` | 设置组中指定索引的值 |
| [`setValueNoByName`](#setvaluenobyname) | `vartype, libname, index, value, playerid` | 设置组中指定索引的值 |
| [`sortGroup`](#sortgroup) | `vartype, libvarid, sortType, playerid` | 对任意组的值排序 |
| [`sortGroupByName`](#sortgroupbyname) | `vartype, libname, sortType, playerid` | 对任意组的值排序 |

## 方法详情

### `addGroup`

`GameVM.Valuegroup:addGroup(vartype, libvarid, vartype2, libvarid2, playerid, playerid2)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libvarid`: `number` — ID
  - `vartype2`: `VARTYPE` — 参数（按实际语义填写）
  - `libvarid2`: `number` — 参数（按实际语义填写）
  - `playerid`: `number` — 玩家 Uin
  - `playerid2`: `any` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：在任意组中添加一组值。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.addGroup`））*
- **实现**：源码中调用 `self.Mini.valuegroup.addGroup`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Valuegroup:addGroup("test", 0, 0, 0, hostUin, 0)
```

### `addGroupByName`

`GameVM.Valuegroup:addGroupByName(vartype, libname, libname2, playerid, playerid2)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libname`: `string` — 参数（按实际语义填写）
  - `libname2`: `any` — 参数（按实际语义填写）
  - `playerid`: `number` — 玩家 Uin
  - `playerid2`: `any` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：在任意组中添加一组值。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.addGroup`））*
- **实现**：源码中调用 `self.Mini.valuegroup.addGroup`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Valuegroup:addGroupByName("test", "test", 0, hostUin, 0)
```

### `clearGroup`

`GameVM.Valuegroup:clearGroup(vartype, libvarid, playerid)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libvarid`: `number` — ID
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：清空任意组。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.clearGroup`））*
- **实现**：源码中调用 `self.Mini.valuegroup.clearGroup`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Valuegroup:clearGroup("test", 0, hostUin)
```

### `clearGroupByName`

`GameVM.Valuegroup:clearGroupByName(vartype, libname, playerid)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libname`: `string` — 参数（按实际语义填写）
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：清空任意组。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.clearGroup`））*
- **实现**：源码中调用 `self.Mini.valuegroup.clearGroup`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Valuegroup:clearGroupByName("test", "test", hostUin)
```

### `clearNoValue`

`GameVM.Valuegroup:clearNoValue(vartype, libvarid, playerid)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libvarid`: `number` — ID
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：从任意组删除指定编号的值。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.clearNoValue`））*
- **实现**：源码中调用 `self.Mini.valuegroup.clearNoValue`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Valuegroup:clearNoValue("test", 0, hostUin)
```

### `clearNoValueByName`

`GameVM.Valuegroup:clearNoValueByName(vartype, libname, playerid)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libname`: `string` — 参数（按实际语义填写）
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：从任意组删除指定编号的值。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.clearNoValue`））*
- **实现**：源码中调用 `self.Mini.valuegroup.clearNoValue`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Valuegroup:clearNoValueByName("test", "test", hostUin)
```

### `deleteGroup`

`GameVM.Valuegroup:deleteGroup(vartype, libvarid, vartype2, libvarid2, playerid, playerid2)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libvarid`: `number` — ID
  - `vartype2`: `VARTYPE` — 参数（按实际语义填写）
  - `libvarid2`: `number` — 参数（按实际语义填写）
  - `playerid`: `number` — 玩家 Uin
  - `playerid2`: `any` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：在任意组中删除一组值。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.deleteGroup`））*
- **实现**：源码中调用 `self.Mini.valuegroup.deleteGroup`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Valuegroup:deleteGroup("test", 0, 0, 0, hostUin, 0)
```

### `deleteGroupByName`

`GameVM.Valuegroup:deleteGroupByName(vartype, libname, libname2, playerid, playerid2)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libname`: `string` — 参数（按实际语义填写）
  - `libname2`: `any` — 参数（按实际语义填写）
  - `playerid`: `number` — 玩家 Uin
  - `playerid2`: `any` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：在任意组中删除一组值。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.deleteGroup`））*
- **实现**：源码中调用 `self.Mini.valuegroup.deleteGroup`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Valuegroup:deleteGroupByName("test", "test", 0, hostUin, 0)
```

### `deleteNoByName`

`GameVM.Valuegroup:deleteNoByName(vartype, libname, no, playerid)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libname`: `string` — 参数（按实际语义填写）
  - `no`: `any` — 参数（按实际语义填写）
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK, value:获取到的值`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：从任意组删除指定编号的值。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.deleteValueByNo`））*
- **实现**：源码中调用 `self.Mini.valuegroup.deleteValueByNo`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, value = GameVM.Valuegroup:deleteNoByName("test", "test", 0, hostUin)
print(ret, value)
```

### `deleteValue`

`GameVM.Valuegroup:deleteValue(vartype, libvarid, val, playerid)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libvarid`: `number` — ID
  - `val`: `number` — 数值
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：从任意组删除指定编号的值。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.deleteValue`））*
- **实现**：源码中调用 `self.Mini.valuegroup.deleteValue`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Valuegroup:deleteValue("test", 0, 0, hostUin)
```

### `deleteValueByName`

`GameVM.Valuegroup:deleteValueByName(vartype, libname, val, playerid)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libname`: `string` — 参数（按实际语义填写）
  - `val`: `number` — 数值
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：从任意组删除指定编号的值。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.deleteValue`））*
- **实现**：源码中调用 `self.Mini.valuegroup.deleteValue`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Valuegroup:deleteValueByName("test", "test", 0, hostUin)
```

### `deleteValueByNo`

`GameVM.Valuegroup:deleteValueByNo(vartype, libvarid, no, playerid)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libvarid`: `number` — ID
  - `no`: `any` — 参数（按实际语义填写）
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK, value:获取到的值`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：从任意组删除指定编号的值。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.deleteValueByNo`））*
- **实现**：源码中调用 `self.Mini.valuegroup.deleteValueByNo`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, value = GameVM.Valuegroup:deleteValueByNo("test", 0, 0, hostUin)
print(ret, value)
```

### `getAllGroupItem`

`GameVM.Valuegroup:getAllGroupItem(vartype, libname, playerid)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libname`: `string` — 参数（按实际语义填写）
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK ,ret:table:所有元素`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取任意组的长度。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.getAllGroupItem`））*
- **实现**：源码中调用 `self.Mini.valuegroup.getAllGroupItem`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Valuegroup:getAllGroupItem("test", "test", hostUin)
```

### `getAllObjs`

`GameVM.Valuegroup:getAllObjs(libvarid, playerid)`

- **参数**：
  - `libvarid`: `number` — ID
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取所有值。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.getAllObjs`））*
- **实现**：源码中调用 `self.Mini.valuegroup.getAllObjs`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Valuegroup:getAllObjs(0, hostUin)
```

### `getCountByValue`

`GameVM.Valuegroup:getCountByValue(vartype, libvarid, val, playerid)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libvarid`: `number` — ID
  - `val`: `number` — 数值
  - `playerid`: `number` — 玩家uin(全局数组传nil)
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取任意组种任意值的数量。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.getCountByValue`））*
- **实现**：源码中调用 `self.Mini.valuegroup.getCountByValue`。
- **对应 UGC 接口**：`ServiceEnv.Data.Array:GetCountByValue` —— 见 [`Array`](../../ugc/modules/Array.md#getcountbyvalue)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Valuegroup:getCountByValue("test", 0, 0, hostUin)
```

### `getGrouplength`

`GameVM.Valuegroup:getGrouplength(vartype, libvarid, playerid)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libvarid`: `number` — ID
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取任意组的长度。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.getGrouplength`））*
- **实现**：源码中调用 `self.Mini.valuegroup.getGrouplength`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Valuegroup:getGrouplength("test", 0, hostUin)
```

### `getGrouplengthByName`

`GameVM.Valuegroup:getGrouplengthByName(vartype, libname, playerid)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libname`: `string` — 参数（按实际语义填写）
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取任意组的长度。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.getGrouplength`））*
- **实现**：源码中调用 `self.Mini.valuegroup.getGrouplength`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Valuegroup:getGrouplengthByName("test", "test", hostUin)
```

### `getGroupNoByValue`

`GameVM.Valuegroup:getGroupNoByValue(vartype, libname, val, playerid)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libname`: `string` — 参数（按实际语义填写）
  - `val`: `number` — 数值
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取任意组种任意值的编号。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.getNoByValue`））*
- **实现**：源码中调用 `self.Mini.valuegroup.getNoByValue`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Valuegroup:getGroupNoByValue("test", "test", 0, hostUin)
```

### `getGroupRandomValue`

`GameVM.Valuegroup:getGroupRandomValue(vartype, libvarid)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libvarid`: `number` — ID
- **返回值**：`ErrorCode.OK, value:获取到的值`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取组中随机值。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.getGroupRandomValue`））*
- **实现**：源码中调用 `self.Mini.valuegroup.getGroupRandomValue`。

- **示例**：

```lua
local ret, value = GameVM.Valuegroup:getGroupRandomValue("test", 0)
print(ret, value)
```

### `getGroupValueByNo`

`GameVM.Valuegroup:getGroupValueByNo(vartype, libvarid, index, playerid)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libvarid`: `number` — ID
  - `index`: `number` — 参数（按实际语义填写）
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK, libvarid:number:变量库ID`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取组中指定索引的值。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.getGroupValueByNo`））*
- **实现**：源码中调用 `self.Mini.valuegroup.getGroupValueByNo`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, libvarid = GameVM.Valuegroup:getGroupValueByNo("test", 0, 0, hostUin)
print(ret, libvarid)
```

### `getNoByValue`

`GameVM.Valuegroup:getNoByValue(vartype, libvarid, val, playerid)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libvarid`: `number` — ID
  - `val`: `number` — 数值
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取任意组种任意值的编号。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.getNoByValue`））*
- **实现**：源码中调用 `self.Mini.valuegroup.getNoByValue`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Valuegroup:getNoByValue("test", 0, 0, hostUin)
```

### `getRandomValueByName`

`GameVM.Valuegroup:getRandomValueByName(vartype, libname, playerid)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libname`: `string` — 参数（按实际语义填写）
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK, value:获取到的值`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取组中随机值。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.getGroupRandomValue`））*
- **实现**：源码中调用 `self.Mini.valuegroup.getGroupRandomValue`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, value = GameVM.Valuegroup:getRandomValueByName("test", "test", hostUin)
print(ret, value)
```

### `getRunLibType`

`GameVM.Valuegroup:getRunLibType(libvarid)`

- **参数**：
  - `libvarid`: `number` — ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取运行变量的类型。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.getRunLibType`））*
- **实现**：源码中调用 `self.Mini.valuegroup.getRunLibType`。

- **示例**：

```lua
GameVM.Valuegroup:getRunLibType(0)
```

### `getSpcialValue`

`GameVM.Valuegroup:getSpcialValue(libvarid, type)`

- **参数**：
  - `libvarid`: `number` — ID
  - `type`: `number` — 类型/枚举
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取数值组中最大最小值。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.getSpcialValue`））*
- **实现**：源码中调用 `self.Mini.valuegroup.getSpcialValue`。

- **示例**：

```lua
GameVM.Valuegroup:getSpcialValue(0, 0)
```

### `getSpcialValueByName`

`GameVM.Valuegroup:getSpcialValueByName(libname, type, playerid)`

- **参数**：
  - `libname`: `string` — 参数（按实际语义填写）
  - `type`: `number` — 类型/枚举
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取数值组中最大最小值。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.getSpcialValue`））*
- **实现**：源码中调用 `self.Mini.valuegroup.getSpcialValue`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Valuegroup:getSpcialValueByName("test", 0, hostUin)
```

### `getTempVarid`

`GameVM.Valuegroup:getTempVarid(libvarid, playerid)`

- **参数**：
  - `libvarid`: `number` — ID
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取运行变量的类型。*（来源：GameVMConfig 底层 SS 接口定义（`Valuegroup:getRunLibType`））*
- **实现**：源码中调用 `GameVM.VarLib2:getGlobalVar`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Valuegroup:getTempVarid(0, hostUin)
```

### `getTempVaridByName`

`GameVM.Valuegroup:getTempVaridByName(vartype, libname, playerid)`

- **参数**：
  - `vartype`: `string` — 参数（按实际语义填写）
  - `libname`: `string` — 参数（按实际语义填写）
  - `playerid`: `number` — 玩家 Uin
- **返回值**（源码返回表达式）：`GameVM.VarLib2:getGlobalVarByName(vartype, libname)`；`GameVM.VarLib2:getPlayerVarByName(playerid, vartype, libname)`；`ErrorCode.FAILED`
- **说明**：获取TempVaridBy名称。*（来源：由方法名与源码调用推断）*
- **实现**：源码中调用 `GameVM.VarLib2:getGlobalVarByName`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Valuegroup:getTempVaridByName("test", "test", hostUin)
```

### `getValueCountByName`

`GameVM.Valuegroup:getValueCountByName(vartype, libname, val, playerid)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libname`: `string` — 参数（按实际语义填写）
  - `val`: `number` — 数值
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取任意组种任意值的数量。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.getCountByValue`））*
- **实现**：源码中调用 `self.Mini.valuegroup.getCountByValue`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Valuegroup:getValueCountByName("test", "test", 0, hostUin)
```

### `getValueNoByName`

`GameVM.Valuegroup:getValueNoByName(vartype, libname, index, playerid)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libname`: `string` — 参数（按实际语义填写）
  - `index`: `number` — 参数（按实际语义填写）
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK, libvarid:number:变量库ID`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取组中指定索引的值。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.getGroupValueByNo`））*
- **实现**：源码中调用 `self.Mini.valuegroup.getGroupValueByNo`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, libvarid = GameVM.Valuegroup:getValueNoByName("test", "test", 0, hostUin)
print(ret, libvarid)
```

### `hasNoByName`

`GameVM.Valuegroup:hasNoByName(vartype, libname, no, playerid)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libname`: `string` — 参数（按实际语义填写）
  - `no`: `number` — 参数（按实际语义填写）
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
  - 判断类接口：通常只返回 `ret`，`0` 表示条件成立，非 0 表示不成立/失败；UGC 上层接口会转成 boolean。
- **说明**：任意组是否有任意值。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.hasValueByNo`））*
- **实现**：源码中调用 `self.Mini.valuegroup.hasValueByNo`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret = GameVM.Valuegroup:hasNoByName("test", "test", 0, hostUin)
print(ret == ErrorCode.OK)
```

### `hasValue`

`GameVM.Valuegroup:hasValue(vartype, libvarid, val, playerid)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libvarid`: `number` — ID
  - `val`: `number` — 数值
  - `playerid`: `number` — 玩家uin(全局数组传nil)
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
  - 判断类接口：通常只返回 `ret`，`0` 表示条件成立，非 0 表示不成立/失败；UGC 上层接口会转成 boolean。
- **说明**：任意组是否有任意值。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.hasValue`））*
- **实现**：源码中调用 `self.Mini.valuegroup.hasValue`。
- **对应 UGC 接口**：`ServiceEnv.Data.Array:HasValue` —— 见 [`Array`](../../ugc/modules/Array.md#hasvalue)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret = GameVM.Valuegroup:hasValue("test", 0, 0, hostUin)
print(ret == ErrorCode.OK)
```

### `hasValueByName`

`GameVM.Valuegroup:hasValueByName(vartype, libname, val, playerid)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libname`: `string` — 参数（按实际语义填写）
  - `val`: `number` — 数值
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
  - 判断类接口：通常只返回 `ret`，`0` 表示条件成立，非 0 表示不成立/失败；UGC 上层接口会转成 boolean。
- **说明**：任意组是否有任意值。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.hasValue`））*
- **实现**：源码中调用 `self.Mini.valuegroup.hasValue`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret = GameVM.Valuegroup:hasValueByName("test", "test", 0, hostUin)
print(ret == ErrorCode.OK)
```

### `hasValueByNo`

`GameVM.Valuegroup:hasValueByNo(vartype, libvarid, no, playerid)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libvarid`: `number` — ID
  - `no`: `number` — 参数（按实际语义填写）
  - `playerid`: `number` — 玩家uin(全局数组传nil)
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
  - 判断类接口：通常只返回 `ret`，`0` 表示条件成立，非 0 表示不成立/失败；UGC 上层接口会转成 boolean。
- **说明**：任意组是否有任意值。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.hasValueByNo`））*
- **实现**：源码中调用 `self.Mini.valuegroup.hasValueByNo`。
- **对应 UGC 接口**：`ServiceEnv.Data.Array:HasValueByNo` —— 见 [`Array`](../../ugc/modules/Array.md#hasvaluebyno)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret = GameVM.Valuegroup:hasValueByNo("test", 0, 0, hostUin)
print(ret == ErrorCode.OK)
```

### `insertAnyValue`

`GameVM.Valuegroup:insertAnyValue(vartype, libvarid, no, val, playerid)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libvarid`: `number` — ID
  - `no`: `any` — 参数（按实际语义填写）
  - `val`: `number` — 数值
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK, value:获取到的值`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：在任意组插入任意值。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.insertAnyValue`））*
- **实现**：源码中调用 `self.Mini.valuegroup.insertAnyValue`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, value = GameVM.Valuegroup:insertAnyValue("test", 0, 0, 0, hostUin)
print(ret, value)
```

### `insertGroup`

`GameVM.Valuegroup:insertGroup(vartype, libvarid, no, vartype2, libvarid2, playerid, playerid2)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libvarid`: `number` — ID
  - `no`: `number` — 参数（按实际语义填写）
  - `vartype2`: `VARTYPE` — 参数（按实际语义填写）
  - `libvarid2`: `number` — 参数（按实际语义填写）
  - `playerid`: `number` — 玩家 Uin
  - `playerid2`: `any` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：在任意组插入一组值。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.insertGroup`））*
- **实现**：源码中调用 `self.Mini.valuegroup.insertGroup`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Valuegroup:insertGroup("test", 0, 0, 0, 0, hostUin, 0)
```

### `insertGroupByName`

`GameVM.Valuegroup:insertGroupByName(vartype, libname, no, libname2, playerid, playerid2)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libname`: `string` — 参数（按实际语义填写）
  - `no`: `number` — 参数（按实际语义填写）
  - `libname2`: `any` — 参数（按实际语义填写）
  - `playerid`: `number` — 玩家 Uin
  - `playerid2`: `any` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：在任意组插入一组值。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.insertGroup`））*
- **实现**：源码中调用 `self.Mini.valuegroup.insertGroup`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Valuegroup:insertGroupByName("test", "test", 0, 0, hostUin, 0)
```

### `insertInGroup`

`GameVM.Valuegroup:insertInGroup(vartype, libvarid, value, playerid)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libvarid`: `number` — ID
  - `value`: `number` — 数值
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：添加任意值到任意组。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.insertInGroup`））*
- **实现**：源码中调用 `self.Mini.valuegroup.insertInGroup`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Valuegroup:insertInGroup("test", 0, 0, hostUin)
```

### `insertInGroupByName`

`GameVM.Valuegroup:insertInGroupByName(vartype, libname, value, playerid)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libname`: `string` — 参数（按实际语义填写）
  - `value`: `number` — 数值
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：添加任意值到任意组。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.insertInGroup`））*
- **实现**：源码中调用 `self.Mini.valuegroup.insertInGroup`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Valuegroup:insertInGroupByName("test", "test", 0, hostUin)
```

### `insertValueByName`

`GameVM.Valuegroup:insertValueByName(vartype, libname, no, val, playerid)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libname`: `string` — 参数（按实际语义填写）
  - `no`: `any` — 参数（按实际语义填写）
  - `val`: `number` — 数值
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK, value:获取到的值`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：在任意组插入任意值。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.insertAnyValue`））*
- **实现**：源码中调用 `self.Mini.valuegroup.insertAnyValue`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, value = GameVM.Valuegroup:insertValueByName("test", "test", 0, 0, hostUin)
print(ret, value)
```

### `removeGroup`

`GameVM.Valuegroup:removeGroup(vartype, libvarid, vartype2, libvarid2, playerid, playerid2)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libvarid`: `number` — ID
  - `vartype2`: `VARTYPE` — 参数（按实际语义填写）
  - `libvarid2`: `number` — 参数（按实际语义填写）
  - `playerid`: `number` — 玩家 Uin
  - `playerid2`: `any` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：在任意组中将一组值设为空值。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.removeGroup`））*
- **实现**：源码中调用 `self.Mini.valuegroup.removeGroup`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Valuegroup:removeGroup("test", 0, 0, 0, hostUin, 0)
```

### `removeGroupByName`

`GameVM.Valuegroup:removeGroupByName(vartype, libname, libname2, playerid, playerid2)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libname`: `string` — 参数（按实际语义填写）
  - `libname2`: `any` — 参数（按实际语义填写）
  - `playerid`: `number` — 玩家 Uin
  - `playerid2`: `any` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：在任意组中将一组值设为空值。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.removeGroup`））*
- **实现**：源码中调用 `self.Mini.valuegroup.removeGroup`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Valuegroup:removeGroupByName("test", "test", 0, hostUin, 0)
```

### `removeValueByIndex`

`GameVM.Valuegroup:removeValueByIndex(vartype, libvarid, indx, playerid)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libvarid`: `number` — ID
  - `indx`: `number` — 参数（按实际语义填写）
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：从任意组移除指定编号的值。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.removeValueByIndex`））*
- **实现**：源码中调用 `self.Mini.valuegroup.removeValueByIndex`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Valuegroup:removeValueByIndex("test", 0, 0, hostUin)
```

### `removeValueByName`

`GameVM.Valuegroup:removeValueByName(vartype, libname, value, playerid)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libname`: `string` — 参数（按实际语义填写）
  - `value`: `number` — 数值
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：从任意组移除任意值。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.removeValueByValue`））*
- **实现**：源码中调用 `self.Mini.valuegroup.removeValueByValue`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Valuegroup:removeValueByName("test", "test", 0, hostUin)
```

### `removeValueByValue`

`GameVM.Valuegroup:removeValueByValue(vartype, libvarid, value, playerid)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libvarid`: `number` — ID
  - `value`: `number` — 数值
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：从任意组移除任意值。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.removeValueByValue`））*
- **实现**：源码中调用 `self.Mini.valuegroup.removeValueByValue`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Valuegroup:removeValueByValue("test", 0, 0, hostUin)
```

### `removeValueIndexByName`

`GameVM.Valuegroup:removeValueIndexByName(vartype, libname, indx, playerid)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libname`: `string` — 参数（按实际语义填写）
  - `indx`: `number` — 参数（按实际语义填写）
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：从任意组移除指定编号的值。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.removeValueByIndex`））*
- **实现**：源码中调用 `self.Mini.valuegroup.removeValueByIndex`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Valuegroup:removeValueIndexByName("test", "test", 0, hostUin)
```

### `replaceValue`

`GameVM.Valuegroup:replaceValue(vartype, libvarid, oldval, newval, playerid)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libvarid`: `number` — ID
  - `oldval`: `any` — 参数（按实际语义填写）
  - `newval`: `any` — 参数（按实际语义填写）
  - `playerid`: `number` — 玩家uin(全局数组传nil)
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：替换任意组中的任意值。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.replaceValue`））*
- **实现**：源码中调用 `self.Mini.valuegroup.replaceValue`。
- **对应 UGC 接口**：`ServiceEnv.Data.Array:ReplaceValue` —— 见 [`Array`](../../ugc/modules/Array.md#replacevalue)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Valuegroup:replaceValue("test", 0, 0, 0, hostUin)
```

### `replaceValueByName`

`GameVM.Valuegroup:replaceValueByName(vartype, libname, oldval, newval, playerid)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libname`: `string` — 参数（按实际语义填写）
  - `oldval`: `any` — 参数（按实际语义填写）
  - `newval`: `any` — 参数（按实际语义填写）
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：替换任意组中的任意值。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.replaceValue`））*
- **实现**：源码中调用 `self.Mini.valuegroup.replaceValue`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Valuegroup:replaceValueByName("test", "test", 0, 0, hostUin)
```

### `setGroupValueByNo`

`GameVM.Valuegroup:setGroupValueByNo(vartype, libvarid, index, value, playerid)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libvarid`: `number` — ID
  - `index`: `number` — 参数（按实际语义填写）
  - `value`: `number` — 数值
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置组中指定索引的值。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.setGroupValueByNo`））*
- **实现**：源码中调用 `self.Mini.valuegroup.setGroupValueByNo`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Valuegroup:setGroupValueByNo("test", 0, 0, 0, hostUin)
```

### `setValueNoByName`

`GameVM.Valuegroup:setValueNoByName(vartype, libname, index, value, playerid)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libname`: `string` — 参数（按实际语义填写）
  - `index`: `number` — 参数（按实际语义填写）
  - `value`: `number` — 数值
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置组中指定索引的值。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.setGroupValueByNo`））*
- **实现**：源码中调用 `self.Mini.valuegroup.setGroupValueByNo`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Valuegroup:setValueNoByName("test", "test", 0, 0, hostUin)
```

### `sortGroup`

`GameVM.Valuegroup:sortGroup(vartype, libvarid, sortType, playerid)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libvarid`: `number` — ID
  - `sortType`: `any` — 参数（按实际语义填写）
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：对任意组的值排序。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.sortGroup`））*
- **实现**：源码中调用 `self.Mini.valuegroup.sortGroup`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Valuegroup:sortGroup("test", 0, 0, hostUin)
```

### `sortGroupByName`

`GameVM.Valuegroup:sortGroupByName(vartype, libname, sortType, playerid)`

- **参数**：
  - `vartype`: `VARTYPE` — 参数（按实际语义填写）
  - `libname`: `string` — 参数（按实际语义填写）
  - `sortType`: `any` — 参数（按实际语义填写）
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：对任意组的值排序。*（来源：GameVMConfig 底层 SS 接口定义（`valuegroup.sortGroup`））*
- **实现**：源码中调用 `self.Mini.valuegroup.sortGroup`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Valuegroup:sortGroupByName("test", "test", 0, hostUin)
```

