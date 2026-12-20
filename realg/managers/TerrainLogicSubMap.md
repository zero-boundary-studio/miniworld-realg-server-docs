# TerrainLogicSubMap — 地形逻辑子地图

> realG 类：`UGCClassList.TerrainLogicSubMap`；源码：`luascript/ugc/terrain/SubMap.lua`。
> 地形逻辑树中的子地图节点：房间 ID、群系、范围、边与连通性。

> ⚠️ 由 TerrainLogicTreeNode:SubMapInit 创建；直接构造需提供 mapConfig。

## 获取/构造

该类没有单例 `GetInst`，用类工厂构造：

```lua
local obj = UGCClassList.TerrainLogicSubMap.instance(taskid, mapConfig)
```

> 以上构造参数仅为签名形式；实际使用时应由组件/管理器传入有效配置、对象和回调。

## 属性/字段

以下字段由源码中 `self.<字段> = ...` 赋值提取；类型按赋值表达式推断（`any` 表示无法从源码直接确定）。

| 字段 | 类型 | 说明 | 源码行 |
| --- | --- | --- | --- |
| `taskid` | `any` | 任务ID | 6 |
| `roomid` | `any` | 房间ID | 7 |
| `biomeid` | `any` | 群系ID | 8 |
| `lenX` | `any` | 长度X | 9 |
| `lenZ` | `any` | 长度Z | 10 |
| `edges` | `table` | 边 | 11 |
| `edgeMax` | `any` | 边最大 | 12 |
| `birth` | `any` | 出生 | 13 |
| `specialBiome` | `any` | 特殊群系 | 14 |

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`Init`](#init) | `taskid, mapConfig` | 初始化实例状态（构造/进入世界时调用） |
| [`Connect`](#connect) | `otherMap` | 连接两个子地图（在双方 edges 中登记） |
| [`CanConnect`](#canconnect) | `—` | 判断子地图是否还能连接（边数未达到上限） |

## 方法详情

### `Init`

`TerrainLogicSubMap:Init(taskid, mapConfig)`

- **参数**：
  - `taskid`: `string` — 任务 ID
  - `mapConfig`: `table` — 地图/子地图配置
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：初始化实例状态（构造/进入世界时调用）。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/terrain/SubMap.lua:5`

- **示例**：

```lua
local obj = UGCClassList.TerrainLogicSubMap.instance(taskid, mapConfig)
obj:Init("test", {})
```

### `Connect`

`TerrainLogicSubMap:Connect(otherMap)`

- **参数**：
  - `otherMap`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：连接两个子地图（在双方 edges 中登记）。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/terrain/SubMap.lua:21`

- **示例**：

```lua
local obj = UGCClassList.TerrainLogicSubMap.instance(taskid, mapConfig)
obj:Connect(0)
```

### `CanConnect`

`TerrainLogicSubMap:CanConnect()`

- **参数**：无
- **返回值**（源码返回表达式）：`#self.edges < self.edgeMax`
- **说明**：判断子地图是否还能连接（边数未达到上限）。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/terrain/SubMap.lua:33`

- **示例**：

```lua
local obj = UGCClassList.TerrainLogicSubMap.instance(taskid, mapConfig)
local ret = obj:CanConnect()
```

