# Buff 增益接口

> **realG 环境调用方式**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。
> 在 realG 中，请把调用前缀 `Buff:` 替换为 `ServiceEnv.Buff:`（推荐，带框架包装与限频/日志）；也可用未包装的 `Service.Buff:`。
> 方法签名末尾的参数列表、返回值、说明与示例均保持官方 UGC 环境写法，参数语义不变。

---


> 本页方法**签名以 3.0 引擎源码 `services/Buff.lua` 为准**；**说明优先采用官方 Wiki**，官方未收录的接口由源码推断生成。
> **调用前缀**：`Buff` （即源码中的 `local Buff = {}` 类）。
> 说明来源约定：标注「（来源：官方 Wiki）」的为官方文档原文；标注「由源码推断」的为基于引擎源码的推断，请以游戏内实际表现为准。

本类共提取 **18** 个公开方法（其中 **12** 个有官方 Wiki 说明）。

> API 可用性（DevApiCfg）：可调用 **12** ｜ 🔒 仅 services **6** ｜ 🚫 未登记 **0**。
> 调用限制（DevApiCfg）：🔐 白名单 **0** ｜ ⏱ 限频 **0** ｜ 🔁 同步参数/重发 **0**（逐条写在每个接口的「调用限制」里）。
> 标记说明：**无标记** = 登记于 `devServices`，组件脚本可直接调用；🔒 = 仅在 `services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）；🚫 = `services` / `devServices` 均未登记；🔐 = 带 `[DevApiRType.WhiteList]` 白名单限制（需命中白名单才可调用）；⏱ = 带 `TimeLimit` / `Uin_TimeLimit` 限频。标记可叠加，如 `🔒🔐`、`🔐⏱`。

## 方法列表

| 方法 | 简介 |
| --- | --- |
| [HasBuff](#hasbuff) | 📘 判断对象身上是否有指定效果 |
| [GetBuffCfgId](#getbuffcfgid) 🔒 | 💡 获取Buff配置ID |
| [GetBuffDefDesc](#getbuffdefdesc) | 📘 获取状态效果的描述 |
| [GetBuffDefName](#getbuffdefname) | 📘 获取状态效果的名称 |
| [GetBuffDefTicks](#getbuffdefticks) 🔒 | 💡 获取Buff定义刻数 |
| [GetBuffIdAndLv](#getbuffidandlv) 🔒 | 💡 获取Buff的ID和等级(LV) |
| [GetBuffLeftTime](#getbufflefttime) | 📘 获取对象身上指定效果的剩余时间 |
| [GetBuffList](#getbufflist) | 📘 获取对象身上所有效果的列表 |
| [GetBuffName](#getbuffname) 🔒 | 💡 获取对象身上指定Buff的名称 |
| [GetBuffNumByBuffid](#getbuffnumbybuffid) | 📘 获取对象身上指定效果的数量 |
| [GetToCBuffId](#gettocbuffid) 🔒 | 💡 获取面向 C 端（客户端）的BuffID |
| [AddBuff](#addbuff) | 📘 给对象附加指定效果 |
| [ClearAllBadBuff](#clearallbadbuff) | 📘 为对象清除所有负面效果 |
| [ClearAllBuff](#clearallbuff) | 📘 给对象清除所有效果 |
| [ClearAllGoodBuff](#clearallgoodbuff) | 📘 为对象清除所有有益效果 |
| [RemoveBuff](#removebuff) | 📘 给对象移除指定效果 |
| [RefreshAllBuffTick](#refreshallbufftick) 🔒 | 💡 刷新对象身上全部Buff刻数 |
| [ReplaceBuff](#replacebuff) | 📘 将对象身上的源状态替换为目标状态（保持数量一致） |

## 详细接口

## HasBuff [​](#hasbuff)

`Buff:HasBuff(objid, buffid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID
  - buffid: [**`number / string`**](../enums.md#lua_type) 效果ID

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否有该效果

- 该方法的其他说明：
  判断对象身上是否有指定效果  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isHasBuff = Buff:HasBuff(playerId, 4001)
```


## GetBuffCfgId [​](#getbuffcfgid)

`Buff:GetBuffCfgId(buffid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - buffid: [**`number`**](../enums.md#lua_type) Buff ID（数字）或资源ID字符串

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 返回获取到的Buff配置ID（类型：number）

- 该方法的其他说明：
  获取Buff配置ID。传入数字时直接返回该值；传入字符串时经 Mod:GetCfgIdByAssetId 解析为配置ID。其它类型返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取Buff配置ID
    local result = Buff:GetBuffCfgId(4001)
    print(result)
```

**说明**

获取 Buff 配置ID：传入数字时直接返回；传入字符串时经 `Mod:GetCfgIdByAssetId(buffid)` 解析为配置ID。

```lua
local cfgId = Buff:GetBuffCfgId("r5_7483041204932402166_23045")
```

> ⚠️ 未登记于 DevApiCfg；其它类型返回 nil。


## GetBuffDefDesc [​](#getbuffdefdesc)

`Buff:GetBuffDefDesc(buffid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - buffid: [**`number / string`**](../enums.md#lua_type) 效果ID

- 返回值及类型：
  - value: [**`string`**](../enums.md#lua_type) 状态效果描述

- 该方法的其他说明：
  获取状态效果的描述  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local desc = Buff:GetBuffDefDesc(4001)
```


## GetBuffDefName [​](#getbuffdefname)

`Buff:GetBuffDefName(buffid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - buffid: [**`number / string`**](../enums.md#lua_type) 效果ID

- 返回值及类型：
  - name: [**`string`**](../enums.md#lua_type) 效果名称

- 该方法的其他说明：
  获取状态效果的名称  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local name = Buff:GetBuffDefName(4001)
```


## GetBuffDefTicks [​](#getbuffdefticks)

`Buff:GetBuffDefTicks(buffid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - buffid: [**`number`**](../enums.md#lua_type) Buff ID（数字）或资源ID字符串

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) Buff 定义的持续刻(ticks)数；读取失败无返回值

- 该方法的其他说明：
  获取Buff定义刻数。经 buffApi:GetBuffDefTicks 按配置ID读取该Buff定义的持续刻(ticks)数，读取成功(ErrorCode.OK)返回刻数，否则无返回值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取Buff定义刻数
    local result = Buff:GetBuffDefTicks(4001)
    print(result)
```

**说明**

获取 Buff 定义刻（`ticks`）数：经 `buffApi:GetBuffDefTicks(id)` 按配置ID读取，读取成功（`ErrorCode.OK`）返回刻数。

```lua
local ticks = Buff:GetBuffDefTicks(4001)
```

> ⚠️ 未登记于 DevApiCfg；`buffApi` 未初始化或读取失败时无返回值（nil）。


## GetBuffIdAndLv [​](#getbuffidandlv)

`Buff:GetBuffIdAndLv(buffid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - buffid: [**`number`**](../enums.md#lua_type) Buff ID（数字）或资源ID字符串

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 多返回值：Buff 的 toC ID 与等级 lv（自定义状态等级固定为 1）；配置无效返回 nil

- 该方法的其他说明：
  获取Buff的ID和等级(LV)。先经 GetBuffCfgId 得配置ID；自定义状态(CustomStatus) 返回 id 与固定等级 1；否则按 id 除以 1000 取整得 toC ID、id 对 1000 取模得等级，返回「ID, 等级」两个值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取Buff的ID和等级(LV)
    local result = Buff:GetBuffIdAndLv(4001)
    print(result)
```

**说明**

获取 Buff 的 ID 和等级（lv）。先经 `GetBuffCfgId` 得配置ID：

| 情形 | 返回 |
| --- | --- |
| 自定义状态（CustomStatus） | `id, 1`（等级固定为 1） |
| 普通状态 | `math.floor(id / 1000), id % 1000` |

> ⚠️ 未登记于 DevApiCfg；返回**两个值**（ID, 等级），配置无效时返回 nil。


## GetBuffLeftTime [​](#getbufflefttime)

`Buff:GetBuffLeftTime(objid, buffid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID
  - buffid: [**`number / string`**](../enums.md#lua_type) 效果ID

- 返回值及类型：
  - num: [**`number`**](../enums.md#lua_type) 剩余时间(秒，0表示永久)

- 该方法的其他说明：
  获取对象身上指定效果的剩余时间  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local time = Buff:GetBuffLeftTime(playerId, 4001)
```


## GetBuffList [​](#getbufflist)

`Buff:GetBuffList(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID

- 返回值及类型：
  - num: [**`number`**](../enums.md#lua_type) 效果数量
  - ids: [**`table`**](../enums.md#lua_type) 效果ID数组

- 返回表字段：

  返回两个值：Buff 数量 + BuffID 数组：

  | 下标 | 类型 | 说明 |
  | --- | --- | --- |
  | `[1..n]` | number | Buff 配置 ID（自定义状态为资源 ID） |

  ```lua
  local num, ids = Buff:GetBuffList(Player:GetHostUin())
  ```

- 该方法的其他说明：
  获取对象身上所有效果的列表  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()
local num, ids = Buff:GetBuffList(playerid)

print("Buff 数量:", num)

if ids then
    for _, id in ipairs(ids) do
        print("BuffID:", id)
    end
end
```


## GetBuffName [​](#getbuffname)

`Buff:GetBuffName(objid, buffid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象 ID
  - buffid: [**`number`**](../enums.md#lua_type) Buff ID（数字或资源ID字符串）

- 返回值及类型：
  - result: [**`string`**](../enums.md#lua_type) 指定Buff的名称；对象不存在或无该Buff返回 nil

- 该方法的其他说明：
  获取对象身上指定Buff的名称。先经 GetToCBuffId 归一配置ID，再取该对象身上该Buff的信息(GetBuffInfo)，返回其定义(def)的 Name；对象不存在、无该Buff或 objid 非法时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取对象身上指定Buff的名称
    local result = Buff:GetBuffName(Player:GetHostUin(), 4001)
    print(result)
```

**说明**

获取对象身上指定 Buff 的名称：先经 `GetToCBuffId` 归一配置ID，再经 `GetBuffInfo(objid, id)` 取该 Buff 信息，返回其定义 `def.Name`。

**参数说明**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `objid` | number | 对象 ID |
| `buffid` | number | Buff ID（数字或资源ID字符串） |

```lua
local name = Buff:GetBuffName(Player:GetHostUin(), 4001)
```

> ⚠️ 未登记于 DevApiCfg；对象不存在、身上无该 Buff 或 objid 非法时返回 nil。


## GetBuffNumByBuffid [​](#getbuffnumbybuffid)

`Buff:GetBuffNumByBuffid(objid, buffid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID
  - buffid: [**`number / string`**](../enums.md#lua_type) 效果ID

- 返回值及类型：
  - num: [**`number`**](../enums.md#lua_type) 效果数量

- 该方法的其他说明：
  获取对象身上指定效果的数量  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local num = Buff:GetBuffNumByBuffid(playerId,4001)

print("num = ",num)
```


## GetToCBuffId [​](#gettocbuffid)

`Buff:GetToCBuffId(buffid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - buffid: [**`number`**](../enums.md#lua_type) Buff ID（数字）或资源ID字符串

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 返回获取到的CBuffID（类型：number）

- 该方法的其他说明：
  获取面向 C 端（客户端）的BuffID。先经 GetBuffCfgId 得配置ID；若为自定义状态则原样返回该ID，否则按 id 除以 1000 取整返回 toC ID。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取面向 C 端（客户端）的BuffID
    local result = Buff:GetToCBuffId(4001)
    print(result)
```

**说明**

获取面向 C 端（客户端）的 Buff ID：先经 `GetBuffCfgId` 得配置ID；自定义状态原样返回该ID，否则返回 `math.floor(id / 1000)`。

```lua
local tocId = Buff:GetToCBuffId(4001)
```

> ⚠️ 未登记于 DevApiCfg。


## AddBuff [​](#addbuff)

`Buff:AddBuff(objid, buffid, customticks)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID
  - buffid: [**`number / string`**](../enums.md#lua_type) 效果ID
  - customticks: [**`number`**](../enums.md#lua_type) 效果持续时间(-1表示默认配置，0表示无限)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  给对象附加指定效果  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

-- customticks 单位为秒（内部 ×20 换算 tick），传 nil 表示用配置默认时长
if Buff:AddBuff(playerid, 4001, 10) then
    print("Buff 剩余时间:", Buff:GetBuffLeftTime(playerid, 4001))
end
```


## ClearAllBadBuff [​](#clearallbadbuff)

`Buff:ClearAllBadBuff(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  为对象清除所有负面效果  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = Buff:ClearAllBadBuff(playerId)
```


## ClearAllBuff [​](#clearallbuff)

`Buff:ClearAllBuff(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  给对象清除所有效果  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = Buff:ClearAllBuff(playerId)
```


## ClearAllGoodBuff [​](#clearallgoodbuff)

`Buff:ClearAllGoodBuff(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  为对象清除所有有益效果  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSuccess = Buff:ClearAllGoodBuff(playerId)
```


## RemoveBuff [​](#removebuff)

`Buff:RemoveBuff(objid, buffid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID
  - buffid: [**`number / string`**](../enums.md#lua_type) 效果ID

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  给对象移除指定效果  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isRemoveSuccess = Buff:RemoveBuff(playerId, "r5_7483041204932402166_23045")
```


## RefreshAllBuffTick [​](#refreshallbufftick)

`Buff:RefreshAllBuffTick(objid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象 ID

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回全部Buff刻数（类型：boolean）

- 该方法的其他说明：
  刷新对象身上全部Buff刻数。经 Service.Actor:GetActorByObjid 取到角色后调用其 getLivingAttrib():RefreshAllBuffTick()，成功返回 true；buffApi 未初始化、objid 为空或角色不存在时返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 刷新对象身上全部Buff刻数
    local result = Buff:RefreshAllBuffTick(Player:GetHostUin())
    print(result)
```

**说明**

刷新对象身上全部 Buff 的刻（`ticks`）数：经 `Service.Actor:GetActorByObjid(objid)` 取到角色后调用其 `getLivingAttrib():RefreshAllBuffTick()`。

```lua
local ok = Buff:RefreshAllBuffTick(Player:GetHostUin())
```

> ⚠️ 未登记于 DevApiCfg；`buffApi` 未初始化、objid 为空或角色不存在时返回 false。


## ReplaceBuff [​](#replacebuff)

`Buff:ReplaceBuff(objid, buffsrc, buffdst, customticks)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID
  - buffsrc: [**`number / string`**](../enums.md#lua_type) 源状态ID
  - buffdst: [**`number / string`**](../enums.md#lua_type) 目标状态ID
  - customticks: [**`number`**](../enums.md#lua_type) 持续时间(默认-1)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  将对象身上的源状态替换为目标状态（保持数量一致）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

-- 把身上的 4001 全部替换为 4002，持续 10 秒
local ok = Buff:ReplaceBuff(playerid, 4001, 4002, 10)
print("替换结果:", ok)
```
