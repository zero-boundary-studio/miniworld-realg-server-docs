# ObjectLib 对象库接口

> **realG 环境调用方式**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。
> 在 realG 中，请把调用前缀 `ObjectLib:` 替换为 `ServiceEnv.ObjectLib:`（推荐，带框架包装与限频/日志）；也可用未包装的 `Service.ObjectLib:`。
> 方法签名末尾的参数列表、返回值、说明与示例均保持官方 UGC 环境写法，参数语义不变。

---


> 本页方法**签名以 3.0 引擎源码 `services/ObjectLib.lua` 为准**；**说明优先采用官方 Wiki**，官方未收录的接口由源码推断生成。
> **调用前缀**：`ObjectLib` （即源码中的 `local ObjectLib = {}` 类）。
> 说明来源约定：标注「（来源：官方 Wiki）」的为官方文档原文；标注「由源码推断」的为基于引擎源码的推断，请以游戏内实际表现为准。

本类共提取 **4** 个公开方法（其中 **0** 个有官方 Wiki 说明）。

> API 可用性（DevApiCfg）：可调用 **0** ｜ 🔒 仅 services **4** ｜ 🚫 未登记 **0**。
> 调用限制（DevApiCfg）：🔐 白名单 **0** ｜ ⏱ 限频 **0** ｜ 🔁 同步参数/重发 **0**（逐条写在每个接口的「调用限制」里）。
> 标记说明：**无标记** = 登记于 `devServices`，组件脚本可直接调用；🔒 = 仅在 `services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）；🚫 = `services` / `devServices` 均未登记；🔐 = 带 `[DevApiRType.WhiteList]` 白名单限制（需命中白名单才可调用）；⏱ = 带 `TimeLimit` / `Uin_TimeLimit` 限频。标记可叠加，如 `🔒🔐`、`🔐⏱`。

## 方法列表

| 方法 | 简介 |
| --- | --- |
| [GetAreaData](#getareadata) 🔒 | 💡 获取指定对象库对象的区域数据 |
| [GetItemData](#getitemdata) 🔒 | 💡 获取指定对象库对象的道具数据 |
| [GetLivingData](#getlivingdata) 🔒 | 💡 获取指定对象库对象的存活（生物）数据 |
| [GetPositionData](#getpositiondata) 🔒 | 💡 获取指定对象库对象的坐标数据 |

## 详细接口

## GetAreaData [​](#getareadata)

`ObjectLib:GetAreaData(libobjid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - libobjid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`table`**](../enums.md#lua_type) 返回获取到的区域数据（类型：table）

- 返回表字段：

  返回**区域数据表**（范围/形状等，字段随对象库配置）：

  ```lua
  local data = ObjectLib:GetAreaData(1)
  ```

- 该方法的其他说明：
  获取指定对象库对象的区域数据。经内部 ObjectLib 实例 getAreaData 读取，失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定对象库对象的区域数据
    local result = ObjectLib:GetAreaData(1)
    print(result)
```

**说明**

获取指定对象库对象的区域数据（经内部 `ObjectLib` 实例 `getAreaData`）。取不到或非 OK 时返回 nil。

```lua
local data = ObjectLib:GetAreaData(libobjid)
```

> ⚠️ 未登记于 DevApiCfg；`ObjectLib` 未初始化或查询失败返回 nil。


## GetItemData [​](#getitemdata)

`ObjectLib:GetItemData(libobjid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - libobjid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`table`**](../enums.md#lua_type) 返回获取到的道具数据（类型：table）

- 返回表字段：

  返回该对象库对象对应的**道具数据表**（字段随对象库配置定义）：

  ```lua
  local data = ObjectLib:GetItemData(1)
  for k, v in pairs(data or {}) do print(k, v) end
  ```

- 该方法的其他说明：
  获取指定对象库对象的道具数据。经内部 ObjectLib 实例读取，失败返回 nil（注意：源码中实际调用 getLivingData，疑似笔误）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local data = ObjectLib:GetItemData(1)

if data then
    for k, v in pairs(data) do
        print(k, v)
    end
end
```

**说明**

获取指定对象库对象的道具数据。**注意**：源码中该方法实际调用 `getLivingData`（疑似引擎笔误），返回内容可能与 `GetLivingData` 相同。

```lua
local data = ObjectLib:GetItemData(libobjid)
```

> ⚠️ 未登记于 DevApiCfg；`ObjectLib` 未初始化或查询失败返回 nil。


## GetLivingData [​](#getlivingdata)

`ObjectLib:GetLivingData(libobjid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - libobjid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`table`**](../enums.md#lua_type) 返回获取到的存活数据（类型：table）

- 返回表字段：

  返回**存活数据表**（生命/属性等，字段随对象库配置）：

  ```lua
  local data = ObjectLib:GetLivingData(1)
  ```

- 该方法的其他说明：
  获取指定对象库对象的存活（生物）数据。经内部 ObjectLib 实例 getLivingData 读取，失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定对象库对象的存活（生物）数据
    local result = ObjectLib:GetLivingData(1)
    print(result)
```

**说明**

获取指定对象库对象的存活（生物）数据（经内部 `ObjectLib` 实例 `getLivingData`）。取不到或非 OK 时返回 nil。

```lua
local data = ObjectLib:GetLivingData(libobjid)
```

> ⚠️ 未登记于 DevApiCfg；`ObjectLib` 未初始化或查询失败返回 nil。


## GetPositionData [​](#getpositiondata)

`ObjectLib:GetPositionData(libobjid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - libobjid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`table`**](../enums.md#lua_type) 返回获取到的坐标数据（类型：table）

- 返回表字段：

  返回**坐标数据表**：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `x` / `y` / `z` | number | 位置分量 |

  ```lua
  local pos = ObjectLib:GetPositionData(1)
  print(pos and pos.x, pos and pos.y, pos and pos.z)
  ```

- 该方法的其他说明：
  获取指定对象库对象的坐标数据。经内部 ObjectLib 实例 getPositionData 读取，失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local pos = ObjectLib:GetPositionData(1)

if pos then
    print(pos.x, pos.y, pos.z)
end
```

**说明**

获取指定对象库对象的坐标数据（经内部 `ObjectLib` 实例 `getPositionData`）。取不到或非 OK 时返回 nil。

```lua
local data = ObjectLib:GetPositionData(libobjid)
```

> ⚠️ 未登记于 DevApiCfg；`ObjectLib` 未初始化或查询失败返回 nil。
