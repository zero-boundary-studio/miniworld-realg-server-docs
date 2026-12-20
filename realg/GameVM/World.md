# GameVM.World — 世界

> realG 访问路径：`GameVM.World`；源码：`luascript/ugc/logic/api/world.lua`。

世界时间/天气/重力/音效/粒子/实体生成/区块加载/天空盒。

- 官方 UGC 模块：`ServiceEnv.World` → [`ugc/modules/World.md`](../../ugc/modules/World.md)

## 调用方式

```lua
local World = GameVM.World
-- 之后用 World:方法名(参数) 调用
```

- 方法名以 lowCamelCase 为主（个别历史方法为 PascalCase），与 UGC 上层的 PascalCase 命名不同。
- `GameVM` 在触发/逻辑 VM 初始化后可用；若为 `nil`，说明当前运行环境尚未初始化触发器 VM。
- 也可用 `require("luascript.ugc.logic.api.<file>").new()` 创建独立实例，但一般直接使用 `GameVM.<Module>` 单例。

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`calcDistance`](#calcdistance) | `pos1, pos2` | 计算两点之间的距离 |
| [`despawnActor`](#despawnactor) | `objid` | 移除actor |
| [`despawnCreature`](#despawncreature) | `objid` | 移除actor |
| [`despawnItemByBox`](#despawnitembybox) | `x1, y1, z1, x2, y2, z2` | 移除道具(通过区域) |
| [`despawnItemByObjid`](#despawnitembyobjid) | `objid` | 移除actor |
| [`destroy`](#destroy) | `—` | 销毁指定ID的游戏对象（玩家、方块、世界、UI对象不可删除） （来源：官方 Wiki） |
| [`FindEcosystem`](#findecosystem) | `x, y, z, biomeid` | 从起点附近搜索指定地形类型，找到则返回目标坐标，找不到返回 nil （来源：官方 Wiki） |
| [`getActorsByBox`](#getactorsbybox) | `objtype, x1, y1, z1, x2, y2, z2` | 获取ActorsByBox |
| [`getAllPlayers`](#getallplayers) | `alive` | 获取全部玩家,可限制存活情况 |
| [`getBuildingblockSetTxt`](#getbuildingblocksettxt) | `blockid, defaultStr` | 随机出来的天气ID |
| [`getCameraEditState`](#getcameraeditstate) | `—` | 获取视角编辑状态 |
| [`getCustomCameraConfig`](#getcustomcameraconfig) | `—` | 获取自定义相机配置 |
| [`getDateFromTime`](#getdatefromtime) | `time, enum` | 把时间戳拆出指定字段（年/月/日/时/分/秒等） （来源：官方 Wiki） |
| [`getDateStringFromTime`](#getdatestringfromtime) | `time` | 将时间戳转换为日期时间字符串。`time` 须为数值（否则返回 0，小于 0 时按 0 处理），经 `os.date` 按 `%Y-%m-%d %H:%M:… |
| [`GetDirRayDetection`](#getdirraydetection) | `bpos, dir, len, itype` | 从起点沿方向做射线检测，返回命中的对象/方块及命中位置 （来源：官方 Wiki） |
| [`GetGroupWeather`](#getgroupweather) | `groupid` | 获取指定天气组当前的天气值 （来源：官方 Wiki） |
| [`getHours`](#gethours) | `—` | 获取游戏当前时间(h) |
| [`getLightByPos`](#getlightbypos) | `x, y, z` | 获取某个方块位置的光照强度 |
| [`getLocalDate`](#getlocaldate) | `enum` | 获取本地设备时间的指定字段 （来源：官方 Wiki） |
| [`getLocalDateString`](#getlocaldatestring) | `—` | 获取完整本地设备时间字符串 （来源：官方 Wiki） |
| [`getPlayerTotal`](#getplayertotal) | `alive` | 获取全部玩家,可限制存活情况 |
| [`getRangeXZ`](#getrangexz) | `—` | 获取区块(chunk)范围 |
| [`getRayBlock`](#getrayblock) | `srcx, srcy, srcz, face, distance` | 射线打到的方块类型(遇到方块结束) |
| [`getRayLength`](#getraylength) | `srcx, srcy, srcz, dstx, dsty, dstz, distance` | 计算指定方向射线长度(遇到方块结束) |
| [`getServerDate`](#getserverdate) | `enum` | 获取服务器时间的指定字段（云服模式下会回退到本地时间） （来源：官方 Wiki） |
| [`getServerDateString`](#getserverdatestring) | `—` | 获取服务器日期时间字符串。经 `getServerTime()`（云服模式下回退 `os.time`）取时间，按 `%Y-%m-%d %H:%M:%S` 格… |
| [`GetSkyBoxtime`](#getskyboxtime) | `time` | 获取天空盒时间档位。把 `time` 对 4/6/8/12/16/18/20/24 分档，返回不超过 time 的最大档位（24 归 0）；time 为负时… |
| [`getTimeFromDateString`](#gettimefromdatestring) | `date_str` | 从日期字符串解析时间戳。从 `date_str` 中提取数字，前三位按 年/月/日、其后可选 时/分/秒 组成 `os.time`（缺省补 0）；数字不足 … |
| [`isCreateRunMode`](#iscreaterunmode) | `—` | 由创造模式转的生存 |
| [`isCreativeMode`](#iscreativemode) | `—` | 是否是创造模式 |
| [`isCustomGame`](#iscustomgame) | `—` | 是否是自定义游戏 |
| [`isDaytime`](#isdaytime) | `—` | 是否是白天 |
| [`isExtremityMode`](#isextremitymode) | `—` | 极限模式 |
| [`isFreeMode`](#isfreemode) | `—` | 冒险模式之自由模式 |
| [`isGameMakerMode`](#isgamemakermode) | `—` | 自制玩法的编辑模式 |
| [`isGameMakerRunMode`](#isgamemakerrunmode) | `—` | 自制玩法的运行模式 |
| [`isGodMode`](#isgodmode) | `—` | 多人创造模式 或者 自制玩法的编辑模式 |
| [`isSurviveMode`](#issurvivemode) | `—` | 单人模式 或者 冒险模式之自由模式 |
| [`playParticalEffect`](#playparticaleffect) | `x, y, z, particleId, scale, ptime, bUsePlayerViewRange` | 在指定位置播放特效 |
| [`playSoundEffectOnPos`](#playsoundeffectonpos) | `pos, soundId, volume, pitch, isLoop` | 在指定位置上播放指定音效 |
| [`randomOnePlayer`](#randomoneplayer) | `alive` | 随机出一个玩家 |
| [`randomParticleEffectID`](#randomparticleeffectid) | `—` | 随机特效类型, 随机返回一个特效id |
| [`randomSoundID`](#randomsoundid) | `—` | 随机出来的音乐ID |
| [`randomWeatherID`](#randomweatherid) | `—` | 随机出来的天气ID |
| [`setBlockLightEx`](#setblocklightex) | `x, y, z, lv` | 设置某个方块位置的光照强度 |
| [`setCameraEditState`](#setcameraeditstate) | `state` | 设置视角编辑状态 |
| [`setEffectScaleOnPosition`](#seteffectscaleonposition) | `x, y, z, particleId, scale` | 设置指定位置上的特效大小 |
| [`SetGroupWeather`](#setgroupweather) | `groupid, weatherid` | 设置某个天气组的天气状态 （来源：官方 Wiki） |
| [`setHours`](#sethours) | `hour` | 设置游戏当前时间(h) |
| [`SetSkyBoxAttr`](#setskyboxattr) | `time, itype, value` | 设置天空盒在指定时间点的属性参数 （来源：官方 Wiki） |
| [`SetSkyBoxAttrWithNoTime`](#setskyboxattrwithnotime) | `itype, value` | 设置天空盒属性参数（不带时间维度，直接作用于当前配置） （来源：官方 Wiki） |
| [`SetSkyBoxColor`](#setskyboxcolor) | `time, itype, color` | 设置天空盒在指定时间点的颜色参数 （来源：官方 Wiki） |
| [`SetSkyBoxColorAnim`](#setskyboxcoloranim) | `playerid, itype, color, animId, animTime` | 给指定玩家设置天空盒颜色参数（带动画过渡） （来源：官方 Wiki） |
| [`SetSkyBoxFilter`](#setskyboxfilter) | `playerid, itype, value` | 给指定玩家设置天空盒滤镜参数（数值或颜色） （来源：官方 Wiki） |
| [`SetSkyBoxFilterAnim`](#setskyboxfilteranim) | `playerid, itype, value, animId, animTime` | 给指定玩家设置天空盒滤镜参数（带动画过渡） （来源：官方 Wiki） |
| [`SetSkyBoxFilterSwitch`](#setskyboxfilterswitch) | `playerid, itype, value` | 设置天空盒滤镜开关（景深）。`value` 支持布尔或 0/1；`itype` 须等于 `SkyboxFilterSwitch.Dofenable`。经 `… |
| [`SetSkyBoxMaps`](#setskyboxmaps) | `itype, url` | 设置天空盒贴图 （来源：官方 Wiki） |
| [`SetSkyBoxMapsAnim`](#setskyboxmapsanim) | `playerid, itype, url, animId, animTime` | 给指定玩家设置天空盒贴图（带动画过渡） （来源：官方 Wiki） |
| [`SetSkyBoxParticleParam`](#setskyboxparticleparam) | `itype, value` | 设置SkyBox粒子Param |
| [`SetSkyBoxSwitch`](#setskyboxswitch) | `time, itype, value` | 设置天空盒属性开关 （来源：官方 Wiki） |
| [`SetSkyBoxTemplate`](#setskyboxtemplate) | `value` | 设置天空盒模板（官方模板填数值，自定义模板填ID） （来源：官方 Wiki） |
| [`SetTimeVanishingSpeed`](#settimevanishingspeed) | `speed` | 设置天空盒时间流逝速度 （来源：官方 Wiki） |
| [`spawnCreature`](#spawncreature) | `x, y, z, actorid, num, trigger` | 在指定位置生成怪物 |
| [`spawnItem`](#spawnitem) | `x, y, z, itemid, num` | 在指定位置生成道具 |
| [`spawnProjectile`](#spawnprojectile) | `shooter, itemid, x, y, z, dstx, dsty, dstz, speed` | 生成投掷物 |
| [`spawnProjectileByDir`](#spawnprojectilebydir) | `shooter, itemid, x, y, z, dirx, diry, dirz, speed` | 生成投掷物 |
| [`stopEffectOnPosition`](#stopeffectonposition) | `x, y, z, particleId` | 停止指定位置上的特效 |
| [`stopSoundEffectOnPos`](#stopsoundeffectonpos) | `pos, soundId` | 停止指定位置上的指定音效 |

## 方法详情

### `calcDistance`

`GameVM.World:calcDistance(pos1, pos2)`

- **参数**：
  - `pos1`: `table` — 参数（按实际语义填写）
  - `pos2`: `table` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK, distance:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：计算两点之间的距离。*（来源：GameVMConfig 底层 SS 接口定义（`world.calcDistance`））*
- **实现**：源码中调用 `self.Mini.world.calcDistance`。
- **对应 UGC 接口**：`ServiceEnv.World:CalcDistance` —— 见 [`World`](../../ugc/modules/World.md#calcdistance)。

- **示例**：

```lua
local ret, distance = GameVM.World:calcDistance(0, 0)
print(ret, distance)
```

### `despawnActor`

`GameVM.World:despawnActor(objid)`

- **参数**：
  - `objid`: `number` — 对象objID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：移除actor。*（来源：GameVMConfig 底层 SS 接口定义（`world.despawnActor`））*
- **实现**：源码中调用 `self.Mini.world.despawnActor`。
- **对应 UGC 接口**：`ServiceEnv.World:DespawnActor` —— 见 [`World`](../../ugc/modules/World.md#despawnactor)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.World:despawnActor(hostUin)
```

### `despawnCreature`

`GameVM.World:despawnCreature(objid)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：移除actor。*（来源：GameVMConfig 底层 SS 接口定义（`world.despawnActor`））*
- **实现**：源码中调用 `self.Mini.world.despawnActor`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.World:despawnCreature(hostUin)
```

### `despawnItemByBox`

`GameVM.World:despawnItemByBox(x1, y1, z1, x2, y2, z2)`

- **参数**：
  - `x1`: `number` — 参数（按实际语义填写）
  - `y1`: `number` — 参数（按实际语义填写）
  - `z1`: `number` — 参数（按实际语义填写）
  - `x2`: `number` — 参数（按实际语义填写）
  - `y2`: `number` — 参数（按实际语义填写）
  - `z2`: `number` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：移除道具(通过区域)。*（来源：GameVMConfig 底层 SS 接口定义（`world.despawnItemByBox`））*
- **实现**：源码中调用 `self.Mini.world.despawnItemByBox`。

- **示例**：

```lua
GameVM.World:despawnItemByBox(0, 0, 0, 0, 0, 0)
```

### `despawnItemByObjid`

`GameVM.World:despawnItemByObjid(objid)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：移除actor。*（来源：GameVMConfig 底层 SS 接口定义（`world.despawnActor`））*
- **实现**：源码中调用 `self.Mini.world.despawnActor`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.World:despawnItemByObjid(hostUin)
```

### `destroy`

`GameVM.World:destroy()`

- **参数**：无
- **返回值**（参考 UGC 上层接口）：
  - `bool`: `boolean` — 是否删除成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：销毁指定ID的游戏对象（玩家、方块、世界、UI对象不可删除） （来源：官方 Wiki）。*（来源：UGC 官方接口 `GameObjectService.Destroy` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.GameObject:Destroy` —— 见 [`GameObjectService`](../../ugc/modules/GameObjectService.md#destroy)。

- **示例**：

```lua
local ret, bool = GameVM.World:destroy()
print(ret, bool)
```

### `FindEcosystem`

`GameVM.World:FindEcosystem(x, y, z, biomeid)`

- **参数**：
  - `x`: `number` — X 坐标
  - `y`: `number` — Y 坐标
  - `z`: `number` — Z 坐标
  - `biomeid`: `number` — ID
- **返回值**（源码返回表达式）：`self.Mini.world.FindEcosystem(x, y, z, biomeid)`
- **说明**：从起点附近搜索指定地形类型，找到则返回目标坐标，找不到返回 nil （来源：官方 Wiki）。*（来源：UGC 官方接口 `World.FindEcosystem` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.world.FindEcosystem`。
- **对应 UGC 接口**：`ServiceEnv.World:FindEcosystem` —— 见 [`World`](../../ugc/modules/World.md#findecosystem)。

- **示例**：

```lua
GameVM.World:FindEcosystem(0, 64, 0, 0)
```

### `getActorsByBox`

`GameVM.World:getActorsByBox(objtype, x1, y1, z1, x2, y2, z2)`

- **参数**：
  - `objtype`: `any` — 参数（按实际语义填写）
  - `x1`: `any` — 参数（按实际语义填写）
  - `y1`: `any` — 参数（按实际语义填写）
  - `z1`: `any` — 参数（按实际语义填写）
  - `x2`: `any` — 参数（按实际语义填写）
  - `y2`: `any` — 参数（按实际语义填写）
  - `z2`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`ErrorCode.FAILED`；`total, allarr`；`ErrorCode.OK, total, allarr`
- **说明**：获取ActorsByBox。*（来源：由方法名与源码调用推断）*
- **实现**：源码中调用 `GameVM.Actor:ObjTypeTosGameActorType`。

- **示例**：

```lua
GameVM.World:getActorsByBox(0, 0, 0, 0, 0, 0, 0)
```

### `getAllPlayers`

`GameVM.World:getAllPlayers(alive)`

- **参数**：
  - `alive`: `number / nil` — 玩家状态（0阵亡 1存活 -1全部）
- **返回值**：`ErrorCode.OK, num:number:数量, array:table:玩家ID数组`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取全部玩家,可限制存活情况。*（来源：GameVMConfig 底层 SS 接口定义（`world.getAllPlayers`））*
- **实现**：源码中调用 `self.Mini.world.getAllPlayers`。
- **对应 UGC 接口**：`ServiceEnv.World:GetAllPlayers` —— 见 [`World`](../../ugc/modules/World.md#getallplayers)。

- **示例**：

```lua
local ret, num, array = GameVM.World:getAllPlayers(0)
print(ret, num, array)
```

### `getBuildingblockSetTxt`

`GameVM.World:getBuildingblockSetTxt(blockid, defaultStr)`

- **参数**：
  - `blockid`: `number` — 方块 ID
  - `defaultStr`: `any` — 参数（按实际语义填写）
- **返回值**：` ErrorCode.OK,id:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：随机出来的天气ID。*（来源：GameVMConfig 底层 SS 接口定义（`world.getBuildingblockSetTxt`））*
- **实现**：源码中调用 `self.Mini.world.getBuildingblockSetTxt`。

- **示例**：

```lua
local ret, id = GameVM.World:getBuildingblockSetTxt(0, 0)
print(ret, id)
```

### `getCameraEditState`

`GameVM.World:getCameraEditState()`

- **参数**：无
- **返回值**：`ErrorCode.OK, state:number:0默认，1编辑状态，2测试状态`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取视角编辑状态。*（来源：GameVMConfig 底层 SS 接口定义（`world.getCameraEditState`））*
- **实现**：源码中调用 `self.Mini.world.getCameraEditState`。

- **示例**：

```lua
local ret, state = GameVM.World:getCameraEditState()
print(ret, state)
```

### `getCustomCameraConfig`

`GameVM.World:getCustomCameraConfig()`

- **参数**：无
- **返回值**：`ErrorCode.OK, config:CameraEditState`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取自定义相机配置。*（来源：GameVMConfig 底层 SS 接口定义（`world.getCustomCameraConfig`））*
- **实现**：源码中调用 `self.Mini.world.getCustomCameraConfig`。

- **示例**：

```lua
local ret, config = GameVM.World:getCustomCameraConfig()
print(ret, config)
```

### `getDateFromTime`

`GameVM.World:getDateFromTime(time, enum)`

- **参数**：
  - `time`: `number` — 时间戳
  - `enum`: `number` — 枚举值（EventDate） EventDate；取值见[枚举参考 · `EventDate`](../../ugc/enums.md#cmpenv-eventdate)（共 8 项，如 `EventDate.Year`）
- **返回值**（参考 UGC 上层接口）：
  - `ret`: `number` — 时间值（入参非法返回0）
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：把时间戳拆出指定字段（年/月/日/时/分/秒等） （来源：官方 Wiki）。*（来源：UGC 官方接口 `World.GetDateFromTime` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.World:GetDateFromTime` —— 见 [`World`](../../ugc/modules/World.md#getdatefromtime)。

- **示例**：

```lua
GameVM.World:getDateFromTime(0, 0)
```

### `getDateStringFromTime`

`GameVM.World:getDateStringFromTime(time)`

- **参数**：
  - `time`: `number` — 时间/时长(毫秒)
- **返回值**（参考 UGC 上层接口）：
  - `result`: `string` — 格式化后的日期时间字符串；time 非数值时返回 0
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：将时间戳转换为日期时间字符串`time` 须为数值（否则返回 0，小于 0 时按 0 处理），经 `os.date` 按 `%Y-%m-%d %H:%M:%S` 格式化输出。*（来源：UGC 官方接口 `World.GetDateStringFromTime` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.World:GetDateStringFromTime` —— 见 [`World`](../../ugc/modules/World.md#getdatestringfromtime)。

- **示例**：

```lua
local ret, result = GameVM.World:getDateStringFromTime(0)
print(ret, result)
```

### `GetDirRayDetection`

`GameVM.World:GetDirRayDetection(bpos, dir, len, itype)`

- **参数**：
  - `bpos`: `any` — 参数（按实际语义填写）
  - `dir`: `table` — 方向向量{x=0,y=0,z=0}
  - `len`: `any` — 参数（按实际语义填写）
  - `itype`: `any` — 参数（按实际语义填写）
- **返回值**（参考 UGC 上层接口）：
  - `result`: `nil/number/table` — 返回获取到的方向射线检测（类型：nil/number/table）
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：从起点沿方向做射线检测，返回命中的对象/方块及命中位置 （来源：官方 Wiki）。*（来源：UGC 官方接口 `World.GetDirRayDetection` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.world.GetDirRayDetection`。
- **对应 UGC 接口**：`ServiceEnv.World:GetDirRayDetection` —— 见 [`World`](../../ugc/modules/World.md#getdirraydetection)。

- **示例**：

```lua
local ret, result = GameVM.World:GetDirRayDetection(0, 0, 0, 0)
print(ret, result)
```

### `GetGroupWeather`

`GameVM.World:GetGroupWeather(groupid)`

- **参数**：
  - `groupid`: `number` — 天气组ID(WeatherGroup)；取值见[枚举参考 · `WeatherGroup`](../../ugc/enums.md#cmpenv-weathergroup)（共 10 项，如 `WeatherGroup.Global`）
- **返回值**（参考 UGC 上层接口）：
  - `ret`: `number / nil` — 天气值（入参非法返回nil）；取值见[枚举参考 · `GroupWeatherType`](../../ugc/enums.md#cmpenv-groupweathertype)（共 12 项，如 `GroupWeatherType.ShineAndRain`）
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：获取指定天气组当前的天气值 （来源：官方 Wiki）。*（来源：UGC 官方接口 `World.GetGroupWeather` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.world.GetGroupWeather`。
- **对应 UGC 接口**：`ServiceEnv.World:GetGroupWeather` —— 见 [`World`](../../ugc/modules/World.md#getgroupweather)。

- **示例**：

```lua
GameVM.World:GetGroupWeather(0)
```

### `getHours`

`GameVM.World:getHours()`

- **参数**：无
- **返回值**：`ErrorCode.OK, result:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取游戏当前时间(h)。*（来源：GameVMConfig 底层 SS 接口定义（`world.getHours`））*
- **实现**：源码中调用 `self.Mini.world.getHours`。
- **对应 UGC 接口**：`ServiceEnv.World:GetHours` —— 见 [`World`](../../ugc/modules/World.md#gethours)。

- **示例**：

```lua
GameVM.World:getHours()
```

### `getLightByPos`

`GameVM.World:getLightByPos(x, y, z)`

- **参数**：
  - `x`: `number` — 坐标x
  - `y`: `number` — 坐标y
  - `z`: `number` — 坐标z
- **返回值**：`ErrorCode.OK,lightlv:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取某个方块位置的光照强度。*（来源：GameVMConfig 底层 SS 接口定义（`world.getLightByPos`））*
- **实现**：源码中调用 `self.Mini.world.getLightByPos`。
- **对应 UGC 接口**：`ServiceEnv.World:GetLightByPos` —— 见 [`World`](../../ugc/modules/World.md#getlightbypos)。

- **示例**：

```lua
local ret, lightlv = GameVM.World:getLightByPos(0, 64, 0)
print(ret, lightlv)
```

### `getLocalDate`

`GameVM.World:getLocalDate(enum)`

- **参数**：
  - `enum`: `number` — 枚举值（EventDate）；取值见[枚举参考 · `EventDate`](../../ugc/enums.md#cmpenv-eventdate)（共 8 项，如 `EventDate.Year`）
- **返回值**（参考 UGC 上层接口）：
  - `ret`: `number` — 时间值
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：获取本地设备时间的指定字段 （来源：官方 Wiki）。*（来源：UGC 官方接口 `World.GetLocalDate` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.World:GetLocalDate` —— 见 [`World`](../../ugc/modules/World.md#getlocaldate)。

- **示例**：

```lua
GameVM.World:getLocalDate(0)
```

### `getLocalDateString`

`GameVM.World:getLocalDateString()`

- **参数**：无
- **返回值**（参考 UGC 上层接口）：
  - `ret`: `string` — 时间字符串
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：获取完整本地设备时间字符串 （来源：官方 Wiki）。*（来源：UGC 官方接口 `World.GetLocalDateString` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.World:GetLocalDateString` —— 见 [`World`](../../ugc/modules/World.md#getlocaldatestring)。

- **示例**：

```lua
GameVM.World:getLocalDateString()
```

### `getPlayerTotal`

`GameVM.World:getPlayerTotal(alive)`

- **参数**：
  - `alive`: `number / nil` — 玩家状态（0阵亡 1存活 -1全部）
- **返回值**：`ErrorCode.OK, num:number:数量`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取全部玩家,可限制存活情况。*（来源：GameVMConfig 底层 SS 接口定义（`world.getPlayerTotal`））*
- **实现**：源码中调用 `self.Mini.world.getPlayerTotal`。
- **对应 UGC 接口**：`ServiceEnv.World:GetPlayerTotal` —— 见 [`World`](../../ugc/modules/World.md#getplayertotal)。

- **示例**：

```lua
local ret, num = GameVM.World:getPlayerTotal(0)
print(ret, num)
```

### `getRangeXZ`

`GameVM.World:getRangeXZ()`

- **参数**：无
- **返回值**：`ErrorCode.OK, startX|startZ|endX|endZ:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取区块(chunk)范围。*（来源：GameVMConfig 底层 SS 接口定义（`world.getRangeXZ`））*
- **实现**：源码中调用 `self.Mini.world.getRangeXZ`。

- **示例**：

```lua
local ret, startX, startZ, endX, endZ = GameVM.World:getRangeXZ()
print(ret, startX, startZ, endX, endZ)
```

### `getRayBlock`

`GameVM.World:getRayBlock(srcx, srcy, srcz, face, distance)`

- **参数**：
  - `srcx`: `number` — 参数（按实际语义填写）
  - `srcy`: `number` — 参数（按实际语义填写）
  - `srcz`: `number` — 参数（按实际语义填写）
  - `face`: `number` — 方向/面；取值见[枚举参考 · `FaceDir`](../../ugc/enums.md#cmpenv-facedir)（共 7 项，如 `FaceDir.NegX`）
  - `distance`: `number` — 最大检测距离
- **返回值**：`ErrorCode.OK, blockid:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：射线打到的方块类型(遇到方块结束)。*（来源：GameVMConfig 底层 SS 接口定义（`world.getRayBlock`））*
- **实现**：源码中调用 `self.Mini.world.getRayBlock`。
- **对应 UGC 接口**：`ServiceEnv.World:GetRayBlock` —— 见 [`World`](../../ugc/modules/World.md#getrayblock)。

- **示例**：

```lua
local ret, blockid = GameVM.World:getRayBlock(0, 0, 0, 0, 0)
print(ret, blockid)
```

### `getRayLength`

`GameVM.World:getRayLength(srcx, srcy, srcz, dstx, dsty, dstz, distance)`

- **参数**：
  - `srcx`: `number` — 参数（按实际语义填写）
  - `srcy`: `number` — 参数（按实际语义填写）
  - `srcz`: `number` — 参数（按实际语义填写）
  - `dstx`: `number` — 参数（按实际语义填写）
  - `dsty`: `number` — 参数（按实际语义填写）
  - `dstz`: `number` — 参数（按实际语义填写）
  - `distance`: `number` — 最大检测距离
- **返回值**：`ErrorCode.OK, length:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：计算指定方向射线长度(遇到方块结束)。*（来源：GameVMConfig 底层 SS 接口定义（`world.getRayLength`））*
- **实现**：源码中调用 `self.Mini.world.getRayLength`。
- **对应 UGC 接口**：`ServiceEnv.World:GetRayLength` —— 见 [`World`](../../ugc/modules/World.md#getraylength)。

- **示例**：

```lua
local ret, length = GameVM.World:getRayLength(0, 0, 0, 0, 0, 0, 0)
print(ret, length)
```

### `getServerDate`

`GameVM.World:getServerDate(enum)`

- **参数**：
  - `enum`: `number` — 枚举值（EventDate）；取值见[枚举参考 · `EventDate`](../../ugc/enums.md#cmpenv-eventdate)（共 8 项，如 `EventDate.Year`）
- **返回值**（参考 UGC 上层接口）：
  - `ret`: `number` — 时间值（取不到返回0）
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：获取服务器时间的指定字段（云服模式下会回退到本地时间） （来源：官方 Wiki）。*（来源：UGC 官方接口 `World.GetServerDate` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.World:GetServerDate` —— 见 [`World`](../../ugc/modules/World.md#getserverdate)。

- **示例**：

```lua
GameVM.World:getServerDate(0)
```

### `getServerDateString`

`GameVM.World:getServerDateString()`

- **参数**：无
- **返回值**（参考 UGC 上层接口）：
  - `result`: `string` — 格式化后的服务器日期时间字符串；取不到返回空串
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：获取服务器日期时间字符串经 `getServerTime()`（云服模式下回退 `os.time`）取时间，按 `%Y-%m-%d %H:%M:%S` 格式化；取不到返回空串。*（来源：UGC 官方接口 `World.GetServerDateString` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.World:GetServerDateString` —— 见 [`World`](../../ugc/modules/World.md#getserverdatestring)。

- **示例**：

```lua
local ret, result = GameVM.World:getServerDateString()
print(ret, result)
```

### `GetSkyBoxtime`

`GameVM.World:GetSkyBoxtime(time)`

- **参数**：
  - `time`: `number` — 时间/时长(毫秒)
- **返回值**（参考 UGC 上层接口）：
  - `result`: `number` — 对齐后的天空盒时间档位；time 非数值返回 nil
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：获取天空盒时间档位把 `time` 对 4/6/8/12/16/18/20/24 分档，返回不超过 time 的最大档位（24 归 0）；time 为负时改用 `GetHours()`；time==99 原样返回 99`time` 非数值返回 nil。*（来源：UGC 官方接口 `World.GetSkyBoxtime` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.World:GetSkyBoxtime` —— 见 [`World`](../../ugc/modules/World.md#getskyboxtime)。

- **示例**：

```lua
local ret, result = GameVM.World:GetSkyBoxtime(0)
print(ret, result)
```

### `getTimeFromDateString`

`GameVM.World:getTimeFromDateString(date_str)`

- **参数**：
  - `date_str`: `string` — 日期时间字符串，如 2026-10-18 12:00:00
- **返回值**（参考 UGC 上层接口）：
  - `result`: `number` — 解析出的时间戳；入参非法返回 0，数字不足 3 组时无返回（nil）
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：从日期字符串解析时间戳从 `date_str` 中提取数字，前三位按 年/月/日、其后可选 时/分/秒 组成 `os.time`（缺省补 0）；数字不足 3 组或入参非法返回 0（隐含 nil）。*（来源：UGC 官方接口 `World.GetTimeFromDateString` 的说明（参考））*
- **对应 UGC 接口**：`ServiceEnv.World:GetTimeFromDateString` —— 见 [`World`](../../ugc/modules/World.md#gettimefromdatestring)。

- **示例**：

```lua
local ret, result = GameVM.World:getTimeFromDateString(0)
print(ret, result)
```

### `isCreateRunMode`

`GameVM.World:isCreateRunMode()`

- **参数**：无
- **返回值**：`ErrorCode.OK, result:boolean`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
  - 判断类接口：通常只返回 `ret`，`0` 表示条件成立，非 0 表示不成立/失败；UGC 上层接口会转成 boolean。
- **说明**：由创造模式转的生存。*（来源：GameVMConfig 底层 SS 接口定义（`world.isCreateRunMode`））*
- **实现**：源码中调用 `self.Mini.world.isCreateRunMode`。

- **示例**：

```lua
local ret = GameVM.World:isCreateRunMode()
print(ret == ErrorCode.OK)
```

### `isCreativeMode`

`GameVM.World:isCreativeMode()`

- **参数**：无
- **返回值**：`ErrorCode.OK, result:boolean`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
  - 判断类接口：通常只返回 `ret`，`0` 表示条件成立，非 0 表示不成立/失败；UGC 上层接口会转成 boolean。
- **说明**：是否是创造模式。*（来源：GameVMConfig 底层 SS 接口定义（`world.isCreativeMode`））*
- **实现**：源码中调用 `self.Mini.world.isCreativeMode`。

- **示例**：

```lua
local ret = GameVM.World:isCreativeMode()
print(ret == ErrorCode.OK)
```

### `isCustomGame`

`GameVM.World:isCustomGame()`

- **参数**：无
- **返回值**：`ErrorCode.OK, result:boolean`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
  - 判断类接口：通常只返回 `ret`，`0` 表示条件成立，非 0 表示不成立/失败；UGC 上层接口会转成 boolean。
- **说明**：是否是自定义游戏。*（来源：GameVMConfig 底层 SS 接口定义（`world.isCustomGame`））*
- **实现**：源码中调用 `self.Mini.world.isCustomGame`。

- **示例**：

```lua
local ret = GameVM.World:isCustomGame()
print(ret == ErrorCode.OK)
```

### `isDaytime`

`GameVM.World:isDaytime()`

- **参数**：无
- **返回值**：`ErrorCode.OK, result:boolean`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
  - 判断类接口：通常只返回 `ret`，`0` 表示条件成立，非 0 表示不成立/失败；UGC 上层接口会转成 boolean。
- **说明**：是否是白天。*（来源：GameVMConfig 底层 SS 接口定义（`world.isDaytime`））*
- **实现**：源码中调用 `self.Mini.world.isDaytime`。
- **对应 UGC 接口**：`ServiceEnv.World:IsDaytime` —— 见 [`World`](../../ugc/modules/World.md#isdaytime)。

- **示例**：

```lua
local ret = GameVM.World:isDaytime()
print(ret == ErrorCode.OK)
```

### `isExtremityMode`

`GameVM.World:isExtremityMode()`

- **参数**：无
- **返回值**：`ErrorCode.OK, result:boolean`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
  - 判断类接口：通常只返回 `ret`，`0` 表示条件成立，非 0 表示不成立/失败；UGC 上层接口会转成 boolean。
- **说明**：极限模式。*（来源：GameVMConfig 底层 SS 接口定义（`world.isExtremityMode`））*
- **实现**：源码中调用 `self.Mini.world.isExtremityMode`。

- **示例**：

```lua
local ret = GameVM.World:isExtremityMode()
print(ret == ErrorCode.OK)
```

### `isFreeMode`

`GameVM.World:isFreeMode()`

- **参数**：无
- **返回值**：`ErrorCode.OK, result:boolean`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
  - 判断类接口：通常只返回 `ret`，`0` 表示条件成立，非 0 表示不成立/失败；UGC 上层接口会转成 boolean。
- **说明**：冒险模式之自由模式。*（来源：GameVMConfig 底层 SS 接口定义（`world.isFreeMode`））*
- **实现**：源码中调用 `self.Mini.world.isFreeMode`。

- **示例**：

```lua
local ret = GameVM.World:isFreeMode()
print(ret == ErrorCode.OK)
```

### `isGameMakerMode`

`GameVM.World:isGameMakerMode()`

- **参数**：无
- **返回值**：`ErrorCode.OK, result:boolean`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
  - 判断类接口：通常只返回 `ret`，`0` 表示条件成立，非 0 表示不成立/失败；UGC 上层接口会转成 boolean。
- **说明**：自制玩法的编辑模式。*（来源：GameVMConfig 底层 SS 接口定义（`world.isGameMakerMode`））*
- **实现**：源码中调用 `self.Mini.world.isGameMakerMode`。

- **示例**：

```lua
local ret = GameVM.World:isGameMakerMode()
print(ret == ErrorCode.OK)
```

### `isGameMakerRunMode`

`GameVM.World:isGameMakerRunMode()`

- **参数**：无
- **返回值**：`ErrorCode.OK, result:boolean`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
  - 判断类接口：通常只返回 `ret`，`0` 表示条件成立，非 0 表示不成立/失败；UGC 上层接口会转成 boolean。
- **说明**：自制玩法的运行模式。*（来源：GameVMConfig 底层 SS 接口定义（`world.isGameMakerRunMode`））*
- **实现**：源码中调用 `self.Mini.world.isGameMakerRunMode`。

- **示例**：

```lua
local ret = GameVM.World:isGameMakerRunMode()
print(ret == ErrorCode.OK)
```

### `isGodMode`

`GameVM.World:isGodMode()`

- **参数**：无
- **返回值**：`ErrorCode.OK, result:boolean`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
  - 判断类接口：通常只返回 `ret`，`0` 表示条件成立，非 0 表示不成立/失败；UGC 上层接口会转成 boolean。
- **说明**：多人创造模式 或者 自制玩法的编辑模式。*（来源：GameVMConfig 底层 SS 接口定义（`world.isGodMode`））*
- **实现**：源码中调用 `self.Mini.world.isGodMode`。

- **示例**：

```lua
local ret = GameVM.World:isGodMode()
print(ret == ErrorCode.OK)
```

### `isSurviveMode`

`GameVM.World:isSurviveMode()`

- **参数**：无
- **返回值**：`ErrorCode.OK, result:boolean`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
  - 判断类接口：通常只返回 `ret`，`0` 表示条件成立，非 0 表示不成立/失败；UGC 上层接口会转成 boolean。
- **说明**：单人模式 或者 冒险模式之自由模式。*（来源：GameVMConfig 底层 SS 接口定义（`world.isSurviveMode`））*
- **实现**：源码中调用 `self.Mini.world.isSurviveMode`。

- **示例**：

```lua
local ret = GameVM.World:isSurviveMode()
print(ret == ErrorCode.OK)
```

### `playParticalEffect`

`GameVM.World:playParticalEffect(x, y, z, particleId, scale, ptime, bUsePlayerViewRange)`

- **参数**：
  - `x`: `number` — X 坐标
  - `y`: `number` — Y 坐标
  - `z`: `number` — Z 坐标
  - `particleId`: `number` — ID
  - `scale`: `number` — 缩放
  - `ptime`: `any` — 参数（按实际语义填写）
  - `bUsePlayerViewRange`: `any` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：在指定位置播放特效。*（来源：GameVMConfig 底层 SS 接口定义（`world.playParticleEffect`））*
- **实现**：源码中调用 `self.Mini.world.playParticleEffect`。

- **示例**：

```lua
GameVM.World:playParticalEffect(0, 64, 0, 0, 0, 0, 0)
```

### `playSoundEffectOnPos`

`GameVM.World:playSoundEffectOnPos(pos, soundId, volume, pitch, isLoop)`

- **参数**：
  - `pos`: `table` — 位置
  - `soundId`: `number` — 音效ID
  - `volume`: `number` — 音量(0~100)
  - `pitch`: `number / nil` — 音调
  - `isLoop`: `boolean` — 是否循环
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：在指定位置上播放指定音效。*（来源：GameVMConfig 底层 SS 接口定义（`world.playSoundEffectOnPos`））*
- **实现**：源码中调用 `self.Mini.world.playSoundEffectOnPos`。
- **对应 UGC 接口**：`ServiceEnv.World:PlaySoundEffectOnPos` —— 见 [`World`](../../ugc/modules/World.md#playsoundeffectonpos)。

- **示例**：

```lua
GameVM.World:playSoundEffectOnPos({x = 0, y = 64, z = 0}, 0, 0, 0, true)
```

### `randomOnePlayer`

`GameVM.World:randomOnePlayer(alive)`

- **参数**：
  - `alive`: `number` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK, playerid:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：随机出一个玩家。*（来源：GameVMConfig 底层 SS 接口定义（`world.randomOnePlayer`））*
- **实现**：源码中调用 `self.Mini.world.randomOnePlayer`。

- **示例**：

```lua
local ret, playerid = GameVM.World:randomOnePlayer(0)
print(ret, playerid)
```

### `randomParticleEffectID`

`GameVM.World:randomParticleEffectID()`

- **参数**：无
- **返回值**：`ErrorCode.OK, result:number: 特效id`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：随机特效类型, 随机返回一个特效id。*（来源：GameVMConfig 底层 SS 接口定义（`world.randomParticleEffectID`））*
- **实现**：源码中调用 `self.Mini.world.randomParticleEffectID`。
- **对应 UGC 接口**：`ServiceEnv.World:RandomParticleEffectID` —— 见 [`World`](../../ugc/modules/World.md#randomparticleeffectid)。

- **示例**：

```lua
GameVM.World:randomParticleEffectID()
```

### `randomSoundID`

`GameVM.World:randomSoundID()`

- **参数**：无
- **返回值**：` ErrorCode.OK,id:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：随机出来的音乐ID。*（来源：GameVMConfig 底层 SS 接口定义（`world.randomSoundID`））*
- **实现**：源码中调用 `self.Mini.world.randomSoundID`。
- **对应 UGC 接口**：`ServiceEnv.World:RandomSoundID` —— 见 [`World`](../../ugc/modules/World.md#randomsoundid)。

- **示例**：

```lua
local ret, id = GameVM.World:randomSoundID()
print(ret, id)
```

### `randomWeatherID`

`GameVM.World:randomWeatherID()`

- **参数**：无
- **返回值**：` ErrorCode.OK,id:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：随机出来的天气ID。*（来源：GameVMConfig 底层 SS 接口定义（`world.randomWeatherID`））*
- **实现**：源码中调用 `self.Mini.world.randomWeatherID`。
- **对应 UGC 接口**：`ServiceEnv.World:RandomWeatherID` —— 见 [`World`](../../ugc/modules/World.md#randomweatherid)。

- **示例**：

```lua
local ret, id = GameVM.World:randomWeatherID()
print(ret, id)
```

### `setBlockLightEx`

`GameVM.World:setBlockLightEx(x, y, z, lv)`

- **参数**：
  - `x`: `number` — X 坐标
  - `y`: `number` — Y 坐标
  - `z`: `number` — Z 坐标
  - `lv`: `number` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置某个方块位置的光照强度。*（来源：GameVMConfig 底层 SS 接口定义（`world.setBlockLightEx`））*
- **实现**：源码中调用 `self.Mini.world.setBlockLightEx`。

- **示例**：

```lua
GameVM.World:setBlockLightEx(0, 64, 0, 0)
```

### `setCameraEditState`

`GameVM.World:setCameraEditState(state)`

- **参数**：
  - `state`: `CameraEditState` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置视角编辑状态。*（来源：GameVMConfig 底层 SS 接口定义（`world.setCameraEditState`））*
- **实现**：源码中调用 `self.Mini.world.setCameraEditState`。

- **示例**：

```lua
GameVM.World:setCameraEditState(0)
```

### `setEffectScaleOnPosition`

`GameVM.World:setEffectScaleOnPosition(x, y, z, particleId, scale)`

- **参数**：
  - `x`: `number` — X 坐标
  - `y`: `number` — Y 坐标
  - `z`: `number` — Z 坐标
  - `particleId`: `number` — ID
  - `scale`: `number` — 缩放
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置指定位置上的特效大小。*（来源：GameVMConfig 底层 SS 接口定义（`world.setParticleEffectScale`））*
- **实现**：源码中调用 `self.Mini.world.setParticleEffectScale`。

- **示例**：

```lua
GameVM.World:setEffectScaleOnPosition(0, 64, 0, 0, 0)
```

### `SetGroupWeather`

`GameVM.World:SetGroupWeather(groupid, weatherid)`

- **参数**：
  - `groupid`: `number` — 天气组ID(WeatherGroup) WeatherGroup；取值见[枚举参考 · `WeatherGroup`](../../ugc/enums.md#cmpenv-weathergroup)（共 10 项，如 `WeatherGroup.Global`）
  - `weatherid`: `number` — 天气ID(GroupWeatherType) GroupWeatherType；取值见[枚举参考 · `GroupWeatherType`](../../ugc/enums.md#cmpenv-groupweathertype)（共 12 项，如 `GroupWeatherType.ShineAndRain`）
- **返回值**（参考 UGC 上层接口）：
  - `ret`: `boolean` — 是否设置成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：设置某个天气组的天气状态 （来源：官方 Wiki）。*（来源：UGC 官方接口 `World.SetGroupWeather` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.world.SetGroupWeather`。
- **对应 UGC 接口**：`ServiceEnv.World:SetGroupWeather` —— 见 [`World`](../../ugc/modules/World.md#setgroupweather)。

- **示例**：

```lua
GameVM.World:SetGroupWeather(0, 0)
```

### `setHours`

`GameVM.World:setHours(hour)`

- **参数**：
  - `hour`: `number` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置游戏当前时间(h)。*（来源：GameVMConfig 底层 SS 接口定义（`world.setHours`））*
- **实现**：源码中调用 `self.Mini.world.setHours`。
- **对应 UGC 接口**：`ServiceEnv.World:SetHours` —— 见 [`World`](../../ugc/modules/World.md#sethours)。

- **示例**：

```lua
GameVM.World:setHours(0)
```

### `SetSkyBoxAttr`

`GameVM.World:SetSkyBoxAttr(time, itype, value)`

- **参数**：
  - `time`: `number` — 游戏时间(小时)
  - `itype`: `number` — 参数类型(SkyboxAttr) SkyboxAttr；取值见[枚举参考 · `SkyboxAttr`](../../ugc/enums.md#cmpenv-skyboxattr)（共 14 项，如 `SkyboxAttr.SunScale`）
  - `value`: `number` — 参数值(0~100)
- **返回值**（参考 UGC 上层接口）：
  - `ret`: `boolean` — 是否设置成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：设置天空盒在指定时间点的属性参数 （来源：官方 Wiki）。*（来源：UGC 官方接口 `World.SetSkyBoxAttr` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.world.SetSkyBoxAttr`。
- **对应 UGC 接口**：`ServiceEnv.World:SetSkyBoxAttr` —— 见 [`World`](../../ugc/modules/World.md#setskyboxattr)。

- **示例**：

```lua
GameVM.World:SetSkyBoxAttr(0, 0, 0)
```

### `SetSkyBoxAttrWithNoTime`

`GameVM.World:SetSkyBoxAttrWithNoTime(itype, value)`

- **参数**：
  - `itype`: `number` — 参数类型(SkyboxAttr) SkyboxAttr；取值见[枚举参考 · `SkyboxAttr`](../../ugc/enums.md#cmpenv-skyboxattr)（共 14 项，如 `SkyboxAttr.SunScale`）
  - `value`: `number` — 参数值(0~100)
- **返回值**（参考 UGC 上层接口）：
  - `ret`: `boolean` — 是否设置成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：设置天空盒属性参数（不带时间维度，直接作用于当前配置） （来源：官方 Wiki）。*（来源：UGC 官方接口 `World.SetSkyBoxAttrWithNoTime` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.world.SetSkyBoxAttrWithNoTime`。
- **对应 UGC 接口**：`ServiceEnv.World:SetSkyBoxAttrWithNoTime` —— 见 [`World`](../../ugc/modules/World.md#setskyboxattrwithnotime)。

- **示例**：

```lua
GameVM.World:SetSkyBoxAttrWithNoTime(0, 0)
```

### `SetSkyBoxColor`

`GameVM.World:SetSkyBoxColor(time, itype, color)`

- **参数**：
  - `time`: `number` — 游戏时间(小时)
  - `itype`: `number` — 颜色属性枚举(SkyboxColor) SkyboxColor；取值见[枚举参考 · `SkyboxColor`](../../ugc/enums.md#cmpenv-skyboxcolor)（共 12 项，如 `SkyboxColor.Top`）
  - `color`: `string` — 16进制颜色值(如0xffffff)
- **返回值**（参考 UGC 上层接口）：
  - `ret`: `boolean` — 是否设置成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：设置天空盒在指定时间点的颜色参数 （来源：官方 Wiki）。*（来源：UGC 官方接口 `World.SetSkyBoxColor` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.world.SetSkyBoxColor`。
- **对应 UGC 接口**：`ServiceEnv.World:SetSkyBoxColor` —— 见 [`World`](../../ugc/modules/World.md#setskyboxcolor)。

- **示例**：

```lua
GameVM.World:SetSkyBoxColor(0, 0, 0)
```

### `SetSkyBoxColorAnim`

`GameVM.World:SetSkyBoxColorAnim(playerid, itype, color, animId, animTime)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `itype`: `number` — 颜色属性枚举(SkyboxColor) SkyboxColor；取值见[枚举参考 · `SkyboxColor`](../../ugc/enums.md#cmpenv-skyboxcolor)（共 12 项，如 `SkyboxColor.Top`）
  - `color`: `string` — 16进制颜色值(如0xffffff)
  - `animId`: `number` — 动画枚举(Easing) Easing；取值见[枚举参考 · `Easing`](../../ugc/enums.md#cmpenv-easing)（共 33 项，如 `Easing.Linear`）
  - `animTime`: `number` — 动画时间
- **返回值**（参考 UGC 上层接口）：
  - `ret`: `boolean` — 是否设置成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：给指定玩家设置天空盒颜色参数（带动画过渡） （来源：官方 Wiki）。*（来源：UGC 官方接口 `World.SetSkyBoxColorAnim` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.world.SetSkyBoxColorAnim`。
- **对应 UGC 接口**：`ServiceEnv.World:SetSkyBoxColorAnim` —— 见 [`World`](../../ugc/modules/World.md#setskyboxcoloranim)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.World:SetSkyBoxColorAnim(hostUin, 0, 0, 0, 0)
```

### `SetSkyBoxFilter`

`GameVM.World:SetSkyBoxFilter(playerid, itype, value)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `itype`: `number` — 参数类型(SkyboxFilter) SkyboxFilter；取值见[枚举参考 · `SkyboxFilter`](../../ugc/enums.md#cmpenv-skyboxfilter)（共 15 项，如 `SkyboxFilter.Contrast`）
  - `value`: `number / string` — 参数值(0~100)或16进制颜色值(如0xffffff)
- **返回值**（参考 UGC 上层接口）：
  - `ret`: `boolean` — 是否设置成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：给指定玩家设置天空盒滤镜参数（数值或颜色） （来源：官方 Wiki）。*（来源：UGC 官方接口 `World.SetSkyBoxFilter` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.world.SetSkyBoxFilter`。
- **对应 UGC 接口**：`ServiceEnv.World:SetSkyBoxFilter` —— 见 [`World`](../../ugc/modules/World.md#setskyboxfilter)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.World:SetSkyBoxFilter(hostUin, 0, 0)
```

### `SetSkyBoxFilterAnim`

`GameVM.World:SetSkyBoxFilterAnim(playerid, itype, value, animId, animTime)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `itype`: `number` — 参数类型(SkyboxFilter) SkyboxFilter；取值见[枚举参考 · `SkyboxFilter`](../../ugc/enums.md#cmpenv-skyboxfilter)（共 15 项，如 `SkyboxFilter.Contrast`）
  - `value`: `number / string` — 参数值(0~100)或颜色值
  - `animId`: `number` — 动画枚举(Easing) Easing；取值见[枚举参考 · `Easing`](../../ugc/enums.md#cmpenv-easing)（共 33 项，如 `Easing.Linear`）
  - `animTime`: `number` — 动画时间
- **返回值**（参考 UGC 上层接口）：
  - `ret`: `boolean` — 是否设置成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：给指定玩家设置天空盒滤镜参数（带动画过渡） （来源：官方 Wiki）。*（来源：UGC 官方接口 `World.SetSkyBoxFilterAnim` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.world.SetSkyBoxFilterAnim`。
- **对应 UGC 接口**：`ServiceEnv.World:SetSkyBoxFilterAnim` —— 见 [`World`](../../ugc/modules/World.md#setskyboxfilteranim)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.World:SetSkyBoxFilterAnim(hostUin, 0, 0, 0, 0)
```

### `SetSkyBoxFilterSwitch`

`GameVM.World:SetSkyBoxFilterSwitch(playerid, itype, value)`

- **参数**：
  - `playerid`: `number` — 对象id(迷你号/实体id)
  - `itype`: `number` — 滤镜开关类型（须为 SkyboxFilterSwitch.Dofenable）；取值见[枚举参考 · `SkyboxFilterSwitch`](../../ugc/enums.md#cmpenv-skyboxfilterswitch)（共 1 项，如 `SkyboxFilterSwitch.Dofenable`）
  - `value`: `boolean/number` — 开关值（布尔或 0/1）
- **返回值**（参考 UGC 上层接口）：
  - `result`: `boolean` — 是否设置成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：设置天空盒滤镜开关（景深）`value` 支持布尔或 0/1；`itype` 须等于 `SkyboxFilterSwitch.Dofenable`经 `UGCEnvInterface:OnTriggerTask(playerid, {"SetSkyBoxFilterSwitch", ...})` 下发给指定玩家成功返回 true。*（来源：UGC 官方接口 `World.SetSkyBoxFilterSwitch` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.world.SetSkyBoxFilterSwitch`。
- **对应 UGC 接口**：`ServiceEnv.World:SetSkyBoxFilterSwitch` —— 见 [`World`](../../ugc/modules/World.md#setskyboxfilterswitch)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, result = GameVM.World:SetSkyBoxFilterSwitch(hostUin, 0, 0)
print(ret, result)
```

### `SetSkyBoxMaps`

`GameVM.World:SetSkyBoxMaps(itype, url)`

- **参数**：
  - `itype`: `number` — 贴图类型(SkyboxMap) SkyboxMap；取值见[枚举参考 · `SkyboxMap`](../../ugc/enums.md#cmpenv-skyboxmap)（共 3 项，如 `SkyboxMap.Sky`）
  - `url`: `string` — 图片链接
- **返回值**（参考 UGC 上层接口）：
  - `ret`: `boolean` — 是否设置成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：设置天空盒贴图 （来源：官方 Wiki）。*（来源：UGC 官方接口 `World.SetSkyBoxMaps` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.world.SetSkyBoxMaps`。
- **对应 UGC 接口**：`ServiceEnv.World:SetSkyBoxMaps` —— 见 [`World`](../../ugc/modules/World.md#setskyboxmaps)。

- **示例**：

```lua
GameVM.World:SetSkyBoxMaps(0, "test")
```

### `SetSkyBoxMapsAnim`

`GameVM.World:SetSkyBoxMapsAnim(playerid, itype, url, animId, animTime)`

- **参数**：
  - `playerid`: `number` — 玩家ID
  - `itype`: `number` — 贴图类型(SkyboxMap) SkyboxMap；取值见[枚举参考 · `SkyboxMap`](../../ugc/enums.md#cmpenv-skyboxmap)（共 3 项，如 `SkyboxMap.Sky`）
  - `url`: `string` — 图片链接
  - `animId`: `number` — 动画枚举(Easing) Easing；取值见[枚举参考 · `Easing`](../../ugc/enums.md#cmpenv-easing)（共 33 项，如 `Easing.Linear`）
  - `animTime`: `number` — 动画时间
- **返回值**（参考 UGC 上层接口）：
  - `ret`: `boolean` — 是否设置成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：给指定玩家设置天空盒贴图（带动画过渡） （来源：官方 Wiki）。*（来源：UGC 官方接口 `World.SetSkyBoxMapsAnim` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.world.SetSkyBoxMapsAnim`。
- **对应 UGC 接口**：`ServiceEnv.World:SetSkyBoxMapsAnim` —— 见 [`World`](../../ugc/modules/World.md#setskyboxmapsanim)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.World:SetSkyBoxMapsAnim(hostUin, 0, "test", 0, 0)
```

### `SetSkyBoxParticleParam`

`GameVM.World:SetSkyBoxParticleParam(itype, value)`

- **参数**：
  - `itype`: `any` — 参数（按实际语义填写）
  - `value`: `number` — 数值
- **返回值**（源码返回表达式）：`self.Mini.world.SetSkyBoxParticleParam(itype, value)`
- **说明**：设置SkyBox粒子Param。*（来源：由方法名与源码调用推断）*
- **实现**：源码中调用 `self.Mini.world.SetSkyBoxParticleParam`。

- **示例**：

```lua
GameVM.World:SetSkyBoxParticleParam(0, 0)
```

### `SetSkyBoxSwitch`

`GameVM.World:SetSkyBoxSwitch(time, itype, value)`

- **参数**：
  - `time`: `number` — 游戏时间(小时)
  - `itype`: `number` — 参数类型(SkyboxSwitch) SkyboxSwitch；取值见[枚举参考 · `SkyboxSwitch`](../../ugc/enums.md#cmpenv-skyboxswitch)（共 1 项，如 `SkyboxSwitch.Fogenable`）
  - `value`: `number` — 开关值(0/1)
- **返回值**（参考 UGC 上层接口）：
  - `ret`: `boolean` — 是否设置成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：设置天空盒属性开关 （来源：官方 Wiki）。*（来源：UGC 官方接口 `World.SetSkyBoxSwitch` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.world.SetSkyBoxSwitch`。
- **对应 UGC 接口**：`ServiceEnv.World:SetSkyBoxSwitch` —— 见 [`World`](../../ugc/modules/World.md#setskyboxswitch)。

- **示例**：

```lua
GameVM.World:SetSkyBoxSwitch(0, 0, 0)
```

### `SetSkyBoxTemplate`

`GameVM.World:SetSkyBoxTemplate(value)`

- **参数**：
  - `value`: `number / string` — 模板值
- **返回值**（参考 UGC 上层接口）：
  - `ret`: `boolean` — 是否设置成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：设置天空盒模板（官方模板填数值，自定义模板填ID） （来源：官方 Wiki）。*（来源：UGC 官方接口 `World.SetSkyBoxTemplate` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.world.SetSkyBoxTemplate`。
- **对应 UGC 接口**：`ServiceEnv.World:SetSkyBoxTemplate` —— 见 [`World`](../../ugc/modules/World.md#setskyboxtemplate)。

- **示例**：

```lua
GameVM.World:SetSkyBoxTemplate(0)
```

### `SetTimeVanishingSpeed`

`GameVM.World:SetTimeVanishingSpeed(speed)`

- **参数**：
  - `speed`: `number` — 时间流逝速度
- **返回值**（参考 UGC 上层接口）：
  - `ret`: `boolean` — 是否设置成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：设置天空盒时间流逝速度 （来源：官方 Wiki）。*（来源：UGC 官方接口 `World.SetTimeVanishingSpeed` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.world.SetTimeVanishingSpeed`。
- **对应 UGC 接口**：`ServiceEnv.World:SetTimeVanishingSpeed` —— 见 [`World`](../../ugc/modules/World.md#settimevanishingspeed)。

- **示例**：

```lua
GameVM.World:SetTimeVanishingSpeed(0)
```

### `spawnCreature`

`GameVM.World:spawnCreature(x, y, z, actorid, num, trigger)`

- **参数**：
  - `x`: `number` — 坐标x
  - `y`: `number` — 坐标y
  - `z`: `number` — 坐标z
  - `actorid`: `number` — 角色/生物 ID
  - `num`: `number / nil` — 数量
  - `trigger`: `boolean / nil` — 是否触发事件
- **返回值**：`ErrorCode.OK, objids:table:objid数组`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：在指定位置生成怪物。*（来源：GameVMConfig 底层 SS 接口定义（`world.spawnMob`））*
- **实现**：源码中调用 `self.Mini.world.spawnMob`。
- **对应 UGC 接口**：`ServiceEnv.World:SpawnCreature` —— 见 [`World`](../../ugc/modules/World.md#spawncreature)。

- **示例**：

```lua
local ret, objids = GameVM.World:spawnCreature(0, 64, 0, 0, 0, 0)
print(ret, objids)
```

### `spawnItem`

`GameVM.World:spawnItem(x, y, z, itemid, num)`

- **参数**：
  - `x`: `number` — 坐标分量
  - `y`: `number` — 坐标分量
  - `z`: `number` — 坐标分量
  - `itemid`: `number/string` — 道具ID，或资源ID字符串
  - `num`: `number` — 生成数量（缺省 1）
- **返回值**：`ErrorCode.OK, objid:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：在指定位置生成道具。*（来源：GameVMConfig 底层 SS 接口定义（`world.spawnItem`））*
- **实现**：源码中调用 `self.Mini.world.spawnItem`。
- **对应 UGC 接口**：`ServiceEnv.World:SpawnItem` —— 见 [`World`](../../ugc/modules/World.md#spawnitem)。

- **示例**：

```lua
local ret, objid = GameVM.World:spawnItem(0, 64, 0, 0, 0)
print(ret, objid)
```

### `spawnProjectile`

`GameVM.World:spawnProjectile(shooter, itemid, x, y, z, dstx, dsty, dstz, speed)`

- **参数**：
  - `shooter`: `number` — 参数（按实际语义填写）
  - `itemid`: `number / string` — 道具ID或资源ID
  - `x`: `number` — 起点x
  - `y`: `number` — 起点y
  - `z`: `number` — 起点z
  - `dstx`: `number` — 目标x
  - `dsty`: `number` — 目标y
  - `dstz`: `number` — 目标z
  - `speed`: `number / nil` — 速度
- **返回值**：`ErrorCode.OK, objid:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：生成投掷物。*（来源：GameVMConfig 底层 SS 接口定义（`world.spawnProjectile`））*
- **实现**：源码中调用 `self.Mini.world.spawnProjectile`。
- **对应 UGC 接口**：`ServiceEnv.World:SpawnProjectile` —— 见 [`World`](../../ugc/modules/World.md#spawnprojectile)。

- **示例**：

```lua
local ret, objid = GameVM.World:spawnProjectile(0, 0, 0, 64, 0, 0, 0, 0, 0)
print(ret, objid)
```

### `spawnProjectileByDir`

`GameVM.World:spawnProjectileByDir(shooter, itemid, x, y, z, dirx, diry, dirz, speed)`

- **参数**：
  - `shooter`: `number` — 参数（按实际语义填写）
  - `itemid`: `number / string` — 道具类型/资源ID
  - `x`: `number` — X 坐标
  - `y`: `number` — Y 坐标
  - `z`: `number` — Z 坐标
  - `dirx`: `number` — 参数（按实际语义填写）
  - `diry`: `number` — 参数（按实际语义填写）
  - `dirz`: `number` — 参数（按实际语义填写）
  - `speed`: `number` — 速度
- **返回值**：`ErrorCode.OK, objid:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：生成投掷物。*（来源：GameVMConfig 底层 SS 接口定义（`world.spawnProjectile`））*
- **实现**：源码中调用 `self.Mini.world.spawnProjectile`。
- **对应 UGC 接口**：`ServiceEnv.World:SpawnProjectileByDir` —— 见 [`World`](../../ugc/modules/World.md#spawnprojectilebydir)。

- **示例**：

```lua
local ret, objid = GameVM.World:spawnProjectileByDir(0, 0, 0, 64, 0, 0, 0, 0, 0)
print(ret, objid)
```

### `stopEffectOnPosition`

`GameVM.World:stopEffectOnPosition(x, y, z, particleId)`

- **参数**：
  - `x`: `number` — X 坐标
  - `y`: `number` — Y 坐标
  - `z`: `number` — Z 坐标
  - `particleId`: `number` — ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：停止指定位置上的特效。*（来源：GameVMConfig 底层 SS 接口定义（`world.stopParticleEffectOnPos`））*
- **实现**：源码中调用 `self.Mini.world.stopParticleEffectOnPos`。

- **示例**：

```lua
GameVM.World:stopEffectOnPosition(0, 64, 0, 0)
```

### `stopSoundEffectOnPos`

`GameVM.World:stopSoundEffectOnPos(pos, soundId)`

- **参数**：
  - `pos`: `table` — 位置
  - `soundId`: `number` — 音效ID（-1表示全部）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：停止指定位置上的指定音效。*（来源：GameVMConfig 底层 SS 接口定义（`world.stopSoundEffectOnPos`））*
- **实现**：源码中调用 `self.Mini.world.stopSoundEffectOnPos`。
- **对应 UGC 接口**：`ServiceEnv.World:StopSoundEffectOnPos` —— 见 [`World`](../../ugc/modules/World.md#stopsoundeffectonpos)。

- **示例**：

```lua
GameVM.World:stopSoundEffectOnPos({x = 0, y = 64, z = 0}, 0)
```

