# World 世界管理接口

> **realG 环境调用方式**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。
> 在 realG 中，请把调用前缀 `World:` 替换为 `ServiceEnv.World:`（推荐，带框架包装与限频/日志）；也可用未包装的 `Service.World:`。
> 方法签名末尾的参数列表、返回值、说明与示例均保持官方 UGC 环境写法，参数语义不变。

---


> 本页方法**签名以 3.0 引擎源码 `services/World.lua` 为准**；**说明优先采用官方 Wiki**，官方未收录的接口由源码推断生成。
> **调用前缀**：`World` （即源码中的 `local World = {}` 类）。
> 说明来源约定：标注「（来源：官方 Wiki）」的为官方文档原文；标注「由源码推断」的为基于引擎源码的推断，请以游戏内实际表现为准。

本类共提取 **133** 个公开方法（其中 **72** 个有官方 Wiki 说明）。

> API 可用性（DevApiCfg）：可调用 **86** ｜ 🔒 仅 services **44** ｜ 🚫 未登记 **3**。
> 调用限制（DevApiCfg）：🔐 白名单 **3** ｜ ⏱ 限频 **0** ｜ 🔁 同步参数/重发 **4**（逐条写在每个接口的「调用限制」里）。
> 标记说明：**无标记** = 登记于 `devServices`，组件脚本可直接调用；🔒 = 仅在 `services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）；🚫 = `services` / `devServices` 均未登记；🔐 = 带 `[DevApiRType.WhiteList]` 白名单限制（需命中白名单才可调用）；⏱ = 带 `TimeLimit` / `Uin_TimeLimit` 限频。标记可叠加，如 `🔒🔐`、`🔐⏱`。

## 方法列表

| 方法 | 简介 |
| --- | --- |
| [GetAllPlayers](#getallplayers) | 📘 获取当前地图中全部玩家对象ID列表（可按存活/死亡筛选） |
| [GetBiomeDesc](#getbiomedesc) 🔒 | 💡 获取生物群系定义 |
| [GetBiomeGroup](#getbiomegroup) | 📘 获取指定位置的地形组类型；取不到返回 nil |
| [GetBiomeType](#getbiometype) | 📘 获取指定位置的地形类型；取不到返回 nil |
| [CheckBlockIsReplaceable](#checkblockisreplaceable) 🔒 | 💡 检测指定坐标的 Mod 方块是否可替换 |
| [FindCanSpawnMobPosList](#findcanspawnmobposlist) | 📘 获取指定中心点周围，以设置的半径为范围的「可刷怪」位置列表，可选是否把中心点也算 |
| [IsChunkLoaded](#ischunkloaded) | 📘 判断某个区块是否已加载 |
| [SetChunkRectAlwaysLoaded](#setchunkrectalwaysloaded) 🔐 | 💡 设置一个矩形区块区域常驻加载 |
| [GetCurMapId](#getcurmapid) | 💡 获取当前地图ID |
| [GetCurrMapId](#getcurrmapid) 🔒 | 💡 获取当前地图ID（GetCurMapId 的等价别名） |
| [GetDateFromTime](#getdatefromtime) | 📘 把时间戳拆出指定字段（年/月/日/时/分/秒等） |
| [GetDateStringFromTime](#getdatestringfromtime) | 💡 将时间戳转换为日期时间字符串 |
| [GetDay](#getday) | 📘 获取当前世界过了多少天 |
| [IsDaytime](#isdaytime) | 📘 当前是否为白天 |
| [CalcDirectionByAngle](#calcdirectionbyangle) | 📘 把水平角和俯仰角转换为方向向量 |
| [CalcDirectionByCoord](#calcdirectionbycoord) | 📘 不做任何数学换算，只是把三个坐标放进一张表里 |
| [CalcDirectionByPos2Pos](#calcdirectionbypos2pos) | 📘 计算从位置1指向位置2的单位方向向量 |
| [CalcDirectionByYawAngle](#calcdirectionbyyawangle) | 📘 把局部球坐标方向转换为世界方向（忽略视角仰角） |
| [CalcDirectionByYawDirection](#calcdirectionbyyawdirection) | 📘 把局部坐标方向转换为世界方向（忽略视角仰角） |
| [GetDirRayDetection](#getdirraydetection) | 📘 从起点沿方向做射线检测，返回命中的对象/方块及命中位置 |
| [CalcDistance](#calcdistance) | 📘 计算两个三维坐标之间的直线距离 |
| [FindEcosystem](#findecosystem) | 📘 从起点附近搜索指定地形类型，找到则返回目标坐标，找不到返回 nil |
| [GetGameMode](#getgamemode) | 📘 获取当前游戏模式 |
| [GetGravity](#getgravity) | 📘 获取当前星球重力值 |
| [SetGravity](#setgravity) | 📘 设置当前星球的重力倍数（目前只支持当前星球） |
| [GetGroupWeather](#getgroupweather) | 📘 获取指定天气组当前的天气值 |
| [SetGroupWeather](#setgroupweather) | 📘 设置某个天气组的天气状态 |
| [GetHostWorldId](#gethostworldid) | 📘 获取主机所在星球ID |
| [GetHours](#gethours) | 📘 获取当前世界时间（小时） |
| [SetHours](#sethours) | 📘 把世界时间设置到某个小时（0~24） |
| [GetInnerViewEnable](#getinnerviewenable) 🔒 | 💡 获取某类内置视角的禁用状态 |
| [SetInnerViewEnable](#setinnerviewenable) | 📘 设置某类内置界面是否禁用 |
| [SetIsCreateSnow](#setiscreatesnow) 🔒 | 💡 设置是否允许生成雪 |
| [GetLightByPos](#getlightbypos) | 📘 获取指定位置的光照强度 |
| [SetLightByPos](#setlightbypos) | 📘 设置指定位置的方块光照强度<1.50+> |
| [GetLocalDate](#getlocaldate) | 📘 获取本地设备时间的指定字段 |
| [GetLocalDateString](#getlocaldatestring) | 📘 获取完整本地设备时间字符串 |
| [GetLoginSvrTime](#getloginsvrtime) 🔒 | 💡 获取登录服务器时间 |
| [GetMainPlayerPos](#getmainplayerpos) 🔒 | 💡 获取本机主玩家所在坐标 |
| [SetMapIconSettingCfg](#setmapiconsettingcfg) 🔒 | 💡 设置地图图标配置 |
| [GetMidJoin](#getmidjoin) 🔒 | 💡 获取是否允许中途加入 |
| [SetMidJoin](#setmidjoin) | 📘 设置是否允许中途加入 |
| [GetMiniMapFlagPos](#getminimapflagpos) 🔒 | 💡 获取小地图上指定标记的位置 |
| [SetMobSpawnDensity](#setmobspawndensity) | 💡 设置生物刷新密度 |
| [CanMobSpawnOnPosXZ](#canmobspawnonposxz) | 📘 在指定的 x、z 处从高度 y 向上查找，得到第一个可落脚刷怪的高度，找不到合适 |
| [FindNearActorListByDefId](#findnearactorlistbydefid) 🔒 | 💡 按配置ID查找指定半径内的角色列表 |
| [FindNearActorListByObjType](#findnearactorlistbyobjtype) 🔐 | 💡 根据对象查找邻近角色列表类型 |
| [FindNearActorListByTeam](#findnearactorlistbyteam) 🔒 | 💡 按队伍查找指定半径内的角色列表 |
| [FindNearCanSpawnMobPosList](#findnearcanspawnmobposlist) 🔒 | 💡 查找指定范围内可刷怪的位置列表 |
| [FindNearestActorByDefId](#findnearestactorbydefid) 🔒 | 💡 按配置ID查找最近的角色 |
| [FindNearestPlayerByPos](#findnearestplayerbypos) | 📘 以指定位置为中心、在半径范围内查找玩家，返回最近的玩家ID |
| [SetParticleEffectScale](#setparticleeffectscale) | 💡 设置粒子特效的缩放 |
| [SetParticleTransform](#setparticletransform) | 📘 调整指定位置的粒子特效偏移/旋转/缩放（支持单个或多个特效） |
| [SetPicAndShare](#setpicandshare) 🔒 | 💡 复制图片并打开分享界面 |
| [GetPlanetComponent](#getplanetcomponent) 🔒 | 💡 获取星球对象上指定名称的组件 |
| [SetPlantGrowRate](#setplantgrowrate) | 📘 设置农作物生长时间倍率（在原时间上乘以系数；不保存，退出游戏后失效） |
| [GetPlayerTotal](#getplayertotal) | 📘 获取当前玩家数量（可按存活/死亡筛选） |
| [GetRayBlock](#getrayblock) | 📘 从起点沿指定面/方向做射线检测，返回命中的方块ID（未命中返回nil） |
| [GetRayLength](#getraylength) | 📘 从起点到终点方向做射线检测，计算射线在遇到方块前的长度 |
| [GetServerDate](#getserverdate) | 📘 获取服务器时间的指定字段（云服模式下会回退到本地时间） |
| [GetServerDateString](#getserverdatestring) | 💡 获取服务器日期时间字符串 |
| [GetServerTimeMs](#getservertimems) 🔒 | 💡 获取服务器时间（毫秒） |
| [SetSkyBoxAttr](#setskyboxattr) | 📘 设置天空盒在指定时间点的属性参数 |
| [SetSkyBoxAttrWithNoTime](#setskyboxattrwithnotime) | 📘 设置天空盒属性参数（不带时间维度，直接作用于当前配置） |
| [SetSkyBoxColor](#setskyboxcolor) | 📘 设置天空盒在指定时间点的颜色参数 |
| [SetSkyBoxColorAnim](#setskyboxcoloranim) | 📘 给指定玩家设置天空盒颜色参数（带动画过渡） |
| [SetSkyBoxFilter](#setskyboxfilter) | 📘 给指定玩家设置天空盒滤镜参数（数值或颜色） |
| [SetSkyBoxFilterAnim](#setskyboxfilteranim) | 📘 给指定玩家设置天空盒滤镜参数（带动画过渡） |
| [SetSkyBoxFilterForMod](#setskyboxfilterformod) 🔒 | 💡 设置天空盒滤镜（Mod 专用） |
| [SetSkyBoxFilterSwitch](#setskyboxfilterswitch) 🔒 | 💡 设置天空盒滤镜开关（景深） |
| [SetSkyBoxMaps](#setskyboxmaps) | 📘 设置天空盒贴图 |
| [SetSkyBoxMapsAnim](#setskyboxmapsanim) | 📘 给指定玩家设置天空盒贴图（带动画过渡） |
| [SetSkyBoxSwitch](#setskyboxswitch) | 📘 设置天空盒属性开关 |
| [SetSkyBoxTemplate](#setskyboxtemplate) | 📘 设置天空盒模板（官方模板填数值，自定义模板填ID） |
| [GetSkyBoxtime](#getskyboxtime) 🔒 | 💡 获取天空盒时间档位 |
| [GetSnapshot](#getsnapshot) 🔒 | 💡 获取并保存当前世界的截图快照 |
| [GetSpawnPoint](#getspawnpoint) | 📘 取当前地图/世界配置的默认出生点 |
| [SetSpawnPoint](#setspawnpoint) | 📘 设置世界默认出生点坐标 |
| [CheckSummerActActivate](#checksummeractactivate) 🔒 | 💡 检测夏日活动是否已激活 |
| [GetTimeFromDateString](#gettimefromdatestring) | 💡 从日期字符串解析时间戳 |
| [SetTimeVanishingSpeed](#settimevanishingspeed) | 📘 设置天空盒时间流逝速度 |
| [GetTreeModel](#gettreemodel) 🔒 | 💡 获取指定方块位置的树模型信息 |
| [GetTreeModelMod](#gettreemodelmod) 🔒 | 💡 获取一组方块位置的 Mod 树模型信息 |
| [SetWeatherType](#setweathertype) 🔒 | 💡 设置天气类型 |
| [GetWorldById](#getworldbyid) 🚫 | 💡 根据ID获取世界 |
| [GetWorldCreateMobRule](#getworldcreatemobrule) | 📘 获取生物生成密度（不保存，退出游戏后失效） |
| [SetWorldCreateMobRule](#setworldcreatemobrule) | 📘 设置世界生物生成规则,地图没有这个地形会设置失败（不保存，退出游戏后失效） |
| [GetWorldid](#getworldid) 🚫 | 💡 获取世界ID |
| [GetWorldId](#getworldid) 🚫 | 💡 获取世界ID |
| [SpawnCreature](#spawncreature) | 📘 在指定位置生成生物（怪物/NPC/动物等） |
| [AddCustomMarker](#addcustommarker) 🔒 | 💡 在地图小地图上添加一个自定义标记 |
| [SpawnEquipOrGun](#spawnequiporgun) 🔒 | 💡 生成装备/枪械掉落物 |
| [CreateExplosion](#createexplosion) 🔒 | 💡 在指定坐标创建一次爆炸 |
| [CreateExplosionNew](#createexplosionnew) 🔒 | 💡 创建一次新型爆炸 |
| [AddGameTimes](#addgametimes) 🔐 | 💡 增加世界时间（支持按天或小时） |
| [AddGravity](#addgravity) | 📘 在当前重力基础上增加一个值 |
| [SpawnItem](#spawnitem) 🔒 | 💡 生成一个掉落道具 |
| [RegisterMatchTeleport](#registermatchteleport) 🔒 | 💡 注册一次匹配传送 |
| [SpawnProjectile](#spawnprojectile) | 📘 在起点生成一个投掷物并朝目标点飞行（可指定速度） |
| [SpawnProjectileByDir](#spawnprojectilebydir) | 📘 在指定位置生成投掷物，按指定方向飞行（可指定速度） |
| [ClearCustomMarkerByResName](#clearcustommarkerbyresname) 🔒 | 💡 按图标资源名清除自定义标记 |
| [CloseStorageBoxFrame](#closestorageboxframe) 🔒 | 💡 关闭存储箱界面 |
| [PlayParticle](#playparticle) | 📘 在指定位置播放粒子特效（支持单个或多个特效） |
| [PlayParticleEffect](#playparticleeffect) | 💡 在指定坐标播放粒子特效 |
| [StopParticleEffectOnPos](#stopparticleeffectonpos) | 💡 停止指定坐标上的粒子特效 |
| [StopParticleOnPos](#stopparticleonpos) | 📘 停止指定位置的粒子特效（支持传特效ID或路径） |
| [PlaySoundEffectOnPos](#playsoundeffectonpos) | 📘 在指定位置播放音效（可设置音量/音调/是否循环） |
| [PauseSoundEffectOnPos](#pausesoundeffectonpos) | 📘 暂停或恢复指定位置的音效（传 -1 表示该位置所有音效） |
| [StopSoundEffectOnPos](#stopsoundeffectonpos) | 📘 停止指定位置上的音效（传 -1 表示停止该位置所有音效） |
| [SendToClientOpenTransferStationUI](#sendtoclientopentransferstationui) 🔒 | 💡 向指定玩家下发打开传送站界面的消息 |
| [ShowTransferView](#showtransferview) 🔒 | 💡 显示传送站界面 |
| [UseTransferTo](#usetransferto) 🔒 | 💡 把玩家传送到指定玩家 |
| [BroadcastModBlockDataEx](#broadcastmodblockdataex) 🔒 | 💡 向附近玩家广播 Mod 方块的扩展数据 |
| [DelCustomMarker](#delcustommarker) 🔒 | 💡 删除一个自定义标记 |
| [DespawnActor](#despawnactor) | 📘 移除一个生物，如果是骑乘的生物则会先把骑乘关系处理掉再移除生物。(玩家不允许移除 |
| [EditCustomMarker](#editcustommarker) 🔒 | 💡 编辑一个自定义标记 |
| [EmitByPosition](#emitbyposition) | 💡 在指定起点坐标播放发射器特效 |
| [EmitByPositionTarget](#emitbypositiontarget) | 💡 从起点坐标朝指定目标对象播放发射器特效 |
| [EmitByPositionTargetPos](#emitbypositiontargetpos) | 💡 从起点坐标朝目标坐标播放发射器特效 |
| [getChunkRandomSpawnPos](#getchunkrandomspawnpos) 🔒 | 💡 在某区块内随机取一个出生坐标 |
| [NotifyGameInfo2All](#notifygameinfo2all) 🔒 | 💡 向玩家发送游戏信息提示 |
| [PixelMapAddMarker](#pixelmapaddmarker) | 📘 在地图上添加一个开发者标记点（查看下案例，了解params结构） |
| [PixelMapAddTexture](#pixelmapaddtexture) | 📘 在地图纹理节点上叠加一张纹理（可用于背景/遮罩/自定义装饰） |
| [PixelMapDelMarker](#pixelmapdelmarker) | 📘 删除地图上的开发者标记点 |
| [PixelMapDelTexture](#pixelmapdeltexture) | 📘 删除地图上的开发者纹理标签 |
| [PixelMapRefreshMarker](#pixelmaprefreshmarker) | 📘 刷新地图上的开发者标记点（params 只需提供要变更的字段） |
| [PixelMapRefreshTexture](#pixelmaprefreshtexture) | 📘 刷新地图上的开发者纹理标签（params 只需提供要变更的字段） |
| [RandomParticleEffectID](#randomparticleeffectid) | 📘 从粒子特效表中随机返回一个可触发的特效ID |
| [RandomSoundID](#randomsoundid) | 📘 从音效表中随机返回一个音效ID |
| [RandomWeatherID](#randomweatherid) | 📘 从可用天气列表中随机一个天气ID |
| [ReceiveModBlockDataEx](#receivemodblockdataex) 🔒 | 💡 接收并应用 Mod 方块扩展数据 |
| [SnapShortAndOpenShareFrame](#snapshortandopenshareframe) 🔒 | 💡 截屏并打开分享界面 |
| [Snapshot](#snapshot) 🔒 | 💡 请求保存一张当前世界的截图快照 |

## 详细接口

## GetAllPlayers [​](#getallplayers)

`World:GetAllPlayers(alive)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - alive: [**`number / nil`**](../enums.md#lua_type) 玩家状态（0阵亡 1存活 -1全部）

- 返回值及类型：
  - list: [**`table / nil`**](../enums.md#lua_type) 玩家objid数组

- 返回表字段：

  返回玩家 objid 数组（`alive = true` 只取存活玩家）：

  ```lua
  local list = World:GetAllPlayers(true)
  for _, objid in ipairs(list or {}) do print(objid) end
  ```

- 该方法的其他说明：
  获取当前地图中全部玩家对象ID列表（可按存活/死亡筛选）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local list = World:GetAllPlayers(true)   -- alive = true 只取存活玩家

if list then
    print("在线玩家数:", #list)

    for _, objid in ipairs(list) do
        print(objid)
    end
end
```


## GetBiomeDesc [​](#getbiomedesc)

`World:GetBiomeDesc(biomeId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - biomeId: [**`number`**](../enums.md#lua_type) 生物群系ID

- 返回值及类型：
  - result: [**`table`**](../enums.md#lua_type) 生物群系定义表（含 BiomeGroupID 等字段）；取不到返回 nil

- 返回表字段：

  返回生物群系定义表（取不到返回 `nil`），含 `BiomeGroupID` 等字段：

  ```lua
  local desc = World:GetBiomeDesc(1)
  print(desc and desc.BiomeGroupID)
  ```

- 该方法的其他说明：
  获取生物群系定义。依据 `biomeId` 经 `DefMgr:getBiomeDef` 取生物群系定义表（含 `BiomeGroupID` 等字段）；取不到返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取生物群系定义
    local result = World:GetBiomeDesc(0)
    print(result)
```


## GetBiomeGroup [​](#getbiomegroup)

`World:GetBiomeGroup(posX, posZ, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - posX|posZ: [**`number`**](../enums.md#lua_type) 位置坐标
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID(默认当前主机所在星球)

- 返回值及类型：
  - ret: [**`number / nil`**](../enums.md#lua_type) 地形组类型（WeatherGroup）；取值见[枚举参考 · `WeatherGroup`](../enums.md#cmpenv-weathergroup)（共 10 项，如 `WeatherGroup.Global`）

- 该方法的其他说明：
  获取指定位置的地形组类型；取不到返回 nil  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local group = World:GetBiomeGroup(x, z, WorldId)
```


## GetBiomeType [​](#getbiometype)

`World:GetBiomeType(posX, posZ, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - posX|posZ: [**`number`**](../enums.md#lua_type) 位置坐标
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID(默认当前主机所在星球)

- 返回值及类型：
  - ret: [**`number / nil`**](../enums.md#lua_type) 地形类型（BiomeType）；取值见[枚举参考 · `BiomeType`](../enums.md#cmpenv-biometype)（共 106 项，如 `BiomeType.Sea`）

- 该方法的其他说明：
  获取指定位置的地形类型；取不到返回 nil  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local biomeType = World:GetBiomeType(x, y, WorldId)

if biomeType == BiomeType.GrassLand then

    print("草原")

elseif biomeType == BiomeType.Forest then

    print("森林")

end
```


## CheckBlockIsReplaceable [​](#checkblockisreplaceable)

`World:CheckBlockIsReplaceable(mapid, x, y, z)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - mapid: [**`number`**](../enums.md#lua_type) 地图ID
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 该 Mod 方块是否可替换；非 Mod 方块时默认返回 true

- 该方法的其他说明：
  检测指定坐标的 Mod 方块是否可替换。取该点 `world:getModBlockMaterial` 的材质，存在时返回其 `isReplaceable()`；材质不存在（非 Mod 方块）时默认返回 true。注意参数顺序为 `(mapid, x, y, z)`，地图ID在前。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 检测指定坐标的 Mod 方块是否可替换
    local result = World:CheckBlockIsReplaceable(0, 0, 0, 0)
    print(result)
```

> ⚠️ 参数顺序为 `(mapid, x, y, z)`，**地图ID在前**（与同名参数 `worldId` 在末尾的多数方法不同）。
> 仅对 Mod 方块有效：材质存在时返回其 `isReplaceable()`；非 Mod 方块（`getModBlockMaterial` 返回 nil）时**默认返回 true**。

```lua
local ok = World:CheckBlockIsReplaceable(World:GetCurrMapId(), 0, 0, 0)
```


## FindCanSpawnMobPosList [​](#findcanspawnmobposlist)

`World:FindCanSpawnMobPosList(centerX, centerY, centerZ, radius, includeCenterPos, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - centerX: [**`number`**](../enums.md#lua_type) 中心x
  - centerY: [**`number`**](../enums.md#lua_type) 中心y
  - centerZ: [**`number`**](../enums.md#lua_type) 中心z
  - radius: [**`number`**](../enums.md#lua_type) 半径
  - includeCenterPos: [**`boolean / nil`**](../enums.md#lua_type) 是否包含中心点
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID(默认当前主机所在星球)

- 返回值及类型：
  - posList: [**`table / nil`**](../enums.md#lua_type) 位置列表

- 返回表字段：

  返回可刷怪位置列表（元素为 `{ x, y, z }` 坐标表）：

  ```lua
  local list = World:FindCanSpawnMobPosList(0, 50, 0, 50, true, 0)
  for _, pos in ipairs(list or {}) do print(pos.x, pos.y, pos.z) end
  ```

- 该方法的其他说明：
  获取指定中心点周围，以设置的半径为范围的「可刷怪」位置列表，可选是否把中心点也算进结果里  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x, y, z = Actor:GetPosition(Player:GetHostUin())

local posList = World:FindCanSpawnMobPosList(x, y, z, 10, true, WorldId)

if posList then

    for i, v in ipairs(posList) do

        print("可以创建生物位置", v.x, v.y, v.z)

    end

end
```


## IsChunkLoaded [​](#ischunkloaded)

`World:IsChunkLoaded(x, z, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) x坐标
  - z: [**`number`**](../enums.md#lua_type) z坐标
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID(默认当前主机所在星球)

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否已加载

- 该方法的其他说明：
  判断某个区块是否已加载  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x, y, z = Actor:GetPosition(Player:GetHostUin())

local worldId = World:GetHostWorldId()

local result = World:IsChunkLoaded(x, z, worldId)
```


## SetChunkRectAlwaysLoaded [​](#setchunkrectalwaysloaded)

`World:SetChunkRectAlwaysLoaded(x1, z1, x2, z2, keepLoaded, worldId)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：广播
- **调用限制**（2 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_World_SetChunkRectAlwaysLoaded"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。
- 📮 **消息重发**（`[DevApiRType.ResendMsg]`）：`1` —— 登记进 `DataSycMgr.m_ResendMsgParam`，配合 `AddResendMsg` / `SetResendMsg` 做补发。

- 参数及类型：
  - x1: [**`number`**](../enums.md#lua_type) 坐标分量
  - z1: [**`number`**](../enums.md#lua_type) 坐标分量
  - x2: [**`number`**](../enums.md#lua_type) 坐标分量
  - z2: [**`number`**](../enums.md#lua_type) 坐标分量
  - keepLoaded: [**`boolean`**](../enums.md#lua_type) 是否保持常驻加载（缺省 true）
  - worldId: [**`number`**](../enums.md#lua_type) 星球/世界id(默认当前主机所在星球)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置一个矩形区块区域常驻加载。以 `(x1,z1)`、`(x2,z2)` 构造两个世界坐标点，`keepLoaded` 缺省 true；keepLoaded 时先以 false 调一次再按实际值调用 `world:SetChunkRectAlwaysLoaded(pos1,pos2,keepLoaded)`。返回其结果。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置一个矩形区块区域常驻加载
    local result = World:SetChunkRectAlwaysLoaded(0, 0, 10, 10, true, 0)
    print(result)
```


## GetCurMapId [​](#getcurmapid)

`World:GetCurMapId()`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 当前地图ID；取不到返回 -1

- 该方法的其他说明：
  获取当前地图ID。经 `worldApi:getCurrentWorld()` 取当前世界并调用其 `getCurMapID()`；取不到返回 -1。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取当前地图ID
    World:GetCurMapId()
```


## GetCurrMapId [​](#getcurrmapid)

`World:GetCurrMapId()`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 当前地图ID；取不到返回 -1

- 该方法的其他说明：
  获取当前地图ID（`GetCurMapId` 的等价别名）。经 `worldApi:getCurrentWorld()` 取当前世界并调用其 `getCurMapID()`；取不到返回 -1。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取当前地图ID（GetCurMapId 的等价别名）
    World:GetCurrMapId()
```


## GetDateFromTime [​](#getdatefromtime)

`World:GetDateFromTime(time, enum)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - time: [**`number`**](../enums.md#lua_type) 时间戳
  - enum: [**`number`**](../enums.md#lua_type) 枚举值（EventDate） EventDate；取值见[枚举参考 · `EventDate`](../enums.md#cmpenv-eventdate)（共 8 项，如 `EventDate.Year`）

- 返回值及类型：
  - ret: [**`number`**](../enums.md#lua_type) 时间值（入参非法返回0）

- 该方法的其他说明：
  把时间戳拆出指定字段（年/月/日/时/分/秒等）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local date = World:GetDateFromTime(os.time(), EventDate.Day)
```


## GetDateStringFromTime [​](#getdatestringfromtime)

`World:GetDateStringFromTime(time)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - time: [**`number`**](../enums.md#lua_type) 时间/时长(毫秒)

- 返回值及类型：
  - result: [**`string`**](../enums.md#lua_type) 格式化后的日期时间字符串；time 非数值时返回 0

- 该方法的其他说明：
  将时间戳转换为日期时间字符串。`time` 须为数值（否则返回 0，小于 0 时按 0 处理），经 `os.date` 按 `%Y-%m-%d %H:%M:%S` 格式化输出。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 将时间戳转换为日期时间字符串
    local result = World:GetDateStringFromTime(1)
    print(result)
```


## GetDay [​](#getday)

`World:GetDay()`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - ret: [**`number / nil`**](../enums.md#lua_type) 天数

- 该方法的其他说明：
  获取当前世界过了多少天  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local day = World:GetDay()
```


## IsDaytime [​](#isdaytime)

`World:IsDaytime()`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否白天

- 该方法的其他说明：
  当前是否为白天  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isDaytime = World:IsDaytime()
```


## CalcDirectionByAngle [​](#calcdirectionbyangle)

`World:CalcDirectionByAngle(yaw, pitch)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - yaw: [**`number`**](../enums.md#lua_type) 水平角(度制)
  - pitch: [**`number`**](../enums.md#lua_type) 俯仰角(度制)

- 返回值及类型：
  - result: [**`nil/table`**](../enums.md#lua_type) 返回获取到的方向角度（类型：nil/table）

- 返回表字段：

  返回由偏航角/俯仰角换算出的**单位方向向量表**（入参非数字返回 `nil`）：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `x` / `y` / `z` | number | 方向分量（`yaw` / `pitch` 单位为度，内部先转弧度再计算） |

  ```lua
  local dir = World:CalcDirectionByAngle(90, 0)
  print(dir and dir.x, dir and dir.z)
  ```

- 该方法的其他说明：
  把水平角和俯仰角转换为方向向量  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local direction = World:CalcDirectionByAngle(45, 45)
```


## CalcDirectionByCoord [​](#calcdirectionbycoord)

`World:CalcDirectionByCoord(x, y, z)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标分量x
  - y: [**`number`**](../enums.md#lua_type) 坐标分量y
  - z: [**`number`**](../enums.md#lua_type) 坐标分量z

- 返回值及类型：
  - result: [**`table`**](../enums.md#lua_type) 返回获取到的方向坐标（类型：table）

- 返回表字段：

  把三个分量原样封装为**方向表**（不做归一化）：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `x` / `y` / `z` | number | 传入的三个分量值 |

  ```lua
  local dir = World:CalcDirectionByCoord(0, 0, 1)
  print(dir.x, dir.y, dir.z)
  ```

- 该方法的其他说明：
  不做任何数学换算，只是把三个坐标放进一张表里  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local direction = World:CalcDirectionByCoord(10 ,20, 30)
```


## CalcDirectionByPos2Pos [​](#calcdirectionbypos2pos)

`World:CalcDirectionByPos2Pos(pos1, pos2)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - pos1: [**`table`**](../enums.md#lua_type) 位置1{x=number,y=number,z=number}
  - pos2: [**`table`**](../enums.md#lua_type) 位置2{x=number,y=number,z=number}

- 返回值及类型：
  - ret: [**`table / nil`**](../enums.md#lua_type) 单位方向{x,y,z}（入参非法返回nil）

- 返回表字段：

  返回单位方向向量（入参非法返回 `nil`）：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `x` / `y` / `z` | number | 单位方向分量 |

  ```lua
  local dir = World:CalcDirectionByPos2Pos({ x = 0, y = 50, z = 0 }, { x = 10, y = 50, z = 10 })
  ```

- 该方法的其他说明：
  计算从位置1指向位置2的单位方向向量  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local dir = World:CalcDirectionByPos2Pos(
    { x = 0, y = 50, z = 0 },
    { x = 10, y = 50, z = 10 }
)

if dir then
    print(string.format("单位方向: %.3f, %.3f, %.3f", dir.x, dir.y, dir.z))
end
```


## CalcDirectionByYawAngle [​](#calcdirectionbyyawangle)

`World:CalcDirectionByYawAngle(objid, yaw, pitch)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID
  - yaw: [**`number`**](../enums.md#lua_type) 水平角(度制)
  - pitch: [**`number`**](../enums.md#lua_type) 俯仰角(度制)

- 返回值及类型：
  - ret: [**`table / nil`**](../enums.md#lua_type) 世界方向向量{x,y,z}（失败返回nil）

- 返回表字段：

  返回按「对象朝向 + 偏航/俯仰角」换算的**世界方向向量表**（对象不存在或参数非数字返回 `nil`）：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `x` / `y` / `z` | number | 世界空间方向分量 |

  ```lua
  local dir = World:CalcDirectionByYawAngle(Player:GetHostUin(), 0, 0)
  print(dir and dir.x, dir and dir.z)
  ```

- 该方法的其他说明：
  把局部球坐标方向转换为世界方向（忽略视角仰角）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local direction = World:CalcDirectionByYawAngle(Player:GetHostUin(), 30, 45)
```


## CalcDirectionByYawDirection [​](#calcdirectionbyyawdirection)

`World:CalcDirectionByYawDirection(objid, vx, vy, vz)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID
  - vx|vy|vz: [**`number`**](../enums.md#lua_type) 局部方向分量

- 返回值及类型：
  - result: [**`table`**](../enums.md#lua_type) 返回获取到的方向偏航角方向（类型：table）

- 返回表字段：

  返回由偏航方向换算出的世界方向向量表（`x` / `y` / `z`）：

  ```lua
  local dir = World:CalcDirectionByYawDirection(Player:GetHostUin(), 0, 0, 1)
  ```

- 该方法的其他说明：
  把局部坐标方向转换为世界方向（忽略视角仰角）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local direction = World:CalcDirectionByYawDirection(Player:GetHostUin(), 100, 100, 100)
```


## GetDirRayDetection [​](#getdirraydetection)

`World:GetDirRayDetection(posbegin, dir, maxlen, picktype, worldId, ignoreObjs, ignorePrefabs)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - posbegin: [**`table`**](../enums.md#lua_type) 起点{x=0,y=0,z=0}
  - dir: [**`table`**](../enums.md#lua_type) 方向向量{x=0,y=0,z=0}
  - maxlen: [**`number`**](../enums.md#lua_type) 最大检测距离
  - picktype: [**`number`**](../enums.md#lua_type) 检测类型(RayDetectType) RayDetectType；取值见[枚举参考 · `RayDetectType`](../enums.md#cmpenv-raydetecttype)（共 5 项，如 `RayDetectType.Block`）
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID
  - ignoreObjs: [**`table / nil`**](../enums.md#lua_type) 忽略对象ID数组
  - ignorePrefabs: [**`table / nil`**](../enums.md#lua_type) 忽略方块/生物类型数组

- 参数结构说明：

  **`dir`**

  `dir` 为射线方向向量（会被归一化），`ignoreObjs` / `ignorePrefabs` 为忽略名单：

  | 参数 | 类型 | 说明 |
  | --- | --- | --- |
  | `dir` | table | `{ x, y, z }` 方向向量 |
  | `picktype` | number | 拾取类型（决定返回对象还是坐标） |
  | `ignoreObjs` | table | 忽略的对象 ID 数组 |
  | `ignorePrefabs` | table | 忽略的预制体 ID 数组 |

  ```lua
  World:GetDirRayDetection({ x = 0, y = 50, z = 0 }, { x = 0, y = 0, z = 1 }, 100, 1, 0, { }, { })
  ```

- 返回值及类型：
  - result: [**`nil/number/table`**](../enums.md#lua_type) 返回获取到的方向射线检测（类型：nil/number/table）

- 返回表字段：

  成功时返回**两个值**：命中对象标识 + 命中点坐标表；未命中返回 `nil`：

  | 返回值 | 类型 | 说明 |
  | --- | --- | --- |
  | 第 1 个 | number / string | `picktype` 为方块类时为方块配置 ID（自定义方块会转成资源 ID 字符串）；为对象类时为玩家 objid、生物 objid（`Actor`）或生物定义 ID（`ActorType`） |
  | 第 2 个 | table | 命中点坐标 `{ x, y, z }` |

  ```lua
  local hitid, pos = World:GetDirRayDetection(
      { x = 0, y = 50, z = 0 }, { x = 0, y = 0, z = 1 }, 100, 1, 0, { }, { })

  if hitid then print(hitid, pos.x, pos.y, pos.z) end
  ```

- 该方法的其他说明：
  从起点沿方向做射线检测，返回命中的对象/方块及命中位置  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local hit = World:GetDirRayDetection(
    { x = 0, y = 50, z = 0 },    -- posbegin 起点
    { x = 0, y = 0, z = 1 },     -- dir 方向
    100,                         -- maxlen 最大距离
    1,                           -- picktype 拾取类型
    0,                           -- worldId
    { },                         -- ignoreObjs
    { }                          -- ignorePrefabs
)

print("射线命中:", hit)
```


## CalcDistance [​](#calcdistance)

`World:CalcDistance(posSrc, posDst)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - posSrc: [**`table`**](../enums.md#lua_type) 源坐标{x: number, y: number, z: number}
  - posDst: [**`table`**](../enums.md#lua_type) 目标坐标{x: number, y: number, z: number}

- 返回值及类型：
  - ret: [**`number / nil`**](../enums.md#lua_type) 两点距离（入参非法返回nil）

- 该方法的其他说明：
  计算两个三维坐标之间的直线距离  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local distance = World:CalcDistance({x = 0, y = 0, z = 0}, {x = 10, y = 0, z = 0})
```


## FindEcosystem [​](#findecosystem)

`World:FindEcosystem(x, y, z, biomeType, radius, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x|y|z: [**`number`**](../enums.md#lua_type) 查找起点位置坐标
  - biomeType: [**`number`**](../enums.md#lua_type) 地形类型（BiomeType） BiomeType；取值见[枚举参考 · `BiomeType`](../enums.md#cmpenv-biometype)（共 106 项，如 `BiomeType.Sea`）
  - radius: [**`number / nil`**](../enums.md#lua_type) 查找半径(单位chunk，默认1，1 chunk=16*16的方块)
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID(默认当前主机所在星球)

- 返回值及类型：
  - retX|retY|retZ: [**`number / nil`**](../enums.md#lua_type) 找到的地形位置坐标（失败返回nil）

- 该方法的其他说明：
  从起点附近搜索指定地形类型，找到则返回目标坐标，找不到返回 nil  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x,y,z = World:FindEcosystem(centerX, centerY, centerZ, BiomeType.GrassLand, 50)

if x and y and z then

    print("找到草原", x, y, z)

end
```


## GetGameMode [​](#getgamemode)

`World:GetGameMode()`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - ret: [**`number / nil`**](../enums.md#lua_type) 游戏模式(WorldType)；取值见[枚举参考 · `WorldType`](../enums.md#cmpenv-worldtype)（共 8 项，如 `WorldType.Single`）

- 该方法的其他说明：
  获取当前游戏模式  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local curmode = World:GetGameMode()

if curmode and curmode == WorldType.GamemakerRun then

    print("当前地图是玩法模式")

elseif curmode and curmode == WorldType.Single then

    print("当前地图是冒险模式")

end
```


## GetGravity [​](#getgravity)

`World:GetGravity(worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID(默认当前主机所在星球)

- 返回值及类型：
  - value: [**`number / nil`**](../enums.md#lua_type) 重力值

- 该方法的其他说明：
  获取当前星球重力值  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local gravity = World:GetGravity()
```


## SetGravity [​](#setgravity)

`World:SetGravity(value, worldId)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：广播

- 参数及类型：
  - value: [**`number`**](../enums.md#lua_type) 重力值

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  设置当前星球的重力倍数（目前只支持当前星球）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = World:SetGravity(12)
```


## GetGroupWeather [​](#getgroupweather)

`World:GetGroupWeather(groupid, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - groupid: [**`number`**](../enums.md#lua_type) 天气组ID(WeatherGroup)；取值见[枚举参考 · `WeatherGroup`](../enums.md#cmpenv-weathergroup)（共 10 项，如 `WeatherGroup.Global`）

- 返回值及类型：
  - ret: [**`number / nil`**](../enums.md#lua_type) 天气值（入参非法返回nil）；取值见[枚举参考 · `GroupWeatherType`](../enums.md#cmpenv-groupweathertype)（共 12 项，如 `GroupWeatherType.ShineAndRain`）

- 该方法的其他说明：
  获取指定天气组当前的天气值  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local weather = World:GetGroupWeather(WeatherGroup.Common)
```


## SetGroupWeather [​](#setgroupweather)

`World:SetGroupWeather(groupid, weatherid, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - groupid: [**`number`**](../enums.md#lua_type) 天气组ID(WeatherGroup) WeatherGroup；取值见[枚举参考 · `WeatherGroup`](../enums.md#cmpenv-weathergroup)（共 10 项，如 `WeatherGroup.Global`）
  - weatherid: [**`number`**](../enums.md#lua_type) 天气ID(GroupWeatherType) GroupWeatherType；取值见[枚举参考 · `GroupWeatherType`](../enums.md#cmpenv-groupweathertype)（共 12 项，如 `GroupWeatherType.ShineAndRain`）

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置某个天气组的天气状态  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = World:SetGroupWeather(WeatherGroup.Common, GroupWeatherType.Shine)
```


## GetHostWorldId [​](#gethostworldid)

`World:GetHostWorldId()`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - worldId: [**`number`**](../enums.md#lua_type) 星球ID

- 该方法的其他说明：
  获取主机所在星球ID  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local worldId = World:GetHostWorldId()

print("获取主机世界id ", worldId)
```


## GetHours [​](#gethours)

`World:GetHours()`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - curHour: [**`number / nil`**](../enums.md#lua_type) 小时

- 该方法的其他说明：
  获取当前世界时间（小时）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local hours = World:GetHours()
```


## SetHours [​](#sethours)

`World:SetHours(time)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：广播

- 参数及类型：
  - time: [**`number`**](../enums.md#lua_type) 小时（0~24）

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  把世界时间设置到某个小时（0~24）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = World:SetHours(2)
```


## GetInnerViewEnable [​](#getinnerviewenable)

`World:GetInnerViewEnable(iview)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - iview: [**`number`**](../enums.md#lua_type) 内置视角类型ID；取值见[枚举参考 · `InnerPopUpview`](../enums.md#cmpenv-innerpopupview)（共 18 项，如 `InnerPopUpview.FollowTheAuthor`）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 该内置视角是否处于禁用状态；创造/开发者模式或未设置过返回 false

- 该方法的其他说明：
  获取某类内置视角的禁用状态。返回 `not innerViewEnable[iview]`（即设置 `bopen=false` 时返回 true）；开发者/创造模式（`WorldType.Gamemaker`）恒返回 false；未设置过也返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取某类内置视角的禁用状态
    local result = World:GetInnerViewEnable(1)
    print(result)
```


## SetInnerViewEnable [​](#setinnerviewenable)

`World:SetInnerViewEnable(iview, bopen)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：广播
- **调用限制**（1 条）：
- 📮 **消息重发**（`[DevApiRType.ResendMsg]`）：`1` —— 登记进 `DataSycMgr.m_ResendMsgParam`，配合 `AddResendMsg` / `SetResendMsg` 做补发。

- 参数及类型：
  - iview: [**`number`**](../enums.md#lua_type) 弹窗类型枚举(InnerPopUpview) InnerPopUpview；取值见[枚举参考 · `InnerPopUpview`](../enums.md#cmpenv-innerpopupview)（共 18 项，如 `InnerPopUpview.FollowTheAuthor`）
  - bopen: [**`boolean`**](../enums.md#lua_type) 启用(true)/禁用(false)

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置某类内置界面是否禁用  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 一般和Player:OpenInnerView 接口配合使用

local ret = World:SetInnerViewEnable(InnerPopUpview.CollectMaps,false)

if ret then

    print("设置成功")

end
```


## SetIsCreateSnow [​](#setiscreatesnow)

`World:SetIsCreateSnow(value, worldId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）
- **调用限制**（1 条）：
- 📮 **消息重发**（`[DevApiRType.ResendMsg]`）：`1` —— 登记进 `DataSycMgr.m_ResendMsgParam`，配合 `AddResendMsg` / `SetResendMsg` 做补发。

- 参数及类型：
  - value: [**`boolean`**](../enums.md#lua_type) 值
  - worldId: [**`number`**](../enums.md#lua_type) 星球/世界id(默认当前主机所在星球)

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) 无返回值（参数非法或 world 无效时不处理）

- 该方法的其他说明：
  设置是否允许生成雪。`value` 须为布尔值；转调 `world:setIsCreateSnow(value)`。参数非法或 world 无效时不处理，无返回值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置是否允许生成雪
    World:SetIsCreateSnow(1, 0)
```


## GetLightByPos [​](#getlightbypos)

`World:GetLightByPos(x, y, z, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标x
  - y: [**`number`**](../enums.md#lua_type) 坐标y
  - z: [**`number`**](../enums.md#lua_type) 坐标z
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID

- 返回值及类型：
  - lv: [**`number`**](../enums.md#lua_type) 光照强度(0~16)，失败为-1

- 该方法的其他说明：
  获取指定位置的光照强度  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local light = World:GetLightByPos(x, y, z, WorldId)

print("获取光照强度 ", light)
```


## SetLightByPos [​](#setlightbypos)

`World:SetLightByPos(x, y, z, value, worldId)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：广播

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 位置x
  - y: [**`number`**](../enums.md#lua_type) 位置y
  - z: [**`number`**](../enums.md#lua_type) 位置z
  - value: [**`number`**](../enums.md#lua_type) 光照强度(0~15)
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID(默认当前主机所在星球)

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置指定位置的方块光照强度<1.50+>  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = World:SetLightByPos(x, y, z, 10, WorldId)

print("设置光照强度 10 ", result)
```


## GetLocalDate [​](#getlocaldate)

`World:GetLocalDate(enum)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - enum: [**`number`**](../enums.md#lua_type) 枚举值（EventDate）；取值见[枚举参考 · `EventDate`](../enums.md#cmpenv-eventdate)（共 8 项，如 `EventDate.Year`）

- 返回值及类型：
  - ret: [**`number`**](../enums.md#lua_type) 时间值

- 该方法的其他说明：
  获取本地设备时间的指定字段  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local date = World:GetLocalDate(EventDate.Day)
```


## GetLocalDateString [​](#getlocaldatestring)

`World:GetLocalDateString()`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - ret: [**`string`**](../enums.md#lua_type) 时间字符串

- 该方法的其他说明：
  获取完整本地设备时间字符串  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local dateString = World:GetLocalDateString()
```


## GetLoginSvrTime [​](#getloginsvrtime)

`World:GetLoginSvrTime()`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 登录服务器时间戳；未取到时回退服务器时间

- 该方法的其他说明：
  获取登录服务器时间。返回全局 `LoginSvrTime`；为空时回退到 `GetServerDate()`（服务器时间戳）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取登录服务器时间
    World:GetLoginSvrTime()
```


## GetMainPlayerPos [​](#getmainplayerpos)

`World:GetMainPlayerPos()`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 依次返回主玩家坐标 x、y、z（格坐标，多返回值）；无主玩家返回 nil

- 该方法的其他说明：
  获取本机主玩家所在坐标。取 `CurMainPlayer:getPosition(0,0,0)` 并按 /100 取整为格坐标，依次返回 x、y、z 三个分量；无主玩家时返回 nil。注意多返回值只取第一个时会得到 x。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取本机主玩家所在坐标
    World:GetMainPlayerPos()
```

返回**三个值** x、y、z（格坐标，内部按 /100 取整）；无主玩家时返回 nil。只取第一个返回值会得到 x，需按多返回值接收。

```lua
local x, y, z = World:GetMainPlayerPos()
print(x, y, z)
```


## SetMapIconSettingCfg [​](#setmapiconsettingcfg)

`World:SetMapIconSettingCfg(cfg)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）
- **调用限制**（1 条）：
- 📮 **消息重发**（`[DevApiRType.ResendMsg]`）：`1` —— 登记进 `DataSycMgr.m_ResendMsgParam`，配合 `AddResendMsg` / `SetResendMsg` 做补发。

- 参数及类型：
  - cfg: [**`table`**](../enums.md#lua_type) 地图图标配置表

- 参数结构说明：

  **`cfg`**

  `cfg` 为地图图标显示配置表，整体透传给 `PixelMapInterface:SetMapIconSettingCfg`：

  ```lua
  World:SetMapIconSettingCfg({ })
  ```

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否设置成功（cfg 非 table 返回 false）

- 该方法的其他说明：
  设置地图图标配置。`cfg` 须为 table，直接透传 `PixelMapInterface:SetMapIconSettingCfg(cfg)`；成功返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置地图图标配置
    local result = World:SetMapIconSettingCfg({})
    print(result)
```


## GetMidJoin [​](#getmidjoin)

`World:GetMidJoin()`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否允许中途加入

- 该方法的其他说明：
  获取是否允许中途加入。读取游戏规则 `GMRULE_ALLOW_MIDWAYJOIN`，其值为 1 时返回 true；否则（含读不到）返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取是否允许中途加入
    World:GetMidJoin()
```


## SetMidJoin [​](#setmidjoin)

`World:SetMidJoin(enable)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - enable: [**`boolean`**](../enums.md#lua_type) 是否允许中途加入

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置是否允许中途加入  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local ret = World:SetMidJoin(true)

if ret then

    print("设置成功")

end
```


## GetMiniMapFlagPos [​](#getminimapflagpos)

`World:GetMiniMapFlagPos(key)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - key: [**`number/string`**](../enums.md#lua_type) 标记类型：数值对应官方标记（Birth/Death/StarStation/Totem/Portal/Boss/DeathJar/DeathJarNewest），字符串对应自定义标记名称

- 参数结构说明：

  **`key`**

  `key` 支持两种形态：

  | 形态 | 示例 | 说明 |
  | --- | --- | --- |
  | 数字 | `1`~`8` | 内置标记类型（`Birth` / `Death` / `StarStation` / `Totem` / `Portal` / `Boss` / `DeathJar` / `DeathJarNewest`） |
  | 字符串 | `"Boss"` | 直接按标记名匹配 |

  ```lua
  local list = World:GetMiniMapFlagPos(1)
  ```

- 返回值及类型：
  - result: [**`table`**](../enums.md#lua_type) 标记坐标列表 {{posX,posZ}, ...}；无匹配返回 nil

- 返回表字段：

  返回标记坐标列表（无匹配返回 `nil`），元素为 `{ posX, posZ }` 下标数组：

  ```lua
  local list = World:GetMiniMapFlagPos(1)
  for _, p in ipairs(list or {}) do print(p[1], p[2]) end
  ```

- 该方法的其他说明：
  获取小地图上指定标记的位置。`key` 为数值时按内置配置表（Birth/Death/StarStation/Totem/Portal/Boss/DeathJar/DeathJarNewest）匹配官方标记，为字符串时按自定义标记名称匹配。返回 `{{posX,posZ}, ...}` 列表；无匹配返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
-- key 可为数字（内置标记类型）或字符串标记名
local list = World:GetMiniMapFlagPos(1)

if list then
    for _, p in ipairs(list) do
        print(p[1], p[2])   -- posX, posZ
    end
end
```

**`key` 的类型决定匹配方式**

- 数值：匹配官方标记，索引对应内部配置表：

| key | 标记类型 |
| --- | --- |
| 1 | Birth（出生点） |
| 2 | Death（死亡点） |
| 3 | StarStation（星站） |
| 4 | Totem（图腾） |
| 5 | Portal（传送门） |
| 6 | Boss |
| 7 | DeathJar |
| 8 | DeathJarNewest |

- 字符串：匹配自定义标记的 `name`。

```lua
local poses = World:GetMiniMapFlagPos(3)      -- 官方星站标记
local mine = World:GetMiniMapFlagPos("flag")  -- 自定义标记
```


## SetMobSpawnDensity [​](#setmobspawndensity)

`World:SetMobSpawnDensity(mobType, density, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - mobType: [**`number`**](../enums.md#lua_type) 生物类型ID；取值见[枚举参考 · `MobType`](../enums.md#cmpenv-mobtype)（共 6 项，如 `MobType.Hostile`）
  - density: [**`number`**](../enums.md#lua_type) 生物生成密度
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否设置成功（参数或 actorMgr 无效返回 false）

- 该方法的其他说明：
  设置生物刷新密度。`mobType` 为生物类型ID，`density` 为密度（限定 0~2000）；经 `world:getActorMgr()` 转 `ClientActorMgr:setMobSpawnDensity(mobType,density)`。成功返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local result = World:SetMobSpawnDensity(MobType.Passive, 100) -- 设置动物密度
```


## CanMobSpawnOnPosXZ [​](#canmobspawnonposxz)

`World:CanMobSpawnOnPosXZ(x, y, z, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) x
  - y: [**`number`**](../enums.md#lua_type) y
  - z: [**`number`**](../enums.md#lua_type) z
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID(默认当前主机所在星球)

- 返回值及类型：
  - posy: [**`number`**](../enums.md#lua_type) 查到的可刷怪落脚 Y（-1 表示未找到）

- 该方法的其他说明：
  在指定的 x、z 处从高度 y 向上查找，得到第一个可落脚刷怪的高度，找不到合适位置返回 -1。  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local canSpawnY = World:CanMobSpawnOnPosXZ(x,y, z, WorldId)

if canSpawnY and canSpawnY > 0 then

    print("可以创建生物位置", x, canSpawnY, z)

end
```


## FindNearActorListByDefId [​](#findnearactorlistbydefid)

`World:FindNearActorListByDefId(centerX, centerY, centerZ, radius, defId, worldId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - centerX: [**`number`**](../enums.md#lua_type) 坐标/偏移分量
  - centerY: [**`number`**](../enums.md#lua_type) 坐标/偏移分量
  - centerZ: [**`number`**](../enums.md#lua_type) 坐标/偏移分量
  - radius: [**`number`**](../enums.md#lua_type) 查找半径
  - defId: [**`number/string`**](../enums.md#lua_type) 角色配置ID，或角色资源ID字符串
  - worldId: [**`number`**](../enums.md#lua_type) 星球/世界id(默认当前主机所在星球)

- 返回值及类型：
  - result: [**`boolean/table`**](../enums.md#lua_type) 成功时依次返回 true 与角色对象ID列表；未找到返回 false（仅一个值）

- 返回表字段：

  成功时返回 `true, 对象ID列表`；未找到只返回 `false`：

  ```lua
  local ok, list = World:FindNearActorListByDefId(0, 50, 0, 50, 3400, 0)
  ```

- 该方法的其他说明：
  按配置ID查找指定半径内的角色列表。在 `(centerX,centerY,centerZ)`、半径 `radius` 内查找 `defId` 指定的角色，`defId` 支持配置ID或资源ID字符串（转 `Mod:GetCfgIdByAssetId`）。成功时依次返回 true 与角色对象ID列表；未找到返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 按配置ID查找指定半径内的角色列表
    local result = World:FindNearActorListByDefId(0, 50, 0, 10, 0, 0)
    print(result)
```

返回**两个值**：成功时 `(true, 角色对象ID列表)`，未找到时仅返回 `false`（第二个值为 nil）。

```lua
local ok, list = World:FindNearActorListByDefId(0, 0, 0, 10, 1001)
if ok then
    for i = 1, #list do
        print(list[i])
    end
end
```

> `defId` 支持配置ID，或角色资源ID字符串（内部转 `Mod:GetCfgIdByAssetId`）。


## FindNearActorListByObjType [​](#findnearactorlistbyobjtype)

`World:FindNearActorListByObjType(centerX, centerY, centerZ, radius, objType, worldId)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_InternalApi"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - centerX: [**`number`**](../enums.md#lua_type) 坐标/偏移分量
  - centerY: [**`number`**](../enums.md#lua_type) 坐标/偏移分量
  - centerZ: [**`number`**](../enums.md#lua_type) 坐标/偏移分量
  - radius: [**`number`**](../enums.md#lua_type) 数值参数
  - objType: [**`number`**](../enums.md#lua_type) 类型/枚举；取值见[枚举参考 · `ObjType`](../enums.md#todev-objtype)（共 20 项，如 `ObjType.StatusEffect`）
  - worldId: [**`number`**](../enums.md#lua_type) 星球/世界id(默认当前主机所在星球)

- 返回值及类型：
  - result: [**`boolean/table`**](../enums.md#lua_type) 返回获取到的邻近角色列表对象类型（类型：boolean/table）

- 返回表字段：

  成功时返回 `true, 对象 ID 数组`；失败（参数非法 / 世界无效 / 未找到）只返回 `false`：

  | 返回值 | 类型 | 说明 |
  | --- | --- | --- |
  | 第 1 个 | boolean | 是否找到 |
  | 第 2 个 | table | 对象 ID 数组（元素为 number），按 `objType` 过滤 |

  ```lua
  local ok, list = World:FindNearActorListByObjType(0, 50, 0, 50, 1, 0)

  if ok then
      for _, objid in ipairs(list or {}) do print(objid) end
  end
  ```

- 该方法的其他说明：
  根据对象查找邻近角色列表类型。注意：涉及遍历或批量处理。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据对象查找邻近角色列表类型
    local result = World:FindNearActorListByObjType(0, 50, 0, 50, 1, 0)
    print(result)
```


## FindNearActorListByTeam [​](#findnearactorlistbyteam)

`World:FindNearActorListByTeam(centerX, centerY, centerZ, radius, team, worldId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - centerX: [**`number`**](../enums.md#lua_type) 坐标/偏移分量
  - centerY: [**`number`**](../enums.md#lua_type) 坐标/偏移分量
  - centerZ: [**`number`**](../enums.md#lua_type) 坐标/偏移分量
  - radius: [**`number`**](../enums.md#lua_type) 查找半径
  - team: [**`number`**](../enums.md#lua_type) 队伍编号
  - worldId: [**`number`**](../enums.md#lua_type) 星球/世界id(默认当前主机所在星球)

- 返回值及类型：
  - result: [**`table`**](../enums.md#lua_type) 角色对象ID列表；world 无效或未找到返回 nil

- 返回表字段：

  返回角色对象 ID 列表（未找到或世界无效返回 `nil`）：

  ```lua
  local list = World:FindNearActorListByTeam(0, 50, 0, 50, 1, 0)
  ```

- 该方法的其他说明：
  按队伍查找指定半径内的角色列表。在指定坐标、半径 `radius` 内查找属于 `team` 队伍的角色，成功返回角色对象ID列表；world 无效或未找到返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 按队伍查找指定半径内的角色列表
    local result = World:FindNearActorListByTeam(0, 50, 0, 10, 0, 0)
    print(result)
```

仅返回一个值：角色对象ID列表；`world` 无效或未找到时返回 nil。

```lua
local list = World:FindNearActorListByTeam(0, 0, 0, 10, 1)
if list then
    print(#list)
end
```


## FindNearCanSpawnMobPosList [​](#findnearcanspawnmobposlist)

`World:FindNearCanSpawnMobPosList(centerX, centerY, centerZ, radius, includeCenterPos, worldId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - centerX: [**`number`**](../enums.md#lua_type) 坐标/偏移分量
  - centerY: [**`number`**](../enums.md#lua_type) 坐标/偏移分量
  - centerZ: [**`number`**](../enums.md#lua_type) 坐标/偏移分量
  - radius: [**`number`**](../enums.md#lua_type) 查找半径
  - includeCenterPos: [**`boolean`**](../enums.md#lua_type) 是否把中心点也计入（缺省 true）
  - worldId: [**`number`**](../enums.md#lua_type) 星球/世界id(默认当前主机所在星球)

- 返回值及类型：
  - result: [**`boolean/table`**](../enums.md#lua_type) 成功时依次返回 true 与 {x,y,z} 坐标列表；失败返回 false

- 返回表字段：

  成功时返回 `true, { {x,y,z}, ... }`，失败返回 `false`：

  ```lua
  local ok, list = World:FindNearCanSpawnMobPosList(0, 50, 0, 50, true, 0)

  if ok then
      for _, pos in ipairs(list or {}) do print(pos.x, pos.z) end
  end
  ```

- 该方法的其他说明：
  查找指定范围内可刷怪的位置列表。在 `(centerX,centerY,centerZ)`、半径 `radius` 内查找可刷怪坐标，`includeCenterPos` 控制是否包含中心点（须为布尔值，缺省 true）。成功时依次返回 true 与坐标列表（元素含 x/y/z）；失败返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 查找指定范围内可刷怪的位置列表
    local result = World:FindNearCanSpawnMobPosList(0, 50, 0, 10, true, 0)
    print(result)
```

返回**两个值**：成功时 `(true, 坐标列表)`，失败时仅返回 `false`。坐标列表元素含 x/y/z。

```lua
local ok, poses = World:FindNearCanSpawnMobPosList(0, 0, 0, 16, true)
```


## FindNearestActorByDefId [​](#findnearestactorbydefid)

`World:FindNearestActorByDefId(posX, posY, posZ, radius, defId, worldId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - posX: [**`number`**](../enums.md#lua_type) 坐标分量
  - posY: [**`number`**](../enums.md#lua_type) 坐标分量
  - posZ: [**`number`**](../enums.md#lua_type) 坐标分量
  - radius: [**`number`**](../enums.md#lua_type) 查找半径
  - defId: [**`number/string`**](../enums.md#lua_type) 角色配置ID，或角色资源ID字符串
  - worldId: [**`number`**](../enums.md#lua_type) 星球/世界id(默认当前主机所在星球)

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 最近角色的对象ID；未找到或条件非法返回 nil

- 该方法的其他说明：
  按配置ID查找最近的角色。在 `(posX,posY,posZ)`、半径 `radius` 内查找距离最近的 `defId` 角色，`defId` 支持配置ID或资源ID字符串。返回最近角色的对象ID `objid`；未找到或 world 无效返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 按配置ID查找最近的角色
    local result = World:FindNearestActorByDefId(0, 0, 0, 10, 0, 0)
    print(result)
```

仅返回最近角色的对象ID，未找到或 `world` 无效时返回 nil。

```lua
local objid = World:FindNearestActorByDefId(0, 0, 0, 30, 1001)
```


## FindNearestPlayerByPos [​](#findnearestplayerbypos)

`World:FindNearestPlayerByPos(posX, posY, posZ, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - posX: [**`number`**](../enums.md#lua_type) x
  - posY: [**`number`**](../enums.md#lua_type) y
  - posZ: [**`number`**](../enums.md#lua_type) z
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID(默认当前主机星球)

- 返回值及类型：
  - objid: [**`number / nil`**](../enums.md#lua_type) 玩家ID

- 该方法的其他说明：
  以指定位置为中心、在半径范围内查找玩家，返回最近的玩家ID  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local playerId = World:FindNearestPlayerByPos(x, y, z, WorldId)
```


## SetParticleEffectScale [​](#setparticleeffectscale)

`World:SetParticleEffectScale(x, y, z, particleId, scale)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量
  - particleId: [**`number`**](../enums.md#lua_type) 粒子特效ID
  - scale: [**`number`**](../enums.md#lua_type) 数值参数

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置粒子特效的缩放。转调 `worldApi:setParticleEffectScale(x,y,z,particleId,scale)`，成功（`ErrorCode.OK`）返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置粒子特效的缩放
    local result = World:SetParticleEffectScale(0, 0, 0, 1001, 1)
    print(result)
```


## SetParticleTransform [​](#setparticletransform)

`World:SetParticleTransform(pos, particleIdArg, offset, rot, scale, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - pos: [**`table`**](../enums.md#lua_type) 位置（米）
  - particleIdArg: [**`number / string / table`**](../enums.md#lua_type) 特效ID/路径或数组
  - offset: [**`table / nil`**](../enums.md#lua_type) 偏移（米）
  - rot: [**`table / nil`**](../enums.md#lua_type) 旋转
  - scale: [**`table / nil`**](../enums.md#lua_type) 缩放
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  调整指定位置的粒子特效偏移/旋转/缩放（支持单个或多个特效）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x, y, z = Actor:GetPosition(Player:GetHostUin())

-- 设置效果缩放2倍 

local result = World:SetParticleTransform({x = x, y = y, z = z}, 1001, nil, nil, {x = 2, y = 2, z = 2}, WorldId)
```


## SetPicAndShare [​](#setpicandshare)

`World:SetPicAndShare(uin, fileName, needShare)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - fileName: [**`string`**](../enums.md#lua_type) 图片文件名（相对 ugcModPic/ 目录）
  - needShare: [**`boolean`**](../enums.md#lua_type) 是否显示分享按钮

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) 无返回值（在 threadpool 中异步执行）

- 该方法的其他说明：
  复制图片并打开分享界面。在 `threadpool` 异步执行：把 `ugcModPic/{fileName}` 复制到 `./WritePath/{fileName}`，按平台扫描图库，构造分享参数后经 `MiniUIManager:OpenUI("main_share", ...)` 打开分享界面，`needShare` 控制是否显示分享按钮。无返回值（异步）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 复制图片并打开分享界面
    World:SetPicAndShare(Player:GetHostUin(), "share.png", true)
```

在 `threadpool` 中异步执行：把 `ugcModPic/{fileName}` 复制到 `./WritePath/{fileName}`，按平台处理图库，随后打开分享界面。**无返回值**，界面与提示在异步完成后才出现。

```lua
World:SetPicAndShare(0, "share.png", true)
```

> 同类异步接口还有 `SnapShortAndOpenShareFrame`（截屏并打开分享界面），同样无返回值。


## GetPlanetComponent [​](#getplanetcomponent)

`World:GetPlanetComponent(worldId, cmpName)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - worldId: [**`number`**](../enums.md#lua_type) 星球/世界id(默认当前主机所在星球)
  - cmpName: [**`string`**](../enums.md#lua_type) 组件名称（如 PlanetBaseEnvSetting / PlanetEnvironmentSetting）

- 返回值及类型：
  - result: [**`object`**](../enums.md#lua_type) 星球对象上的组件；cmpName 非法或星球不存在返回 nil

- 该方法的其他说明：
  获取星球对象上指定名称的组件。先由 `worldId` 取世界及 `getCurMapID`，再经 `UGCGetInst(PlanetMgr)` 取星球对象并调用 `GetComponent(cmpName)`。`cmpName` 须为非空字符串，否则返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取星球对象上指定名称的组件
    local result = World:GetPlanetComponent(0, "PlanetBaseEnvSetting")
    print(result)
```

```lua
local cmp = World:GetPlanetComponent(World:GetWorldid(), "PlanetBaseEnvSetting")
if cmp then
    print(cmp:GetGravity())
end
```

> `cmpName` 须为非空字符串；`worldId` 缺省时用当前世界。取不到星球对象或组件时返回 nil。


## SetPlantGrowRate [​](#setplantgrowrate)

`World:SetPlantGrowRate(rate, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - rate: [**`number`**](../enums.md#lua_type) 时间倍率(>0)
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID(默认当前主机所在星球)

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置农作物生长时间倍率（在原时间上乘以系数；不保存，退出游戏后失效）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = World:SetPlantGrowRate(0.5) -- 设置生长速度为原来的0.5倍
```


## GetPlayerTotal [​](#getplayertotal)

`World:GetPlayerTotal(alive)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - alive: [**`number / nil`**](../enums.md#lua_type) 玩家状态（0阵亡 1存活 -1全部）

- 返回值及类型：
  - ret: [**`number`**](../enums.md#lua_type) 玩家数量，失败为-1

- 该方法的其他说明：
  获取当前玩家数量（可按存活/死亡筛选）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local total = World:GetPlayerTotal()
```


## GetRayBlock [​](#getrayblock)

`World:GetRayBlock(srcx, srcy, srcz, face, distance, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - srcx|srcy|srcz: [**`number`**](../enums.md#lua_type) 起点坐标
  - face: [**`number`**](../enums.md#lua_type) 方向/面；取值见[枚举参考 · `FaceDir`](../enums.md#cmpenv-facedir)（共 7 项，如 `FaceDir.NegX`）
  - distance: [**`number`**](../enums.md#lua_type) 最大检测距离
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID(默认当前主机所在星球)

- 返回值及类型：
  - ret: [**`number / string / nil`**](../enums.md#lua_type) 方块ID（可能返回自定义资源ID；未命中返回nil）

- 该方法的其他说明：
  从起点沿指定面/方向做射线检测，返回命中的方块ID（未命中返回nil）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x, y, z = Actor:GetPosition(Player:GetHostUin())

local block = World:GetRayBlock(x, y, z, FaceDir.NegY, 100, WorldId)
```


## GetRayLength [​](#getraylength)

`World:GetRayLength(srcx, srcy, srcz, dstx, dsty, dstz, distance, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - srcx|srcy|srcz: [**`number`**](../enums.md#lua_type) 起点坐标
  - dstx|dsty|dstz: [**`number`**](../enums.md#lua_type) 终点坐标
  - distance: [**`number`**](../enums.md#lua_type) 最大检测距离
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID(默认当前主机所在星球)

- 返回值及类型：
  - ret: [**`number / nil`**](../enums.md#lua_type) 射线长度（失败返回nil）

- 该方法的其他说明：
  从起点到终点方向做射线检测，计算射线在遇到方块前的长度  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x, y, z = Actor:GetPosition(Player:GetHostUin())

local length = World:GetRayLength(x, y, z, x, y + 20, z, 100, WorldId)
```


## GetServerDate [​](#getserverdate)

`World:GetServerDate(enum)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - enum: [**`number`**](../enums.md#lua_type) 枚举值（EventDate）；取值见[枚举参考 · `EventDate`](../enums.md#cmpenv-eventdate)（共 8 项，如 `EventDate.Year`）

- 返回值及类型：
  - ret: [**`number`**](../enums.md#lua_type) 时间值（取不到返回0）

- 该方法的其他说明：
  获取服务器时间的指定字段（云服模式下会回退到本地时间）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local date = World:GetServerDate()
```


## GetServerDateString [​](#getserverdatestring)

`World:GetServerDateString()`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`string`**](../enums.md#lua_type) 格式化后的服务器日期时间字符串；取不到返回空串

- 该方法的其他说明：
  获取服务器日期时间字符串。经 `getServerTime()`（云服模式下回退 `os.time`）取时间，按 `%Y-%m-%d %H:%M:%S` 格式化；取不到返回空串。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取服务器日期时间字符串
    World:GetServerDateString()
```


## GetServerTimeMs [​](#getservertimems)

`World:GetServerTimeMs()`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 服务器毫秒时间戳

- 该方法的其他说明：
  获取服务器时间（毫秒）。直接返回全局 `getServerTimeMs()` 的结果（毫秒时间戳）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取服务器时间（毫秒）
    World:GetServerTimeMs()
```


## SetSkyBoxAttr [​](#setskyboxattr)

`World:SetSkyBoxAttr(time, itype, value, worldId)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：广播

- 参数及类型：
  - time: [**`number`**](../enums.md#lua_type) 游戏时间(小时)
  - itype: [**`number`**](../enums.md#lua_type) 参数类型(SkyboxAttr) SkyboxAttr；取值见[枚举参考 · `SkyboxAttr`](../enums.md#cmpenv-skyboxattr)（共 14 项，如 `SkyboxAttr.SunScale`）
  - value: [**`number`**](../enums.md#lua_type) 参数值(0~100)

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置天空盒在指定时间点的属性参数  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = World:SetSkyBoxAttr(SkyboxTime.Current, SkyboxAttr.SunScale, 20)
```


## SetSkyBoxAttrWithNoTime [​](#setskyboxattrwithnotime)

`World:SetSkyBoxAttrWithNoTime(itype, value, worldId)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：广播

- 参数及类型：
  - itype: [**`number`**](../enums.md#lua_type) 参数类型(SkyboxAttr) SkyboxAttr；取值见[枚举参考 · `SkyboxAttr`](../enums.md#cmpenv-skyboxattr)（共 14 项，如 `SkyboxAttr.SunScale`）
  - value: [**`number`**](../enums.md#lua_type) 参数值(0~100)

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置天空盒属性参数（不带时间维度，直接作用于当前配置）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local ret = World:SetSkyBoxAttrWithNoTime(itype, value)
```


## SetSkyBoxColor [​](#setskyboxcolor)

`World:SetSkyBoxColor(time, itype, color, worldId)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：广播

- 参数及类型：
  - time: [**`number`**](../enums.md#lua_type) 游戏时间(小时)
  - itype: [**`number`**](../enums.md#lua_type) 颜色属性枚举(SkyboxColor) SkyboxColor；取值见[枚举参考 · `SkyboxColor`](../enums.md#cmpenv-skyboxcolor)（共 12 项，如 `SkyboxColor.Top`）
  - color: [**`string`**](../enums.md#lua_type) 16进制颜色值(如0xffffff)

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置天空盒在指定时间点的颜色参数  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = World:SetSkyBoxColor(SkyboxTime.Current, SkyboxColor.Top, [=[0x1e88e5]=])
```


## SetSkyBoxColorAnim [​](#setskyboxcoloranim)

`World:SetSkyBoxColorAnim(playerid, itype, color, animId, animTime, worldId)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - itype: [**`number`**](../enums.md#lua_type) 颜色属性枚举(SkyboxColor) SkyboxColor；取值见[枚举参考 · `SkyboxColor`](../enums.md#cmpenv-skyboxcolor)（共 12 项，如 `SkyboxColor.Top`）
  - color: [**`string`**](../enums.md#lua_type) 16进制颜色值(如0xffffff)
  - animId: [**`number`**](../enums.md#lua_type) 动画枚举(Easing) Easing；取值见[枚举参考 · `Easing`](../enums.md#cmpenv-easing)（共 33 项，如 `Easing.Linear`）
  - animTime: [**`number`**](../enums.md#lua_type) 动画时间

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  给指定玩家设置天空盒颜色参数（带动画过渡）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = World:SetSkyBoxColorAnim(Player:GetHostUin(), SkyboxColor.Moon, [=[0xffe082]=], Easing.Linear, 1)
```


## SetSkyBoxFilter [​](#setskyboxfilter)

`World:SetSkyBoxFilter(playerid, itype, value, worldId)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - itype: [**`number`**](../enums.md#lua_type) 参数类型(SkyboxFilter) SkyboxFilter；取值见[枚举参考 · `SkyboxFilter`](../enums.md#cmpenv-skyboxfilter)（共 15 项，如 `SkyboxFilter.Contrast`）
  - value: [**`number / string`**](../enums.md#lua_type) 参数值(0~100)或16进制颜色值(如0xffffff)

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  给指定玩家设置天空盒滤镜参数（数值或颜色）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = World:SetSkyBoxFilter(Player:GetHostUin(), SkyboxFilter.Contrast, 50)
```


## SetSkyBoxFilterAnim [​](#setskyboxfilteranim)

`World:SetSkyBoxFilterAnim(playerid, itype, value, animId, animTime, worldId)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - itype: [**`number`**](../enums.md#lua_type) 参数类型(SkyboxFilter) SkyboxFilter；取值见[枚举参考 · `SkyboxFilter`](../enums.md#cmpenv-skyboxfilter)（共 15 项，如 `SkyboxFilter.Contrast`）
  - value: [**`number / string`**](../enums.md#lua_type) 参数值(0~100)或颜色值
  - animId: [**`number`**](../enums.md#lua_type) 动画枚举(Easing) Easing；取值见[枚举参考 · `Easing`](../enums.md#cmpenv-easing)（共 33 项，如 `Easing.Linear`）
  - animTime: [**`number`**](../enums.md#lua_type) 动画时间

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  给指定玩家设置天空盒滤镜参数（带动画过渡）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = World:SetSkyBoxFilterAnim(Player:GetHostUin(), SkyboxFilter.Color, [=[0xffee58]=], Easing.Linear, 1)
```


## SetSkyBoxFilterForMod [​](#setskyboxfilterformod)

`World:SetSkyBoxFilterForMod(playerid, itype, value)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - itype: [**`number`**](../enums.md#lua_type) 滤镜类型（SKYBOXFILTER.COLOR / SKYBOXFILTER.TEMPLATE）；取值见[枚举参考 · `SkyboxFilter`](../enums.md#cmpenv-skyboxfilter)（共 15 项，如 `SkyboxFilter.Contrast`）
  - value: [**`number/table`**](../enums.md#lua_type) 颜色表 {r,g,b} 或模板值

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置天空盒滤镜（Mod 专用）。`itype` 取 `SKYBOXFILTER.COLOR` 时，若 `value` 为含 r/g/b 的表则启用后处理并 `SetColorGradingGain`；取 `SKYBOXFILTER.TEMPLATE` 且 value 为默认后处理时关闭后处理。成功返回 true，否则 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置天空盒滤镜（Mod 专用）
    local result = World:SetSkyBoxFilterForMod(Player:GetHostUin(), SKYBOXFILTER.COLOR, { r = 1, g = 1, b = 1 })
    print(result)
```


## SetSkyBoxFilterSwitch [​](#setskyboxfilterswitch)

`World:SetSkyBoxFilterSwitch(playerid, itype, value, worldId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - itype: [**`number`**](../enums.md#lua_type) 滤镜开关类型（须为 SkyboxFilterSwitch.Dofenable）；取值见[枚举参考 · `SkyboxFilterSwitch`](../enums.md#cmpenv-skyboxfilterswitch)（共 1 项，如 `SkyboxFilterSwitch.Dofenable`）
  - value: [**`boolean/number`**](../enums.md#lua_type) 开关值（布尔或 0/1）
  - worldId: [**`number`**](../enums.md#lua_type) 星球/世界id(默认当前主机所在星球)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置天空盒滤镜开关（景深）。`value` 支持布尔或 0/1；`itype` 须等于 `SkyboxFilterSwitch.Dofenable`。经 `UGCEnvInterface:OnTriggerTask(playerid, {"SetSkyBoxFilterSwitch", ...})` 下发给指定玩家。成功返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置天空盒滤镜开关（景深）
    local result = World:SetSkyBoxFilterSwitch(Player:GetHostUin(), SkyboxFilterSwitch.Dofenable, true, 0)
    print(result)
```


## SetSkyBoxMaps [​](#setskyboxmaps)

`World:SetSkyBoxMaps(itype, url, worldId)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：广播

- 参数及类型：
  - itype: [**`number`**](../enums.md#lua_type) 贴图类型(SkyboxMap) SkyboxMap；取值见[枚举参考 · `SkyboxMap`](../enums.md#cmpenv-skyboxmap)（共 3 项，如 `SkyboxMap.Sky`）
  - url: [**`string`**](../enums.md#lua_type) 图片链接

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置天空盒贴图  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
World:SetSkyBoxMaps(1, "textures/skybox/sky_1", 0)
```


## SetSkyBoxMapsAnim [​](#setskyboxmapsanim)

`World:SetSkyBoxMapsAnim(playerid, itype, url, animId, animTime, worldId)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家ID
  - itype: [**`number`**](../enums.md#lua_type) 贴图类型(SkyboxMap) SkyboxMap；取值见[枚举参考 · `SkyboxMap`](../enums.md#cmpenv-skyboxmap)（共 3 项，如 `SkyboxMap.Sky`）
  - url: [**`string`**](../enums.md#lua_type) 图片链接
  - animId: [**`number`**](../enums.md#lua_type) 动画枚举(Easing) Easing；取值见[枚举参考 · `Easing`](../enums.md#cmpenv-easing)（共 33 项，如 `Easing.Linear`）
  - animTime: [**`number`**](../enums.md#lua_type) 动画时间

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  给指定玩家设置天空盒贴图（带动画过渡）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = World:SetSkyBoxMapsAnim(Player:GetHostUin(), SkyboxMap.Sky, [=[0_30005]=], Easing.BackOut, 1)
```


## SetSkyBoxSwitch [​](#setskyboxswitch)

`World:SetSkyBoxSwitch(time, itype, value, worldId)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：广播

- 参数及类型：
  - time: [**`number`**](../enums.md#lua_type) 游戏时间(小时)
  - itype: [**`number`**](../enums.md#lua_type) 参数类型(SkyboxSwitch) SkyboxSwitch；取值见[枚举参考 · `SkyboxSwitch`](../enums.md#cmpenv-skyboxswitch)（共 1 项，如 `SkyboxSwitch.Fogenable`）
  - value: [**`number`**](../enums.md#lua_type) 开关值(0/1)

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置天空盒属性开关  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = World:SetSkyBoxSwitch(SkyboxTime.Current, SkyboxSwitch.Fogenable, true)
```


## SetSkyBoxTemplate [​](#setskyboxtemplate)

`World:SetSkyBoxTemplate(value, worldId)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：广播

- 参数及类型：
  - value: [**`number / string`**](../enums.md#lua_type) 模板值

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置天空盒模板（官方模板填数值，自定义模板填ID）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = World:SetSkyBoxTemplate(7)
```


## GetSkyBoxtime [​](#getskyboxtime)

`World:GetSkyBoxtime(time)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - time: [**`number`**](../enums.md#lua_type) 时间/时长(毫秒)

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 对齐后的天空盒时间档位；time 非数值返回 nil

- 该方法的其他说明：
  获取天空盒时间档位。把 `time` 对 4/6/8/12/16/18/20/24 分档，返回不超过 time 的最大档位（24 归 0）；time 为负时改用 `GetHours()`；time==99 原样返回 99。`time` 非数值返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取天空盒时间档位
    local result = World:GetSkyBoxtime(1)
    print(result)
```


## GetSnapshot [​](#getsnapshot)

`World:GetSnapshot(dt)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - dt: [**`number`**](../enums.md#lua_type) 快照编号/时间戳（用于拼接资源名 s_SnapshotForUGC{dt}）

- 返回值及类型：
  - result: [**`string`**](../enums.md#lua_type) 保存的快照资源名 s_SnapshotForUGC{dt}；未完成或未保存返回 nil

- 该方法的其他说明：
  获取并保存当前世界的截图快照。需先由 `Snapshot(w,h)` 发起、且在 `SnapshotForGame:isSnapshotFinished()` 完成后调用；把截图存为 `data/ugc/resource/assets/pic/s_SnapshotForUGC{dt}.png` 并登记为地图资源（类型 5），返回资源名 `s_SnapshotForUGC{dt}`；`dt` 为空或未完成时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取并保存当前世界的截图快照
    local result = World:GetSnapshot(1)
    print(result)
```

需在 `Snapshot(w,h)` 发起且截图完成后调用（内部以 `SnapshotForGame:isSnapshotFinished()` 判断）。把截图保存为 `data/ugc/resource/assets/pic/s_SnapshotForUGC{dt}.png` 并登记为地图资源，返回资源名 `s_SnapshotForUGC{dt}`。

```lua
local name = World:GetSnapshot(1)
if name then
    print(name)
end
```

> `dt` 为空、截图未完成或当前世界无效时返回 nil。


## GetSpawnPoint [​](#getspawnpoint)

`World:GetSpawnPoint(worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - worldId: [**`number`**](../enums.md#lua_type) 星球/世界id(默认当前主机所在星球)

- 返回值及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标x
  - y: [**`number`**](../enums.md#lua_type) 坐标y
  - z: [**`number`**](../enums.md#lua_type) 坐标z

- 该方法的其他说明：
  取当前地图/世界配置的默认出生点  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x, y, z = World:GetSpawnPoint()
```


## SetSpawnPoint [​](#setspawnpoint)

`World:SetSpawnPoint(x, y, z, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x|y|z: [**`number`**](../enums.md#lua_type) 方块坐标

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置世界默认出生点坐标  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x, y, z = Actor:GetPosition(Player:GetHostUin())

local result = World:SetSpawnPoint(x, y, z)
```


## CheckSummerActActivate [​](#checksummeractactivate)

`World:CheckSummerActActivate(callback, activatename)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - callback: [**`function`**](../enums.md#lua_type) 回调函数（当前源码未使用）
  - activatename: [**`string`**](../enums.md#lua_type) 活动名称（当前源码未使用）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 恒返回 false（当前版本函数体直接 return false）

- 该方法的其他说明：
  检测夏日活动是否已激活。当前版本源码函数体直接 `return false`，`callback` 与 `activatename` 形参均未被使用，调用恒返回 false（不触发回调、不执行任何逻辑）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 检测夏日活动是否已激活
    local result = World:CheckSummerActActivate(function() end, "summer")
    print(result)
```


## GetTimeFromDateString [​](#gettimefromdatestring)

`World:GetTimeFromDateString(date_str)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - date_str: [**`string`**](../enums.md#lua_type) 日期时间字符串，如 2026-10-18 12:00:00

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 解析出的时间戳；入参非法返回 0，数字不足 3 组时无返回（nil）

- 该方法的其他说明：
  从日期字符串解析时间戳。从 `date_str` 中提取数字，前三位按 年/月/日、其后可选 时/分/秒 组成 `os.time`（缺省补 0）；数字不足 3 组或入参非法返回 0（隐含 nil）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 从日期字符串解析时间戳
    local result = World:GetTimeFromDateString("2026-10-18 12:00:00")
    print(result)
```


## SetTimeVanishingSpeed [​](#settimevanishingspeed)

`World:SetTimeVanishingSpeed(speed)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：广播

- 参数及类型：
  - speed: [**`number`**](../enums.md#lua_type) 时间流逝速度

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置天空盒时间流逝速度  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = World:SetTimeVanishingSpeed(20)
```


## GetTreeModel [​](#gettreemodel)

`World:GetTreeModel(stBlockPos, bCreateActorTree)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - stBlockPos: [**`table`**](../enums.md#lua_type) 方块坐标 {x,y,z}
  - bCreateActorTree: [**`boolean`**](../enums.md#lua_type) 是否创建模型对象（缺省 true）

- 参数结构说明：

  **`stBlockPos`**

  `stBlockPos` 为目标方块坐标（三个分量都必填，缺一返回 nil）：

  ```lua
  World:GetTreeModel({ x = 0, y = 50, z = 0 }, true)
  ```

- 返回值及类型：
  - result: [**`table`**](../enums.md#lua_type) {actorid=模型对象ID, blocks={方块ID=数量}}；取不到返回 nil

- 返回表字段：

  返回树模型信息表（取不到返回 `nil`）：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `actorid` | number | 模型对象 ID |
  | `blocks` | table | `{ [方块ID] = 数量 }` 的映射 |

  ```lua
  local model = World:GetTreeModel({ x = 0, y = 50, z = 0 }, true)
  for blockid, num in pairs(model and model.blocks or {}) do print(blockid, num) end
  ```

- 该方法的其他说明：
  获取指定方块位置的树模型信息。`stBlockPos` 为 `{x,y,z}` 方块坐标，`bCreateActorTree` 缺省 true。以该点方块ID经 `SGFramework:GetTreeModel` 取模型，返回 `{actorid=模型对象ID, blocks={方块ID=数量}}`；无数据返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local pos = { x = 0, y = 50, z = 0 }
local model = World:GetTreeModel(pos, true)

if model then
    print("模型对象ID:", model.actorid)

    for blockid, num in pairs(model.blocks or {}) do
        print("方块:", blockid, "数量:", num)
    end
end
```

返回一个表 `{ actorid = 模型对象ID, blocks = { [方块ID] = 数量 } }`；两者都不存在时返回 nil。

```lua
local data = World:GetTreeModel({ x = 0, y = 0, z = 0 }, true)
if data then
    print(data.actorid)
    for id, n in pairs(data.blocks or {}) do
        print(id, n)
    end
end
```


## GetTreeModelMod [​](#gettreemodelmod)

`World:GetTreeModelMod(stBlockPosList, bCreateActorTree)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - stBlockPosList: [**`table`**](../enums.md#lua_type) 方块位置/ID 列表
  - bCreateActorTree: [**`boolean`**](../enums.md#lua_type) 是否创建模型对象（缺省 true）

- 参数结构说明：

  **`stBlockPosList`**

  `stBlockPosList` 为方块坐标数组：

  ```lua
  World:GetTreeModelMod({ { x = 0, y = 50, z = 0 }, { x = 1, y = 50, z = 0 } }, true)
  ```

- 返回值及类型：
  - result: [**`table`**](../enums.md#lua_type) {actorid=模型对象ID, blocks={方块ID=数量}}；取不到返回 nil

- 返回表字段：

  返回多棵树模型信息表（元素结构同 `GetTreeModel`：`actorid` + `blocks`）：

  ```lua
  local models = World:GetTreeModelMod({ { x = 0, y = 50, z = 0 } }, true)
  ```

- 该方法的其他说明：
  获取一组方块位置的 Mod 树模型信息。`stBlockPosList` 为方块位置/ID 列表（转 int 向量），`bCreateActorTree` 缺省 true。经 `SGFramework:GetTreeModelMod` 取模型，返回 `{actorid=模型对象ID, blocks={方块ID=数量}}`；无数据返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取一组方块位置的 Mod 树模型信息
    local result = World:GetTreeModelMod({ 0 }, true)
    print(result)
```


## SetWeatherType [​](#setweathertype)

`World:SetWeatherType(wtype)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - wtype: [**`number`**](../enums.md#lua_type) 天气类型ID；取值见[枚举参考 · `GroupWeatherType`](../enums.md#cmpenv-groupweathertype)（共 12 项，如 `GroupWeatherType.ShineAndRain`）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) ModPackMgr:setWeatherType 的返回值；ModPackMgr 不可用时返回 true

- 该方法的其他说明：
  设置天气类型。转调 `ModPackMgr:setWeatherType(wtype)` 并返回其结果；`ModPackMgr` 不可用时返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置天气类型
    local result = World:SetWeatherType(0)
    print(result)
```


## GetWorldById [​](#getworldbyid)

`World:GetWorldById(worldId)`

- **API 信息**：🚫 未注入全局服务（`DevApiCfg.services` / `devServices` 均未登记）

- 参数及类型：
  - worldId: [**`number`**](../enums.md#lua_type) 星球/世界id(默认当前主机所在星球)

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) 返回获取到的世界ID（类型：nil）

- 该方法的其他说明：
  根据ID获取世界。内部通过调用 `Mod:GetCfgIdByAssetId`、`WorldMgr:getWorld` 等接口完成。注意：当条件不满足时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据ID获取世界
    local result = World:GetWorldById(0)
    print(result)
```


## GetWorldCreateMobRule [​](#getworldcreatemobrule)

`World:GetWorldCreateMobRule(biometype, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - biometype: [**`number`**](../enums.md#lua_type) 地形类型(BiomeType), biometype < 0 返回全部, biometype > 0 返回指定地形 BiomeType；取值见[枚举参考 · `BiomeType`](../enums.md#cmpenv-biometype)（共 106 项，如 `BiomeType.Sea`）
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID(默认当前主机所在星球)

- 返回值及类型：
  - ret: [**`table / nil`**](../enums.md#lua_type) biometype < 0 时返回 {[biomeId]={{id, weight}}}, biometype > 0 时返回 {{id, weight}}

- 返回表字段：

  返回刷怪规则表，结构随 `biometype` 变化：

  | `biometype` | 返回结构 |
  | --- | --- |
  | `< 0` | `{ [biomeId] = { { id = 怪物ID, weight = 权重 }, ... } }` |
  | `> 0` | `{ { id = 怪物ID, weight = 权重 }, ... }` |

  ```lua
  local ret = World:GetWorldCreateMobRule(-1, 0)
  for biomeId, list in pairs(ret or {}) do
      for _, m in ipairs(list) do print(biomeId, m.id, m.weight) end
  end
  ```

- 该方法的其他说明：
  获取生物生成密度（不保存，退出游戏后失效）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local ret = World:GetWorldCreateMobRule(biometype, worldId)
```


## SetWorldCreateMobRule [​](#setworldcreatemobrule)

`World:SetWorldCreateMobRule(cfgs, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - cfgs: [**`table`**](../enums.md#lua_type) 生物规则配置
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID(默认当前主机所在星球)

- 参数结构说明：

  **`cfgs`**

  `cfgs` 为「群系 → 刷怪权重表」的两层结构：

  | 层级 | 类型 | 说明 |
  | --- | --- | --- |
  | 第一层下标 | number | 群系下标（从 1 开始） |
  | 第二层元素 | table | `{ id = 怪物配置ID, weight = 权重 }`，`id` 可传资源 ID 字符串 |

  ```lua
  World:SetWorldCreateMobRule({
      { { id = 3400, weight = 100 }, { id = 3401, weight = 50 } },
  }, 0)
  ```

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置世界生物生成规则,地图没有这个地形会设置失败（不保存，退出游戏后失效）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 第一层为群系下标，第二层为 { id, weight } 列表
World:SetWorldCreateMobRule({
    { { id = 3400, weight = 100 }, { id = 3401, weight = 50 } },
}, 0)
```


## GetWorldid [​](#getworldid)

`World:GetWorldid()`

- **API 信息**：🚫 未注入全局服务（`DevApiCfg.services` / `devServices` 均未登记）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 返回获取到的世界ID（类型：number）

- 该方法的其他说明：
  获取世界ID。内部通过调用 `WorldMgr:getFromWorldID` 等接口完成。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取世界ID
    World:GetWorldid()
```


## GetWorldId [​](#getworldid)

`World:GetWorldId(worldId)`

- **API 信息**：🚫 未注入全局服务（`DevApiCfg.services` / `devServices` 均未登记）

- 参数及类型：
  - worldId: [**`number`**](../enums.md#lua_type) 星球/世界id(默认当前主机所在星球)

- 返回值及类型：
  - result: [**`nil/number`**](../enums.md#lua_type) 返回获取到的世界ID（类型：nil/number）

- 该方法的其他说明：
  获取世界ID。内部通过调用 `CurWorld:getCurMapID` 等接口完成。注意：当条件不满足时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取世界ID
    local result = World:GetWorldId(0)
    print(result)
```


## SpawnCreature [​](#spawncreature)

`World:SpawnCreature(x, y, z, mobid, num, trigger, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标x
  - y: [**`number`**](../enums.md#lua_type) 坐标y
  - z: [**`number`**](../enums.md#lua_type) 坐标z
  - mobid: [**`number / string`**](../enums.md#lua_type) 生物类型
  - num: [**`number / nil`**](../enums.md#lua_type) 数量
  - trigger: [**`boolean / nil`**](../enums.md#lua_type) 是否触发事件
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID

- 返回值及类型：
  - objs: [**`table / nil`**](../enums.md#lua_type) 生成的生物ID数组

- 返回表字段：

  返回生成的生物对象 ID 数组（失败返回 `nil`）：

  ```lua
  local objs = World:SpawnCreature(0, 50, 0, 3400, 1, false, 0)
  for _, objid in ipairs(objs or {}) do print(objid) end
  ```

- 该方法的其他说明：
  在指定位置生成生物（怪物/NPC/动物等）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x1, y1, z1 = Actor:GetPosition(Player:GetHostUin())

local creatures = World:SpawnCreature(x1 + 5, y1 + 1, z1, 3400, 1, true, WorldId)
```


## AddCustomMarker [​](#addcustommarker)

`World:AddCustomMarker(uin, iconName, name, x, z, level, trace, des, desColor, iconMask, desc, type)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin（注意：当前源码函数体内未使用该参数）
  - iconName: [**`string`**](../enums.md#lua_type) 小地图图标资源名（标记的唯一图标标识）
  - name: [**`string`**](../enums.md#lua_type) 标记名称（同一图标下用于区分）
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量
  - level: [**`number`**](../enums.md#lua_type) 标记显示层级
  - trace: [**`boolean`**](../enums.md#lua_type) 是否在该标记位置绘制追踪线
  - des: [**`string`**](../enums.md#lua_type) 标记的描述文本
  - desColor: [**`number/string`**](../enums.md#lua_type) 描述文本颜色（十六进制数值或颜色串，默认 -1 无色）
  - iconMask: [**`number`**](../enums.md#lua_type) 图标遮罩/叠加图标ID
  - desc: [**`string`**](../enums.md#lua_type) 标记的附加说明文本
  - type: [**`number`**](../enums.md#lua_type) 标记类型（透传给小地图控件）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 始终返回 true（小地图控件可用即视为成功）

- 该方法的其他说明：
  在地图小地图上添加一个自定义标记。经 `MainInterfaceHelp:GetMiniMapCtrl()` 调用 `addCustomMarker(iconName, name, x, z, level, trace, des, desColor, iconMask, desc, type)`；标记以图标资源名 `iconName` 与 `name` 标识，坐标为 x/z（格）。注意形参 `uin` 在函数体内并未被使用。始终返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
World:AddCustomMarker(
    Player:GetHostUin(),
    "icon_1",             -- iconName 图标资源名
    "集合点",              -- name 标记名
    0, 0,                 -- x, z
    1,                    -- level
    "",                   -- trace 追踪标识
    "集合点描述",          -- des
    [=[0xffffff]=],       -- desColor
    "",                   -- iconMask
    "集合点描述",          -- desc
    1                     -- type
)
```

**参数含义（对照 `services/world.lua`）**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `uin` | number | 玩家Uin（当前源码函数体内**未使用**，可传 0） |
| `iconName` | string | 小地图图标资源名（标记的唯一图标标识） |
| `name` | string | 标记名称（同一图标下用于区分） |
| `x` / `z` | number | 标记的世界坐标（格），**不含 y** |
| `level` | number | 标记显示层级 |
| `trace` | boolean | 是否在该标记位置绘制追踪线 |
| `des` | string | 标记描述文本 |
| `desColor` | number/string | 描述文本颜色（十六进制数值或颜色串，默认 -1 无色） |
| `iconMask` | number | 图标遮罩/叠加图标ID |
| `desc` | string | 附加说明文本 |
| `type` | number | 标记类型（透传给小地图控件） |

```lua
-- 在 (10, 20) 处添加一个名为 flag 的标记
World:AddCustomMarker(0, "icon_flag", "flag", 10, 20, 0, true, "据点", 0xFFFFFF, 0, "说明", 0)
-- 修改 / 删除该标记
World:EditCustomMarker(0, "icon_flag", "flag", 10, 20, 0, false, "据点", 0xFFFFFF, 0, "说明", 0)
World:DelCustomMarker(0, "icon_flag", "flag", 10, 20, 0)
```

> 标记以 `iconName` + `name` 为标识，编辑/删除需与添加时一致；`ClearCustomMarkerByResName` 可按 `iconName` 一次性清除同类全部标记。


## SpawnEquipOrGun [​](#spawnequiporgun)

`World:SpawnEquipOrGun(x, y, z, itemid, worldId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量
  - itemid: [**`number/string`**](../enums.md#lua_type) 装备/枪械的道具ID，或资源ID字符串
  - worldId: [**`number`**](../enums.md#lua_type) 星球/世界id(默认当前主机所在星球)

- 返回值及类型：
  - result: [**`number/boolean`**](../enums.md#lua_type) 生成的对象ID；失败返回 false，world 不存在时无返回（nil）

- 该方法的其他说明：
  生成装备/枪械掉落物。`itemid` 支持道具ID或资源ID字符串（转 `Mod:GetCfgIdByAssetId`）；经 `GetWorldActorMgr(world):spawnEquipOrGun(x,y,z,itemid)` 生成，返回其对象ID `objid`；失败或 world 不存在返回 false/nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 生成装备/枪械掉落物
    local result = World:SpawnEquipOrGun(0, 0, 0, 0, 0)
    print(result)
```


## CreateExplosion [​](#createexplosion)

`World:CreateExplosion(objid, x, y, z, explosionRadius, flaming, smoking, dirmask, damageType)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 来源对象（造成爆炸的角色）ID，可省略
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量
  - explosionRadius: [**`number`**](../enums.md#lua_type) 爆炸半径
  - flaming: [**`boolean`**](../enums.md#lua_type) 是否带火焰（默认 false）
  - smoking: [**`boolean`**](../enums.md#lua_type) 是否带烟雾（默认 false）
  - dirmask: [**`number`**](../enums.md#lua_type) 方向掩码（默认 0）
  - damageType: [**`number`**](../enums.md#lua_type) 伤害类型（默认 0）；取值见[枚举参考 · `ExplodeDmgType`](../enums.md#cmpenv-explodedmgtype)（共 7 项，如 `ExplodeDmgType.Physical`）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否成功创建爆炸（CurWorld 不支持时返回 false）

- 该方法的其他说明：
  在指定坐标创建一次爆炸。参数依次为来源对象ID `objid`、坐标 (x,y,z)、爆炸半径 `explosionRadius`、是否火焰 `flaming`（默认 false）、是否烟雾 `smoking`（默认 false）、方向掩码 `dirmask`（默认 0）、伤害类型 `damageType`（默认 0）。内部经当前世界 `CurWorld:createExplosion(actor, ...)` 触发，成功返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 在指定坐标创建一次爆炸
    local result = World:CreateExplosion(0, 0, 0, 0, 5, false, false, 0, 0)
    print(result)
```

**参数含义**

| 参数 | 类型 | 默认 | 说明 |
| --- | --- | --- | --- |
| `objid` | number | - | 来源对象（造成爆炸的角色）ID，可省略 |
| `x` / `y` / `z` | number | - | 爆炸坐标（格） |
| `explosionRadius` | number | - | 爆炸半径 |
| `flaming` | boolean | false | 是否带火焰 |
| `smoking` | boolean | false | 是否带烟雾 |
| `dirmask` | number | 0 | 方向掩码 |
| `damageType` | number | 0 | 伤害类型 |

```lua
-- 在 (0, 5, 0) 处造成半径 5、带火焰的爆炸
World:CreateExplosion(0, 0, 5, 0, 5, true, false, 0, 0)
```


## CreateExplosionNew [​](#createexplosionnew)

`World:CreateExplosionNew(x, y, z, radius, upHalf, atkValue, isDestroyBlock)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量
  - radius: [**`number`**](../enums.md#lua_type) 爆炸半径
  - upHalf: [**`number`**](../enums.md#lua_type) 上半球高度
  - atkValue: [**`number`**](../enums.md#lua_type) 攻击力/伤害值
  - isDestroyBlock: [**`boolean`**](../enums.md#lua_type) 是否破坏方块

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否成功创建爆炸（CurWorld 不支持时返回 false）

- 该方法的其他说明：
  创建一次新型爆炸。以 `WCoord(x,y,z)` 构造坐标后调用 `CurWorld:createExplosionNew(pos, radius, upHalf, atkValue, isDestroyBlock)`，参数依次为坐标、半径 `radius`、上半球高度 `upHalf`、攻击力 `atkValue`、是否破坏方块 `isDestroyBlock`。成功返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 创建一次新型爆炸
    local result = World:CreateExplosionNew(0, 0, 0, 5, 0, 0, true)
    print(result)
```

**参数含义**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `x` / `y` / `z` | number | 爆炸坐标（格） |
| `radius` | number | 爆炸半径 |
| `upHalf` | number | 上半球高度 |
| `atkValue` | number | 攻击力/伤害值 |
| `isDestroyBlock` | boolean | 是否破坏方块 |

```lua
World:CreateExplosionNew(0, 5, 0, 5, 0, 10, true)
```


## AddGameTimes [​](#addgametimes)

`World:AddGameTimes(timeenum, value)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_World_AddGameTimes"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - timeenum: [**`number`**](../enums.md#lua_type) 时间单位枚举（EventDate.Day 按天、Hour 按小时，其余无效）；取值见[枚举参考 · `EventDate`](../enums.md#cmpenv-eventdate)（共 8 项，如 `EventDate.Year`）
  - value: [**`number`**](../enums.md#lua_type) 增加的时间数量（正整数）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否成功增加世界时间（时间锁开启或参数非法返回 false）

- 该方法的其他说明：
  增加世界时间（支持按天或小时）。`timeenum` 取 `EventDate.Day` 时把 value 按每天 24000 刻度换算、取 `Hour` 时按每小时 1000 换算，其余取值按 0 处理（无效）。value 须为正整数；若已开启时间锁（`GMRULE_TIMELOCKED==1`）则拒绝并提示「游戏时间锁定，无法增加」。GM 运行时经 `WorldMgr:AddTimeForTrigger`，否则经 `WorldMgr:addWorldTime` 累加。返回是否成功。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 增加世界时间（支持按天或小时）
    local result = World:AddGameTimes(EventDate.Hour, 1)
    print(result)
```

**`timeenum` 取值与换算**

| timeenum | 换算 |
| --- | --- |
| `EventDate.Day` | `value × 24000`（每天 24000 刻度） |
| `EventDate.Hour` | `value × 1000`（每小时 1000 刻度） |
| 其它 | 视为无效，按 0 处理，方法返回 false |

```lua
-- 世界时间前进 2 小时
World:AddGameTimes(EventDate.Hour, 2)
```

> 若已开启时间锁（游戏规则 `GMRULE_TIMELOCKED` 为 1），则拒绝增加并提示「游戏时间锁定，无法增加」，返回 false。


## AddGravity [​](#addgravity)

`World:AddGravity(value, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - value: [**`number`**](../enums.md#lua_type) 增加量

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  在当前重力基础上增加一个值  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local ret = World:AddGravity(value)
```


## SpawnItem [​](#spawnitem)

`World:SpawnItem(x, y, z, itemid, num, worldId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量
  - itemid: [**`number/string`**](../enums.md#lua_type) 道具ID，或资源ID字符串
  - num: [**`number`**](../enums.md#lua_type) 生成数量（缺省 1）
  - worldId: [**`number`**](../enums.md#lua_type) 星球/世界id(默认当前主机所在星球)

- 返回值及类型：
  - result: [**`number/boolean`**](../enums.md#lua_type) 生成的道具对象ID；失败返回 false

- 该方法的其他说明：
  生成一个掉落道具。`itemid` 支持道具ID或资源ID字符串（转 `Mod:GetCfgIdByAssetId`），经 `CheckItemScriptUse` 校验后调 `world:SpawnChargeItem(x,y,z,itemid,num)`，并把返回对象标记为道具生成类型 6。成功返回对象ID `objid`，否则 false。`num` 缺省 1。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 生成一个掉落道具
    local result = World:SpawnItem(0, 0, 0, 0, 1, 0)
    print(result)
```


## RegisterMatchTeleport [​](#registermatchteleport)

`World:RegisterMatchTeleport(content)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - content: [**`table`**](../enums.md#lua_type) 注册数据（须含 player_uin、detail；函数会补 type=0）

- 参数结构说明：

  **`content`**

  `content` 为匹配传送数据，核心字段：

  | 字段 | 类型 | 必填 | 说明 |
  | --- | --- | --- | --- |
  | `player_uin` | number | 是 | 目标玩家 Uin |
  | `detail` | table | 是 | 传送详情（由匹配服结构决定） |
  | `type` | number | — | 方法内部固定写入 `0`，无需传 |

  ```lua
  World:RegisterMatchTeleport({ player_uin = Player:GetHostUin(), detail = { } })
  ```

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否成功注册（content 缺 player_uin/detail 返回 false）

- 该方法的其他说明：
  注册一次匹配传送。要求 `content` 含 `player_uin` 与 `detail`，强制 `content.type=0` 后调用全局 `RegisterMatchTeleport(content)`。成功返回 true，否则 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
World:RegisterMatchTeleport({
    player_uin = Player:GetHostUin(),
    detail = { },   -- 传送详情（由匹配服下发结构决定）
})
```


## SpawnProjectile [​](#spawnprojectile)

`World:SpawnProjectile(objid, itemid, x, y, z, dstx, dsty, dstz, speed, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number / nil`**](../enums.md#lua_type) 发射者objid
  - itemid: [**`number / string`**](../enums.md#lua_type) 道具ID或资源ID
  - x: [**`number`**](../enums.md#lua_type) 起点x
  - y: [**`number`**](../enums.md#lua_type) 起点y
  - z: [**`number`**](../enums.md#lua_type) 起点z
  - dstx: [**`number`**](../enums.md#lua_type) 目标x
  - dsty: [**`number`**](../enums.md#lua_type) 目标y
  - dstz: [**`number`**](../enums.md#lua_type) 目标z
  - speed: [**`number / nil`**](../enums.md#lua_type) 速度
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID(默认当前主机所在星球)

- 返回值及类型：
  - objid: [**`number / nil`**](../enums.md#lua_type) 投掷物objid

- 该方法的其他说明：
  在起点生成一个投掷物并朝目标点飞行（可指定速度）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x, y, z = Actor:GetPosition(Player:GetHostUin())

-- 生成石箭往x+20,y+5,z方向射出， 速度10

local projectile = World:SpawnProjectile(Player:GetHostUin(), 12051, x, y, z, x + 20, y + 5, z, 10, WorldId)
```


## SpawnProjectileByDir [​](#spawnprojectilebydir)

`World:SpawnProjectileByDir(objid, itemid, x, y, z, dirx, diry, dirz, speed, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 发射者objid
  - itemid: [**`number / string`**](../enums.md#lua_type) 道具类型/资源ID
  - x|y|z: [**`number`**](../enums.md#lua_type) 生成位置坐标
  - dirx|diry|dirz: [**`number`**](../enums.md#lua_type) 飞行方向分量
  - speed: [**`number`**](../enums.md#lua_type) 速度
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID(默认当前主机所在星球)

- 返回值及类型：
  - ret: [**`number / nil`**](../enums.md#lua_type) 投掷物ID（失败返回nil）

- 该方法的其他说明：
  在指定位置生成投掷物，按指定方向飞行（可指定速度）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x, y, z = Actor:GetPosition(Player:GetHostUin())

local projectile = World:SpawnProjectileByDir(Player:GetHostUin(), 12051, x, y, z, 20, 5, 20, 10, WorldId)
```


## ClearCustomMarkerByResName [​](#clearcustommarkerbyresname)

`World:ClearCustomMarkerByResName(uin, iconName)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - iconName: [**`string`**](../enums.md#lua_type) 要清除的图标资源名

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 始终返回 true

- 该方法的其他说明：
  按图标资源名清除自定义标记。经 `MainInterfaceHelp:GetMiniMapCtrl()` 调用 `delCustomMarkerByResName(iconName)`，删除该图标资源名下的所有自定义标记。始终返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 按图标资源名清除自定义标记
    local result = World:ClearCustomMarkerByResName(Player:GetHostUin(), "icon_name")
    print(result)
```


## CloseStorageBoxFrame [​](#closestorageboxframe)

`World:CloseStorageBoxFrame(uin)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否关闭了存储箱界面（界面未显示时返回 false）

- 该方法的其他说明：
  关闭存储箱界面。若 `MiniUIManager` 中 `storageBoxFrameAutoGen` 界面正在显示，则调用 `CloseUI` 关闭并返回 true，否则返回 false。形参 `uin` 未使用。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 关闭存储箱界面
    local result = World:CloseStorageBoxFrame(Player:GetHostUin())
    print(result)
```


## PlayParticle [​](#playparticle)

`World:PlayParticle(pos, particleIdArg, ptimeArg, offset, rot, scale, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - pos: [**`table`**](../enums.md#lua_type) 位置（米）
  - particleIdArg: [**`number / string / table`**](../enums.md#lua_type) 特效ID/路径或数组
  - ptimeArg: [**`number / nil`**](../enums.md#lua_type) 持续秒数
  - offset: [**`table / nil`**](../enums.md#lua_type) 偏移（米）
  - rot: [**`table / nil`**](../enums.md#lua_type) 旋转
  - scale: [**`table / nil`**](../enums.md#lua_type) 缩放
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  在指定位置播放粒子特效（支持单个或多个特效）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x, y, z = Actor:GetPosition(Player:GetHostUin())

local result = World:PlayParticle({x = x, y = y, z = z}, 1001, 2, WorldId)
```


## PlayParticleEffect [​](#playparticleeffect)

`World:PlayParticleEffect(x, y, z, particleId, scale, ptime, bUsePlayerViewRange, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量
  - particleId: [**`number`**](../enums.md#lua_type) 粒子特效ID
  - scale: [**`number`**](../enums.md#lua_type) 缩放倍数（缺省 1）
  - ptime: [**`number`**](../enums.md#lua_type) 播放时长（秒；非正表示按定义时长/常驻）
  - bUsePlayerViewRange: [**`boolean`**](../enums.md#lua_type) 是否按玩家可视范围播放
  - worldId: [**`number`**](../enums.md#lua_type) 星球/世界id(默认当前主机所在星球)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否成功播放（world 或特效定义无效返回 false）

- 该方法的其他说明：
  在指定坐标播放粒子特效。坐标向下取整，`particleId` 经 `DefMgr:getParticleDef` 转资源路径；`scale` 缺省 1；播放时长按 `PlayMode` 处理（PlayMode==2 且未给 ptime 时用定义时长×20，否则 ptime×20；非正 ptime 记 -1）。成功返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 在指定坐标播放粒子特效
    local result = World:PlayParticleEffect(0, 0, 0, 0, 1, -1, true, 0)
    print(result)
```


## StopParticleEffectOnPos [​](#stopparticleeffectonpos)

`World:StopParticleEffectOnPos(x, y, z, particleId, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量
  - particleId: [**`number`**](../enums.md#lua_type) 粒子特效ID
  - worldId: [**`number`**](../enums.md#lua_type) 星球/世界id(默认当前主机所在星球)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否成功停止（参数或特效定义无效返回 false）

- 该方法的其他说明：
  停止指定坐标上的粒子特效。坐标向下取整，`particleId` 经 `DefMgr:getParticleDef` 转资源路径后调 `world:stopParticleEffectOnPos(x,y,z,path)`。成功返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 停止指定坐标上的粒子特效
    local result = World:StopParticleEffectOnPos(0, 0, 0, 0, 0)
    print(result)
```


## StopParticleOnPos [​](#stopparticleonpos)

`World:StopParticleOnPos(x, y, z, particleId, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标x
  - y: [**`number`**](../enums.md#lua_type) 坐标y
  - z: [**`number`**](../enums.md#lua_type) 坐标z
  - particleId: [**`number / string`**](../enums.md#lua_type) 特效ID或路径
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  停止指定位置的粒子特效（支持传特效ID或路径）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x, y, z = Actor:GetPosition(Player:GetHostUin())

local result = World:StopParticleOnPos(x, y, z, 1001, WorldId)
```


## PlaySoundEffectOnPos [​](#playsoundeffectonpos)

`World:PlaySoundEffectOnPos(pos, soundId, volume, pitch, isLoop, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - pos: [**`table`**](../enums.md#lua_type) 位置
  - soundId: [**`number`**](../enums.md#lua_type) 音效ID
  - volume: [**`number`**](../enums.md#lua_type) 音量(0~100)
  - pitch: [**`number / nil`**](../enums.md#lua_type) 音调
  - isLoop: [**`boolean`**](../enums.md#lua_type) 是否循环
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  在指定位置播放音效（可设置音量/音调/是否循环）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x, y, z = Actor:GetPosition(Player:GetHostUin())

local result = World:PlaySoundEffectOnPos({x = x, y = y, z = z}, 10946, 100, 1, false, WorldId)
```


## PauseSoundEffectOnPos [​](#pausesoundeffectonpos)

`World:PauseSoundEffectOnPos(pos, soundId, pause, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - pos: [**`table`**](../enums.md#lua_type) 位置
  - soundId: [**`number`**](../enums.md#lua_type) 音效ID（-1表示全部）
  - pause: [**`boolean`**](../enums.md#lua_type) true暂停 false恢复
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID(默认当前主机所在星球)

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  暂停或恢复指定位置的音效（传 -1 表示该位置所有音效）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x, y, z = Actor:GetPosition(Player:GetHostUin())

local result = World:PauseSoundEffectOnPos({x = x, y = y, z = z}, 10946, true, WorldId)
```


## StopSoundEffectOnPos [​](#stopsoundeffectonpos)

`World:StopSoundEffectOnPos(pos, soundId, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - pos: [**`table`**](../enums.md#lua_type) 位置
  - soundId: [**`number`**](../enums.md#lua_type) 音效ID（-1表示全部）
  - worldId: [**`number / nil`**](../enums.md#lua_type) 星球ID(默认当前主机所在星球)

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  停止指定位置上的音效（传 -1 表示停止该位置所有音效）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x, y, z = Actor:GetPosition(Player:GetHostUin())

local result = World:StopSoundEffectOnPos({x = x, y = y, z = z}, 10946, WorldId)
```


## SendToClientOpenTransferStationUI [​](#sendtoclientopentransferstationui)

`World:SendToClientOpenTransferStationUI(playerid, mapid, srcGateId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 目标玩家Uin
  - mapid: [**`number`**](../enums.md#lua_type) 地图ID
  - srcGateId: [**`number`**](../enums.md#lua_type) 源星门/传送站ID

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) 无返回值

- 该方法的其他说明：
  向指定玩家下发打开传送站界面的消息。构造含 `playerid`/`mapid`/`srcGateId` 的 content，经 `SandboxLuaMsg.sendToClient(playerid, UGC.OPEN_TRANSFERSTATION_UI, content)` 下发；`playerid` 为空时不发送。无返回值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 向指定玩家下发打开传送站界面的消息
    World:SendToClientOpenTransferStationUI(0, 0, 0)
```


## ShowTransferView [​](#showtransferview)

`World:ShowTransferView(playerid, mapid, srcGateId)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 目标玩家Uin
  - mapid: [**`number`**](../enums.md#lua_type) 地图ID
  - srcGateId: [**`number`**](../enums.md#lua_type) 源星门/传送站ID

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否成功打开/下发传送站界面（无主玩家时返回 false）

- 该方法的其他说明：
  显示传送站界面。若 `playerid` 非本机主玩家：非远端模式下改走 `SendToClientOpenTransferStationUI` 下发给该玩家；本机玩家则取 `StarStationManager:GetDestStarStationTransferList` 目标站列表，无目标站时提示（`GetS(21497)`），有则 `openStarStationView` 打开界面。成功返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 显示传送站界面
    local result = World:ShowTransferView(0, 0, 0)
    print(result)
```


## UseTransferTo [​](#usetransferto)

`World:UseTransferTo(playerUin, toUin)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerUin: [**`number`**](../enums.md#lua_type) 发起传送的玩家Uin
  - toUin: [**`number`**](../enums.md#lua_type) 目标玩家Uin

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 传送接口的返回码；CurWorld 不可用时返回 -1

- 该方法的其他说明：
  把玩家传送到指定玩家。经 `StarStationTransferMgr:transferPlayerToPlayer(playerUin, toUin)` 执行玩家间传送并返回其结果；`CurWorld` 不可用时返回 -1。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 把玩家传送到指定玩家
    local result = World:UseTransferTo(0, 0)
    print(result)
```

```lua
-- 把玩家 A 传送到玩家 B
local ret = World:UseTransferTo(playerUinA, playerUinB)
```

> 内部经 `StarStationTransferMgr:transferPlayerToPlayer` 执行，返回其返回码；`CurWorld` 不可用时返回 -1。


## BroadcastModBlockDataEx [​](#broadcastmodblockdataex)

`World:BroadcastModBlockDataEx(x, y, z, msgSubId, mapid, content)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量
  - msgSubId: [**`number`**](../enums.md#lua_type) Mod 方块数据子类型（与 ReceiveModBlockDataEx 对应：1 颜色 / 2 UV动画 / 3 动画 / 4 空）
  - mapid: [**`number`**](../enums.md#lua_type) 地图ID
  - content: [**`table`**](../enums.md#lua_type) 要下发的数据表（函数会补写 blockposx/y/z、msgSubId、mapid）

- 参数结构说明：

  **`content`**

  `content` 为附加数据表，方法会自动补 `blockposx/blockposy/blockposz/msgSubId/mapid`。
  不同 `msgSubId` 需要不同字段（客户端 `ReceiveModBlockDataEx` 按此分发）：

  | `msgSubId` | 需要字段 | 说明 |
  | --- | --- | --- |
  | `1` | `cr` / `cg` / `cb` | 设置方块叠加颜色（0~255） |
  | `2` | `isplay` / `submehsidx` / `meshname` | UV 动画开关 |
  | `3` | `animid` / `loopmode` | 播放方块动画 |
  | `4` | — | 保留（不做处理） |

  ```lua
  World:BroadcastModBlockDataEx(0, 50, 0, 1, 0, { cr = 255, cg = 0, cb = 0 })
  ```

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) 无返回值

- 该方法的其他说明：
  向附近玩家广播 Mod 方块的扩展数据。把 `content` 补写 `blockposx/y/z`、`msgSubId`、`mapid` 后，取以 `(x,y,z)` 为中心、半径 9600 内的玩家 uin 列表，逐个经 `SandboxLuaMsg.sendToClient(uin, UGC.MODBLOCK_CONTAINER_EXTRA_DATA, content)` 下发。world 不存在时不处理。无返回值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
-- msgSubId = 1 时按颜色处理，content 里给 cr/cg/cb
World:BroadcastModBlockDataEx(0, 50, 0, 1, 0, {
    cr = 255, cg = 0, cb = 0,
})
```

**`msgSubId` 与 `ReceiveModBlockDataEx` 的对应关系**

| msgSubId | 含义 | 客户端处理 |
| --- | --- | --- |
| 1 | 覆盖颜色 | `SetOverlayColor(cr, cg, cb)` |
| 2 | 实体 UV 动画开关 | `setEntityUVAnimSwitch(isplay, submehsidx, meshname)` |
| 3 | 播放动画 | `PlayAnim(animid, loopmode)` |
| 4 | 预留（无操作） | 不处理 |

```lua
-- 把某 Mod 方块染成红色，下发给半径 9600 内的玩家
World:BroadcastModBlockDataEx(0, 0, 0, 1, World:GetCurrMapId(), { cr = 1, cg = 0, cb = 0 })
```

> 与 `ReceiveModBlockDataEx` 成对使用：本方法负责下发，接收端按 `msgSubId` 分派。`content` 会被就地补写 `blockposx/y/z`、`msgSubId`、`mapid`。


## DelCustomMarker [​](#delcustommarker)

`World:DelCustomMarker(uin, iconName, name, x, z, level)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - iconName: [**`string`**](../enums.md#lua_type) 小地图图标资源名
  - name: [**`string`**](../enums.md#lua_type) 标记名称
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量
  - level: [**`number`**](../enums.md#lua_type) 标记显示层级

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 始终返回 true

- 该方法的其他说明：
  删除一个自定义标记。经 `MainInterfaceHelp:GetMiniMapCtrl()` 调用 `delCustomMarker(iconName, name, x, z, level)`。始终返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 删除一个自定义标记
    local result = World:DelCustomMarker(Player:GetHostUin(), "icon_name", "marker1", 0, 0, 0)
    print(result)
```


## DespawnActor [​](#despawnactor)

`World:DespawnActor(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象objID

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  移除一个生物，如果是骑乘的生物则会先把骑乘关系处理掉再移除生物。(玩家不允许移除)  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = World:DespawnActor(creatureId)
```


## EditCustomMarker [​](#editcustommarker)

`World:EditCustomMarker(uin, iconName, name, x, z, level, trace, des, desColor, iconMask, desc, type)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin（当前源码未使用）
  - iconName: [**`string`**](../enums.md#lua_type) 小地图图标资源名
  - name: [**`string`**](../enums.md#lua_type) 标记名称
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量
  - level: [**`number`**](../enums.md#lua_type) 数值参数
  - trace: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)
  - des: [**`string`**](../enums.md#lua_type) 字符串内容
  - desColor: [**`number/string`**](../enums.md#lua_type) 颜色(十六进制,如0XFFFFFF)(默认-1)
  - iconMask: [**`number`**](../enums.md#lua_type) 数值
  - desc: [**`string`**](../enums.md#lua_type) 字符串内容
  - type: [**`number`**](../enums.md#lua_type) 类型/枚举

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 始终返回 true

- 该方法的其他说明：
  编辑一个自定义标记。同时更新主界面小地图控件（`GetMiniMapCtrl`）与像素图控件（`MiniUIManager:GetCtrl("pixelmap")`）的 `editCustomMarker`，参数与 `AddCustomMarker` 相同。始终返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 编辑一个自定义标记
    local result = World:EditCustomMarker(0, "icon_name", "marker1", 0, 0, 1, "trace1", "描述", [=[0xffffff]=], "", "描述", 1)
    print(result)
```


## EmitByPosition [​](#emitbyposition)

`World:EmitByPosition(posbegin, emitid, shooter)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - posbegin: [**`table`**](../enums.md#lua_type) 发射起点坐标（格，{x,y,z}）
  - emitid: [**`number/string`**](../enums.md#lua_type) 发射器ID，或发射器资源ID字符串
  - shooter: [**`number`**](../enums.md#lua_type) 发射者对象ID（可为 0）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否成功播放（EmitterSysMgr 不存在或参数非法时返回 false）

- 该方法的其他说明：
  在指定起点坐标播放发射器特效。把 `posbegin`（格坐标）换算为世界坐标（×BLOCK_SIZE），`emitid` 支持发射器ID或资源ID字符串（经 `Mod:GetCfgIdByAssetId` 转换），`shooter` 为发射者对象ID（缺省 0）。转调 `EmitterSysMgr:EmitByPosition`，成功返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 在指定起点坐标播放发射器特效
    local result = World:EmitByPosition({ x = 0, y = 0, z = 0 }, 0, 0)
    print(result)
```

**参数含义**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `posbegin` | table | 发射起点坐标（格，`{x,y,z}`），内部 ×BLOCK_SIZE 换算为世界坐标 |
| `emitid` | number/string | 发射器ID，或发射器资源ID字符串（自动转 `Mod:GetCfgIdByAssetId`） |
| `shooter` | number | 发射者对象ID，可为 0 |

```lua
-- 在 (0, 1, 0) 播放发射器 ID 1001 的特效
World:EmitByPosition({ x = 0, y = 1, z = 0 }, 1001, 0)
```


## EmitByPositionTarget [​](#emitbypositiontarget)

`World:EmitByPositionTarget(posbegin, emitid, objid, shooter)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - posbegin: [**`table`**](../enums.md#lua_type) 发射起点坐标（格，{x,y,z}）
  - emitid: [**`number/string`**](../enums.md#lua_type) 发射器ID，或发射器资源ID字符串
  - objid: [**`number`**](../enums.md#lua_type) 目标对象ID
  - shooter: [**`number`**](../enums.md#lua_type) 发射者对象ID（可为 0）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否成功播放（EmitterSysMgr 不存在或参数非法时返回 false）

- 该方法的其他说明：
  从起点坐标朝指定目标对象播放发射器特效。`posbegin` 换算为世界坐标，`emitid` 为发射器ID，`objid` 为目标对象ID（数值），`shooter` 为发射者对象ID（缺省 0）。转调 `EmitterSysMgr:EmitByPositionTarget`，成功返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 从起点坐标朝指定目标对象播放发射器特效
    local result = World:EmitByPositionTarget({ x = 0, y = 0, z = 0 }, 0, 0, 0)
    print(result)
```


## EmitByPositionTargetPos [​](#emitbypositiontargetpos)

`World:EmitByPositionTargetPos(posbegin, emitid, targetPos, shooter)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - posbegin: [**`table`**](../enums.md#lua_type) 发射起点坐标（格，{x,y,z}）
  - emitid: [**`number/string`**](../enums.md#lua_type) 发射器ID，或发射器资源ID字符串
  - targetPos: [**`table`**](../enums.md#lua_type) 目标坐标（格，{x,y,z}）
  - shooter: [**`number`**](../enums.md#lua_type) 发射者对象ID（可为 0）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否成功播放（EmitterSysMgr 不存在或参数非法时返回 false）

- 该方法的其他说明：
  从起点坐标朝目标坐标播放发射器特效。`posbegin` 与 `targetPos` 均按格坐标换算为世界坐标，`emitid` 为发射器ID，`shooter` 为发射者对象ID（缺省 0）。转调 `EmitterSysMgr:EmitByPositionTargetPos`，成功返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 从起点坐标朝目标坐标播放发射器特效
    local result = World:EmitByPositionTargetPos({ x = 0, y = 0, z = 0 }, 0, { x = 0, y = 0, z = 0 }, 0)
    print(result)
```

按格坐标给出起点与目标点，方法内部各自 ×BLOCK_SIZE 换算为世界坐标后调用 `EmitterSysMgr:EmitByPositionTargetPos`。

```lua
World:EmitByPositionTargetPos({ x = 0, y = 1, z = 0 }, 1001, { x = 5, y = 1, z = 5 }, 0)
```


## getChunkRandomSpawnPos [​](#getchunkrandomspawnpos)

`World:getChunkRandomSpawnPos(x, y, z)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 依次返回随机点的 x、y、z（多返回值）；失败返回 nil

- 该方法的其他说明：
  在某区块内随机取一个出生坐标。以 `(x,y,z)` 定位区块后经 `CurWorld:getChunkRandomSpawnPos` 随机取点，成功时依次返回 x1、y1、z1 三个坐标分量；失败返回 nil。注意方法名为小写开头。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 在某区块内随机取一个出生坐标
    local result = World:getChunkRandomSpawnPos(0, 0, 0)
    print(result)
```


## NotifyGameInfo2All [​](#notifygameinfo2all)

`World:NotifyGameInfo2All(info, objids)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - info: [**`string`**](../enums.md#lua_type) 提示文本
  - objids: [**`table`**](../enums.md#lua_type) 目标玩家 uin 列表（缺省为全部玩家）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否成功下发（info 非字符串或无目标玩家返回 false）

- 该方法的其他说明：
  向玩家发送游戏信息提示。`info` 须为字符串；`objids` 为玩家 uin 列表，缺省取 `GetAllPlayers()`。逐个经 `WorldMgr:GetPlayerByUin` 调用 `player:notifyGameInfo2Self(1,0,0,info)`。成功返回 true，否则 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 向玩家发送游戏信息提示
    local result = World:NotifyGameInfo2All("hello", nil)
    print(result)
```

```lua
-- 向全部玩家弹出提示
World:NotifyGameInfo2All("欢迎来到本局游戏")
```

> `objids` 为玩家 uin 列表，缺省取 `GetAllPlayers()`；`info` 非字符串或无目标玩家时返回 false。


## PixelMapAddMarker [​](#pixelmapaddmarker)

`World:PixelMapAddMarker(uin, id, params, worldid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家ID
  - id: [**`string`**](../enums.md#lua_type) 标记ID
  - params: [**`table`**](../enums.md#lua_type) 标记参数

- 参数结构说明：

  **`params`**

  `params` 为标记数据表，整体透传给 `PixelMapInterface:AddDevMark`：

  ```lua
  World:PixelMapAddMarker(Player:GetHostUin(), "marker1", { }, 0)
  ```

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否添加成功

- 该方法的其他说明：
  在地图上添加一个开发者标记点（查看下案例，了解params结构）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 参数说明

local x, y, z = Actor:GetPosition(Player:GetHostUin())

local params = {

    posX  = x,--（必填）

    posZ = z,--（必填）

    -- name ="测试名",   --名字

    iconName = "0_10074",  --图片路径（必填）

    -- zoomMin = 0,  --最小scale倍率

    -- zoomMax = 100,  --最大scale倍率

    -- isTrace = false,  --是否追踪 

    -- isRadarTrace = false,  --雷达上是否追踪

    -- appearInBlockFog = true,  --

    -- isCanUI = false,  --是否能点击

    -- desc = "",   --描述

    -- level = 4,  --UI层级

}

local result = World:PixelMapAddMarker(Player:GetHostUin(), "markId_123", params)
```


## PixelMapAddTexture [​](#pixelmapaddtexture)

`World:PixelMapAddTexture(uin, id, params, worldid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家ID
  - id: [**`string`**](../enums.md#lua_type) 纹理ID
  - params: [**`table`**](../enums.md#lua_type) 纹理参数

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否添加成功

- 该方法的其他说明：
  在地图纹理节点上叠加一张纹理（可用于背景/遮罩/自定义装饰）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
--开发者添加纹理到地图纹理节点，可以修饰原本的地图纹理(比如加背景，遮罩，自定义地图纹理)

local x, y, z = Actor:GetPosition(Player:GetHostUin())

local params = {

    filePath = "0_10103", --图片id

    width = 100,     --宽度

    height = 100,    --高度

    posX = x,      --在地图上的方块位置

    posZ = z,      --在地图上的方块位置

    level = 11,     --层级  官方地图纹理层级为10

    pivotX = 0,      --x轴锚点

    pivotY = 0,      --z轴锚点

    alpha = 1,     --透明度

    scale = 1,     --缩放

    rotation = 0,  --旋转

    colorR = 255, --颜色

    colorG = 255, --颜色

    colorB = 255, --颜色

}

local result = World:PixelMapAddTexture(Player:GetHostUin(), "textureId_1", params)
```


## PixelMapDelMarker [​](#pixelmapdelmarker)

`World:PixelMapDelMarker(uin, id, worldid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家ID
  - id: [**`string`**](../enums.md#lua_type) 标记ID

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否删除成功

- 该方法的其他说明：
  删除地图上的开发者标记点  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = World:PixelMapDelMarker(Player:GetHostUin(), "markId_123")
```


## PixelMapDelTexture [​](#pixelmapdeltexture)

`World:PixelMapDelTexture(uin, id, worldid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家ID
  - id: [**`string`**](../enums.md#lua_type) 纹理ID

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否删除成功

- 该方法的其他说明：
  删除地图上的开发者纹理标签  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = World:PixelMapDelTexture(Player:GetHostUin(), "textureId_1")
```


## PixelMapRefreshMarker [​](#pixelmaprefreshmarker)

`World:PixelMapRefreshMarker(uin, id, params, worldid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家ID
  - id: [**`string`**](../enums.md#lua_type) 标记ID
  - params: [**`table`**](../enums.md#lua_type) 标记参数(提供改变的参数即可)

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否刷新成功

- 该方法的其他说明：
  刷新地图上的开发者标记点（params 只需提供要变更的字段）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x, y, z = Actor:GetPosition(Player:GetHostUin())

local params = {

    posX  = x,

    posZ = z,

    -- name = defaultCustomMarkerConfig[1].name,   名字

    iconName = "0_10103", --图片ID

    -- zoomMin = 0, 最小scale倍率

    -- zoomMax = 100, 最大scale倍率

    -- isTrace = false, 是否追踪 

    -- isRadarTrace = false, 雷达上是否追踪

    -- appearInBlockFog = true, 

    -- isCanUI = false, 是否能点击

    -- desc = "",  描述

    -- level = 4,  UI层级

}

local result = World:PixelMapRefreshMarker(Player:GetHostUin(), "markId_123", params)
```


## PixelMapRefreshTexture [​](#pixelmaprefreshtexture)

`World:PixelMapRefreshTexture(uin, id, params, worldid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家ID
  - id: [**`string`**](../enums.md#lua_type) 纹理ID
  - params: [**`table`**](../enums.md#lua_type) 纹理参数(提供改变的参数即可)

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否刷新成功

- 该方法的其他说明：
  刷新地图上的开发者纹理标签（params 只需提供要变更的字段）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x, y, z = Actor:GetPosition(Player:GetHostUin())

local params = {

    filePath = "0_10104", --图片id

    width = 100,     --宽度

    height = 100,    --高度

    posX = x,      --在地图上的方块位置

    posZ = z,      --在地图上的方块位置

    level = 11,     --层级  官方地图纹理层级为10

    pivotX = 0,      --x轴锚点

    pivotY = 0,      --z轴锚点

    alpha = 1,     --透明度

    scale = 1,     --缩放

    rotation = 0,  --旋转

    colorR = 255, --颜色

    colorG = 255, --颜色

    colorB = 255, --颜色

}

local result = World:PixelMapRefreshTexture(Player:GetHostUin(), "textureId_1", params)
```


## RandomParticleEffectID [​](#randomparticleeffectid)

`World:RandomParticleEffectID()`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - ret: [**`number / nil`**](../enums.md#lua_type) 特效ID（取不到返回nil）

- 该方法的其他说明：
  从粒子特效表中随机返回一个可触发的特效ID  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local id = World:RandomParticleEffectID()
```


## RandomSoundID [​](#randomsoundid)

`World:RandomSoundID()`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - ret: [**`number / nil`**](../enums.md#lua_type) 音效ID（取不到返回nil）

- 该方法的其他说明：
  从音效表中随机返回一个音效ID  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local id = World:RandomSoundID()
```


## RandomWeatherID [​](#randomweatherid)

`World:RandomWeatherID()`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - ret: [**`number / nil`**](../enums.md#lua_type) 天气ID（取不到返回nil）；取值见[枚举参考 · `GroupWeatherType`](../enums.md#cmpenv-groupweathertype)（共 12 项，如 `GroupWeatherType.ShineAndRain`）

- 该方法的其他说明：
  从可用天气列表中随机一个天气ID  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local id = World:RandomWeatherID()
```


## ReceiveModBlockDataEx [​](#receivemodblockdataex)

`World:ReceiveModBlockDataEx(content)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - content: [**`table`**](../enums.md#lua_type) Mod 方块数据（含 mapid、blockposx/y/z、msgSubId 及子类型字段）

- 参数结构说明：

  **`content`**

  `content` 为收到的附加数据表，字段由广播端的 `msgSubId` 决定：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `mapid` | number | 世界 ID |
  | `blockposx` / `blockposy` / `blockposz` | number | 方块坐标 |
  | `msgSubId` | number | 消息子类型（`1` 颜色 / `2` UV 动画 / `3` 播放动画） |
  | `cr` / `cg` / `cb` | number | `msgSubId = 1` 时的叠加颜色 |
  | `isplay` / `submehsidx` / `meshname` | boolean/number/string | `msgSubId = 2` 时的 UV 动画参数 |
  | `animid` / `loopmode` | number | `msgSubId = 3` 时的动画参数 |

  ```lua
  World:ReceiveModBlockDataEx({
      mapid = 0, blockposx = 0, blockposy = 50, blockposz = 0,
      msgSubId = 1, cr = 255, cg = 0, cb = 0,
  })
  ```

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) 无返回值

- 该方法的其他说明：
  接收并应用 Mod 方块扩展数据。按 `content.mapid` 取世界与该点 Mod 方块材质，依据 `content.msgSubId` 分派：1=覆盖颜色 `SetOverlayColor`、2=实体 UV 动画开关 `setEntityUVAnimSwitch`、3=播放动画 `PlayAnim`、4=不处理。无返回值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 接收并应用 Mod 方块扩展数据
    World:ReceiveModBlockDataEx({})
```

**`msgSubId` 与处理动作的对应关系**

| msgSubId | 处理 |
| --- | --- |
| 1 | `SetOverlayColor(world, pos, cr, cg, cb)` 覆盖颜色 |
| 2 | `setEntityUVAnimSwitch(world, pos, isplay, submehsidx, meshname)` |
| 3 | `PlayAnim(world, pos, animid, loopmode)` |
| 4 | 预留（`-- Nothing`，不处理） |

```lua
-- 通常由引擎在收到 World:BroadcastModBlockDataEx 的下发后回调，脚本侧一般无需手动调用
World:ReceiveModBlockDataEx(content)
```

> 依据 `content.mapid` 与 `content.blockposx/y/z` 定位 Mod 方块材质；材质不存在则整段跳过。无返回值。


## SnapShortAndOpenShareFrame [​](#snapshortandopenshareframe)

`World:SnapShortAndOpenShareFrame(uin, needShare)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - needShare: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) 无返回值（在 threadpool 中异步执行）

- 该方法的其他说明：
  截屏并打开分享界面。在 `threadpool` 异步调用 `GongNengFrameCameraModeTakePicBtn_OnClick(needShare or false)`。无返回值（异步）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 截屏并打开分享界面
    World:SnapShortAndOpenShareFrame(Player:GetHostUin(), false)
```


## Snapshot [​](#snapshot)

`World:Snapshot(w, h)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - w: [**`number`**](../enums.md#lua_type) 长度/尺寸分量
  - h: [**`number`**](../enums.md#lua_type) 长度/尺寸分量

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否已发起截图请求（当前世界无效返回 false）

- 该方法的其他说明：
  请求保存一张当前世界的截图快照。要求当前世界 `GetWorldid() > 0`，否则返回 false；经 `SnapshotForGame:requestSaveSnapshot(w, h)` 发起截图请求（w/h 为宽高），返回是否已发起。之后用 `GetSnapshot(dt)` 取结果。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 请求保存一张当前世界的截图快照
    local result = World:Snapshot(2, 2)
    print(result)
```

**截图流程**：先调用本方法发起请求，待截图完成后用 `GetSnapshot(dt)` 取回并保存。

```lua
if World:Snapshot(1920, 1080) then
    -- 稍后（截图完成后）
    World:GetSnapshot(1)
end
```

> 当前世界 `GetWorldid() <= 0` 时直接返回 false。返回值为「是否已发起」，并不代表截图已生成。
