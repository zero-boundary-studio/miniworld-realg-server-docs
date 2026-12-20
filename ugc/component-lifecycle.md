# 组件生命周期回调（Component Lifecycle）

> 收录组件脚本（`local Script = {}` ... `return Script`）中，由引擎在**特定时机自动调用**的函数。
> 组件脚本只需按需定义同名函数（覆写），**不要手动调用**；未定义时引擎自动跳过。
> 来源：3.0 引擎源码 `ugc/framework/base/`，对照官方 Wiki《组件函数》整理。

---

## 核心概念

生命周期回调和普通函数（如 `OnStart` 里调 `self:AddEvent`）方向相反：

| | 谁发起 | 你怎么用 |
|---|---|---|
| 普通函数 | 你的脚本主动调 | `self:xxx(...)` |
| **生命周期回调** | **引擎在特定时机调你** | 定义 `function Script:xxx(...)` 等着被调用 |

> ⚠️ 这些函数是**覆写**关系：引擎检测到组件定义了同名函数才加入对应调用列表。定义错名字 / 参数顺序不对，回调不会触发。

---

## 回调一览表（12 个）

| 回调 | 触发时机 | 参数 | 常用场景 |
| --- | --- | --- | --- |
| [OnStart](#onstart) | 组件加载并开始运行（首次创建或进入运行模式） | `isFirstCreate` | 注册事件、开定时器、初始化数据 |
| [OnToRunMode](#ontorunmode) | 编辑模式→运行模式且组件需重新运行 | 无 | 补做运行期初始化 |
| [OnUpdate](#onupdate) | 组件启用且有效时**每帧** | `dt` | 连续运动、逐帧状态检测 |
| [OnTick](#ontick) | 组件启用且有效时**每个逻辑 Tick** | `dt` | 固定步长的逻辑推进 |
| [OnLoad](#onload) | 加载存档、组件数据反序列化后 | `data` | 恢复存档数据 |
| [OnSave](#onsave) | 保存存档时 | `isPB` | 返回要持久化的数据表 |
| [OnDestroy](#ondestroy) | 组件被移除或所属对象销毁时 | `isRemoveCmp` | 清理定时器、外部引用 |
| [OnEnable](#onenable) | 调用 `SetEnable(true)` 启用组件时 | 无 | 恢复监听、刷新界面 |
| [OnDisable](#ondisable) | 调用 `SetEnable(false)` 停用组件时 | 无 | 移除临时监听、保存临时状态 |
| [OnSetEnableByPos](#onsetenablebypos) | `SetEnableByPos` 写入方块位置标记后 | `x, y, z, flag` | 响应方块位置的启停 |
| [OnEditUpdate](#oneditupdate) | 编辑器模式下每帧（仅定义了才调） | `dt` | 编辑器内实时预览 |
| [OnSaveEdit](#onsaveedit) | 编辑器保存世界/对象时（仅定义了才调） | 无 | 保存编辑器临时配置 |

**补充（其它对象类型专属）**：方块组件还可覆写 `OnBlockTick(dt)`（方块被逻辑刻驱动时调用）；运动任务有 `OnFinish()` / `OnEvent(isStart)`。见文末「补充」。

---

## 各回调详解

### OnStart（组件启动）

`OnStart(isFirstCreate)`

- **触发时机**：组件被加载并开始运行时（首次创建或进入运行模式）。
- **参数**：`isFirstCreate` — 是否首次创建。
- **说明**：组件启动入口。通常在这里注册事件监听、启动定时器、初始化运行期数据。你之前写的枪械升级、防外挂脚本用的就是这个回调。
- **覆写示例**：

```lua
function Script:OnStart(isFirstCreate)
    print("组件启动", isFirstCreate)
    self:AddTriggerEvent(TriggerEvent.GameStart, self.OnGameStart)
    self:DoPeriodicTask(function()
        print("tick")
    end, 3)
end
```

---

### OnToRunMode（切换到运行模式）

`OnToRunMode()`

- **触发时机**：世界从编辑模式切换到运行模式，且组件需要重新运行时。
- **参数**：无。
- **说明**：用于在正式运行阶段补做初始化，或恢复被编辑模式跳过的逻辑。
- **覆写示例**：

```lua
function Script:OnToRunMode()
    print("切换到运行模式")
    self:SetEnable(true)
end
```

---

### OnUpdate（每帧更新）

`OnUpdate(dt)`

- **触发时机**：组件启用且有效时，**每帧**调用。
- **参数**：`dt` — 距上一帧的秒数。
- **说明**：帧更新回调。组件**定义了 `OnUpdate` 才会被加入更新列表**，适合做连续运动、状态检测等逐帧逻辑。
- **覆写示例**：

```lua
function Script:OnUpdate(dt)
    self.elapsed = (self.elapsed or 0) + dt
    -- 逐帧检测玩家位置（如反作弊采样）
end
```

> 💡 做持续性检测（如防外挂轮询、移动计时）优先用 `OnUpdate`，比定时器更精确。

---

### OnTick（逻辑 Tick）

`OnTick(dt)`

- **触发时机**：组件启用且有效时，**每个逻辑 Tick** 调用。
- **参数**：`dt` — Tick 间隔（秒）。
- **说明**：固定逻辑帧回调。与 `OnUpdate` 类似，但由逻辑 Tick 驱动，适合按固定步长推进的逻辑。
- **覆写示例**：

```lua
function Script:OnTick(dt)
    self.tickCount = (self.tickCount or 0) + dt
end
```

---

### OnLoad（读取存档）

`OnLoad(data)`

- **触发时机**：对象加载存档、组件数据反序列化后。
- **参数**：`data` — `OnSave` 返回的表。
- **说明**：读取组件存档数据，用于恢复组件运行状态。
- **覆写示例**：

```lua
function Script:OnLoad(data)
    if data then
        self.hp = data.hp or 100
    end
end
```

---

### OnSave（写入存档）

`OnSave(isPB)`

- **触发时机**：对象保存存档时。
- **参数**：`isPB` — 是否使用 PB 序列化。
- **说明**：返回需要持久化的数据表。**未定义时该组件的数据不会被保存。**
- **覆写示例**：

```lua
function Script:OnSave(isPB)
    return { hp = self.hp }
end
```

---

### OnDestroy（组件销毁）

`OnDestroy(isRemoveCmp)`

- **触发时机**：组件被移除或所属对象销毁时。
- **参数**：`isRemoveCmp` — true 表示单独移除组件，false 表示所属对象整体销毁。
- **说明**：可在这里清理定时任务与外部引用。
- **覆写示例**：

```lua
function Script:OnDestroy(isRemoveCmp)
    self:ClearAllTask()
    print("组件销毁", isRemoveCmp)
end
```

---

### OnEnable（组件启用）

`OnEnable()`

- **触发时机**：调用 `SetEnable(true)` 启用组件时。
- **参数**：无。
- **说明**：组件从停用状态恢复时调用，用于重新注册监听、恢复定时任务或刷新界面状态。
- **覆写示例**：

```lua
function Script:OnEnable()
    print("组件启用")
end
```

---

### OnDisable（组件停用）

`OnDisable()`

- **触发时机**：调用 `SetEnable(false)` 停用组件时。
- **参数**：无。
- **说明**：组件被停用时调用；此时定时任务会被暂停，可在这里移除临时监听、隐藏界面或保存临时状态。
- **覆写示例**：

```lua
function Script:OnDisable()
    print("组件停用")
end
```

---

### OnSetEnableByPos（按位置启停）

`OnSetEnableByPos(x, y, z, flag)`

- **触发时机**：调用 `SetEnableByPos` 写入方块位置标记后。
- **参数**：`x, y, z` — 方块坐标；`flag` — 新的开关状态。
- **说明**：指定方块位置的组件功能开关变化时调用。
- **覆写示例**：

```lua
function Script:OnSetEnableByPos(x, y, z, flag)
    print("位置启停", x, y, z, flag)
end
```

---

### OnEditUpdate（编辑器每帧更新）

`OnEditUpdate(dt)`

- **触发时机**：编辑器模式下每帧（仅当组件定义了该函数）。
- **参数**：`dt` — 距上一帧的秒数。
- **说明**：编辑器内的逐帧回调，用于实时预览效果；**运行模式下不会调用**，运行逻辑应放在 `OnUpdate` 中。
- **覆写示例**：

```lua
function Script:OnEditUpdate(dt)
    -- 仅在编辑器内实时刷新预览
end
```

---

### OnSaveEdit（保存编辑器数据）

`OnSaveEdit()`

- **触发时机**：编辑器保存世界/对象时（仅当组件定义了该函数）。
- **参数**：无。
- **说明**：编辑器保存阶段的回调，用于把组件在编辑器中的临时数据写回；普通运行存档请用 `OnSave`。
- **覆写示例**：

```lua
function Script:OnSaveEdit()
    -- 保存编辑器中的临时配置
end
```

---

## 补充：其它对象类型专属回调

| 回调 | 所属对象 | 触发时机 |
| --- | --- | --- |
| `OnBlockTick(dt)` | 方块对象 BlockObject | 该方块被逻辑刻驱动时；未定义或返回 false 不影响引擎继续刻 |
| `OnFinish()` | 运动任务 MotionTask | 一次播放到时后的收尾 |
| `OnEvent(isStart)` | 运动任务 MotionTask | 事件驱动的启停入口 |
| `OnSaveEditData()` | 世界对象 WorldObject | 编辑器保存时遍历组件执行 OnSaveEdit |

> `OnSave` / `OnLoad` / `OnUpdate` / `OnDestroy` / `ToRunMode` 在 **GameObject 对象层**也有同名生命周期（引擎驱动对象及其组件），但组件脚本应实现**组件自己的** `Script:OnSave` 等，而不是去调用对象的这些方法。

---

## 速查：我该用哪个？

| 我想做的事 | 用这个 |
| --- | --- |
| 开局注册事件、初始化数据 | `OnStart` |
| 每帧检测/移动/动画 | `OnUpdate(dt)` |
| 固定步长逻辑 | `OnTick(dt)` |
| 切到运行模式再初始化 | `OnToRunMode` |
| 存档读写 | `OnSave` / `OnLoad` |
| 清理资源 | `OnDestroy` |
| 组件开关时做点事 | `OnEnable` / `OnDisable` |
| 编辑器内预览 | `OnEditUpdate` / `OnSaveEdit` |
