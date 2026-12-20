# UGCResourceFolder — 资源文件夹

> realG 类：`UGCClassList.UGCResourceFolder`；源码：`luascript/ugc/resource/UGCResourceFolder.lua`。
> 资源文件夹的名称列表：增删改查文件夹名。

> ⚠️ 通常作为 UGCMapResource 的文件夹数据使用；也可通过 UGCClassList.UGCResourceFolder.instance(...) 构造。

## 获取/构造

该类没有单例 `GetInst`，用类工厂构造：

```lua
local obj = UGCClassList.UGCResourceFolder.instance(resType, nameList)
```

> 以上构造参数仅为签名形式；实际使用时应由组件/管理器传入有效配置、对象和回调。

## 属性/字段

以下字段由源码中 `self.<字段> = ...` 赋值提取；类型按赋值表达式推断（`any` 表示无法从源码直接确定）。

| 字段 | 类型 | 说明 | 源码行 |
| --- | --- | --- | --- |
| `SerializeMembers` | `table` | 序列化成员 | 6 |
| `resType` | `any` | 资源类型 | 9 |
| `nameList` | `any` | 名称列表 | 10 |

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`Init`](#init) | `resType, nameList` | 初始化实例状态（构造/进入世界时调用） |
| [`InitFromTable`](#initfromtable) | `json` | 从表数据恢复文件夹名称列表 |
| [`Update`](#update) | `folderNameList` | 更新文件夹名称列表 |
| [`GetFolderList`](#getfolderlist) | `—` | 获取文件夹名称列表 |
| [`AddNewFolder`](#addnewfolder) | `name` | 新增文件夹名 |
| [`RemoveFolderByIndex`](#removefolderbyindex) | `idx` | 按下标移除文件夹（内部索引从 1 开始，接口参数从 0 开始） |
| [`ModifyFolderName`](#modifyfoldername) | `idx, newName` | 按下标修改文件夹名 |
| [`GetNameByIdx`](#getnamebyidx) | `idx` | 按下标获取文件夹名 |

## 方法详情

### `Init`

`UGCResourceFolder:Init(resType, nameList)`

- **参数**：
  - `resType`: `any` — 资源类型
  - `nameList`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：初始化实例状态（构造/进入世界时调用）。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceFolder.lua:5`

- **示例**：

```lua
local obj = UGCClassList.UGCResourceFolder.instance(resType, nameList)
obj:Init(0, 0)
```

### `InitFromTable`

`UGCResourceFolder:InitFromTable(json)`

- **参数**：
  - `json`: `string` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：从表数据恢复文件夹名称列表。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceFolder.lua:13`

- **示例**：

```lua
local obj = UGCClassList.UGCResourceFolder.instance(resType, nameList)
obj:InitFromTable("test")
```

### `Update`

`UGCResourceFolder:Update(folderNameList)`

- **参数**：
  - `folderNameList`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：更新文件夹名称列表。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceFolder.lua:23`

- **示例**：

```lua
local obj = UGCClassList.UGCResourceFolder.instance(resType, nameList)
obj:Update(0)
```

### `GetFolderList`

`UGCResourceFolder:GetFolderList()`

- **参数**：无
- **返回值**（源码返回表达式）：`self.nameList or {}`
- **说明**：获取文件夹名称列表。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceFolder.lua:27`

- **示例**：

```lua
local obj = UGCClassList.UGCResourceFolder.instance(resType, nameList)
local ret = obj:GetFolderList()
```

### `AddNewFolder`

`UGCResourceFolder:AddNewFolder(name)`

- **参数**：
  - `name`: `string` — 名称
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：新增文件夹名。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceFolder.lua:31`

- **示例**：

```lua
local obj = UGCClassList.UGCResourceFolder.instance(resType, nameList)
obj:AddNewFolder("test")
```

### `RemoveFolderByIndex`

`UGCResourceFolder:RemoveFolderByIndex(idx)`

- **参数**：
  - `idx`: `number` — 下标
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：按下标移除文件夹（内部索引从 1 开始，接口参数从 0 开始）。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceFolder.lua:35`

- **示例**：

```lua
local obj = UGCClassList.UGCResourceFolder.instance(resType, nameList)
obj:RemoveFolderByIndex(0)
```

### `ModifyFolderName`

`UGCResourceFolder:ModifyFolderName(idx, newName)`

- **参数**：
  - `idx`: `number` — 下标
  - `newName`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：按下标修改文件夹名。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceFolder.lua:39`

- **示例**：

```lua
local obj = UGCClassList.UGCResourceFolder.instance(resType, nameList)
obj:ModifyFolderName(0, 0)
```

### `GetNameByIdx`

`UGCResourceFolder:GetNameByIdx(idx)`

- **参数**：
  - `idx`: `number` — 下标
- **返回值**（源码返回表达式）：`self.nameList[idx + 1] or ""`
- **说明**：按下标获取文件夹名。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceFolder.lua:43`

- **示例**：

```lua
local obj = UGCClassList.UGCResourceFolder.instance(resType, nameList)
local ret = obj:GetNameByIdx(0)
```

