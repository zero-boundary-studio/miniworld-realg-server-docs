# GameVM.GameEventQue — 游戏事件队列

> realG 访问路径：`GameVM.GameEventQue`；源码：`luascript/ugc/logic/api/gameeventque.lua`。

向游戏事件队列发送/处理事件。

- 官方 UGC 模块：无直接对应页面（或需通过其他模块间接实现）。

## 调用方式

```lua
local GameEventQue = GameVM.GameEventQue
-- 之后用 GameEventQue:方法名(参数) 调用
```

- 方法名以 lowCamelCase 为主（个别历史方法为 PascalCase），与 UGC 上层的 PascalCase 命名不同。
- `GameVM` 在触发/逻辑 VM 初始化后可用；若为 `nil`，说明当前运行环境尚未初始化触发器 VM。
- 也可用 `require("luascript.ugc.logic.api.<file>").new()` 创建独立实例，但一般直接使用 `GameVM.<Module>` 单例。

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`postCurPlayerNum`](#postcurplayernum) | `alivenum, total` | 同步当前玩家人数 |
| [`postGasTimer`](#postgastimer) | `stage, curtime, starttime, endtime` | 同步毒气时间 |

## 方法详情

### `postCurPlayerNum`

`GameVM.GameEventQue:postCurPlayerNum(alivenum, total)`

- **参数**：
  - `alivenum`: `number` — 参数（按实际语义填写）
  - `total`: `number` — 参数（按实际语义填写）
- **返回值**：`nil`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：同步当前玩家人数。*（来源：GameVMConfig 底层 SS 接口定义（`gameeventque.postCurPlayerNum`））*
- **实现**：源码中调用 `self.Mini.gameeventque.postCurPlayerNum`。

- **示例**：

```lua
GameVM.GameEventQue:postCurPlayerNum(0, 0)
```

### `postGasTimer`

`GameVM.GameEventQue:postGasTimer(stage, curtime, starttime, endtime)`

- **参数**：
  - `stage`: `number` — 参数（按实际语义填写）
  - `curtime`: `number` — 参数（按实际语义填写）
  - `starttime`: `number` — 参数（按实际语义填写）
  - `endtime`: `number` — 参数（按实际语义填写）
- **返回值**：`nil`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：同步毒气时间。*（来源：GameVMConfig 底层 SS 接口定义（`gameeventque.postGasTimer`））*
- **实现**：源码中调用 `self.Mini.gameeventque.postGasTimer`。

- **示例**：

```lua
GameVM.GameEventQue:postGasTimer(0, 0, 0, 0)
```

