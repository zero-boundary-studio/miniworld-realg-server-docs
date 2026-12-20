# UGCMapResourceImport — 地图资源导入

> realG 类：`UGCClassList.UGCMapResourceImport`；源码：`luascript/ugc/resource/UGCMapResourceImport.lua`。
> 导入资源（图片/模型/音频）与选择文件/音频的界面流程。

> ⚠️ 依赖编辑器 UI/文件选择器；在 realG 直接调用可能打开界面或等待用户选择文件。

## 获取/构造

该类实现了 `GetInst`，用单例获取：

```lua
local obj = UGCGetInst("UGCMapResourceImport")
```

## 属性/字段

以下字段由源码中 `self.<字段> = ...` 赋值提取；类型按赋值表达式推断（`any` 表示无法从源码直接确定）。

| 字段 | 类型 | 说明 | 源码行 |
| --- | --- | --- | --- |
| `_pickUpPicTask` | `any` | 选择上图片任务 | 16 |
| `_pickUpMusicTask` | `any` | 选择上音乐任务 | 17 |
| `_imagePickedEvent` | `any` | 图片已选择事件 | 239 |

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`GetInst`](#getinst) | `—` | 获取该管理器单例（`UGCGetInst` 内部调用） |
| [`Init`](#init) | `—` | 初始化实例状态（构造/进入世界时调用） |
| [`ImportAsset`](#importasset) | `assetType` | 导入资源 |
| [`ImportNewResource`](#importnewresource) | `params` | 导入新资源 |
| [`PrepareImportTask`](#prepareimporttask) | `assetType` | 准备导入任务 |
| [`StartPickUpPicTask`](#startpickuppictask) | `params` | 开始选择上图片任务 |
| [`PickPicTaskFileOk`](#pickpictaskfileok) | `—` | 选择图片任务文件成功 |
| [`PickPicTaskSetNameOk`](#pickpictasksetnameok) | `picName` | 选择图片任务设置名称成功 |
| [`StopPickPicTask`](#stoppickpictask) | `—` | 停止选择图片任务 |
| [`RegisterImagePickedEvent`](#registerimagepickedevent) | `isRemove` | 注册图片已选择事件 |
| [`ImportModel`](#importmodel) | `name, desc, param` | 导入模型 |
| [`StartPickUpMusicTask`](#startpickupmusictask) | `params` | 开始选择上音乐任务 |
| [`SelectAudioFileCallback`](#selectaudiofilecallback) | `status, chooseFileName` | 选择音频文件回调 |
| [`ImportMusic`](#importmusic) | `—` | 导入音乐 |
| [`StopPickUpMusic`](#stoppickupmusic) | `errorCode` | 停止选择上音乐 |

## 方法详情

### `GetInst`

`UGCMapResourceImport:GetInst()`

- **参数**：无
- **返回值**（源码返回表达式）：`instance`
- **说明**：获取该管理器单例（`UGCGetInst` 内部调用）。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceImport.lua:7`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceImport")
local ret = obj:GetInst()
```

### `Init`

`UGCMapResourceImport:Init()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：初始化实例状态（构造/进入世界时调用）。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceImport.lua:15`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceImport")
obj:Init()
```

### `ImportAsset`

`UGCMapResourceImport:ImportAsset(assetType)`

- **参数**：
  - `assetType`: `any` — 资源类型
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：导入资源。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceImport.lua:20`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceImport")
obj:ImportAsset(0)
```

### `ImportNewResource`

`UGCMapResourceImport:ImportNewResource(params)`

- **参数**：
  - `params`: `table` — 参数表
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：导入新资源。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceImport.lua:24`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceImport")
obj:ImportNewResource({})
```

### `PrepareImportTask`

`UGCMapResourceImport:PrepareImportTask(assetType)`

- **参数**：
  - `assetType`: `any` — 资源类型
- **返回值**（源码返回表达式）：`task`
- **说明**：准备导入任务。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceImport.lua:43`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceImport")
local ret = obj:PrepareImportTask(0)
```

### `StartPickUpPicTask`

`UGCMapResourceImport:StartPickUpPicTask(params)`

- **参数**：
  - `params`: `table` — 参数表
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：开始选择上图片任务。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceImport.lua:65`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceImport")
obj:StartPickUpPicTask({})
```

### `PickPicTaskFileOk`

`UGCMapResourceImport:PickPicTaskFileOk()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：选择图片任务文件成功。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceImport.lua:94`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceImport")
obj:PickPicTaskFileOk()
```

### `PickPicTaskSetNameOk`

`UGCMapResourceImport:PickPicTaskSetNameOk(picName)`

- **参数**：
  - `picName`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：选择图片任务设置名称成功。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceImport.lua:180`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceImport")
obj:PickPicTaskSetNameOk(0)
```

### `StopPickPicTask`

`UGCMapResourceImport:StopPickPicTask()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：停止选择图片任务。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceImport.lua:207`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceImport")
obj:StopPickPicTask()
```

### `RegisterImagePickedEvent`

`UGCMapResourceImport:RegisterImagePickedEvent(isRemove)`

- **参数**：
  - `isRemove`: `boolean` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：注册图片已选择事件。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceImport.lua:231`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceImport")
obj:RegisterImagePickedEvent(false)
```

### `ImportModel`

`UGCMapResourceImport:ImportModel(name, desc, param)`

- **参数**：
  - `name`: `string` — 名称
  - `desc`: `string` — 参数（按实际语义填写）
  - `param`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：导入模型。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceImport.lua:252`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceImport")
obj:ImportModel("test", "test", 0)
```

### `StartPickUpMusicTask`

`UGCMapResourceImport:StartPickUpMusicTask(params)`

- **参数**：
  - `params`: `table` — 参数表
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：开始选择上音乐任务。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceImport.lua:293`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceImport")
obj:StartPickUpMusicTask({})
```

### `SelectAudioFileCallback`

`UGCMapResourceImport:SelectAudioFileCallback(status, chooseFileName)`

- **参数**：
  - `status`: `number` — 状态
  - `chooseFileName`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`0`
- **说明**：选择音频文件回调。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceImport.lua:319`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceImport")
local ret = obj:SelectAudioFileCallback(0, 0)
```

### `ImportMusic`

`UGCMapResourceImport:ImportMusic()`

- **参数**：无
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：导入音乐。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceImport.lua:455`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceImport")
obj:ImportMusic()
```

### `StopPickUpMusic`

`UGCMapResourceImport:StopPickUpMusic(errorCode)`

- **参数**：
  - `errorCode`: `any` — 参数（按实际语义填写）
- **返回值**：无返回值（或仅执行副作用）。
- **说明**：停止选择上音乐。*（按方法名与源码调用推断）*
- **源码**：`luascript/ugc/resource/UGCMapResourceImport.lua:480`

- **示例**：

```lua
local obj = UGCGetInst("UGCMapResourceImport")
obj:StopPickUpMusic(0)
```

