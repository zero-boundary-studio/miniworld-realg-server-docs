# TerrainLogicTree — 地形逻辑树

> realG 类：`UGCClassList.TerrainLogicTree`；源码：`luascript/ugc/terrain/LogicTree.lua`。
> 地形逻辑树：根据配置/随机数创建任务节点并连接。

> ⚠️ 地形生成流程内部使用；Begin 依赖全局 treeConfig/random 与配置结构。

## 获取/构造

该类没有单例 `GetInst`，用类工厂构造：

```lua
local obj = UGCClassList.TerrainLogicTree.instance()
```

> 以上构造参数仅为签名形式；实际使用时应由组件/管理器传入有效配置、对象和回调。

## 属性/字段

以下字段由源码中 `self.<字段> = ...` 赋值提取；类型按赋值表达式推断（`any` 表示无法从源码直接确定）。

| 字段 | 类型 | 说明 | 源码行 |
| --- | --- | --- | --- |
| `MaxDepth` | `number` | 最大深度 | 139 |
| `MinDepth` | `number` | 最小深度 | 140 |
| `config` | `any` | 配置 | 144 |
| `random` | `any` | 随机 | 145 |
| `unUsedTasks` | `table` | 未使用任务 | 146 |
| `tasks` | `table` | 任务 | 147 |
| `startTask` | `any` | 开始任务 | 148 |
| `depth` | `number` | 深度 | 229 |

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`Init`](#init) | `—` | 初始化实例状态（构造/进入世界时调用） |
| [`Begin`](#begin) | `worldtree, random` | 按配置和随机数创建任务节点并开始连接 |
| [`TaskConnnect`](#taskconnnect) | `startNode, unUseNodes` | 任务连接 |
| [`_randomNodes`](#_randomnodes) | `nodes, needJudge` | 随机节点 |
| [`_findCanConnectNodes`](#_findcanconnectnodes) | `startNode, nodes` | 查找判断能否连接节点 |
| [`_getConnectNode`](#_getconnectnode) | `attachNodes` | 获取连接节点 |
| [`_connectNode`](#_connectnode) | `startNode, nextNode` | 连接节点 |

## 方法详情

### `Init`

`TerrainLogicTree:Init()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：初始化实例状态（构造/进入世界时调用）。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/terrain/LogicTree.lua:138`

- **示例**：

```lua
local obj = UGCClassList.TerrainLogicTree.instance()
obj:Init()
```

### `Begin`

`TerrainLogicTree:Begin(worldtree, random)`

- **参数**：
  - `worldtree`: `table` — 世界树数据
  - `random`: `table` — 随机对象
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：按配置和随机数创建任务节点并开始连接。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/terrain/LogicTree.lua:143`

- **示例**：

```lua
local obj = UGCClassList.TerrainLogicTree.instance()
obj:Begin({}, {})
```

### `TaskConnnect`

`TerrainLogicTree:TaskConnnect(startNode, unUseNodes)`

- **参数**：
  - `startNode`: `any` — 参数（按实际语义填写）
  - `unUseNodes`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：任务连接。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/terrain/LogicTree.lua:218`

- **示例**：

```lua
local obj = UGCClassList.TerrainLogicTree.instance()
obj:TaskConnnect(0, 0)
```

### `_randomNodes`

`TerrainLogicTree:_randomNodes(nodes, needJudge)`

- **参数**：
  - `nodes`: `any` — 参数（按实际语义填写）
  - `needJudge`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`nil`；`nil`；`selectNodes[self.random:getLua(1, #selectNodes)]`
- **说明**：随机节点。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/terrain/LogicTree.lua:303`

- **示例**：

```lua
local obj = UGCClassList.TerrainLogicTree.instance()
local ret = obj:_randomNodes(0, 0)
```

### `_findCanConnectNodes`

`TerrainLogicTree:_findCanConnectNodes(startNode, nodes)`

- **参数**：
  - `startNode`: `any` — 参数（按实际语义填写）
  - `nodes`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`nodes`；`findPrefectNodes`；`findGoodNodes`
- **说明**：查找判断能否连接节点。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/terrain/LogicTree.lua:327`

- **示例**：

```lua
local obj = UGCClassList.TerrainLogicTree.instance()
local ret = obj:_findCanConnectNodes(0, 0)
```

### `_getConnectNode`

`TerrainLogicTree:_getConnectNode(attachNodes)`

- **参数**：
  - `attachNodes`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`attachNodes[nextIndex]`；`lowestNode`；`highestNode`
- **说明**：获取连接节点。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/terrain/LogicTree.lua:360`

- **示例**：

```lua
local obj = UGCClassList.TerrainLogicTree.instance()
local ret = obj:_getConnectNode(0)
```

### `_connectNode`

`TerrainLogicTree:_connectNode(startNode, nextNode)`

- **参数**：
  - `startNode`: `any` — 参数（按实际语义填写）
  - `nextNode`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false`；`false`；`true`
- **说明**：连接节点。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/terrain/LogicTree.lua:399`

- **示例**：

```lua
local obj = UGCClassList.TerrainLogicTree.instance()
local ret = obj:_connectNode(0, 0)
```

