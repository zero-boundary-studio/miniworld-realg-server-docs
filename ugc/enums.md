> **链接说明**：本页为官方原文照搬。文中指向 `component_*.md`、`trigger/*.md`、`services/*.md`、`componentattr.md` 等的链接，是官方 Wiki 的组件/服务/属性页面；本资料包未包含这些文件（服务模块页面在 `modules/` 下）。

# 枚举参考

本页汇总 UGC 3.0 脚本的**引擎枚举**及每个常量的中文说明；开头另有 [lua_type 类型参考](#lua_type)，接口页「参数及类型」「返回值及类型」里的类型名都跳到这里。各接口里的「取值见枚举参考 · `XXX`」则跳到本页对应枚举小节。

> ⚠️ **引擎里存在两套枚举，来源与命名都不同，不要混用：**
>
> 1. **脚本环境枚举**（第一部分）—— 组件脚本里可直接写，如 `FaceDir.NegX`、`ObjType.Mob`。来自 `framework/base/CmpEnvEnum.lua` 与 `componentdef.lua`，由 `ScriptEnvMgr:AddEnumToFenv()` 以**裸名**注入脚本环境；**官方 Wiki《内置枚举库》收录的就是这一套**。
> 2. **逻辑层枚举**（第二部分）—— 逻辑/触发器 VM 使用，全大写命名，如 `FACE_DIRECTION.DIR_NEG_X`，来自 `logic/api/worldenum.lua`；官方 Wiki **未收录**。

中文名分级：

- 🟢 **官方** —— 取自官方 Wiki《内置枚举库》（少数来自编辑器 UI 配置），与游戏内显示一致；
- 🔵 **AI校订** —— 官方未收录，按引擎源码 / 编辑器配置 / 游戏 DLL 校订，含义可靠；
- 🟡 **机器直译** —— 按词表逐词直译，供参考；
- `—` —— 暂无可译中文，仅列常量名。

> 共 **200** 个枚举 / **2534** 个常量（🟢 904 ｜ 🔵 1590 ｜ 🟡 25 ｜ — 15）。官方原文：[内置枚举库](https://dev-wiki.mini1.cn/ugc-wiki/apis/global.html)

## 类型参考（lua_type） {#lua_type}

接口页「参数及类型」「返回值及类型」里的类型名都跳到这里。下表**复制自官方 Wiki**《内置枚举库》的 lua_type 段（[原文](https://dev-wiki.mini1.cn/ugc-wiki/apis/global.html#lua_type)）：

| 数据名称 | 用法描述 |
| --- | --- |
| nil | 表示一个无效值(在条件表达式中相当于false) |
| boolean | 布尔值,包含两个值：false和true |
| number | 实数,表示双精度类型的实浮点数,也可以是整数 |
| string | 字符串,由一对单引号或双引号来表示 |
| table | Lua的一种数据结构，可用来创建不同的数据类型，如：数组、字典等 |
| function | 由 C 或 Lua 编写的函数 |

### userdata（官方表未列，本站补充） {#userdata-type}

`userdata` 是 Lua 里「由 C/C++ 创建、Lua 只能通过方法访问」的对象类型，官方 lua_type 表没有列出，但接口页的大量参数/返回值都是它：

- `type(v) == "userdata"`，**不能** `pairs()` 遍历，也不能直接 `JSON:encode`；
- 按对象自身的方法访问，例如 `Mini.Array` 用 `:Size()`、`arr[i]`、`:GetAllValue()`、`ipairs(arr)`；`Mini.CustomData` 用 `:GetKeys()`、`:ToTable()`、`v.字段名`；
- 组件属性里的「数组」「结构体」就是这两类（见[组件属性](componentattr.md)），传参时按对象原样传递，不要试图转成普通 table 再传回去；
- 判断是否为空要用对象自身的方式（如 `if self.Sort and self.Sort.GetItemType then`），不要用 `#v == 0`。

!!! note "别和道具的 `userdata` 字段搞混"
    这里说的是 Lua **类型** `userdata`（原生对象）。道具格子上的 `userdata` / `userdata_s` 是**自定义数据字段**，两者无关，详见[道具自定义数据字段总览](userdata.md)。

### 本站的复合写法约定

接口页里除上表 7 种类型外，还有几种**本站为了标注准确**加的写法，不是官方原文：

| 写法 | 含义 | 例子 |
| --- | --- | --- |
| `A / B` | 可以传其中任意一种 | `number / string`：道具 ID 既可传数字，也可传资源 ID 字符串 |
| `any / nil` | 类型不定，且可以省略不传 | `data: any / nil` |
| `object/table` | 引擎对象（`Actor` / `Player` / `World` 等实例），也可传对象数组 | 触发器接口的 `data` |
| `table` + 参数结构说明 | 普通 Lua 表，字段在该方法的「参数结构说明」里列出 | `Player:RefreshItemTips` 的 `itemData` |
| `function` | 回调函数，调用时机写在方法说明里 | `call_back(result)`、`callback()` |

> 几个容易混的点：`number` 包含整数（引擎常用同一参数收枚举与浮点值）；返回值写 `nil` 表示没有返回值；方块/道具的「ID」既可能是类型 ID，也可能是资源 ID 字符串。

## 枚举总览

| 枚举 | 来源 | 常量数 | 中文覆盖 | 被参数使用 |
| --- | --- | ---: | --- | --- |
| [AliveState](#cmpenv-alivestate) | CmpEnvEnum | 3 | 🟢0 🔵3 🟡0 —0 | `alivestate` |
| [AnimMode](#cmpenv-animmode) | CmpEnvEnum | 4 | 🟢4 🔵0 🟡0 —0 | `animtype`、`playmode` |
| [AreaCloneType](#cmpenv-areaclonetype) | CmpEnvEnum | 4 | 🟢4 🔵0 🟡0 —0 | `areaclonetype` |
| [AreaFillType](#cmpenv-areafilltype) | CmpEnvEnum | 2 | 🟢2 🔵0 🟡0 —0 | `areafilltype` |
| [AvtPart](#cmpenv-avtpart) | CmpEnvEnum | 30 | 🟢30 🔵0 🟡0 —0 | `avtpart` |
| [BackpackType](#cmpenv-backpacktype) | CmpEnvEnum | 4 | 🟢4 🔵0 🟡0 —0 | `backpacktype`、`bartype` |
| [BiomeType](#cmpenv-biometype) | CmpEnvEnum | 106 | 🟢106 🔵0 🟡0 —0 | `biometype` |
| [BlockAttr](#cmpenv-blockattr) | CmpEnvEnum | 11 | 🟢6 🔵5 🟡0 —0 | `blockattr` |
| [BlockLimits](#cmpenv-blocklimits) | CmpEnvEnum | 5 | 🟢5 🔵0 🟡0 —0 | `blocklimits` |
| [BlockStatus](#cmpenv-blockstatus) | CmpEnvEnum | 2 | 🟢2 🔵0 🟡0 —0 | `blockstatus` |
| [CameraModel](#cmpenv-cameramodel) | CmpEnvEnum | 5 | 🟢5 🔵0 🟡0 —0 | `codemodel` |
| [CameraRotate](#cmpenv-camerarotate) | CmpEnvEnum | 4 | 🟢4 🔵0 🟡0 —0 | `camerarotate` |
| [CreatureAttr](#cmpenv-creatureattr) | CmpEnvEnum | 40 | 🟢36 🔵4 🟡0 —0 | `creatureattr` |
| [DropMode](#cmpenv-dropmode) | CmpEnvEnum | 6 | 🟢6 🔵0 🟡0 —0 | `dropmode`、`droptype` |
| [Easing](#cmpenv-easing) | CmpEnvEnum | 33 | 🟢20 🔵13 🟡0 —0 | `easeType`、`easetype` |
| [ElementAttr](#cmpenv-elementattr) | CmpEnvEnum | 27 | 🟢10 🔵17 🟡0 —0 | `elementattr` |
| [ElementType](#cmpenv-elementtype) | CmpEnvEnum | 6 | 🟢6 🔵0 🟡0 —0 | `elementtype` |
| [EquipSlotType](#cmpenv-equipslottype) | CmpEnvEnum | 10 | 🟢10 🔵0 🟡0 —0 | `equipslot`、`slottype` |
| [FaceDir](#cmpenv-facedir) | CmpEnvEnum | 7 | 🟢7 🔵0 🟡0 —0 | `face`、`facedir` |
| [GSoundType](#cmpenv-gsoundtype) | CmpEnvEnum | 5 | 🟢0 🔵5 🟡0 —0 | `gsoundtype` |
| [GraphicsType](#cmpenv-graphicstype) | CmpEnvEnum | 13 | 🟢13 🔵0 🟡0 —0 | `graphType`、`graphid`、`graphtype` |
| [GridAttr](#cmpenv-gridattr) | CmpEnvEnum | 3 | 🟢3 🔵0 🟡0 —0 | `gridattr` |
| [GroupWeatherType](#cmpenv-groupweathertype) | CmpEnvEnum | 12 | 🟢12 🔵0 🟡0 —0 | `weather`、`weatherid`、`wtype` |
| [GunState](#cmpenv-gunstate) | CmpEnvEnum | 2 | 🟢2 🔵0 🟡0 —0 | `gunstate` |
| [HorizontalOffset](#cmpenv-horizontaloffset) | CmpEnvEnum | 3 | 🟢3 🔵0 🟡0 —0 | `horioffset` |
| [HurtType](#cmpenv-hurttype) | CmpEnvEnum | 21 | 🟢19 🔵2 🟡0 —0 | `hurttype` |
| [InnerPopUpview](#cmpenv-innerpopupview) | CmpEnvEnum | 18 | 🟢15 🔵3 🟡0 —0 | `innerpopupview` |
| [ItemAttr](#cmpenv-itemattr) | CmpEnvEnum | 13 | 🟢13 🔵0 🟡0 —0 | `itemattr` |
| [KeyCode](#cmpenv-keycode) | CmpEnvEnum | 46 | 🟢46 🔵0 🟡0 —0 | `keycode` |
| [LogLevel](#cmpenv-loglevel) | CmpEnvEnum | 3 | 🟢3 🔵0 🟡0 —0 | `logtype` |
| [MapMarkType](#cmpenv-mapmarktype) | CmpEnvEnum | 3 | 🟢0 🔵3 🟡0 —0 | `marktype` |
| [MatchMode](#cmpenv-matchmode) | CmpEnvEnum | 2 | 🟢2 🔵0 🟡0 —0 | `matchmode` |
| [ModAttribType](#cmpenv-modattribtype) | CmpEnvEnum | 37 | 🟢0 🔵37 🟡0 —0 | `attrtype` |
| [MoveType](#cmpenv-movetype) | CmpEnvEnum | 4 | 🟢4 🔵0 🟡0 —0 | `movetype` |
| [ObsBluePrintStatus](#cmpenv-obsblueprintstatus) | CmpEnvEnum | 3 | 🟢0 🔵3 🟡0 —0 | `obsblueprintstatus` |
| [PixelUnits](#cmpenv-pixelunits) | CmpEnvEnum | 2 | 🟢2 🔵0 🟡0 —0 | `ptype` |
| [RayDetectType](#cmpenv-raydetecttype) | CmpEnvEnum | 5 | 🟢5 🔵0 🟡0 —0 | `raydetecttype` |
| [RoleAttr](#cmpenv-roleattr) | CmpEnvEnum | 31 | 🟢21 🔵10 🟡0 —0 | `roleattr` |
| [SkyboxAttr](#cmpenv-skyboxattr) | CmpEnvEnum | 14 | 🟢14 🔵0 🟡0 —0 | `skyboxattr` |
| [SortType](#cmpenv-sorttype) | CmpEnvEnum | 2 | 🟢2 🔵0 🟡0 —0 | `sorttype` |
| [TeamAttr](#cmpenv-teamattr) | CmpEnvEnum | 2 | 🟢2 🔵0 🟡0 —0 | `teamattr` |
| [TeamResults](#cmpenv-teamresults) | CmpEnvEnum | 4 | 🟢4 🔵0 🟡0 —0 | `teamresults` |
| [TouchState](#cmpenv-touchstate) | CmpEnvEnum | 3 | 🟢0 🔵3 🟡0 —0 | `touchstate` |
| [UIScollDir](#cmpenv-uiscolldir) | CmpEnvEnum | 3 | 🟢3 🔵0 🟡0 —0 | `uiscrolldir` |
| [VarType](#cmpenv-vartype) | CmpEnvEnum | 51 | 🟢51 🔵0 🟡0 —0 | `vartype`、`vtype` |
| [VerticalOffset](#cmpenv-verticaloffset) | CmpEnvEnum | 3 | 🟢3 🔵0 🟡0 —0 | `veroffset` |
| [ViewPortType](#cmpenv-viewporttype) | CmpEnvEnum | 6 | 🟢6 🔵0 🟡0 —0 | `viewporttype` |
| [WeatherGroup](#cmpenv-weathergroup) | CmpEnvEnum | 10 | 🟢10 🔵0 🟡0 —0 | `weathergroup` |
| [WorkStage](#cmpenv-workstage) | CmpEnvEnum | 3 | 🟢0 🔵3 🟡0 —0 | `workstage` |
| [WorkeStage](#cmpenv-workestage) | CmpEnvEnum | 3 | 🟢3 🔵0 🟡0 —0 | `workestage` |
| [Ability](#cmpenv-ability) | CmpEnvEnum | 24 | 🟢24 🔵0 🟡0 —0 | — |
| [AbsoluteCampType](#cmpenv-absolutecamptype) | CmpEnvEnum | 12 | 🟢12 🔵0 🟡0 —0 | — |
| [ActorBodyEffect](#cmpenv-actorbodyeffect) | CmpEnvEnum | 40 | 🟢0 🔵40 🟡0 —0 | — |
| [AreaSimilarity](#cmpenv-areasimilarity) | CmpEnvEnum | 2 | 🟢0 🔵2 🟡0 —0 | — |
| [BackpackBeginIndex](#cmpenv-backpackbeginindex) | CmpEnvEnum | 4 | 🟢4 🔵0 🟡0 —0 | — |
| [BeaconClampType](#cmpenv-beaconclamptype) | CmpEnvEnum | 3 | 🟢3 🔵0 🟡0 —0 | — |
| [BeaconMapType](#cmpenv-beaconmaptype) | CmpEnvEnum | 2 | 🟢2 🔵0 🟡0 —0 | — |
| [BlockId](#cmpenv-blockid) | CmpEnvEnum | 1 | 🟢0 🔵1 🟡0 —0 | — |
| [BtreeRangeType](#cmpenv-btreerangetype) | CmpEnvEnum | 3 | 🟢0 🔵3 🟡0 —0 | — |
| [CameraEditState](#cmpenv-cameraeditstate) | CmpEnvEnum | 3 | 🟢3 🔵0 🟡0 —0 | — |
| [CreatureMotion](#cmpenv-creaturemotion) | CmpEnvEnum | 11 | 🟢11 🔵0 🟡0 —0 | — |
| [CustomModType](#cmpenv-custommodtype) | CmpEnvEnum | 10 | 🟢10 🔵0 🟡0 —0 | — |
| [DisplayBoardAutoSize](#cmpenv-displayboardautosize) | CmpEnvEnum | 2 | 🟢0 🔵2 🟡0 —0 | — |
| [DisplayBoardColorAttr](#cmpenv-displayboardcolorattr) | CmpEnvEnum | 5 | 🟢0 🔵5 🟡0 —0 | — |
| [DisplayBoardContentType](#cmpenv-displayboardcontenttype) | CmpEnvEnum | 4 | 🟢0 🔵4 🟡0 —0 | — |
| [DisplayBoardImgAttr](#cmpenv-displayboardimgattr) | CmpEnvEnum | 3 | 🟢0 🔵3 🟡0 —0 | — |
| [DisplayBoardNumAttr](#cmpenv-displayboardnumattr) | CmpEnvEnum | 12 | 🟢0 🔵12 🟡0 —0 | — |
| [ErrorCode](#cmpenv-errorcode) | CmpEnvEnum | 8 | 🟢8 🔵0 🟡0 —0 | — |
| [EventDate](#cmpenv-eventdate) | CmpEnvEnum | 8 | 🟢8 🔵0 🟡0 —0 | — |
| [ExplodeDmgType](#cmpenv-explodedmgtype) | CmpEnvEnum | 7 | 🟢0 🔵7 🟡0 —0 | — |
| [FaceType](#cmpenv-facetype) | CmpEnvEnum | 2 | 🟢2 🔵0 🟡0 —0 | — |
| [FurnaceType](#cmpenv-furnacetype) | CmpEnvEnum | 3 | 🟢0 🔵3 🟡0 —0 | — |
| [GameSetting](#cmpenv-gamesetting) | CmpEnvEnum | 4 | 🟢4 🔵0 🟡0 —0 | — |
| [GamemakerRule](#cmpenv-gamemakerrule) | CmpEnvEnum | 46 | 🟢0 🔵7 🟡24 —15 | — |
| [GunAction](#cmpenv-gunaction) | CmpEnvEnum | 11 | 🟢11 🔵0 🟡0 —0 | — |
| [GunActionBan](#cmpenv-gunactionban) | CmpEnvEnum | 10 | 🟢10 🔵0 🟡0 —0 | — |
| [GunActionState](#cmpenv-gunactionstate) | CmpEnvEnum | 4 | 🟢4 🔵0 🟡0 —0 | — |
| [GunAttr](#cmpenv-gunattr) | CmpEnvEnum | 63 | 🟢63 🔵0 🟡0 —0 | — |
| [GunDamageType](#cmpenv-gundamagetype) | CmpEnvEnum | 4 | 🟢4 🔵0 🟡0 —0 | — |
| [GunFireType](#cmpenv-gunfiretype) | CmpEnvEnum | 3 | 🟢3 🔵0 🟡0 —0 | — |
| [GunSpreadType](#cmpenv-gunspreadtype) | CmpEnvEnum | 3 | 🟢3 🔵0 🟡0 —0 | — |
| [HumanBodyAnchorId](#cmpenv-humanbodyanchorid) | CmpEnvEnum | 7 | 🟢0 🔵7 🟡0 —0 | — |
| [ImageFillType](#cmpenv-imagefilltype) | CmpEnvEnum | 4 | 🟢0 🔵4 🟡0 —0 | — |
| [ItemAbility](#cmpenv-itemability) | CmpEnvEnum | 2 | 🟢2 🔵0 🟡0 —0 | — |
| [MapShopOrder](#cmpenv-mapshoporder) | CmpEnvEnum | 2 | 🟢0 🔵2 🟡0 —0 | — |
| [MiniCurrency](#cmpenv-minicurrency) | CmpEnvEnum | 4 | 🟢3 🔵1 🟡0 —0 | — |
| [MiniMapMarkType](#cmpenv-minimapmarktype) | CmpEnvEnum | 2 | 🟢2 🔵0 🟡0 —0 | — |
| [MiniShopData](#cmpenv-minishopdata) | CmpEnvEnum | 4 | 🟢4 🔵0 🟡0 —0 | — |
| [MiniShopDetail](#cmpenv-minishopdetail) | CmpEnvEnum | 20 | 🟢0 🔵20 🟡0 —0 | — |
| [MiniShopPage](#cmpenv-minishoppage) | CmpEnvEnum | 7 | 🟢7 🔵0 🟡0 —0 | — |
| [MiniShopWarehouse](#cmpenv-minishopwarehouse) | CmpEnvEnum | 8 | 🟢0 🔵8 🟡0 —0 | — |
| [MiniViewSecondTab](#cmpenv-miniviewsecondtab) | CmpEnvEnum | 5 | 🟢0 🔵5 🟡0 —0 | — |
| [MobType](#cmpenv-mobtype) | CmpEnvEnum | 6 | 🟢6 🔵0 🟡0 —0 | — |
| [PickupActionType](#cmpenv-pickupactiontype) | CmpEnvEnum | 4 | 🟢4 🔵0 🟡0 —0 | — |
| [PlayerAttr](#cmpenv-playerattr) | CmpEnvEnum | 57 | 🟢0 🔵57 🟡0 —0 | — |
| [PlayerBodyUIHight](#cmpenv-playerbodyuihight) | CmpEnvEnum | 4 | 🟢4 🔵0 🟡0 —0 | — |
| [PlayerMotion](#cmpenv-playermotion) | CmpEnvEnum | 12 | 🟢8 🔵4 🟡0 —0 | — |
| [PlayerNameType](#cmpenv-playernametype) | CmpEnvEnum | 3 | 🟢3 🔵0 🟡0 —0 | — |
| [PlayerRelations](#cmpenv-playerrelations) | CmpEnvEnum | 3 | 🟢0 🔵3 🟡0 —0 | — |
| [ProgressImg](#cmpenv-progressimg) | CmpEnvEnum | 2 | 🟢2 🔵0 🟡0 —0 | — |
| [ProgressVal](#cmpenv-progressval) | CmpEnvEnum | 4 | 🟢4 🔵0 🟡0 —0 | — |
| [RelativeCampType](#cmpenv-relativecamptype) | CmpEnvEnum | 4 | 🟢4 🔵0 🟡0 —0 | — |
| [RoleMotion](#cmpenv-rolemotion) | CmpEnvEnum | 7 | 🟢7 🔵0 🟡0 —0 | — |
| [RolePickupType](#cmpenv-rolepickuptype) | CmpEnvEnum | 2 | 🟢2 🔵0 🟡0 —0 | — |
| [SkyboxAttrNoTime](#cmpenv-skyboxattrnotime) | CmpEnvEnum | 2 | 🟢2 🔵0 🟡0 —0 | — |
| [SkyboxColor](#cmpenv-skyboxcolor) | CmpEnvEnum | 12 | 🟢12 🔵0 🟡0 —0 | — |
| [SkyboxFilter](#cmpenv-skyboxfilter) | CmpEnvEnum | 15 | 🟢11 🔵4 🟡0 —0 | — |
| [SkyboxFilterSwitch](#cmpenv-skyboxfilterswitch) | CmpEnvEnum | 1 | 🟢0 🔵1 🟡0 —0 | — |
| [SkyboxMap](#cmpenv-skyboxmap) | CmpEnvEnum | 3 | 🟢3 🔵0 🟡0 —0 | — |
| [SkyboxParticle](#cmpenv-skyboxparticle) | CmpEnvEnum | 4 | 🟢4 🔵0 🟡0 —0 | — |
| [SkyboxSwitch](#cmpenv-skyboxswitch) | CmpEnvEnum | 1 | 🟢1 🔵0 🟡0 —0 | — |
| [SkyboxTime](#cmpenv-skyboxtime) | CmpEnvEnum | 10 | 🟢10 🔵0 🟡0 —0 | — |
| [StorageType](#cmpenv-storagetype) | CmpEnvEnum | 3 | 🟢0 🔵3 🟡0 —0 | — |
| [TerrainType](#cmpenv-terraintype) | CmpEnvEnum | 2 | 🟢2 🔵0 🟡0 —0 | — |
| [TurnFaceDir](#cmpenv-turnfacedir) | CmpEnvEnum | 2 | 🟢2 🔵0 🟡0 —0 | — |
| [UIAttr](#cmpenv-uiattr) | CmpEnvEnum | 3 | 🟢2 🔵1 🟡0 —0 | — |
| [UIBarProgressDirection](#cmpenv-uibarprogressdirection) | CmpEnvEnum | 4 | 🟢0 🔵4 🟡0 —0 | — |
| [UIProgressType](#cmpenv-uiprogresstype) | CmpEnvEnum | 2 | 🟢0 🔵2 🟡0 —0 | — |
| [UIRowProgressDirection](#cmpenv-uirowprogressdirection) | CmpEnvEnum | 2 | 🟢0 🔵2 🟡0 —0 | — |
| [VDistanceRange](#cmpenv-vdistancerange) | CmpEnvEnum | 5 | 🟢5 🔵0 🟡0 —0 | — |
| [ViedoPlayMode](#cmpenv-viedoplaymode) | CmpEnvEnum | 2 | 🟢2 🔵0 🟡0 —0 | — |
| [WeatherType](#cmpenv-weathertype) | CmpEnvEnum | 12 | 🟢8 🔵4 🟡0 —0 | — |
| [WorldType](#cmpenv-worldtype) | CmpEnvEnum | 8 | 🟢8 🔵0 🟡0 —0 | — |
| [ObjType](#todev-objtype) | ToDevEnum | 20 | 🟢9 🔵11 🟡0 —0 | `objType`、`objtype` |
| [BlockStateType](#todev-blockstatetype) | ToDevEnum | 6 | 🟢0 🔵6 🟡0 —0 | — |
| [CmpProPermission](#todev-cmppropermission) | ToDevEnum | 3 | 🟢3 🔵0 🟡0 —0 | — |
| [CmpUIPermission](#todev-cmpuipermission) | ToDevEnum | 3 | 🟢2 🔵1 🟡0 —0 | — |
| [ComponentUIStyle](#todev-componentuistyle) | ToDevEnum | 84 | 🟢0 🔵84 🟡0 —0 | — |
| [DeviceType](#todev-devicetype) | ToDevEnum | 4 | 🟢4 🔵0 🟡0 —0 | — |
| [ItemEffectType](#todev-itemeffecttype) | ToDevEnum | 8 | 🟢0 🔵8 🟡0 —0 | — |
| [ObjectEvent](#todev-objectevent) | ToDevEnum | 184 | 🟢0 🔵184 🟡0 —0 | — |
| [TriggerEvent](#todev-triggerevent) | ToDevEnum | 260 | 🟢0 🔵259 🟡1 —0 | — |
| [GAMEMAKER_RULE](#worldenum-gamemakerrule) | worldenum | 47 | 🟢0 🔵47 🟡0 —0 | `rule`、`ruleid` |
| [ABSOLUTECAMPTYPE](#worldenum-absolutecamptype) | worldenum | 13 | 🟢0 🔵13 🟡0 —0 | — |
| [ACTORBODY_EFFECT](#worldenum-actorbodyeffect) | worldenum | 40 | 🟢0 🔵40 🟡0 —0 | — |
| [ANIMMODE](#worldenum-animmode) | worldenum | 4 | 🟢0 🔵4 🟡0 —0 | — |
| [AreaSimilarity](#worldenum-areasimilarity) | worldenum | 2 | 🟢0 🔵2 🟡0 —0 | — |
| [BACKPACK_TYPE](#worldenum-backpacktype) | worldenum | 4 | 🟢0 🔵4 🟡0 —0 | — |
| [BLOCKATTR](#worldenum-blockattr) | worldenum | 11 | 🟢0 🔵11 🟡0 —0 | — |
| [BLOCKID](#worldenum-blockid) | worldenum | 1 | 🟢0 🔵1 🟡0 —0 | — |
| [BLOCKSTATUS](#worldenum-blockstatus) | worldenum | 2 | 🟢0 🔵2 🟡0 —0 | — |
| [BTREE_RANGE_TYPE](#worldenum-btreerangetype) | worldenum | 3 | 🟢0 🔵3 🟡0 —0 | — |
| [CREATUREATTR](#worldenum-creatureattr) | worldenum | 39 | 🟢0 🔵39 🟡0 —0 | — |
| [CREATUREMOTION](#worldenum-creaturemotion) | worldenum | 11 | 🟢0 🔵11 🟡0 —0 | — |
| [CameraEditState](#worldenum-cameraeditstate) | worldenum | 3 | 🟢0 🔵3 🟡0 —0 | — |
| [CameraModel](#worldenum-cameramodel) | worldenum | 5 | 🟢5 🔵0 🟡0 —0 | — |
| [CameraRotate](#worldenum-camerarotate) | worldenum | 4 | 🟢4 🔵0 🟡0 —0 | — |
| [CustomModType](#worldenum-custommodtype) | worldenum | 11 | 🟢0 🔵11 🟡0 —0 | — |
| [DROPMODE](#worldenum-dropmode) | worldenum | 6 | 🟢0 🔵6 🟡0 —0 | — |
| [EQUIP_SLOT_TYPE](#worldenum-equipslottype) | worldenum | 7 | 🟢0 🔵7 🟡0 —0 | — |
| [EVENTDATE](#worldenum-eventdate) | worldenum | 8 | 🟢0 🔵8 🟡0 —0 | — |
| [ElementType](#worldenum-elementtype) | worldenum | 6 | 🟢6 🔵0 🟡0 —0 | — |
| [FACE_DIRECTION](#worldenum-facedirection) | worldenum | 7 | 🟢0 🔵7 🟡0 —0 | — |
| [FURNACEID](#worldenum-furnaceid) | worldenum | 3 | 🟢0 🔵3 🟡0 —0 | — |
| [GRAPHICS](#worldenum-graphics) | worldenum | 12 | 🟢0 🔵12 🟡0 —0 | — |
| [GSOUND_TYPE](#worldenum-gsoundtype) | worldenum | 5 | 🟢0 🔵5 🟡0 —0 | — |
| [GameActorType](#worldenum-gameactortype) | worldenum | 72 | 🟢0 🔵72 🟡0 —0 | — |
| [HURTTYPE](#worldenum-hurttype) | worldenum | 20 | 🟢0 🔵20 🟡0 —0 | — |
| [HorizontalOffset](#worldenum-horizontaloffset) | worldenum | 3 | 🟢3 🔵0 🟡0 —0 | — |
| [ITEMATTR](#worldenum-itemattr) | worldenum | 13 | 🟢0 🔵13 🟡0 —0 | — |
| [KEYSTYPE](#worldenum-keystype) | worldenum | 20 | 🟢0 🔵20 🟡0 —0 | — |
| [LinearTransformation](#worldenum-lineartransformation) | worldenum | 33 | 🟢0 🔵33 🟡0 —0 | — |
| [MAPMARK_TYPE](#worldenum-mapmarktype) | worldenum | 3 | 🟢0 🔵3 🟡0 —0 | — |
| [MODATTRIB_TYPE](#worldenum-modattribtype) | worldenum | 39 | 🟢0 🔵39 🟡0 —0 | — |
| [MOVETYPE](#worldenum-movetype) | worldenum | 2 | 🟢0 🔵2 🟡0 —0 | — |
| [MiniCurrency](#worldenum-minicurrency) | worldenum | 3 | 🟢3 🔵0 🟡0 —0 | — |
| [MiniShopPage](#worldenum-minishoppage) | worldenum | 7 | 🟢7 🔵0 🟡0 —0 | — |
| [OBJ_TYPE](#worldenum-objtype) | worldenum | 9 | 🟢0 🔵9 🟡0 —0 | — |
| [PLAYERATTR](#worldenum-playerattr) | worldenum | 57 | 🟢0 🔵57 🟡0 —0 | — |
| [PLAYERMOTION](#worldenum-playermotion) | worldenum | 11 | 🟢0 🔵11 🟡0 —0 | — |
| [PixelUnits](#worldenum-pixelunits) | worldenum | 2 | 🟢2 🔵0 🟡0 —0 | — |
| [PlayerRelations](#worldenum-playerrelations) | worldenum | 3 | 🟢0 🔵3 🟡0 —0 | — |
| [QQMUSICOP](#worldenum-qqmusicop) | worldenum | 3 | 🟢0 🔵3 🟡0 —0 | — |
| [RELATIVECAMPTYPE](#worldenum-relativecamptype) | worldenum | 4 | 🟢0 🔵4 🟡0 —0 | — |
| [RESLIBTYPE](#worldenum-reslibtype) | worldenum | 6 | 🟢0 🔵6 🟡0 —0 | — |
| [SKYBOXATTR](#worldenum-skyboxattr) | worldenum | 14 | 🟢0 🔵14 🟡0 —0 | — |
| [SKYBOXCOLOR](#worldenum-skyboxcolor) | worldenum | 12 | 🟢0 🔵12 🟡0 —0 | — |
| [SKYBOXFILTER](#worldenum-skyboxfilter) | worldenum | 15 | 🟢0 🔵15 🟡0 —0 | — |
| [SKYBOXFILTERSWITCH](#worldenum-skyboxfilterswitch) | worldenum | 1 | 🟢0 🔵1 🟡0 —0 | — |
| [SKYBOXMAP](#worldenum-skyboxmap) | worldenum | 3 | 🟢0 🔵3 🟡0 —0 | — |
| [SKYBOXPARTICLE](#worldenum-skyboxparticle) | worldenum | 4 | 🟢0 🔵4 🟡0 —0 | — |
| [SKYBOXSWITCH](#worldenum-skyboxswitch) | worldenum | 1 | 🟢0 🔵1 🟡0 —0 | — |
| [SORT](#worldenum-sort) | worldenum | 2 | 🟢0 🔵2 🟡0 —0 | — |
| [STORAGEID](#worldenum-storageid) | worldenum | 3 | 🟢0 🔵3 🟡0 —0 | — |
| [SkyboxAttrNoTime](#worldenum-skyboxattrnotime) | worldenum | 2 | 🟢2 🔵0 🟡0 —0 | — |
| [TEAMATTR](#worldenum-teamattr) | worldenum | 2 | 🟢0 🔵2 🟡0 —0 | — |
| [TEAM_RESULTS](#worldenum-teamresults) | worldenum | 4 | 🟢0 🔵4 🟡0 —0 | — |
| [TerrainType](#worldenum-terraintype) | worldenum | 2 | 🟢0 🔵2 🟡0 —0 | — |
| [VARTYPE](#worldenum-vartype) | worldenum | 24 | 🟢0 🔵24 🟡0 —0 | — |
| [VIEDOPLAYMODE](#worldenum-viedoplaymode) | worldenum | 2 | 🟢0 🔵2 🟡0 —0 | — |
| [VIEWPORTTYPE](#worldenum-viewporttype) | worldenum | 6 | 🟢0 🔵6 🟡0 —0 | — |
| [VerticalOffset](#worldenum-verticaloffset) | worldenum | 3 | 🟢3 🔵0 🟡0 —0 | — |
| [WEATHERGROUP](#worldenum-weathergroup) | worldenum | 9 | 🟢0 🔵9 🟡0 —0 | — |
| [WEATHERSTATUS](#worldenum-weatherstatus) | worldenum | 9 | 🟢0 🔵9 🟡0 —0 | — |
| [WOKESTAGE](#worldenum-wokestage) | worldenum | 3 | 🟢0 🔵3 🟡0 —0 | — |
| [WeatherType](#worldenum-weathertype) | worldenum | 10 | 🟢0 🔵10 🟡0 —0 | — |
| [WorldType](#worldenum-worldtype) | worldenum | 11 | 🟢0 🔵11 🟡0 —0 | — |
| [BlockDropType](#native-blockdroptype) | native | 3 | 🟢0 🔵3 🟡0 —0 | — |
| [ItemType](#native-itemtype) | native | 20 | 🟢0 🔵20 🟡0 —0 | — |
| [PlanetStatus](#service-planetstatus) | service | 11 | 🟢0 🔵11 🟡0 —0 | — |

> 另含 **第五部分：容器 / 界面格子索引**（66 个原生常量，来自客户端 `libSandboxGame.dll`），见 [五、容器格子索引](#grid-container-index)。

## 一、脚本环境枚举（官方 Wiki 收录）

组件脚本里可直接使用（裸名全局）。来源：`framework/base/CmpEnvEnum.lua`（`CmpEnvEnum`）与 `framework/base/componentdef.lua`（`ToDevEnum`）。

### AliveState（存活状态） {#cmpenv-alivestate}

存活状态过滤，`All` = -1 表示不限。常用于按存活状态筛选对象；在设置免疫伤害类接口里，`All` 只有全匹配语义。

被参数使用：`alivestate`

使用该枚举的接口：

- [`Trigger.ArrayTmp:GetAllPlayers`](trigger/ArrayTmp.md#getallplayers) —— 参数 `alive`
- [`Trigger.ArrayTmp:GetTeamPlayers`](trigger/ArrayTmp.md#getteamplayers) —— 参数 `alive`

??? note "常量表（3 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `All` | `-1` | 🔵 全部 |
    | `Dead` | `0` | 🔵 死亡 |
    | `Alive` | `1` | 🔵 存活 |

### AnimMode（动作播放方式） {#cmpenv-animmode}

被参数使用：`animtype`、`playmode`

使用该枚举的接口：

- [`Actor:PlayAnim`](services/Actor.md#playanim) —— 参数 `loop`
- [`Actor:PlayAnimById`](services/Actor.md#playanimbyid) —— 参数 `inputloopmode`
- [`Actor:PlayHandAnim`](services/Actor.md#playhandanim) —— 参数 `loop`
- [`Actor:PickupActor`](services/Actor.md#pickupactor) —— 参数 `playemode`
- [`Item:PlayAct`](services/Item.md#playact) —— 参数 `playmode`
- [`Block:PlayAct`](services/Block.md#playact) —— 参数 `playmode`
- [`Block:PlayAnim`](services/Block.md#playanim) —— 参数 `loop`
- [`CustomUI:SetLoaderModelAct`](services/CustomUI.md#setloadermodelact) —— 参数 `playmode`
- [`CustomUI:PlayElementAnim`](services/CustomUI.md#playelementanim) —— 参数 `mode`
- [`Player:SetHandOrToolAnimSpeed`](services/Player.md#sethandortoolanimspeed) —— 参数 `animtype`
- [`Player:PlayActInHand`](services/Player.md#playactinhand) —— 参数 `playmode`
- [`Player:PlayHandAnim`](services/Player.md#playhandanim) —— 参数 `playmode`
- [`Player:PlayHandToolAnim`](services/Player.md#playhandtoolanim) —— 参数 `playmode`
- [`Trigger.CustomUI:SetLoaderModelAct`](trigger/CustomUI.md#setloadermodelact) —— 参数 `playmode`
- [`Trigger.CustomUI:SetSpineAnimID`](trigger/CustomUI.md#setspineanimid) —— 参数 `playmode`
- [`Trigger.CustomUI:MakeElementAnim`](trigger/CustomUI.md#makeelementanim) —— 参数 `mode`

??? note "常量表（4 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Loop` | `0` | 🟢 循环播放 |
    | `Once` | `1` | 🟢 播放一次 |
    | `OnceStop` | `2` | 🟢 播放一次完毕，停在末尾 |
    | `Default` | `3` | 🟢 表格默认值播放 |

### AreaCloneType（区域复制类型） {#cmpenv-areaclonetype}

被参数使用：`areaclonetype`

使用该枚举的接口：

- [`Area:CloneAreaRange`](services/AreaService.md#clonearearange) —— 参数 `itype`
- [`Trigger.Area:CloneArea`](trigger/Area.md#clonearea) —— 参数 `itype`

??? note "常量表（4 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `ExcludeAir` | `0` | 🟢 复制(不含空气) |
    | `IncludeAir` | `1` | 🟢 复制(含空气) |
    | `ExcludeAirAndMove` | `2` | 🟢 移动(不含空气) |
    | `IncludeAirAndMove` | `3` | 🟢 移动(含空气) |

### AreaFillType（区域填充类型） {#cmpenv-areafilltype}

被参数使用：`areafilltype`

使用该枚举的接口：

- [`Area:FillBlockAreaRange`](services/AreaService.md#fillblockarearange) —— 参数 `filltype`
- [`Trigger.Area:FillBlock`](trigger/Area.md#fillblock) —— 参数 `itype`

??? note "常量表（2 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Delete` | `1` | 🟢 删除 |
    | `Destroy` | `2` | 🟢 摧毁 |

### AvtPart {#cmpenv-avtpart}

被参数使用：`avtpart`

使用该枚举的接口：

- [`CustomUI:GetAvatarPartColors`](services/CustomUI.md#getavatarpartcolors) —— 参数 `ePart`
- [`CustomUI:AddLoaderModelAvatarPart`](services/CustomUI.md#addloadermodelavatarpart) —— 参数 `ePart`
- [`CustomUI:AlterLoaderModelAvatarPartColor`](services/CustomUI.md#alterloadermodelavatarpartcolor) —— 参数 `ePart`

??? note "常量表（30 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Body` | `0` | 🟢 身体 |
    | `Head` | `1` | 🟢 头部 |
    | `Face` | `2` | 🟢 脸 |
    | `FaceOrnament` | `3` | 🟢 脸装饰 |
    | `Jacket` | `4` | 🟢 夹克 |
    | `HandOrnament` | `5` | 🟢 手装饰 |
    | `Trousers` | `6` | 🟢 裤子 |
    | `Shoe` | `7` | 🟢 鞋子 |
    | `BackOrnament` | `8` | 🟢 背装饰 |
    | `Footprint` | `9` | 🟢 脚印 |
    | `Skin` | `10` | 🟢 皮肤 |
    | `RightHand` | `11` | 🟢 右手特效 |
    | `RightShoe` | `12` | 🟢 右脚特效 |
    | `HeadEffect` | `13` | 🟢 头部特效 |
    | `FaceEffect` | `14` | 🟢 脸特效 |
    | `WholeBodyEffect` | `15` | 🟢 全身特效 |
    | `HandEffect` | `16` | 🟢 手特效 |
    | `TrailingEffect` | `17` | 🟢 拖尾特效 |
    | `BgEffect` | `18` | 🟢 背景特效 |
    | `WingEffect` | `19` | 🟢 翅膀特效 |
    | `EquipHead` | `20` | 🟢 装备头部 |
    | `EquipBreast` | `21` | 🟢 装备胸部 |
    | `EquipLegging` | `22` | 🟢 装备腿部 |
    | `EquipShoe` | `23` | 🟢 装备鞋子 |
    | `EquipPifeng` | `24` | 🟢 装备披风 |
    | `EquipWeapon` | `25` | 🟢 装备武器 |
    | `EquipCustom1` | `26` | 🟢 装备扩展1 |
    | `EquipCustom2` | `27` | 🟢 装备扩展2 |
    | `EquipCustom3` | `28` | 🟢 装备扩展3 |
    | `Max` | `29` | 🟢 最大值 |

### BackpackType（玩家背包类型） {#cmpenv-backpacktype}

被参数使用：`backpacktype`、`bartype`

使用该枚举的接口：

- [`Backpack:GetAllBackPackInstanceIds`](services/Backpack.md#getallbackpackinstanceids) —— 参数 `bartype`
- [`Backpack:GetBackpackBarEmptyGridList`](services/Backpack.md#getbackpackbaremptygridlist) —— 参数 `bartype`
- [`Backpack:GetBackpackBarIDRange`](services/Backpack.md#getbackpackbaridrange) —— 参数 `bartype`
- [`Backpack:GetBackpackBarItemList`](services/Backpack.md#getbackpackbaritemlist) —— 参数 `bartype`
- [`Backpack:GetBackpackBarSize`](services/Backpack.md#getbackpackbarsize) —— 参数 `bartype`
- [`Backpack:GetBackpackBarValidList`](services/Backpack.md#getbackpackbarvalidlist) —— 参数 `bartype`
- [`Backpack:GetBackpackBarValidListExtend`](services/Backpack.md#getbackpackbarvalidlistextend) —— 参数 `bartype`
- [`Backpack:HasItemByBackpackBar`](services/Backpack.md#hasitembybackpackbar) —— 参数 `bartype`
- [`Backpack:GetItemNumByBackpackBar`](services/Backpack.md#getitemnumbybackpackbar) —— 参数 `bartype`
- [`Backpack:GetNotRodResIdGridId`](services/Backpack.md#getnotrodresidgridid) —— 参数 `bartype`
- [`Backpack:GetRodResIdList`](services/Backpack.md#getrodresidlist) —— 参数 `bartype`
- [`Backpack:ClearPack`](services/Backpack.md#clearpack) —— 参数 `bartype`
- [`Backpack:AutoMoveGridItem`](services/Backpack.md#automovegriditem) —— 参数 `gridtype`
- [`Trigger.Backpack:GetShurtItemid`](trigger/Backpack.md#getshurtitemid) —— 参数 `gridtype`
- [`Trigger.Backpack:GetShurtItemnum`](trigger/Backpack.md#getshurtitemnum) —— 参数 `gridtype`

??? note "常量表（4 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Shortcut` | `1` | 🟢 快捷栏 |
    | `Inventory` | `2` | 🟢 存储栏 |
    | `Equip` | `3` | 🟢 装备栏 |
    | `Extend` | `4` | 🟢 扩展背包 |

### BiomeType（怪物刷新地形枚举） {#cmpenv-biometype}

被参数使用：`biometype`

使用该枚举的接口：

- [`World:GetBiomeType`](services/World.md#getbiometype) —— 返回值
- [`World:FindEcosystem`](services/World.md#findecosystem) —— 参数 `biomeType`
- [`World:GetWorldCreateMobRule`](services/World.md#getworldcreatemobrule) —— 参数 `biometype`

??? note "常量表（106 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Sea` | `0` | 🟢 迷拉星浅海 |
    | `GrassLand` | `1` | 🟢 迷拉星草原 |
    | `Desert` | `2` | 🟢 迷拉星沙漠 |
    | `Forest` | `3` | 🟢 迷拉星森林 |
    | `Cliff` | `4` | 🟢 迷拉星峭壁 |
    | `Swamp` | `5` | 🟢 迷拉星沼泽 |
    | `ConiferousForest` | `6` | 🟢 迷拉星针叶林 |
    | `Jungle` | `7` | 🟢 迷拉星丛林 |
    | `IceSheet` | `8` | 🟢 迷拉星冰原 |
    | `FrozenSea` | `9` | 🟢 迷拉星冻洋 |
    | `FrozenRiver` | `10` | 🟢 迷拉星冻河 |
    | `RedSoil` | `11` | 🟢 迷拉星红土 |
    | `RedSoilShore` | `12` | 🟢 迷拉星红土海岸 |
    | `DesertHills` | `13` | 🟢 迷拉星沙漠山丘 |
    | `ForestHills` | `14` | 🟢 迷拉星森林山丘 |
    | `ConiferousForestHills` | `15` | 🟢 迷拉星针叶林山丘 |
    | `IceMountains` | `16` | 🟢 迷拉星冰山 |
    | `JungleHills` | `17` | 🟢 迷拉星丛林山丘 |
    | `River` | `18` | 🟢 迷拉星河流 |
    | `Beach` | `19` | 🟢 迷拉星沙滩 |
    | `CliffEdge` | `20` | 🟢 迷拉星峭壁边缘 |
    | `Earthcore` | `21` | 🟢 烈焰星熔岩之地 |
    | `Airland` | `22` | 🟢 迷拉星空岛 |
    | `Basin` | `23` | 🟢 迷拉星盆地 |
    | `BasinEdge` | `24` | 🟢 迷拉星盆地边缘 |
    | `BasinBamboo` | `25` | 🟢 迷拉星竹林盆地 |
    | `BasinPeach` | `26` | 🟢 迷拉星桃树盆地 |
    | `EyedStarGround` | `27` | 🟢 萌眼星地表 |
    | `EyedStarGroundHills` | `28` | 🟢 萌眼星山丘 |
    | `EyedStarGroundPlain` | `29` | 🟢 萌眼星祭坛平原 |
    | `EyedStarGroundMountain` | `30` | 🟢 萌眼星高山 |
    | `EyedStarGroundHills2` | `31` | 🟢 萌眼星山丘2 |
    | `EyedStarAirlands` | `33` | 🟢 萌眼星空岛 |
    | `EyedStarAirlandsSub1` | `34` | 🟢 萌眼星子空岛1 |
    | `EyedStarAirlandsSub2` | `35` | 🟢 萌眼星子空岛2 |
    | `EyedStarAirlandsSub3` | `36` | 🟢 萌眼星子空岛3 |
    | `EyedStarAirlandsSub4` | `37` | 🟢 萌眼星子空岛4 |
    | `EyedStarAirlandsEdge` | `38` | 🟢 萌眼星空岛边缘 |
    | `RainForest` | `39` | 🟢 迷拉星雨林 |
    | `AirlandGround` | `40` | 🟢 迷拉星空岛地上 |
    | `AirlandAir` | `41` | 🟢 迷拉星空岛空中 |
    | `Volcano` | `42` | 🟢 迷拉星火山主峰 |
    | `VolcanoPlain` | `43` | 🟢 迷拉星火山平原 |
    | `VolcanoMountain` | `44` | 🟢 迷拉星火山山脉 |
    | `VolcanoRiver` | `45` | 🟢 迷拉星火山岩浆河 |
    | `VolcanoCore` | `46` | 🟢 迷拉星火山口 |
    | `DesertOasis` | `47` | 🟢 迷拉星沙漠绿洲 |
    | `DesertLake` | `48` | 🟢 迷拉星沙漠湖泊 |
    | `DeepSea` | `49` | 🟢 迷拉星深海 |
    | `IslandShoreDesert` | `50` | 🟢 迷拉星荒岛海岸 |
    | `IslandLandDesert` | `51` | 🟢 迷拉星荒岛岛心 |
    | `IslandShoreRedsoil` | `52` | 🟢 迷拉星红土岛海岸 |
    | `IslandLandRedsoil` | `53` | 🟢 迷拉星红土岛心 |
    | `IslandShoreReef` | `54` | 🟢 迷拉星珊瑚岛海岸 |
    | `IslandLandReef` | `55` | 🟢 迷拉星珊瑚岛岛心 |
    | `IceSheetConiferousForest` | `56` | 🟢 迷拉星覆雪针叶林 |
    | `IceSheetHighestPeak` | `57` | 🟢 迷拉星雪山主峰 |
    | `IceSheetSecondPeak` | `58` | 🟢 迷拉星雪山副峰 |
    | `IceSheetMountain` | `59` | 🟢 迷拉星雪山山脉 |
    | `IceSheetMountainSide` | `60` | 🟢 迷拉星雪山中部 |
    | `IceSheetPeakPlain` | `61` | 🟢 迷拉星雪山底部 |
    | `IceSheetSecondMountainSide` | `62` | 🟢 迷拉星雪山副峰中部 |
    | `IceSheetFrizebLake` | `63` | 🟢 迷拉星雪山冻湖 |
    | `Canyon` | `64` | 🟢 迷拉星峡谷 |
    | `CanyonEage` | `65` | 🟢 迷拉星峡谷边缘 |
    | `GrassLandArid` | `66` | 🟢 迷拉星干旱草原 |
    | `GrassLandDandelion` | `67` | 🟢 迷拉星草原蒲公英花海 |
    | `GrassLandRapeseed` | `68` | 🟢 迷拉星草原油菜花海 |
    | `ForestLavender` | `69` | 🟢 迷拉星森林薰衣草花海 |
    | `ForestFoxtail` | `70` | 🟢 迷拉星森林狗尾草海 |
    | `ForestChrysanth` | `71` | 🟢 迷拉星森林菊花花海 |
    | `BasinRice` | `72` | 🟢 迷拉星盆地稻田 |
    | `SwampRiverSide` | `73` | 🟢 迷拉星沼泽河畔 |
    | `AirlandShine` | `74` | 🟢 迷拉星粉蝶花空岛 |
    | `CliffPlum` | `75` | 🟢 迷拉星三角梅峭壁 |
    | `IslandLandTulip` | `76` | 🟢 迷拉星郁金香岛心 |
    | `IslandShoreTulip` | `77` | 🟢 迷拉星郁金香海岸 |
    | `City` | `78` | 🟢 迷拉星末日城镇 |
    | `DesertPopulusEuphratica` | `79` | 🟢 迷拉星沙漠胡杨林 |
    | `JungleBlueJacaranda` | `80` | 🟢 迷拉星丛林蓝花楹树林 |
    | `CliffMaple` | `81` | 🟢 迷拉星峭壁枫叶林 |
    | `CliffGinkgo` | `82` | 🟢 迷拉星峭壁银杏林 |
    | `PlainsLake` | `83` | 🟢 迷拉星草原湖泊 |
    | `BasinLake` | `84` | 🟢 迷拉星盆地湖泊 |
    | `ForestLake` | `85` | 🟢 迷拉星森林湖泊 |
    | `ConiferousForestLake` | `86` | 🟢 迷拉星针叶林湖泊 |
    | `RainForestLake` | `87` | 🟢 迷拉星雨林湖泊 |
    | `AirShipPlain` | `88` | 🟢 铁穹平原 |
    | `AirShipFleet` | `89` | 🟢 铁穹舰队 |
    | `MushroomPlain` | `90` | 🟢 荧菇平原（内层） |
    | `StarLakeLake` | `91` | 🟢 星辉湖泊（内层子biome） |
    | `MushroomForest` | `92` | 🟢 菇林（内层子biome） |
    | `StarForest` | `93` | 🟢 星之森林（中层） |
    | `StarForestEdge` | `94` | 🟢 碎岛边境（星影森林边缘子地形） |
    | `CrystalIsland` | `95` | 🟢 晶簇浮岛（外层，环形轨道分布的特色浮岛） |
    | `ShatteredIsles` | `96` | 🟢 破碎离岛（外层主地形，离散散布的小浮岛群；原 BIOME_BRIDGE 改名） |
    | `MushroomHills` | `97` | 🟢 荧菇丘陵（内层子地形） |
    | `MushroomPlainEdge` | `98` | 🟢 荧菇平原边缘（内层最外环） |
    | `CloverStream` | `99` | 🟢 四叶草溪（内层子地形） |
    | `RuneRelic` | `100` | 🟢 符光遗迹（内层 patch 子地形） |
    | `StarForestHills` | `101` | 🟢 星影森林丘陵（中层 patch） |
    | `DarkWoods` | `102` | 🟢 昏暗树林（中层 patch） |
    | `CatDogVillage` | `103` | 🟢 猫狗村（中层 patch） |
    | `CorruptededRuins` | `104` | 🟢 腐化遗岛（外层 Boss 区域，环形轨道上的特殊大浮岛） |
    | `MushroomVillage` | `105` | 🟢 蘑菇村（内层 patch） |
    | `Void` | `106` | 🟢 星尘之境虚空（纯空壳：不建块/不刷植被/动物/矿） |

### BlockAttr（方块属性枚举） {#cmpenv-blockattr}

方块属性开关，配合 `Block:SetBlockSettingAttState(blockid, atttype, switch)` 的 `atttype` 使用（`switch` 为布尔）。各成员是独立的一项开关（值 `1/2/4/8/16`），一次调用只改一项，不要当成需要相加的位掩码。

被参数使用：`blockattr`

??? note "常量表（11 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `EnableDestroyed` | `1` | 🔵 可破坏 |
    | `ExplodeResistance` | `1` | 🟢 爆炸抗性 |
    | `EnableBeoperated` | `2` | 🔵 可操作 |
    | `Hardness` | `2` | 🟢 硬度 |
    | `Glissade` | `3` | 🟢 滑行惯性 |
    | `EnableBepushed` | `4` | 🔵 可被推动 |
    | `BurningSpeed` | `4` | 🟢 燃烧速度 |
    | `BurningProbability` | `5` | 🟢 燃烧几率 |
    | `Lightness` | `6` | 🟢 亮度 |
    | `EnableDropItem` | `8` | 🔵 可掉落道具 |
    | `BepushedDropItem` | `16` | 🔵 被推动时掉落道具 |

### BlockLimits（方块权限） {#cmpenv-blocklimits}

被参数使用：`blocklimits`

使用该枚举的接口：

- [`Block:GetBlockSettingAttState`](services/Block.md#getblocksettingattstate) —— 参数 `atttype`
- [`Block:SetBlockSettingAttState`](services/Block.md#setblocksettingattstate) —— 参数 `atttype`

??? note "常量表（5 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `EnableDestroyed` | `1` | 🟢 可破坏 |
    | `EnableBeoperated` | `2` | 🟢 可操作 |
    | `EnableBepushed` | `4` | 🟢 可被推动 |
    | `EnableDropItem` | `8` | 🟢 可掉落道具 |
    | `BepushedDropItem` | `16` | 🟢 被推动掉落 |

### BlockStatus（方块状态） {#cmpenv-blockstatus}

被参数使用：`blockstatus`

??? note "常量表（2 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Active` | `1` | 🟢 活跃(被激活) |
    | `Inactive` | `2` | 🟢 不活跃(未被激活) |

### CameraModel（摄像机属性） {#cmpenv-cameramodel}

被参数使用：`codemodel`

使用该枚举的接口：

- [`Player:SetCameraAttrState`](services/Player.md#setcameraattrstate) —— 参数 `attr`
- [`Trigger.Player:SetCameraAttrState`](trigger/Player.md#setcameraattrstate) —— 参数 `attr`

??? note "常量表（5 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `MoveFollow` | `1` | 🟢 跟随角色移动 |
    | `RotateFollow` | `2` | 🟢 跟随角色旋转 |
    | `Autoindent` | `3` | 🟢 阻挡后自动缩进 |
    | `RelativeRotate` | `4` | 🟢 相对人物旋转 |
    | `RoleTranslucent` | `5` | 🟢 角色半透 |

### CameraRotate（摄像机旋转模式） {#cmpenv-camerarotate}

被参数使用：`camerarotate`

使用该枚举的接口：

- [`Player:SetCameraRotMode`](services/Player.md#setcamerarotmode) —— 参数 `attr`
- [`Trigger.Player:SetCameraRotMode`](trigger/Player.md#setcamerarotmode) —— 参数 `attr`

??? note "常量表（4 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `AllDir` | `1` | 🟢 全方向 |
    | `OnlyYaw` | `2` | 🟢 仅左右 |
    | `OnlyPitch` | `3` | 🟢 仅上下 |
    | `NoTurn` | `4` | 🟢 无法转动 |

### CreatureAttr（生物属性枚举） {#cmpenv-creatureattr}

生物属性 ID，配合 `Actor:GetAttr` / `Actor:SetAttr` / `Actor:IncreasesAttr` 使用；`Enable*` 为布尔开关，其余为数值属性。

被参数使用：`creatureattr`

使用该枚举的接口：

- [`Actor:GetActionAttrState`](services/Actor.md#getactionattrstate) —— 参数 `actionattr`
- [`Actor:SetActionAttrState`](services/Actor.md#setactionattrstate) —— 参数 `actionattr`
- [`Monster:GetAttr`](services/Monster.md#getattr) —— 参数 `atttype`
- [`Monster:SetAttr`](services/Monster.md#setattr) —— 参数 `atttype`

??? note "常量表（40 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `MaxHp` | `1` | 🟢 最大生命值 |
    | `EnableMove` | `1` | 🟢 可移动 |
    | `CurHp` | `2` | 🟢 当前生命值 |
    | `HpRecover` | `3` | 🟢 生命恢复 |
    | `MaxHunger` | `5` | 🟢 最大饥饿值 |
    | `CurHunger` | `6` | 🟢 当前饥饿值 |
    | `MaxOxygen` | `7` | 🔵 最大氧气值 |
    | `CurOxygen` | `8` | 🟢 当前氧气值 |
    | `RecoverOxygen` | `9` | 🔵 氧气恢复 |
    | `WalkSpeed` | `10` | 🟢 移动速度 |
    | `RunSpeed` | `11` | 🔵 奔跑速度 |
    | `SwinSpeed` | `13` | 🟢 游泳速度 |
    | `JumpPower` | `14` | 🟢 跳跃力 |
    | `Weight` | `15` | 🔵 体重 |
    | `Dodge` | `16` | 🟢 闪避率 |
    | `AtkMelee` | `17` | 🟢 近战攻击 |
    | `AtkRemote` | `18` | 🟢 远程攻击 |
    | `DefMelee` | `19` | 🟢 近战防御 |
    | `DefRemote` | `20` | 🟢 远程防御 |
    | `Dimension` | `21` | 🟢 模型大小 |
    | `Level` | `23` | 🟢 等级 |
    | `DefChaos` | `24` | 🟢 混乱防御 |
    | `PackSize` | `25` | 🟢 背包空间 |
    | `ViewDistance` | `26` | 🟢 视野距离 |
    | `BodyLerpSpeed` | `27` | 🟢 转身速度 |
    | `AtkPhysical` | `28` | 🟢 物理攻击 |
    | `AtkMagic` | `29` | 🟢 元素攻击 |
    | `DefPhysical` | `30` | 🟢 物理防御 |
    | `DefMagic` | `31` | 🟢 元素防御 |
    | `EnableAttack` | `32` | 🟢 可攻击 |
    | `ExtraHp` | `32` | 🟢 临时生命值 |
    | `Toughness` | `33` | 🟢 韧性值 |
    | `FlySpeed` | `39` | 🟢 飞行速度 |
    | `ViewDis` | `40` | 🟢 视野范围 |
    | `AttackDis` | `41` | 🟢 攻击距离 |
    | `Atk` | `42` | 🟢 攻击力 |
    | `EnableBeattacked` | `64` | 🟢 可被攻击 |
    | `EnableBekilled` | `128` | 🟢 可被杀死 |
    | `EnablePickup` | `256` | 🟢 可拾取道具 |
    | `EnableDeathdropitem` | `512` | 🟢 死亡掉落 |

### DropMode（掉落物掉落方式） {#cmpenv-dropmode}

被参数使用：`dropmode`、`droptype`

??? note "常量表（6 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `DiscardItem` | `2` | 🟢 丢弃道具 |
    | `DestroyBox` | `3` | 🟢 箱子被破坏掉落 |
    | `DefeatMob` | `4` | 🟢 生物被击败掉落 |
    | `DestroyBlock` | `5` | 🟢 方块被破坏掉落 |
    | `SpawnItem` | `6` | 🟢 触发器创建 |
    | `ChangePlayMode` | `7` | 🟢 掉落物对象转玩法创建 |

### Easing（线性变换） {#cmpenv-easing}

缓动曲线，配合各类带 `animId` / `easetype` 的动画接口（`World:SetSkyBoxFilterAnim`、`Player:SetCameraPosTransformTo`、`CustomUI:PlayElementAnim` 等）。`In` 为渐入、`Out` 为渐出、`InOut` 为先渐入再渐出，曲线阶数越高变化越急；`None` 无动画、`Linear` 匀速。

被参数使用：`easeType`、`easetype`

使用该枚举的接口：

- [`CustomUI:SetState`](services/CustomUI.md#setstate) —— 参数 `easeType`
- [`CustomUI:PlayElementAnim`](services/CustomUI.md#playelementanim) —— 参数 `easetype`
- [`CustomUI:SmoothScaleByEx`](services/CustomUI.md#smoothscalebyex) —— 参数 `easeType`
- [`Player:SetCameraFovTransformBy`](services/Player.md#setcamerafovtransformby) —— 参数 `animid`
- [`Player:SetCameraFovTransformTo`](services/Player.md#setcamerafovtransformto) —— 参数 `animid`
- [`Player:SetCameraPosTransformBy`](services/Player.md#setcamerapostransformby) —— 参数 `animid`
- [`Player:SetCameraPosTransformTo`](services/Player.md#setcamerapostransformto) —— 参数 `animid`
- [`Player:SetCameraRotTransformBy`](services/Player.md#setcamerarottransformby) —— 参数 `animid`
- [`Player:SetCameraRotTransformTo`](services/Player.md#setcamerarottransformto) —— 参数 `animid`
- [`World:SetSkyBoxColorAnim`](services/World.md#setskyboxcoloranim) —— 参数 `animId`
- [`World:SetSkyBoxFilterAnim`](services/World.md#setskyboxfilteranim) —— 参数 `animId`
- [`World:SetSkyBoxMapsAnim`](services/World.md#setskyboxmapsanim) —— 参数 `animId`
- [`Trigger.CustomUI:SetState`](trigger/CustomUI.md#setstate) —— 参数 `easeType`
- [`Trigger.World:SetSkyBoxColorAnim`](trigger/World.md#setskyboxcoloranim) —— 参数 `animId`
- [`Trigger.World:SetSkyBoxFilterColorAnim`](trigger/World.md#setskyboxfiltercoloranim) —— 参数 `animId`
- [`Trigger.World:SetSkyBoxMapsAnim`](trigger/World.md#setskyboxmapsanim) —— 参数 `animId`

??? note "常量表（33 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `None` | `-1` | 🟢 无动画 |
    | `Linear` | `0` | 🟢 直线变换 |
    | `SineIn` | `1` | 🔵 正弦渐入 |
    | `SineOut` | `2` | 🔵 正弦渐出 |
    | `SineInOut` | `3` | 🔵 正弦先渐入再渐出 |
    | `QuadIn` | `4` | 🟢 平方曲线1渐入 |
    | `QuadOut` | `5` | 🟢 平方曲线2渐出 |
    | `QuadInOut` | `6` | 🟢 平方曲线3进出 |
    | `CubicIn` | `7` | 🔵 三次方渐入 |
    | `CubicOut` | `8` | 🔵 三次方渐出 |
    | `CubicInOut` | `9` | 🔵 三次方先渐入再渐出 |
    | `QuartIn` | `10` | 🔵 四次方渐入 |
    | `QuartOut` | `11` | 🔵 四次方渐出 |
    | `QuartInOut` | `12` | 🔵 四次方先渐入再渐出 |
    | `QuintIn` | `13` | 🔵 五次方渐入 |
    | `QuintOut` | `14` | 🔵 五次方渐出 |
    | `QuintInOut` | `15` | 🔵 五次方先渐入再渐出 |
    | `ExpoIn` | `16` | 🟢 指数曲线1渐入 |
    | `ExpoOut` | `17` | 🟢 指数曲线2渐出 |
    | `ExpoInOut` | `18` | 🟢 指数曲线3进出 |
    | `CircIn` | `19` | 🟢 圆曲线1渐入 |
    | `CircOut` | `20` | 🟢 圆曲线2渐出 |
    | `CircInOut` | `21` | 🟢 圆曲线3进出 |
    | `ElasticIn` | `22` | 🟢 弹簧曲线1渐入 |
    | `ElasticOut` | `23` | 🟢 弹簧曲线2渐出 |
    | `ElasticInOut` | `24` | 🟢 弹簧曲线3进出 |
    | `BackIn` | `25` | 🟢 回退曲线1渐入 |
    | `BackOut` | `26` | 🟢 回退曲线2渐出 |
    | `BackInOut` | `27` | 🟢 回退曲线3进出 |
    | `BounceIn` | `28` | 🟢 弹跳曲线1渐入 |
    | `BounceOut` | `29` | 🟢 弹跳曲线1渐出 |
    | `BounceInOut` | `30` | 🟢 弹跳曲线1进出 |
    | `Custom` | `31` | 🔵 自定义缓动 |

### ElementAttr（元件属性） {#cmpenv-elementattr}

自定义 UI 元件属性 ID，作为 `CustomUI:GetElementAttrValue` 等接口的 `attr`。`PositionX/Y` 是相对父容器的坐标，`GlobalPosX/Y` 是屏幕绝对坐标，`ScrollX/Y` 是滚动容器内的滚动位置。

被参数使用：`elementattr`

使用该枚举的接口：

- [`CustomUI:GetElementAttrValue`](services/CustomUI.md#getelementattrvalue) —— 参数 `attrIdx`
- [`CustomUI:GetUIViewAttrValue`](services/CustomUI.md#getuiviewattrvalue) —— 参数 `attrIdx`
- [`Trigger.CustomUI:GetElementAttrValue`](trigger/CustomUI.md#getelementattrvalue) —— 参数 `enumId`

??? note "常量表（27 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Name` | `1` | 🟢 名称 |
    | `Id` | `2` | 🔵 元件ID |
    | `PositionX` | `3` | 🔵 X坐标 |
    | `PositionY` | `4` | 🔵 Y坐标 |
    | `Color` | `5` | 🟢 颜色 |
    | `Height` | `6` | 🔵 高度 |
    | `Width` | `7` | 🔵 宽度 |
    | `Text` | `8` | 🟢 文本 |
    | `Transparency` | `9` | 🟢 透明度 |
    | `Angle` | `10` | 🟢 角度 |
    | `Visibility` | `11` | 🟢 显示/隐藏状态 |
    | `ScrollX` | `12` | 🔵 横向滚动位置 |
    | `ScrollY` | `13` | 🔵 纵向滚动位置 |
    | `GlobalPosX` | `14` | 🔵 绝对X坐标 |
    | `GlobalPosY` | `15` | 🔵 绝对Y坐标 |
    | `Texture` | `16` | 🔵 贴图 |
    | `Position` | `103` | 🟢 位置 |
    | `Size` | `104` | 🟢 尺寸 |
    | `ScrollPosition` | `105` | 🟢 滚动容器位置 |
    | `GlobalPos` | `106` | 🟢 绝对位置 |
    | `ProgressImg` | `107` | 🔵 进度条图片 |
    | `ProgressBackground` | `108` | 🔵 进度条背景图 |
    | `FontSize` | `109` | 🔵 字号 |
    | `ProgressMinValue` | `110` | 🔵 进度条最小值 |
    | `ProgressMaxValue` | `111` | 🔵 进度条最大值 |
    | `ProgressCurrentValue` | `112` | 🔵 进度条当前值 |
    | `ProgressCurrentAndMaxValue` | `113` | 🔵 进度条当前值/最大值 |

### ElementType（元件类型） {#cmpenv-elementtype}

被参数使用：`elementtype`

使用该枚举的接口：

- [`CustomUI:CreateElement`](services/CustomUI.md#createelement) —— 参数 `elementType`
- [`Trigger.CustomUI:CreateElement`](trigger/CustomUI.md#createelement) —— 参数 `elementType`

??? note "常量表（6 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Texture` | `1` | 🟢 图片 |
    | `Button` | `2` | 🟢 按钮 |
    | `Text` | `3` | 🟢 文本 |
    | `InputText` | `4` | 🟢 输入框 |
    | `Loader3D` | `5` | 🟢 3d装载器 |
    | `SlidingContainer` | `6` | 🟢 滑动容器 |

### EquipSlotType（装备部位类型） {#cmpenv-equipslottype}

被参数使用：`equipslot`、`slottype`

使用该枚举的接口：

- [`Item:GetEquipItemGridID`](services/Item.md#getequipitemgridid) —— 返回值

??? note "常量表（10 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Head` | `0` | 🟢 头 |
    | `Breast` | `1` | 🟢 身体 |
    | `Legging` | `2` | 🟢 腿 |
    | `Shoe` | `3` | 🟢 脚 |
    | `Pifeng` | `4` | 🟢 披风 |
    | `Weapon` | `5` | 🟢 武器 |
    | `Custom1` | `6` | 🟢 自定义装备位1 |
    | `Custom2` | `7` | 🟢 自定义装备位2 |
    | `Custom3` | `8` | 🟢 自定义装备位3 |
    | `MaxSlots` | `9` | 🟢 最大装备栏(用于判断有效性) |

### FaceDir（朝向） {#cmpenv-facedir}

被参数使用：`face`、`facedir`

使用该枚举的接口：

- [`Area:ReplaceAreaBlock`](services/AreaService.md#replaceareablock) —— 参数 `face`
- [`Area:ReplaceAreaRangeBlock`](services/AreaService.md#replacearearangeblock) —— 参数 `face`
- [`Area:FillBlockAreaRange`](services/AreaService.md#fillblockarearange) —— 参数 `face`
- [`Block:GetBlockDataByDir`](services/Block.md#getblockdatabydir) —— 参数 `dir`
- [`Block:GetBlockDir`](services/Block.md#getblockdir) —— 返回值
- [`Block:SetBlockDir`](services/Block.md#setblockdir) —— 参数 `dir`
- [`Block:ReplaceBlock`](services/Block.md#replaceblock) —— 参数 `face`
- [`Block:ConvertBlockDirToData`](services/Block.md#convertblockdirtodata) —— 参数 `dir`
- [`Block:PlaceBlock`](services/Block.md#placeblock) —— 参数 `face`
- [`World:GetRayBlock`](services/World.md#getrayblock) —— 参数 `face`
- [`Trigger.Actor:SetFaceDir`](trigger/Actor.md#setfacedir) —— 参数 `facedir`
- [`Trigger.Actor:GetOrthogonalDirection`](trigger/Actor.md#getorthogonaldirection) —— 参数 `dirtype`
- [`Trigger.Area:ReplaceAreaBlock`](trigger/Area.md#replaceareablock) —— 参数 `face`
- [`Trigger.Area:FillBlock`](trigger/Area.md#fillblock) —— 参数 `face`
- [`Trigger.Block:CheckBlockDir`](trigger/Block.md#checkblockdir) —— 参数 `dir`
- [`Trigger.Block:SetBlockDir`](trigger/Block.md#setblockdir) —— 参数 `dir`
- [`Trigger.Block:CreateBlock`](trigger/Block.md#createblock) —— 参数 `face`
- [`Trigger.Block:CreateSpcBlock`](trigger/Block.md#createspcblock) —— 参数 `face`
- [`Trigger.GameObject:CreatePrefabInstEx`](trigger/GameObject.md#createprefabinstex) —— 参数 `face`
- [`Trigger.World:GetDirRayDetection`](trigger/World.md#getdirraydetection) —— 参数 `dir`
- [`Trigger.World:GetRayBlock`](trigger/World.md#getrayblock) —— 参数 `face`
- [`Trigger.World:GetRayDetectionPos`](trigger/World.md#getraydetectionpos) —— 参数 `dir`

??? note "常量表（7 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `None` | `-1` | 🟢 未指定 |
    | `NegX` | `0` | 🟢 x反方向, 西 |
    | `PosX` | `1` | 🟢 x正方向, 东 |
    | `NegZ` | `2` | 🟢 z反方向, 南 |
    | `PosZ` | `3` | 🟢 z正方向, 北 |
    | `NegY` | `4` | 🟢 y反方向, 下 |
    | `PosY` | `5` | 🟢 y正方向, 上 |

### GSoundType（场景音效类型） {#cmpenv-gsoundtype}

场景音效类型：`Dig` 挖掘、`Destroy` 破坏、`Place` 放置、`FallGround` 落地、`Walk` 行走，用于按动作区分方块/角色音效。

被参数使用：`gsoundtype`

??? note "常量表（5 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Dig` | `0` | 🔵 挖掘 |
    | `Destroy` | `1` | 🔵 破坏 |
    | `Place` | `2` | 🔵 放置 |
    | `FallGround` | `3` | 🔵 落地 |
    | `Walk` | `4` | 🔵 行走 |

### GraphicsType（图文信息枚举） {#cmpenv-graphicstype}

被参数使用：`graphType`、`graphid`、`graphtype`

使用该枚举的接口：

- [`Graphics:UpdateGraphicsProgressById`](services/Graphics.md#updategraphicsprogressbyid) —— 参数 `graphid`
- [`Graphics:UpdateGraphicsTextById`](services/Graphics.md#updategraphicstextbyid) —— 参数 `graphid`

??? note "常量表（13 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Hornbook` | `1` | 🟢 文字板 |
    | `Suspendbook` | `2` | 🟢 漂浮文字 |
    | `Progress` | `3` | 🟢 进度条 |
    | `ArrowPos` | `4` | 🟢 箭头 指向位置 |
    | `ArrowActor` | `5` | 🟢 箭头 指向生物 |
    | `LinePos` | `6` | 🟢 线 指向位置 |
    | `LineActor` | `7` | 🟢 线 指向生物 |
    | `SurfacePos` | `8` | 🟢 面 指向界面 |
    | `SurfaceActor` | `9` | 🟢 面 指向生物 |
    | `Image` | `10` | 🟢 图片 |
    | `NavPathPos` | `11` | 🟢 寻路引导线 指向位置 |
    | `Brush` | `12` | 🟢 笔刷 |
    | `Bubble` | `13` | 🟢 气泡 |

### GridAttr（ItemId） {#cmpenv-gridattr}

被参数使用：`gridattr`

使用该枚举的接口：

- [`Item:GetGridAttr`](services/Item.md#getgridattr) —— 参数 `attr`
- [`Item:SetGridAttr`](services/Item.md#setgridattr) —— 参数 `attr`
- [`WorldContainer:GetGridAttr`](services/WorldContainer.md#getgridattr) —— 参数 `attr`
- [`WorldContainer:SetGridAttr`](services/WorldContainer.md#setgridattr) —— 参数 `attr`
- [`Backpack:GetGridAttr`](services/Backpack.md#getgridattr) —— 参数 `attr`
- [`Backpack:SetGridAttr`](services/Backpack.md#setgridattr) —— 参数 `attr`
- [`Trigger.World:GetContainerGridAttr`](trigger/World.md#getcontainergridattr) —— 参数 `attr`
- [`Trigger.World:SetContainerGridAttr`](trigger/World.md#setcontainergridattr) —— 参数 `attr`

??? note "常量表（3 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `ItemNum` | `1` | 🟢 道具数量 |
    | `Durable` | `2` | 🟢 耐久度 |
    | `Toughness` | `3` | 🟢 韧性 |

### GroupWeatherType（天气状态枚举,局部天气） {#cmpenv-groupweathertype}

被参数使用：`weather`、`weatherid`、`wtype`

使用该枚举的接口：

- [`World:GetGroupWeather`](services/World.md#getgroupweather) —— 返回值
- [`World:SetGroupWeather`](services/World.md#setgroupweather) —— 参数 `weatherid`
- [`World:SetWeatherType`](services/World.md#setweathertype) —— 参数 `wtype`
- [`World:RandomWeatherID`](services/World.md#randomweatherid) —— 返回值
- [`Mod:SetWeatherType`](services/Mod.md#setweathertype) —— 参数 `wtype`

??? note "常量表（12 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `ShineAndRain` | `0` | 🟢 晴雨交替 |
    | `Shine` | `1` | 🟢 晴天 |
    | `Rain` | `2` | 🟢 雨天 |
    | `Thunder` | `3` | 🟢 雷暴 |
    | `Bad` | `4` | 🟢 恶劣天气 |
    | `Snow` | `5` | 🟢 雪天 |
    | `Sandduststorm` | `6` | 🟢 沙尘暴 |
    | `Tempest` | `7` | 🟢 暴风雨 |
    | `Blizzard` | `8` | 🟢 暴风雪 |
    | `MeteorShower` | `9` | 🟢 流星雨 |
    | `Aurora` | `10` | 🟢 极光天 |
    | `VoidFog` | `11` | 🟢 虚空浓雾 |

### GunState（枪械状态） {#cmpenv-gunstate}

被参数使用：`gunstate`

??? note "常量表（2 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Entry` | `1` | 🟢 进入 |
    | `Exit` | `2` | 🟢 离开 |

### HorizontalOffset（水平偏移） {#cmpenv-horizontaloffset}

被参数使用：`horioffset`

使用该枚举的接口：

- [`CustomUI:SetRelationPosition`](services/CustomUI.md#setrelationposition) —— 参数 `v`
- [`Trigger.CustomUI:SetRelationPosition`](trigger/CustomUI.md#setrelationposition) —— 参数 `v`

??? note "常量表（3 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Left` | `1` | 🟢 居左 |
    | `Centered` | `2` | 🟢 居中 |
    | `Right` | `3` | 🟢 居右 |

### HurtType（伤害类型枚举） {#cmpenv-hurttype}

伤害类型。多数成员是引擎内部的 `ATTACK_*` 伤害常量（如 `Melee` = `ATTACK_PUNCH`、`Burning` = `ATTACK_FIRE`）；`Physics` / `Magic` 分别等于 `MAX_PHYSICS_ATTACK` / `MAX_MAGIC_ATTACK`，是物理/魔法的汇总类型；`All` 为 `-1`，表示不限制伤害类型。

被参数使用：`hurttype`

使用该枚举的接口：

- [`Actor:SetImmuneType`](services/Actor.md#setimmunetype) —— 参数 `immunetype`
- [`Actor:ActorHurt`](services/Actor.md#actorhurt) —— 参数 `attacktype`
- [`Actor:ActorHurtArea`](services/Actor.md#actorhurtarea) —— 参数 `attacktype`
- [`Actor:PlayerHurt`](services/Actor.md#playerhurt) —— 参数 `attacktype`
- [`Trigger.Actor:SetImmuneAttackType`](trigger/Actor.md#setimmuneattacktype) —— 参数 `vlues`
- [`Trigger.Actor:RemoveImmuneAttackType`](trigger/Actor.md#removeimmuneattacktype) —— 参数 `vlues`
- [`Trigger.Actor:ActorDoHurt`](trigger/Actor.md#actordohurt) —— 参数 `itype`

??? note "常量表（21 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `All` | `-1` | 🟢 所有伤害（只设置免疫伤害接口有效） |
    | `Antiinjury` | `ATTACK_ANTIINJURY` | 🟢 反伤 attack_antiinjury |
    | `Anvil` | `ATTACK_ANVIL` | 🟢 被砸中伤害 attack_anvil |
    | `Asphyxia` | `ATTACK_WALL` | 🟢 窒息伤害 attack_wall |
    | `Bomb` | `ATTACK_EXPLODE` | 🟢 爆炸伤害 attack_explode |
    | `Burning` | `ATTACK_FIRE` | 🟢 燃烧伤害 attack_fire |
    | `Cactus` | `ATTACK_CACTUS` | 🟢 仙人掌伤害 attack_cactus |
    | `Drown` | `ATTACK_DROWN` | 🟢 溺水伤害 attack_drown |
    | `Fall` | `ATTACK_FALLING` | 🟢 跌落伤害 attack_falling |
    | `Fixed` | `ATTACK_FIXED` | 🟢 固定伤害 attack_fixed |
    | `Flash` | `ATTACK_FLASH` | 🟢 电元素伤害 attack_flash |
    | `Ice` | `ATTACK_ICE` | 🟢 冰元素伤害 attack_flash |
    | `Laser` | `ATTACK_BLOCK_LASER` | 🟢 被激光伤害 attack_block_laser |
    | `Magic` | `MAX_MAGIC_ATTACK` | 🔵 魔法伤害 |
    | `Melee` | `ATTACK_PUNCH` | 🟢 近战伤害 attack_punch |
    | `Physics` | `MAX_PHYSICS_ATTACK` | 🔵 物理伤害 |
    | `Remote` | `ATTACK_RANGE` | 🟢 远程伤害 attack_range |
    | `Suffocate` | `ATTACK_SUFFOCATE` | 🟢 水下生物在空气中窒息伤害 attack_suffocate |
    | `Sun` | `ATTACK_SUN` | 🟢 日晒 attack_sun |
    | `Toxin` | `ATTACK_POISON` | 🟢 毒素伤害 attack_poison |
    | `Wither` | `ATTACK_WITHER` | 🟢 凋零伤害 attack_wither |

### InnerPopUpview（游戏内弹窗界面类型） {#cmpenv-innerpopupview}

内置弹窗界面 ID，作为 `Player:OpenInnerView` / `World:SetInnerViewEnable` 的 `iview`。`bopen = false` 表示禁用该内置界面（如禁用储物箱、小地图）。

被参数使用：`innerpopupview`

使用该枚举的接口：

- [`Player:OpenInnerView`](services/Player.md#openinnerview) —— 参数 `iview`
- [`World:GetInnerViewEnable`](services/World.md#getinnerviewenable) —— 参数 `iview`
- [`World:SetInnerViewEnable`](services/World.md#setinnerviewenable) —— 参数 `iview`
- [`Trigger.Player:OpenInnerView`](trigger/Player.md#openinnerview) —— 参数 `view`

??? note "常量表（18 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `FollowTheAuthor` | `1` | 🔵 关注作者界面 |
    | `CollectMaps` | `2` | 🟢 收藏地图界面 |
    | `EvaluateMaps` | `3` | 🟢 评价地图界面 |
    | `InviteFriend` | `4` | 🟢 邀请好友界面 |
    | `StorageBox` | `5` | 🟢 储物箱界面 |
    | `ItemTips` | `6` | 🟢 道具提示界面 |
    | `BuffStatus` | `7` | 🟢 状态界面 |
    | `Specialty` | `8` | 🟢 特长界面 |
    | `ItemProcessing` | `9` | 🟢 道具加工界面 |
    | `BackPackTask` | `10` | 🟢 背包任务界面 |
    | `BackPackEra` | `11` | 🟢 背包科技界面 |
    | `BackPackRole` | `12` | 🟢 背包角色界面 |
    | `AnimView` | `13` | 🟢 动作列表界面 |
    | `MiniMap` | `14` | 🟢 小地图界面 |
    | `MiniShop` | `15` | 🟢 官方商城界面 |
    | `Atlas` | `16` | 🔵 图鉴界面 |
    | `InscriptionTable` | `17` | 🔵 铭文台界面 |
    | `AdventureHandBook` | `18` | 🟢 ,冒险手册界面 |

### ItemAttr（道具属性） {#cmpenv-itemattr}

被参数使用：`itemattr`

使用该枚举的接口：

- [`Item:GetAttr`](services/Item.md#getattr) —— 参数 `attr`

??? note "常量表（13 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Attack` | `1` | 🟢 攻击力 |
    | `Stackmax` | `2` | 🟢 叠加数 |
    | `ShortDefense` | `3` | 🟢 近战防御 |
    | `LongDefense` | `4` | 🟢 远程防御 |
    | `ExplodeDefense` | `5` | 🟢 爆炸防御 |
    | `FireDefense` | `6` | 🟢 燃烧防御 |
    | `PoisonDefense` | `7` | 🟢 毒素防御 |
    | `WitherDefense` | `8` | 🟢 混乱防御 |
    | `Duration` | `9` | 🟢 耐久度 |
    | `FireInterval` | `10` | 🟢 射击间隔 |
    | `Magazines` | `11` | 🟢 弹夹量 |
    | `Quality` | `12` | 🟢 品质 |
    | `ItemType` | `13` | 🟢 道具类型 |

### KeyCode（按键枚举） {#cmpenv-keycode}

被参数使用：`keycode`

??? note "常量表（46 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `A` | `"A"` | 🟢 按键A |
    | `Alt` | `"ALT"` | 🟢 按键Alt |
    | `B` | `"B"` | 🟢 按键B |
    | `C` | `"C"` | 🟢 按键C |
    | `Ctrl` | `"CTRL"` | 🟢 按键Ctrl |
    | `D` | `"D"` | 🟢 按键D |
    | `Down` | `"DOWN"` | 🟢 按键Down |
    | `E` | `"E"` | 🟢 按键E |
    | `F` | `"F"` | 🟢 按键F |
    | `G` | `"G"` | 🟢 按键G |
    | `H` | `"H"` | 🟢 按键H |
    | `I` | `"I"` | 🟢 按键I |
    | `J` | `"J"` | 🟢 按键J |
    | `K` | `"K"` | 🟢 按键K |
    | `L` | `"L"` | 🟢 按键L |
    | `Left` | `"LEFT"` | 🟢 按键Left |
    | `LeftButton` | `"LEFTBUTTON"` | 🟢 鼠标左键 |
    | `M` | `"M"` | 🟢 按键M |
    | `N` | `"N"` | 🟢 按键N |
    | `Number0` | `"0"` | 🟢 按键0 |
    | `Number1` | `"1"` | 🟢 按键1 |
    | `Number2` | `"2"` | 🟢 按键2 |
    | `Number3` | `"3"` | 🟢 按键3 |
    | `Number4` | `"4"` | 🟢 按键4 |
    | `Number5` | `"5"` | 🟢 按键5 |
    | `Number6` | `"6"` | 🟢 按键6 |
    | `Number7` | `"7"` | 🟢 按键7 |
    | `Number8` | `"8"` | 🟢 按键8 |
    | `Number9` | `"9"` | 🟢 按键9 |
    | `O` | `"O"` | 🟢 按键O |
    | `P` | `"P"` | 🟢 按键P |
    | `Q` | `"Q"` | 🟢 按键Q |
    | `R` | `"R"` | 🟢 按键R |
    | `Right` | `"RIGHT"` | 🟢 按键Right |
    | `RightButton` | `"RIGHTBUTTON"` | 🟢 鼠标右键 |
    | `S` | `"S"` | 🟢 按键S |
    | `Shift` | `"SHIFT"` | 🟢 按键Shift |
    | `Space` | `"SPACE"` | 🟢 按键空格 |
    | `T` | `"T"` | 🟢 按键T |
    | `U` | `"U"` | 🟢 按键U |
    | `Up` | `"UP"` | 🟢 按键Up |
    | `V` | `"V"` | 🟢 按键V |
    | `W` | `"W"` | 🟢 按键W |
    | `X` | `"X"` | 🟢 按键X |
    | `Y` | `"Y"` | 🟢 按键Y |
    | `Z` | `"Z"` | 🟢 按键Z |

### LogLevel（输出日志等级） {#cmpenv-loglevel}

被参数使用：`logtype`

使用该枚举的接口：

- [`Log:DealLog`](services/Log.md#deallog) —— 参数 `logLevel`
- [`Log:PrintDevLog`](services/Log.md#printdevlog) —— 参数 `logType`
- [`Log:PrintDevLog`](services/Log.md#printdevlog) —— 参数 `logLevel`
- [`Log:PrintLog`](services/Log.md#printlog) —— 参数 `logLevel`

??? note "常量表（3 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Print` | `1` | 🟢 普通输出 |
    | `Warn` | `2` | 🟢 警告输出 |
    | `Error` | `3` | 🟢 错误输出 |

### MapMarkType（地图标记形状） {#cmpenv-mapmarktype}

地图标记形状：`Line` 线段、`Rect` 矩形、`Circle` 圆形，用于地图标记（`World:PixelMapAddMarker` 等接口的 `params` 表）描述标记轮廓。

被参数使用：`marktype`

??? note "常量表（3 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Line` | `0` | 🔵 线段 |
    | `Rect` | `1` | 🔵 矩形 |
    | `Circle` | `2` | 🔵 圆形 |

### MatchMode（标签匹配方式） {#cmpenv-matchmode}

被参数使用：`matchmode`

使用该枚举的接口：

- [`Area:GetActorsByTags`](services/AreaService.md#getactorsbytags) —— 参数 `mathcmode`
- [`Actor:HasTags`](services/Actor.md#hastags) —— 参数 `mathcmode`
- [`Data.Array:HasIntersectionByTags`](services/Array.md#hasintersectionbytags) —— 参数 `mathcmode`
- [`Trigger.ArrayTmp:GetActorsByTags`](trigger/ArrayTmp.md#getactorsbytags) —— 参数 `mathcmode`

??? note "常量表（2 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `All` | `1` | 🟢 全部匹配 |
    | `Any` | `2` | 🟢 部分匹配 |

### ModAttribType（属性修正类型） {#cmpenv-modattribtype}

属性修正类型，配合 `Actor:SetModAttrib` / `Actor:AddModAttrib` 的 `attrtype` 使用。`Attack*` 是某类伤害的输出加成，`Damaged*` 是受到该类伤害时的修正，`Armor*` 是对应伤害类型的护甲值；注意它与 `RoleAttr` / `CreatureAttr`（属性本体 ID）不是一回事：前者是「修正量」，后者是「属性本身」。

被参数使用：`attrtype`

使用该枚举的接口：

- [`Actor:SetModAttrib`](services/Actor.md#setmodattrib) —— 参数 `attrtype`
- [`Actor:AddModAttrib`](services/Actor.md#addmodattrib) —— 参数 `attrtype`

??? note "常量表（37 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `MoveSpeed` | `0` | 🔵 移动速度 |
    | `SwimSpeed` | `1` | 🔵 游泳速度 |
    | `JumpSpeed` | `2` | 🔵 跳跃速度 |
    | `AttackPunch` | `3` | 🔵 近战攻击力 |
    | `AttackRange` | `4` | 🔵 远程攻击力 |
    | `AttackExplode` | `5` | 🔵 爆炸攻击力 |
    | `AttackFire` | `6` | 🔵 火焰攻击力 |
    | `AttackPoison` | `7` | 🔵 毒素攻击力 |
    | `AttackWither` | `8` | 🔵 凋零攻击力 |
    | `AttackPlayer` | `9` | 🔵 对玩家攻击力 |
    | `AttackUndead` | `10` | 🔵 对亡灵攻击力 |
    | `AttackAnimal` | `11` | 🔵 对动物攻击力 |
    | `AttackIce` | `12` | 🔵 冰冻攻击力 |
    | `DamagedPunch` | `13` | 🔵 近战伤害承受 |
    | `DamagedRange` | `14` | 🔵 远程伤害承受 |
    | `DamagedExplode` | `15` | 🔵 爆炸伤害承受 |
    | `DamagedFire` | `16` | 🔵 火焰伤害承受 |
    | `DamagedPoison` | `17` | 🔵 毒素伤害承受 |
    | `DamagedWither` | `18` | 🔵 凋零伤害承受 |
    | `DamagedFalling` | `19` | 🔵 摔落伤害承受 |
    | `ArmorPunch` | `20` | 🔵 近战护甲 |
    | `ArmorRange` | `21` | 🔵 远程护甲 |
    | `ArmorExplode` | `22` | 🔵 爆炸护甲 |
    | `DamageAbsorb` | `23` | 🔵 伤害吸收 |
    | `CriticalHit` | `24` | 🔵 暴击率 |
    | `Knock` | `25` | 🔵 击退强度 |
    | `KnockResist` | `26` | 🔵 击退抗性 |
    | `KnockResistProb` | `27` | 🔵 击退抵抗概率 |
    | `ActorScale` | `28` | 🔵 角色体型缩放 |
    | `DigSpeed` | `29` | 🔵 挖掘速度 |
    | `LuckDig` | `30` | 🔵 挖掘幸运值 |
    | `LuckKillmob` | `31` | 🔵 击杀幸运值 |
    | `ViewBright` | `32` | 🔵 视野亮度 |
    | `OxygenSupply` | `33` | 🔵 氧气供给 |
    | `DamagedZombie` | `34` | 🔵 僵尸伤害承受 |
    | `AttackGun` | `35` | 🔵 枪械攻击力 |
    | `maxAttrib` | `36` | 🔵 属性项数量上限 |

### MoveType（移动方式） {#cmpenv-movetype}

被参数使用：`movetype`

使用该枚举的接口：

- [`Actor:GetActorMovementMode`](services/Actor.md#getactormovementmode) —— 返回值
- [`Actor:ChangActorMoveType`](services/Actor.md#changactormovetype) —— 参数 `moveMode`
- [`Player:ChangPlayerMoveType`](services/Player.md#changplayermovetype) —— 参数 `moveType`
- [`Trigger.Actor:ChangActorMoveType`](trigger/Actor.md#changactormovetype) —— 参数 `moveType`
- [`Trigger.Actor:CompareMovementMode`](trigger/Actor.md#comparemovementmode) —— 参数 `movementMode`

??? note "常量表（4 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Walking` | `0` | 🟢 行走, |
    | `Flying` | `1` | 🟢 飞行, |
    | `Swimming` | `2` | 🟢 游泳, |
    | `Auto` | `128` | 🟢 自动调整 |

### ObsBluePrintStatus（观察蓝图状态） {#cmpenv-obsblueprintstatus}

观察蓝图状态，`Block:GetObsBluePrintStatus` 的返回值：`0` 未加载、`1` 已加载、`2` 已绑定。

被参数使用：`obsblueprintstatus`

??? note "常量表（3 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Unloaded` | `0` | 🔵 未加载 |
    | `Loaded` | `1` | 🔵 已加载 |
    | `Binded` | `2` | 🔵 已绑定 |

### PixelUnits（像素单位） {#cmpenv-pixelunits}

被参数使用：`ptype`

使用该枚举的接口：

- [`CustomUI:SetRelationPosition`](services/CustomUI.md#setrelationposition) —— 参数 `xUnits`
- [`CustomUI:SetRelationPosition`](services/CustomUI.md#setrelationposition) —— 参数 `yUnits`
- [`CustomUI:SetRelationSize`](services/CustomUI.md#setrelationsize) —— 参数 `widthUnits`
- [`CustomUI:SetRelationSize`](services/CustomUI.md#setrelationsize) —— 参数 `heightUnits`
- [`CustomUI:SmoothIncreaseProgress`](services/CustomUI.md#smoothincreaseprogress) —— 参数 `ptype`
- [`DisplayBoard:SmoothChangeAttr`](services/DisplayBoard.md#smoothchangeattr) —— 参数 `ptype`
- [`Trigger.CustomUI:SetRelationPosition`](trigger/CustomUI.md#setrelationposition) —— 参数 `xUnits`
- [`Trigger.CustomUI:SetRelationPosition`](trigger/CustomUI.md#setrelationposition) —— 参数 `yUnits`
- [`Trigger.CustomUI:SetRelationSize`](trigger/CustomUI.md#setrelationsize) —— 参数 `widthUnits`
- [`Trigger.CustomUI:SetRelationSize`](trigger/CustomUI.md#setrelationsize) —— 参数 `heightUnits`
- [`Trigger.CustomUI:SmoothIncreaseProgress`](trigger/CustomUI.md#smoothincreaseprogress) —— 参数 `ptype`

??? note "常量表（2 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Percentage` | `1` | 🟢 百分比 |
    | `Value` | `2` | 🟢 绝对值 |

### RayDetectType（射线检测返回类型） {#cmpenv-raydetecttype}

被参数使用：`raydetecttype`

使用该枚举的接口：

- [`World:GetDirRayDetection`](services/World.md#getdirraydetection) —— 参数 `picktype`
- [`Trigger.World:GetDirRayDetection`](trigger/World.md#getdirraydetection) —— 参数 `itype`
- [`Trigger.World:GetRayDetectionPos`](trigger/World.md#getraydetectionpos) —— 参数 `itype`

??? note "常量表（5 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Block` | `1` | 🟢 方块类型 |
    | `Player` | `2` | 🟢 玩家 |
    | `Actor` | `3` | 🟢 生物 |
    | `ActorType` | `4` | 🟢 生物类型 |
    | `LiquidBlock` | `5` | 🟢 液体方块类型 |

### RoleAttr（生物/玩家） {#cmpenv-roleattr}

生物/角色通用属性 ID（`Actor:GetAttr` / `Actor:SetAttr` / `Actor:IncreasesAttr`）。带 `1` 后缀的 `FlySpeed1`、`ViewDis1`、`AttackDis1`、`PunchArmor1`、`RangeArmor1`、`StarNum1`、`LevelExp1` 是同一属性的旧 ID，引擎内部与不带后缀的写法等价；`Amana` / `AmanaMax` 为法力值与法力上限。

被参数使用：`roleattr`

使用该枚举的接口：

- [`Actor:GetAttr`](services/Actor.md#getattr) —— 参数 `atttype`
- [`Actor:SetAttr`](services/Actor.md#setattr) —— 参数 `atttype`
- [`Actor:IncreasesAttr`](services/Actor.md#increasesattr) —— 参数 `atttype`
- [`Actor:TriggerAttrChangeEvent`](services/Actor.md#triggerattrchangeevent) —— 参数 `atttype`

??? note "常量表（31 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `MaxHp` | `1` | 🟢 最大生命值 |
    | `CurHp` | `2` | 🟢 当前生命值 |
    | `HpRecover` | `3` | 🟢 生命恢复 |
    | `MaxHunger` | `5` | 🟢 饥饿度 |
    | `CurHunger` | `6` | 🟢 饥饿度 |
    | `MaxOxygen` | `7` | 🔵 最大氧气值 |
    | `CurOxygen` | `8` | 🟢 当前氧气值 |
    | `WalkSpeed` | `10` | 🟢 移动速度 |
    | `RunSpeed` | `11` | 🟢 奔跑速度 |
    | `SwinSpeed` | `13` | 🟢 游泳速度 |
    | `JumpPower` | `14` | 🟢 跳跃力 |
    | `Gravity` | `15` | 🟢 重力值 |
    | `PunchArmor` | `19` | 🟢 近战防御 |
    | `RangeArmor` | `20` | 🟢 远程防御 |
    | `StarNum` | `23` | 🟢 星星数量 |
    | `LevelExp` | `26` | 🟢 星星经验 |
    | `CurStrength` | `28` | 🟢 当前体力值 |
    | `MaxStrength` | `29` | 🟢 当前最大体力值 |
    | `FlySpeed` | `36` | 🟢 飞行速度 |
    | `AttackDis` | `37` | 🟢 攻击距离 |
    | `ViewDis` | `38` | 🟢 视野距离 |
    | `FlySpeed1` | `39` | 🔵 飞行速度（旧 ID） |
    | `AttackDis1` | `40` | 🔵 攻击距离（旧 ID） |
    | `ViewDis1` | `41` | 🔵 视野距离（旧 ID） |
    | `Atk` | `42` | 🟢 攻击力 |
    | `PunchArmor1` | `43` | 🔵 近战防御（旧 ID） |
    | `RangeArmor1` | `44` | 🔵 远程防御（旧 ID） |
    | `StarNum1` | `45` | 🔵 星星数量（旧 ID） |
    | `LevelExp1` | `46` | 🔵 星星经验（旧 ID） |
    | `Amana` | `47` | 🔵 法力值 |
    | `AmanaMax` | `48` | 🔵 法力上限 |

### SkyboxAttr（天空盒参数） {#cmpenv-skyboxattr}

被参数使用：`skyboxattr`

使用该枚举的接口：

- [`World:SetSkyBoxAttr`](services/World.md#setskyboxattr) —— 参数 `itype`
- [`World:SetSkyBoxAttrWithNoTime`](services/World.md#setskyboxattrwithnotime) —— 参数 `itype`

??? note "常量表（14 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `SunScale` | `1` | 🟢 太阳大小 |
    | `MoonScale` | `2` | 🟢 月亮大小 |
    | `StarDensity` | `3` | 🟢 星星密度 |
    | `CloudSpeed` | `4` | 🟢 云的运动速度 |
    | `CloudDensity` | `5` | 🟢 云的密度 |
    | `CloudHigh` | `6` | 🟢 云的高度 |
    | `FogreMinDis` | `7` | 🟢 雾的最近距离 |
    | `FogreMaxDis` | `8` | 🟢 雾的最远距离 |
    | `Template` | `9` | 🟢 模板 |
    | `WaterTransparency` | `10` | 🟢 水透明度 |
    | `WaterMirrorness` | `11` | 🟢 水镜面度 |
    | `WindStrength` | `12` | 🟢 风速 |
    | `DirectionalLightIntensity` | `13` | 🟢 太阳光强度 |
    | `AmbientLightIntensity` | `14` | 🟢 环境光强度 |

### SortType（排序方式） {#cmpenv-sorttype}

被参数使用：`sorttype`

使用该枚举的接口：

- [`Data.Array:Sort`](services/Array.md#sort) —— 参数 `isUp`

??? note "常量表（2 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Up` | `0` | 🟢 升序, |
    | `Down` | `1` | 🟢 降序, |

### TeamAttr（队伍属性枚举） {#cmpenv-teamattr}

被参数使用：`teamattr`

??? note "常量表（2 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `PlayerNum` | `1` | 🟢 玩家数量 |
    | `Score` | `2` | 🟢 分数 |

### TeamResults（游戏战斗结果） {#cmpenv-teamresults}

被参数使用：`teamresults`

使用该枚举的接口：

- [`Player:GetGameResults`](services/Player.md#getgameresults) —— 返回值
- [`Player:SetGameResults`](services/Player.md#setgameresults) —— 参数 `result`
- [`Team:GetTeamResults`](services/Team.md#getteamresults) —— 返回值
- [`Team:SetTeamResults`](services/Team.md#setteamresults) —— 参数 `result`

??? note "常量表（4 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `None` | `0` | 🟢 胜负未定 |
    | `Win` | `1` | 🟢 胜利 |
    | `Lose` | `2` | 🟢 失败 |
    | `Dogfall` | `3` | 🟢 平局 |

### TouchState（触摸状态） {#cmpenv-touchstate}

自定义 UI 触摸事件状态：`Begin` 按下、`End` 抬起、`Cancel` 中断取消。

被参数使用：`touchstate`

??? note "常量表（3 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Begin` | `1` | 🔵 触摸开始 |
    | `End` | `2` | 🔵 触摸结束 |
    | `Cancel` | `3` | 🔵 触摸取消 |

### UIScollDir（UI滑动方向） {#cmpenv-uiscolldir}

被参数使用：`uiscrolldir`

??? note "常量表（3 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Horizontal` | `0` | 🟢 水平滑动 |
    | `Vertical` | `1` | 🟢 垂直滑动 |
    | `Both` | `2` | 🟢 自由滑动 |

### VarType（变量类型） {#cmpenv-vartype}

被参数使用：`vartype`、`vtype`

使用该枚举的接口：

- [`Data.Array:CreateTmpArray`](services/Array.md#createtmparray) —— 参数 `varType`
- [`Data.Array:DealArrayData`](services/Array.md#dealarraydata) —— 参数 `itemType`
- [`Data.Array:DealTagToArrayData`](services/Array.md#dealtagtoarraydata) —— 参数 `varType`
- [`Data.Map:CreateTmpMap`](services/Map.md#createtmpmap) —— 参数 `varType`
- [`Trigger.KvMap:GetDataListBykey`](trigger/KvMap.md#getdatalistbykey) —— 参数 `itype`

??? note "常量表（51 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Pos` | `1` | 🟢 位置 |
    | `Areains` | `2` | 🟢 区域 |
    | `Number` | `3` | 🟢 数值 |
    | `String` | `4` | 🟢 字符串 |
    | `Boolean` | `5` | 🟢 布尔值 |
    | `Player` | `6` | 🟢 玩家 |
    | `PlayerGroup` | `7` | 🟢 玩家组 |
    | `BlockType` | `8` | 🟢 方块类型 |
    | `ItemType` | `9` | 🟢 道具类型 |
    | `Creature` | `10` | 🟢 生物 |
    | `CreatureType` | `11` | 🟢 生物类型 |
    | `CreatureGroup` | `12` | 🟢 生物组 |
    | `Timer` | `13` | 🟢 定时器 |
    | `EffectType` | `14` | 🟢 特效类型 |
    | `PosGroup` | `15` | 🟢 位置组 |
    | `AreaGroup` | `16` | 🟢 区域组 |
    | `NumberGroup` | `17` | 🟢 数值组 |
    | `StringGroup` | `18` | 🟢 字符串组 |
    | `BooleanGroup` | `19` | 🟢 布尔值组 |
    | `BlockTypeGroup` | `20` | 🟢 方块类型组 |
    | `ItemTypeGroup` | `21` | 🟢 道具类型组 |
    | `CreatureTypeGroup` | `22` | 🟢 生物类型组 |
    | `TimerGroup` | `23` | 🟢 计时器组 |
    | `EffectTypeGroup` | `24` | 🟢 特效类型组 |
    | `SortedData` | `25` | 🟢 有序列表 |
    | `ListData` | `26` | 🟢 无需列表 |
    | `Map` | `27` | 🟢 kv map表 |
    | `Table` | `28` | 🟢 二维表 |
    | `Blueprint` | `29` | 🟢 蓝图 |
    | `Object` | `30` | 🟢 对象 |
    | `ObjectGroup` | `32` | 🟢 对象组 |
    | `Projectile` | `33` | 🟢 投射物 |
    | `ProjectileGroup` | `34` | 🟢 投射物组 |
    | `DropItem` | `35` | 🟢 掉落物 |
    | `DropItemGroup` | `36` | 🟢 掉落物组 |
    | `Element` | `37` | 🟢 元件 |
    | `ElementGroup` | `38` | 🟢 元件组 |
    | `Texture` | `39` | 🟢 纹理 |
    | `TextureGroup` | `40` | 🟢 纹理组 |
    | `Role` | `41` | 🟢 角色 |
    | `RoleGroup` | `42` | 🟢 角色组 |
    | `BuffType` | `43` | 🟢 buff类型 |
    | `BuffTypeGroup` | `44` | 🟢 buff类型组 |
    | `Sound` | `45` | 🟢 声音 |
    | `SoundGroup` | `46` | 🟢 声音组 |
    | `Model` | `47` | 🟢 模型 |
    | `ModelGroup` | `48` | 🟢 模型组 |
    | `Entity` | `49` | 🟢 实体 |
    | `EntityGroup` | `50` | 🟢 实体组 |
    | `EntityType` | `51` | 🟢 实体类型 |
    | `EntityTypeGroup` | `52` | 🟢 实体类型组 |

### VerticalOffset（垂直偏移） {#cmpenv-verticaloffset}

被参数使用：`veroffset`

使用该枚举的接口：

- [`CustomUI:SetRelationPosition`](services/CustomUI.md#setrelationposition) —— 参数 `h`
- [`Trigger.CustomUI:SetRelationPosition`](trigger/CustomUI.md#setrelationposition) —— 参数 `h`

??? note "常量表（3 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Top` | `1` | 🟢 居上 |
    | `Centered` | `2` | 🟢 居中 |
    | `Bottom` | `3` | 🟢 居下 |

### ViewPortType（视口方向） {#cmpenv-viewporttype}

被参数使用：`viewporttype`

使用该枚举的接口：

- [`Player:GetViewMode`](services/Player.md#getviewmode) —— 返回值
- [`Player:ChangeViewMode`](services/Player.md#changeviewmode) —— 参数 `viewmode`
- [`Player:ChangeViewModeForMod`](services/Player.md#changeviewmodeformod) —— 参数 `viewmode`
- [`Player:ChangeViewModeSurvive`](services/Player.md#changeviewmodesurvive) —— 参数 `viewmode`
- [`Trigger.Player:ChangeViewMode`](trigger/Player.md#changeviewmode) —— 参数 `viewmode`

??? note "常量表（6 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Main` | `0` | 🟢 主视角 |
    | `Back` | `1` | 🟢 背视角 |
    | `Front` | `2` | 🟢 正视角 |
    | `Back2` | `3` | 🟢 背视角2 |
    | `Top` | `4` | 🟢 俯视角 |
    | `Custom` | `5` | 🟢 自定义视角 |

### WeatherGroup（地形组枚举值） {#cmpenv-weathergroup}

被参数使用：`weathergroup`

使用该枚举的接口：

- [`World:GetBiomeGroup`](services/World.md#getbiomegroup) —— 返回值
- [`World:GetGroupWeather`](services/World.md#getgroupweather) —— 参数 `groupid`
- [`World:SetGroupWeather`](services/World.md#setgroupweather) —— 参数 `groupid`
- [`Trigger.World:GetBiomeGroup`](trigger/World.md#getbiomegroup) —— 返回值
- [`Trigger.World:CompareBiomeGroup`](trigger/World.md#comparebiomegroup) —— 参数 `v1`
- [`Trigger.World:CompareBiomeGroup`](trigger/World.md#comparebiomegroup) —— 参数 `v2`

??? note "常量表（10 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Global` | `0` | 🟢 全局对象 |
    | `Common` | `1` | 🟢 常见组 |
    | `Ocean` | `2` | 🟢 海洋组 |
    | `Desert` | `3` | 🟢 沙漠组 |
    | `Frigidzone` | `4` | 🟢 普通寒带组 |
    | `Coldzone` | `5` | 🟢 高峰寒带组 |
    | `Volcano` | `6` | 🟢 火山组 |
    | `Nunja` | `7` | 🟢 湿地组 |
    | `Plain` | `8` | 🟢 平坦组 |
    | `AirIsland` | `9` | 🟢 空岛组 |

### WorkStage（工作台界面） {#cmpenv-workstage}

工作台界面 ID：`Craft` = 800（合成台）、`Repair` = 824（修理台）、`Enchant` = 833（附魔台），作为 `Player:ForceOpenBoxUI(objid, itemid)` 的 `itemid` 直接打开对应界面。

被参数使用：`workstage`

使用该枚举的接口：

- [`Player:ForceOpenBoxUI`](services/Player.md#forceopenboxui) —— 参数 `itemid`

??? note "常量表（3 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Craft` | `800` | 🔵 合成台 |
    | `Repair` | `824` | 🔵 修理台 |
    | `Enchant` | `833` | 🔵 附魔台 |

### WorkeStage（强制打开工作台枚举） {#cmpenv-workestage}

被参数使用：`workestage`

??? note "常量表（3 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Craft` | `800` | 🟢 工具箱 |
    | `Repair` | `824` | 🟢 修理台 |
    | `Enchant` | `833` | 🟢 附魔台 |

### Ability（动作总开关） {#cmpenv-ability}

使用该枚举的接口：

- [`Actor:GetActorPermissions`](services/Actor.md#getactorpermissions) —— 参数 `ability`
- [`Actor:SetActorPermissions`](services/Actor.md#setactorpermissions) —— 参数 `ability`
- [`Actor:GetCmpBaseState`](services/Actor.md#getcmpbasestate) —— 参数 `actionattr`
- [`Actor:SetCmpBaseState`](services/Actor.md#setcmpbasestate) —— 参数 `actionattr`
- [`Trigger.Actor:SetCmpBaseState`](trigger/Actor.md#setcmpbasestate) —— 参数 `attr`

??? note "常量表（24 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Walking` | `0` | 🟢 行走 |
    | `Flying` | `1` | 🟢 飞行 |
    | `Swimming` | `2` | 🟢 游泳 |
    | `Sneaking` | `3` | 🟢 潜行 |
    | `Sprinting` | `4` | 🟢 疾跑 |
    | `Jumping` | `6` | 🟢 跳跃 |
    | `Interaction` | `14` | 🟢 交互方块 |
    | `Place` | `15` | 🟢 摆放方块 |
    | `Break` | `16` | 🟢 破坏方块 |
    | `Use` | `20` | 🟢 使用道具 |
    | `Pick` | `21` | 🟢 拾取道具 |
    | `Drop` | `22` | 🟢 丢弃道具 |
    | `Attack` | `26` | 🟢 普通攻击 |
    | `CanBePickup` | `32` | 🟢 可被举起 |
    | `CanUseItemWhenBePickup` | `33` | 🟢 被举起时可否使用道具 |
    | `Movement` | `1000` | 🟢 移动能力总开关 |
    | `Cube` | `1001` | 🟢 方块能力总开关 |
    | `Item` | `1002` | 🟢 道具能力总开关 |
    | `EnableBeattacked` | `100001` | 🟢 可受伤 |
    | `EnableBekilled` | `100002` | 🟢 可被杀死 |
    | `EnableDeathdropitem` | `100003` | 🟢 杀死有掉落物 |
    | `EnableSwitchShortcut` | `200001` | 🟢 可切换快捷栏 |
    | `EnableRotatingCamera` | `200002` | 🟢 可旋转摄像机 |
    | `EnableInputRotate` | `200003` | 🟢 玩家输入旋转(玩家生效) |

### AbsoluteCampType（绝对阵营） {#cmpenv-absolutecamptype}

使用该枚举的接口：

- [`Actor:GetTeam`](services/Actor.md#getteam) —— 返回值
- [`Actor:SetTeam`](services/Actor.md#setteam) —— 参数 `teamid`
- [`Player:GetTeam`](services/Player.md#getteam) —— 返回值
- [`Player:SetTeam`](services/Player.md#setteam) —— 参数 `teamid`
- [`Trigger.Actor:SetTeam`](trigger/Actor.md#setteam) —— 参数 `teamid`

??? note "常量表（12 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Noteam` | `0` | 🟢 无队伍 |
    | `Team1` | `1` | 🟢 队伍1 |
    | `Team2` | `2` | 🟢 队伍2 |
    | `Team3` | `3` | 🟢 队伍3 |
    | `Team4` | `4` | 🟢 队伍4 |
    | `Team5` | `5` | 🟢 队伍5 |
    | `Team6` | `6` | 🟢 队伍6 |
    | `TeamNpc1` | `101` | 🟢 绝对阵营-npc队伍1 |
    | `TeamNpc2` | `102` | 🟢 绝对阵营-npc队伍2 |
    | `TeamNpc3` | `103` | 🟢 绝对阵营-npc队伍3 |
    | `Enemy` | `201` | 🟢 中立敌对 |
    | `Passive` | `202` | 🟢 中立被动 |

### ActorBodyEffect（身体特效类型） {#cmpenv-actorbodyeffect}

身体特效类型，作为 `itype` 传给 `Actor:PlayBodyEffect` / `Actor:StopBodyEffect`。注意当前版本这两个接口开头的类型判断恒为真，会直接返回 `false`；挂特效请用 `Actor:PlayBodyEffectById`（粒子 ID）或 `Actor:PlayBodyEffectByFile`（资源名）。

使用该枚举的接口：

- [`Actor:PlayBodyEffect`](services/Actor.md#playbodyeffect) —— 参数 `itype`
- [`Actor:StopBodyEffect`](services/Actor.md#stopbodyeffect) —— 参数 `itype`

??? note "常量表（40 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Hurt` | `0` | 🔵 受伤 |
    | `Fire` | `1` | 🔵 燃烧 |
    | `Portal` | `2` | 🔵 传送门 |
    | `Accumfire` | `3` | 🔵 蓄能开火 |
    | `Dragonfire` | `4` | 🔵 龙焰 |
    | `Dragonsummon` | `5` | 🔵 召唤龙 |
    | `TameSucceed` | `6` | 🔵 驯服成功 |
    | `TameFailed` | `7` | 🔵 驯服失败 |
    | `TameFood` | `8` | 🔵 可喂食驯服 |
    | `TameNofood` | `9` | 🔵 缺食不可驯服 |
    | `AiNeedreeds` | `10` | 🔵 生物求食 |
    | `Fear` | `11` | 🔵 恐惧 |
    | `RoleCollect` | `12` | 🔵 角色采集 |
    | `RoleJump` | `13` | 🔵 角色跳跃 |
    | `DeadProtect` | `14` | 🔵 死亡保护 |
    | `DragonDie0` | `15` | 🔵 龙死亡（阶段1） |
    | `DragonDie1` | `16` | 🔵 龙死亡（阶段2） |
    | `DragonDie2` | `17` | 🔵 龙死亡（阶段3） |
    | `HorseFly` | `18` | 🔵 坐骑飞行 |
    | `Disappear` | `19` | 🔵 消失 |
    | `HorseBenteng` | `20` | 🔵 坐骑奔腾 |
    | `Dance` | `21` | 🔵 跳舞 |
    | `Jetpack2` | `22` | 🔵 喷气背包 |
    | `Interaction` | `23` | 🔵 交互 |
    | `Headshot` | `24` | 🔵 爆头 |
    | `Normalshot` | `25` | 🔵 普通射击 |
    | `Milking` | `26` | 🔵 挤奶 |
    | `AiAngry` | `27` | 🔵 生物愤怒 |
    | `AiSleep` | `28` | 🔵 生物睡眠 |
    | `Transport` | `29` | 🔵 搬运 |
    | `Forbidden` | `30` | 🔵 封印 |
    | `Conceal` | `31` | 🔵 隐身 |
    | `WeaponFire` | `32` | 🔵 武器开火 |
    | `Dizzy` | `33` | 🔵 眩晕 |
    | `MakeTrouble` | `34` | 🔵 捣乱 |
    | `TrainMove` | `35` | 🔵 列车移动 |
    | `AiHungry` | `36` | 🔵 生物饥饿 |
    | `BallCharge` | `37` | 🔵 蓄力能量球 |
    | `BallShoot` | `38` | 🔵 发射能量球 |
    | `EnchFall` | `39` | 🔵 附魔坠落 |

### AreaSimilarity（区域相似度比较） {#cmpenv-areasimilarity}

区域相似度比较方式：`Ignblock` = 0 忽略方块差异、`Cmpblock` = 1 逐方块比较，用作区域相似度类接口（如 `MiniCode:getSimilarityUgcVC`）的枚举参数。

??? note "常量表（2 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Ignblock` | `0` | 🔵 忽略方块 |
    | `Cmpblock` | `1` | 🔵 比较方块 |

### BackpackBeginIndex（背包起始索引） {#cmpenv-backpackbeginindex}

??? note "常量表（4 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Inventory` | `0` | 🟢 存储栏 |
    | `Shortcut` | `1000` | 🟢 快捷栏 |
    | `Equip` | `8000` | 🟢 装备栏 |
    | `ExtBackpack` | `58000` | 🟢 扩展背包 |

### BeaconClampType（自定义UI信标限制类型） {#cmpenv-beaconclamptype}

??? note "常量表（3 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `None` | `0` | 🟢 无限制 |
    | `Circle` | `1` | 🟢 圆形限制 |
    | `Rectangle` | `2` | 🟢 矩形限制 |

### BeaconMapType（自定义UI信标映射类型） {#cmpenv-beaconmaptype}

使用该枚举的接口：

- [`Trigger.CustomUI:SetBeaconBand`](trigger/CustomUI.md#setbeaconband) —— 参数 `itype`

??? note "常量表（2 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Position` | `0` | 🟢 位置 |
    | `Object` | `1` | 🟢 对象 |

### BlockId（方块ID） {#cmpenv-blockid}

方块 ID 常量。目前只定义了 `Air = 0`（空气），用于判断坐标是否为空气（如 `Block:GetBlockID` 的返回值）。

??? note "常量表（1 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Air` | `0` | 🔵 空气 |

### BtreeRangeType（行为树搜索范围） {#cmpenv-btreerangetype}

生物行为树的目标搜索范围：`Around` 周围、`Front` 前方、`Behind` 后方，与编辑器里 `Aggro.SearchRangeType` 的 1/2/3 取值一致。

??? note "常量表（3 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Around` | `1` | 🔵 周围 |
    | `Front` | `2` | 🔵 前方 |
    | `Behind` | `3` | 🔵 后方 |

### CameraEditState（自定义视角编辑状态） {#cmpenv-cameraeditstate}

??? note "常量表（3 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Null` | `0` | 🟢 空 |
    | `Edit` | `1` | 🟢 编辑 |
    | `Test` | `2` | 🟢 测试 |

### CreatureMotion（生物行为枚举） {#cmpenv-creaturemotion}

??? note "常量表（11 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Idle` | `1` | 🟢 空闲 |
    | `Standby` | `2` | 🟢 待机 |
    | `Stroll` | `3` | 🟢 闲逛 |
    | `AtkMelee` | `4` | 🟢 近战攻击 |
    | `AtkRemote` | `5` | 🟢 远程攻击 |
    | `Follow` | `6` | 🟢 跟随 |
    | `Swim` | `7` | 🟢 游泳 |
    | `RunAway` | `8` | 🟢 逃跑 |
    | `SelfBomb` | `9` | 🟢 自爆 |
    | `Beattracted` | `10` | 🟢 被吸引 |
    | `Copulation` | `11` | 🟢 交配 |

### CustomModType（插件类型） {#cmpenv-custommodtype}

??? note "常量表（10 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Block` | `0` | 🟢 方块插件 预制 |
    | `Monster` | `1` | 🟢 生物插件 |
    | `Item` | `2` | 🟢 道具插件 |
    | `Recipe` | `3` | 🟢 配方插件 |
    | `Furnace` | `4` | 🟢 熔炼插件 |
    | `Status` | `5` | 🟢 状态插件 |
    | `Biome` | `6` | 🟢 地形插件 |
    | `Actor` | `7` | 🟢 实体 |
    | `UI` | `8` | 🟢 UI |
    | `Rule` | `9` | 🟢 世界规则 |

### DisplayBoardAutoSize（显示板文本自动大小） {#cmpenv-displayboardautosize}

文本显示板的自动缩放方式，作为 `DisplayBoard:GenTxtBoardCfg` 的 `autoSize`：`ScaleText` 按文字长度自动缩放、`None` 保持固定字号。

使用该枚举的接口：

- [`DisplayBoard:GenTxtBoardCfg`](services/DisplayBoard.md#gentxtboardcfg) —— 参数 `autoSize`

??? note "常量表（2 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `ScaleText` | `0` | 🔵 按文字自动缩放 |
    | `None` | `1` | 🔵 不自动缩放 |

### DisplayBoardColorAttr（显示板颜色属性） {#cmpenv-displayboardcolorattr}

显示板颜色类属性，作为 `DisplayBoard:SetColor` / `GetColor` 的 `property`。`Text` 只对文本显示板生效，`Progress` / `ProgressBackground` 只对进度条显示板生效，`Background` / `All` 是显示板整体底板。颜色可传 `0xRRGGBB` 数字、`"0xRRGGBB"` 字符串或颜色名，源码内部统一转成数字。

使用该枚举的接口：

- [`DisplayBoard:GetColor`](services/DisplayBoard.md#getcolor) —— 参数 `property`
- [`DisplayBoard:SetColor`](services/DisplayBoard.md#setcolor) —— 参数 `property`

??? note "常量表（5 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Background` | `1` | 🔵 底板颜色 |
    | `All` | `2` | 🔵 整体颜色 |
    | `Text` | `3` | 🔵 文本颜色 |
    | `Progress` | `5` | 🔵 进度条颜色 |
    | `ProgressBackground` | `6` | 🔵 进度条背景颜色 |

### DisplayBoardContentType（显示板内容类型） {#cmpenv-displayboardcontenttype}

显示板的内容类型，与 `DisplayBoard:Gen*BoardCfg` 一一对应，也用来解释 `DisplayBoard:GetType` 的返回值：`Image` 图片（`GenImgBoardCfg` → `Image3DUI`）、`Text` 文本（`GenTxtBoardCfg` → `Text3DUI`）、`Progress` 进度条（`GenProgressBoardCfg` → `Progress3DUI`）、`Interface` 自定义界面（`GenCustomUIBoardCfg` → `UI3DUI`）。**不能改**：`ReplaceByCfg` 不接受改变内容类型的配置。

使用该枚举的接口：

- [`DisplayBoard:GetType`](services/DisplayBoard.md#gettype) —— 返回值

??? note "常量表（4 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Image` | `0` | 🔵 图片 |
    | `Text` | `1` | 🔵 文本 |
    | `Progress` | `2` | 🔵 进度条 |
    | `Interface` | `3` | 🔵 自定义界面 |

### DisplayBoardImgAttr（显示板图片属性） {#cmpenv-displayboardimgattr}

显示板图片类属性，作为 `DisplayBoard:SetImage` / `GetImage` 的 `property`。图片类显示板用 `Image`，进度条显示板的进度图与背景图分别用 `ProgressImg` / `ProgressBackground`。

使用该枚举的接口：

- [`DisplayBoard:GetImage`](services/DisplayBoard.md#getimage) —— 参数 `property`
- [`DisplayBoard:SetImage`](services/DisplayBoard.md#setimage) —— 参数 `property`

??? note "常量表（3 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `ProgressBackground` | `1` | 🔵 进度条背景图 |
    | `ProgressImg` | `2` | 🔵 进度条图片 |
    | `Image` | `3` | 🔵 图片 |

### DisplayBoardNumAttr（显示板数值属性） {#cmpenv-displayboardnumattr}

显示板数值类属性，作为 `DisplayBoard:SetNumberAttr` / `GetNumberAttr` / `SmoothChangeAttr` 的 `property`。进度条相关（`ProgressCurVal` / `ProgressMinVal` / `ProgressMaxVal` / `ProgressCurAnaMaxVal`）与 `FontSize` 走内部自定义 UI 元件，其余（宽高、透明度、发光、可见距离、响应距离）直接改 `UIBillboard` 组件。`VisibleLen` 会被夹紧到 `1~64`。

使用该枚举的接口：

- [`DisplayBoard:GetNumberAttr`](services/DisplayBoard.md#getnumberattr) —— 参数 `property`
- [`DisplayBoard:SetNumberAttr`](services/DisplayBoard.md#setnumberattr) —— 参数 `property`
- [`DisplayBoard:SmoothChangeAttr`](services/DisplayBoard.md#smoothchangeattr) —— 参数 `property`

??? note "常量表（12 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `ProgressCurVal` | `2` | 🔵 进度条当前值 |
    | `ProgressMinVal` | `3` | 🔵 进度条最小值 |
    | `ProgressMaxVal` | `4` | 🔵 进度条最大值 |
    | `ProgressCurAnaMaxVal` | `5` | 🔵 进度条「当前值/最大值」文本 |
    | `Width` | `6` | 🔵 宽度 |
    | `Height` | `7` | 🔵 高度 |
    | `FontSize` | `8` | 🔵 字号 |
    | `BackgroundAlpha` | `11` | 🔵 底板不透明度 |
    | `AllAlpha` | `12` | 🔵 整体不透明度 |
    | `Light` | `13` | 🔵 发光强度 |
    | `VisibleLen` | `14` | 🔵 可见距离 |
    | `ResponseDistance` | `15` | 🔵 响应距离 |

### ErrorCode（错误码） {#cmpenv-errorcode}

??? note "常量表（8 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `OK` | `0` | 🟢 成功 |
    | `KV_UPDATE_GET` | `1` | 🟢 表安全更新拉取的返回码 |
    | `KV_UPDATE_SET` | `2` | 🟢 表安全更新设置的返回码 |
    | `KV_OP_NO_VAL` | `4` | 🟢 获取key不存在 |
    | `KV_OP_INVALID_VAL` | `5` | 🟢 获取key类型不匹配 |
    | `KV_OP_CD_LMT` | `100` | 🟢 表设置CD超限 |
    | `KV_OP_QPM_LMT` | `101` | 🟢 表设置QPS/QPM超限 |
    | `FAILED` | `1001` | 🟢 失败 |

### EventDate（时间值枚举） {#cmpenv-eventdate}

使用该枚举的接口：

- [`World:GetDateFromTime`](services/World.md#getdatefromtime) —— 参数 `enum`
- [`World:GetLocalDate`](services/World.md#getlocaldate) —— 参数 `enum`
- [`World:GetServerDate`](services/World.md#getserverdate) —— 参数 `enum`
- [`World:AddGameTimes`](services/World.md#addgametimes) —— 参数 `timeenum`

??? note "常量表（8 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Year` | `0` | 🟢 年 |
    | `Month` | `1` | 🟢 月 |
    | `Day` | `2` | 🟢 日 |
    | `Hour` | `3` | 🟢 时 |
    | `Minute` | `4` | 🟢 分 |
    | `Second` | `5` | 🟢 秒 |
    | `Timestamp` | `6` | 🟢 时间戳 |
    | `Dayofweek` | `7` | 🟢 星期几 |

### ExplodeDmgType（爆炸伤害类型） {#cmpenv-explodedmgtype}

爆炸伤害类型，作为 `World:CreateExplosion` 的 `damageType` 参数（默认 `Physical`）：`0` 物理、`1` 火焰、`2` 毒素、`3` 混乱、`4` 电击、`5` 冰冻、`6` 虚空。

使用该枚举的接口：

- [`World:CreateExplosion`](services/World.md#createexplosion) —— 参数 `damageType`

??? note "常量表（7 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Physical` | `0` | 🔵 物理 |
    | `Fire` | `1` | 🔵 火焰 |
    | `Poison` | `2` | 🔵 毒素 |
    | `Chaos` | `3` | 🔵 混乱 |
    | `Electric` | `4` | 🔵 电击 |
    | `Ice` | `5` | 🔵 冰冻 |
    | `Void` | `6` | 🔵 虚空 |

### FaceType（朝向类型） {#cmpenv-facetype}

使用该枚举的接口：

- [`Actor:GetActorDir`](services/Actor.md#getactordir) —— 参数 `itype`
- [`Actor:SetActorDir`](services/Actor.md#setactordir) —— 参数 `itype`
- [`Trigger.Actor:SetActorDir`](trigger/Actor.md#setactordir) —— 参数 `itype`

??? note "常量表（2 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Yaw` | `1` | 🟢 面朝方向 |
    | `Pitch` | `2` | 🟢 面仰角 |

### FurnaceType（熔炉类型） {#cmpenv-furnacetype}

熔炉方块 ID：`Iron` = 798、`Copper` = 799、`Stone` = 802，可直接作为 `WorldContainer:AddFurnace(x, y, z, blockid)` 的 `blockid`。

??? note "常量表（3 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Iron` | `798` | 🔵 铁熔炉 |
    | `Copper` | `799` | 🔵 铜熔炉 |
    | `Stone` | `802` | 🔵 石熔炉 |

### GameSetting（游戏设置类型） {#cmpenv-gamesetting}

使用该枚举的接口：

- [`Player:GetSettingAbility`](services/Player.md#getsettingability) —— 参数 `itype`
- [`Player:SetSettingAbility`](services/Player.md#setsettingability) —— 参数 `itype`
- [`Player:SetSettingEnable`](services/Player.md#setsettingenable) —— 参数 `itype`

??? note "常量表（4 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `ScopeMode` | `1` | 🟢 准星模式 |
    | `CameraShake` | `2` | 🟢 镜头晃动 |
    | `AutoJump` | `3` | 🟢 自动跳跃 |
    | `FixedMap` | `4` | 🟢 固定小地图 |

### GamemakerRule（玩法规则） {#cmpenv-gamemakerrule}

玩法规则 ID。每个常量对应一条玩法规则：`GameRules` 服务里多数规则都有专用读写接口（如 `SetCountDown`、`GetLifeNum`、`SetAllowMidwayJoin`），也可用 `GameRules:GetGameRuleValue(ruleId)` / `GameRules:SetGameRuleValue(ruleId, val)` 通用读写。取值既有开关型（`BlockDestroy`、`Timelocked`），也有数值型（`MaxPlayers`、`EndTime`），传入前先确认该规则期望的单位；同义枚举是全大写的 `worldenum.GAMEMAKER_RULE`。

??? note "常量表（46 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Curtime` | `1` | 🔵 当前时间 |
    | `Timelocked` | `2` | 🔵 时间锁定 |
    | `Weather` | `3` | 🟡 天气 |
    | `MaxPlayers` | `4` | 🔵 人数上限 |
    | `BlockDestroy` | `5` | 🔵 方块破坏 |
    | `BlockPlace` | `6` | 🔵 方块放置 |
    | `BlockUse` | `7` | 🔵 方块使用 |
    | `GravityFactor` | `8` | — |
    | `Camera` | `9` | 🟡 摄像机 |
    | `StartMode` | `10` | 🟡 开始模式 |
    | `StartPlayers` | `11` | 🟡 开始玩家 |
    | `TeamNum` | `12` | 🟡 队伍数量 |
    | `AttackPlayer` | `13` | 🟡 攻击力玩家 |
    | `EndTime` | `14` | 🟡 终点时间 |
    | `EndScore` | `15` | 🟡 终点分数 |
    | `ScoreKillPlayer` | `16` | 🟡 分数击杀玩家 |
    | `ScoreKillMob` | `17` | 🟡 分数击杀怪物 |
    | `ScoreCollectStar` | `18` | — |
    | `ReviveMode` | `19` | — |
    | `ReviveInvulnerable` | `20` | — |
    | `DisplayName` | `21` | 🟡 显示名称 |
    | `EndtimeWinlose` | `22` | — |
    | `SaveMode` | `23` | 🟡 保存模式 |
    | `KillNotify` | `24` | 🟡 击杀通知 |
    | `BgMusicMode` | `25` | — |
    | `MobGen` | `26` | 🟡 怪物生成 |
    | `SpawnPtMode` | `27` | — |
    | `MiniMapTeams` | `28` | — |
    | `PlayerDieDrops` | `29` | — |
    | `DisplayScore` | `30` | 🟡 显示分数 |
    | `LifeNum` | `31` | 🟡 生命数量 |
    | `ShowSight` | `32` | — |
    | `ScoreColorChange` | `33` | 🟡 分数颜色修改 |
    | `GpoisonSwitch` | `35` | — |
    | `GpoisonSafed0` | `36` | — |
    | `GpoisonSafet0` | `37` | — |
    | `AllowMidwayJoin` | `38` | 🟡 允许中途加入 |
    | `LifenumTeamShare` | `39` | 🟡 生命数量队伍分享 |
    | `SetViewMode` | `40` | 🟡 设置视角模式 |
    | `SetViewType` | `41` | 🟡 设置视角类型 |
    | `Countdown` | `42` | 🟡 数量下方 |
    | `ScoreResetRound` | `43` | — |
    | `ResetScore` | `44` | 🟡 重置分数 |
    | `HurtInterval` | `45` | 🔵 伤害间隔 |
    | `Behurt` | `46` | 🟡 被造成(伤害) |
    | `RoleShadow` | `52` | — |

### GunAction（枪械触发事件类型） {#cmpenv-gunaction}

??? note "常量表（11 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Equip` | `1` | 🟢 举枪 |
    | `Idle` | `2` | 🟢 腰射待机 |
    | `Fire` | `3` | 🟢 腰射开火 |
    | `Load` | `4` | 🟢 腰射手动上膛 |
    | `Run` | `5` | 🟢 持枪冲刺 |
    | `Aim` | `6` | 🟢 瞄准待机 |
    | `AimFire` | `7` | 🟢 瞄准开火 |
    | `AimLoad` | `8` | 🟢 瞄准手动上膛 |
    | `Reload` | `9` | 🟢 腰射换弹 |
    | `ReloadEmpty` | `10` | 🟢 腰射空仓换弹 |
    | `Inspect` | `11` | 🟢 检视 |

### GunActionBan（枪械禁用状态类型） {#cmpenv-gunactionban}

使用该枚举的接口：

- [`Player:SetGunActionState`](services/Player.md#setgunactionstate) —— 参数 `action`
- [`Trigger.Player:SetGunActionState`](trigger/Player.md#setgunactionstate) —— 参数 `attr`

??? note "常量表（10 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Equip` | `1` | 🟢 举枪 |
    | `Fire` | `2` | 🟢 腰射开火 |
    | `Load` | `3` | 🟢 腰射手动上膛 |
    | `Run` | `4` | 🟢 持枪冲刺 |
    | `Aim` | `5` | 🟢 瞄准待机 |
    | `AimFire` | `6` | 🟢 瞄准开火 |
    | `AimLoad` | `7` | 🟢 瞄准手动上膛 |
    | `Reload` | `8` | 🟢 腰射换弹 |
    | `ReloadEmpty` | `9` | 🟢 腰射空仓换弹 |
    | `Inspect` | `10` | 🟢 检视 |

### GunActionState（枪械状态） {#cmpenv-gunactionstate}

??? note "常量表（4 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Fire` | `3` | 🟢 腰射开火 |
    | `Aim` | `6` | 🟢 瞄准待机 |
    | `Reload` | `9` | 🟢 腰射空仓换弹 |
    | `Inspect` | `11` | 🟢 检视 |

### GunAttr（枪械属性） {#cmpenv-gunattr}

使用该枚举的接口：

- [`Item:GetCustomGunAttr`](services/Item.md#getcustomgunattr) —— 参数 `attrname`
- [`Item:GetGunAttr`](services/Item.md#getgunattr) —— 参数 `key`
- [`Item:GetGunAttrByGrid`](services/Item.md#getgunattrbygrid) —— 参数 `key`
- [`Item:GetGunAttribute`](services/Item.md#getgunattribute) —— 参数 `key`
- [`Item:GetGunPrefabAttr`](services/Item.md#getgunprefabattr) —— 参数 `key`
- [`Item:GetGunPrefabAttrByGrid`](services/Item.md#getgunprefabattrbygrid) —— 参数 `key`
- [`Item:GetGunPrefabAttribute`](services/Item.md#getgunprefabattribute) —— 参数 `key`
- [`Item:ModifyGunAttr`](services/Item.md#modifygunattr) —— 参数 `key`
- [`Item:ModifyGunAttrByGrid`](services/Item.md#modifygunattrbygrid) —— 参数 `key`
- [`Item:ModifyGunAttribute`](services/Item.md#modifygunattribute) —— 参数 `key`

??? note "常量表（63 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `AdsMoveSpeedBonus` | `"adsMoveSpeedBonus"` | 🟢 瞄准移动速度倍率 |
    | `AdsOffsetX` | `"adsOffsetX"` | 🟢 瞄准偏移值 |
    | `AdsOffsetY` | `"adsOffsetY"` | 🟢 瞄准偏移值 |
    | `AdsOffsetZ` | `"adsOffsetZ"` | 🟢 瞄准偏移值 |
    | `AdsSpreadMax` | `"adsSpreadMax"` | 🟢 瞄准散布最大值 |
    | `AdsSpreadMin` | `"adsSpreadMin"` | 🟢 瞄准散布最小值 |
    | `AdsSpreadStep` | `"adsSpreadStep"` | 🟢 瞄准散布步长 |
    | `AdsSpreadType` | `"adsSpreadType"` | 🟢 瞄准散布类型 |
    | `AdsSwitchTime` | `"adsSwitchTime"` | 🟢 瞄准时间 |
    | `AdsSwitchTimeBonus` | `"adsSwitchTimeBonus"` | 🟢 瞄准时间倍率 |
    | `AdsXFunction` | `"adsXFunction"` | 🟢 瞄准镜准星功能 |
    | `AdsXScale` | `"adsXScale"` | 🟢 瞄准镜准星底图缩放值 |
    | `BaseDamage` | `"baseDamage"` | 🟢 基础伤害 |
    | `BaseDamageBonus` | `"baseDamageBonus"` | 🟢 基础伤害倍率 |
    | `BodyDamage` | `"bodyDamage"` | 🟢 躯干倍率 |
    | `BulletConsume` | `"bulletConsume"` | 🟢 消耗子弹数 |
    | `BulletId` | `"bulletId"` | 🟢 子弹ID（仅获取预制属性） |
    | `BulletShrapnel` | `"bulletShrapnel"` | 🟢 弹片数量 |
    | `ControlValue` | `"controlValue"` | 🟢 操控速度（仅取值） |
    | `DamageType` | `"damageType"` | 🟢 伤害类型 |
    | `DecayFinish` | `"decayFinish"` | 🟢 衰减结束距离 |
    | `DecayLiquid` | `"dacayLiquid"` | 🟢 液体衰减系数 |
    | `DecayMin` | `"decayMin"` | 🟢 衰减最小值 |
    | `DecayStart` | `"decayStart"` | 🟢 衰减起始距离 |
    | `EquipTime` | `"equipTime"` | 🟢 切换枪械行为时间 |
    | `FireType` | `"fireType"` | 🟢 开火类型 |
    | `GunLevel` | `"gunLevel"` | 🟢 枪械等级 历史遗留的字段，对于游戏本体只用于显示角标 |
    | `HeadDamage` | `"headDamage"` | 🟢 头部倍率 |
    | `HipAccValue` | `"hipAccValue"` | 🟢 腰射射击精度（仅取值） |
    | `HipMoveSpeedBonus` | `"hipMoveSpeedBonus"` | 🟢 腰射移动速度倍率 |
    | `HipSpreadMax` | `"hipSpreadMax"` | 🟢 腰射散布最大值 |
    | `HipSpreadMin` | `"hipSpreadMin"` | 🟢 腰射散布最小值 |
    | `HipSpreadStep` | `"hipSpreadStep"` | 🟢 腰射散布步长 |
    | `HipSpreadType` | `"hipSpreadType"` | 🟢 腰射散布类型 |
    | `HittedCameraAngle` | `"hittedCameraAngle"` | 🟢 被击中抬头反馈 |
    | `JumpSpreadBonus` | `"jumpSpreadBonus"` | 🟢 跳跃散布倍率 |
    | `MaxAmmo` | `"maxAmmo"` | 🟢 弹容量 |
    | `MoveSpreadBonus` | `"moveSpreadBonus"` | 🟢 移动散布倍率 |
    | `Penetration` | `"penetration"` | 🟢 穿透率 |
    | `Range` | `"range"` | 🟢 射程 |
    | `RangeBonus` | `"rangeBonus"` | 🟢 射程倍率 |
    | `RecoilBonus` | `"recoilBonus"` | 🟢 后坐力倍率 |
    | `RecoilPitchBonus` | `"recoilPitchBonus"` | 🟢 垂直后坐力倍率 |
    | `RecoilValue` | `"recoilValue"` | 🟢 后坐力控制（仅取值） |
    | `RecoilYawBonus` | `"recoilYawBonus"` | 🟢 水平后坐力倍率 |
    | `ReloadPhase2Time` | `"reloadPhase2Time"` | 🟢 换弹行为时间 |
    | `ReloadPhase2TimeEmpty` | `"reloadPhase2TimeEmpty"` | 🟢 空仓换弹行为时间 |
    | `ReloadTimeBonus` | `"reloadTimeBonus"` | 🟢 换弹时间倍率 |
    | `RepelDistance` | `"repelDistance"` | 🟢 击退距离 |
    | `Rpm` | `"rpm"` | 🟢 射速(每分钟子弹数) |
    | `RpmBonus` | `"rpmBonus"` | 🟢 射速倍率 |
    | `RunSpreadBonus` | `"runSpreadBonus"` | 🟢 疾跑散布倍率 |
    | `ScopeMagnification` | `"scopeMagnification"` | 🟢 瞄准倍率 |
    | `ScopeXPic` | `"scopeXPic"` | 🟢 瞄准镜准星贴图 |
    | `ShiftMoveSpreadBonus` | `"shiftMoveSpreadBonus"` | 🟢 潜行移动散布倍率 |
    | `ShiftSpreadBonus` | `"shiftSpreadBonus"` | 🟢 潜行散布倍率 |
    | `SpreadAdsBonus` | `"spreadAdsBonus"` | 🟢 瞄准散布倍率 |
    | `SpreadBonus` | `"spreadBonus"` | 🟢 散布倍率 |
    | `SpreadBonusResetSpeed` | `"spreadBonusResetSpeed"` | 🟢 重置速度 |
    | `SpreadHipBonus` | `"spreadHipBonus"` | 🟢 腰射散布倍率 |
    | `SpreadResetSpeed` | `"spreadResetSpeed"` | 🟢 重置速度 |
    | `SpreadStepSpeed` | `"spreadStepSpeed"` | 🟢 每发增加速度 |
    | `TouReduce` | `"touReduce"` | 🟢 削刃值 |

### GunDamageType（伤害类型） {#cmpenv-gundamagetype}

使用该枚举的接口：

- [`Player:GetGunDamageType`](services/Player.md#getgundamagetype) —— 返回值

??? note "常量表（4 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Physics` | `1` | 🟢 物理伤害 |
    | `Fire` | `4` | 🟢 燃烧伤害 |
    | `Poison` | `5` | 🟢 毒素伤害 |
    | `Ice` | `8` | 🟢 冰冻伤害 |

### GunFireType（开火类型） {#cmpenv-gunfiretype}

??? note "常量表（3 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Auto` | `0` | 🟢 全自动 |
    | `SemiAuto` | `1` | 🟢 半自动 |
    | `Manual` | `2` | 🟢 手动 |

### GunSpreadType（散布形状） {#cmpenv-gunspreadtype}

??? note "常量表（3 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `RightUp` | `0` | 🟢 右上 |
    | `Circle` | `1` | 🟢 圆 |
    | `NoRightDown` | `2` | 🟢 无右下 |

### HumanBodyAnchorId（人物绑点） {#cmpenv-humanbodyanchorid}

人物身体绑点 ID（100~109），用于把特效/挂件绑到左手、右手、左右脚、胸部、头部、脚底，编辑器里对应 `EmitterEdit.BindPoint`。

使用该枚举的接口：

- [`Actor:PickupActor`](services/Actor.md#pickupactor) —— 参数 `anchorId`

??? note "常量表（7 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `LeftHand` | `100` | 🔵 左手 |
    | `RightHand` | `101` | 🔵 右手 |
    | `LeftFoot` | `102` | 🔵 左脚 |
    | `RightFoot` | `103` | 🔵 右脚 |
    | `Breast` | `105` | 🔵 胸部 |
    | `Head` | `106` | 🔵 头部 |
    | `FootDown` | `109` | 🔵 脚底 |

### ImageFillType（图片填充方式） {#cmpenv-imagefilltype}

图片填充方式，作为 `DisplayBoard:GenImgBoardCfg` 的 `fillMode`：`Fill` 拉伸铺满（可能变形）、`Fit` 等比适应、`Stretch` 非等比拉伸、`Tile` 平铺重复。

使用该枚举的接口：

- [`DisplayBoard:GenImgBoardCfg`](services/DisplayBoard.md#genimgboardcfg) —— 参数 `fillMode`

??? note "常量表（4 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Fill` | `0` | 🔵 填充 |
    | `Fit` | `1` | 🔵 适应 |
    | `Stretch` | `2` | 🔵 拉伸 |
    | `Tile` | `3` | 🔵 平铺 |

### ItemAbility（道具设置枚举） {#cmpenv-itemability}

使用该枚举的接口：

- [`Player:SetItemAttAction`](services/Player.md#setitemattaction) —— 参数 `atttype`

??? note "常量表（2 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Throw` | `1` | 🟢 道具不可丢弃 |
    | `Drop` | `2` | 🟢 道具不可掉落 |

### MapShopOrder（地图商店订单类型） {#cmpenv-mapshoporder}

地图商店订单类型（字符串值），用于 NPC 商店相关接口区分订单来源：`npcshop` NPC 商店、`worldblueprint` 世界蓝图。

??? note "常量表（2 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `NpcShop` | `"npcshop"` | 🔵 NPC商店 |
    | `WorldBluePrint` | `"worldblueprint"` | 🔵 世界蓝图 |

### MiniCurrency（货币类型） {#cmpenv-minicurrency}

玩家货币类型，作为 `Player:GetMiniCurrency` 的 `itype`：`MiniBean` 迷你豆、`MiniCoin` 迷你币、`MiniPoint` 迷你点、`Star` 星星。

使用该枚举的接口：

- [`Player:GetMiniCurrency`](services/Player.md#getminicurrency) —— 参数 `itype`
- [`Player:GetPlayerCostStatic`](services/Player.md#getplayercoststatic) —— 参数 `costtype`
- [`Player:GenMapShopBaseInfo`](services/Player.md#genmapshopbaseinfo) —— 参数 `payment`
- [`Player:PayMapShopOrder`](services/Player.md#paymapshoporder) —— 参数 `payment`

??? note "常量表（4 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `MiniBean` | `1` | 🟢 迷你豆 |
    | `MiniCoin` | `2` | 🟢 迷你币 |
    | `MiniPoint` | `3` | 🟢 迷你点 |
    | `Star` | `4` | 🔵 星星 |

### MiniMapMarkType（小地图图标类型） {#cmpenv-minimapmarktype}

??? note "常量表（2 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `DevMark` | `1` | 🟢 使用接口创建的图标 |
    | `Player` | `2` | 🟢 玩家图标 |

### MiniShopData（皮肤数据类型） {#cmpenv-minishopdata}

使用该枚举的接口：

- [`Player:GetSkinlist`](services/Player.md#getskinlist) —— 参数 `itype`
- [`Player:OpenMiniShopItemPage`](services/Player.md#openminishopitempage) —— 参数 `itype`
- [`OfficeUtils:GetShopItemInfo`](services/OfficeUtils.md#getshopiteminfo) —— 参数 `itype`

??? note "常量表（4 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Skin` | `1` | 🟢 皮肤 |
    | `Avt` | `2` | 🟢 所有AVT |
    | `Mount` | `3` | 🟢 所有坐骑 |
    | `AllMountLevel` | `4` | 🟢 所有解锁等级的坐骑 |

### MiniShopDetail（迷你商城一级页） {#cmpenv-minishopdetail}

迷你商城一级页分类 ID，作为 `Player:OpenMiniShopPage` 的 `itype`。数值与 `MiniShopWarehouse`、`MiniViewSecondTab` 各自独立，不能混用；`MiniBeanStore*` 为迷你豆商店下的二级分类。

使用该枚举的接口：

- [`Player:OpenMiniShopPage`](services/Player.md#openminishoppage) —— 参数 `itype`

??? note "常量表（20 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Recommend` | `1` | 🔵 推荐 |
    | `RoleAppearance` | `2` | 🔵 角色外观 |
    | `AuxiliaryHorse` | `4` | 🔵 坐骑 |
    | `Recharge` | `7` | 🔵 充值 |
    | `Advert` | `11` | 🔵 广告位 |
    | `Special` | `12` | 🔵 特惠 |
    | `Member` | `13` | 🔵 会员 |
    | `AuxiliaryWeapon` | `17` | 🔵 武器 |
    | `AuxiliarySpray` | `18` | 🔵 喷漆 |
    | `GiftDreamBox` | `19` | 🔵 梦幻宝盒礼包 |
    | `MarketIntegral` | `24` | 🔵 积分市场 |
    | `MarketCollection` | `25` | 🔵 收藏市场 |
    | `GiftMiniBeanJourney` | `26` | 🔵 迷你豆之旅礼包 |
    | `ActionPersonal` | `39` | 🔵 个性动作 |
    | `ActionAdvanced` | `40` | 🔵 高级动作 |
    | `MiniBeanStoreRoleAppearance` | `44` | 🔵 迷你豆商店·角色外观 |
    | `MiniBeanStoreWeapon` | `45` | 🔵 迷你豆商店·武器 |
    | `MiniBeanStoreSpray` | `46` | 🔵 迷你豆商店·喷漆 |
    | `GiftCrystalSpirit` | `47` | 🔵 水晶精灵礼包 |
    | `AuxiliaryMore` | `51` | 🔵 更多辅助 |

### MiniShopPage（开发者商店页面类型） {#cmpenv-minishoppage}

使用该枚举的接口：

- [`Player:OpenDevGoodsPage`](services/Player.md#opendevgoodspage) —— 参数 `pagetype`

??? note "常量表（7 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Item` | `1` | 🟢 道具购买 |
    | `Skin` | `2` | 🟢 皮肤 |
    | `Convert` | `3` | 🟢 兑换 |
    | `Welfare` | `4` | 🟢 福利 |
    | `MiniVip` | `5` | 🟢 大会员 |
    | `WareHouse` | `6` | 🟢 打开仓库 |
    | `CustomCoin` | `7` | 🟢 打开自定义货币界面 |

### MiniShopWarehouse（迷你商城仓库页） {#cmpenv-minishopwarehouse}

迷你商城「仓库」页分类 ID，作为 `Player:OpenMiniShopWarehousePage` 的 `itype`。

使用该枚举的接口：

- [`Player:OpenMiniShopWarehousePage`](services/Player.md#openminishopwarehousepage) —— 参数 `itype`

??? note "常量表（8 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Appearance` | `28` | 🔵 外观 |
    | `AuxiliaryHorse` | `30` | 🔵 坐骑 |
    | `AuxiliaryWeapon` | `31` | 🔵 武器 |
    | `AuxiliarySpray` | `32` | 🔵 喷漆 |
    | `ItemWarehouse` | `35` | 🔵 道具仓库 |
    | `ActionPersonal` | `41` | 🔵 个性动作 |
    | `ActionAdvanced` | `42` | 🔵 高级动作 |
    | `AuxiliaryMore` | `50` | 🔵 更多辅助 |

### MiniViewSecondTab（迷你商城二级页） {#cmpenv-miniviewsecondtab}

迷你商城二级页分类，作为 `Player:OpenMiniShopPage` / `Player:OpenMiniShopWarehousePage` 的 `itype2`：皮肤、道具（AVT）、坐骑、时尚座驾、星辉座驾。

使用该枚举的接口：

- [`Player:OpenMiniShopPage`](services/Player.md#openminishoppage) —— 参数 `itype2`
- [`Player:OpenMiniShopWarehousePage`](services/Player.md#openminishopwarehousepage) —— 参数 `itype2`

??? note "常量表（5 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Skin` | `1` | 🔵 皮肤 |
    | `Avt` | `2` | 🔵 道具 |
    | `Mount` | `3` | 🔵 坐骑 |
    | `FashionSeat` | `4` | 🔵 时尚座驾 |
    | `StarFashionSeat` | `5` | 🔵 星辉座驾 |

### MobType（生物类型） {#cmpenv-mobtype}

使用该枚举的接口：

- [`World:SetMobSpawnDensity`](services/World.md#setmobspawndensity) —— 参数 `mobType`

??? note "常量表（6 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Hostile` | `0` | 🟢 怪物 |
    | `Passive` | `1` | 🟢 动物 |
    | `Rare` | `2` | 🟢 稀有动物 |
    | `Water` | `3` | 🟢 水生物 |
    | `Fly` | `8` | 🟢 飞行生物 |
    | `Trixenie` | `11` | 🟢 三栖生物 |

### PickupActionType（举起动作类型） {#cmpenv-pickupactiontype}

使用该枚举的接口：

- [`Trigger.Actor:CheckPickupActionValid`](trigger/Actor.md#checkpickupactionvalid) —— 参数 `pickupType`
- [`Trigger.Actor:TryInteractActor`](trigger/Actor.md#tryinteractactor) —— 参数 `action`

??? note "常量表（4 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Pickup` | `1` | 🟢 拾取 |
    | `Drop` | `2` | 🟢 放下 |
    | `Throw` | `3` | 🟢 投掷 |
    | `Unbind` | `4` | 🟢 解绑 |

### PlayerAttr（玩家属性） {#cmpenv-playerattr}

玩家属性 ID，配合 `Actor:SetAttr` / `Actor:GetAttr` / `Actor:IncreasesAttr` 与 `Actor:SetActionAttrState` 使用。注意常量值存在重复（如 `MaxHp`、`ItemDisableThrow`、`EnableMove` 都是 `1`），必须按常量名区分语义；`Enable*` 是能力开关，与 `Ability` 里的 `Enable*` 同义（`Ability` 的 100001+ 值会在内部转成这里的属性 ID）。

使用该枚举的接口：

- [`Player:CheckActionAttrState`](services/Player.md#checkactionattrstate) —— 参数 `actionattr`
- [`Player:SetActionAttrState`](services/Player.md#setactionattrstate) —— 参数 `actionattr`
- [`Player:GetAttr`](services/Player.md#getattr) —— 参数 `attrtype`
- [`Player:SetAttr`](services/Player.md#setattr) —— 参数 `attrtype`
- [`Trigger.Actor:SetAttr`](trigger/Actor.md#setattr) —— 参数 `atttype`
- [`Trigger.Actor:IncreasesAttr`](trigger/Actor.md#increasesattr) —— 参数 `atttype`
- [`Trigger.Player:GetAttr`](trigger/Player.md#getattr) —— 参数 `attr`
- [`Trigger.Player:SetAttr`](trigger/Player.md#setattr) —— 参数 `attr`

??? note "常量表（57 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `MaxHp` | `1` | 🔵 最大生命值 |
    | `ItemDisableThrow` | `1` | 🔵 禁用投掷道具 |
    | `EnableMove` | `1` | 🔵 可移动 |
    | `CurHp` | `2` | 🔵 当前生命值 |
    | `EnablePlaceBlock` | `2` | 🔵 可放置方块 |
    | `ItemDisableDrop` | `2` | 🔵 禁用丢弃道具 |
    | `HpRecover` | `3` | 🔵 生命恢复 |
    | `LifeNum` | `4` | 🔵 生命次数 |
    | `EnableOperateBlock` | `4` | 🔵 可操作方块 |
    | `MaxHunger` | `5` | 🔵 最大饥饿值 |
    | `CurHunger` | `6` | 🔵 当前饥饿值 |
    | `MaxOxygen` | `7` | 🔵 最大氧气值 |
    | `CurOxygen` | `8` | 🔵 当前氧气值 |
    | `EnableDestroyBlock` | `8` | 🔵 可破坏方块 |
    | `RecoverOxygen` | `9` | 🔵 氧气恢复 |
    | `WalkSpeed` | `10` | 🔵 移动速度 |
    | `RunSpeed` | `11` | 🔵 奔跑速度 |
    | `SneakSpeed` | `12` | 🔵 潜行速度 |
    | `SwinSpeed` | `13` | 🔵 游泳速度 |
    | `JumpPower` | `14` | 🔵 跳跃力 |
    | `Weight` | `15` | 🔵 体重 |
    | `Dodge` | `16` | 🔵 闪避率 |
    | `EnableUseItem` | `16` | 🔵 可使用道具 |
    | `AtkMelee` | `17` | 🔵 近战攻击 |
    | `AtkRemote` | `18` | 🔵 远程攻击 |
    | `DefMelee` | `19` | 🔵 近战防御 |
    | `DefRemote` | `20` | 🔵 远程防御 |
    | `Dimension` | `21` | 🔵 模型大小 |
    | `Score` | `22` | 🔵 分数 |
    | `Level` | `23` | 🔵 等级 |
    | `DefChaos` | `24` | 🔵 混乱防御 |
    | `PackSize` | `25` | 🔵 背包空间 |
    | `CurLevelexp` | `26` | 🔵 当前星星经验 |
    | `CurLevel` | `27` | 🔵 当前等级 |
    | `CurStrength` | `28` | 🔵 当前体力值 |
    | `MaxStrength` | `29` | 🔵 当前最大体力值 |
    | `StrengthRecover` | `30` | 🔵 体力恢复 |
    | `AtkPhysical` | `31` | 🔵 物理攻击 |
    | `EnableAttack` | `32` | 🔵 可攻击 |
    | `AtkMagic` | `32` | 🔵 元素攻击 |
    | `DefPhysical` | `33` | 🔵 物理防御 |
    | `DefMagic` | `34` | 🔵 元素防御 |
    | `CurArmor` | `35` | 🔵 当前护甲值 |
    | `MaxArmor` | `36` | 🔵 最大护甲值 |
    | `DamagedZombie` | `37` | 🔵 僵尸伤害承受 |
    | `AtkFirearm` | `38` | 🔵 枪械攻击 |
    | `FlySpeed` | `39` | 🔵 飞行速度 |
    | `ViewDis` | `40` | 🔵 视野范围 |
    | `AttackDis` | `41` | 🔵 攻击距离 |
    | `EnableBeAttacked` | `64` | 🔵 可被攻击 |
    | `EnableBeKilled` | `128` | 🔵 可被击杀 |
    | `EnablePickup` | `256` | 🔵 可拾取道具 |
    | `EnableDeathDropItem` | `512` | 🔵 死亡掉落道具 |
    | `EnableVehicleAutoForward` | `1024` | 🔵 载具自动前进 |
    | `EnableDiscardItem` | `2048` | 🔵 可丢弃道具 |
    | `EnableForbiFire` | `2097152` | 🔵 禁用开火 |
    | `EnableForbidDodgeAnim` | `4194304` | 🔵 禁用闪避动作 |

### PlayerBodyUIHight（获取玩家内部控件高度） {#cmpenv-playerbodyuihight}

??? note "常量表（4 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Nick` | `1` | 🟢 昵称 |
    | `Title` | `2` | 🟢 称号 |
    | `EffEct` | `3` | 🟢 头部动效 |
    | `HpBar` | `4` | 🟢 血条 |

### PlayerMotion（玩家行为枚举） {#cmpenv-playermotion}

玩家动作状态。`componentdef.lua` 把它注册为触发器事件 `playermotion`；`Static`~`Swim` 是常规动作位，`1000000` 段是转身/上升/下降/坠落等扩展动作。

??? note "常量表（12 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Static` | `0` | 🟢 静止 |
    | `Walk` | `1` | 🟢 行走 |
    | `Run` | `2` | 🟢 奔跑 |
    | `Jump` | `4` | 🟢 跳跃 |
    | `JumpTwice` | `8` | 🟢 二段跳 |
    | `Sneak` | `16` | 🟢 潜行 |
    | `FallGround` | `32` | 🟢 落地 |
    | `Swim` | `64` | 🟢 游泳 |
    | `Turnback` | `1000000` | 🔵 转身 |
    | `Up` | `1000001` | 🔵 上升 |
    | `Down` | `1000002` | 🔵 下降 |
    | `Fall` | `1000003` | 🔵 坠落 |

### PlayerNameType（玩家内置UI类型） {#cmpenv-playernametype}

使用该枚举的接口：

- [`Graphics:GetInnerGraphicsOffset`](services/Graphics.md#getinnergraphicsoffset) —— 参数 `itype`
- [`Graphics:GetInnerGraphicsOffset_OnClient`](services/Graphics.md#getinnergraphicsoffset_onclient) —— 参数 `itype`
- [`Trigger.Graphics:GetInnerGraphicsOffset`](trigger/Graphics.md#getinnergraphicsoffset) —— 参数 `itype`

??? note "常量表（3 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Nick` | `1` | 🟢 昵称 |
    | `Title` | `2` | 🟢 称号 |
    | `EffEct` | `3` | 🟢 头部特效 |

### PlayerRelations（玩家关系） {#cmpenv-playerrelations}

玩家社交关系（内置社交界面）类型：`CollectMaps` 收藏地图、`EvaluateMaps` 评价地图、`InviteFriend` 邀请好友。取值与 `InnerPopUpview` 中的同名界面一致（关注作者界面只登记在 `InnerPopUpview` 里）。

??? note "常量表（3 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `CollectMaps` | `2` | 🔵 收藏地图 |
    | `EvaluateMaps` | `3` | 🔵 评价地图 |
    | `InviteFriend` | `4` | 🔵 邀请好友 |

### ProgressImg（进度图案） {#cmpenv-progressimg}

使用该枚举的接口：

- [`CustomUI:SetProgressBarResId`](services/CustomUI.md#setprogressbarresid) —— 参数 `itype`
- [`Trigger.CustomUI:SetProgressBarResId`](trigger/CustomUI.md#setprogressbarresid) —— 参数 `itype`

??? note "常量表（2 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Background` | `1` | 🟢 进度背景 |
    | `Progress` | `2` | 🟢 进度值 |

### ProgressVal（进度值类型） {#cmpenv-progressval}

使用该枚举的接口：

- [`CustomUI:SetProgressBarValue`](services/CustomUI.md#setprogressbarvalue) —— 参数 `itype`
- [`Trigger.CustomUI:GetProgressBarValue`](trigger/CustomUI.md#getprogressbarvalue) —— 参数 `itype`
- [`Trigger.CustomUI:SetProgressBarValue`](trigger/CustomUI.md#setprogressbarvalue) —— 参数 `itype`

??? note "常量表（4 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Min` | `1` | 🟢 最小值 |
    | `Max` | `2` | 🟢 最大值 |
    | `Current` | `3` | 🟢 当前值 |
    | `CurAndMax` | `4` | 🟢 当前值和最大值 |

### RelativeCampType（相对阵营） {#cmpenv-relativecamptype}

使用该枚举的接口：

- [`Area:GetRelativeActors`](services/AreaService.md#getrelativeactors) —— 参数 `relativing`
- [`Team:GetRelativeActor`](services/Team.md#getrelativeactor) —— 参数 `relativing`
- [`Trigger.ArrayTmp:GetAreaRelativeActors`](trigger/ArrayTmp.md#getarearelativeactors) —— 参数 `relativing`
- [`Trigger.ArrayTmp:GetRelativeActor`](trigger/ArrayTmp.md#getrelativeactor) —— 参数 `relativing`

??? note "常量表（4 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Friendly` | `1` | 🟢 友方 |
    | `Enemy` | `2` | 🟢 敌方 |
    | `Neutral` | `3` | 🟢 中立 |
    | `Any` | `999` | 🟢 任意 |

### RoleMotion（角色行为枚举） {#cmpenv-rolemotion}

??? note "常量表（7 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Stand` | `0` | 🟢 站立 |
    | `Walk` | `1` | 🟢 行走 |
    | `Run` | `2` | 🟢 奔跑 |
    | `Jump` | `4` | 🟢 跳跃 |
    | `Sneak` | `16` | 🟢 潜行 |
    | `FallGround` | `32` | 🟢 落地 |
    | `Swim` | `64` | 🟢 游泳 |

### RolePickupType（角色举起类型） {#cmpenv-rolepickuptype}

使用该枚举的接口：

- [`Actor:GetPickupObjID`](services/Actor.md#getpickupobjid) —— 参数 `roleType`
- [`Trigger.Actor:GetPickupActorID`](trigger/Actor.md#getpickupactorid) —— 参数 `roleType`

??? note "常量表（2 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Carrying` | `1` | 🟢 举起者 |
    | `Carried` | `2` | 🟢 被举起者 |

### SkyboxAttrNoTime（天空盒参数） {#cmpenv-skyboxattrnotime}

??? note "常量表（2 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Metallic` | `1` | 🟢 整体金属度 |
    | `Roughness` | `2` | 🟢 整体粗糙度 |

### SkyboxColor（天空盒颜色） {#cmpenv-skyboxcolor}

使用该枚举的接口：

- [`World:SetSkyBoxColor`](services/World.md#setskyboxcolor) —— 参数 `itype`
- [`World:SetSkyBoxColorAnim`](services/World.md#setskyboxcoloranim) —— 参数 `itype`
- [`Trigger.World:SetSkyBoxColorAnim`](trigger/World.md#setskyboxcoloranim) —— 参数 `itype`

??? note "常量表（12 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Top` | `1` | 🟢 天空顶部颜色 |
    | `Middle` | `2` | 🟢 天空腰部颜色 |
    | `Bottom` | `3` | 🟢 天空底部颜色 |
    | `Light` | `4` | 🟢 天空光照颜色 |
    | `Env` | `5` | 🟢 环境光颜色 |
    | `Sun` | `6` | 🟢 太阳颜色 |
    | `Moon` | `7` | 🟢 月亮颜色 |
    | `Cloud` | `8` | 🟢 云颜色 |
    | `Fog` | `9` | 🟢 雾颜色 |
    | `Water` | `10` | 🟢 水颜色 |
    | `DirectionalLight` | `11` | 🟢 太阳光颜色 |
    | `AmbientLight` | `12` | 🟢 环境光颜色 |

### SkyboxFilter（天空盒滤镜参数） {#cmpenv-skyboxfilter}

天空盒滤镜参数，作为 `World:SetSkyBoxFilter` / `World:SetSkyBoxFilterAnim` 的 `itype`，`value` 取 0~100 或颜色字符串。`Ftm*` 四个成员是电影级色调映射（Filmic Tonemapping）参数：`Ftmtoe` 暗部、`Ftmslope` 斜率、`Ftmshoulder` 高光肩部、`Ftmblackclip` 黑场裁剪。

使用该枚举的接口：

- [`World:SetSkyBoxFilter`](services/World.md#setskyboxfilter) —— 参数 `itype`
- [`World:SetSkyBoxFilterAnim`](services/World.md#setskyboxfilteranim) —— 参数 `itype`
- [`World:SetSkyBoxFilterForMod`](services/World.md#setskyboxfilterformod) —— 参数 `itype`
- [`Trigger.World:SetSkyBoxFilter`](trigger/World.md#setskyboxfilter) —— 参数 `itype`

??? note "常量表（15 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Contrast` | `1` | 🟢 对比度 |
    | `Saturation` | `2` | 🟢 饱和度 |
    | `Flood` | `3` | 🟢 泛光强度（Bloom强度） |
    | `Exposure` | `4` | 🟢 曝光强度 |
    | `Volumelight` | `5` | 🟢 体积光强度 |
    | `Gamma` | `6` | 🟢 伽马强度 |
    | `Dof` | `7` | 🟢 景深强度-暂时没用到 |
    | `Color` | `8` | 🟢 滤镜颜色 |
    | `Lut` | `9` | 🟢 色彩校正 |
    | `Template` | `10` | 🟢 滤镜模板 |
    | `Ftmslope` | `11` | 🔵 色调映射斜率 |
    | `Ftmtoe` | `12` | 🔵 色调映射暗部 |
    | `Ftmshoulder` | `13` | 🔵 色调映射高光肩部 |
    | `Ftmblackclip` | `14` | 🔵 色调映射黑场裁剪 |
    | `Bloomthreshold` | `15` | 🟢 Bloom阀值 |

### SkyboxFilterSwitch（天空盒滤镜开关） {#cmpenv-skyboxfilterswitch}

天空盒滤镜开关，仅一个成员 `Dofenable`（景深），用作 `World:SetSkyBoxFilterSwitch` 的 `itype`，`value` 传布尔或 `0/1`。

使用该枚举的接口：

- [`World:SetSkyBoxFilterSwitch`](services/World.md#setskyboxfilterswitch) —— 参数 `itype`

??? note "常量表（1 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Dofenable` | `1` | 🔵 景深开关 |

### SkyboxMap（天空盒贴图） {#cmpenv-skyboxmap}

使用该枚举的接口：

- [`World:SetSkyBoxMaps`](services/World.md#setskyboxmaps) —— 参数 `itype`
- [`World:SetSkyBoxMapsAnim`](services/World.md#setskyboxmapsanim) —— 参数 `itype`
- [`Trigger.World:SetSkyBoxMapsAnim`](trigger/World.md#setskyboxmapsanim) —— 参数 `itype`

??? note "常量表（3 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Sky` | `1` | 🟢 天空贴图 |
    | `Sun` | `2` | 🟢 太阳贴图 |
    | `Moon` | `3` | 🟢 月亮贴图 |

### SkyboxParticle（天空盒环境粒子参数） {#cmpenv-skyboxparticle}

??? note "常量表（4 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Strength` | `1` | 🟢 强度 |
    | `Range` | `2` | 🟢 范围 |
    | `Speed` | `3` | 🟢 速度 |
    | `Randomness` | `4` | 🟢 运动不规则度 |

### SkyboxSwitch（天空盒开关） {#cmpenv-skyboxswitch}

使用该枚举的接口：

- [`World:SetSkyBoxSwitch`](services/World.md#setskyboxswitch) —— 参数 `itype`

??? note "常量表（1 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Fogenable` | `1` | 🟢 雾开关 |

### SkyboxTime（天空盒时间） {#cmpenv-skyboxtime}

??? note "常量表（10 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Current` | `-1` | 🟢 当前时间 |
    | `Time0` | `0` | 🟢 天空盒0点 |
    | `Time4` | `4` | 🟢 天空盒4点 |
    | `Time6` | `6` | 🟢 天空盒6点 |
    | `Time8` | `8` | 🟢 天空盒8点 |
    | `Time12` | `12` | 🟢 天空盒12点 |
    | `Time16` | `16` | 🟢 天空盒16点 |
    | `Time18` | `18` | 🟢 天空盒18点 |
    | `Time20` | `20` | 🟢 天空盒20点 |
    | `TimeAll` | `99` | 🟢 所有时间段 |

### StorageType（储物容器类型） {#cmpenv-storagetype}

储物类方块 ID：`box` = 801（箱体）、`boxrow` = 1180（横向组合）、`boxcol` = 1181（纵向组合），用于生成或替换储物方块。

??? note "常量表（3 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `box` | `801` | 🔵 储物箱 |
    | `boxrow` | `1180` | 🔵 储物箱（横向组合） |
    | `boxcol` | `1181` | 🔵 储物箱（纵向组合） |

### TerrainType（游戏地形） {#cmpenv-terraintype}

??? note "常量表（2 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Flat` | `0` | 🟢 平坦地形 |
    | `Normal` | `1` | 🟢 随机地形 |

### TurnFaceDir（角度朝向） {#cmpenv-turnfacedir}

??? note "常量表（2 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Yaw` | `1` | 🟢 水平朝向 |
    | `Pitch` | `2` | 🟢 垂直朝向 |

### UIAttr（界面属性） {#cmpenv-uiattr}

界面级属性 ID（名称、ID、显隐），用于自定义 UI 界面属性读写；注意与元件级的 `ElementAttr` 区分。

??? note "常量表（3 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Name` | `1` | 🟢 名称 |
    | `Id` | `2` | 🔵 界面ID |
    | `Visibility` | `3` | 🟢 显示/隐藏状态 |

### UIBarProgressDirection（条状进度条方向） {#cmpenv-uibarprogressdirection}

条状进度条的填充方向，作为 `DisplayBoard:GenProgressBoardCfg` 的 `direction`（仅在 `progressBgColorType` 非 1 时生效）。

使用该枚举的接口：

- [`DisplayBoard:GenProgressBoardCfg`](services/DisplayBoard.md#genprogressboardcfg) —— 参数 `direction`

??? note "常量表（4 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `LeftToRight` | `0` | 🔵 从左到右 |
    | `RightToLeft` | `1` | 🔵 从右到左 |
    | `BottomToTop` | `2` | 🔵 从下到上 |
    | `TopToBottom` | `3` | 🔵 从上到下 |

### UIProgressType（进度条类型） {#cmpenv-uiprogresstype}

进度条形态，作为 `DisplayBoard:GenProgressBoardCfg` 的 `progressBgColorType`（1 为环形、其它为条状）：`Bar` 条状、`Ring` 环形。选环形时方向取 `UIRowProgressDirection`，选条状时方向取 `UIBarProgressDirection`。

使用该枚举的接口：

- [`DisplayBoard:GenProgressBoardCfg`](services/DisplayBoard.md#genprogressboardcfg) —— 参数 `progressBgColorType`

??? note "常量表（2 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Bar` | `0` | 🔵 条状 |
    | `Ring` | `1` | 🔵 环形 |

### UIRowProgressDirection（环形进度条方向） {#cmpenv-uirowprogressdirection}

环形进度条的旋转方向，作为 `DisplayBoard:GenProgressBoardCfg` 的 `direction`（仅在 `progressBgColorType` 为 1 时生效）。

??? note "常量表（2 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Clockwise` | `0` | 🔵 顺时针 |
    | `CounterClockwise` | `1` | 🔵 逆时针 |

### VDistanceRange（视野距离） {#cmpenv-vdistancerange}

??? note "常量表（5 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Near` | `2` | 🟢 近 |
    | `Middle` | `4` | 🟢 中 |
    | `Far` | `8` | 🟢 远 |
    | `Further` | `10` | 🟢 更远 |
    | `Farthest` | `16` | 🟢 最远 |

### ViedoPlayMode（显示板视频播放模式） {#cmpenv-viedoplaymode}

使用该枚举的接口：

- [`CustomUI:SetSpineAnimID`](services/CustomUI.md#setspineanimid) —— 参数 `playmode`

??? note "常量表（2 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Repeat` | `1` | 🟢 循环播放 |
    | `Once` | `2` | 🟢 单次播放 |

### WeatherType（天气类型） {#cmpenv-weathertype}

天气类型 ID。`Rain` / `Snow` / `Sandstorm` / `Volcano` 等由引擎天气控制，`VoidNight` / `ZombieWave` 是特殊玩法天气；`None` 与 `WEATHRT_NONE` 都表示无天气（值同为 0，属历史遗留别名）。局部/分组天气请改用 `GroupWeatherType`，两套枚举不可混用。

??? note "常量表（12 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `None` | `0` | 🟢 无天气 |
    | `WEATHRT_NONE` | `0` | 🔵 无天气 |
    | `Sunshine` | `1` | 🟢 晴天 |
    | `Rain` | `2` | 🟢 雨天 |
    | `Sandstorm` | `3` | 🟢 沙尘暴 |
    | `Snow` | `4` | 🟢 雪天 |
    | `UnderWater` | `5` | 🟢 暴雨 |
    | `Volcano` | `6` | 🟢 火山 |
    | `Custom` | `7` | 🟢 自定义 |
    | `VoidNight` | `8` | 🔵 虚空之夜 |
    | `ZOMBIE_WAVE` | `9` | 🔵 尸潮 |
    | `ZombieWave` | `9` | 🔵 僵尸潮 |

### WorldType（游戏模式） {#cmpenv-worldtype}

使用该枚举的接口：

- [`World:GetGameMode`](services/World.md#getgamemode) —— 返回值
- [`Trigger.World:CompareGameMode`](trigger/World.md#comparegamemode) —— 参数 `mode`

??? note "常量表（8 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Single` | `0` | 🟢 单人模式 |
    | `Create` | `1` | 🟢 多人创造模式 |
    | `Extremity` | `2` | 🟢 极限模式 |
    | `CreateToRungame` | `3` | 🟢 由创造模式转的生存 |
    | `Gamemaker` | `4` | 🟢 自制玩法的编辑模式 |
    | `GamemakerRun` | `5` | 🟢 自制玩法的运行模式 |
    | `Freemode` | `6` | 🟢 冒险模式之自由模式 |
    | `Record` | `9` | 🟢 录像模式 |

### ObjType（对象类型） {#todev-objtype}

脚本环境对象类型（`componentdef.lua` 的 `ToDevEnum.ObjType`），用于对象创建、按类型查询与插件资源分类。取值多为 `GONode_*` 字符串常量，不能按数值大小比较；`Actor` 与 `Entity` 同值，`DropItem` 依赖 `GONode_DropItem`（缺失时回退为 17）。源码已将 `Role`/`Motion`/`Skill`/`Emitter` 从 `ToDevEnum.ObjType` 中删除，不要使用。与逻辑层枚举 `GameActorType` 不同：判断对象大类用本枚举，精确到生物种类用 `GameActorType`。

被参数使用：`objType`、`objtype`

使用该枚举的接口：

- [`GameObject:GetObjectPrefab`](services/GameObjectService.md#getobjectprefab) —— 返回值
- [`GameObject:GetObjType`](services/GameObjectService.md#getobjtype) —— 返回值
- [`GameObject:CreateEditActor`](services/GameObjectService.md#createeditactor) —— 参数 `objectType`
- [`GameObject:CreateGameObject`](services/GameObjectService.md#creategameobject) —— 参数 `objectType`
- [`GameObject:CreateGameObjectDefault`](services/GameObjectService.md#creategameobjectdefault) —— 参数 `objectType`
- [`GameObject:CreatePrefab`](services/GameObjectService.md#createprefab) —— 参数 `objectType`
- [`GameObject:CreatePrefabObject`](services/GameObjectService.md#createprefabobject) —— 参数 `objectType`
- [`Area:GetActorsByTags`](services/AreaService.md#getactorsbytags) —— 参数 `actortype`
- [`Area:GetAllObjsInAreaRangByTypes`](services/AreaService.md#getallobjsinarearangbytypes) —— 参数 `objtypeidxs`
- [`Area:GetAllObjsInAreaRange`](services/AreaService.md#getallobjsinarearange) —— 参数 `objtype`
- [`Area:GetAllObjsInAreaRangeByObjTypes`](services/AreaService.md#getallobjsinarearangebyobjtypes) —— 参数 `objtypes`
- [`Area:GetRelativeActors`](services/AreaService.md#getrelativeactors) —— 参数 `actortype`
- [`Actor:GetActorByObjid`](services/Actor.md#getactorbyobjid) —— 参数 `objType`
- [`Actor:GetObjType`](services/Actor.md#getobjtype) —— 返回值
- [`Actor:GetObjTypeByActor`](services/Actor.md#getobjtypebyactor) —— 返回值
- [`World:FindNearActorListByObjType`](services/World.md#findnearactorlistbyobjtype) —— 参数 `objType`
- [`Mod:GetAssetIdByCfg`](services/Mod.md#getassetidbycfg) —— 参数 `objType`
- [`Mod:GetCustomAssetId`](services/Mod.md#getcustomassetid) —— 参数 `objType`
- [`Mod:GetCustomAssetIdByObjId`](services/Mod.md#getcustomassetidbyobjid) —— 参数 `objType`
- [`Team:GetRelativeActor`](services/Team.md#getrelativeactor) —— 参数 `actortype`
- [`Trigger.Actor:CheckActorType`](trigger/Actor.md#checkactortype) —— 参数 `itype`
- [`Trigger.Actor:CheckTargetActorType`](trigger/Actor.md#checktargetactortype) —— 参数 `itype`
- [`Trigger.Actor:ObjToAnyObj`](trigger/Actor.md#objtoanyobj) —— 参数 `roletype`
- [`Trigger.Actor:RoleToAnyObj`](trigger/Actor.md#roletoanyobj) —— 参数 `roletype`
- [`Trigger.ArrayTmp:GetAreaRelativeActors`](trigger/ArrayTmp.md#getarearelativeactors) —— 参数 `actortype`
- [`Trigger.ArrayTmp:GetRelativeActor`](trigger/ArrayTmp.md#getrelativeactor) —— 参数 `actortype`
- [`Trigger.GameObject:GetObjectPrefab`](trigger/GameObject.md#getobjectprefab) —— 参数 `itype`
- [`Trigger.GameObject:CreatePrefabInst`](trigger/GameObject.md#createprefabinst) —— 参数 `objectType`
- [`Trigger.GameObject:CreatePrefabInstEx`](trigger/GameObject.md#createprefabinstex) —— 参数 `objectType`
- [`Trigger.GameObject:CreateSinglePrefabInst`](trigger/GameObject.md#createsingleprefabinst) —— 参数 `objectType`
- [`Trigger:GetPrefabInfo`](trigger/Trigger.md#getprefabinfo) —— 参数 `objType`

??? note "常量表（20 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `StatusEffect` | `1001` | 🔵 状态特效 |
    | `StatusEffectInst` | `1002` | 🔵 状态特效实例 |
    | `Actor` | `GONode_Actor` | 🔵 角色 |
    | `Area` | `GONode_Area` | 🟢 区域 |
    | `BiomeEdit` | `GONode_Biome` | 🔵 群系编辑 |
    | `Block` | `GONode_Block` | 🟢 方块 |
    | `BlockMaterial` | `GONode_BlockMaterial` | 🔵 方块材质 |
    | `Crafting` | `GONode_Crafting` | 🔵 合成 |
    | `Empty` | `GONode_Empty` | 🔵 空对象 |
    | `Entity` | `GONode_Actor` | 🟢 实体 |
    | `Furnace` | `GONode_Furnace` | 🔵 熔炉 |
    | `Item` | `GONode_Item` | 🔵 道具 |
    | `Mob` | `GONode_Mob` | 🟢 生物 |
    | `Planet` | `GONode_Planet` | 🔵 星球 |
    | `Player` | `GONode_Player` | 🟢 玩家 |
    | `Pos` | `GONode_Pos` | 🟢 位置 |
    | `Projectile` | `GONode_Projectile` | 🟢 投掷物对象 |
    | `Status` | `GONode_Status` | 🔵 状态 |
    | `UI` | `GONode_UI` | 🟢 UI编辑界面 |
    | `World` | `GONode_World` | 🟢 世界 |

### BlockStateType（方块状态类型） {#todev-blockstatetype}

插件方块的状态标志（`eModBlock*`），用于声明方块具备的行为：核心方块、开关、自定义碰撞体、占用、贴图变体、次要朝向。多个标志可组合，判断时按位与而非相等比较。

??? note "常量表（6 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `CoreBlock` | `eModBlockCoreBlock` | 🔵 核心方块 |
    | `CustomCollider` | `eModBlockCustomCollider8` | 🔵 自定义碰撞体 |
    | `Occupied` | `eModBlockOccupied` | 🔵 占用状态 |
    | `SecondaryDirection` | `eModBlockSecondaryDir` | 🔵 次要朝向 |
    | `Switch` | `eModBlockCommomSwitch` | 🔵 开关方块 |
    | `TextureVariant` | `eModBlockTextureVariant8` | 🔵 贴图变体 |

### CmpProPermission（组件属性访问权限） {#todev-cmppropermission}

组件属性访问权限：`Public` 公开（1）、`Private` 私有（2）、`Read` 只读（3）。写组件属性定义时使用，不是可组合的位标志。

??? note "常量表（3 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Public` | `1` | 🟢 公开 |
    | `Private` | `2` | 🟢 私有 |
    | `Read` | `3` | 🟢 只读 |

### CmpUIPermission（组件属性预制面板显示控制） {#todev-cmpuipermission}

组件属性在编辑器预制面板中的显示控制：`Hide` 隐藏（0）、`Show` 显示（1）、`OfficialShow` 仅官方内容显示（2）。只影响编辑器展示，不影响运行时读写。

??? note "常量表（3 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Hide` | `0` | 🟢 隐藏 |
    | `Show` | `1` | 🟢 显示 |
    | `OfficialShow` | `2` | 🔵 官方内容显示 |

### ComponentUIStyle（组件属性编辑控件样式） {#todev-componentuistyle}

组件属性在编辑器预制面板中使用的控件样式（编辑器类型）。常量值与常量名相同，均为字符串；仅决定面板如何渲染与编辑，与运行时代码逻辑无关。`EnumDrapdown` 为源码原拼写（非 Dropdown）。

??? note "常量表（84 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `AIModelArray` | `"AIModelArray"` | 🔵 AI 模型数组 |
    | `AIModelItem` | `"AIModelItem"` | 🔵 AI 模型项 |
    | `ActionArray` | `"ActionArray"` | 🔵 动作数组 |
    | `ActionButton` | `"ActionButton"` | 🔵 动作按钮 |
    | `ActionItem` | `"ActionItem"` | 🔵 动作项 |
    | `AnchorMeshGroup` | `"AnchorMeshGroup"` | 🔵 锚点网格组 |
    | `AnchorMeshGroupItem` | `"AnchorMeshGroupItem"` | 🔵 锚点网格组项 |
    | `ArrayAI` | `"ArrayAI"` | 🔵 AI 数组 |
    | `ArrayBiomeMonster` | `"ArrayBiomeMonster"` | 🔵 群系怪物数组 |
    | `ArrayBlockMaterial` | `"ArrayBlockMaterial"` | 🔵 方块材质数组 |
    | `ArrayBuff` | `"ArrayBuff"` | 🔵 Buff 数组 |
    | `ArrayBurstItem` | `"ArrayBurstItem"` | 🔵 爆裂道具数组 |
    | `ArrayCommonItem` | `"ArrayCommonItem"` | 🔵 通用道具数组 |
    | `ArrayDropItem` | `"ArrayDropItem"` | 🔵 掉落道具数组 |
    | `ArrayEmitterId` | `"ArrayEmitterId"` | 🔵 发射器 ID 数组 |
    | `ArrayFeedItem` | `"ArrayFeedItem"` | 🔵 喂食道具数组 |
    | `ArrayForItems` | `"ArrayForItems"` | 🔵 道具数组（通用） |
    | `ArrayForItemsOffsetPos` | `"ArrayForItemsOffsetPos"` | 🔵 道具偏移坐标数组 |
    | `ArrayForTags` | `"ArrayForTags"` | 🔵 标签数组 |
    | `ArrayImportAnimation` | `"ArrayImportAnimation"` | 🔵 导入动画数组 |
    | `ArrayItem` | `"ArrayItem"` | 🔵 道具数组 |
    | `ArrayMonsterItem` | `"ArrayMonsterItem"` | 🔵 怪物道具数组 |
    | `ArrayParticleBrusts` | `"ArrayParticleBrusts"` | 🔵 粒子爆裂数组 |
    | `ArraySkill` | `"ArraySkill"` | 🔵 技能数组 |
    | `ArrayStatus` | `"ArrayStatus"` | 🔵 状态数组 |
    | `ArrayStatusEffect` | `"ArrayStatusEffect"` | 🔵 状态特效数组 |
    | `ArrayStatusEffectInst` | `"ArrayStatusEffectInst"` | 🔵 状态特效实例数组 |
    | `AvatarPart` | `"AvatarPart"` | 🔵 外观部位 |
    | `BlockModel` | `"BlockModel"` | 🔵 方块模型 |
    | `BlockTemp` | `"BlockTemp"` | 🔵 临时方块 |
    | `BossGroupArray` | `"BossGroupArray"` | 🔵 首领组数组 |
    | `BossGroupArrayItem` | `"BossGroupArrayItem"` | 🔵 首领组数组项 |
    | `Bullet` | `"Bullet"` | 🔵 子弹 |
    | `ColorGradient` | `"ColorGradient"` | 🔵 颜色渐变 |
    | `CommonItem` | `"CommonItem"` | 🔵 通用道具 |
    | `Curve` | `"Curve"` | 🔵 曲线 |
    | `CustomCommonItem` | `"CustomCommonItem"` | 🔵 自定义通用道具 |
    | `CustomDropItem` | `"CustomDropItem"` | 🔵 自定义掉落道具 |
    | `CustomFeedItem` | `"CustomFeedItem"` | 🔵 自定义喂食道具 |
    | `CustomItemAI` | `"CustomItemAI"` | 🔵 自定义道具 AI |
    | `CustomItemStatus` | `"CustomItemStatus"` | 🔵 自定义道具状态 |
    | `CustomItemStatusEffect` | `"CustomItemStatusEffect"` | 🔵 自定义道具状态特效 |
    | `CustomItemUseEdit` | `"CustomItemUseEdit"` | 🔵 自定义道具使用编辑 |
    | `CustomMaterial` | `"CustomMaterial"` | 🔵 自定义材质 |
    | `CustomRewardItem` | `"CustomRewardItem"` | 🔵 自定义奖励道具 |
    | `CustomSkillItem` | `"CustomSkillItem"` | 🔵 自定义技能道具 |
    | `DropItem` | `"DropItem"` | 🔵 掉落道具 |
    | `EffectMaterial` | `"EffectMaterial"` | 🔵 特效材质 |
    | `EnumController` | `"EnumController"` | 🔵 枚举控制器 |
    | `EnumControllerHideValue` | `"EnumControllerHideValue"` | 🔵 枚举控制器隐藏值 |
    | `EnumDrapdown` | `"EnumDrapdown"` | 🔵 枚举下拉框 |
    | `EnumList` | `"EnumList"` | 🔵 枚举列表 |
    | `FilterPicture` | `"FilterPicture"` | 🔵 滤镜图片 |
    | `GalaxyTexture` | `"GalaxyTexture"` | 🔵 银河贴图 |
    | `Icon` | `"Icon"` | 🔵 图标 |
    | `ItemEquip` | `"ItemEquip"` | 🔵 道具装备 |
    | `ItemModel` | `"ItemModel"` | 🔵 道具模型 |
    | `Jump` | `"Jump"` | 🔵 跳跃 |
    | `MaterialGroup` | `"MaterialGroup"` | 🔵 材质组 |
    | `MaterialGroupItem` | `"MaterialGroupItem"` | 🔵 材质组项 |
    | `MaterialGroupItemNew` | `"MaterialGroupItemNew"` | 🔵 材质组项（新） |
    | `ModelAttrArray` | `"ModelAttrArray"` | 🔵 模型属性数组 |
    | `Number` | `"Number"` | 🔵 数值 |
    | `NumberButton` | `"NumberButton"` | 🔵 数值按钮 |
    | `NumberOnlyInput` | `"NumberOnlyInput"` | 🔵 仅数值输入 |
    | `NumberOnlyRandom` | `"NumberOnlyRandom"` | 🔵 仅数值随机 |
    | `NumberSlider` | `"NumberSlider"` | 🔵 数值滑条 |
    | `OnlyCustomPicture` | `"OnlyCustomPicture"` | 🔵 仅自定义图片 |
    | `ParticleModuleItem` | `"ParticleModuleItem"` | 🔵 粒子模块项 |
    | `PathPoint` | `"PathPoint"` | 🔵 路径点 |
    | `Paths` | `"Paths"` | 🔵 路径 |
    | `PreViewButton` | `"PreViewButton"` | 🔵 预览按钮 |
    | `Projectile` | `"Projectile"` | 🔵 投掷物 |
    | `SinglePicture` | `"SinglePicture"` | 🔵 单张图片 |
    | `SkyPicture` | `"SkyPicture"` | 🔵 天空图片 |
    | `SkyTexture` | `"SkyTexture"` | 🔵 天空贴图 |
    | `SunMoonTexture` | `"SunMoonTexture"` | 🔵 日月贴图 |
    | `Switch` | `"Switch"` | 🔵 开关 |
    | `Tag` | `"Tag"` | 🔵 标签 |
    | `Title` | `"Title"` | 🔵 称号 |
    | `TitleParticleEdit` | `"TitleParticleEdit"` | 🔵 称号粒子编辑 |
    | `Vector3AnchorPoint` | `"Vector3AnchorPoint"` | 🔵 三维锚点 |
    | `Vector3Input` | `"Vector3Input"` | 🔵 三维输入 |
    | `Vector3Selector` | `"Vector3Selector"` | 🔵 三维选择器 |

### DeviceType（设备类型） {#todev-devicetype}

运行设备类型：`Other`（0）、`PC`（1）、`Android`（2）、`IOS`（3）。用于按平台分支处理输入、UI 与性能策略。

??? note "常量表（4 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Other` | `0` | 🟢 其他 |
    | `PC` | `1` | 🟢 PC端 |
    | `Android` | `2` | 🟢 安卓 |
    | `IOS` | `3` | 🟢 苹果 |

### ItemEffectType（道具使用效果类型） {#todev-itemeffecttype}

道具使用效果类型：`Use` 直接使用、`Food` 食物、`Projectile` 投掷物，以及 `No_Charge` / `Inter_Charge` / `After_Charge` / `Auto_Charge` 四种蓄力方式。`Max` 是类型数量上限哨兵，不能作为效果使用；常量值为 `ItemEffect_*` 标识，不要与数值型枚举混用。

??? note "常量表（8 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `After_Charge` | `ItemEffect_After_Charge` | 🔵 蓄力后触发 |
    | `Auto_Charge` | `ItemEffect_Auto_Charge` | 🔵 自动蓄力 |
    | `Food` | `ItemEffect_Food` | 🔵 食物 |
    | `Inter_Charge` | `ItemEffect_Inter_Charge` | 🔵 可中断蓄力 |
    | `Max` | `ItemEffect_Max` | 🔵 类型数量上限 |
    | `No_Charge` | `ItemEffect_No_Charge` | 🔵 无蓄力 |
    | `Projectile` | `ItemEffect_Projectile` | 🔵 投掷物 |
    | `Use` | `ItemEffect_Use` | 🔵 使用 |

### ObjectEvent（组件事件） {#todev-objectevent}

组件事件（`componentdef.lua` 的 `ObjectEvent`，同样由 `ToDevEnum` 导出）。组件脚本用 `ObjectEvent.Xxx` 注册回调，事件值是 `命名空间.动作` 形式的字符串。

- 与触发器事件 `TriggerEvent` 有大量同名常量（如 `MobBeHurt`），但**所属体系不同**：组件脚本应使用本枚举，触发器/逻辑层使用 `TriggerEvent`。
- `CE_*` 开头的常量是组件生命周期与模型/碰撞/枪械等回调事件。

使用该枚举的接口：

- [`Trigger.Component:AddEvent`](trigger/Component.md#addevent) —— 参数 `event`
- [`Cmp.Component:AddEvent`](component_component.md#addevent) —— 参数 `event`
- [`Cmp.Component:PushEvent`](component_component.md#pushevent) —— 参数 `event`
- [`Cmp.Component:PushEventSync`](component_component.md#pusheventsync) —— 参数 `event`
- [`Cmp.Component:RemoveEvent`](component_component.md#removeevent) —— 参数 `event`
- [`Cmp.GameObject:AddEvent`](component_gameobject.md#addevent) —— 参数 `event`
- [`Cmp.GameObject:RemoveEvent`](component_gameobject.md#removeevent) —— 参数 `event`

??? note "常量表（184 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `ActorAddBuff` | `"Actor.AddBuff"` | 🔵 角色添加 Buff |
    | `ActorAreaIn` | `"Actor.AreaIn"` | 🔵 角色进入区域 |
    | `ActorAreaOut` | `"Actor.AreaOut"` | 🔵 角色离开区域 |
    | `ActorAttack` | `"Object.Attack"` | 🔵 角色攻击 |
    | `ActorAttackHit` | `"Actor.AttackHit"` | 🔵 角色攻击命中 |
    | `ActorBeHurt` | `"Actor.BeHurt"` | 🔵 角色被伤害 |
    | `ActorBeat` | `"Actor.Beat"` | 🔵 角色受击 |
    | `ActorChangeAttr` | `"Actor.ChangeAttr"` | 🔵 角色属性改变 |
    | `ActorChangeMotion` | `"Actor.ChangeMotion"` | 🔵 角色动作改变 |
    | `ActorClickActor` | `"Actor.ClickActor"` | 🔵 角色点击角色 |
    | `ActorCollide` | `"Actor.Collide.Begin"` | 🔵 角色碰撞 |
    | `ActorCreate` | `"Actor.Create"` | 🔵 角色创建 |
    | `ActorDamage` | `"Actor.Damage"` | 🔵 角色受到伤害 |
    | `ActorDie` | `"Actor.Die"` | 🔵 角色死亡 |
    | `ActorEnterAOI` | `CE_OnPlayerEnterAOI` | 🔵 角色进入视野 |
    | `ActorPickupActor` | `"Actor.PickupActor"` | 🔵 角色拾取角色 |
    | `ActorProjectileHit` | `"Actor.Projectile.Hit"` | 🔵 角色投掷物命中 |
    | `ActorRClickUp` | `CE_OnRMouseUp` | 🔵 角色右键抬起 |
    | `ActorRemoveBuff` | `"Actor.RemoveBuff"` | 🔵 角色移除 Buff |
    | `BlockAdd` | `CE_OnBlockAdd` | 🔵 方块添加 |
    | `BlockBeTouched` | `"Block.BeTouched"` | 🔵 方块被触摸 |
    | `BlockChangeColor` | `CE_OnChangeColor` | 🔵 方块颜色变化 |
    | `BlockChangeDir` | `"Block.BlockChangeDir"` | 🔵 方块改变朝向 |
    | `BlockClicked` | `CE_OnBlockClicked` | 🔵 方块被点击 |
    | `BlockContainerChange` | `CE_OnContainerChange` | 🔵 方块容器内容变化 |
    | `BlockContainerPutIn` | `CE_OnContainerPutIn` | 🔵 方块容器放入道具 |
    | `BlockContainerTakeOut` | `CE_OnContainerTakeOut` | 🔵 方块容器取出道具 |
    | `BlockDestroy` | `CE_OnBlockDestroyBy` | 🔵 方块被破坏 |
    | `BlockDigBegin` | `CE_OnBlockDigBegin` | 🔵 方块开始挖掘 |
    | `BlockDigCancel` | `CE_OnBlockDigCancel` | 🔵 方块取消挖掘 |
    | `BlockDigEnd` | `CE_OnBlockDigEnd` | 🔵 方块挖掘结束 |
    | `BlockPlaceBy` | `CE_OnBlockPlaceBy` | 🔵 方块被放置 |
    | `BlockRemove` | `CE_OnBlockRemove` | 🔵 方块移除 |
    | `CanPlayerPickUpItem` | `"Player.CanPlayerPickUpItem"` | 🔵 玩家可拾取道具判定 |
    | `CaptureAndUploadScreenshot` | `"Game.CaptureAndUploadScreenshot"` | 🔵 截图并上传 |
    | `DeveloperBuyItem` | `"Developer.BuyItem"` | 🔵 开发者商店购买道具 |
    | `EntityCreate` | `"Entity.Create"` | 🔵 实体创建 |
    | `EquipItemEvent` | `"Player.EquipItemEvent"` | 🔵 装备道具事件 |
    | `InteractBlock2Place` | `"Player.InteractBlock2Place"` | 🔵 交互方块放置 |
    | `ItemAddDuration` | `"Item.AddDuration"` | 🔵 道具增加耐久 |
    | `MobAddBuff` | `"Actor.AddBuff"` | 🔵 生物添加 Buff |
    | `MobAreaIn` | `"Actor.AreaIn"` | 🔵 生物进入区域 |
    | `MobAreaOut` | `"Actor.AreaOut"` | 🔵 生物离开区域 |
    | `MobAttack` | `"Actor.Attack"` | 🔵 生物攻击 |
    | `MobAttackHit` | `"Actor.AttackHit"` | 🔵 生物攻击命中 |
    | `MobAttrStateChange` | `"Mob.AttrStateChange"` | 🔵 生物属性状态变化 |
    | `MobBeClick` | `"Actor.ClickActor"` | 🔵 生物被点击 |
    | `MobBeHurt` | `"Actor.BeHurt"` | 🔵 生物被伤害 |
    | `MobBeInteract` | `"Mob.BeInteract"` | 🔵 生物被交互 |
    | `MobBeat` | `"Actor.Beat"` | 🔵 生物受击 |
    | `MobChangeAttr` | `"Actor.ChangeAttr"` | 🔵 生物属性改变 |
    | `MobChangeMotion` | `"Actor.ChangeMotion"` | 🔵 生物动作改变 |
    | `MobCollide` | `"Actor.Collide.Begin"` | 🔵 生物碰撞 |
    | `MobCreate` | `"Actor.Create"` | 🔵 生物创建 |
    | `MobDamage` | `"Actor.Damage"` | 🔵 生物受到伤害 |
    | `MobDie` | `"Actor.Die"` | 🔵 生物死亡 |
    | `MobDismountActor` | `"Actor.DismountActor"` | 🔵 生物下坐骑 |
    | `MobMotionStateChange` | `"Mob.MotionStateChange"` | 🔵 生物动作状态变化 |
    | `MobMountActor` | `"Actor.MountActor"` | 🔵 生物骑乘角色 |
    | `MobProjectileHit` | `"Actor.Projectile.Hit"` | 🔵 生物投掷物命中 |
    | `MobRClickUp` | `CE_OnRMouseUp` | 🔵 生物右键抬起 |
    | `MobRemoveBuff` | `"Actor.RemoveBuff"` | 🔵 生物移除 Buff |
    | `MobUseItem` | `"Actor.UseItem"` | 🔵 生物使用道具 |
    | `MouseEvent` | `CE_OnMouseEvent` | 🔵 鼠标事件 |
    | `ObjBeTouched` | `"Obj.BeTouched"` | 🔵 对象被触摸 |
    | `ObjectAddBuff` | `"ObjectAddBuff"` | 🔵 对象添加 Buff |
    | `ObjectAttack` | `"ObjectAttack"` | 🔵 对象攻击 |
    | `ObjectAttackHit` | `"ObjectAttackHit"` | 🔵 对象攻击命中 |
    | `ObjectAttrStateChange` | `"ObjectAttrStateChange"` | 🔵 对象属性状态变化 |
    | `ObjectBeClick` | `"Actor.ClickActor"` | 🔵 对象被点击 |
    | `ObjectBeHurt` | `"ObjectBeHurt"` | 🔵 对象被伤害 |
    | `ObjectChangeAttr` | `"ObjectChangeAttr"` | 🔵 对象属性改变 |
    | `ObjectCollide` | `"ObjectCollide"` | 🔵 对象碰撞 |
    | `ObjectCollideByAreaObj` | `"Object.CollideAreaObj"` | 🔵 对象被区域对象碰撞 |
    | `ObjectCollideByDropItem` | `"Object.CollideDropItem"` | 🔵 对象被掉落物碰撞 |
    | `ObjectCollideByEntity` | `"Object.CollideEntity"` | 🔵 对象被实体碰撞 |
    | `ObjectCollideByMissile` | `"Object.CollideMissile"` | 🔵 对象被抛射物碰撞 |
    | `ObjectCollideByMob` | `"Object.CollideMob"` | 🔵 对象被生物碰撞 |
    | `ObjectCollideByPlayer` | `"Object.CollidePlayer"` | 🔵 对象被玩家碰撞 |
    | `ObjectDamage` | `"ObjectDamage"` | 🔵 对象受到伤害 |
    | `ObjectDefeat` | `"ObjectDefeat"` | 🔵 对象被击败 |
    | `ObjectDie` | `"ObjectDie"` | 🔵 对象死亡 |
    | `ObjectDismountActor` | `"ObjectDismountActor"` | 🔵 对象下坐骑 |
    | `ObjectMotionStateChange` | `"ObjectMotionStateChange"` | 🔵 对象动作状态变化 |
    | `ObjectMotionStateChangeEnd` | `"ObjectMotionStateChangeEnd"` | 🔵 对象动作状态变化结束 |
    | `ObjectMountActor` | `"ObjectMountActor"` | 🔵 对象骑乘角色 |
    | `ObjectPlayAnim` | `"Actor.PlayAnim"` | 🔵 对象播放动画 |
    | `ObjectRemoveBuff` | `"ObjectRemoveBuff"` | 🔵 对象移除 Buff |
    | `OnBeDeadlyHurt` | `CE_OnObjDeadlyHurt` | 🔵 受到致命伤害 |
    | `OnBeforeLeaveWorld` | `CE_OnBeforeLeaveWorld` | 🔵 离开世界前 |
    | `OnBlockAdd` | `CE_OnBlockAdd` | 🔵 方块添加 |
    | `OnBlockDestroy` | `CE_OnBlockDestroyBy` | 🔵 方块被破坏 |
    | `OnBlockPlaceBy` | `CE_OnBlockPlaceBy` | 🔵 方块被放置 |
    | `OnBlockRemove` | `CE_OnBlockRemove` | 🔵 方块移除 |
    | `OnCollide` | `CE_OnCollide` | 🔵 碰撞 |
    | `OnCollideBegin` | `CE_OnCollideBegin` | 🔵 碰撞开始 |
    | `OnCollideEnd` | `CE_OnCollideEnd` | 🔵 碰撞结束 |
    | `OnEnterWorld` | `CE_OnEnterWorld` | 🔵 进入世界 |
    | `OnInteract` | `CE_OnInteract` | 🔵 交互 |
    | `OnInteractLowPriority` | `CE_OnInteractLowPriority` | 🔵 低优先级交互 |
    | `OnLeaveWorld` | `CE_OnLeaveWorld` | 🔵 离开世界 |
    | `OnMatInited` | `CE_MatInited` | 🔵 材质初始化完成 |
    | `OnModelChange` | `CE_ModelChange` | 🔵 模型变化 |
    | `OnNotify` | `CE_OnNotify` | 🔵 收到通知 |
    | `OnPropertyChange` | `"OnPropertyChange"` | 🔵 属性变化 |
    | `OnSoundAction` | `CE_SoundChange` | 🔵 音效变化 |
    | `OnTame` | `CE_OnTame` | 🔵 驯服 |
    | `OnThrowActor` | `CE_OnThrowActor` | 🔵 投掷角色 |
    | `PayMapShopOrder` | `"Game.PayMapShopOrder"` | 🔵 地图商店订单支付 |
    | `PlayerAddBuff` | `"Player.AddBuff"` | 🔵 玩家添加 Buff |
    | `PlayerAddItem` | `"Player.AddItem"` | 🔵 玩家获得道具 |
    | `PlayerAreaIn` | `"Player.AreaIn"` | 🔵 玩家进入区域 |
    | `PlayerAreaOut` | `"Player.AreaOut"` | 🔵 玩家离开区域 |
    | `PlayerArmEntryMsg` | `"Player.ArmEntryMsg"` | 🔵 玩家持械进入消息 |
    | `PlayerAttack` | `"Player.Attack"` | 🔵 玩家攻击 |
    | `PlayerAttackHit` | `"Player.AttackHit"` | 🔵 玩家攻击命中 |
    | `PlayerAttrStateChange` | `"Player.AttrStateChange"` | 🔵 玩家属性状态变化 |
    | `PlayerBackPackAddItem` | `"Player.BackPackAddItem"` | 🔵 玩家背包添加道具 |
    | `PlayerBackPackChange` | `"Player.BackPackChange"` | 🔵 玩家背包变化 |
    | `PlayerBackPackRemItem` | `"Player.BackPackRemItem"` | 🔵 玩家背包移除道具 |
    | `PlayerBeHurt` | `"Player.BeHurt"` | 🔵 玩家被伤害 |
    | `PlayerChangeAttr` | `"Player.ChangeAttr"` | 🔵 玩家属性改变 |
    | `PlayerChangeCoin` | `"Player.ChangeCoin"` | 🔵 玩家货币变化 |
    | `PlayerChargeItemBegin` | `"Player.ChargeItem.Begin"` | 🔵 玩家开始蓄力道具 |
    | `PlayerChargeItemEnd` | `"Player.ChargeItem.End"` | 🔵 玩家蓄力道具结束 |
    | `PlayerClickActor` | `"Player.ClickActor"` | 🔵 玩家点击角色 |
    | `PlayerClickBlock` | `"Player.ClickBlock"` | 🔵 玩家点击方块 |
    | `PlayerClickDropItem` | `"Player.ClickDropItem"` | 🔵 玩家点击掉落物 |
    | `PlayerClickEntity` | `"Player.ClickEntity"` | 🔵 玩家点击实体 |
    | `PlayerClickMob` | `"Player.ClickMob"` | 🔵 玩家点击生物 |
    | `PlayerClickPlayer` | `"Player.ClickPlayer"` | 🔵 玩家点击玩家 |
    | `PlayerClickProjectile` | `"Player.ClickProjectile"` | 🔵 玩家点击投掷物 |
    | `PlayerCollide` | `"Player.Collide.Begin"` | 🔵 玩家碰撞 |
    | `PlayerConsumeItem` | `"Player.ConsumeItem"` | 🔵 玩家消耗道具 |
    | `PlayerDamageActor` | `"Player.DamageActor"` | 🔵 玩家伤害角色 |
    | `PlayerDefeat` | `"Game.AnyPlayer.Defeat"` | 🔵 玩家失败 |
    | `PlayerDefeatActor` | `"Player.DefeatActor"` | 🔵 玩家击败角色 |
    | `PlayerDestroyBlock` | `"Player.PlayerDestroyBlock"` | 🔵 玩家破坏方块 |
    | `PlayerDie` | `"Player.Die"` | 🔵 玩家死亡 |
    | `PlayerDiscardItem` | `"Player.DiscardItem"` | 🔵 玩家丢弃道具 |
    | `PlayerDismountActor` | `"Player.DismountActor"` | 🔵 玩家下坐骑 |
    | `PlayerDodge` | `CE_OnPlayerDodge` | 🔵 玩家闪避 |
    | `PlayerEnterGame` | `"Game.AnyPlayer.EnterGame"` | 🔵 玩家进入游戏 |
    | `PlayerEquipAddItem` | `"Player.EquipAddItem"` | 🔵 玩家装备栏添加道具 |
    | `PlayerEquipChange` | `"Player.EquipChange"` | 🔵 玩家装备变化 |
    | `PlayerEquipOff` | `"Player.EquipOff"` | 🔵 玩家卸下装备 |
    | `PlayerEquipOn` | `"Player.EquipOn"` | 🔵 玩家穿戴装备 |
    | `PlayerEquipRemItem` | `"Player.EquipRemItem"` | 🔵 玩家装备栏移除道具 |
    | `PlayerFire` | `CE_OnPlayerFire` | 🔵 玩家开火 |
    | `PlayerFireBefore` | `CE_OnPlayerFireBefore` | 🔵 玩家开火前 |
    | `PlayerGunRecovering` | `CE_OnPlayerRecovering` | 🔵 枪械后坐恢复中 |
    | `PlayerGunRecoveryCD` | `CE_OnPlayerRecoveryCD` | 🔵 枪械后坐恢复冷却 |
    | `PlayerHeadShot` | `CE_OnPlayerHeadShot` | 🔵 玩家爆头 |
    | `PlayerInputContent` | `"Player.InputContent"` | 🔵 玩家输入内容 |
    | `PlayerInputKeyClick` | `"Player.InputKeyClick"` | 🔵 玩家按键点击 |
    | `PlayerInputKeyDown` | `"Player.InputKeyDown"` | 🔵 玩家按键按下 |
    | `PlayerInputKeyOnPress` | `"Player.InputKeyOnPress"` | 🔵 玩家按键按住 |
    | `PlayerInputKeyUp` | `"Player.InputKeyUp"` | 🔵 玩家按键抬起 |
    | `PlayerInvateFriend` | `"Player.InvateFriend"` | 🔵 玩家邀请好友 |
    | `PlayerLeaveGame` | `"Game.AnyPlayer.LeaveGame"` | 🔵 玩家离开游戏 |
    | `PlayerLevelModelUpgrade` | `"Player.LevelModelUpgrade"` | 🔵 玩家等级模型升级 |
    | `PlayerMotionStateChange` | `"Player.MotionStateChange"` | 🔵 玩家动作状态变化 |
    | `PlayerMotionStateChangeEnd` | `"Player.MotionStateChangeEnd"` | 🔵 玩家动作状态变化结束 |
    | `PlayerMountActor` | `"Player.MountActor"` | 🔵 玩家骑乘角色 |
    | `PlayerMoveOneBlockSize` | `"Player.MoveOneBlockSize"` | 🔵 玩家移动一格 |
    | `PlayerNewInputContent` | `"Player.NewInputContent"` | 🔵 玩家新输入内容 |
    | `PlayerPickUpItem` | `"Player.PickUpItem"` | 🔵 玩家拾取道具 |
    | `PlayerPlayAction` | `"Player.PlayAction"` | 🔵 玩家播放动作 |
    | `PlayerReload` | `CE_OnPlayerReload` | 🔵 玩家换弹 |
    | `PlayerRemoveBuff` | `"Player.RemoveBuff"` | 🔵 玩家移除 Buff |
    | `PlayerRevive` | `"Player.Revive"` | 🔵 玩家复活 |
    | `PlayerSelectShortcut` | `"Player.SelectShortcut"` | 🔵 玩家切换快捷栏 |
    | `PlayerShortcutAddItem` | `"Player.ShortcutAddItem"` | 🔵 玩家快捷栏添加道具 |
    | `PlayerShortcutChange` | `"Player.ShortcutChange"` | 🔵 玩家快捷栏变化 |
    | `PlayerShortcutRemItem` | `"Player.ShortcutRemItem"` | 🔵 玩家快捷栏移除道具 |
    | `PlayerSkillTriggerInput` | `"Player.SkillTriggerInput"` | 🔵 玩家技能触发输入 |
    | `PlayerTouchBlock` | `"Player.TouchBlock"` | 🔵 玩家触摸方块 |
    | `PlayerTouchObj` | `"Player.TouchObj"` | 🔵 玩家触摸对象 |
    | `PlayerUseGiftPack` | `"Player.UseGiftPack"` | 🔵 玩家使用礼包 |
    | `PlayerUseItem` | `"Player.UseItem"` | 🔵 玩家使用道具 |
    | `PlayerVictory` | `"Game.AnyPlayer.Victory"` | 🔵 玩家胜利 |
    | `UIEquitChange` | `CE_OnEquipChange` | 🔵 界面装备变化 |
    | `UIGridChange` | `CE_OnGridChange` | 🔵 界面格子变化 |
    | `UseItemScriptEvent` | `"Player.UseItemScriptEvent"` | 🔵 使用道具脚本事件 |

### TriggerEvent（触发器事件） {#todev-triggerevent}

触发器事件。事件值为 `对象.动作` 形式的字符串，用于触发器与逻辑层注册监听。与组件事件 `ObjectEvent` 有大量同名常量，但注册入口不同，组件脚本请使用 `ObjectEvent`。

历史别名较多（`Mob*` 与 `Actor*` 常指向同一事件字符串，如 `MobBeHurt` 与 `ActorBeHurt`），按事件字符串去重时会重复，比较时以字符串为准。

使用该枚举的接口：

- [`Cmp.Component:AddTriggerEvent`](component_component.md#addtriggerevent) —— 参数 `event`
- [`Cmp.Component:RemoveTriggerEvent`](component_component.md#removetriggerevent) —— 参数 `event`
- [`Cmp.GameObject:RemoveTriggerEvent`](component_gameobject.md#removetriggerevent) —— 参数 `event`

??? note "常量表（260 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `ActorAddBuff` | `"Actor.AddBuff"` | 🔵 角色添加 Buff |
    | `ActorAreaIn` | `"Actor.AreaIn"` | 🔵 角色进入区域 |
    | `ActorAreaOut` | `"Actor.AreaOut"` | 🔵 角色离开区域 |
    | `ActorAttack` | `"Object.Attack"` | 🔵 角色攻击 |
    | `ActorAttackHit` | `"Actor.AttackHit"` | 🔵 角色攻击命中 |
    | `ActorBeHurt` | `"Actor.BeHurt"` | 🔵 角色被伤害 |
    | `ActorBeat` | `"Actor.Beat"` | 🔵 角色受击 |
    | `ActorChangeAttr` | `"Actor.ChangeAttr"` | 🔵 角色属性改变 |
    | `ActorChangeMotion` | `"Actor.ChangeMotion"` | 🔵 角色动作改变 |
    | `ActorClickActor` | `"Actor.ClickActor"` | 🔵 角色点击角色 |
    | `ActorCollide` | `"Actor.Collide.Begin"` | 🔵 角色碰撞 |
    | `ActorCreate` | `"Actor.Create"` | 🔵 角色创建 |
    | `ActorDamage` | `"Actor.Damage"` | 🔵 角色受到伤害 |
    | `ActorDie` | `"Actor.Die"` | 🔵 角色死亡 |
    | `ActorPickupActor` | `"Actor.PickupActor"` | 🔵 角色拾取角色 |
    | `ActorProjectileHit` | `"Actor.Projectile.Hit"` | 🔵 角色投掷物命中 |
    | `ActorRemoveBuff` | `"Actor.RemoveBuff"` | 🔵 角色移除 Buff |
    | `AreaObjAreaIn` | `"AreaObj.AreaIn"` | 🔵 区域对象进入区域 |
    | `AreaObjAreaOut` | `"AreaObj.AreaOut"` | 🔵 区域对象离开区域 |
    | `AreaObjCollideToAreaObj` | `"AreaObj.CollideAreaObj"` | 🔵 区域对象碰撞区域对象 |
    | `AreaObjCollideToDropItem` | `"AreaObj.CollideDropItem"` | 🔵 区域对象碰撞掉落物 |
    | `AreaObjCollideToEntity` | `"AreaObj.CollideEntity"` | 🔵 区域对象碰撞实体 |
    | `AreaObjCollideToMissile` | `"AreaObj.CollideMissile"` | 🔵 区域对象碰撞抛射物 |
    | `AreaObjCollideToMob` | `"AreaObj.CollideMob"` | 🔵 区域对象碰撞生物 |
    | `AreaObjCollideToPlayer` | `"AreaObj.CollidePlayer"` | 🔵 区域对象碰撞玩家 |
    | `AreaObjCreate` | `"AreaObj.Create"` | 🔵 区域对象创建 |
    | `AtorPlayAnim` | `"Ator.PlayAnim"` | 🔵 角色播放动画 |
    | `BackpackItemChange` | `"Backpack.ItemChange"` | 🔵 背包道具变化 |
    | `BackpackItemPutIn` | `"Backpack.ItemPutIn"` | 🔵 背包放入道具 |
    | `BackpackItemTakeOut` | `"Backpack.ItemTakeOut"` | 🔵 背包取出道具 |
    | `BiomeActorSpawn` | `"Biome.ActorSpawn"` | 🔵 群系角色生成 |
    | `BlockAdd` | `"Block.Add"` | 🔵 方块添加 |
    | `BlockBeTouched` | `"Block.BeTouched"` | 🔵 方块被触摸 |
    | `BlockChangeColor` | `"Block.ChangeColor"` | 🔵 方块颜色变化 |
    | `BlockChangeDir` | `"Block.BlockChangeDir"` | 🔵 方块改变朝向 |
    | `BlockChunkExtraBuild` | `"Block.Chunk.ExtraBuild"` | 🔵 区块额外建造 |
    | `BlockContainerChange` | `"Backpack.ItemChange"` | 🔵 方块容器内容变化 |
    | `BlockContainerPutIn` | `"Backpack.ItemPutIn"` | 🔵 方块容器放入道具 |
    | `BlockContainerTakeOut` | `"Backpack.ItemTakeOut"` | 🔵 方块容器取出道具 |
    | `BlockDestroyBy` | `"Block.DestroyBy"` | 🔵 方块被破坏 |
    | `BlockDigBegin` | `"Block.Dig.Begin"` | 🔵 方块开始挖掘 |
    | `BlockDigCancel` | `"Block.Dig.Cancel"` | 🔵 方块取消挖掘 |
    | `BlockDigEnd` | `"Block.Dig.End"` | 🔵 方块挖掘结束 |
    | `BlockDropModReward` | `"Block.DropModReward"` | 🔵 方块掉落插件奖励 |
    | `BlockPlaceBy` | `"Block.PlaceBy"` | 🔵 方块被放置 |
    | `BlockRemove` | `"Block.Remove"` | 🔵 方块移除 |
    | `BlockTrigger` | `"Block.Trigger"` | 🔵 方块被触发 |
    | `BluePrintBuildBegin` | `"BluePrint.BuildBegin"` | 🔵 蓝图开始建造 |
    | `BuildActorSpawn` | `"Build.ActorSpawn"` | 🔵 建造角色生成 |
    | `BuildBaseActorSpawn` | `"Build.BaseActorSpawn"` | 🔵 建造基地角色生成 |
    | `BuildBaseZombieSpawn` | `"Build.BaseZombieSpawn"` | 🔵 建造基地僵尸生成 |
    | `BuildPlace` | `"Build.Place"` | 🔵 建造放置 |
    | `BuildReport` | `"Build.Report"` | 🔵 建造上报 |
    | `BuildZombieSpawn` | `"Build.ZombieSpawn"` | 🔵 建造僵尸生成 |
    | `CaptureAndUploadScreenshot` | `"Game.CaptureAndUploadScreenshot"` | 🔵 截图并上传 |
    | `CheckSummoner` | `"Summoner.CheckSummoner"` | 🔵 召唤物检查 |
    | `CityReport` | `"City.Report"` | 🔵 城池上报 |
    | `ComputerSendOrderEvent` | `"Computer.SendOrderEvent"` | 🔵 计算机发送指令事件 |
    | `CraftEnd` | `"Craft.end"` | 🔵 合成结束 |
    | `DeveloperBuyItem` | `"Developer.BuyItem"` | 🔵 开发者商店购买道具 |
    | `DropItemAreaIn` | `"DropItem.AreaIn"` | 🔵 掉落物进入区域 |
    | `DropItemAreaOut` | `"DropItem.AreaOut"` | 🔵 掉落物离开区域 |
    | `DropItemCollideToAreaObj` | `"DropItem.CollideAreaObj"` | 🔵 掉落物碰撞区域对象 |
    | `DropItemCollideToDropItem` | `"DropItem.CollideDropItem"` | 🔵 掉落物碰撞掉落物 |
    | `DropItemCollideToEntity` | `"DropItem.CollideEntity"` | 🔵 掉落物碰撞实体 |
    | `DropItemCollideToMissile` | `"DropItem.CollideMissile"` | 🔵 掉落物碰撞抛射物 |
    | `DropItemCollideToMob` | `"DropItem.CollideMob"` | 🔵 掉落物碰撞生物 |
    | `DropItemCollideToPlayer` | `"DropItem.CollidePlayer"` | 🔵 掉落物碰撞玩家 |
    | `DropItemPickup` | `"DropItem.Pickup"` | 🔵 掉落物被拾取 |
    | `EntityAreaIn` | `"Entity.AreaIn"` | 🔵 实体进入区域 |
    | `EntityAreaOut` | `"Entity.AreaOut"` | 🔵 实体离开区域 |
    | `EntityCollideToAreaObj` | `"Entity.CollideAreaObj"` | 🔵 实体碰撞区域对象 |
    | `EntityCollideToDropItem` | `"Entity.CollideDropItem"` | 🔵 实体碰撞掉落物 |
    | `EntityCollideToEntity` | `"Entity.CollideEntity"` | 🔵 实体碰撞实体 |
    | `EntityCollideToMissile` | `"Entity.CollideMissile"` | 🔵 实体碰撞抛射物 |
    | `EntityCollideToMob` | `"Entity.CollideMob"` | 🔵 实体碰撞生物 |
    | `EntityCollideToPlayer` | `"Entity.CollidePlayer"` | 🔵 实体碰撞玩家 |
    | `EntityCreate` | `"Entity.Create"` | 🔵 实体创建 |
    | `FurnaceBegin` | `"Furnace.begin"` | 🔵 熔炉开始 |
    | `FurnaceEnd` | `"Furnace.end"` | 🔵 熔炉结束 |
    | `GameAnyPlayerDefeat` | `"Game.AnyPlayer.Defeat"` | 🔵 任意玩家失败 |
    | `GameAnyPlayerEnterGame` | `"Game.AnyPlayer.EnterGame"` | 🔵 任意玩家进入游戏 |
    | `GameAnyPlayerLeaveGame` | `"Game.AnyPlayer.LeaveGame"` | 🔵 任意玩家离开游戏 |
    | `GameAnyPlayerVictory` | `"Game.AnyPlayer.Victory"` | 🔵 任意玩家胜利 |
    | `GameHour` | `"Game.Hour"` | 🔵 游戏整点 |
    | `GameStart` | `"GameStart"` | 🔵 游戏开始 |
    | `GroupWeatherChanged` | `"GroupWeather.Changed"` | 🔵 天气组变化 |
    | `ItemAddDuration` | `"Item.AddDuration"` | 🔵 道具增加耐久 |
    | `ItemCreate` | `"Item.Create"` | 🔵 道具创建 |
    | `ItemDamage` | `"Item.Damage"` | 🔵 道具耐久减少 |
    | `ItemDestroy` | `"Item.Destroy"` | 🔵 道具销毁 |
    | `ItemDisappear` | `"Item.Disappear"` | 🔵 道具消失 |
    | `ItemDiscardItem` | `"Item.DiscardItem"` | 🔵 道具被丢弃 |
    | `ItemExpend` | `"Item.expend"` | 🔵 道具消耗 |
    | `ItemPickup` | `"Item.Pickup"` | 🔵 道具被拾取 |
    | `ItemTipsOpen` | `"ItemTips.Open"` | 🔵 道具提示打开 |
    | `MainTaskCheck` | `"MainTask.Check"` | 🔵 主线任务检查 |
    | `MainTaskGain` | `"MainTask.Gain"` | 🔵 主线任务达成 |
    | `MiniMapIconClick` | `"MiniMapIconClick"` | 🔵 小地图图标点击 |
    | `MinitimerChange` | `"minitimer.change"` | 🔵 小计时器变化 |
    | `MissileAreaIn` | `"Missile.AreaIn"` | 🔵 抛射物进入区域 |
    | `MissileAreaOut` | `"Missile.AreaOut"` | 🔵 抛射物离开区域 |
    | `MissileCollideToAreaObj` | `"Missile.CollideAreaObj"` | 🔵 抛射物碰撞区域对象 |
    | `MissileCollideToDropItem` | `"Missile.CollideDropItem"` | 🔵 抛射物碰撞掉落物 |
    | `MissileCollideToEntity` | `"Missile.CollideEntity"` | 🔵 抛射物碰撞实体 |
    | `MissileCollideToMissile` | `"Missile.CollideMissile"` | 🔵 抛射物碰撞抛射物 |
    | `MissileCollideToMob` | `"Missile.CollideMob"` | 🔵 抛射物碰撞生物 |
    | `MissileCollideToPlayer` | `"Missile.CollidePlayer"` | 🔵 抛射物碰撞玩家 |
    | `MissileCreate` | `"Missile.Create"` | 🔵 抛射物创建 |
    | `MobAddBuff` | `"Actor.AddBuff"` | 🔵 生物添加 Buff |
    | `MobAreaIn` | `"Actor.AreaIn"` | 🔵 生物进入区域 |
    | `MobAreaOut` | `"Actor.AreaOut"` | 🔵 生物离开区域 |
    | `MobAttack` | `"Actor.Attack"` | 🔵 生物攻击 |
    | `MobAttackHit` | `"Actor.AttackHit"` | 🔵 生物攻击命中 |
    | `MobAttrStateChange` | `"Mob.AttrStateChange"` | 🔵 生物属性状态变化 |
    | `MobBeClick` | `"Actor.ClickActor"` | 🔵 生物被点击 |
    | `MobBeHurt` | `"Actor.BeHurt"` | 🔵 生物被伤害 |
    | `MobBeInteract` | `"Mob.BeInteract"` | 🔵 生物被交互 |
    | `MobBeat` | `"Actor.Beat"` | 🔵 生物受击 |
    | `MobChangeAttr` | `"Actor.ChangeAttr"` | 🔵 生物属性改变 |
    | `MobChangeMotion` | `"Actor.ChangeMotion"` | 🔵 生物动作改变 |
    | `MobCollide` | `"Actor.Collide.Begin"` | 🔵 生物碰撞 |
    | `MobCollideToAreaObj` | `"Mob.CollideAreaObj"` | 🔵 生物碰撞区域对象 |
    | `MobCollideToDropItem` | `"Mob.CollideDropItem"` | 🔵 生物碰撞掉落物 |
    | `MobCollideToEntity` | `"Mob.CollideEntity"` | 🔵 生物碰撞实体 |
    | `MobCollideToMissile` | `"Mob.CollideMissile"` | 🔵 生物碰撞抛射物 |
    | `MobCollideToMob` | `"Mob.CollideMob"` | 🔵 生物碰撞生物 |
    | `MobCollideToPlayer` | `"Mob.CollidePlayer"` | 🔵 生物碰撞玩家 |
    | `MobCreate` | `"Actor.Create"` | 🔵 生物创建 |
    | `MobDamage` | `"Actor.Damage"` | 🔵 生物受到伤害 |
    | `MobDie` | `"Actor.Die"` | 🔵 生物死亡 |
    | `MobDismountActor` | `"Actor.DismountActor"` | 🔵 生物下坐骑 |
    | `MobModelChange` | `"Mob.ModelChange"` | 🔵 生物模型改变 |
    | `MobMotionStateChange` | `"Mob.MotionStateChange"` | 🔵 生物动作状态变化 |
    | `MobMountActor` | `"Actor.MountActor"` | 🔵 生物骑乘角色 |
    | `MobProjectileHit` | `"Actor.Projectile.Hit"` | 🔵 生物投掷物命中 |
    | `MobRemoveBuff` | `"Actor.RemoveBuff"` | 🔵 生物移除 Buff |
    | `ObjBeTouched` | `"Obj.BeTouched"` | 🔵 对象被触摸 |
    | `ObsBluePrintBuildBegin` | `"ObsBluePrint.BuildBegin"` | 🔵 个人蓝图开始建造 |
    | `ObsBluePrintBuildEnd` | `"ObsBluePrint.BuildEnd"` | 🔵 个人蓝图建造结束 |
    | `ObsBluePrintLoaded` | `"ObsBluePrint.Loaded"` | 🔵 个人蓝图加载完成 |
    | `ObsBluePrintUnLoaded` | `"ObsBluePrint.UnLoaded"` | 🔵 个人蓝图卸载 |
    | `ParticleEntityOnCreate` | `"Particle.Entity.OnCreate"` | 🔵 粒子实体创建 |
    | `ParticleItemOnCreate` | `"Particle.Item.OnCreate"` | 🔵 粒子道具创建 |
    | `ParticleMobOnCreate` | `"Particle.Mob.OnCreate"` | 🔵 粒子生物创建 |
    | `ParticleObjectOnCreate` | `"Particle.Object.OnCreate"` | 🔵 粒子对象创建 |
    | `ParticlePlayerOnCreate` | `"Particle.Player.OnCreate"` | 🔵 粒子玩家创建 |
    | `ParticlePosOnCreate` | `"Particle.Pos.OnCreate"` | 🔵 粒子坐标创建 |
    | `ParticleProjectileOnCreate` | `"Particle.Projectile.OnCreate"` | 🔵 粒子投掷物创建 |
    | `PayMapShopOrder` | `"Game.PayMapShopOrder"` | 🔵 地图商店订单支付 |
    | `PlanetCreated` | `"Planet.Created"` | 🔵 星球创建 |
    | `PlayerAddBuff` | `"Player.AddBuff"` | 🔵 玩家添加 Buff |
    | `PlayerAddItem` | `"Player.AddItem"` | 🔵 玩家获得道具 |
    | `PlayerAnimFinish` | `"Player.AnimFinish"` | 🔵 玩家动画播放完成 |
    | `PlayerAreaIn` | `"Player.AreaIn"` | 🔵 玩家进入区域 |
    | `PlayerAreaOut` | `"Player.AreaOut"` | 🔵 玩家离开区域 |
    | `PlayerAttack` | `"Player.Attack"` | 🔵 玩家攻击 |
    | `PlayerAttackHit` | `"Player.AttackHit"` | 🔵 玩家攻击命中 |
    | `PlayerAttrStateChange` | `"Player.AttrStateChange"` | 🔵 玩家属性状态变化 |
    | `PlayerBackPackAddItem` | `"Player.BackPackAddItem"` | 🔵 玩家背包添加道具 |
    | `PlayerBackPackChange` | `"Player.BackPackChange"` | 🔵 玩家背包变化 |
    | `PlayerBackPackRemItem` | `"Player.BackPackRemItem"` | 🔵 玩家背包移除道具 |
    | `PlayerBeHurt` | `"Player.BeHurt"` | 🔵 玩家被伤害 |
    | `PlayerChangeAttr` | `"Player.ChangeAttr"` | 🔵 玩家属性改变 |
    | `PlayerChangeCoin` | `"Player.ChangeCoin"` | 🔵 玩家货币变化 |
    | `PlayerChargeItemBegin` | `"Player.ChargeItem.Begin"` | 🔵 玩家开始蓄力道具 |
    | `PlayerChargeItemEnd` | `"Player.ChargeItem.End"` | 🔵 玩家蓄力道具结束 |
    | `PlayerClickActor` | `"Player.ClickActor"` | 🔵 玩家点击角色 |
    | `PlayerClickBlock` | `"Player.ClickBlock"` | 🔵 玩家点击方块 |
    | `PlayerClickDropItem` | `"Player.ClickDropItem"` | 🔵 玩家点击掉落物 |
    | `PlayerClickEntity` | `"Player.ClickEntity"` | 🔵 玩家点击实体 |
    | `PlayerClickMob` | `"Player.ClickMob"` | 🔵 玩家点击生物 |
    | `PlayerClickPlayer` | `"Player.ClickPlayer"` | 🔵 玩家点击玩家 |
    | `PlayerClickProjectile` | `"Player.ClickProjectile"` | 🔵 玩家点击投掷物 |
    | `PlayerCloseInnerView` | `"Player.CloseInnerView"` | 🔵 玩家关闭内嵌界面 |
    | `PlayerCollide` | `"Player.Collide.Begin"` | 🔵 玩家碰撞 |
    | `PlayerCollideToAreaObj` | `"Player.CollideAreaObj"` | 🔵 玩家碰撞区域对象 |
    | `PlayerCollideToDropItem` | `"Player.CollideDropItem"` | 🔵 玩家碰撞掉落物 |
    | `PlayerCollideToEntity` | `"Player.CollideEntity"` | 🔵 玩家碰撞实体 |
    | `PlayerCollideToMissile` | `"Player.CollideMissile"` | 🔵 玩家碰撞抛射物 |
    | `PlayerCollideToMob` | `"Player.CollideMob"` | 🔵 玩家碰撞生物 |
    | `PlayerCollideToPlayer` | `"Player.CollidePlayer"` | 🔵 玩家碰撞玩家 |
    | `PlayerConsumeItem` | `"Player.ConsumeItem"` | 🔵 玩家消耗道具 |
    | `PlayerDamageActor` | `"Player.DamageActor"` | 🔵 玩家伤害角色 |
    | `PlayerDefeatActor` | `"Player.DefeatActor"` | 🔵 玩家击败角色 |
    | `PlayerDie` | `"Player.Die"` | 🔵 玩家死亡 |
    | `PlayerDiscardItem` | `"Player.DiscardItem"` | 🔵 玩家丢弃道具 |
    | `PlayerDismountActor` | `"Player.DismountActor"` | 🔵 玩家下坐骑 |
    | `PlayerEnterPlanet` | `"Player.EnterPlanet"` | 🔵 玩家进入星球 |
    | `PlayerEquipAddItem` | `"Player.EquipAddItem"` | 🔵 玩家装备栏添加道具 |
    | `PlayerEquipChange` | `"Player.EquipChange"` | 🔵 玩家装备变化 |
    | `PlayerEquipOff` | `"Player.EquipOff"` | 🔵 玩家卸下装备 |
    | `PlayerEquipOn` | `"Player.EquipOn"` | 🔵 玩家穿戴装备 |
    | `PlayerEquipRemItem` | `"Player.EquipRemItem"` | 🔵 玩家装备栏移除道具 |
    | `PlayerGunAction` | `"Player.GunAction"` | 🔵 玩家枪械动作 |
    | `PlayerInputContent` | `"Player.InputContent"` | 🔵 玩家输入内容 |
    | `PlayerInputKeyClick` | `"Player.InputKeyClick"` | 🔵 玩家按键点击 |
    | `PlayerInputKeyDown` | `"Player.InputKeyDown"` | 🔵 玩家按键按下 |
    | `PlayerInputKeyOnPress` | `"Player.InputKeyOnPress"` | 🔵 玩家按键按住 |
    | `PlayerInputKeyUp` | `"Player.InputKeyUp"` | 🔵 玩家按键抬起 |
    | `PlayerInvateFriend` | `"Player.InvateFriend"` | 🔵 玩家邀请好友 |
    | `PlayerLeavePlanet` | `"Player.LeavePlanet"` | 🔵 玩家离开星球 |
    | `PlayerLevelModelUpgrade` | `"Player.LevelModelUpgrade"` | 🔵 玩家等级模型升级 |
    | `PlayerModelChange` | `"Player.ModelChange"` | 🔵 玩家模型改变 |
    | `PlayerMotionStateChange` | `"Player.MotionStateChange"` | 🔵 玩家动作状态变化 |
    | `PlayerMotionStateChangeEnd` | `"Player.MotionStateChangeEnd"` | 🔵 玩家动作状态变化结束 |
    | `PlayerMountActor` | `"Player.MountActor"` | 🔵 玩家骑乘角色 |
    | `PlayerMoveOneBlockSize` | `"Player.MoveOneBlockSize"` | 🔵 玩家移动一格 |
    | `PlayerNewInputContent` | `"Player.NewInputContent"` | 🔵 玩家新输入内容 |
    | `PlayerOpenInnerView` | `"Player.OpenInnerView"` | 🔵 玩家打开内嵌界面 |
    | `PlayerPickUpItem` | `"Player.PickUpItem"` | 🔵 玩家拾取道具 |
    | `PlayerPlayAction` | `"Player.PlayAction"` | 🔵 玩家播放动作 |
    | `PlayerRemoveBuff` | `"Player.RemoveBuff"` | 🔵 玩家移除 Buff |
    | `PlayerRevive` | `"Player.Revive"` | 🔵 玩家复活 |
    | `PlayerSaveSkinSeat` | `"Player.SaveSkinSeat"` | 🔵 玩家保存皮肤座位 |
    | `PlayerSelectShortcut` | `"Player.SelectShortcut"` | 🔵 玩家切换快捷栏 |
    | `PlayerShortcutAddItem` | `"Player.ShortcutAddItem"` | 🔵 玩家快捷栏添加道具 |
    | `PlayerShortcutChange` | `"Player.ShortcutChange"` | 🔵 玩家快捷栏变化 |
    | `PlayerShortcutRemItem` | `"Player.ShortcutRemItem"` | 🔵 玩家快捷栏移除道具 |
    | `PlayerTouchBlock` | `"Player.TouchBlock"` | 🔵 玩家触摸方块 |
    | `PlayerTouchObj` | `"Player.TouchObj"` | 🔵 玩家触摸对象 |
    | `PlayerUseBullet` | `"Player.UseBullet"` | 🟡 玩家使用子弹 |
    | `PlayerUseGiftPack` | `"Player.UseGiftPack"` | 🔵 玩家使用礼包 |
    | `PlayerUseItem` | `"Player.UseItem"` | 🔵 玩家使用道具 |
    | `PlotBegin` | `"Plot.begin"` | 🔵 剧情开始 |
    | `PlotEnd` | `"Plot.end"` | 🔵 剧情结束 |
    | `ProjectileHitAreaObj` | `"Projectile.Hit.AreaObj"` | 🔵 投掷物击中区域对象 |
    | `ProjectileHitBlock` | `"Projectile.Hit.Block"` | 🔵 投掷物击中方块 |
    | `ProjectileHitEntity` | `"Projectile.Hit.Entity"` | 🔵 投掷物击中实体 |
    | `ProjectileHitItem` | `"Projectile.Hit.Item"` | 🔵 投掷物击中道具 |
    | `ProjectileHitMob` | `"Projectile.Hit.Mob"` | 🔵 投掷物击中生物 |
    | `ProjectileHitPlayer` | `"Projectile.Hit.Player"` | 🔵 投掷物击中玩家 |
    | `ProjectileHitProj` | `"Projectile.Hit.Proj"` | 🔵 投掷物击中投掷物 |
    | `QQMusicPlayBegin` | `"QQMusic.PlayBegin"` | 🔵 QQ 音乐开始播放 |
    | `TLEventActorSpawn` | `"TLFrameEvent.ActorSpawn"` | 🔵 时间轴事件角色生成 |
    | `TaskUpdate` | `"Task.Update"` | 🔵 任务更新 |
    | `TeleportMatchRsp` | `"CloudTeleport.MacthRsp"` | 🔵 云传送匹配响应 |
    | `TimelineStart` | `"Timeline.Start"` | 🔵 时间轴开始 |
    | `TimelineStop` | `"Timeline.Stop"` | 🔵 时间轴停止 |
    | `UIBtnClick` | `"UI.Button.Click"` | 🔵 界面按钮点击（旧） |
    | `UIButtonClick` | `"UI.Button.NewClick"` | 🔵 界面按钮点击 |
    | `UIButtonLongPress` | `"UI.Button.LongPress"` | 🔵 界面按钮长按 |
    | `UIButtonTouchBegin` | `"UI.Button.TouchBegin"` | 🔵 界面按钮触摸开始 |
    | `UIButtonTouchEnd` | `"UI.Button.TouchEnd"` | 🔵 界面按钮触摸结束 |
    | `UIContainerActivity` | `"UI.Container.Activity"` | 🔵 界面容器激活 |
    | `UIContainerPress` | `"UI.Container.Press"` | 🔵 界面容器按下 |
    | `UIContainerRelease` | `"UI.Container.Release"` | 🔵 界面容器释放 |
    | `UIGLoader3DLongPress` | `"UI.GLoader3D.LongPress"` | 🔵 3D 装载器长按 |
    | `UIGLoader3DTouchBegin` | `"UI.GLoader3D.TouchBegin"` | 🔵 3D 装载器触摸开始 |
    | `UIGLoader3DTouchClick` | `"UI.GLoader3D.NewClick"` | 🔵 3D 装载器点击 |
    | `UIGLoader3DTouchEnd` | `"UI.GLoader3D.TouchEnd"` | 🔵 3D 装载器触摸结束 |
    | `UIGridClick` | `"UI.Grid.Click"` | 🔵 界面格子点击 |
    | `UIHide` | `"UI.Hide"` | 🔵 界面隐藏 |
    | `UILostFocus` | `"UI.LostFocus"` | 🔵 界面失去焦点 |
    | `UIScrollPaneScrollEnd` | `"UI.ScrollPane.ScrollEnd"` | 🔵 滚动面板滚动结束 |
    | `UIScrollPaneTouchBegin` | `"UI.ScrollPane.TouchBegin"` | 🔵 滚动面板触摸开始 |
    | `UIScrollPaneTouchEnd` | `"UI.ScrollPane.TouchEnd"` | 🔵 滚动面板触摸结束 |
    | `UIShow` | `"UI.Show"` | 🔵 界面显示 |
    | `UISpineComplete` | `"UI.SpineComplete"` | 🔵 界面骨骼动画完成 |
    | `WeatherChanged` | `"Weather.Changed"` | 🔵 天气变化 |

## 二、逻辑层枚举（官方 Wiki 未收录）

逻辑/触发器 VM 使用，全大写命名。来源：`logic/api/worldenum.lua`。

### GAMEMAKER_RULE（玩法规则） {#worldenum-gamemakerrule}

玩法规则 ID，配合 `GameRule:SetGameRuleValue` / `GameRule:GetGameRuleValue` 读写。

- 常量值是**规则序号**，不是规则取值；可填范围由每条规则自身类型决定（开关 → 0/1，数值 → 整数或浮点，选项 → 对应子枚举）。
- `GMRULE_CURTIME`、`GMRULE_WEATHER`、`GMRULE_GRAVITYFACTOR` 等修改后通常需等到下一帧或重新进入玩法才完全生效。
- 序号不连续（如 34 未使用、47–51、53–73 未登记），不要按范围遍历。

被参数使用：`rule`、`ruleid`

使用该枚举的接口：

- [`GameRule:GetGameRuleValue`](services/GameRules.md#getgamerulevalue) —— 参数 `ruleId`
- [`GameRule:SetGameRuleValue`](services/GameRules.md#setgamerulevalue) —— 参数 `ruleId`

??? note "常量表（47 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `GMRULE_CURTIME` | `1` | 🔵 当前时间 |
    | `GMRULE_TIMELOCKED` | `2` | 🔵 锁定时间 |
    | `GMRULE_WEATHER` | `3` | 🔵 天气 |
    | `GMRULE_MAXPLAYERS` | `4` | 🔵 最大玩家数 |
    | `GMRULE_BLOCKDESTROY` | `5` | 🔵 允许破坏方块 |
    | `GMRULE_BLOCKPLACE` | `6` | 🔵 允许放置方块 |
    | `GMRULE_BLOCKUSE` | `7` | 🔵 允许使用方块 |
    | `GMRULE_GRAVITYFACTOR` | `8` | 🔵 重力倍数 |
    | `GMRULE_CAMERA` | `9` | 🔵 视角 |
    | `GMRULE_STARTMODE` | `10` | 🔵 开启方式 |
    | `GMRULE_STARTPLAYERS` | `11` | 🔵 开启需求人数 |
    | `GMRULE_TEAMNUM` | `12` | 🔵 队伍数量 |
    | `GMRULE_ATTACKPLAYER` | `13` | 🔵 攻击模式 |
    | `GMRULE_ENDTIME` | `14` | 🔵 游戏限时 |
    | `GMRULE_ENDSCORE` | `15` | 🔵 分数要求 |
    | `GMRULE_SCORE_KILLPLAYER` | `16` | 🔵 战胜玩家得分 |
    | `GMRULE_SCORE_KILLMOB` | `17` | 🔵 战胜怪物得分 |
    | `GMRULE_SCORE_COLLECTSTAR` | `18` | 🔵 获得星星得分 |
    | `GMRULE_REVIVE_MODE` | `19` | 🔵 重生时间 |
    | `GMRULE_REVIVE_INVULNERABLE` | `20` | 🔵 重生保护 |
    | `GMRULE_DISPLAY_NAME` | `21` | 🔵 名称显示 |
    | `GMRULE_ENDTIME_WINLOSE` | `22` | 🔵 时间耗尽时胜负判定 |
    | `GMRULE_SAVEMODE` | `23` | 🔵 地图重置方式 |
    | `GMRULE_KILLNOTIFY` | `24` | 🔵 击败播报 |
    | `GMRULE_BGMUSICMODE` | `25` | 🔵 玩法退出后的背景音乐处理 |
    | `GMRULE_MOBGEN` | `26` | 🔵 自动生成怪物 |
    | `GMRULE_SPAWNPTMODE` | `27` | 🔵 重生地点 |
    | `GMRULE_MINIMAP_TEAMS` | `28` | 🔵 小地图显示玩家 |
    | `GMRULE_PLAYERDIE_DROPS` | `29` | 🔵 玩家战败后的掉落 |
    | `GMRULE_DISPLAY_SCORE` | `30` | 🔵 显示比分和时间 |
    | `GMRULE_LIFE_NUM` | `31` | 🔵 限制生命数 |
    | `GMRULE_SHOW_SIGHT` | `32` | 🔵 准星显示 |
    | `GMRULE_SCORE_COLORCHANGE` | `33` | 🔵 染色得分 |
    | `GMRULE_GPOISON_SWITCH` | `35` | 🔵 开启污染区 |
    | `GMRULE_GPOISON_SAFE_D0` | `36` | 🔵 初始安全区半径 |
    | `GMRULE_GPOISON_SAFE_T0` | `37` | 🔵 初始安全时间 |
    | `GMRULE_ALLOW_MIDWAYJOIN` | `38` | 🔵 允许中途加入 |
    | `GMRULE_LIFENUM_TEAMSHARE` | `39` | 🔵 队伍共用生命数 |
    | `GMRULE_SET_VIEWMODE` | `40` | 🔵 开启失败观战 |
    | `GMRULE_SET_VIEWTYPE` | `41` | 🔵 观战类型 |
    | `GMRULE_COUNTDOWN` | `42` | 🔵 开局倒计时 |
    | `GMRULE_SCORERESETROUND` | `43` | 🔵 回合模式 |
    | `GMRULE_RESETSCORE` | `44` | 🔵 达到分数后重置位置 |
    | `GMRULE_HURTINTERVAL` | `45` | 🔵 受伤间隔 |
    | `GMRULE_BEHURT` | `46` | 🔵 受击保护 |
    | `GMRULE_ROLESHADOW` | `52` | 🔵 全局阴影 |
    | `GMRULE_DEFENSE_FORMULA` | `74` | 🔵 防御公式 |

### ABSOLUTECAMPTYPE（绝对阵营） {#worldenum-absolutecamptype}

绝对阵营编号。0–6 为无阵营/队伍 1–6，101–103 为中立 NPC 阵营，201/202 为敌对/被动，999 表示任意阵营。数值不连续，勿用范围判断。

??? note "常量表（13 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `NOTEAM` | `0` | 🔵 无阵营 |
    | `TEAM_1` | `1` | 🔵 队伍 1 |
    | `TEAM_2` | `2` | 🔵 队伍 2 |
    | `TEAM_3` | `3` | 🔵 队伍 3 |
    | `TEAM_4` | `4` | 🔵 队伍 4 |
    | `TEAM_5` | `5` | 🔵 队伍 5 |
    | `TEAM_6` | `6` | 🔵 队伍 6 |
    | `TEAM_NPC1` | `101` | 🔵 中立 NPC 阵营 1 |
    | `TEAM_NPC2` | `102` | 🔵 中立 NPC 阵营 2 |
    | `TEAM_NPC3` | `103` | 🔵 中立 NPC 阵营 3 |
    | `ENEMY` | `201` | 🔵 敌对 |
    | `PASSIVE` | `202` | 🔵 被动 |
    | `ANY` | `999` | 🔵 任意阵营 |

### ACTORBODY_EFFECT（生物身体特效） {#worldenum-actorbodyeffect}

生物/角色身上的特效 ID（受击、着火、驯服、情绪等）。注意前缀：`BODYFX_*` 是身体挂点特效，`HUDFX_*` 是屏幕反馈，`TOOLFX_*` 是工具特效。

??? note "常量表（40 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `BODYFX_HURT` | `0` | 🔵 受击 |
    | `BODYFX_FIRE` | `1` | 🔵 着火 |
    | `BODYFX_PORTAL` | `2` | 🔵 传送门 |
    | `BODYFX_ACCUMFIRE` | `3` | 🔵 蓄火 |
    | `BODYFX_DRAGONFIRE` | `4` | 🔵 龙息 |
    | `BODYFX_DRAGONSUMMON` | `5` | 🔵 龙召唤 |
    | `BODYFX_TAME_SUCCEED` | `6` | 🔵 驯服成功 |
    | `BODYFX_TAME_FAILED` | `7` | 🔵 驯服失败 |
    | `BODYFX_TAME_FOOD` | `8` | 🔵 驯服喂食 |
    | `BODYFX_TAME_NOFOOD` | `9` | 🔵 驯服缺少食物 |
    | `BODYFX_AI_NEEDREEDS` | `10` | 🔵 生物需要芦苇 |
    | `BODYFX_FEAR` | `11` | 🔵 恐惧 |
    | `BODYFX_ROLECOLLECT` | `12` | 🔵 角色采集 |
    | `BODYFX_ROLEJUMP` | `13` | 🔵 角色跳跃 |
    | `BODYFX_DEADPROTECT` | `14` | 🔵 死亡保护 |
    | `BODYFX_DRAGONDIE0` | `15` | 🔵 龙死亡（阶段 0） |
    | `BODYFX_DRAGONDIE1` | `16` | 🔵 龙死亡（阶段 1） |
    | `BODYFX_DRAGONDIE2` | `17` | 🔵 龙死亡（阶段 2） |
    | `BODYFX_HORSE_FLY` | `18` | 🔵 坐骑飞行 |
    | `BODYFX_DISAPPEAR` | `19` | 🔵 消失 |
    | `BODYFX_HORSE_BENTENG` | `20` | 🔵 坐骑奔腾 |
    | `BODYFX_DANCE` | `21` | 🔵 跳舞 |
    | `TOOLFX_JETPACK2` | `22` | 🔵 喷气背包特效 |
    | `BODYFX_INTERACTION` | `23` | 🔵 交互 |
    | `HUDFX_HEADSHOT` | `24` | 🔵 爆头提示 |
    | `HUDFX_NORMALSHOT` | `25` | 🔵 普通命中提示 |
    | `BODYFX_MILKING` | `26` | 🔵 挤奶 |
    | `BODYFX_AI_ANGRY` | `27` | 🔵 生物愤怒 |
    | `BODYFX_AI_SLEEP` | `28` | 🔵 生物睡眠 |
    | `BODYFX_TRANSPORT` | `29` | 🔵 运输 |
    | `BODYFX_FORBIDDEN` | `30` | 🔵 禁止 |
    | `BODYFX_CONCEAL` | `31` | 🔵 隐身 |
    | `BODYFX_WEAPON_FIRE` | `32` | 🔵 武器开火 |
    | `BODYFX_DIZZY` | `33` | 🔵 眩晕 |
    | `BODYFX_MAKETROUBLE` | `34` | 🔵 捣乱 |
    | `BODYFX_TRAINMOVE` | `35` | 🔵 列车行驶 |
    | `BODYFX_AI_HUNGRY` | `36` | 🔵 生物饥饿 |
    | `BODYFX_BALL_CHARGE` | `37` | 🔵 球体蓄力 |
    | `BODYFX_BALL_SHOOT_RELEASE` | `38` | 🔵 球体释放 |
    | `BODYFX_ENCH_FALL` | `39` | 🔵 附魔落下 |

### ANIMMODE（动画播放模式） {#worldenum-animmode}

动画播放模式。`ONCE_STOP` 播完停在末帧，`DEFAULT` 交给动画自身配置。脚本环境枚举中的 `AnimMode` 是另一套命名，不可混用。

??? note "常量表（4 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `ANIM_MODE_LOOP` | `0` | 🔵 循环播放 |
    | `ANIM_MODE_ONCE` | `1` | 🔵 播放一次 |
    | `ANIM_MODE_ONCE_STOP` | `2` | 🔵 播放一次并停在末帧 |
    | `ANIM_MODE_DEFAULT` | `3` | 🔵 使用默认模式 |

### AreaSimilarity（区域相似度比较） {#worldenum-areasimilarity}

区域相似度比较方式：`Ignblock` = 0 忽略方块差异、`Cmpblock` = 1 逐方块比较，用作区域相似度类接口（如 `MiniCode:getSimilarityUgcVC`）的枚举参数。

??? note "常量表（2 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `IgnBlockType` | `0` | 🔵 忽略方块类型 |
    | `CmpBlockType` | `1` | 🔵 比较方块类型 |

### BACKPACK_TYPE（背包分区） {#worldenum-backpacktype}

玩家背包分区。各分区起始槽位由 `BACKPACK_START_INDEX`、`SHORTCUT_START_INDEX`、`EQUIP_START_INDEX`、`STORAGE_START_INDEX`、`EXT_BACKPACK_START_INDEX` 等常量给出，跨分区访问格子时需加上对应起始索引。

??? note "常量表（4 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `SHORTCUT` | `1` | 🔵 快捷栏 |
    | `INVENTORY` | `2` | 🔵 背包 |
    | `EQUIP` | `3` | 🔵 装备栏 |
    | `EXTEND` | `4` | 🔵 扩展背包 |

### BLOCKATTR（方块属性） {#worldenum-blockattr}

方块属性 ID，包含属性槽与 `ENABLE_*` 行为开关两组；值可能重复（如 `ENABLE_DESTROYED` 与 `EXPLODE_RESISTANCE` 都是 1），需按常量名区分。

??? note "常量表（11 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `ENABLE_DESTROYED` | `1` | 🔵 可被破坏 |
    | `EXPLODE_RESISTANCE` | `1` | 🔵 爆炸抗性 |
    | `ENABLE_BEOPERATED` | `2` | 🔵 可被操作 |
    | `HARDNESS` | `2` | 🔵 硬度 |
    | `GLISSADE` | `3` | 🔵 滑度 |
    | `ENABLE_BEPUSHED` | `4` | 🔵 可被推动 |
    | `BURNING_SPEED` | `4` | 🔵 燃烧速度 |
    | `BURNING_PROBABILITY` | `5` | 🔵 燃烧概率 |
    | `LIGHTNESS` | `6` | 🔵 亮度 |
    | `ENABLE_DROPITEM` | `8` | 🔵 破坏后掉落 |
    | `BEPUSHED_DROPITEM` | `16` | 🔵 被推动后掉落 |

### BLOCKID（方块 ID） {#worldenum-blockid}

方块 ID 常量。目前只登记了空气（0），可作为「该位置无方块」的判断值。

??? note "常量表（1 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `AIR` | `0` | 🔵 空气 |

### BLOCKSTATUS（方块激活状态） {#worldenum-blockstatus}

方块激活状态：`ACTIVE` 已激活，`INACTIVE` 未激活。

??? note "常量表（2 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `ACTIVE` | `1` | 🔵 激活 |
    | `INACTIVE` | `2` | 🔵 未激活 |

### BTREE_RANGE_TYPE（行为树索敌范围） {#worldenum-btreerangetype}

行为树索敌范围：周围、前方、后方。

??? note "常量表（3 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `AROUND` | `1` | 🔵 周围 |
    | `FRONT` | `2` | 🔵 前方 |
    | `BEHIND` | `3` | 🔵 后方 |

### CREATUREATTR（生物属性） {#worldenum-creatureattr}

生物属性 ID。同一枚举混有两类 ID：

- 小整数为属性槽（生命、饥饿、氧气、速度、攻防等）；
- 2 的幂为行为权限位（`ENABLE_*`）。

传参前先确认接口要的是属性槽还是权限位；不同 ID 会出现相同数值（如 `ENABLE_MOVE` 与 `MAX_HP` 都是 1），必须按常量名判断，不能按值判断。

??? note "常量表（39 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `ENABLE_MOVE` | `1` | 🔵 允许移动 |
    | `MAX_HP` | `1` | 🔵 最大生命值 |
    | `CUR_HP` | `2` | 🔵 当前生命值 |
    | `HP_RECOVER` | `3` | 🔵 生命恢复速度 |
    | `MAX_HUNGER` | `5` | 🔵 最大饥饿度 |
    | `CUR_HUNGER` | `6` | 🔵 当前饥饿度 |
    | `MAX_OXYGEN` | `7` | 🔵 最大氧气 |
    | `CUR_OXYGEN` | `8` | 🔵 当前氧气 |
    | `RECOVER_OXYGEN` | `9` | 🔵 氧气恢复速度 |
    | `WALK_SPEED` | `10` | 🔵 行走速度 |
    | `RUN_SPEED` | `11` | 🔵 奔跑速度 |
    | `SWIN_SPEED` | `13` | 🔵 游泳速度 |
    | `JUMP_POWER` | `14` | 🔵 跳跃力 |
    | `WEIGHT` | `15` | 🔵 重量 |
    | `DODGE` | `16` | 🔵 闪避 |
    | `ATK_MELEE` | `17` | 🔵 近战攻击 |
    | `ATK_REMOTE` | `18` | 🔵 远程攻击 |
    | `DEF_MELEE` | `19` | 🔵 近战防御 |
    | `DEF_REMOTE` | `20` | 🔵 远程防御 |
    | `DIMENSION` | `21` | 🔵 体型尺寸 |
    | `LEVEL` | `23` | 🔵 等级 |
    | `DEF_CHAOS` | `24` | 🔵 混沌防御 |
    | `PACK_SIZE` | `25` | 🔵 背包容量 |
    | `VIEW_DISTANCE` | `26` | 🔵 视距 |
    | `BODY_LERP_SPEED` | `27` | 🔵 身体插值速度 |
    | `ATK_PHYSICAL` | `28` | 🔵 物理攻击 |
    | `ATK_MAGIC` | `29` | 🔵 魔法攻击 |
    | `DEF_PHYSICAL` | `30` | 🔵 物理防御 |
    | `DEF_MAGIC` | `31` | 🔵 魔法防御 |
    | `ENABLE_ATTACK` | `32` | 🔵 允许攻击 |
    | `EXTRA_HP` | `32` | 🔵 额外生命上限 |
    | `TOUGHNESS` | `33` | 🔵 韧性 |
    | `CUR_GRAVITY` | `34` | 🔵 当前重力 |
    | `CUR_STRENGTH` | `35` | 🔵 当前体力 |
    | `MAX_STRENGTH` | `36` | 🔵 最大体力 |
    | `ENABLE_BEATTACKED` | `64` | 🔵 可被攻击 |
    | `ENABLE_BEKILLED` | `128` | 🔵 可被击杀 |
    | `ENABLE_PICKUP` | `256` | 🔵 可拾取物品 |
    | `ENABLE_DEATHDROPITEM` | `512` | 🔵 死亡掉落物品 |

### CREATUREMOTION（生物行为） {#worldenum-creaturemotion}

生物行为状态，用于切换或查询生物 AI 当前动作。

??? note "常量表（11 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `IDLE` | `1` | 🔵 待机 |
    | `STANDBY` | `2` | 🔵 站立警戒 |
    | `STROLL` | `3` | 🔵 漫步 |
    | `ATK_MELEE` | `4` | 🔵 近战攻击 |
    | `ATK_REMOTE` | `5` | 🔵 远程攻击 |
    | `FOLLOW` | `6` | 🔵 跟随 |
    | `SWIM` | `7` | 🔵 游泳 |
    | `RUN_AWAY` | `8` | 🔵 逃跑 |
    | `SELF_BOMB` | `9` | 🔵 自爆 |
    | `BEATTRACTED` | `10` | 🔵 被吸引 |
    | `COPULATION` | `11` | 🔵 交配 |

### CameraEditState（自定义视角编辑状态） {#worldenum-cameraeditstate}

自定义视角编辑器的状态，用于判断当前是未进入编辑、编辑中还是预览测试。

??? note "常量表（3 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `CAMERA_EDIT_STATE_NULL` | `0` | 🔵 未进入编辑 |
    | `CAMERA_EDIT_STATE_EDIT` | `1` | 🔵 编辑中 |
    | `CAMERA_EDIT_STATE_TEST` | `2` | 🔵 预览测试 |

### CameraModel（摄像机属性） {#worldenum-cameramodel}

摄像机跟随模式。与脚本环境枚举 `CameraModel` 同名同义，可对照使用。

??? note "常量表（5 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `MoveFollow` | `1` | 🟢 跟随角色移动 |
    | `RotateFollow` | `2` | 🟢 跟随角色旋转 |
    | `Autoindent` | `3` | 🟢 阻挡后自动缩进 |
    | `RelativeRotate` | `4` | 🟢 相对人物旋转 |
    | `RoleTranslucent` | `5` | 🟢 角色半透 |

### CameraRotate（摄像机旋转模式） {#worldenum-camerarotate}

摄像机旋转限制：全方向、仅水平、仅垂直、禁止旋转。

??? note "常量表（4 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `AllDir` | `1` | 🟢 全方向 |
    | `OnlyYaw` | `2` | 🟢 仅左右 |
    | `OnlyPitch` | `3` | 🟢 仅上下 |
    | `NoTurn` | `4` | 🟢 无法转动 |

### CustomModType（插件类型） {#worldenum-custommodtype}

插件内容类型，用于区分插件中不同种类的内容定义（方块、怪物、道具、配方、熔炉、状态、群系、角色、界面、规则、官方内容）。

??? note "常量表（11 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Mod_Block` | `0` | 🔵 方块插件 |
    | `Mod_Monster` | `1` | 🔵 怪物插件 |
    | `Mod_Item` | `2` | 🔵 道具插件 |
    | `Mod_Recipe` | `3` | 🔵 配方插件 |
    | `Mod_Furnace` | `4` | 🔵 熔炉插件 |
    | `Mod_Status` | `5` | 🔵 状态插件 |
    | `Mod_Biome` | `6` | 🔵 生物群系插件 |
    | `Mod_Actor` | `7` | 🔵 角色插件 |
    | `Mod_UI` | `8` | 🔵 界面插件 |
    | `Mod_Rule` | `9` | 🔵 规则插件 |
    | `Mod_Official` | `10` | 🔵 官方内容 |

### DROPMODE（掉落触发方式） {#worldenum-dropmode}

掉落触发方式，决定道具在什么事件下产出（丢弃、破坏方块/箱子、击败怪物、生成道具、切换玩法）。

??? note "常量表（6 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `DISCARDITEM` | `2` | 🔵 丢弃道具 |
    | `DESTROYBOX` | `3` | 🔵 破坏箱子 |
    | `DEFEATMOB` | `4` | 🔵 击败怪物 |
    | `DESTROYBLOCK` | `5` | 🔵 破坏方块 |
    | `SPAWNITEM` | `6` | 🔵 生成道具 |
    | `CHANGEPLAYMODE` | `7` | 🔵 切换玩法模式 |

### EQUIP_SLOT_TYPE（装备部位） {#worldenum-equipslottype}

装备部位槽位，从 0 开始连续排列（头→胸→腿→脚→披风→武器）。`MAX_EQUIP_SLOTS` 是槽位总数（哨兵值），不是可穿戴部位。

??? note "常量表（7 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `EQUIP_HEAD` | `0` | 🔵 头部（头盔） |
    | `EQUIP_BREAST` | `1` | 🔵 胸部（胸甲） |
    | `EQUIP_LEGGING` | `2` | 🔵 腿部（护腿） |
    | `EQUIP_SHOE` | `3` | 🔵 脚部（靴子） |
    | `EQUIP_PIFENG` | `4` | 🔵 披风 |
    | `EQUIP_WEAPON` | `5` | 🔵 武器 |
    | `MAX_EQUIP_SLOTS` | `6` | 🔵 装备槽位总数 |

### EVENTDATE（时间字段） {#worldenum-eventdate}

时间字段索引，用于按字段读取日期/时间。`TIMESTAMP` 为完整时间戳，`DAYOFWEEK` 为星期，其余为拆分的年月日时分秒。

??? note "常量表（8 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `YEAR` | `0` | 🔵 年 |
    | `MONTH` | `1` | 🔵 月 |
    | `DAY` | `2` | 🔵 日 |
    | `HOUR` | `3` | 🔵 时 |
    | `MINUTE` | `4` | 🔵 分 |
    | `SECOND` | `5` | 🔵 秒 |
    | `TIMESTAMP` | `6` | 🔵 时间戳 |
    | `DAYOFWEEK` | `7` | 🔵 星期 |

### ElementType（元件类型） {#worldenum-elementtype}

自定义 UI 元件类型，用于创建或查询元件。

??? note "常量表（6 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Texture` | `1` | 🟢 图片 |
    | `Button` | `2` | 🟢 按钮 |
    | `Text` | `3` | 🟢 文本 |
    | `InputText` | `4` | 🟢 输入框 |
    | `Loader3D` | `5` | 🟢 3d装载器 |
    | `SlidingContainer` | `6` | 🟢 滑动容器 |

### FACE_DIRECTION（方块朝向） {#worldenum-facedirection}

方块六面朝向，值为面索引（-1 表示尚未初始化），**不是角度**。需要角度时用脚本环境枚举 `TurnFaceDir` 转换。

??? note "常量表（7 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `DIR_NOT_INIT` | `-1` | 🔵 未初始化 |
    | `DIR_NEG_X` | `0` | 🔵 西（-X 面） |
    | `DIR_POS_X` | `1` | 🔵 东（+X 面） |
    | `DIR_NEG_Z` | `2` | 🔵 北（-Z 面） |
    | `DIR_POS_Z` | `3` | 🔵 南（+Z 面） |
    | `DIR_NEG_Y` | `4` | 🔵 下（-Y 面） |
    | `DIR_POS_Y` | `5` | 🔵 上（+Y 面） |

### FURNACEID（熔炉方块） {#worldenum-furnaceid}

熔炉方块 ID（铁/铜/石），用于判断熔炉种类或打开对应界面。

??? note "常量表（3 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `FURNACEID_IRON` | `798` | 🔵 铁熔炉 |
    | `FURNACEID_COPPER` | `799` | 🔵 铜熔炉 |
    | `FURNACEID_STONE` | `802` | 🔵 石熔炉 |

### GRAPHICS（图文标记类型） {#worldenum-graphics}

逻辑层图文标记类型（箭头、连线、面片、进度条、气泡等），用于在场景中绘制调试/引导图形。`*_POS` 以坐标定位，`*_ACTOR` 跟随对象。

使用该枚举的接口：

- [`Graphics:FindGraphics`](services/Graphics.md#findgraphics) —— 参数 `itype`
- [`Graphics:RemoveGraphicsByObjID`](services/Graphics.md#removegraphicsbyobjid) —— 参数 `graphType`
- [`Graphics:RemoveGraphicsByPos`](services/Graphics.md#removegraphicsbypos) —— 参数 `graphType`
- [`Trigger.Graphics:RemoveGraphicsByObjID`](trigger/Graphics.md#removegraphicsbyobjid) —— 参数 `graphType`
- [`Trigger.Graphics:RemoveGraphicsByPos`](trigger/Graphics.md#removegraphicsbypos) —— 参数 `graphType`

??? note "常量表（12 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `GRAPHICS_HORNBOOK` | `1` | 🔵 号角书标记 |
    | `GRAPHICS_SUSPENDBOOK` | `2` | 🔵 悬浮书标记 |
    | `GRAPHICS_PROGRESS` | `3` | 🔵 进度条 |
    | `GRAPHICS_ARROW_POS` | `4` | 🔵 坐标箭头 |
    | `GRAPHICS_ARROW_ACTOR` | `5` | 🔵 跟随对象箭头 |
    | `GRAPHICS_LINE_POS` | `6` | 🔵 坐标连线 |
    | `GRAPHICS_LINE_ACTOR` | `7` | 🔵 跟随对象连线 |
    | `GRAPHICS_SURFACE_POS` | `8` | 🔵 坐标面片 |
    | `GRAPHICS_SURFACE_ACTOR` | `9` | 🔵 跟随对象面片 |
    | `GRAPHICS_IMAGE` | `10` | 🔵 图片 |
    | `GRAPHICS_NAVPATH_POS` | `11` | 🔵 导航路径 |
    | `GRAPHICS_BUBBLE` | `12` | 🔵 气泡提示 |

### GSOUND_TYPE（方块音效类型） {#worldenum-gsoundtype}

方块交互动作对应的默认音效类型，用于替换或触发方块相关音效。

??? note "常量表（5 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `GSOUND_DIG` | `0` | 🔵 挖掘音效 |
    | `GSOUND_DESTROY` | `1` | 🔵 破坏音效 |
    | `GSOUND_PLACE` | `2` | 🔵 放置音效 |
    | `GSOUND_FALLGROUND` | `3` | 🔵 落地音效 |
    | `GSOUND_WALK` | `4` | 🔵 行走音效 |

### GameActorType（Actor 类型） {#worldenum-gameactortype}

底层 Actor 类型 ID，一个 ID 对应引擎中的一类实体。与 `OBJ_TYPE` 是多对一关系（映射见 `GameActorTypeToObjType`）：判断对象大类用 `OBJ_TYPE`，需要精确到生物种类时用本枚举。

取值不连续，部分 ID 已废弃或未公开，比较时应使用常量而非数值。

??? note "常量表（72 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `ACTORTYPE_MONSTER` | `0` | 🔵 怪物 |
    | `ACTORTYPE_DROPITEM` | `2` | 🔵 掉落物 |
    | `ACTORTYPE_NPC` | `3` | 🔵 NPC |
    | `ACTORTYPE_CREATURE` | `4` | 🔵 生物 |
    | `ACTORTYPE_ROLE` | `5` | 🔵 玩家角色 |
    | `ACTORTYPE_ARROW` | `9` | 🔵 箭矢 |
    | `ACTORTYPE_TNT` | `10` | 🔵 TNT |
    | `ACTORTYPE_FALLSAND` | `11` | 🔵 下落沙 |
    | `ACTORTYPE_FLYBLOCK` | `12` | 🔵 飞行方块 |
    | `ACTORTYPE_VALUE` | `13` | 🔵 数值对象 |
    | `ACTORTYPE_STRING` | `14` | 🔵 字符串对象 |
    | `ACTORTYPE_PISTON` | `15` | 🔵 活塞 |
    | `ACTORTYPE_THROWABLE` | `16` | 🔵 投掷物 |
    | `ACTORTYPE_ENDEREYE` | `17` | 🔵 末影之眼 |
    | `ACTORTYPE_MOBSPAWNER` | `18` | 🔵 刷怪笼 |
    | `ACTORTYPE_SIGNS` | `19` | 🔵 告示牌 |
    | `ACTORTYPE_FIREWORK` | `20` | 🔵 烟花 |
    | `ACTORTYPE_BOAT` | `21` | 🔵 船 |
    | `ACTORTYPE_FUNNEL` | `22` | 🔵 漏斗 |
    | `ACTORTYPE_EMITTER` | `23` | 🔵 发射器 |
    | `ACTORTYPE_HORSE` | `24` | 🔵 坐骑 |
    | `ACTORTYPE_EFFECT` | `25` | 🔵 特效 |
    | `ACTORTYPE_ITEMEXPO` | `26` | 🔵 道具展台 |
    | `ACTORTYPE_COBBLE` | `27` | 🔵 圆石抛射物 |
    | `ACTORTYPE_OTHERPROJECTILE` | `28` | 🔵 其它抛射物 |
    | `ACTORTYPE_MECHA_UNIT` | `29` | 🔵 机甲单元 |
    | `ACTORTYPE_MECHA_DRIVER` | `30` | 🔵 机甲驾驶员 |
    | `ACTORTYPE_BOSS` | `31` | 🔵 首领 |
    | `ACTORTYPE_FIREBALL` | `32` | 🔵 火球 |
    | `ACTORTYPE_SENSOR` | `33` | 🔵 传感器 |
    | `ACTORTYPE_RAILKNOT` | `34` | 🔵 轨道节点 |
    | `ACTORTYPE_THROWBLOCK` | `35` | 🔵 投掷方块 |
    | `ACTORTYPE_ROCKET` | `36` | 🔵 火箭 |
    | `ACTORTYPE_RADIOUNIT` | `37` | 🔵 收音机单元 |
    | `ACTORTYPE_INTERPRETERUNIT` | `38` | 🔵 翻译单元 |
    | `ACTORTYPE_BLOCK_LASER` | `39` | 🔵 方块激光 |
    | `ACTORTYPE_GIANT` | `40` | 🔵 巨人 |
    | `ACTORTYPE_DRAGON` | `41` | 🔵 龙 |
    | `ACTORTYPE_FLYMONSTER` | `42` | 🔵 飞行怪物 |
    | `ACTORTYPE_AQUATICMONSTER` | `43` | 🔵 水生怪物 |
    | `ACTORTYPE_REGIONREPLICATOR` | `44` | 🔵 区域复制器 |
    | `ACTORTYPE_BUILDBLUEPRINT` | `45` | 🔵 建造蓝图 |
    | `ACTORTYPE_LASER` | `46` | 🔵 激光 |
    | `ACTORTYPE_HOOK` | `47` | 🔵 钩爪 |
    | `ACTORTYPE_COLLIDER` | `48` | 🔵 碰撞体 |
    | `ACTORTYPE_VEHICLE` | `49` | 🔵 载具 |
    | `ACTORTYPE_MODELCRAFT` | `50` | 🔵 模型合成台 |
    | `ACTORTYPE_WORKSHOP` | `51` | 🔵 工作台 |
    | `ACTORTYPE_TRANSFER` | `52` | 🔵 传送装置 |
    | `ACTORTYPE_BOOKEDITORTABLE` | `53` | 🔵 图鉴编辑台 |
    | `ACTORTYPE_WHEEL` | `54` | 🔵 车轮 |
    | `ACTORTYPE_VILLAGER` | `62` | 🔵 村民 |
    | `ACTORTYPE_VACANTBOSS` | `66` | 🔵 虚空首领 |
    | `ACTORTYPE_FLYSNAKEGOD` | `69` | 🔵 飞天蛇神 |
    | `ACTORTYPE_TRIXENIE` | `85` | 🔵 三角龙 |
    | `ACTORTYPE_SANDWORM` | `89` | 🔵 沙虫 |
    | `ACTORTYPE_DESERTBUSINESSMAN` | `90` | 🔵 沙漠商人 |
    | `ACTORTYPE_DESERTBUSINESSMANGUARD` | `91` | 🔵 沙漠商队守卫 |
    | `ACTORTYPE_DESERTVILLAGER` | `92` | 🔵 沙漠村民 |
    | `ACTORTYPE_PACKHORSE` | `93` | 🔵 驮马 |
    | `ACTORTYPE_SANDMAN` | `94` | 🔵 沙人 |
    | `ACTORTYPE_SEASPIRITGUARDING` | `96` | 🔵 海灵守卫 |
    | `ACTORTYPE_FISHINGVILLAGER` | `97` | 🔵 渔村村民 |
    | `ACTORTYPE_FISHERMAN` | `98` | 🔵 渔夫 |
    | `ACTORTYPE_CRAB` | `102` | 🔵 螃蟹 |
    | `ACTORTYPE_HIPPOCAMPUS` | `103` | 🔵 海马 |
    | `ACTORTYPE_SMALL_HIPPOCAMPUS` | `104` | 🔵 小海马 |
    | `ACTORTYPE_HIPPOCAMPUS_HORSE` | `105` | 🔵 海马坐骑 |
    | `ACTORTYPE_PIRATE_SHIP` | `106` | 🔵 海盗船 |
    | `ACTORTYPE_BLOCK_AWAKEN` | `155` | 🔵 觉醒方块 |
    | `ACTORTYPE_GAMEOBJECT` | `9999` | 🔵 游戏对象 |
    | `ACTORTYPE_GAMEOBJECT_AREA` | `10000` | 🔵 游戏对象区域 |

### HURTTYPE（伤害类型） {#worldenum-hurttype}

伤害类型别名，值引用 `ATTACK_*` 常量。用于给伤害/免疫类接口传类型。

脚本环境枚举中也有 `HurtType`，常量名与取值体系不同，**不可混用**。

??? note "常量表（20 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `ANTIINJURY` | `ATTACK_ANTIINJURY` | 🔵 免伤 |
    | `ANVIL` | `ATTACK_ANVIL` | 🔵 铁砧 |
    | `ASPHYXIA` | `ATTACK_WALL` | 🔵 撞墙窒息 |
    | `BOMB` | `ATTACK_EXPLODE` | 🔵 爆炸 |
    | `BURNING` | `ATTACK_FIRE` | 🔵 燃烧 |
    | `CACTUS` | `ATTACK_CACTUS` | 🔵 仙人掌 |
    | `DROWN` | `ATTACK_DROWN` | 🔵 溺水 |
    | `FALL` | `ATTACK_FALLING` | 🔵 坠落 |
    | `FIXED` | `ATTACK_FIXED` | 🔵 固定伤害 |
    | `FLASH` | `ATTACK_FLASH` | 🔵 闪光 |
    | `ICE` | `ATTACK_ICE` | 🔵 冰冻 |
    | `LASER` | `ATTACK_BLOCK_LASER` | 🔵 激光 |
    | `MAGIC` | `MAX_MAGIC_ATTACK` | 🔵 魔法 |
    | `MELEE` | `ATTACK_PUNCH` | 🔵 近战 |
    | `PHYSICS` | `MAX_PHYSICS_ATTACK` | 🔵 物理 |
    | `REMOTE` | `ATTACK_RANGE` | 🔵 远程 |
    | `SUFFOCATE` | `ATTACK_SUFFOCATE` | 🔵 缺氧窒息 |
    | `SUN` | `ATTACK_SUN` | 🔵 阳光 |
    | `TOXIN` | `ATTACK_POISON` | 🔵 中毒 |
    | `WITHER` | `ATTACK_WITHER` | 🔵 凋零 |

### HorizontalOffset（水平偏移） {#worldenum-horizontaloffset}

水平对齐方式：居左、居中、居右。

??? note "常量表（3 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Left` | `1` | 🟢 居左 |
    | `Centered` | `2` | 🟢 居中 |
    | `Right` | `3` | 🟢 居右 |

### ITEMATTR（道具属性） {#worldenum-itemattr}

道具属性 ID。`SHORTDEFENSE`/`LONGDEFENSE` 分别对应近战/远程防御；`DURATION` 是耐久度，`FIREINTERVAL` 是射击间隔（秒），`MAGAZINES` 是弹匣容量。

??? note "常量表（13 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `ATTACK` | `1` | 🔵 攻击力 |
    | `STACKMAX` | `2` | 🔵 最大堆叠数 |
    | `SHORTDEFENSE` | `3` | 🔵 近战防御力 |
    | `LONGDEFENSE` | `4` | 🔵 远程防御力 |
    | `EXPLODEDEFENSE` | `5` | 🔵 爆炸防御力 |
    | `FIREDEFENSE` | `6` | 🔵 火焰防御力 |
    | `POISONDEFENSE` | `7` | 🔵 中毒防御力 |
    | `WITHERDEFENSE` | `8` | 🔵 凋零防御力 |
    | `DURATION` | `9` | 🔵 耐久度 |
    | `FIREINTERVAL` | `10` | 🔵 射击间隔 |
    | `MAGAZINES` | `11` | 🔵 弹匣容量 |
    | `QUALITY` | `12` | 🔵 品质 |
    | `ITEMTYPE` | `13` | 🔵 道具类型 |

### KEYSTYPE（按键） {#worldenum-keystype}

按键名到字符串的映射，字符串值可直接用于按键监听/模拟接口。

源码只静态登记了方向键、功能键、鼠标键与数字键；A–Z 字母键在运行时动态注入（值即该字母），因此不需要、也不应再额外声明。

??? note "常量表（20 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Alt` | `"ALT"` | 🔵 Alt 键 |
    | `Ctrl` | `"CTRL"` | 🔵 Ctrl 键 |
    | `Down` | `"DOWN"` | 🔵 方向键下 |
    | `Left` | `"LEFT"` | 🔵 方向键左 |
    | `LeftButton` | `"LEFTBUTTON"` | 🔵 鼠标左键 |
    | `Number0` | `"0"` | 🔵 数字键 0 |
    | `Number1` | `"1"` | 🔵 数字键 1 |
    | `Number2` | `"2"` | 🔵 数字键 2 |
    | `Number3` | `"3"` | 🔵 数字键 3 |
    | `Number4` | `"4"` | 🔵 数字键 4 |
    | `Number5` | `"5"` | 🔵 数字键 5 |
    | `Number6` | `"6"` | 🔵 数字键 6 |
    | `Number7` | `"7"` | 🔵 数字键 7 |
    | `Number8` | `"8"` | 🔵 数字键 8 |
    | `Number9` | `"9"` | 🔵 数字键 9 |
    | `Right` | `"RIGHT"` | 🔵 方向键右 |
    | `RightButton` | `"RIGHTBUTTON"` | 🔵 鼠标右键 |
    | `SHIFT` | `"SHIFT"` | 🔵 Shift 键 |
    | `SPACE` | `"SPACE"` | 🔵 空格键 |
    | `Up` | `"UP"` | 🔵 方向键上 |

### LinearTransformation（缓动曲线） {#worldenum-lineartransformation}

缓动曲线类型，用于动画/插值接口。`*In` 缓入、`*Out` 缓出、`*InOut` 缓入缓出；`Custom` 表示改用自定义曲线，`None` 表示不做缓动。

??? note "常量表（33 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `None` | `-1` | 🔵 无缓动 |
    | `Linear` | `0` | 🔵 线性 |
    | `SineIn` | `1` | 🔵 正弦缓入 |
    | `SineOut` | `2` | 🔵 正弦缓出 |
    | `SineInOut` | `3` | 🔵 正弦缓入缓出 |
    | `QuadIn` | `4` | 🔵 二次缓入 |
    | `QuadOut` | `5` | 🔵 二次缓出 |
    | `QuadInOut` | `6` | 🔵 二次缓入缓出 |
    | `CubicIn` | `7` | 🔵 三次缓入 |
    | `CubicOut` | `8` | 🔵 三次缓出 |
    | `CubicInOut` | `9` | 🔵 三次缓入缓出 |
    | `QuartIn` | `10` | 🔵 四次缓入 |
    | `QuartOut` | `11` | 🔵 四次缓出 |
    | `QuartInOut` | `12` | 🔵 四次缓入缓出 |
    | `QuintIn` | `13` | 🔵 五次缓入 |
    | `QuintOut` | `14` | 🔵 五次缓出 |
    | `QuintInOut` | `15` | 🔵 五次缓入缓出 |
    | `ExpoIn` | `16` | 🔵 指数缓入 |
    | `ExpoOut` | `17` | 🔵 指数缓出 |
    | `ExpoInOut` | `18` | 🔵 指数缓入缓出 |
    | `CircIn` | `19` | 🔵 圆形缓入 |
    | `CircOut` | `20` | 🔵 圆形缓出 |
    | `CircInOut` | `21` | 🔵 圆形缓入缓出 |
    | `ElasticIn` | `22` | 🔵 弹性缓入 |
    | `ElasticOut` | `23` | 🔵 弹性缓出 |
    | `ElasticInOut` | `24` | 🔵 弹性缓入缓出 |
    | `BackIn` | `25` | 🔵 回弹缓入 |
    | `BackOut` | `26` | 🔵 回弹缓出 |
    | `BackInOut` | `27` | 🔵 回弹缓入缓出 |
    | `BounceIn` | `28` | 🔵 颠簸缓入 |
    | `BounceOut` | `29` | 🔵 颠簸缓出 |
    | `BounceInOut` | `30` | 🔵 颠簸缓入缓出 |
    | `Custom` | `31` | 🔵 自定义曲线 |

### MAPMARK_TYPE（地图标记形状） {#worldenum-mapmarktype}

地图标记的形状类型。`MMARK_RECTANGLE` / `MMARK_CIRCLE` 还需配合尺寸参数，`MMARK_LINE` 需要起点与终点。

??? note "常量表（3 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `MMARK_LINE` | `0` | 🔵 线形标记 |
    | `MMARK_RECTANGLE` | `1` | 🔵 矩形标记 |
    | `MMARK_CIRCLE` | `2` | 🔵 圆形标记 |

### MODATTRIB_TYPE（Mod 属性） {#worldenum-modattribtype}

Mod 属性 ID，用于叠加生物/玩家的属性修正。前缀含义：`ATK_*` 攻击、`DEF_*`/`ARMOR_*` 防御、`DAMAGED_*` 受击、`MAX_*` 为数量上限哨兵（不可当属性设置）。

与脚本环境枚举 `ModAttribType` 是同一套语义的不同命名，注意区分。

??? note "常量表（39 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `MODATTR_MOVE_SPEED` | `0` | 🔵 移动速度加成 |
    | `MODATTR_SWIM_SPEED` | `1` | 🔵 游泳速度加成 |
    | `MODATTR_JUMP_SPEED` | `2` | 🔵 跳跃速度加成 |
    | `MODATTR_ATTACK_PUNCH` | `3` | 🔵 拳击攻击力 |
    | `MODATTR_ATTACK_RANGE` | `4` | 🔵 远程攻击力 |
    | `MODATTR_ATTACK_EXPLODE` | `5` | 🔵 爆炸攻击力 |
    | `MODATTR_ATTACK_FIRE` | `6` | 🔵 火焰攻击力 |
    | `MODATTR_ATTACK_POISON` | `7` | 🔵 中毒攻击力 |
    | `MODATTR_ATTACK_WITHER` | `8` | 🔵 凋零攻击力 |
    | `MODATTR_ATTACK_PLAYER` | `9` | 🔵 对玩家攻击力 |
    | `MODATTR_ATTACK_UNDEAD` | `10` | 🔵 对亡灵攻击力 |
    | `MODATTR_ATTACK_ANIMAL` | `11` | 🔵 对动物攻击力 |
    | `MODATTR_ATTACK_ICE` | `12` | 🔵 冰冻攻击力 |
    | `MODATTR_DAMAGED_PUNCH` | `13` | 🔵 受到拳击伤害 |
    | `MODATTR_DAMAGED_RANGE` | `14` | 🔵 受到远程伤害 |
    | `MODATTR_DAMAGED_EXPLODE` | `15` | 🔵 受到爆炸伤害 |
    | `MODATTR_DAMAGED_FIRE` | `16` | 🔵 受到火焰伤害 |
    | `MODATTR_DAMAGED_POISON` | `17` | 🔵 受到中毒伤害 |
    | `MODATTR_DAMAGED_WITHER` | `18` | 🔵 受到凋零伤害 |
    | `MODATTR_DAMAGED_FALLING` | `19` | 🔵 受到坠落伤害 |
    | `MODATTR_ARMOR_PUNCH` | `20` | 🔵 拳击护甲值 |
    | `MODATTR_ARMOR_RANGE` | `21` | 🔵 远程护甲值 |
    | `MODATTR_ARMOR_EXPLODE` | `22` | 🔵 爆炸护甲值 |
    | `MODATTR_DAMAGE_ABSORB` | `23` | 🔵 伤害吸收 |
    | `MODATTR_CRITICAL_HIT` | `24` | 🔵 暴击率 |
    | `MODATTR_KNOCK` | `25` | 🔵 击退强度 |
    | `MODATTR_KNOCK_RESIST` | `26` | 🔵 击退抗性 |
    | `MODATTR_KNOCK_RESIST_PROB` | `27` | 🔵 击退抗性触发概率 |
    | `MODATTR_ACTOR_SCALE` | `28` | 🔵 角色体型缩放 |
    | `MODATTR_DIG_SPEED` | `29` | 🔵 挖掘速度加成 |
    | `MAX_MOB_MODATTR` | `29` | 🔵 怪物属性数量上限 |
    | `MODATTR_LUCK_DIG` | `30` | 🔵 挖掘幸运 |
    | `MODATTR_LUCK_KILLMOB` | `31` | 🔵 击杀掉落幸运 |
    | `MODATTR_VIEW_BRIGHT` | `32` | 🔵 视野亮度 |
    | `MODATTR_OXYGEN_SUPPLY` | `33` | 🔵 氧气供给 |
    | `MOBATTR_DAMAGED_ZOMBIE` | `34` | 🔵 对僵尸伤害（怪物专用） |
    | `MOBATTR_ATTACK_GUN` | `35` | 🔵 枪械攻击力（怪物专用） |
    | `MAX_MOD_ATTRIB` | `36` | 🔵 Mod 属性总数上限 |
    | `MAX_PLAYER_MODATTR` | `36` | 🔵 玩家属性数量上限 |

### MOVETYPE（移动方式） {#worldenum-movetype}

移动方式：`IDLE` 原地停留，`FLY` 飞行。

??? note "常量表（2 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `IDLE` | `0` | 🔵 原地停留 |
    | `FLY` | `1` | 🔵 飞行 |

### MiniCurrency（货币类型） {#worldenum-minicurrency}

玩家货币类型，作为 `Player:GetMiniCurrency` 的 `itype`：`MiniBean` 迷你豆、`MiniCoin` 迷你币、`MiniPoint` 迷你点、`Star` 星星。

??? note "常量表（3 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `MiniBean` | `1` | 🟢 迷你豆 |
    | `MiniCoin` | `2` | 🟢 迷你币 |
    | `MiniPoint` | `3` | 🟢 迷你点 |

### MiniShopPage（开发者商店页面类型） {#worldenum-minishoppage}

开发者商店页面类型，用于打开指定的商店页面。

??? note "常量表（7 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Item` | `1` | 🟢 道具购买 |
    | `Skin` | `2` | 🟢 皮肤 |
    | `Convert` | `3` | 🟢 兑换 |
    | `Welfare` | `4` | 🟢 福利 |
    | `MiniVip` | `5` | 🟢 大会员 |
    | `WareHouse` | `6` | 🟢 打开仓库 |
    | `CustomCoin` | `7` | 🟢 打开自定义货币界面 |

### OBJ_TYPE（对象大类） {#worldenum-objtype}

逻辑层对象大类，用于类型判断与过滤。多个 `GameActorType` 会归并为同一个对象大类。

??? note "常量表（9 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `OBJTYPE_NULL` | `0` | 🔵 空对象 |
    | `OBJTYPE_PLAYER` | `1` | 🔵 玩家 |
    | `OBJTYPE_CREATURE` | `2` | 🔵 生物 |
    | `OBJTYPE_DROPITEM` | `3` | 🔵 掉落物 |
    | `OBJTYPE_MISSILE` | `4` | 🔵 抛射物 |
    | `OBJTYPE_ENTITY` | `5` | 🔵 实体 |
    | `OBJTYPE_AREA` | `6` | 🔵 区域 |
    | `OBJTYPE_BLOCK` | `7` | 🔵 方块 |
    | `OBJTYPE_ROLE` | `8` | 🔵 角色 |

### PLAYERATTR（玩家属性） {#worldenum-playerattr}

玩家属性 ID，同样混合了属性槽、`ENABLE_*` 权限位与 `ITEM_DISABLE_*` 道具禁用位。数值重复的常量语义不同（如 `ENABLE_ATTACK` 与 `ATK_MAGIC` 都是 32），必须按常量名传参。

??? note "常量表（57 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `ITEM_DISABLE_THROW` | `1` | 🔵 禁止投掷道具 |
    | `ENABLE_MOVE` | `1` | 🔵 允许移动 |
    | `MAX_HP` | `1` | 🔵 最大生命值 |
    | `ITEM_DISABLE_DROP` | `2` | 🔵 禁止丢弃道具 |
    | `CUR_HP` | `2` | 🔵 当前生命值 |
    | `ENABLE_PLACEBLOCK` | `2` | 🔵 允许放置方块 |
    | `ENABLE_SWITCHSHORTCUT` | `3` | 🔵 允许切换快捷栏 |
    | `HP_RECOVER` | `3` | 🔵 生命恢复速度 |
    | `ENABLE_OPERATEBLOCK` | `4` | 🔵 允许操作方块 |
    | `LIFE_NUM` | `4` | 🔵 剩余生命数 |
    | `ENABLE_ROTATINGCAMERA` | `5` | 🔵 允许旋转视角 |
    | `MAX_HUNGER` | `5` | 🔵 最大饥饿度 |
    | `CUR_HUNGER` | `6` | 🔵 当前饥饿度 |
    | `MAX_OXYGEN` | `7` | 🔵 最大氧气 |
    | `CUR_OXYGEN` | `8` | 🔵 当前氧气 |
    | `ENABLE_DESTROYBLOCK` | `8` | 🔵 允许破坏方块 |
    | `RECOVER_OXYGEN` | `9` | 🔵 氧气恢复速度 |
    | `WALK_SPEED` | `10` | 🔵 行走速度 |
    | `RUN_SPEED` | `11` | 🔵 奔跑速度 |
    | `SNEAK_SPEED` | `12` | 🔵 潜行速度 |
    | `SWIN_SPEED` | `13` | 🔵 游泳速度 |
    | `JUMP_POWER` | `14` | 🔵 跳跃力 |
    | `WEIGHT` | `15` | 🔵 负重 |
    | `DODGE` | `16` | 🔵 闪避 |
    | `ENABLE_USEITEM` | `16` | 🔵 允许使用道具 |
    | `ATK_MELEE` | `17` | 🔵 近战攻击 |
    | `ATK_REMOTE` | `18` | 🔵 远程攻击 |
    | `DEF_MELEE` | `19` | 🔵 近战防御 |
    | `DEF_REMOTE` | `20` | 🔵 远程防御 |
    | `DIMENSION` | `21` | 🔵 体型尺寸 |
    | `SCORE` | `22` | 🔵 分数 |
    | `LEVEL` | `23` | 🔵 等级 |
    | `DEF_CHAOS` | `24` | 🔵 混沌防御 |
    | `PACK_SIZE` | `25` | 🔵 背包容量 |
    | `CUR_LEVELEXP` | `26` | 🔵 当前等级经验 |
    | `CUR_LEVEL` | `27` | 🔵 当前等级进度 |
    | `CUR_STRENGTH` | `28` | 🔵 当前体力 |
    | `MAX_STRENGTH` | `29` | 🔵 最大体力 |
    | `STRENGTH_RECOVER` | `30` | 🔵 体力恢复速度 |
    | `ATK_PHYSICAL` | `31` | 🔵 物理攻击 |
    | `ENABLE_ATTACK` | `32` | 🔵 允许攻击 |
    | `ATK_MAGIC` | `32` | 🔵 魔法攻击 |
    | `DEF_PHYSICAL` | `33` | 🔵 物理防御 |
    | `DEF_MAGIC` | `34` | 🔵 魔法防御 |
    | `CUR_ARMOR` | `35` | 🔵 当前护甲 |
    | `MAX_ARMOR` | `36` | 🔵 最大护甲 |
    | `DAMAGED_ZOMBIE` | `37` | 🔵 对僵尸伤害 |
    | `ATK_FIREARM` | `38` | 🔵 枪械攻击 |
    | `CUR_GRAVITY` | `39` | 🔵 当前重力 |
    | `ENABLE_BEATTACKED` | `64` | 🔵 可被攻击 |
    | `ENABLE_BEKILLED` | `128` | 🔵 可被击杀 |
    | `ENABLE_PICKUP` | `256` | 🔵 可拾取物品 |
    | `ENABLE_DEATHDROPITEM` | `512` | 🔵 死亡掉落物品 |
    | `ENABLE_VEHICLEAUTOFORWARD` | `1024` | 🔵 载具自动前进 |
    | `ENABLE_DISCARDITEM` | `2048` | 🔵 允许丢弃道具 |
    | `ENABLE_FORBIFIRE` | `2097152` | 🔵 禁止开火 |
    | `ENABLE_FORBIDDODGEANIM` | `4194304` | 🔵 禁止闪避动作 |

### PLAYERMOTION（玩家动作） {#worldenum-playermotion}

玩家动作状态位。`STATIC`–`FALL_GROUND` 为位掩码可组合；`TURNBACK` 及以上是特殊动作事件值，不要按顺序遍历或做范围判断。

??? note "常量表（11 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `STATIC` | `0` | 🔵 静止 |
    | `WALK` | `1` | 🔵 行走 |
    | `RUN` | `2` | 🔵 奔跑 |
    | `JUMP` | `4` | 🔵 跳跃 |
    | `JUMP_TWICE` | `8` | 🔵 二段跳 |
    | `SNEAK` | `16` | 🔵 潜行 |
    | `FALL_GROUND` | `32` | 🔵 落地 |
    | `TURNBACK` | `1000000` | 🔵 转身 |
    | `UP` | `1000001` | 🔵 上升 |
    | `DOWN` | `1000002` | 🔵 下降 |
    | `FALL` | `1000003` | 🔵 下落 |

### PixelUnits（像素单位） {#worldenum-pixelunits}

自定义 UI 尺寸单位：百分比或绝对值（像素）。

??? note "常量表（2 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Percentage` | `1` | 🟢 百分比 |
    | `Value` | `2` | 🟢 绝对值 |

### PlayerRelations（玩家关系） {#worldenum-playerrelations}

玩家社交关系（内置社交界面）类型：`CollectMaps` 收藏地图、`EvaluateMaps` 评价地图、`InviteFriend` 邀请好友。取值与 `InnerPopUpview` 中的同名界面一致（关注作者界面只登记在 `InnerPopUpview` 里）。

??? note "常量表（3 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `FollowTheAuthor` | `1` | 🔵 关注作者 |
    | `CollectMaps` | `2` | 🔵 收藏地图 |
    | `EvaluateMaps` | `3` | 🔵 评价地图 |

### QQMUSICOP（背景音乐操作） {#worldenum-qqmusicop}

背景音乐操作：暂停、继续播放、停止。

??? note "常量表（3 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `PAUSE` | `0` | 🔵 暂停 |
    | `RESUME` | `1` | 🔵 继续播放 |
    | `STOP` | `2` | 🔵 停止 |

### RELATIVECAMPTYPE（相对阵营） {#worldenum-relativecamptype}

相对阵营（相对当前对象）：友方、敌方、中立、任意。

??? note "常量表（4 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `FRIENDLY` | `1` | 🔵 友方 |
    | `ENEMY` | `2` | 🔵 敌方 |
    | `NEUTRAL` | `3` | 🔵 中立 |
    | `ANY` | `999` | 🔵 任意 |

### RESLIBTYPE（资源库类型） {#worldenum-reslibtype}

资源库类型，用于指定要加载或查询的资源种类。

??? note "常量表（6 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `NONE` | `0` | 🔵 无 |
    | `BLOCK` | `1` | 🔵 方块 |
    | `ITEM` | `2` | 🔵 道具 |
    | `MONSTER` | `3` | 🔵 怪物 |
    | `PARTICLE` | `4` | 🔵 粒子 |
    | `SOUND` | `5` | 🔵 音效 |

### SKYBOXATTR（天空盒参数） {#worldenum-skyboxattr}

天空盒数值参数：日月大小、星空/云层、雾距、水体与光照强度等。

??? note "常量表（14 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `SUNSCALE` | `1` | 🔵 太阳大小 |
    | `MOONSCALE` | `2` | 🔵 月亮大小 |
    | `STARDENSITY` | `3` | 🔵 星星密度 |
    | `CLOUDSPEED` | `4` | 🔵 云层速度 |
    | `CLOUDENSITY` | `5` | 🔵 云层密度 |
    | `CLOUDHIGH` | `6` | 🔵 云层高度 |
    | `FOGREMINDIS` | `7` | 🔵 雾近端距离 |
    | `FOGREMAXDIS` | `8` | 🔵 雾远端距离 |
    | `TEMPLATE` | `9` | 🔵 天空盒模板 |
    | `WATERTRANSPARENCY` | `10` | 🔵 水体透明度 |
    | `WATERMIRRORNESS` | `11` | 🔵 水面镜面反射 |
    | `WINDSTRENGTH` | `12` | 🔵 风力强度 |
    | `DIRECTIONALLIGHTINTENSITY` | `13` | 🔵 平行光强度 |
    | `AMBIENTLIGHTINTENSITY` | `14` | 🔵 环境光强度 |

### SKYBOXCOLOR（天空盒颜色） {#worldenum-skyboxcolor}

天空盒可调颜色项。`ENVCOLOR` 为整体环境色，与 `AMBIENTLIGHTCOLOR`（环境光颜色）含义不同；顶部/中部/底部三段构成天空渐变。

??? note "常量表（12 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `TOPCOLOR` | `1` | 🔵 天空顶部颜色 |
    | `MIDDLECOLOR` | `2` | 🔵 天空中部颜色 |
    | `BOTTOMCOLOR` | `3` | 🔵 天空底部颜色 |
    | `LIGHTCOLOR` | `4` | 🔵 光照颜色 |
    | `ENVCOLOR` | `5` | 🔵 环境色 |
    | `SUNCOLOR` | `6` | 🔵 太阳颜色 |
    | `MOONCOLOR` | `7` | 🔵 月亮颜色 |
    | `CLOUDCOLOR` | `8` | 🔵 云层颜色 |
    | `FOGCOLOR` | `9` | 🔵 雾颜色 |
    | `WATERCOLOR` | `10` | 🔵 水面颜色 |
    | `DIRECTIONALLIGHTCOLOR` | `11` | 🔵 平行光颜色 |
    | `AMBIENTLIGHTCOLOR` | `12` | 🔵 环境光颜色 |

### SKYBOXFILTER（天空盒滤镜） {#worldenum-skyboxfilter}

天空盒后处理滤镜参数。`FTM*` 为胶片色调映射曲线参数，`LUT` 为调色查找表，`BLOOMTHRESHOLD` 为泛光阈值。

??? note "常量表（15 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `CONTRAST` | `1` | 🔵 对比度 |
    | `SATURATION` | `2` | 🔵 饱和度 |
    | `FLOOD` | `3` | 🔵 泛光 |
    | `EXPOSURE` | `4` | 🔵 曝光 |
    | `VOLUMELIGHT` | `5` | 🔵 体积光 |
    | `GAMMA` | `6` | 🔵 伽马 |
    | `DOF` | `7` | 🔵 景深 |
    | `COLOR` | `8` | 🔵 颜色滤镜 |
    | `LUT` | `9` | 🔵 调色查找表 |
    | `TEMPLATE` | `10` | 🔵 滤镜模板 |
    | `FTMSLOPE` | `11` | 🔵 胶片曲线斜率 |
    | `FTMTOE` | `12` | 🔵 胶片曲线趾部 |
    | `FTMSHOULDER` | `13` | 🔵 胶片曲线肩部 |
    | `FTMBLACKCLIP` | `14` | 🔵 胶片黑场裁切 |
    | `BLOOMTHRESHOLD` | `15` | 🔵 泛光阈值 |

### SKYBOXFILTERSWITCH（天空盒滤镜开关） {#worldenum-skyboxfilterswitch}

天空盒滤镜开关，目前只有景深开关。

??? note "常量表（1 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `DOFENABLE` | `1` | 🔵 景深开关 |

### SKYBOXMAP（天空盒贴图） {#worldenum-skyboxmap}

天空盒贴图槽位：天空、太阳、月亮。

??? note "常量表（3 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `SKYMAP` | `1` | 🔵 天空贴图 |
    | `SUNMAP` | `2` | 🔵 太阳贴图 |
    | `MOONMAP` | `3` | 🔵 月亮贴图 |

### SKYBOXPARTICLE（天空盒环境粒子） {#worldenum-skyboxparticle}

天空盒环境粒子参数。`STRENGTH` 是粒子强度，`RANDOMNESS` 是随机扰动程度。

??? note "常量表（4 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `STRENGTH` | `1` | 🔵 粒子强度 |
    | `RANGE` | `2` | 🔵 影响范围 |
    | `SPEED` | `3` | 🔵 粒子速度 |
    | `RANDOMNESS` | `4` | 🔵 随机度 |

### SKYBOXSWITCH（天空盒开关） {#worldenum-skyboxswitch}

天空盒效果开关，目前只有雾效开关。

??? note "常量表（1 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `FOGENABLE` | `1` | 🔵 雾效开关 |

### SORT（排序方向） {#worldenum-sort}

排序方向：`UP` 升序，`DOWN` 降序。

??? note "常量表（2 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `UP` | `0` | 🔵 升序 |
    | `DOWN` | `1` | 🔵 降序 |

### STORAGEID（储物箱方块） {#worldenum-storageid}

储物箱相关方块 ID：`BOX` 为箱体，`BOXROW`/`BOXCOL` 为箱子的行/列扩展方块。

??? note "常量表（3 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `STORAGEID_BOX` | `801` | 🔵 储物箱 |
    | `STORAGEID_BOXROW` | `1180` | 🔵 储物箱行数方块 |
    | `STORAGEID_BOXCOL` | `1181` | 🔵 储物箱列数方块 |

### SkyboxAttrNoTime（天空盒参数） {#worldenum-skyboxattrnotime}

天空盒 PBR 参数，不受昼夜时间影响：金属度与粗糙度。

??? note "常量表（2 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Metallic` | `1` | 🟢 整体金属度 |
    | `Roughness` | `2` | 🟢 整体粗糙度 |

### TEAMATTR（队伍属性） {#worldenum-teamattr}

队伍属性 ID，用于读写队伍人数与分数。

??? note "常量表（2 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `PLAYER_NUM` | `1` | 🔵 队伍人数 |
    | `SCORE` | `2` | 🔵 队伍分数 |

### TEAM_RESULTS（队伍结算结果） {#worldenum-teamresults}

队伍对局结算结果。`TEAM_RESULTS_NONE` 表示尚未结算，`TEAM_RESULTS_DOGFALL` 为平局。

??? note "常量表（4 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `TEAM_RESULTS_NONE` | `0` | 🔵 未结算 |
    | `TEAM_RESULTS_WIN` | `1` | 🔵 胜利 |
    | `TEAM_RESULTS_LOSE` | `2` | 🔵 失败 |
    | `TEAM_RESULTS_DOGFALL` | `3` | 🔵 平局 |

### TerrainType（游戏地形） {#worldenum-terraintype}

地形生成类型：`TERRAIN_FLAT` 为超平坦，`TERRAIN_NORMAL` 为普通地形。与脚本环境枚举 `TerrainType` 语义相同但常量命名不同。

??? note "常量表（2 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `TERRAIN_FLAT` | `0` | 🔵 超平坦地形 |
    | `TERRAIN_NORMAL` | `1` | 🔵 普通地形 |

### VARTYPE（变量类型） {#worldenum-vartype}

触发器变量类型。单值类型与 `*GROUP` 组类型成对出现；读写变量时类型必须与实际存储的值一致，否则会取不到或写入失败。

??? note "常量表（24 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `POSITION` | `1` | 🔵 坐标 |
    | `AREAINS` | `2` | 🔵 区域 |
    | `NUMBER` | `3` | 🔵 数值 |
    | `STRING` | `4` | 🔵 字符串 |
    | `BOOLEAN` | `5` | 🔵 布尔 |
    | `PLAYER` | `6` | 🔵 玩家 |
    | `PLAYERGROUP` | `7` | 🔵 玩家组 |
    | `BLOCKTYPE` | `8` | 🔵 方块类型 |
    | `ITEMTYPE` | `9` | 🔵 道具类型 |
    | `CREATURE` | `10` | 🔵 生物 |
    | `ACTORID` | `11` | 🔵 对象 ID |
    | `CREATUREGROUP` | `12` | 🔵 生物组 |
    | `TIMER` | `13` | 🔵 计时器 |
    | `EFFECTTYPE` | `14` | 🔵 特效类型 |
    | `SITEGROUP` | `15` | 🔵 站点组 |
    | `AREAGROUP` | `16` | 🔵 区域组 |
    | `NUMBERGROUP` | `17` | 🔵 数值组 |
    | `STRINGGROUP` | `18` | 🔵 字符串组 |
    | `BOOLEANGROUP` | `19` | 🔵 布尔组 |
    | `BLOCKTYPEGROUP` | `20` | 🔵 方块类型组 |
    | `ITEMTYPEGROUP` | `21` | 🔵 道具类型组 |
    | `CREATURETYPEGROUP` | `22` | 🔵 生物类型组 |
    | `TIMERGROUP` | `23` | 🔵 计时器组 |
    | `EFFECTTYPEGROUP` | `24` | 🔵 特效类型组 |

### VIEDOPLAYMODE（视频播放模式） {#worldenum-viedoplaymode}

视频播放模式：`REPEAT` 循环，`ONCE` 只播一次。注意源码中枚举名拼写为 `VIEDO`（非 VIDEO）。

??? note "常量表（2 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `REPEAT` | `1` | 🔵 循环播放 |
    | `ONCE` | `2` | 🔵 播放一次 |

### VIEWPORTTYPE（视口方位） {#worldenum-viewporttype}

摄像机视口方位。`BACK2VIEW` 为反向（回看）视角，`CUSTOMVIEW` 交给自定义视角系统。

??? note "常量表（6 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `MAINVIEW` | `0` | 🔵 主视角 |
    | `BACKVIEW` | `1` | 🔵 后视角 |
    | `FRONTVIEW` | `2` | 🔵 前视角 |
    | `BACK2VIEW` | `3` | 🔵 反向视角 |
    | `TOPVIEW` | `4` | 🔵 俯视角 |
    | `CUSTOMVIEW` | `5` | 🔵 自定义视角 |

### VerticalOffset（垂直偏移） {#worldenum-verticaloffset}

垂直对齐方式：居上、居中、居下。

??? note "常量表（3 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `Top` | `1` | 🟢 居上 |
    | `Centered` | `2` | 🟢 居中 |
    | `Bottom` | `3` | 🟢 居下 |

### WEATHERGROUP（天气组） {#worldenum-weathergroup}

地形/区域对应的天气组，决定该区域会出现的天气集合。

??? note "常量表（9 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `COMMON` | `1` | 🔵 通用 |
    | `OCEAN` | `2` | 🔵 海洋 |
    | `DESERT` | `3` | 🔵 沙漠 |
    | `FRIGIDZONE` | `4` | 🔵 极寒地带 |
    | `COLDZONE` | `5` | 🔵 寒冷地带 |
    | `VOLCANO` | `6` | 🔵 火山 |
    | `NUNJA` | `7` | 🔵 忍者地形 |
    | `PLAIN` | `8` | 🔵 平原 |
    | `AIRISLAND` | `9` | 🔵 空岛 |

### WEATHERSTATUS（天气状态） {#worldenum-weatherstatus}

天气状态值，供天气组/天气切换接口使用。`SHINE_AND_RAIN` 为晴雨交替，`BADWEATHER` 表示进入随机恶劣天气。

??? note "常量表（9 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `SHINE_AND_RAIN` | `0` | 🔵 晴雨交替 |
    | `SHINE` | `1` | 🔵 晴天 |
    | `RAIN` | `2` | 🔵 雨天 |
    | `THUNDERWEATHER` | `3` | 🔵 雷雨 |
    | `BADWEATHER` | `4` | 🔵 恶劣天气 |
    | `SNOWWEATHER` | `5` | 🔵 降雪 |
    | `SANDDUSTSTORMWEATHER` | `6` | 🔵 沙尘暴 |
    | `TEMPESTWEATHER` | `7` | 🔵 暴雨 |
    | `BLIZZARDWEATHER` | `8` | 🔵 暴风雪 |

### WOKESTAGE（工作台方块） {#worldenum-wokestage}

工作台方块 ID，用于判断工作台种类或强制打开对应界面。

??? note "常量表（3 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `BLOCK_CRAFTTABLE` | `800` | 🔵 合成台 |
    | `BLOCK_REPAIRTABLE` | `824` | 🔵 修理台 |
    | `BLOCK_ENCHANTTABLE` | `833` | 🔵 附魔台 |

### WeatherType（天气类型） {#worldenum-weathertype}

天气类型 ID。`Rain` / `Snow` / `Sandstorm` / `Volcano` 等由引擎天气控制，`VoidNight` / `ZombieWave` 是特殊玩法天气；`None` 与 `WEATHRT_NONE` 都表示无天气（值同为 0，属历史遗留别名）。局部/分组天气请改用 `GroupWeatherType`，两套枚举不可混用。

??? note "常量表（10 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `WEATHRT_NONE` | `0` | 🔵 无天气 |
    | `WEATHER_SUNSHINE` | `1` | 🔵 晴天 |
    | `WEATHER_RAIN` | `2` | 🔵 雨天 |
    | `WEATHER_SANDSTORM` | `3` | 🔵 沙尘暴 |
    | `WEATHER_SNOW` | `4` | 🔵 下雪 |
    | `UNDER_WATER` | `5` | 🔵 水下 |
    | `VOLCANO` | `6` | 🔵 火山 |
    | `CUSTOM` | `7` | 🔵 自定义天气 |
    | `VOID_NIGHT` | `8` | 🔵 虚空之夜 |
    | `ZOMBIE_WAVE` | `9` | 🔵 尸潮 |

### WorldType（游戏模式） {#worldenum-worldtype}

世界（房间）的运行类型，用于判断当前处于单人存档、玩法编辑/运行、录制回放还是沙盒节点联机环境。脚本环境枚举中也有 `WorldType`，两套常量名与取值不同，**不可混用**。

??? note "常量表（11 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `OWTYPE_SINGLE` | `0` | 🔵 单人存档 |
    | `OWTYPE_CREATE` | `1` | 🔵 创建世界 |
    | `OWTYPE_EXTREMITY` | `2` | 🔵 极限模式 |
    | `OWTYPE_CREATE_RUNGAME` | `3` | 🔵 创建并进入游戏 |
    | `OWTYPE_GAMEMAKER` | `4` | 🔵 开发者玩法（编辑态） |
    | `OWTYPE_GAMEMAKER_RUN` | `5` | 🔵 开发者玩法（运行态） |
    | `OWTYPE_FREEMODE` | `6` | 🔵 自由模式 |
    | `OWTYPE_RECORD` | `9` | 🔵 录制回放 |
    | `OWTYPE_GAMEMAKER_STUDIO_EDIT` | `10` | 🔵 玩法工坊（编辑态） |
    | `OWTYPE_GAMEMAKER_SANDBOXNODE_RUN` | `11` | 🔵 沙盒节点运行 |
    | `OWTYPE_GAMEMAKER_STUDIO_RUN` | `12` | 🔵 玩法工坊（运行态） |

## 三、原生枚举（游戏 DLL 挖掘）

Lua 源码未定义、由引擎原生注册的枚举。这些枚举通常**透传给原生接口**，脚本里以整数传入。来源：`libSandboxGame.dll` / `libSandboxEngine.dll` / `libIWorld.dll` 的常量名表；值未知的条目显示为 `—`（仅列常量名）。

### BlockDropType {#native-blockdroptype}

`Block:GetBlockDropItemType(blockid, itype)` 的 `itype` 取值，决定读取方块定义里的哪一组掉落配置。属于引擎内部枚举，Lua 层未定义常量名，脚本中直接传对应整数。

使用该枚举的接口：

- [`Block:GetBlockDropItemType`](services/Block.md#getblockdropitemtype) —— 参数 `itype`

??? note "常量表（3 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `HandMine` | `1` | 🔵 徒手挖掘掉落 |
    | `ToolMine1` | `2` | 🔵 工具挖掘掉落（第 1 组） |
    | `ToolMine2` | `3` | 🔵 工具挖掘掉落（第 2 组） |

### ItemType（道具类型） {#native-itemtype}

`Item:GetItemType(itemid)` 的返回值——道具在配置表里的类别（源码 `Item.lua` 里是 `return itemdef.Type`）。常量名取自客户端 `libsandboxengine.dll` 的 `ITEM_TYPE_*` 常量名表（表中顺序即声明顺序），源码 `gameobjectservice.lua` 的 `def.Type == ITEM_TYPE_*` 分支顺序与之吻合。该枚举在二进制里以编译期常量直接参与比较，未以数据表形式保存数值，故**值列按声明顺序推得**（`ITEM_TYPE_NULL` = 0）。

使用该枚举的接口：

- [`Item:GetItemType`](services/Item.md#getitemtype) —— 返回值

??? note "常量表（20 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `ITEM_TYPE_NULL` | `0` | 🔵 空 / 未定义 |
    | `ITEM_TYPE_BLOCK` | `1` | 🔵 方块 |
    | `ITEM_TYPE_MISC` | `2` | 🔵 杂物 |
    | `ITEM_TYPE_TOOL` | `3` | 🔵 工具 |
    | `ITEM_TYPE_GROUP` | `4` | 🔵 组（道具组） |
    | `ITEM_TYPE_MONSTER` | `5` | 🔵 怪物 |
    | `ITEM_TYPE_ACCOUNT` | `6` | 🔵 账号 |
    | `ITEM_TYPE_BOW` | `7` | 🔵 弓 |
    | `ITEM_TYPE_PROJECTILE` | `8` | 🔵 投掷物 |
    | `ITEM_TYPE_EQUIP` | `9` | 🔵 装备 |
    | `ITEM_TYPE_GUN` | `10` | 🔵 枪械 |
    | `ITEM_TYPE_FOOD` | `11` | 🔵 食物 |
    | `ITEM_TYPE_TOOL_PROJECTILE` | `12` | 🔵 工具-投掷物 |
    | `ITEM_TYPE_TOOL_FOOD` | `13` | 🔵 工具-食物 |
    | `ITEM_TYPE_BLOCK_FOOD` | `14` | 🔵 方块-食物 |
    | `ITEM_TYPE_PACK` | `15` | 🔵 包裹 |
    | `ITEM_TYPE_VEHICLE` | `16` | 🔵 载具 |
    | `ITEM_TYPE_PASSPORT` | `17` | 🔵 通行证 |
    | `ITEM_TYPE_MUSIC` | `18` | 🔵 音乐 |
    | `ITEM_TYPE_MOD` | `19` | 🔵 模组 |

## 四、服务返回状态码（源码常量）

服务方法直接 `return` 的数字状态码。源码里写的是**字面量**（如 `return -2`），**脚本里不能写 `PlanetStatus.ERR_NOT_HOST` 这种形式**；表中「常量」列只是便于检索与跳转的文档标识，判断时请直接与数字比较。

### PlanetStatus（星球接口状态码） {#service-planetstatus}

`Planet` 创建 / 预载 / 传送类方法的返回状态码（源码 `services/Planet.lua` 里是**字面量**，不存在 `PlanetStatus.xxx` 这样的脚本常量）。表中「常量」列只是便于检索的文档标识，脚本里请**直接与数字比较**：`local code = Planet:CreatePlanet(...); if code == 1 then ... end`。

使用该枚举的接口：

- [`Planet:CreatePlanet`](services/Planet.md#createplanet) —— 返回值
- [`Planet:TeleportToPlanet`](services/Planet.md#teleporttoplanet) —— 返回值
- [`Planet:PreloadPlanet`](services/Planet.md#preloadplanet) —— 返回值

??? note "常量表（11 项）"

    | 常量 | 值 | 中文 |
    | --- | --- | --- |
    | `ERR_TTL` | `-11` | 🔵 ttlSec 非法（非数值或小于等于 0） |
    | `ERR_LIMIT` | `-10` | 🔵 已达本局星球创建上限（16） |
    | `ERR_ENV` | `-9` | 🔵 当前环境 / 模式不支持星球玩法 |
    | `ERR_TELEPORT` | `-7` | 🔵 传送失败（存在未被传走的玩家） |
    | `ERR_UIN` | `-6` | 🔵 玩家 uin 非法 / 不在线 |
    | `ERR_PRELOAD` | `-5` | 🔵 区块预加载失败 |
    | `ERR_POS` | `-4` | 🔵 坐标非法（缺字段或非数值） |
    | `ERR_CREATE_WORLD` | `-3` | 🔵 星球世界创建失败 |
    | `ERR_NOT_HOST` | `-2` | 🔵 非主机调用 |
    | `ERR_PREFAB` | `-1` | 🔵 prefabId 非法或无法解析为资源ID |
    | `SUCCESS` | `1` | 🔵 成功 |

## 五、容器格子索引（原生常量） {#grid-container-index}

背包 / 容器 / 界面格子用**全局整数索引**定位，各容器占一段（多数按 **1000** 一段）。下列常量由客户端原生注册（来自 `libSandboxGame.dll`，**非 Lua 定义**），其中仅 `BACKPACK / SHORTCUT / STORAGE / EQUIP / SHORTCUTEX` 进入脚本白名单 `_ScriptFenv_G_`。

> 数值取自 `libSandboxGame.dll` 二进制（已用已知值交叉验证）；中文名按常量名推断，仅供参考。

??? note "常量表（66 项）"

    | 常量 | 值 | 中文（推断） |
    | --- | ---: | --- |
    | `ACTORMODEL_START_INDEX` | -1 | 哨兵值 |
    | `BACKPACK_START_INDEX` | 0 | 背包 |
    | `SHORTCUT_START_INDEX` | 1000 | 快捷栏 |
    | `GRID_INDEX` | 1000 | 通用网格基准 |
    | `MINICRAFT_START_INDEX` | 2000 | 迷你合成 |
    | `STORAGE_START_INDEX` | 3000 | 储物箱 / 方块容器 |
    | `CRAFT_START_INDEX` | 4000 | 合成（工作台） |
    | `COMMON_START_INDEX` | 6000 | 通用容器 |
    | `MOUSE_PICKITEM_INDEX` | 7000 | 鼠标手持格 |
    | `EQUIP_START_INDEX` | 8000 | 装备栏 |
    | `FURNACE_START_INDEX` | 9000 | 熔炉 |
    | `PRODUCT_LIST_TWO_INDEX` | 10000 | 第二产物列表 |
    | `COMMON_PRODUCT_LIST_INDEX` | 11000 | 通用产物列表 |
    | `EQUIP_PRODUCT_LIST_INDEX` | 12000 | 装备产物列表 |
    | `BUILD_PRODUCT_LIST_INDEX` | 13000 | 建造产物列表 |
    | `MACHINE_PRODUCT_LIST_INDEX` | 14000 | 机械产物列表 |
    | `REPAIR_START_INDEX` | 15000 | 修理 |
    | `ENCHANT_START_INDEX` | 16000 | 附魔 |
    | `SIGNS_START_INDEX` | 17000 | 告示牌 |
    | `NPCTRADE_START_INDEX` | 18000 | NPC 交易 |
    | `FUNNEL_START_INDEX` | 19000 | 漏斗 |
    | `EMITTER_START_INDEX` | 20000 | 发射器 |
    | `HORSE_EQUIP_INDEX` | 21000 | 马装备 |
    | `SENSOR_START_INDEX` | 22000 | 传感器 |
    | `RECIPE_PRODUCT_LIST_INDEX` | 23000 | 配方产物列表 |
    | `FURNACE_OXY_START_INDEX` | 24000 | 熔炉（氧气） |
    | `INTERPRETER_START_INDEX` | 25000 | 指令 / 解释器 |
    | `BLUEPRINT_START_INDEX` | 26000 | 图纸 |
    | `BUILDBLUEPRINT_START_INDEX` | 27000 | 建造图纸 |
    | `COLLIDER_START_INDEX` | 28000 | 碰撞器 |
    | `CUSTOMMODEL_START_INDEX` | 29000 | 自定义模型 |
    | `BRUSHMONSTER_START_INDEX` | 30000 | 刷怪 |
    | `BOOKCABINET_START_INDEX` | 31000 | 书架 |
    | `EDITBOOK_START_INDEX` | 32000 | 书编辑 |
    | `VEHICLE_START_INDEX` | 33000 | 载具 |
    | `ACTIONER_START_INDEX` | 34000 | 动作器 |
    | `DRIVER_SEAT_START_INDEX` | 35000 | 驾驶座 |
    | `SENSOR_VALUE_START_INDEX` | 36000 | 传感器数值 |
    | `BONFIRE_START_INDEX` | 37000 | 篝火 |
    | `WORKSITE_START_INDEX` | 38000 | 工地 / 工作台 |
    | `TOMBSTONE_STRAT_INDEX` | 39000 | 墓碑（源码拼写 Strat） |
    | `ALTAR_STRAT_INDEX` | 40000 | 祭坛（源码拼写 Strat） |
    | `TAMED_MOB_START_INDEX` | 41000 | 驯服生物 |
    | `SHORTCUTEX_START_INDEX` | 42000 | 扩展快捷栏 |
    | `POT_START_INDEX` | 43000 | 锅 / 烹饪 |
    | `COOKING_PRODUCT_LIST_INDEX` | 44000 | 烹饪产物列表 |
    | `RUNE_INLAY_CONTAINER_INDEX` | 45000 | 符文镶嵌 |
    | `RUNE_MERGE_CONTAINER_INDEX` | 46000 | 符文合并 |
    | `RUNE_AUTH_CONTAINER_INDEX` | 47000 | 符文鉴定 |
    | `MINI_CLUB_INDEX` | 48000 | 迷你俱乐部 |
    | `PROPS_PRODUCT_LIST_INDEX` | 49000 | 道具产物列表 |
    | `MATERIAL_PRODUCT_LIST_INDEX` | 50000 | 材料产物列表 |
    | `DECORATE_PRODUCT_LIST_INDEX` | 51000 | 装饰产物列表 |
    | `SHORTCUT_SINGLE_INDEX` | 53000 | 单格快捷栏 |
    | `DETECTIONPIPE_START_INDEX` | 54000 | 检测管道 |
    | `MANUAL_EMITTER_START_INDEX` | 55000 | 手动发射器 |
    | `NEWPOT_START_INDEX` | 57000 | 新锅 |
    | `EXT_BACKPACK_START_INDEX` | 58000 | 扩展背包 |
    | `AUTO_ROAD_INDEX` | 59000 | 自动道路 |
    | `AUTO_COMPOSE_INDEX` | 60000 | 自动合成 |
    | `MECHA_FUNNEL_START_INDEX` | 61000 | 机械漏斗 |
    | `AUTO_HARVESTER_INDEX` | 62000 | 自动收割 |
    | `AUTO_PLACE_BLOCK_INDEX` | 63000 | 自动放置方块 |
    | `WORLDBLUEPRINT_START_INDEX` | 64000 | 世界图纸 |
    | `WORLDBUILDBLUEPRINT_START_INDEX` | 65000 | 世界建造图纸 |
    | `REFINABLE_START_INDEX` | 66000 | 可精炼 |
