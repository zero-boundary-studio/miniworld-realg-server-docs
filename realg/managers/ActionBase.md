# ActionBase — 动作基类

> realG 类：`UGCClassList.ActionBase`；源码：`luascript/ugc/framework/actions/ActionBase.lua`。
> 运动器动作基类：配置、开始/暂停/恢复/停止、周期回调、事件与存档。

> ⚠️ 由 `ActionGroup` 组件按 `Mini.Action.ActionType` 创建；一般不要手动 new，除非在扩展动作类型。

## 获取/构造

该类没有单例 `GetInst`，由动作/运动组件按配置直接构造（`UGCClassList` 类表可调用）：

```lua
local obj = UGCClassList.ActionBase(cfg, center, gameObject, transform, index, callback)
```

> 以上构造参数仅为签名形式；实际使用时应由组件/管理器传入有效配置、对象和回调。

## 属性/字段

以下字段由源码中 `self.<字段> = ...` 赋值提取；类型按赋值表达式推断（`any` 表示无法从源码直接确定）。

| 字段 | 类型 | 说明 | 源码行 |
| --- | --- | --- | --- |
| `actionCfg` | `any` | 动作配置 | 6 |
| `isLocal` | `boolean` | 判断是否本地 | 7 |
| `isStart` | `boolean` | 判断是否开始 | 13 |
| `isBack` | `boolean` | 判断是否返回 | 14 |
| `center` | `any` | 中心 | 15 |
| `gameObject` | `any` | 游戏对象 | 16 |
| `transform` | `any` | 变换 | 17 |
| `taskTime` | `number` | 任务时间 | 18 |
| `taskFn` | `any` | 任务函数 | 19 |
| `eventCallBack` | `any` | 事件回调 | 20 |
| `index` | `any` | 下标 | 21 |
| `diffData` | `any` | 差异数据 | 35 |
| `isDelayTime` | `boolean` | 判断是否延迟时间 | 42 |
| `runTime` | `number` | 运行时间 | 245 |

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`Init`](#init) | `cfg, center, gameObject, transform, index, eventCallBack` | 初始化实例状态（构造/进入世界时调用） |
| [`GetBeginType`](#getbegintype) | `—` | 获取动作/任务的开始类型 |
| [`BaseLoad`](#baseload) | `data` | 动作基类读档 |
| [`BaseSave`](#basesave) | `isPB` | 动作基类存档 |
| [`OnLoad`](#onload) | `data` | 从存档表恢复动作/任务状态 |
| [`OnSave`](#onsave) | `—` | 把当前动作/任务状态序列化为表返回 |
| [`StartTimeTask`](#starttimetask) | `time, fn, isDelayTime` | 启动定时任务 |
| [`OnUpdate`](#onupdate) | `dt` | 每帧更新动作/任务 |
| [`IsRuning`](#isruning) | `—` | 判断动作/任务是否正在运行 |
| [`Start`](#start) | `—` | 开始动作/任务 |
| [`SetToBegin`](#settobegin) | `—` | 把动作状态重置到起始 |
| [`OnFinish`](#onfinish) | `timeLeft, diffData` | 动作/任务结束时的回调 |
| [`Stop`](#stop) | `—` | 停止动作/任务 |
| [`Pause`](#pause) | `—` | 暂停动作/任务 |
| [`Resume`](#resume) | `—` | 恢复动作/任务 |
| [`OnEvent`](#onevent) | `isStart` | 处理动作/任务事件 |
| [`OnActionUpdate`](#onactionupdate) | `dt` | 动作每帧更新入口（由动作组驱动） |
| [`OnStart`](#onstart) | `—` | 动作/任务开始时的回调 |
| [`OnStop`](#onstop) | `—` | 动作停止回调 |
| [`OnOneCycleStop`](#ononecyclestop) | `—` | 动作单次周期结束时的清理/回调 |

## 方法详情

### `Init`

`ActionBase:Init(cfg, center, gameObject, transform, index, eventCallBack)`

- **参数**：
  - `cfg`: `table` — 配置表
  - `center`: `any` — 参数（按实际语义填写）
  - `gameObject`: `any` — 参数（按实际语义填写）
  - `transform`: `any` — 参数（按实际语义填写）
  - `index`: `number` — 下标/序号
  - `eventCallBack`: `function` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：初始化实例状态（构造/进入世界时调用）。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/actions/ActionBase.lua:5`

- **示例**：

```lua
local obj = UGCClassList.ActionBase(cfg, center, gameObject, transform, index, callback)
obj:Init({}, 0, 0, 0, 0, function(...) end)
```

### `GetBeginType`

`ActionBase:GetBeginType()`

- **参数**：无
- **返回值**（源码返回表达式）：`self.actionCfg.beginType`
- **说明**：获取动作/任务的开始类型。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/actions/ActionBase.lua:24`

- **示例**：

```lua
local obj = UGCClassList.ActionBase(cfg, center, gameObject, transform, index, callback)
local ret = obj:GetBeginType()
```

### `BaseLoad`

`ActionBase:BaseLoad(data)`

- **参数**：
  - `data`: `table` — 数据表
- **返回值**（源码返回表达式）：`isStart`；`false`
- **说明**：动作基类读档。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/actions/ActionBase.lua:28`

- **示例**：

```lua
local obj = UGCClassList.ActionBase(cfg, center, gameObject, transform, index, callback)
local ret = obj:BaseLoad({})
```

### `BaseSave`

`ActionBase:BaseSave(isPB)`

- **参数**：
  - `isPB`: `boolean` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`baseData`
- **说明**：动作基类存档。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/actions/ActionBase.lua:83`

- **示例**：

```lua
local obj = UGCClassList.ActionBase(cfg, center, gameObject, transform, index, callback)
local ret = obj:BaseSave(false)
```

### `OnLoad`

`ActionBase:OnLoad(data)`

- **参数**：
  - `data`: `table` — 数据表
- **返回值**（源码返回表达式）：`false`
- **说明**：从存档表恢复动作/任务状态。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/actions/ActionBase.lua:113`

- **示例**：

```lua
local obj = UGCClassList.ActionBase(cfg, center, gameObject, transform, index, callback)
local ret = obj:OnLoad({})
```

### `OnSave`

`ActionBase:OnSave()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：把当前动作/任务状态序列化为表返回。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/actions/ActionBase.lua:117`

- **示例**：

```lua
local obj = UGCClassList.ActionBase(cfg, center, gameObject, transform, index, callback)
obj:OnSave()
```

### `StartTimeTask`

`ActionBase:StartTimeTask(time, fn, isDelayTime)`

- **参数**：
  - `time`: `number` — 时间
  - `fn`: `function` — 函数
  - `isDelayTime`: `boolean` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：启动定时任务。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/actions/ActionBase.lua:121`

- **示例**：

```lua
local obj = UGCClassList.ActionBase(cfg, center, gameObject, transform, index, callback)
obj:StartTimeTask(0, function(...) end, false)
```

### `OnUpdate`

`ActionBase:OnUpdate(dt)`

- **参数**：
  - `dt`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：每帧更新动作/任务。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/actions/ActionBase.lua:127`

- **示例**：

```lua
local obj = UGCClassList.ActionBase(cfg, center, gameObject, transform, index, callback)
obj:OnUpdate(0)
```

### `IsRuning`

`ActionBase:IsRuning()`

- **参数**：无
- **返回值**（源码返回表达式）：`true`；`false`
- **说明**：判断动作/任务是否正在运行。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/actions/ActionBase.lua:143`

- **示例**：

```lua
local obj = UGCClassList.ActionBase(cfg, center, gameObject, transform, index, callback)
local ret = obj:IsRuning()
```

### `Start`

`ActionBase:Start()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：开始动作/任务。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/actions/ActionBase.lua:151`

- **示例**：

```lua
local obj = UGCClassList.ActionBase(cfg, center, gameObject, transform, index, callback)
obj:Start()
```

### `SetToBegin`

`ActionBase:SetToBegin()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：把动作状态重置到起始。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/actions/ActionBase.lua:189`

- **示例**：

```lua
local obj = UGCClassList.ActionBase(cfg, center, gameObject, transform, index, callback)
obj:SetToBegin()
```

### `OnFinish`

`ActionBase:OnFinish(timeLeft, diffData)`

- **参数**：
  - `timeLeft`: `any` — 参数（按实际语义填写）
  - `diffData`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：动作/任务结束时的回调。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/actions/ActionBase.lua:233`

- **示例**：

```lua
local obj = UGCClassList.ActionBase(cfg, center, gameObject, transform, index, callback)
obj:OnFinish(0, 0)
```

### `Stop`

`ActionBase:Stop()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：停止动作/任务。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/actions/ActionBase.lua:289`

- **示例**：

```lua
local obj = UGCClassList.ActionBase(cfg, center, gameObject, transform, index, callback)
obj:Stop()
```

### `Pause`

`ActionBase:Pause()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：暂停动作/任务。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/actions/ActionBase.lua:305`

- **示例**：

```lua
local obj = UGCClassList.ActionBase(cfg, center, gameObject, transform, index, callback)
obj:Pause()
```

### `Resume`

`ActionBase:Resume()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：恢复动作/任务。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/actions/ActionBase.lua:309`

- **示例**：

```lua
local obj = UGCClassList.ActionBase(cfg, center, gameObject, transform, index, callback)
obj:Resume()
```

### `OnEvent`

`ActionBase:OnEvent(isStart)`

- **参数**：
  - `isStart`: `boolean` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：处理动作/任务事件。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/actions/ActionBase.lua:313`

- **示例**：

```lua
local obj = UGCClassList.ActionBase(cfg, center, gameObject, transform, index, callback)
obj:OnEvent(false)
```

### `OnActionUpdate`

`ActionBase:OnActionUpdate(dt)`

- **参数**：
  - `dt`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：动作每帧更新入口（由动作组驱动）。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/actions/ActionBase.lua:321`

- **示例**：

```lua
local obj = UGCClassList.ActionBase(cfg, center, gameObject, transform, index, callback)
obj:OnActionUpdate(0)
```

### `OnStart`

`ActionBase:OnStart()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：动作/任务开始时的回调。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/actions/ActionBase.lua:325`

- **示例**：

```lua
local obj = UGCClassList.ActionBase(cfg, center, gameObject, transform, index, callback)
obj:OnStart()
```

### `OnStop`

`ActionBase:OnStop()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：动作停止回调。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/actions/ActionBase.lua:329`

- **示例**：

```lua
local obj = UGCClassList.ActionBase(cfg, center, gameObject, transform, index, callback)
obj:OnStop()
```

### `OnOneCycleStop`

`ActionBase:OnOneCycleStop()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：动作单次周期结束时的清理/回调。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/actions/ActionBase.lua:333`

- **示例**：

```lua
local obj = UGCClassList.ActionBase(cfg, center, gameObject, transform, index, callback)
obj:OnOneCycleStop()
```

