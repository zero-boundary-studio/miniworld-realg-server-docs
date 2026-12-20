# GameVM.Spawnport — 出生点/传送点

> realG 访问路径：`GameVM.Spawnport`；源码：`luascript/ugc/logic/api/spawnport.lua`。

出生点、传送点的设置与查询。

- 官方 UGC 模块：无直接对应页面（或需通过其他模块间接实现）。

## 调用方式

```lua
local Spawnport = GameVM.Spawnport
-- 之后用 Spawnport:方法名(参数) 调用
```

- 方法名以 lowCamelCase 为主（个别历史方法为 PascalCase），与 UGC 上层的 PascalCase 命名不同。
- `GameVM` 在触发/逻辑 VM 初始化后可用；若为 `nil`，说明当前运行环境尚未初始化触发器 VM。
- 也可用 `require("luascript.ugc.logic.api.<file>").new()` 创建独立实例，但一般直接使用 `GameVM.<Module>` 单例。

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`getChunkValidSpawnPos`](#getchunkvalidspawnpos) | `x, y, z` | 获取区块可以作为出生点的位置，传入区块内任一方块位置 |
| [`getSpawnPoint`](#getspawnpoint) | `—` | 获取出生点位置 |
| [`setSpawnPoint`](#setspawnpoint) | `x, y, z` | 设置出生点位置 |

## 方法详情

### `getChunkValidSpawnPos`

`GameVM.Spawnport:getChunkValidSpawnPos(x, y, z)`

- **参数**：
  - `x`: `number` — X 坐标
  - `y`: `number` — Y 坐标
  - `z`: `number` — Z 坐标
- **返回值**：`ErrorCode.OK, x:number, y:number, z:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取区块可以作为出生点的位置，传入区块内任一方块位置。*（来源：GameVMConfig 底层 SS 接口定义（`spawnport.getChunkValidSpawnPos`））*
- **实现**：源码中调用 `self.Mini.spawnport.getChunkValidSpawnPos`。

- **示例**：

```lua
local ret, x, y, z = GameVM.Spawnport:getChunkValidSpawnPos(0, 64, 0)
print(ret, x, y, z)
```

### `getSpawnPoint`

`GameVM.Spawnport:getSpawnPoint()`

- **参数**：无
- **返回值**：`ErrorCode.OK, x:number, y:number, z:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取出生点位置。*（来源：GameVMConfig 底层 SS 接口定义（`spawnport.getSpawnPoint`））*
- **实现**：源码中调用 `self.Mini.spawnport.getSpawnPoint`。
- **对应 UGC 接口**：`ServiceEnv.World:GetSpawnPoint` —— 见 [`World`](../../ugc/modules/World.md#getspawnpoint)。

- **示例**：

```lua
local ret, x, y, z = GameVM.Spawnport:getSpawnPoint()
print(ret, x, y, z)
```

### `setSpawnPoint`

`GameVM.Spawnport:setSpawnPoint(x, y, z)`

- **参数**：
  - `x`: `number` — X 坐标
  - `y`: `number` — Y 坐标
  - `z`: `number` — Z 坐标
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置出生点位置。*（来源：GameVMConfig 底层 SS 接口定义（`spawnport.setSpawnPoint`））*
- **实现**：源码中调用 `self.Mini.spawnport.setSpawnPoint`。
- **对应 UGC 接口**：`ServiceEnv.World:SetSpawnPoint` —— 见 [`World`](../../ugc/modules/World.md#setspawnpoint)。

- **示例**：

```lua
GameVM.Spawnport:setSpawnPoint(0, 64, 0)
```

