# OfficeUtils 工具接口

> **realG 环境调用方式**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。
> 在 realG 中，请把调用前缀 `OfficeUtils:` 替换为 `ServiceEnv.OfficeUtils:`（推荐，带框架包装与限频/日志）；也可用未包装的 `Service.OfficeUtils:`。
> 方法签名末尾的参数列表、返回值、说明与示例均保持官方 UGC 环境写法，参数语义不变。

---


> 本页方法**签名以 3.0 引擎源码 `services/OfficeUtils.lua` 为准**；**说明优先采用官方 Wiki**，官方未收录的接口由源码推断生成。
> **调用前缀**：`OfficeUtils` （即源码中的 `local OfficeUtils = {}` 类）。
> 说明来源约定：标注「（来源：官方 Wiki）」的为官方文档原文；标注「由源码推断」的为基于引擎源码的推断，请以游戏内实际表现为准。

本类共提取 **17** 个公开方法（其中 **0** 个有官方 Wiki 说明）。

> API 可用性（DevApiCfg）：可调用 **6** ｜ 🔒 仅 services **11** ｜ 🚫 未登记 **0**。
> 调用限制（DevApiCfg）：🔐 白名单 **5** ｜ ⏱ 限频 **1** ｜ 🔁 同步参数/重发 **0**（逐条写在每个接口的「调用限制」里）。
> 标记说明：**无标记** = 登记于 `devServices`，组件脚本可直接调用；🔒 = 仅在 `services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）；🚫 = `services` / `devServices` 均未登记；🔐 = 带 `[DevApiRType.WhiteList]` 白名单限制（需命中白名单才可调用）；⏱ = 带 `TimeLimit` / `Uin_TimeLimit` 限频。标记可叠加，如 `🔒🔐`、`🔐⏱`。

## 方法列表

| 方法 | 简介 |
| --- | --- |
| [SetActivateData](#setactivatedata) 🔒 | 💡 设置活动数据 |
| [GetActivateProgress](#getactivateprogress) 🔐 | 💡 获取活动任务进度 |
| [GetActivateReward](#getactivatereward) 🔐⏱ | 💡 获取活动任务奖励 |
| [GetGlobalTaskCfg](#getglobaltaskcfg) 🔒 | 💡 获取全局任务配置 |
| [GetShopItemInfo](#getshopiteminfo) | 💡 获取商店道具信息 |
| [CheckSummerActActivate](#checksummeractactivate) 🔒 | 💡 检测夏日活动是否已激活 |
| [SendClientReportEvent](#sendclientreportevent) 🔐 | 💡 发送客户端上报事件 |
| [DecodeBase64](#decodebase64) 🔒 | 💡 对 Base64 字符串进行解码 |
| [FishReq](#fishreq) 🔒 | 💡 向捕鱼服务器发起查询请求 |
| [GeneralTaskReported](#generaltaskreported) 🔒 | 💡 上报通用任务进度 |
| [MunReq](#munreq) 🔒 | 💡 向小游戏服务器发起请求 |
| [ReportActivateData](#reportactivatedata) 🔒 | 💡 上报活动数据 |
| [ReportActivateDataForUin](#reportactivatedataforuin) 🔐 | 💡 按账号上报活动数据 |
| [ReportEvent](#reportevent) 🔒 | 💡 上报埋点事件 |
| [ReportOfficeActivateData](#reportofficeactivatedata) 🔐 | 💡 上报活动开启数据 |
| [ZombieKill](#zombiekill) 🔒 | 💡 上报僵尸击杀 |
| [ZombieReportData](#zombiereportdata) 🔒 | 💡 上报僵尸数据 |

## 详细接口

## SetActivateData [​](#setactivatedata)

`OfficeUtils:SetActivateData(actid, ...)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - actid: [**`number`**](../enums.md#lua_type) 活动/动作ID（源码未使用）
  - ...: [**`any`**](../enums.md#lua_type) 可变参数

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) 无返回值（占位实现，函数体为空）

- 该方法的其他说明：
  设置活动数据。源码函数体为空，当前版本为占位实现，调用无任何效果，也无返回值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置活动数据
    OfficeUtils:SetActivateData(0, ...)
```

源码函数体为空，属**占位实现**：调用不产生任何效果，也无返回值。

> ⚠️ 该设置能力未接入，请勿依赖。


## GetActivateProgress [​](#getactivateprogress)

`OfficeUtils:GetActivateProgress(reportid, uin, taskid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：客户端数据
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_InternalApi"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - reportid: [**`number`**](../enums.md#lua_type) 结果回传标识（DataSycMgr 按此回发）
  - uin: [**`number`**](../enums.md#lua_type) 玩家迷你号(Uin)，须为本地账号
  - taskid: [**`number`**](../enums.md#lua_type) 任务ID

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) 无返回值；进度经 DataSycMgr:ReportResultToHost 按 reportid 异步回传

- 该方法的其他说明：
  获取活动任务进度。校验 `uin`、`taskid` 为 number 且 `uin` 为本地账号后，经 `GeneralGetTaskProgress` 异步取进度，并通过 `DataSycMgr:ReportResultToHost(reportid, {...})` 回传；本方法无直接返回值，结果按 `reportid` 回发给请求方。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取活动任务进度
    OfficeUtils:GetActivateProgress(0, 0, 0)
```

**参数说明**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `reportid` | number | 结果回传标识 |
| `uin` | number | 玩家迷你号(Uin)，须为本地账号 |
| `taskid` | number | 任务ID |

校验通过后经 `GeneralGetTaskProgress(taskid, cb)` **异步**取任务进度，并通过 `DataSycMgr:ReportResultToHost(reportid, {val})` 把结果按 `reportid` 回发给请求方；校验不通过则以 `nil` 回发。**本方法无直接返回值**。

```lua
OfficeUtils:GetActivateProgress(reportid, uin, taskid)
-- 结果异步回发到 reportid 对应的请求方
```

> ⚠️ 内部接口（WhiteList `LuaApi3_InternalApi`）；`uin` 必须等于本地账号，否则不上报。


## GetActivateReward [​](#getactivatereward)

`OfficeUtils:GetActivateReward(reportid, uin, taskid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：客户端数据
- **调用限制**（2 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_InternalApi"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。
- ⏱ **按账号限频**（`[DevApiRType.Uin_TimeLimit]`）：`{ 10, "请求频繁,请稍后再试！" }` —— 表形如 `{ 间隔, 附加参数 }`，间隔按 **uin（账号）** 单独计算，而不是按本机/本局。

- 参数及类型：
  - reportid: [**`number`**](../enums.md#lua_type) 结果回传标识（DataSycMgr 按此回发）
  - uin: [**`number`**](../enums.md#lua_type) 玩家迷你号(Uin)，须为本地账号
  - taskid: [**`number`**](../enums.md#lua_type) 任务ID

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) 无返回值；结果经 DataSycMgr:ReportResultToHost 按 reportid 异步回传

- 该方法的其他说明：
  获取活动任务奖励。校验通过后经 `GeneralReceiveTask` 异步领取奖励，并通过 `DataSycMgr:ReportResultToHost(reportid, {...})` 回传结果；本方法无直接返回值，结果按 `reportid` 回发给请求方。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取活动任务奖励
    OfficeUtils:GetActivateReward(0, 0, 0)
```

**参数说明**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `reportid` | number | 结果回传标识 |
| `uin` | number | 玩家迷你号(Uin)，须为本地账号 |
| `taskid` | number | 任务ID |

校验通过后经 `GeneralReceiveTask(taskid, cb)` **异步**领取任务奖励，并通过 `DataSycMgr:ReportResultToHost(reportid, {ret})` 按 `reportid` 回发结果；校验不通过则以 `nil` 回发。**本方法无直接返回值**。

> ⚠️ 内部接口（WhiteList `LuaApi3_InternalApi`）；`uin` 必须等于本地账号。


## GetGlobalTaskCfg [​](#getglobaltaskcfg)

`OfficeUtils:GetGlobalTaskCfg(callback)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - callback: [**`function`**](../enums.md#lua_type) 全局任务配置回调（接收 mod_global_task 配置）

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) 无返回值（全局任务配置通过 callback 异步回调）

- 该方法的其他说明：
  获取全局任务配置。经 `VisualCfgMgr:ReqCfg` 传入 `mod_global_task` 异步拉取全局任务配置，结果通过 `callback` 回调；VisualCfgMgr 不可用时不生效。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取全局任务配置
    OfficeUtils:GetGlobalTaskCfg(function() end)
```

经 `VisualCfgMgr:ReqCfg("mod_global_task", callback)` **异步**拉取全局任务配置，结果通过 `callback` 回调返回；无直接返回值。

```lua
OfficeUtils:GetGlobalTaskCfg(function(cfg)
    print("global task cfg:", cfg)
end)
```

> ⚠️ 属未登记的内部接口；`VisualCfgMgr` 不可用时不生效。


## GetShopItemInfo [​](#getshopiteminfo)

`OfficeUtils:GetShopItemInfo(itype, itemid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - itype: [**`number`**](../enums.md#lua_type) 道具类型（MiniShopData：Skin/Avt/Mount/AllMountLevel）；取值见[枚举参考 · `MiniShopData`](../enums.md#cmpenv-minishopdata)（共 4 项，如 `MiniShopData.Skin`）
  - itemid: [**`number`**](../enums.md#lua_type) 皮肤/道具/坐骑ID

- 返回值及类型：
  - result: [**`nil/table`**](../enums.md#lua_type) 商店道具信息表（含 name/icon/preimg/quality/luxury，坐骑另含 baseid）；参数非 number 或查不到时返回 nil

- 返回表字段：

  返回商店道具信息表（参数非 number 或查不到返回 `nil`）：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `name` | string | 道具名称 |
  | `icon` | string | 图标资源 |
  | `preimg` | string | 预览图资源 |
  | `quality` | number | 品质 |
  | `luxury` | number | 奢华度 |
  | `baseid` | number | 坐骑基础 ID（仅坐骑类存在） |

  ```lua
  local info = OfficeUtils:GetShopItemInfo(MiniShopData.Skin, 1001)
  print(info and info.name, info and info.icon)
  ```

- 该方法的其他说明：
  获取商店道具信息。`itype` 用 `MiniShopData`（Skin/Avt/Mount/AllMountLevel）区分皮肤、道具与坐骑；返回含 name、icon、preimg、quality、luxury 等字段的信息表，坐骑另含 baseid；参数非 number 或查不到时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local info = OfficeUtils:GetShopItemInfo(MiniShopData.Skin, 1001)

if info then
    print(info.name, info.icon, info.preimg, info.quality, info.luxury)
end
```

**参数说明**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `itype` | number | 道具类型（`MiniShopData`：`Skin` 皮肤 / `Avt` 道具 / `Mount`、`AllMountLevel` 坐骑） |
| `itemid` | number | 皮肤 / 道具 / 坐骑ID |

返回道具展示信息表（字段随类型不同）：

| 字段 | 说明 |
| --- | --- |
| `name` | 名称 |
| `icon` | 图标资源 |
| `preimg` | 预览图资源 |
| `quality` | 品质等级 |
| `luxury` | 豪华度（坐骑按等级折算） |
| `baseid` | 坐骑基础ID（仅坐骑） |

`itype` 或 `itemid` 非 number、或信息为空时返回 `nil`。

```lua
local info = OfficeUtils:GetShopItemInfo(MiniShopData.Skin, 100)
if info then
    print(info.name, info.icon, info.quality)
end
```

> ⚠️ 登记于 `DevApiCfg.devServices`（开发者服务），返回表字段由引擎内部约定，可能随版本变动。


## CheckSummerActActivate [​](#checksummeractactivate)

`OfficeUtils:CheckSummerActActivate(callback, actid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - callback: [**`function`**](../enums.md#lua_type) 结果回调（源码未使用）
  - actid: [**`number`**](../enums.md#lua_type) 夏日活动ID（源码未使用）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 当前恒为 false（占位实现，未接入夏日活动检测）

- 该方法的其他说明：
  检测夏日活动是否已激活。源码为占位实现，当前版本恒返回 false，`callback`、`actid` 均未被使用，正式检测能力未接入。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 检测夏日活动是否已激活
    local result = OfficeUtils:CheckSummerActActivate(function() end, 0)
    print(result)
```

**参数说明**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `callback` | function | 结果回调（源码未使用） |
| `actid` | number | 夏日活动ID（源码未使用） |

源码函数体为 `return false`，属**占位实现**，当前版本恒返回 `false`，两个参数都未被读取，也不触发回调。

> ⚠️ 夏日活动检测能力尚未接入，请勿据此判断活动是否开启。


## SendClientReportEvent [​](#sendclientreportevent)

`OfficeUtils:SendClientReportEvent(uin, sID, cID, oID, event, eventTb)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_InternalApi"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家迷你号(Uin)，须与本地账号一致
  - sID: [**`number/string`**](../enums.md#lua_type) 场景/服务器ID
  - cID: [**`number/string`**](../enums.md#lua_type) 场景ID
  - oID: [**`number/string`**](../enums.md#lua_type) 对象ID
  - event: [**`string`**](../enums.md#lua_type) 事件名
  - eventTb: [**`table`**](../enums.md#lua_type) 事件附加数据表

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否成功上报（uin 与本地账号不一致或参数缺失时返回 false）

- 该方法的其他说明：
  发送客户端上报事件。校验 `uin` 与本地账号（`AccountManager:getUin()`）一致且各参数非空后，转发给 `ReportEvent` 上报；不满足条件返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 发送客户端上报事件
    local result = OfficeUtils:SendClientReportEvent(0, 0, 0, 0, "eventName", {})
    print(result)
```

**参数说明**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `uin` | number | 玩家迷你号(Uin)，须与本地账号一致 |
| `sID` | number/string | 场景/服务器ID |
| `cID` | number/string | 场景ID |
| `oID` | number/string | 对象ID |
| `event` | string | 事件名 |
| `eventTb` | table | 附加数据表 |

校验 `uin` 为 `AccountManager:getUin()` 且各参数非空后，转发给 `ReportEvent` 完成上报；任一条件不满足即返回 false。

> ⚠️ 内部接口（WhiteList `LuaApi3_InternalApi`）；普通玩法脚本一般直接用 `ReportEvent` 即可。


## DecodeBase64 [​](#decodebase64)

`OfficeUtils:DecodeBase64(str_)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - str_: [**`string`**](../enums.md#lua_type) 待解码的 Base64 字符串

- 返回值及类型：
  - result: [**`string`**](../enums.md#lua_type) Base64 解码后的原始字符串（依赖 ns_http.func.base64_decode）

- 该方法的其他说明：
  对 Base64 字符串进行解码。内部调用 `ns_http.func.base64_decode(str_)` 返回解码后的原始字符串；该接口依赖 `ns_http`，环境不可用时可能报错。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 对 Base64 字符串进行解码
    local result = OfficeUtils:DecodeBase64("SGVsbG8=")
    print(result)
```

对入参做 **Base64 解码**，内部调用 `ns_http.func.base64_decode(str_)` 并原样返回解码结果。

```lua
local raw = OfficeUtils:DecodeBase64("SGVsbG8=")
print(raw)  -- Hello
```

> ⚠️ 依赖引擎的 `ns_http` 模块；该模块不可用时调用会报错，建议先用 `pcall` 包裹。


## FishReq [​](#fishreq)

`OfficeUtils:FishReq(querytype, param, callfun)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - querytype: [**`number`**](../enums.md#lua_type) 捕鱼服务器查询类型ID
  - param: [**`table`**](../enums.md#lua_type) 请求参数表（透传给 FishServer）
  - callfun: [**`function`**](../enums.md#lua_type) 查询结果回调

- 参数结构说明：

  **`param`**

  `param` 为请求参数表，`callfun` 为结果回调：

  ```lua
  OfficeUtils:FishReq(1, { { 1, 2, 3 } }, function(result) print(result) end)
  ```

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) 无返回值（查询结果通过 callfun 异步回调）

- 该方法的其他说明：
  向捕鱼服务器发起查询请求。经 `GetInst(FishServer):QueryInfo(querytype, param, callfun)` 请求，结果通过 `callfun` 异步回调；FishServer 不存在时不生效。属内部接口，调用前建议判空。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 向捕鱼服务器发起查询请求
    OfficeUtils:FishReq(0, {uins=0}, function() end)
```

**参数说明**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `querytype` | number | 捕鱼服务器查询类型ID |
| `param` | table | 请求参数表（如 `{uins=0}`） |
| `callfun` | function | 查询结果回调 |

经 `GetInst("FishServer"):QueryInfo(querytype, param, callfun)` 向**捕鱼服务器**发起异步查询，结果通过 `callfun` 回调返回。无直接返回值。

> ⚠️ 属内部接口：未登记进官方 API 白名单，`FishServer` 实例不一定存在，调用前请判空。


## GeneralTaskReported [​](#generaltaskreported)

`OfficeUtils:GeneralTaskReported(uin, t, id1, id2, id3)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 要上报的玩家迷你号(Uin)
  - t: [**`number`**](../enums.md#lua_type) 任务类型（对应源码 TaskType_* 常量，如 21=击杀僵尸、23=获得物品）
  - id1: [**`number/string`**](../enums.md#lua_type) 任务目标ID；传字符串时按任务类型映射为搜索类型ID，传数字时直接上报
  - id2: [**`number`**](../enums.md#lua_type) 上报参数2（透传）
  - id3: [**`number`**](../enums.md#lua_type) 上报参数3（透传）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否成功上报；id1 为字符串且映射不到搜索类型 ID 时返回 false

- 该方法的其他说明：
  上报通用任务进度。`id1` 为字符串时按任务类型 `t` 经 `TaskTypeToSearchType`、`GeneralGetTaskCfg`、`SeachTypeToId` 映射为搜索类型 ID 再上报；`id1` 为数字时直接上报。返回是否成功上报，映射不到时返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 上报通用任务进度
    local result = OfficeUtils:GeneralTaskReported(0, 0, "SurvivalTrainingCamp_zombies", 0, 0)
    print(result)
```

**参数说明**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `uin` | number | 要上报的玩家迷你号(Uin) |
| `t` | number | 任务类型（源码 `TaskType_*` 常量，如 21=击杀僵尸、23=获得物品） |
| `id1` | number/string | 任务目标ID；字符串时按 `t` 查 `TaskTypeToSearchType` / `GeneralGetTaskCfg` / `SeachTypeToId` 映射为搜索类型ID；数字时直接上报 |
| `id2` | number | 透传参数 |
| `id3` | number | 透传参数 |

用于上报**通用任务进度**。当任务类型 `t` 未配置映射、或目标ID在配置中查不到时，会以 `-1` 兜底上报并返回 `false`；成功返回 `true`。

```lua
local ok = OfficeUtils:GeneralTaskReported(uin, 21, 1, 0, 0)
```

> ⚠️ 属未登记的内部接口；依赖引擎全局 `GeneralTaskReported`，缺失时返回 false。


## MunReq [​](#munreq)

`OfficeUtils:MunReq(querytype, params, callfun)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - querytype: [**`number`**](../enums.md#lua_type) 小游戏服务器请求类型ID
  - params: [**`table`**](../enums.md#lua_type) 请求参数表（透传给 MunServer）
  - callfun: [**`function`**](../enums.md#lua_type) 请求结果回调

- 参数结构说明：

  **`params`**

  `params` 为请求参数表（元素个数随 `querytype` 变化）：

  ```lua
  OfficeUtils:MunReq(1, { 1, 2, 3 }, function(result) print(result) end)
  ```

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) 无返回值（请求结果通过 callfun 异步回调）

- 该方法的其他说明：
  向小游戏服务器发起请求。经 `GetInst(MunServer):QueryInfo(querytype, params, callfun)` 请求，结果通过 `callfun` 异步回调；MunServer 不存在时不生效。属内部接口，调用前建议判空。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 向小游戏服务器发起请求
    OfficeUtils:MunReq(0, {uins=0}, function() end)
```

**参数说明**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `querytype` | number | 小游戏服务器请求类型ID |
| `params` | table | 请求参数表 |
| `callfun` | function | 请求结果回调 |

经 `GetInst("MunServer"):QueryInfo(querytype, params, callfun)` 向**小游戏服务器**发起异步请求，结果通过 `callfun` 回调。无直接返回值。

> ⚠️ 属内部接口：`MunServer` 实例不一定存在，调用前请判空。


## ReportActivateData [​](#reportactivatedata)

`OfficeUtils:ReportActivateData(actid, ...)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - actid: [**`number`**](../enums.md#lua_type) 活动/动作ID（源码未使用）
  - ...: [**`any`**](../enums.md#lua_type) 可变参数

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) 无返回值（占位实现，函数体为空）

- 该方法的其他说明：
  上报活动数据。源码函数体为空，当前版本为占位实现，调用无任何效果，也无返回值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 上报活动数据
    OfficeUtils:ReportActivateData(0, ...)
```

源码函数体为空，属**占位实现**：调用不产生任何效果，也无返回值。

> ⚠️ 该上报能力未接入，请勿依赖。


## ReportActivateDataForUin [​](#reportactivatedataforuin)

`OfficeUtils:ReportActivateDataForUin(uin, eventid, ...)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"trigger_api_UploadActData"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 要上报的玩家迷你号(Uin)
  - eventid: [**`number`**](../enums.md#lua_type) 事件/任务ID
  - ...: [**`any`**](../enums.md#lua_type) 可变参数

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否成功上报（GeneralTaskReported 不可用时返回 false）

- 该方法的其他说明：
  按账号上报活动数据。以本地 `AccountManager:getUin()` 作为 playerid 调用 `GeneralTaskReported(playerid, uin, eventid, ...)`；返回是否成功上报。`uin` 为要上报的账号，`eventid` 及其后参数透传。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 按账号上报活动数据
    local result = OfficeUtils:ReportActivateDataForUin(0, 0, ...)
    print(result)
```

**参数说明**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `uin` | number | 要上报的玩家迷你号(Uin) |
| `eventid` | number | 事件/任务ID |
| `...` | any | 其余透传参数 |

以本地账号（`AccountManager:getUin()`）作为上报方 `playerid`，调用全局 `GeneralTaskReported(playerid, uin, eventid, ...)`，按 **指定账号** 上报活动数据；成功返回 true。

```lua
local ok = OfficeUtils:ReportActivateDataForUin(uin, 100001)
```

> ⚠️ 属官方开放接口（白名单 `trigger_api_UploadActData`）；依赖全局 `GeneralTaskReported`，缺失时返回 false。


## ReportEvent [​](#reportevent)

`OfficeUtils:ReportEvent(sID, cID, oID, event, eventTb, uin)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - sID: [**`number/string`**](../enums.md#lua_type) 场景/服务器ID
  - cID: [**`number/string`**](../enums.md#lua_type) 场景ID
  - oID: [**`number/string`**](../enums.md#lua_type) 对象ID
  - event: [**`string`**](../enums.md#lua_type) 事件名
  - eventTb: [**`table`**](../enums.md#lua_type) 事件附加数据表（内部会补写 cid/standby 等字段）
  - uin: [**`number`**](../enums.md#lua_type) 玩家迷你号(Uin)，缺省取本地账号

- 参数结构说明：

  **`eventTb`**

  `eventTb` 为自定义上报字段表，方法内部会自动补充 `cid`（来源世界）、`standby3`~`standby6`（房间/生存/坐标/世界时间）
  以及 `standby10`（内容包信息）：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | 自定义键 | any | 业务字段，如 `roleLevel` / `score` |
  | `cid` | string | 由引擎写入，来源世界 ID |
  | `standby3`~`standby6` | string | 由引擎写入，房间 / 生存 / 坐标 / 世界时间信息 |
  | `standby10` | string | 由引擎写入，`{ content_pack_id, content_pack_ver }` 的 JSON |

  ```lua
  OfficeUtils:ReportEvent(1, 1, 1, "click_btn", { roleLevel = 1 }, Player:GetHostUin())
  ```

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否成功上报；服务器构建或 standReportEvent 可用并上报成功返回 true，否则 false

- 该方法的其他说明：
  上报埋点事件。经 `standReportEvent` 上报，并自动补全 eventTb 的 cid、standby3~6、standby10（房间、生存、位置、世界时间与内容包信息）；服务器构建（`IsServerBuild`）时直接返回 true。返回是否成功上报。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local ok = OfficeUtils:ReportEvent(
    1,                -- sID 一级分类
    1,                -- cID 二级分类
    1,                -- oID 三级分类
    "click_btn",      -- event 事件名
    { roleLevel = 1, score = 100 },   -- eventTb 自定义字段
    Player:GetHostUin()
)
print("上报结果:", ok)
```

**参数说明**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `sID` | number/string | 场景/服务器ID |
| `cID` | number/string | 场景ID |
| `oID` | number/string | 对象ID |
| `event` | string | 事件名 |
| `eventTb` | table | 附加数据表（缺省 `{}`） |
| `uin` | number | 玩家迷你号(Uin)，缺省取本地账号 |

经全局 `standReportEvent` 上报埋点事件；上报前会自动补全 `eventTb` 的 `cid`（世界ID）、`standby3`（房间信息）、`standby4`（生存信息）、`standby5`（玩家位置）、`standby6`（世界时间）、`standby10`（内容包ID/版本 JSON）。**服务器构建**（`_G.IsServerBuild`）时直接返回 true。

```lua
local ok = OfficeUtils:ReportEvent(sID, cID, oID, "click", {}, uin)
```

> ⚠️ 属未登记的内部接口；`standReportEvent`/`AdventureReportMgr` 缺失时相关字段补全会被跳过。


## ReportOfficeActivateData [​](#reportofficeactivatedata)

`OfficeUtils:ReportOfficeActivateData(uin, eventid, ...)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"trigger_api_ReportOfficeActivateData"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 要上报的玩家迷你号(Uin)
  - eventid: [**`number`**](../enums.md#lua_type) 事件ID（须 ≥ 100000）
  - ...: [**`any`**](../enums.md#lua_type) 可变参数

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否成功上报；uin/eventid 非 number 或 eventid < 100000 时返回 false

- 该方法的其他说明：
  上报活动开启数据。调用 `GeneralKfzTaskReported(uin, eventid, ...)` 上报开服/活动数据；要求 `uin`、`eventid` 均为 number 且 `eventid >= 100000`，否则返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 上报活动开启数据
    local result = OfficeUtils:ReportOfficeActivateData(0, 100000, ...)
    print(result)
```

**参数说明**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `uin` | number | 要上报的玩家迷你号(Uin) |
| `eventid` | number | 事件ID，**须 ≥ 100000** |
| `...` | any | 其余透传参数 |

调用全局 `GeneralKfzTaskReported(uin, eventid, ...)` 上报**活动开启/开服**数据；仅当 `uin`、`eventid` 均为 number 且 `eventid >= 100000` 时上报并返回 true，否则返回 false。

```lua
local ok = OfficeUtils:ReportOfficeActivateData(uin, 100001)
```

> ⚠️ 属官方开放接口（白名单 `trigger_api_ReportOfficeActivateData`）；`eventid` 小于 100000 会被拒绝。


## ZombieKill [​](#zombiekill)

`OfficeUtils:ZombieKill(uin)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家迷你号(Uin)（源码未使用）

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) 无返回值（占位实现，函数体为空）

- 该方法的其他说明：
  上报僵尸击杀。源码函数体为空，当前版本为占位实现，调用无任何效果，也无返回值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 上报僵尸击杀
    OfficeUtils:ZombieKill(0)
```

源码函数体为空，属**占位实现**：调用不产生任何效果，也无返回值，入参 `uin` 未被读取。

> ⚠️ 僵尸击杀上报能力尚未接入。


## ZombieReportData [​](#zombiereportdata)

`OfficeUtils:ZombieReportData(uin)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家迷你号(Uin)（源码未使用）

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) 无返回值（占位实现，函数体为空）

- 该方法的其他说明：
  上报僵尸数据。源码函数体为空，当前版本为占位实现，调用无任何效果，也无返回值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 上报僵尸数据
    OfficeUtils:ZombieReportData(0)
```

源码函数体为空，属**占位实现**：调用不产生任何效果，也无返回值，入参 `uin` 未被读取。

> ⚠️ 僵尸数据上报能力尚未接入。
