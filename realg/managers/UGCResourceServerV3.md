# UGCResourceServerV3 — 云资源服务器 V3

> realG 类：`UGCClassList.UGCResourceServerV3`；源码：`luascript/ugc/resource/UGCResourceServerV3.lua`。
> V3 云资源：文件上传/进度、模型包上传与调试、云文件夹、资源移动/复制、上传限额。

> ⚠️ V3 上传/资源修改会影响云端资源；仅在确认权限和资源归属后调用。

## 获取/构造

该类实现了 `GetInst`，用单例获取：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
```

## 属性/字段

以下字段由源码中 `self.<字段> = ...` 赋值提取；类型按赋值表达式推断（`any` 表示无法从源码直接确定）。

| 字段 | 类型 | 说明 | 源码行 |
| --- | --- | --- | --- |
| `data` | `table` | 数据 | 232 |

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`GetInst`](#getinst) | `—` | 获取该管理器单例（`UGCGetInst` 内部调用） |
| [`Init`](#init) | `—` | 初始化实例状态（构造/进入世界时调用） |
| [`ShouldSkipRecursiveFolderV3`](#shouldskiprecursivefolderv3) | `folder` | 判断是否应该跳过递归文件夹V3 |
| [`CheckFileMd5Exist`](#checkfilemd5exist) | `md5` | 检查文件MD5存在 |
| [`EncodeModelUploadDebugErrorInfo`](#encodemodeluploaddebugerrorinfo) | `debugErrorInfo` | 编码模型上传调试错误信息 |
| [`SetModelUploadDebugErrorInfo`](#setmodeluploaddebugerrorinfo) | `debugErrorInfo` | 设置模型上传调试错误信息 |
| [`SetModelBatchUploadDebugErrorInfo`](#setmodelbatchuploaddebugerrorinfo) | `debugErrorInfo` | 设置模型批上传调试错误信息 |
| [`GetModelBatchUploadDebugErrorInfo`](#getmodelbatchuploaddebugerrorinfo) | `uploadInfo` | 获取模型批上传调试错误信息 |
| [`ResolveModelUploadDebugErrorInfo`](#resolvemodeluploaddebugerrorinfo) | `uploadInfo` | 解析模型上传调试错误信息 |
| [`ApplyModelUploadDebugErrorInfo`](#applymodeluploaddebugerrorinfo) | `uploadInfo` | 应用模型上传调试错误信息 |
| [`UploadFile`](#uploadfile) | `uploadInfo, actorBody` | 上传文件 |
| [`HandleResourceCopyMapChanged`](#handleresourcecopymapchanged) | `uploadInfo, serverId` | 处理资源复制地图已更改 |
| [`HandleDefaultUploadCancelled`](#handledefaultuploadcancelled) | `uploadInfo, serverId` | 处理默认上传已取消 |
| [`UploadFileFinish`](#uploadfilefinish) | `serverId, filePath, errorMsg, ...` | 上传文件完成 |
| [`UploadFileProgress`](#uploadfileprogress) | `filePath, stage, finishNum, totalNum, serverId, errorMsg` | 上传文件进度 |
| [`ClearUploadingFile`](#clearuploadingfile) | `uploadInfo` | 清空上传中文件 |
| [`NormalizeModelUploadResId`](#normalizemodeluploadresid) | `serverId` | 规范化模型上传资源ID |
| [`GetModelPackageUploadStageDisplayName`](#getmodelpackageuploadstagedisplayname) | `stage` | 获取模型包上传阶段显示名称 |
| [`RecordModelPackageUploadResId`](#recordmodelpackageuploadresid) | `uploadInfo, stage, serverId` | 记录模型包上传资源ID |
| [`BuildModelPackageUploadSyncIdList`](#buildmodelpackageuploadsyncidlist) | `uploadInfo, includeModel` | 构建模型包上传同步ID列表 |
| [`GetModelPackageUploadLocalDependFolderIndex`](#getmodelpackageuploadlocaldependfolderindex) | `assetType, dataMgr` | 获取模型包上传本地依赖文件夹下标 |
| [`SyncModelPackageUploadLocalDependResource`](#syncmodelpackageuploadlocaldependresource) | `uploadInfo` | 同步模型包上传本地依赖资源 |
| [`ApplyModelPackageUploadLocalResource`](#applymodelpackageuploadlocalresource) | `uploadInfo` | 应用模型包上传本地资源 |
| [`BuildModelPackageUploadFailureDetail`](#buildmodelpackageuploadfailuredetail) | `uploadInfo, filePath, errorMsg` | 构建模型包上传失败详情 |
| [`CopyModelPackageUploadFailure`](#copymodelpackageuploadfailure) | `uploadInfo, filePath, errorMsg` | 复制模型包上传失败 |
| [`CleanupModelPackageUploadResources`](#cleanupmodelpackageuploadresources) | `uploadInfo, cleanupIds` | 清理模型包上传资源 |
| [`HandleModelPackageUploadFailure`](#handlemodelpackageuploadfailure) | `uploadInfo, filePath, errorMsg` | 处理模型包上传失败 |
| [`CopyPackageResource`](#copypackageresource) | `sourceRes, packageFilePath, dependInfo, copyEndCallback` | 复制包资源 |
| [`UploadDefaultAsset`](#uploaddefaultasset) | `assetType, uploadEndcallBack, materialType, folderIndex, uploadFailedCallback` | 上传默认资源 |
| [`UpdateModelPackageEditV3`](#updatemodelpackageeditv3) | `owid, logicId, changeDependInfo, actorBody, callBack` | 更新模型包编辑V3 |
| [`UpdateCloudResouceV3`](#updatecloudresoucev3) | `owid, logicId, changeDependInfo, callBack` | 更新云端ResouceV3 |
| [`UpdateCloudResouceV3Finish`](#updatecloudresoucev3finish) | `serverId, key, msg` | 更新云端ResouceV3完成 |
| [`ClearUpdateingFile`](#clearupdateingfile) | `logicId` | 清空更新中文件 |
| [`AddAuthV3`](#addauthv3) | `act, params` | 添加授权V3 |
| [`urlEncode`](#urlencode) | `s` | URL编码 |
| [`RequestFolderDataV3`](#requestfolderdatav3) | `uin, justPass, folder, retTable, folderTable, folderTime, callBack, extendParams` | 请求文件夹数据V3 |
| [`RequestFolderContentV3`](#requestfoldercontentv3) | `uin, justPass, folder, retTable, folderTime, callBack` | 请求文件夹内容V3 |
| [`CreateCloudFolder`](#createcloudfolder) | `folder, callBack` | 创建云端文件夹 |
| [`CreateCloudFolderBatch`](#createcloudfolderbatch) | `folders, callBack` | 创建云端文件夹批 |
| [`DeleteCloudFolder`](#deletecloudfolder) | `folderPath, callBack` | 删除云端文件夹 |
| [`RenameCloudFolder`](#renamecloudfolder) | `oldFolderPath, newFolderPath, callBack` | 重命名云端文件夹 |
| [`DeleteCloudRes`](#deletecloudres) | `deleteServerIdList, callBack` | 删除云端资源 |
| [`MoveCloudRes`](#movecloudres) | `serverIdList, sourceFolder, toFolder, callBack` | 移动云端资源 |
| [`CopyCloudFolder`](#copycloudfolder) | `sourceFolderPath, targetFolderPath, oper, callBack` | 复制云端文件夹 |
| [`GetFileLimitInfo`](#getfilelimitinfo) | `callBack` | 获取文件限制信息 |
| [`GetAssetTypeLimit`](#getassettypelimit) | `uiType, callBack` | 获取资源类型限制 |
| [`AddAssetTypeLimit`](#addassettypelimit) | `uiType, num, callBack` | 添加资源类型限制 |

## 方法详情

### `GetInst`

`UGCResourceServerV3:GetInst()`

- **参数**：无
- **返回值**（源码返回表达式）：`instance`
- **说明**：获取该管理器单例（`UGCGetInst` 内部调用）。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:223`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
local ret = obj:GetInst()
```

### `Init`

`UGCResourceServerV3:Init()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：初始化实例状态（构造/进入世界时调用）。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:231`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
obj:Init()
```

### `ShouldSkipRecursiveFolderV3`

`UGCResourceServerV3:ShouldSkipRecursiveFolderV3(folder)`

- **参数**：
  - `folder`: `table` — 文件夹
- **返回值**（源码返回表达式）：`false`；`true`；`true`
- **说明**：判断是否应该跳过递归文件夹V3。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:238`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
local ret = obj:ShouldSkipRecursiveFolderV3({})
```

### `CheckFileMd5Exist`

`UGCResourceServerV3:CheckFileMd5Exist(md5)`

- **参数**：
  - `md5`: `string` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`true`；`false`
- **说明**：检查文件MD5存在。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:258`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
local ret = obj:CheckFileMd5Exist("test")
```

### `EncodeModelUploadDebugErrorInfo`

`UGCResourceServerV3:EncodeModelUploadDebugErrorInfo(debugErrorInfo)`

- **参数**：
  - `debugErrorInfo`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`""`；`debugErrorInfo`；`encoded`
- **说明**：编码模型上传调试错误信息。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:268`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
local ret = obj:EncodeModelUploadDebugErrorInfo(0)
```

### `SetModelUploadDebugErrorInfo`

`UGCResourceServerV3:SetModelUploadDebugErrorInfo(debugErrorInfo)`

- **参数**：
  - `debugErrorInfo`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：设置模型上传调试错误信息。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:288`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
obj:SetModelUploadDebugErrorInfo(0)
```

### `SetModelBatchUploadDebugErrorInfo`

`UGCResourceServerV3:SetModelBatchUploadDebugErrorInfo(debugErrorInfo)`

- **参数**：
  - `debugErrorInfo`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：设置模型批上传调试错误信息。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:292`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
obj:SetModelBatchUploadDebugErrorInfo(0)
```

### `GetModelBatchUploadDebugErrorInfo`

`UGCResourceServerV3:GetModelBatchUploadDebugErrorInfo(uploadInfo)`

- **参数**：
  - `uploadInfo`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`nil`；`batchInfo`；`batchInfo[key]`
- **说明**：获取模型批上传调试错误信息。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:296`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
local ret = obj:GetModelBatchUploadDebugErrorInfo(0)
```

### `ResolveModelUploadDebugErrorInfo`

`UGCResourceServerV3:ResolveModelUploadDebugErrorInfo(uploadInfo)`

- **参数**：
  - `uploadInfo`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`nil`；`uploadInfo.debugErrorInfo, false`；`batchDebugInfo, false`
- **说明**：解析模型上传调试错误信息。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:333`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
local ret = obj:ResolveModelUploadDebugErrorInfo(0)
```

### `ApplyModelUploadDebugErrorInfo`

`UGCResourceServerV3:ApplyModelUploadDebugErrorInfo(uploadInfo)`

- **参数**：
  - `uploadInfo`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：应用模型上传调试错误信息。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:355`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
obj:ApplyModelUploadDebugErrorInfo(0)
```

### `UploadFile`

`UGCResourceServerV3:UploadFile(uploadInfo, actorBody)`

- **参数**：
  - `uploadInfo`: `any` — 参数（按实际语义填写）
  - `actorBody`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：上传文件。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:372`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
obj:UploadFile(0, 0)
```

### `HandleResourceCopyMapChanged`

`UGCResourceServerV3:HandleResourceCopyMapChanged(uploadInfo, serverId)`

- **参数**：
  - `uploadInfo`: `any` — 参数（按实际语义填写）
  - `serverId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false`；`false`；`true`
- **说明**：处理资源复制地图已更改。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:565`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
local ret = obj:HandleResourceCopyMapChanged(0, 0)
```

### `HandleDefaultUploadCancelled`

`UGCResourceServerV3:HandleDefaultUploadCancelled(uploadInfo, serverId)`

- **参数**：
  - `uploadInfo`: `any` — 参数（按实际语义填写）
  - `serverId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false`；`true`
- **说明**：处理默认上传已取消。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:606`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
local ret = obj:HandleDefaultUploadCancelled(0, 0)
```

### `UploadFileFinish`

`UGCResourceServerV3:UploadFileFinish(serverId, filePath, errorMsg, ...)`

- **参数**：
  - `serverId`: `number` — 参数（按实际语义填写）
  - `filePath`: `any` — 参数（按实际语义填写）
  - `errorMsg`: `any` — 参数（按实际语义填写）
  - `...`: `any` — 额外的不定参数
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：上传文件完成。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:640`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
-- `...` 按需传入额外参数
obj:UploadFileFinish(0, 0, 0)
```

### `UploadFileProgress`

`UGCResourceServerV3:UploadFileProgress(filePath, stage, finishNum, totalNum, serverId, errorMsg)`

- **参数**：
  - `filePath`: `any` — 参数（按实际语义填写）
  - `stage`: `string` — 参数（按实际语义填写）
  - `finishNum`: `number` — 参数（按实际语义填写）
  - `totalNum`: `number` — 参数（按实际语义填写）
  - `serverId`: `number` — 参数（按实际语义填写）
  - `errorMsg`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：上传文件进度。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:888`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
obj:UploadFileProgress(0, "test", 0, 0, 0, 0)
```

### `ClearUploadingFile`

`UGCResourceServerV3:ClearUploadingFile(uploadInfo)`

- **参数**：
  - `uploadInfo`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：清空上传中文件。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:929`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
obj:ClearUploadingFile(0)
```

### `NormalizeModelUploadResId`

`UGCResourceServerV3:NormalizeModelUploadResId(serverId)`

- **参数**：
  - `serverId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`nil`；`logicId or serverId`
- **说明**：规范化模型上传资源ID。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:947`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
local ret = obj:NormalizeModelUploadResId(0)
```

### `GetModelPackageUploadStageDisplayName`

`UGCResourceServerV3:GetModelPackageUploadStageDisplayName(stage)`

- **参数**：
  - `stage`: `string` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`ModelPackageUploadStageDisplayName[tonumber(stage or -1)] or tostring(stage or "`
- **说明**：获取模型包上传阶段显示名称。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:961`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
local ret = obj:GetModelPackageUploadStageDisplayName("test")
```

### `RecordModelPackageUploadResId`

`UGCResourceServerV3:RecordModelPackageUploadResId(uploadInfo, stage, serverId)`

- **参数**：
  - `uploadInfo`: `any` — 参数（按实际语义填写）
  - `stage`: `string` — 参数（按实际语义填写）
  - `serverId`: `number` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：记录模型包上传资源ID。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:965`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
obj:RecordModelPackageUploadResId(0, "test", 0)
```

### `BuildModelPackageUploadSyncIdList`

`UGCResourceServerV3:BuildModelPackageUploadSyncIdList(uploadInfo, includeModel)`

- **参数**：
  - `uploadInfo`: `any` — 参数（按实际语义填写）
  - `includeModel`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`idList`
- **说明**：构建模型包上传同步ID列表。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:999`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
local ret = obj:BuildModelPackageUploadSyncIdList(0, 0)
```

### `GetModelPackageUploadLocalDependFolderIndex`

`UGCResourceServerV3:GetModelPackageUploadLocalDependFolderIndex(assetType, dataMgr)`

- **参数**：
  - `assetType`: `any` — 资源类型
  - `dataMgr`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`nil`；`nil`；`folderIndex`
- **说明**：获取模型包上传本地依赖文件夹下标。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:1042`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
local ret = obj:GetModelPackageUploadLocalDependFolderIndex(0, 0)
```

### `SyncModelPackageUploadLocalDependResource`

`UGCResourceServerV3:SyncModelPackageUploadLocalDependResource(uploadInfo)`

- **参数**：
  - `uploadInfo`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：同步模型包上传本地依赖资源。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:1077`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
obj:SyncModelPackageUploadLocalDependResource(0)
```

### `ApplyModelPackageUploadLocalResource`

`UGCResourceServerV3:ApplyModelPackageUploadLocalResource(uploadInfo)`

- **参数**：
  - `uploadInfo`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：应用模型包上传本地资源。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:1179`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
obj:ApplyModelPackageUploadLocalResource(0)
```

### `BuildModelPackageUploadFailureDetail`

`UGCResourceServerV3:BuildModelPackageUploadFailureDetail(uploadInfo, filePath, errorMsg)`

- **参数**：
  - `uploadInfo`: `any` — 参数（按实际语义填写）
  - `filePath`: `any` — 参数（按实际语义填写）
  - `errorMsg`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`table.concat(lines, "\n"), stageName, reason, cleanupIds`
- **说明**：构建模型包上传失败详情。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:1251`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
local ret = obj:BuildModelPackageUploadFailureDetail(0, 0, 0)
```

### `CopyModelPackageUploadFailure`

`UGCResourceServerV3:CopyModelPackageUploadFailure(uploadInfo, filePath, errorMsg)`

- **参数**：
  - `uploadInfo`: `any` — 参数（按实际语义填写）
  - `filePath`: `any` — 参数（按实际语义填写）
  - `errorMsg`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`detail, cleanupIds`；`detail, cleanupIds`
- **说明**：复制模型包上传失败。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:1291`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
local ret = obj:CopyModelPackageUploadFailure(0, 0, 0)
```

### `CleanupModelPackageUploadResources`

`UGCResourceServerV3:CleanupModelPackageUploadResources(uploadInfo, cleanupIds)`

- **参数**：
  - `uploadInfo`: `any` — 参数（按实际语义填写）
  - `cleanupIds`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：清理模型包上传资源。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:1323`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
obj:CleanupModelPackageUploadResources(0, 0)
```

### `HandleModelPackageUploadFailure`

`UGCResourceServerV3:HandleModelPackageUploadFailure(uploadInfo, filePath, errorMsg)`

- **参数**：
  - `uploadInfo`: `any` — 参数（按实际语义填写）
  - `filePath`: `any` — 参数（按实际语义填写）
  - `errorMsg`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false`；`true`
- **说明**：处理模型包上传失败。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:1384`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
local ret = obj:HandleModelPackageUploadFailure(0, 0, 0)
```

### `CopyPackageResource`

`UGCResourceServerV3:CopyPackageResource(sourceRes, packageFilePath, dependInfo, copyEndCallback)`

- **参数**：
  - `sourceRes`: `any` — 参数（按实际语义填写）
  - `packageFilePath`: `any` — 参数（按实际语义填写）
  - `dependInfo`: `any` — 参数（按实际语义填写）
  - `copyEndCallback`: `function` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false`；`false`；`false`
- **说明**：复制包资源。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:1401`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
local ret = obj:CopyPackageResource(0, 0, 0, function(...) end)
```

### `UploadDefaultAsset`

`UGCResourceServerV3:UploadDefaultAsset(assetType, uploadEndcallBack, materialType, folderIndex, uploadFailedCallback)`

- **参数**：
  - `assetType`: `any` — 资源类型
  - `uploadEndcallBack`: `function` — 参数（按实际语义填写）
  - `materialType`: `any` — 参数（按实际语义填写）
  - `folderIndex`: `any` — 参数（按实际语义填写）
  - `uploadFailedCallback`: `function` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`uploadInfo`
- **说明**：上传默认资源。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:1531`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
local ret = obj:UploadDefaultAsset(0, function(...) end, 0, 0, function(...) end)
```

### `UpdateModelPackageEditV3`

`UGCResourceServerV3:UpdateModelPackageEditV3(owid, logicId, changeDependInfo, actorBody, callBack)`

- **参数**：
  - `owid`: `string` — 世界 ID
  - `logicId`: `number` — 参数（按实际语义填写）
  - `changeDependInfo`: `any` — 参数（按实际语义填写）
  - `actorBody`: `any` — 参数（按实际语义填写）
  - `callBack`: `function` — 回调函数
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：更新模型包编辑V3。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:1625`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
obj:UpdateModelPackageEditV3("test", 0, 0, 0, function(...) end)
```

### `UpdateCloudResouceV3`

`UGCResourceServerV3:UpdateCloudResouceV3(owid, logicId, changeDependInfo, callBack)`

- **参数**：
  - `owid`: `string` — 世界 ID
  - `logicId`: `number` — 参数（按实际语义填写）
  - `changeDependInfo`: `any` — 参数（按实际语义填写）
  - `callBack`: `function` — 回调函数
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：更新云端ResouceV3。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:1712`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
obj:UpdateCloudResouceV3("test", 0, 0, function(...) end)
```

### `UpdateCloudResouceV3Finish`

`UGCResourceServerV3:UpdateCloudResouceV3Finish(serverId, key, msg)`

- **参数**：
  - `serverId`: `number` — 参数（按实际语义填写）
  - `key`: `string` — 键
  - `msg`: `string` — 消息
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：更新云端ResouceV3完成。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:1844`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
obj:UpdateCloudResouceV3Finish(0, "test", "test")
```

### `ClearUpdateingFile`

`UGCResourceServerV3:ClearUpdateingFile(logicId)`

- **参数**：
  - `logicId`: `number` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：清空更新中文件。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:1982`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
obj:ClearUpdateingFile(0)
```

### `AddAuthV3`

`UGCResourceServerV3:AddAuthV3(act, params)`

- **参数**：
  - `act`: `any` — 参数（按实际语义填写）
  - `params`: `table` — 参数表
- **返回值**（源码返回表达式）：`url`
- **说明**：添加授权V3。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:1988`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
local ret = obj:AddAuthV3(0, {})
```

### `urlEncode`

`UGCResourceServerV3:urlEncode(s)`

- **参数**：
  - `s`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`string.format("%%%02X", string.byte(c))`；`string.gsub(s, " ", "+")`
- **说明**：URL编码。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:2008`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
local ret = obj:urlEncode(0)
```

### `RequestFolderDataV3`

`UGCResourceServerV3:RequestFolderDataV3(uin, justPass, folder, retTable, folderTable, folderTime, callBack, extendParams)`

- **参数**：
  - `uin`: `string` — 玩家 Uin
  - `justPass`: `any` — 参数（按实际语义填写）
  - `folder`: `table` — 文件夹
  - `retTable`: `any` — 参数（按实际语义填写）
  - `folderTable`: `any` — 参数（按实际语义填写）
  - `folderTime`: `any` — 参数（按实际语义填写）
  - `callBack`: `function` — 回调函数
  - `extendParams`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：请求文件夹数据V3。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:2016`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
obj:RequestFolderDataV3("test", 0, {}, 0, 0, 0, function(...) end, 0)
```

### `RequestFolderContentV3`

`UGCResourceServerV3:RequestFolderContentV3(uin, justPass, folder, retTable, folderTime, callBack)`

- **参数**：
  - `uin`: `string` — 玩家 Uin
  - `justPass`: `any` — 参数（按实际语义填写）
  - `folder`: `table` — 文件夹
  - `retTable`: `any` — 参数（按实际语义填写）
  - `folderTime`: `any` — 参数（按实际语义填写）
  - `callBack`: `function` — 回调函数
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：请求文件夹内容V3。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:2195`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
obj:RequestFolderContentV3("test", 0, {}, 0, 0, function(...) end)
```

### `CreateCloudFolder`

`UGCResourceServerV3:CreateCloudFolder(folder, callBack)`

- **参数**：
  - `folder`: `table` — 文件夹
  - `callBack`: `function` — 回调函数
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：创建云端文件夹。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:2205`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
obj:CreateCloudFolder({}, function(...) end)
```

### `CreateCloudFolderBatch`

`UGCResourceServerV3:CreateCloudFolderBatch(folders, callBack)`

- **参数**：
  - `folders`: `any` — 参数（按实际语义填写）
  - `callBack`: `function` — 回调函数
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：创建云端文件夹批。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:2227`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
obj:CreateCloudFolderBatch(0, function(...) end)
```

### `DeleteCloudFolder`

`UGCResourceServerV3:DeleteCloudFolder(folderPath, callBack)`

- **参数**：
  - `folderPath`: `any` — 参数（按实际语义填写）
  - `callBack`: `function` — 回调函数
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：删除云端文件夹。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:2267`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
obj:DeleteCloudFolder(0, function(...) end)
```

### `RenameCloudFolder`

`UGCResourceServerV3:RenameCloudFolder(oldFolderPath, newFolderPath, callBack)`

- **参数**：
  - `oldFolderPath`: `any` — 参数（按实际语义填写）
  - `newFolderPath`: `any` — 参数（按实际语义填写）
  - `callBack`: `function` — 回调函数
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：重命名云端文件夹。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:2289`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
obj:RenameCloudFolder(0, 0, function(...) end)
```

### `DeleteCloudRes`

`UGCResourceServerV3:DeleteCloudRes(deleteServerIdList, callBack)`

- **参数**：
  - `deleteServerIdList`: `any` — 参数（按实际语义填写）
  - `callBack`: `function` — 回调函数
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：删除云端资源。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:2316`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
obj:DeleteCloudRes(0, function(...) end)
```

### `MoveCloudRes`

`UGCResourceServerV3:MoveCloudRes(serverIdList, sourceFolder, toFolder, callBack)`

- **参数**：
  - `serverIdList`: `any` — 参数（按实际语义填写）
  - `sourceFolder`: `any` — 参数（按实际语义填写）
  - `toFolder`: `any` — 参数（按实际语义填写）
  - `callBack`: `function` — 回调函数
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：移动云端资源。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:2341`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
obj:MoveCloudRes(0, 0, 0, function(...) end)
```

### `CopyCloudFolder`

`UGCResourceServerV3:CopyCloudFolder(sourceFolderPath, targetFolderPath, oper, callBack)`

- **参数**：
  - `sourceFolderPath`: `any` — 参数（按实际语义填写）
  - `targetFolderPath`: `any` — 参数（按实际语义填写）
  - `oper`: `any` — 参数（按实际语义填写）
  - `callBack`: `function` — 回调函数
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：复制云端文件夹。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:2371`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
obj:CopyCloudFolder(0, 0, 0, function(...) end)
```

### `GetFileLimitInfo`

`UGCResourceServerV3:GetFileLimitInfo(callBack)`

- **参数**：
  - `callBack`: `function` — 回调函数
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：获取文件限制信息。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:2397`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
obj:GetFileLimitInfo(function(...) end)
```

### `GetAssetTypeLimit`

`UGCResourceServerV3:GetAssetTypeLimit(uiType, callBack)`

- **参数**：
  - `uiType`: `any` — 参数（按实际语义填写）
  - `callBack`: `function` — 回调函数
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：获取资源类型限制。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:2421`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
obj:GetAssetTypeLimit(0, function(...) end)
```

### `AddAssetTypeLimit`

`UGCResourceServerV3:AddAssetTypeLimit(uiType, num, callBack)`

- **参数**：
  - `uiType`: `any` — 参数（按实际语义填写）
  - `num`: `number` — 数量
  - `callBack`: `function` — 回调函数
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：添加资源类型限制。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceServerV3.lua:2442`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceServerV3")
obj:AddAssetTypeLimit(0, 0, function(...) end)
```

