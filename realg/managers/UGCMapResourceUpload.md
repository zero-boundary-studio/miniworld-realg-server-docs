# UGCMapResourceUpload — 地图资源上传

> realG 类：`UGCClassList.UGCMapResourceUpload`；源码：`luascript/ugc/resource/UGCMapResourceUpload.lua`。
> 地图资源上传队列、V3 上传进度与资源列表更新。

> ⚠️ 上传会消耗云资源/账号额度；调试时避免重复入队。

## 获取/构造

该类实现了 `GetInst`，用单例获取：

```lua
local obj = UGCGetInst("UGCMapResourceUpload")
```

## 属性/字段

以下字段由源码中 `self.<字段> = ...` 赋值提取；类型按赋值表达式推断（`any` 表示无法从源码直接确定）。

| 字段 | 类型 | 说明 | 源码行 |
| --- | --- | --- | --- |
| `_uploadMapList` | `table` | 上传地图列表 | 173 |
| `_uploadRecord` | `table` | 上传记录 | 174 |
| `_updateMapV3ResList` | `table` | 更新地图V3资源列表 | 175 |
| `_msgHandler` | `any` | 消息处理器 | 176 |
| `_v3Uploading` | `boolean` | V3上传中 | 288 |
| `_v3UploadSuccNum` | `number` | V3上传成功数量 | 289 |
| `_v3UploadTotalNum` | `number` | V3上传总数数量 | 290 |
| `_v3UploadFinishNum` | `number` | V3上传完成数量 | 291 |
| `_v3UploadFinishCallBack` | `any` | V3上传完成回调 | 292 |
| `_v3UploadProgressCallBack` | `any` | V3上传进度回调 | 293 |
| `_v3UploadCalculateTotalCallBack` | `any` | V3上传计算总数回调 | 294 |
| `_v3SuccessLogicIdList` | `table` | V3成功逻辑ID列表 | 296 |
| `_v3UploadFailLogicIdList` | `table` | V3上传失败逻辑ID列表 | 297 |
| `_v3UploadingOwid` | `any` | V3上传中世界ID | 298 |

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`GetInst`](#getinst) | `—` | 获取该管理器单例（`UGCGetInst` 内部调用） |
| [`Init`](#init) | `—` | 初始化实例状态（构造/进入世界时调用） |
| [`CheckMapResoucePrepare`](#checkmapresouceprepare) | `owid` | 检查地图Resouce准备 |
| [`UploadAssetWithResourceList`](#uploadassetwithresourcelist) | `owid, callBack` | 上传资源带资源列表 |
| [`IsUploadedResouceList`](#isuploadedresoucelist) | `owid` | 判断是否已上传Resouce列表 |
| [`InitV3Upload`](#initv3upload) | `calculateTotalCallBack, finishCallBack, progressCallBack, owid` | 初始化V3上传 |
| [`UpdateResouceListV3`](#updateresoucelistv3) | `logicIdList, finishCallBack, calculateTotalCallBack, progressCallBack, owid, justModify` | 更新Resouce列表V3 |
| [`GetTotalUploadNum`](#gettotaluploadnum) | `—` | 获取总数上传数量 |
| [`AddResouceToUploadQueue`](#addresoucetouploadqueue) | `logicId, dependInfo` | 添加Resouce到上传队列 |
| [`WantUploadResouceV3`](#wantuploadresoucev3) | `—` | 需要上传ResouceV3 |
| [`ClearUploadResouceV3`](#clearuploadresoucev3) | `logicId, newVersion` | 清空上传ResouceV3 |
| [`UpdateResouceV3Finish`](#updateresoucev3finish) | `isSucc, owid, logicId, msg, newVersion` | 更新ResouceV3完成 |
| [`GetV3Uploading`](#getv3uploading) | `—` | 获取V3上传中 |
| [`StopV3Upload`](#stopv3upload) | `—` | 停止V3上传 |
| [`ReloadResouceData`](#reloadresoucedata) | `logicIdList` | 重载Resouce数据 |

## 方法详情

### `GetInst`

`UGCMapResourceUpload:GetInst()`

- **参数**：无
- **返回值**（源码返回表达式）：`instance`
- **说明**：获取该管理器单例（`UGCGetInst` 内部调用）。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceUpload.lua:164`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceUpload")
local ret = obj:GetInst()
```

### `Init`

`UGCMapResourceUpload:Init()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：初始化实例状态（构造/进入世界时调用）。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceUpload.lua:172`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceUpload")
obj:Init()
```

### `CheckMapResoucePrepare`

`UGCMapResourceUpload:CheckMapResoucePrepare(owid)`

- **参数**：
  - `owid`: `string` — 世界 ID
- **返回值**（源码返回表达式）：`mapResource`
- **说明**：检查地图Resouce准备。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceUpload.lua:179`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceUpload")
local ret = obj:CheckMapResoucePrepare("test")
```

### `UploadAssetWithResourceList`

`UGCMapResourceUpload:UploadAssetWithResourceList(owid, callBack)`

- **参数**：
  - `owid`: `string` — 世界 ID
  - `callBack`: `function` — 回调函数
- **返回值**（源码返回表达式）：`true`；`false`
- **说明**：上传资源带资源列表。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceUpload.lua:198`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceUpload")
local ret = obj:UploadAssetWithResourceList("test", function(...) end)
```

### `IsUploadedResouceList`

`UGCMapResourceUpload:IsUploadedResouceList(owid)`

- **参数**：
  - `owid`: `string` — 世界 ID
- **返回值**（源码返回表达式）：`self._uploadRecord[owid] ~= nil`
- **说明**：判断是否已上传Resouce列表。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceUpload.lua:283`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceUpload")
local ret = obj:IsUploadedResouceList("test")
```

### `InitV3Upload`

`UGCMapResourceUpload:InitV3Upload(calculateTotalCallBack, finishCallBack, progressCallBack, owid)`

- **参数**：
  - `calculateTotalCallBack`: `function` — 参数（按实际语义填写）
  - `finishCallBack`: `function` — 参数（按实际语义填写）
  - `progressCallBack`: `function` — 参数（按实际语义填写）
  - `owid`: `string` — 世界 ID
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：初始化V3上传。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceUpload.lua:287`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceUpload")
obj:InitV3Upload(function(...) end, function(...) end, function(...) end, "test")
```

### `UpdateResouceListV3`

`UGCMapResourceUpload:UpdateResouceListV3(logicIdList, finishCallBack, calculateTotalCallBack, progressCallBack, owid, justModify)`

- **参数**：
  - `logicIdList`: `any` — 参数（按实际语义填写）
  - `finishCallBack`: `function` — 参数（按实际语义填写）
  - `calculateTotalCallBack`: `function` — 参数（按实际语义填写）
  - `progressCallBack`: `function` — 参数（按实际语义填写）
  - `owid`: `string` — 世界 ID
  - `justModify`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`tostring(value)`；`a.sortIndex > b.sortIndex`
- **说明**：更新Resouce列表V3。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceUpload.lua:301`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceUpload")
local ret = obj:UpdateResouceListV3(0, function(...) end, function(...) end, function(...) end, "test", 0)
```

### `GetTotalUploadNum`

`UGCMapResourceUpload:GetTotalUploadNum()`

- **参数**：无
- **返回值**（源码返回表达式）：`totalNum`
- **说明**：获取总数上传数量。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceUpload.lua:448`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceUpload")
local ret = obj:GetTotalUploadNum()
```

### `AddResouceToUploadQueue`

`UGCMapResourceUpload:AddResouceToUploadQueue(logicId, dependInfo)`

- **参数**：
  - `logicId`: `number` — 参数（按实际语义填写）
  - `dependInfo`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：添加Resouce到上传队列。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceUpload.lua:458`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceUpload")
obj:AddResouceToUploadQueue(0, 0)
```

### `WantUploadResouceV3`

`UGCMapResourceUpload:WantUploadResouceV3()`

- **参数**：无
- **返回值**（源码返回表达式）：`tostring(value)`；`tostring(value)`
- **说明**：需要上传ResouceV3。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceUpload.lua:474`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceUpload")
local ret = obj:WantUploadResouceV3()
```

### `ClearUploadResouceV3`

`UGCMapResourceUpload:ClearUploadResouceV3(logicId, newVersion)`

- **参数**：
  - `logicId`: `number` — 参数（按实际语义填写）
  - `newVersion`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：清空上传ResouceV3。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceUpload.lua:515`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceUpload")
obj:ClearUploadResouceV3(0, 0)
```

### `UpdateResouceV3Finish`

`UGCMapResourceUpload:UpdateResouceV3Finish(isSucc, owid, logicId, msg, newVersion)`

- **参数**：
  - `isSucc`: `boolean` — 参数（按实际语义填写）
  - `owid`: `string` — 世界 ID
  - `logicId`: `number` — 参数（按实际语义填写）
  - `msg`: `string` — 消息
  - `newVersion`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：更新ResouceV3完成。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceUpload.lua:541`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceUpload")
obj:UpdateResouceV3Finish(false, "test", 0, "test", 0)
```

### `GetV3Uploading`

`UGCMapResourceUpload:GetV3Uploading()`

- **参数**：无
- **返回值**（源码返回表达式）：`self._v3Uploading`
- **说明**：获取V3上传中。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceUpload.lua:572`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceUpload")
local ret = obj:GetV3Uploading()
```

### `StopV3Upload`

`UGCMapResourceUpload:StopV3Upload()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：停止V3上传。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceUpload.lua:576`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceUpload")
obj:StopV3Upload()
```

### `ReloadResouceData`

`UGCMapResourceUpload:ReloadResouceData(logicIdList)`

- **参数**：
  - `logicIdList`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：重载Resouce数据。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceUpload.lua:580`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceUpload")
obj:ReloadResouceData(0)
```

