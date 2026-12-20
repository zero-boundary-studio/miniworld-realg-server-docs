# GameVM.Player — 玩家

> realG 访问路径：`GameVM.Player`；源码：`luascript/ugc/logic/api/player.lua`。

玩家属性、背包、界面、权限、房间与游戏结算（104 个方法）。

- 官方 UGC 模块：`ServiceEnv.Player` → [`ugc/modules/Player.md`](../../ugc/modules/Player.md)

## 调用方式

```lua
local Player = GameVM.Player
-- 之后用 Player:方法名(参数) 调用
```

- 方法名以 lowCamelCase 为主（个别历史方法为 PascalCase），与 UGC 上层的 PascalCase 命名不同。
- `GameVM` 在触发/逻辑 VM 初始化后可用；若为 `nil`，说明当前运行环境尚未初始化触发器 VM。
- 也可用 `require("luascript.ugc.logic.api.<file>").new()` 创建独立实例，但一般直接使用 `GameVM.<Module>` 单例。

## 方法列表

| 方法 | 参数 | 说明 |
| --- | --- | --- |
| [`changeViewMode`](#changeviewmode) | `objid, viewmode, islock` | 改变玩家视角模式 |
| [`changPlayerMoveType`](#changplayermovetype) | `objid, moveType` | 改变玩家移动方式 |
| [`checkActionAttrState`](#checkactionattrstate) | `objid, actionattr` | 获取玩家特殊属性的状态 |
| [`ClosePolaroidView`](#closepolaroidview) | `playerid` | 关闭PolaroidView |
| [`forceOpenBoxUI`](#forceopenboxui) | `objid, itemid` | 强制打开可以操作的方块 如工具箱 |
| [`gainItems`](#gainitems) | `objid, itemid, num, prioritytype` | 给玩家增加道具 |
| [`getAimPos`](#getaimpos) | `objid` | 获取player准星位置 |
| [`getAttr`](#getattr) | `objid, attrtype` | 获取玩家属性 |
| [`getCurShotcut`](#getcurshotcut) | `objid` | 获取当前所用快捷栏键 |
| [`getCurToolID`](#getcurtoolid) | `objid` | 获取玩家当前手持的物品id |
| [`getDieTimes`](#getdietimes) | `objid` | 获取玩家死亡次数 |
| [`GetFirstInviter`](#getfirstinviter) | `playerid` | 获取玩家首次邀请人（阻塞接口，触发请求间隔10s） （来源：官方 Wiki） |
| [`getFoodLevel`](#getfoodlevel) | `objid` | 获取当前饱食度 |
| [`getGameRanking`](#getgameranking) | `objid` | 获取玩家的排行 |
| [`getGameResults`](#getgameresults) | `objid` | 获取玩家比赛结果 |
| [`getGameScore`](#getgamescore) | `objid` | 获取玩家游戏分数 |
| [`getHostUin`](#gethostuin) | `—` | 获取房主 |
| [`GetInviteGroupS`](#getinvitegroups) | `playerid` | 获取Invite组S |
| [`GetLanguageAndRegion`](#getlanguageandregion) | `objid` | 获取LanguageAndRegion |
| [`getLeftLifeNum`](#getleftlifenum) | `objid` | 获取玩家剩下的生命次数 |
| [`getMainPlayerUin`](#getmainplayeruin) | `—` | 获取本地玩家的uin |
| [`GetNewInviteGroup`](#getnewinvitegroup) | `playerid, pageix, pagesize, retype` | 获取NewInvite组 |
| [`getNickname`](#getnickname) | `objid` | 获取玩家昵称 |
| [`GetPlayerCostStatic`](#getplayercoststatic) | `playerid, tbegin, tend, costtype` | 获取玩家消费统计（有5s冷却限制，频繁调用可能失败） （来源：官方 Wiki） |
| [`GetPlayerRelations`](#getplayerrelations) | `playerid, code` | 获取玩家Relations |
| [`getPropsType`](#getpropstype) | `playerid` | 玩家的手持道具类型 |
| [`getTeam`](#getteam) | `objid` | 获取玩家当前队伍id |
| [`HasFriend`](#hasfriend) | `playerid, playerid2` | 是否是好友 |
| [`HideBuiltinRank`](#hidebuiltinrank) | `playerid` | 隐藏内置排行榜 |
| [`hideUIView`](#hideuiview) | `objid, uiname, effectid, time` | 隐藏一个UI界面 |
| [`isEquipByResID`](#isequipbyresid) | `objid, itemid` | 判断玩家是否装备某个具体装备 |
| [`isGameMod`](#isgamemod) | `—` | 判断是否游戏Mod |
| [`isMainPlayer`](#ismainplayer) | `objid` | 检测是否是本地玩家 |
| [`IsMiniVip`](#isminivip) | `playerid` | 玩家是否是迷你大会员 |
| [`kickPlayer`](#kickplayer) | `objid` | 把指定玩家移出本局（主机侧调用）：先给该玩家发「你已被移出本局游戏」提示， 再经 `AccountManager` 下发踢出信息并在 0.5 秒后请求房间踢… |
| [`mountActor`](#mountactor) | `playerid, objid, bctrl` | 玩家乘上坐骑 |
| [`notifyGameInfo2Self`](#notifygameinfo2self) | `objid, info` | 对玩家显示飘窗文字 |
| [`onCurToolUsed`](#oncurtoolused) | `objid, num` | 设置当前玩家手持的道具消耗 |
| [`OpenActView`](#openactview) | `playerid, actid, ...` | 打开活动中心某个活动界面（`ActivityCenterInterface:OpenActBtnClickInMap`）。`actid` 活动 ID，`ac… |
| [`OpenAppraiseView`](#openappraiseview) | `playerid` | 打开评价界面 |
| [`openBoxByPos`](#openboxbypos) | `objid, x, y, z` | 打开可以操作的方块,储物箱和熔炼炉 |
| [`OpenBuiltinRank`](#openbuiltinrank) | `playerid, id` | 手持道具播放动作 |
| [`OpenCollectionView`](#opencollectionview) | `playerid` | 打开收藏界面 |
| [`openDevGoodsBuyDetailedDialog`](#opendevgoodsbuydetaileddialog) | `objid, devGoodsId` | 打开开发者商店商品详情页 |
| [`openDevGoodsBuyDialog`](#opendevgoodsbuydialog) | `objid, devGoodsId, customDesc` | 打开开发者商店商品购买弹框 |
| [`OpenDevGoodsPage`](#opendevgoodspage) | `playerid, pagetype, pagetitle` | 打开开发者商店页一级页面（仅开发者可用） （来源：官方 Wiki） |
| [`openDevGoodsSkin`](#opendevgoodsskin) | `playerid` | 打开DevGoods皮肤 |
| [`openDevGoodsSkinBuyDialog`](#opendevgoodsskinbuydialog) | `playerid, skin, desc` | 打开DevGoods皮肤BuyDialog |
| [`openDevGoodsSkinDetail`](#opendevgoodsskindetail) | `playerid, skin` | 打开DevGoods皮肤Detail |
| [`openDevStore`](#opendevstore) | `objid` | 打开开发者商店 |
| [`openDevStoreNew`](#opendevstorenew) | `objid` | 打开开发者商店新接口 |
| [`openDevStoreTab`](#opendevstoretab) | `objid, page, name` | 打开开发者商店的指定分类 |
| [`OpenInviteBulletBox`](#openinvitebulletbox) | `playerid` | 打开InviteBulletBox |
| [`OpenMapInteractionView`](#openmapinteractionview) | `playerid, code` | 打开地图InteractionView |
| [`OpenPolaroidView`](#openpolaroidview) | `playerid, bhidepto` | 打开PolaroidView |
| [`OpenShopGiveGiftView`](#openshopgivegiftview) | `playerid, objid` | 打开好友赠礼界面（`FriendGiftDataMgr:OpenGiftUI`）。`giveuin` 为受赠玩家 Uin（默认 0）。返回布尔值。 |
| [`OpenShopSkinBuyDialog`](#openshopskinbuydialog) | `playerid, objid` | 打开皮肤购买弹框。`skins` 传单个皮肤 ID(number) 时按单皮肤购买；传表时支持 `skins`/`horse` 键的皮肤/坐骑列表。返回布尔值。 |
| [`OpenShopTryOnView`](#openshoptryonview) | `playerid` | 打开商店「试穿」界面（`MapStoreInterface:OpenShopTryUI`）。返回布尔值。 |
| [`openUIView`](#openuiview) | `objid, uiname, effectid, time` | 打开一个UI界面 如工具箱 |
| [`openVideoUrl`](#openvideourl) | `objid, url, data` | 打开VideoUrl |
| [`operateQQMusic`](#operateqqmusic) | `operate, playerid` | 暂停/恢复/停止玩家的QQ音乐 |
| [`playAct`](#playact) | `objid, actid` | 玩家播放动画 |
| [`PlayActInHand`](#playactinhand) | `playerid, animid, playmode` | 手持道具播放动作 |
| [`playAdvertising`](#playadvertising) | `objid, adname, eventname, eventparams` | 播放广告(可配置回调事件) |
| [`playAdvertisingCallback`](#playadvertisingcallback) | `objid, adname, callback` | 播放广告并在结束后执行 `callback` 回调（内部注册一次性 Task）。返回请求结果。 |
| [`playAdvertisingTask`](#playadvertisingtask) | `objid, adname, taskname` | 玩家播放广告(异步)(回调任务) |
| [`playMusic`](#playmusic) | `objid, musicId, volume, pitch, isLoop` | 对玩家播放背景音乐 |
| [`playQQMusic`](#playqqmusic) | `playerid, musicId, volume, isLoop` | 玩家播放qq音乐 |
| [`removeBackpackItem`](#removebackpackitem) | `objid, itemid, num` | 移走背包里的物品 |
| [`ReportOfficeActivateData`](#reportofficeactivatedata) | `playerid, eventid, ...` | 上报活动开启数据。调用 `GeneralKfzTaskReported(uin, eventid, ...)` 上报开服/活动数据；要求 `uin`、`ev… |
| [`ResetCameraAttr`](#resetcameraattr) | `playerid` | 重置玩家摄像机到默认状态 （来源：官方 Wiki） |
| [`reviveToPos`](#revivetopos) | `objid, x, y, z` | 复活玩家到指定点 |
| [`rotateCamera`](#rotatecamera) | `objid, yaw, pitch` | 旋转玩家镜头 |
| [`SendFriendApply`](#sendfriendapply) | `playerid, playerid2` | 发送好友请求 |
| [`setActionAttrState`](#setactionattrstate) | `objid, actionattr, switch` | 设置玩家特殊属性的状态（例如可移动、可攻击等） |
| [`setAttr`](#setattr) | `objid, attrtype, val` | 设置玩家属性 |
| [`SetCameraAttrState`](#setcameraattrstate) | `playerid, attr, enable` | 设置玩家摄像机属性开关 （来源：官方 Wiki） |
| [`SetCameraFovTransformBy`](#setcamerafovtransformby) | `playerid, value, animid, time` | 在当前视野（FOV）基础上再增减一段，平滑过渡；传入的是相对变化量，不是要设成的最终FOV。 （来源：官方 Wiki） |
| [`SetCameraFovTransformTo`](#setcamerafovtransformto) | `playerid, value, animid, time` | 让玩家摄像机插值调整到指定FOV （来源：官方 Wiki） |
| [`SetCameraMountObj`](#setcameramountobj) | `playerid, objid` | 将玩家摄像机挂载到指定对象 （来源：官方 Wiki） |
| [`SetCameraMountPos`](#setcameramountpos) | `playerid, pos` | 将玩家摄像机挂载到指定位置 （来源：官方 Wiki） |
| [`SetCameraPosTransformBy`](#setcamerapostransformby) | `playerid, vec, animid, time` | 在当前相机位置基础上再移动一段距离，镜头会平滑跟过去；传入的是相对偏移，不是地图上的目标点坐标。 （来源：官方 Wiki） |
| [`SetCameraPosTransformTo`](#setcamerapostransformto) | `playerid, vec, animid, time` | 让玩家摄像机插值移动到指定位置 （来源：官方 Wiki） |
| [`SetCameraRotMode`](#setcamerarotmode) | `playerid, attr` | 设置玩家摄像机旋转模式 （来源：官方 Wiki） |
| [`SetCameraRotTransformBy`](#setcamerarottransformby) | `playerid, vec, animid, time` | 让玩家摄像机按相对角度进行插值旋转 （来源：官方 Wiki） |
| [`SetCameraRotTransformTo`](#setcamerarottransformto) | `playerid, vec, animid, time` | 让玩家摄像机插值旋转到指定角度 （来源：官方 Wiki） |
| [`setCheckBoxScale`](#setcheckboxscale) | `objid, range` | 设置玩家碰撞盒大小缩放 |
| [`setFoodLevel`](#setfoodlevel) | `objid, foodLevel` | 设置当前饱食度 |
| [`setGameRanking`](#setgameranking) | `objid, rank` | 给玩家设置排行 |
| [`setGameResults`](#setgameresults) | `objid, result` | 设置玩家比赛结果 |
| [`setGameScore`](#setgamescore) | `objid, score` | 设置玩家游戏分数 |
| [`setGameWin`](#setgamewin) | `objid` | 使玩家获得游戏胜利 |
| [`setItemAttAction`](#setitemattaction) | `objid, itemid, attrtype, switch` | 设置玩家道具设置属性 |
| [`setMobileVibrate`](#setmobilevibrate) | `playerid, time, amplitude` | 玩家手机震动 |
| [`setPosition`](#setposition) | `objid, x, y, z` | 设置player位置 |
| [`setRevivePoint`](#setrevivepoint) | `objid, x, y, z` | 改变玩家复活点位置 |
| [`setSkillCD`](#setskillcd) | `objid, itemid, cd` | 设置CD |
| [`setTeam`](#setteam) | `objid, teamid, resetAttr` | 设置玩家当前队伍 |
| [`shakeCamera`](#shakecamera) | `objid, duration, power` | 抖动玩家镜头 |
| [`StandReportEvent`](#standreportevent) | `playerid, eventstr` | 玩家自定义埋点数据上报 |
| [`stopMusic`](#stopmusic) | `objid, musicId` | 停止播放玩家背景音乐 |
| [`stopShakeCamera`](#stopshakecamera) | `objid` | 停止抖动玩家镜头 |
| [`teleportHome`](#teleporthome) | `objid` | 传送到出生点 |
| [`useItem`](#useitem) | `objid, itemid, status, onshift` | 使玩家使用当前道具 |

## 方法详情

### `changeViewMode`

`GameVM.Player:changeViewMode(objid, viewmode, islock)`

- **参数**：
  - `objid`: `number` — 玩家Uin
  - `viewmode`: `number` — 视角枚举(ViewPortType) ViewPortType；取值见[枚举参考 · `ViewPortType`](../../ugc/enums.md#cmpenv-viewporttype)（共 6 项，如 `ViewPortType.Main`）
  - `islock`: `boolean` — 是否锁定
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：改变玩家视角模式。*（来源：GameVMConfig 底层 SS 接口定义（`player.changeViewMode`））*
- **实现**：源码中调用 `self.Mini.player.changeViewMode`。
- **对应 UGC 接口**：`ServiceEnv.Player:ChangeViewMode` —— 见 [`Player`](../../ugc/modules/Player.md#changeviewmode)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:changeViewMode(hostUin, 0, true)
```

### `changPlayerMoveType`

`GameVM.Player:changPlayerMoveType(objid, moveType)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `moveType`: `number` — 移动方式枚举(MoveType) MoveType；取值见[枚举参考 · `MoveType`](../../ugc/enums.md#cmpenv-movetype)（共 4 项，如 `MoveType.Walking`）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：改变玩家移动方式。*（来源：GameVMConfig 底层 SS 接口定义（`player.changPlayerMoveType`））*
- **实现**：源码中调用 `self.Mini.player.changPlayerMoveType`。
- **对应 UGC 接口**：`ServiceEnv.Player:ChangPlayerMoveType` —— 见 [`Player`](../../ugc/modules/Player.md#changplayermovetype)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:changPlayerMoveType(hostUin, 0)
```

### `checkActionAttrState`

`GameVM.Player:checkActionAttrState(objid, actionattr)`

- **参数**：
  - `objid`: `number` — 对象id(迷你号/实体id)
  - `actionattr`: `number` — 动作属性类型；取值见[枚举参考 · `PlayerAttr`](../../ugc/enums.md#cmpenv-playerattr)（共 57 项，如 `PlayerAttr.EnableMove`）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取玩家特殊属性的状态。*（来源：GameVMConfig 底层 SS 接口定义（`player.checkActionAttrState`））*
- **实现**：源码中调用 `self.Mini.player.checkActionAttrState`。
- **对应 UGC 接口**：`ServiceEnv.Player:CheckActionAttrState` —— 见 [`Player`](../../ugc/modules/Player.md#checkactionattrstate)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:checkActionAttrState(hostUin, 0)
```

### `ClosePolaroidView`

`GameVM.Player:ClosePolaroidView(playerid)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
- **返回值**（源码返回表达式）：`self.Mini.player.ClosePolaroidView(playerid)`
- **说明**：关闭PolaroidView。*（来源：由方法名与源码调用推断）*
- **实现**：源码中调用 `self.Mini.player.ClosePolaroidView`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:ClosePolaroidView(hostUin)
```

### `forceOpenBoxUI`

`GameVM.Player:forceOpenBoxUI(objid, itemid)`

- **参数**：
  - `objid`: `number` — 玩家Uin
  - `itemid`: `number` — 枚举(WorkStage) Stage；取值见[枚举参考 · `WorkStage`](../../ugc/enums.md#cmpenv-workstage)（共 3 项，如 `WorkStage.Craft`）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：强制打开可以操作的方块 如工具箱。*（来源：GameVMConfig 底层 SS 接口定义（`player.forceOpenBoxUI`））*
- **实现**：源码中调用 `self.Mini.player.forceOpenBoxUI`。
- **对应 UGC 接口**：`ServiceEnv.Player:ForceOpenBoxUI` —— 见 [`Player`](../../ugc/modules/Player.md#forceopenboxui)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:forceOpenBoxUI(hostUin, 0)
```

### `gainItems`

`GameVM.Player:gainItems(objid, itemid, num, prioritytype)`

- **参数**：
  - `objid`: `number` — 对象id(迷你号/实体id)
  - `itemid`: `number/string` — 道具类型ID，或道具资源ID字符串（自动经 GetCfgIdByAssetId 转换）
  - `num`: `number` — 发放数量
  - `prioritytype`: `number` — 优先存放位置类型
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：给玩家增加道具。*（来源：GameVMConfig 底层 SS 接口定义（`player.gainItems`））*
- **实现**：源码中调用 `self.Mini.player.gainItems`。
- **对应 UGC 接口**：`ServiceEnv.Player:GainItems` —— 见 [`Player`](../../ugc/modules/Player.md#gainitems)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:gainItems(hostUin, 0, 0, 0)
```

### `getAimPos`

`GameVM.Player:getAimPos(objid)`

- **参数**：
  - `objid`: `number` — 玩家Uin
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取player准星位置。*（来源：GameVMConfig 底层 SS 接口定义（`player.getAimPos`））*
- **实现**：源码中调用 `self.Mini.player.getAimPos`。
- **对应 UGC 接口**：`ServiceEnv.Player:GetAimPos` —— 见 [`Player`](../../ugc/modules/Player.md#getaimpos)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:getAimPos(hostUin)
```

### `getAttr`

`GameVM.Player:getAttr(objid, attrtype)`

- **参数**：
  - `objid`: `number` — 对象id(迷你号/实体id)
  - `attrtype`: `number` — 类型/枚举；取值见[枚举参考 · `PlayerAttr`](../../ugc/enums.md#cmpenv-playerattr)（共 57 项，如 `PlayerAttr.EnableMove`）
- **返回值**：`ErrorCode.OK, value:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取玩家属性。*（来源：GameVMConfig 底层 SS 接口定义（`player.getAtt`））*
- **实现**：源码中调用 `self.Mini.player.getAtt`。
- **对应 UGC 接口**：`ServiceEnv.Player:GetAttr` —— 见 [`Player`](../../ugc/modules/Player.md#getattr)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, value = GameVM.Player:getAttr(hostUin, 0)
print(ret, value)
```

### `getCurShotcut`

`GameVM.Player:getCurShotcut(objid)`

- **参数**：
  - `objid`: `number` — 对象id(迷你号/实体id)
- **返回值**：`ErrorCode.OK, scutIdx:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取当前所用快捷栏键。*（来源：GameVMConfig 底层 SS 接口定义（`player.getCurShotcut`））*
- **实现**：源码中调用 `self.Mini.player.getCurShotcut`。
- **对应 UGC 接口**：`ServiceEnv.Player:GetCurShotcut` —— 见 [`Player`](../../ugc/modules/Player.md#getcurshotcut)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, scutIdx = GameVM.Player:getCurShotcut(hostUin)
print(ret, scutIdx)
```

### `getCurToolID`

`GameVM.Player:getCurToolID(objid)`

- **参数**：
  - `objid`: `number` — 玩家Uin
- **返回值**：`ErrorCode.OK, ret=>int`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取玩家当前手持的物品id。*（来源：GameVMConfig 底层 SS 接口定义（`player.getCurToolID`））*
- **实现**：源码中调用 `self.Mini.player.getCurToolID`。
- **对应 UGC 接口**：`ServiceEnv.Player:GetCurToolID` —— 见 [`Player`](../../ugc/modules/Player.md#getcurtoolid)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:getCurToolID(hostUin)
```

### `getDieTimes`

`GameVM.Player:getDieTimes(objid)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
- **返回值**：`ErrorCode.OK, value:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取玩家死亡次数。*（来源：GameVMConfig 底层 SS 接口定义（`player.getDieTimes`））*
- **实现**：源码中调用 `self.Mini.player.getDieTimes`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, value = GameVM.Player:getDieTimes(hostUin)
print(ret, value)
```

### `GetFirstInviter`

`GameVM.Player:GetFirstInviter(playerid)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
- **返回值**（参考 UGC 上层接口）：
  - `uin`: `number / nil` — 邀请人玩家Uin（失败时回调错误码number）
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：获取玩家首次邀请人（阻塞接口，触发请求间隔10s） （来源：官方 Wiki）。*（来源：UGC 官方接口 `Player.GetFirstInviter` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.player.GetFirstInviter`。
- **对应 UGC 接口**：`ServiceEnv.Player:GetFirstInviter` —— 见 [`Player`](../../ugc/modules/Player.md#getfirstinviter)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, uin = GameVM.Player:GetFirstInviter(hostUin)
print(ret, uin)
```

### `getFoodLevel`

`GameVM.Player:getFoodLevel(objid)`

- **参数**：
  - `objid`: `number` — 对象id(迷你号/实体id)
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取当前饱食度。*（来源：GameVMConfig 底层 SS 接口定义（`player.getFoodLevel`））*
- **实现**：源码中调用 `self.Mini.player.getFoodLevel`。
- **对应 UGC 接口**：`ServiceEnv.Player:GetFoodLevel` —— 见 [`Player`](../../ugc/modules/Player.md#getfoodlevel)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:getFoodLevel(hostUin)
```

### `getGameRanking`

`GameVM.Player:getGameRanking(objid)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
- **返回值**：`ErrorCode.OK, rank:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取玩家的排行。*（来源：GameVMConfig 底层 SS 接口定义（`player.getGameRanking`））*
- **实现**：源码中调用 `self.Mini.player.getGameRanking`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, rank = GameVM.Player:getGameRanking(hostUin)
print(ret, rank)
```

### `getGameResults`

`GameVM.Player:getGameResults(objid)`

- **参数**：
  - `objid`: `number` — 对象id(迷你号/实体id)
- **返回值**：`ErrorCode.OK, value:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取玩家比赛结果。*（来源：GameVMConfig 底层 SS 接口定义（`player.getGameResults`））*
- **实现**：源码中调用 `self.Mini.player.getGameResults`。
- **对应 UGC 接口**：`ServiceEnv.Player:GetGameResults` —— 见 [`Player`](../../ugc/modules/Player.md#getgameresults)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, value = GameVM.Player:getGameResults(hostUin)
print(ret, value)
```

### `getGameScore`

`GameVM.Player:getGameScore(objid)`

- **参数**：
  - `objid`: `number` — 对象id(迷你号/实体id)
- **返回值**：`ErrorCode.OK, value:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取玩家游戏分数。*（来源：GameVMConfig 底层 SS 接口定义（`player.getGameScore`））*
- **实现**：源码中调用 `self.Mini.player.getGameScore`。
- **对应 UGC 接口**：`ServiceEnv.Player:GetGameScore` —— 见 [`Player`](../../ugc/modules/Player.md#getgamescore)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, value = GameVM.Player:getGameScore(hostUin)
print(ret, value)
```

### `getHostUin`

`GameVM.Player:getHostUin()`

- **参数**：无
- **返回值**：`ErrorCode.OK, uin:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取房主。*（来源：GameVMConfig 底层 SS 接口定义（`player.getHostUin`））*
- **实现**：源码中调用 `self.Mini.player.getHostUin`。
- **对应 UGC 接口**：`ServiceEnv.Player:GetHostUin` —— 见 [`Player`](../../ugc/modules/Player.md#gethostuin)。

- **示例**：

```lua
local ret, uin = GameVM.Player:getHostUin()
print(ret, uin)
```

### `GetInviteGroupS`

`GameVM.Player:GetInviteGroupS(playerid)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
- **返回值**（源码返回表达式）：`self.Mini.player.GetInviteGroupS(playerid)`
- **说明**：获取Invite组S。*（来源：由方法名与源码调用推断）*
- **实现**：源码中调用 `self.Mini.player.GetInviteGroupS`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:GetInviteGroupS(hostUin)
```

### `GetLanguageAndRegion`

`GameVM.Player:GetLanguageAndRegion(objid)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
- **返回值**（源码返回表达式）：`ErrorCode.FAILED`；`self.Mini.player.GetLanguageAndRegion(objid)`
- **说明**：获取LanguageAndRegion。*（来源：由方法名与源码调用推断）*
- **实现**：源码中调用 `self.Mini.player.GetLanguageAndRegion`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:GetLanguageAndRegion(hostUin)
```

### `getLeftLifeNum`

`GameVM.Player:getLeftLifeNum(objid)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
- **返回值**：`ErrorCode.OK, value:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取玩家剩下的生命次数。*（来源：GameVMConfig 底层 SS 接口定义（`player.getLeftLifeNum`））*
- **实现**：源码中调用 `self.Mini.player.getLeftLifeNum`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, value = GameVM.Player:getLeftLifeNum(hostUin)
print(ret, value)
```

### `getMainPlayerUin`

`GameVM.Player:getMainPlayerUin()`

- **参数**：无
- **返回值**：`ErrorCode.OK, uin:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取本地玩家的uin。*（来源：GameVMConfig 底层 SS 接口定义（`player.getMainPlayerUin`））*
- **实现**：源码中调用 `self.Mini.player.getMainPlayerUin`。
- **对应 UGC 接口**：`ServiceEnv.Player:GetMainPlayerUin` —— 见 [`Player`](../../ugc/modules/Player.md#getmainplayeruin)。

- **示例**：

```lua
local ret, uin = GameVM.Player:getMainPlayerUin()
print(ret, uin)
```

### `GetNewInviteGroup`

`GameVM.Player:GetNewInviteGroup(playerid, pageix, pagesize, retype)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `pageix`: `any` — 参数（按实际语义填写）
  - `pagesize`: `any` — 参数（按实际语义填写）
  - `retype`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`ErrorCode.FAILED`；`ret, data`
- **说明**：获取NewInvite组。*（来源：由方法名与源码调用推断）*
- **实现**：源码中调用 `self.Mini.player.GetNewInviteGroup`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:GetNewInviteGroup(hostUin, 0, 0, 0)
```

### `getNickname`

`GameVM.Player:getNickname(objid)`

- **参数**：
  - `objid`: `number` — 玩家Uin
- **返回值**：`ErrorCode.OK, name:string`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取玩家昵称。*（来源：GameVMConfig 底层 SS 接口定义（`player.getNickname`））*
- **实现**：源码中调用 `self.Mini.player.getNickname`。
- **对应 UGC 接口**：`ServiceEnv.Player:GetNickname` —— 见 [`Player`](../../ugc/modules/Player.md#getnickname)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, name = GameVM.Player:getNickname(hostUin)
print(ret, name)
```

### `GetPlayerCostStatic`

`GameVM.Player:GetPlayerCostStatic(playerid, tbegin, tend, costtype)`

- **参数**：
  - `playerid`: `number` — 玩家Uin
  - `tbegin`: `number` — 开始时间
  - `tend`: `number` — 结束时间
  - `costtype`: `number` — 查询类型（MiniCurrency） MiniCurrency；取值见[枚举参考 · `MiniCurrency`](../../ugc/enums.md#cmpenv-minicurrency)（共 4 项，如 `MiniCurrency.Star`）
- **返回值**（参考 UGC 上层接口）：
  - `icount`: `number` — 消费数量（-1表示失败）
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：获取玩家消费统计（有5s冷却限制，频繁调用可能失败） （来源：官方 Wiki）。*（来源：UGC 官方接口 `Player.GetPlayerCostStatic` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.player.GetPlayerCostStatic`。
- **对应 UGC 接口**：`ServiceEnv.Player:GetPlayerCostStatic` —— 见 [`Player`](../../ugc/modules/Player.md#getplayercoststatic)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, icount = GameVM.Player:GetPlayerCostStatic(hostUin, 0, 0, 0)
print(ret, icount)
```

### `GetPlayerRelations`

`GameVM.Player:GetPlayerRelations(playerid, code)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `code`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`GameVM.Player:GetPlayerRelations(playerid, code) == ErrorCode.OK`
- **说明**：获取玩家Relations。*（来源：由方法名与源码调用推断）*
- **实现**：源码中调用 `GameVM.Player:GetPlayerRelations`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:GetPlayerRelations(hostUin, 0)
```

### `getPropsType`

`GameVM.Player:getPropsType(playerid)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：玩家的手持道具类型。*（来源：GameVMConfig 底层 SS 接口定义（`player.getPropsType`））*
- **实现**：源码中调用 `self.Mini.player.getPropsType`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:getPropsType(hostUin)
```

### `getTeam`

`GameVM.Player:getTeam(objid)`

- **参数**：
  - `objid`: `number` — 对象id(迷你号/实体id)
- **返回值**：`ErrorCode.OK, value:number`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：获取玩家当前队伍id。*（来源：GameVMConfig 底层 SS 接口定义（`player.getTeam`））*
- **实现**：源码中调用 `self.Mini.player.getTeam`。
- **对应 UGC 接口**：`ServiceEnv.Player:GetTeam` —— 见 [`Player`](../../ugc/modules/Player.md#getteam)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, value = GameVM.Player:getTeam(hostUin)
print(ret, value)
```

### `HasFriend`

`GameVM.Player:HasFriend(playerid, playerid2)`

- **参数**：
  - `playerid`: `number` — 玩家Uin
  - `playerid2`: `number` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
  - 判断类接口：通常只返回 `ret`，`0` 表示条件成立，非 0 表示不成立/失败；UGC 上层接口会转成 boolean。
- **说明**：是否是好友。*（来源：GameVMConfig 底层 SS 接口定义（`player.HasFriend`））*
- **实现**：源码中调用 `self.Mini.player.HasFriend`、`GameVM.Task:createTaskName`。
- **对应 UGC 接口**：`ServiceEnv.Player:HasFriend` —— 见 [`Player`](../../ugc/modules/Player.md#hasfriend)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret = GameVM.Player:HasFriend(hostUin, 0)
print(ret == ErrorCode.OK)
```

### `HideBuiltinRank`

`GameVM.Player:HideBuiltinRank(playerid)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：隐藏内置排行榜。*（来源：GameVMConfig 底层 SS 接口定义（`player.HideBuiltinRank`））*
- **实现**：源码中调用 `self.Mini.player.HideBuiltinRank`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:HideBuiltinRank(hostUin)
```

### `hideUIView`

`GameVM.Player:hideUIView(objid, uiname, effectid, time)`

- **参数**：
  - `objid`: `number` — 玩家Uin
  - `uiname`: `number` — 自定义UIID
  - `effectid`: `number / nil` — 动作ID(可缺省)
  - `time`: `number / nil` — 动画时间(可缺省)
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：隐藏一个UI界面。*（来源：GameVMConfig 底层 SS 接口定义（`player.hideUIView`））*
- **实现**：源码中调用 `self.Mini.player.hideUIView`。
- **对应 UGC 接口**：`ServiceEnv.Player:HideUIView` —— 见 [`Player`](../../ugc/modules/Player.md#hideuiview)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:hideUIView(hostUin, 0, 0, 0)
```

### `isEquipByResID`

`GameVM.Player:isEquipByResID(objid, itemid)`

- **参数**：
  - `objid`: `number` — 玩家Uin
  - `itemid`: `number / string` — 道具类型或资源id
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
  - 判断类接口：通常只返回 `ret`，`0` 表示条件成立，非 0 表示不成立/失败；UGC 上层接口会转成 boolean。
- **说明**：判断玩家是否装备某个具体装备。*（来源：GameVMConfig 底层 SS 接口定义（`player.isEquipByResID`））*
- **实现**：源码中调用 `self.Mini.player.isEquipByResID`。
- **对应 UGC 接口**：`ServiceEnv.Player:IsEquipByResID` —— 见 [`Player`](../../ugc/modules/Player.md#isequipbyresid)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret = GameVM.Player:isEquipByResID(hostUin, 0)
print(ret == ErrorCode.OK)
```

### `isGameMod`

`GameVM.Player:isGameMod()`

- **参数**：无
- **返回值**：`ret`（`ErrorCode`）—— 0 表示条件成立/成功，非 0 表示失败。
- **说明**：判断是否游戏Mod。*（来源：由方法名与源码调用推断）*

- **示例**：

```lua
local ret = GameVM.Player:isGameMod()
print(ret == ErrorCode.OK)
```

### `isMainPlayer`

`GameVM.Player:isMainPlayer(objid)`

- **参数**：
  - `objid`: `number` — 对象id(迷你号/实体id)
- **返回值**：`ErrorCode.OK:是本地玩家`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
  - 判断类接口：通常只返回 `ret`，`0` 表示条件成立，非 0 表示不成立/失败；UGC 上层接口会转成 boolean。
- **说明**：检测是否是本地玩家。*（来源：GameVMConfig 底层 SS 接口定义（`player.isMainPlayer`））*
- **实现**：源码中调用 `self.Mini.player.isMainPlayer`。
- **对应 UGC 接口**：`ServiceEnv.Player:IsMainPlayer` —— 见 [`Player`](../../ugc/modules/Player.md#ismainplayer)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret = GameVM.Player:isMainPlayer(hostUin)
print(ret == ErrorCode.OK)
```

### `IsMiniVip`

`GameVM.Player:IsMiniVip(playerid)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
  - 判断类接口：通常只返回 `ret`，`0` 表示条件成立，非 0 表示不成立/失败；UGC 上层接口会转成 boolean。
- **说明**：玩家是否是迷你大会员。*（来源：GameVMConfig 底层 SS 接口定义（`player.IsMiniVip`））*
- **实现**：源码中调用 `self.Mini.player.IsMiniVip`、`GameVM.Task:createTaskName`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret = GameVM.Player:IsMiniVip(hostUin)
print(ret == ErrorCode.OK)
```

### `kickPlayer`

`GameVM.Player:kickPlayer(objid)`

- **参数**：
  - `objid`: `number` — 要移出本局的玩家迷你号（需 > 0）
- **返回值**（参考 UGC 上层接口）：
  - `result`: `boolean` — 是否踢出成功（`objid` 非法、缺少 AccountManager 时返回 false）
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：把指定玩家移出本局（主机侧调用）：先给该玩家发「你已被移出本局游戏」提示， 再经 `AccountManager` 下发踢出信息并在 0.5 秒后请求房间踢人踢的是主机自己时会通知其余玩家并回到主菜单 `objid` 非数字或 `<= 0`、缺少 `AccountManager` 时返回 false。*（来源：UGC 官方接口 `Player.KickPlayer` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.player.kickPlayer`。
- **对应 UGC 接口**：`ServiceEnv.Player:KickPlayer` —— 见 [`Player`](../../ugc/modules/Player.md#kickplayer)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, result = GameVM.Player:kickPlayer(hostUin)
print(ret, result)
```

### `mountActor`

`GameVM.Player:mountActor(playerid, objid, bctrl)`

- **参数**：
  - `playerid`: `number` — 对象id(迷你号/实体id)
  - `objid`: `number` — 对象id(迷你号/实体id)
  - `bctrl`: `boolean` — 开关/是否(默认false)
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：玩家乘上坐骑。*（来源：GameVMConfig 底层 SS 接口定义（`player.mountActor`））*
- **实现**：源码中调用 `self.Mini.player.mountActor`。
- **对应 UGC 接口**：`ServiceEnv.Player:MountActor` —— 见 [`Player`](../../ugc/modules/Player.md#mountactor)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:mountActor(hostUin, hostUin, 0)
```

### `notifyGameInfo2Self`

`GameVM.Player:notifyGameInfo2Self(objid, info)`

- **参数**：
  - `objid`: `number` — 玩家Uin
  - `info`: `string` — 文本内容
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：对玩家显示飘窗文字。*（来源：GameVMConfig 底层 SS 接口定义（`player.notifyGameInfo2Self`））*
- **实现**：源码中调用 `self.Mini.player.notifyGameInfo2Self`。
- **对应 UGC 接口**：`ServiceEnv.Player:NotifyGameInfo2Self` —— 见 [`Player`](../../ugc/modules/Player.md#notifygameinfo2self)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:notifyGameInfo2Self(hostUin, {})
```

### `onCurToolUsed`

`GameVM.Player:onCurToolUsed(objid, num)`

- **参数**：
  - `objid`: `number` — 对象id(迷你号/实体id)
  - `num`: `number` — 数量
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置当前玩家手持的道具消耗。*（来源：GameVMConfig 底层 SS 接口定义（`player.onCurToolUsed`））*
- **实现**：源码中调用 `self.Mini.player.onCurToolUsed`。
- **对应 UGC 接口**：`ServiceEnv.Player:OnCurToolUsed` —— 见 [`Player`](../../ugc/modules/Player.md#oncurtoolused)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:onCurToolUsed(hostUin, 0)
```

### `OpenActView`

`GameVM.Player:OpenActView(playerid, actid, ...)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `actid`: `number` — 动作ID
  - `...`: `any` — 额外的不定参数
- **返回值**（参考 UGC 上层接口）：
  - `result`: `boolean` — 返回创建出的动作视角（失败为 nil）
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：打开活动中心某个活动界面（`ActivityCenterInterface:OpenActBtnClickInMap`）`actid` 活动 ID，`activatename` 活动名返回 true。*（来源：UGC 官方接口 `Player.OpenActView` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.player.OpenActView`。
- **对应 UGC 接口**：`ServiceEnv.Player:OpenActView` —— 见 [`Player`](../../ugc/modules/Player.md#openactview)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
-- `...` 按需传入额外参数
local ret, result = GameVM.Player:OpenActView(hostUin, 0)
print(ret, result)
```

### `OpenAppraiseView`

`GameVM.Player:OpenAppraiseView(playerid)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：打开评价界面。*（来源：GameVMConfig 底层 SS 接口定义（`player.OpenAppraiseView`））*
- **实现**：源码中调用 `self.Mini.player.OpenAppraiseView`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:OpenAppraiseView(hostUin)
```

### `openBoxByPos`

`GameVM.Player:openBoxByPos(objid, x, y, z)`

- **参数**：
  - `objid`: `number` — 玩家Uin
  - `x`: `number / table` — 方块x坐标或坐标table
  - `y`: `number / nil` — 方块y坐标
  - `z`: `number / nil` — 方块z坐标
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：打开可以操作的方块,储物箱和熔炼炉。*（来源：GameVMConfig 底层 SS 接口定义（`player.openBoxByPos`））*
- **实现**：源码中调用 `self.Mini.player.openBoxByPos`。
- **对应 UGC 接口**：`ServiceEnv.Player:OpenBoxByPos` —— 见 [`Player`](../../ugc/modules/Player.md#openboxbypos)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:openBoxByPos(hostUin, 0, 64, 0)
```

### `OpenBuiltinRank`

`GameVM.Player:OpenBuiltinRank(playerid, id)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `id`: `number` — ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：手持道具播放动作。*（来源：GameVMConfig 底层 SS 接口定义（`player.OpenBuiltinRank`））*
- **实现**：源码中调用 `self.Mini.player.OpenBuiltinRank`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:OpenBuiltinRank(hostUin, 0)
```

### `OpenCollectionView`

`GameVM.Player:OpenCollectionView(playerid)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：打开收藏界面。*（来源：GameVMConfig 底层 SS 接口定义（`player.OpenCollectionView`））*
- **实现**：源码中调用 `self.Mini.player.OpenCollectionView`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:OpenCollectionView(hostUin)
```

### `openDevGoodsBuyDetailedDialog`

`GameVM.Player:openDevGoodsBuyDetailedDialog(objid, devGoodsId)`

- **参数**：
  - `objid`: `number` — 玩家Uin
  - `devGoodsId`: `number` — 商品ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：打开开发者商店商品详情页。*（来源：GameVMConfig 底层 SS 接口定义（`player.openDevGoodsBuyDetailedDialog`））*
- **实现**：源码中调用 `self.Mini.player.openDevGoodsBuyDetailedDialog`。
- **对应 UGC 接口**：`ServiceEnv.Player:OpenDevGoodsBuyDetailedDialog` —— 见 [`Player`](../../ugc/modules/Player.md#opendevgoodsbuydetaileddialog)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:openDevGoodsBuyDetailedDialog(hostUin, 0)
```

### `openDevGoodsBuyDialog`

`GameVM.Player:openDevGoodsBuyDialog(objid, devGoodsId, customDesc)`

- **参数**：
  - `objid`: `number` — 玩家Uin
  - `devGoodsId`: `number` — 商品ID
  - `customDesc`: `string` — 自定义商品描述
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：打开开发者商店商品购买弹框。*（来源：GameVMConfig 底层 SS 接口定义（`player.openDevGoodsBuyDialog`））*
- **实现**：源码中调用 `self.Mini.player.openDevGoodsBuyDialog`。
- **对应 UGC 接口**：`ServiceEnv.Player:OpenDevGoodsBuyDialog` —— 见 [`Player`](../../ugc/modules/Player.md#opendevgoodsbuydialog)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:openDevGoodsBuyDialog(hostUin, 0, 0)
```

### `OpenDevGoodsPage`

`GameVM.Player:OpenDevGoodsPage(playerid, pagetype, pagetitle)`

- **参数**：
  - `playerid`: `number` — 玩家Uin
  - `pagetype`: `number` — 页面枚举值(MiniShopPage) MiniShopPage；取值见[枚举参考 · `MiniShopPage`](../../ugc/enums.md#cmpenv-minishoppage)（共 7 项，如 `MiniShopPage.Item`）
  - `pagetitle`: `string` — 页面标题
- **返回值**（参考 UGC 上层接口）：
  - `ret`: `boolean` — 是否成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：打开开发者商店页一级页面（仅开发者可用） （来源：官方 Wiki）。*（来源：UGC 官方接口 `Player.OpenDevGoodsPage` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.player.OpenDevGoodsPage`。
- **对应 UGC 接口**：`ServiceEnv.Player:OpenDevGoodsPage` —— 见 [`Player`](../../ugc/modules/Player.md#opendevgoodspage)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:OpenDevGoodsPage(hostUin, 0, 0)
```

### `openDevGoodsSkin`

`GameVM.Player:openDevGoodsSkin(playerid)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
- **返回值**（源码返回表达式）：`self.Mini.player.openDevGoodsSkin(playerid, _G.CurEventParam.msgStr)`
- **说明**：打开DevGoods皮肤。*（来源：由方法名与源码调用推断）*
- **实现**：源码中调用 `self.Mini.player.openDevGoodsSkin`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:openDevGoodsSkin(hostUin)
```

### `openDevGoodsSkinBuyDialog`

`GameVM.Player:openDevGoodsSkinBuyDialog(playerid, skin, desc)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `skin`: `string` — 参数（按实际语义填写）
  - `desc`: `string` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`ErrorCode.FAILED`；`self.Mini.player.openDevGoodsSkinBuyDialog(playerid, skin, desc)`
- **说明**：打开DevGoods皮肤BuyDialog。*（来源：由方法名与源码调用推断）*
- **实现**：源码中调用 `self.Mini.player.openDevGoodsSkinBuyDialog`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:openDevGoodsSkinBuyDialog(hostUin, "test", "test")
```

### `openDevGoodsSkinDetail`

`GameVM.Player:openDevGoodsSkinDetail(playerid, skin)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `skin`: `string` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`self.Mini.player.openDevGoodsSkinDetail(playerid, skin, _G.CurEventParam.msgStr)`
- **说明**：打开DevGoods皮肤Detail。*（来源：由方法名与源码调用推断）*
- **实现**：源码中调用 `self.Mini.player.openDevGoodsSkinDetail`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:openDevGoodsSkinDetail(hostUin, "test")
```

### `openDevStore`

`GameVM.Player:openDevStore(objid)`

- **参数**：
  - `objid`: `number` — 玩家Uin
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：打开开发者商店。*（来源：GameVMConfig 底层 SS 接口定义（`player.openDevStore`））*
- **实现**：源码中调用 `self.Mini.player.openDevStore`。
- **对应 UGC 接口**：`ServiceEnv.Player:OpenDevStore` —— 见 [`Player`](../../ugc/modules/Player.md#opendevstore)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:openDevStore(hostUin)
```

### `openDevStoreNew`

`GameVM.Player:openDevStoreNew(objid)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：打开开发者商店新接口。*（来源：GameVMConfig 底层 SS 接口定义（`player.openDevStoreNew`））*
- **实现**：源码中调用 `self.Mini.player.openDevStoreNew`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:openDevStoreNew(hostUin)
```

### `openDevStoreTab`

`GameVM.Player:openDevStoreTab(objid, page, name)`

- **参数**：
  - `objid`: `number` — 玩家Uin
  - `page`: `string` — 分类页码
  - `name`: `string` — 分类名称
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：打开开发者商店的指定分类。*（来源：GameVMConfig 底层 SS 接口定义（`player.openDevStoreTab`））*
- **实现**：源码中调用 `self.Mini.player.openDevStoreTab`。
- **对应 UGC 接口**：`ServiceEnv.Player:OpenDevStoreTab` —— 见 [`Player`](../../ugc/modules/Player.md#opendevstoretab)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:openDevStoreTab(hostUin, 0, "test")
```

### `OpenInviteBulletBox`

`GameVM.Player:OpenInviteBulletBox(playerid)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
- **返回值**（源码返回表达式）：`self.Mini.player.OpenInviteBulletBox(playerid)`
- **说明**：打开InviteBulletBox。*（来源：由方法名与源码调用推断）*
- **实现**：源码中调用 `self.Mini.player.OpenInviteBulletBox`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:OpenInviteBulletBox(hostUin)
```

### `OpenMapInteractionView`

`GameVM.Player:OpenMapInteractionView(playerid, code)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `code`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`GameVM.Player:OpenMapInteractionView(playerid, code) == ErrorCode.OK`
- **说明**：打开地图InteractionView。*（来源：由方法名与源码调用推断）*
- **实现**：源码中调用 `GameVM.Player:OpenMapInteractionView`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:OpenMapInteractionView(hostUin, 0)
```

### `OpenPolaroidView`

`GameVM.Player:OpenPolaroidView(playerid, bhidepto)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `bhidepto`: `any` — 参数（按实际语义填写）
- **返回值**（源码返回表达式）：`self.Mini.player.OpenPolaroidView(playerid, bhidepto)`
- **说明**：打开PolaroidView。*（来源：由方法名与源码调用推断）*
- **实现**：源码中调用 `self.Mini.player.OpenPolaroidView`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:OpenPolaroidView(hostUin, 0)
```

### `OpenShopGiveGiftView`

`GameVM.Player:OpenShopGiveGiftView(playerid, objid)`

- **参数**：
  - `playerid`: `number` — 对象id(迷你号/实体id)
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
- **返回值**（参考 UGC 上层接口）：
  - `result`: `boolean` — 返回创建出的商店礼物视角（失败为 nil）
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：打开好友赠礼界面（`FriendGiftDataMgr:OpenGiftUI`）`giveuin` 为受赠玩家 Uin（默认 0）返回布尔值。*（来源：UGC 官方接口 `Player.OpenShopGiveGiftView` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.player.OpenShopGiveGiftView`。
- **对应 UGC 接口**：`ServiceEnv.Player:OpenShopGiveGiftView` —— 见 [`Player`](../../ugc/modules/Player.md#openshopgivegiftview)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, result = GameVM.Player:OpenShopGiveGiftView(hostUin, hostUin)
print(ret, result)
```

### `OpenShopSkinBuyDialog`

`GameVM.Player:OpenShopSkinBuyDialog(playerid, objid)`

- **参数**：
  - `playerid`: `number` — 对象id(迷你号/实体id)
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
- **返回值**（参考 UGC 上层接口）：
  - `result`: `boolean` — 返回创建出的商店皮肤对话框（失败为 nil）
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：打开皮肤购买弹框`skins` 传单个皮肤 ID(number) 时按单皮肤购买；传表时支持 `skins`/`horse` 键的皮肤/坐骑列表返回布尔值。*（来源：UGC 官方接口 `Player.OpenShopSkinBuyDialog` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.player.OpenShopSkinBuyDialog`。
- **对应 UGC 接口**：`ServiceEnv.Player:OpenShopSkinBuyDialog` —— 见 [`Player`](../../ugc/modules/Player.md#openshopskinbuydialog)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, result = GameVM.Player:OpenShopSkinBuyDialog(hostUin, hostUin)
print(ret, result)
```

### `OpenShopTryOnView`

`GameVM.Player:OpenShopTryOnView(playerid)`

- **参数**：
  - `playerid`: `number` — 对象id(迷你号/实体id)
- **返回值**（参考 UGC 上层接口）：
  - `result`: `boolean` — 返回创建出的商店On视角（失败为 nil）
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：打开商店「试穿」界面（`MapStoreInterface:OpenShopTryUI`）返回布尔值。*（来源：UGC 官方接口 `Player.OpenShopTryOnView` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.player.OpenShopTryOnView`。
- **对应 UGC 接口**：`ServiceEnv.Player:OpenShopTryOnView` —— 见 [`Player`](../../ugc/modules/Player.md#openshoptryonview)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, result = GameVM.Player:OpenShopTryOnView(hostUin)
print(ret, result)
```

### `openUIView`

`GameVM.Player:openUIView(objid, uiname, effectid, time)`

- **参数**：
  - `objid`: `number` — 玩家Uin
  - `uiname`: `number` — 自定义UIID
  - `effectid`: `number / nil` — 动作ID(可缺省)
  - `time`: `number / nil` — 动画时间(可缺省)
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：打开一个UI界面 如工具箱。*（来源：GameVMConfig 底层 SS 接口定义（`player.openUIView`））*
- **实现**：源码中调用 `self.Mini.player.openUIView`。
- **对应 UGC 接口**：`ServiceEnv.Player:OpenUIView` —— 见 [`Player`](../../ugc/modules/Player.md#openuiview)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:openUIView(hostUin, 0, 0, 0)
```

### `openVideoUrl`

`GameVM.Player:openVideoUrl(objid, url, data)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `url`: `string` — 参数（按实际语义填写）
  - `data`: `table` — 数据表
- **返回值**（源码返回表达式）：`self.Mini.player.openVideoUrl(objid, url, data)`
- **说明**：打开VideoUrl。*（来源：由方法名与源码调用推断）*
- **实现**：源码中调用 `self.Mini.player.openVideoUrl`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:openVideoUrl(hostUin, "test", {})
```

### `operateQQMusic`

`GameVM.Player:operateQQMusic(operate, playerid)`

- **参数**：
  - `operate`: `enum` — 参数（按实际语义填写）
  - `playerid`: `number` — 玩家 Uin
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：暂停/恢复/停止玩家的QQ音乐。*（来源：GameVMConfig 底层 SS 接口定义（`player.operateQQMusic`））*
- **实现**：源码中调用 `self.Mini.player.operateQQMusic`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:operateQQMusic(0, hostUin)
```

### `playAct`

`GameVM.Player:playAct(objid, actid)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `actid`: `number` — ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：玩家播放动画。*（来源：GameVMConfig 底层 SS 接口定义（`player.playAct`））*
- **实现**：源码中调用 `self.Mini.player.playAct`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:playAct(hostUin, 0)
```

### `PlayActInHand`

`GameVM.Player:PlayActInHand(playerid, animid, playmode)`

- **参数**：
  - `playerid`: `number` — 对象id(迷你号/实体id)
  - `animid`: `number` — 动作ID
  - `playmode`: `number` — 播放模式；取值见[枚举参考 · `AnimMode`](../../ugc/enums.md#cmpenv-animmode)（共 4 项，如 `AnimMode.Loop`）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：手持道具播放动作。*（来源：GameVMConfig 底层 SS 接口定义（`player.PlayActInHand`））*
- **实现**：源码中调用 `self.Mini.player.PlayActInHand`。
- **对应 UGC 接口**：`ServiceEnv.Player:PlayActInHand` —— 见 [`Player`](../../ugc/modules/Player.md#playactinhand)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:PlayActInHand(hostUin, 0, 0)
```

### `playAdvertising`

`GameVM.Player:playAdvertising(objid, adname, eventname, eventparams)`

- **参数**：
  - `objid`: `number` — 玩家Uin
  - `adname`: `string` — 广告名称
  - `eventname`: `string` — 事件名
  - `eventparams`: `table` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：播放广告(可配置回调事件)。*（来源：GameVMConfig 底层 SS 接口定义（`player.playAdvertising`））*
- **实现**：源码中调用 `self.Mini.player.playAdvertising`。
- **对应 UGC 接口**：`ServiceEnv.Player:PlayAdvertising` —— 见 [`Player`](../../ugc/modules/Player.md#playadvertising)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:playAdvertising(hostUin, 0, "Game.Start", {})
```

### `playAdvertisingCallback`

`GameVM.Player:playAdvertisingCallback(objid, adname, callback)`

- **参数**：
  - `objid`: `number` — 对象id(迷你号/实体id)
  - `adname`: `string` — 名称
  - `callback`: `function` — 回调函数
- **返回值**（参考 UGC 上层接口）：
  - `result`: `boolean/number/table` — 返回操作结果（true 表示成功，false 表示失败）
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：播放广告并在结束后执行 `callback` 回调（内部注册一次性 Task）返回请求结果。*（来源：UGC 官方接口 `Player.PlayAdvertisingCallback` 的说明（参考））*
- **实现**：源码中调用 `GameVM.Task:createTaskName`。
- **对应 UGC 接口**：`ServiceEnv.Player:PlayAdvertisingCallback` —— 见 [`Player`](../../ugc/modules/Player.md#playadvertisingcallback)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
local ret, result = GameVM.Player:playAdvertisingCallback(hostUin, 0, function(...) end)
print(ret, result)
```

### `playAdvertisingTask`

`GameVM.Player:playAdvertisingTask(objid, adname, taskname)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `adname`: `string` — 参数（按实际语义填写）
  - `taskname`: `string` — 任务名
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：玩家播放广告(异步)(回调任务)。*（来源：GameVMConfig 底层 SS 接口定义（`player.playAdvertisingTask`））*
- **实现**：源码中调用 `self.Mini.player.playAdvertisingTask`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:playAdvertisingTask(hostUin, 0, "test")
```

### `playMusic`

`GameVM.Player:playMusic(objid, musicId, volume, pitch, isLoop)`

- **参数**：
  - `objid`: `number` — 玩家Uin
  - `musicId`: `string` — 声音ID
  - `volume`: `number` — 音量
  - `pitch`: `number` — 音调
  - `isLoop`: `boolean` — 是否循环
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：对玩家播放背景音乐。*（来源：GameVMConfig 底层 SS 接口定义（`player.playMusic`））*
- **实现**：源码中调用 `self.Mini.player.playMusic`。
- **对应 UGC 接口**：`ServiceEnv.Player:PlayMusic` —— 见 [`Player`](../../ugc/modules/Player.md#playmusic)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:playMusic(hostUin, 0, 0, 0, true)
```

### `playQQMusic`

`GameVM.Player:playQQMusic(playerid, musicId, volume, isLoop)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `musicId`: `number` — ID
  - `volume`: `number` — 参数（按实际语义填写）
  - `isLoop`: `boolean` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：玩家播放qq音乐。*（来源：GameVMConfig 底层 SS 接口定义（`player.playQQMusic`））*
- **实现**：源码中调用 `self.Mini.player.playQQMusic`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:playQQMusic(hostUin, 0, 0, true)
```

### `removeBackpackItem`

`GameVM.Player:removeBackpackItem(objid, itemid, num)`

- **参数**：
  - `objid`: `number` — 对象id(迷你号/实体id)
  - `itemid`: `number/string` — 道具类型ID，或道具资源ID字符串
  - `num`: `number` — 数量
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：移走背包里的物品。*（来源：GameVMConfig 底层 SS 接口定义（`player.removeBackpackItem`））*
- **实现**：源码中调用 `self.Mini.player.removeBackpackItem`。
- **对应 UGC 接口**：`ServiceEnv.Player:RemoveBackpackItem` —— 见 [`Player`](../../ugc/modules/Player.md#removebackpackitem)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:removeBackpackItem(hostUin, 0, 0)
```

### `ReportOfficeActivateData`

`GameVM.Player:ReportOfficeActivateData(playerid, eventid, ...)`

- **参数**：
  - `playerid`: `number` — 玩家 Uin
  - `eventid`: `number` — 事件ID（须 ≥ 100000）
  - `...`: `any` — 额外的不定参数
- **返回值**（参考 UGC 上层接口）：
  - `result`: `boolean` — 是否成功上报；uin/eventid 非 number 或 eventid < 100000 时返回 false
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：上报活动开启数据调用 `GeneralKfzTaskReported(uin, eventid, ...)` 上报开服/活动数据；要求 `uin`、`eventid` 均为 number 且 `eventid >= 100000`，否则返回 false。*（来源：UGC 官方接口 `OfficeUtils.ReportOfficeActivateData` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.player.ReportOfficeActivateData`。
- **对应 UGC 接口**：`ServiceEnv.OfficeUtils:ReportOfficeActivateData` —— 见 [`OfficeUtils`](../../ugc/modules/OfficeUtils.md#reportofficeactivatedata)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
-- `...` 按需传入额外参数
local ret, result = GameVM.Player:ReportOfficeActivateData(hostUin, 0)
print(ret, result)
```

### `ResetCameraAttr`

`GameVM.Player:ResetCameraAttr(playerid)`

- **参数**：
  - `playerid`: `number` — 玩家Uin
- **返回值**（参考 UGC 上层接口）：
  - `ret`: `boolean` — 是否成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：重置玩家摄像机到默认状态 （来源：官方 Wiki）。*（来源：UGC 官方接口 `Player.ResetCameraAttr` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.player.ResetCameraAttr`。
- **对应 UGC 接口**：`ServiceEnv.Player:ResetCameraAttr` —— 见 [`Player`](../../ugc/modules/Player.md#resetcameraattr)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:ResetCameraAttr(hostUin)
```

### `reviveToPos`

`GameVM.Player:reviveToPos(objid, x, y, z)`

- **参数**：
  - `objid`: `number` — 玩家Uin
  - `x`: `number / table` — 方块坐标x或坐标表{x=方块坐标x,y=方块坐标y,z=方块坐标z}
  - `y`: `number / nil` — 方块坐标y
  - `z`: `number / nil` — 方块坐标z
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：复活玩家到指定点。*（来源：GameVMConfig 底层 SS 接口定义（`player.reviveToPos`））*
- **实现**：源码中调用 `self.Mini.player.reviveToPos`。
- **对应 UGC 接口**：`ServiceEnv.Player:ReviveToPos` —— 见 [`Player`](../../ugc/modules/Player.md#revivetopos)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:reviveToPos(hostUin, 0, 64, 0)
```

### `rotateCamera`

`GameVM.Player:rotateCamera(objid, yaw, pitch)`

- **参数**：
  - `objid`: `number` — 玩家Uin
  - `yaw`: `number` — 视角偏航角
  - `pitch`: `number` — 视角俯仰角
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：旋转玩家镜头。*（来源：GameVMConfig 底层 SS 接口定义（`player.rotateCamera`））*
- **实现**：源码中调用 `self.Mini.player.rotateCamera`。
- **对应 UGC 接口**：`ServiceEnv.Player:RotateCamera` —— 见 [`Player`](../../ugc/modules/Player.md#rotatecamera)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:rotateCamera(hostUin, 0, 0)
```

### `SendFriendApply`

`GameVM.Player:SendFriendApply(playerid, playerid2)`

- **参数**：
  - `playerid`: `number` — 玩家Uin
  - `playerid2`: `number` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：发送好友请求。*（来源：GameVMConfig 底层 SS 接口定义（`player.SendFriendApply`））*
- **实现**：源码中调用 `self.Mini.player.SendFriendApply`。
- **对应 UGC 接口**：`ServiceEnv.Player:SendFriendApply` —— 见 [`Player`](../../ugc/modules/Player.md#sendfriendapply)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:SendFriendApply(hostUin, 0)
```

### `setActionAttrState`

`GameVM.Player:setActionAttrState(objid, actionattr, switch)`

- **参数**：
  - `objid`: `number` — 对象id(迷你号/实体id)
  - `actionattr`: `number` — 动作属性类型；取值见[枚举参考 · `PlayerAttr`](../../ugc/enums.md#cmpenv-playerattr)（共 57 项，如 `PlayerAttr.EnableMove`）
  - `switch`: `boolean` — 开关（true 开启）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置玩家特殊属性的状态（例如可移动、可攻击等）。*（来源：GameVMConfig 底层 SS 接口定义（`player.setActionAttrState`））*
- **实现**：源码中调用 `self.Mini.player.setActionAttrState`。
- **对应 UGC 接口**：`ServiceEnv.Player:SetActionAttrState` —— 见 [`Player`](../../ugc/modules/Player.md#setactionattrstate)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:setActionAttrState(hostUin, 0, 0)
```

### `setAttr`

`GameVM.Player:setAttr(objid, attrtype, val)`

- **参数**：
  - `objid`: `number` — 对象id(迷你号/实体id)
  - `attrtype`: `number` — 类型/枚举；取值见[枚举参考 · `PlayerAttr`](../../ugc/enums.md#cmpenv-playerattr)（共 57 项，如 `PlayerAttr.EnableMove`）
  - `val`: `any` — 值
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置玩家属性。*（来源：GameVMConfig 底层 SS 接口定义（`player.setAtt`））*
- **实现**：源码中调用 `self.Mini.player.setAtt`。
- **对应 UGC 接口**：`ServiceEnv.Player:SetAttr` —— 见 [`Player`](../../ugc/modules/Player.md#setattr)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:setAttr(hostUin, 0, 0)
```

### `SetCameraAttrState`

`GameVM.Player:SetCameraAttrState(playerid, attr, enable)`

- **参数**：
  - `playerid`: `number` — 玩家Uin
  - `attr`: `number` — 摄像机属性(CameraModel) CameraModel；取值见[枚举参考 · `CameraModel`](../../ugc/enums.md#cmpenv-cameramodel)（共 5 项，如 `CameraModel.MoveFollow`）
  - `enable`: `boolean` — 是否启用
- **返回值**（参考 UGC 上层接口）：
  - `ret`: `boolean` — 是否成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：设置玩家摄像机属性开关 （来源：官方 Wiki）。*（来源：UGC 官方接口 `Player.SetCameraAttrState` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.player.SetCameraAttrState`。
- **对应 UGC 接口**：`ServiceEnv.Player:SetCameraAttrState` —— 见 [`Player`](../../ugc/modules/Player.md#setcameraattrstate)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:SetCameraAttrState(hostUin, 0, true)
```

### `SetCameraFovTransformBy`

`GameVM.Player:SetCameraFovTransformBy(playerid, value, animid, time)`

- **参数**：
  - `playerid`: `number` — 玩家Uin
  - `value`: `number` — 数值
  - `animid`: `number` — 缓动枚举(Easing) Easing；取值见[枚举参考 · `Easing`](../../ugc/enums.md#cmpenv-easing)（共 33 项，如 `Easing.Linear`）
  - `time`: `number` — 动画时长
- **返回值**（参考 UGC 上层接口）：
  - `ret`: `boolean` — 是否成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：在当前视野（FOV）基础上再增减一段，平滑过渡；传入的是相对变化量，不是要设成的最终FOV （来源：官方 Wiki）。*（来源：UGC 官方接口 `Player.SetCameraFovTransformBy` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.player.SetCameraFovTransformBy`。
- **对应 UGC 接口**：`ServiceEnv.Player:SetCameraFovTransformBy` —— 见 [`Player`](../../ugc/modules/Player.md#setcamerafovtransformby)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:SetCameraFovTransformBy(hostUin, 0, 0, 0)
```

### `SetCameraFovTransformTo`

`GameVM.Player:SetCameraFovTransformTo(playerid, value, animid, time)`

- **参数**：
  - `playerid`: `number` — 玩家Uin
  - `value`: `number` — 数值
  - `animid`: `number` — 缓动枚举(Easing) Easing；取值见[枚举参考 · `Easing`](../../ugc/enums.md#cmpenv-easing)（共 33 项，如 `Easing.Linear`）
  - `time`: `number` — 动画时长
- **返回值**（参考 UGC 上层接口）：
  - `ret`: `boolean` — 是否成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：让玩家摄像机插值调整到指定FOV （来源：官方 Wiki）。*（来源：UGC 官方接口 `Player.SetCameraFovTransformTo` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.player.SetCameraFovTransformTo`。
- **对应 UGC 接口**：`ServiceEnv.Player:SetCameraFovTransformTo` —— 见 [`Player`](../../ugc/modules/Player.md#setcamerafovtransformto)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:SetCameraFovTransformTo(hostUin, 0, 0, 0)
```

### `SetCameraMountObj`

`GameVM.Player:SetCameraMountObj(playerid, objid)`

- **参数**：
  - `playerid`: `number` — 玩家Uin
  - `objid`: `number` — 挂载对象ID
- **返回值**（参考 UGC 上层接口）：
  - `ret`: `boolean` — 是否成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：将玩家摄像机挂载到指定对象 （来源：官方 Wiki）。*（来源：UGC 官方接口 `Player.SetCameraMountObj` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.player.SetCameraMountObj`。
- **对应 UGC 接口**：`ServiceEnv.Player:SetCameraMountObj` —— 见 [`Player`](../../ugc/modules/Player.md#setcameramountobj)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:SetCameraMountObj(hostUin, hostUin)
```

### `SetCameraMountPos`

`GameVM.Player:SetCameraMountPos(playerid, pos)`

- **参数**：
  - `playerid`: `number` — 玩家Uin
  - `pos`: `table` — 挂载位置坐标
- **返回值**（参考 UGC 上层接口）：
  - `ret`: `boolean` — 是否成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：将玩家摄像机挂载到指定位置 （来源：官方 Wiki）。*（来源：UGC 官方接口 `Player.SetCameraMountPos` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.player.SetCameraMountPos`。
- **对应 UGC 接口**：`ServiceEnv.Player:SetCameraMountPos` —— 见 [`Player`](../../ugc/modules/Player.md#setcameramountpos)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:SetCameraMountPos(hostUin, {x = 0, y = 64, z = 0})
```

### `SetCameraPosTransformBy`

`GameVM.Player:SetCameraPosTransformBy(playerid, vec, animid, time)`

- **参数**：
  - `playerid`: `number` — 玩家Uin
  - `vec`: `table` — 相对当前位置的偏移量
  - `animid`: `number` — 缓动枚举(Easing) Easing；取值见[枚举参考 · `Easing`](../../ugc/enums.md#cmpenv-easing)（共 33 项，如 `Easing.Linear`）
  - `time`: `number` — 动画时长
- **返回值**（参考 UGC 上层接口）：
  - `ret`: `boolean` — 是否成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：在当前相机位置基础上再移动一段距离，镜头会平滑跟过去；传入的是相对偏移，不是地图上的目标点坐标 （来源：官方 Wiki）。*（来源：UGC 官方接口 `Player.SetCameraPosTransformBy` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.player.SetCameraPosTransformBy`。
- **对应 UGC 接口**：`ServiceEnv.Player:SetCameraPosTransformBy` —— 见 [`Player`](../../ugc/modules/Player.md#setcamerapostransformby)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:SetCameraPosTransformBy(hostUin, 0, 0, 0)
```

### `SetCameraPosTransformTo`

`GameVM.Player:SetCameraPosTransformTo(playerid, vec, animid, time)`

- **参数**：
  - `playerid`: `number` — 玩家Uin
  - `vec`: `table` — 位置坐标（单位：方块）
  - `animid`: `number` — 缓动枚举(Easing) Easing；取值见[枚举参考 · `Easing`](../../ugc/enums.md#cmpenv-easing)（共 33 项，如 `Easing.Linear`）
  - `time`: `number` — 动画时长
- **返回值**（参考 UGC 上层接口）：
  - `ret`: `boolean` — 是否成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：让玩家摄像机插值移动到指定位置 （来源：官方 Wiki）。*（来源：UGC 官方接口 `Player.SetCameraPosTransformTo` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.player.SetCameraPosTransformTo`。
- **对应 UGC 接口**：`ServiceEnv.Player:SetCameraPosTransformTo` —— 见 [`Player`](../../ugc/modules/Player.md#setcamerapostransformto)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:SetCameraPosTransformTo(hostUin, 0, 0, 0)
```

### `SetCameraRotMode`

`GameVM.Player:SetCameraRotMode(playerid, attr)`

- **参数**：
  - `playerid`: `number` — 玩家Uin
  - `attr`: `number` — 摄像机旋转模式(CameraRotate) CameraRotate；取值见[枚举参考 · `CameraRotate`](../../ugc/enums.md#cmpenv-camerarotate)（共 4 项，如 `CameraRotate.OnlyYaw`）
- **返回值**（参考 UGC 上层接口）：
  - `ret`: `boolean` — 是否成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：设置玩家摄像机旋转模式 （来源：官方 Wiki）。*（来源：UGC 官方接口 `Player.SetCameraRotMode` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.player.SetCameraRotMode`。
- **对应 UGC 接口**：`ServiceEnv.Player:SetCameraRotMode` —— 见 [`Player`](../../ugc/modules/Player.md#setcamerarotmode)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:SetCameraRotMode(hostUin, 0)
```

### `SetCameraRotTransformBy`

`GameVM.Player:SetCameraRotTransformBy(playerid, vec, animid, time)`

- **参数**：
  - `playerid`: `number` — 玩家Uin
  - `vec`: `table` — 相对角度
  - `animid`: `number` — 缓动枚举(Easing) Easing；取值见[枚举参考 · `Easing`](../../ugc/enums.md#cmpenv-easing)（共 33 项，如 `Easing.Linear`）
  - `time`: `number` — 动画时长
- **返回值**（参考 UGC 上层接口）：
  - `ret`: `boolean` — 是否成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：让玩家摄像机按相对角度进行插值旋转 （来源：官方 Wiki）。*（来源：UGC 官方接口 `Player.SetCameraRotTransformBy` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.player.SetCameraRotTransformBy`。
- **对应 UGC 接口**：`ServiceEnv.Player:SetCameraRotTransformBy` —— 见 [`Player`](../../ugc/modules/Player.md#setcamerarottransformby)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:SetCameraRotTransformBy(hostUin, 0, 0, 0)
```

### `SetCameraRotTransformTo`

`GameVM.Player:SetCameraRotTransformTo(playerid, vec, animid, time)`

- **参数**：
  - `playerid`: `number` — 玩家Uin
  - `vec`: `table` — 角度坐标
  - `animid`: `number` — 缓动枚举(Easing) Easing；取值见[枚举参考 · `Easing`](../../ugc/enums.md#cmpenv-easing)（共 33 项，如 `Easing.Linear`）
  - `time`: `number` — 动画时长
- **返回值**（参考 UGC 上层接口）：
  - `ret`: `boolean` — 是否成功
  - GameVM 原生层通常在返回值前多带一个 `ret`（`ErrorCode`）；判断类接口一般只返回 `ret`（0 成立）。
- **说明**：让玩家摄像机插值旋转到指定角度 （来源：官方 Wiki）。*（来源：UGC 官方接口 `Player.SetCameraRotTransformTo` 的说明（参考））*
- **实现**：源码中调用 `self.Mini.player.SetCameraRotTransformTo`。
- **对应 UGC 接口**：`ServiceEnv.Player:SetCameraRotTransformTo` —— 见 [`Player`](../../ugc/modules/Player.md#setcamerarottransformto)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:SetCameraRotTransformTo(hostUin, 0, 0, 0)
```

### `setCheckBoxScale`

`GameVM.Player:setCheckBoxScale(objid, range)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `range`: `number` — 参数（按实际语义填写）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置玩家碰撞盒大小缩放。*（来源：GameVMConfig 底层 SS 接口定义（`player.setCheckBoxScale`））*
- **实现**：源码中调用 `self.Mini.player.setCheckBoxScale`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:setCheckBoxScale(hostUin, {})
```

### `setFoodLevel`

`GameVM.Player:setFoodLevel(objid, foodLevel)`

- **参数**：
  - `objid`: `number` — 对象id(迷你号/实体id)
  - `foodLevel`: `number` — 数值参数
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置当前饱食度。*（来源：GameVMConfig 底层 SS 接口定义（`player.setFoodLevel`））*
- **实现**：源码中调用 `self.Mini.player.setFoodLevel`。
- **对应 UGC 接口**：`ServiceEnv.Player:SetFoodLevel` —— 见 [`Player`](../../ugc/modules/Player.md#setfoodlevel)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:setFoodLevel(hostUin, 0)
```

### `setGameRanking`

`GameVM.Player:setGameRanking(objid, rank)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `rank`: `number` — 排名
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：给玩家设置排行。*（来源：GameVMConfig 底层 SS 接口定义（`player.setGameRanking`））*
- **实现**：源码中调用 `self.Mini.player.setGameRanking`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:setGameRanking(hostUin, 0)
```

### `setGameResults`

`GameVM.Player:setGameResults(objid, result)`

- **参数**：
  - `objid`: `number` — 玩家Uin
  - `result`: `number` — 游戏结果（TeamResults） TeamResults；取值见[枚举参考 · `TeamResults`](../../ugc/enums.md#cmpenv-teamresults)（共 4 项，如 `TeamResults.Win`）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置玩家比赛结果。*（来源：GameVMConfig 底层 SS 接口定义（`player.setGameResults`））*
- **实现**：源码中调用 `self.Mini.player.setGameResults`。
- **对应 UGC 接口**：`ServiceEnv.Player:SetGameResults` —— 见 [`Player`](../../ugc/modules/Player.md#setgameresults)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:setGameResults(hostUin, 0)
```

### `setGameScore`

`GameVM.Player:setGameScore(objid, score)`

- **参数**：
  - `objid`: `number` — 对象id(迷你号/实体id)
  - `score`: `number` — 数值
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置玩家游戏分数。*（来源：GameVMConfig 底层 SS 接口定义（`player.setGameScore`））*
- **实现**：源码中调用 `self.Mini.player.setGameScore`。
- **对应 UGC 接口**：`ServiceEnv.Player:SetGameScore` —— 见 [`Player`](../../ugc/modules/Player.md#setgamescore)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:setGameScore(hostUin, 0)
```

### `setGameWin`

`GameVM.Player:setGameWin(objid)`

- **参数**：
  - `objid`: `number` — 玩家Uin
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：使玩家获得游戏胜利。*（来源：GameVMConfig 底层 SS 接口定义（`player.setGameWin`））*
- **实现**：源码中调用 `self.Mini.player.setGameWin`。
- **对应 UGC 接口**：`ServiceEnv.Player:SetGameWin` —— 见 [`Player`](../../ugc/modules/Player.md#setgamewin)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:setGameWin(hostUin)
```

### `setItemAttAction`

`GameVM.Player:setItemAttAction(objid, itemid, attrtype, switch)`

- **参数**：
  - `objid`: `number` — 玩家Uin
  - `itemid`: `number / string` — 道具ID或资源ID
  - `attrtype`: `number` — 参数（按实际语义填写）
  - `switch`: `boolean` — 是否开启
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置玩家道具设置属性。*（来源：GameVMConfig 底层 SS 接口定义（`player.setItemAttAction`））*
- **实现**：源码中调用 `self.Mini.player.setItemAttAction`。
- **对应 UGC 接口**：`ServiceEnv.Player:SetItemAttAction` —— 见 [`Player`](../../ugc/modules/Player.md#setitemattaction)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:setItemAttAction(hostUin, 0, 0, 0)
```

### `setMobileVibrate`

`GameVM.Player:setMobileVibrate(playerid, time, amplitude)`

- **参数**：
  - `playerid`: `number` — 玩家Uin
  - `time`: `number` — 震动时长(ms)
  - `amplitude`: `number` — 震动强度(1~255)
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：玩家手机震动。*（来源：GameVMConfig 底层 SS 接口定义（`player.setMobileVibrate`））*
- **实现**：源码中调用 `self.Mini.player.setMobileVibrate`。
- **对应 UGC 接口**：`ServiceEnv.Player:SetMobileVibrate` —— 见 [`Player`](../../ugc/modules/Player.md#setmobilevibrate)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:setMobileVibrate(hostUin, 0, 0)
```

### `setPosition`

`GameVM.Player:setPosition(objid, x, y, z)`

- **参数**：
  - `objid`: `number` — 对象 ID（玩家 Uin / 角色 ID）
  - `x`: `number` — X 坐标
  - `y`: `number` — Y 坐标
  - `z`: `number` — Z 坐标
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置player位置。*（来源：GameVMConfig 底层 SS 接口定义（`player.setPosition`））*
- **实现**：源码中调用 `self.Mini.player.setPosition`。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:setPosition(hostUin, 0, 64, 0)
```

### `setRevivePoint`

`GameVM.Player:setRevivePoint(objid, x, y, z)`

- **参数**：
  - `objid`: `number` — 玩家Uin
  - `x`: `number` — 方块坐标x
  - `y`: `number` — 方块坐标y
  - `z`: `number` — 方块坐标z
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：改变玩家复活点位置。*（来源：GameVMConfig 底层 SS 接口定义（`player.setRevivePoint`））*
- **实现**：源码中调用 `self.Mini.player.setRevivePoint`。
- **对应 UGC 接口**：`ServiceEnv.Player:SetRevivePoint` —— 见 [`Player`](../../ugc/modules/Player.md#setrevivepoint)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:setRevivePoint(hostUin, 0, 64, 0)
```

### `setSkillCD`

`GameVM.Player:setSkillCD(objid, itemid, cd)`

- **参数**：
  - `objid`: `number` — 玩家Uin
  - `itemid`: `number / string` — 道具类型或资源id
  - `cd`: `number` — 冷却时间
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置CD。*（来源：GameVMConfig 底层 SS 接口定义（`player.setSkillCD`））*
- **实现**：源码中调用 `self.Mini.player.setSkillCD`。
- **对应 UGC 接口**：`ServiceEnv.Player:SetSkillCD` —— 见 [`Player`](../../ugc/modules/Player.md#setskillcd)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:setSkillCD(hostUin, 0, 0)
```

### `setTeam`

`GameVM.Player:setTeam(objid, teamid, resetAttr)`

- **参数**：
  - `objid`: `number` — 对象id(迷你号/实体id)
  - `teamid`: `number` — 队伍ID；取值见[枚举参考 · `AbsoluteCampType`](../../ugc/enums.md#cmpenv-absolutecamptype)（共 12 项，如 `AbsoluteCampType.Noteam`）
  - `resetAttr`: `boolean` — 开关/是否(默认false)
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：设置玩家当前队伍。*（来源：GameVMConfig 底层 SS 接口定义（`player.setTeam`））*
- **实现**：源码中调用 `self.Mini.player.setTeam`。
- **对应 UGC 接口**：`ServiceEnv.Player:SetTeam` —— 见 [`Player`](../../ugc/modules/Player.md#setteam)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:setTeam(hostUin, 0, 0)
```

### `shakeCamera`

`GameVM.Player:shakeCamera(objid, duration, power)`

- **参数**：
  - `objid`: `number` — 玩家Uin
  - `duration`: `number` — 持续时间
  - `power`: `number` — 强度（1~1000）
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：抖动玩家镜头。*（来源：GameVMConfig 底层 SS 接口定义（`player.shakeCamera`））*
- **实现**：源码中调用 `self.Mini.player.shakeCamera`。
- **对应 UGC 接口**：`ServiceEnv.Player:ShakeCamera` —— 见 [`Player`](../../ugc/modules/Player.md#shakecamera)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:shakeCamera(hostUin, 0, 0)
```

### `StandReportEvent`

`GameVM.Player:StandReportEvent(playerid, eventstr)`

- **参数**：
  - `playerid`: `number` — 玩家Uin
  - `eventstr`: `string` — 事件名称
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：玩家自定义埋点数据上报。*（来源：GameVMConfig 底层 SS 接口定义（`player.StandReportEvent`））*
- **实现**：源码中调用 `self.Mini.player.StandReportEvent`。
- **对应 UGC 接口**：`ServiceEnv.Player:StandReportEvent` —— 见 [`Player`](../../ugc/modules/Player.md#standreportevent)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:StandReportEvent(hostUin, 0)
```

### `stopMusic`

`GameVM.Player:stopMusic(objid, musicId)`

- **参数**：
  - `objid`: `number` — 玩家Uin
  - `musicId`: `string` — 声音ID
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：停止播放玩家背景音乐。*（来源：GameVMConfig 底层 SS 接口定义（`player.stopMusic`））*
- **实现**：源码中调用 `self.Mini.player.stopMusic`。
- **对应 UGC 接口**：`ServiceEnv.Player:StopMusic` —— 见 [`Player`](../../ugc/modules/Player.md#stopmusic)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:stopMusic(hostUin, 0)
```

### `stopShakeCamera`

`GameVM.Player:stopShakeCamera(objid)`

- **参数**：
  - `objid`: `number` — 玩家Uin
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：停止抖动玩家镜头。*（来源：GameVMConfig 底层 SS 接口定义（`player.stopShakeCamera`））*
- **实现**：源码中调用 `self.Mini.player.stopShakeCamera`。
- **对应 UGC 接口**：`ServiceEnv.Player:StopShakeCamera` —— 见 [`Player`](../../ugc/modules/Player.md#stopshakecamera)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:stopShakeCamera(hostUin)
```

### `teleportHome`

`GameVM.Player:teleportHome(objid)`

- **参数**：
  - `objid`: `number` — 对象id(迷你号/实体id)
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：传送到出生点。*（来源：GameVMConfig 底层 SS 接口定义（`player.teleportHome`））*
- **实现**：源码中调用 `self.Mini.player.teleportHome`。
- **对应 UGC 接口**：`ServiceEnv.Player:TeleportHome` —— 见 [`Player`](../../ugc/modules/Player.md#teleporthome)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:teleportHome(hostUin)
```

### `useItem`

`GameVM.Player:useItem(objid, itemid, status, onshift)`

- **参数**：
  - `objid`: `number` — 对象id(迷你号/实体id)
  - `itemid`: `number/string` — 道具类型ID，或道具资源ID字符串
  - `status`: `number` — 使用状态
  - `onshift`: `boolean` — 是否处于潜行（按住 Shift）状态
- **返回值**：`ErrorCode.OK`（底层 SS 接口返回值；`ret == ErrorCode.OK`（0）表示成功）
- **说明**：使玩家使用当前道具。*（来源：GameVMConfig 底层 SS 接口定义（`player.useItem`））*
- **实现**：源码中调用 `self.Mini.player.useItem`。
- **对应 UGC 接口**：`ServiceEnv.Player:UseItem` —— 见 [`Player`](../../ugc/modules/Player.md#useitem)。

- **示例**：

```lua
local hostUin = ServiceEnv.Player:GetHostUin()
GameVM.Player:useItem(hostUin, 0, 0, 0)
```

