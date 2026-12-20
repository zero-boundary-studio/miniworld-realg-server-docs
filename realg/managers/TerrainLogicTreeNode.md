# TerrainLogicTreeNode — 地形逻辑树节点

> realG 类：`UGCClassList.TerrainLogicTreeNode`；源码：`luascript/ugc/terrain/TreeNode.lua`。
> 地形逻辑树的任务节点：锁/钥匙、子地图列表、起止子地图与连通。

> ⚠️ 由 TerrainLogicTree:Begin 创建；直接构造需提供配置与随机对象。

## 获取/构造

该类没有单例 `GetInst`，用类工厂构造：

```lua
local obj = UGCClassList.TerrainLogicTreeNode.instance(config, random)
```

> 以上构造参数仅为签名形式；实际使用时应由组件/管理器传入有效配置、对象和回调。

## 属性/字段

以下字段由源码中 `self.<字段> = ...` 赋值提取；类型按赋值表达式推断（`any` 表示无法从源码直接确定）。

| 字段 | 类型 | 说明 | 源码行 |
| --- | --- | --- | --- |
| `taskid` | `any` | 任务ID | 6 |
| `name` | `any` | 名称 | 7 |
| `locks` | `any` | 锁 | 8 |
| `keys` | `any` | 键 | 9 |
| `startSubMap` | `any` | 开始子地图 | 10 |
| `endSubMap` | `any` | 结束子地图 | 11 |
| `subMap` | `table` | 子地图 | 17 |

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`Init`](#init) | `config, random` | 初始化实例状态（构造/进入世界时调用） |
| [`SubMapInit`](#submapinit) | `maps, random` | 根据配置创建子地图列表 |
| [`RandomSubMap`](#randomsubmap) | `random` | 随机选择一个子地图 |
| [`GetStartSubMap`](#getstartsubmap) | `random` | 获取起始子地图 |
| [`GetEndSubMap`](#getendsubmap) | `random` | 获取结束子地图 |
| [`GetSubMapById`](#getsubmapbyid) | `...` | 按 subId 获取子地图 |
| [`CanConnect`](#canconnect) | `—` | 判断子地图是否还能连接（边数未达到上限） |

## 方法详情

### `Init`

`TerrainLogicTreeNode:Init(config, random)`

- **参数**：
  - `config`: `table` — 配置表
  - `random`: `table` — 随机对象
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：初始化实例状态（构造/进入世界时调用）。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/terrain/TreeNode.lua:5`

- **示例**：

```lua
local obj = UGCClassList.TerrainLogicTreeNode.instance(config, random)
obj:Init({}, {})
```

### `SubMapInit`

`TerrainLogicTreeNode:SubMapInit(maps, random)`

- **参数**：
  - `maps`: `any` — 参数（按实际语义填写）
  - `random`: `table` — 随机对象
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：根据配置创建子地图列表。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/terrain/TreeNode.lua:16`

- **示例**：

```lua
local obj = UGCClassList.TerrainLogicTreeNode.instance(config, random)
obj:SubMapInit(0, {})
```

### `RandomSubMap`

`TerrainLogicTreeNode:RandomSubMap(random)`

- **参数**：
  - `random`: `table` — 随机对象
- **返回值**（源码返回表达式）：`self.subMap[index]`；`nil`
- **说明**：随机选择一个子地图。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/terrain/TreeNode.lua:44`

- **示例**：

```lua
local obj = UGCClassList.TerrainLogicTreeNode.instance(config, random)
local ret = obj:RandomSubMap({})
```

### `GetStartSubMap`

`TerrainLogicTreeNode:GetStartSubMap(random)`

- **参数**：
  - `random`: `table` — 随机对象
- **返回值**（源码返回表达式）：`self.startSubMap`；`self:RandomSubMap(random)`
- **说明**：获取起始子地图。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/terrain/TreeNode.lua:62`

- **示例**：

```lua
local obj = UGCClassList.TerrainLogicTreeNode.instance(config, random)
local ret = obj:GetStartSubMap({})
```

### `GetEndSubMap`

`TerrainLogicTreeNode:GetEndSubMap(random)`

- **参数**：
  - `random`: `table` — 随机对象
- **返回值**（源码返回表达式）：`self.endSubMap`；`self:RandomSubMap(random)`
- **说明**：获取结束子地图。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/terrain/TreeNode.lua:70`

- **示例**：

```lua
local obj = UGCClassList.TerrainLogicTreeNode.instance(config, random)
local ret = obj:GetEndSubMap({})
```

### `GetSubMapById`

`TerrainLogicTreeNode:GetSubMapById(...)`

- **参数**：
  - `...`: `any` — 额外的不定参数
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：按 subId 获取子地图。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/terrain/TreeNode.lua:78`

- **示例**：

```lua
local obj = UGCClassList.TerrainLogicTreeNode.instance(config, random)
-- `...` 按需传入额外参数
obj:GetSubMapById()
```

### `CanConnect`

`TerrainLogicTreeNode:CanConnect()`

- **参数**：无
- **返回值**（源码返回表达式）：`true`；`false`
- **说明**：判断子地图是否还能连接（边数未达到上限）。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/terrain/TreeNode.lua:82`

- **示例**：

```lua
local obj = UGCClassList.TerrainLogicTreeNode.instance(config, random)
local ret = obj:CanConnect()
```

