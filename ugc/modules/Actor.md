# Actor 对象管理接口

> **realG 环境调用方式**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。
> 在 realG 中，请把调用前缀 `Actor:` 替换为 `ServiceEnv.Actor:`（推荐，带框架包装与限频/日志）；也可用未包装的 `Service.Actor:`。
> 方法签名末尾的参数列表、返回值、说明与示例均保持官方 UGC 环境写法，参数语义不变。

---


> 本页方法**签名以 3.0 引擎源码 `services/Actor.lua` 为准**；**说明优先采用官方 Wiki**，官方未收录的接口由源码推断生成。
> **调用前缀**：`Actor` （即源码中的 `local Actor = {}` 类）。
> 说明来源约定：标注「（来源：官方 Wiki）」的为官方文档原文；标注「由源码推断」的为基于引擎源码的推断，请以游戏内实际表现为准。

本类共提取 **146** 个公开方法（其中 **75** 个有官方 Wiki 说明）。

> API 可用性（DevApiCfg）：可调用 **90** ｜ 🔒 仅 services **52** ｜ 🚫 未登记 **4**。
> 调用限制（DevApiCfg）：🔐 白名单 **1** ｜ ⏱ 限频 **0** ｜ 🔁 同步参数/重发 **0**（逐条写在每个接口的「调用限制」里）。
> 标记说明：**无标记** = 登记于 `devServices`，组件脚本可直接调用；🔒 = 仅在 `services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）；🚫 = `services` / `devServices` 均未登记；🔐 = 带 `[DevApiRType.WhiteList]` 白名单限制（需命中白名单才可调用）；⏱ = 带 `TimeLimit` / `Uin_TimeLimit` 限频。标记可叠加，如 `🔒🔐`、`🔐⏱`。

## 方法列表

| 方法 | 简介 |
| --- | --- |
| [SetAblePick](#setablepick) | 📘 设置指定掉落物对象是否可以被拾取 |
| [GetActionAttrState](#getactionattrstate) | 💡 查询指定对象的某项动作属性状态是否开启 |
| [SetActionAttrState](#setactionattrstate) | 💡 设置指定对象的某项动作属性开关（如受击、被击杀等） |
| [HasActor](#hasactor) | 💡 判断指定对象是否存在且存活 |
| [GetActorByObjid](#getactorbyobjid) 🚫 | 💡 根据对象ID获取角色 |
| [SetActorControl](#setactorcontrol) 🔒 | 💡 设置是否允许脚本控制指定对象 |
| [GetActorDir](#getactordir) | 💡 获取指定对象的朝向角 |
| [SetActorDir](#setactordir) 🔒 | 💡 设置指定对象的朝向角 |
| [GetActorFacade](#getactorfacade) | 📘 获取指定对象的外观描述信息，可设置是否包含装备信息（仅玩家有效，需要确保对象在场 |
| [GetActorMovementMode](#getactormovementmode) | 📘 获取指定角色对象当前的移动模式 |
| [GetActorPermissions](#getactorpermissions) | 📘 获取指定对象的行为权限状态，查询对象的各种能力开关（推荐接口） |
| [SetActorPermissions](#setactorpermissions) | 📘 设置指定对象的行为权限，控制对象的各种能力开关（推荐接口） |
| [GetAttr](#getattr) | 📘 获取指定角色对象的属性值，支持多种属性类型（血量、速度、体力等） |
| [SetAttr](#setattr) | 📘 设置指定角色对象的属性值，支持多种属性类型（血量、速度、体力等），属性改变会触发 |
| [SetBehitDisable](#setbehitdisable) 🔒 | 💡 设置指定对象是否禁止被击退 |
| [SetBeHurtTarget](#setbehurttarget) | 📘 设置指定生物对象的仇恨目标，用于AI战斗系统 |
| [SetBodyEffectScale](#setbodyeffectscale) | 💡 按粒子ID设置对象身上特效的缩放比例 |
| [SetBodyEffectScaleByFile](#setbodyeffectscalebyfile) 🔒 | 💡 按特效文件名设置对象身上特效的缩放比例 |
| [SetBodyParticleTransform](#setbodyparticletransform) | 📘 设置指定对象身上粒子特效的变换参数，包括偏移、旋转和缩放，支持批量设置 |
| [GetBodySize](#getbodysize) 🔒 | 💡 获取指定对象的身体（碰撞）尺寸宽与高 |
| [GetBoundSzie](#getboundszie) | 📘 获取指定角色对象的模型边界大小，返回长、高、宽三个维度的尺寸 |
| [GetBtreeVarValue](#getbtreevarvalue) | 📘 获取指定生物对象行为树的变量值，组数据无法获取 |
| [SetBtreeVarValue](#setbtreevarvalue) | 📘 设置指定生物对象行为树的变量值，组数据无法设置 |
| [SetCanCollide](#setcancollide) 🔒 | 💡 设置指定对象是否可碰撞 |
| [SetCharging](#setcharging) 🔒 | 💡 设置指定对象某个技能槽是否处于蓄力状态 |
| [SetCharginginfo](#setcharginginfo) 🔒 | 💡 设置指定对象某个技能槽的蓄力信息 |
| [GetChargingMaxNum](#getchargingmaxnum) 🔒 | 💡 获取指定对象某个技能槽的最大蓄力（充能）层数 |
| [GetChargingMaxTime](#getchargingmaxtime) 🔒 | 💡 获取指定对象某个技能槽的最大蓄力时间 |
| [GetChargingNum](#getchargingnum) 🔒 | 💡 获取指定对象某个技能槽的当前蓄力（充能）层数 |
| [GetChargingTime](#getchargingtime) 🔒 | 💡 获取指定对象某个技能槽的当前蓄力时间 |
| [SetChargingValue](#setchargingvalue) 🔒 | 💡 设置指定对象某个技能槽的当前蓄力值 |
| [GetCmpBaseState](#getcmpbasestate) | 💡 获取指定对象的某项基础能力/权限状态 |
| [SetCmpBaseState](#setcmpbasestate) | 💡 设置指定对象的某项基础能力/权限开关 |
| [GetCurMapId](#getcurmapid) | 💡 获取指定对象所在的地图（世界）ID |
| [GetCurrMapId](#getcurrmapid) 🔒 | 💡 获取指定对象当前所在的地图（世界）ID |
| [GetDefID](#getdefid) | 💡 获取指定生物（怪物）的定义ID |
| [GetDropItemInstanceId](#getdropiteminstanceid) | 📘 根据掉落物对象ID获取对应的道具实例ID |
| [GetDropItemNum](#getdropitemnum) | 📘 根据掉落物对象ID获取该掉落物的物品数量 |
| [GetEntityFacade](#getentityfacade) | 📘 根据实体类型名称获取对应的外观描述信息，支持官方模板实体和自定义实体 |
| [IsExist](#isexist) | 📘 检测指定对象是否存在且存活 |
| [GetEyeHeight](#geteyeheight) | 📘 获取指定角色对象的眼睛高度，用于视线计算 |
| [GetFaceDirection](#getfacedirection) | 📘 获取指定对象当前的朝向方向，返回三个轴向的方向向量 |
| [SetFaceDirection](#setfacedirection) | 📘 设置指定对象的朝向方向，通过三个轴向的方向向量控制 |
| [GetFacePitch](#getfacepitch) | 📘 获取指定生物对象的垂直仰望角度（俯仰角） |
| [SetFacePitch](#setfacepitch) | 📘 设置指定生物对象的垂直仰望角度（俯仰角） |
| [GetFaceYaw](#getfaceyaw) | 📘 获取指定生物对象的水平朝向角度（偏航角） |
| [SetFaceYaw](#setfaceyaw) | 📘 设置指定生物对象的水平朝向角度（偏航角） |
| [SetFirstSearch](#setfirstsearch) 🔒 | 💡 设置指定对象是否优先搜索目标（AI 索敌） |
| [GetGunInfo](#getguninfo) 🔒 | 💡 获取指定对象手持自定义枪械的品质信息 |
| [IsHaveSkill](#ishaveskill) 🔒 | 💡 判断指定对象是否拥有某个技能槽的技能 |
| [SetImmuneType](#setimmunetype) | 📘 设置指定对象对特定伤害类型的免疫状态，支持设置无敌状态（immunetype=- |
| [GetItemId](#getitemid) | 📘 根据掉落物对象ID获取对应的物品类型ID |
| [GetLastFallSpeed](#getlastfallspeed) 🔒 | 💡 获取指定对象最近一次的下落速度 |
| [GetLevelMode](#getlevelmode) 🔒 | 💡 获取当前关卡是否为星际（星级）关卡模式 |
| [FindLevelNearestBlock](#findlevelnearestblock) 🔒 | 💡 在指定对象附近查找最近的指定方块 |
| [FindLevelRandomsortBlock](#findlevelrandomsortblock) 🔒 | 💡 在指定对象附近以随机顺序查找指定的方块 |
| [GetMainModel](#getmainmodel) 🔒 | 💡 从外观字符串中解析出主模型名 |
| [GetMaxHP](#getmaxhp) | 📘 获取指定角色的最大生命值，包括所有属性加成 |
| [IsMob](#ismob) 🔒 | 💡 判断指定对象是否为生物（怪物） |
| [SetModAttrib](#setmodattrib) 🔒 | 💡 设置指定对象的一条修正（Mod）属性值 |
| [GetMotion](#getmotion) | 📘 获取指定对象当前的移动速度，返回三个轴向的速度分量 |
| [SetMotionChange](#setmotionchange) 🔒 | 💡 直接设置指定对象的运动速度向量（覆盖当前运动） |
| [SetMountActorAttr](#setmountactorattr) | 💡 设置坐骑（可骑乘对象）的骑乘属性 |
| [FindNearestBlock](#findnearestblock) | 📘 在指定对象附近查找某个类型方块的最近位置，返回方块坐标 |
| [GetNickName](#getnickname) | 📘 根据角色对象ID获取该角色的昵称，支持玩家和生物 |
| [SetNickName](#setnickname) | 📘 设置指定角色的昵称，会自动过滤敏感词 |
| [GetObjType](#getobjtype) | 📘 获取指定对象的类型，判断对象是玩家、生物还是其他类型 |
| [GetObjTypeByActor](#getobjtypebyactor) 🚫 | 💡 根据角色获取对象类型 |
| [GetObjWorldId](#getobjworldid) | 📘 获取指定角色当前所在的星球ID |
| [GetOrientation](#getorientation) 🔒 | 💡 获取指定对象当前的本地旋转欧拉角 |
| [SetOrientation](#setorientation) 🔒 | 💡 设置指定对象的朝向/旋转 |
| [GetOverlayGravity](#getoverlaygravity) 🔒 | 💡 读取指定对象的叠加重力倍率 |
| [SetOverlayGravity](#setoverlaygravity) 🔒 | 💡 设置指定对象的叠加重力倍率 |
| [GetPickupObjID](#getpickupobjid) | 📘 获取指定角色举起的角色对象ID或被举起的角色对象ID |
| [IsPlayer](#isplayer) | 📘 检测指定对象ID是否为玩家对象 |
| [GetPosition](#getposition) 🔒 | 📘 获取指定对象的位置坐标，返回三个轴向的坐标值，坐标会自动转换为外部单位 |
| [SetPosition](#setposition) | 📘 设置指定角色对象的位置坐标，支持玩家和生物，坐标会自动转换为内部单位 |
| [SetRidePosition](#setrideposition) 🔒 | 💡 设置坐骑对象的骑乘点位置偏移 |
| [GetRidingActorObjId](#getridingactorobjid) | 📘 获取指定角色对象正在骑乘的生物对象ID |
| [SetScale](#setscale) 🔒 | 💡 设置指定对象的缩放大小 |
| [GetSkillCD](#getskillcd) 🔒 | 💡 获取指定对象某个技能槽的当前冷却时间 |
| [SetSkillCD](#setskillcd) 🔒 | 💡 设置指定对象某个技能槽的当前冷却时间 |
| [SetSkillCDInfo](#setskillcdinfo) 🔒 | 💡 设置指定对象某个技能槽的冷却信息：最大冷却时间 maxcd 与是否自动 isauto |
| [GetSkillMaxCD](#getskillmaxcd) 🔒 | 💡 获取指定对象某个技能槽的最大冷却时间 |
| [CheckSyncAction](#checksyncaction) 🚫 | 💡 检测动作 |
| [GetTags](#gettags) | 📘 获取指定对象的所有标签列表 |
| [HasTags](#hastags) | 📘 检测指定对象是否具有指定标签，支持部分匹配方式和精确匹配 |
| [GetTeam](#getteam) | 📘 根据角色对象ID获取该角色所属的队伍ID |
| [SetTeam](#setteam) | 📘 设置指定角色的队伍ID，可指定是否重置属性（仅对玩家有效） |
| [AddHp](#addhp) | 📘 增加或减少指定角色的当前生命值，正数增加，负数减少 |
| [AddModAttrib](#addmodattrib) 🔒 | 💡 为指定对象增加一条修正（Mod）属性值 |
| [AppendSpeed](#appendspeed) | 📘 给指定对象附加一个速度，在三个轴向上叠加速度分量 |
| [AddTags](#addtags) | 📘 为指定对象添加标签，支持批量添加，标签由数值、字母和下划线组合，支持引用计数 |
| [InitTriggerGlobalData](#inittriggerglobaldata) 🔒 | 💡 初始化触发器全局数据管理器 |
| [DropActor](#dropactor) | 📘 尝试投掷指定角色对象，支持设置投掷方向、速度、是否投掷和是否有惯性 |
| [ClearActorWithId](#clearactorwithid) | 📘 清除指定类型的所有生物，可设置是否杀死生物（影响是否产生掉落物）和指定星球 |
| [RemoveTags](#removetags) | 📘 从指定对象删除标签，支持批量删除，引用计数为0时全部删除 |
| [ClearTags](#cleartags) | 📘 清空指定对象的所有标签 |
| [PlayAct](#playact) 🔒 | 💡 让指定对象播放指定动作 |
| [StopAllAnim](#stopallanim) 🔒 | 💡 停止指定对象正在播放的所有动画 |
| [PlayAnim](#playanim) | 📘 在指定对象身上播放动作，支持设置播放速度和循环模式，播放成功会触发事件 |
| [PlayAnimById](#playanimbyid) 🔒 | 💡 为指定对象播放指定ID的动画（新版模型） |
| [PlayAnimByObj](#playanimbyobj) | 📘 使对象A播放对象B的动作，仅玩家、生物和实体生效，模型外观最好一致 |
| [PlayBodyEffect](#playbodyeffect) 🔒 | 💡 按效果类型播放对象身上的特效（itype 为效果类型） |
| [StopBodyEffect](#stopbodyeffect) 🔒 | 💡 停止对象身上指定类型的特效（itype 为效果类型） |
| [PlayBodyEffectByFile](#playbodyeffectbyfile) 🔒 | 💡 按特效文件名播放对象身上的特效 |
| [PlayBodyEffectById](#playbodyeffectbyid) | 💡 按粒子（特效）ID播放对象身上的特效 |
| [StopBodyEffectById](#stopbodyeffectbyid) | 📘 停止指定对象身上正在播放的粒子特效，支持单个或批量停止 |
| [PlayBodyParticleById](#playbodyparticlebyid) | 📘 在指定对象身上播放粒子特效，支持设置偏移、旋转和缩放，可批量播放多个特效 |
| [PlayHandAnim](#playhandanim) | 📘 在指定对象的手部播放动作，支持设置播放速度和循环模式 |
| [ShowNickName](#shownickname) | 📘 设置指定角色对象的昵称显示状态 |
| [PlaySkill](#playskill) 🔒 | 💡 触发指定对象某个技能槽的技能（模拟按键） |
| [PlaySoundByName](#playsoundbyname) 🔒 | 💡 按名称播放对象身上的音效 |
| [PlaySoundEffectById](#playsoundeffectbyid) | 📘 在指定角色对象身上通过声音ID播放音效，支持设置音量、音调和循环播放 |
| [PauseSoundEffectById](#pausesoundeffectbyid) | 📘 暂停或恢复指定角色对象身上正在播放的音效，支持暂停所有音效(soundId=-1 |
| [StopSoundEffectById](#stopsoundeffectbyid) | 📘 停止指定角色对象身上正在播放的音效 |
| [ChangeCustomModel](#changecustommodel) | 📘 改变指定对象的外观模型，支持多种模型类型（道具、生物、方块、实体等） |
| [ChangeCustomModelOld](#changecustommodelold) 🚫 | 💡 修改自定义模型旧版 |
| [ActorHurt](#actorhurt) | 📘 使指定对象对目标对象造成伤害，支持设置伤害类型、是否忽略伤害抵抗和触发事件 |
| [ActorHurtArea](#actorhurtarea) 🔒 | 💡 对指定区域内的对象造成伤害（预留接口） |
| [ChangActorMoveType](#changactormovetype) | 📘 改变指定对象的移动方式，支持行走、游泳、飞行等模式，如果角色没有对应能力则返回失 |
| [CompareMainModel](#comparemainmodel) | 📘 比较两个主模型外观是否相等，通过外观描述信息进行对比 |
| [DisMountActor](#dismountactor) | 📘 使指定角色对象取消当前骑乘状态 |
| [EmitByShooter](#emitbyshooter) | 💡 让指定对象发射指定发射物（发射器） |
| [EmitByShooterTarget](#emitbyshootertarget) | 💡 让指定对象朝目标对象发射指定发射物 |
| [EmitByShooterTargetPos](#emitbyshootertargetpos) | 💡 让指定对象朝指定坐标发射指定发射物 |
| [EscapePickup](#escapepickup) | 📘 使指定被抓举的对象尝试逃脱抓举状态 |
| [IncreasesAttr](#increasesattr) | 📘 增加指定角色对象的属性值，在原有属性值基础上增加指定数值 |
| [Jump](#jump) | 📘 使指定玩家或生物对象执行一次跳跃动作 |
| [KillSelf](#killself) | 📘 击败指定生物对象，使其死亡 |
| [MountActor](#mountactor) | 📘 使指定角色对象骑乘到目标对象上，支持设置是否控制和是否关闭AI |
| [OrganizeFacadeList](#organizefacadelist) 🔒 | 💡 收集并整理当前可用的全部外观列表，结果写入内部 facadeList |
| [PickupActor](#pickupactor) | 📘 使角色A尝试举起角色B |
| [PickupItem](#pickupitem) | 📘 使指定角色对象拾取地上的掉落物或投掷物，支持强制拾取 |
| [PlayerHurt](#playerhurt) 🔒 | 💡 让指定对象对目标对象造成伤害 |
| [RandomFacadeID](#randomfacadeid) | 📘 从外观列表中随机获取一个外观ID字符串，包括生物、角色、装扮等类型 |
| [RecoverinitialModel](#recoverinitialmodel) | 📘 恢复指定对象到初始外观模型，清除自定义外观设置 |
| [RotateFaceToActor](#rotatefacetoactor) | 📘 使指定生物对象旋转朝向目标生物对象 |
| [SkillIsCharging](#skillischarging) 🔒 | 💡 判断指定对象某个技能槽是否正在蓄力 |
| [TriggerAttrChangeEvent](#triggerattrchangeevent) 🔒 | 💡 手动派发属性变化事件 |
| [TriggerSkillCall](#triggerskillcall) | 💡 按技能名触发指定对象释放技能 |
| [TryMoveToActor](#trymovetoactor) | 📘 使指定对象向目标对象移动，可设置移动速度（注意：刚创建的对象需要加个等待时间） |
| [TryMoveToNoSearch](#trymovetonosearch) 🔒 | 💡 让指定对象移动到指定坐标且不进行路径搜索（直达） |
| [TryMoveToPos](#trymovetopos) | 📘 尝试移动指定角色对象到目标位置，使用寻路算法，支持设置是否可控制和是否显示提示 |
| [TryPickupActorForward](#trypickupactorforward) | 📘 尝试抓取指定角色前方指定距离内的对象，失败时会播放尝试举起动作 |
| [WhitList_StopSkill](#whitlist_stopskill) 🔐 | 💡 停止指定对象正在播放的指定技能（白名单校验：技能在白名单内才停止），返回是否成功 |

## 详细接口

## SetAblePick [​](#setablepick)

`Actor:SetAblePick(objid, able)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 掉落物对象ID
  - able: [**`boolean`**](../enums.md#lua_type) 是否可以拾取

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置指定掉落物对象是否可以被拾取  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Actor:SetAblePick(objId, false)
```


## GetActionAttrState [​](#getactionattrstate)

`Actor:GetActionAttrState(objid, actionattr)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - actionattr: [**`number`**](../enums.md#lua_type) 动作属性类型（PlayerAttr）；取值见[枚举参考 · `CreatureAttr`](../enums.md#cmpenv-creatureattr)（共 40 项，如 `CreatureAttr.EnableMove`）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 该动作属性是否开启；对象或属性无效时为 nil

- 该方法的其他说明：
  查询指定对象的某项动作属性状态是否开启。内部调用 `ActionAttrStateComponent:checkActionAttrState(actionattr)`；对象或属性无效时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 查询指定对象的某项动作属性状态是否开启
    local result = Actor:GetActionAttrState(Player:GetHostUin(), 64)
    print(result)
```


## SetActionAttrState [​](#setactionattrstate)

`Actor:SetActionAttrState(objid, actionattr, switch)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - actionattr: [**`number`**](../enums.md#lua_type) 动作属性类型（PlayerAttr，如 EnableBeAttacked=64、EnableBeKilled=128、EnableDeathDropItem=512）；取值见[枚举参考 · `CreatureAttr`](../enums.md#cmpenv-creatureattr)（共 40 项，如 `CreatureAttr.EnableMove`）
  - switch: [**`boolean`**](../enums.md#lua_type) 开关（true 开启/允许）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置指定对象的某项动作属性开关（如受击、被击杀等）。按对象类型组装 `actorattr`/`mobattr` 数据（含 `id`、`attr`、`switch`、`worldId`），通过 `ScriptSupportTask:sendTaskToPlayer` 下发 `TRIGGERSTATEATTR` 任务生效。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置指定对象的某项动作属性开关（如受击、被击杀等）
    local result = Actor:SetActionAttrState(Player:GetHostUin(), 64, true)
    print(result)
```

**`actionattr` 常用取值（`PlayerAttr`）**

| 常量 | 值 | 含义 |
| --- | --- | --- |
| `EnableMove` | 1 | 是否允许移动 |
| `EnableAttack` | 32 | 是否允许攻击 |
| `EnableBeAttacked` | 64 | 是否可被攻击 |
| `EnableBeKilled` | 128 | 是否可被击杀 |
| `EnablePickup` | 256 | 是否可拾取 |
| `EnableDeathDropItem` | 512 | 死亡是否掉落道具 |

`switch` 为 `true` 表示开启（允许），`false` 表示关闭。

```lua
local uin = Player:GetHostUin()
-- 关闭“可被击杀”，进入无敌状态
Actor:SetActionAttrState(uin, PlayerAttr.EnableBeKilled, false)
```


## HasActor [​](#hasactor)

`Actor:HasActor(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 对象是否存在且存活

- 该方法的其他说明：
  判断指定对象是否存在且存活。为 `IsExist` 的别名（内部调用 `actor:alive()`），存在且存活返回 true，否则 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 判断指定对象是否存在且存活
    local result = Actor:HasActor(Player:GetHostUin())
    print(result)
```


## GetActorByObjid [​](#getactorbyobjid)

`Actor:GetActorByObjid(objid, objType)`

- **API 信息**：🚫 未注入全局服务（`DevApiCfg.services` / `devServices` 均未登记）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - objType: [**`number`**](../enums.md#lua_type) 类型/枚举；取值见[枚举参考 · `ObjType`](../enums.md#todev-objtype)（共 20 项，如 `ObjType.StatusEffect`）

- 返回值及类型：
  - result: [**`nil/number`**](../enums.md#lua_type) 返回获取到的角色对象ID（类型：nil/number）

- 该方法的其他说明：
  根据对象ID获取角色。内部通过调用 `WorldMgr:GetPlayerByUin`、`SGFramework:FindActorByObjId` 等接口完成。注意：当条件不满足时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据对象ID获取角色
    local result = Actor:GetActorByObjid(Player:GetHostUin(), ObjType.StatusEffect)
    print(result)
```


## SetActorControl [​](#setactorcontrol)

`Actor:SetActorControl(objid, b)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - b: [**`boolean`**](../enums.md#lua_type) 是否允许脚本控制

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置是否允许脚本控制指定对象。内部调用 `actor:SetControlByScript(b)`，仅当对象支持该接口时生效。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置是否允许脚本控制指定对象
    local result = Actor:SetActorControl(Player:GetHostUin(), true)
    print(result)
```

**参数说明**

| 形参 | 类型 | 含义 |
| --- | --- | --- |
| `objid` | number | 目标对象ID |
| `b` | boolean | `true` 允许脚本控制、`false` 交还给玩家/原生逻辑 |

> 仅当对象实现了 `SetControlByScript` 时才会生效。

```lua
local uin = Player:GetHostUin()
Actor:SetActorControl(uin, false)  -- 收回控制权
Actor:SetActorControl(uin, true)   -- 恢复控制权
```


## GetActorDir [​](#getactordir)

`Actor:GetActorDir(objid, itype)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - itype: [**`number`**](../enums.md#lua_type) 朝向类型（FaceType：Yaw=1、Pitch=2）；取值见[枚举参考 · `FaceType`](../enums.md#cmpenv-facetype)（共 2 项，如 `FaceType.Yaw`）

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 朝向角度（Yaw 为偏航角、Pitch 为俯仰角）；itype 非法返回 nil

- 该方法的其他说明：
  获取指定对象的朝向角。按 `itype` 分派：`FaceType.Yaw`(1) 返回偏航角、`FaceType.Pitch`(2) 返回俯仰角，分别转调 `GetFaceYaw` / `GetFacePitch`；`itype` 非法返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定对象的朝向角
    local result = Actor:GetActorDir(Player:GetHostUin(), 1)
    print(result)
```

```lua
local uin = Player:GetHostUin()
local yaw = Actor:GetActorDir(uin, FaceType.Yaw)
local pitch = Actor:GetActorDir(uin, FaceType.Pitch)
print("朝向:", yaw, pitch)
```


## SetActorDir [​](#setactordir)

`Actor:SetActorDir(objid, itype, value)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - itype: [**`number`**](../enums.md#lua_type) 朝向类型（FaceType：Yaw=1 偏航、Pitch=2 俯仰）；取值见[枚举参考 · `FaceType`](../enums.md#cmpenv-facetype)（共 2 项，如 `FaceType.Yaw`）
  - value: [**`number`**](../enums.md#lua_type) 角度值

- 返回值及类型：
  - result: [**`boolean/number`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置指定对象的朝向角。按 `itype` 分派：`FaceType.Yaw`(1) 转调 `SetFaceYaw(objid, value)`、`FaceType.Pitch`(2) 转调 `SetFacePitch(objid, value)`；其它 `itype` 返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置指定对象的朝向角
    local result = Actor:SetActorDir(Player:GetHostUin(), 1, 0)
    print(result)
```

**`itype` 取值（`FaceType`）**

| 常量 | 值 | 含义 |
| --- | --- | --- |
| `Yaw` | 1 | 偏航角（水平朝向） |
| `Pitch` | 2 | 俯仰角（上下朝向） |

```lua
local uin = Player:GetHostUin()
Actor:SetActorDir(uin, FaceType.Yaw, 90)   -- 面向 90°
Actor:SetActorDir(uin, FaceType.Pitch, 30) -- 抬头 30°
```


## GetActorFacade [​](#getactorfacade)

`Actor:GetActorFacade(objid, bhasequip)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID
  - bhasequip: [**`boolean`**](../enums.md#lua_type) 是否包含装备(默认false，仅玩家有效)

- 返回值及类型：
  - facade: [**`string`**](../enums.md#lua_type) 对象外观描述信息(失败返回nil)

- 该方法的其他说明：
  获取指定对象的外观描述信息，可设置是否包含装备信息（仅玩家有效，需要确保对象在场景中存在）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local facade = Actor:GetActorFacade(Player:GetHostUin()) --不带装备信息

local facade2 = Actor:GetActorFacade(Player:GetHostUin(),true) --附带装备信息目前只有使用avatar模型的玩家可以生效
```


## GetActorMovementMode [​](#getactormovementmode)

`Actor:GetActorMovementMode(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID

- 返回值及类型：
  - num: [**`number`**](../enums.md#lua_type) 移动模式枚举(MoveType)(失败返回nil)；取值见[枚举参考 · `MoveType`](../enums.md#cmpenv-movetype)（共 4 项，如 `MoveType.Walking`）

- 该方法的其他说明：
  获取指定角色对象当前的移动模式  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local moveType = Actor:GetActorMovementMode(Player:GetHostUin())
```


## GetActorPermissions [​](#getactorpermissions)

`Actor:GetActorPermissions(objid, ability)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID
  - ability: [**`number`**](../enums.md#lua_type) 行为枚举(Ability) Ability；取值见[枚举参考 · `Ability`](../enums.md#cmpenv-ability)（共 24 项，如 `Ability.Walking`）

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 权限开关状态

- 该方法的其他说明：
  获取指定对象的行为权限状态，查询对象的各种能力开关（推荐接口）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local state = Actor:GetActorPermissions(objId, Ability.Attack)
```


## SetActorPermissions [​](#setactorpermissions)

`Actor:SetActorPermissions(objid, ability, switch)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID
  - ability: [**`number`**](../enums.md#lua_type) 行为枚举(Ability) Ability；取值见[枚举参考 · `Ability`](../enums.md#cmpenv-ability)（共 24 项，如 `Ability.Walking`）
  - switch: [**`boolean`**](../enums.md#lua_type) 是否开启

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置指定对象的行为权限，控制对象的各种能力开关（推荐接口）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Actor:SetActorPermissions(objId, Ability.EnableBeattacked, true)
```


## GetAttr [​](#getattr)

`Actor:GetAttr(objid, atttype)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 角色对象ID
  - atttype: [**`number`**](../enums.md#lua_type) 属性类型枚举(RoleAttr) RoleAttr；取值见[枚举参考 · `RoleAttr`](../enums.md#cmpenv-roleattr)（共 31 项，如 `RoleAttr.CurHp`）

- 返回值及类型：
  - num: [**`number`**](../enums.md#lua_type) 属性值(失败返回nil)

- 该方法的其他说明：
  获取指定角色对象的属性值，支持多种属性类型（血量、速度、体力等）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 获取最大血量

local maxHp = Actor:GetAttr(objId, RoleAttr.MaxHp)
```


## SetAttr [​](#setattr)

`Actor:SetAttr(objid, atttype, val)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 角色对象ID
  - atttype: [**`number`**](../enums.md#lua_type) 属性类型枚举(RoleAttr) RoleAttr；取值见[枚举参考 · `RoleAttr`](../enums.md#cmpenv-roleattr)（共 31 项，如 `RoleAttr.CurHp`）
  - val: [**`number`**](../enums.md#lua_type) 属性值

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置指定角色对象的属性值，支持多种属性类型（血量、速度、体力等），属性改变会触发事件  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()
local atttype = 1   -- 属性类型（ActorAttr 之一）

local old = Actor:GetAttr(playerid, atttype)
local ok = Actor:SetAttr(playerid, atttype, old + 100)
print("原值:", old, "设置结果:", ok)
```


## SetBehitDisable [​](#setbehitdisable)

`Actor:SetBehitDisable(objid, value)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - value: [**`boolean`**](../enums.md#lua_type) 是否禁止被击退

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否实际发生了修改（值未变化返回 false）

- 该方法的其他说明：
  设置指定对象是否禁止被击退。`value` 须为布尔值，仅当与当前值不同时才调用 `actor:setBehitDisable`；返回是否实际发生了修改（无变化返回 false）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置指定对象是否禁止被击退
    local result = Actor:SetBehitDisable(Player:GetHostUin(), true)
    print(result)
```


## SetBeHurtTarget [​](#setbehurttarget)

`Actor:SetBeHurtTarget(objid, targetid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 生物对象ID
  - targetid: [**`number`**](../enums.md#lua_type) 目标生物对象ID

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置指定生物对象的仇恨目标，用于AI战斗系统  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Actor:SetBeHurtTarget(objId, Player:GetHostUin())
```


## SetBodyEffectScale [​](#setbodyeffectscale)

`Actor:SetBodyEffectScale(objid, particleId, scale)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - particleId: [**`number`**](../enums.md#lua_type) 粒子特效ID
  - scale: [**`number`**](../enums.md#lua_type) 数值参数

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  按粒子ID设置对象身上特效的缩放比例。内部调用 `actorApi:setBodyEffectScale`，返回 `ErrorCode.OK` 视为成功。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 按粒子ID设置对象身上特效的缩放比例
    local result = Actor:SetBodyEffectScale(Player:GetHostUin(), 1001, 1)
    print(result)
```


## SetBodyEffectScaleByFile [​](#setbodyeffectscalebyfile)

`Actor:SetBodyEffectScaleByFile(objid, filename, scale)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - filename: [**`string`**](../enums.md#lua_type) 特效文件名（资源名）
  - scale: [**`number`**](../enums.md#lua_type) 缩放比例（≤0 视为 1，>5 视为 5）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  按特效文件名设置对象身上特效的缩放比例。`scale` 会被限制：小于等于 0 按 1 处理，大于 5 按 5 处理；内部调用 `EffectComponent:setBodyEffectScale(filename, scale)`。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 按特效文件名设置对象身上特效的缩放比例
    local result = Actor:SetBodyEffectScaleByFile(Player:GetHostUin(), filename, 1)
    print(result)
```


## SetBodyParticleTransform [​](#setbodyparticletransform)

`Actor:SetBodyParticleTransform(objid, particleId, offset, rot, scale)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 生物对象ID
  - particleId: [**`number / string / table`**](../enums.md#lua_type) 粒子特效ID或ID数组
  - offset: [**`table`**](../enums.md#lua_type) 偏移(默认{x=0,y=0,z=0})
  - rot: [**`table`**](../enums.md#lua_type) 旋转(默认{x=0,y=0,z=0})
  - scale: [**`table`**](../enums.md#lua_type) 缩放(默认{x=1,y=1,z=1})

- 参数结构说明：

  **`offset`**

  `offset` / `rot` / `scale` 均为三分量表：

  | 键 | 类型 | 说明 |
  | --- | --- | --- |
  | `x` / `y` / `z` | number | `offset` 为相对偏移（单位：格），`rot` 为欧拉角（度），`scale` 为缩放倍数 |

  ```lua
  Actor:SetBodyParticleTransform(Player:GetHostUin(), 1001,
      { x = 0, y = 1, z = 0 },    -- offset
      { x = 0, y = 90, z = 0 },   -- rot
      { x = 1.5, y = 1.5, z = 1.5 })  -- scale
  ```

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置指定对象身上粒子特效的变换参数，包括偏移、旋转和缩放，支持批量设置  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 修改对象上播放的特效，特效id为1005，播放时间10秒，特效偏移y 2个方块位置，特效y旋转45，特效缩放为2倍

local result = Actor:SetBodyParticleTransform(Player:GetHostUin(), 1005, {x = 0, y = 2, z = 0}, {x = 0, y = 45, z = 0}, {x = 2, y = 2, z = 2})
```


## GetBodySize [​](#getbodysize)

`Actor:GetBodySize(objid, bodySizeType)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - bodySizeType: [**`number`**](../enums.md#lua_type) 尺寸类型（默认 0）

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 依次返回 宽 w、高 h（单位格，多返回值）；对象无效返回 nil

- 该方法的其他说明：
  获取指定对象的身体（碰撞）尺寸宽与高。单位为格（源码内部按 0.01 换算）；`bodySizeType` 可选，指定尺寸类型（默认按 0）；对象无效返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定对象的身体（碰撞）尺寸宽与高
    local result = Actor:GetBodySize(Player:GetHostUin(), 0)
    print(result)
```


## GetBoundSzie [​](#getboundszie)

`Actor:GetBoundSzie(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 角色对象ID

- 返回值及类型：
  - vec: [**`table`**](../enums.md#lua_type) 模型大小{x=长,y=高,z=宽}(失败返回nil)

- 返回表字段：

  返回模型包围盒尺寸表（失败返回 `nil`）：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `x` | number | 长 |
  | `y` | number | 高 |
  | `z` | number | 宽 |

  ```lua
  local vec = Actor:GetBoundSzie(Player:GetHostUin())
  print(vec and vec.x, vec and vec.y, vec and vec.z)
  ```

- 该方法的其他说明：
  获取指定角色对象的模型边界大小，返回长、高、宽三个维度的尺寸  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local size = Actor:GetBoundSzie(objId)
```


## GetBtreeVarValue [​](#getbtreevarvalue)

`Actor:GetBtreeVarValue(objid, varid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 生物对象ID
  - varid: [**`string`**](../enums.md#lua_type) 变量ID

- 返回值及类型：
  - val: [**`any`**](../enums.md#lua_type) 变量值(失败返回nil，组数据无法获取)

- 该方法的其他说明：
  获取指定生物对象行为树的变量值，组数据无法获取  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Actor:GetBtreeVarValue(objId, "7321982627776387751_26396")
```


## SetBtreeVarValue [​](#setbtreevarvalue)

`Actor:SetBtreeVarValue(objid, varid, val)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 生物对象ID
  - varid: [**`string`**](../enums.md#lua_type) 变量ID
  - val: [**`any`**](../enums.md#lua_type) 变量值

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功(组数据无法设置)

- 该方法的其他说明：
  设置指定生物对象行为树的变量值，组数据无法设置  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Actor:SetBtreeVarValue(objId, "7321982627776387751_26396", 1)
```


## SetCanCollide [​](#setcancollide)

`Actor:SetCanCollide(objid, value)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - value: [**`boolean`**](../enums.md#lua_type) 是否可碰撞

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否实际发生了修改（值未变化返回 false）

- 该方法的其他说明：
  设置指定对象是否可碰撞。`value` 须为布尔值，仅当与当前值不同时生效：优先经碰撞值组件 `SetCanCollideAndSyncClients`（同步客户端），否则调用 `actor:setCanCollide`；返回是否实际发生了修改。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置指定对象是否可碰撞
    local result = Actor:SetCanCollide(Player:GetHostUin(), true)
    print(result)
```


## SetCharging [​](#setcharging)

`Actor:SetCharging(objid, slot, ischarging)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - slot: [**`number`**](../enums.md#lua_type) 技能槽位（从 1 开始）
  - ischarging: [**`boolean`**](../enums.md#lua_type) 是否蓄力中

- 返回值及类型：
  - result: [**`boolean/number`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置指定对象某个技能槽是否处于蓄力状态。`slot` 从 1 起，内部按 `slot-1` 调用 `GameplayAbilityUtils:SetCharging`。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置指定对象某个技能槽是否处于蓄力状态
    local result = Actor:SetCharging(Player:GetHostUin(), 1, true)
    print(result)
```


## SetCharginginfo [​](#setcharginginfo)

`Actor:SetCharginginfo(objid, slot, max, num, maxnum, isauto)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - slot: [**`number`**](../enums.md#lua_type) 技能槽位（从 1 开始）
  - max: [**`number`**](../enums.md#lua_type) 最大蓄力时间
  - num: [**`number`**](../enums.md#lua_type) 当前蓄力数
  - maxnum: [**`number`**](../enums.md#lua_type) 最大蓄力层数
  - isauto: [**`boolean`**](../enums.md#lua_type) 是否自动蓄力

- 返回值及类型：
  - result: [**`boolean/number`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置指定对象某个技能槽的蓄力信息。包含最大蓄力时间 `max`、当前蓄力数 `num`、最大蓄力层数 `maxnum`、是否自动 `isauto`；`slot` 从 1 起，内部按 `slot-1` 调用 `GameplayAbilityUtils:SetCharginginfo`。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置指定对象某个技能槽的蓄力信息
    local result = Actor:SetCharginginfo(Player:GetHostUin(), 1, 0, 0, 0, true)
    print(result)
```

**参数说明**

| 形参 | 含义 |
| --- | --- |
| `slot` | 技能槽位（从 1 开始） |
| `max` | 最大蓄力时间 |
| `num` | 当前蓄力数 |
| `maxnum` | 最大蓄力层数 |
| `isauto` | 是否自动蓄力 |

```lua
local uin = Player:GetHostUin()
Actor:SetCharginginfo(uin, 1, 2.0, 1, 3, true)
```


## GetChargingMaxNum [​](#getchargingmaxnum)

`Actor:GetChargingMaxNum(objid, slot)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - slot: [**`number`**](../enums.md#lua_type) 技能槽位（从 1 开始）

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 最大蓄力层数；无效返回 nil

- 该方法的其他说明：
  获取指定对象某个技能槽的最大蓄力（充能）层数。`slot` 从 1 起，内部按 `slot-1` 调用 `GameplayAbilityUtils:GetChargingMaxNum`；无效返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定对象某个技能槽的最大蓄力（充能）层数
    local result = Actor:GetChargingMaxNum(Player:GetHostUin(), 1)
    print(result)
```


## GetChargingMaxTime [​](#getchargingmaxtime)

`Actor:GetChargingMaxTime(objid, slot)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - slot: [**`number`**](../enums.md#lua_type) 技能槽位（从 1 开始）

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 最大蓄力时间；无效返回 nil

- 该方法的其他说明：
  获取指定对象某个技能槽的最大蓄力时间。`slot` 从 1 起，内部按 `slot-1` 调用 `GameplayAbilityUtils:GetChargingMaxTime`；无效返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定对象某个技能槽的最大蓄力时间
    local result = Actor:GetChargingMaxTime(Player:GetHostUin(), 1)
    print(result)
```


## GetChargingNum [​](#getchargingnum)

`Actor:GetChargingNum(objid, slot)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - slot: [**`number`**](../enums.md#lua_type) 技能槽位（从 1 开始）

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 当前蓄力层数；无效返回 nil

- 该方法的其他说明：
  获取指定对象某个技能槽的当前蓄力（充能）层数。`slot` 从 1 起，内部按 `slot-1` 调用 `GameplayAbilityUtils:GetChargingNum`；无效返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定对象某个技能槽的当前蓄力（充能）层数
    local result = Actor:GetChargingNum(Player:GetHostUin(), 1)
    print(result)
```


## GetChargingTime [​](#getchargingtime)

`Actor:GetChargingTime(objid, slot)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - slot: [**`number`**](../enums.md#lua_type) 技能槽位（从 1 开始）

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 当前蓄力时间；无效返回 nil

- 该方法的其他说明：
  获取指定对象某个技能槽的当前蓄力时间。`slot` 从 1 起，内部按 `slot-1` 调用 `GameplayAbilityUtils:GetChargingTime`；无效返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定对象某个技能槽的当前蓄力时间
    local result = Actor:GetChargingTime(Player:GetHostUin(), 1)
    print(result)
```


## SetChargingValue [​](#setchargingvalue)

`Actor:SetChargingValue(objid, slot, value)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - slot: [**`number`**](../enums.md#lua_type) 技能槽位（从 1 开始）
  - value: [**`number`**](../enums.md#lua_type) 蓄力值

- 返回值及类型：
  - result: [**`boolean/number`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置指定对象某个技能槽的当前蓄力值。`slot` 从 1 起，内部按 `slot-1` 调用 `GameplayAbilityUtils:SetChargingValue`。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置指定对象某个技能槽的当前蓄力值
    local result = Actor:SetChargingValue(Player:GetHostUin(), 1, 0)
    print(result)
```


## GetCmpBaseState [​](#getcmpbasestate)

`Actor:GetCmpBaseState(objid, actionattr)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - actionattr: [**`number`**](../enums.md#lua_type) 基础能力类型（Ability）；取值见[枚举参考 · `Ability`](../enums.md#cmpenv-ability)（共 24 项，如 `Ability.Walking`）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 该基础能力/权限是否开启；对象无效时可能为 nil

- 该方法的其他说明：
  获取指定对象的某项基础能力/权限状态。`EnableBeattacked`/`EnableBekilled`/`EnableDeathdropitem` 转调 `GetActionAttrState`，`EnableSwitchShortcut`/`EnableRotatingCamera`/`EnableInputRotate` 取玩家操作禁用的相反值，其余走 `BaseState` 组件的 `GetAbilityState`（`actionattr>=1000` 时用 `GetAbilityGroupState(actionattr-1000)`）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定对象的某项基础能力/权限状态
    local result = Actor:GetCmpBaseState(Player:GetHostUin(), Ability.EnableBeattacked)
    print(result)
```


## SetCmpBaseState [​](#setcmpbasestate)

`Actor:SetCmpBaseState(objid, actionattr, switch)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - actionattr: [**`number`**](../enums.md#lua_type) 基础能力类型（Ability，如 EnableBeattacked/EnableBekilled/EnableDeathdropitem/EnableSwitchShortcut/EnableRotatingCamera/EnableInputRotate）；取值见[枚举参考 · `Ability`](../enums.md#cmpenv-ability)（共 24 项，如 `Ability.Walking`）
  - switch: [**`boolean`**](../enums.md#lua_type) 开关（true 开启）

- 返回值及类型：
  - result: [**`boolean/number`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置指定对象的某项基础能力/权限开关。分派逻辑与 `GetCmpBaseState` 对应：受击/被击杀/死亡掉落转调 `SetActionAttrState`，切换快捷栏/旋转镜头/输入旋转转调 `ServiceEnv.Player:SetTriggerOperateDisable`（取反），其余走 `BaseState` 组件的 `SetAbilityState`（`actionattr>=1000` 时用 `SetAbilityGroupState(actionattr-1000)`）。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置指定对象的某项基础能力/权限开关
    local result = Actor:SetCmpBaseState(Player:GetHostUin(), Ability.EnableBeattacked, true)
    print(result)
```

**`actionattr` 取值（`Ability`）**

| 常量 | 含义 |
| --- | --- |
| `EnableBeattacked` | 是否可被攻击 |
| `EnableBekilled` | 是否可被击杀 |
| `EnableDeathdropitem` | 死亡是否掉落道具 |
| `EnableSwitchShortcut` | 是否允许切换快捷栏 |
| `EnableRotatingCamera` | 是否允许旋转镜头 |
| `EnableInputRotate` | 是否允许输入转向 |

前三个实际转调 `SetActionAttrState`（`PlayerAttr`）；`EnableSwitchShortcut` / `EnableRotatingCamera` / `EnableInputRotate` 转调玩家操作禁用接口（传入 `not switch`）；其余走 `BaseState` 组件的 `SetAbilityState`，`actionattr>=1000` 时按 `SetAbilityGroupState(actionattr-1000)` 处理。

```lua
Actor:SetCmpBaseState(Player:GetHostUin(), Ability.EnableSwitchShortcut, false)
```


## GetCurMapId [​](#getcurmapid)

`Actor:GetCurMapId(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 地图（世界）ID；取不到返回 -1

- 该方法的其他说明：
  获取指定对象所在的地图（世界）ID。等价于 `GetCurrMapId`，内部转调 `GetObjWorldId`；取不到时返回 -1。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定对象所在的地图（世界）ID
    local result = Actor:GetCurMapId(Player:GetHostUin())
    print(result)
```


## GetCurrMapId [​](#getcurrmapid)

`Actor:GetCurrMapId(objid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 地图（世界）ID；取不到返回 -1

- 该方法的其他说明：
  获取指定对象当前所在的地图（世界）ID。内部转调 `GetObjWorldId`（读取 `actor:getCurMapID()`）；取不到时返回 -1。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定对象当前所在的地图（世界）ID
    local result = Actor:GetCurrMapId(Player:GetHostUin())
    print(result)
```


## GetDefID [​](#getdefid)

`Actor:GetDefID(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 生物定义ID（优先返回自定义资源ID）；取不到返回 nil

- 该方法的其他说明：
  获取指定生物（怪物）的定义ID。优先取 Mod 自定义资源ID `Service.Mod:GetCustomAssetIdByObjId(objid, ObjType.Mob)`，否则取 `actor:getDefID()`；取不到返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定生物（怪物）的定义ID
    local result = Actor:GetDefID(Player:GetHostUin())
    print(result)
```


## GetDropItemInstanceId [​](#getdropiteminstanceid)

`Actor:GetDropItemInstanceId(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 掉落物对象ID

- 返回值及类型：
  - id: [**`string`**](../enums.md#lua_type) 道具实例ID(失败返回nil)

- 该方法的其他说明：
  根据掉落物对象ID获取对应的道具实例ID  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local id = Actor:GetDropItemInstanceId(objid)
```


## GetDropItemNum [​](#getdropitemnum)

`Actor:GetDropItemNum(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 掉落物对象ID

- 返回值及类型：
  - num: [**`number`**](../enums.md#lua_type) 掉落物品数量

- 该方法的其他说明：
  根据掉落物对象ID获取该掉落物的物品数量  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local num = Actor:GetDropItemNum(objId)
```


## GetEntityFacade [​](#getentityfacade)

`Actor:GetEntityFacade(prefab)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - prefab: [**`string`**](../enums.md#lua_type) 实体类型名称

- 返回值及类型：
  - facade: [**`string`**](../enums.md#lua_type) 外观描述信息(失败返回nil)

- 该方法的其他说明：
  根据实体类型名称获取对应的外观描述信息，支持官方模板实体和自定义实体  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
--传入自定义实体prefabid

local result = Actor:GetEntityFacade("s_7509852525127419914_23098")
```


## IsExist [​](#isexist)

`Actor:IsExist(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否存在

- 该方法的其他说明：
  检测指定对象是否存在且存活  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isExist = Actor:IsExist(objId)
```


## GetEyeHeight [​](#geteyeheight)

`Actor:GetEyeHeight(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 角色对象ID

- 返回值及类型：
  - num: [**`number`**](../enums.md#lua_type) 眼睛高度(失败返回nil)

- 该方法的其他说明：
  获取指定角色对象的眼睛高度，用于视线计算  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local height = Actor:GetEyeHeight(objId)
```


## GetFaceDirection [​](#getfacedirection)

`Actor:GetFaceDirection(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID

- 返回值及类型：
  - pos: [**`table`**](../enums.md#lua_type) 轴向上的方向向量{x=number,y=number,z=number}(失败返回nil)

- 返回表字段：

  返回朝向向量表（失败返回 `nil`）：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `x` / `y` / `z` | number | 轴向上的单位方向向量分量 |

  ```lua
  local dir = Actor:GetFaceDirection(Player:GetHostUin())
  print(dir and dir.x, dir and dir.z)
  ```

- 该方法的其他说明：
  获取指定对象当前的朝向方向，返回三个轴向的方向向量  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local face = Actor:GetFaceDirection(objId)
```


## SetFaceDirection [​](#setfacedirection)

`Actor:SetFaceDirection(objid, x, y, z)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID
  - x: [**`number`**](../enums.md#lua_type) 轴向方向X
  - y: [**`number`**](../enums.md#lua_type) 轴向方向Y
  - z: [**`number`**](../enums.md#lua_type) 轴向方向Z

- 参数结构说明：

  **`x`**

  三个分量一起使用，表示朝向向量（会自动归一化）：

  ```lua
  Actor:SetFaceDirection(Player:GetHostUin(), 0, 0, 1)   -- 朝 +Z
  ```

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置指定对象的朝向方向，通过三个轴向的方向向量控制  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Actor:SetFaceDirection(objId, 0, 90, 0)
```


## GetFacePitch [​](#getfacepitch)

`Actor:GetFacePitch(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 生物对象ID

- 返回值及类型：
  - num: [**`number`**](../enums.md#lua_type) 仰望角度(失败返回nil)

- 该方法的其他说明：
  获取指定生物对象的垂直仰望角度（俯仰角）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local num = Actor:GetFacePitch(objid)
```


## SetFacePitch [​](#setfacepitch)

`Actor:SetFacePitch(objid, pitch)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 生物对象ID
  - pitch: [**`number`**](../enums.md#lua_type) 仰望角度

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置指定生物对象的垂直仰望角度（俯仰角）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local pitch = Actor:GetFacePitch(Player:GetHostUin())
```


## GetFaceYaw [​](#getfaceyaw)

`Actor:GetFaceYaw(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 生物对象ID

- 返回值及类型：
  - num: [**`number`**](../enums.md#lua_type) 面朝角度(失败返回nil)

- 该方法的其他说明：
  获取指定生物对象的水平朝向角度（偏航角）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local yaw = Actor:GetFaceYaw(objId)
```


## SetFaceYaw [​](#setfaceyaw)

`Actor:SetFaceYaw(objid, yaw)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 生物对象ID
  - yaw: [**`number`**](../enums.md#lua_type) 面朝角度

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置指定生物对象的水平朝向角度（偏航角）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Actor:SetFaceYaw(objId, 90)
```


## SetFirstSearch [​](#setfirstsearch)

`Actor:SetFirstSearch(objid, firstsearch)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - firstsearch: [**`boolean`**](../enums.md#lua_type) 是否优先搜索目标

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置指定对象是否优先搜索目标（AI 索敌）。`firstsearch` 须为布尔值，内部调用 `actor:SetFirstSearch`。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置指定对象是否优先搜索目标（AI 索敌）
    local result = Actor:SetFirstSearch(Player:GetHostUin(), true)
    print(result)
```


## GetGunInfo [​](#getguninfo)

`Actor:GetGunInfo(objid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 依次返回 枪械品质、枪械等级、特性数量（多返回值）；失败返回 nil

- 该方法的其他说明：
  获取指定对象手持自定义枪械的品质信息。内部调用 `actor:GetGunInfo`，成功时依次返回 `gunQuality`(品质)、`gunLevel`(等级)、`featureCount`(特性数)；失败返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定对象手持自定义枪械的品质信息
    local result = Actor:GetGunInfo(Player:GetHostUin())
    print(result)
```

返回三个值（枪械品质、等级、特性数量），失败返回 `nil`。

```lua
local uin = Player:GetHostUin()
local quality, level, features = Actor:GetGunInfo(uin)
print(quality, level, features)
```


## IsHaveSkill [​](#ishaveskill)

`Actor:IsHaveSkill(objid, slot)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - slot: [**`number`**](../enums.md#lua_type) 技能槽位（从 1 开始）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否拥有该技能

- 该方法的其他说明：
  判断指定对象是否拥有某个技能槽的技能。`slot` 从 1 起，内部按 `slot-1` 调用 `GameplayAbilityUtils:isHaveSkill`；无效时返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 判断指定对象是否拥有某个技能槽的技能
    local result = Actor:IsHaveSkill(Player:GetHostUin(), 1)
    print(result)
```


## SetImmuneType [​](#setimmunetype)

`Actor:SetImmuneType(objid, immunetype, isadd)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID
  - immunetype: [**`number`**](../enums.md#lua_type) 伤害类型枚举(HurtType，-1表示免疫所有伤害) HurtType；取值见[枚举参考 · `HurtType`](../enums.md#cmpenv-hurttype)（共 21 项，如 `HurtType.Antiinjury`）
  - isadd: [**`boolean`**](../enums.md#lua_type) 是否开启免疫

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置指定对象对特定伤害类型的免疫状态，支持设置无敌状态（immunetype=-1）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 设置免疫爆炸伤害

local result = Actor:SetImmuneType(objId, HurtType.Bomb, true)

-- 设置免疫所有伤害

Actor:SetImmuneType(objId, HurtType.All, true)
```


## GetItemId [​](#getitemid)

`Actor:GetItemId(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 掉落物对象ID

- 返回值及类型：
  - id: [**`number`**](../enums.md#lua_type) 掉落物类型ID(失败返回nil)

- 该方法的其他说明：
  根据掉落物对象ID获取对应的物品类型ID  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local itemId = Actor:GetItemId(objId)
```


## GetLastFallSpeed [​](#getlastfallspeed)

`Actor:GetLastFallSpeed(objid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 最近一次下落速度；取不到返回 0

- 该方法的其他说明：
  获取指定对象最近一次的下落速度。内部通过 `getFuncWrapper():getLastFallSpeed()` 获取，取不到时返回 0。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定对象最近一次的下落速度
    local result = Actor:GetLastFallSpeed(Player:GetHostUin())
    print(result)
```


## GetLevelMode [​](#getlevelmode)

`Actor:GetLevelMode()`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否为星际关卡模式；环境不支持时为 nil

- 该方法的其他说明：
  获取当前关卡是否为星际（星级）关卡模式。首次调用时从世界基础设置 `baseSettingMgr:getLevelModelAttr(LEVEL_MODE_ISOPEN)` 读取并缓存到内部 `_isStarLevelMode`；环境不支持时返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取当前关卡是否为星际（星级）关卡模式
    Actor:GetLevelMode()
```


## FindLevelNearestBlock [​](#findlevelnearestblock)

`Actor:FindLevelNearestBlock(objid, blockid, blockRange)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - blockid: [**`number/string`**](../enums.md#lua_type) 方块ID（数值或资源字符串）
  - blockRange: [**`number`**](../enums.md#lua_type) 搜索半径（格）

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 依次返回 方块坐标 x、y、z（多返回值）；未找到返回 nil

- 该方法的其他说明：
  在指定对象附近查找最近的指定方块。`blockid` 可为数值或资源字符串（字符串经 `Service.Mod:GetCfgIdByAssetId` 转配置ID），`blockRange` 为搜索半径；成功返回方块坐标 `x、y、z`，否则返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 在指定对象附近查找最近的指定方块
    local result = Actor:FindLevelNearestBlock(Player:GetHostUin(), 0, 10)
    print(result)
```

```lua
local uin = Player:GetHostUin()
local x, y, z = Actor:FindLevelNearestBlock(uin, 1001, 20)
if x then
    print("最近方块坐标:", x, y, z)
end
```


## FindLevelRandomsortBlock [​](#findlevelrandomsortblock)

`Actor:FindLevelRandomsortBlock(objid, blockid, blockRange)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - blockid: [**`number/string`**](../enums.md#lua_type) 方块ID（数值或资源字符串）
  - blockRange: [**`number`**](../enums.md#lua_type) 搜索半径（格）

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 依次返回 方块坐标 x、y、z（多返回值）；未找到返回 nil

- 该方法的其他说明：
  在指定对象附近以随机顺序查找指定的方块。参数与返回值同 `FindLevelNearestBlock`，内部调用 `FindComponent:findLevelRandomsortBlock`，成功返回方块坐标 `x、y、z`，否则返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 在指定对象附近以随机顺序查找指定的方块
    local result = Actor:FindLevelRandomsortBlock(Player:GetHostUin(), 0, 10)
    print(result)
```


## GetMainModel [​](#getmainmodel)

`Actor:GetMainModel(facade)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - facade: [**`string`**](../enums.md#lua_type) 外观字符串（如 `ModelCompObj_<对象ID>`）

- 返回值及类型：
  - result: [**`string`**](../enums.md#lua_type) 主模型名（或原样返回的外观串）；非字符串入参返回 nil

- 该方法的其他说明：
  从外观字符串中解析出主模型名。若 `facade` 形如 `ModelCompObj_<对象ID>`，则查该对象的 Model 组件并返回其 `GetModel()`；否则原样返回 `facade`。非字符串入参返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 从外观字符串中解析出主模型名
    local result = Actor:GetMainModel("ModelCompObj_1")
    print(result)
```


## GetMaxHP [​](#getmaxhp)

`Actor:GetMaxHP(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 角色对象ID

- 返回值及类型：
  - num: [**`number`**](../enums.md#lua_type) 最大生命值(失败返回nil)

- 该方法的其他说明：
  获取指定角色的最大生命值，包括所有属性加成  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local num = Actor:GetMaxHP(objid)
```


## IsMob [​](#ismob)

`Actor:IsMob(objid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否为生物（怪物）

- 该方法的其他说明：
  判断指定对象是否为生物（怪物）。仅当对象ID大于玩家ID上限（4294967296）且能在 `WorldMgr` 中查到对应生物时返回 true，否则 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 判断指定对象是否为生物（怪物）
    local result = Actor:IsMob(Player:GetHostUin())
    print(result)
```


## SetModAttrib [​](#setmodattrib)

`Actor:SetModAttrib(objid, attrtype, value)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - attrtype: [**`number`**](../enums.md#lua_type) 修正属性类型；取值见[枚举参考 · `ModAttribType`](../enums.md#cmpenv-modattribtype)（共 37 项，如 `ModAttribType.MoveSpeed`）
  - value: [**`number`**](../enums.md#lua_type) 属性值

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置指定对象的一条修正（Mod）属性值。入参 `attrtype`、`value` 须为数值，内部调用 `actor:getLivingAttrib():setModAttrib(attrtype, value)`；仅对拥有 LivingAttrib 的生物生效。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置指定对象的一条修正（Mod）属性值
    local result = Actor:SetModAttrib(Player:GetHostUin(), 0, 0)
    print(result)
```


## GetMotion [​](#getmotion)

`Actor:GetMotion(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID

- 返回值及类型：
  - x: [**`number`**](../enums.md#lua_type) 运动速度X
  - y: [**`number`**](../enums.md#lua_type) 运动速度Y
  - z: [**`number`**](../enums.md#lua_type) 运动速度Z(未移动时速度为0)

- 该方法的其他说明：
  获取指定对象当前的移动速度，返回三个轴向的速度分量  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x, y, z = Actor:GetMotion(objId)
```


## SetMotionChange [​](#setmotionchange)

`Actor:SetMotionChange(objid, x, y, z)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - x: [**`number`**](../enums.md#lua_type) 速度分量 x
  - y: [**`number`**](../enums.md#lua_type) 速度分量 y
  - z: [**`number`**](../enums.md#lua_type) 速度分量 z

- 返回值及类型：
  - result: [**`boolean/number`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  直接设置指定对象的运动速度向量（覆盖当前运动）。内部以 `Rainbow.Vector3f(x, y, z)` 构造速度并调用 `actor:setMotionChange`。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 直接设置指定对象的运动速度向量（覆盖当前运动）
    local result = Actor:SetMotionChange(Player:GetHostUin(), 0, 0, 0)
    print(result)
```


## SetMountActorAttr [​](#setmountactorattr)

`Actor:SetMountActorAttr(objid, isRote, isPlayerContrl, isCloseAI)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - isRote: [**`boolean`**](../enums.md#lua_type) 是否可旋转
  - isPlayerContrl: [**`boolean`**](../enums.md#lua_type) 是否允许玩家控制方向
  - isCloseAI: [**`boolean`**](../enums.md#lua_type) 是否关闭 AI

- 返回值及类型：
  - result: [**`object`**](../enums.md#lua_type) 被设置的对象（GameObject）；对象不存在或无 Ride 组件时为 nil

- 该方法的其他说明：
  设置坐骑（可骑乘对象）的骑乘属性。`isRote` 是否可旋转、`isPlayerContrl` 是否允许玩家控制方向、`isCloseAI` 是否关闭 AI；通过对象的 `Ride` 组件设置，并返回该对象（GameObject）。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置坐骑（可骑乘对象）的骑乘属性
    local result = Actor:SetMountActorAttr(Player:GetHostUin(), true, true, false)
    print(result)
```

设置的是对象 `Ride` 组件的三个属性（是否可旋转、是否允许玩家控制方向、是否关闭 AI），并返回该对象。配合 `Actor:SetRidePosition` 调整骑乘点偏移。

```lua
Actor:SetMountActorAttr(mountObjId, true, true, false)
Actor:SetRidePosition(mountObjId, 0, 0.5, 0)
```


## FindNearestBlock [​](#findnearestblock)

`Actor:FindNearestBlock(objid, blockid, blockRange)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID
  - blockid: [**`number / string`**](../enums.md#lua_type) 查找的方块类型ID
  - blockRange: [**`number`**](../enums.md#lua_type) 查找范围(传1表示1格方块距离)

- 返回值及类型：
  - x: [**`number`**](../enums.md#lua_type) 方块坐标X
  - y: [**`number`**](../enums.md#lua_type) 方块坐标Y
  - z: [**`number`**](../enums.md#lua_type) 方块坐标Z(失败返回nil)

- 该方法的其他说明：
  在指定对象附近查找某个类型方块的最近位置，返回方块坐标  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x, y, z = Actor:FindNearestBlock(objid, blockid, blockRange)
```


## GetNickName [​](#getnickname)

`Actor:GetNickName(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 角色对象ID

- 返回值及类型：
  - name: [**`string`**](../enums.md#lua_type) 角色昵称(失败返回nil)

- 该方法的其他说明：
  根据角色对象ID获取该角色的昵称，支持玩家和生物  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 获取玩家昵称

local nickname = Actor:GetNickName(Player:GetHostUin())
```


## SetNickName [​](#setnickname)

`Actor:SetNickName(objid, nickname)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 角色对象ID
  - nickname: [**`string`**](../enums.md#lua_type) 昵称

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置指定角色的昵称，会自动过滤敏感词  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()
local ok = Actor:SetNickName(playerid, "小明")
print("设置昵称:", ok)
```


## GetObjType [​](#getobjtype)

`Actor:GetObjType(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID

- 返回值及类型：
  - itype: [**`number`**](../enums.md#lua_type) 对象类型枚举(ObjType)(失败返回nil)；取值见[枚举参考 · `ObjType`](../enums.md#todev-objtype)（共 20 项，如 `ObjType.StatusEffect`）

- 该方法的其他说明：
  获取指定对象的类型，判断对象是玩家、生物还是其他类型  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local objType = Actor:GetObjType(objId)
```


## GetObjTypeByActor [​](#getobjtypebyactor)

`Actor:GetObjTypeByActor(actor)`

- **API 信息**：🚫 未注入全局服务（`DevApiCfg.services` / `devServices` 均未登记）

- 参数及类型：
  - actor: [**`number`**](../enums.md#lua_type) 数值/枚举

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 返回获取到的对象类型角色（类型：number）；取值见[枚举参考 · `ObjType`](../enums.md#todev-objtype)（共 20 项，如 `ObjType.StatusEffect`）

- 该方法的其他说明：
  根据角色获取对象类型。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 根据角色获取对象类型
    local result = Actor:GetObjTypeByActor(0)
    print(result)
```


## GetObjWorldId [​](#getobjworldid)

`Actor:GetObjWorldId(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 角色对象ID

- 返回值及类型：
  - id: [**`number`**](../enums.md#lua_type) 星球ID(失败返回-1)

- 该方法的其他说明：
  获取指定角色当前所在的星球ID  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local worldId = Actor:GetObjWorldId(Player:GetHostUin())
```


## GetOrientation [​](#getorientation)

`Actor:GetOrientation(objid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 依次返回 本地旋转欧拉角 x、y、z（多返回值）；对象无效返回 nil

- 该方法的其他说明：
  获取指定对象当前的本地旋转欧拉角。内部调用 `actor:GetLocalRotationEuler()`，依次返回 `x、y、z`；对象无效返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定对象当前的本地旋转欧拉角
    local result = Actor:GetOrientation(Player:GetHostUin())
    print(result)
```


## SetOrientation [​](#setorientation)

`Actor:SetOrientation(objid, x, y, z)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - x: [**`number`**](../enums.md#lua_type) 欧拉角 x（物件用）
  - y: [**`number`**](../enums.md#lua_type) 欧拉角 y（偏航角，非物件用）
  - z: [**`number`**](../enums.md#lua_type) 欧拉角 z（物件用）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置指定对象的朝向/旋转。若对象为物件（`IsObject`）则设置本地欧拉旋转角 `(x, y, z)`；否则仅用 `y` 调用 `SetFaceYaw`（偏航角）。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置指定对象的朝向/旋转
    local result = Actor:SetOrientation(Player:GetHostUin(), 0, 0, 0)
    print(result)
```


## GetOverlayGravity [​](#getoverlaygravity)

`Actor:GetOverlayGravity(objid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 叠加重力倍率（默认 1）；objid 非法返回 false

- 该方法的其他说明：
  读取指定对象的叠加重力倍率。从触发器全局数据（扩展字段 5）取值并除以 -8 还原；读取失败时返回 1。`objid` 非法时返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 读取指定对象的叠加重力倍率
    local result = Actor:GetOverlayGravity(Player:GetHostUin())
    print(result)
```


## SetOverlayGravity [​](#setoverlaygravity)

`Actor:SetOverlayGravity(objid, val)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - val: [**`number`**](../enums.md#lua_type) 叠加重力倍率（限制在 -1~10）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置指定对象的叠加重力倍率。`val` 会被限制在 [-1, 10]，再乘以 -8 后经触发器全局数据（扩展字段 5）写入；内部会按需初始化全局数据。返回是否设置成功。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置指定对象的叠加重力倍率
    local result = Actor:SetOverlayGravity(Player:GetHostUin(), 1)
    print(result)
```

**说明**

传入值会被限制在 `[-1, 10]`，再乘以 `-8` 写入引擎扩展字段；`1` 表示正常重力、`0` 表示失重、负数表示反重力（天空中漂浮）。读取请配合 `Actor:GetOverlayGravity`。

```lua
local uin = Player:GetHostUin()
Actor:SetOverlayGravity(uin, 0)   -- 失重
print(Actor:GetOverlayGravity(uin))
```


## GetPickupObjID [​](#getpickupobjid)

`Actor:GetPickupObjID(objid, roleType)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 角色对象ID
  - roleType: [**`number`**](../enums.md#lua_type) 角色类型(1=举起者CARRYING, 2=被举起者CARRIED)；取值见[枚举参考 · `RolePickupType`](../enums.md#cmpenv-rolepickuptype)（共 2 项，如 `RolePickupType.Carrying`）

- 返回值及类型：
  - id: [**`number`**](../enums.md#lua_type) 角色对象ID(失败返回0)

- 该方法的其他说明：
  获取指定角色举起的角色对象ID或被举起的角色对象ID  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local id = Actor:GetPickupObjID(objid, roleType)
```


## IsPlayer [​](#isplayer)

`Actor:IsPlayer(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否为玩家

- 该方法的其他说明：
  检测指定对象ID是否为玩家对象  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local isPlayer = Actor:IsPlayer(objId)
```


## GetPosition [​](#getposition)

`Actor:GetPosition(objid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID

- 返回值及类型：
  - x: [**`number`**](../enums.md#lua_type) 目标X坐标
  - y: [**`number`**](../enums.md#lua_type) 目标Y坐标
  - z: [**`number`**](../enums.md#lua_type) 目标Z坐标(失败返回nil)

- 该方法的其他说明：
  获取指定对象的位置坐标，返回三个轴向的坐标值，坐标会自动转换为外部单位  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local x, y, z = Actor:GetPosition(objId)
```


## SetPosition [​](#setposition)

`Actor:SetPosition(objid, x, y, z)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 角色对象ID
  - x: [**`number`**](../enums.md#lua_type) 目标X坐标
  - y: [**`number`**](../enums.md#lua_type) 目标Y坐标
  - z: [**`number`**](../enums.md#lua_type) 目标Z坐标

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置指定角色对象的位置坐标，支持玩家和生物，坐标会自动转换为内部单位  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Actor:SetPosition(objId, x, y, z)
```


## SetRidePosition [​](#setrideposition)

`Actor:SetRidePosition(objid, x, y, z)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) 无返回值

- 该方法的其他说明：
  设置坐骑对象的骑乘点位置偏移。通过对象 `Ride` 组件的 `SetPosition(x, y, z)` 设置；无返回值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置坐骑对象的骑乘点位置偏移
    Actor:SetRidePosition(Player:GetHostUin(), 0, 0, 0)
```


## GetRidingActorObjId [​](#getridingactorobjid)

`Actor:GetRidingActorObjId(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 角色对象ID

- 返回值及类型：
  - id: [**`number`**](../enums.md#lua_type) 生物对象ID(失败返回0)

- 该方法的其他说明：
  获取指定角色对象正在骑乘的生物对象ID  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local ridingObjId = Actor:GetRidingActorObjId(Player:GetHostUin())
```


## SetScale [​](#setscale)

`Actor:SetScale(objid, x, y, z)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置指定对象的缩放大小。若对象为物件（`IsObject`）则设置本地缩放 `(x, y, z)`；否则仅用 `y` 调用 `actor:setScale`（整体等比缩放）。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置指定对象的缩放大小
    local result = Actor:SetScale(Player:GetHostUin(), 0, 0, 0)
    print(result)
```


## GetSkillCD [​](#getskillcd)

`Actor:GetSkillCD(objid, slot)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - slot: [**`number`**](../enums.md#lua_type) 技能槽位（从 1 开始）

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 当前技能冷却时间；无效返回 nil

- 该方法的其他说明：
  获取指定对象某个技能槽的当前冷却时间。`slot` 从 1 起，内部按 `slot-1` 调用 `GameplayAbilityUtils:GetSkillCD`；无效返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定对象某个技能槽的当前冷却时间
    local result = Actor:GetSkillCD(Player:GetHostUin(), 1)
    print(result)
```


## SetSkillCD [​](#setskillcd)

`Actor:SetSkillCD(objid, slot, cd)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - slot: [**`number`**](../enums.md#lua_type) 技能槽位（从 1 开始）
  - cd: [**`number`**](../enums.md#lua_type) 冷却时间（秒）

- 返回值及类型：
  - result: [**`boolean/number`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置指定对象某个技能槽的当前冷却时间。`slot` 从 1 起，内部按 `slot-1` 调用 `GameplayAbilityUtils:SetSkillCD`。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置指定对象某个技能槽的当前冷却时间
    local result = Actor:SetSkillCD(Player:GetHostUin(), 1, 0)
    print(result)
```


## SetSkillCDInfo [​](#setskillcdinfo)

`Actor:SetSkillCDInfo(objid, slot, maxcd, isauto)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - slot: [**`number`**](../enums.md#lua_type) 技能槽位（从 1 开始）
  - maxcd: [**`number`**](../enums.md#lua_type) 最大冷却时间
  - isauto: [**`boolean`**](../enums.md#lua_type) 是否自动冷却

- 返回值及类型：
  - result: [**`boolean/number`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  设置指定对象某个技能槽的冷却信息：最大冷却时间 `maxcd` 与是否自动 `isauto`。`slot` 从 1 起，内部按 `slot-1` 调用 `GameplayAbilityUtils:SetSkillCDInfo`。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 设置指定对象某个技能槽的冷却信息：最大冷却时间 maxcd 与是否自动 isauto
    local result = Actor:SetSkillCDInfo(Player:GetHostUin(), 1, 0, true)
    print(result)
```


## GetSkillMaxCD [​](#getskillmaxcd)

`Actor:GetSkillMaxCD(objid, slot)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - slot: [**`number`**](../enums.md#lua_type) 技能槽位（从 1 开始）

- 返回值及类型：
  - result: [**`number`**](../enums.md#lua_type) 技能最大冷却时间；无效返回 nil

- 该方法的其他说明：
  获取指定对象某个技能槽的最大冷却时间。`slot` 从 1 起，内部按 `slot-1` 调用 `GameplayAbilityUtils:GetSkillMaxCD`；无效返回 nil。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 获取指定对象某个技能槽的最大冷却时间
    local result = Actor:GetSkillMaxCD(Player:GetHostUin(), 1)
    print(result)
```


## CheckSyncAction [​](#checksyncaction)

`Actor:CheckSyncAction(actor)`

- **API 信息**：🚫 未注入全局服务（`DevApiCfg.services` / `devServices` 均未登记）

- 参数及类型：
  - actor: [**`number`**](../enums.md#lua_type) 数值/枚举

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) （无返回值）

- 该方法的其他说明：
  检测动作。内部通过调用 `GameObject:FindGameObject` 等接口完成。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 检测动作
    Actor:CheckSyncAction(0)
```


## GetTags [​](#gettags)

`Actor:GetTags(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID

- 返回值及类型：
  - tags: [**`table`**](../enums.md#lua_type) 标签数组(失败返回nil)

- 返回表字段：

  返回**标签字符串数组**（无标签返回 `nil`）：

  | 下标 | 类型 | 说明 |
  | --- | --- | --- |
  | `[1..n]` | string | 标签文本（由 `Actor:AddTags` 写入） |

  ```lua
  local tags = Actor:GetTags(Player:GetHostUin())
  for _, tag in ipairs(tags or {}) do print(tag) end
  ```

- 该方法的其他说明：
  获取指定对象的所有标签列表  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

if Actor:AddTags(playerid, { "Boss", "Flying" }, 2) then
    local tags = Actor:GetTags(playerid)

    if tags then
        for i, tag in ipairs(tags) do
            print(i, tag)  -- 1 Boss / 2 Flying
        end
    end
end
```


## HasTags [​](#hastags)

`Actor:HasTags(objid, tags, mathcmode, bexactmatch)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID
  - tags: [**`string / table`**](../enums.md#lua_type) 标签或标签数组
  - mathcmode: [**`number`**](../enums.md#lua_type) 匹配方式(MatchMode) MatchMode；取值见[枚举参考 · `MatchMode`](../enums.md#cmpenv-matchmode)（共 2 项，如 `MatchMode.Any`）
  - bexactmatch: [**`boolean`**](../enums.md#lua_type) 每条标签是否精确匹配

- 参数结构说明：

  **`tags`**

  `tags` 为要检测的标签数组，`mathcmode` 决定匹配方式：

  | 参数 | 类型 | 说明 |
  | --- | --- | --- |
  | `tags` | table | 标签字符串数组，如 `{ "Boss", "Flying" }` |
  | `mathcmode` | number | `0` 任一命中即返回 true；`1` 需全部命中 |
  | `bexactmatch` | boolean | `true` 时标签必须完全相等（区分整串匹配） |

  ```lua
  print(Actor:HasTags(Player:GetHostUin(), { "Boss" }, 0, true))
  ```

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否具有标签

- 该方法的其他说明：
  检测指定对象是否具有指定标签，支持部分匹配方式和精确匹配  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

Actor:AddTags(playerid, { "Boss" }, 1)

-- 第三个参数 mathcmode：0 任一命中 / 1 全部命中
local hit = Actor:HasTags(playerid, { "Boss", "Flying" }, 0, true)
print("是否带 Boss 标签:", hit)
```


## GetTeam [​](#getteam)

`Actor:GetTeam(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 角色对象ID

- 返回值及类型：
  - id: [**`number`**](../enums.md#lua_type) 队伍ID(失败返回nil)；取值见[枚举参考 · `AbsoluteCampType`](../enums.md#cmpenv-absolutecamptype)（共 12 项，如 `AbsoluteCampType.Noteam`）

- 该方法的其他说明：
  根据角色对象ID获取该角色所属的队伍ID  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local team = Actor:GetTeam(Player:GetHostUin())
```


## SetTeam [​](#setteam)

`Actor:SetTeam(objid, teamid, bResetAttr)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 角色对象ID
  - teamid: [**`number`**](../enums.md#lua_type) 队伍ID(AbsoluteCampType) AbsoluteCampType；取值见[枚举参考 · `AbsoluteCampType`](../enums.md#cmpenv-absolutecamptype)（共 12 项，如 `AbsoluteCampType.Noteam`）
  - bResetAttr: [**`boolean`**](../enums.md#lua_type) 是否重置属性(仅玩家有效，默认false)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置指定角色的队伍ID，可指定是否重置属性（仅对玩家有效）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 设置玩家为3队

local result = Actor:SetTeam(Player:GetHostUin(), AbsoluteCampType.Team3)
```


## AddHp [​](#addhp)

`Actor:AddHp(objid, hp)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 角色对象ID
  - hp: [**`number`**](../enums.md#lua_type) 血量值(hp>0增加血量,hp<0减少血量)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否操作成功

- 该方法的其他说明：
  增加或减少指定角色的当前生命值，正数增加，负数减少  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local bool = Actor:AddHp(objid, hp)
```


## AddModAttrib [​](#addmodattrib)

`Actor:AddModAttrib(objid, attrtype, value)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - attrtype: [**`number`**](../enums.md#lua_type) 修正属性类型；取值见[枚举参考 · `ModAttribType`](../enums.md#cmpenv-modattribtype)（共 37 项，如 `ModAttribType.MoveSpeed`）
  - value: [**`number`**](../enums.md#lua_type) 增量值

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  为指定对象增加一条修正（Mod）属性值。入参 `attrtype`、`value` 须为数值，内部调用 `actor:getLivingAttrib():addModAttrib(attrtype, value)`；仅对拥有 LivingAttrib 的生物生效。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 为指定对象增加一条修正（Mod）属性值
    local result = Actor:AddModAttrib(Player:GetHostUin(), 0, 0)
    print(result)
```


## AppendSpeed [​](#appendspeed)

`Actor:AppendSpeed(objid, vx, vy, vz)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID
  - vx: [**`number`**](../enums.md#lua_type) 轴向速度X
  - vy: [**`number`**](../enums.md#lua_type) 轴向速度Y
  - vz: [**`number`**](../enums.md#lua_type) 轴向速度Z

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否附加成功

- 该方法的其他说明：
  给指定对象附加一个速度，在三个轴向上叠加速度分量  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 给对象增加个x轴20,y轴10,z轴0的移动速度

local result = Actor:AppendSpeed(objId, 20, 10, 0)
```


## AddTags [​](#addtags)

`Actor:AddTags(objid, tags, icount)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID
  - tags: [**`string / table`**](../enums.md#lua_type) 标签或标签数组(数值字母下划线组合)
  - icount: [**`number`**](../enums.md#lua_type) 引用计数(默认1)

- 参数结构说明：

  **`tags`**

  `tags` 为标签字符串数组；`icount` 为标签个数（不传时取 `#tags`）：

  ```lua
  Actor:AddTags(Player:GetHostUin(), { "Boss", "Flying" }, 2)
  -- 之后 Actor:GetTags / Actor:HasTags / Area:GetActorsByTags 均可读到
  ```

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否添加成功

- 该方法的其他说明：
  为指定对象添加标签，支持批量添加，标签由数值、字母和下划线组合，支持引用计数  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local tags = { "A.B.C", "A.D.E", "F.G.H" }

local result = Actor:AddTags(uin, tags, 1)

if result then

    print("添加标签成功", result)

end
```


## InitTriggerGlobalData [​](#inittriggerglobaldata)

`Actor:InitTriggerGlobalData()`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) 无返回值

- 该方法的其他说明：
  初始化触发器全局数据管理器。当 `TriggerScriptMgr` 存在时，把内部 `triggerglobaldata` 指向其全局数据管理器；供 `SetOverlayGravity` / `GetOverlayGravity` 等按需调用。无返回值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 初始化触发器全局数据管理器
    Actor:InitTriggerGlobalData()
```


## DropActor [​](#dropactor)

`Actor:DropActor(objid, dir, isThrow, speed, hasInertance)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 投掷动作对象ID
  - dir: [**`table`**](../enums.md#lua_type) 投掷方向{x=number,y=number,z=number}
  - isThrow: [**`boolean`**](../enums.md#lua_type) 是否投掷
  - speed: [**`number`**](../enums.md#lua_type) 投掷速度
  - hasInertance: [**`boolean`**](../enums.md#lua_type) 是否有惯性

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否投掷成功

- 该方法的其他说明：
  尝试投掷指定角色对象，支持设置投掷方向、速度、是否投掷和是否有惯性  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Actor:DropActor(Player:GetHostUin(), {x = 1, y = 2, z = 0}, true, 500, true)
```


## ClearActorWithId [​](#clearactorwithid)

`Actor:ClearActorWithId(actorid, bkill, worldId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - actorid: [**`number / string`**](../enums.md#lua_type) 生物类型ID
  - bkill: [**`boolean`**](../enums.md#lua_type) 是否杀死生物(默认false，影响是否产生掉落物)
  - worldId: [**`number`**](../enums.md#lua_type) 星球ID(默认当前主机所在星球)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否清除成功

- 该方法的其他说明：
  清除指定类型的所有生物，可设置是否杀死生物（影响是否产生掉落物）和指定星球  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Actor:ClearActorWithId(3400, false, WorldId)

local count = 0

for _, objId in ipairs(objs) do

    local obj = GameObject:FindObject(objId)

    if obj then

        count = count + 1

    end

end
```


## RemoveTags [​](#removetags)

`Actor:RemoveTags(objid, tags, icount)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID
  - tags: [**`string / table`**](../enums.md#lua_type) 标签或标签数组
  - icount: [**`number`**](../enums.md#lua_type) 引用计数(默认0，传0全部删除)

- 参数结构说明：

  **`tags`**

  `tags` 为要移除的标签数组，`icount` 为移除数量（不传时取 `#tags`）：

  ```lua
  Actor:RemoveTags(Player:GetHostUin(), { "Boss" }, 1)
  ```

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否删除成功

- 该方法的其他说明：
  从指定对象删除标签，支持批量删除，引用计数为0时全部删除  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local bool = Actor:RemoveTags(objid, tags, icount)
```


## ClearTags [​](#cleartags)

`Actor:ClearTags(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否清空成功

- 该方法的其他说明：
  清空指定对象的所有标签  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Actor:ClearTags(uin)
```


## PlayAct [​](#playact)

`Actor:PlayAct(objid, actid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - actid: [**`number`**](../enums.md#lua_type) 动作ID（触发器动作定义）

- 返回值及类型：
  - result: [**`boolean/number`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  让指定对象播放指定动作。先校验动作定义 `DefMgr:getTriggerActDef(actid)` 存在；玩家通过任务 `PLAYER_PLAY_ACT` 下发，生物调用 `actor:playActForTrigger(actid)`。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 让指定对象播放指定动作
    local result = Actor:PlayAct(Player:GetHostUin(), 0)
    print(result)
```


## StopAllAnim [​](#stopallanim)

`Actor:StopAllAnim(objid)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)

- 返回值及类型：
  - result: [**`boolean/number`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  停止指定对象正在播放的所有动画。内部调用 `actor:getBody():stopAllAnim()` 并返回其结果；对象无效返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 停止指定对象正在播放的所有动画
    local result = Actor:StopAllAnim(Player:GetHostUin())
    print(result)
```


## PlayAnim [​](#playanim)

`Actor:PlayAnim(objid, animid, speed, loop)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID
  - animid: [**`number / string`**](../enums.md#lua_type) 动作ID
  - speed: [**`number`**](../enums.md#lua_type) 播放速度
  - loop: [**`number / boolean`**](../enums.md#lua_type) 播放模式(AnimMode)或是否循环 AnimMode；取值见[枚举参考 · `AnimMode`](../enums.md#cmpenv-animmode)（共 4 项，如 `AnimMode.Loop`）

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否播放成功

- 该方法的其他说明：
  在指定对象身上播放动作，支持设置播放速度和循环模式，播放成功会触发事件  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Actor:PlayAnim(objId, 100100, 1, AnimMode.Default)
```


## PlayAnimById [​](#playanimbyid)

`Actor:PlayAnimById(objid, animid, inputloopmode, playLayer, crossfade)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - animid: [**`number`**](../enums.md#lua_type) 动画ID
  - inputloopmode: [**`number`**](../enums.md#lua_type) 循环模式（AnimMode：Loop 循环 / Once 单次）；取值见[枚举参考 · `AnimMode`](../enums.md#cmpenv-animmode)（共 4 项，如 `AnimMode.Loop`）
  - playLayer: [**`number`**](../enums.md#lua_type) 播放层级
  - crossfade: [**`number`**](../enums.md#lua_type) 过渡（淡入）时间

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否播放成功

- 该方法的其他说明：
  为指定对象播放指定ID的动画（新版模型）。内部调用 `actor:playAnimByIdNew(animid, inputloopmode, playLayer, crossfade)`，可分别指定循环模式、播放层级与过渡淡入时间。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 为指定对象播放指定ID的动画（新版模型）
    local result = Actor:PlayAnimById(Player:GetHostUin(), 1, 0, 0, 0)
    print(result)
```


## PlayAnimByObj [​](#playanimbyobj)

`Actor:PlayAnimByObj(objidA, objidB, breplay)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：广播

- 参数及类型：
  - objidA: [**`number`**](../enums.md#lua_type) 对象ID A
  - objidB: [**`number`**](../enums.md#lua_type) 对象ID B
  - breplay: [**`boolean`**](../enums.md#lua_type) 是否重新播放(默认false)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否播放成功(仅玩家、生物、实体生效)

- 该方法的其他说明：
  使对象A播放对象B的动作，仅玩家、生物和实体生效，模型外观最好一致  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local ret =  Actor:PlayAnim(uin, "100101", 1, AnimMode.Loop) -- 玩家播放奔跑动画

if ret then

    self:ThreadWait(0.2)

    -- 如果objId对应的模型如果没有动画 就播放不成功 跟随播放的生物最好不要动 可能会被其他状态打断

    ret = Actor:PlayAnimByObj(objId , uin ,true) -- 重新播放

end
```


## PlayBodyEffect [​](#playbodyeffect)

`Actor:PlayBodyEffect(objid, itype)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - itype: [**`number/string`**](../enums.md#lua_type) 效果类型；取值见[枚举参考 · `ActorBodyEffect`](../enums.md#cmpenv-actorbodyeffect)（共 40 项，如 `ActorBodyEffect.Hurt`）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  按效果类型播放对象身上的特效（`itype` 为效果类型）。内部调用 `EffectComponent:playBodyEffect`。注意：源码类型校验写作 `type(itype) ~= "string" or type(itype) ~= "number"`，该条件恒成立，导致函数在进入调用前即返回 false，当前版本实际不生效。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 按效果类型播放对象身上的特效（itype 为效果类型）
    local result = Actor:PlayBodyEffect(Player:GetHostUin(), 0)
    print(result)
```

⚠️ **源码缺陷提示**：函数开头的类型校验为

```lua
if type(itype) ~= "string" or type(itype) ~= "number" then
    return false
end
```

`string` 与 `number` 的 `type` 不可能同时满足，该条件恒为真，函数会在调用 `EffectComponent:playBodyEffect` 之前直接返回 `false`。需要给对象挂特效时，请改用 [`PlayBodyEffectById`](#playbodyeffectbyid)（按粒子ID）或 [`PlayBodyEffectByFile`](#playbodyeffectbyfile)（按资源名）。


## StopBodyEffect [​](#stopbodyeffect)

`Actor:StopBodyEffect(objid, itype)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - itype: [**`number/string`**](../enums.md#lua_type) 效果类型；取值见[枚举参考 · `ActorBodyEffect`](../enums.md#cmpenv-actorbodyeffect)（共 40 项，如 `ActorBodyEffect.Hurt`）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  停止对象身上指定类型的特效（`itype` 为效果类型）。内部调用 `EffectComponent:stopBodyEffect`。注意：与 `PlayBodyEffect` 相同，源码类型校验条件 `type(itype) ~= "string" or type(itype) ~= "number"` 恒成立，函数在进入调用前即返回 false，当前版本实际不生效。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 停止对象身上指定类型的特效（itype 为效果类型）
    local result = Actor:StopBodyEffect(Player:GetHostUin(), 0)
    print(result)
```

⚠️ 与 `PlayBodyEffect` 相同，源码开头的 `type(itype) ~= "string" or type(itype) ~= "number"` 恒为真，函数在调用 `EffectComponent:stopBodyEffect` 之前即返回 `false`，当前版本实际不生效。停止特效可改用 `Actor:StopBodyEffectById`（按粒子ID停止）。


## PlayBodyEffectByFile [​](#playbodyeffectbyfile)

`Actor:PlayBodyEffectByFile(objid, filename, sync)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - filename: [**`string`**](../enums.md#lua_type) 特效文件名（资源名）
  - sync: [**`boolean`**](../enums.md#lua_type) 是否同步到客户端（默认 true）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  按特效文件名播放对象身上的特效。`filename` 需为字符串（先 `tostring` 转换），`sync` 为是否同步（默认 true，须为布尔值）；内部调用 `EffectComponent:playBodyEffectByName`。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 按特效文件名播放对象身上的特效
    local result = Actor:PlayBodyEffectByFile(Player:GetHostUin(), filename, true)
    print(result)
```


## PlayBodyEffectById [​](#playbodyeffectbyid)

`Actor:PlayBodyEffectById(objid, particleId, scale, ptme)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - particleId: [**`number/table`**](../enums.md#lua_type) 粒子（特效）ID，或 ID 数组
  - scale: [**`number`**](../enums.md#lua_type) 缩放比例（默认 1）
  - ptme: [**`number`**](../enums.md#lua_type) 播放时长（秒）；省略时按特效定义或 -1（持续播放）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否至少有一个特效播放成功

- 该方法的其他说明：
  按粒子（特效）ID播放对象身上的特效。支持一次传入单个ID或多个ID的数组（`particleId` 为 number 或 table）；逐个查 `DefMgr:getParticleDef` 取特效名后调用 `EffectComponent:playBodyEffectForTrigger`；`ptme` 为播放时长（秒），特效 `PlayMode==2` 且未指定时用定义里的 `Playtime`，否则默认 -1（持续播放），`scale` 默认 1；并记录最后创建的特效ID。任一成功返回 true。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 按粒子（特效）ID播放对象身上的特效
    local result = Actor:PlayBodyEffectById(Player:GetHostUin(), 0, 1, 0)
    print(result)
```

`particleId` 支持单个ID或 ID 数组；`ptme`（播放时长，秒）省略时按特效定义的播放模式决定：`PlayMode==2` 取定义里的 `Playtime`，否则取 `-1`（持续播放）。

```lua
local uin = Player:GetHostUin()
-- 依次播放两个特效，各持续 3 秒
Actor:PlayBodyEffectById(uin, { 1001, 1002 }, 1, 3)
```


## StopBodyEffectById [​](#stopbodyeffectbyid)

`Actor:StopBodyEffectById(objid, particleId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 生物对象ID
  - particleId: [**`number / string / table`**](../enums.md#lua_type) 粒子特效ID或ID数组

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否停止成功

- 该方法的其他说明：
  停止指定对象身上正在播放的粒子特效，支持单个或批量停止  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Actor:StopBodyEffectById(Player:GetHostUin(), 1005)
```


## PlayBodyParticleById [​](#playbodyparticlebyid)

`Actor:PlayBodyParticleById(objid, particleId, ptme, offset, rot, scale)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 生物对象ID
  - particleId: [**`number / string / table`**](../enums.md#lua_type) 粒子特效ID或ID数组
  - ptme: [**`number`**](../enums.md#lua_type) 时长(单位：秒)
  - offset: [**`table`**](../enums.md#lua_type) 偏移(默认{x=0,y=0,z=0})
  - rot: [**`table`**](../enums.md#lua_type) 旋转(默认{x=0,y=0,z=0})
  - scale: [**`table`**](../enums.md#lua_type) 缩放(默认{x=1,y=1,z=1})

- 参数结构说明：

  **`offset`**

  `offset` / `rot` / `scale` 均为三分量表（同 `Actor:SetBodyParticleTransform`）：

  | 键 | 类型 | 说明 |
  | --- | --- | --- |
  | `x` / `y` / `z` | number | offset 相对偏移 / rot 旋转角 / scale 缩放 |

  ```lua
  Actor:PlayBodyParticleById(Player:GetHostUin(), 1001, 1,
      { x = 0, y = 1, z = 0 }, { x = 0, y = 0, z = 0 }, { x = 1, y = 1, z = 1 })
  ```

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否播放成功

- 该方法的其他说明：
  在指定对象身上播放粒子特效，支持设置偏移、旋转和缩放，可批量播放多个特效  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

Actor:PlayBodyParticleById(
    playerid,
    1001,                                  -- particleId 特效ID
    1,                                     -- 持续秒数
    { x = 0, y = 1, z = 0 },               -- offset 相对偏移
    { x = 0, y = 0, z = 0 },               -- rot 旋转
    { x = 1, y = 1, z = 1 }                -- scale 缩放
)
```


## PlayHandAnim [​](#playhandanim)

`Actor:PlayHandAnim(objid, animid, speed, loop)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID
  - animid: [**`number / string`**](../enums.md#lua_type) 动作ID
  - speed: [**`number`**](../enums.md#lua_type) 播放速度
  - loop: [**`number / boolean`**](../enums.md#lua_type) 播放模式(AnimMode)或是否循环 AnimMode；取值见[枚举参考 · `AnimMode`](../enums.md#cmpenv-animmode)（共 4 项，如 `AnimMode.Loop`）

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否播放成功

- 该方法的其他说明：
  在指定对象的手部播放动作，支持设置播放速度和循环模式  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Actor:PlayHandAnim(objId, 100100, 1, AnimMode.Once)
```


## ShowNickName [​](#shownickname)

`Actor:ShowNickName(objid, bshow)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：广播

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 角色对象ID
  - bshow: [**`boolean`**](../enums.md#lua_type) 是否显示昵称

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否设置成功

- 该方法的其他说明：
  设置指定角色对象的昵称显示状态  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 显示昵称

local result = Actor:ShowNickName(Player:GetHostUin(), true)

-- 隐藏昵称

local result2 = Actor:ShowNickName(Player:GetHostUin(), false)
```


## PlaySkill [​](#playskill)

`Actor:PlaySkill(objid, slot)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - slot: [**`number`**](../enums.md#lua_type) 技能槽位（从 1 开始，内部按 slot-1 处理）

- 返回值及类型：
  - result: [**`boolean/number`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  触发指定对象某个技能槽的技能（模拟按键）。`slot` 从 1 起，内部按 `slot-1` 调用 `GameplayAbilityUtils:AbilityInputPressed`。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 触发指定对象某个技能槽的技能（模拟按键）
    local result = Actor:PlaySkill(Player:GetHostUin(), 1)
    print(result)
```


## PlaySoundByName [​](#playsoundbyname)

`Actor:PlaySoundByName(objid, name, volume, pitch, flag)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - name: [**`string`**](../enums.md#lua_type) 音效名称
  - volume: [**`number`**](../enums.md#lua_type) 音量（默认 1）
  - pitch: [**`number`**](../enums.md#lua_type) 音调（默认 1）
  - flag: [**`number`**](../enums.md#lua_type) 播放标志（默认 3）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  按名称播放对象身上的音效。`name` 需为字符串；`volume`、`pitch`、`flag` 须为数值（默认 1、1、3）；内部调用 `SoundComponent:playSound`。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 按名称播放对象身上的音效
    local result = Actor:PlaySoundByName(Player:GetHostUin(), name, 1, 1, 3)
    print(result)
```


## PlaySoundEffectById [​](#playsoundeffectbyid)

`Actor:PlaySoundEffectById(objid, soundId, volume, pitch, isLoop)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 角色对象ID
  - soundId: [**`number`**](../enums.md#lua_type) 声音ID
  - volume: [**`number`**](../enums.md#lua_type) 音量(0-100，实际会转换为0-1)
  - pitch: [**`number`**](../enums.md#lua_type) 音调(默认1.0)
  - isLoop: [**`boolean`**](../enums.md#lua_type) 是否循环播放(默认false)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否播放成功

- 该方法的其他说明：
  在指定角色对象身上通过声音ID播放音效，支持设置音量、音调和循环播放  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 对象上播放3d音效10379, 音量100, 音调1, 不循环

local result = Actor:PlaySoundEffectById(Player:GetHostUin(), 10379, 100, 1, false)
```


## PauseSoundEffectById [​](#pausesoundeffectbyid)

`Actor:PauseSoundEffectById(objid, soundId, pause)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 角色对象ID
  - soundId: [**`number`**](../enums.md#lua_type) 声音ID(-1表示暂停所有音效)
  - pause: [**`boolean`**](../enums.md#lua_type) true暂停/false恢复

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否操作成功

- 该方法的其他说明：
  暂停或恢复指定角色对象身上正在播放的音效，支持暂停所有音效(soundId=-1)  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
--暂停播放3d音效10379

local result = Actor:PauseSoundEffectById(Player:GetHostUin(), 10379, true)
```


## StopSoundEffectById [​](#stopsoundeffectbyid)

`Actor:StopSoundEffectById(objid, soundId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 角色对象ID
  - soundId: [**`number`**](../enums.md#lua_type) 声音ID

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否停止成功

- 该方法的其他说明：
  停止指定角色对象身上正在播放的音效  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 停止播放3d音效10379

local result = Actor:StopSoundEffectById(Player:GetHostUin(), 10379)
```


## ChangeCustomModel [​](#changecustommodel)

`Actor:ChangeCustomModel(objid, modleName)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID
  - modleName: [**`string`**](../enums.md#lua_type) 对象外观描述

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否改变成功

- 该方法的其他说明：
  改变指定对象的外观模型，支持多种模型类型（道具、生物、方块、实体等）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 改变玩家外观为萤火虫

local result = Actor:ChangeCustomModel(Player:GetHostUin(), "mob_3419")
```


## ChangeCustomModelOld [​](#changecustommodelold)

`Actor:ChangeCustomModelOld(objid, modleName)`

- **API 信息**：🚫 未注入全局服务（`DevApiCfg.services` / `devServices` 均未登记）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - modleName: [**`string`**](../enums.md#lua_type) 名称/路径

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  修改自定义模型旧版。内部通过调用 `SSMgrShopModel:checkModelUnlockInMap`、`ChangeModelManager:changeCustomModel` 等接口完成。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 修改自定义模型旧版
    local result = Actor:ChangeCustomModelOld(Player:GetHostUin(), "模型_骑士")
    print(result)
```


## ActorHurt [​](#actorhurt)

`Actor:ActorHurt(objid, targetid, damage, attacktype, ignoreResist, ignoreTriggerEvent)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 攻击者对象ID
  - targetid: [**`number`**](../enums.md#lua_type) 目标对象ID
  - damage: [**`number`**](../enums.md#lua_type) 伤害值
  - attacktype: [**`number`**](../enums.md#lua_type) 伤害类型枚举(HurtType) HurtType；取值见[枚举参考 · `HurtType`](../enums.md#cmpenv-hurttype)（共 21 项，如 `HurtType.Antiinjury`）
  - ignoreResist: [**`boolean`**](../enums.md#lua_type) 忽略伤害抵抗
  - ignoreTriggerEvent: [**`boolean`**](../enums.md#lua_type) 忽略触发伤害事件

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否造成伤害成功

- 该方法的其他说明：
  使指定对象对目标对象造成伤害，支持设置伤害类型、是否忽略伤害抵抗和触发事件  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- 玩家对生物造成近战伤害10点

local result = Actor:ActorHurt(Player:GetHostUin(), objId, 10, HurtType.Melee)
```


## ActorHurtArea [​](#actorhurtarea)

`Actor:ActorHurtArea(objid, areaid, damage, attacktype, ignoreList, ignoreResist, ignoreTriggerEvent)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - areaid: [**`number`**](../enums.md#lua_type) 区域ID
  - damage: [**`number`**](../enums.md#lua_type) 数值
  - attacktype: [**`number`**](../enums.md#lua_type) 类型/枚举；取值见[枚举参考 · `HurtType`](../enums.md#cmpenv-hurttype)（共 21 项，如 `HurtType.Antiinjury`）
  - ignoreList: [**`table`**](../enums.md#lua_type) 表/数据结构
  - ignoreResist: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)
  - ignoreTriggerEvent: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)

- 参数结构说明：

  **`ignoreList`**

  `ignoreList` 为不参与伤害判别定的对象 ID 数组（通常是玩家 Uin）：

  | 下标 | 类型 | 说明 |
  | --- | --- | --- |
  | `[1..n]` | number | 对象 ID / 玩家 Uin |

  ```lua
  Actor:ActorHurtArea(Player:GetHostUin(), 1, 100, 1, { Player:GetHostUin() }, false, false)
  ```

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) 无返回值（当前源码函数体为空，调用无任何效果）

- 该方法的其他说明：
  对指定区域内的对象造成伤害（预留接口）。注意：当前源码版本该函数体为空，调用不产生任何效果并直接返回 nil，仅作占位。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 对指定区域内的对象造成伤害（预留接口）
    Actor:ActorHurtArea(Player:GetHostUin(), 1, 10, HurtType.Antiinjury, { Player:GetHostUin() }, false, false)
```

**说明**

⚠️ 当前源码版本 `Actor:ActorHurtArea` 的函数体为空（只有 `function Actor:ActorHurtArea(...) end`），调用不会对区域造成任何伤害，直接返回 `nil`。该接口为预留占位；实际伤害请改用 `Actor:PlayerHurt`（等价 `ActorHurt`）。

```lua
-- 当前不会产生任何效果，仅作占位
Actor:ActorHurtArea(target, areaid, 100, 0, {}, true, false)
```


## ChangActorMoveType [​](#changactormovetype)

`Actor:ChangActorMoveType(objid, moveMode)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID
  - moveMode: [**`number`**](../enums.md#lua_type) 移动模式枚举(MoveType) MoveType；取值见[枚举参考 · `MoveType`](../enums.md#cmpenv-movetype)（共 4 项，如 `MoveType.Walking`）

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否改变成功(角色没有对应能力时返回失败)

- 该方法的其他说明：
  改变指定对象的移动方式，支持行走、游泳、飞行等模式，如果角色没有对应能力则返回失败  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Actor:ChangActorMoveType(Player:GetHostUin(), MoveType.Flying)
```


## CompareMainModel [​](#comparemainmodel)

`Actor:CompareMainModel(facade1, facade2)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - facade1: [**`string`**](../enums.md#lua_type) 外观类型1
  - facade2: [**`string`**](../enums.md#lua_type) 外观类型2

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否相等(参数错误返回false)

- 该方法的其他说明：
  比较两个主模型外观是否相等，通过外观描述信息进行对比  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local bool = Actor:CompareMainModel(facade1, facade2)
```


## DisMountActor [​](#dismountactor)

`Actor:DisMountActor(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否取消成功

- 该方法的其他说明：
  使指定角色对象取消当前骑乘状态  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Actor:DisMountActor(Player:GetHostUin())
```


## EmitByShooter [​](#emitbyshooter)

`Actor:EmitByShooter(objid, emitid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - emitid: [**`number`**](../enums.md#lua_type) 发射物（发射器）ID

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回发射者（类型：boolean）

- 该方法的其他说明：
  让指定对象发射指定发射物（发射器）。`emitid` 先经 `ResolveEmitterId` 解析为发射物ID，再调用 `EmitterSysMgr:EmitByShooter(objid, emitid)`。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 让指定对象发射指定发射物（发射器）
    local result = Actor:EmitByShooter(Player:GetHostUin(), 0)
    print(result)
```


## EmitByShooterTarget [​](#emitbyshootertarget)

`Actor:EmitByShooterTarget(objidA, emitid, objidB)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objidA: [**`number`**](../enums.md#lua_type) 
  - emitid: [**`number`**](../enums.md#lua_type) 发射物（发射器）ID
  - objidB: [**`number`**](../enums.md#lua_type) 目标对象ID

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回发射者目标（类型：boolean）

- 该方法的其他说明：
  让指定对象朝目标对象发射指定发射物。当目标 `objidB` 无效或与自身相同，会退回为普通 `EmitByShooter`；否则调用 `EmitterSysMgr:EmitByShooterTarget`。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 让指定对象朝目标对象发射指定发射物
    local result = Actor:EmitByShooterTarget(Player:GetHostUin(), 0, 0)
    print(result)
```


## EmitByShooterTargetPos [​](#emitbyshootertargetpos)

`Actor:EmitByShooterTargetPos(objid, emitid, targetPos)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - emitid: [**`number`**](../enums.md#lua_type) 发射物（发射器）ID
  - targetPos: [**`table`**](../enums.md#lua_type) 目标坐标 `{x=,y=,z=}`

- 返回值及类型：
  - result: [**`boolean/table`**](../enums.md#lua_type) 返回发射者目标坐标（类型：boolean/table）

- 该方法的其他说明：
  让指定对象朝指定坐标发射指定发射物。目标坐标 `targetPos` 会先经 `ToEmitterWCoord` 转为世界坐标，再调用 `EmitterSysMgr:EmitByShooterTargetPos`。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 让指定对象朝指定坐标发射指定发射物
    local result = Actor:EmitByShooterTargetPos(Player:GetHostUin(), 0, {x=0,y=0,z=0})
    print(result)
```

```lua
local uin = Player:GetHostUin()
Actor:EmitByShooterTargetPos(uin, 1001, { x = 10, y = 20, z = 30 })
```


## EscapePickup [​](#escapepickup)

`Actor:EscapePickup(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 被抓举的对象ID

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否逃脱成功

- 该方法的其他说明：
  使指定被抓举的对象尝试逃脱抓举状态  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
self:ThreadWait(0.1)

local result = Actor:EscapePickup(objId)
```


## IncreasesAttr [​](#increasesattr)

`Actor:IncreasesAttr(objid, atttype, val)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 角色对象ID
  - atttype: [**`number`**](../enums.md#lua_type) 属性类型枚举(RoleAttr) RoleAttr；取值见[枚举参考 · `RoleAttr`](../enums.md#cmpenv-roleattr)（共 31 项，如 `RoleAttr.CurHp`）
  - val: [**`number`**](../enums.md#lua_type) 增加值

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否增加成功

- 该方法的其他说明：
  增加指定角色对象的属性值，在原有属性值基础上增加指定数值  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local bool = Actor:IncreasesAttr(objid, atttype, val)
```


## Jump [​](#jump)

`Actor:Jump(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否跳跃成功

- 该方法的其他说明：
  使指定玩家或生物对象执行一次跳跃动作  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Actor:Jump(objId)
```


## KillSelf [​](#killself)

`Actor:KillSelf(objid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 生物对象ID

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否击败成功

- 该方法的其他说明：
  击败指定生物对象，使其死亡  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Actor:KillSelf(objId)
```


## MountActor [​](#mountactor)

`Actor:MountActor(objid, rideobjid, isContrl, isCloseAI)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID
  - rideobjid: [**`number`**](../enums.md#lua_type) 被骑乘对象ID
  - isContrl: [**`boolean`**](../enums.md#lua_type) 是否控制
  - isCloseAI: [**`boolean`**](../enums.md#lua_type) 是否关闭AI

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否骑乘成功

- 该方法的其他说明：
  使指定角色对象骑乘到目标对象上，支持设置是否控制和是否关闭AI  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Actor:MountActor(Player:GetHostUin(), objId, true, true)
```


## OrganizeFacadeList [​](#organizefacadelist)

`Actor:OrganizeFacadeList()`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) 无返回值（收集结果存入内部 facadeList）

- 该方法的其他说明：
  收集并整理当前可用的全部外观列表，结果写入内部 `facadeList`。依次扫描生物（MonsterCsv）、角色模型、皮肤（RoleSkinCsv）、捏人装扮、资源库模型（RES/MAP/UGC）与道具/方块（ItemDefCsv），并加上 `mob_`/`role_`/`skin_`/`avator_`/`block_`/`item_` 前缀。无返回值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 收集并整理当前可用的全部外观列表，结果写入内部 facadeList
    Actor:OrganizeFacadeList()
```


## PickupActor [​](#pickupactor)

`Actor:PickupActor(objidA, objidB, actionA, actionB, offest, rotate, playemode, playspeed, anchorId)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objidA: [**`any`**](../enums.md#lua_type) 
  - objidB: [**`any`**](../enums.md#lua_type) 
  - actionA: [**`number`**](../enums.md#lua_type) 
  - actionB: [**`number`**](../enums.md#lua_type) 
  - offest: [**`number`**](../enums.md#lua_type) 数值
  - rotate: [**`table`**](../enums.md#lua_type) 
  - playemode: [**`number`**](../enums.md#lua_type) 取值见[枚举参考 · `AnimMode`](../enums.md#cmpenv-animmode)（共 4 项，如 `AnimMode.Loop`）
  - playspeed: [**`number`**](../enums.md#lua_type) 数值参数
  - anchorId: [**`any`**](../enums.md#lua_type) 取值见[枚举参考 · `HumanBodyAnchorId`](../enums.md#cmpenv-humanbodyanchorid)（共 7 项，如 `HumanBodyAnchorId.LeftHand`）

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否举起成功

- 该方法的其他说明：
  使角色A尝试举起角色B  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
-- local result = Actor:PickupActor(uin, objId)

-- Actor:EscapePickup(objId) --取消抓举

--偏移量方块距离

local offset = {

    x = 0,

    y = 1,

    z = 0,

}

--偏移量

local rotate = {

    x = 0,

    y = 0,

    z = 0,

}

local result = Actor:PickupActor(uin,objId,100502,100113,offset,rotate)
```


## PickupItem [​](#pickupitem)

`Actor:PickupItem(objid, itemobjid, bforcepickup)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 角色对象ID
  - itemobjid: [**`number`**](../enums.md#lua_type) 掉落物或投掷物对象ID
  - bforcepickup: [**`boolean`**](../enums.md#lua_type) 是否强制拾取(默认false)

- 返回值及类型：
  - num: [**`number`**](../enums.md#lua_type) 拾取数量(失败返回0)

- 该方法的其他说明：
  使指定角色对象拾取地上的掉落物或投掷物，支持强制拾取  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Actor:PickupItem(Player:GetHostUin(), objId)

if result then

    print("拾取掉落物成功 数量 = " ,result)

end
```


## PlayerHurt [​](#playerhurt)

`Actor:PlayerHurt(objid, targetid, damage, attacktype, ignoreResist, ignoreTriggerEvent)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - targetid: [**`number`**](../enums.md#lua_type) 受击目标对象ID
  - damage: [**`number`**](../enums.md#lua_type) 伤害值（须大于 0 才生效）
  - attacktype: [**`number`**](../enums.md#lua_type) 攻击类型（默认 ATTACK_FIXED）；取值见[枚举参考 · `HurtType`](../enums.md#cmpenv-hurttype)（共 21 项，如 `HurtType.Antiinjury`）
  - ignoreResist: [**`boolean`**](../enums.md#lua_type) 是否忽略抗性
  - ignoreTriggerEvent: [**`boolean`**](../enums.md#lua_type) 是否忽略触发事件

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否造成伤害成功

- 该方法的其他说明：
  让指定对象对目标对象造成伤害。为 `ActorHurt` 的别名，内部对目标触发受击结算（`attackedFromType`/`attackedFromType_Base`）；`damage` 须大于 0 才生效。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 让指定对象对目标对象造成伤害
    local result = Actor:PlayerHurt(Player:GetHostUin(), 0, 10, 0, true, true)
    print(result)
```


## RandomFacadeID [​](#randomfacadeid)

`Actor:RandomFacadeID()`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - （无参数）

- 返回值及类型：
  - id: [**`string`**](../enums.md#lua_type) 随机外观ID(失败返回nil)

- 该方法的其他说明：
  从外观列表中随机获取一个外观ID字符串，包括生物、角色、装扮等类型  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local facadeID = Actor:RandomFacadeID()
```


## RecoverinitialModel [​](#recoverinitialmodel)

`Actor:RecoverinitialModel(objid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：主机与客户端（源码首个 `ishost` 由框架自动传 `true`，开发者无需传）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象ID

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否恢复成功

- 该方法的其他说明：
  恢复指定对象到初始外观模型，清除自定义外观设置  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Actor:RecoverinitialModel(Player:GetHostUin())
```


## RotateFaceToActor [​](#rotatefacetoactor)

`Actor:RotateFaceToActor(objid, targetid)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 生物对象ID
  - targetid: [**`number`**](../enums.md#lua_type) 目标生物对象ID

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否旋转成功

- 该方法的其他说明：
  使指定生物对象旋转朝向目标生物对象  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Actor:RotateFaceToActor(objId, Player:GetHostUin())
```


## SkillIsCharging [​](#skillischarging)

`Actor:SkillIsCharging(objid, slot)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - slot: [**`number`**](../enums.md#lua_type) 技能槽位（从 1 开始）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否正在蓄力

- 该方法的其他说明：
  判断指定对象某个技能槽是否正在蓄力。`slot` 从 1 起，内部按 `slot-1` 调用 `GameplayAbilityUtils:IsCharging`。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 判断指定对象某个技能槽是否正在蓄力
    local result = Actor:SkillIsCharging(Player:GetHostUin(), 1)
    print(result)
```


## TriggerAttrChangeEvent [​](#triggerattrchangeevent)

`Actor:TriggerAttrChangeEvent(objid, atttype, val)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - atttype: [**`number`**](../enums.md#lua_type) 类型/枚举；取值见[枚举参考 · `RoleAttr`](../enums.md#cmpenv-roleattr)（共 31 项，如 `RoleAttr.CurHp`）
  - val: [**`any`**](../enums.md#lua_type) 值

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) 无返回值

- 该方法的其他说明：
  手动派发属性变化事件。按对象类型分别触发 `Player.ChangeAttr`（玩家）或 `Actor.ChangeAttr`（其它角色），事件参数携带 `eventobjid` 与属性类型/值。常用于脚本直接改属性后补发事件。无返回值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 手动派发属性变化事件
    Actor:TriggerAttrChangeEvent(Player:GetHostUin(), RoleAttr.CurHp, 1)
```


## TriggerSkillCall [​](#triggerskillcall)

`Actor:TriggerSkillCall(objid, skillName, growPatchName)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - skillName: [**`string`**](../enums.md#lua_type) 技能名
  - growPatchName: [**`string`**](../enums.md#lua_type) 成长补丁名（可传空字符串）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 是否触发成功

- 该方法的其他说明：
  按技能名触发指定对象释放技能。取对象的 `SkillComponent`（不存在时创建）；若传入 `growPatchName`（成长补丁名）则先应用技能/时间轴补丁，触发后移除；内部调用 `TriggerPlaySkillByActor(skillName, 0)`。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 按技能名触发指定对象释放技能
    local result = Actor:TriggerSkillCall(Player:GetHostUin(), skillName, "")
    print(result)
```

**参数说明**

| 形参 | 类型 | 含义 |
| --- | --- | --- |
| `objid` | number | 目标对象ID（须 > 0） |
| `skillName` | string | 技能名（非空） |
| `growPatchName` | string | 成长/补丁名，可传 `""` 表示不应用补丁 |

技能组件不存在时会自动创建；应用补丁后随即移除，属一次性生效。

```lua
local uin = Player:GetHostUin()
Actor:TriggerSkillCall(uin, "Fire", "")
```


## TryMoveToActor [​](#trymovetoactor)

`Actor:TryMoveToActor(objid, targetObjid, speed)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 执行动作的对象ID
  - targetObjid: [**`number`**](../enums.md#lua_type) 目标对象ID
  - speed: [**`number`**](../enums.md#lua_type) 移动速度

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否移动成功

- 该方法的其他说明：
  使指定对象向目标对象移动，可设置移动速度（注意：刚创建的对象需要加个等待时间）  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local objs = World:SpawnCreature(x + 5, y + 1, z, 3400, 1, true, WorldId)

local objId = objs[1]

self:ThreadWait(0.2)

-- 创建嘟嘟鸟往房主走

local result = Actor:TryMoveToActor(objId, Player:GetHostUin(), 5)
```


## TryMoveToNoSearch [​](#trymovetonosearch)

`Actor:TryMoveToNoSearch(objid, x, y, z)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - x: [**`number`**](../enums.md#lua_type) 坐标分量
  - y: [**`number`**](../enums.md#lua_type) 坐标分量
  - z: [**`number`**](../enums.md#lua_type) 坐标分量

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回不寻路（类型：boolean）

- 该方法的其他说明：
  让指定对象移动到指定坐标且不进行路径搜索（直达）。内部调用 `actor:tryMoveToNoSearch(x, y, z, 1)`。返回布尔值。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 让指定对象移动到指定坐标且不进行路径搜索（直达）
    local result = Actor:TryMoveToNoSearch(Player:GetHostUin(), 0, 0, 0)
    print(result)
```


## TryMoveToPos [​](#trymovetopos)

`Actor:TryMoveToPos(objid, x, y, z, cancontrol, bshowtip)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 角色对象ID
  - x: [**`number`**](../enums.md#lua_type) 目标X坐标
  - y: [**`number`**](../enums.md#lua_type) 目标Y坐标
  - z: [**`number`**](../enums.md#lua_type) 目标Z坐标
  - cancontrol: [**`boolean`**](../enums.md#lua_type) 是否能控制(默认true)
  - bshowtip: [**`boolean`**](../enums.md#lua_type) 是否显示提示(默认false)

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否移动成功

- 该方法的其他说明：
  尝试移动指定角色对象到目标位置，使用寻路算法，支持设置是否可控制和是否显示提示  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Actor:TryMoveToPos(objId, x + 10, y + 1, z, false, false)
```


## TryPickupActorForward [​](#trypickupactorforward)

`Actor:TryPickupActorForward(objid, distance)`

- **API 信息**：可调用（登记于 `DevApiCfg.devServices`）

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 角色对象ID
  - distance: [**`number`**](../enums.md#lua_type) 抓取距离

- 返回值及类型：
  - bool: [**`boolean`**](../enums.md#lua_type) 是否抓取成功

- 该方法的其他说明：
  尝试抓取指定角色前方指定距离内的对象，失败时会播放尝试举起动作  （来源：官方 Wiki）

- 具体使用案例如下：

```lua
local result = Actor:TryPickupActorForward(Player:GetHostUin(), 30)
```


## WhitList_StopSkill [​](#whitlist_stopskill)

`Actor:WhitList_StopSkill(objid, skillid)`

- **API 信息**：可调用（`devServices`）｜ 调用类型：普通
- **调用限制**（1 条）：
- 🔐 **白名单**（`[DevApiRType.WhiteList]`）：`"LuaApi3_InternalApi"` —— 需命中该白名单才可调用。`ComponentsMgr` 收集开发者接口时，会把 `devServices` 里带白名单的方法直接剔除（`framework/mgr/componentsmgr.lua`），所以这类方法在组件脚本里通常根本看不到。

- 参数及类型：
  - objid: [**`number`**](../enums.md#lua_type) 对象id(迷你号/实体id)
  - skillid: [**`number`**](../enums.md#lua_type) 技能ID

- 返回值及类型：
  - result: [**`nil`**](../enums.md#lua_type) 返回WhitList_Stop技能（类型：nil）

- 该方法的其他说明：
  停止指定对象正在播放的指定技能（白名单校验：技能在白名单内才停止），返回是否成功。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 停止指定对象正在播放的指定技能（白名单校验：技能在白名单内才停止），返回是否成功
    local result = Actor:WhitList_StopSkill(Player:GetHostUin(), 1)
    print(result)
```
