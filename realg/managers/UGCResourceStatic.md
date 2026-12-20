# UGCResourceStatic — 资源静态统计

> realG 类：`UGCClassList.UGCResourceStatic`；源码：`luascript/ugc/resource/UGCResourceStatic.lua`。
> 收集/统计地图资源（UGC2/UGC3、场景节点、显示板、脚本触发器等）并生成报告。

> ⚠️ 主要供资源统计/报告工具使用；会遍历并缓存地图资源信息。

## 获取/构造

该类实现了 `GetInst`，用单例获取：

```lua
local obj = UGCGetInst("UGCResourceStatic")
```

## 属性/字段

以下字段由源码中 `self.<字段> = ...` 赋值提取；类型按赋值表达式推断（`any` 表示无法从源码直接确定）。

| 字段 | 类型 | 说明 | 源码行 |
| --- | --- | --- | --- |
| `m_Infos` | `table` | m信息 | 22 |
| `m_SceneNodeInfo` | `any` | m场景节点信息 | 23 |
| `m_SceneNodeInfoOwid` | `any` | m场景节点信息世界ID | 24 |
| `m_owid` | `any` | m世界ID | 44 |

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`GetInst`](#getinst) | `—` | 获取该管理器单例（`UGCGetInst` 内部调用） |
| [`Init`](#init) | `—` | 初始化实例状态（构造/进入世界时调用） |
| [`StaticMapRes`](#staticmapres) | `owid, includme` | 静态地图资源 |
| [`GenReportTxt`](#genreporttxt) | `—` | 生成上报文本 |
| [`GenUGC3Resource`](#genugc3resource) | `owid` | 生成UGC3资源 |
| [`GenUGC2Resource`](#genugc2resource) | `owid` | 生成UGC2资源 |
| [`CollectSceneNodeInfo`](#collectscenenodeinfo) | `owid` | 收集场景节点信息 |
| [`GenDisplayBoardResource`](#gendisplayboardresource) | `owid` | 生成显示显示板资源 |
| [`ReportSceneNodeInfo`](#reportscenenodeinfo) | `owid` | 上报场景节点信息 |
| [`AddResInfo`](#addresinfo) | `resType, fileName` | 添加资源信息 |
| [`FindFromDir`](#findfromdir) | `dirpath` | 查找从目录 |
| [`StaticResByPath`](#staticresbypath) | `owid` | 静态资源按路径 |
| [`StaticModelResource`](#staticmodelresource) | `basePath, subPath, depth` | 静态模型资源 |
| [`StaticFolderResource`](#staticfolderresource) | `basePath, resName` | 静态文件夹资源 |
| [`StaticNestedJsonResource`](#staticnestedjsonresource) | `basePath, subPath, resName` | 静态嵌套JSON资源 |
| [`StaticScriptTriggerResource`](#staticscripttriggerresource) | `basePath, subPath, depth` | 静态脚本触发器资源 |

## 方法详情

### `GetInst`

`UGCResourceStatic:GetInst()`

- **参数**：无
- **返回值**（源码返回表达式）：`instance`
- **说明**：获取该管理器单例（`UGCGetInst` 内部调用）。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceStatic.lua:7`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceStatic")
local ret = obj:GetInst()
```

### `Init`

`UGCResourceStatic:Init()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：初始化实例状态（构造/进入世界时调用）。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceStatic.lua:21`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceStatic")
obj:Init()
```

### `StaticMapRes`

`UGCResourceStatic:StaticMapRes(owid, includme)`

- **参数**：
  - `owid`: `string` — 世界 ID
  - `includme`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：静态地图资源。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceStatic.lua:27`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceStatic")
obj:StaticMapRes("test", 0)
```

### `GenReportTxt`

`UGCResourceStatic:GenReportTxt()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：生成上报文本。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceStatic.lua:53`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceStatic")
obj:GenReportTxt()
```

### `GenUGC3Resource`

`UGCResourceStatic:GenUGC3Resource(owid)`

- **参数**：
  - `owid`: `string` — 世界 ID
- **返回值**（源码返回表达式）：`self.m_Infos`
- **说明**：生成UGC3资源。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceStatic.lua:78`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceStatic")
local ret = obj:GenUGC3Resource("test")
```

### `GenUGC2Resource`

`UGCResourceStatic:GenUGC2Resource(owid)`

- **参数**：
  - `owid`: `string` — 世界 ID
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：生成UGC2资源。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceStatic.lua:190`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceStatic")
obj:GenUGC2Resource("test")
```

### `CollectSceneNodeInfo`

`UGCResourceStatic:CollectSceneNodeInfo(owid)`

- **参数**：
  - `owid`: `string` — 世界 ID
- **返回值**（源码返回表达式）：`report`
- **说明**：收集场景节点信息。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceStatic.lua:237`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceStatic")
local ret = obj:CollectSceneNodeInfo("test")
```

### `GenDisplayBoardResource`

`UGCResourceStatic:GenDisplayBoardResource(owid)`

- **参数**：
  - `owid`: `string` — 世界 ID
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：生成显示显示板资源。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceStatic.lua:304`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceStatic")
obj:GenDisplayBoardResource("test")
```

### `ReportSceneNodeInfo`

`UGCResourceStatic:ReportSceneNodeInfo(owid)`

- **参数**：
  - `owid`: `string` — 世界 ID
- **返回值**（源码返回表达式）：`cjson.encode(report)`
- **说明**：上报场景节点信息。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceStatic.lua:315`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceStatic")
local ret = obj:ReportSceneNodeInfo("test")
```

### `AddResInfo`

`UGCResourceStatic:AddResInfo(resType, fileName)`

- **参数**：
  - `resType`: `any` — 资源类型
  - `fileName`: `any` — 文件名
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：添加资源信息。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceStatic.lua:331`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceStatic")
obj:AddResInfo(0, 0)
```

### `FindFromDir`

`UGCResourceStatic:FindFromDir(dirpath)`

- **参数**：
  - `dirpath`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`outlist`
- **说明**：查找从目录。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceStatic.lua:359`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceStatic")
local ret = obj:FindFromDir(0)
```

### `StaticResByPath`

`UGCResourceStatic:StaticResByPath(owid)`

- **参数**：
  - `owid`: `string` — 世界 ID
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：静态资源按路径。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceStatic.lua:383`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceStatic")
obj:StaticResByPath("test")
```

### `StaticModelResource`

`UGCResourceStatic:StaticModelResource(basePath, subPath, depth)`

- **参数**：
  - `basePath`: `any` — 参数（按实际语义填写）
  - `subPath`: `any` — 参数（按实际语义填写）
  - `depth`: `number` — 深度
- **返回值**（源码返回表达式）：`true`；`true`；`false`
- **说明**：静态模型资源。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceStatic.lua:547`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceStatic")
local ret = obj:StaticModelResource(0, 0, 0)
```

### `StaticFolderResource`

`UGCResourceStatic:StaticFolderResource(basePath, resName)`

- **参数**：
  - `basePath`: `any` — 参数（按实际语义填写）
  - `resName`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：静态文件夹资源。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceStatic.lua:613`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceStatic")
obj:StaticFolderResource(0, 0)
```

### `StaticNestedJsonResource`

`UGCResourceStatic:StaticNestedJsonResource(basePath, subPath, resName)`

- **参数**：
  - `basePath`: `any` — 参数（按实际语义填写）
  - `subPath`: `any` — 参数（按实际语义填写）
  - `resName`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：静态嵌套JSON资源。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceStatic.lua:627`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceStatic")
obj:StaticNestedJsonResource(0, 0, 0)
```

### `StaticScriptTriggerResource`

`UGCResourceStatic:StaticScriptTriggerResource(basePath, subPath, depth)`

- **参数**：
  - `basePath`: `any` — 参数（按实际语义填写）
  - `subPath`: `any` — 参数（按实际语义填写）
  - `depth`: `number` — 深度
- **返回值**（源码返回表达式）：`true`；`true`；`false`
- **说明**：静态脚本触发器资源。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCResourceStatic.lua:656`

- **示例**：

```lua
local obj = UGCGetInst("UGCResourceStatic")
local ret = obj:StaticScriptTriggerResource(0, 0, 0)
```

