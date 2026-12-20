# ActionLine — 直线动作

> realG 类：`UGCClassList.ActionLine`；源码：`luascript/ugc/framework/actions/ActionLine.lua`。
> 沿直线移动的动作（继承 ActionBase）。

> ⚠️ 由 `ActionGroup` 在 `ActionType.Line` 时创建。

## 获取/构造

该类没有单例 `GetInst`，由动作/运动组件按配置直接构造（`UGCClassList` 类表可调用）：

```lua
local obj = UGCClassList.ActionLine(cfg, center, gameObject, transform, index, callback)
```

> 以上构造参数仅为签名形式；实际使用时应由组件/管理器传入有效配置、对象和回调。

## 属性/字段

以下字段由源码中 `self.<字段> = ...` 赋值提取；类型按赋值表达式推断（`any` 表示无法从源码直接确定）。

| 字段 | 类型 | 说明 | 源码行 |
| --- | --- | --- | --- |
| `runTime` | `any` | 运行时间 | 26 |
| `moveAllDis` | `any` | 移动全部距离 | 30 |
| `maxRunTime` | `any` | 最大运行时间 | 101 |
| `speed` | `any` | 速度 | 109 |
| `actionDif` | `table` | 动作差异 | 117 |

### 继承自 ActionBase 的字段

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `actionCfg` | `any` | 动作配置 |
| `isLocal` | `boolean` | 判断是否本地 |
| `isStart` | `boolean` | 判断是否开始 |
| `isBack` | `boolean` | 判断是否返回 |
| `center` | `any` | 中心 |
| `gameObject` | `any` | 游戏对象 |
| `transform` | `any` | 变换 |
| `taskTime` | `number` | 任务时间 |
| `taskFn` | `any` | 任务函数 |
| `eventCallBack` | `any` | 事件回调 |
| `index` | `any` | 下标 |
| `diffData` | `any` | 差异数据 |
| `isDelayTime` | `boolean` | 判断是否延迟时间 |

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`Init`](#init) | `—` | 初始化实例状态（构造/进入世界时调用） |
| [`OnSave`](#onsave) | `—` | 把当前动作/任务状态序列化为表返回 |
| [`OnLoad`](#onload) | `data` | 从存档表恢复动作/任务状态 |
| [`EnsureMoveAllDis`](#ensuremovealldis) | `—` | 确保移动全部距离 |
| [`OnActionUpdate`](#onactionupdate) | `dt` | 动作每帧更新入口（由动作组驱动） |
| [`Move`](#move) | `x, y, z` | 按位移量移动动作对象 |
| [`OnStart`](#onstart) | `—` | 动作/任务开始时的回调 |
| [`OnOneCycleStop`](#ononecyclestop) | `—` | 动作单次周期结束时的清理/回调 |

### 继承自 ActionBase 的方法

以下方法由基类提供，调用方式相同；详细说明见 [`ActionBase.md`](ActionBase.md)。

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`GetBeginType`](ActionBase.md#getbegintype) | `—` | 获取动作/任务的开始类型 |
| [`BaseLoad`](ActionBase.md#baseload) | `data` | 动作基类读档 |
| [`BaseSave`](ActionBase.md#basesave) | `isPB` | 动作基类存档 |
| [`StartTimeTask`](ActionBase.md#starttimetask) | `time, fn, isDelayTime` | 启动定时任务 |
| [`OnUpdate`](ActionBase.md#onupdate) | `dt` | 每帧更新动作/任务 |
| [`IsRuning`](ActionBase.md#isruning) | `—` | 判断动作/任务是否正在运行 |
| [`Start`](ActionBase.md#start) | `—` | 开始动作/任务 |
| [`SetToBegin`](ActionBase.md#settobegin) | `—` | 把动作状态重置到起始 |
| [`OnFinish`](ActionBase.md#onfinish) | `timeLeft, diffData` | 动作/任务结束时的回调 |
| [`Stop`](ActionBase.md#stop) | `—` | 停止动作/任务 |
| [`Pause`](ActionBase.md#pause) | `—` | 暂停动作/任务 |
| [`Resume`](ActionBase.md#resume) | `—` | 恢复动作/任务 |
| [`OnEvent`](ActionBase.md#onevent) | `isStart` | 处理动作/任务事件 |
| [`OnStop`](ActionBase.md#onstop) | `—` | 动作停止回调 |

## 方法详情

### `Init`

`ActionLine:Init()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：初始化实例状态（构造/进入世界时调用）。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/actions/ActionLine.lua:5`

- **示例**：

```lua
local obj = UGCClassList.ActionLine(cfg, center, gameObject, transform, index, callback)
obj:Init()
```

### `OnSave`

`ActionLine:OnSave()`

- **参数**：无
- **返回值**（源码返回表达式）：`data`
- **说明**：把当前动作/任务状态序列化为表返回。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/actions/ActionLine.lua:9`

- **示例**：

```lua
local obj = UGCClassList.ActionLine(cfg, center, gameObject, transform, index, callback)
local ret = obj:OnSave()
```

### `OnLoad`

`ActionLine:OnLoad(data)`

- **参数**：
  - `data`: `table` — 数据表
- **返回值**（源码返回表达式）：`true`；`false`
- **说明**：从存档表恢复动作/任务状态。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/actions/ActionLine.lua:23`

- **示例**：

```lua
local obj = UGCClassList.ActionLine(cfg, center, gameObject, transform, index, callback)
local ret = obj:OnLoad({})
```

### `EnsureMoveAllDis`

`ActionLine:EnsureMoveAllDis()`

- **参数**：无
- **返回值**（源码返回表达式）：`true`；`false`；`self.moveAllDis ~= nil`
- **说明**：确保移动全部距离。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/actions/ActionLine.lua:41`

- **示例**：

```lua
local obj = UGCClassList.ActionLine(cfg, center, gameObject, transform, index, callback)
local ret = obj:EnsureMoveAllDis()
```

### `OnActionUpdate`

`ActionLine:OnActionUpdate(dt)`

- **参数**：
  - `dt`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：动作每帧更新入口（由动作组驱动）。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/actions/ActionLine.lua:61`

- **示例**：

```lua
local obj = UGCClassList.ActionLine(cfg, center, gameObject, transform, index, callback)
obj:OnActionUpdate(0)
```

### `Move`

`ActionLine:Move(x, y, z)`

- **参数**：
  - `x`: `number` — X 坐标
  - `y`: `number` — Y 坐标
  - `z`: `number` — Z 坐标
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：按位移量移动动作对象。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/actions/ActionLine.lua:78`

- **示例**：

```lua
local obj = UGCClassList.ActionLine(cfg, center, gameObject, transform, index, callback)
obj:Move(0, 0, 0)
```

### `OnStart`

`ActionLine:OnStart()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：动作/任务开始时的回调。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/actions/ActionLine.lua:94`

- **示例**：

```lua
local obj = UGCClassList.ActionLine(cfg, center, gameObject, transform, index, callback)
obj:OnStart()
```

### `OnOneCycleStop`

`ActionLine:OnOneCycleStop()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：动作单次周期结束时的清理/回调。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/actions/ActionLine.lua:125`

- **示例**：

```lua
local obj = UGCClassList.ActionLine(cfg, center, gameObject, transform, index, callback)
obj:OnOneCycleStop()
```

