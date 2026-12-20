# GameVM.ObjectLib — 对象库

> realG 访问路径：`GameVM.ObjectLib`；源码：`luascript/ugc/logic/api/objectlib.lua`。

对象库/对象组库的查询与管理。

- 官方 UGC 模块：`ServiceEnv.ObjectLib` → [`ugc/modules/ObjectLib.md`](../../ugc/modules/ObjectLib.md)

## 调用方式

```lua
local ObjectLib = GameVM.ObjectLib
-- 之后用 ObjectLib:方法名(参数) 调用
```

- 方法名以 lowCamelCase 为主（个别历史方法为 PascalCase），与 UGC 上层的 PascalCase 命名不同。
- `GameVM` 在触发/逻辑 VM 初始化后可用；若为 `nil`，说明当前运行环境尚未初始化触发器 VM。
- 也可用 `require("luascript.ugc.logic.api.<file>").new()` 创建独立实例，但一般直接使用 `GameVM.<Module>` 单例。

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`getAreaData`](#getareadata) | `uuid` | 获取区域数据 |
| [`getItemData`](#getitemdata) | `uuid` | 获取指定对象库对象的道具数据。经内部 ObjectLib 实例读取，失败返回 nil（注意：源码中实际调用 getLivingData，疑似笔误）。 |
| [`getLivingData`](#getlivingdata) | `uuid` | 获取生物数据 |
| [`getPositionData`](#getpositiondata) | `uuid` | 获取位置数据 |

## 方法详情

### `getAreaData`

`GameVM.ObjectLib:getAreaData(uuid)`

- **参数**：
  - `uuid`: `number` — ID
- **返回值**：`ErrorCode.OK, areaid`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取区域数据。*（来源：GameVMConfig 底层 SS 接口定义（`objlib.getAreaData`））*
- **实现**：源码中调用 `self.Mini.objlib.getAreaData`。
- **对应 UGC 接口**：`ServiceEnv.ObjectLib:GetAreaData` —— 见 [`ObjectLib`](../../ugc/modules/ObjectLib.md#getareadata)。

- **示例**：

```lua
local ret, areaid = GameVM.ObjectLib:getAreaData(0)
print(ret, areaid)
```

### `getItemData`

`GameVM.ObjectLib:getItemData(uuid)`

- **参数**：
  - `uuid`: `number` — ID
- **返回值**（参考 UGC 上层接口）：
  - `result`: `table` — 返回获取到的道具数据（类型：table）
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：获取指定对象库对象的道具数据经内部 ObjectLib 实例读取，失败返回 nil（注意：源码中实际调用 getLivingData，疑似笔误）。*（来源：UGC 官方接口 `ObjectLib.GetItemData` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.objlib.getItemData`。
- **对应 UGC 接口**：`ServiceEnv.ObjectLib:GetItemData` —— 见 [`ObjectLib`](../../ugc/modules/ObjectLib.md#getitemdata)。

- **示例**：

```lua
local ret, result = GameVM.ObjectLib:getItemData(0)
print(ret, result)
```

### `getLivingData`

`GameVM.ObjectLib:getLivingData(uuid)`

- **参数**：
  - `uuid`: `number` — ID
- **返回值**：`ErrorCode.OK, objid`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取生物数据。*（来源：GameVMConfig 底层 SS 接口定义（`objlib.getLivingData`））*
- **实现**：源码中调用 `self.Mini.objlib.getLivingData`。
- **对应 UGC 接口**：`ServiceEnv.ObjectLib:GetLivingData` —— 见 [`ObjectLib`](../../ugc/modules/ObjectLib.md#getlivingdata)。

- **示例**：

```lua
local ret, objid = GameVM.ObjectLib:getLivingData(0)
print(ret, objid)
```

### `getPositionData`

`GameVM.ObjectLib:getPositionData(uuid)`

- **参数**：
  - `uuid`: `number` — ID
- **返回值**：`ErrorCode.OK, pos:table:{x,y,z}`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取位置数据。*（来源：GameVMConfig 底层 SS 接口定义（`objlib.getPositionData`））*
- **实现**：源码中调用 `self.Mini.objlib.getPositionData`。
- **对应 UGC 接口**：`ServiceEnv.ObjectLib:GetPositionData` —— 见 [`ObjectLib`](../../ugc/modules/ObjectLib.md#getpositiondata)。

- **示例**：

```lua
local ret, pos = GameVM.ObjectLib:getPositionData(0)
print(ret, pos)
```

