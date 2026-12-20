# PlanetMgr — 星球管理器

> realG 类：`UGCClassList.PlanetMgr`；源码：`luascript/ugc/framework/mgr/PlanetMgr.lua`。
> 星球运行时管理：维护星球对象、世界预制件缓存、星球进入/退出、编辑/运行模式与 Host 判断。

> ⚠️ 星球/世界流程内部使用；直接修改 `objects`、`prefabCache` 等字段可能影响星球加载与进出。

## 获取/构造

该类实现了 `GetInst`，用单例获取：

```lua
local obj = UGCGetInst("PlanetMgr")
```

## 属性/字段

以下字段由源码中 `self.<字段> = ...` 赋值提取；类型按赋值表达式推断（`any` 表示无法从源码直接确定）。

| 字段 | 类型 | 说明 | 源码行 |
| --- | --- | --- | --- |
| `objects` | `table` | 对象表 | 24 |
| `isEnterWorld` | `boolean` | 判断是否进入世界 | 25 |
| `isEditorMode` | `boolean` | 判断是否编辑器模式 | 26 |
| `waitEnterWorldList` | `table` | 等待进入世界列表 | 27 |
| `tmpList` | `table` | 临时列表 | 28 |
| `prefabCache` | `table` | 预制体缓存 | 29 |
| `modeList` | `any` | 模式列表 | 33 |
| `isSafeMode` | `any` | 判断是否安全模式 | 620 |

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`GetInst`](#getinst) | `isNotCreate` | 获取该管理器单例（`UGCGetInst` 内部调用） |
| [`OnDestroyInstance`](#ondestroyinstance) | `—` | 处理销毁实例 |
| [`Init`](#init) | `—` | 初始化实例状态（构造/进入世界时调用） |
| [`InstallMod`](#installmod) | `modeList` | 安装模组 |
| [`GetKnownWorldPrefabIds`](#getknownworldprefabids) | `—` | 获取已知世界预制体ID列表 |
| [`RefreshWorldPrefabComponents`](#refreshworldprefabcomponents) | `—` | 刷新世界预制体组件 |
| [`GetWorldPrefabManifest`](#getworldprefabmanifest) | `prefabResId` | 获取世界预制体清单 |
| [`RebuildWorldPrefabCache`](#rebuildworldprefabcache) | `prefabId` | 重建世界预制体缓存 |
| [`InvalidateWorldPrefabManifest`](#invalidateworldprefabmanifest) | `prefabResId` | 使失效世界预制体清单 |
| [`FindRuntimePlanet`](#findruntimeplanet) | `prefabResId, mapId` | 查找运行时星球 |
| [`GetMainPlayerMapId`](#getmainplayermapid) | `—` | 获取主玩家地图ID |
| [`IsMainPlayerInPlanet`](#ismainplayerinplanet) | `planet` | 判断是否主玩家在星球 |
| [`OnPlanetPrefabSaved`](#onplanetprefabsaved) | `prefabResId, mapId` | 处理星球预制体已保存 |
| [`LoadWorldPrefabSources`](#loadworldprefabsources) | `prefabId` | 加载世界预制体来源 |
| [`DecodeMapPrefabContent`](#decodemapprefabcontent) | `content, isString` | 解码地图预制体内容 |
| [`LoadMapPlanetPrefab`](#loadmapplanetprefab) | `prefabId` | 加载地图星球预制体 |
| [`LoadPackPlanetPrefab`](#loadpackplanetprefab) | `prefabId` | 加载包星球预制体 |
| [`DecodeModFileIds`](#decodemodfileids) | `idsString` | 解码模组文件ID列表 |
| [`GetWorldModPacksInOrder`](#getworldmodpacksinorder) | `—` | 获取世界模组包按顺序 |
| [`LoadModWorldPrefabSources`](#loadmodworldprefabsources) | `prefabId` | 加载模组世界预制体来源 |
| [`GetWorldPrefabTargetId`](#getworldprefabtargetid) | `prefabTb` | 获取世界预制体目标ID |
| [`IsWorldPrefabSourceMatch`](#isworldprefabsourcematch) | `prefabId, prefabTb` | 判断是否世界预制体来源匹配 |
| [`GetWorldPrefabRoot`](#getworldprefabroot) | `prefabTb` | 获取世界预制体根 |
| [`GetWorldCmpStructName`](#getworldcmpstructname) | `cmpname, source` | 获取世界组件结构名称 |
| [`MergeWorldPrefabComponents`](#mergeworldprefabcomponents) | `prefabId, sources` | 合并世界预制体组件 |
| [`ToEditMode`](#toeditmode) | `—` | 到编辑模式 |
| [`IsHost`](#ishost) | `—` | 判断是否主机 |
| [`ToRunMode`](#torunmode) | `—` | 到运行模式 |
| [`IsTool3`](#istool3) | `—` | 判断是否工具3 |
| [`IsPlanetRuntimeSupported`](#isplanetruntimesupported) | `—` | 判断是否星球运行时支持 |
| [`OnClear`](#onclear) | `—` | 处理清空 |
| [`OnEnterWorld`](#onenterworld) | `isEditorMode, isSafeMode` | 处理进入世界 |
| [`OnQuitWorld`](#onquitworld) | `—` | 处理退出世界 |
| [`OnCreatePlanet`](#oncreateplanet) | `mapId, scriptBridge, prefabResId` | 处理创建星球 |
| [`OnPlanetEnterWorld`](#onplanetenterworld) | `planet` | 处理星球进入世界 |
| [`OnPlanetDestroy`](#onplanetdestroy) | `id, isDestroy` | 处理星球销毁 |
| [`GetPlanetObjectByWorldId`](#getplanetobjectbyworldid) | `worldId` | 获取星球对象按世界ID |
| [`OnPlayerEnterPlanet`](#onplayerenterplanet) | `worldId, oldworldid, uin` | 处理玩家进入星球 |
| [`GetPlanetObject`](#getplanetobject) | `id` | 获取星球对象 |

## 方法详情

### `GetInst`

`PlanetMgr:GetInst(isNotCreate)`

- **参数**：
  - `isNotCreate`: `boolean` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`instance`；`instance`
- **说明**：获取该管理器单例（`UGCGetInst` 内部调用）。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:7`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
local ret = obj:GetInst(false)
```

### `OnDestroyInstance`

`PlanetMgr:OnDestroyInstance()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：处理销毁实例。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:19`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
obj:OnDestroyInstance()
```

### `Init`

`PlanetMgr:Init()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：初始化实例状态（构造/进入世界时调用）。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:23`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
obj:Init()
```

### `InstallMod`

`PlanetMgr:InstallMod(modeList)`

- **参数**：
  - `modeList`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：安装模组。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:32`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
obj:InstallMod(0)
```

### `GetKnownWorldPrefabIds`

`PlanetMgr:GetKnownWorldPrefabIds()`

- **参数**：无
- **返回值**（源码返回表达式）：`prefabIds`
- **说明**：获取已知世界预制体ID列表。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:46`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
local ret = obj:GetKnownWorldPrefabIds()
```

### `RefreshWorldPrefabComponents`

`PlanetMgr:RefreshWorldPrefabComponents()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：刷新世界预制体组件。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:73`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
obj:RefreshWorldPrefabComponents()
```

### `GetWorldPrefabManifest`

`PlanetMgr:GetWorldPrefabManifest(prefabResId)`

- **参数**：
  - `prefabResId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`self:RebuildWorldPrefabCache(prefabResId)`；`self.prefabCache[prefabResId]`
- **说明**：获取世界预制体清单。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:96`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
local ret = obj:GetWorldPrefabManifest(0)
```

### `RebuildWorldPrefabCache`

`PlanetMgr:RebuildWorldPrefabCache(prefabId)`

- **参数**：
  - `prefabId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`manifest`
- **说明**：重建世界预制体缓存。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:112`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
local ret = obj:RebuildWorldPrefabCache(0)
```

### `InvalidateWorldPrefabManifest`

`PlanetMgr:InvalidateWorldPrefabManifest(prefabResId)`

- **参数**：
  - `prefabResId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`prefabResId`
- **说明**：使失效世界预制体清单。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:131`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
local ret = obj:InvalidateWorldPrefabManifest(0)
```

### `FindRuntimePlanet`

`PlanetMgr:FindRuntimePlanet(prefabResId, mapId)`

- **参数**：
  - `prefabResId`: `number` — 参数（按实际语义填写）
  - `mapId`: `number` — 地图 ID
- **返回值**（源码返回表达式）：`obj`；`obj`；`find(self.objects) or find(self.tmpList)`
- **说明**：查找运行时星球。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:139`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
local ret = obj:FindRuntimePlanet(0, 0)
```

### `GetMainPlayerMapId`

`PlanetMgr:GetMainPlayerMapId()`

- **参数**：无
- **返回值**（源码返回表达式）：`CurMainPlayer:getCurMapID()`；`world:getCurMapID()`；`control:getCurMapID()`
- **说明**：获取主玩家地图ID。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:161`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
local ret = obj:GetMainPlayerMapId()
```

### `IsMainPlayerInPlanet`

`PlanetMgr:IsMainPlayerInPlanet(planet)`

- **参数**：
  - `planet`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`false`；`false`；`playerMapId ~= nil and planetMapId ~= nil and tostring(playerMapId) == tostring(`
- **说明**：判断是否主玩家在星球。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:207`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
local ret = obj:IsMainPlayerInPlanet(0)
```

### `OnPlanetPrefabSaved`

`PlanetMgr:OnPlanetPrefabSaved(prefabResId, mapId)`

- **参数**：
  - `prefabResId`: `number` — 参数（按实际语义填写）
  - `mapId`: `number` — 地图 ID
- **返回值**（源码返回表达式）：`false`；`applyNow`
- **说明**：处理星球预制体已保存。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:222`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
local ret = obj:OnPlanetPrefabSaved(0, 0)
```

### `LoadWorldPrefabSources`

`PlanetMgr:LoadWorldPrefabSources(prefabId)`

- **参数**：
  - `prefabId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`sources`
- **说明**：加载世界预制体来源。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:245`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
local ret = obj:LoadWorldPrefabSources(0)
```

### `DecodeMapPrefabContent`

`PlanetMgr:DecodeMapPrefabContent(content, isString)`

- **参数**：
  - `content`: `string` — 内容
  - `isString`: `boolean` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`cjson.toTable(content)`；`data`；`content:toTable()`
- **说明**：解码地图预制体内容。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:276`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
local ret = obj:DecodeMapPrefabContent("test", false)
```

### `LoadMapPlanetPrefab`

`PlanetMgr:LoadMapPlanetPrefab(prefabId)`

- **参数**：
  - `prefabId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`self:DecodeMapPrefabContent(content, isString)`
- **说明**：加载地图星球预制体。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:302`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
local ret = obj:LoadMapPlanetPrefab(0)
```

### `LoadPackPlanetPrefab`

`PlanetMgr:LoadPackPlanetPrefab(prefabId)`

- **参数**：
  - `prefabId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`GetInst("SceneTreeFileMgr"):UnSerializeJsonToTable(jsonstring)`
- **说明**：加载包星球预制体。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:322`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
local ret = obj:LoadPackPlanetPrefab(0)
```

### `DecodeModFileIds`

`PlanetMgr:DecodeModFileIds(idsString)`

- **参数**：
  - `idsString`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`{}`；`cjson.toTable(idsString)`；`ids`
- **说明**：解码模组文件ID列表。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:346`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
local ret = obj:DecodeModFileIds(0)
```

### `GetWorldModPacksInOrder`

`PlanetMgr:GetWorldModPacksInOrder()`

- **参数**：无
- **返回值**（源码返回表达式）：`packs`；`packs`
- **说明**：获取世界模组包按顺序。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:362`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
local ret = obj:GetWorldModPacksInOrder()
```

### `LoadModWorldPrefabSources`

`PlanetMgr:LoadModWorldPrefabSources(prefabId)`

- **参数**：
  - `prefabId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`sources`；`sources`
- **说明**：加载模组世界预制体来源。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:419`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
local ret = obj:LoadModWorldPrefabSources(0)
```

### `GetWorldPrefabTargetId`

`PlanetMgr:GetWorldPrefabTargetId(prefabTb)`

- **参数**：
  - `prefabTb`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`prefabTb.targetWorldPrefabId or prefabTb.targetPrefabId or root and root.targetW`
- **说明**：获取世界预制体目标ID。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:455`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
local ret = obj:GetWorldPrefabTargetId(0)
```

### `IsWorldPrefabSourceMatch`

`PlanetMgr:IsWorldPrefabSourceMatch(prefabId, prefabTb)`

- **参数**：
  - `prefabId`: `number` — 参数（按实际语义填写）
  - `prefabTb`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`not targetId or targetId == "" or targetId == prefabId`
- **说明**：判断是否世界预制体来源匹配。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:467`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
local ret = obj:IsWorldPrefabSourceMatch(0, 0)
```

### `GetWorldPrefabRoot`

`PlanetMgr:GetWorldPrefabRoot(prefabTb)`

- **参数**：
  - `prefabTb`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`prefabTb.root or prefabTb.treeData or prefabTb`
- **说明**：获取世界预制体根。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:473`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
local ret = obj:GetWorldPrefabRoot(0)
```

### `GetWorldCmpStructName`

`PlanetMgr:GetWorldCmpStructName(cmpname, source)`

- **参数**：
  - `cmpname`: `any` — 参数（按实际语义填写）
  - `source`: `table` — 资源/来源对象
- **返回值**（源码返回表达式）：`cmpname .. "_World_" .. token`
- **说明**：获取世界组件结构名称。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:481`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
local ret = obj:GetWorldCmpStructName(0, {})
```

### `MergeWorldPrefabComponents`

`PlanetMgr:MergeWorldPrefabComponents(prefabId, sources)`

- **参数**：
  - `prefabId`: `number` — 参数（按实际语义填写）
  - `sources`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`manifest`
- **说明**：合并世界预制体组件。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:501`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
local ret = obj:MergeWorldPrefabComponents(0, 0)
```

### `ToEditMode`

`PlanetMgr:ToEditMode()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：到编辑模式。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:543`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
obj:ToEditMode()
```

### `IsHost`

`PlanetMgr:IsHost()`

- **参数**：无
- **返回值**（源码返回表达式）：`UGCGetInst("UGCRunTime"):IsHost()`
- **说明**：判断是否主机。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:547`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
local ret = obj:IsHost()
```

### `ToRunMode`

`PlanetMgr:ToRunMode()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：到运行模式。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:551`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
obj:ToRunMode()
```

### `IsTool3`

`PlanetMgr:IsTool3()`

- **参数**：无
- **返回值**（源码返回表达式）：`true`；`false`
- **说明**：判断是否工具3。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:569`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
local ret = obj:IsTool3()
```

### `IsPlanetRuntimeSupported`

`PlanetMgr:IsPlanetRuntimeSupported()`

- **参数**：无
- **返回值**（源码返回表达式）：`true`；`WorldType and (mode == WorldType.OWTYPE_SINGLE or mode == WorldType.OWTYPE_EXTRE`
- **说明**：判断是否星球运行时支持。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:580`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
local ret = obj:IsPlanetRuntimeSupported()
```

### `OnClear`

`PlanetMgr:OnClear()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：处理清空。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:590`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
obj:OnClear()
```

### `OnEnterWorld`

`PlanetMgr:OnEnterWorld(isEditorMode, isSafeMode)`

- **参数**：
  - `isEditorMode`: `boolean` — 参数（按实际语义填写）
  - `isSafeMode`: `boolean` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：处理进入世界。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:606`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
obj:OnEnterWorld(false, false)
```

### `OnQuitWorld`

`PlanetMgr:OnQuitWorld()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：处理退出世界。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:636`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
obj:OnQuitWorld()
```

### `OnCreatePlanet`

`PlanetMgr:OnCreatePlanet(mapId, scriptBridge, prefabResId)`

- **参数**：
  - `mapId`: `number` — 地图 ID
  - `scriptBridge`: `any` — 参数（按实际语义填写）
  - `prefabResId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`nil`；`nil`；`nil`
- **说明**：处理创建星球。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:668`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
local ret = obj:OnCreatePlanet(0, 0, 0)
```

### `OnPlanetEnterWorld`

`PlanetMgr:OnPlanetEnterWorld(planet)`

- **参数**：
  - `planet`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：处理星球进入世界。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:696`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
obj:OnPlanetEnterWorld(0)
```

### `OnPlanetDestroy`

`PlanetMgr:OnPlanetDestroy(id, isDestroy)`

- **参数**：
  - `id`: `number` — 参数（按实际语义填写）
  - `isDestroy`: `boolean` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：处理星球销毁。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:713`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
obj:OnPlanetDestroy(0, false)
```

### `GetPlanetObjectByWorldId`

`PlanetMgr:GetPlanetObjectByWorldId(worldId)`

- **参数**：
  - `worldId`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`planet`；`planet`；`self:GetPlanetObject(tostring(worldId))`
- **说明**：获取星球对象按世界ID。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:731`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
local ret = obj:GetPlanetObjectByWorldId(0)
```

### `OnPlayerEnterPlanet`

`PlanetMgr:OnPlayerEnterPlanet(worldId, oldworldid, uin)`

- **参数**：
  - `worldId`: `number` — 参数（按实际语义填写）
  - `oldworldid`: `number` — 参数（按实际语义填写）
  - `uin`: `string` — 玩家 Uin
- **返回值**（源码返回表达式）：`false`；`false`；`planet:InvokeWorldComponent("apply", {`
- **说明**：处理玩家进入星球。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:753`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
local ret = obj:OnPlayerEnterPlanet(0, 0, "test")
```

### `GetPlanetObject`

`PlanetMgr:GetPlanetObject(id)`

- **参数**：
  - `id`: `number` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`nil`；`self.objects[id]`；`PlanetMgr`
- **说明**：获取星球对象。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/framework/mgr/PlanetMgr.lua:788`

- **示例**：

```lua
local obj = UGCGetInst("PlanetMgr")
local ret = obj:GetPlanetObject(0)
```

