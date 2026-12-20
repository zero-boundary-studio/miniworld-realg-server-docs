# GameVM.Item — 道具

> realG 访问路径：`GameVM.Item`；源码：`luascript/ugc/logic/api/item.lua`。

道具名称/图标等查询与放置相关操作。

- 官方 UGC 模块：`ServiceEnv.Item` → [`ugc/modules/Item.md`](../../ugc/modules/Item.md)

## 调用方式

```lua
local Item = GameVM.Item
-- 之后用 Item:方法名(参数) 调用
```

- 方法名以 lowCamelCase 为主（个别历史方法为 PascalCase），与 UGC 上层的 PascalCase 命名不同。
- `GameVM` 在触发/逻辑 VM 初始化后可用；若为 `nil`，说明当前运行环境尚未初始化触发器 VM。
- 也可用 `require("luascript.ugc.logic.api.<file>").new()` 创建独立实例，但一般直接使用 `GameVM.<Module>` 单例。

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`GetAttr`](#getattr) | `itemid, attr` | 获取属性 |
| [`getDropItemNum`](#getdropitemnum) | `objid` | 获取掉落物数量 |
| [`getItemDesc`](#getitemdesc) | `itemid` | 获取道具描述 |
| [`getItemId`](#getitemid) | `objid` | 获取物品ID |
| [`getItemName`](#getitemname) | `itemid` | 获取道具名称 |
| [`playAct`](#playact) | `objid, animid, playmode` | 播放动画 |
| [`randomItemID`](#randomitemid) | `—` | 获取随机道具id |
| [`randomProjectileID`](#randomprojectileid) | `—` | 获取随机投掷物id |

## 方法详情

### `GetAttr`

`GameVM.Item:GetAttr(itemid, attr)`

- **参数**：
  - `itemid`: `number / string` — 道具ID
  - `attr`: `number` — 属性类型枚举(ItemAttr) ItemAttr；取值见[枚举参考 · `ItemAttr`](../../ugc/enums.md#cmpenv-itemattr)（共 13 项，如 `ItemAttr.Attack`）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取属性。*（来源：GameVMConfig 底层 SS 接口定义（`item.GetAttr`））*
- **实现**：源码中调用 `self.Mini.item.GetAttr`。
- **对应 UGC 接口**：`ServiceEnv.Item:GetAttr` —— 见 [`Item`](../../ugc/modules/Item.md#getattr)。

- **示例**：

```lua
GameVM.Item:GetAttr(0, 0)
```

### `getDropItemNum`

`GameVM.Item:getDropItemNum(objid)`

- **参数**：
  - `objid`: `number` — 掉落物或投掷物的对象ID
- **返回值**：`ErrorCode.OK, itemnum:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取掉落物数量。*（来源：GameVMConfig 底层 SS 接口定义（`actor.getDropItemNum`））*
- **实现**：源码中调用 `self.Mini.actor.getDropItemNum`。
- **对应 UGC 接口**：`ServiceEnv.Item:GetDropItemNum` —— 见 [`Item`](../../ugc/modules/Item.md#getdropitemnum)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, itemnum = GameVM.Item:getDropItemNum(hostUin)
print(ret, itemnum)
```

### `getItemDesc`

`GameVM.Item:getItemDesc(itemid)`

- **参数**：
  - `itemid`: `number / string` — 道具ID
- **返回值**：`ErrorCode.OK, name:string`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取道具描述。*（来源：GameVMConfig 底层 SS 接口定义（`item.getItemDesc`））*
- **实现**：源码中调用 `self.Mini.item.getItemDesc`。
- **对应 UGC 接口**：`ServiceEnv.Item:GetItemDesc` —— 见 [`Item`](../../ugc/modules/Item.md#getitemdesc)。

- **示例**：

```lua
local ret, name = GameVM.Item:getItemDesc(0)
print(ret, name)
```

### `getItemId`

`GameVM.Item:getItemId(objid)`

- **参数**：
  - `objid`: `number` — 掉落物或投掷物的对象ID
- **返回值**：`ErrorCode.OK, itemid:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取物品ID。*（来源：GameVMConfig 底层 SS 接口定义（`actor.getItemId`））*
- **实现**：源码中调用 `self.Mini.actor.getItemId`。
- **对应 UGC 接口**：`ServiceEnv.Item:GetItemId` —— 见 [`Item`](../../ugc/modules/Item.md#getitemid)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, itemid = GameVM.Item:getItemId(hostUin)
print(ret, itemid)
```

### `getItemName`

`GameVM.Item:getItemName(itemid)`

- **参数**：
  - `itemid`: `number / string` — 道具ID
- **返回值**：`ErrorCode.OK, name:string`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取道具名称。*（来源：GameVMConfig 底层 SS 接口定义（`item.getItemName`））*
- **实现**：源码中调用 `self.Mini.item.getItemName`。
- **对应 UGC 接口**：`ServiceEnv.Item:GetItemName` —— 见 [`Item`](../../ugc/modules/Item.md#getitemname)。

- **示例**：

```lua
local ret, name = GameVM.Item:getItemName(0)
print(ret, name)
```

### `playAct`

`GameVM.Item:playAct(objid, animid, playmode)`

- **参数**：
  - `objid`: `number` — 目标对象的对象ID
  - `animid`: `number` — 动作ID
  - `playmode`: `number` — 播放模式；取值见[枚举参考 · `AnimMode`](../../ugc/enums.md#cmpenv-animmode)（共 4 项，如 `AnimMode.Loop`）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：播放动画。*（来源：GameVMConfig 底层 SS 接口定义（`item.playAct`））*
- **实现**：源码中调用 `self.Mini.item.playAct`。
- **对应 UGC 接口**：`ServiceEnv.Item:PlayAct` —— 见 [`Item`](../../ugc/modules/Item.md#playact)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Item:playAct(hostUin, 0, 0)
```

### `randomItemID`

`GameVM.Item:randomItemID()`

- **参数**：无
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取随机道具id。*（来源：GameVMConfig 底层 SS 接口定义（`item.randomItemID`））*
- **实现**：源码中调用 `self.Mini.item.randomItemID`。
- **对应 UGC 接口**：`ServiceEnv.Item:RandomItemID` —— 见 [`Item`](../../ugc/modules/Item.md#randomitemid)。

- **示例**：

```lua
GameVM.Item:randomItemID()
```

### `randomProjectileID`

`GameVM.Item:randomProjectileID()`

- **参数**：无
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取随机投掷物id。*（来源：GameVMConfig 底层 SS 接口定义（`item.randomProjectileID`））*
- **实现**：源码中调用 `self.Mini.item.randomProjectileID`。
- **对应 UGC 接口**：`ServiceEnv.Item:RandomProjectileID` —— 见 [`Item`](../../ugc/modules/Item.md#randomprojectileid)。

- **示例**：

```lua
GameVM.Item:randomProjectileID()
```

