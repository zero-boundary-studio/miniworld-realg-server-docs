# GameVM.Debug — 调试

> realG 访问路径：`GameVM.Debug`；源码：`luascript/ugc/logic/api/debug.lua`。

触发器 VM 断点调试。

- 官方 UGC 模块：无直接对应页面（或需通过其他模块间接实现）。

## 调用方式

```lua
local Debug = GameVM.Debug
-- 之后用 Debug:方法名(参数) 调用
```

- 方法名以 lowCamelCase 为主（个别历史方法为 PascalCase），与 UGC 上层的 PascalCase 命名不同。
- `GameVM` 在触发/逻辑 VM 初始化后可用；若为 `nil`，说明当前运行环境尚未初始化触发器 VM。
- 也可用 `require("luascript.ugc.logic.api.<file>").new()` 创建独立实例，但一般直接使用 `GameVM.<Module>` 单例。

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`__Resume`](#__resume) | `co` | Resume |
| [`BreakInfo`](#breakinfo) | `info` | Break信息 |
| [`BreakPoint`](#breakpoint) | `logdata` | BreakPoint |
| [`commitLog`](#commitlog) | `logidx, logdata, errorFlag` | 触发器调试log提交 |

## 方法详情

### `__Resume`

`GameVM.Debug:__Resume(co)`

- **参数**：
  - `co`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：Resume。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.Debug:__Resume(0)
```

### `BreakInfo`

`GameVM.Debug:BreakInfo(info)`

- **参数**：
  - `info`: `table` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：Break信息。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.Debug:BreakInfo({})
```

### `BreakPoint`

`GameVM.Debug:BreakPoint(logdata)`

- **参数**：
  - `logdata`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：BreakPoint。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
GameVM.Debug:BreakPoint(0)
```

### `commitLog`

`GameVM.Debug:commitLog(logidx, logdata, errorFlag)`

- **参数**：
  - `logidx`: `number` — 参数（按实际语义填写）
  - `logdata`: `table` — 参数（按实际语义填写）
  - `errorFlag`: `boolean` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：触发器调试log提交。*（来源：GameVMConfig 底层 SS 接口定义（`debug.commitLog`））*
- **实现**：源码中调用 `self.Mini.debug.commitLog`。

- **示例**：

```lua
GameVM.Debug:commitLog(0, 0, 0)
```

