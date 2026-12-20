# UGCMapResource — 地图资源

> realG 类：`UGCClassList.UGCMapResource`；源码：`luascript/ugc/resource/UGCMapResource.lua`。
> 单张地图的资源集合：资源信息/文件夹/依赖、模型来源引用、存档与资源快照。

> ⚠️ 一般通过 `UGCGetInst("UGCMapResourceMgr"):GetMapResource(owid)` 取得，不要随意重复构造。

## 获取/构造

该类没有单例 `GetInst`，用类工厂构造：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
```

> 以上构造参数仅为签名形式；实际使用时应由组件/管理器传入有效配置、对象和回调。

## 属性/字段

以下字段由源码中 `self.<字段> = ...` 赋值提取；类型按赋值表达式推断（`any` 表示无法从源码直接确定）。

| 字段 | 类型 | 说明 | 源码行 |
| --- | --- | --- | --- |
| `fromOwid` | `string` | 从世界ID | 55 |
| `owid` | `any` | 世界ID | 56 |
| `mapName` | `string` | 地图名称 | 57 |
| `stopSave` | `boolean` | 停止保存 | 58 |
| `hasStopSave` | `boolean` | 判断是否有停止保存 | 59 |
| `waitDependResIdList` | `table` | 等待依赖资源ID列表 | 60 |
| `isChecker` | `boolean` | 判断是否检查器 | 80 |
| `_saveing` | `boolean` | 保存中 | 177 |
| `dependInfo` | `table` | 依赖信息 | 1639 |
| `isDelayInitResourceV3` | `boolean` | 判断是否延迟初始化资源V3 | 1650 |
| `modSourceReferenceOwner` | `any` | 模组来源引用所有者 | 2335 |
| `modSourceReferenceCache` | `table` | 模组来源引用缓存 | 2369 |
| `snapshotInfo` | `any` | 快照信息 | 3018 |

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`Init`](#init) | `mapId, localOwid, enterType, path` | 初始化实例状态（构造/进入世界时调用） |
| [`GetMapResPoint`](#getmaprespoint) | `—` | 获取地图资源点 |
| [`Release`](#release) | `—` | 释放 |
| [`SetName`](#setname) | `name` | 设置名称 |
| [`SetStopSave`](#setstopsave) | `val` | 设置停止保存 |
| [`SetEnterType`](#setentertype) | `val` | 设置进入类型 |
| [`GetEnterType`](#getentertype) | `—` | 获取进入类型 |
| [`GetFullPath`](#getfullpath) | `—` | 获取完整路径 |
| [`GetResVersion`](#getresversion) | `—` | 获取资源版本 |
| [`Save`](#save) | `—` | 保存 |
| [`DelaySave`](#delaysave) | `delayTime` | 延迟保存 |
| [`Print`](#print) | `—` | 打印 |
| [`ShowDetailInfo`](#showdetailinfo) | `—` | 显示详情信息 |
| [`GetMapId`](#getmapid) | `—` | 获取地图ID |
| [`ImportResBase`](#importresbase) | `info` | 导入资源基础 |
| [`AddNewResource`](#addnewresource) | `logicId, assetType, info, callBack` | 添加新资源 |
| [`GetAllResourceIdList`](#getallresourceidlist) | `—` | 获取全部资源ID列表 |
| [`GetResourceInfo`](#getresourceinfo) | `logicId` | 获取资源信息 |
| [`GetResourceBaseInfo`](#getresourcebaseinfo) | `logicId` | 获取资源基础信息 |
| [`DeleteMap`](#deletemap) | `—` | 删除地图 |
| [`RemoveResourceInfo`](#removeresourceinfo) | `logicIdList, notDeleteFile` | 移除资源信息 |
| [`RefreshCenterData`](#refreshcenterdata) | `param` | 刷新中心数据 |
| [`ConverResBaseToInfo`](#converresbasetoinfo) | `resBase, modOwnerList` | 转换资源基础到信息 |
| [`ConverResBaseToLibdef`](#converresbasetolibdef) | `resBase, modOwnerList` | 转换资源基础到库定义 |
| [`GetResInfoFormatLibDefByResType`](#getresinfoformatlibdefbyrestype) | `resType` | 获取资源信息格式库定义按资源类型 |
| [`GetResInfoFormatLibDefByResTypeEx`](#getresinfoformatlibdefbyrestypeex) | `resType` | 获取资源信息格式库定义按资源类型扩展 |
| [`GetInfosByResType`](#getinfosbyrestype) | `resType` | 获取信息按资源类型 |
| [`GetInfosByAssetType`](#getinfosbyassettype) | `assetType` | 获取信息按资源类型 |
| [`GetInfosByPrefabType`](#getinfosbyprefabtype) | `iPrefabType, firstClassId` | 获取信息按预制体类型 |
| [`AddResFolder`](#addresfolder) | `resType, folderName` | 添加资源文件夹 |
| [`GetResFolderInfo`](#getresfolderinfo) | `resType` | 获取资源文件夹信息 |
| [`SetResFolderInfo`](#setresfolderinfo) | `resType, folderNameList` | 设置资源文件夹信息 |
| [`SetResInfoFolderIdx`](#setresinfofolderidx) | `logicId, folderIdx` | 设置资源信息文件夹下标 |
| [`GetInfoByFolderIdx`](#getinfobyfolderidx) | `resType, folderIdx` | 获取信息按文件夹下标 |
| [`GetDefaultName`](#getdefaultname) | `resType` | 获取默认名称 |
| [`CheckExistMd5`](#checkexistmd5) | `md5` | 检查存在MD5 |
| [`InitResourceState`](#initresourcestate) | `justPass, callBack` | 初始化资源状态 |
| [`InitResourceStateV3`](#initresourcestatev3) | `justPass, endCallBack` | 初始化资源状态V3 |
| [`SecondCheckDependInfoIds`](#secondcheckdependinfoids) | `—` | 第二个检查依赖信息ID列表 |
| [`GetResourceDependIds`](#getresourcedependids) | `resInfo, pMapResPoint` | 获取资源依赖ID列表 |
| [`InitModelDependData`](#initmodeldependdata) | `—` | 初始化模型依赖数据 |
| [`GetDependDataFromServerBack`](#getdependdatafromserverback) | `retTable` | 获取依赖数据从服务器返回 |
| [`ClearDependData`](#cleardependdata) | `—` | 清空依赖数据 |
| [`DelayInitResourceV3`](#delayinitresourcev3) | `—` | 延迟初始化资源V3 |
| [`RefreshResourceItemData`](#refreshresourceitemdata) | `logicId` | 刷新资源道具数据 |
| [`DownResourceBeforeEnterMap`](#downresourcebeforeentermap) | `callBack` | 下载资源之前进入地图 |
| [`NeedUploadFile`](#needuploadfile) | `—` | 需要上传文件 |
| [`IsArt`](#isart) | `assetType` | 判断是否资源 |
| [`ResToAssetType`](#restoassettype) | `pResBase` | 资源到资源类型 |
| [`RefreshMods`](#refreshmods) | `—` | 刷新模组 |
| [`UpdateWithServerInfo`](#updatewithserverinfo) | `logicId, serverResouceInfo` | 更新带服务器信息 |
| [`AddCustomFirstClassFolder`](#addcustomfirstclassfolder) | `folderName` | 添加自定义第一个类文件夹 |
| [`RemoveCustomFirstClassFolder`](#removecustomfirstclassfolder) | `firstClassID` | 移除自定义第一个类文件夹 |
| [`RenameCustomFirstClassFolder`](#renamecustomfirstclassfolder) | `firstClassifyID, newName` | 重命名自定义第一个类文件夹 |
| [`GetCustomFirstClassFolderName`](#getcustomfirstclassfoldername) | `—` | 获取自定义第一个类文件夹名称 |
| [`GetCustomFirstClassList`](#getcustomfirstclasslist) | `—` | 获取自定义第一个类列表 |
| [`CheckHasModify`](#checkhasmodify) | `logicId` | 检查判断是否有修改 |
| [`CheckLogicListHasModify`](#checklogiclisthasmodify) | `logicIdList` | 检查逻辑列表判断是否有修改 |
| [`GetAllDependData`](#getalldependdata) | `pRes, pMapResPoint, retList` | 获取全部依赖数据 |
| [`CheckNeedUpdate`](#checkneedupdate) | `logicId, pMapResPoint` | 检查需要更新 |
| [`SetResIsModify`](#setresismodify) | `logicId, isModify` | 设置资源判断是否修改 |
| [`GetNameListByAssetType`](#getnamelistbyassettype) | `assetType, unIncludeServerId` | 获取名称列表按资源类型 |
| [`GetNewResoruceName`](#getnewresorucename) | `assetType, name, logicId` | 获取新资源名称 |
| [`NormalizeModSourceReferenceResId`](#normalizemodsourcereferenceresid) | `resId` | 规范化模组来源引用资源ID |
| [`IsModSourceDependRef`](#ismodsourcedependref) | `resInfo, dependInfo` | 判断是否模组来源依赖引用 |
| [`NormalizeModSourceRoute`](#normalizemodsourceroute) | `referenceInfo` | 规范化模组来源路由 |
| [`ParseModSourceKey`](#parsemodsourcekey) | `sourceKey` | 解析模组来源键 |
| [`ToRuntimeModSourceDependInfo`](#toruntimemodsourcedependinfo) | `sourceInfo` | 到运行时模组来源依赖信息 |
| [`ToPersistModSourceDependInfo`](#topersistmodsourcedependinfo) | `runtimeInfo` | 到持久化模组来源依赖信息 |
| [`NormalizeModSourceReferenceOwner`](#normalizemodsourcereferenceowner) | `ownerLogicId` | 规范化模组来源引用所有者 |
| [`SetModSourceReferenceOwner`](#setmodsourcereferenceowner) | `ownerLogicId` | 设置模组来源引用所有者 |
| [`ClearModSourceReferenceOwner`](#clearmodsourcereferenceowner) | `ownerLogicId` | 清空模组来源引用所有者 |
| [`GetModSourceReferenceBucket`](#getmodsourcereferencebucket) | `ownerLogicId, create` | 获取模组来源引用桶 |
| [`RecordModSourceReference`](#recordmodsourcereference) | `resId, referenceInfo, ownerLogicId, referenceKey` | 记录模组来源引用 |
| [`GetRecordedModSourceReferences`](#getrecordedmodsourcereferences) | `resId, ownerLogicId, referenceKey` | 获取已记录模组来源引用 |
| [`BuildModSourceDependInfo`](#buildmodsourcedependinfo) | `rootResBase, dependInfoTable, isCopy` | 构建模组来源依赖信息 |
| [`UpdateDependInfoVer`](#updatedependinfover) | `sTargetLogicId, dependInfoTable, md5, noRefreshResource, customDependInfoTable` | 更新依赖信息版本 |
| [`ChangeResourceName`](#changeresourcename) | `logicId, newName, pMapResPoint` | 更改资源名称 |
| [`ReportMapResourceList`](#reportmapresourcelist) | `—` | 上报地图资源列表 |
| [`GetUIProjectText`](#getuiprojecttext) | `project` | 获取界面项目文本 |
| [`SetWorldString`](#setworldstring) | `logicId, newInfo, noSetIfExist` | 设置世界字符串 |
| [`SetAllResourceWorldString`](#setallresourceworldstring) | `—` | 设置全部资源世界字符串 |
| [`RemoveWorldString`](#removeworldstring) | `logicIdList` | 移除世界字符串 |
| [`SaveSnapshotInfo`](#savesnapshotinfo) | `snapshotInfo` | 保存快照信息 |
| [`SnapshotMapResource`](#snapshotmapresource) | `—` | 快照地图资源 |
| [`RemoveStringWithSnapshotInfo`](#removestringwithsnapshotinfo) | `—` | 移除字符串带快照信息 |

## 方法详情

### `Init`

`UGCMapResource:Init(mapId, localOwid, enterType, path)`

- **参数**：
  - `mapId`: `number` — 地图 ID
  - `localOwid`: `number` — 参数（按实际语义填写）
  - `enterType`: `any` — 进入类型
  - `path`: `string` — 路径
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：初始化实例状态（构造/进入世界时调用）。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:54`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
obj:Init(0, 0, 0, "test")
```

### `GetMapResPoint`

`UGCMapResource:GetMapResPoint()`

- **参数**：无
- **返回值**（源码返回表达式）：`UgcMapResMgr:GetMapResByOwid(tonumber(self.fromOwid))`
- **说明**：获取地图资源点。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:87`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:GetMapResPoint()
```

### `Release`

`UGCMapResource:Release()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：释放。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:91`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
obj:Release()
```

### `SetName`

`UGCMapResource:SetName(name)`

- **参数**：
  - `name`: `string` — 名称
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：设置名称。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:95`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
obj:SetName("test")
```

### `SetStopSave`

`UGCMapResource:SetStopSave(val)`

- **参数**：
  - `val`: `number` — 值
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：设置停止保存。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:99`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
obj:SetStopSave(0)
```

### `SetEnterType`

`UGCMapResource:SetEnterType(val)`

- **参数**：
  - `val`: `number` — 值
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：设置进入类型。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:115`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
obj:SetEnterType(0)
```

### `GetEnterType`

`UGCMapResource:GetEnterType()`

- **参数**：无
- **返回值**（源码返回表达式）：`pMapResPoint:GetEnterType()`
- **说明**：获取进入类型。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:123`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:GetEnterType()
```

### `GetFullPath`

`UGCMapResource:GetFullPath()`

- **参数**：无
- **返回值**（源码返回表达式）：`pMapResPoint:GetFullPath()`
- **说明**：获取完整路径。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:131`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:GetFullPath()
```

### `GetResVersion`

`UGCMapResource:GetResVersion()`

- **参数**：无
- **返回值**（源码返回表达式）：`pMapResPoint:GetResVersion()`
- **说明**：获取资源版本。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:139`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:GetResVersion()
```

### `Save`

`UGCMapResource:Save()`

- **参数**：无
- **返回值**（源码返回表达式）：`ret`
- **说明**：保存。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:147`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:Save()
```

### `DelaySave`

`UGCMapResource:DelaySave(delayTime)`

- **参数**：
  - `delayTime`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：延迟保存。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:169`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
obj:DelaySave(0)
```

### `Print`

`UGCMapResource:Print()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：打印。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:186`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
obj:Print()
```

### `ShowDetailInfo`

`UGCMapResource:ShowDetailInfo()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：显示详情信息。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:196`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
obj:ShowDetailInfo()
```

### `GetMapId`

`UGCMapResource:GetMapId()`

- **参数**：无
- **返回值**（源码返回表达式）：`self.fromOwid`
- **说明**：获取地图ID。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:204`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:GetMapId()
```

### `ImportResBase`

`UGCMapResource:ImportResBase(info)`

- **参数**：
  - `info`: `table` — 信息表
- **返回值**（源码返回表达式）：`pMapResPoint:ImportResBase(info)`
- **说明**：导入资源基础。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:208`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:ImportResBase({})
```

### `AddNewResource`

`UGCMapResource:AddNewResource(logicId, assetType, info, callBack)`

- **参数**：
  - `logicId`: `number` — 参数（按实际语义填写）
  - `assetType`: `any` — 资源类型
  - `info`: `table` — 信息表
  - `callBack`: `function` — 回调函数
- **返回值**（源码返回表达式）：`pResBase`；`newInfo`
- **说明**：添加新资源。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:216`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:AddNewResource(0, 0, {}, function(...) end)
```

### `GetAllResourceIdList`

`UGCMapResource:GetAllResourceIdList()`

- **参数**：无
- **返回值**（源码返回表达式）：`ret`；`ret`
- **说明**：获取全部资源ID列表。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:465`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:GetAllResourceIdList()
```

### `GetResourceInfo`

`UGCMapResource:GetResourceInfo(logicId)`

- **参数**：
  - `logicId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`self:ResToAssetType(tmpResBase)`
- **说明**：获取资源信息。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:496`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:GetResourceInfo(0)
```

### `GetResourceBaseInfo`

`UGCMapResource:GetResourceBaseInfo(logicId)`

- **参数**：
  - `logicId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`self:ConverResBaseToInfo(tmpResBase)`；`nil`
- **说明**：获取资源基础信息。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:508`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:GetResourceBaseInfo(0)
```

### `DeleteMap`

`UGCMapResource:DeleteMap()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：删除地图。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:524`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
obj:DeleteMap()
```

### `RemoveResourceInfo`

`UGCMapResource:RemoveResourceInfo(logicIdList, notDeleteFile)`

- **参数**：
  - `logicIdList`: `any` — 参数（按实际语义填写）
  - `notDeleteFile`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：移除资源信息。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:528`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
obj:RemoveResourceInfo(0, 0)
```

### `RefreshCenterData`

`UGCMapResource:RefreshCenterData(param)`

- **参数**：
  - `param`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：刷新中心数据。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:560`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
obj:RefreshCenterData(0)
```

### `ConverResBaseToInfo`

`UGCMapResource:ConverResBaseToInfo(resBase, modOwnerList)`

- **参数**：
  - `resBase`: `any` — 参数（按实际语义填写）
  - `modOwnerList`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`{}`；`ret`；`info`
- **说明**：转换资源基础到信息。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:568`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:ConverResBaseToInfo(0, 0)
```

### `ConverResBaseToLibdef`

`UGCMapResource:ConverResBaseToLibdef(resBase, modOwnerList)`

- **参数**：
  - `resBase`: `any` — 参数（按实际语义填写）
  - `modOwnerList`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`info`
- **说明**：转换资源基础到库定义。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:758`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:ConverResBaseToLibdef(0, 0)
```

### `GetResInfoFormatLibDefByResType`

`UGCMapResource:GetResInfoFormatLibDefByResType(resType)`

- **参数**：
  - `resType`: `any` — 资源类型
- **返回值**（源码返回表达式）：`ret`；`ret`
- **说明**：获取资源信息格式库定义按资源类型。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:878`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:GetResInfoFormatLibDefByResType(0)
```

### `GetResInfoFormatLibDefByResTypeEx`

`UGCMapResource:GetResInfoFormatLibDefByResTypeEx(resType)`

- **参数**：
  - `resType`: `any` — 资源类型
- **返回值**（源码返回表达式）：`ret`；`ret`；`self:GetResInfoFormatLibDefByResType(resType)`
- **说明**：获取资源信息格式库定义按资源类型扩展。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:906`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:GetResInfoFormatLibDefByResTypeEx(0)
```

### `GetInfosByResType`

`UGCMapResource:GetInfosByResType(resType)`

- **参数**：
  - `resType`: `any` — 资源类型
- **返回值**（源码返回表达式）：`ret`；`ret`；`ret`
- **说明**：获取信息按资源类型。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:1002`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:GetInfosByResType(0)
```

### `GetInfosByAssetType`

`UGCMapResource:GetInfosByAssetType(assetType)`

- **参数**：
  - `assetType`: `any` — 资源类型
- **返回值**（源码返回表达式）：`ret`；`ret`；`ret`
- **说明**：获取信息按资源类型。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:1034`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:GetInfosByAssetType(0)
```

### `GetInfosByPrefabType`

`UGCMapResource:GetInfosByPrefabType(iPrefabType, firstClassId)`

- **参数**：
  - `iPrefabType`: `any` — 参数（按实际语义填写）
  - `firstClassId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`ret`；`ret`；`ret`
- **说明**：获取信息按预制体类型。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:1062`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:GetInfosByPrefabType(0, 0)
```

### `AddResFolder`

`UGCMapResource:AddResFolder(resType, folderName)`

- **参数**：
  - `resType`: `any` — 资源类型
  - `folderName`: `any` — 文件夹名
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：添加资源文件夹。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:1094`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
obj:AddResFolder(0, 0)
```

### `GetResFolderInfo`

`UGCMapResource:GetResFolderInfo(resType)`

- **参数**：
  - `resType`: `any` — 资源类型
- **返回值**（源码返回表达式）：`{}`；`ret`
- **说明**：获取资源文件夹信息。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:1104`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:GetResFolderInfo(0)
```

### `SetResFolderInfo`

`UGCMapResource:SetResFolderInfo(resType, folderNameList)`

- **参数**：
  - `resType`: `any` — 资源类型
  - `folderNameList`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：设置资源文件夹信息。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:1127`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
obj:SetResFolderInfo(0, 0)
```

### `SetResInfoFolderIdx`

`UGCMapResource:SetResInfoFolderIdx(logicId, folderIdx)`

- **参数**：
  - `logicId`: `number` — 参数（按实际语义填写）
  - `folderIdx`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：设置资源信息文件夹下标。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:1141`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
obj:SetResInfoFolderIdx(0, 0)
```

### `GetInfoByFolderIdx`

`UGCMapResource:GetInfoByFolderIdx(resType, folderIdx)`

- **参数**：
  - `resType`: `any` — 资源类型
  - `folderIdx`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`ret`；`ret`
- **说明**：获取信息按文件夹下标。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:1152`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:GetInfoByFolderIdx(0, 0)
```

### `GetDefaultName`

`UGCMapResource:GetDefaultName(resType)`

- **参数**：
  - `resType`: `any` — 资源类型
- **返回值**（源码返回表达式）：`GetS(16105) .. 1`；`GetS(16102) .. 1`；`GetS(16107) .. 1`
- **说明**：获取默认名称。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:1177`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:GetDefaultName(0)
```

### `CheckExistMd5`

`UGCMapResource:CheckExistMd5(md5)`

- **参数**：
  - `md5`: `string` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false`；`pMapResPoint:CheckExistMd5(md5)`
- **说明**：检查存在MD5。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:1189`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:CheckExistMd5("test")
```

### `InitResourceState`

`UGCMapResource:InitResourceState(justPass, callBack)`

- **参数**：
  - `justPass`: `any` — 参数（按实际语义填写）
  - `callBack`: `function` — 回调函数
- **返回值**（源码返回表达式）：`0`；`totalnumber`
- **说明**：初始化资源状态。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:1199`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:InitResourceState(0, function(...) end)
```

### `InitResourceStateV3`

`UGCMapResource:InitResourceStateV3(justPass, endCallBack)`

- **参数**：
  - `justPass`: `any` — 参数（按实际语义填写）
  - `endCallBack`: `function` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`0`；`0`；`totalnumber`
- **说明**：初始化资源状态V3。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:1253`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:InitResourceStateV3(0, function(...) end)
```

### `SecondCheckDependInfoIds`

`UGCMapResource:SecondCheckDependInfoIds()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：第二个检查依赖信息ID列表。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:1420`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
obj:SecondCheckDependInfoIds()
```

### `GetResourceDependIds`

`UGCMapResource:GetResourceDependIds(resInfo, pMapResPoint)`

- **参数**：
  - `resInfo`: `any` — 参数（按实际语义填写）
  - `pMapResPoint`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：获取资源依赖ID列表。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:1448`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
obj:GetResourceDependIds(0, 0)
```

### `InitModelDependData`

`UGCMapResource:InitModelDependData()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：初始化模型依赖数据。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:1501`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
obj:InitModelDependData()
```

### `GetDependDataFromServerBack`

`UGCMapResource:GetDependDataFromServerBack(retTable)`

- **参数**：
  - `retTable`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：获取依赖数据从服务器返回。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:1563`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
obj:GetDependDataFromServerBack(0)
```

### `ClearDependData`

`UGCMapResource:ClearDependData()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：清空依赖数据。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:1638`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
obj:ClearDependData()
```

### `DelayInitResourceV3`

`UGCMapResource:DelayInitResourceV3()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：延迟初始化资源V3。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:1645`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
obj:DelayInitResourceV3()
```

### `RefreshResourceItemData`

`UGCMapResource:RefreshResourceItemData(logicId)`

- **参数**：
  - `logicId`: `number` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：刷新资源道具数据。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:1667`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
obj:RefreshResourceItemData(0)
```

### `DownResourceBeforeEnterMap`

`UGCMapResource:DownResourceBeforeEnterMap(callBack)`

- **参数**：
  - `callBack`: `function` — 回调函数
- **返回值**（源码返回表达式）：`0`；`needDownNumber`
- **说明**：下载资源之前进入地图。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:1685`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:DownResourceBeforeEnterMap(function(...) end)
```

### `NeedUploadFile`

`UGCMapResource:NeedUploadFile()`

- **参数**：无
- **返回值**（源码返回表达式）：`pMapResPoint:NeedUploadFile()`；`false`
- **说明**：需要上传文件。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:1768`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:NeedUploadFile()
```

### `IsArt`

`UGCMapResource:IsArt(assetType)`

- **参数**：
  - `assetType`: `any` — 资源类型
- **返回值**（源码返回表达式）：`UgcMapResMgr:IsArt(assetType)`
- **说明**：判断是否资源。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:1778`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:IsArt(0)
```

### `ResToAssetType`

`UGCMapResource:ResToAssetType(pResBase)`

- **参数**：
  - `pResBase`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`pResBase:AsResPrefab()`；`pResBase:AsResArt()`；`pResBase`
- **说明**：资源到资源类型。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:1782`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:ResToAssetType(0)
```

### `RefreshMods`

`UGCMapResource:RefreshMods()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：刷新模组。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:1794`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
obj:RefreshMods()
```

### `UpdateWithServerInfo`

`UGCMapResource:UpdateWithServerInfo(logicId, serverResouceInfo)`

- **参数**：
  - `logicId`: `number` — 参数（按实际语义填写）
  - `serverResouceInfo`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：更新带服务器信息。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:1804`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
obj:UpdateWithServerInfo(0, 0)
```

### `AddCustomFirstClassFolder`

`UGCMapResource:AddCustomFirstClassFolder(folderName)`

- **参数**：
  - `folderName`: `any` — 文件夹名
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：添加自定义第一个类文件夹。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:1818`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
obj:AddCustomFirstClassFolder(0)
```

### `RemoveCustomFirstClassFolder`

`UGCMapResource:RemoveCustomFirstClassFolder(firstClassID)`

- **参数**：
  - `firstClassID`: `number` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：移除自定义第一个类文件夹。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:1828`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
obj:RemoveCustomFirstClassFolder(0)
```

### `RenameCustomFirstClassFolder`

`UGCMapResource:RenameCustomFirstClassFolder(firstClassifyID, newName)`

- **参数**：
  - `firstClassifyID`: `number` — 参数（按实际语义填写）
  - `newName`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：重命名自定义第一个类文件夹。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:1838`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
obj:RenameCustomFirstClassFolder(0, 0)
```

### `GetCustomFirstClassFolderName`

`UGCMapResource:GetCustomFirstClassFolderName()`

- **参数**：无
- **返回值**（源码返回表达式）：`{}`；`nameTable`
- **说明**：获取自定义第一个类文件夹名称。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:1848`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:GetCustomFirstClassFolderName()
```

### `GetCustomFirstClassList`

`UGCMapResource:GetCustomFirstClassList()`

- **参数**：无
- **返回值**（源码返回表达式）：`{}`；`ret`
- **说明**：获取自定义第一个类列表。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:1866`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:GetCustomFirstClassList()
```

### `CheckHasModify`

`UGCMapResource:CheckHasModify(logicId)`

- **参数**：
  - `logicId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`pRes:HasOpFlags(UgcResourceOpFlags_Modity)`
- **说明**：检查判断是否有修改。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:1885`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:CheckHasModify(0)
```

### `CheckLogicListHasModify`

`UGCMapResource:CheckLogicListHasModify(logicIdList)`

- **参数**：
  - `logicIdList`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false`；`true`；`false`
- **说明**：检查逻辑列表判断是否有修改。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:1903`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:CheckLogicListHasModify(0)
```

### `GetAllDependData`

`UGCMapResource:GetAllDependData(pRes, pMapResPoint, retList)`

- **参数**：
  - `pRes`: `any` — 参数（按实际语义填写）
  - `pMapResPoint`: `any` — 参数（按实际语义填写）
  - `retList`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：获取全部依赖数据。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:1921`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
obj:GetAllDependData(0, 0, 0)
```

### `CheckNeedUpdate`

`UGCMapResource:CheckNeedUpdate(logicId, pMapResPoint)`

- **参数**：
  - `logicId`: `number` — 参数（按实际语义填写）
  - `pMapResPoint`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false`；`false`；`true`
- **说明**：检查需要更新。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:1962`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:CheckNeedUpdate(0, 0)
```

### `SetResIsModify`

`UGCMapResource:SetResIsModify(logicId, isModify)`

- **参数**：
  - `logicId`: `number` — 参数（按实际语义填写）
  - `isModify`: `boolean` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：设置资源判断是否修改。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:2004`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
obj:SetResIsModify(0, false)
```

### `GetNameListByAssetType`

`UGCMapResource:GetNameListByAssetType(assetType, unIncludeServerId)`

- **参数**：
  - `assetType`: `any` — 资源类型
  - `unIncludeServerId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`ret`；`ret`；`ret`
- **说明**：获取名称列表按资源类型。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:2016`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:GetNameListByAssetType(0, 0)
```

### `GetNewResoruceName`

`UGCMapResource:GetNewResoruceName(assetType, name, logicId)`

- **参数**：
  - `assetType`: `any` — 资源类型
  - `name`: `string` — 名称
  - `logicId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`name`；`newName`；`name .. getServerTime()`
- **说明**：获取新资源名称。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:2042`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:GetNewResoruceName(0, "test", 0)
```

### `NormalizeModSourceReferenceResId`

`UGCMapResource:NormalizeModSourceReferenceResId(resId)`

- **参数**：
  - `resId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`id`
- **说明**：规范化模组来源引用资源ID。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:2068`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:NormalizeModSourceReferenceResId(0)
```

### `IsModSourceDependRef`

`UGCMapResource:IsModSourceDependRef(resInfo, dependInfo)`

- **参数**：
  - `resInfo`: `any` — 参数（按实际语义填写）
  - `dependInfo`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false`；`false`；`true, ref.sourceKey`
- **说明**：判断是否模组来源依赖引用。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:2079`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:IsModSourceDependRef(0, 0)
```

### `NormalizeModSourceRoute`

`UGCMapResource:NormalizeModSourceRoute(referenceInfo)`

- **参数**：
  - `referenceInfo`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`nil`；`nil`；`{`
- **说明**：规范化模组来源路由。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:2106`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:NormalizeModSourceRoute(0)
```

### `ParseModSourceKey`

`UGCMapResource:ParseModSourceKey(sourceKey)`

- **参数**：
  - `sourceKey`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`nil`；`{`
- **说明**：解析模组来源键。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:2133`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:ParseModSourceKey(0)
```

### `ToRuntimeModSourceDependInfo`

`UGCMapResource:ToRuntimeModSourceDependInfo(sourceInfo)`

- **参数**：
  - `sourceInfo`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`nil`；`sourceInfo`；`{`
- **说明**：到运行时模组来源依赖信息。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:2148`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:ToRuntimeModSourceDependInfo(0)
```

### `ToPersistModSourceDependInfo`

`UGCMapResource:ToPersistModSourceDependInfo(runtimeInfo)`

- **参数**：
  - `runtimeInfo`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`nil`；`nil`；`{`
- **说明**：到持久化模组来源依赖信息。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:2213`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:ToPersistModSourceDependInfo(0)
```

### `NormalizeModSourceReferenceOwner`

`UGCMapResource:NormalizeModSourceReferenceOwner(ownerLogicId)`

- **参数**：
  - `ownerLogicId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`tostring(ownerLogicId or self.modSourceReferenceOwner or "")`
- **说明**：规范化模组来源引用所有者。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:2328`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:NormalizeModSourceReferenceOwner(0)
```

### `SetModSourceReferenceOwner`

`UGCMapResource:SetModSourceReferenceOwner(ownerLogicId)`

- **参数**：
  - `ownerLogicId`: `number` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：设置模组来源引用所有者。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:2332`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
obj:SetModSourceReferenceOwner(0)
```

### `ClearModSourceReferenceOwner`

`UGCMapResource:ClearModSourceReferenceOwner(ownerLogicId)`

- **参数**：
  - `ownerLogicId`: `number` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：清空模组来源引用所有者。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:2342`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
obj:ClearModSourceReferenceOwner(0)
```

### `GetModSourceReferenceBucket`

`UGCMapResource:GetModSourceReferenceBucket(ownerLogicId, create)`

- **参数**：
  - `ownerLogicId`: `number` — 参数（按实际语义填写）
  - `create`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`nil, ""`；`self.modSourceReferenceCache[owner], owner`
- **说明**：获取模组来源引用桶。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:2362`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:GetModSourceReferenceBucket(0, 0)
```

### `RecordModSourceReference`

`UGCMapResource:RecordModSourceReference(resId, referenceInfo, ownerLogicId, referenceKey)`

- **参数**：
  - `resId`: `number` — 参数（按实际语义填写）
  - `referenceInfo`: `any` — 参数（按实际语义填写）
  - `ownerLogicId`: `number` — 参数（按实际语义填写）
  - `referenceKey`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：记录模组来源引用。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:2382`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
obj:RecordModSourceReference(0, 0, 0, 0)
```

### `GetRecordedModSourceReferences`

`UGCMapResource:GetRecordedModSourceReferences(resId, ownerLogicId, referenceKey)`

- **参数**：
  - `resId`: `number` — 参数（按实际语义填写）
  - `ownerLogicId`: `number` — 参数（按实际语义填写）
  - `referenceKey`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`ret, nil`；`ret, bucket`；`ret, bucket`
- **说明**：获取已记录模组来源引用。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:2420`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:GetRecordedModSourceReferences(0, 0, 0)
```

### `BuildModSourceDependInfo`

`UGCMapResource:BuildModSourceDependInfo(rootResBase, dependInfoTable, isCopy)`

- **参数**：
  - `rootResBase`: `any` — 参数（按实际语义填写）
  - `dependInfoTable`: `any` — 参数（按实际语义填写）
  - `isCopy`: `boolean` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`nil`；`nil`；`resBase and self:ResToAssetType(resBase)`
- **说明**：构建模组来源依赖信息。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:2450`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:BuildModSourceDependInfo(0, 0, false)
```

### `UpdateDependInfoVer`

`UGCMapResource:UpdateDependInfoVer(sTargetLogicId, dependInfoTable, md5, noRefreshResource, customDependInfoTable)`

- **参数**：
  - `sTargetLogicId`: `number` — 参数（按实际语义填写）
  - `dependInfoTable`: `any` — 参数（按实际语义填写）
  - `md5`: `string` — 参数（按实际语义填写）
  - `noRefreshResource`: `any` — 参数（按实际语义填写）
  - `customDependInfoTable`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：更新依赖信息版本。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:2692`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
obj:UpdateDependInfoVer(0, 0, "test", 0, 0)
```

### `ChangeResourceName`

`UGCMapResource:ChangeResourceName(logicId, newName, pMapResPoint)`

- **参数**：
  - `logicId`: `number` — 参数（按实际语义填写）
  - `newName`: `any` — 参数（按实际语义填写）
  - `pMapResPoint`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false`；`false`
- **说明**：更改资源名称。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:2799`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:ChangeResourceName(0, 0, 0)
```

### `ReportMapResourceList`

`UGCMapResource:ReportMapResourceList()`

- **参数**：无
- **返回值**（源码返回表达式）：`cjson.encode(countResType)`
- **说明**：上报地图资源列表。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:2819`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:ReportMapResourceList()
```

### `GetUIProjectText`

`UGCMapResource:GetUIProjectText(project)`

- **参数**：
  - `project`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`node:GetComponentLabel():GetTitle()`；`node:GetComponentRichText():GetTitle()`；`node:GetComponentInput():GetTitle()`
- **说明**：获取界面项目文本。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:2842`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:GetUIProjectText(0)
```

### `SetWorldString`

`UGCMapResource:SetWorldString(logicId, newInfo, noSetIfExist)`

- **参数**：
  - `logicId`: `number` — 参数（按实际语义填写）
  - `newInfo`: `any` — 参数（按实际语义填写）
  - `noSetIfExist`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：设置世界字符串。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:2880`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
obj:SetWorldString(0, 0, 0)
```

### `SetAllResourceWorldString`

`UGCMapResource:SetAllResourceWorldString()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：设置全部资源世界字符串。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:2950`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
obj:SetAllResourceWorldString()
```

### `RemoveWorldString`

`UGCMapResource:RemoveWorldString(logicIdList)`

- **参数**：
  - `logicIdList`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：移除世界字符串。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:2978`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
obj:RemoveWorldString(0)
```

### `SaveSnapshotInfo`

`UGCMapResource:SaveSnapshotInfo(snapshotInfo)`

- **参数**：
  - `snapshotInfo`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：保存快照信息。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:3017`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
obj:SaveSnapshotInfo(0)
```

### `SnapshotMapResource`

`UGCMapResource:SnapshotMapResource()`

- **参数**：无
- **返回值**（源码返回表达式）：`snapshotInfo`
- **说明**：快照地图资源。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:3021`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
local ret = obj:SnapshotMapResource()
```

### `RemoveStringWithSnapshotInfo`

`UGCMapResource:RemoveStringWithSnapshotInfo()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：移除字符串带快照信息。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResource.lua:3066`

- **示例**：

```lua
local obj = UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)
obj:RemoveStringWithSnapshotInfo()
```

