# UnloadedChunkMutationMgr — 未加载区块变更管理器

> realG 类：`UGCClassList.UnloadedChunkMutationMgr`；源码：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua`。
> 处理未加载区块上的变更：实体生成/删除、快照/票据、区块结算与存档回放。

> ⚠️ 区块流式加载内部状态机；除非在做未加载区块/存档兼容调试，否则不要直接调用。

## 获取/构造

该类实现了 `GetInst`，用单例获取：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
```

## 属性/字段

以下字段由源码中 `self.<字段> = ...` 赋值提取；类型按赋值表达式推断（`any` 表示无法从源码直接确定）。

| 字段 | 类型 | 说明 | 源码行 |
| --- | --- | --- | --- |
| `settleGeneration` | `any` | 结算代 | 132 |
| `pendingSettleChunks` | `table` | 待处理结算区块 | 133 |
| `pendingSpawnChunks` | `table` | 待处理生成区块 | 134 |
| `pendingMutationChunks` | `table` | 待处理变更区块 | 135 |
| `deferredSpawn` | `table` | 延迟生成 | 136 |
| `settleSavedChunks` | `table` | 结算已保存区块 | 137 |
| `settlementBatches` | `table` | 结算批 | 138 |
| `readySpawnChunks` | `table` | 就绪生成区块 | 139 |
| `settlementSaveBlocked` | `table` | 结算保存阻塞 | 140 |
| `settlementLastResults` | `table` | 结算最后一个结果 | 141 |
| `tickets` | `table` | 票据 | 142 |
| `snaps` | `table` | 快照 | 143 |
| `chunkIds` | `table` | 区块ID列表 | 144 |
| `dirtyRegions` | `table` | 脏区域 | 145 |
| `regionLoadFailures` | `table` | 区域加载失败 | 146 |
| `abortedThisSession` | `table` | 已中止此会话 | 147 |
| `sessionConsumed` | `table` | 会话已消费 | 148 |
| `pendingConsume` | `table` | 待处理消费 | 149 |
| `loaded` | `boolean` | 已加载 | 150 |
| `loadedMapId` | `any` | 已加载地图ID | 151 |
| `pendingMapReplay` | `any` | 待处理地图回放 | 152 |
| `nextSeq` | `number` | 下一个序号 | 153 |
| `pendingOverlayNodes` | `table` | 待处理覆盖节点 | 154 |
| `pendingOverlayScheduled` | `boolean` | 待处理覆盖已调度 | 155 |
| `pendingOverlayGen` | `any` | 待处理覆盖生成 | 156 |
| `applyingSpawn` | `boolean` | 正在应用生成 | 157 |
| `spawnGuard` | `table` | 生成保护 | 158 |
| `spawnCreationBlocks` | `table` | 生成创建方块 | 159 |
| `spawnInitializationRepairs` | `table` | 生成初始化修复 | 160 |
| `retryingSpawn` | `boolean` | 重试生成 | 161 |
| `selectedSpawnRefresh` | `any` | 选中生成刷新 | 162 |
| `selectedSpawnRefreshErrorGeneration` | `any` | 选中生成刷新错误代 | 163 |
| `homeChunk` | `table` | 归属区块 | 164 |
| `relocationArchives` | `table` | 重定位存档 | 165 |
| `pendingRelocationCaptures` | `table` | 待处理重定位捕获 | 166 |
| `nextRelocationArchiveSeq` | `number` | 下一个重定位存档序号 | 167 |
| `knownSnaps` | `table` | 已知快照 | 168 |
| `manifestSnapRefs` | `table` | 清单快照引用 | 169 |
| `foreignMapWorksets` | `table` | 外部地图工作集 | 170 |
| `runtimeDiverged` | `boolean` | 运行时分叉 | 171 |
| `recordingMapId` | `any` | 记录地图ID | 190 |
| `cachedOwid` | `any` | 缓存世界ID | 1557 |
| `cachedMapId` | `any` | 缓存地图ID | 1603 |
| `switchingMapContext` | `boolean` | 切换地图上下文 | 2177 |
| `mapContextGeneration` | `any` | 地图上下文代 | 2244 |
| `mapContextEvent` | `any` | 地图上下文事件 | 2249 |
| `leaveFlushed` | `any` | 离开已刷新 | 3095 |
| `_flushingLeave` | `boolean` | 刷新中离开 | 3170 |

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`GetInst`](#getinst) | `isNotCreate` | 获取该管理器单例（`UGCGetInst` 内部调用） |
| [`Init`](#init) | `—` | 初始化实例状态（构造/进入世界时调用） |
| [`ResetState`](#resetstate) | `—` | 重置未加载区块变更管理器的全部运行时状态 |
| [`FlushPendingOverlayTree`](#flushpendingoverlaytree) | `—` | 刷新待处理覆盖树 |
| [`ScheduleOverlayTree`](#scheduleoverlaytree) | `node, propertyTargetChanged` | 调度覆盖树 |
| [`GetNumericInstanceId`](#getnumericinstanceid) | `node` | 获取数值实例ID |
| [`GetSceneNodeObjType`](#getscenenodeobjtype) | `node` | 获取场景节点对象类型 |
| [`IsSupportedSceneObjType`](#issupportedsceneobjtype) | `objType` | 判断是否支持场景对象类型 |
| [`IsWorldSceneActorNode`](#isworldsceneactornode) | `node` | 判断是否世界场景角色节点 |
| [`IsWorldSceneChunkNode`](#isworldscenechunknode) | `node` | 判断是否世界场景区块节点 |
| [`ShouldHandleSceneTreeEdit`](#shouldhandlescenetreeedit) | `node, project` | 判断是否应该处理场景树编辑 |
| [`FinishInitialPlacementWrite`](#finishinitialplacementwrite) | `placement, final` | 完成初始放置写入 |
| [`HandleUiPropertyWrite`](#handleuipropertywrite) | `node` | 处理界面属性写入 |
| [`ReadMobShowName`](#readmobshowname) | `node, go, snap` | 读取生物显示名称 |
| [`ApplyMobTreeName`](#applymobtreename) | `actor, nickName, node, go, snap` | 应用生物树名称 |
| [`HandleRename`](#handlerename) | `node` | 处理重命名 |
| [`HandleCreateFromNode`](#handlecreatefromnode) | `project, node` | 处理创建从节点 |
| [`SetTreeWorldPosition`](#settreeworldposition) | `node, x, y, z` | 设置树世界位置 |
| [`EnsureCreatedLiveOrSpawn`](#ensurecreatedliveorspawn) | `project, node, bRetainId, inprefab, isDef, itemid, mobDefId, isCopyRotation, parent` | 确保已创建实时或生成 |
| [`ApplyTableMobDefToNode`](#applytablemobdeftonode) | `node, cfgId, project` | 应用表生物定义到节点 |
| [`FindLiveActor`](#findliveactor) | `id` | 查找实时角色 |
| [`GetTreeWorldYaw`](#gettreeworldyaw) | `node` | 获取树世界偏航角 |
| [`WorldToLocalOnParent`](#worldtolocalonparent) | `parent, wx, wy, wz` | 世界到本地处理父 |
| [`PreserveWorldAsLocal`](#preserveworldaslocal) | `node, worldPos, parent` | 保留世界作为本地 |
| [`HandleReparent`](#handlereparent) | `node, oldCx, oldCz` | 处理重设父级 |
| [`HandleGroupNodes`](#handlegroupnodes) | `project, nodes, ignores` | 处理分组节点 |
| [`HandleUnGroupNode`](#handleungroupnode) | `project, nodes, bRetainParent` | 处理未分组节点 |
| [`HandleReGroupNode`](#handleregroupnode) | `project, emptyNode, childNodes, parentId, index` | 处理重新分组节点 |
| [`ChunkDivRegion`](#chunkdivregion) | `x` | 区块划分区域 |
| [`ChunkKey`](#chunkkey) | `cx, cz` | 区块键 |
| [`BlockToCm`](#blocktocm) | `block` | 方块到厘米 |
| [`CoordDivSection`](#coorddivsection) | `cm` | 坐标划分段 |
| [`GetTreeRootEntity`](#gettreerootentity) | `node` | 获取树根实体 |
| [`GetTreeWorldPos`](#gettreeworldpos) | `node` | 获取树世界位置 |
| [`GetTreeNavigationPos`](#gettreenavigationpos) | `node, project` | 获取树导航位置 |
| [`GetTicket`](#getticket) | `id` | 获取票据 |
| [`GetOwid`](#getowid) | `—` | 获取世界ID |
| [`GetCurrentMapId`](#getcurrentmapid) | `—` | 获取当前地图ID |
| [`GetMapId`](#getmapid) | `—` | 获取地图ID |
| [`GetRootDir`](#getrootdir) | `—` | 获取根目录 |
| [`OpToHot`](#optohot) | `op` | 操作到热数据 |
| [`GetNativeActorMgr`](#getnativeactormgr) | `—` | 获取原生角色管理器 |
| [`GetNativeHot`](#getnativehot) | `—` | 获取原生热数据 |
| [`HotAvailable`](#hotavailable) | `—` | 热数据可用 |
| [`GetKnownNodeMapId`](#getknownnodemapid) | `node` | 获取已知节点地图ID |
| [`GetNodeMutationContext`](#getnodemutationcontext) | `node, project` | 获取节点变更上下文 |
| [`OnActorCrossedChunk`](#onactorcrossedchunk) | `id, mapId, fromCx, fromCz, toCx, toCz` | 处理角色跨越区块 |
| [`OnSceneTreeTransformApplied`](#onscenetreetransformapplied) | `id` | 处理场景树变换Applied |
| [`StashFailedMapWorksets`](#stashfailedmapworksets) | `—` | 暂存失败地图工作集 |
| [`RetryFailedMapWorksets`](#retryfailedmapworksets) | `owid, mapId` | 重试失败地图工作集 |
| [`FlushForeignMapWorksets`](#flushforeignmapworksets) | `onlyMapId` | 刷新外部地图工作集 |
| [`EnsureCurrentMapContext`](#ensurecurrentmapcontext) | `—` | 确保当前地图上下文 |
| [`UnregisterMapContextEvent`](#unregistermapcontextevent) | `—` | 注销地图上下文事件 |
| [`ScheduleMapContextReplay`](#schedulemapcontextreplay) | `—` | 调度地图上下文回放 |
| [`RegisterMapContextEvent`](#registermapcontextevent) | `—` | 注册地图上下文事件 |
| [`GetActorChunkFlags`](#getactorchunkflags) | `cx, cz` | 获取角色区块标志 |
| [`ClearNativeState`](#clearnativestate) | `—` | 清空原生状态 |
| [`RememberChunkId`](#rememberchunkid) | `cx, cz, id` | 记住区块ID |
| [`ForgetChunkId`](#forgetchunkid) | `cx, cz, id` | 遗忘区块ID |
| [`CaptureHomeChunkFromNode`](#capturehomechunkfromnode) | `node` | 捕获归属区块从节点 |
| [`GetHomeChunk`](#gethomechunk) | `id` | 获取归属区块 |
| [`SyncHotGhostDelete`](#synchotghostdelete) | `cx, cz, id` | 同步热数据幽灵删除 |
| [`TicketGhosts`](#ticketghosts) | `ticket` | 票据幽灵 |
| [`HasTicketGhost`](#hasticketghost) | `ticket, cx, cz` | 判断是否有票据幽灵 |
| [`AttachArchiveGhost`](#attacharchiveghost) | `ticket, id, homeCx, homeCz, newCx, newCz` | 附加存档幽灵 |
| [`TearArchiveGhost`](#teararchiveghost) | `ticket, id, cx, cz` | 拆除存档幽灵 |
| [`MarkDirtyRegion`](#markdirtyregion) | `cx, cz` | 标记脏区域 |
| [`MarkPendingConsume`](#markpendingconsume) | `cx, cz, id, retainedBy` | 标记待处理消费 |
| [`RebuildHotTable`](#rebuildhottable) | `—` | 重建热数据表 |
| [`RememberSnapPath`](#remembersnappath) | `snapPath` | 记住快照路径 |
| [`PruneRegionSnaps`](#pruneregionsnaps) | `rkey, referenced, removeDir, root` | 清理区域快照 |
| [`LoadSnapFile`](#loadsnapfile) | `relPath` | 加载快照文件 |
| [`LoadRegionFile`](#loadregionfile) | `fileName` | 加载区域文件 |
| [`LoadFromDisk`](#loadfromdisk) | `—` | 加载从磁盘 |
| [`OnEnterWorld`](#onenterworld) | `wid` | 处理进入世界 |
| [`OnLeaveWorld`](#onleaveworld) | `—` | 处理离开世界 |
| [`FlushForLeave`](#flushforleave) | `—` | 刷新用于离开 |
| [`ToRunMode`](#torunmode) | `—` | 到运行模式 |
| [`OnToEditLeave`](#ontoeditleave) | `—` | 处理到编辑离开 |
| [`ToEditMode`](#toeditmode) | `—` | 到编辑模式 |
| [`ClassifySceneObject`](#classifysceneobject) | `id, wx, wz` | 分类场景对象 |
| [`IsScenePrefabProject`](#issceneprefabproject) | `node` | 判断是否场景预制体项目 |
| [`IsPrefabEditContext`](#isprefabeditcontext) | `project, node` | 判断是否预制体编辑上下文 |
| [`SerializeSceneNode`](#serializescenenode) | `node` | 序列化场景节点 |
| [`AssignSnapPath`](#assignsnappath) | `id, ticket` | 分配快照路径 |
| [`RememberSpawnParent`](#rememberspawnparent) | `ticket, node` | 记住生成父 |
| [`SyncHotUpsert`](#synchotupsert) | `cx, cz, id, op` | 同步热数据更新插入 |
| [`RecordOverlayTree`](#recordoverlaytree) | `node, propertyTargetChanged` | 记录覆盖树 |
| [`GetTicketChunk`](#getticketchunk) | `node` | 获取票据区块 |
| [`ClassifyNode`](#classifynode) | `node` | 分类节点 |
| [`IsActorChunkLoadedAt`](#isactorchunkloadedat) | `wxCm, wzCm` | 判断是否角色区块已加载在 |
| [`RelocateTicketChunk`](#relocateticketchunk) | `existing, id, cx, cz` | 重定位票据区块 |
| [`IsPendingSpawn`](#ispendingspawn) | `id` | 判断是否待处理生成 |
| [`CollectArchiveState`](#collectarchivestate) | `node, out, covered` | 收集存档状态 |
| [`TicketSaysInArchive`](#ticketsaysinarchive) | `id` | 票据表示在存档 |
| [`DropTicket`](#dropticket) | `id` | 丢弃票据 |
| [`RebindResetSubtree`](#rebindresetsubtree) | `project, oldRoot, newRoot` | 重绑定重置子树 |
| [`CollectInstanceIds`](#collectinstanceids) | `node, out` | 收集实例ID列表 |
| [`AllocWorldInstanceId`](#allocworldinstanceid) | `—` | 分配世界实例ID |
| [`NodeHasInstanceParam`](#nodehasinstanceparam) | `node` | 节点判断是否有实例参数 |
| [`EnsureNodeInstanceId`](#ensurenodeinstanceid) | `node, project` | 确保节点实例ID |
| [`AssignMissingInstanceIds`](#assignmissinginstanceids) | `node, project` | 分配缺失实例ID列表 |
| [`FindSceneNodeById`](#findscenenodebyid) | `id` | 查找场景节点按ID |
| [`LoadPrefabRootData`](#loadprefabrootdata) | `resId` | 加载预制体根数据 |
| [`RecordOverlayPrefab`](#recordoverlayprefab) | `node, resId, cx, cz` | 记录覆盖预制体 |
| [`DiscardTargetPreparation`](#discardtargetpreparation) | `id, ticket` | 丢弃目标准备 |
| [`RecordDelete`](#recorddelete) | `id, cx, cz` | 记录删除 |
| [`RecordSpawn`](#recordspawn) | `node, cx, cz` | 记录生成 |
| [`RecordDeleteSubtree`](#recorddeletesubtree) | `node` | 记录删除子树 |
| [`RestoreAfterUnconsumedDelete`](#restoreafterunconsumeddelete) | `id, node` | 恢复之后未消费删除 |
| [`HandleRevokeDeleteNode`](#handlerevokedeletenode) | `node` | 处理撤销删除节点 |
| [`RecordPrefabReferSync`](#recordprefabrefersync) | `oldState, newRoot, resId, project, opts` | 记录预制体引用同步 |
| [`ApplyIfPending`](#applyifpending) | `id` | 应用如果待处理 |
| [`ConsumeOne`](#consumeone) | `id, tearDisk, deferFlush` | 消费单个 |
| [`ApplyUnloadedChunkOverlay`](#applyunloadedchunkoverlay) | `objId` | 应用未加载区块覆盖 |
| [`OnUnloadedMutationAbortLoad`](#onunloadedmutationabortload) | `objId` | 处理未加载变更中止加载 |
| [`TargetParentId`](#targetparentid) | `node, ticket` | 目标父ID |
| [`ActorHasTargetParent`](#actorhastargetparent) | `id, parentId` | 角色判断是否有目标父 |
| [`ActorDelayReady`](#actordelayready) | `id` | 角色延迟就绪 |
| [`ActorAncestorsReady`](#actorancestorsready) | `id` | 角色祖先就绪 |
| [`AttachTargetActor`](#attachtargetactor) | `id, parentId, node, snap, values` | 附加目标角色 |
| [`ShouldMaterializeChild`](#shouldmaterializechild) | `id, ownerId, owner` | 判断是否应该实体化子 |
| [`SpawnInitializationReady`](#spawninitializationready) | `id, target, ownerId` | 生成初始化就绪 |
| [`EnsureSpawnInitialization`](#ensurespawninitialization) | `id, node, snap, ownerId, owner` | 确保生成初始化 |
| [`IsTargetReady`](#istargetready) | `id` | 判断是否目标就绪 |
| [`IsTargetMaterialized`](#istargetmaterialized) | `id` | 判断是否目标实体化 |
| [`QueueSelectedSpawnRefresh`](#queueselectedspawnrefresh) | `id` | 队列选中生成刷新 |
| [`FlushSelectedSpawnRefresh`](#flushselectedspawnrefresh) | `—` | 刷新选中生成刷新 |
| [`SpawnOne`](#spawnone) | `id` | 生成单个 |
| [`MarkSnapshotRetainedDeletes`](#marksnapshotretaineddeletes) | `ownerId` | 标记快照保留删除 |
| [`ReconcileRetainedIds`](#reconcileretainedids) | `cx, cz` | 协调保留ID列表 |
| [`SnapContainsInstance`](#snapcontainsinstance) | `snap, id, depth` | 快照包含实例 |
| [`DeleteKeptByNewerSnap`](#deletekeptbynewersnap) | `id, ticket` | 删除保留按更新快照 |
| [`DeleteBlockedByOldSnap`](#deleteblockedbyoldsnap) | `id, eligible, cx, cz` | 删除阻塞按旧快照 |
| [`SettleLoadedChunkTickets`](#settleloadedchunktickets) | `cx, cz, finalPass` | 结算已加载区块票据 |
| [`HasUnsettledChunkDelete`](#hasunsettledchunkdelete) | `cx, cz` | 判断是否有未结算区块删除 |
| [`ScheduleLoadedChunkSettlement`](#scheduleloadedchunksettlement) | `cx, cz` | 调度已加载区块结算 |
| [`SettlementBatchCurrent`](#settlementbatchcurrent) | `batch` | 结算批当前 |
| [`HasSettlementReceipt`](#hassettlementreceipt) | `cx, cz, id` | 判断是否有结算回执 |
| [`BuildSettlementBatch`](#buildsettlementbatch) | `cx, cz, kind` | 构建结算批 |
| [`RetireSettlementPreparation`](#retiresettlementpreparation) | `batch` | 回收结算准备 |
| [`FreezeSettlementBatch`](#freezesettlementbatch) | `cx, cz, token, kind` | 冻结结算批 |
| [`IsSpawnInSettlementBatch`](#isspawninsettlementbatch) | `cx, cz, id` | 判断是否生成在结算批 |
| [`PrepareLateSpawn`](#preparelatespawn) | `cx, cz, id` | 准备延迟生成 |
| [`TryRequestSettlementSave`](#tryrequestsettlementsave) | `cx, cz` | 尝试请求结算保存 |
| [`IsLateMutationReady`](#islatemutationready) | `id, ticket` | 判断是否延迟变更就绪 |
| [`ScheduleLateMutationSettlement`](#schedulelatemutationsettlement) | `cx, cz` | 调度延迟变更结算 |
| [`HasIncompleteSpawn`](#hasincompletespawn) | `cx, cz` | 判断是否有未完成生成 |
| [`ResumeSpawnConfirmation`](#resumespawnconfirmation) | `cx, cz, previousKey` | 恢复生成确认 |
| [`ScheduleSpawnRetry`](#schedulespawnretry) | `cx, cz` | 调度生成重试 |
| [`OnActorChunkLoaded`](#onactorchunkloaded) | `cx, cz, saveToken` | 处理角色区块已加载 |
| [`ConsumeIds`](#consumeids) | `cx, cz, tearDisk, ids` | 消费ID列表 |
| [`FlushDirtyRegions`](#flushdirtyregions) | `skipForeign` | 刷新脏区域 |
| [`OnUnloadedMutationActorChunkSaved`](#onunloadedmutationactorchunksaved) | `mapId, cx, cz, ok, saveToken` | 处理未加载变更角色区块已保存 |
| [`OnUnloadedMutationRuntimeConsumed`](#onunloadedmutationruntimeconsumed) | `cx, cz, saveToken` | 处理未加载变更运行时已消费 |

## 方法详情

### `GetInst`

`UnloadedChunkMutationMgr:GetInst(isNotCreate)`

- **参数**：
  - `isNotCreate`: `boolean` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`instance`；`instance`
- **说明**：获取该管理器单例（`UGCGetInst` 内部调用）。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:115`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:GetInst(false)
```

### `Init`

`UnloadedChunkMutationMgr:Init()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：初始化实例状态（构造/进入世界时调用）。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:127`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:Init()
```

### `ResetState`

`UnloadedChunkMutationMgr:ResetState()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：重置未加载区块变更管理器的全部运行时状态。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:131`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:ResetState()
```

### `FlushPendingOverlayTree`

`UnloadedChunkMutationMgr:FlushPendingOverlayTree()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：刷新待处理覆盖树。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:176`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:FlushPendingOverlayTree()
```

### `ScheduleOverlayTree`

`UnloadedChunkMutationMgr:ScheduleOverlayTree(node, propertyTargetChanged)`

- **参数**：
  - `node`: `table` — 节点
  - `propertyTargetChanged`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false`；`context:ScheduleOverlayTree(node, propertyTargetChanged)`；`self:RecordOverlayTree(node, propertyTargetChanged)`
- **说明**：调度覆盖树。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:209`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:ScheduleOverlayTree({}, 0)
```

### `GetNumericInstanceId`

`UnloadedChunkMutationMgr:GetNumericInstanceId(node)`

- **参数**：
  - `node`: `table` — 节点
- **返回值**（源码返回表达式）：`nil`；`nil`；`nil`
- **说明**：获取数值实例ID。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:283`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:GetNumericInstanceId({})
```

### `GetSceneNodeObjType`

`UnloadedChunkMutationMgr:GetSceneNodeObjType(node)`

- **参数**：
  - `node`: `table` — 节点
- **返回值**（源码返回表达式）：`nil`；`objType`；`prefab.classType`
- **说明**：获取场景节点对象类型。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:301`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:GetSceneNodeObjType({})
```

### `IsSupportedSceneObjType`

`UnloadedChunkMutationMgr:IsSupportedSceneObjType(objType)`

- **参数**：
  - `objType`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false`；`true`；`false`
- **说明**：判断是否支持场景对象类型。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:340`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:IsSupportedSceneObjType(0)
```

### `IsWorldSceneActorNode`

`UnloadedChunkMutationMgr:IsWorldSceneActorNode(node)`

- **参数**：
  - `node`: `table` — 节点
- **返回值**（源码返回表达式）：`self:IsSupportedSceneObjType(self:GetSceneNodeObjType(node))`
- **说明**：判断是否世界场景角色节点。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:354`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:IsWorldSceneActorNode({})
```

### `IsWorldSceneChunkNode`

`UnloadedChunkMutationMgr:IsWorldSceneChunkNode(node)`

- **参数**：
  - `node`: `table` — 节点
- **返回值**（源码返回表达式）：`self:IsWorldSceneActorNode(node)`
- **说明**：判断是否世界场景区块节点。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:358`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:IsWorldSceneChunkNode({})
```

### `ShouldHandleSceneTreeEdit`

`UnloadedChunkMutationMgr:ShouldHandleSceneTreeEdit(node, project)`

- **参数**：
  - `node`: `table` — 节点
  - `project`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false`；`false`；`self:IsWorldSceneActorNode(node) == true`
- **说明**：判断是否应该处理场景树编辑。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:362`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:ShouldHandleSceneTreeEdit({}, 0)
```

### `FinishInitialPlacementWrite`

`UnloadedChunkMutationMgr:FinishInitialPlacementWrite(placement, final)`

- **参数**：
  - `placement`: `any` — 参数（按实际语义填写）
  - `final`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：完成初始放置写入。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:391`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:FinishInitialPlacementWrite(0, 0)
```

### `HandleUiPropertyWrite`

`UnloadedChunkMutationMgr:HandleUiPropertyWrite(node)`

- **参数**：
  - `node`: `table` — 节点
- **返回值**（源码返回表达式）：`false`；`false`；`false`
- **说明**：处理界面属性写入。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:430`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:HandleUiPropertyWrite({})
```

### `ReadMobShowName`

`UnloadedChunkMutationMgr:ReadMobShowName(node, go, snap)`

- **参数**：
  - `node`: `table` — 节点
  - `go`: `any` — 参数（按实际语义填写）
  - `snap`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`nil`；`fromValue(v.value)`；`nil`
- **说明**：读取生物显示名称。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:476`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:ReadMobShowName({}, 0, 0)
```

### `ApplyMobTreeName`

`UnloadedChunkMutationMgr:ApplyMobTreeName(actor, nickName, node, go, snap)`

- **参数**：
  - `actor`: `any` — 参数（按实际语义填写）
  - `nickName`: `any` — 参数（按实际语义填写）
  - `node`: `table` — 节点
  - `go`: `any` — 参数（按实际语义填写）
  - `snap`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：应用生物树名称。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:561`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:ApplyMobTreeName(0, 0, {}, 0, 0)
```

### `HandleRename`

`UnloadedChunkMutationMgr:HandleRename(node)`

- **参数**：
  - `node`: `table` — 节点
- **返回值**（源码返回表达式）：`false`；`false`；`false`
- **说明**：处理重命名。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:573`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:HandleRename({})
```

### `HandleCreateFromNode`

`UnloadedChunkMutationMgr:HandleCreateFromNode(project, node)`

- **参数**：
  - `project`: `any` — 参数（按实际语义填写）
  - `node`: `table` — 节点
- **返回值**（源码返回表达式）：`false`；`false`；`false`
- **说明**：处理创建从节点。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:606`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:HandleCreateFromNode(0, {})
```

### `SetTreeWorldPosition`

`UnloadedChunkMutationMgr:SetTreeWorldPosition(node, x, y, z)`

- **参数**：
  - `node`: `table` — 节点
  - `x`: `number` — X 坐标
  - `y`: `number` — Y 坐标
  - `z`: `number` — Z 坐标
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：设置树世界位置。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:647`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:SetTreeWorldPosition({}, 0, 0, 0)
```

### `EnsureCreatedLiveOrSpawn`

`UnloadedChunkMutationMgr:EnsureCreatedLiveOrSpawn(project, node, bRetainId, inprefab, isDef, itemid, mobDefId, isCopyRotation, parent)`

- **参数**：
  - `project`: `any` — 参数（按实际语义填写）
  - `node`: `table` — 节点
  - `bRetainId`: `number` — 参数（按实际语义填写）
  - `inprefab`: `any` — 参数（按实际语义填写）
  - `isDef`: `boolean` — 参数（按实际语义填写）
  - `itemid`: `number` — 参数（按实际语义填写）
  - `mobDefId`: `number` — 参数（按实际语义填写）
  - `isCopyRotation`: `boolean` — 参数（按实际语义填写）
  - `parent`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false, "scene node is unavailable"`；`true, "spawn"`；`true, "live"`
- **说明**：确保已创建实时或生成。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:673`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:EnsureCreatedLiveOrSpawn(0, {}, 0, 0, false, 0, 0, false, 0)
```

### `ApplyTableMobDefToNode`

`UnloadedChunkMutationMgr:ApplyTableMobDefToNode(node, cfgId, project)`

- **参数**：
  - `node`: `table` — 节点
  - `cfgId`: `number` — 参数（按实际语义填写）
  - `project`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false`；`true`；`false`
- **说明**：应用表生物定义到节点。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:689`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:ApplyTableMobDefToNode({}, 0, 0)
```

### `FindLiveActor`

`UnloadedChunkMutationMgr:FindLiveActor(id)`

- **参数**：
  - `id`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`nil`；`actorMgr:findActorByWID(id)`；`nil`
- **说明**：查找实时角色。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:729`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:FindLiveActor(0)
```

### `GetTreeWorldYaw`

`UnloadedChunkMutationMgr:GetTreeWorldYaw(node)`

- **参数**：
  - `node`: `table` — 节点
- **返回值**（源码返回表达式）：`0`；`yaw`
- **说明**：获取树世界偏航角。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:745`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:GetTreeWorldYaw({})
```

### `WorldToLocalOnParent`

`UnloadedChunkMutationMgr:WorldToLocalOnParent(parent, wx, wy, wz)`

- **参数**：
  - `parent`: `any` — 参数（按实际语义填写）
  - `wx`: `any` — 参数（按实际语义填写）
  - `wy`: `any` — 参数（按实际语义填写）
  - `wz`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`wx, wy, wz`；`wx, wy, wz`；`lx, dy, lz`
- **说明**：世界到本地处理父。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:776`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:WorldToLocalOnParent(0, 0, 0, 0)
```

### `PreserveWorldAsLocal`

`UnloadedChunkMutationMgr:PreserveWorldAsLocal(node, worldPos, parent)`

- **参数**：
  - `node`: `table` — 节点
  - `worldPos`: `any` — 参数（按实际语义填写）
  - `parent`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：保留世界作为本地。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:804`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:PreserveWorldAsLocal({}, 0, 0)
```

### `HandleReparent`

`UnloadedChunkMutationMgr:HandleReparent(node, oldCx, oldCz)`

- **参数**：
  - `node`: `table` — 节点
  - `oldCx`: `number` — 参数（按实际语义填写）
  - `oldCz`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false`；`false`；`false`
- **说明**：处理重设父级。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:816`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:HandleReparent({}, 0, 0)
```

### `HandleGroupNodes`

`UnloadedChunkMutationMgr:HandleGroupNodes(project, nodes, ignores)`

- **参数**：
  - `project`: `any` — 参数（按实际语义填写）
  - `nodes`: `any` — 参数（按实际语义填写）
  - `ignores`: `boolean` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`nil, false`；`nil, true`；`(a.SortInTree or 0) < (b.SortInTree or 0)`
- **说明**：处理分组节点。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:865`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:HandleGroupNodes(0, 0, false)
```

### `HandleUnGroupNode`

`UnloadedChunkMutationMgr:HandleUnGroupNode(project, nodes, bRetainParent)`

- **参数**：
  - `project`: `any` — 参数（按实际语义填写）
  - `nodes`: `any` — 参数（按实际语义填写）
  - `bRetainParent`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`nil, false`；`nil, false`；`nil, false`
- **说明**：处理未分组节点。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:991`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:HandleUnGroupNode(0, 0, 0)
```

### `HandleReGroupNode`

`UnloadedChunkMutationMgr:HandleReGroupNode(project, emptyNode, childNodes, parentId, index)`

- **参数**：
  - `project`: `any` — 参数（按实际语义填写）
  - `emptyNode`: `any` — 参数（按实际语义填写）
  - `childNodes`: `any` — 参数（按实际语义填写）
  - `parentId`: `number` — 参数（按实际语义填写）
  - `index`: `number` — 下标/序号
- **返回值**（源码返回表达式）：`false`；`false`；`false`
- **说明**：处理重新分组节点。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:1092`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:HandleReGroupNode(0, 0, 0, 0, 0)
```

### `ChunkDivRegion`

`UnloadedChunkMutationMgr:ChunkDivRegion(x)`

- **参数**：
  - `x`: `number` — X 坐标
- **返回值**（源码返回表达式）：`n - 1`；`n`
- **说明**：区块划分区域。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:1211`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:ChunkDivRegion(0)
```

### `ChunkKey`

`UnloadedChunkMutationMgr:ChunkKey(cx, cz)`

- **参数**：
  - `cx`: `number` — 参数（按实际语义填写）
  - `cz`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`tostring(cx) .. "_" .. tostring(cz)`
- **说明**：区块键。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:1221`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:ChunkKey(0, 0)
```

### `BlockToCm`

`UnloadedChunkMutationMgr:BlockToCm(block)`

- **参数**：
  - `block`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`math.floor((tonumber(block) or 0) * 100 + 0.5)`
- **说明**：方块到厘米。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:1225`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:BlockToCm(0)
```

### `CoordDivSection`

`UnloadedChunkMutationMgr:CoordDivSection(cm)`

- **参数**：
  - `cm`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`n - 1`；`n`
- **说明**：坐标划分段。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:1229`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:CoordDivSection(0)
```

### `GetTreeRootEntity`

`UnloadedChunkMutationMgr:GetTreeRootEntity(node)`

- **参数**：
  - `node`: `table` — 节点
- **返回值**（源码返回表达式）：`nil`；`cur`；`cur`
- **说明**：获取树根实体。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:1303`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:GetTreeRootEntity({})
```

### `GetTreeWorldPos`

`UnloadedChunkMutationMgr:GetTreeWorldPos(node)`

- **参数**：
  - `node`: `table` — 节点
- **返回值**（源码返回表达式）：`nil`；`{`
- **说明**：获取树世界位置。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:1386`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:GetTreeWorldPos({})
```

### `GetTreeNavigationPos`

`UnloadedChunkMutationMgr:GetTreeNavigationPos(node, project)`

- **参数**：
  - `node`: `table` — 节点
  - `project`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`nil`；`nil`；`nil`
- **说明**：获取树导航位置。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:1431`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:GetTreeNavigationPos({}, 0)
```

### `GetTicket`

`UnloadedChunkMutationMgr:GetTicket(id)`

- **参数**：
  - `id`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`nil`；`self.tickets[id]`
- **说明**：获取票据。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:1529`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:GetTicket(0)
```

### `GetOwid`

`UnloadedChunkMutationMgr:GetOwid()`

- **参数**：无
- **返回值**（源码返回表达式）：`self.cachedOwid`；`self.cachedOwid`；`ugc:GetCurOwid()`
- **说明**：获取世界ID。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:1539`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:GetOwid()
```

### `GetCurrentMapId`

`UnloadedChunkMutationMgr:GetCurrentMapId()`

- **参数**：无
- **返回值**（源码返回表达式）：`id`；`CurWorld:getCurMapID()`
- **说明**：获取当前地图ID。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:1573`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:GetCurrentMapId()
```

### `GetMapId`

`UnloadedChunkMutationMgr:GetMapId()`

- **参数**：无
- **返回值**（源码返回表达式）：`self.recordingMapId`；`self.loadedMapId`；`self.cachedMapId or 0`
- **说明**：获取地图ID。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:1587`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:GetMapId()
```

### `GetRootDir`

`UnloadedChunkMutationMgr:GetRootDir()`

- **参数**：无
- **返回值**（源码返回表达式）：`nil`；`"data/w" .. tostring(owid) .. "/unloaded_mutation/m" .. tostring(self:GetMapId()`
- **说明**：获取根目录。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:1611`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:GetRootDir()
```

### `OpToHot`

`UnloadedChunkMutationMgr:OpToHot(op)`

- **参数**：
  - `op`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`OP_DELETE`；`OP_SPAWN`；`OP_OVERLAY`
- **说明**：操作到热数据。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:1621`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:OpToHot(0)
```

### `GetNativeActorMgr`

`UnloadedChunkMutationMgr:GetNativeActorMgr()`

- **参数**：无
- **返回值**（源码返回表达式）：`nil`；`nil`；`nil`
- **说明**：获取原生角色管理器。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:1637`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:GetNativeActorMgr()
```

### `GetNativeHot`

`UnloadedChunkMutationMgr:GetNativeHot()`

- **参数**：无
- **返回值**（源码返回表达式）：`native and native:GetUnloadedMutationHot()`
- **说明**：获取原生热数据。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:1657`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:GetNativeHot()
```

### `HotAvailable`

`UnloadedChunkMutationMgr:HotAvailable()`

- **参数**：无
- **返回值**（源码返回表达式）：`self:GetNativeHot() ~= nil`
- **说明**：热数据可用。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:1663`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:HotAvailable()
```

### `GetKnownNodeMapId`

`UnloadedChunkMutationMgr:GetKnownNodeMapId(node)`

- **参数**：
  - `node`: `table` — 节点
- **返回值**（源码返回表达式）：`mapId`
- **说明**：获取已知节点地图ID。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:1667`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:GetKnownNodeMapId({})
```

### `GetNodeMutationContext`

`UnloadedChunkMutationMgr:GetNodeMutationContext(node, project)`

- **参数**：
  - `node`: `table` — 节点
  - `project`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`self`；`self`；`context`
- **说明**：获取节点变更上下文。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:1685`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:GetNodeMutationContext({}, 0)
```

### `OnActorCrossedChunk`

`UnloadedChunkMutationMgr:OnActorCrossedChunk(id, mapId, fromCx, fromCz, toCx, toCz)`

- **参数**：
  - `id`: `number` — 参数（按实际语义填写）
  - `mapId`: `number` — 地图 ID
  - `fromCx`: `number` — 参数（按实际语义填写）
  - `fromCz`: `number` — 参数（按实际语义填写）
  - `toCx`: `number` — 参数（按实际语义填写）
  - `toCz`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false`；`false`；`false`
- **说明**：处理角色跨越区块。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:1730`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:OnActorCrossedChunk(0, 0, 0, 0, 0, 0)
```

### `OnSceneTreeTransformApplied`

`UnloadedChunkMutationMgr:OnSceneTreeTransformApplied(id)`

- **参数**：
  - `id`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false`；`false`；`false`
- **说明**：处理场景树变换Applied。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:1944`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:OnSceneTreeTransformApplied(0)
```

### `StashFailedMapWorksets`

`UnloadedChunkMutationMgr:StashFailedMapWorksets()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：暂存失败地图工作集。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:2060`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:StashFailedMapWorksets()
```

### `RetryFailedMapWorksets`

`UnloadedChunkMutationMgr:RetryFailedMapWorksets(owid, mapId)`

- **参数**：
  - `owid`: `string` — 世界 ID
  - `mapId`: `number` — 地图 ID
- **返回值**（源码返回表达式）：`complete`
- **说明**：重试失败地图工作集。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:2095`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:RetryFailedMapWorksets("test", 0)
```

### `FlushForeignMapWorksets`

`UnloadedChunkMutationMgr:FlushForeignMapWorksets(onlyMapId)`

- **参数**：
  - `onlyMapId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`complete`
- **说明**：刷新外部地图工作集。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:2127`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:FlushForeignMapWorksets(0)
```

### `EnsureCurrentMapContext`

`UnloadedChunkMutationMgr:EnsureCurrentMapContext()`

- **参数**：无
- **返回值**（源码返回表达式）：`true`；`false`；`false`
- **说明**：确保当前地图上下文。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:2147`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:EnsureCurrentMapContext()
```

### `UnregisterMapContextEvent`

`UnloadedChunkMutationMgr:UnregisterMapContextEvent()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：注销地图上下文事件。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:2243`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:UnregisterMapContextEvent()
```

### `ScheduleMapContextReplay`

`UnloadedChunkMutationMgr:ScheduleMapContextReplay()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：调度地图上下文回放。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:2264`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:ScheduleMapContextReplay()
```

### `RegisterMapContextEvent`

`UnloadedChunkMutationMgr:RegisterMapContextEvent()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：注册地图上下文事件。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:2317`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:RegisterMapContextEvent()
```

### `GetActorChunkFlags`

`UnloadedChunkMutationMgr:GetActorChunkFlags(cx, cz)`

- **参数**：
  - `cx`: `number` — 参数（按实际语义填写）
  - `cz`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false, false`；`native:GetUnloadedMutationActorChunkFlags(cx, cz, false, false)`
- **说明**：获取角色区块标志。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:2335`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:GetActorChunkFlags(0, 0)
```

### `ClearNativeState`

`UnloadedChunkMutationMgr:ClearNativeState()`

- **参数**：无
- **返回值**（源码返回表达式）：`hot`
- **说明**：清空原生状态。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:2345`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:ClearNativeState()
```

### `RememberChunkId`

`UnloadedChunkMutationMgr:RememberChunkId(cx, cz, id)`

- **参数**：
  - `cx`: `number` — 参数（按实际语义填写）
  - `cz`: `number` — 参数（按实际语义填写）
  - `id`: `number` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：记住区块ID。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:2360`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:RememberChunkId(0, 0, 0)
```

### `ForgetChunkId`

`UnloadedChunkMutationMgr:ForgetChunkId(cx, cz, id)`

- **参数**：
  - `cx`: `number` — 参数（按实际语义填写）
  - `cz`: `number` — 参数（按实际语义填写）
  - `id`: `number` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：遗忘区块ID。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:2367`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:ForgetChunkId(0, 0, 0)
```

### `CaptureHomeChunkFromNode`

`UnloadedChunkMutationMgr:CaptureHomeChunkFromNode(node)`

- **参数**：
  - `node`: `table` — 节点
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：捕获归属区块从节点。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:2375`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:CaptureHomeChunkFromNode({})
```

### `GetHomeChunk`

`UnloadedChunkMutationMgr:GetHomeChunk(id)`

- **参数**：
  - `id`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`nil, nil`；`existing.archiveCx, existing.archiveCz`；`existing.cx, existing.cz`
- **说明**：获取归属区块。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:2404`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:GetHomeChunk(0)
```

### `SyncHotGhostDelete`

`UnloadedChunkMutationMgr:SyncHotGhostDelete(cx, cz, id)`

- **参数**：
  - `cx`: `number` — 参数（按实际语义填写）
  - `cz`: `number` — 参数（按实际语义填写）
  - `id`: `number` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：同步热数据幽灵删除。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:2430`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:SyncHotGhostDelete(0, 0, 0)
```

### `TicketGhosts`

`UnloadedChunkMutationMgr:TicketGhosts(ticket)`

- **参数**：
  - `ticket`: `table` — 票据
- **返回值**（源码返回表达式）：`ticket.archiveGhosts`；`{`；`{}`
- **说明**：票据幽灵。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:2442`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:TicketGhosts({})
```

### `HasTicketGhost`

`UnloadedChunkMutationMgr:HasTicketGhost(ticket, cx, cz)`

- **参数**：
  - `ticket`: `table` — 票据
  - `cx`: `number` — 参数（按实际语义填写）
  - `cz`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`true`；`false`
- **说明**：判断是否有票据幽灵。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:2459`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:HasTicketGhost({}, 0, 0)
```

### `AttachArchiveGhost`

`UnloadedChunkMutationMgr:AttachArchiveGhost(ticket, id, homeCx, homeCz, newCx, newCz)`

- **参数**：
  - `ticket`: `table` — 票据
  - `id`: `number` — 参数（按实际语义填写）
  - `homeCx`: `number` — 参数（按实际语义填写）
  - `homeCz`: `number` — 参数（按实际语义填写）
  - `newCx`: `number` — 参数（按实际语义填写）
  - `newCz`: `number` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：附加存档幽灵。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:2469`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:AttachArchiveGhost({}, 0, 0, 0, 0, 0)
```

### `TearArchiveGhost`

`UnloadedChunkMutationMgr:TearArchiveGhost(ticket, id, cx, cz)`

- **参数**：
  - `ticket`: `table` — 票据
  - `id`: `number` — 参数（按实际语义填写）
  - `cx`: `number` — 参数（按实际语义填写）
  - `cz`: `number` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：拆除存档幽灵。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:2495`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:TearArchiveGhost({}, 0, 0, 0)
```

### `MarkDirtyRegion`

`UnloadedChunkMutationMgr:MarkDirtyRegion(cx, cz)`

- **参数**：
  - `cx`: `number` — 参数（按实际语义填写）
  - `cz`: `number` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：标记脏区域。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:2535`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:MarkDirtyRegion(0, 0)
```

### `MarkPendingConsume`

`UnloadedChunkMutationMgr:MarkPendingConsume(cx, cz, id, retainedBy)`

- **参数**：
  - `cx`: `number` — 参数（按实际语义填写）
  - `cz`: `number` — 参数（按实际语义填写）
  - `id`: `number` — 参数（按实际语义填写）
  - `retainedBy`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：标记待处理消费。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:2542`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:MarkPendingConsume(0, 0, 0, 0)
```

### `RebuildHotTable`

`UnloadedChunkMutationMgr:RebuildHotTable()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：重建热数据表。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:2585`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:RebuildHotTable()
```

### `RememberSnapPath`

`UnloadedChunkMutationMgr:RememberSnapPath(snapPath)`

- **参数**：
  - `snapPath`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：记住快照路径。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:2700`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:RememberSnapPath(0)
```

### `PruneRegionSnaps`

`UnloadedChunkMutationMgr:PruneRegionSnaps(rkey, referenced, removeDir, root)`

- **参数**：
  - `rkey`: `any` — 参数（按实际语义填写）
  - `referenced`: `any` — 参数（按实际语义填写）
  - `removeDir`: `any` — 参数（按实际语义填写）
  - `root`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：清理区域快照。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:2711`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:PruneRegionSnaps(0, 0, 0, 0)
```

### `LoadSnapFile`

`UnloadedChunkMutationMgr:LoadSnapFile(relPath)`

- **参数**：
  - `relPath`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`nil`；`nil`；`nil`
- **说明**：加载快照文件。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:2772`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:LoadSnapFile(0)
```

### `LoadRegionFile`

`UnloadedChunkMutationMgr:LoadRegionFile(fileName)`

- **参数**：
  - `fileName`: `any` — 文件名
- **返回值**（源码返回表达式）：`nil`；`nil`；`nil`
- **说明**：加载区域文件。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:2860`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:LoadRegionFile(0)
```

### `LoadFromDisk`

`UnloadedChunkMutationMgr:LoadFromDisk()`

- **参数**：无
- **返回值**（源码返回表达式）：`vectorToArray(UnloadedMutationHot:ListRegionFiles(root))`
- **说明**：加载从磁盘。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:2983`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:LoadFromDisk()
```

### `OnEnterWorld`

`UnloadedChunkMutationMgr:OnEnterWorld(wid)`

- **参数**：
  - `wid`: `number` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：处理进入世界。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:3081`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:OnEnterWorld(0)
```

### `OnLeaveWorld`

`UnloadedChunkMutationMgr:OnLeaveWorld()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：处理离开世界。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:3123`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:OnLeaveWorld()
```

### `FlushForLeave`

`UnloadedChunkMutationMgr:FlushForLeave()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：刷新用于离开。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:3137`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:FlushForLeave()
```

### `ToRunMode`

`UnloadedChunkMutationMgr:ToRunMode()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：到运行模式。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:3203`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:ToRunMode()
```

### `OnToEditLeave`

`UnloadedChunkMutationMgr:OnToEditLeave()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：处理到编辑离开。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:3212`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:OnToEditLeave()
```

### `ToEditMode`

`UnloadedChunkMutationMgr:ToEditMode()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：到编辑模式。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:3219`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:ToEditMode()
```

### `ClassifySceneObject`

`UnloadedChunkMutationMgr:ClassifySceneObject(id, wx, wz)`

- **参数**：
  - `id`: `number` — 参数（按实际语义填写）
  - `wx`: `any` — 参数（按实际语义填写）
  - `wz`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`kUnloadedMutationLost`；`kUnloadedMutationDormant`；`self:GetNativeActorMgr():ClassifyUnloadedMutation(id or 0, wx or 0, wz or 0)`
- **说明**：分类场景对象。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:3226`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:ClassifySceneObject(0, 0, 0)
```

### `IsScenePrefabProject`

`UnloadedChunkMutationMgr:IsScenePrefabProject(node)`

- **参数**：
  - `node`: `table` — 节点
- **返回值**（源码返回表达式）：`false`；`false`；`iface:IsScenePrefab(project) == true`
- **说明**：判断是否场景预制体项目。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:3240`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:IsScenePrefabProject({})
```

### `IsPrefabEditContext`

`UnloadedChunkMutationMgr:IsPrefabEditContext(project, node)`

- **参数**：
  - `project`: `any` — 参数（按实际语义填写）
  - `node`: `table` — 节点
- **返回值**（源码返回表达式）：`true`；`true`；`true`
- **说明**：判断是否预制体编辑上下文。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:3260`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:IsPrefabEditContext(0, {})
```

### `SerializeSceneNode`

`UnloadedChunkMutationMgr:SerializeSceneNode(node)`

- **参数**：
  - `node`: `table` — 节点
- **返回值**（源码返回表达式）：`nil, "scene node is unavailable"`；`nil, "SceneProjectMgr.SerializeObject is unavailable"`；`projMgr:SerializeObject(node, serializeType)`
- **说明**：序列化场景节点。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:3278`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:SerializeSceneNode({})
```

### `AssignSnapPath`

`UnloadedChunkMutationMgr:AssignSnapPath(id, ticket)`

- **参数**：
  - `id`: `number` — 参数（按实际语义填写）
  - `ticket`: `table` — 票据
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：分配快照路径。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:3310`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:AssignSnapPath(0, {})
```

### `RememberSpawnParent`

`UnloadedChunkMutationMgr:RememberSpawnParent(ticket, node)`

- **参数**：
  - `ticket`: `table` — 票据
  - `node`: `table` — 节点
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：记住生成父。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:3317`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:RememberSpawnParent({}, {})
```

### `SyncHotUpsert`

`UnloadedChunkMutationMgr:SyncHotUpsert(cx, cz, id, op)`

- **参数**：
  - `cx`: `number` — 参数（按实际语义填写）
  - `cz`: `number` — 参数（按实际语义填写）
  - `id`: `number` — 参数（按实际语义填写）
  - `op`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：同步热数据更新插入。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:3323`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:SyncHotUpsert(0, 0, 0, 0)
```

### `RecordOverlayTree`

`UnloadedChunkMutationMgr:RecordOverlayTree(node, propertyTargetChanged)`

- **参数**：
  - `node`: `table` — 节点
  - `propertyTargetChanged`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false, "scene node is unavailable"`；`context:RecordOverlayTree(node, propertyTargetChanged)`；`false, "scene prefab"`
- **说明**：记录覆盖树。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:3345`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:RecordOverlayTree({}, 0)
```

### `GetTicketChunk`

`UnloadedChunkMutationMgr:GetTicketChunk(node)`

- **参数**：
  - `node`: `table` — 节点
- **返回值**（源码返回表达式）：`nil, nil`；`self.CoordDivSection(self.BlockToCm(pos.x)), self.CoordDivSection(self.BlockToCm`
- **说明**：获取票据区块。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:3521`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:GetTicketChunk({})
```

### `ClassifyNode`

`UnloadedChunkMutationMgr:ClassifyNode(node)`

- **参数**：
  - `node`: `table` — 节点
- **返回值**（源码返回表达式）：`kUnloadedMutationReady`；`context:ClassifyNode(node)`；`kUnloadedMutationReady`
- **说明**：分类节点。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:3532`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:ClassifyNode({})
```

### `IsActorChunkLoadedAt`

`UnloadedChunkMutationMgr:IsActorChunkLoadedAt(wxCm, wzCm)`

- **参数**：
  - `wxCm`: `any` — 参数（按实际语义填写）
  - `wzCm`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`state == kUnloadedMutationReady or state == kUnloadedMutationLost`
- **说明**：判断是否角色区块已加载在。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:3568`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:IsActorChunkLoadedAt(0, 0)
```

### `RelocateTicketChunk`

`UnloadedChunkMutationMgr:RelocateTicketChunk(existing, id, cx, cz)`

- **参数**：
  - `existing`: `any` — 参数（按实际语义填写）
  - `id`: `number` — 参数（按实际语义填写）
  - `cx`: `number` — 参数（按实际语义填写）
  - `cz`: `number` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：重定位票据区块。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:3574`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:RelocateTicketChunk(0, 0, 0, 0)
```

### `IsPendingSpawn`

`UnloadedChunkMutationMgr:IsPendingSpawn(id)`

- **参数**：
  - `id`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`ticket ~= nil and ticket.op == "spawn" and not ticket.spawnApplied`
- **说明**：判断是否待处理生成。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:3590`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:IsPendingSpawn(0)
```

### `CollectArchiveState`

`UnloadedChunkMutationMgr:CollectArchiveState(node, out, covered)`

- **参数**：
  - `node`: `table` — 节点
  - `out`: `any` — 参数（按实际语义填写）
  - `covered`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`out`；`out`
- **说明**：收集存档状态。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:3596`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:CollectArchiveState({}, 0, 0)
```

### `TicketSaysInArchive`

`UnloadedChunkMutationMgr:TicketSaysInArchive(id)`

- **参数**：
  - `id`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false`；`ticket.prevOp ~= "spawn"`；`ticket.spawnApplied == true`
- **说明**：票据表示在存档。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:3621`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:TicketSaysInArchive(0)
```

### `DropTicket`

`UnloadedChunkMutationMgr:DropTicket(id)`

- **参数**：
  - `id`: `number` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：丢弃票据。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:3639`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:DropTicket(0)
```

### `RebindResetSubtree`

`UnloadedChunkMutationMgr:RebindResetSubtree(project, oldRoot, newRoot)`

- **参数**：
  - `project`: `any` — 参数（按实际语义填写）
  - `oldRoot`: `any` — 参数（按实际语义填写）
  - `newRoot`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：重绑定重置子树。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:3672`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:RebindResetSubtree(0, 0, 0)
```

### `CollectInstanceIds`

`UnloadedChunkMutationMgr:CollectInstanceIds(node, out)`

- **参数**：
  - `node`: `table` — 节点
  - `out`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`out`；`out`
- **说明**：收集实例ID列表。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:3753`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:CollectInstanceIds({}, 0)
```

### `AllocWorldInstanceId`

`UnloadedChunkMutationMgr:AllocWorldInstanceId()`

- **参数**：无
- **返回值**（源码返回表达式）：`nil`；`id`；`nil`
- **说明**：分配世界实例ID。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:3777`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:AllocWorldInstanceId()
```

### `NodeHasInstanceParam`

`UnloadedChunkMutationMgr:NodeHasInstanceParam(node)`

- **参数**：
  - `node`: `table` — 节点
- **返回值**（源码返回表达式）：`false`；`false`；`true`
- **说明**：节点判断是否有实例参数。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:3793`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:NodeHasInstanceParam({})
```

### `EnsureNodeInstanceId`

`UnloadedChunkMutationMgr:EnsureNodeInstanceId(node, project)`

- **参数**：
  - `node`: `table` — 节点
  - `project`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`nil`；`id`；`nil`
- **说明**：确保节点实例ID。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:3813`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:EnsureNodeInstanceId({}, 0)
```

### `AssignMissingInstanceIds`

`UnloadedChunkMutationMgr:AssignMissingInstanceIds(node, project)`

- **参数**：
  - `node`: `table` — 节点
  - `project`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：分配缺失实例ID列表。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:3863`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:AssignMissingInstanceIds({}, 0)
```

### `FindSceneNodeById`

`UnloadedChunkMutationMgr:FindSceneNodeById(id)`

- **参数**：
  - `id`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`nil`；`node`；`nil`
- **说明**：查找场景节点按ID。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:3879`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:FindSceneNodeById(0)
```

### `LoadPrefabRootData`

`UnloadedChunkMutationMgr:LoadPrefabRootData(resId)`

- **参数**：
  - `resId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`nil`；`nil`；`nil`
- **说明**：加载预制体根数据。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:3900`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:LoadPrefabRootData(0)
```

### `RecordOverlayPrefab`

`UnloadedChunkMutationMgr:RecordOverlayPrefab(node, resId, cx, cz)`

- **参数**：
  - `node`: `table` — 节点
  - `resId`: `number` — 参数（按实际语义填写）
  - `cx`: `number` — 参数（按实际语义填写）
  - `cz`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false, "scene node is unavailable"`；`context:RecordOverlayPrefab(node, resId, cx, cz)`；`false, "scene prefab"`
- **说明**：记录覆盖预制体。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:4037`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:RecordOverlayPrefab({}, 0, 0, 0)
```

### `DiscardTargetPreparation`

`UnloadedChunkMutationMgr:DiscardTargetPreparation(id, ticket)`

- **参数**：
  - `id`: `number` — 参数（按实际语义填写）
  - `ticket`: `table` — 票据
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：丢弃目标准备。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:4131`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:DiscardTargetPreparation(0, {})
```

### `RecordDelete`

`UnloadedChunkMutationMgr:RecordDelete(id, cx, cz)`

- **参数**：
  - `id`: `number` — 参数（按实际语义填写）
  - `cx`: `number` — 参数（按实际语义填写）
  - `cz`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false, "delete target is unavailable"`；`true`；`true`
- **说明**：记录删除。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:4196`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:RecordDelete(0, 0, 0)
```

### `RecordSpawn`

`UnloadedChunkMutationMgr:RecordSpawn(node, cx, cz)`

- **参数**：
  - `node`: `table` — 节点
  - `cx`: `number` — 参数（按实际语义填写）
  - `cz`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false, "scene node is unavailable"`；`context:RecordSpawn(node, cx, cz)`；`false, "scene prefab"`
- **说明**：记录生成。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:4250`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:RecordSpawn({}, 0, 0)
```

### `RecordDeleteSubtree`

`UnloadedChunkMutationMgr:RecordDeleteSubtree(node)`

- **参数**：
  - `node`: `table` — 节点
- **返回值**（源码返回表达式）：`false, "scene node is unavailable"`；`context:RecordDeleteSubtree(node)`；`false, "scene prefab"`
- **说明**：记录删除子树。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:4327`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:RecordDeleteSubtree({})
```

### `RestoreAfterUnconsumedDelete`

`UnloadedChunkMutationMgr:RestoreAfterUnconsumedDelete(id, node)`

- **参数**：
  - `id`: `number` — 参数（按实际语义填写）
  - `node`: `table` — 节点
- **返回值**（源码返回表达式）：`false`；`true`；`self:RecordOverlayTree(node)`
- **说明**：恢复之后未消费删除。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:4439`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:RestoreAfterUnconsumedDelete(0, {})
```

### `HandleRevokeDeleteNode`

`UnloadedChunkMutationMgr:HandleRevokeDeleteNode(node)`

- **参数**：
  - `node`: `table` — 节点
- **返回值**（源码返回表达式）：`"create"`；`action`；`finish("tree_only")`
- **说明**：处理撤销删除节点。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:4683`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:HandleRevokeDeleteNode({})
```

### `RecordPrefabReferSync`

`UnloadedChunkMutationMgr:RecordPrefabReferSync(oldState, newRoot, resId, project, opts)`

- **参数**：
  - `oldState`: `any` — 参数（按实际语义填写）
  - `newRoot`: `any` — 参数（按实际语义填写）
  - `resId`: `number` — 参数（按实际语义填写）
  - `project`: `any` — 参数（按实际语义填写）
  - `opts`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false, "new root is unavailable"`；`context:RecordPrefabReferSync(oldState, newRoot, resId, project, opts)`；`false, "scene prefab"`
- **说明**：记录预制体引用同步。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:4799`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:RecordPrefabReferSync(0, 0, 0, 0, 0)
```

### `ApplyIfPending`

`UnloadedChunkMutationMgr:ApplyIfPending(id)`

- **参数**：
  - `id`: `number` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：应用如果待处理。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:4917`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:ApplyIfPending(0)
```

### `ConsumeOne`

`UnloadedChunkMutationMgr:ConsumeOne(id, tearDisk, deferFlush)`

- **参数**：
  - `id`: `number` — 参数（按实际语义填写）
  - `tearDisk`: `any` — 参数（按实际语义填写）
  - `deferFlush`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：消费单个。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:4936`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:ConsumeOne(0, 0, 0)
```

### `ApplyUnloadedChunkOverlay`

`UnloadedChunkMutationMgr:ApplyUnloadedChunkOverlay(objId)`

- **参数**：
  - `objId`: `number` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：应用未加载区块覆盖。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:4981`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:ApplyUnloadedChunkOverlay(0)
```

### `OnUnloadedMutationAbortLoad`

`UnloadedChunkMutationMgr:OnUnloadedMutationAbortLoad(objId)`

- **参数**：
  - `objId`: `number` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：处理未加载变更中止加载。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:5063`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:OnUnloadedMutationAbortLoad(0)
```

### `TargetParentId`

`UnloadedChunkMutationMgr:TargetParentId(node, ticket)`

- **参数**：
  - `node`: `table` — 节点
  - `ticket`: `table` — 票据
- **返回值**（源码返回表达式）：`self:GetNumericInstanceId(parent)`；`nil`；`ticket and ticket.parentId`
- **说明**：目标父ID。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:5153`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:TargetParentId({}, {})
```

### `ActorHasTargetParent`

`UnloadedChunkMutationMgr:ActorHasTargetParent(id, parentId)`

- **参数**：
  - `id`: `number` — 参数（按实际语义填写）
  - `parentId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false`；`actualId == parentId and (not parentId or self:FindLiveActor(parentId) ~= nil)`
- **说明**：角色判断是否有目标父。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:5167`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:ActorHasTargetParent(0, 0)
```

### `ActorDelayReady`

`UnloadedChunkMutationMgr:ActorDelayReady(id)`

- **参数**：
  - `id`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false`；`self:GetNativeActorMgr():ClassifyUnloadedMutation(id, wx, wz) == kUnloadedMutati`
- **说明**：角色延迟就绪。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:5180`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:ActorDelayReady(0)
```

### `ActorAncestorsReady`

`UnloadedChunkMutationMgr:ActorAncestorsReady(id)`

- **参数**：
  - `id`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`true`；`false`；`false`
- **说明**：角色祖先就绪。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:5198`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:ActorAncestorsReady(0)
```

### `AttachTargetActor`

`UnloadedChunkMutationMgr:AttachTargetActor(id, parentId, node, snap, values)`

- **参数**：
  - `id`: `number` — 参数（按实际语义填写）
  - `parentId`: `number` — 参数（按实际语义填写）
  - `node`: `table` — 节点
  - `snap`: `any` — 参数（按实际语义填写）
  - `values`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false`；`false`；`false`
- **说明**：附加目标角色。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:5221`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:AttachTargetActor(0, 0, {}, 0, 0)
```

### `ShouldMaterializeChild`

`UnloadedChunkMutationMgr:ShouldMaterializeChild(id, ownerId, owner)`

- **参数**：
  - `id`: `number` — 参数（按实际语义填写）
  - `ownerId`: `number` — 参数（按实际语义填写）
  - `owner`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false`；`ownerSeq ~= nil and deleteSeq ~= nil and deleteSeq < ownerSeq`；`true`
- **说明**：判断是否应该实体化子。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:5262`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:ShouldMaterializeChild(0, 0, 0)
```

### `SpawnInitializationReady`

`UnloadedChunkMutationMgr:SpawnInitializationReady(id, target, ownerId)`

- **参数**：
  - `id`: `number` — 参数（按实际语义填写）
  - `target`: `any` — 参数（按实际语义填写）
  - `ownerId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false`；`false`；`false`
- **说明**：生成初始化就绪。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:5290`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:SpawnInitializationReady(0, 0, 0)
```

### `EnsureSpawnInitialization`

`UnloadedChunkMutationMgr:EnsureSpawnInitialization(id, node, snap, ownerId, owner)`

- **参数**：
  - `id`: `number` — 参数（按实际语义填写）
  - `node`: `table` — 节点
  - `snap`: `any` — 参数（按实际语义填写）
  - `ownerId`: `number` — 参数（按实际语义填写）
  - `owner`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`true`；`false`；`false`
- **说明**：确保生成初始化。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:5338`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:EnsureSpawnInitialization(0, {}, 0, 0, 0)
```

### `IsTargetReady`

`UnloadedChunkMutationMgr:IsTargetReady(id)`

- **参数**：
  - `id`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false`；`false`；`targetIsMaterialized(self, id, node, self.snaps[id], parentId, id, ticket, {}, 0`
- **说明**：判断是否目标就绪。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:5594`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:IsTargetReady(0)
```

### `IsTargetMaterialized`

`UnloadedChunkMutationMgr:IsTargetMaterialized(id)`

- **参数**：
  - `id`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false`；`targetIsMaterialized(self, id, node, self.snaps[id], self:TargetParentId(node, t`
- **说明**：判断是否目标实体化。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:5622`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:IsTargetMaterialized(0)
```

### `QueueSelectedSpawnRefresh`

`UnloadedChunkMutationMgr:QueueSelectedSpawnRefresh(id)`

- **参数**：
  - `id`: `number` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：队列选中生成刷新。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:5812`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:QueueSelectedSpawnRefresh(0)
```

### `FlushSelectedSpawnRefresh`

`UnloadedChunkMutationMgr:FlushSelectedSpawnRefresh()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：刷新选中生成刷新。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:5816`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:FlushSelectedSpawnRefresh()
```

### `SpawnOne`

`UnloadedChunkMutationMgr:SpawnOne(id)`

- **参数**：
  - `id`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false`；`self:IsTargetMaterialized(id)`；`false`
- **说明**：生成单个。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:5824`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:SpawnOne(0)
```

### `MarkSnapshotRetainedDeletes`

`UnloadedChunkMutationMgr:MarkSnapshotRetainedDeletes(ownerId)`

- **参数**：
  - `ownerId`: `number` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：标记快照保留删除。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:5944`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:MarkSnapshotRetainedDeletes(0)
```

### `ReconcileRetainedIds`

`UnloadedChunkMutationMgr:ReconcileRetainedIds(cx, cz)`

- **参数**：
  - `cx`: `number` — 参数（按实际语义填写）
  - `cz`: `number` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：协调保留ID列表。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:5982`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:ReconcileRetainedIds(0, 0)
```

### `SnapContainsInstance`

`UnloadedChunkMutationMgr:SnapContainsInstance(snap, id, depth)`

- **参数**：
  - `snap`: `any` — 参数（按实际语义填写）
  - `id`: `number` — 参数（按实际语义填写）
  - `depth`: `number` — 深度
- **返回值**（源码返回表达式）：`false`；`true`；`false`
- **说明**：快照包含实例。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:6002`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:SnapContainsInstance(0, 0, 0)
```

### `DeleteKeptByNewerSnap`

`UnloadedChunkMutationMgr:DeleteKeptByNewerSnap(id, ticket)`

- **参数**：
  - `id`: `number` — 参数（按实际语义填写）
  - `ticket`: `table` — 票据
- **返回值**（源码返回表达式）：`false`；`latestId ~= nil, latestId`
- **说明**：删除保留按更新快照。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:6026`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:DeleteKeptByNewerSnap(0, {})
```

### `DeleteBlockedByOldSnap`

`UnloadedChunkMutationMgr:DeleteBlockedByOldSnap(id, eligible, cx, cz)`

- **参数**：
  - `id`: `number` — 参数（按实际语义填写）
  - `eligible`: `any` — 参数（按实际语义填写）
  - `cx`: `number` — 参数（按实际语义填写）
  - `cz`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`true`；`false`
- **说明**：删除阻塞按旧快照。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:6044`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:DeleteBlockedByOldSnap(0, 0, 0, 0)
```

### `SettleLoadedChunkTickets`

`UnloadedChunkMutationMgr:SettleLoadedChunkTickets(cx, cz, finalPass)`

- **参数**：
  - `cx`: `number` — 参数（按实际语义填写）
  - `cz`: `number` — 参数（按实际语义填写）
  - `finalPass`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：结算已加载区块票据。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:6054`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:SettleLoadedChunkTickets(0, 0, 0)
```

### `HasUnsettledChunkDelete`

`UnloadedChunkMutationMgr:HasUnsettledChunkDelete(cx, cz)`

- **参数**：
  - `cx`: `number` — 参数（按实际语义填写）
  - `cz`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false`；`true`；`false`
- **说明**：判断是否有未结算区块删除。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:6122`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:HasUnsettledChunkDelete(0, 0)
```

### `ScheduleLoadedChunkSettlement`

`UnloadedChunkMutationMgr:ScheduleLoadedChunkSettlement(cx, cz)`

- **参数**：
  - `cx`: `number` — 参数（按实际语义填写）
  - `cz`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`self.settleGeneration == generation and CurWorld == world and self.cachedOwid ==`；`pool:work(function()`
- **说明**：调度已加载区块结算。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:6145`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:ScheduleLoadedChunkSettlement(0, 0)
```

### `SettlementBatchCurrent`

`UnloadedChunkMutationMgr:SettlementBatchCurrent(batch)`

- **参数**：
  - `batch`: `table` — 批数据
- **返回值**（源码返回表达式）：`batch and batch.generation == self.settleGeneration and batch.world == CurWorld `
- **说明**：结算批当前。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:6223`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:SettlementBatchCurrent({})
```

### `HasSettlementReceipt`

`UnloadedChunkMutationMgr:HasSettlementReceipt(cx, cz, id)`

- **参数**：
  - `cx`: `number` — 参数（按实际语义填写）
  - `cz`: `number` — 参数（按实际语义填写）
  - `id`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`self:SettlementBatchCurrent(receipt) and entry ~= nil and ticket == entry.ticket`
- **说明**：判断是否有结算回执。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:6227`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:HasSettlementReceipt(0, 0, 0)
```

### `BuildSettlementBatch`

`UnloadedChunkMutationMgr:BuildSettlementBatch(cx, cz, kind)`

- **参数**：
  - `cx`: `number` — 参数（按实际语义填写）
  - `cz`: `number` — 参数（按实际语义填写）
  - `kind`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`batch`
- **说明**：构建结算批。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:6235`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:BuildSettlementBatch(0, 0, 0)
```

### `RetireSettlementPreparation`

`UnloadedChunkMutationMgr:RetireSettlementPreparation(batch)`

- **参数**：
  - `batch`: `table` — 批数据
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：回收结算准备。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:6293`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:RetireSettlementPreparation({})
```

### `FreezeSettlementBatch`

`UnloadedChunkMutationMgr:FreezeSettlementBatch(cx, cz, token, kind)`

- **参数**：
  - `cx`: `number` — 参数（按实际语义填写）
  - `cz`: `number` — 参数（按实际语义填写）
  - `token`: `any` — 参数（按实际语义填写）
  - `kind`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`nil`；`nil`；`batch`
- **说明**：冻结结算批。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:6312`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:FreezeSettlementBatch(0, 0, 0, 0)
```

### `IsSpawnInSettlementBatch`

`UnloadedChunkMutationMgr:IsSpawnInSettlementBatch(cx, cz, id)`

- **参数**：
  - `cx`: `number` — 参数（按实际语义填写）
  - `cz`: `number` — 参数（按实际语义填写）
  - `id`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false`；`true`；`false`
- **说明**：判断是否生成在结算批。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:6331`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:IsSpawnInSettlementBatch(0, 0, 0)
```

### `PrepareLateSpawn`

`UnloadedChunkMutationMgr:PrepareLateSpawn(cx, cz, id)`

- **参数**：
  - `cx`: `number` — 参数（按实际语义填写）
  - `cz`: `number` — 参数（按实际语义填写）
  - `id`: `number` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：准备延迟生成。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:6349`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:PrepareLateSpawn(0, 0, 0)
```

### `TryRequestSettlementSave`

`UnloadedChunkMutationMgr:TryRequestSettlementSave(cx, cz)`

- **参数**：
  - `cx`: `number` — 参数（按实际语义填写）
  - `cz`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false`；`false`；`false`
- **说明**：尝试请求结算保存。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:6369`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:TryRequestSettlementSave(0, 0)
```

### `IsLateMutationReady`

`UnloadedChunkMutationMgr:IsLateMutationReady(id, ticket)`

- **参数**：
  - `id`: `number` — 参数（按实际语义填写）
  - `ticket`: `table` — 票据
- **返回值**（源码返回表达式）：`false`；`self:IsTargetReady(id)`；`ticket.op == "delete" and self.abortedThisSession[id] == true and not self:FindL`
- **说明**：判断是否延迟变更就绪。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:6459`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:IsLateMutationReady(0, {})
```

### `ScheduleLateMutationSettlement`

`UnloadedChunkMutationMgr:ScheduleLateMutationSettlement(cx, cz)`

- **参数**：
  - `cx`: `number` — 参数（按实际语义填写）
  - `cz`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`ticket and ticket == entry.ticket and ticket.seq == entry.seq and ticket.cx == c`；`pool:work(function()`
- **说明**：调度延迟变更结算。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:6471`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:ScheduleLateMutationSettlement(0, 0)
```

### `HasIncompleteSpawn`

`UnloadedChunkMutationMgr:HasIncompleteSpawn(cx, cz)`

- **参数**：
  - `cx`: `number` — 参数（按实际语义填写）
  - `cz`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`true`；`false`
- **说明**：判断是否有未完成生成。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:6581`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:HasIncompleteSpawn(0, 0)
```

### `ResumeSpawnConfirmation`

`UnloadedChunkMutationMgr:ResumeSpawnConfirmation(cx, cz, previousKey)`

- **参数**：
  - `cx`: `number` — 参数（按实际语义填写）
  - `cz`: `number` — 参数（按实际语义填写）
  - `previousKey`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`k and (self.settlementBatches[k] or self.readySpawnChunks[k] or self.pendingSpaw`
- **说明**：恢复生成确认。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:6593`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:ResumeSpawnConfirmation(0, 0, 0)
```

### `ScheduleSpawnRetry`

`UnloadedChunkMutationMgr:ScheduleSpawnRetry(cx, cz)`

- **参数**：
  - `cx`: `number` — 参数（按实际语义填写）
  - `cz`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false`；`loaded and not loading`；`pool:work(function()`
- **说明**：调度生成重试。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:6611`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:ScheduleSpawnRetry(0, 0)
```

### `OnActorChunkLoaded`

`UnloadedChunkMutationMgr:OnActorChunkLoaded(cx, cz, saveToken)`

- **参数**：
  - `cx`: `number` — 参数（按实际语义填写）
  - `cz`: `number` — 参数（按实际语义填写）
  - `saveToken`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：处理角色区块已加载。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:6700`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:OnActorChunkLoaded(0, 0, 0)
```

### `ConsumeIds`

`UnloadedChunkMutationMgr:ConsumeIds(cx, cz, tearDisk, ids)`

- **参数**：
  - `cx`: `number` — 参数（按实际语义填写）
  - `cz`: `number` — 参数（按实际语义填写）
  - `tearDisk`: `any` — 参数（按实际语义填写）
  - `ids`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：消费ID列表。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:6778`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:ConsumeIds(0, 0, 0, 0)
```

### `FlushDirtyRegions`

`UnloadedChunkMutationMgr:FlushDirtyRegions(skipForeign)`

- **参数**：
  - `skipForeign`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`true`；`false`
- **说明**：刷新脏区域。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:6911`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
local ret = obj:FlushDirtyRegions(0)
```

### `OnUnloadedMutationActorChunkSaved`

`UnloadedChunkMutationMgr:OnUnloadedMutationActorChunkSaved(mapId, cx, cz, ok, saveToken)`

- **参数**：
  - `mapId`: `number` — 地图 ID
  - `cx`: `number` — 参数（按实际语义填写）
  - `cz`: `number` — 参数（按实际语义填写）
  - `ok`: `any` — 参数（按实际语义填写）
  - `saveToken`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：处理未加载变更角色区块已保存。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:7154`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:OnUnloadedMutationActorChunkSaved(0, 0, 0, 0, 0)
```

### `OnUnloadedMutationRuntimeConsumed`

`UnloadedChunkMutationMgr:OnUnloadedMutationRuntimeConsumed(cx, cz, saveToken)`

- **参数**：
  - `cx`: `number` — 参数（按实际语义填写）
  - `cz`: `number` — 参数（按实际语义填写）
  - `saveToken`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：处理未加载变更运行时已消费。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/UnloadedChunkMutationMgr.lua:7202`

- **示例**：

```lua
local obj = UGCGetInst("UnloadedChunkMutationMgr")
obj:OnUnloadedMutationRuntimeConsumed(0, 0, 0)
```

