# MotionTask — 运动任务

> realG 类：`UGCClassList.MotionTask`；源码：`luascript/ugc/framework/base/MotionTask.lua`。
> 运动器组件的单个运动任务：运动配置、开始/停止、存档与事件。

> ⚠️ 由 `MotionGroup:CreateMotionTask` 创建；通常通过运动器组件使用。

## 获取/构造

该类没有单例 `GetInst`，由动作/运动组件按配置直接构造（`UGCClassList` 类表可调用）：

```lua
local obj = UGCClassList.MotionTask(cfg, index, motionGroup)
```

> 以上构造参数仅为签名形式；实际使用时应由组件/管理器传入有效配置、对象和回调。

## 属性/字段

以下字段由源码中 `self.<字段> = ...` 赋值提取；类型按赋值表达式推断（`any` 表示无法从源码直接确定）。

| 字段 | 类型 | 说明 | 源码行 |
| --- | --- | --- | --- |
| `motionCfg` | `table` | 运动配置 | 35 |
| `motionGroup` | `any` | 运动分组 | 36 |
| `index` | `any` | 下标 | 38 |
| `runTime` | `number` | 运行时间 | 39 |
| `isStart` | `boolean` | 判断是否开始 | 40 |
| `addDtTime` | `number` | 添加增量时间时间 | 41 |
| `taskTime` | `any` | 任务时间 | 71 |
| `taskFn` | `any` | 任务函数 | 76 |
| `isLoad` | `any` | 判断是否加载 | 115 |
| `beginData` | `any` | 开始数据 | 150 |
| `motion` | `any` | 运动 | 159 |
| `transform` | `any` | 变换 | 165 |
| `isBeginDelay` | `any` | 判断是否开始延迟 | 192 |

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`Init`](#init) | `cfg, index, motionGroup` | 初始化实例状态（构造/进入世界时调用） |
| [`GetBeginType`](#getbegintype) | `—` | 获取动作/任务的开始类型 |
| [`IsRuning`](#isruning) | `—` | 判断动作/任务是否正在运行 |
| [`IsNeedSave`](#isneedsave) | `—` | 判断是否需要保存 |
| [`OnUpdate`](#onupdate) | `dt` | 每帧更新动作/任务 |
| [`OnStart`](#onstart) | `timeLeft` | 动作/任务开始时的回调 |
| [`MarkBackData`](#markbackdata) | `—` | 标记回退/返回数据 |
| [`CreateMotion`](#createmotion) | `—` | 根据运动配置创建原生运动对象 |
| [`StartTimeTask`](#starttimetask) | `time, fn, isBeginDelay` | 启动定时任务 |
| [`OnFinish`](#onfinish) | `timeLeft` | 动作/任务结束时的回调 |
| [`Stop`](#stop) | `timeLeft` | 停止动作/任务 |
| [`OnEvent`](#onevent) | `isStart` | 处理动作/任务事件 |
| [`OnLoad`](#onload) | `data` | 从存档表恢复动作/任务状态 |
| [`OnSave`](#onsave) | `—` | 把当前动作/任务状态序列化为表返回 |
| [`CheckSaveData`](#checksavedata) | `data` | 检查保存数据 |
| [`CallMotionFn`](#callmotionfn) | `fnName, ...` | 调用运动对象的方法 |

## 方法详情

### `Init`

`MotionTask:Init(cfg, index, motionGroup)`

- **参数**：
  - `cfg`: `table` — 配置表
  - `index`: `number` — 下标/序号
  - `motionGroup`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：初始化实例状态（构造/进入世界时调用）。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/base/MotionTask.lua:34`

- **示例**：

```lua
local obj = UGCClassList.MotionTask(cfg, index, motionGroup)
obj:Init({}, 0, 0)
```

### `GetBeginType`

`MotionTask:GetBeginType()`

- **参数**：无
- **返回值**（源码返回表达式）：`self.motionCfg.beginType or CmpEnum.MotionGroup.BeginType.Now`
- **说明**：获取动作/任务的开始类型。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/base/MotionTask.lua:46`

- **示例**：

```lua
local obj = UGCClassList.MotionTask(cfg, index, motionGroup)
local ret = obj:GetBeginType()
```

### `IsRuning`

`MotionTask:IsRuning()`

- **参数**：无
- **返回值**（源码返回表达式）：`true`；`false`
- **说明**：判断动作/任务是否正在运行。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/base/MotionTask.lua:52`

- **示例**：

```lua
local obj = UGCClassList.MotionTask(cfg, index, motionGroup)
local ret = obj:IsRuning()
```

### `IsNeedSave`

`MotionTask:IsNeedSave()`

- **参数**：无
- **返回值**（源码返回表达式）：`true`
- **说明**：判断是否需要保存。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/base/MotionTask.lua:60`

- **示例**：

```lua
local obj = UGCClassList.MotionTask(cfg, index, motionGroup)
local ret = obj:IsNeedSave()
```

### `OnUpdate`

`MotionTask:OnUpdate(dt)`

- **参数**：
  - `dt`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：每帧更新动作/任务。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/base/MotionTask.lua:64`

- **示例**：

```lua
local obj = UGCClassList.MotionTask(cfg, index, motionGroup)
obj:OnUpdate(0)
```

### `OnStart`

`MotionTask:OnStart(timeLeft)`

- **参数**：
  - `timeLeft`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：动作/任务开始时的回调。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/base/MotionTask.lua:105`

- **示例**：

```lua
local obj = UGCClassList.MotionTask(cfg, index, motionGroup)
obj:OnStart(0)
```

### `MarkBackData`

`MotionTask:MarkBackData()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：标记回退/返回数据。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/base/MotionTask.lua:148`

- **示例**：

```lua
local obj = UGCClassList.MotionTask(cfg, index, motionGroup)
obj:MarkBackData()
```

### `CreateMotion`

`MotionTask:CreateMotion()`

- **参数**：无
- **返回值**（源码返回表达式）：`GetTraceGameObjectId(self.motionGroup and self.motionGroup.gameObject)`
- **说明**：根据运动配置创建原生运动对象。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/base/MotionTask.lua:154`

- **示例**：

```lua
local obj = UGCClassList.MotionTask(cfg, index, motionGroup)
local ret = obj:CreateMotion()
```

### `StartTimeTask`

`MotionTask:StartTimeTask(time, fn, isBeginDelay)`

- **参数**：
  - `time`: `number` — 时间
  - `fn`: `function` — 函数
  - `isBeginDelay`: `boolean` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：启动定时任务。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/base/MotionTask.lua:189`

- **示例**：

```lua
local obj = UGCClassList.MotionTask(cfg, index, motionGroup)
obj:StartTimeTask(0, function(...) end, false)
```

### `OnFinish`

`MotionTask:OnFinish(timeLeft)`

- **参数**：
  - `timeLeft`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：动作/任务结束时的回调。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/base/MotionTask.lua:195`

- **示例**：

```lua
local obj = UGCClassList.MotionTask(cfg, index, motionGroup)
obj:OnFinish(0)
```

### `Stop`

`MotionTask:Stop(timeLeft)`

- **参数**：
  - `timeLeft`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：停止动作/任务。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/base/MotionTask.lua:237`

- **示例**：

```lua
local obj = UGCClassList.MotionTask(cfg, index, motionGroup)
obj:Stop(0)
```

### `OnEvent`

`MotionTask:OnEvent(isStart)`

- **参数**：
  - `isStart`: `boolean` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：处理动作/任务事件。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/base/MotionTask.lua:257`

- **示例**：

```lua
local obj = UGCClassList.MotionTask(cfg, index, motionGroup)
obj:OnEvent(false)
```

### `OnLoad`

`MotionTask:OnLoad(data)`

- **参数**：
  - `data`: `table` — 数据表
- **返回值**（源码返回表达式）：`false`；`true`；`false`
- **说明**：从存档表恢复动作/任务状态。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/base/MotionTask.lua:265`

- **示例**：

```lua
local obj = UGCClassList.MotionTask(cfg, index, motionGroup)
local ret = obj:OnLoad({})
```

### `OnSave`

`MotionTask:OnSave()`

- **参数**：无
- **返回值**（源码返回表达式）：`data`
- **说明**：把当前动作/任务状态序列化为表返回。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/base/MotionTask.lua:303`

- **示例**：

```lua
local obj = UGCClassList.MotionTask(cfg, index, motionGroup)
local ret = obj:OnSave()
```

### `CheckSaveData`

`MotionTask:CheckSaveData(data)`

- **参数**：
  - `data`: `table` — 数据表
- **返回值**（源码返回表达式）：`nil`；`nil`；`data`
- **说明**：检查保存数据。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/base/MotionTask.lua:325`

- **示例**：

```lua
local obj = UGCClassList.MotionTask(cfg, index, motionGroup)
local ret = obj:CheckSaveData({})
```

### `CallMotionFn`

`MotionTask:CallMotionFn(fnName, ...)`

- **参数**：
  - `fnName`: `any` — 参数（按实际语义填写）
  - `...`: `any` — 额外的不定参数
- **返回值**（源码返回表达式）：`self.motionGroup.gameObject:FnPcall(false, self.motion, self.motion[fnName], ...`；`MotionTask`
- **说明**：调用运动对象的方法。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/base/MotionTask.lua:343`

- **示例**：

```lua
local obj = UGCClassList.MotionTask(cfg, index, motionGroup)
-- `...` 按需传入额外参数
local ret = obj:CallMotionFn(0)
```

