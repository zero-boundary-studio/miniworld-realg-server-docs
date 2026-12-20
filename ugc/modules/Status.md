# Status 状态接口

> **realG 环境调用方式**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。
> 在 realG 中，请把调用前缀 `Status:` 替换为 `ServiceEnv.Status:`（推荐，带框架包装与限频/日志）；也可用未包装的 `Service.Status:`。
> 方法签名末尾的参数列表、返回值、说明与示例均保持官方 UGC 环境写法，参数语义不变。

---


> 本页方法**签名以 3.0 引擎源码 `services/Status.lua` 为准**；**说明优先采用官方 Wiki**，官方未收录的接口由源码推断生成。
> **调用前缀**：`Status` （即源码中的 `local Status = {}` 类）。
> 说明来源约定：标注「（来源：官方 Wiki）」的为官方文档原文；标注「由源码推断」的为基于引擎源码的推断，请以游戏内实际表现为准。

本类共提取 **19** 个公开方法（其中 **0** 个有官方 Wiki 说明）。

> API 可用性（DevApiCfg）：可调用 **0** ｜ 🔒 仅 services **19** ｜ 🚫 未登记 **0**。
> 调用限制（DevApiCfg）：🔐 白名单 **0** ｜ ⏱ 限频 **0** ｜ 🔁 同步参数/重发 **0**（逐条写在每个接口的「调用限制」里）。
> 标记说明：**无标记** = 登记于 `devServices`，组件脚本可直接调用；🔒 = 仅在 `services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）；🚫 = `services` / `devServices` 均未登记；🔐 = 带 `[DevApiRType.WhiteList]` 白名单限制（需命中白名单才可调用）；⏱ = 带 `TimeLimit` / `Uin_TimeLimit` 限频。标记可叠加，如 `🔒🔐`、`🔐⏱`。

## 方法列表

| 方法 | 简介 |
| --- | --- |
| [HasBuff](#hasbuff) 🔒 | 💡 判定对象身上是否拥有指定Buff |
| [GetBuffCfg](#getbuffcfg) 🔒 | 💡 获取Buff的配置ID |
| [GetBuffData](#getbuffdata) 🔒 | 💡 解析Buff标识为ID和等级 |
| [GetBuffDefDesc](#getbuffdefdesc) 🔒 | 💡 获取Buff定义的描述 |
| [GetBuffDefLevel](#getbuffdeflevel) 🔒 | 💡 获取Buff定义的等级 |
| [GetBuffDefName](#getbuffdefname) 🔒 | 💡 获取Buff定义的名称 |
| [GetBuffDefTicks](#getbuffdefticks) 🔒 | 💡 获取Buff定义的持续刻数 |
| [GetBuffIndex](#getbuffindex) 🔒 | 💡 获取对象身上指定Buff的序号 |
| [GetBuffLeftTime](#getbufflefttime) 🔒 | 💡 获取对象身上指定Buff的剩余时间（秒） |
| [GetBuffList](#getbufflist) 🔒 | 💡 获取对象身上的Buff列表 |
| [GetBuffName](#getbuffname) 🔒 | 💡 获取对象身上指定Buff的名称 |
| [GetBuffNumByBuffid](#getbuffnumbybuffid) 🔒 | 💡 获取对象身上指定Buff的数量（叠加层数） |
| [SetForbidAddBuff](#setforbidaddbuff) 🔒 | 💡 设置对象是否禁止添加Buff |
| [AddBuff](#addbuff) 🔒 | 💡 给指定对象添加Buff |
| [ClearAllBadBuff](#clearallbadbuff) 🔒 | 💡 清除对象身上的全部负面Buff |
| [ClearAllBuff](#clearallbuff) 🔒 | 💡 清除对象身上的全部Buff |
| [RemoveBuff](#removebuff) 🔒 | 💡 移除对象身上的指定Buff |
| [RefreshAllBuffTick](#refreshallbufftick) 🔒 | 💡 刷新对象身上全部Buff的刻数 |
| [ReplaceBuff](#replacebuff) 🔒 | 💡 把对象身上的源Buff替换为目标Buff |

## 详细接口

## HasBuff [​](#hasbuff)

`Status:HasBuff(objid, buffid, bufflv)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - buffid: [**`number/string`**](../enums.md#lua_type) Buff 数字ID或字符串资源ID（会经 `Mod:GetCfgIdByAssetId` 转数字）
  - bufflv: [**`number`**](../enums.md#lua_type) Buff等级

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回布尔值（true/false）表示判定结果

- 该方法的其他说明：
  判定对象身上是否拥有指定Buff。buffid 支持数字或字符串资源ID（转换失败返回 false）；bufflv 省略默认 1；内部调用 `SSBuff:hasBuff(objid, buffid, bufflv)`，拥有返回 true，否则 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 判定对象身上是否拥有指定Buff
    local result = Status:HasBuff(Player:GetHostUin(), 0, 1)
    print(result)
```


## GetBuffCfg [​](#getbuffcfg)

`Status:GetBuffCfg(buff)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - buff: [**`number/string/table`**](../enums.md#lua_type) Buff 标识：数字编码值、字符串资源ID 或表 `{ id=, lvl= }`

- 参数结构说明：

  **`buff`**

  `buff` 结构同 `GetBuffData`（数字 / 字符串 / `{ id, lvl }`），返回 `true, 配置ID`：

  ```lua
  local ok, cfgid = Status:GetBuffCfg({ id = 4001, lvl = 1 })
  ```

- 返回值及类型：
  - result: [**`boolean/number`**](../enums.md#lua_type) 成功时依次返回 true 与 Buff 配置ID（number）；解析失败仅返回 false

- 该方法的其他说明：
  获取Buff的配置ID。`buff` 支持数字、字符串（资源ID）或表 `{ id=, lvl= }`；先经 GetBuffData 解析出数字ID与等级，再判断 `SSBuff:isCustomBuff(buffid)`——自定义 Buff 返回数字ID本身，普通 Buff 返回 `buffid*1000 + bufflv` 的编码值；解析失败返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取Buff的配置ID
    local result = Status:GetBuffCfg(0)
    print(result)
```

**关于 `buff` 的三种写法**

`buff` 可为：
- **数字**：`id*1000 + 等级` 的编码值（`id = floor(buff/1000)`、`lv = buff%1000`）；
- **字符串**：Buff 资源ID，会先经 `Mod:GetCfgIdByAssetId` 转为数字；
- **表**：`{ id = <number>, lvl = <number> }`（`lvl` 省略默认为 1）。

返回值为**两个值**：成功时依次为 `true, <配置ID>`——自定义 Buff 返回数字ID本身，普通 Buff 返回 `id*1000+lv` 编码值；解析失败仅返回 `false`。

```lua
local ok, cfgid = Status:GetBuffCfg({ id = 1001, lvl = 2 })
print(ok, cfgid)
```

> ⚠️ 内部接口，未登记于 DevApiCfg，请以游戏内实际表现为准。


## GetBuffData [​](#getbuffdata)

`Status:GetBuffData(buff)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - buff: [**`number/string/table`**](../enums.md#lua_type) Buff 标识：数字编码值、字符串资源ID 或表 `{ id=, lvl= }`

- 参数结构说明：

  **`buff`**

  `buff` 支持三种形态：

  | 形态 | 示例 | 说明 |
  | --- | --- | --- |
  | 数字 | `4001002` | 高 3 位以上为 BuffID、低 3 位为等级（`id = buff // 1000`，`lvl = buff % 1000`） |
  | 字符串 | `"asset_1"` | 先 `Mod:GetCfgIdByAssetId` 换算 |
  | 表 | `{ id = 4001, lvl = 2 }` | 显式指定 `id`（必填）与 `lvl`（缺省 1） |

  ```lua
  local ok, buffid, bufflv = Status:GetBuffData({ id = 4001, lvl = 2 })
  ```

- 返回值及类型：
  - result: [**`boolean/number`**](../enums.md#lua_type) 成功时依次返回 true、Buff 数字ID 与 Buff 等级（均为 number）；解析失败仅返回 false

- 该方法的其他说明：
  解析Buff标识为ID和等级。`buff` 支持数字、字符串（资源ID）或表 `{ id=, lvl= }`：数字按 `id=floor(buff/1000)`、`lv=buff%1000` 拆分；字符串先经 `Mod:GetCfgIdByAssetId` 转数字再拆分（转换失败返回 false）；表取其 `id`、`lvl`（`lvl` 缺省 1）。成功依次返回 true、buffid、bufflv，失败返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
-- 支持三种入参：数字ID / "资源ID" / { id = ..., lvl = ... }
local ok, buffid, bufflv = Status:GetBuffData({ id = 4001, lvl = 2 })
print(ok, buffid, bufflv)

local ok2, cfgid = Status:GetBuffCfg(4001002)
print(ok2, cfgid)
```

**返回值**

解析成功依次返回 `true, buffid, bufflv`（均为 number）；解析失败返回 `false`。`buff` 的取值形式同 [`GetBuffCfg`](#getbuffcfg)。

```lua
local ok, id, lv = Status:GetBuffData(1001002)
print(ok, id, lv)
```


## GetBuffDefDesc [​](#getbuffdefdesc)

`Status:GetBuffDefDesc(buffid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - buffid: [**`number/string`**](../enums.md#lua_type) Buff 数字ID或字符串资源ID（会经 `Mod:GetCfgIdByAssetId` 转数字）

- 返回值及类型：
  - result: [**`string/nil`**](../enums.md#lua_type) Buff 定义的描述文本；取不到返回 nil

- 该方法的其他说明：
  获取Buff定义的描述。buffid 支持数字或字符串资源ID；内部先经 GetBuffCfg 取得实际配置ID，再调用 `SSBuff:GetBuffDefDesc(reid)` 读取描述；取不到返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取Buff定义的描述
    local result = Status:GetBuffDefDesc(0)
    print(result)
```


## GetBuffDefLevel [​](#getbuffdeflevel)

`Status:GetBuffDefLevel(buffid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - buffid: [**`number/string`**](../enums.md#lua_type) Buff 数字ID或字符串资源ID（会经 `Mod:GetCfgIdByAssetId` 转数字）

- 返回值及类型：
  - result: [**`number/nil`**](../enums.md#lua_type) Buff 定义的等级；取不到返回 nil

- 该方法的其他说明：
  获取Buff定义的等级。buffid 支持数字或字符串资源ID；内部调用 `SSBuff:GetBuffDefLevel(buffid)` 读取该 Buff 定义的等级；取不到返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取Buff定义的等级
    local result = Status:GetBuffDefLevel(0)
    print(result)
```


## GetBuffDefName [​](#getbuffdefname)

`Status:GetBuffDefName(buffid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - buffid: [**`number/string`**](../enums.md#lua_type) Buff 数字ID或字符串资源ID（会经 `Mod:GetCfgIdByAssetId` 转数字）

- 返回值及类型：
  - result: [**`string/nil`**](../enums.md#lua_type) Buff 定义的名称；取不到返回 nil

- 该方法的其他说明：
  获取Buff定义的名称。buffid 支持数字或字符串资源ID；内部先经 GetBuffCfg 取得实际配置ID，再调用 `SSBuff:GetBuffDefName(reid)` 读取名称；取不到返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取Buff定义的名称
    local result = Status:GetBuffDefName(0)
    print(result)
```


## GetBuffDefTicks [​](#getbuffdefticks)

`Status:GetBuffDefTicks(buffid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - buffid: [**`number/string`**](../enums.md#lua_type) Buff 数字ID或字符串资源ID（会经 `Mod:GetCfgIdByAssetId` 转数字）

- 返回值及类型：
  - result: [**`number/nil`**](../enums.md#lua_type) Buff 定义的持续刻数；取不到返回 nil

- 该方法的其他说明：
  获取Buff定义的持续刻数。buffid 支持数字或字符串资源ID；内部调用 `SSBuff:GetBuffDefTicks(buffid)` 读取默认持续刻数（1 秒 = 20 刻）；取不到返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取Buff定义的持续刻数
    local result = Status:GetBuffDefTicks(0)
    print(result)
```


## GetBuffIndex [​](#getbuffindex)

`Status:GetBuffIndex(objid, buffid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - buffid: [**`number/string`**](../enums.md#lua_type) Buff 数字ID或字符串资源ID（会经 `Mod:GetCfgIdByAssetId` 转数字）

- 返回值及类型：
  - result: [**`number/nil`**](../enums.md#lua_type) Buff 在对象身上的序号；对象无此 Buff 或取不到返回 nil

- 该方法的其他说明：
  获取对象身上指定Buff的序号。buffid 支持数字或字符串资源ID；内部调用 `SSBuff:getBuffIndex(objid, buffid)`；对象无此 Buff 或取不到返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取对象身上指定Buff的序号
    local result = Status:GetBuffIndex(Player:GetHostUin(), 0)
    print(result)
```


## GetBuffLeftTime [​](#getbufflefttime)

`Status:GetBuffLeftTime(objid, buffid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - buffid: [**`number/string`**](../enums.md#lua_type) Buff 数字ID或字符串资源ID（会经 `Mod:GetCfgIdByAssetId` 转数字）

- 返回值及类型：
  - result: [**`number/nil`**](../enums.md#lua_type) Buff 剩余时间（秒）；对象无此 Buff 或取不到返回 nil

- 该方法的其他说明：
  获取对象身上指定Buff的剩余时间（秒）。buffid 支持数字或字符串资源ID；内部调用 `SSBuff:getBuffLeftTick(objid, buffid)` 取剩余刻数再除以 20 换算为秒；对象无此 Buff 或取不到返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取对象身上指定Buff的剩余时间（秒）
    local result = Status:GetBuffLeftTime(Player:GetHostUin(), 0)
    print(result)
```


## GetBuffList [​](#getbufflist)

`Status:GetBuffList(objid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`number/table`**](../enums.md#lua_type) 成功时依次返回 Buff 数量 num 与列表 arr；取不到返回 nil

- 返回表字段：

  返回两个值：Buff 数量 + Buff 列表（元素为 Buff 配置 ID）：

  ```lua
  local num, arr = Status:GetBuffList(Player:GetHostUin())
  ```

- 该方法的其他说明：
  获取对象身上的Buff列表。内部调用 `SSBuff:getBuffList(objid)`，成功时依次返回数量 `num` 与列表 `arr`，失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()
local num, arr = Status:GetBuffList(playerid)

print("Buff 数量:", num)

if arr then
    for i, v in ipairs(arr) do
        print(i, v)
    end
end
```


## GetBuffName [​](#getbuffname)

`Status:GetBuffName(objid, buffid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - buffid: [**`number/string`**](../enums.md#lua_type) Buff 数字ID或字符串资源ID（会经 `Mod:GetCfgIdByAssetId` 转数字）

- 返回值及类型：
  - result: [**`string/nil`**](../enums.md#lua_type) Buff 名称；对象无此 Buff 或取不到返回 nil

- 该方法的其他说明：
  获取对象身上指定Buff的名称。buffid 支持数字或字符串资源ID；内部调用 `SSBuff:getBuffName(objid, buffid)`；对象无此 Buff 或取不到返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取对象身上指定Buff的名称
    local result = Status:GetBuffName(Player:GetHostUin(), 0)
    print(result)
```


## GetBuffNumByBuffid [​](#getbuffnumbybuffid)

`Status:GetBuffNumByBuffid(objid, buffid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - buffid: [**`number/string`**](../enums.md#lua_type) Buff 数字ID或字符串资源ID（会经 `Mod:GetCfgIdByAssetId` 转数字）

- 返回值及类型：
  - result: [**`number/nil`**](../enums.md#lua_type) 对象身上该 Buff 的数量（叠加层数）；取不到返回 nil

- 该方法的其他说明：
  获取对象身上指定Buff的数量（叠加层数）。buffid 支持数字或字符串资源ID；内部调用 `SSBuff:getBuffNumByBuffid(objid, buffid)`；取不到返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取对象身上指定Buff的数量（叠加层数）
    local result = Status:GetBuffNumByBuffid(Player:GetHostUin(), 0)
    print(result)
```


## SetForbidAddBuff [​](#setforbidaddbuff)

`Status:SetForbidAddBuff(objid, isForbid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - isForbid: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置对象是否禁止添加Buff。经 `SSBuff:getActor(objid)` 取得角色对象，isForbid 为真时调用 `getLivingAttrib():AddImmueBuff(-1)` 屏蔽全部 Buff，为假时调用 `RemoveImmueBuff(-1)` 解除屏蔽；角色无效返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置对象是否禁止添加Buff
    local result = Status:SetForbidAddBuff(Player:GetHostUin(), true)
    print(result)
```


## AddBuff [​](#addbuff)

`Status:AddBuff(objid, buffid, bufflv, customticks)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - buffid: [**`number/string`**](../enums.md#lua_type) Buff 数字ID（ConfigID）或字符串资源ID（会经 `Mod:GetCfgIdByAssetId` 转数字）
  - bufflv: [**`number`**](../enums.md#lua_type) Buff等级
  - customticks: [**`number`**](../enums.md#lua_type) 自定义持续时长（秒，内部乘以 20 换算为刻）；默认 -1 表示沿用 Buff 定义时长

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  给指定对象添加Buff。buffid 支持数字 ConfigID 或字符串资源ID（字符串会经 `Mod:GetCfgIdByAssetId` 转为 ConfigID，转换失败返回 false）；bufflv 省略默认 1；customticks 省略默认 -1（-1 表示沿用 Buff 定义的时长），单位为秒、内部乘以 20 换算为刻后调用 `SSBuff:addBuff`，成功返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

-- bufflv 等级，customticks 持续秒数（不传 = 配置默认）
local ok = Status:AddBuff(playerid, 4001, 1, 10)
print("添加 Buff:", ok, "剩余:", Status:GetBuffLeftTime(playerid, 4001))
```

**关于 `buffid` / `customticks`**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `objid` | number | 目标对象（迷你号 / 实体ID） |
| `buffid` | number/string | Buff 数字ID（ConfigID）或字符串资源ID |
| `bufflv` | number | Buff 等级，省略默认 `1` |
| `customticks` | number | 自定义持续时长（**秒**），省略默认 `-1`（沿用定义时长）；内部乘以 20 换算为刻 |

```lua
local playerid = Player:GetHostUin()
-- 按 ConfigID 添加，持续 10 秒
local ok = Status:AddBuff(playerid, 1001, 1, 10)
print("add buff:", ok)
```

> ⚠️ 本方法未出现在官方 API 白名单（DevApiCfg），属服务层内部接口；`buffid` 以字符串传入时会先经 `Mod:GetCfgIdByAssetId` 转换，转换失败直接返回 false。


## ClearAllBadBuff [​](#clearallbadbuff)

`Status:ClearAllBadBuff(objid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  清除对象身上的全部负面Buff。调用 `SSBuff:clearAllBadBuff(objid)` 清除该对象所有负面（减益）Buff，成功返回 true，否则 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 清除对象身上的全部负面Buff
    local result = Status:ClearAllBadBuff(Player:GetHostUin())
    print(result)
```


## ClearAllBuff [​](#clearallbuff)

`Status:ClearAllBuff(objid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  清除对象身上的全部Buff。调用 `SSBuff:clearAllBuff(objid)` 清除该对象所有 Buff，成功返回 true，否则 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 清除对象身上的全部Buff
    local result = Status:ClearAllBuff(Player:GetHostUin())
    print(result)
```


## RemoveBuff [​](#removebuff)

`Status:RemoveBuff(objid, buffid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - buffid: [**`number/string`**](../enums.md#lua_type) Buff 数字ID或字符串资源ID（会经 `Mod:GetCfgIdByAssetId` 转数字）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  移除对象身上的指定Buff。buffid 支持数字或字符串资源ID（转换失败返回 false）；内部调用 `SSBuff:removeBuff(objid, buffid)`，成功返回 true，否则 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 移除对象身上的指定Buff
    local result = Status:RemoveBuff(Player:GetHostUin(), 0)
    print(result)
```


## RefreshAllBuffTick [​](#refreshallbufftick)

`Status:RefreshAllBuffTick(objid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回全部Buff刻数（类型：boolean）

- 该方法的其他说明：
  刷新对象身上全部Buff的刻数。内部经 `SSBuff:getActor(objid)` 取得角色并调用 `getLivingAttrib():RefreshAllBuffTick()` 重置全部 Buff 计时；角色无效返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 刷新对象身上全部Buff的刻数
    local result = Status:RefreshAllBuffTick(Player:GetHostUin())
    print(result)
```


## ReplaceBuff [​](#replacebuff)

`Status:ReplaceBuff(objid, buffsrc, buffsrclv, buffdst, buffdstlv, customticks)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - buffsrc: [**`number/string`**](../enums.md#lua_type) 源 Buff 数字ID或字符串资源ID
  - buffsrclv: [**`number`**](../enums.md#lua_type) Buff等级
  - buffdst: [**`number/string`**](../enums.md#lua_type) 目标 Buff 数字ID或字符串资源ID
  - buffdstlv: [**`number`**](../enums.md#lua_type) Buff等级
  - customticks: [**`number`**](../enums.md#lua_type) 替换后 Buff 的自定义持续时长（秒）；默认 -1 沿用定义时长

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回Buff（类型：boolean）

- 该方法的其他说明：
  把对象身上的源Buff替换为目标Buff。源与目标的 ID、等级都相同时直接返回 true；否则要求对象确实拥有源 Buff（HasBuff 通过）且数量大于 0，先 RemoveBuff 移除源 Buff，再按原数量循环 AddBuff 添加目标 Buff，任一步失败即返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 把对象身上的源Buff替换为目标Buff
    local result = Status:ReplaceBuff(Player:GetHostUin(), 0, 1, 0, 1, -1)
    print(result)
```

**执行流程**

1. 源与目标的 `buffsrc`/`buffsrclv` 与 `buffdst`/`buffdstlv` 完全相同 → 直接返回 `true`；
2. `HasBuff(objid, buffsrc, buffsrclv)` 不通过 → 返回 `false`；
3. `GetBuffNumByBuffid(objid, buffsrc)` 为 0 或取不到 → 返回 `false`；
4. `RemoveBuff(objid, buffsrc)` 移除源 Buff；
5. 按原数量循环 `AddBuff(objid, buffdst, buffdstlv, customticks)` 添加目标 Buff，任一步失败返回 `false`，全部成功返回 `true`。

```lua
local playerid = Player:GetHostUin()
local ok = Status:ReplaceBuff(playerid, 1001, 1, 1002, 1, -1)
print("replace:", ok)
```

> ⚠️ 若对象叠加了多份源 Buff，替换会按同样数量添加目标 Buff；`customticks` 为秒，省略默认 -1（沿用定义时长）。
