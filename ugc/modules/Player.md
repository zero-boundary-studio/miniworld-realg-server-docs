# Player 玩家管理接口

> **realG 环境调用方式**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。
> 在 realG 中，请把调用前缀 `Player:` 替换为 `ServiceEnv.Player:`（推荐，带框架包装与限频/日志）；也可用未包装的 `Service.Player:`。
> 方法签名末尾的参数列表、返回值、说明与示例均保持官方 UGC 环境写法，参数语义不变。

---


> 本页方法**签名以 3.0 引擎源码 `services/Player.lua` 为准**；**说明优先采用官方 Wiki**，官方未收录的接口由源码推断生成。
> **调用前缀**：`Player` （即源码中的 `local Player = {}` 类）。
> 说明来源约定：标注「（来源：官方 Wiki）」的为官方文档原文；标注「由源码推断」的为基于引擎源码的推断，请以游戏内实际表现为准。

本类共提取 **190** 个公开方法（其中 **71** 个有官方 Wiki 说明）。

> API 可用性（DevApiCfg）：可调用 **99** ｜ 🔒 仅 services **90** ｜ 🚫 未登记 **1**。
> 调用限制（DevApiCfg）：🔐 白名单 **20** ｜ ⏱ 限频 **6** ｜ 🔁 同步参数/重发 **0**（逐条写在每个接口的「调用限制」里）。
> 标记说明：**无标记** = 登记于 `devServices`，组件脚本可直接调用；🔒 = 仅在 `services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）；🚫 = `services` / `devServices` 均未登记；🔐 = 带 `[DevApiRType.WhiteList]` 白名单限制（需命中白名单才可调用）；⏱ = 带 `TimeLimit` / `Uin_TimeLimit` 限频。标记可叠加，如 `🔒🔐`、`🔐⏱`。

## 方法列表

| 方法 | 简介 |
| --- | --- |
| [CheckActionAttrState](#checkactionattrstate) | 💡 检测指定玩家的某个动作属性是否处于开启状态 |
| [SetActionAttrState](#setactionattrstate) 🔒 | 💡 开启/关闭指定玩家的某个动作属性（actionattr 为动作属性类型，switch 为开关） |
| [GetAimDir](#getaimdir) | 📘 获取玩家准心方向单位向量 |
| [GetAimPos](#getaimpos) | 📘 获取玩家准心射线命中点位置 |
| [GetAttr](#getattr) 🔒 | 💡 获取指定玩家的属性值（按属性类型 attrtype） |
| [SetAttr](#setattr) 🔒 | 💡 设置指定玩家的属性值（按属性类型 attrtype） |
| [GetBaseApi](#getbaseapi) 🚫 | 💡 获取底层玩家 API 对象（C++ 侧 playerApi，class.Player.new()） |
| [GetBlockAtlasInfo](#getblockatlasinfo) 🔐 | 💡 获取指定玩家的方块图鉴（图鉴/Pokedex）信息 |
| [GetBuyItemRecoder](#getbuyitemrecoder) 🔒 | 💡 获取道具记录 |
| [SetCameraAttrState](#setcameraattrstate) | 📘 设置玩家摄像机属性开关 |
| [SetCameraFovTransformBy](#setcamerafovtransformby) | 📘 在当前视野（FOV）基础上再增减一段，平滑过渡；传入的是相对变化量，不是要设成的 |
| [SetCameraFovTransformTo](#setcamerafovtransformto) | 📘 让玩家摄像机插值调整到指定FOV |
| [SetCameraLerpSpeed](#setcameralerpspeed) 🔒 | 💡 设置玩家摄像机的插值速度（lerpspeed） |
| [SetCameraMountObj](#setcameramountobj) | 📘 将玩家摄像机挂载到指定对象 |
| [SetCameraMountPos](#setcameramountpos) | 📘 将玩家摄像机挂载到指定位置 |
| [SetCameraPosTransformBy](#setcamerapostransformby) | 📘 在当前相机位置基础上再移动一段距离，镜头会平滑跟过去；传入的是相对偏移，不是地图 |
| [SetCameraPosTransformTo](#setcamerapostransformto) | 📘 让玩家摄像机插值移动到指定位置 |
| [GetCameraRot](#getcamerarot) 🔒 | 💡 获取当前摄像机的旋转（四元数） |
| [SetCameraRotMode](#setcamerarotmode) | 📘 设置玩家摄像机旋转模式 |
| [SetCameraRotTransformBy](#setcamerarottransformby) | 📘 让玩家摄像机按相对角度进行插值旋转 |
| [SetCameraRotTransformTo](#setcamerarottransformto) | 📘 让玩家摄像机插值旋转到指定角度 |
| [SetCameraShake](#setcamerashake) 🔐 | 💡 设置玩家「镜头抖动」开关（等价于 SetSettingEnable(..., GameSetting.CameraShake, shake)） |
| [SetCanThrow](#setcanthrow) 🔒 | 💡 设置玩家是否可投掷（bThrow 为开关） |
| [GetClientInfo](#getclientinfo) | 📘 获取当前客户端设备类型 |
| [SetCrawl](#setcrawl) 🔐 | 💡 设置玩家是否匍匐（bCrawl，非布尔按 false 处理） |
| [GetCurShotcut](#getcurshotcut) | 💡 获取玩家当前选中的快捷栏索引（0 基，即 0~7） |
| [GetCurToolID](#getcurtoolid) | 📘 获取玩家当前手持道具ID |
| [CheckCustomOrderID](#checkcustomorderid) 🔒 | 💡 查询指定玩家对一批订单 ID 的完成/拥有状态，结果通过 call_back(结果数组) 异步回调 |
| [SetCustomRevieInfo](#setcustomrevieinfo) 🔒 | 💡 设置自定义复活信息 |
| [SetDeathFrameVisible](#setdeathframevisible) 🔒 | 💡 显示或隐藏「死亡界面」（DeathFrame） |
| [GetDirtyObjectiveTaskInfo](#getdirtyobjectivetaskinfo) 🔒 | 💡 获取指定玩家的「脏标记目标任务」信息（TaskSubSystem:GetDirtyObjectiveTaskInfo） |
| [GetDirtyObjectiveTaskUins](#getdirtyobjectivetaskuins) 🔒 | 💡 获取所有存在「脏标记目标任务」的玩家 Uin 数组 |
| [GetDirtyTaskInfo](#getdirtytaskinfo) 🔒 | 💡 获取指定玩家的「脏标记任务」信息（TaskSubSystem:GetDirtyTaskInfo） |
| [GetDirtyTaskUins](#getdirtytaskuins) 🔒 | 💡 获取所有存在「脏标记任务」的玩家 Uin 数组（数据来自 TaskSubSystem） |
| [IsEquipByResID](#isequipbyresid) | 📘 判断玩家是否装备了指定装备（支持资源id或道具类型） |
| [GetFacePitch](#getfacepitch) 🔒 | 💡 获取指定玩家脸部的俯仰角（pitch） |
| [GetFaceYaw](#getfaceyaw) 🔒 | 💡 获取指定玩家脸部的偏航角（yaw） |
| [GetFirstInviter](#getfirstinviter) | 📘 获取玩家首次邀请人（阻塞接口，触发请求间隔10s） |
| [SetFishLineEndPoint](#setfishlineendpoint) 🔒 | 💡 设置玩家钓鱼线的终点坐标 (x, y, z) |
| [GetFoodLevel](#getfoodlevel) 🔒 | 💡 获取玩家的食物（饥饿）等级 |
| [SetFoodLevel](#setfoodlevel) 🔒 | 💡 设置玩家的食物（饥饿）等级 |
| [HasFriend](#hasfriend) | 📘 判断目标玩家是否为好友(阻塞接口) |
| [GetFriendList](#getfriendlist) ⏱ | 📘 分页取好友，把总人数和这一页好友信息回给主机。 |
| [GetGameResults](#getgameresults) 🔒 | 💡 获取指定玩家的对局结果（Win/Lose 等，对应 TeamResults） |
| [SetGameResults](#setgameresults) | 📘 设置玩家的对局结果 |
| [GetGameScore](#getgamescore) 🔒 | 💡 获取指定玩家的游戏分数 |
| [SetGameScore](#setgamescore) 🔒 | 💡 设置指定玩家的游戏分数（score 须为数字） |
| [SetGameWin](#setgamewin) | 📘 结束游戏并将指定玩家设为胜者（会触发游戏结算） |
| [SetGunActionState](#setgunactionstate) | 📘 开关玩家枪械相关能力（开火、开镜等，具体项见枚举 GunActionBan） |
| [GetGunDamageType](#getgundamagetype) 🔒 | 💡 获取玩家当前手持自定义枪械的伤害类型 |
| [CheckGunType](#checkguntype) 🔒 | 💡 检测玩家当前手持枪械是否为指定类型 |
| [HasHandheldGun](#hashandheldgun) 🔐 | 💡 判断玩家当前手持道具是否为自定义枪械（依据 ItemDefCsv 的 IsDefCustomGun） |
| [SetHandOrToolAnimSpeed](#sethandortoolanimspeed) 🔒 | 💡 设置手部第一人称动画的播放速度 |
| [IsHandWeaponSpellEnhancementActive](#ishandweaponspellenhancementactive) | 📘 判断玩家当前手持武器的铭刻法术强化方向是否激活 60403006 |
| [GetHorseRealID](#gethorserealid) 🔐 | 💡 把商店坐骑 ID（可能带等级）解析为「真实坐骑 ID」（匹配玩家已选等级） |
| [GetHostUin](#gethostuin) | 📘 获取房主Uin（云服/房间服环境优先走房主Uin） |
| [SetItemAttAction](#setitemattaction) | 📘 设置玩家道具能力开关（如是否可掉落，是否可丢弃） |
| [IsMainPlayer](#ismainplayer) 🔒 | 💡 判断指定玩家是否为本机主玩家 |
| [GetMainPlayerUin](#getmainplayeruin) 🔒 | 💡 获取本机主玩家的 Uin |
| [GetMallModel](#getmallmodel) 🔒 | 💡 获取玩家当前使用中的外观（商城模型）信息字符串并上报主机，形如 skin_<id> / avator_{...} / skinandpart_{...} |
| [GetMapShopAllNoFinishOrder](#getmapshopallnofinishorder) 🔒 | 💡 获取指定玩家所有未完成的地图商店订单，按场景 scene 分组后通过 call_back(分组订单表) 返回 |
| [CheckMapShopOrder](#checkmapshoporder) 🔒 | 💡 向服务器查询指定地图商店订单的状态，结果通过 call_back(code, orderid, data) 回调 |
| [GetMiniCurrency](#getminicurrency) | 📘 获取本地玩家迷你币数量(阻塞等待函数) |
| [GetMiniVipLevel](#getminiviplevel) | 📘 获取玩家VIP等级 |
| [SetMobileVibrate](#setmobilevibrate) | 📘 触发玩家手机震动 |
| [GetNickname](#getnickname) | 📘 获取玩家昵称 |
| [SetNoClip](#setnoclip) 🔒 | 💡 设置玩家是否启用无碰撞（穿透）模式 |
| [LoadObjectiveTaskInfoByCloudVar](#loadobjectivetaskinfobycloudvar) 🔒 | 💡 从云端变量的 JSON 字符串加载「目标任务」信息到指定玩家 |
| [GetPersonInfo](#getpersoninfo) 🔐⏱ | 💡 获取指定玩家（仅本地玩家）的个人信息：人气值 Popularity、注册时间 RegisterTime、粉丝数 FollowerCount、关注数 FollowingCount，经主机上报返回 |
| [GetPlayerCostStatic](#getplayercoststatic) ⏱ | 📘 获取玩家消费统计（有5s冷却限制，频繁调用可能失败） |
| [SetPolaroidViewVisible](#setpolaroidviewvisible) 🔒 | 💡 显示或隐藏拍立得相机视角 |
| [GetRayOriginPos](#getrayoriginpos) | 📘 获取玩家射线检测起点位置 |
| [CheckRealOwnerIsDeveloper](#checkrealownerisdeveloper) 🔒 | 💡 检测真实房主（Mod 作者）是否为开发者账号（结果带缓存，走 AccountManager:dev_developer_info） |
| [GetRentCloudServerOwner](#getrentcloudserverowner) | 📘 在租赁云房间中取当前房间房主是谁（仅租赁云服生效） |
| [GetRevivePoint](#getrevivepoint) | 📘 获取玩家复活点的方块坐标 |
| [SetRevivePoint](#setrevivepoint) | 📘 设置玩家复活点（方块坐标） |
| [GetScreenSpacePos](#getscreenspacepos) | 📘 根据玩家Uin与3D坐标计算屏幕2D坐标（需要注意这里的X、Y、Z需要将方块坐标 |
| [GetScreenSpacePosV2](#getscreenspaceposv2) | 📘 根据玩家Uin与方块坐标计算屏幕2D坐标（不能高频调用） |
| [GetSettingAbility](#getsettingability) 🔒 | 💡 获取「设置界面某项（itype）是否允许玩家修改」的能力开关（m_gameSettingAbility）；未设置时默认 true |
| [SetSettingAbility](#setsettingability) | 📘 允许或禁止玩家在设置界面里改某一项。 |
| [SetSettingEnable](#setsettingenable) | 📘 改游戏里某项开关（如开镜、镜头抖、自动跳等），并立刻生效到当前局。 |
| [GetShotcutIndex](#getshotcutindex) | 📘 获取玩家当前选中快捷栏索引（索引从1开始） |
| [SetShotcutIndex](#setshotcutindex) | 📘 设置玩家当前选中快捷栏索引（1~8） |
| [GetSkillCD](#getskillcd) 🔒 | 💡 获取玩家指定道具技能的**剩余冷却时间**（内部 GetItemSkillCD） |
| [SetSkillCD](#setskillcd) | 📘 设置道具技能冷却时间 |
| [GetSkillCurCD](#getskillcurcd) 🔒 | 💡 获取玩家指定道具/法术技能的**当前剩余冷却时间**（内部 getSkillCDNew） |
| [GetSkinIDByHorseID](#getskinidbyhorseid) 🔒 | 💡 根据商店坐骑 ID 反查其对应的皮肤 ID（结果带缓存，遍历 ChangeType 为 1/3 的皮肤） |
| [GetSkinlist](#getskinlist) 🔐 | 💡 分页查询玩家拥有的皮肤/装扮/坐骑列表（ReqPlayerShopInfo） |
| [GetSkinModelId](#getskinmodelid) 🔒 | 💡 获取指定玩家当前皮肤对应的模型 ID（查 RoleSkinCsv 的 Model 字段） |
| [GetSkinSeatInfos](#getskinseatinfos) 🔐 | 💡 分页获取玩家「皮肤方案（座位）」信息（仅本地玩家） |
| [LoadTaskInfoByCloudVar](#loadtaskinfobycloudvar) 🔒 | 💡 从云端变量的 JSON 字符串加载「任务」信息到指定玩家 |
| [SetTaskTraceVisible](#settasktracevisible) 🔒 | 💡 显示或隐藏任务追踪界面（bOpen 为 true 显示） |
| [GetTeam](#getteam) 🔒 | 💡 获取玩家所在队伍 ID |
| [SetTeam](#setteam) 🔒 | 💡 设置玩家所在队伍 |
| [GetTriggerOperateDisable](#gettriggeroperatedisable) 🔒 | 💡 获取触发器对指定玩家某项操作（attr）的禁用状态 |
| [SetTriggerOperateDisable](#settriggeroperatedisable) 🔒 | 💡 设置触发器对指定玩家某项操作（attr 为操作类型）的禁用状态（框架以主机端方式执行并同步下发）；attr==4 时会同步切换快捷栏显示 |
| [EnableUpdateRun](#enableupdaterun) 🔒 | 💡 启用/禁用**本机主玩家**的跑步更新（非主玩家返回 false） |
| [GetViewMode](#getviewmode) | 📘 查询玩家当前视角模式 |
| [GetVisibleRange](#getvisiblerange) 🔐 | 💡 获取**本地玩家**的视野距离范围（triggerglobaldata:GetPlayerCtlViewRange，仅本地玩家有效，否则上报 Near 并返回 false） |
| [SetVisibleRange](#setvisiblerange) 🔐 | 💡 设置**本地玩家**的视野距离范围（range 须为 VDistanceRange 枚举值，仅本地玩家有效） |
| [GetWorldMapId](#getworldmapid) 🔒 | 💡 获取指定玩家当前所在的世界/地图 ID（getCurMapID） |
| [OpenActView](#openactview) 🔐 | 💡 打开活动中心某个活动界面（ActivityCenterInterface:OpenActBtnClickInMap） |
| [OpenBoxByPos](#openboxbypos) | 📘 打开指定坐标处的箱子 |
| [OpenDevGoodsBuyDetailedDialog](#opendevgoodsbuydetaileddialog) | 📘 打开开发者商店商品详情页（仅开发者可用） |
| [OpenDevGoodsBuyDialog](#opendevgoodsbuydialog) | 📘 打开开发者商店商品购买弹框（开发者账号和自定义按钮点击事件可用） |
| [OpenDevGoodsPage](#opendevgoodspage) | 📘 打开开发者商店页一级页面（仅开发者可用） |
| [OpenDevStore](#opendevstore) | 📘 打开开发者商店（仅开发者可用） |
| [OpenDevStoreTab](#opendevstoretab) | 📘 打开开发者商品二级分类页（仅开发者可用） |
| [OpenEquipFrame](#openequipframe) 🔒 | 💡 打开装备工厂界面（EquipFactoryFrame，用于装备/枪械合成升级） |
| [OpenFriendChatPage](#openfriendchatpage) 🔐 | 💡 打开与指定好友的私聊界面（须已是好友且为本地玩家，否则提示并返回 false） |
| [OpenGunUpgradeFrame](#opengunupgradeframe) 🔒 | 💡 打开枪械升级界面（GunUpgradeFrame） |
| [OpenInnerItemTips](#openinneritemtips) 🔒 | 💡 打开或关闭「道具提示」内置界面 |
| [OpenInnerView](#openinnerview) | 📘 控制玩家侧游戏内弹窗显示与隐藏 |
| [AddMagazine](#addmagazine) 🔐 | 💡 为玩家当前手持的自定义枪械装填指定数量的子弹（内部 doReloadWithoutCheck） |
| [GenMapShopBaseInfo](#genmapshopbaseinfo) 🔒 | 💡 构造地图商店订单基础信息表（含支付方式、金额、道具清单、场景、扩展参数；订单号 orderid 由内容 + 时间做 md5 生成） |
| [OpenMiniShopItemPage](#openminishopitempage) 🔐 | 💡 打开迷你商城某个商品的详情页 |
| [OpenMiniShopPage](#openminishoppage) 🔐 | 💡 跳转迷你商城指定一级页（itype），可带二级页 itype2 与商品 itemid |
| [OpenMiniShopWarehousePage](#openminishopwarehousepage) 🔐 | 💡 跳转迷你商城「仓库」页 |
| [OpenShopGiveGiftView](#openshopgivegiftview) 🔐 | 💡 打开好友赠礼界面（FriendGiftDataMgr:OpenGiftUI） |
| [OpenShopMiniCoinView](#openshopminicoinview) 🔒 | 💡 打开迷你币充值界面（按国内外环境选择不同充值页） |
| [OpenShopSkinBuyDialog](#openshopskinbuydialog) 🔐 | 💡 打开皮肤购买弹框 |
| [OpenShopTryOnView](#openshoptryonview) 🔐 | 💡 打开商店「试穿」界面（MapStoreInterface:OpenShopTryUI） |
| [AppendSpeed](#appendspeed) 🔒 | 💡 给玩家叠加一个瞬时速度向量 (x, y, z)（单位：格/秒） |
| [OpenSummerActView](#opensummeractview) 🔒 | 💡 打开夏日活动界面（服务端为空实现，直接返回 true） |
| [OpenTaskMainUI](#opentaskmainui) 🔒 | 💡 打开任务主界面（角色属性界面第 3 页） |
| [OpenTaskTraceUI](#opentasktraceui) 🔒 | 💡 打开任务追踪界面（触发追踪按钮点击） |
| [InitTriggerGlobalData](#inittriggerglobaldata) 🔒 | 💡 初始化触发器全局数据管理器（取 TriggerScriptMgr 单例的 GlobalDataMgr），供触发器相关接口使用 |
| [OpenUIView](#openuiview) | 📘 打开一个自定义UI界面（可选播放动作与动画时间） |
| [RemoveBackpackItem](#removebackpackitem) 🔒 | 💡 从玩家背包移除指定道具 num 个 |
| [ResetCameraAttr](#resetcameraattr) | 📘 重置玩家摄像机到默认状态 |
| [CloseGunUpgradeFrame](#closegunupgradeframe) 🔒 | 💡 关闭枪械升级界面（GunUpgradeFrameAutoGen） |
| [ClearMotion](#clearmotion) | 📘 清空玩家运动趋势（配合“禁止移动”使用） |
| [RemovePlayer](#removeplayer) | 📘 让玩家输掉本局并离开当前对局。 |
| [CloseRoleAttrFrame](#closeroleattrframe) 🔒 | 💡 关闭角色属性界面（等价于点击其关闭按钮 RoleAttrFrameCloseBtn_OnClick） |
| [ClearTaskDirtyState](#cleartaskdirtystate) 🔒 | 💡 清除任务子系统的「脏标记」状态（配合脏标记任务查询接口使用） |
| [ResetTriggerGlobalData](#resettriggerglobaldata) 🔒 | 💡 把本局开始前记录的游戏设置（m_gameSettingOldEnable）逐项恢复，用于撤销触发器对玩家设置的改动 |
| [PlayActInHand](#playactinhand) 🔒 | 💡 在玩家手部播放指定动作 |
| [PlayAdvertising](#playadvertising) ⏱ | 📘 触发器播放广告接口 |
| [PlayAdvertising_OnClient](#playadvertising_onclient) 🔒 | 💡 在客户端触发播放广告（adname 为广告名，会先做多语言翻译） |
| [PlayAdvertisingCallback](#playadvertisingcallback) 🔒 | 💡 播放广告并在结束后执行 callback 回调（内部注册一次性 Task） |
| [PlayAnimById](#playanimbyid) 🔒 | 💡 为指定玩家播放指定 ID 的动画（player:playAnim） |
| [StopAnimById](#stopanimbyid) 🔒 | 💡 停止指定玩家正在播放的指定 ID 动画（player:stopAnim） |
| [ShowFishLine](#showfishline) 🔒 | 💡 显示或隐藏玩家的钓鱼线（bShow 默认 true） |
| [SendFriendApply](#sendfriendapply) ⏱ | 📘 向指定玩家发送好友申请 |
| [PlayHandAnim](#playhandanim) 🔒 | 💡 在**本机主玩家**手部播放第一人称动画（FpsPlayAnim） |
| [StopHandAnim](#stophandanim) 🔒 | 💡 停止本机主玩家手部的指定第一人称动画（FpsStopAnim） |
| [PlayHandToolAnim](#playhandtoolanim) 🔒 | 💡 在**本机主玩家**手部播放第一人称**武器**动画（FpsPlayAnimWeapon） |
| [StopHandToolAnim](#stophandtoolanim) 🔒 | 💡 停止本机主玩家手部的指定第一人称武器动画（FpsStopAnimWeapon） |
| [PlayMusic](#playmusic) | 📘 对玩家播放2D背景音乐 |
| [PauseMusic](#pausemusic) | 📘 暂停或恢复玩家播放的背景音乐 |
| [StopMusic](#stopmusic) | 📘 停止玩家播放的2D背景音乐 |
| [StopShakeCamera](#stopshakecamera) | 📘 停止抖动玩家镜头 |
| [SyncTriggerData](#synctriggerdata) 🔒 | 💡 同步触发器的自定义 UI 事件过滤数据：解析 customuievent（编码数据）并逐条设置触发器事件过滤器 |
| [HideUIView](#hideuiview) | 📘 隐藏一个自定义UI界面（可选播放动作与动画时间） |
| [TeleportHome](#teleporthome) 🔒 | 💡 把指定玩家传送回其家园 |
| [UseItem](#useitem) | 💡 让玩家使用指定道具 |
| [RefreshItemTips](#refreshitemtips) 🔒 | 💡 刷新当前**正在显示**的道具提示界面内容（itemData 为道具信息表）；提示界面未打开或控件不存在时返回 false |
| [UpdateMainTaskForMod](#updatemaintaskformod) 🔒 | 💡 更新指定玩家的任务系统进度（仅当 _type<0 时生效，内部 updateTaskSysProcess） |
| [ChangeSkinTextureForMod](#changeskintextureformod) 🔒 | 💡 为玩家**异步**替换外观部位贴图（Mod 资源专用，exchangePartSkinAsyncForMod） |
| [ChangeViewMode](#changeviewmode) | 📘 切换玩家视角模式 |
| [ChangeViewModeForMod](#changeviewmodeformod) 🔐 | 💡 按当前环境自动选择视角切换方式：UGC 模式调用 ChangeViewMode，否则调用 ChangeViewModeSurvive |
| [ChangeViewModeSurvive](#changeviewmodesurvive) 🔒 | 💡 生存模式下切换/锁定**本机主玩家**的视角（非主玩家返回 false，内部 SetViewLock） |
| [BanUseStrength](#banusestrength) 🔒 | 💡 禁止指定玩家使用体力（同时隐藏体力显示并关闭兼容体力） |
| [CapturePlayer](#captureplayer) 🔒 | 💡 把目标玩家 targetId 抓捕（传送）到指定坐标 (x, y, z)（用于枪械/道具的捕获效果） |
| [ChangPlayerMoveType](#changplayermovetype) | 📘 改变玩家移动方式 |
| [DelMapShopBackOrder](#delmapshopbackorder) 🔒 | 💡 对指定场景 scene：拉取该玩家所有未完成订单，把其中「已支付(status==1)」且属于**本房间类型**的订单道具补发给玩家（背包放不下则掉落到玩家脚下），并标记订单完成 |
| [EnterGunState](#entergunstate) | 💡 让对象切换到指定的「枪械状态」（state 为状态值，内部 SetGunStateSwitch(state, true)） |
| [FinishMapShopOrder](#finishmapshoporder) 🔒 | 💡 把指定地图商店订单标记为已完成（主机走同步下发，客户端直接请求服务器） |
| [ForceOpenBoxUI](#forceopenboxui) | 📘 强制打开指定箱子/工作台UI |
| [GainItems](#gainitems) 🔒 | 💡 为玩家发放指定道具 |
| [GunEnableAds](#gunenableads) 🔒 | 💡 启用/禁用玩家手持自定义枪械的**开镜瞄准**（EnableAds） |
| [GunEnableHittedShake](#gunenablehittedshake) 🔒 | 💡 启用/禁用玩家手持自定义枪械的**受击抖动**（EnableHittedShake） |
| [GunGetMagazine](#gungetmagazine) | 💡 获取玩家手持自定义枪械的当前弹夹子弹数 |
| [ItemSkillCDDone](#itemskillcddone) | 📘 结束指定道具技能冷却 |
| [ItemSkillCDEnter](#itemskillcdenter) | 📘 让指定道具技能进入冷却（可指定CD时长） |
| [KickPlayer](#kickplayer) | 💡 把指定玩家移出本局 |
| [LevelGunState](#levelgunstate) | 💡 让对象切换到指定的「枪械等级状态」（内部 SetGunStateSwitch(state, false)） |
| [MountActor](#mountactor) | 💡 让玩家骑乘到目标对象上（objid 传 0 表示直接坐下）；bctrl 表示是否接管控制 |
| [NotifyGameInfo2Self](#notifygameinfo2self) | 📘 对玩家显示飘窗文字 |
| [NotifySystemMsg2Self](#notifysystemmsg2self) 🔒 | 💡 给指定玩家发送一条系统消息（转发到 Chat:SendSystemMsg） |
| [OnCurToolUsed](#oncurtoolused) 🔒 | 💡 通知服务器当前手持道具被使用了 num 次（用于耐久/使用计数统计） |
| [PayMapShopOrder](#paymapshoporder) 🔒 | 💡 支付地图商店订单 |
| [RequestCostCoin](#requestcostcoin) 🔒⏱ | 💡 请求消耗（扣除）玩家在开发者商店中的某种货币 |
| [RequestExchangeCoins](#requestexchangecoins) 🔒 | 💡 请求打开「货币兑换」界面（开发者商店代币兑换视图 OpenTokensExchangeView） |
| [ReviveToPos](#revivetopos) | 📘 使玩家在指定方块坐标位置复活（支持传入坐标表） |
| [RotateCamera](#rotatecamera) | 📘 旋转玩家摄像机角度（支持平滑/修正Yaw） |
| [RotateCameraToActor](#rotatecameratoactor) | 📘 将玩家摄像机朝向指定目标对象 |
| [RotateMainModel](#rotatemainmodel) | 📘 转动本机玩家模型的朝向，角度会自动限制在合法范围。 |
| [ShakeCamera](#shakecamera) | 📘 抖动玩家镜头 |
| [StandReportEvent](#standreportevent) | 📘 上报玩家自定义埋点事件 |

## 详细接口

## CheckActionAttrState [​](#checkactionattrstate)

`Player:CheckActionAttrState(objid, actionattr)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - actionattr: [**`number`**](../enums.md#lua_type) 动作属性类型；取值见[枚举参考 · `PlayerAttr`](../enums.md#cmpenv-playerattr)（共 57 项，如 `PlayerAttr.EnableMove`）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回布尔值（true/false）表示判定结果

- 该方法的其他说明：
  检测指定玩家的某个动作属性是否处于开启状态。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 检测指定玩家的某个动作属性是否处于开启状态
    local result = Player:CheckActionAttrState(Player:GetHostUin(), 0)
    print(result)
```


## SetActionAttrState [​](#setactionattrstate)

`Player:SetActionAttrState(objid, actionattr, switch)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - actionattr: [**`number`**](../enums.md#lua_type) 动作属性类型；取值见[枚举参考 · `PlayerAttr`](../enums.md#cmpenv-playerattr)（共 57 项，如 `PlayerAttr.EnableMove`）
  - switch: [**`boolean`**](../enums.md#lua_type) 开关（true 开启）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  开启/关闭指定玩家的某个动作属性（`actionattr` 为动作属性类型，`switch` 为开关）。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 开启/关闭指定玩家的某个动作属性（actionattr 为动作属性类型，switch 为开关）
    local result = Player:SetActionAttrState(Player:GetHostUin(), 0, true)
    print(result)
```


## GetAimDir [​](#getaimdir)

`Player:GetAimDir(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家Uin

- 返回值及类型：
  - dir: [**`table / nil`**](../enums.md#lua_type) 单位方向向量{x=单位方向x,y=单位方向y,z=单位方向z}

- 返回表字段：

  返回瞄准方向的单位向量表（失败返回 `nil`）：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `x` / `y` / `z` | number | 单位方向分量 |

  ```lua
  local dir = Player:GetAimDir(Player:GetHostUin())
  ```

- 该方法的其他说明：
  获取玩家准心方向单位向量  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local dir = Player:GetAimDir(objid)
```


## GetAimPos [​](#getaimpos)

`Player:GetAimPos(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家Uin

- 返回值及类型：
  - x: [**`number / nil`**](../enums.md#lua_type) 坐标x
  - y: [**`number / nil`**](../enums.md#lua_type) 坐标y
  - z: [**`number / nil`**](../enums.md#lua_type) 坐标z

- 该方法的其他说明：
  获取玩家准心射线命中点位置  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x, y, z = Player:GetAimPos(Player:GetHostUin())
```


## GetAttr [​](#getattr)

`Player:GetAttr(objid, attrtype)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - attrtype: [**`number`**](../enums.md#lua_type) 类型/枚举；取值见[枚举参考 · `PlayerAttr`](../enums.md#cmpenv-playerattr)（共 57 项，如 `PlayerAttr.EnableMove`）

- 返回值及类型：
  - result: [**`any`**](../enums.md#lua_type) 返回获取到的属性（类型：any）

- 该方法的其他说明：
  获取指定玩家的属性值（按属性类型 `attrtype`）。取不到时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定玩家的属性值（按属性类型 attrtype）
    local result = Player:GetAttr(Player:GetHostUin(), PlayerAttr.EnableMove)
    print(result)
```


## SetAttr [​](#setattr)

`Player:SetAttr(objid, attrtype, val)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - attrtype: [**`number`**](../enums.md#lua_type) 类型/枚举；取值见[枚举参考 · `PlayerAttr`](../enums.md#cmpenv-playerattr)（共 57 项，如 `PlayerAttr.EnableMove`）
  - val: [**`any`**](../enums.md#lua_type) 值

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置指定玩家的属性值（按属性类型 `attrtype`）。返回是否设置成功。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置指定玩家的属性值（按属性类型 attrtype）
    local result = Player:SetAttr(Player:GetHostUin(), PlayerAttr.EnableMove, 1)
    print(result)
```


## GetBaseApi [​](#getbaseapi)

`Player:GetBaseApi()`

- **API 信息**：🚫 未注入全局服务（`DevApiCfg.services` / `devServices` 均未登记）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 返回获取到的基础接口（类型：number）

- 该方法的其他说明：
  获取底层玩家 API 对象（C++ 侧 `playerApi`，`class.Player.new()`）。返回该 API 对象。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取底层玩家 API 对象（C++ 侧 playerApi，class.Player.new()）
    Player:GetBaseApi()
```


## GetBlockAtlasInfo [​](#getblockatlasinfo)

`Player:GetBlockAtlasInfo(reportid, playerid, islock)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：客户端数据
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_Player_GetBlockAtlasInfo"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - reportid: [**`number`**](../enums.md#lua_type) 上报ID
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - islock: [**`boolean`**](../enums.md#lua_type) true=返回未解锁方块数组，false=返回已解锁方块数组

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回获取到的方块图集信息（类型：boolean）

- 该方法的其他说明：
  获取指定玩家的方块图鉴（图鉴/Pokedex）信息。`islock` 为 false 返回已解锁方块 ID 数组，为 true 返回未解锁方块 ID 数组。仅本地玩家有效；返回该数组。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定玩家的方块图鉴（图鉴/Pokedex）信息
    local result = Player:GetBlockAtlasInfo(1, Player:GetHostUin(), false)
    print(result)
```


## GetBuyItemRecoder [​](#getbuyitemrecoder)

`Player:GetBuyItemRecoder(call_back, uin, itemids)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - call_back: [**`function`**](../enums.md#lua_type) 结果回调，形如 function({[资源ID或道具ID]=数量})
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - itemids: [**`number/string/table`**](../enums.md#lua_type) 道具ID、道具资源ID字符串，或它们的数组

- 参数结构说明：

  **`itemids`**

  `itemids` 为要查询购买记录的道具 ID 数组：

  ```lua
  Player:GetBuyItemRecoder(function(result) print(result) end, Player:GetHostUin(), { 11203 })
  ```

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回获取到的道具记录（类型：boolean）

- 该方法的其他说明：
  获取道具记录。内部通过调用 `WorldMgr:GetModWorldID` 等接口完成。注意：涉及遍历或批量处理。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取道具记录
    local result = Player:GetBuyItemRecoder(function(data) end, Player:GetHostUin(), 0)
    print(result)
```


## SetCameraAttrState [​](#setcameraattrstate)

`Player:SetCameraAttrState(playerid, attr, enable)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - attr: [**`number`**](../enums.md#lua_type) 摄像机属性(CameraModel) CameraModel；取值见[枚举参考 · `CameraModel`](../enums.md#cmpenv-cameramodel)（共 5 项，如 `CameraModel.MoveFollow`）
  - enable: [**`boolean`**](../enums.md#lua_type) 是否启用

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  设置玩家摄像机属性开关  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Player:SetCameraAttrState(Player:GetHostUin(), CameraModel.MoveFollow, true)
```


## SetCameraFovTransformBy [​](#setcamerafovtransformby)

`Player:SetCameraFovTransformBy(playerid, fov, animid, time)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - fov: [**`number`**](../enums.md#lua_type) 相对当前FOV的增减量（非目标FOV）
  - animid: [**`number`**](../enums.md#lua_type) 缓动枚举(Easing) Easing；取值见[枚举参考 · `Easing`](../enums.md#cmpenv-easing)（共 33 项，如 `Easing.Linear`）
  - time: [**`number`**](../enums.md#lua_type) 动画时长

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  在当前视野（FOV）基础上再增减一段，平滑过渡；传入的是相对变化量，不是要设成的最终FOV。  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Player:SetCameraFovTransformBy(Player:GetHostUin(), 45, Easing.Linear, 1)
```


## SetCameraFovTransformTo [​](#setcamerafovtransformto)

`Player:SetCameraFovTransformTo(playerid, fov, animid, time)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - fov: [**`number`**](../enums.md#lua_type) FOV值
  - animid: [**`number`**](../enums.md#lua_type) 缓动枚举(Easing) Easing；取值见[枚举参考 · `Easing`](../enums.md#cmpenv-easing)（共 33 项，如 `Easing.Linear`）
  - time: [**`number`**](../enums.md#lua_type) 动画时长

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  让玩家摄像机插值调整到指定FOV  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Player:SetCameraFovTransformTo(Player:GetHostUin(), 60, Easing.Linear, 1)
```


## SetCameraLerpSpeed [​](#setcameralerpspeed)

`Player:SetCameraLerpSpeed(playerid, lerpspeed)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - lerpspeed: [**`number`**](../enums.md#lua_type) 数值参数

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置玩家摄像机的插值速度（`lerpspeed`）。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置玩家摄像机的插值速度（lerpspeed）
    local result = Player:SetCameraLerpSpeed(Player:GetHostUin(), 1)
    print(result)
```


## SetCameraMountObj [​](#setcameramountobj)

`Player:SetCameraMountObj(playerid, objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - objid: [**`number`**](../enums.md#lua_type) 挂载对象ID

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  将玩家摄像机挂载到指定对象  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Player:SetCameraMountObj(Player:GetHostUin(), playerUin)
```


## SetCameraMountPos [​](#setcameramountpos)

`Player:SetCameraMountPos(playerid, pos)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - pos: [**`table`**](../enums.md#lua_type) 挂载位置坐标

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  将玩家摄像机挂载到指定位置  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

Player:SetCameraMountPos(playerid, { x = 0, y = 2, z = -3 })
```


## SetCameraPosTransformBy [​](#setcamerapostransformby)

`Player:SetCameraPosTransformBy(playerid, vec, animid, time)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - vec: [**`table`**](../enums.md#lua_type) 相对当前位置的偏移量
  - animid: [**`number`**](../enums.md#lua_type) 缓动枚举(Easing) Easing；取值见[枚举参考 · `Easing`](../enums.md#cmpenv-easing)（共 33 项，如 `Easing.Linear`）
  - time: [**`number`**](../enums.md#lua_type) 动画时长

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  在当前相机位置基础上再移动一段距离，镜头会平滑跟过去；传入的是相对偏移，不是地图上的目标点坐标。  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Player:SetCameraPosTransformBy(Player:GetHostUin(), {x = 0, y = 0, z = 100}, Easing.Linear, 1)
```


## SetCameraPosTransformTo [​](#setcamerapostransformto)

`Player:SetCameraPosTransformTo(playerid, vec, animid, time)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - vec: [**`table`**](../enums.md#lua_type) 位置坐标（单位：方块）
  - animid: [**`number`**](../enums.md#lua_type) 缓动枚举(Easing) Easing；取值见[枚举参考 · `Easing`](../enums.md#cmpenv-easing)（共 33 项，如 `Easing.Linear`）
  - time: [**`number`**](../enums.md#lua_type) 动画时长

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  让玩家摄像机插值移动到指定位置  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Player:SetCameraPosTransformTo(Player:GetHostUin(), {x = 0, y = 100, z = 0}, Easing.ExpoIn, 0.2)
```


## GetCameraRot [​](#getcamerarot)

`Player:GetCameraRot(playerid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`any`**](../enums.md#lua_type) 返回获取到的摄像机旋转（类型：any）

- 返回表字段：

  返回相机旋转表（字段随相机接口，通常为 `x` / `y` / `z` 旋转分量）：

  ```lua
  local rot = Player:GetCameraRot(Player:GetHostUin())
  if rot then for k, v in pairs(rot) do print(k, v) end end
  ```

- 该方法的其他说明：
  获取当前摄像机的旋转（四元数）。返回该旋转值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取当前摄像机的旋转（四元数）
    local result = Player:GetCameraRot(Player:GetHostUin())
    print(result)
```


## SetCameraRotMode [​](#setcamerarotmode)

`Player:SetCameraRotMode(playerid, attr)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - attr: [**`number`**](../enums.md#lua_type) 摄像机旋转模式(CameraRotate) CameraRotate；取值见[枚举参考 · `CameraRotate`](../enums.md#cmpenv-camerarotate)（共 4 项，如 `CameraRotate.OnlyYaw`）

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  设置玩家摄像机旋转模式  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Player:SetCameraRotMode(Player:GetHostUin(), CameraRotate.AllDir)
```


## SetCameraRotTransformBy [​](#setcamerarottransformby)

`Player:SetCameraRotTransformBy(playerid, vec, animid, time)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - vec: [**`table`**](../enums.md#lua_type) 相对角度
  - animid: [**`number`**](../enums.md#lua_type) 缓动枚举(Easing) Easing；取值见[枚举参考 · `Easing`](../enums.md#cmpenv-easing)（共 33 项，如 `Easing.Linear`）
  - time: [**`number`**](../enums.md#lua_type) 动画时长

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  让玩家摄像机按相对角度进行插值旋转  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 摄像机线性旋转，时间1秒

local result = Player:SetCameraRotTransformBy(Player:GetHostUin(), {x = 0, y = 100, z = 0}, Easing.Linear, 1)
```


## SetCameraRotTransformTo [​](#setcamerarottransformto)

`Player:SetCameraRotTransformTo(playerid, vec, animid, time)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - vec: [**`table`**](../enums.md#lua_type) 角度坐标
  - animid: [**`number`**](../enums.md#lua_type) 缓动枚举(Easing) Easing；取值见[枚举参考 · `Easing`](../enums.md#cmpenv-easing)（共 33 项，如 `Easing.Linear`）
  - time: [**`number`**](../enums.md#lua_type) 动画时长

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  让玩家摄像机插值旋转到指定角度  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Player:SetCameraRotTransformTo(Player:GetHostUin(), {x = 0, y = 45, z = 0}, Easing.Linear, 1)
```


## SetCameraShake [​](#setcamerashake)

`Player:SetCameraShake(objid, shake)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_Player_SetCameraShake"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - shake: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置玩家「镜头抖动」开关（等价于 `SetSettingEnable(..., GameSetting.CameraShake, shake)`）。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置玩家「镜头抖动」开关（等价于 SetSettingEnable(..., GameSetting.CameraShake, shake)）
    local result = Player:SetCameraShake(Player:GetHostUin(), true)
    print(result)
```


## SetCanThrow [​](#setcanthrow)

`Player:SetCanThrow(playerid, bThrow)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）｜ 调用类型：主机与客户端（源码首个 `ishost` 由框架自动传 `true`，开发者无需传）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - bThrow: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置玩家是否可投掷（`bThrow` 为开关）。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置玩家是否可投掷（bThrow 为开关）
    local result = Player:SetCanThrow(Player:GetHostUin(), true)
    print(result)
```


## GetClientInfo [​](#getclientinfo)

`Player:GetClientInfo(reportid, uin)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：客户端数据

- 参数及类型：
  - uin: [**`number / nil`**](../enums.md#lua_type) 玩家Uin（兼容参数，当前未使用）

- 返回值及类型：
  - ret: [**`number`**](../enums.md#lua_type) 设备类型（DeviceType：1 PC 2 Android 3 iOS）

- 该方法的其他说明：
  获取当前客户端设备类型  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local ret = Player:GetClientInfo(uin)
```


## SetCrawl [​](#setcrawl)

`Player:SetCrawl(playerid, bCrawl)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：主机与客户端（源码首个 `ishost` 由框架自动传 `true`，开发者无需传）
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_InternalApi"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - bCrawl: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置玩家是否匍匐（`bCrawl`，非布尔按 false 处理）。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置玩家是否匍匐（bCrawl，非布尔按 false 处理）
    local result = Player:SetCrawl(Player:GetHostUin(), false)
    print(result)
```


## GetCurShotcut [​](#getcurshotcut)

`Player:GetCurShotcut(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`any`**](../enums.md#lua_type) 返回获取到的当前快捷栏（类型：any）

- 该方法的其他说明：
  获取玩家当前选中的快捷栏索引（0 基，即 0~7）。取不到时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取玩家当前选中的快捷栏索引（0 基，即 0~7）
    local result = Player:GetCurShotcut(Player:GetHostUin())
    print(result)
```


## GetCurToolID [​](#getcurtoolid)

`Player:GetCurToolID(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家Uin

- 返回值及类型：
  - ret: [**`number / string / nil`**](../enums.md#lua_type) 道具ID

- 该方法的其他说明：
  获取玩家当前手持道具ID  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local toolID = Player:GetCurToolID(Player:GetHostUin())
```


## CheckCustomOrderID [​](#checkcustomorderid)

`Player:CheckCustomOrderID(call_back, uin, orderids)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - call_back: [**`function`**](../enums.md#lua_type) 结果回调 function(data)（data 为订单状态数组）
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - orderids: [**`string/table`**](../enums.md#lua_type) 单个订单ID字符串，或订单ID列表/表

- 参数结构说明：

  **`orderids`**

  `orderids` 为订单 ID 数组，`call_back` 为结果回调：

  ```lua
  Player:CheckCustomOrderID(function(result) print(result) end, Player:GetHostUin(), { 1 })
  ```

- 返回值及类型：
  - result: [**`boolean/nil/number/table`**](../enums.md#lua_type) 返回布尔值（true/false）表示判定结果

- 该方法的其他说明：
  查询指定玩家对一批订单 ID 的完成/拥有状态，结果通过 `call_back(结果数组)` 异步回调。`orderids` 支持单个订单 ID 字符串或订单 ID 列表/表。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 查询指定玩家对一批订单 ID 的完成/拥有状态，结果通过 call_back(结果数组) 异步回调
    local result = Player:CheckCustomOrderID(function(data) end, Player:GetHostUin(), "orderid")
    print(result)
```


## SetCustomRevieInfo [​](#setcustomrevieinfo)

`Player:SetCustomRevieInfo(uin, curnum, url, name, rsetdesc)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin（当前实现未使用）
  - curnum: [**`number`**](../enums.md#lua_type) 复活消耗数量（如消耗迷你币/道具的数量）
  - url: [**`string`**](../enums.md#lua_type) 复活图标资源ID（自定义资源ID字符串）
  - name: [**`string`**](../enums.md#lua_type) 复活点/按钮名称
  - rsetdesc: [**`string`**](../enums.md#lua_type) 复活提示文案

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置自定义复活信息。参数依次为：复活消耗数量 `curnum`(number)；复活图标资源 ID `url`(string，如 `"8_s_1023_275172323526668288"`)；复活点名称 `name`(string)；复活提示文案 `rsetdesc`(string)。数据写入死亡界面管理器（`miniui` deathframe 的 `DeathFrameManager`）。`uin` 形参在当前实现中未使用。返回是否设置成功。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置自定义复活信息
    local result = Player:SetCustomRevieInfo(0, 0, "8_s_1023_275172323526668288", "复活", "点击复活")
    print(result)
```

**参数与含义（逐条对照 `services/player.lua`）**

| 形参 | 含义 | 说明 |
| --- | --- | --- |
| `uin` | 玩家迷你号 | **当前引擎实现未使用**（数据按“全局自定义复活”写入），保留仅为签名一致 |
| `curnum` | 复活消耗数量 | 数字；校验收到的第 2 个参数必须是 number，否则返回 false |
| `url` | 复活图标资源ID | 自定义资源ID字符串，如 `"8_s_1023_275172323526668288"` |
| `name` | 复活点/按钮名称 | 显示在复活界面上的名称 |
| `rsetdesc` | 复活提示文案 | 显示在复活界面上的说明文字 |

内部把 `(curnum, url, name, rsetdesc)` 交给死亡界面管理器 `GetInst("DeathFrameManager"):SetCustomRevieInfo(...)`（属于 `miniui` deathframe 模块）。**返回值**：`curnum` 为数字且管理器存在时返回 `true`，否则 `false`。

```lua
-- 设置“花费 100 迷你币、用指定图标、名称‘原地复活’”的自定义复活信息
local ok = Player:SetCustomRevieInfo(
    Player:GetHostUin(),
    100,                                        -- 复活消耗数量
    "8_s_1023_275172323526668288",              -- 复活图标资源ID
    "原地复活",                                  -- 名称
    "消耗100迷你币立即复活"                       -- 提示文案
)
```


## SetDeathFrameVisible [​](#setdeathframevisible)

`Player:SetDeathFrameVisible(uin, visible)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - visible: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  显示或隐藏「死亡界面」（DeathFrame）。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 显示或隐藏「死亡界面」（DeathFrame）
    local result = Player:SetDeathFrameVisible(Player:GetHostUin(), true)
    print(result)
```


## GetDirtyObjectiveTaskInfo [​](#getdirtyobjectivetaskinfo)

`Player:GetDirtyObjectiveTaskInfo(uin)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin

- 返回值及类型：
  - result: [**`table`**](../enums.md#lua_type) 返回获取到的脏标记目标任务信息（类型：table）

- 该方法的其他说明：
  获取指定玩家的「脏标记目标任务」信息（`TaskSubSystem:GetDirtyObjectiveTaskInfo`）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定玩家的「脏标记目标任务」信息（TaskSubSystem:GetDirtyObjectiveTaskInfo）
    local result = Player:GetDirtyObjectiveTaskInfo(Player:GetHostUin())
    print(result)
```


## GetDirtyObjectiveTaskUins [​](#getdirtyobjectivetaskuins)

`Player:GetDirtyObjectiveTaskUins()`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`table`**](../enums.md#lua_type) 返回获取到的脏标记目标任务玩家账号（类型：table）

- 返回表字段：

  返回自上次同步以来**目标型任务**数据发生变化的玩家 Uin 数组（无变化时为空表）：

  | 下标 | 类型 | 说明 |
  | --- | --- | --- |
  | `[1..n]` | number | 玩家 Uin |

  ```lua
  local uins = Player:GetDirtyObjectiveTaskUins()
  for _, uin in ipairs(uins or {}) do print(uin) end
  ```

- 该方法的其他说明：
  获取所有存在「脏标记目标任务」的玩家 Uin 数组。返回 number 数组。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取所有存在「脏标记目标任务」的玩家 Uin 数组
    Player:GetDirtyObjectiveTaskUins()
```


## GetDirtyTaskInfo [​](#getdirtytaskinfo)

`Player:GetDirtyTaskInfo(uin)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin

- 返回值及类型：
  - result: [**`table`**](../enums.md#lua_type) 返回获取到的脏标记任务信息（类型：table）

- 返回表字段：

  返回「脏标记」任务信息表（只包含自上次同步后发生变化的任务）：

  ```lua
  local info = Player:GetDirtyTaskInfo(Player:GetHostUin())
  for k, v in pairs(info or {}) do print(k, v) end
  ```

- 该方法的其他说明：
  获取指定玩家的「脏标记任务」信息（`TaskSubSystem:GetDirtyTaskInfo`）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定玩家的「脏标记任务」信息（TaskSubSystem:GetDirtyTaskInfo）
    local result = Player:GetDirtyTaskInfo(Player:GetHostUin())
    print(result)
```


## GetDirtyTaskUins [​](#getdirtytaskuins)

`Player:GetDirtyTaskUins()`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`table`**](../enums.md#lua_type) 返回获取到的脏标记任务玩家账号（类型：table）

- 返回表字段：

  返回自上次同步以来任务数据发生变化的**玩家 Uin 数组**（无变化时为空表）：

  | 下标 | 类型 | 说明 |
  | --- | --- | --- |
  | `[1..n]` | number | 玩家 Uin（引擎侧为 `std::vector<string>`，源码逐个 `tonumber` 后写入） |

  ```lua
  local uins = Player:GetDirtyTaskUins()
  for _, uin in ipairs(uins or {}) do print(uin) end
  ```

- 该方法的其他说明：
  获取所有存在「脏标记任务」的玩家 Uin 数组（数据来自 `TaskSubSystem`）。返回 number 数组。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取所有存在「脏标记任务」的玩家 Uin 数组（数据来自 TaskSubSystem）
    Player:GetDirtyTaskUins()
```


## IsEquipByResID [​](#isequipbyresid)

`Player:IsEquipByResID(objid, itemid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - itemid: [**`number / string`**](../enums.md#lua_type) 道具类型或资源id

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否已装备

- 该方法的其他说明：
  判断玩家是否装备了指定装备（支持资源id或道具类型）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Player:IsEquipByResID(Player:GetHostUin(), 12202)
```


## GetFacePitch [​](#getfacepitch)

`Player:GetFacePitch(objid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) 返回获取到的朝向俯仰角（类型：nil）

- 该方法的其他说明：
  获取指定玩家脸部的俯仰角（pitch）。取不到时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定玩家脸部的俯仰角（pitch）
    local result = Player:GetFacePitch(Player:GetHostUin())
    print(result)
```


## GetFaceYaw [​](#getfaceyaw)

`Player:GetFaceYaw(objid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) 返回获取到的朝向偏航角（类型：nil）

- 该方法的其他说明：
  获取指定玩家脸部的偏航角（yaw）。取不到时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定玩家脸部的偏航角（yaw）
    local result = Player:GetFaceYaw(Player:GetHostUin())
    print(result)
```


## GetFirstInviter [​](#getfirstinviter)

`Player:GetFirstInviter(call_back, objid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：阻塞

- 参数及类型：
  - call_back: [**`function`**](../enums.md#lua_type) 内部回调(缺省参数)
  - objid: [**`number`**](../enums.md#lua_type) 被邀请玩家Uin

- 返回值及类型：
  - uin: [**`number / nil`**](../enums.md#lua_type) 邀请人玩家Uin（失败时回调错误码number）

- 该方法的其他说明：
  获取玩家首次邀请人（阻塞接口，触发请求间隔10s）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local inviterUin = Player:GetFirstInviter(Player:GetHostUin())
```


## SetFishLineEndPoint [​](#setfishlineendpoint)

`Player:SetFishLineEndPoint(uin, x, y, z)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置玩家钓鱼线的终点坐标 `(x, y, z)`。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置玩家钓鱼线的终点坐标 (x, y, z)
    local result = Player:SetFishLineEndPoint(Player:GetHostUin(), 0, 0, 0)
    print(result)
```


## GetFoodLevel [​](#getfoodlevel)

`Player:GetFoodLevel(objid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`any`**](../enums.md#lua_type) 返回获取到的食物等级（类型：any）

- 该方法的其他说明：
  获取玩家的食物（饥饿）等级。取不到时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取玩家的食物（饥饿）等级
    local result = Player:GetFoodLevel(Player:GetHostUin())
    print(result)
```


## SetFoodLevel [​](#setfoodlevel)

`Player:SetFoodLevel(objid, foodLevel)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - foodLevel: [**`number`**](../enums.md#lua_type) 数值参数

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置玩家的食物（饥饿）等级。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置玩家的食物（饥饿）等级
    local result = Player:SetFoodLevel(Player:GetHostUin(), 0)
    print(result)
```


## HasFriend [​](#hasfriend)

`Player:HasFriend(reportid, playerid, friendid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：客户端数据

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - friendid: [**`number`**](../enums.md#lua_type) 目标玩家Uin

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功上报

- 该方法的其他说明：
  判断目标玩家是否为好友(阻塞接口)  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Player:HasFriend(Player:GetHostUin(), "123456")
```


## GetFriendList [​](#getfriendlist)

`Player:GetFriendList(reportid, uin, index, size)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：客户端数据
- **调用限制**（1 条）：
- ⏱ **按账号限频**（`[DevApiRType.Uin_TimeLimit]`）：`{ 10, "调用频繁，请稍后尝试！" }` —— 表形如 `{ 间隔, 附加参数 }`，间隔按 **uin（账号）** 单独计算，而不是按本机/本局。

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - index: [**`number`**](../enums.md#lua_type) 起始索引
  - size: [**`number`**](../enums.md#lua_type) 获取数量

- 返回值及类型：
  - totalnum: [**`number`**](../enums.md#lua_type) 好友总人数
  - friendlist: [**`table`**](../enums.md#lua_type) 好友列表{..,{name = string,uin = number,headframe = string,live = bool},...},...}

- 返回表字段：

  返回两个值：好友总人数 + 好友列表（元素结构如下）：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `uin` | number | 好友迷你号 |
  | `name` | string | 昵称 |
  | `headframe` | string | 头像框资源 |
  | `live` | boolean | 是否在线 |

  ```lua
  local totalnum, list = Player:GetFriendList(1, Player:GetHostUin(), 1, 20)
  for _, f in ipairs(list or {}) do print(f.uin, f.name, f.live) end
  ```

- 该方法的其他说明：
  分页取好友，把总人数和这一页好友信息回给主机。  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local reportid = 1
local playerid = Player:GetHostUin()

local totalnum, friendlist = Player:GetFriendList(reportid, playerid, 1, 20)
print("好友总数:", totalnum)

if friendlist then
    for _, f in ipairs(friendlist) do
        print(f.uin, f.name, f.headframe, f.live)
    end
end
```


## GetGameResults [​](#getgameresults)

`Player:GetGameResults(objid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`table`**](../enums.md#lua_type) 返回获取到的游戏结果（类型：table）；取值见[枚举参考 · `TeamResults`](../enums.md#cmpenv-teamresults)（共 4 项，如 `TeamResults.Win`）

- 返回表字段：

  返回游戏结果数据表（字段由玩法侧写入）：

  ```lua
  local result = Player:GetGameResults(Player:GetHostUin())
  ```

- 该方法的其他说明：
  获取指定玩家的对局结果（Win/Lose 等，对应 `TeamResults`）。取不到时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定玩家的对局结果（Win/Lose 等，对应 TeamResults）
    local result = Player:GetGameResults(Player:GetHostUin())
    print(result)
```


## SetGameResults [​](#setgameresults)

`Player:SetGameResults(objid, result)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - result: [**`number`**](../enums.md#lua_type) 游戏结果（TeamResults） TeamResults；取值见[枚举参考 · `TeamResults`](../enums.md#cmpenv-teamresults)（共 4 项，如 `TeamResults.Win`）

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  设置玩家的对局结果  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Player:SetGameResults(Player:GetHostUin(), TeamResults.Win)
```


## GetGameScore [​](#getgamescore)

`Player:GetGameScore(objid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 返回获取到的游戏分数（类型：number）

- 该方法的其他说明：
  获取指定玩家的游戏分数。取不到时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定玩家的游戏分数
    local result = Player:GetGameScore(Player:GetHostUin())
    print(result)
```


## SetGameScore [​](#setgamescore)

`Player:SetGameScore(objid, score)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - score: [**`number`**](../enums.md#lua_type) 数值

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置指定玩家的游戏分数（score 须为数字）。返回是否设置成功。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置指定玩家的游戏分数（score 须为数字）
    local result = Player:SetGameScore(Player:GetHostUin(), 100)
    print(result)
```


## SetGameWin [​](#setgamewin)

`Player:SetGameWin(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家Uin

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  结束游戏并将指定玩家设为胜者（会触发游戏结算）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Player:SetGameWin(Player:GetHostUin())
```


## SetGunActionState [​](#setgunactionstate)

`Player:SetGunActionState(objid, action, switch)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - action: [**`number`**](../enums.md#lua_type) 枪械动作枚举(GunActionBan) GunActionBan；取值见[枚举参考 · `GunActionBan`](../enums.md#cmpenv-gunactionban)（共 10 项，如 `GunActionBan.Equip`）
  - switch: [**`boolean`**](../enums.md#lua_type) 是否开启

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  开关玩家枪械相关能力（开火、开镜等，具体项见枚举 GunActionBan）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Player:SetGunActionState(Player:GetHostUin(), GunActionBan.AimFire, true)
```


## GetGunDamageType [​](#getgundamagetype)

`Player:GetGunDamageType(objid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 返回获取到的枪械伤害类型（类型：number）；取值见[枚举参考 · `GunDamageType`](../enums.md#cmpenv-gundamagetype)（共 4 项，如 `GunDamageType.Physics`）

- 该方法的其他说明：
  获取玩家当前手持自定义枪械的伤害类型。无枪械或取不到时返回 -1。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取玩家当前手持自定义枪械的伤害类型
    local result = Player:GetGunDamageType(Player:GetHostUin())
    print(result)
```


## CheckGunType [​](#checkguntype)

`Player:CheckGunType(objid, gunType)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - gunType: [**`number`**](../enums.md#lua_type) 枪械类型；传 0 表示「任意自定义枪械」

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回布尔值（true/false）表示判定结果

- 该方法的其他说明：
  检测玩家当前手持枪械是否为指定类型。`gunType` 传 0 表示「任意自定义枪械」；非枪械或类型不符返回 false。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 检测玩家当前手持枪械是否为指定类型
    local result = Player:CheckGunType(Player:GetHostUin(), 0)
    print(result)
```


## HasHandheldGun [​](#hashandheldgun)

`Player:HasHandheldGun(objid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_InternalApi"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回布尔值（true/false）表示判定结果

- 该方法的其他说明：
  判断玩家当前手持道具是否为自定义枪械（依据 `ItemDefCsv` 的 `IsDefCustomGun`）。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 判断玩家当前手持道具是否为自定义枪械（依据 ItemDefCsv 的 IsDefCustomGun）
    local result = Player:HasHandheldGun(Player:GetHostUin())
    print(result)
```


## SetHandOrToolAnimSpeed [​](#sethandortoolanimspeed)

`Player:SetHandOrToolAnimSpeed(uin, animtype, animid, speed)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - animtype: [**`number`**](../enums.md#lua_type) 类型/枚举；取值见[枚举参考 · `AnimMode`](../enums.md#cmpenv-animmode)（共 4 项，如 `AnimMode.Loop`）
  - animid: [**`number`**](../enums.md#lua_type) 动画ID
  - speed: [**`number`**](../enums.md#lua_type) 数值参数

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置手部第一人称动画的播放速度。`animtype` 传 `"hand"` 设置手部动画，传 `"handtool"` 设置武器动画。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置手部第一人称动画的播放速度
    local result = Player:SetHandOrToolAnimSpeed(Player:GetHostUin(), AnimMode.Loop, 1, 1)
    print(result)
```


## IsHandWeaponSpellEnhancementActive [​](#ishandweaponspellenhancementactive)

`Player:IsHandWeaponSpellEnhancementActive(uin, enhanceIndex)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - enhanceIndex: [**`number`**](../enums.md#lua_type) 强化方向索引(1-8)

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否激活

- 该方法的其他说明：
  判断玩家当前手持武器的铭刻法术强化方向是否激活 60403006  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local ret = Player:IsHandWeaponSpellEnhancementActive(uin, enhanceIndex)
```


## GetHorseRealID [​](#gethorserealid)

`Player:GetHorseRealID(reportid, playerid, horseid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：客户端数据
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_Player_GetHorseRealID"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - reportid: [**`number`**](../enums.md#lua_type) 上报ID
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - horseid: [**`number/table`**](../enums.md#lua_type) 商店坐骑ID，或坐骑ID数组（仅本地玩家有效）

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 返回获取到的坐骑真实ID（类型：number）

- 该方法的其他说明：
  把商店坐骑 ID（可能带等级）解析为「真实坐骑 ID」（匹配玩家已选等级）。仅本地玩家有效；`horseid` 支持单值或数组，取不到时返回 -1。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 把商店坐骑 ID（可能带等级）解析为「真实坐骑 ID」（匹配玩家已选等级）
    local result = Player:GetHorseRealID(1, Player:GetHostUin(), 0)
    print(result)
```


## GetHostUin [​](#gethostuin)

`Player:GetHostUin()`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - ret: [**`number / nil`**](../enums.md#lua_type) 玩家Uin

- 该方法的其他说明：
  获取房主Uin（云服/房间服环境优先走房主Uin）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local uin = Player:GetHostUin()
```


## SetItemAttAction [​](#setitemattaction)

`Player:SetItemAttAction(objid, itemid, atttype, switch)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - itemid: [**`number / string`**](../enums.md#lua_type) 道具ID或资源ID
  - atttype: [**`number`**](../enums.md#lua_type) 能力枚举(ItemAbility) ItemAbility；取值见[枚举参考 · `ItemAbility`](../enums.md#cmpenv-itemability)（共 2 项，如 `ItemAbility.Throw`）
  - switch: [**`boolean`**](../enums.md#lua_type) 是否开启

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  设置玩家道具能力开关（如是否可掉落，是否可丢弃）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Player:SetItemAttAction(Player:GetHostUin(), 10025, ItemAbility.Drop, true)
```


## IsMainPlayer [​](#ismainplayer)

`Player:IsMainPlayer(objid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回布尔值（true/false）表示判定结果

- 该方法的其他说明：
  判断指定玩家是否为本机主玩家。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 判断指定玩家是否为本机主玩家
    local result = Player:IsMainPlayer(Player:GetHostUin())
    print(result)
```


## GetMainPlayerUin [​](#getmainplayeruin)

`Player:GetMainPlayerUin()`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 返回获取到的主玩家玩家账号（类型：number）

- 该方法的其他说明：
  获取本机主玩家的 Uin。取不到时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取本机主玩家的 Uin
    Player:GetMainPlayerUin()
```


## GetMallModel [​](#getmallmodel)

`Player:GetMallModel(reportid, objid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - reportid: [**`number`**](../enums.md#lua_type) 上报ID
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回获取到的商城模型（类型：boolean）

- 该方法的其他说明：
  获取玩家当前使用中的外观（商城模型）信息字符串并上报主机，形如 `skin_<id>` / `avator_{...}` / `skinandpart_{...}`。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取玩家当前使用中的外观（商城模型）信息字符串并上报主机，形如 skin_<id> / avator_{...} / skinandpart_{...}
    local result = Player:GetMallModel(1, Player:GetHostUin())
    print(result)
```


## GetMapShopAllNoFinishOrder [​](#getmapshopallnofinishorder)

`Player:GetMapShopAllNoFinishOrder(uin, call_back)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - call_back: [**`function`**](../enums.md#lua_type) 结果回调 function(按场景 scene 分组的订单表)

- 返回值及类型：
  - result: [**`boolean/table`**](../enums.md#lua_type) 返回获取到的地图商店全部未完成顺序（类型：boolean/table）

- 该方法的其他说明：
  获取指定玩家所有未完成的地图商店订单，按场景 `scene` 分组后通过 `call_back(分组订单表)` 返回。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定玩家所有未完成的地图商店订单，按场景 scene 分组后通过 call_back(分组订单表) 返回
    local result = Player:GetMapShopAllNoFinishOrder(Player:GetHostUin(), function(data) end)
    print(result)
```


## CheckMapShopOrder [​](#checkmapshoporder)

`Player:CheckMapShopOrder(call_back, uin, orderid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - call_back: [**`function`**](../enums.md#lua_type) 结果回调 function(code, orderid, data)
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - orderid: [**`string`**](../enums.md#lua_type) 地图商店订单ID

- 返回值及类型：
  - result: [**`boolean/table`**](../enums.md#lua_type) 返回布尔值（true/false）表示判定结果

- 该方法的其他说明：
  向服务器查询指定地图商店订单的状态，结果通过 `call_back(code, orderid, data)` 回调。返回请求句柄。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 向服务器查询指定地图商店订单的状态，结果通过 call_back(code, orderid, data) 回调
    local result = Player:CheckMapShopOrder(function(code, orderid, data) end, Player:GetHostUin(), "orderid")
    print(result)
```


## GetMiniCurrency [​](#getminicurrency)

`Player:GetMiniCurrency(reportid, objid, itype)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：客户端数据

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - itype: [**`number`**](../enums.md#lua_type) 币种类型(MiniCurrency) MiniCurrency；取值见[枚举参考 · `MiniCurrency`](../enums.md#cmpenv-minicurrency)（共 4 项，如 `MiniCurrency.Star`）

- 返回值及类型：
  - num: [**`number`**](../enums.md#lua_type) 数量

- 该方法的其他说明：
  获取本地玩家迷你币数量(阻塞等待函数)  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 获取玩家迷你币数量

local result = Player:GetMiniCurrency(playerUin, MiniCurrency.MiniCoin)

print("迷你币数量",result)
```


## GetMiniVipLevel [​](#getminiviplevel)

`Player:GetMiniVipLevel(reportid, playerid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：客户端数据

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家Uin

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功上报

- 该方法的其他说明：
  获取玩家VIP等级  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local level = Player:GetMiniVipLevel(Player:GetHostUin())
```


## SetMobileVibrate [​](#setmobilevibrate)

`Player:SetMobileVibrate(playerid, time, amplitude)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - time: [**`number`**](../enums.md#lua_type) 震动时长(ms)
  - amplitude: [**`number`**](../enums.md#lua_type) 震动强度(1~255)

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  触发玩家手机震动  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Player:SetMobileVibrate(Player:GetHostUin(), 1, 20)
```


## GetNickname [​](#getnickname)

`Player:GetNickname(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家Uin

- 返回值及类型：
  - name: [**`string / nil`**](../enums.md#lua_type) 玩家昵称

- 该方法的其他说明：
  获取玩家昵称  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local name = Player:GetNickname(objid)
```


## SetNoClip [​](#setnoclip)

`Player:SetNoClip(uin, flag)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）｜ 调用类型：主机与客户端（源码首个 `ishost` 由框架自动传 `true`，开发者无需传）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - flag: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置玩家是否启用无碰撞（穿透）模式。`flag` 为开关。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置玩家是否启用无碰撞（穿透）模式
    local result = Player:SetNoClip(Player:GetHostUin(), 0)
    print(result)
```


## LoadObjectiveTaskInfoByCloudVar [​](#loadobjectivetaskinfobycloudvar)

`Player:LoadObjectiveTaskInfoByCloudVar(uin, jsonstr)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - jsonstr: [**`string`**](../enums.md#lua_type) 字符串

- 参数结构说明：

  **`jsonstr`**

  `jsonstr` 为**目标型任务**存档 JSON 文本（解析入口 `loadObjectiveTaskInfoByJson`）：

  ```lua
  Player:LoadObjectiveTaskInfoByCloudVar(Player:GetHostUin(), [=[{"taskid":1,"state":1}]=])
  ```

- 返回值及类型：
  - result: [**`any`**](../enums.md#lua_type) 返回获取到的目标任务信息云变量（类型：any）

- 该方法的其他说明：
  从云端变量的 JSON 字符串加载「目标任务」信息到指定玩家。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 从云端变量的 JSON 字符串加载「目标任务」信息到指定玩家
    local result = Player:LoadObjectiveTaskInfoByCloudVar(Player:GetHostUin(), [=[{"taskid":1,"state":1}]=])
    print(result)
```


## GetPersonInfo [​](#getpersoninfo)

`Player:GetPersonInfo(reportid, uin)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：客户端数据
- **调用限制**（2 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_Player_GetPersonInfo"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。
- ⏱ **按账号限频**（`[DevApiRType.Uin_TimeLimit]`）：`{ 5, "调用频繁，请稍后尝试！" }` —— 表形如 `{ 间隔, 附加参数 }`，间隔按 **uin（账号）** 单独计算，而不是按本机/本局。

- 参数及类型：
  - reportid: [**`number`**](../enums.md#lua_type) 上报ID
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin（仅本地玩家有效）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回获取到的个人信息（类型：boolean）

- 该方法的其他说明：
  获取指定玩家（仅本地玩家）的个人信息：人气值 `Popularity`、注册时间 `RegisterTime`、粉丝数 `FollowerCount`、关注数 `FollowingCount`，经主机上报返回。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定玩家（仅本地玩家）的个人信息：人气值 Popularity、注册时间 RegisterTime、粉丝数 FollowerCount、关注数 FollowingCount，经主机上报返回
    local result = Player:GetPersonInfo(1, 0)
    print(result)
```


## GetPlayerCostStatic [​](#getplayercoststatic)

`Player:GetPlayerCostStatic(call_back, playerid, tbegin, tend, costtype)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：阻塞
- **调用限制**（1 条）：
- ⏱ **按账号限频**（`[DevApiRType.Uin_TimeLimit]`）：`{ 5, "" }` —— 表形如 `{ 间隔, 附加参数 }`，间隔按 **uin（账号）** 单独计算，而不是按本机/本局。

- 参数及类型：
  - call_back: [**`function`**](../enums.md#lua_type) 内部回调(缺省参数)
  - playerid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - tbegin: [**`number`**](../enums.md#lua_type) 开始时间
  - tend: [**`number`**](../enums.md#lua_type) 结束时间
  - costtype: [**`number`**](../enums.md#lua_type) 查询类型（MiniCurrency） MiniCurrency；取值见[枚举参考 · `MiniCurrency`](../enums.md#cmpenv-minicurrency)（共 4 项，如 `MiniCurrency.Star`）

- 返回值及类型：
  - icount: [**`number`**](../enums.md#lua_type) 消费数量（-1表示失败）

- 该方法的其他说明：
  获取玩家消费统计（有5s冷却限制，频繁调用可能失败）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 获取玩家24小时内消耗的迷你币

local result = Player:GetPlayerCostStatic(Player:GetHostUin(), os.time() - 24 * 60 * 60, os.time(), MiniCurrency.MiniCoin)
```


## SetPolaroidViewVisible [​](#setpolaroidviewvisible)

`Player:SetPolaroidViewVisible(playerid, bvisible, hidepto)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - bvisible: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)
  - hidepto: [**`table`**](../enums.md#lua_type) 坐标表{x=,y=,z=}

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) （无返回值）

- 该方法的其他说明：
  显示或隐藏拍立得相机视角。`bvisible` 控制开关；`hidepto` 控制拍照按钮是否可见。无明确返回值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 显示或隐藏拍立得相机视角
    local hidepto = {
        -- 该表直接透传给引擎原生接口，源码未暴露字段；请按实际需求填写
    }
    Player:SetPolaroidViewVisible(Player:GetHostUin(), true, hidepto)
```


## GetRayOriginPos [​](#getrayoriginpos)

`Player:GetRayOriginPos(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家Uin

- 返回值及类型：
  - x: [**`number / nil`**](../enums.md#lua_type) 坐标x
  - y: [**`number / nil`**](../enums.md#lua_type) 坐标y
  - z: [**`number / nil`**](../enums.md#lua_type) 坐标z

- 该方法的其他说明：
  获取玩家射线检测起点位置  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x,y,z = Player:GetRayOriginPos(objid)
```


## CheckRealOwnerIsDeveloper [​](#checkrealownerisdeveloper)

`Player:CheckRealOwnerIsDeveloper()`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回布尔值（true/false）表示判定结果

- 该方法的其他说明：
  检测真实房主（Mod 作者）是否为开发者账号（结果带缓存，走 `AccountManager:dev_developer_info`）。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 检测真实房主（Mod 作者）是否为开发者账号（结果带缓存，走 AccountManager:dev_developer_info）
    Player:CheckRealOwnerIsDeveloper()
```


## GetRentCloudServerOwner [​](#getrentcloudserverowner)

`Player:GetRentCloudServerOwner()`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - uin: [**`number / nil`**](../enums.md#lua_type) 房主玩家Uin

- 该方法的其他说明：
  在租赁云房间中取当前房间房主是谁（仅租赁云服生效）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local uin = Player:GetRentCloudServerOwner()
```


## GetRevivePoint [​](#getrevivepoint)

`Player:GetRevivePoint(uin, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin

- 返回值及类型：
  - x: [**`number / nil`**](../enums.md#lua_type) 方块x
  - y: [**`number / nil`**](../enums.md#lua_type) 方块y
  - z: [**`number / nil`**](../enums.md#lua_type) 方块z

- 该方法的其他说明：
  获取玩家复活点的方块坐标  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x,y,z = Player:GetRevivePoint(uin)
```


## SetRevivePoint [​](#setrevivepoint)

`Player:SetRevivePoint(objid, x, y, z, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - x: [**`number`**](../enums.md#lua_type) 方块坐标x
  - y: [**`number`**](../enums.md#lua_type) 方块坐标y
  - z: [**`number`**](../enums.md#lua_type) 方块坐标z

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  设置玩家复活点（方块坐标）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Player:SetRevivePoint(Player:GetHostUin(), x, y, z)
```


## GetScreenSpacePos [​](#getscreenspacepos)

`Player:GetScreenSpacePos(reportid, playerid, x, y, z)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：客户端数据

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - x: [**`number`**](../enums.md#lua_type) 坐标x(cm)
  - y: [**`number`**](../enums.md#lua_type) 坐标y(cm)
  - z: [**`number`**](../enums.md#lua_type) 坐标z(cm)

- 返回值及类型：
  - result: [**`any`**](../enums.md#lua_type) 返回获取到的屏幕Space坐标（类型：any）

- 该方法的其他说明：
  根据玩家Uin与3D坐标计算屏幕2D坐标（需要注意这里的X、Y、Z需要将方块坐标*100后来使用，例如原方块坐标为（1 ，7 ，1），则需要传入（100，700，100），之后版本会新增接口替代该接口。）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local screenX, screenY = Player:GetScreenSpacePos(Player:GetHostUin(), x, y, z)
```


## GetScreenSpacePosV2 [​](#getscreenspaceposv2)

`Player:GetScreenSpacePosV2(reportid, playerid, x, y, z)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：客户端数据

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - x: [**`number`**](../enums.md#lua_type) 方块坐标x
  - y: [**`number`**](../enums.md#lua_type) 方块坐标y
  - z: [**`number`**](../enums.md#lua_type) 方块坐标z

- 返回值及类型：
  - result: [**`any`**](../enums.md#lua_type) 返回获取到的屏幕Space坐标V2（类型：any）

- 该方法的其他说明：
  根据玩家Uin与方块坐标计算屏幕2D坐标（不能高频调用）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local retX = Player:GetScreenSpacePosV2(playerid, x, y, z)
```


## GetSettingAbility [​](#getsettingability)

`Player:GetSettingAbility(playerid, itype)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - itype: [**`number`**](../enums.md#lua_type) 类型/枚举；取值见[枚举参考 · `GameSetting`](../enums.md#cmpenv-gamesetting)（共 4 项，如 `GameSetting.ScopeMode`）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回获取到的设置技能（类型：boolean）

- 该方法的其他说明：
  获取「设置界面某项（`itype`）是否允许玩家修改」的能力开关（`m_gameSettingAbility`）；未设置时默认 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取「设置界面某项（itype）是否允许玩家修改」的能力开关（m_gameSettingAbility）；未设置时默认 true
    local result = Player:GetSettingAbility(Player:GetHostUin(), GameSetting.ScopeMode)
    print(result)
```


## SetSettingAbility [​](#setsettingability)

`Player:SetSettingAbility(playerid, itype, enable)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - itype: [**`number`**](../enums.md#lua_type) 设置项(GameSetting) GameSetting；取值见[枚举参考 · `GameSetting`](../enums.md#cmpenv-gamesetting)（共 4 项，如 `GameSetting.ScopeMode`）
  - enable: [**`boolean`**](../enums.md#lua_type) 是否允许修改

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  允许或禁止玩家在设置界面里改某一项。  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 设置玩家相机抖动按钮不可点击

local result = Player:SetSettingAbility(playerUin, GameSetting.CameraShake,false)
```


## SetSettingEnable [​](#setsettingenable)

`Player:SetSettingEnable(playerid, itype, enable)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - itype: [**`number`**](../enums.md#lua_type) 设置项(GameSetting) GameSetting；取值见[枚举参考 · `GameSetting`](../enums.md#cmpenv-gamesetting)（共 4 项，如 `GameSetting.ScopeMode`）
  - enable: [**`boolean`**](../enums.md#lua_type) 是否开启

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否生效

- 该方法的其他说明：
  改游戏里某项开关（如开镜、镜头抖、自动跳等），并立刻生效到当前局。  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 设置玩家相机抖动关闭

local result = Player:SetSettingEnable(playerUin, GameSetting.CameraShake,false)
```


## GetShotcutIndex [​](#getshotcutindex)

`Player:GetShotcutIndex(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家Uin

- 返回值及类型：
  - ret: [**`number / nil`**](../enums.md#lua_type) 索引值

- 该方法的其他说明：
  获取玩家当前选中快捷栏索引（索引从1开始）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local index = Player:GetShotcutIndex(Player:GetHostUin())
```


## SetShotcutIndex [​](#setshotcutindex)

`Player:SetShotcutIndex(objid, index)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - index: [**`number`**](../enums.md#lua_type) 快捷栏索引（1~8）

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  设置玩家当前选中快捷栏索引（1~8）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Player:SetShotcutIndex(Player:GetHostUin(), 2)
```


## GetSkillCD [​](#getskillcd)

`Player:GetSkillCD(objid, itemid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - itemid: [**`number/string`**](../enums.md#lua_type) 道具类型ID，或道具资源ID字符串

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 返回获取到的技能冷却时间（类型：number）

- 该方法的其他说明：
  获取玩家指定道具技能的**剩余冷却时间**（内部 `GetItemSkillCD`）。`itemid` 支持资源 ID 字符串。取不到时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取玩家指定道具技能的**剩余冷却时间**（内部 GetItemSkillCD）
    local result = Player:GetSkillCD(Player:GetHostUin(), 0)
    print(result)
```


## SetSkillCD [​](#setskillcd)

`Player:SetSkillCD(objid, itemid, cd)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：主机与客户端（源码首个 `ishost` 由框架自动传 `true`，开发者无需传）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - itemid: [**`number / string`**](../enums.md#lua_type) 道具类型或资源id
  - cd: [**`number`**](../enums.md#lua_type) 冷却时间

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  设置道具技能冷却时间  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Player:SetSkillCD(Player:GetHostUin(), 12005, 10)
```


## GetSkillCurCD [​](#getskillcurcd)

`Player:GetSkillCurCD(objid, itemid, spellID)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - itemid: [**`number/string`**](../enums.md#lua_type) 道具类型ID，或道具资源ID字符串
  - spellID: [**`number`**](../enums.md#lua_type) 法术/铭刻技能ID（可空，传 0 表示默认）

- 返回值及类型：
  - result: [**`any`**](../enums.md#lua_type) 返回获取到的技能当前冷却时间（类型：any）

- 该方法的其他说明：
  获取玩家指定道具/法术技能的**当前剩余冷却时间**（内部 `getSkillCDNew`）。`itemid` 支持资源 ID 字符串；`spellID` 可空。取不到时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取玩家指定道具/法术技能的**当前剩余冷却时间**（内部 getSkillCDNew）
    local result = Player:GetSkillCurCD(Player:GetHostUin(), 0, 0)
    print(result)
```


## GetSkinIDByHorseID [​](#getskinidbyhorseid)

`Player:GetSkinIDByHorseID(horseid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - horseid: [**`number`**](../enums.md#lua_type) 坐骑ID

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 返回获取到的皮肤ID坐骑ID（类型：number）

- 该方法的其他说明：
  根据商店坐骑 ID 反查其对应的皮肤 ID（结果带缓存，遍历 `ChangeType` 为 1/3 的皮肤）。无对应时返回 0。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据商店坐骑 ID 反查其对应的皮肤 ID（结果带缓存，遍历 ChangeType 为 1/3 的皮肤）
    local result = Player:GetSkinIDByHorseID(1)
    print(result)
```


## GetSkinlist [​](#getskinlist)

`Player:GetSkinlist(call_back, uin, itype)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：阻塞
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_Player_GetSkinlist"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - call_back: [**`function`**](../enums.md#lua_type) 结果回调 function(infos)，infos 按查询类型返回皮肤/装扮/坐骑表
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - itype: [**`number`**](../enums.md#lua_type) 查询类型（枚举 MiniShopData：Skin/Avt/Mount/AllMountLevel）；取值见[枚举参考 · `MiniShopData`](../enums.md#cmpenv-minishopdata)（共 4 项，如 `MiniShopData.Skin`）

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) （无返回值）

- 该方法的其他说明：
  分页查询玩家拥有的皮肤/装扮/坐骑列表（`ReqPlayerShopInfo`）。`itype` 为查询类型（`MiniShopData`：Skin/Avt/Mount/AllMountLevel），结果通过 `call_back(infos)` 返回。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 分页查询玩家拥有的皮肤/装扮/坐骑列表（ReqPlayerShopInfo）
    Player:GetSkinlist(function(infos) end, Player:GetHostUin(), 0)
```


## GetSkinModelId [​](#getskinmodelid)

`Player:GetSkinModelId(uin)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin

- 返回值及类型：
  - result: [**`any`**](../enums.md#lua_type) 返回获取到的皮肤模型ID（类型：any）

- 该方法的其他说明：
  获取指定玩家当前皮肤对应的模型 ID（查 `RoleSkinCsv` 的 `Model` 字段）。取不到时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定玩家当前皮肤对应的模型 ID（查 RoleSkinCsv 的 Model 字段）
    local result = Player:GetSkinModelId(Player:GetHostUin())
    print(result)
```


## GetSkinSeatInfos [​](#getskinseatinfos)

`Player:GetSkinSeatInfos(reportid, uin, index, size)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：客户端数据
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_Player_GetSkinSeatInfos"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - reportid: [**`number`**](../enums.md#lua_type) 上报ID
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - index: [**`number`**](../enums.md#lua_type) 索引/列行号
  - size: [**`number`**](../enums.md#lua_type) 数值参数

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回获取到的皮肤座位信息（类型：boolean）

- 该方法的其他说明：
  分页获取玩家「皮肤方案（座位）」信息（仅本地玩家）。结果经主机上报返回：方案总数、本页皮肤字符串数组、方案名数组。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 分页获取玩家「皮肤方案（座位）」信息（仅本地玩家）
    local result = Player:GetSkinSeatInfos(1, Player:GetHostUin(), 1, { x = 10, y = 10, z = 10 })
    print(result)
```


## LoadTaskInfoByCloudVar [​](#loadtaskinfobycloudvar)

`Player:LoadTaskInfoByCloudVar(uin, jsonstr)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - jsonstr: [**`string`**](../enums.md#lua_type) 字符串

- 参数结构说明：

  **`jsonstr`**

  `jsonstr` 为任务存档 JSON 文本，由 `TaskSubSystem:loadTaskInfoByJson` 解析，
  字段需与任务导出结构一致（`taskid` / `state` 等）：

  ```lua
  Player:LoadTaskInfoByCloudVar(Player:GetHostUin(), [=[{"taskid":1,"state":1}]=])
  ```

- 返回值及类型：
  - result: [**`any`**](../enums.md#lua_type) 返回获取到的任务信息云变量（类型：any）

- 该方法的其他说明：
  从云端变量的 JSON 字符串加载「任务」信息到指定玩家。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

-- jsonstr：任务存档的 JSON 文本（与导出时的字段一致）
local ok = Player:LoadTaskInfoByCloudVar(playerid, [=[{"taskid":1,"state":1}]=])
print("载入任务:", ok)
```


## SetTaskTraceVisible [​](#settasktracevisible)

`Player:SetTaskTraceVisible(uin, bOpen)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - bOpen: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  显示或隐藏任务追踪界面（`bOpen` 为 true 显示）。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 显示或隐藏任务追踪界面（bOpen 为 true 显示）
    local result = Player:SetTaskTraceVisible(Player:GetHostUin(), true)
    print(result)
```


## GetTeam [​](#getteam)

`Player:GetTeam(objid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 返回获取到的队伍（类型：number）；取值见[枚举参考 · `AbsoluteCampType`](../enums.md#cmpenv-absolutecamptype)（共 12 项，如 `AbsoluteCampType.Noteam`）

- 该方法的其他说明：
  获取玩家所在队伍 ID。取不到时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取玩家所在队伍 ID
    local result = Player:GetTeam(Player:GetHostUin())
    print(result)
```


## SetTeam [​](#setteam)

`Player:SetTeam(objid, teamid, resetAttr)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - teamid: [**`number`**](../enums.md#lua_type) 队伍ID；取值见[枚举参考 · `AbsoluteCampType`](../enums.md#cmpenv-absolutecamptype)（共 12 项，如 `AbsoluteCampType.Noteam`）
  - resetAttr: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置玩家所在队伍。`resetAttr` 默认 true，表示是否重置玩家属性。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置玩家所在队伍
    local result = Player:SetTeam(Player:GetHostUin(), AbsoluteCampType.Noteam, false)
    print(result)
```


## GetTriggerOperateDisable [​](#gettriggeroperatedisable)

`Player:GetTriggerOperateDisable(uin, attr)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - attr: [**`number`**](../enums.md#lua_type) 属性

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回获取到的触发器（类型：boolean）

- 该方法的其他说明：
  获取触发器对指定玩家某项操作（`attr`）的禁用状态。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取触发器对指定玩家某项操作（attr）的禁用状态
    local result = Player:GetTriggerOperateDisable(Player:GetHostUin(), 1)
    print(result)
```


## SetTriggerOperateDisable [​](#settriggeroperatedisable)

`Player:SetTriggerOperateDisable(uin, attr, disable)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）｜ 调用类型：主机与客户端（源码首个 `ishost` 由框架自动传 `true`，开发者无需传）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - attr: [**`number`**](../enums.md#lua_type) 属性
  - disable: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置触发器对指定玩家某项操作（`attr` 为操作类型）的禁用状态（框架以主机端方式执行并同步下发）；`attr==4` 时会同步切换快捷栏显示。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置触发器对指定玩家某项操作（attr 为操作类型）的禁用状态（框架以主机端方式执行并同步下发）；attr==4 时会同步切换快捷栏显示
    local result = Player:SetTriggerOperateDisable(Player:GetHostUin(), 1, false)
    print(result)
```


## EnableUpdateRun [​](#enableupdaterun)

`Player:EnableUpdateRun(uin, enable)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - enable: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  启用/禁用**本机主玩家**的跑步更新（非主玩家返回 false）。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 启用/禁用**本机主玩家**的跑步更新（非主玩家返回 false）
    local result = Player:EnableUpdateRun(Player:GetHostUin(), true)
    print(result)
```


## GetViewMode [​](#getviewmode)

`Player:GetViewMode(reportid, uin)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：客户端数据

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin

- 返回值及类型：
  - ret: [**`number / nil`**](../enums.md#lua_type) 视角模式(ViewPortType)；取值见[枚举参考 · `ViewPortType`](../enums.md#cmpenv-viewporttype)（共 6 项，如 `ViewPortType.Main`）

- 该方法的其他说明：
  查询玩家当前视角模式  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local ret = Player:GetViewMode(uin)
```


## GetVisibleRange [​](#getvisiblerange)

`Player:GetVisibleRange(reportid, objid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：客户端数据
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_InternalApi"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - reportid: [**`number`**](../enums.md#lua_type) 上报ID
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回获取到的可见范围（类型：boolean）

- 该方法的其他说明：
  获取**本地玩家**的视野距离范围（`triggerglobaldata:GetPlayerCtlViewRange`，仅本地玩家有效，否则上报 Near 并返回 false）。返回范围值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取**本地玩家**的视野距离范围（triggerglobaldata:GetPlayerCtlViewRange，仅本地玩家有效，否则上报 Near 并返回 false）
    local result = Player:GetVisibleRange(1, Player:GetHostUin())
    print(result)
```


## SetVisibleRange [​](#setvisiblerange)

`Player:SetVisibleRange(objid, range)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_InternalApi"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - range: [**`number`**](../enums.md#lua_type) 视野距离范围（须为枚举 VDistanceRange 的值）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置**本地玩家**的视野距离范围（`range` 须为 `VDistanceRange` 枚举值，仅本地玩家有效）。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置**本地玩家**的视野距离范围（range 须为 VDistanceRange 枚举值，仅本地玩家有效）
    local result = Player:SetVisibleRange(Player:GetHostUin(), 0)
    print(result)
```


## GetWorldMapId [​](#getworldmapid)

`Player:GetWorldMapId(uin)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 返回获取到的世界地图ID（类型：number）

- 该方法的其他说明：
  获取指定玩家当前所在的世界/地图 ID（`getCurMapID`）。取不到时返回 0。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定玩家当前所在的世界/地图 ID（getCurMapID）
    local result = Player:GetWorldMapId(Player:GetHostUin())
    print(result)
```


## OpenActView [​](#openactview)

`Player:OpenActView(uin, actid, activatename, ...)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"trigger_api_MiraclesEventsPage"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - actid: [**`number`**](../enums.md#lua_type) 动作ID
  - activatename: [**`string`**](../enums.md#lua_type) 名称
  - ...: [**`any`**](../enums.md#lua_type) 可变参数

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回创建出的动作视角（失败为 nil）

- 该方法的其他说明：
  打开活动中心某个活动界面（`ActivityCenterInterface:OpenActBtnClickInMap`）。`actid` 活动 ID，`activatename` 活动名。返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 打开活动中心某个活动界面（ActivityCenterInterface:OpenActBtnClickInMap）
    local result = Player:OpenActView(Player:GetHostUin(), 1, "activity_summer", ...)
    print(result)
```


## OpenBoxByPos [​](#openboxbypos)

`Player:OpenBoxByPos(objid, x, y, z)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - x: [**`number / table`**](../enums.md#lua_type) 方块x坐标或坐标table
  - y: [**`number / nil`**](../enums.md#lua_type) 方块y坐标
  - z: [**`number / nil`**](../enums.md#lua_type) 方块z坐标

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  打开指定坐标处的箱子  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Player:OpenBoxByPos(Player:GetHostUin(), x, y, z)
```


## OpenDevGoodsBuyDetailedDialog [​](#opendevgoodsbuydetaileddialog)

`Player:OpenDevGoodsBuyDetailedDialog(objid, devGoodsId)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：主机与客户端（源码首个 `ishost` 由框架自动传 `true`，开发者无需传）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - devGoodsId: [**`number`**](../enums.md#lua_type) 商品ID

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  打开开发者商店商品详情页（仅开发者可用）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local ret = Player:OpenDevGoodsBuyDetailedDialog(objid, devGoodsId)
```


## OpenDevGoodsBuyDialog [​](#opendevgoodsbuydialog)

`Player:OpenDevGoodsBuyDialog(objid, devGoodsId, customDesc)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：主机与客户端（源码首个 `ishost` 由框架自动传 `true`，开发者无需传）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - devGoodsId: [**`number`**](../enums.md#lua_type) 商品ID
  - customDesc: [**`string`**](../enums.md#lua_type) 自定义商品描述

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  打开开发者商店商品购买弹框（开发者账号和自定义按钮点击事件可用）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local ret = Player:OpenDevGoodsBuyDialog(objid, devGoodsId, customDesc)
```


## OpenDevGoodsPage [​](#opendevgoodspage)

`Player:OpenDevGoodsPage(playerid, pagetype, pagetitle)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - pagetype: [**`number`**](../enums.md#lua_type) 页面枚举值(MiniShopPage) MiniShopPage；取值见[枚举参考 · `MiniShopPage`](../enums.md#cmpenv-minishoppage)（共 7 项，如 `MiniShopPage.Item`）
  - pagetitle: [**`string`**](../enums.md#lua_type) 页面标题

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  打开开发者商店页一级页面（仅开发者可用）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local ret = Player:OpenDevGoodsPage(playerid, pagetype, pagetitle)
```


## OpenDevStore [​](#opendevstore)

`Player:OpenDevStore(objid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家Uin

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  打开开发者商店（仅开发者可用）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local ret = Player:OpenDevStore(objid)
```


## OpenDevStoreTab [​](#opendevstoretab)

`Player:OpenDevStoreTab(objid, page, name)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - page: [**`string`**](../enums.md#lua_type) 分类页码
  - name: [**`string`**](../enums.md#lua_type) 分类名称

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  打开开发者商品二级分类页（仅开发者可用）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local ret = Player:OpenDevStoreTab(objid, page, name)
```


## OpenEquipFrame [​](#openequipframe)

`Player:OpenEquipFrame(uin, openType, level, mcoin, extraItemOdds, consumeOdds)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - openType: [**`number`**](../enums.md#lua_type) 装备类型
  - level: [**`number`**](../enums.md#lua_type) 装备等级
  - mcoin: [**`number`**](../enums.md#lua_type) 迷你币数量
  - extraItemOdds: [**`number`**](../enums.md#lua_type) 额外道具概率
  - consumeOdds: [**`number`**](../enums.md#lua_type) 消耗概率

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回创建出的装备帧（失败为 nil）

- 该方法的其他说明：
  打开装备工厂界面（`EquipFactoryFrame`，用于装备/枪械合成升级）。参数含装备类型 `openType`、等级 `level`、迷你币 `mcoin`、额外道具概率 `extraItemOdds`、消耗概率 `consumeOdds`。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 打开装备工厂界面（EquipFactoryFrame，用于装备/枪械合成升级）
    local result = Player:OpenEquipFrame(Player:GetHostUin(), 0, 0, 0, 0, 0)
    print(result)
```


## OpenFriendChatPage [​](#openfriendchatpage)

`Player:OpenFriendChatPage(playerid, uin2)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"trigger_api_SendGiftsToFriends"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - uin2: [**`number`**](../enums.md#lua_type) 玩家Uin

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回创建出的好友聊天页（失败为 nil）

- 该方法的其他说明：
  打开与指定好友的私聊界面（须已是好友且为本地玩家，否则提示并返回 false）。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 打开与指定好友的私聊界面（须已是好友且为本地玩家，否则提示并返回 false）
    local result = Player:OpenFriendChatPage(Player:GetHostUin(), Player:GetHostUin())
    print(result)
```


## OpenGunUpgradeFrame [​](#opengunupgradeframe)

`Player:OpenGunUpgradeFrame(uin)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回创建出的枪械帧（失败为 nil）

- 该方法的其他说明：
  打开枪械升级界面（`GunUpgradeFrame`）。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 打开枪械升级界面（GunUpgradeFrame）
    local result = Player:OpenGunUpgradeFrame(Player:GetHostUin())
    print(result)
```


## OpenInnerItemTips [​](#openinneritemtips)

`Player:OpenInnerItemTips(objid, content)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - content: [**`string`**](../enums.md#lua_type) 字符串内容

- 参数结构说明：

  **`content`**

  `content` 支持三种形态：

  | 形态 | 类型 | 说明 |
  | --- | --- | --- |
  | 表 | table | 内部 `JSON.encode` 后传给提示界面（推荐，字段见下） |
  | 资源 ID | string | 会先经 `Mod:GetCfgIdByAssetId` 换算成配置 ID |
  | `nil` | nil | 关闭当前道具提示 |

  表形态常用字段：`itemid`（道具 ID）、`num`（数量），其余字段由提示界面按道具类型读取。

  ```lua
  Player:OpenInnerItemTips(Player:GetHostUin(), { itemid = 11203, num = 1 })
  Player:OpenInnerItemTips(Player:GetHostUin(), nil)   -- 关闭
  ```

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回创建出的内部道具提示（失败为 nil）

- 该方法的其他说明：
  打开或关闭「道具提示」内置界面。`content` 传道具 ID / 资源 ID / 数据表时打开对应提示，传 nil 表示关闭。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

-- 传表（内部会 JSON.encode）或传资源ID字符串
Player:OpenInnerItemTips(playerid, { itemid = 11203, num = 1 })

-- 传 nil 表示关闭当前道具提示
-- Player:OpenInnerItemTips(playerid, nil)
```


## OpenInnerView [​](#openinnerview)

`Player:OpenInnerView(uin, iview, bopen, data)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：主机与客户端（源码首个 `ishost` 由框架自动传 `true`，开发者无需传）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - iview: [**`number`**](../enums.md#lua_type) 弹窗类型枚举(InnerPopUpview) InnerPopUpview；取值见[枚举参考 · `InnerPopUpview`](../enums.md#cmpenv-innerpopupview)（共 18 项，如 `InnerPopUpview.FollowTheAuthor`）
  - bopen: [**`boolean`**](../enums.md#lua_type) 是否打开
  - data: [**`any / nil`**](../enums.md#lua_type) 弹窗附加数据（如储物箱需传入位置）

- 参数结构说明：

  **`data`**

  `data` 的字段随 `iview` 变化：

  | `iview` | `data` 结构 | 说明 |
  | --- | --- | --- |
  | `InnerPopUpview.StorageBox` | `{ x, y, z }` | 储物箱方块坐标（必备，缺了直接返回 false；内部转 `OpenBoxByPos`） |
  | `InnerPopUpview.Atlas` | `number` | 传道具 ID 可直接定位到该道具图鉴 |
  | `InnerPopUpview.ItemTips` | 表 / 资源 ID / number | 传表为格子数据；number `<= 0` 视为关闭 |
  | 其他界面 | 由界面侧消费 | 主机端原样同步给客户端 `OpenInnerView` 调用 |

  ```lua
  Player:OpenInnerView(Player:GetHostUin(), InnerPopUpview.StorageBox, true,
      { x = 0, y = 50, z = 0 })
  ```

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  控制玩家侧游戏内弹窗显示与隐藏  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

if Player:OpenInnerView(playerid, InnerPopUpview.StorageBox, true, { x = 0, y = 50, z = 0 }) then
    print("打开储物箱界面")
end

-- 关闭同一界面
-- Player:OpenInnerView(playerid, InnerPopUpview.StorageBox, false)
```


## AddMagazine [​](#addmagazine)

`Player:AddMagazine(uin, num)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_InternalApi"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - num: [**`number`**](../enums.md#lua_type) 数量

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  为玩家当前手持的自定义枪械装填指定数量的子弹（内部 `doReloadWithoutCheck`）。返回是否装填成功。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 为玩家当前手持的自定义枪械装填指定数量的子弹（内部 doReloadWithoutCheck）
    local result = Player:AddMagazine(Player:GetHostUin(), 1)
    print(result)
```


## GenMapShopBaseInfo [​](#genmapshopbaseinfo)

`Player:GenMapShopBaseInfo(uin, scene, payment, paynum, itemids, itemnums, extends, call_back)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - scene: [**`string`**](../enums.md#lua_type) 场景标识（用于区分不同商店来源）
  - payment: [**`number`**](../enums.md#lua_type) 支付方式（枚举 MiniCurrency：MiniBean/MiniPoint/MiniCoin）；取值见[枚举参考 · `MiniCurrency`](../enums.md#cmpenv-minicurrency)（共 4 项，如 `MiniCurrency.Star`）
  - paynum: [**`number`**](../enums.md#lua_type) 支付金额
  - itemids: [**`number/table`**](../enums.md#lua_type) 道具ID，或道具ID数组
  - itemnums: [**`number/table`**](../enums.md#lua_type) 数量，或与 itemids 等长的数量数组
  - extends: [**`table`**](../enums.md#lua_type) 扩展参数表
  - call_back: [**`function`**](../enums.md#lua_type) 结果回调（当前实现未使用）

- 参数结构说明：

  **`itemids`**

  `itemids` / `itemnums` / `extends` 三个表按下标一一对应：

  | 参数 | 类型 | 说明 |
  | --- | --- | --- |
  | `itemids` | table | 商品道具 ID 数组 |
  | `itemnums` | table | 与 `itemids` 对应的数量数组 |
  | `extends` | table | 附加信息数组（可为空表） |

  ```lua
  Player:GenMapShopBaseInfo(Player:GetHostUin(), 1, 1, 1, { 11203 }, { 1 }, { })
  ```

- 返回值及类型：
  - result: [**`boolean/table`**](../enums.md#lua_type) 返回创建出的地图商店基础信息（失败为 nil）

- 返回表字段：

  返回地图商店**下单信息表**（`payment` 非法或道具参数非法返回 `false`）；`PayMapShopOrder` 内部也会调用本方法并用其结果下单：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `uin` | number | 下单玩家 Uin |
  | `payid` | number | 货币类型转换值：`MiniBean = 0`、`MiniPoint = 1`、`MiniCoin = 2` |
  | `paynum` | number | 支付数量 |
  | `goods` | string | 商品信息的 Base64 文本（由 `table2json` 的 `type` / `items` / `extends` 编码而来） |
  | `goods_md5` | string | `goods` 的 MD5 |
  | `orderid` | string | 订单号，格式 `年-MD5`（`info` 的 JSON 拼接服务器时间后取 MD5） |

  ```lua
  local info = Player:GenMapShopBaseInfo(Player:GetHostUin(), "default",
      MiniCurrency.MiniBean, 100, { 11203 }, { 1 }, { })

  if info and info ~= false then
      print(info.orderid, info.payid, info.paynum)
  end
  ```

- 该方法的其他说明：
  构造地图商店订单基础信息表（含支付方式、金额、道具清单、场景、扩展参数；订单号 `orderid` 由内容 + 时间做 md5 生成）。`payment` 取 `MiniCurrency`（MiniBean/MiniPoint/MiniCoin）；`itemids`/`itemnums` 支持单值或等长数组。返回 info 表；参数不合法返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 构造地图商店订单基础信息表（含支付方式、金额、道具清单、场景、扩展参数；订单号 orderid 由内容 + 时间做 md5 生成）
    local result = Player:GenMapShopBaseInfo(Player:GetHostUin(), "scene", 0, 0, 0, 0, {}, function(info) end)
    print(result)
```


## OpenMiniShopItemPage [​](#openminishopitempage)

`Player:OpenMiniShopItemPage(playerid, itype, itemid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_Player_OpenMiniShopItemPage"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - itype: [**`number`**](../enums.md#lua_type) 类型/枚举；取值见[枚举参考 · `MiniShopData`](../enums.md#cmpenv-minishopdata)（共 4 项，如 `MiniShopData.Skin`）
  - itemid: [**`number/string`**](../enums.md#lua_type) 道具ID

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回创建出的小商店道具页（失败为 nil）

- 该方法的其他说明：
  打开迷你商城某个商品的详情页。`itype` 区分皮肤/坐骑（`MiniShopData`）。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 打开迷你商城某个商品的详情页
    local result = Player:OpenMiniShopItemPage(Player:GetHostUin(), MiniShopData.Skin, 11203)
    print(result)
```


## OpenMiniShopPage [​](#openminishoppage)

`Player:OpenMiniShopPage(playerid, itype, itype2, itemid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_Player_OpenMiniShopPage"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - itype: [**`number`**](../enums.md#lua_type) 类型/枚举；取值见[枚举参考 · `MiniShopDetail`](../enums.md#cmpenv-minishopdetail)（共 20 项，如 `MiniShopDetail.Recommend`）
  - itype2: [**`number`**](../enums.md#lua_type) 二级页类型（MiniViewSecondTab）；取值见[枚举参考 · `MiniViewSecondTab`](../enums.md#cmpenv-miniviewsecondtab)（共 5 项，如 `MiniViewSecondTab.Skin`）
  - itemid: [**`number`**](../enums.md#lua_type) 商品ID

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回创建出的小商店页（失败为 nil）

- 该方法的其他说明：
  跳转迷你商城指定一级页（`itype`），可带二级页 `itype2` 与商品 `itemid`。返回跳转结果。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 跳转迷你商城指定一级页（itype），可带二级页 itype2 与商品 itemid
    local result = Player:OpenMiniShopPage(Player:GetHostUin(), MiniShopDetail.Recommend, 0, 0)
    print(result)
```


## OpenMiniShopWarehousePage [​](#openminishopwarehousepage)

`Player:OpenMiniShopWarehousePage(playerid, itype, itype2, itemid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_Player_OpenMiniShopWarehousePage"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - itype: [**`number`**](../enums.md#lua_type) 类型/枚举；取值见[枚举参考 · `MiniShopWarehouse`](../enums.md#cmpenv-minishopwarehouse)（共 8 项，如 `MiniShopWarehouse.Appearance`）
  - itype2: [**`number`**](../enums.md#lua_type) 二级页类型（MiniViewSecondTab）；取值见[枚举参考 · `MiniViewSecondTab`](../enums.md#cmpenv-miniviewsecondtab)（共 5 项，如 `MiniViewSecondTab.Skin`）
  - itemid: [**`number`**](../enums.md#lua_type) 商品ID

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回创建出的小商店仓库页（失败为 nil）

- 该方法的其他说明：
  跳转迷你商城「仓库」页。`itype` 为仓库分类（`MiniShopWarehouse`），可带二级页与商品 ID。返回跳转结果。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 跳转迷你商城「仓库」页
    local result = Player:OpenMiniShopWarehousePage(Player:GetHostUin(), MiniShopWarehouse.Appearance, 0, 0)
    print(result)
```


## OpenShopGiveGiftView [​](#openshopgivegiftview)

`Player:OpenShopGiveGiftView(playerid, giveuin)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"trigger_api_SendGiftsToFriends"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - giveuin: [**`number`**](../enums.md#lua_type) 玩家Uin

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回创建出的商店礼物视角（失败为 nil）

- 该方法的其他说明：
  打开好友赠礼界面（`FriendGiftDataMgr:OpenGiftUI`）。`giveuin` 为受赠玩家 Uin（默认 0）。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 打开好友赠礼界面（FriendGiftDataMgr:OpenGiftUI）
    local result = Player:OpenShopGiveGiftView(Player:GetHostUin(), Player:GetHostUin())
    print(result)
```


## OpenShopMiniCoinView [​](#openshopminicoinview)

`Player:OpenShopMiniCoinView(uin)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回创建出的商店小金币视角（失败为 nil）

- 该方法的其他说明：
  打开迷你币充值界面（按国内外环境选择不同充值页）。返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 打开迷你币充值界面（按国内外环境选择不同充值页）
    local result = Player:OpenShopMiniCoinView(Player:GetHostUin())
    print(result)
```


## OpenShopSkinBuyDialog [​](#openshopskinbuydialog)

`Player:OpenShopSkinBuyDialog(playerid, skins)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"trigger_api_SkinTrialShop"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - skins: [**`number/table`**](../enums.md#lua_type) 单个皮肤ID(number)，或含 `skins`/`horse` 键的配置表

- 参数结构说明：

  **`skins`**

  `skins` 为皮肤 ID 数组：

  ```lua
  Player:OpenShopSkinBuyDialog(Player:GetHostUin(), { 1001, 1002 })
  ```

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回创建出的商店皮肤对话框（失败为 nil）

- 该方法的其他说明：
  打开皮肤购买弹框。`skins` 传单个皮肤 ID(number) 时按单皮肤购买；传表时支持 `skins`/`horse` 键的皮肤/坐骑列表。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 打开皮肤购买弹框
    local result = Player:OpenShopSkinBuyDialog(Player:GetHostUin(), 0)
    print(result)
```


## OpenShopTryOnView [​](#openshoptryonview)

`Player:OpenShopTryOnView(playerid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"trigger_api_SkinTrialShop"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回创建出的商店On视角（失败为 nil）

- 该方法的其他说明：
  打开商店「试穿」界面（`MapStoreInterface:OpenShopTryUI`）。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 打开商店「试穿」界面（MapStoreInterface:OpenShopTryUI）
    local result = Player:OpenShopTryOnView(Player:GetHostUin())
    print(result)
```


## AppendSpeed [​](#appendspeed)

`Player:AppendSpeed(objid, x, y, z)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回速度（类型：boolean）

- 该方法的其他说明：
  给玩家叠加一个瞬时速度向量 `(x, y, z)`（单位：格/秒）。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 给玩家叠加一个瞬时速度向量 (x, y, z)（单位：格/秒）
    local result = Player:AppendSpeed(Player:GetHostUin(), 0, 0, 0)
    print(result)
```


## OpenSummerActView [​](#opensummeractview)

`Player:OpenSummerActView(...)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - ...: [**`any`**](../enums.md#lua_type) 可变参数

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回创建出的夏日活动视角（失败为 nil）

- 该方法的其他说明：
  打开夏日活动界面（服务端为空实现，直接返回 true）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 打开夏日活动界面（服务端为空实现，直接返回 true）
    local result = Player:OpenSummerActView(...)
    print(result)
```


## OpenTaskMainUI [​](#opentaskmainui)

`Player:OpenTaskMainUI(uin)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) （无返回值）

- 该方法的其他说明：
  打开任务主界面（角色属性界面第 3 页）。无返回值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 打开任务主界面（角色属性界面第 3 页）
    Player:OpenTaskMainUI(Player:GetHostUin())
```


## OpenTaskTraceUI [​](#opentasktraceui)

`Player:OpenTaskTraceUI(uin)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) （无返回值）

- 该方法的其他说明：
  打开任务追踪界面（触发追踪按钮点击）。无返回值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 打开任务追踪界面（触发追踪按钮点击）
    Player:OpenTaskTraceUI(Player:GetHostUin())
```


## InitTriggerGlobalData [​](#inittriggerglobaldata)

`Player:InitTriggerGlobalData()`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) （无返回值）

- 该方法的其他说明：
  初始化触发器全局数据管理器（取 `TriggerScriptMgr` 单例的 GlobalDataMgr），供触发器相关接口使用。无返回值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 初始化触发器全局数据管理器（取 TriggerScriptMgr 单例的 GlobalDataMgr），供触发器相关接口使用
    Player:InitTriggerGlobalData()
```


## OpenUIView [​](#openuiview)

`Player:OpenUIView(objid, uiname, effectid, time)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - uiname: [**`number`**](../enums.md#lua_type) 自定义UIID
  - effectid: [**`number / nil`**](../enums.md#lua_type) 动作ID(可缺省)
  - time: [**`number / nil`**](../enums.md#lua_type) 动画时间(可缺省)

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  打开一个自定义UI界面（可选播放动作与动画时间）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Player:OpenUIView(Player:GetHostUin(), "7482986899365911542-22886")
```


## RemoveBackpackItem [​](#removebackpackitem)

`Player:RemoveBackpackItem(objid, itemid, num)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - itemid: [**`number/string`**](../enums.md#lua_type) 道具类型ID，或道具资源ID字符串
  - num: [**`number`**](../enums.md#lua_type) 数量

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  从玩家背包移除指定道具 `num` 个。`itemid` 支持道具类型 ID 或资源 ID 字符串。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 从玩家背包移除指定道具 num 个
    local result = Player:RemoveBackpackItem(Player:GetHostUin(), 0, 1)
    print(result)
```


## ResetCameraAttr [​](#resetcameraattr)

`Player:ResetCameraAttr(playerid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家Uin

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  重置玩家摄像机到默认状态  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Player:ResetCameraAttr(Player:GetHostUin())
```


## CloseGunUpgradeFrame [​](#closegunupgradeframe)

`Player:CloseGunUpgradeFrame(uin)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  关闭枪械升级界面（`GunUpgradeFrameAutoGen`）。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 关闭枪械升级界面（GunUpgradeFrameAutoGen）
    local result = Player:CloseGunUpgradeFrame(Player:GetHostUin())
    print(result)
```


## ClearMotion [​](#clearmotion)

`Player:ClearMotion(uin)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  清空玩家运动趋势（配合“禁止移动”使用）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Player:ClearMotion(Player:GetHostUin())
```


## RemovePlayer [​](#removeplayer)

`Player:RemovePlayer(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家Uin

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  让玩家输掉本局并离开当前对局。  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local ret = Player:RemovePlayer(objid)
```


## CloseRoleAttrFrame [​](#closeroleattrframe)

`Player:CloseRoleAttrFrame(uin)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  关闭角色属性界面（等价于点击其关闭按钮 `RoleAttrFrameCloseBtn_OnClick`）。返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 关闭角色属性界面（等价于点击其关闭按钮 RoleAttrFrameCloseBtn_OnClick）
    local result = Player:CloseRoleAttrFrame(Player:GetHostUin())
    print(result)
```


## ClearTaskDirtyState [​](#cleartaskdirtystate)

`Player:ClearTaskDirtyState()`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  清除任务子系统的「脏标记」状态（配合脏标记任务查询接口使用）。返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 清除任务子系统的「脏标记」状态（配合脏标记任务查询接口使用）
    Player:ClearTaskDirtyState()
```


## ResetTriggerGlobalData [​](#resettriggerglobaldata)

`Player:ResetTriggerGlobalData()`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) （无返回值）

- 该方法的其他说明：
  把本局开始前记录的游戏设置（`m_gameSettingOldEnable`）逐项恢复，用于撤销触发器对玩家设置的改动。无返回值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 把本局开始前记录的游戏设置（m_gameSettingOldEnable）逐项恢复，用于撤销触发器对玩家设置的改动
    Player:ResetTriggerGlobalData()
```


## PlayActInHand [​](#playactinhand)

`Player:PlayActInHand(playerid, animid, playmode)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - animid: [**`number`**](../enums.md#lua_type) 动作ID
  - playmode: [**`number`**](../enums.md#lua_type) 播放模式；取值见[枚举参考 · `AnimMode`](../enums.md#cmpenv-animmode)（共 4 项，如 `AnimMode.Loop`）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  在玩家手部播放指定动作。`animid` 动作 ID，`playmode` 播放模式。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 在玩家手部播放指定动作
    local result = Player:PlayActInHand(Player:GetHostUin(), 0, 0)
    print(result)
```


## PlayAdvertising [​](#playadvertising)

`Player:PlayAdvertising(objid, adname)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（1 条）：
- ⏱ **按账号限频**（`[DevApiRType.Uin_TimeLimit]`）：`{ 90, "调用频繁，请稍后尝试！" }` —— 表形如 `{ 间隔, 附加参数 }`，间隔按 **uin（账号）** 单独计算，而不是按本机/本局。

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - adname: [**`string`**](../enums.md#lua_type) 广告名称

- 返回值及类型：
  - code: [**`number`**](../enums.md#lua_type) 执行结果(ErrorCode) ErrorCode
  - objid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - adname: [**`string`**](../enums.md#lua_type) 广告名称

- 该方法的其他说明：
  触发器播放广告接口  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local code,uin,adname = Player:PlayAdvertising(Player:GetHostUin(),'测试广告')

if code == ErrorCode.OK then

    print("广告播放成功")

else

    print("广告播放失败")

end
```


## PlayAdvertising_OnClient [​](#playadvertising_onclient)

`Player:PlayAdvertising_OnClient(reportid, objid, adname)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - reportid: [**`number`**](../enums.md#lua_type) 上报ID
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - adname: [**`string`**](../enums.md#lua_type) 名称

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  在客户端触发播放广告（`adname` 为广告名，会先做多语言翻译）。成功/失败分别通过回调回报，并经 `reportid` 上报结果。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 在客户端触发播放广告（adname 为广告名，会先做多语言翻译）
    local result = Player:PlayAdvertising_OnClient(1, Player:GetHostUin(), "ad_banner")
    print(result)
```


## PlayAdvertisingCallback [​](#playadvertisingcallback)

`Player:PlayAdvertisingCallback(objid, adname, callback)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - adname: [**`string`**](../enums.md#lua_type) 名称
  - callback: [**`function`**](../enums.md#lua_type) 回调函数

- 返回值及类型：
  - result: [**`boolean/number/table`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  播放广告并在结束后执行 `callback` 回调（内部注册一次性 Task）。返回请求结果。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 播放广告并在结束后执行 callback 回调（内部注册一次性 Task）
    local result = Player:PlayAdvertisingCallback(Player:GetHostUin(), "ad_banner", function(result) print(result) end)
    print(result)
```


## PlayAnimById [​](#playanimbyid)

`Player:PlayAnimById(playerid, id)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - id: [**`number/string`**](../enums.md#lua_type) ID

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  为指定玩家播放指定 ID 的动画（`player:playAnim`）。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 为指定玩家播放指定 ID 的动画（player:playAnim）
    local result = Player:PlayAnimById(Player:GetHostUin(), 1)
    print(result)
```


## StopAnimById [​](#stopanimbyid)

`Player:StopAnimById(playerid, id)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - id: [**`number/string`**](../enums.md#lua_type) ID

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  停止指定玩家正在播放的指定 ID 动画（`player:stopAnim`）。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 停止指定玩家正在播放的指定 ID 动画（player:stopAnim）
    local result = Player:StopAnimById(Player:GetHostUin(), 1)
    print(result)
```


## ShowFishLine [​](#showfishline)

`Player:ShowFishLine(uin, bShow)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - bShow: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  显示或隐藏玩家的钓鱼线（`bShow` 默认 true）。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 显示或隐藏玩家的钓鱼线（bShow 默认 true）
    local result = Player:ShowFishLine(Player:GetHostUin(), true)
    print(result)
```


## SendFriendApply [​](#sendfriendapply)

`Player:SendFriendApply(playerid, uin2)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步
- **调用限制**（1 条）：
- ⏱ **按账号限频**（`[DevApiRType.Uin_TimeLimit]`）：`{ 10, "" }` —— 表形如 `{ 间隔, 附加参数 }`，间隔按 **uin（账号）** 单独计算，而不是按本机/本局。

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - uin2: [**`number`**](../enums.md#lua_type) 目标玩家Uin

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  向指定玩家发送好友申请  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Player:SendFriendApply(Player:GetHostUin(), friendUin)
```


## PlayHandAnim [​](#playhandanim)

`Player:PlayHandAnim(uin, animid, speed, playmode, crassfade)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - animid: [**`number`**](../enums.md#lua_type) 动画ID
  - speed: [**`number`**](../enums.md#lua_type) 数值参数
  - playmode: [**`number`**](../enums.md#lua_type) 模式；取值见[枚举参考 · `AnimMode`](../enums.md#cmpenv-animmode)（共 4 项，如 `AnimMode.Loop`）
  - crassfade: [**`number`**](../enums.md#lua_type) 数值/枚举

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  在**本机主玩家**手部播放第一人称动画（`FpsPlayAnim`）。`speed` 默认 1、`playmode` 默认 1、`crassfade` 默认 0.2。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 在**本机主玩家**手部播放第一人称动画（FpsPlayAnim）
    local result = Player:PlayHandAnim(Player:GetHostUin(), 1, 1, AnimMode.Loop, 0)
    print(result)
```


## StopHandAnim [​](#stophandanim)

`Player:StopHandAnim(uin, animid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - animid: [**`number`**](../enums.md#lua_type) 动画ID

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  停止本机主玩家手部的指定第一人称动画（`FpsStopAnim`）。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 停止本机主玩家手部的指定第一人称动画（FpsStopAnim）
    local result = Player:StopHandAnim(Player:GetHostUin(), 1)
    print(result)
```


## PlayHandToolAnim [​](#playhandtoolanim)

`Player:PlayHandToolAnim(uin, animid, speed, playmode, crassfade)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - animid: [**`number`**](../enums.md#lua_type) 动画ID
  - speed: [**`number`**](../enums.md#lua_type) 数值参数
  - playmode: [**`number`**](../enums.md#lua_type) 模式；取值见[枚举参考 · `AnimMode`](../enums.md#cmpenv-animmode)（共 4 项，如 `AnimMode.Loop`）
  - crassfade: [**`number`**](../enums.md#lua_type) 数值/枚举

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  在**本机主玩家**手部播放第一人称**武器**动画（`FpsPlayAnimWeapon`）。参数同 `PlayHandAnim`。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 在**本机主玩家**手部播放第一人称**武器**动画（FpsPlayAnimWeapon）
    local result = Player:PlayHandToolAnim(Player:GetHostUin(), 1, 1, AnimMode.Loop, 0)
    print(result)
```


## StopHandToolAnim [​](#stophandtoolanim)

`Player:StopHandToolAnim(uin, animid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - animid: [**`number`**](../enums.md#lua_type) 动画ID

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  停止本机主玩家手部的指定第一人称武器动画（`FpsStopAnimWeapon`）。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 停止本机主玩家手部的指定第一人称武器动画（FpsStopAnimWeapon）
    local result = Player:StopHandToolAnim(Player:GetHostUin(), 1)
    print(result)
```


## PlayMusic [​](#playmusic)

`Player:PlayMusic(objid, musicId, volume, pitch, isLoop)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - musicId: [**`string`**](../enums.md#lua_type) 声音ID
  - volume: [**`number`**](../enums.md#lua_type) 音量
  - pitch: [**`number`**](../enums.md#lua_type) 音调
  - isLoop: [**`boolean`**](../enums.md#lua_type) 是否循环

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  对玩家播放2D背景音乐  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Player:PlayMusic(Player:GetHostUin(), 10002, 100, 1, false)
```


## PauseMusic [​](#pausemusic)

`Player:PauseMusic(objid, musicId, pause)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - musicId: [**`string`**](../enums.md#lua_type) 声音ID
  - pause: [**`boolean`**](../enums.md#lua_type) true暂停/false恢复

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  暂停或恢复玩家播放的背景音乐  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Player:PauseMusic(Player:GetHostUin(), 10002, true)
```


## StopMusic [​](#stopmusic)

`Player:StopMusic(objid, musicId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - musicId: [**`string`**](../enums.md#lua_type) 声音ID

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  停止玩家播放的2D背景音乐  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Player:StopMusic(Player:GetHostUin(), 10002)
```


## StopShakeCamera [​](#stopshakecamera)

`Player:StopShakeCamera(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家Uin

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  停止抖动玩家镜头  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Player:StopShakeCamera(Player:GetHostUin())
```


## SyncTriggerData [​](#synctriggerdata)

`Player:SyncTriggerData(playerid, customuievent)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）｜ 调用类型：主机与客户端（源码首个 `ishost` 由框架自动传 `true`，开发者无需传）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - customuievent: [**`string`**](../enums.md#lua_type) 文本/事件

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回触发器数据（类型：boolean）

- 该方法的其他说明：
  同步触发器的自定义 UI 事件过滤数据：解析 `customuievent`（编码数据）并逐条设置触发器事件过滤器。无返回值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 同步触发器的自定义 UI 事件过滤数据：解析 customuievent（编码数据）并逐条设置触发器事件过滤器
    local result = Player:SyncTriggerData(Player:GetHostUin(), "custom_event_name")
    print(result)
```


## HideUIView [​](#hideuiview)

`Player:HideUIView(objid, uiname, effectid, time)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - uiname: [**`number`**](../enums.md#lua_type) 自定义UIID
  - effectid: [**`number / nil`**](../enums.md#lua_type) 动作ID(可缺省)
  - time: [**`number / nil`**](../enums.md#lua_type) 动画时间(可缺省)

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  隐藏一个自定义UI界面（可选播放动作与动画时间）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Player:HideUIView(Player:GetHostUin(), "7482986899365911542-22886")
```


## TeleportHome [​](#teleporthome)

`Player:TeleportHome(objid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回家园（类型：boolean）

- 该方法的其他说明：
  把指定玩家传送回其家园。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 把指定玩家传送回其家园
    local result = Player:TeleportHome(Player:GetHostUin())
    print(result)
```


## UseItem [​](#useitem)

`Player:UseItem(objid, itemid, status, onshift)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - itemid: [**`number/string`**](../enums.md#lua_type) 道具类型ID，或道具资源ID字符串
  - status: [**`number`**](../enums.md#lua_type) 使用状态
  - onshift: [**`boolean`**](../enums.md#lua_type) 是否处于潜行（按住 Shift）状态

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回道具（类型：boolean）

- 该方法的其他说明：
  让玩家使用指定道具。`itemid` 支持道具类型 ID 或资源 ID 字符串；`status`、`onshift` 为使用状态参数。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 让玩家使用指定道具
    local result = Player:UseItem(Player:GetHostUin(), 0, 0, false)
    print(result)
```


## RefreshItemTips [​](#refreshitemtips)

`Player:RefreshItemTips(uin, itemData)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - itemData: [**`table`**](../enums.md#lua_type) 表/数据

- 参数结构说明：

  **`itemData`**

  `itemData` 为道具提示界面的数据表（界面未打开时调用无效）：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `level` | number | 等级角标，`> 0` 才显示；角标已由格子数据显示时不会覆盖 |
  | `typeName` | string | 类型标签文字（如「武器」） |
  | `starColors` | table | 星级数组：`1` 铜、`2` 银、`3` 金、`4` 钻石、`5` 彩虹，其它值显示灰星 |
  | `attrs` | table | 属性行文本数组 |
  | `attrType` | string | **必填且只认 `"tool"` / `"projectile"` / `"food"`**：前两者黄色、`food` 绿色；其它值或留空时 `attrs` 不会显示 |
  | `entryList` | table | 词条数组（绿色，支持 UBB） |
  | `entryTitle` | string | 词条分组标题，默认「词条」 |

  ```lua
  Player:RefreshItemTips(Player:GetHostUin(), {
      level = 1, typeName = "武器", attrType = "tool",
      attrs = { "攻击力 +10" },
      starColors = { 3, 3, 2 },
      entryList = { "命中时 10% 概率点燃" },
      entryTitle = "词条",
  })
  ```

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回道具提示（类型：boolean）

- 该方法的其他说明：
  刷新当前**正在显示**的道具提示界面内容（`itemData` 为道具信息表）；提示界面未打开或控件不存在时返回 false。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

local itemData = {
    level = 1,
    typeName = "武器",
    starColors = { 3, 3, 2 },          -- 1铜 2银 3金 4钻石 5彩虹
    attrs = { "攻击力 +10" },
    attrType = "tool",                 -- 只认 tool / projectile / food
    entryList = { "命中时 10% 概率点燃" },
    entryTitle = "词条",
}

local ok = Player:RefreshItemTips(playerid, itemData)
print("刷新提示:", ok)
```


## UpdateMainTaskForMod [​](#updatemaintaskformod)

`Player:UpdateMainTaskForMod(uin, _type, target1, target2, goalnum)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - _type: [**`number`**](../enums.md#lua_type) 任务类型（仅 <0 时生效）
  - target1: [**`number`**](../enums.md#lua_type) 数值/枚举
  - target2: [**`number`**](../enums.md#lua_type) 数值/枚举
  - goalnum: [**`number`**](../enums.md#lua_type) 数量

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  更新指定玩家的任务系统进度（仅当 `_type<0` 时生效，内部 `updateTaskSysProcess`）。`target1`/`target2` 为目标，`goalnum` 为目标数量。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 更新指定玩家的任务系统进度（仅当 _type<0 时生效，内部 updateTaskSysProcess）
    local result = Player:UpdateMainTaskForMod(Player:GetHostUin(), 0, Player:GetHostUin(), Player:GetHostUin(), 1)
    print(result)
```


## ChangeSkinTextureForMod [​](#changeskintextureformod)

`Player:ChangeSkinTextureForMod(playerid, skinPath, partModelName, hideFace, isAvatar)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - skinPath: [**`string`**](../enums.md#lua_type) 皮肤贴图资源路径
  - partModelName: [**`string/table`**](../enums.md#lua_type) 部位模型名；传字符串为单个，传字符串数组会以 `|` 连接
  - hideFace: [**`boolean`**](../enums.md#lua_type) 是否隐藏脸部
  - isAvatar: [**`boolean`**](../enums.md#lua_type) 是否按装扮（avatar）处理

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  为玩家**异步**替换外观部位贴图（Mod 资源专用，`exchangePartSkinAsyncForMod`）。`skinPath` 为贴图资源路径；`partModelName` 为部位模型名（字符串，或字符串数组——数组会以 `|` 连接）；`hideFace` 是否隐藏脸部；`isAvatar` 是否按装扮处理。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 为玩家**异步**替换外观部位贴图（Mod 资源专用，exchangePartSkinAsyncForMod）
    local result = Player:ChangeSkinTextureForMod(Player:GetHostUin(), "text", "text", false, false)
    print(result)
```


## ChangeViewMode [​](#changeviewmode)

`Player:ChangeViewMode(objid, viewmode, islock)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - viewmode: [**`number`**](../enums.md#lua_type) 视角枚举(ViewPortType) ViewPortType；取值见[枚举参考 · `ViewPortType`](../enums.md#cmpenv-viewporttype)（共 6 项，如 `ViewPortType.Main`）
  - islock: [**`boolean`**](../enums.md#lua_type) 是否锁定

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  切换玩家视角模式  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Player:ChangeViewMode(Player:GetHostUin(), ViewPortType.Main, false)
```


## ChangeViewModeForMod [​](#changeviewmodeformod)

`Player:ChangeViewModeForMod(objid, viewmode, islock)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_InternalApi"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - viewmode: [**`number`**](../enums.md#lua_type) 模式；取值见[枚举参考 · `ViewPortType`](../enums.md#cmpenv-viewporttype)（共 6 项，如 `ViewPortType.Main`）
  - islock: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)

- 返回值及类型：
  - result: [**`boolean/number`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  按当前环境自动选择视角切换方式：UGC 模式调用 `ChangeViewMode`，否则调用 `ChangeViewModeSurvive`。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 按当前环境自动选择视角切换方式：UGC 模式调用 ChangeViewMode，否则调用 ChangeViewModeSurvive
    local result = Player:ChangeViewModeForMod(Player:GetHostUin(), ViewPortType.Main, true)
    print(result)
```


## ChangeViewModeSurvive [​](#changeviewmodesurvive)

`Player:ChangeViewModeSurvive(objid, viewmode, islock)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - viewmode: [**`number`**](../enums.md#lua_type) 模式；取值见[枚举参考 · `ViewPortType`](../enums.md#cmpenv-viewporttype)（共 6 项，如 `ViewPortType.Main`）
  - islock: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  生存模式下切换/锁定**本机主玩家**的视角（非主玩家返回 false，内部 `SetViewLock`）。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 生存模式下切换/锁定**本机主玩家**的视角（非主玩家返回 false，内部 SetViewLock）
    local result = Player:ChangeViewModeSurvive(Player:GetHostUin(), ViewPortType.Main, true)
    print(result)
```


## BanUseStrength [​](#banusestrength)

`Player:BanUseStrength(objid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回体力值（类型：boolean）

- 该方法的其他说明：
  禁止指定玩家使用体力（同时隐藏体力显示并关闭兼容体力）。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 禁止指定玩家使用体力（同时隐藏体力显示并关闭兼容体力）
    local result = Player:BanUseStrength(Player:GetHostUin())
    print(result)
```


## CapturePlayer [​](#captureplayer)

`Player:CapturePlayer(playerid, targetId, x, y, z)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - targetId: [**`number`**](../enums.md#lua_type) 目标ID
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回玩家（类型：boolean）

- 该方法的其他说明：
  把目标玩家 `targetId` 抓捕（传送）到指定坐标 `(x, y, z)`（用于枪械/道具的捕获效果）。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 把目标玩家 targetId 抓捕（传送）到指定坐标 (x, y, z)（用于枪械/道具的捕获效果）
    local result = Player:CapturePlayer(Player:GetHostUin(), Player:GetHostUin(), 0, 0, 0)
    print(result)
```


## ChangPlayerMoveType [​](#changplayermovetype)

`Player:ChangPlayerMoveType(uin, moveType)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - moveType: [**`number`**](../enums.md#lua_type) 移动方式枚举(MoveType) MoveType；取值见[枚举参考 · `MoveType`](../enums.md#cmpenv-movetype)（共 4 项，如 `MoveType.Walking`）

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  改变玩家移动方式  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Player:ChangPlayerMoveType(Player:GetHostUin(), MoveType.Flying)
```


## DelMapShopBackOrder [​](#delmapshopbackorder)

`Player:DelMapShopBackOrder(uin, scene)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - scene: [**`string`**](../enums.md#lua_type) 字符串内容

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回地图商店后方顺序（类型：boolean）

- 该方法的其他说明：
  对指定场景 `scene`：拉取该玩家所有未完成订单，把其中「已支付(status==1)」且属于**本房间类型**的订单道具补发给玩家（背包放不下则掉落到玩家脚下），并标记订单完成。无返回值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 对指定场景 scene：拉取该玩家所有未完成订单，把其中「已支付(status==1)」且属于**本房间类型**的订单道具补发给玩家（背包放不下则掉落到玩家脚下），并标记订单完成
    local result = Player:DelMapShopBackOrder(Player:GetHostUin(), 1)
    print(result)
```

**补发规则（读码推断）**

对指定 `scene` 拉取该玩家所有未完成订单后，只处理满足以下**全部**条件的订单：

1. 订单归属玩家 `v.uin == uin`；
2. 订单状态 `v.status == 1`（已支付）；
3. 订单扩展参数 `goods.extends.roomtype == GetGameInfo():GetRoomHostType()`（**与当前房间类型一致**）。

命中后按订单内 `items`（`id`/`num`）调用 `Backpack:AddItem` 补发；背包放不下的部分用 `World:SpawnItem` 掉落到玩家脚下，最后调用 `FinishMapShopOrder` 标记订单完成。云端环境外还会先做 `LuaApi3_Player_DelMapShopBackOrder` 的版本条件校验。**无返回值。**


## EnterGunState [​](#entergunstate)

`Player:EnterGunState(objid, state)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - state: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)

- 返回值及类型：
  - result: [**`boolean/table`**](../enums.md#lua_type) 返回枪械状态（类型：boolean/table）

- 该方法的其他说明：
  让对象切换到指定的「枪械状态」（`state` 为状态值，内部 `SetGunStateSwitch(state, true)`）。返回该调用结果。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 让对象切换到指定的「枪械状态」（state 为状态值，内部 SetGunStateSwitch(state, true)）
    local result = Player:EnterGunState(Player:GetHostUin(), 1)
    print(result)
```


## FinishMapShopOrder [​](#finishmapshoporder)

`Player:FinishMapShopOrder(uin, orderid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）｜ 调用类型：主机与客户端（源码首个 `ishost` 由框架自动传 `true`，开发者无需传）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - orderid: [**`number`**](../enums.md#lua_type) 订单ID

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回地图商店顺序（类型：boolean）

- 该方法的其他说明：
  把指定地图商店订单标记为已完成（主机走同步下发，客户端直接请求服务器）。返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 把指定地图商店订单标记为已完成（主机走同步下发，客户端直接请求服务器）
    local result = Player:FinishMapShopOrder(Player:GetHostUin(), 1)
    print(result)
```


## ForceOpenBoxUI [​](#forceopenboxui)

`Player:ForceOpenBoxUI(objid, itemid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - itemid: [**`number`**](../enums.md#lua_type) 枚举(WorkStage) Stage；取值见[枚举参考 · `WorkStage`](../enums.md#cmpenv-workstage)（共 3 项，如 `WorkStage.Craft`）

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  强制打开指定箱子/工作台UI  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Player:ForceOpenBoxUI(Player:GetHostUin(), WorkStage.Repair)
```


## GainItems [​](#gainitems)

`Player:GainItems(objid, itemid, num, prioritytype)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - itemid: [**`number/string`**](../enums.md#lua_type) 道具类型ID，或道具资源ID字符串（自动经 GetCfgIdByAssetId 转换）
  - num: [**`number`**](../enums.md#lua_type) 发放数量
  - prioritytype: [**`number`**](../enums.md#lua_type) 优先存放位置类型

- 返回值及类型：
  - result: [**`nil/number`**](../enums.md#lua_type) 返回道具（类型：nil/number）

- 该方法的其他说明：
  为玩家发放指定道具。`itemid` 支持道具类型 ID 或资源 ID 字符串（自动经 `GetCfgIdByAssetId` 转换）；成功时返回**实际发放数量**（number），失败或资源 ID 无法解析时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 为玩家发放指定道具
    local result = Player:GainItems(Player:GetHostUin(), 0, 0, 0)
    print(result)
```


## GunEnableAds [​](#gunenableads)

`Player:GunEnableAds(uin, b)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - b: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回枪械瞄准镜（类型：boolean）

- 该方法的其他说明：
  启用/禁用玩家手持自定义枪械的**开镜瞄准**（`EnableAds`）。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 启用/禁用玩家手持自定义枪械的**开镜瞄准**（EnableAds）
    local result = Player:GunEnableAds(Player:GetHostUin(), true)
    print(result)
```


## GunEnableHittedShake [​](#gunenablehittedshake)

`Player:GunEnableHittedShake(uin, b)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - b: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回枪械受击抖动（类型：boolean）

- 该方法的其他说明：
  启用/禁用玩家手持自定义枪械的**受击抖动**（`EnableHittedShake`）。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 启用/禁用玩家手持自定义枪械的**受击抖动**（EnableHittedShake）
    local result = Player:GunEnableHittedShake(Player:GetHostUin(), true)
    print(result)
```


## GunGetMagazine [​](#gungetmagazine)

`Player:GunGetMagazine(uin)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 返回枪械弹夹（类型：number）

- 该方法的其他说明：
  获取玩家手持自定义枪械的当前弹夹子弹数。取不到时返回 0。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取玩家手持自定义枪械的当前弹夹子弹数
    local result = Player:GunGetMagazine(Player:GetHostUin())
    print(result)
```


## ItemSkillCDDone [​](#itemskillcddone)

`Player:ItemSkillCDDone(objid, itemid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - itemid: [**`number / string`**](../enums.md#lua_type) 道具ID或资源ID

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  结束指定道具技能冷却  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Player:ItemSkillCDDone(Player:GetHostUin(), 12005)
```


## ItemSkillCDEnter [​](#itemskillcdenter)

`Player:ItemSkillCDEnter(objid, itemid, cd)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - itemid: [**`number / string`**](../enums.md#lua_type) 道具ID或资源ID
  - cd: [**`number / nil`**](../enums.md#lua_type) 冷却时长

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  让指定道具技能进入冷却（可指定CD时长）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Player:ItemSkillCDEnter(Player:GetHostUin(), 12005)
```


## KickPlayer [​](#kickplayer)

`Player:KickPlayer(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 要移出本局的玩家迷你号（需 > 0）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否踢出成功（`objid` 非法、缺少 AccountManager 时返回 false）

- 该方法的其他说明：
  把指定玩家移出本局（主机侧调用）：先给该玩家发「你已被移出本局游戏」提示，
  再经 `AccountManager` 下发踢出信息并在 0.5 秒后请求房间踢人。踢的是主机自己时会通知其余玩家并回到主菜单。
  `objid` 非数字或 `<= 0`、缺少 `AccountManager` 时返回 false。
  *（说明来源：AI校订，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local playerid = 10001

if Player:KickPlayer(playerid) then
    print("已把玩家移出本局")
end
```


## LevelGunState [​](#levelgunstate)

`Player:LevelGunState(objid, state)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - state: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)

- 返回值及类型：
  - result: [**`boolean/number`**](../enums.md#lua_type) 返回等级枪械状态（类型：boolean/number）

- 该方法的其他说明：
  让对象切换到指定的「枪械等级状态」（内部 `SetGunStateSwitch(state, false)`）。返回该调用结果。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 让对象切换到指定的「枪械等级状态」（内部 SetGunStateSwitch(state, false)）
    local result = Player:LevelGunState(Player:GetHostUin(), 1)
    print(result)
```


## MountActor [​](#mountactor)

`Player:MountActor(playerid, objid, bctrl)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - bctrl: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回坐骑角色（类型：boolean）

- 该方法的其他说明：
  让玩家骑乘到目标对象上（`objid` 传 0 表示直接坐下）；`bctrl` 表示是否接管控制。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 让玩家骑乘到目标对象上（objid 传 0 表示直接坐下）；bctrl 表示是否接管控制
    local result = Player:MountActor(Player:GetHostUin(), Player:GetHostUin(), true)
    print(result)
```


## NotifyGameInfo2Self [​](#notifygameinfo2self)

`Player:NotifyGameInfo2Self(objid, info)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - info: [**`string`**](../enums.md#lua_type) 文本内容

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  对玩家显示飘窗文字  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Player:NotifyGameInfo2Self(Player:GetHostUin(), "飘窗提示")
```


## NotifySystemMsg2Self [​](#notifysystemmsg2self)

`Player:NotifySystemMsg2Self(objid, info)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - info: [**`table`**](../enums.md#lua_type) 表/数据结构

- 参数结构说明：

  **`info`**

  `info` 为提示信息（`string` 走文本提示，`table` 按界面提示结构解析）：

  ```lua
  Player:NotifySystemMsg2Self(Player:GetHostUin(), "任务已完成")
  ```

- 返回值及类型：
  - result: [**`any`**](../enums.md#lua_type) 返回系统消息2自身（类型：any）

- 该方法的其他说明：
  给指定玩家发送一条系统消息（转发到 `Chat:SendSystemMsg`）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 给指定玩家发送一条系统消息（转发到 Chat:SendSystemMsg）
    local result = Player:NotifySystemMsg2Self(Player:GetHostUin(), { name = "测试", value = 1 })
    print(result)
```


## OnCurToolUsed [​](#oncurtoolused)

`Player:OnCurToolUsed(objid, num)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - num: [**`number`**](../enums.md#lua_type) 数量

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回On工具使用（类型：boolean）

- 该方法的其他说明：
  通知服务器当前手持道具被使用了 `num` 次（用于耐久/使用计数统计）。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 通知服务器当前手持道具被使用了 num 次（用于耐久/使用计数统计）
    local result = Player:OnCurToolUsed(Player:GetHostUin(), 1)
    print(result)
```


## PayMapShopOrder [​](#paymapshoporder)

`Player:PayMapShopOrder(uin, scene, payment, paynum, itemids, itemnums, extends, call_back)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）｜ 调用类型：主机与客户端（源码首个 `ishost` 由框架自动传 `true`，开发者无需传）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - scene: [**`string`**](../enums.md#lua_type) 字符串内容
  - payment: [**`number`**](../enums.md#lua_type) 数值；取值见[枚举参考 · `MiniCurrency`](../enums.md#cmpenv-minicurrency)（共 4 项，如 `MiniCurrency.Star`）
  - paynum: [**`number`**](../enums.md#lua_type) 数量
  - itemids: [**`number/string`**](../enums.md#lua_type) 道具ID
  - itemnums: [**`number`**](../enums.md#lua_type) 数量
  - extends: [**`table`**](../enums.md#lua_type) 信息/数据
  - call_back: [**`function`**](../enums.md#lua_type) 回调函数

- 参数结构说明：

  **`itemids`**

  `itemids` / `itemnums` / `extends` 与 `GenMapShopBaseInfo` 一一对应：

  ```lua
  Player:PayMapShopOrder(true, Player:GetHostUin(), 1, 1, 1, { 11203 }, { 1 }, { })
  ```

- 返回值及类型：
  - result: [**`boolean/number/table`**](../enums.md#lua_type) 返回地图商店顺序（类型：boolean/number/table）

- 该方法的其他说明：
  支付地图商店订单。主机端生成订单并请求服务器，成功时返回订单号 `orderid`（并同步下发）；客户端直接上报并触发 `PayMapShopOrder` 事件。参数非法或非多人环境返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 支付地图商店订单
    local result = Player:PayMapShopOrder(Player:GetHostUin(), 1, MiniCurrency.Star, 1, { 11203 }, { 1 }, { }, function(result) print(result) end)
    print(result)
```


## RequestCostCoin [​](#requestcostcoin)

`Player:RequestCostCoin(reportid, uin, conid, num, orderid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）
- **调用限制**（1 条）：
- ⏱ **按账号限频**（`[DevApiRType.Uin_TimeLimit]`）：`{ 3, "" }` —— 表形如 `{ 间隔, 附加参数 }`，间隔按 **uin（账号）** 单独计算，而不是按本机/本局。

- 参数及类型：
  - reportid: [**`number`**](../enums.md#lua_type) 上报ID（由「客户端数据(ClientData)」机制自动注入，用于回报结果）
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - conid: [**`number`**](../enums.md#lua_type) 货币配置ID（开发者商店 coin_id）
  - num: [**`number`**](../enums.md#lua_type) 扣除数量（须大于 0）
  - orderid: [**`number`**](../enums.md#lua_type) 订单ID

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) （无返回值）

- 该方法的其他说明：
  请求消耗（扣除）玩家在开发者商店中的某种货币。`conid` 为货币配置 ID（`coin_id`），`num` 为扣除数量，`orderid` 为订单 ID；须 `mapid>0` 且 `num>0` 才会发起。首参 `reportid` 由「客户端数据(ClientData)」机制自动注入。**无返回值**，扣币成功/失败通过飘窗（`NotifyGameInfo2Self`）提示，并可经 `reportid` 回报结果。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 请求消耗（扣除）玩家在开发者商店中的某种货币
    Player:RequestCostCoin(0, Player:GetHostUin(), 0, 0, 0)
```

**`reportid` 由「客户端数据(ClientData)」机制注入**

本方法在 `DevApiCfg` 中登记为**客户端数据**调用类型（`DevApiMType.ClientData = 5`）。这意味着第一个形参 `reportid` 是引擎调用链**自动注入**的回报句柄，而不是由脚本手写的业务参数：

```lua
-- 脚本里按业务语义只写后面的参数即可（uin 可由调用方/引擎补充）
Player:RequestCostCoin(0, playerUin, coinId, num, orderId)
```

**行为**：从开发者商店配置（`GetDevDevCfgConfig`）中按 `conid` 匹配货币；命中且 `mapid > 0`、`num > 0` 时调用 `NewDeveloperStoreServer:ReqUsePlayerSubCoins(mapid, conid, num, orderid, cb)` 扣币。扣币成功/失败通过飘窗 `NotifyGameInfo2Self` 提示（文案为“扣币成功 / 扣币失败<msg>”），并把 `{code, data}` 经 `reportid` 上报主机。**无返回值**。


## RequestExchangeCoins [​](#requestexchangecoins)

`Player:RequestExchangeCoins(uin, conid, num, index)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - conid: [**`number`**](../enums.md#lua_type) 货币配置ID（开发者商店 coin_id）
  - num: [**`number`**](../enums.md#lua_type) 兑换数量
  - index: [**`number`**](../enums.md#lua_type) 兑换页签索引（默认 1）

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) （无返回值）

- 该方法的其他说明：
  请求打开「货币兑换」界面（开发者商店代币兑换视图 `OpenTokensExchangeView`）。`conid` 为货币配置 ID（开发者商店 `coin_id`），`num` 为兑换数量，`index` 为页签索引（默认 1）。**引擎实现为同步打开界面且无返回值**（部分模组里写 `local ret =` 再判断 0 是不可靠用法）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 请求打开「货币兑换」界面（开发者商店代币兑换视图 OpenTokensExchangeView）
    Player:RequestExchangeCoins(Player:GetHostUin(), 0, 0, 1)
```

**无返回值说明**

源码实现为「匹配 `conid` 对应的代币后直接打开兑换界面」：

```lua
function Player:RequestExchangeCoins(uin, conid, num, index)
    local data = GetInst("NewDeveloperStoreServer"):GetDevDevCfgConfig()
    if data then
        index = index or 1
        for i = 1, #data do
            if data[i].coin_id == conid then
                GetInst("NewDeveloperStoreInterface"):OpenTokensExchangeView(data[i], num, index)
                return            -- 同步、无返回值
            end
        end
    end
end
```

因此**不要**用 `local ret = Player:RequestExchangeCoins(...)` 再判断 `ret == 0` 来判定成功——`ret` 恒为 `nil`。如需确认是否打开，应另行判断界面状态。`index` 缺省为 1，表示兑换视图的页签索引。


## ReviveToPos [​](#revivetopos)

`Player:ReviveToPos(objid, x, y, z, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - x: [**`number / table`**](../enums.md#lua_type) 方块坐标x或坐标表{x=方块坐标x,y=方块坐标y,z=方块坐标z}
  - y: [**`number / nil`**](../enums.md#lua_type) 方块坐标y
  - z: [**`number / nil`**](../enums.md#lua_type) 方块坐标z

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  使玩家在指定方块坐标位置复活（支持传入坐标表）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

Player:ReviveToPos(playerid, 0, 50, 0, 0)   -- x, y, z, worldId
```


## RotateCamera [​](#rotatecamera)

`Player:RotateCamera(objid, yaw, pitch, issmooth, iscorrectyaw, deltayaw, deltapitch)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - yaw: [**`number`**](../enums.md#lua_type) 视角偏航角
  - pitch: [**`number`**](../enums.md#lua_type) 视角俯仰角

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  旋转玩家摄像机角度（支持平滑/修正Yaw）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Player:RotateCamera(Player:GetHostUin(), 45, 0)
```


## RotateCameraToActor [​](#rotatecameratoactor)

`Player:RotateCameraToActor(objid, targetid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - targetid: [**`number`**](../enums.md#lua_type) 目标对象objid

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  将玩家摄像机朝向指定目标对象  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Player:RotateCameraToActor(Player:GetHostUin(), objId)
```


## RotateMainModel [​](#rotatemainmodel)

`Player:RotateMainModel(uin, yaw, pitch, bSmooth)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：同步包

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - yaw: [**`number`**](../enums.md#lua_type) 水平角
  - pitch: [**`number`**](../enums.md#lua_type) 俯仰角

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  转动本机玩家模型的朝向，角度会自动限制在合法范围。  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 旋转玩家主模型,此接口摄像机也会旋转

local yaw = 90  -- 限制范围0~360

local pitch = 15  -- 限制范围-88 ~ 88

local result = Player:RotateMainModel(playerUin, yaw,pitch)

print("旋转玩家主模型",result)
```


## ShakeCamera [​](#shakecamera)

`Player:ShakeCamera(objid, duration, power)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - duration: [**`number`**](../enums.md#lua_type) 持续时间
  - power: [**`number`**](../enums.md#lua_type) 强度（1~1000）

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  抖动玩家镜头  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Player:ShakeCamera(Player:GetHostUin(), 1, 20)
```


## StandReportEvent [​](#standreportevent)

`Player:StandReportEvent(playerid, eventstr)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - playerid: [**`number`**](../enums.md#lua_type) 玩家Uin
  - eventstr: [**`string`**](../enums.md#lua_type) 事件名称

- 返回值及类型：
  - ret: [**`boolean`**](../enums.md#lua_type) 是否成功

- 该方法的其他说明：
  上报玩家自定义埋点事件  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Player:StandReportEvent(Player:GetHostUin(), "自动测试上报")
```
