# UGCResourceServer — 云资源服务器（V1/V2）

> realG 类：`UGCClassList.UGCResourceServer`；源码：`luascript/ugc/resource/UGCResourceServer.lua`。
> 云资源下载/上传队列、资源列表查询、资源商店、授权（Auth V1/V2）与资源黑名单。

> ⚠️ 涉及网络/账号资源；上传下载会消耗云资源或受账号限制，调用前确认当前地图状态与权限。

## 获取/构造

该类实现了 `GetInst`，用单例获取：

```lua
local obj = UGCGetInst("UGCResourceServer")
```

## 属性/字段

以下字段由源码中 `self.<字段> = ...` 赋值提取；类型按赋值表达式推断（`any` 表示无法从源码直接确定）。

| 字段 | 类型 | 说明 | 源码行 |
| --- | --- | --- | --- |
| `_uploadErrorTab` | `table` | 上传错误表 | 21 |
| `_downCount` | `number` | 下载数量 | 22 |
| `_batchDownloadMax` | `number` | 批下载最大 | 23 |
| `_downloadTaskTab` | `table` | 下载任务表 | 24 |
| `_downloadErrorTab` | `table` | 下载错误表 | 25 |
| `_downloadQueue` | `table` | 下载队列 | 26 |
| `_uploadCount` | `number` | 上传数量 | 27 |
| `_batchUploadMax` | `number` | 批上传最大 | 28 |
| `_uploadQueue` | `table` | 上传队列 | 29 |
| `_uploadTaskTab` | `table` | 上传任务表 | 30 |
| `_tResBlackList` | `any` | 时间资源黑名单列表 | 31 |
| `_cloudUrl` | `any` | 云端URL | 32 |
| `_server` | `any` | 服务器 | 33 |

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`GetInst`](#getinst) | `—` | 获取该管理器单例（`UGCGetInst` 内部调用） |
| [`Init`](#init) | `—` | 初始化实例状态（构造/进入世界时调用） |
| [`SetMaxDown`](#setmaxdown) | `val` | 设置最大下载 |
| [`AddAuthV2`](#addauthv2) | `url` | 添加授权V2 |
| [`RequestResourceShopV3`](#requestresourceshopv3) | `act, params, callBack` | 请求资源商店V3 |
| [`SearchResNameGlobal`](#searchresnameglobal) | `name, page, pageSize, callBack` | 搜索资源名称全局 |
| [`GetGoodsByResId`](#getgoodsbyresid) | `resourceId, ver, callBack` | 获取商品按资源ID |
| [`DownAssetByLogicid`](#downassetbylogicid) | `logicId, callBack` | 下载资源按逻辑ID |
| [`DownloadAssets`](#downloadassets) | `logicIdList, callBack` | 下载资源 |
| [`DownAssetByResourceInfo`](#downassetbyresourceinfo) | `logicId, downloadCallBack` | 下载资源按资源信息 |
| [`CreateAssetDownloadTask`](#createassetdownloadtask) | `info, downloadCallBack` | 创建资源下载任务 |
| [`StopDownload`](#stopdownload) | `owid` | 停止下载 |
| [`AddDownloadQueue`](#adddownloadqueue) | `task` | 添加下载队列 |
| [`TryStartDownload`](#trystartdownload) | `—` | 尝试开始下载 |
| [`BeginDownloadTask`](#begindownloadtask) | `task` | 开始下载任务 |
| [`DownloadResouceFile`](#downloadresoucefile) | `task` | 下载Resouce文件 |
| [`DownloadFinish`](#downloadfinish) | `task` | 下载完成 |
| [`UploadResources`](#uploadresources) | `logicIdList, owid, uploadCallBack` | 上传资源 |
| [`UploadResource`](#uploadresource) | `logicId, owid, uploadCallBack` | 上传资源 |
| [`CreateUploadTask`](#createuploadtask) | `filePath, logicId, owid, uploadCallBack, mapResource` | 创建上传任务 |
| [`AddUploadQueue`](#adduploadqueue) | `task` | 添加上传队列 |
| [`TryStartUpload`](#trystartupload) | `—` | 尝试开始上传 |
| [`BeginUploadTask`](#beginuploadtask) | `task` | 开始上传任务 |
| [`UploadResourceFile`](#uploadresourcefile) | `task` | 上传资源文件 |
| [`UploadFileToCloudFinsh`](#uploadfiletocloudfinsh) | `succ, filePath, strCloudId` | 上传文件到云端完成 |
| [`AddResToServer`](#addrestoserver) | `task` | 添加资源到服务器 |
| [`UpdateServerResource`](#updateserverresource) | `task` | 更新服务器资源 |
| [`UploadFinsh`](#uploadfinsh) | `task` | 上传完成 |
| [`CancelUploadMap`](#canceluploadmap) | `owid` | 取消上传地图 |
| [`GetServerResListByUin`](#getserverreslistbyuin) | `op_uin, pass, endCall` | 获取服务器资源列表按Uin |
| [`GetServerInfoByResInfos`](#getserverinfobyresinfos) | `infos, justPass, callBack` | 获取服务器信息按资源信息 |
| [`GetServerInfoByIdVersion`](#getserverinfobyidversion) | `IdVersionTab, justPass, callBack` | 获取服务器信息按ID版本 |
| [`GetCustomModelByIds`](#getcustommodelbyids) | `resTable, callBack` | 获取自定义模型按ID列表 |
| [`NewServerResouceStateToOld`](#newserverresoucestatetoold) | `state` | 新服务器Resouce状态到旧 |
| [`ConverToResourceServerType1`](#convertoresourceservertype1) | `assetType` | 转换到资源服务器类型1 |
| [`ConverToResourceServerType2`](#convertoresourceservertype2) | `assetType` | 转换到资源服务器类型2 |
| [`ConverToResourceServerType3`](#convertoresourceservertype3) | `assetType` | 转换到资源服务器类型3 |
| [`AddAuthV3`](#addauthv3) | `url` | 添加授权V3 |
| [`GetResourceListByIdsV3`](#getresourcelistbyidsv3) | `idsList, callBack, userData` | 获取资源列表按ID列表V3 |
| [`_GetResourceListByIdsV3Batch`](#_getresourcelistbyidsv3batch) | `id_ver_list, retTable, callBack` | 获取资源列表按ID列表V3批 |
| [`GetResourceListByIdsExV3`](#getresourcelistbyidsexv3) | `callIndex, opUin, postData, callBack` | 获取资源列表按ID列表扩展V3 |
| [`GetResBlackListV3`](#getresblacklistv3) | `callBack` | 获取资源黑名单列表V3 |
| [`AddAuthV1`](#addauthv1) | `url` | 添加授权V1 |
| [`GetResourceListByIdsV1`](#getresourcelistbyidsv1) | `idsList, callBack` | 获取资源列表按ID列表V1 |
| [`urlDecode`](#urldecode) | `s` | URL解码 |
| [`CloudResTypeToAssetType`](#cloudrestypetoassettype) | `rType, resType` | 云端资源类型到资源类型 |

## 方法详情

### `GetInst`

`UGCResourceServer:GetInst()`

- **参数**：无
- **返回值**（源码返回表达式）：`instance`
- **说明**：获取该管理器单例（`UGCGetInst` 内部调用）。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:12`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
local ret = obj:GetInst()
```

### `Init`

`UGCResourceServer:Init()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：初始化实例状态（构造/进入世界时调用）。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:20`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
obj:Init()
```

### `SetMaxDown`

`UGCResourceServer:SetMaxDown(val)`

- **参数**：
  - `val`: `number` — 值
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：设置最大下载。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:36`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
obj:SetMaxDown(0)
```

### `AddAuthV2`

`UGCResourceServer:AddAuthV2(url)`

- **参数**：
  - `url`: `string` — URL
- **返回值**（源码返回表达式）：`url`
- **说明**：添加授权V2。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:40`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
local ret = obj:AddAuthV2("test")
```

### `RequestResourceShopV3`

`UGCResourceServer:RequestResourceShopV3(act, params, callBack)`

- **参数**：
  - `act`: `any` — 参数（按实际语义填写）
  - `params`: `table` — 参数表
  - `callBack`: `function` — 回调函数
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：请求资源商店V3。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:57`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
obj:RequestResourceShopV3(0, {}, function(...) end)
```

### `SearchResNameGlobal`

`UGCResourceServer:SearchResNameGlobal(name, page, pageSize, callBack)`

- **参数**：
  - `name`: `string` — 名称
  - `page`: `any` — 参数（按实际语义填写）
  - `pageSize`: `any` — 参数（按实际语义填写）
  - `callBack`: `function` — 回调函数
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：搜索资源名称全局。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:81`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
obj:SearchResNameGlobal("test", 0, 0, function(...) end)
```

### `GetGoodsByResId`

`UGCResourceServer:GetGoodsByResId(resourceId, ver, callBack)`

- **参数**：
  - `resourceId`: `number` — 参数（按实际语义填写）
  - `ver`: `number` — 版本
  - `callBack`: `function` — 回调函数
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：获取商品按资源ID。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:98`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
obj:GetGoodsByResId(0, 0, function(...) end)
```

### `DownAssetByLogicid`

`UGCResourceServer:DownAssetByLogicid(logicId, callBack)`

- **参数**：
  - `logicId`: `number` — 参数（按实际语义填写）
  - `callBack`: `function` — 回调函数
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：下载资源按逻辑ID。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:119`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
obj:DownAssetByLogicid(0, function(...) end)
```

### `DownloadAssets`

`UGCResourceServer:DownloadAssets(logicIdList, callBack)`

- **参数**：
  - `logicIdList`: `any` — 参数（按实际语义填写）
  - `callBack`: `function` — 回调函数
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：下载资源。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:144`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
obj:DownloadAssets(0, function(...) end)
```

### `DownAssetByResourceInfo`

`UGCResourceServer:DownAssetByResourceInfo(logicId, downloadCallBack)`

- **参数**：
  - `logicId`: `number` — 参数（按实际语义填写）
  - `downloadCallBack`: `function` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：下载资源按资源信息。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:174`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
obj:DownAssetByResourceInfo(0, function(...) end)
```

### `CreateAssetDownloadTask`

`UGCResourceServer:CreateAssetDownloadTask(info, downloadCallBack)`

- **参数**：
  - `info`: `table` — 信息表
  - `downloadCallBack`: `function` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`tmpInfo`；`task`
- **说明**：创建资源下载任务。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:221`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
local ret = obj:CreateAssetDownloadTask({}, function(...) end)
```

### `StopDownload`

`UGCResourceServer:StopDownload(owid)`

- **参数**：
  - `owid`: `string` — 世界 ID
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：停止下载。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:262`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
obj:StopDownload("test")
```

### `AddDownloadQueue`

`UGCResourceServer:AddDownloadQueue(task)`

- **参数**：
  - `task`: `table` — 任务
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：添加下载队列。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:273`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
obj:AddDownloadQueue({})
```

### `TryStartDownload`

`UGCResourceServer:TryStartDownload()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：尝试开始下载。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:280`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
obj:TryStartDownload()
```

### `BeginDownloadTask`

`UGCResourceServer:BeginDownloadTask(task)`

- **参数**：
  - `task`: `table` — 任务
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：开始下载任务。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:302`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
obj:BeginDownloadTask({})
```

### `DownloadResouceFile`

`UGCResourceServer:DownloadResouceFile(task)`

- **参数**：
  - `task`: `table` — 任务
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：下载Resouce文件。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:326`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
obj:DownloadResouceFile({})
```

### `DownloadFinish`

`UGCResourceServer:DownloadFinish(task)`

- **参数**：
  - `task`: `table` — 任务
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：下载完成。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:359`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
obj:DownloadFinish({})
```

### `UploadResources`

`UGCResourceServer:UploadResources(logicIdList, owid, uploadCallBack)`

- **参数**：
  - `logicIdList`: `any` — 参数（按实际语义填写）
  - `owid`: `string` — 世界 ID
  - `uploadCallBack`: `function` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：上传资源。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:413`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
obj:UploadResources(0, "test", function(...) end)
```

### `UploadResource`

`UGCResourceServer:UploadResource(logicId, owid, uploadCallBack)`

- **参数**：
  - `logicId`: `number` — 参数（按实际语义填写）
  - `owid`: `string` — 世界 ID
  - `uploadCallBack`: `function` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：上传资源。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:421`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
obj:UploadResource(0, "test", function(...) end)
```

### `CreateUploadTask`

`UGCResourceServer:CreateUploadTask(filePath, logicId, owid, uploadCallBack, mapResource)`

- **参数**：
  - `filePath`: `any` — 参数（按实际语义填写）
  - `logicId`: `number` — 参数（按实际语义填写）
  - `owid`: `string` — 世界 ID
  - `uploadCallBack`: `function` — 参数（按实际语义填写）
  - `mapResource`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`tmpInfo`；`task`
- **说明**：创建上传任务。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:462`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
local ret = obj:CreateUploadTask(0, 0, "test", function(...) end, 0)
```

### `AddUploadQueue`

`UGCResourceServer:AddUploadQueue(task)`

- **参数**：
  - `task`: `table` — 任务
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：添加上传队列。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:493`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
obj:AddUploadQueue({})
```

### `TryStartUpload`

`UGCResourceServer:TryStartUpload()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：尝试开始上传。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:502`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
obj:TryStartUpload()
```

### `BeginUploadTask`

`UGCResourceServer:BeginUploadTask(task)`

- **参数**：
  - `task`: `table` — 任务
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：开始上传任务。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:524`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
obj:BeginUploadTask({})
```

### `UploadResourceFile`

`UGCResourceServer:UploadResourceFile(task)`

- **参数**：
  - `task`: `table` — 任务
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：上传资源文件。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:541`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
obj:UploadResourceFile({})
```

### `UploadFileToCloudFinsh`

`UGCResourceServer:UploadFileToCloudFinsh(succ, filePath, strCloudId)`

- **参数**：
  - `succ`: `any` — 参数（按实际语义填写）
  - `filePath`: `any` — 参数（按实际语义填写）
  - `strCloudId`: `number` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：上传文件到云端完成。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:553`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
obj:UploadFileToCloudFinsh(0, 0, 0)
```

### `AddResToServer`

`UGCResourceServer:AddResToServer(task)`

- **参数**：
  - `task`: `table` — 任务
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：添加资源到服务器。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:601`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
obj:AddResToServer({})
```

### `UpdateServerResource`

`UGCResourceServer:UpdateServerResource(task)`

- **参数**：
  - `task`: `table` — 任务
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：更新服务器资源。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:656`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
obj:UpdateServerResource({})
```

### `UploadFinsh`

`UGCResourceServer:UploadFinsh(task)`

- **参数**：
  - `task`: `table` — 任务
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：上传完成。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:701`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
obj:UploadFinsh({})
```

### `CancelUploadMap`

`UGCResourceServer:CancelUploadMap(owid)`

- **参数**：
  - `owid`: `string` — 世界 ID
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：取消上传地图。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:746`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
obj:CancelUploadMap("test")
```

### `GetServerResListByUin`

`UGCResourceServer:GetServerResListByUin(op_uin, pass, endCall)`

- **参数**：
  - `op_uin`: `number` — 参数（按实际语义填写）
  - `pass`: `any` — 参数（按实际语义填写）
  - `endCall`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：获取服务器资源列表按Uin。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:759`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
obj:GetServerResListByUin(0, 0, 0)
```

### `GetServerInfoByResInfos`

`UGCResourceServer:GetServerInfoByResInfos(infos, justPass, callBack)`

- **参数**：
  - `infos`: `any` — 参数（按实际语义填写）
  - `justPass`: `any` — 参数（按实际语义填写）
  - `callBack`: `function` — 回调函数
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：获取服务器信息按资源信息。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:815`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
obj:GetServerInfoByResInfos(0, 0, function(...) end)
```

### `GetServerInfoByIdVersion`

`UGCResourceServer:GetServerInfoByIdVersion(IdVersionTab, justPass, callBack)`

- **参数**：
  - `IdVersionTab`: `any` — 参数（按实际语义填写）
  - `justPass`: `any` — 参数（按实际语义填写）
  - `callBack`: `function` — 回调函数
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：获取服务器信息按ID版本。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:900`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
obj:GetServerInfoByIdVersion(0, 0, function(...) end)
```

### `GetCustomModelByIds`

`UGCResourceServer:GetCustomModelByIds(resTable, callBack)`

- **参数**：
  - `resTable`: `any` — 参数（按实际语义填写）
  - `callBack`: `function` — 回调函数
- **返回值**（源码返回表达式）：`a.uin < b.uin`
- **说明**：获取自定义模型按ID列表。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:945`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
local ret = obj:GetCustomModelByIds(0, function(...) end)
```

### `NewServerResouceStateToOld`

`UGCResourceServer:NewServerResouceStateToOld(state)`

- **参数**：
  - `state`: `number` — 状态
- **返回值**（源码返回表达式）：`0`；`91`；`93`
- **说明**：新服务器Resouce状态到旧。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:1014`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
local ret = obj:NewServerResouceStateToOld(0)
```

### `ConverToResourceServerType1`

`UGCResourceServer:ConverToResourceServerType1(assetType)`

- **参数**：
  - `assetType`: `any` — 资源类型
- **返回值**（源码返回表达式）：`cfg[assetType] or 1`
- **说明**：转换到资源服务器类型1。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:1026`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
local ret = obj:ConverToResourceServerType1(0)
```

### `ConverToResourceServerType2`

`UGCResourceServer:ConverToResourceServerType2(assetType)`

- **参数**：
  - `assetType`: `any` — 资源类型
- **返回值**（源码返回表达式）：`cfg[assetType] or 1`
- **说明**：转换到资源服务器类型2。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:1040`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
local ret = obj:ConverToResourceServerType2(0)
```

### `ConverToResourceServerType3`

`UGCResourceServer:ConverToResourceServerType3(assetType)`

- **参数**：
  - `assetType`: `any` — 资源类型
- **返回值**（源码返回表达式）：`assetType`
- **说明**：转换到资源服务器类型3。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:1054`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
local ret = obj:ConverToResourceServerType3(0)
```

### `AddAuthV3`

`UGCResourceServer:AddAuthV3(url)`

- **参数**：
  - `url`: `string` — URL
- **返回值**（源码返回表达式）：`url`
- **说明**：添加授权V3。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:1058`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
local ret = obj:AddAuthV3("test")
```

### `GetResourceListByIdsV3`

`UGCResourceServer:GetResourceListByIdsV3(idsList, callBack, userData)`

- **参数**：
  - `idsList`: `any` — 参数（按实际语义填写）
  - `callBack`: `function` — 回调函数
  - `userData`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：获取资源列表按ID列表V3。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:1077`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
obj:GetResourceListByIdsV3(0, function(...) end, 0)
```

### `_GetResourceListByIdsV3Batch`

`UGCResourceServer:_GetResourceListByIdsV3Batch(id_ver_list, retTable, callBack)`

- **参数**：
  - `id_ver_list`: `any` — 参数（按实际语义填写）
  - `retTable`: `any` — 参数（按实际语义填写）
  - `callBack`: `function` — 回调函数
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：获取资源列表按ID列表V3批。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:1135`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
obj:_GetResourceListByIdsV3Batch(0, 0, function(...) end)
```

### `GetResourceListByIdsExV3`

`UGCResourceServer:GetResourceListByIdsExV3(callIndex, opUin, postData, callBack)`

- **参数**：
  - `callIndex`: `any` — 参数（按实际语义填写）
  - `opUin`: `number` — 参数（按实际语义填写）
  - `postData`: `any` — 参数（按实际语义填写）
  - `callBack`: `function` — 回调函数
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：获取资源列表按ID列表扩展V3。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:1230`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
obj:GetResourceListByIdsExV3(0, 0, 0, function(...) end)
```

### `GetResBlackListV3`

`UGCResourceServer:GetResBlackListV3(callBack)`

- **参数**：
  - `callBack`: `function` — 回调函数
- **返回值**（源码返回表达式）：`self._tResBlackList`
- **说明**：获取资源黑名单列表V3。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:1263`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
local ret = obj:GetResBlackListV3(function(...) end)
```

### `AddAuthV1`

`UGCResourceServer:AddAuthV1(url)`

- **参数**：
  - `url`: `string` — URL
- **返回值**（源码返回表达式）：`url`
- **说明**：添加授权V1。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:1316`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
local ret = obj:AddAuthV1("test")
```

### `GetResourceListByIdsV1`

`UGCResourceServer:GetResourceListByIdsV1(idsList, callBack)`

- **参数**：
  - `idsList`: `any` — 参数（按实际语义填写）
  - `callBack`: `function` — 回调函数
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：获取资源列表按ID列表V1。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:1333`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
obj:GetResourceListByIdsV1(0, function(...) end)
```

### `urlDecode`

`UGCResourceServer:urlDecode(s)`

- **参数**：
  - `s`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`string.char(tonumber(h, 16))`；`s`
- **说明**：URL解码。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:1362`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
local ret = obj:urlDecode(0)
```

### `CloudResTypeToAssetType`

`UGCResourceServer:CloudResTypeToAssetType(rType, resType)`

- **参数**：
  - `rType`: `any` — 参数（按实际语义填写）
  - `resType`: `any` — 资源类型
- **返回值**（源码返回表达式）：`UgcAssetType.MATERIAL`；`UgcAssetType.EFFECT`；`UgcAssetType.SPINE`
- **说明**：云端资源类型到资源类型。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServer.lua:1371`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServer")
local ret = obj:CloudResTypeToAssetType(0, 0)
```

