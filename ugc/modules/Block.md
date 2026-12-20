# Block 方块管理接口

> **realG 环境调用方式**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。
> 在 realG 中，请把调用前缀 `Block:` 替换为 `ServiceEnv.Block:`（推荐，带框架包装与限频/日志）；也可用未包装的 `Service.Block:`。
> 方法签名末尾的参数列表、返回值、说明与示例均保持官方 UGC 环境写法，参数语义不变。

---


> 本页方法**签名以 3.0 引擎源码 `services/Block.lua` 为准**；**说明优先采用官方 Wiki**，官方未收录的接口由源码推断生成。
> **调用前缀**：`Block` （即源码中的 `local Block = {}` 类）。
> 说明来源约定：标注「（来源：官方 Wiki）」的为官方文档原文；标注「由源码推断」的为基于引擎源码的推断，请以游戏内实际表现为准。

本类共提取 **56** 个公开方法（其中 **28** 个有官方 Wiki 说明）。

> API 可用性（DevApiCfg）：可调用 **44** ｜ 🔒 仅 services **12** ｜ 🚫 未登记 **0**。
> 调用限制（DevApiCfg）：🔐 白名单 **14** ｜ ⏱ 限频 **0** ｜ 🔁 同步参数/重发 **0**（逐条写在每个接口的「调用限制」里）。
> 标记说明：**无标记** = 登记于 `devServices`，组件脚本可直接调用；🔒 = 仅在 `services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）；🚫 = `services` / `devServices` 均未登记；🔐 = 带 `[DevApiRType.WhiteList]` 白名单限制（需命中白名单才可调用）；⏱ = 带 `TimeLimit` / `Uin_TimeLimit` 限频。标记可叠加，如 `🔒🔐`、`🔐⏱`。

## 方法列表

| 方法 | 简介 |
| --- | --- |
| [IsAirBlock](#isairblock) | 📘 判断指定位置的方块是否为空气方块 |
| [SetBlockAll](#setblockall) | 💡 在指定坐标设置方块（含 data，支持颜色方块与 2 格大小方块） |
| [GetBlockCfgID](#getblockcfgid) 🔒 | 💡 获取指定位置方块的配置ID（引擎原始方块ID，不做自定义资源ID映射，区别于 GetBlockID） |
| [SetBlockColor](#setblockcolor) | 📘 设置指定位置方块的颜色（仅支持颜色方块） |
| [GetBlockData](#getblockdata) | 📘 获取指定位置方块的data数据 |
| [SetBlockData](#setblockdata) | 📘 设置指定位置方块的data数据（更新当前位置方块） |
| [GetBlockDataByDir](#getblockdatabydir) 🔒 | 💡 根据方块类型与朝向(dir)反查其对应的 data 值 |
| [GetBlockDefDesc](#getblockdefdesc) | 📘 获取方块类型的描述 |
| [GetBlockDefName](#getblockdefname) | 📘 获取方块类型的名称 |
| [GetBlockDefType](#getblockdeftype) 🔒 | 💡 获取方块的定义类型（方块配置 Type 字段，数值枚举） |
| [GetBlockDir](#getblockdir) | 📘 获取指定位置方块的朝向 |
| [SetBlockDir](#setblockdir) | 📘 设置指定位置方块的方向 |
| [GetBlockDropExp](#getblockdropexp) | 📘 获取方块的采集经验值 |
| [GetBlockDropItemType](#getblockdropitemtype) | 📘 获取方块掉落物信息 |
| [GetBlockID](#getblockid) | 📘 获取指定位置的方块类型ID |
| [GetBlockPowerStatus](#getblockpowerstatus) | 📘 获取指定位置方块的通电状态 |
| [GetBlockSettingAttState](#getblocksettingattstate) | 📘 获取方块类型的属性状态（全局设置） |
| [SetBlockSettingAttState](#setblocksettingattstate) | 📘 设置方块类型的属性状态（全局设置） |
| [SetBlockSwichState](#setblockswichstate) | 💡 设置指定位置功能方块的开关状态（等价于 SetBlockSwitchStatus，源码拼写为 Swich） |
| [GetBlockSwitchStatus](#getblockswitchstatus) | 📘 获取指定位置功能方块的开关状态 |
| [SetBlockSwitchStatus](#setblockswitchstatus) | 📘 设置指定位置功能方块的开关状态 |
| [SetBlockTextureColor](#setblocktexturecolor) | 📘 设置方块纹理颜色（仅支持草块、土块、树叶、花草等方块，其它方块暂不支持；设置后不 |
| [GetBlockToolType](#getblocktooltype) 🔒 | 💡 获取方块的开采工具类型与工具等级 |
| [GetBluePrintBlockInfo](#getblueprintblockinfo) 🔐 | 💡 获取蓝图方块信息 |
| [GetBluePrintManager](#getblueprintmanager) 🔒 | 💡 获取指定玩家当前用于蓝图文件名的递增索引令牌 |
| [GetFacade](#getfacade) | 📘 获取方块类型的外观 |
| [IsLiquidBlock](#isliquidblock) | 📘 判断指定位置的方块是否为液体方块 |
| [LoadObsBluePrint](#loadobsblueprint) 🔐 | 💡 加载观察蓝图 |
| [GetObsBluePrintPos](#getobsblueprintpos) 🔐 | 💡 获取观察蓝图坐标 |
| [GetObsBluePrintStatus](#getobsblueprintstatus) 🔐 | 💡 获取观察蓝图状态 |
| [IsSolidBlock](#issolidblock) | 📘 判断指定位置的方块是否为固体方块 |
| [CreateNormalBluePrintByName](#createnormalblueprintbyname) 🔒 | 💡 按名称在指定坐标与尺寸范围创建一块普通蓝图 |
| [CreateObsBluePrint](#createobsblueprint) 🔐 | 💡 创建观察蓝图 |
| [DestroyBlock](#destroyblock) | 📘 摧毁指定位置的方块 |
| [DeleteBluePrint](#deleteblueprint) 🔐 | 💡 删除蓝图 |
| [PlayAct](#playact) 🔒 | 💡 播放指定坐标方块的动作动画 |
| [PlayAnim](#playanim) | 📘 播放指定位置方块的动作动画 |
| [PlayCrackEffect](#playcrackeffect) | 📘 播放指定位置方块的裂纹特效 |
| [PlayDestroyEffect](#playdestroyeffect) | 📘 播放指定位置方块的损毁特效 |
| [PlayParticleEffect](#playparticleeffect) 🔒 | 💡 在指定坐标（当前世界）播放粒子特效 |
| [StopParticleEffectOnPos](#stopparticleeffectonpos) 🔒 | 💡 停止指定坐标上的粒子特效（按粒子定义路径匹配） |
| [PlayParticleEffectWorld](#playparticleeffectworld) 🔒 | 💡 在世界中按粒子定义播放粒子特效，仅对 TriggerType>0 的粒子生效 |
| [StopParticleEffectWorld](#stopparticleeffectworld) 🔒 | 💡 停止由世界粒子特效接口在指定坐标播放的粒子特效（按粒子定义路径匹配） |
| [StopPlaceObsBluePrint](#stopplaceobsblueprint) 🔐 | 💡 停止观察蓝图 |
| [ReplaceBlock](#replaceblock) | 📘 替换指定位置的方块（支持颜色方块） |
| [ConvertBlockDirToData](#convertblockdirtodata) 🔒 | 💡 将「方块类型 + 朝向(dir)」换算为该方块对应的 data 值，用于放置/替换时传入正确的 data |
| [ReplaceBluePrint](#replaceblueprint) | 📘 在指定位置放置蓝图（未支持多星球） |
| [SaveBluePrintRegionData](#saveblueprintregiondata) 🔐 | 💡 保存蓝图区域数据 |
| [BluePrintSaveAsNewId](#blueprintsaveasnewid) 🔐 | 💡 以新ID保存蓝图 |
| [BluePrintSetUploadInteral](#blueprintsetuploadinteral) 🔐 | 💡 设置蓝图上传间隔 |
| [CaptureAndUploadScreenshot](#captureanduploadscreenshot) 🔐 | 💡 截图并上传 |
| [PlaceBlock](#placeblock) | 📘 在指定位置放置方块（支持颜色方块） |
| [PlaceBluePrint](#placeblueprint) 🔐 | 💡 放置蓝图 |
| [RandomBlockID](#randomblockid) | 📘 在资源库里随机获取一个方块类型ID |
| [UnbindBluePrintRegion](#unbindblueprintregion) 🔐 | 💡 解除绑定蓝图区域 |
| [UnloadObsBluePrint](#unloadobsblueprint) 🔐 | 💡 卸载观察蓝图 |

## 详细接口

## IsAirBlock [​](#isairblock)

`Block:IsAirBlock(x, y, z, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 位置X坐标
  - y: [**`number`**](../enums.md#lua_type) 位置Y坐标
  - z: [**`number`**](../enums.md#lua_type) 位置Z坐标
  - worldId: [**`number`**](../enums.md#lua_type) 星球id(默认当前主机所在星球)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否为空气方块

- 该方法的其他说明：
  判断指定位置的方块是否为空气方块  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isAirBlock = Block:IsAirBlock(x, y, z, WorldId)
```


## SetBlockAll [​](#setblockall)

`Block:SetBlockAll(x, y, z, blockid, data, worldId, btrigger)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量
  - blockid: [**`number/string`**](../enums.md#lua_type) 方块类型ID
  - data: [**`number`**](../enums.md#lua_type) 方块 data 值（默认 0）
  - worldId: [**`number`**](../enums.md#lua_type) 星球/世界id(默认当前主机所在星球)
  - btrigger: [**`boolean`**](../enums.md#lua_type) 是否触发方块增删事件（源码默认 true；false 时抑制触发）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  在指定坐标设置方块（含 data，支持颜色方块与 2 格大小方块）。btrigger 控制是否触发方块增删事件（默认 true）；成功 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 在指定坐标设置方块（含 data，支持颜色方块与 2 格大小方块）
    local result = Block:SetBlockAll(0, 0, 0, 101, 0, 0, true)
    print(result)
```

**参数说明**

- `data`：方块 data 值（默认 `0`）；颜色方块应传对应颜色 data。
- `btrigger`：是否触发方块增删事件，**源码默认 `true`**；传 `false` 时会以 `world:AddTriggerBlockAddRemoveFlag()` / `RemoveTriggerBlockAddRemoveFlag()` 包裹写入以抑制触发。

对 2 格大小方块（`BlockApi:is2Sizeblock`）走 `world:setBlockEx`，普通方块走 `world:setBlockAll(..., 3)`。

```lua
local ok = Block:SetBlockAll(x, y, z, blockid, 0, WorldId, true)
```


## GetBlockCfgID [​](#getblockcfgid)

`Block:GetBlockCfgID(x, y, z, worldId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量
  - worldId: [**`number`**](../enums.md#lua_type) 星球/世界id(默认当前主机所在星球)

- 返回值及类型：
  - result: [**`nil/number`**](../enums.md#lua_type) 返回获取到的方块配置ID（类型：nil/number）

- 该方法的其他说明：
  获取指定位置方块的配置ID（引擎原始方块ID，不做自定义资源ID映射，区别于 GetBlockID）。取不到返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定位置方块的配置ID（引擎原始方块ID，不做自定义资源ID映射，区别于 GetBlockID）
    local result = Block:GetBlockCfgID(0, 0, 0, 0)
    print(result)
```


## SetBlockColor [​](#setblockcolor)

`Block:SetBlockColor(x, y, z, color, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 位置X坐标
  - y: [**`number`**](../enums.md#lua_type) 位置Y坐标
  - z: [**`number`**](../enums.md#lua_type) 位置Z坐标
  - color: [**`number`**](../enums.md#lua_type) 颜色值
  - worldId: [**`number`**](../enums.md#lua_type) 星球id(默认当前主机所在星球)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  设置指定位置方块的颜色（仅支持颜色方块）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local success = Block:SetBlockColor(x, y, z, 0XFF0000, WorldId)
```


## GetBlockData [​](#getblockdata)

`Block:GetBlockData(x, y, z, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 位置X坐标
  - y: [**`number`**](../enums.md#lua_type) 位置Y坐标
  - z: [**`number`**](../enums.md#lua_type) 位置Z坐标
  - worldId: [**`number`**](../enums.md#lua_type) 星球id(默认当前主机所在星球)

- 返回值及类型：
  - num: [**`number`**](../enums.md#lua_type) 方块data数据值

- 该方法的其他说明：
  获取指定位置方块的data数据  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local blockData = Block:GetBlockData(x, y, z, WorldId)
```


## SetBlockData [​](#setblockdata)

`Block:SetBlockData(x, y, z, data, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 位置X坐标
  - y: [**`number`**](../enums.md#lua_type) 位置Y坐标
  - z: [**`number`**](../enums.md#lua_type) 位置Z坐标
  - data: [**`number`**](../enums.md#lua_type) 方块数据
  - worldId: [**`number`**](../enums.md#lua_type) 星球id(默认当前主机所在星球)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  设置指定位置方块的data数据（更新当前位置方块）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local bool = Block:SetBlockData(x, y, z, data, worldId)
```


## GetBlockDataByDir [​](#getblockdatabydir)

`Block:GetBlockDataByDir(blockid, dir)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - blockid: [**`number/string`**](../enums.md#lua_type) 方块类型ID
  - dir: [**`number`**](../enums.md#lua_type) 方块朝向/角度；取值见[枚举参考 · `FaceDir`](../enums.md#cmpenv-facedir)（共 7 项，如 `FaceDir.NegX`）

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 该朝向对应的方块 data 值；blockid/dir 无效或查询失败返回 nil

- 该方法的其他说明：
  根据方块类型与朝向(dir)反查其对应的 data 值。成功返回 data，blockid/dir 无效或查询失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据方块类型与朝向(dir)反查其对应的 data 值
    local result = Block:GetBlockDataByDir(101, 0)
    print(result)
```


## GetBlockDefDesc [​](#getblockdefdesc)

`Block:GetBlockDefDesc(blockid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - blockid: [**`number / string`**](../enums.md#lua_type) 方块类型ID

- 返回值及类型：
  - value: [**`string`**](../enums.md#lua_type) 方块描述

- 该方法的其他说明：
  获取方块类型的描述  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local blockDefDesc = Block:GetBlockDefDesc(100)
```


## GetBlockDefName [​](#getblockdefname)

`Block:GetBlockDefName(blockid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - blockid: [**`number / string`**](../enums.md#lua_type) 方块类型ID

- 返回值及类型：
  - name: [**`string`**](../enums.md#lua_type) 方块名称

- 该方法的其他说明：
  获取方块类型的名称  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local blockDefName = Block:GetBlockDefName(100)
```


## GetBlockDefType [​](#getblockdeftype)

`Block:GetBlockDefType(blockid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - blockid: [**`number/string`**](../enums.md#lua_type) 方块类型ID

- 返回值及类型：
  - result: [**`nil/number`**](../enums.md#lua_type) 方块定义类型(Type)；blockid 无效或无定义返回 nil

- 该方法的其他说明：
  获取方块的定义类型（方块配置 Type 字段，数值枚举）。blockid 无效或无定义返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取方块的定义类型（方块配置 Type 字段，数值枚举）
    local result = Block:GetBlockDefType(101)
    print(result)
```


## GetBlockDir [​](#getblockdir)

`Block:GetBlockDir(x, y, z, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 位置X坐标
  - y: [**`number`**](../enums.md#lua_type) 位置Y坐标
  - z: [**`number`**](../enums.md#lua_type) 位置Z坐标
  - worldId: [**`number`**](../enums.md#lua_type) 星球id(默认当前主机所在星球)

- 返回值及类型：
  - num: [**`number`**](../enums.md#lua_type) 方块朝向（FaceDir枚举）；取值见[枚举参考 · `FaceDir`](../enums.md#cmpenv-facedir)（共 7 项，如 `FaceDir.NegX`）

- 该方法的其他说明：
  获取指定位置方块的朝向  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local blockDir = Block:GetBlockDir(x, y, z, WorldId)
```


## SetBlockDir [​](#setblockdir)

`Block:SetBlockDir(x, y, z, dir, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 位置X坐标
  - y: [**`number`**](../enums.md#lua_type) 位置Y坐标
  - z: [**`number`**](../enums.md#lua_type) 位置Z坐标
  - dir: [**`number`**](../enums.md#lua_type) 方向值(FaceDir枚举) FaceDir；取值见[枚举参考 · `FaceDir`](../enums.md#cmpenv-facedir)（共 7 项，如 `FaceDir.NegX`）
  - worldId: [**`number`**](../enums.md#lua_type) 星球id(默认当前主机所在星球)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  设置指定位置方块的方向  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local success = Block:SetBlockDir(x, y, z, FaceDir.PosZ, WorldId)

-- self:ThreadWait(1)
```


## GetBlockDropExp [​](#getblockdropexp)

`Block:GetBlockDropExp(blockid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - blockid: [**`number / string`**](../enums.md#lua_type) 方块ID

- 返回值及类型：
  - num: [**`number`**](../enums.md#lua_type) 经验值

- 该方法的其他说明：
  获取方块的采集经验值  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local exp = Block:GetBlockDropExp(100,1)
```


## GetBlockDropItemType [​](#getblockdropitemtype)

`Block:GetBlockDropItemType(blockid, itype)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - blockid: [**`number / string`**](../enums.md#lua_type) 方块ID
  - itype: [**`number`**](../enums.md#lua_type) 类型（1手持敲方块，2手持道具正确，3手持道具不正确）；取值见[枚举参考 · `BlockDropType`](../enums.md#native-blockdroptype)（共 3 项，如 `1`（HandMine））

- 返回值及类型：
  - obj: [**`table`**](../enums.md#lua_type) 掉落道具信息{itemid,itemnum,odds} 道具ID、数量、概率

- 返回表字段：

  返回掉落道具信息表：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `itemid` | number | 掉落道具 ID |
  | `itemnum` | number | 掉落数量 |
  | `odds` | number | 掉落概率（万分比/百分比取决于配置） |

  ```lua
  local info = Block:GetBlockDropItemType(101, 1)
  print(info and info.itemid, info and info.num)
  ```

- 该方法的其他说明：
  获取方块掉落物信息  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local info = Block:GetBlockDropItemType(101, 1)

if info then
    print("掉落道具:", info.itemid, "数量:", info.itemnum, "概率:", info.odds)
end
```


## GetBlockID [​](#getblockid)

`Block:GetBlockID(x, y, z, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 位置X坐标
  - y: [**`number`**](../enums.md#lua_type) 位置Y坐标
  - z: [**`number`**](../enums.md#lua_type) 位置Z坐标
  - worldId: [**`number`**](../enums.md#lua_type) 星球id(默认当前主机所在星球)

- 返回值及类型：
  - id: [**`number`**](../enums.md#lua_type) 方块类型ID

- 该方法的其他说明：
  获取指定位置的方块类型ID  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local blockID = Block:GetBlockID(x, y, z, WorldId)
```


## GetBlockPowerStatus [​](#getblockpowerstatus)

`Block:GetBlockPowerStatus(x, y, z, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 位置X坐标
  - y: [**`number`**](../enums.md#lua_type) 位置Y坐标
  - z: [**`number`**](../enums.md#lua_type) 位置Z坐标
  - worldId: [**`number`**](../enums.md#lua_type) 星球id(默认当前主机所在星球)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否通电

- 该方法的其他说明：
  获取指定位置方块的通电状态  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local status = Block:GetBlockPowerStatus(x, y, z, WorldId)
```


## GetBlockSettingAttState [​](#getblocksettingattstate)

`Block:GetBlockSettingAttState(blockid, atttype, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - blockid: [**`number / string`**](../enums.md#lua_type) 方块类型ID
  - atttype: [**`number`**](../enums.md#lua_type) 属性枚举(BlockLimits) BlockLimits；取值见[枚举参考 · `BlockLimits`](../enums.md#cmpenv-blocklimits)（共 5 项，如 `BlockLimits.EnableDestroyed`）
  - worldId: [**`number`**](../enums.md#lua_type) 星球id(默认当前主机所在星球)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否开启

- 该方法的其他说明：
  获取方块类型的属性状态（全局设置）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local state = Block:GetBlockSettingAttState(100, BlockAttr.ExplodeResistance, WorldId)
```


## SetBlockSettingAttState [​](#setblocksettingattstate)

`Block:SetBlockSettingAttState(blockid, atttype, switch, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - blockid: [**`number / string`**](../enums.md#lua_type) 方块类型ID
  - atttype: [**`number`**](../enums.md#lua_type) 属性枚举(BlockLimits) BlockLimits；取值见[枚举参考 · `BlockLimits`](../enums.md#cmpenv-blocklimits)（共 5 项，如 `BlockLimits.EnableDestroyed`）
  - switch: [**`boolean`**](../enums.md#lua_type) 是否开启
  - worldId: [**`number`**](../enums.md#lua_type) 星球id(默认当前主机所在星球)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  设置方块类型的属性状态（全局设置）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 设置爆炸抗性打开

local success = Block:SetBlockSettingAttState(100, BlockAttr.ExplodeResistance, true, WorldId)
```


## SetBlockSwichState [​](#setblockswichstate)

`Block:SetBlockSwichState(x, y, z, isactive, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量
  - isactive: [**`boolean`**](../enums.md#lua_type) 是否开启(激活)
  - worldId: [**`number`**](../enums.md#lua_type) 星球/世界id(默认当前主机所在星球)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否设置成功（等价于 SetBlockSwitchStatus 的返回值）

- 该方法的其他说明：
  设置指定位置功能方块的开关状态（等价于 SetBlockSwitchStatus，源码拼写为 Swich）。成功返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置指定位置功能方块的开关状态（等价于 SetBlockSwitchStatus，源码拼写为 Swich）
    local result = Block:SetBlockSwichState(0, 0, 0, true, 0)
    print(result)
```


## GetBlockSwitchStatus [​](#getblockswitchstatus)

`Block:GetBlockSwitchStatus(x, y, z, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 位置X坐标
  - y: [**`number`**](../enums.md#lua_type) 位置Y坐标
  - z: [**`number`**](../enums.md#lua_type) 位置Z坐标
  - worldId: [**`number`**](../enums.md#lua_type) 星球id(默认当前主机所在星球)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否开启

- 该方法的其他说明：
  获取指定位置功能方块的开关状态  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local status = Block:GetBlockSwitchStatus(x, y, z, WorldId)
```


## SetBlockSwitchStatus [​](#setblockswitchstatus)

`Block:SetBlockSwitchStatus(x, y, z, isactive, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 位置X坐标
  - y: [**`number`**](../enums.md#lua_type) 位置Y坐标
  - z: [**`number`**](../enums.md#lua_type) 位置Z坐标
  - isactive: [**`boolean`**](../enums.md#lua_type) 是否开启
  - worldId: [**`number`**](../enums.md#lua_type) 星球id(默认当前主机所在星球)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  设置指定位置功能方块的开关状态  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local bool = Block:SetBlockSwitchStatus(x, y, z, isactive, worldId)
```


## SetBlockTextureColor [​](#setblocktexturecolor)

`Block:SetBlockTextureColor(blockid, color, alpha, slotindex)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：广播

- 参数及类型：
  - blockid: [**`number`**](../enums.md#lua_type) 方块ID
  - color: [**`number`**](../enums.md#lua_type) 颜色值(0:还原默认颜色)
  - alpha: [**`number`**](../enums.md#lua_type) 混合比例(0-100)
  - slotindex: [**`number`**](../enums.md#lua_type) 材质槽索引(默认1)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  设置方块纹理颜色（仅支持草块、土块、树叶、花草等方块，其它方块暂不支持；设置后不会存档；玩法转编辑后需要重进地图才可还原）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local bool = Block:SetBlockTextureColor(blockid, color, alpha, slotindex)
```


## GetBlockToolType [​](#getblocktooltype)

`Block:GetBlockToolType(blockid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - blockid: [**`number/string`**](../enums.md#lua_type) 方块类型ID

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 依次返回 开采工具类型(MineTool)、工具等级(ToolLevel)（多返回值）；无定义返回 nil

- 该方法的其他说明：
  获取方块的开采工具类型与工具等级。依次返回 工具类型、工具等级（多返回值）；无定义或 blockid 无效返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取方块的开采工具类型与工具等级
    local result = Block:GetBlockToolType(101)
    print(result)
```


## GetBluePrintBlockInfo [​](#getblueprintblockinfo)

`Block:GetBluePrintBlockInfo(blueprintid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_InternalApi"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - blueprintid: [**`string`**](../enums.md#lua_type) 蓝图ID

- 返回值及类型：
  - result: [**`boolean/table`**](../enums.md#lua_type) 返回获取到的蓝图方块信息（类型：boolean/table）

- 返回表字段：

  返回蓝图方块信息表（字段随蓝图配置；失败返回 `false`）：

  ```lua
  local info = Block:GetBluePrintBlockInfo(1001)
  if info and info ~= false then for k, v in pairs(info) do print(k, v) end end
  ```

- 该方法的其他说明：
  获取蓝图方块信息。内部通过调用 `WbpBluePrintManager:GetBluePrintBlockInfo` 等接口完成。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local info = Block:GetBluePrintBlockInfo(1001)

if info then
    for k, v in pairs(info) do
        print(k, v)
    end
end
```


## GetBluePrintManager [​](#getblueprintmanager)

`Block:GetBluePrintManager(uin)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 为 uin 生成的单调递增索引令牌（基于 秒+毫秒），用于蓝图文件名

- 该方法的其他说明：
  获取指定玩家当前用于蓝图文件名的递增索引令牌。基于 秒+毫秒 生成并缓存，保证同一秒内单调递增。返回 number。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定玩家当前用于蓝图文件名的递增索引令牌
    local result = Block:GetBluePrintManager(Player:GetHostUin())
    print(result)
```

**注意：返回的不是“管理器对象”**

尽管名为 `GetBluePrintManager`，源码返回的是一个**按 `uin` 递增的索引令牌**（基于当前秒 + 毫秒时间戳，同一秒内保证单调递增），供 `CreateObsBluePrint` 拼装蓝图文件名（`UGCBluePrintMgrIns:GetBluePrintFileName(idx, uin)`）使用。返回类型为 `number`。

```lua
local idx = Block:GetBluePrintManager(uin)
```


## GetFacade [​](#getfacade)

`Block:GetFacade(blockid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - blockid: [**`number / string`**](../enums.md#lua_type) 方块类型ID或方块预制ID

- 返回值及类型：
  - value: [**`string`**](../enums.md#lua_type) 方块类型外观

- 该方法的其他说明：
  获取方块类型的外观  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 官方默认方块示例

local facade1 = Block:GetFacade(100)

if facade1 == nil then

    print("facade1 is nil")

end

-- 自定义方块示例

local facade2 = Block:GetFacade('r0_7495946400275515402_23048')

if facade2 == nil then

    print("facade2 is nil")

end
```


## IsLiquidBlock [​](#isliquidblock)

`Block:IsLiquidBlock(x, y, z, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 位置X坐标
  - y: [**`number`**](../enums.md#lua_type) 位置Y坐标
  - z: [**`number`**](../enums.md#lua_type) 位置Z坐标
  - worldId: [**`number`**](../enums.md#lua_type) 星球id(默认当前主机所在星球)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否为液体方块

- 该方法的其他说明：
  判断指定位置的方块是否为液体方块  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isLiquidBlock = Block:IsLiquidBlock(x, y, z, WorldId)
```


## LoadObsBluePrint [​](#loadobsblueprint)

`Block:LoadObsBluePrint(blueprintid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_InternalApi"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - blueprintid: [**`string`**](../enums.md#lua_type) 蓝图ID

- 返回值及类型：
  - result: [**`boolean/number`**](../enums.md#lua_type) 返回获取到的观察蓝图（类型：boolean/number）

- 该方法的其他说明：
  加载观察蓝图。内部通过调用 `WbpBluePrintManager:LuaLoadObsBluePrint` 等接口完成。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 加载观察蓝图
    local result = Block:LoadObsBluePrint(1001)
    print(result)
```


## GetObsBluePrintPos [​](#getobsblueprintpos)

`Block:GetObsBluePrintPos(blueprintid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_InternalApi"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - blueprintid: [**`string`**](../enums.md#lua_type) 蓝图ID

- 返回值及类型：
  - result: [**`boolean/table`**](../enums.md#lua_type) 返回获取到的观察蓝图坐标（类型：boolean/table）

- 返回表字段：

  返回观察者蓝图的**包围范围**（`blueprintid` 非法或取不到返回 `false`）：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `min.x` / `min.y` / `min.z` | number | 区域最小角坐标 |
  | `max.x` / `max.y` / `max.z` | number | 区域最大角坐标 |

  ```lua
  local range = Block:GetObsBluePrintPos("blueprint1")
  if range and range ~= false then
      print(range.min.x, range.min.y, range.min.z)
      print(range.max.x, range.max.y, range.max.z)
  end
  ```

- 该方法的其他说明：
  获取观察蓝图坐标。内部通过调用 `WbpBluePrintManager:GetObsBluePrintPos` 等接口完成。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取观察蓝图坐标
    local result = Block:GetObsBluePrintPos(1001)
    print(result)
```


## GetObsBluePrintStatus [​](#getobsblueprintstatus)

`Block:GetObsBluePrintStatus(blueprintid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_InternalApi"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - blueprintid: [**`string`**](../enums.md#lua_type) 蓝图ID

- 返回值及类型：
  - result: [**`boolean/number`**](../enums.md#lua_type) 返回获取到的观察蓝图状态（类型：boolean/number）

- 该方法的其他说明：
  获取观察蓝图状态。内部通过调用 `WbpBluePrintManager:GetObsBluePrintStatus` 等接口完成。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取观察蓝图状态
    local result = Block:GetObsBluePrintStatus(1001)
    print(result)
```


## IsSolidBlock [​](#issolidblock)

`Block:IsSolidBlock(x, y, z, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 位置X坐标
  - y: [**`number`**](../enums.md#lua_type) 位置Y坐标
  - z: [**`number`**](../enums.md#lua_type) 位置Z坐标
  - worldId: [**`number`**](../enums.md#lua_type) 星球id(默认当前主机所在星球)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否为固体方块

- 该方法的其他说明：
  判断指定位置的方块是否为固体方块  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isSolidBlock = Block:IsSolidBlock(x, y, z, WorldId)
```


## CreateNormalBluePrintByName [​](#createnormalblueprintbyname)

`Block:CreateNormalBluePrintByName(pos, dim, name, worldId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - pos: [**`table`**](../enums.md#lua_type) 起始坐标 {x,y,z}（可含 worldId/mapId）
  - dim: [**`table`**](../enums.md#lua_type) 蓝图尺寸/范围 {x,y,z}
  - name: [**`string`**](../enums.md#lua_type) 字符串内容
  - worldId: [**`number`**](../enums.md#lua_type) 星球/世界id(默认当前主机所在星球)

- 参数结构说明：

  **`dim`**

  `dim` 为蓝图覆盖范围（各轴长度，单位：格）：

  | 键 | 类型 | 说明 |
  | --- | --- | --- |
  | `x` / `y` / `z` | number | 三个方向上的长度，需 > 0 |

  ```lua
  Block:CreateNormalBluePrintByName({ x = 0, y = 50, z = 0 }, { x = 10, y = 10, z = 10 }, "小屋蓝图", 0)
  ```

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否创建成功

- 该方法的其他说明：
  按名称在指定坐标与尺寸范围创建一块普通蓝图。dim 为蓝图尺寸 {x,y,z}，worldId 缺省取 pos.worldId/mapId；成功返回 true，需 UGCBluePrintMgr 可用。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 按名称在指定坐标与尺寸范围创建一块普通蓝图
    local result = Block:CreateNormalBluePrintByName({x=0, y=0, z=0}, {x=0, y=0, z=0}, "小屋蓝图", 0)
    print(result)
```


## CreateObsBluePrint [​](#createobsblueprint)

`Block:CreateObsBluePrint(uin, x, y, z, worldId)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_InternalApi"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量
  - worldId: [**`number`**](../enums.md#lua_type) 星球/世界id(默认当前主机所在星球)

- 返回值及类型：
  - result: [**`boolean/number`**](../enums.md#lua_type) 返回创建出的观察蓝图（失败为 nil）

- 该方法的其他说明：
  创建观察蓝图。内部通过调用 `UGCBluePrintMgrIns:GetBluePrintFileName`、`WbpBluePrintManager:CreateObsBluePrint` 等接口完成。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 创建观察蓝图
    local result = Block:CreateObsBluePrint(Player:GetHostUin(), 0, 0, 0, 0)
    print(result)
```


## DestroyBlock [​](#destroyblock)

`Block:DestroyBlock(x, y, z, dropitem, worldId, btrigger)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 位置X坐标
  - y: [**`number`**](../enums.md#lua_type) 位置Y坐标
  - z: [**`number`**](../enums.md#lua_type) 位置Z坐标
  - dropitem: [**`boolean`**](../enums.md#lua_type) 是否掉落物品(默认false)
  - worldId: [**`number`**](../enums.md#lua_type) 星球id(默认当前主机所在星球)
  - btrigger: [**`boolean`**](../enums.md#lua_type) 是否触发全局事件(默认true)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  摧毁指定位置的方块  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 删除方块，没有掉落物

local success = Block:DestroyBlock(x, y, z, false, WorldId)
```


## DeleteBluePrint [​](#deleteblueprint)

`Block:DeleteBluePrint(blueprintid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_InternalApi"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - blueprintid: [**`string`**](../enums.md#lua_type) 蓝图ID

- 返回值及类型：
  - result: [**`boolean/number`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  删除蓝图。内部通过调用 `WbpBluePrintManager:UnBindBluePrint` 等接口完成。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 删除蓝图
    local result = Block:DeleteBluePrint(1001)
    print(result)
```


## PlayAct [​](#playact)

`Block:PlayAct(x, y, z, animid, playmode)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量
  - animid: [**`number`**](../enums.md#lua_type) 动画ID
  - playmode: [**`number`**](../enums.md#lua_type) 模式；取值见[枚举参考 · `AnimMode`](../enums.md#cmpenv-animmode)（共 4 项，如 `AnimMode.Loop`）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  播放指定坐标方块的动作动画。animid 为动作ID，playmode 为播放模式(AnimMode)；成功 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 播放指定坐标方块的动作动画
    local result = Block:PlayAct(0, 0, 0, 1, AnimMode.Loop)
    print(result)
```


## PlayAnim [​](#playanim)

`Block:PlayAnim(pos, animid, speed, loop, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - pos: [**`table`**](../enums.md#lua_type) 位置坐标{x=x,y=y,z=z}
  - animid: [**`number / string`**](../enums.md#lua_type) 动作ID
  - speed: [**`number`**](../enums.md#lua_type) 播放速度(默认1)
  - loop: [**`number`**](../enums.md#lua_type) 循环模式(AnimMode枚举) AnimMode；取值见[枚举参考 · `AnimMode`](../enums.md#cmpenv-animmode)（共 4 项，如 `AnimMode.Loop`）
  - worldId: [**`number`**](../enums.md#lua_type) 星球id(默认当前主机所在星球)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  播放指定位置方块的动作动画  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local success = Block:PlayAnim({x = x, y = y, z = z}, 100100, 1, AnimMode.Default, WorldId)
```


## PlayCrackEffect [​](#playcrackeffect)

`Block:PlayCrackEffect(x, y, z, process, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 位置X坐标
  - y: [**`number`**](../enums.md#lua_type) 位置Y坐标
  - z: [**`number`**](../enums.md#lua_type) 位置Z坐标
  - process: [**`number`**](../enums.md#lua_type) 进度(-1~10)
  - worldId: [**`number`**](../enums.md#lua_type) 星球id(默认当前主机所在星球)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  播放指定位置方块的裂纹特效  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local process = 10

local success = Block:PlayCrackEffect(x, y, z,process, WorldId)
```


## PlayDestroyEffect [​](#playdestroyeffect)

`Block:PlayDestroyEffect(x, y, z, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 位置X坐标
  - y: [**`number`**](../enums.md#lua_type) 位置Y坐标
  - z: [**`number`**](../enums.md#lua_type) 位置Z坐标
  - worldId: [**`number`**](../enums.md#lua_type) 星球id(默认当前主机所在星球)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  播放指定位置方块的损毁特效  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local success = Block:PlayDestroyEffect(x, y, z, WorldId)
```


## PlayParticleEffect [​](#playparticleeffect)

`Block:PlayParticleEffect(x, y, z, particleId, scale, ptime)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量
  - particleId: [**`number`**](../enums.md#lua_type) 粒子特效ID
  - scale: [**`number`**](../enums.md#lua_type) 特效缩放比例
  - ptime: [**`number`**](../enums.md#lua_type) 持续时长(秒)（内部×20 帧，≤0 表示持续播放）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  在指定坐标（当前世界）播放粒子特效。scale 与 ptime 均为必填；ptime 为持续秒数（内部×20 帧，≤0 表示持续播放）。成功 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 在指定坐标（当前世界）播放粒子特效
    local result = Block:PlayParticleEffect(0, 0, 0, 1001, 1, 3)
    print(result)
```

**`ptime` 单位与行为**

`ptime` 为**持续秒数**（源码内部 ×20 换算为帧）；`ptime ≤ 0`（或不传有效时长）时按 `-1` 处理，表示持续播放。`scale`、`ptime` 均为必填，缺失直接返回 false。

```lua
local ok = Block:PlayParticleEffect(x, y, z, particleId, 1, 3)
```

> ⚠️ 与 `PlayParticleEffectWorld` 的区别：本接口走 `CurWorld:playParticleEffect`（当前世界）；后者走效果管理器 `playParticleEffectForTrigger` 且要求粒子 `def.TriggerType > 0`。


## StopParticleEffectOnPos [​](#stopparticleeffectonpos)

`Block:StopParticleEffectOnPos(x, y, z, particleId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量
  - particleId: [**`number`**](../enums.md#lua_type) 粒子特效ID

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  停止指定坐标上的粒子特效（按粒子定义路径匹配）。成功 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 停止指定坐标上的粒子特效（按粒子定义路径匹配）
    local result = Block:StopParticleEffectOnPos(0, 0, 0, 1001)
    print(result)
```


## PlayParticleEffectWorld [​](#playparticleeffectworld)

`Block:PlayParticleEffectWorld(x, y, z, particleId, scale, ptime)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量
  - particleId: [**`number`**](../enums.md#lua_type) 粒子特效ID
  - scale: [**`number`**](../enums.md#lua_type) 特效缩放比例（默认 1）
  - ptime: [**`number`**](../enums.md#lua_type) 持续时长(秒)（内部×20 帧）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  在世界中按粒子定义播放粒子特效，仅对 TriggerType>0 的粒子生效。ptime 为持续秒数（内部×20 帧），scale 默认 1；成功 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 在世界中按粒子定义播放粒子特效，仅对 TriggerType>0 的粒子生效
    local result = Block:PlayParticleEffectWorld(0, 0, 0, 1001, 1, 3)
    print(result)
```


## StopParticleEffectWorld [​](#stopparticleeffectworld)

`Block:StopParticleEffectWorld(x, y, z, particleId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量
  - particleId: [**`number`**](../enums.md#lua_type) 粒子特效ID

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  停止由世界粒子特效接口在指定坐标播放的粒子特效（按粒子定义路径匹配）。成功 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 停止由世界粒子特效接口在指定坐标播放的粒子特效（按粒子定义路径匹配）
    local result = Block:StopParticleEffectWorld(0, 0, 0, 1001)
    print(result)
```


## StopPlaceObsBluePrint [​](#stopplaceobsblueprint)

`Block:StopPlaceObsBluePrint(blueprintid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_InternalApi"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - blueprintid: [**`string`**](../enums.md#lua_type) 蓝图ID

- 返回值及类型：
  - result: [**`boolean/number`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  停止观察蓝图。内部通过调用 `WbpBluePrintManager:StopPlace` 等接口完成。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 停止观察蓝图
    local result = Block:StopPlaceObsBluePrint(1001)
    print(result)
```


## ReplaceBlock [​](#replaceblock)

`Block:ReplaceBlock(blockid, x, y, z, face, color, worldId, btrigger)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - blockid: [**`number / string`**](../enums.md#lua_type) 方块类型ID
  - x: [**`number`**](../enums.md#lua_type) 位置X坐标
  - y: [**`number`**](../enums.md#lua_type) 位置Y坐标
  - z: [**`number`**](../enums.md#lua_type) 位置Z坐标
  - face: [**`number`**](../enums.md#lua_type) 朝向(默认0)；取值见[枚举参考 · `FaceDir`](../enums.md#cmpenv-facedir)（共 7 项，如 `FaceDir.NegX`）
  - color: [**`number / string`**](../enums.md#lua_type) 十六进制颜色值(0XFFFFFF 颜色方块类型才生效，默认-1)
  - worldId: [**`number`**](../enums.md#lua_type) 星球id(默认当前主机所在星球)
  - btrigger: [**`boolean`**](../enums.md#lua_type) 是否触发全局事件(默认true)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  替换指定位置的方块（支持颜色方块）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local success = Block:ReplaceBlock(105, x, y, z, nil, nil, WorldId)
```


## ConvertBlockDirToData [​](#convertblockdirtodata)

`Block:ConvertBlockDirToData(blockid, data, dir)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - blockid: [**`number/string`**](../enums.md#lua_type) 方块类型ID
  - data: [**`number`**](../enums.md#lua_type) 基础 data 值（透传，部分方块需要）
  - dir: [**`number`**](../enums.md#lua_type) 方块朝向/角度；取值见[枚举参考 · `FaceDir`](../enums.md#cmpenv-facedir)（共 7 项，如 `FaceDir.NegX`）

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 换算后的方块 data 值；blockid 无效或换算失败返回 nil

- 该方法的其他说明：
  将「方块类型 + 朝向(dir)」换算为该方块对应的 data 值，用于放置/替换时传入正确的 data。成功返回换算后的 data，blockid 无效或换算失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 将「方块类型 + 朝向(dir)」换算为该方块对应的 data 值，用于放置/替换时传入正确的 data
    local result = Block:ConvertBlockDirToData(101, 0, 0)
    print(result)
```

**用途**

把「方块类型 + 朝向(`dir`)」换算成放置该方块时应写入的 `data` 值，适用于有朝向的方块。

```lua
local data = Block:ConvertBlockDirToData(blockid, 0, dir)
```

> ⚠️ 与 `GetBlockDataByDir` 方向相反：本方法由 (blockid, 基础data, dir) 换算最终 data；`GetBlockDataByDir` 由 (blockid, dir) 直接取该朝向的 data。


## ReplaceBluePrint [​](#replaceblueprint)

`Block:ReplaceBluePrint(x, y, z, blueprint, angle, mirror, placeMode, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 位置X坐标
  - y: [**`number`**](../enums.md#lua_type) 位置Y坐标
  - z: [**`number`**](../enums.md#lua_type) 位置Z坐标
  - blueprint: [**`string`**](../enums.md#lua_type) 蓝图资源ID
  - angle: [**`number`**](../enums.md#lua_type) 旋转角度
  - mirror: [**`boolean`**](../enums.md#lua_type) 是否镜像
  - placeMode: [**`boolean`**](../enums.md#lua_type) 是否蓝图区域全部覆盖

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  在指定位置放置蓝图（未支持多星球）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local success = Block:ReplaceBluePrint(x, y, z, [=[1,bp6666_1679897969_0_]=], 90, false, true)
```


## SaveBluePrintRegionData [​](#saveblueprintregiondata)

`Block:SaveBluePrintRegionData(pos1, pos2, blueprintid, worldId)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_InternalApi"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - pos1: [**`table`**](../enums.md#lua_type) 坐标/对象
  - pos2: [**`table`**](../enums.md#lua_type) 坐标/对象
  - blueprintid: [**`string`**](../enums.md#lua_type) 蓝图ID
  - worldId: [**`number`**](../enums.md#lua_type) 星球/世界id(默认当前主机所在星球)

- 返回值及类型：
  - result: [**`boolean/table`**](../enums.md#lua_type) 返回蓝图区域数据（类型：boolean/table）

- 返回表字段：

  返回保存后的蓝图区域数据表（失败返回 `false`）：

  ```lua
  local data = Block:SaveBluePrintRegionData({ x = 0, y = 0, z = 0 }, { x = 10, y = 10, z = 10 }, 1001, 0)
  ```

- 该方法的其他说明：
  保存蓝图区域数据。内部通过调用 `WbpBluePrintManager:SaveBluePrintRegionData` 等接口完成。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 保存蓝图区域数据
    local result = Block:SaveBluePrintRegionData({ x = 0, y = 0, z = 0 }, { x = 10, y = 10, z = 10 }, 1001, 0)
    print(result)
```


## BluePrintSaveAsNewId [​](#blueprintsaveasnewid)

`Block:BluePrintSaveAsNewId(blueprintid, targetBlueprintid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_InternalApi"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - blueprintid: [**`string`**](../enums.md#lua_type) 蓝图ID
  - targetBlueprintid: [**`table`**](../enums.md#lua_type) 表/数据结构

- 返回值及类型：
  - result: [**`boolean/number`**](../enums.md#lua_type) 返回蓝图新ID（类型：boolean/number）

- 该方法的其他说明：
  以新ID保存蓝图。内部通过调用 `WbpBluePrintManager:BluePrintSaveAsNewId` 等接口完成。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 以新ID保存蓝图
    local result = Block:BluePrintSaveAsNewId(1001, 1002)
    print(result)
```


## BluePrintSetUploadInteral [​](#blueprintsetuploadinteral)

`Block:BluePrintSetUploadInteral(interval)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_InternalApi"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - interval: [**`number`**](../enums.md#lua_type) 时间/时长(毫秒)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回蓝图上传间隔（类型：boolean）

- 该方法的其他说明：
  设置蓝图上传间隔。内部通过调用 `WbpBluePrintManager:SetUploadInteral` 等接口完成。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置蓝图上传间隔
    local result = Block:BluePrintSetUploadInteral(1)
    print(result)
```


## CaptureAndUploadScreenshot [​](#captureanduploadscreenshot)

`Block:CaptureAndUploadScreenshot(objid, width, height, hideUI)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_InternalApi"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - width: [**`number`**](../enums.md#lua_type) 长度/尺寸分量
  - height: [**`number`**](../enums.md#lua_type) 长度/尺寸分量
  - hideUI: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回和上传截图（类型：boolean）

- 该方法的其他说明：
  截图并上传。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 截图并上传
    local result = Block:CaptureAndUploadScreenshot(Player:GetHostUin(), 2, 2, true)
    print(result)
```


## PlaceBlock [​](#placeblock)

`Block:PlaceBlock(blockid, x, y, z, face, color, worldId, btrigger)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - blockid: [**`number / string`**](../enums.md#lua_type) 方块类型ID
  - x: [**`number`**](../enums.md#lua_type) 位置X坐标
  - y: [**`number`**](../enums.md#lua_type) 位置Y坐标
  - z: [**`number`**](../enums.md#lua_type) 位置Z坐标
  - face: [**`number`**](../enums.md#lua_type) 朝向(默认0)；取值见[枚举参考 · `FaceDir`](../enums.md#cmpenv-facedir)（共 7 项，如 `FaceDir.NegX`）
  - color: [**`number / string`**](../enums.md#lua_type) 十六进制颜色值(0XFFFFFF 颜色方块类型才生效，默认-1)
  - worldId: [**`number`**](../enums.md#lua_type) 星球id(默认当前主机所在星球)
  - btrigger: [**`boolean`**](../enums.md#lua_type) 是否触发全局事件(默认true)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  在指定位置放置方块（支持颜色方块）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 摆放方块，376 是方块ID，x, y, z 是位置，FaceDir.PosX 是方向，0XFFFFFF 是颜色

local success2 = Block:PlaceBlock(376, x, y, z, FaceDir.PosX, nil, WorldId)

 -- 创建颜色方块

 local success = Block:PlaceBlock(605, x + 1, y, z, FaceDir.PosX, 0XFFFFFF, WorldId)
```


## PlaceBluePrint [​](#placeblueprint)

`Block:PlaceBluePrint(pos, blueprintid, bPosInBPArea, direction, placeSpeed, blockFilter, worldId)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_InternalApi"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - pos: [**`table`**](../enums.md#lua_type) 表/数据结构
  - blueprintid: [**`string`**](../enums.md#lua_type) 蓝图ID
  - bPosInBPArea: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)
  - direction: [**`number`**](../enums.md#lua_type) 数值
  - placeSpeed: [**`number`**](../enums.md#lua_type) 数值参数
  - blockFilter: [**`table`**](../enums.md#lua_type) 表/数据
  - worldId: [**`number`**](../enums.md#lua_type) 星球/世界id(默认当前主机所在星球)

- 参数结构说明：

  **`blockFilter`**

  `blockFilter` 为只允许放置的方块 ID 数组，`nil` 表示不过滤：

  | 下标 | 类型 | 说明 |
  | --- | --- | --- |
  | `[1..n]` | number | 方块配置 ID |

  ```lua
  Block:PlaceBluePrint({ x = 0, y = 50, z = 0 }, 1001, false, 0, 1, { 101, 102 }, 0)
  ```

- 返回值及类型：
  - result: [**`boolean/number`**](../enums.md#lua_type) 返回蓝图（类型：boolean/number）

- 该方法的其他说明：
  放置蓝图。内部通过调用 `WbpBluePrintManager:PlaceBluePrint` 等接口完成。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local pos = { x = 0, y = 50, z = 0 }

local ok = Block:PlaceBluePrint(
    pos,
    1001,        -- blueprintid 蓝图ID
    false,       -- bPosInBPArea 是否只允许放在蓝图区域
    0,           -- direction 朝向
    1,           -- placeSpeed 放置速度
    { 101 },     -- blockFilter 只放置这些方块（nil = 全部）
    0            -- worldId
)
print("放置蓝图:", ok)
```


## RandomBlockID [​](#randomblockid)

`Block:RandomBlockID()`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - id: [**`number`**](../enums.md#lua_type) 随机的方块类型ID

- 该方法的其他说明：
  在资源库里随机获取一个方块类型ID  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local blockID = Block:RandomBlockID()
```


## UnbindBluePrintRegion [​](#unbindblueprintregion)

`Block:UnbindBluePrintRegion(blueprintid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_InternalApi"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - blueprintid: [**`string`**](../enums.md#lua_type) 蓝图ID

- 返回值及类型：
  - result: [**`boolean/number`**](../enums.md#lua_type) 返回蓝图区域（类型：boolean/number）

- 该方法的其他说明：
  解除绑定蓝图区域。内部通过调用 `WbpBluePrintManager:UnBindBluePrint` 等接口完成。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 解除绑定蓝图区域
    local result = Block:UnbindBluePrintRegion(1001)
    print(result)
```


## UnloadObsBluePrint [​](#unloadobsblueprint)

`Block:UnloadObsBluePrint(blueprintid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_InternalApi"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - blueprintid: [**`string`**](../enums.md#lua_type) 蓝图ID

- 返回值及类型：
  - result: [**`boolean/number`**](../enums.md#lua_type) 返回观察蓝图（类型：boolean/number）

- 该方法的其他说明：
  卸载观察蓝图。内部通过调用 `WbpBluePrintManager:UnLoadObsBluePrint` 等接口完成。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 卸载观察蓝图
    local result = Block:UnloadObsBluePrint(1001)
    print(result)
```
