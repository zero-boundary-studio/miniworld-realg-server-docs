# UGCMapResourceMgr — 地图资源管理器

> realG 类：`UGCClassList.UGCMapResourceMgr`；源码：`luascript/ugc/resource/UGCMapResourceMgr.lua`。
> 地图资源的加载/保存、资源读写/导入/删除、逻辑 ID 生成、资源缓存与上传上报。

> ⚠️ 地图资源落盘的核心管理器；保存/删除/导入会直接修改地图资源文件。

## 获取/构造

该类实现了 `GetInst`，用单例获取：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
```

## 属性/字段

以下字段由源码中 `self.<字段> = ...` 赋值提取；类型按赋值表达式推断（`any` 表示无法从源码直接确定）。

| 字段 | 类型 | 说明 | 源码行 |
| --- | --- | --- | --- |
| `_mapList` | `table` | 地图列表 | 25 |
| `_curMap` | `any` | 当前地图 | 26 |
| `_loadedAllMap` | `boolean` | 已加载全部地图 | 27 |
| `_tempMap` | `any` | 临时地图 | 28 |
| `_saveingContent` | `table` | 保存中内容 | 29 |
| `_saveRequestEpoch` | `any` | 保存请求纪元 | 30 |
| `_saveRequestSerial` | `number` | 保存请求序号 | 31 |
| `_pendingSaveRequests` | `table` | 待处理保存请求 | 32 |
| `_latestSaveRequestByResource` | `table` | 最新保存请求按资源 | 33 |
| `_cancelledSaveRequests` | `table` | 已取消保存请求 | 34 |
| `_assetTypeInfoCache` | `table` | 资源类型信息缓存 | 35 |
| `_needRefreshApplyId` | `any` | 需要刷新应用ID | 267 |
| `_tool3MapList` | `table` | 工具3地图列表 | 330 |

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`GetInst`](#getinst) | `—` | 获取该管理器单例（`UGCGetInst` 内部调用） |
| [`Init`](#init) | `—` | 初始化实例状态（构造/进入世界时调用） |
| [`GenNewLogicId`](#gennewlogicid) | `—` | 生成新逻辑ID |
| [`LogicIdWithServerId`](#logicidwithserverid) | `serverId` | 逻辑ID带服务器ID |
| [`GetUinFromLogicId`](#getuinfromlogicid) | `assetid` | 获取Uin从逻辑ID |
| [`GetCurMap`](#getcurmap) | `—` | 获取当前地图 |
| [`SetCurMap`](#setcurmap) | `ugcMapResource` | 设置当前地图 |
| [`GetMapResource`](#getmapresource) | `owid` | 获取地图资源 |
| [`EnterNativeArchive`](#enternativearchive) | `worldid` | 进入原生存档 |
| [`EnterWorld`](#enterworld) | `isServerIn, specOwid` | 进入世界 |
| [`EnterRemoteWorld`](#enterremoteworld) | `fromId, path` | 进入远端世界 |
| [`LoadMapResource`](#loadmapresource) | `owid` | 加载地图资源 |
| [`QuitWorld`](#quitworld) | `—` | 退出世界 |
| [`SaveCurMap`](#savecurmap) | `—` | 保存当前地图 |
| [`localMapWorld`](#localmapworld) | `—` | 本地地图世界 |
| [`DownCurrentMapResouce`](#downcurrentmapresouce) | `callBack` | 下载当前地图Resouce |
| [`SetNeedRefreshApplyId`](#setneedrefreshapplyid) | `needRefresh` | 设置需要刷新应用ID |
| [`RefreshApplyId`](#refreshapplyid) | `—` | 刷新应用ID |
| [`IsImportSourceMap`](#isimportsourcemap) | `owid` | 判断是否导入来源地图 |
| [`LoadAllMap`](#loadallmap) | `—` | 加载全部地图 |
| [`ForceLoadAllMap`](#forceloadallmap) | `—` | 强制加载全部地图 |
| [`GetMapList`](#getmaplist) | `—` | 获取地图列表 |
| [`LoadTool3Map`](#loadtool3map) | `curOwid` | 加载工具3地图 |
| [`DeleteMap`](#deletemap) | `owid` | 删除地图 |
| [`GetMapResourceList`](#getmapresourcelist) | `owid` | 获取地图资源列表 |
| [`ImportFromMap`](#importfrommap) | `resouceinfos, targetFolderIdx` | 导入从地图 |
| [`GetMapResourceListDesc`](#getmapresourcelistdesc) | `lOwid` | 获取地图资源列表描述 |
| [`CheckMapResouceNeedUploadForOpenRoom`](#checkmapresouceneeduploadforopenroom) | `lOwid` | 检查地图Resouce需要上传用于打开房间 |
| [`DeleteResource`](#deleteresource) | `logicIdList` | 删除资源 |
| [`EncryptFile`](#encryptfile) | `resId, dir, fileName, iszip, assetType, name, desc, width, height, alpha` | 加密文件 |
| [`SaveContent`](#savecontent) | `resId, assetType, content, unzip, dependIds, prefabType, extendData` | 保存内容 |
| [`SaveContentEx`](#savecontentex) | `resId, assetType, content, extendData` | 保存内容扩展 |
| [`ReadContent`](#readcontent) | `resId, assetType` | 读取内容 |
| [`ReleaseCacheAndReadContent`](#releasecacheandreadcontent) | `logicId, specifyModId, assetType` | 释放缓存和读取内容 |
| [`ReadResourceContent`](#readresourcecontent) | `logicId, specifyModId, assetType, asString` | 读取资源内容 |
| [`ReadDataAsString`](#readdataasstring) | `logicId, specifyModId` | 读取数据作为字符串 |
| [`RegisterSaveRequest`](#registersaverequest) | `request` | 注册保存请求 |
| [`DispatchRequestBlockedBy`](#dispatchrequestblockedby) | `completedRequestId, resId` | 分发请求阻塞按 |
| [`DispatchSaveRequest`](#dispatchsaverequest) | `request` | 分发保存请求 |
| [`ScheduleSaveRequestRetry`](#schedulesaverequestretry) | `request, delay` | 调度保存请求重试 |
| [`HandleSaveContentComplete`](#handlesavecontentcomplete) | `ret, logicId, filePath, fileName, assetType, prefabType, userData` | 处理保存内容完成 |
| [`IsSaveContentPending`](#issavecontentpending) | `resId` | 判断是否保存内容待处理 |
| [`CancelSaveContent`](#cancelsavecontent) | `resId` | 取消保存内容 |
| [`AddSaveingLog`](#addsaveinglog) | `logicId, filePath, content, desc` | 添加保存中日志 |
| [`GetSaveingLog`](#getsaveinglog) | `logicId, filePath` | 获取保存中日志 |
| [`DeleteSaveingLog`](#deletesaveinglog) | `logicId, filePath` | 删除保存中日志 |
| [`DeleteAsset`](#deleteasset) | `resId, assetType` | 删除资源 |
| [`ImportPicTo`](#importpicto) | `fromPath` | 导入图片到 |
| [`ImportFileTo`](#importfileto) | `fromPath, resType` | 导入文件到 |
| [`ImportZipFileTo`](#importzipfileto) | `fromPath, resType, resId` | 导入压缩包文件到 |
| [`UseNewImport`](#usenewimport) | `—` | 使用新导入 |
| [`GetDefaultFileName`](#getdefaultfilename) | `resId, assetType` | 获取默认文件名称 |
| [`GetDirByType`](#getdirbytype) | `assetType, mapType, owid, prefabType, resVersion, modId` | 获取目录按类型 |
| [`GetZipdirByAssetType`](#getzipdirbyassettype) | `assetType` | 获取压缩目录按资源类型 |
| [`GetFileNameByLogicId`](#getfilenamebylogicid) | `logicId` | 获取文件名称按逻辑ID |
| [`GetFilePathByLogicId`](#getfilepathbylogicid) | `logicId` | 获取文件路径按逻辑ID |
| [`GetExitResFilePath`](#getexitresfilepath) | `logicId` | 获取退出资源文件路径 |
| [`GetResourceInfo`](#getresourceinfo) | `logicId` | 获取资源信息 |
| [`CheckExistMd5`](#checkexistmd5) | `md5` | 检查存在MD5 |
| [`getFilenameNoExtension`](#getfilenamenoextension) | `path` | 获取文件名无扩展名 |
| [`InitResourceState`](#initresourcestate) | `—` | 初始化资源状态 |
| [`CreateResourceInfo`](#createresourceinfo) | `logicId` | 创建资源信息 |
| [`GetLocalEditFileByLogicId`](#getlocaleditfilebylogicid) | `logicId, assetType, owid` | 获取本地编辑文件按逻辑ID |
| [`GetLocalEditFile`](#getlocaleditfile) | `sMd5, assetType, owid` | 获取本地编辑文件 |
| [`GetLocalEditThumbnailPath`](#getlocaleditthumbnailpath) | `logicId, assetType, owid` | 获取本地编辑缩略图路径 |
| [`ReportMapResourceList`](#reportmapresourcelist) | `owid` | 上报地图资源列表 |
| [`SetStringForUploadMap`](#setstringforuploadmap) | `owid` | 设置字符串用于上传地图 |
| [`RefreshMapSeedTextStatistic`](#refreshmapseedtextstatistic) | `owid` | 刷新地图种子文本统计 |
| [`CacheAssetTypeInfo`](#cacheassettypeinfo) | `assetId, info` | 缓存资源类型信息 |
| [`GetAssetTypeInfoCache`](#getassettypeinfocache) | `assetId` | 获取资源类型信息缓存 |

## 方法详情

### `GetInst`

`UGCMapResourceMgr:GetInst()`

- **参数**：无
- **返回值**（源码返回表达式）：`instance`
- **说明**：获取该管理器单例（`UGCGetInst` 内部调用）。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:16`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:GetInst()
```

### `Init`

`UGCMapResourceMgr:Init()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：初始化实例状态（构造/进入世界时调用）。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:24`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
obj:Init()
```

### `GenNewLogicId`

`UGCMapResourceMgr:GenNewLogicId()`

- **参数**：无
- **返回值**（源码返回表达式）：`ret`
- **说明**：生成新逻辑ID。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:38`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:GenNewLogicId()
```

### `LogicIdWithServerId`

`UGCMapResourceMgr:LogicIdWithServerId(serverId)`

- **参数**：
  - `serverId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`"s_" .. uin .. "_" .. serverId`
- **说明**：逻辑ID带服务器ID。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:49`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:LogicIdWithServerId(0)
```

### `GetUinFromLogicId`

`UGCMapResourceMgr:GetUinFromLogicId(assetid)`

- **参数**：
  - `assetid`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`nil`；`nil`；`uin`
- **说明**：获取Uin从逻辑ID。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:55`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:GetUinFromLogicId(0)
```

### `GetCurMap`

`UGCMapResourceMgr:GetCurMap()`

- **参数**：无
- **返回值**（源码返回表达式）：`self._curMap`
- **说明**：获取当前地图。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:72`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:GetCurMap()
```

### `SetCurMap`

`UGCMapResourceMgr:SetCurMap(ugcMapResource)`

- **参数**：
  - `ugcMapResource`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：设置当前地图。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:76`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
obj:SetCurMap(0)
```

### `GetMapResource`

`UGCMapResourceMgr:GetMapResource(owid)`

- **参数**：
  - `owid`: `string` — 世界 ID
- **返回值**（源码返回表达式）：`self._mapList[tonumber(owid)]`
- **说明**：获取地图资源。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:86`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:GetMapResource("test")
```

### `EnterNativeArchive`

`UGCMapResourceMgr:EnterNativeArchive(worldid)`

- **参数**：
  - `worldid`: `number` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：进入原生存档。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:90`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
obj:EnterNativeArchive(0)
```

### `EnterWorld`

`UGCMapResourceMgr:EnterWorld(isServerIn, specOwid)`

- **参数**：
  - `isServerIn`: `boolean` — 参数（按实际语义填写）
  - `specOwid`: `number` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：进入世界。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:129`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
obj:EnterWorld(false, 0)
```

### `EnterRemoteWorld`

`UGCMapResourceMgr:EnterRemoteWorld(fromId, path)`

- **参数**：
  - `fromId`: `number` — 参数（按实际语义填写）
  - `path`: `string` — 路径
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：进入远端世界。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:192`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
obj:EnterRemoteWorld(0, "test")
```

### `LoadMapResource`

`UGCMapResourceMgr:LoadMapResource(owid)`

- **参数**：
  - `owid`: `string` — 世界 ID
- **返回值**（源码返回表达式）：`newMap`
- **说明**：加载地图资源。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:199`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:LoadMapResource("test")
```

### `QuitWorld`

`UGCMapResourceMgr:QuitWorld()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：退出世界。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:221`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
obj:QuitWorld()
```

### `SaveCurMap`

`UGCMapResourceMgr:SaveCurMap()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：保存当前地图。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:246`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
obj:SaveCurMap()
```

### `localMapWorld`

`UGCMapResourceMgr:localMapWorld()`

- **参数**：无
- **返回值**（源码返回表达式）：`self._curMap and self._curMap:GetEnterType() == UgcEnterResouceList_Self`
- **说明**：本地地图世界。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:254`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:localMapWorld()
```

### `DownCurrentMapResouce`

`UGCMapResourceMgr:DownCurrentMapResouce(callBack)`

- **参数**：
  - `callBack`: `function` — 回调函数
- **返回值**（源码返回表达式）：`0`；`self._curMap:DownResourceBeforeEnterMap(callBack)`
- **说明**：下载当前地图Resouce。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:258`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:DownCurrentMapResouce(function(...) end)
```

### `SetNeedRefreshApplyId`

`UGCMapResourceMgr:SetNeedRefreshApplyId(needRefresh)`

- **参数**：
  - `needRefresh`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：设置需要刷新应用ID。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:266`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
obj:SetNeedRefreshApplyId(0)
```

### `RefreshApplyId`

`UGCMapResourceMgr:RefreshApplyId()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：刷新应用ID。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:270`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
obj:RefreshApplyId()
```

### `IsImportSourceMap`

`UGCMapResourceMgr:IsImportSourceMap(owid)`

- **参数**：
  - `owid`: `string` — 世界 ID
- **返回值**（源码返回表达式）：`worldDesc ~= nil and worldDesc.realowneruin == AccountManager:getUin()`
- **说明**：判断是否导入来源地图。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:289`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:IsImportSourceMap("test")
```

### `LoadAllMap`

`UGCMapResourceMgr:LoadAllMap()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：加载全部地图。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:295`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
obj:LoadAllMap()
```

### `ForceLoadAllMap`

`UGCMapResourceMgr:ForceLoadAllMap()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：强制加载全部地图。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:317`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
obj:ForceLoadAllMap()
```

### `GetMapList`

`UGCMapResourceMgr:GetMapList()`

- **参数**：无
- **返回值**（源码返回表达式）：`self._mapList`
- **说明**：获取地图列表。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:323`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:GetMapList()
```

### `LoadTool3Map`

`UGCMapResourceMgr:LoadTool3Map(curOwid)`

- **参数**：
  - `curOwid`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`self._tool3MapList`
- **说明**：加载工具3地图。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:329`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:LoadTool3Map(0)
```

### `DeleteMap`

`UGCMapResourceMgr:DeleteMap(owid)`

- **参数**：
  - `owid`: `string` — 世界 ID
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：删除地图。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:363`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
obj:DeleteMap("test")
```

### `GetMapResourceList`

`UGCMapResourceMgr:GetMapResourceList(owid)`

- **参数**：
  - `owid`: `string` — 世界 ID
- **返回值**（源码返回表达式）：`self._mapList[tonumber(owid)]`
- **说明**：获取地图资源列表。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:371`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:GetMapResourceList("test")
```

### `ImportFromMap`

`UGCMapResourceMgr:ImportFromMap(resouceinfos, targetFolderIdx)`

- **参数**：
  - `resouceinfos`: `any` — 参数（按实际语义填写）
  - `targetFolderIdx`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：导入从地图。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:375`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
obj:ImportFromMap(0, 0)
```

### `GetMapResourceListDesc`

`UGCMapResourceMgr:GetMapResourceListDesc(lOwid)`

- **参数**：
  - `lOwid`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`JSON:decode(desc)`；`{}`
- **说明**：获取地图资源列表描述。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:485`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:GetMapResourceListDesc(0)
```

### `CheckMapResouceNeedUploadForOpenRoom`

`UGCMapResourceMgr:CheckMapResouceNeedUploadForOpenRoom(lOwid)`

- **参数**：
  - `lOwid`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`desc.needUpLoad`；`pMap:NeedUploadFile()`；`false`
- **说明**：检查地图Resouce需要上传用于打开房间。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:496`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:CheckMapResouceNeedUploadForOpenRoom(0)
```

### `DeleteResource`

`UGCMapResourceMgr:DeleteResource(logicIdList)`

- **参数**：
  - `logicIdList`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：删除资源。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:526`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
obj:DeleteResource(0)
```

### `EncryptFile`

`UGCMapResourceMgr:EncryptFile(resId, dir, fileName, iszip, assetType, name, desc, width, height, alpha)`

- **参数**：
  - `resId`: `number` — 参数（按实际语义填写）
  - `dir`: `string` — 参数（按实际语义填写）
  - `fileName`: `any` — 文件名
  - `iszip`: `boolean` — 参数（按实际语义填写）
  - `assetType`: `any` — 资源类型
  - `name`: `string` — 名称
  - `desc`: `string` — 参数（按实际语义填写）
  - `width`: `number` — 参数（按实际语义填写）
  - `height`: `number` — 参数（按实际语义填写）
  - `alpha`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`ret, zipPath`
- **说明**：加密文件。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:540`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:EncryptFile(0, "test", 0, false, 0, "test", "test", 0, 0, 0)
```

### `SaveContent`

`UGCMapResourceMgr:SaveContent(resId, assetType, content, unzip, dependIds, prefabType, extendData)`

- **参数**：
  - `resId`: `number` — 参数（按实际语义填写）
  - `assetType`: `any` — 资源类型
  - `content`: `string` — 内容
  - `unzip`: `any` — 参数（按实际语义填写）
  - `dependIds`: `any` — 参数（按实际语义填写）
  - `prefabType`: `any` — 参数（按实际语义填写）
  - `extendData`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`true`；`self:DispatchSaveRequest(request)`
- **说明**：保存内容。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:566`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:SaveContent(0, 0, "test", 0, 0, 0, 0)
```

### `SaveContentEx`

`UGCMapResourceMgr:SaveContentEx(resId, assetType, content, extendData)`

- **参数**：
  - `resId`: `number` — 参数（按实际语义填写）
  - `assetType`: `any` — 资源类型
  - `content`: `string` — 内容
  - `extendData`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`self:SaveContent(resId, assetType, content, false, extendData.dependIds, extendD`
- **说明**：保存内容扩展。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:745`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:SaveContentEx(0, 0, "test", 0)
```

### `ReadContent`

`UGCMapResourceMgr:ReadContent(resId, assetType)`

- **参数**：
  - `resId`: `number` — 参数（按实际语义填写）
  - `assetType`: `any` — 资源类型
- **返回值**（源码返回表达式）：`self:ReadResourceContent(resId, nil, assetType)`
- **说明**：读取内容。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:749`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:ReadContent(0, 0)
```

### `ReleaseCacheAndReadContent`

`UGCMapResourceMgr:ReleaseCacheAndReadContent(logicId, specifyModId, assetType)`

- **参数**：
  - `logicId`: `number` — 参数（按实际语义填写）
  - `specifyModId`: `number` — 参数（按实际语义填写）
  - `assetType`: `any` — 资源类型
- **返回值**（源码返回表达式）：`self:ReadResourceContent(logicId, nil, assetType)`；`self:ReadResourceContent(logicId, specifyModId, assetType)`
- **说明**：释放缓存和读取内容。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:753`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:ReleaseCacheAndReadContent(0, 0, 0)
```

### `ReadResourceContent`

`UGCMapResourceMgr:ReadResourceContent(logicId, specifyModId, assetType, asString)`

- **参数**：
  - `logicId`: `number` — 参数（按实际语义填写）
  - `specifyModId`: `number` — 参数（按实际语义填写）
  - `assetType`: `any` — 资源类型
  - `asString`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`true, saveingData.content, saveingData.desc, true`；`false, "", "", true`；`ret, resContent, strDesc, isString`
- **说明**：读取资源内容。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:763`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:ReadResourceContent(0, 0, 0, 0)
```

### `ReadDataAsString`

`UGCMapResourceMgr:ReadDataAsString(logicId, specifyModId)`

- **参数**：
  - `logicId`: `number` — 参数（按实际语义填写）
  - `specifyModId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`strContent, GetInst("SceneTreeFileMgr"):UnSerializeJsonToTable(strDesc)`；`nil`
- **说明**：读取数据作为字符串。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:820`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:ReadDataAsString(0, 0)
```

### `RegisterSaveRequest`

`UGCMapResourceMgr:RegisterSaveRequest(request)`

- **参数**：
  - `request`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：注册保存请求。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:830`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
obj:RegisterSaveRequest(0)
```

### `DispatchRequestBlockedBy`

`UGCMapResourceMgr:DispatchRequestBlockedBy(completedRequestId, resId)`

- **参数**：
  - `completedRequestId`: `number` — 参数（按实际语义填写）
  - `resId`: `number` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：分发请求阻塞按。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:852`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
obj:DispatchRequestBlockedBy(0, 0)
```

### `DispatchSaveRequest`

`UGCMapResourceMgr:DispatchSaveRequest(request)`

- **参数**：
  - `request`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false`；`true`
- **说明**：分发保存请求。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:863`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:DispatchSaveRequest(0)
```

### `ScheduleSaveRequestRetry`

`UGCMapResourceMgr:ScheduleSaveRequestRetry(request, delay)`

- **参数**：
  - `request`: `any` — 参数（按实际语义填写）
  - `delay`: `number` — 延迟
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：调度保存请求重试。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:876`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
obj:ScheduleSaveRequestRetry(0, 0)
```

### `HandleSaveContentComplete`

`UGCMapResourceMgr:HandleSaveContentComplete(ret, logicId, filePath, fileName, assetType, prefabType, userData)`

- **参数**：
  - `ret`: `any` — 参数（按实际语义填写）
  - `logicId`: `number` — 参数（按实际语义填写）
  - `filePath`: `any` — 参数（按实际语义填写）
  - `fileName`: `any` — 文件名
  - `assetType`: `any` — 资源类型
  - `prefabType`: `any` — 参数（按实际语义填写）
  - `userData`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`{`；`{`；`{`
- **说明**：处理保存内容完成。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:894`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:HandleSaveContentComplete(0, 0, 0, 0, 0, 0, 0)
```

### `IsSaveContentPending`

`UGCMapResourceMgr:IsSaveContentPending(resId)`

- **参数**：
  - `resId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`requestId ~= nil and self._pendingSaveRequests[requestId] ~= nil`
- **说明**：判断是否保存内容待处理。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:980`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:IsSaveContentPending(0)
```

### `CancelSaveContent`

`UGCMapResourceMgr:CancelSaveContent(resId)`

- **参数**：
  - `resId`: `number` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：取消保存内容。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:986`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
obj:CancelSaveContent(0)
```

### `AddSaveingLog`

`UGCMapResourceMgr:AddSaveingLog(logicId, filePath, content, desc)`

- **参数**：
  - `logicId`: `number` — 参数（按实际语义填写）
  - `filePath`: `any` — 参数（按实际语义填写）
  - `content`: `string` — 内容
  - `desc`: `string` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：添加保存中日志。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:1006`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
obj:AddSaveingLog(0, 0, "test", "test")
```

### `GetSaveingLog`

`UGCMapResourceMgr:GetSaveingLog(logicId, filePath)`

- **参数**：
  - `logicId`: `number` — 参数（按实际语义填写）
  - `filePath`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`nil`；`self._saveingContent[logicId][filePath]`
- **说明**：获取保存中日志。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:1018`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:GetSaveingLog(0, 0)
```

### `DeleteSaveingLog`

`UGCMapResourceMgr:DeleteSaveingLog(logicId, filePath)`

- **参数**：
  - `logicId`: `number` — 参数（按实际语义填写）
  - `filePath`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`nil`
- **说明**：删除保存中日志。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:1028`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:DeleteSaveingLog(0, 0)
```

### `DeleteAsset`

`UGCMapResourceMgr:DeleteAsset(resId, assetType)`

- **参数**：
  - `resId`: `number` — 参数（按实际语义填写）
  - `assetType`: `any` — 资源类型
- **返回值**（源码返回表达式）：`true`
- **说明**：删除资源。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:1037`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:DeleteAsset(0, 0)
```

### `ImportPicTo`

`UGCMapResourceMgr:ImportPicTo(fromPath)`

- **参数**：
  - `fromPath`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`self:ImportFileTo(fromPath, resType)`
- **说明**：导入图片到。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:1044`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:ImportPicTo(0)
```

### `ImportFileTo`

`UGCMapResourceMgr:ImportFileTo(fromPath, resType)`

- **参数**：
  - `fromPath`: `any` — 参数（按实际语义填写）
  - `resType`: `any` — 资源类型
- **返回值**（源码返回表达式）：`ret, resId, fileName, dir, false`
- **说明**：导入文件到。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:1050`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:ImportFileTo(0, 0)
```

### `ImportZipFileTo`

`UGCMapResourceMgr:ImportZipFileTo(fromPath, resType, resId)`

- **参数**：
  - `fromPath`: `any` — 参数（按实际语义填写）
  - `resType`: `any` — 资源类型
  - `resId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`ret, resId, fileName, dir, true`
- **说明**：导入压缩包文件到。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:1064`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:ImportZipFileTo(0, 0, 0)
```

### `UseNewImport`

`UGCMapResourceMgr:UseNewImport()`

- **参数**：无
- **返回值**（源码返回表达式）：`true`
- **说明**：使用新导入。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:1078`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:UseNewImport()
```

### `GetDefaultFileName`

`UGCMapResourceMgr:GetDefaultFileName(resId, assetType)`

- **参数**：
  - `resId`: `number` — 参数（按实际语义填写）
  - `assetType`: `any` — 资源类型
- **返回值**（源码返回表达式）：`(resId or "") .. UgcMapResMgr:GetFileExtension(assetType)`
- **说明**：获取默认文件名称。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:1082`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:GetDefaultFileName(0, 0)
```

### `GetDirByType`

`UGCMapResourceMgr:GetDirByType(assetType, mapType, owid, prefabType, resVersion, modId)`

- **参数**：
  - `assetType`: `any` — 资源类型
  - `mapType`: `any` — 参数（按实际语义填写）
  - `owid`: `string` — 世界 ID
  - `prefabType`: `any` — 参数（按实际语义填写）
  - `resVersion`: `any` — 参数（按实际语义填写）
  - `modId`: `number` — 模组 ID
- **返回值**（源码返回表达式）：`UgcMapResMgr:GetDirByType(assetType, prefabType or 0, modId or "")`
- **说明**：获取目录按类型。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:1086`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:GetDirByType(0, 0, "test", 0, 0, 0)
```

### `GetZipdirByAssetType`

`UGCMapResourceMgr:GetZipdirByAssetType(assetType)`

- **参数**：
  - `assetType`: `any` — 资源类型
- **返回值**（源码返回表达式）：`self:GetDirByType(assetType) .. UGCASSET_TEMP_PREFIX`
- **说明**：获取压缩目录按资源类型。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:1090`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:GetZipdirByAssetType(0)
```

### `GetFileNameByLogicId`

`UGCMapResourceMgr:GetFileNameByLogicId(logicId)`

- **参数**：
  - `logicId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`""`；`info:GetFileName()`
- **说明**：获取文件名称按逻辑ID。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:1094`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:GetFileNameByLogicId(0)
```

### `GetFilePathByLogicId`

`UGCMapResourceMgr:GetFilePathByLogicId(logicId)`

- **参数**：
  - `logicId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`"data/notFoundInfo/" .. logicId .. ASSET_EXT_NAME, false`；`info:GetFilePath(), serverId ~= ""`
- **说明**：获取文件路径按逻辑ID。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:1104`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:GetFilePathByLogicId(0)
```

### `GetExitResFilePath`

`UGCMapResourceMgr:GetExitResFilePath(logicId)`

- **参数**：
  - `logicId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`info:GetFilePath()`
- **说明**：获取退出资源文件路径。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:1116`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:GetExitResFilePath(0)
```

### `GetResourceInfo`

`UGCMapResourceMgr:GetResourceInfo(logicId)`

- **参数**：
  - `logicId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`info`
- **说明**：获取资源信息。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:1124`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:GetResourceInfo(0)
```

### `CheckExistMd5`

`UGCMapResourceMgr:CheckExistMd5(md5)`

- **参数**：
  - `md5`: `string` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`self._curMap:CheckExistMd5(md5)`
- **说明**：检查存在MD5。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:1161`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:CheckExistMd5("test")
```

### `getFilenameNoExtension`

`UGCMapResourceMgr:getFilenameNoExtension(path)`

- **参数**：
  - `path`: `string` — 路径
- **返回值**（源码返回表达式）：`""`；`fileName`
- **说明**：获取文件名无扩展名。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:1171`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:getFilenameNoExtension("test")
```

### `InitResourceState`

`UGCMapResourceMgr:InitResourceState()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：初始化资源状态。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:1186`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
obj:InitResourceState()
```

### `CreateResourceInfo`

`UGCMapResourceMgr:CreateResourceInfo(logicId)`

- **参数**：
  - `logicId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`nil`
- **说明**：创建资源信息。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:1204`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:CreateResourceInfo(0)
```

### `GetLocalEditFileByLogicId`

`UGCMapResourceMgr:GetLocalEditFileByLogicId(logicId, assetType, owid)`

- **参数**：
  - `logicId`: `number` — 参数（按实际语义填写）
  - `assetType`: `any` — 资源类型
  - `owid`: `string` — 世界 ID
- **返回值**（源码返回表达式）：`UgcMapResMgr:GetLocalEditPackagePath(sMd5, assetType, owid or 0)`
- **说明**：获取本地编辑文件按逻辑ID。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:1208`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:GetLocalEditFileByLogicId(0, 0, "test")
```

### `GetLocalEditFile`

`UGCMapResourceMgr:GetLocalEditFile(sMd5, assetType, owid)`

- **参数**：
  - `sMd5`: `any` — 参数（按实际语义填写）
  - `assetType`: `any` — 资源类型
  - `owid`: `string` — 世界 ID
- **返回值**（源码返回表达式）：`UgcMapResMgr:GetLocalEditPackagePath(sMd5, assetType, owid or 0)`
- **说明**：获取本地编辑文件。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:1230`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:GetLocalEditFile(0, 0, "test")
```

### `GetLocalEditThumbnailPath`

`UGCMapResourceMgr:GetLocalEditThumbnailPath(logicId, assetType, owid)`

- **参数**：
  - `logicId`: `number` — 参数（按实际语义填写）
  - `assetType`: `any` — 资源类型
  - `owid`: `string` — 世界 ID
- **返回值**（源码返回表达式）：`fileFolder .. logicId .. ".png_"`
- **说明**：获取本地编辑缩略图路径。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:1236`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:GetLocalEditThumbnailPath(0, 0, "test")
```

### `ReportMapResourceList`

`UGCMapResourceMgr:ReportMapResourceList(owid)`

- **参数**：
  - `owid`: `string` — 世界 ID
- **返回值**（源码返回表达式）：`mapRes:ReportMapResourceList()`
- **说明**：上报地图资源列表。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:1244`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:ReportMapResourceList("test")
```

### `SetStringForUploadMap`

`UGCMapResourceMgr:SetStringForUploadMap(owid)`

- **参数**：
  - `owid`: `string` — 世界 ID
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：设置字符串用于上传地图。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:1260`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
obj:SetStringForUploadMap("test")
```

### `RefreshMapSeedTextStatistic`

`UGCMapResourceMgr:RefreshMapSeedTextStatistic(owid)`

- **参数**：
  - `owid`: `string` — 世界 ID
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：刷新地图种子文本统计。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:1276`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
obj:RefreshMapSeedTextStatistic("test")
```

### `CacheAssetTypeInfo`

`UGCMapResourceMgr:CacheAssetTypeInfo(assetId, info)`

- **参数**：
  - `assetId`: `number` — 参数（按实际语义填写）
  - `info`: `table` — 信息表
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：缓存资源类型信息。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:1294`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
obj:CacheAssetTypeInfo(0, {})
```

### `GetAssetTypeInfoCache`

`UGCMapResourceMgr:GetAssetTypeInfoCache(assetId)`

- **参数**：
  - `assetId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`self._assetTypeInfoCache[assetId]`
- **说明**：获取资源类型信息缓存。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceMgr.lua:1298`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceMgr")
local ret = obj:GetAssetTypeInfoCache(0)
```

