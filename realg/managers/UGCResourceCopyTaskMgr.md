# UGCResourceCopyTaskMgr — 资源复制任务管理器

> realG 类：`UGCClassList.UGCResourceCopyTaskMgr`；源码：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua`。
> 资源复制计划：依赖解析、材质/特效依赖链、批量复制任务与结果。

> ⚠️ 复制任务会创建新资源；取消/清理不当可能留下未引用的资源。

## 获取/构造

该类实现了 `GetInst`，用单例获取：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
```

## 属性/字段

以下字段由源码中 `self.<字段> = ...` 赋值提取；类型按赋值表达式推断（`any` 表示无法从源码直接确定）。

| 字段 | 类型 | 说明 | 源码行 |
| --- | --- | --- | --- |
| `batchSerial` | `number` | 批序号 | 16 |
| `planSerial` | `number` | 计划序号 | 17 |
| `nativeTaskSerial` | `number` | 原生任务序号 | 18 |
| `nativePrepareCallbacks` | `table` | 原生准备回调 | 19 |
| `pendingPlan` | `any` | 待处理计划 | 20 |
| `activeBatch` | `any` | 活动批 | 21 |

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`GetInst`](#getinst) | `—` | 获取该管理器单例（`UGCGetInst` 内部调用） |
| [`Init`](#init) | `—` | 初始化实例状态（构造/进入世界时调用） |
| [`Trace`](#trace) | `...` | 追踪 |
| [`GetSourceId`](#getsourceid) | `sourceRes` | 获取来源ID |
| [`GetSourceModUuid`](#getsourcemoduuid) | `sourceRes` | 获取来源模组UUID |
| [`CanCopyResource`](#cancopyresource) | `sourceRes` | 判断能否复制资源 |
| [`IsActiveBatch`](#isactivebatch) | `batchId` | 判断是否活动批 |
| [`GetActiveBatchMap`](#getactivebatchmap) | `batchId` | 获取活动批地图 |
| [`IsPrepareContextActive`](#ispreparecontextactive) | `contextType, contextId` | 判断是否准备上下文活动 |
| [`GetPackageSource`](#getpackagesource) | `sourceRes` | 获取包来源 |
| [`CreateNativeTaskId`](#createnativetaskid) | `contextType, contextId` | 创建原生任务ID |
| [`PreparePackageForContext`](#preparepackageforcontext) | `sourceRes, contextType, contextId, callback` | 准备包用于上下文 |
| [`PreparePackage`](#preparepackage) | `sourceRes, callback, batchId` | 准备包 |
| [`OnPrepareResourcePackageCopyFinish`](#onprepareresourcepackagecopyfinish) | `taskId, packageInfoText, errorMsg` | 处理准备资源包复制完成 |
| [`BuildDependInfo`](#builddependinfo) | `packageInfo, materialIdMap` | 构建依赖信息 |
| [`ResolveMaterialResource`](#resolvematerialresource) | `mapRef, rawMaterialId` | 解析材质资源 |
| [`IsOwnMapMaterial`](#isownmapmaterial) | `sourceMaterial` | 判断是否自身地图材质 |
| [`GetResourceItemData`](#getresourceitemdata) | `sourceId` | 获取资源道具数据 |
| [`AddPlanMaterialNode`](#addplanmaterialnode) | `plan, sourceMaterial, selectedRoot` | 添加计划材质节点 |
| [`AddMaterialConsumer`](#addmaterialconsumer) | `materialNode, effectNode` | 添加材质消费者 |
| [`RemoveInvalidEffectConsumers`](#removeinvalideffectconsumers) | `plan` | 移除无效特效消费者 |
| [`ReleasePlanNativeTasks`](#releaseplannativetasks) | `plan` | 释放计划原生任务 |
| [`CancelPendingPlan`](#cancelpendingplan) | `reason` | 取消待处理计划 |
| [`FinishCopyPlan`](#finishcopyplan) | `planId` | 完成复制计划 |
| [`PrepareNextEffectForPlan`](#preparenexteffectforplan) | `planId` | 准备下一个特效用于计划 |
| [`BuildCopyPlan`](#buildcopyplan) | `resources, rootItemDataBySourceId, callback` | 构建复制计划 |
| [`CopyPreparedPackage`](#copypreparedpackage) | `sourceRes, packageFilePath, dependInfo, callback, batchId` | 复制已准备包 |
| [`CopyMaterialResource`](#copymaterialresource) | `sourceRes, callback, batchId` | 复制材质资源 |
| [`RecordRootResult`](#recordrootresult) | `batch, rootNode, success, uploadInfo, reason` | 记录根结果 |
| [`RunNextMaterialNode`](#runnextmaterialnode) | `batchId` | 运行下一个材质节点 |
| [`BuildEffectMaterialIdMap`](#buildeffectmaterialidmap) | `effectNode` | 构建特效材质ID地图 |
| [`CompleteEffectNode`](#completeeffectnode) | `batch, effectNode, uploadInfo` | 完成特效节点 |
| [`RunNextEffectNode`](#runnexteffectnode) | `batchId` | 运行下一个特效节点 |
| [`GetOrphanDependencyLogicIds`](#getorphandependencylogicids) | `batch` | 获取孤立依赖逻辑ID列表 |
| [`FinishBatchResult`](#finishbatchresult) | `batch` | 完成批结果 |
| [`FinishBatch`](#finishbatch) | `—` | 完成批 |
| [`RemoveCreatedResourcesFromMap`](#removecreatedresourcesfrommap) | `mapRef, logicIds` | 移除已创建资源从地图 |
| [`CancelActiveBatch`](#cancelactivebatch) | `reason` | 取消活动批 |
| [`StartCopyPlan`](#startcopyplan) | `planId, callback` | 开始复制计划 |
| [`StartCopyResources`](#startcopyresources) | `resources, callback` | 开始复制资源 |

## 方法详情

### `GetInst`

`UGCResourceCopyTaskMgr:GetInst()`

- **参数**：无
- **返回值**（源码返回表达式）：`instance`
- **说明**：获取该管理器单例（`UGCGetInst` 内部调用）。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:7`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
local ret = obj:GetInst()
```

### `Init`

`UGCResourceCopyTaskMgr:Init()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：初始化实例状态（构造/进入世界时调用）。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:15`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
obj:Init()
```

### `Trace`

`UGCResourceCopyTaskMgr:Trace(...)`

- **参数**：
  - `...`: `any` — 额外的不定参数
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：追踪。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:24`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
-- `...` 按需传入额外参数
obj:Trace()
```

### `GetSourceId`

`UGCResourceCopyTaskMgr:GetSourceId(sourceRes)`

- **参数**：
  - `sourceRes`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`tostring(sourceRes:GetLogicId())`
- **说明**：获取来源ID。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:30`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
local ret = obj:GetSourceId(0)
```

### `GetSourceModUuid`

`UGCResourceCopyTaskMgr:GetSourceModUuid(sourceRes)`

- **参数**：
  - `sourceRes`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`modUuid or ""`
- **说明**：获取来源模组UUID。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:34`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
local ret = obj:GetSourceModUuid(0)
```

### `CanCopyResource`

`UGCResourceCopyTaskMgr:CanCopyResource(sourceRes)`

- **参数**：
  - `sourceRes`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false, "", "no_resource"`；`false, "", "unsupported_type"`；`false, "", "not_owner"`
- **说明**：判断能否复制资源。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:44`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
local ret = obj:CanCopyResource(0)
```

### `IsActiveBatch`

`UGCResourceCopyTaskMgr:IsActiveBatch(batchId)`

- **参数**：
  - `batchId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`self.activeBatch ~= nil and self.activeBatch.id == batchId`
- **说明**：判断是否活动批。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:100`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
local ret = obj:IsActiveBatch(0)
```

### `GetActiveBatchMap`

`UGCResourceCopyTaskMgr:GetActiveBatchMap(batchId)`

- **参数**：
  - `batchId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`nil`；`nil`；`curMap`
- **说明**：获取活动批地图。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:104`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
local ret = obj:GetActiveBatchMap(0)
```

### `IsPrepareContextActive`

`UGCResourceCopyTaskMgr:IsPrepareContextActive(contextType, contextId)`

- **参数**：
  - `contextType`: `any` — 参数（按实际语义填写）
  - `contextId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`self.pendingPlan ~= nil and self.pendingPlan.id == contextId`；`self:IsActiveBatch(contextId)`
- **说明**：判断是否准备上下文活动。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:118`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
local ret = obj:IsPrepareContextActive(0, 0)
```

### `GetPackageSource`

`UGCResourceCopyTaskMgr:GetPackageSource(sourceRes)`

- **参数**：
  - `sourceRes`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`filePath, "local_edit"`；`sourceRes:GetServerId(), "cloud_asset"`
- **说明**：获取包来源。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:126`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
local ret = obj:GetPackageSource(0)
```

### `CreateNativeTaskId`

`UGCResourceCopyTaskMgr:CreateNativeTaskId(contextType, contextId)`

- **参数**：
  - `contextType`: `any` — 参数（按实际语义填写）
  - `contextId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`"resource_copy_" .. tostring(contextType) .. "_" .. tostring(contextId) .. "_" .`
- **说明**：创建原生任务ID。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:136`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
local ret = obj:CreateNativeTaskId(0, 0)
```

### `PreparePackageForContext`

`UGCResourceCopyTaskMgr:PreparePackageForContext(sourceRes, contextType, contextId, callback)`

- **参数**：
  - `sourceRes`: `any` — 参数（按实际语义填写）
  - `contextType`: `any` — 参数（按实际语义填写）
  - `contextId`: `number` — 参数（按实际语义填写）
  - `callback`: `function` — 回调函数
- **返回值**（源码返回表达式）：`false`；`false`；`false`
- **说明**：准备包用于上下文。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:142`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
local ret = obj:PreparePackageForContext(0, 0, 0, function(...) end)
```

### `PreparePackage`

`UGCResourceCopyTaskMgr:PreparePackage(sourceRes, callback, batchId)`

- **参数**：
  - `sourceRes`: `any` — 参数（按实际语义填写）
  - `callback`: `function` — 回调函数
  - `batchId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`self:PreparePackageForContext(sourceRes, "batch", batchId, callback)`
- **说明**：准备包。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:181`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
local ret = obj:PreparePackage(0, function(...) end, 0)
```

### `OnPrepareResourcePackageCopyFinish`

`UGCResourceCopyTaskMgr:OnPrepareResourcePackageCopyFinish(taskId, packageInfoText, errorMsg)`

- **参数**：
  - `taskId`: `string` — 任务 ID
  - `packageInfoText`: `any` — 参数（按实际语义填写）
  - `errorMsg`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：处理准备资源包复制完成。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:185`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
obj:OnPrepareResourcePackageCopyFinish("test", 0, 0)
```

### `BuildDependInfo`

`UGCResourceCopyTaskMgr:BuildDependInfo(packageInfo, materialIdMap)`

- **参数**：
  - `packageInfo`: `any` — 参数（按实际语义填写）
  - `materialIdMap`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`dependInfo`
- **说明**：构建依赖信息。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:213`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
local ret = obj:BuildDependInfo(0, 0)
```

### `ResolveMaterialResource`

`UGCResourceCopyTaskMgr:ResolveMaterialResource(mapRef, rawMaterialId)`

- **参数**：
  - `mapRef`: `any` — 参数（按实际语义填写）
  - `rawMaterialId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`nil`；`mapRef:GetResourceInfo("s_" .. id) or mapRef:GetResourceInfo(id)`
- **说明**：解析材质资源。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:249`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
local ret = obj:ResolveMaterialResource(0, 0)
```

### `IsOwnMapMaterial`

`UGCResourceCopyTaskMgr:IsOwnMapMaterial(sourceMaterial)`

- **参数**：
  - `sourceMaterial`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`tonumber(sourceMaterial:GetAuthor()) == tonumber(AccountManager:getUin()) and (c`
- **说明**：判断是否自身地图材质。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:259`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
local ret = obj:IsOwnMapMaterial(0)
```

### `GetResourceItemData`

`UGCResourceCopyTaskMgr:GetResourceItemData(sourceId)`

- **参数**：
  - `sourceId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`UGCGetInst("ResourceDataMgr"):GetResDataByuuid(tostring(sourceId))`
- **说明**：获取资源道具数据。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:265`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
local ret = obj:GetResourceItemData(0)
```

### `AddPlanMaterialNode`

`UGCResourceCopyTaskMgr:AddPlanMaterialNode(plan, sourceMaterial, selectedRoot)`

- **参数**：
  - `plan`: `table` — 计划
  - `sourceMaterial`: `any` — 参数（按实际语义填写）
  - `selectedRoot`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`node`；`node`
- **说明**：添加计划材质节点。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:269`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
local ret = obj:AddPlanMaterialNode({}, 0, 0)
```

### `AddMaterialConsumer`

`UGCResourceCopyTaskMgr:AddMaterialConsumer(materialNode, effectNode)`

- **参数**：
  - `materialNode`: `any` — 参数（按实际语义填写）
  - `effectNode`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：添加材质消费者。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:298`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
obj:AddMaterialConsumer(0, 0)
```

### `RemoveInvalidEffectConsumers`

`UGCResourceCopyTaskMgr:RemoveInvalidEffectConsumers(plan)`

- **参数**：
  - `plan`: `table` — 计划
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：移除无效特效消费者。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:306`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
obj:RemoveInvalidEffectConsumers({})
```

### `ReleasePlanNativeTasks`

`UGCResourceCopyTaskMgr:ReleasePlanNativeTasks(plan)`

- **参数**：
  - `plan`: `table` — 计划
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：释放计划原生任务。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:324`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
obj:ReleasePlanNativeTasks({})
```

### `CancelPendingPlan`

`UGCResourceCopyTaskMgr:CancelPendingPlan(reason)`

- **参数**：
  - `reason`: `string` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false`；`true`
- **说明**：取消待处理计划。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:338`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
local ret = obj:CancelPendingPlan("test")
```

### `FinishCopyPlan`

`UGCResourceCopyTaskMgr:FinishCopyPlan(planId)`

- **参数**：
  - `planId`: `number` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：完成复制计划。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:369`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
obj:FinishCopyPlan(0)
```

### `PrepareNextEffectForPlan`

`UGCResourceCopyTaskMgr:PrepareNextEffectForPlan(planId)`

- **参数**：
  - `planId`: `number` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：准备下一个特效用于计划。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:456`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
obj:PrepareNextEffectForPlan(0)
```

### `BuildCopyPlan`

`UGCResourceCopyTaskMgr:BuildCopyPlan(resources, rootItemDataBySourceId, callback)`

- **参数**：
  - `resources`: `any` — 参数（按实际语义填写）
  - `rootItemDataBySourceId`: `number` — 参数（按实际语义填写）
  - `callback`: `function` — 回调函数
- **返回值**（源码返回表达式）：`false`；`false`；`false`
- **说明**：构建复制计划。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:571`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
local ret = obj:BuildCopyPlan(0, 0, function(...) end)
```

### `CopyPreparedPackage`

`UGCResourceCopyTaskMgr:CopyPreparedPackage(sourceRes, packageFilePath, dependInfo, callback, batchId)`

- **参数**：
  - `sourceRes`: `any` — 参数（按实际语义填写）
  - `packageFilePath`: `any` — 参数（按实际语义填写）
  - `dependInfo`: `any` — 参数（按实际语义填写）
  - `callback`: `function` — 回调函数
  - `batchId`: `number` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：复制已准备包。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:652`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
obj:CopyPreparedPackage(0, 0, 0, function(...) end, 0)
```

### `CopyMaterialResource`

`UGCResourceCopyTaskMgr:CopyMaterialResource(sourceRes, callback, batchId)`

- **参数**：
  - `sourceRes`: `any` — 参数（按实际语义填写）
  - `callback`: `function` — 回调函数
  - `batchId`: `number` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：复制材质资源。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:670`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
obj:CopyMaterialResource(0, function(...) end, 0)
```

### `RecordRootResult`

`UGCResourceCopyTaskMgr:RecordRootResult(batch, rootNode, success, uploadInfo, reason)`

- **参数**：
  - `batch`: `table` — 批数据
  - `rootNode`: `any` — 参数（按实际语义填写）
  - `success`: `any` — 参数（按实际语义填写）
  - `uploadInfo`: `any` — 参数（按实际语义填写）
  - `reason`: `string` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：记录根结果。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:694`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
obj:RecordRootResult({}, 0, 0, 0, "test")
```

### `RunNextMaterialNode`

`UGCResourceCopyTaskMgr:RunNextMaterialNode(batchId)`

- **参数**：
  - `batchId`: `number` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：运行下一个材质节点。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:721`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
obj:RunNextMaterialNode(0)
```

### `BuildEffectMaterialIdMap`

`UGCResourceCopyTaskMgr:BuildEffectMaterialIdMap(effectNode)`

- **参数**：
  - `effectNode`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`nil, "material_copy_failed"`；`materialIdMap, nil, copyCount`
- **说明**：构建特效材质ID地图。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:780`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
local ret = obj:BuildEffectMaterialIdMap(0)
```

### `CompleteEffectNode`

`UGCResourceCopyTaskMgr:CompleteEffectNode(batch, effectNode, uploadInfo)`

- **参数**：
  - `batch`: `table` — 批数据
  - `effectNode`: `any` — 参数（按实际语义填写）
  - `uploadInfo`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：完成特效节点。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:802`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
obj:CompleteEffectNode({}, 0, 0)
```

### `RunNextEffectNode`

`UGCResourceCopyTaskMgr:RunNextEffectNode(batchId)`

- **参数**：
  - `batchId`: `number` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：运行下一个特效节点。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:817`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
obj:RunNextEffectNode(0)
```

### `GetOrphanDependencyLogicIds`

`UGCResourceCopyTaskMgr:GetOrphanDependencyLogicIds(batch)`

- **参数**：
  - `batch`: `table` — 批数据
- **返回值**（源码返回表达式）：`logicIds`
- **说明**：获取孤立依赖逻辑ID列表。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:904`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
local ret = obj:GetOrphanDependencyLogicIds({})
```

### `FinishBatchResult`

`UGCResourceCopyTaskMgr:FinishBatchResult(batch)`

- **参数**：
  - `batch`: `table` — 批数据
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：完成批结果。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:916`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
obj:FinishBatchResult({})
```

### `FinishBatch`

`UGCResourceCopyTaskMgr:FinishBatch()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：完成批。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:932`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
obj:FinishBatch()
```

### `RemoveCreatedResourcesFromMap`

`UGCResourceCopyTaskMgr:RemoveCreatedResourcesFromMap(mapRef, logicIds)`

- **参数**：
  - `mapRef`: `any` — 参数（按实际语义填写）
  - `logicIds`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：移除已创建资源从地图。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:968`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
obj:RemoveCreatedResourcesFromMap(0, 0)
```

### `CancelActiveBatch`

`UGCResourceCopyTaskMgr:CancelActiveBatch(reason)`

- **参数**：
  - `reason`: `string` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`self:CancelPendingPlan(reason)`；`true`
- **说明**：取消活动批。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:984`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
local ret = obj:CancelActiveBatch("test")
```

### `StartCopyPlan`

`UGCResourceCopyTaskMgr:StartCopyPlan(planId, callback)`

- **参数**：
  - `planId`: `number` — 参数（按实际语义填写）
  - `callback`: `function` — 回调函数
- **返回值**（源码返回表达式）：`false`；`false`；`true`
- **说明**：开始复制计划。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:1027`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
local ret = obj:StartCopyPlan(0, function(...) end)
```

### `StartCopyResources`

`UGCResourceCopyTaskMgr:StartCopyResources(resources, callback)`

- **参数**：
  - `resources`: `any` — 参数（按实际语义填写）
  - `callback`: `function` — 回调函数
- **返回值**（源码返回表达式）：`accepted`；`UGCResourceCopyTaskMgr`
- **说明**：开始复制资源。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceCopyTaskMgr.lua:1063`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceCopyTaskMgr")
local ret = obj:StartCopyResources(0, function(...) end)
```

