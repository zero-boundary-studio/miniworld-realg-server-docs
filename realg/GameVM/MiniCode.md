# GameVM.MiniCode — 迷你代码

> realG 访问路径：`GameVM.MiniCode`；源码：`luascript/ugc/logic/api/minicode.lua`。

MiniCode 运行时相关操作。

- 官方 UGC 模块：无直接对应页面（或需通过其他模块间接实现）。

## 调用方式

```lua
local MiniCode = GameVM.MiniCode
-- 之后用 MiniCode:方法名(参数) 调用
```

- 方法名以 lowCamelCase 为主（个别历史方法为 PascalCase），与 UGC 上层的 PascalCase 命名不同。
- `GameVM` 在触发/逻辑 VM 初始化后可用；若为 `nil`，说明当前运行环境尚未初始化触发器 VM。
- 也可用 `require("luascript.ugc.logic.api.<file>").new()` 创建独立实例，但一般直接使用 `GameVM.<Module>` 单例。

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`getAreaBlockNumInfo`](#getareablocknuminfo) | `areaid, nBlockIdForNum` | 取区域内方块数量以及类型数组信息 |
| [`getSimilarityUgcVC`](#getsimilarityugcvc) | `areaid, pos3, AreaSimilarityEnum` | 区域相似度检测 |

## 方法详情

### `getAreaBlockNumInfo`

`GameVM.MiniCode:getAreaBlockNumInfo(areaid, nBlockIdForNum)`

- **参数**：
  - `areaid`: `number` — 区域 ID
  - `nBlockIdForNum`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`self.Mini.minicode.getAreaBlockNumInfo(areaid, nBlockIdForNum)`
- **说明**：取区域内方块数量以及类型数组信息。*（来源：GameVMConfig 底层 SS 接口定义（`minicode.getAreaBlockNumInfo`））*
- **实现**：源码中调用 `self.Mini.minicode.getAreaBlockNumInfo`。

- **示例**：

```lua
GameVM.MiniCode:getAreaBlockNumInfo(0, 0)
```

### `getSimilarityUgcVC`

`GameVM.MiniCode:getSimilarityUgcVC(areaid, pos3, AreaSimilarityEnum)`

- **参数**：
  - `areaid`: `number` — 区域 ID
  - `pos3`: `any` — 参数（按实际语义填写）
  - `AreaSimilarityEnum`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`self.Mini.minicode.getSimilarityUgcVC(areaid, pos3, AreaSimilarityEnum)`
- **说明**：区域相似度检测。*（来源：GameVMConfig 底层 SS 接口定义（`minicode.getSimilarityUgcVC`））*
- **实现**：源码中调用 `self.Mini.minicode.getSimilarityUgcVC`。

- **示例**：

```lua
GameVM.MiniCode:getSimilarityUgcVC(0, 0, 0)
```

