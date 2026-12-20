# GameVM.VarLib2 — 变量库

> realG 访问路径：`GameVM.VarLib2`；源码：`luascript/ugc/logic/api/variablelib2.lua`。

变量库的读取/设置/监听。

- 官方 UGC 模块：`ServiceEnv.Data` → [`ugc/modules/Data.md`](../../ugc/modules/Data.md)

## 调用方式

```lua
local VarLib2 = GameVM.VarLib2
-- 之后用 VarLib2:方法名(参数) 调用
```

- 方法名以 lowCamelCase 为主（个别历史方法为 PascalCase），与 UGC 上层的 PascalCase 命名不同。
- `GameVM` 在触发/逻辑 VM 初始化后可用；若为 `nil`，说明当前运行环境尚未初始化触发器 VM。
- 也可用 `require("luascript.ugc.logic.api.<file>").new()` 创建独立实例，但一般直接使用 `GameVM.<Module>` 单例。

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`doPackBluePrint`](#dopackblueprint) | `playerid, vartype, libvarname, x, y, z, x2, y2, z2` | 执行背包蓝图。 |
| [`findGlobalLibvaridByName`](#findgloballibvaridbyname) | `vartype, libvarname` | 通过变量名查找变量库ID |
| [`findPlayerLibvaridByName`](#findplayerlibvaridbyname) | `vartype, libvarname` | 通过变量名查找变量库ID |
| [`getGlobalVar`](#getglobalvar) | `libvarid` | 获取变量库变量 |
| [`getGlobalVarByName`](#getglobalvarbyname) | `vartype, libvarname` | 获取GlobalVarBy名称 |
| [`getPlayerVar`](#getplayervar) | `playerid, libvarid` | 获取变量库变量 |
| [`getPlayerVarByName`](#getplayervarbyname) | `playerid, vartype, libvarname` | 获取玩家VarBy名称 |
| [`replaceAllLibvarCreatures`](#replacealllibvarcreatures) | `objSrc, objDes` | 将生物和生物组变量==objSrc的 全部修改成 objDes |
| [`setGlobalVar`](#setglobalvar) | `libvarid, val` | 设置变量库变量 |
| [`setGlobalVarByName`](#setglobalvarbyname) | `vartype, libvarname, val` | 设置GlobalVarBy名称 |
| [`setPlayerVar`](#setplayervar) | `playerid, libvarid, val` | 设置变量库变量 |
| [`setPlayerVarByName`](#setplayervarbyname) | `playerid, vartype, libvarname, val` | 设置玩家VarBy名称 |

## 方法详情

### `doPackBluePrint`

`GameVM.VarLib2:doPackBluePrint(playerid, vartype, libvarname, x, y, z, x2, y2, z2)`

- **参数**：
  - `playerid`: `number` — 对象id(迷你号/实体id)
  - `vartype`: `string` — 参数（按实际语义填写）
  - `libvarname`: `any` — 参数（按实际语义填写）
  - `x`: `number` — 坐标分量
  - `y`: `number` — 坐标分量
  - `z`: `number` — 坐标分量
  - `x2`: `number` — 坐标分量
  - `y2`: `number` — 坐标分量
  - `z2`: `number` — 坐标分量
- **返回值**（参考 UGC 上层接口）：
  - `result`: `boolean` — 返回背包蓝图（类型：boolean）
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：执行背包蓝图。*（来源：UGC 官方接口 `Data.DoPackBluePrint` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.varlib2.doPackBluePrint`。
- **对应 UGC 接口**：`ServiceEnv.Data:DoPackBluePrint` —— 见 [`Data`](../../ugc/modules/Data.md#dopackblueprint)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, result = GameVM.VarLib2:doPackBluePrint(hostUin, "test", 0, 0, 64, 0, 0, 0, 0)
print(ret, result)
```

### `findGlobalLibvaridByName`

`GameVM.VarLib2:findGlobalLibvaridByName(vartype, libvarname)`

- **参数**：
  - `vartype`: `number` — 参数（按实际语义填写）
  - `libvarname`: `string` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK, libvarid:number:变量库ID`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：通过变量名查找变量库ID。*（来源：GameVMConfig 底层 SS 接口定义（`varlib2.findLibvaridByName`））*
- **实现**：源码中调用 `self.Mini.varlib2.findLibvaridByName`。

- **示例**：

```lua
local ret, libvarid = GameVM.VarLib2:findGlobalLibvaridByName("test", 0)
print(ret, libvarid)
```

### `findPlayerLibvaridByName`

`GameVM.VarLib2:findPlayerLibvaridByName(vartype, libvarname)`

- **参数**：
  - `vartype`: `number` — 参数（按实际语义填写）
  - `libvarname`: `string` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK, libvarid:number:变量库ID`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：通过变量名查找变量库ID。*（来源：GameVMConfig 底层 SS 接口定义（`varlib2.findLibvaridByName`））*
- **实现**：源码中调用 `self.Mini.varlib2.findLibvaridByName`。

- **示例**：

```lua
local ret, libvarid = GameVM.VarLib2:findPlayerLibvaridByName("test", 0)
print(ret, libvarid)
```

### `getGlobalVar`

`GameVM.VarLib2:getGlobalVar(libvarid)`

- **参数**：
  - `libvarid`: `number` — ID
- **返回值**：`ErrorCode.OK, val`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取变量库变量。*（来源：GameVMConfig 底层 SS 接口定义（`varlib2.getLibVar`））*
- **实现**：源码中调用 `self.Mini.varlib2.getLibVar`。

- **示例**：

```lua
local ret, val = GameVM.VarLib2:getGlobalVar(0)
print(ret, val)
```

### `getGlobalVarByName`

`GameVM.VarLib2:getGlobalVarByName(vartype, libvarname)`

- **参数**：
  - `vartype`: `string` — 参数（按实际语义填写）
  - `libvarname`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`self:getGlobalVar(libvarid)`；`ErrorCode.FAILED`
- **说明**：获取GlobalVarBy名称。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.VarLib2:getGlobalVarByName("test", 0)
```

### `getPlayerVar`

`GameVM.VarLib2:getPlayerVar(playerid, libvarid)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `libvarid`: `number` — ID
- **返回值**：`ErrorCode.OK, val`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取变量库变量。*（来源：GameVMConfig 底层 SS 接口定义（`varlib2.getLibVar`））*
- **实现**：源码中调用 `self.Mini.varlib2.getLibVar`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, val = GameVM.VarLib2:getPlayerVar(hostUin, 0)
print(ret, val)
```

### `getPlayerVarByName`

`GameVM.VarLib2:getPlayerVarByName(playerid, vartype, libvarname)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `vartype`: `string` — 参数（按实际语义填写）
  - `libvarname`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`self:getPlayerVar(playerid, libvarid)`；`ErrorCode.FAILED`
- **说明**：获取玩家VarBy名称。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.VarLib2:getPlayerVarByName(hostUin, "test", 0)
```

### `replaceAllLibvarCreatures`

`GameVM.VarLib2:replaceAllLibvarCreatures(objSrc, objDes)`

- **参数**：
  - `objSrc`: `any` — 参数（按实际语义填写）
  - `objDes`: `any` — 参数（按实际语义填写）
- **返回值**：` ErrorCode.OK, libvarid:number:变量库ID`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：将生物和生物组变量==objSrc的 全部修改成 objDes。*（来源：GameVMConfig 底层 SS 接口定义（`varlib2.replaceAllLibvarCreatures`））*
- **实现**：源码中调用 `self.Mini.varlib2.replaceAllLibvarCreatures`。

- **示例**：

```lua
local ret, libvarid = GameVM.VarLib2:replaceAllLibvarCreatures(0, 0)
print(ret, libvarid)
```

### `setGlobalVar`

`GameVM.VarLib2:setGlobalVar(libvarid, val)`

- **参数**：
  - `libvarid`: `number` — ID
  - `val`: `number` — 数值
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置变量库变量。*（来源：GameVMConfig 底层 SS 接口定义（`varlib2.setLibVar`））*
- **实现**：源码中调用 `self.Mini.varlib2.setLibVar`。

- **示例**：

```lua
GameVM.VarLib2:setGlobalVar(0, 0)
```

### `setGlobalVarByName`

`GameVM.VarLib2:setGlobalVarByName(vartype, libvarname, val)`

- **参数**：
  - `vartype`: `string` — 参数（按实际语义填写）
  - `libvarname`: `any` — 参数（按实际语义填写）
  - `val`: `number` — 数值
- **返回值**（源码返回表达式）：`self:setGlobalVar(libvarid, val)`；`ErrorCode.FAILED`
- **说明**：设置GlobalVarBy名称。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.VarLib2:setGlobalVarByName("test", 0, 0)
```

### `setPlayerVar`

`GameVM.VarLib2:setPlayerVar(playerid, libvarid, val)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `libvarid`: `number` — ID
  - `val`: `number` — 数值
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置变量库变量。*（来源：GameVMConfig 底层 SS 接口定义（`varlib2.setLibVar`））*
- **实现**：源码中调用 `self.Mini.varlib2.setLibVar`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.VarLib2:setPlayerVar(hostUin, 0, 0)
```

### `setPlayerVarByName`

`GameVM.VarLib2:setPlayerVarByName(playerid, vartype, libvarname, val)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `vartype`: `string` — 参数（按实际语义填写）
  - `libvarname`: `any` — 参数（按实际语义填写）
  - `val`: `number` — 数值
- **返回值**（源码返回表达式）：`self:setPlayerVar(playerid, libvarid, val)`；`ErrorCode.FAILED`
- **说明**：设置玩家VarBy名称。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.VarLib2:setPlayerVarByName(hostUin, "test", 0, 0)
```

