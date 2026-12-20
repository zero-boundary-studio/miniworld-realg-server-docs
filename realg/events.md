# 事件（realG 服务端）

> UGC 环境的官方事件原文见 [`ugc/events-trigger.md`](../ugc/events-trigger.md)、[`ugc/events-component.md`](../ugc/events-component.md)；组件生命周期见 [`ugc/component-lifecycle.md`](../ugc/component-lifecycle.md)。

## 1. 两套事件名，不要混用

- **UGC 组件脚本事件**：`TriggerEvent.*`（全局 260 项）和 `ObjectEvent.*`（全局 183 项）。组件脚本里用 `self:AddTriggerEvent(TriggerEvent.X, handler, filter)` / `self:AddEvent(ObjectEvent.X, handler, filter)`。
- **realG 触发器 VM 事件**：事件名是**点分字符串**（如 `"Game.Start"`、`"Player.ClickBlock"`、`"Actor.Die"`）。`GameVM.ScriptSupportEvent:registerEvent(eventname, func)` 使用这一套名字。
- `TriggerEvent` 枚举的**值**有些已经是点分名（如 `Player.ClickBlock`），有些是组件名（如 `GameStart`）。组件名 `GameStart` 对应的 VM 事件是 `Game.Start`，不能直接拿 `TriggerEvent.GameStart` 去 `registerEvent`。

## 2. 注册/取消事件（realG 触发器 VM）

使用 `GameVM.ScriptSupportEvent`：

| 方法 | 参数 | 返回值 | 说明 |
| --- | --- | --- | --- |
| `registerEvent(eventname, func)` | 事件名（点分字符串）、回调 | `number` 事件函数 ID | 注册事件；回调参数为事件参数 table |
| `unregEvent(eventname, funcid)` | 事件名、注册返回的 ID | `nil` | 取消监听 |
| `registerEvent_Block(eventname, func, conditions)` | 事件名、回调、方块 ID/递归数组 | 无 | 仅当 `blockid` 命中 conditions 时回调 |
| `triggerEvent(eventname, param_def)` | 事件名、参数定义 table | 无 | 手动派发事件（供测试/内部用） |
| `addCustomEventFunc(eventname, func)` | 自定义事件名、回调 | 无 | 注册自定义事件回调 |
| `removeCustomEventFunc(eventname, func)` | 事件名、回调 | 无 | 移除自定义事件回调 |
| `triggerCustomEvent(eventname, params)` | 事件名、参数 table | 无 | 派发自定义事件 |
| `unregAllEvent()` | 无 | 无 | 清空全部监听 |

```lua
-- 玩家点击方块：把草块(100)替换成钛合金(452)
local ev = GameVM.ScriptSupportEvent

local funcid = ev:registerEvent("Player.ClickBlock", function(param)
    if param.blockid == 100 then
        ServiceEnv.Block:ReplaceBlock(452, param.x, param.y, param.z)
    end
end)

-- 取消监听（funcid 为 registerEvent 的返回值）
if funcid then
    ev:unregEvent("Player.ClickBlock", funcid)
end
```

> 事件回调的参数是 table。部分参数在 table 里可能为 nil，可用全局 `CurEventParam` 取值；字段见第 5 节。

### 2.1 自定义事件

```lua
local ev = GameVM.ScriptSupportEvent

ev:addCustomEventFunc("MyEvent", function(msg)
    print(msg and msg.info or "no info")
end)

-- 直接派发
ev:triggerCustomEvent("MyEvent", { info = "hello", value = 1 })

-- 或通过 GameObjectMgr 发送（内部同样走自定义事件表）
UGCGetInst("GameObjectMgr"):PushCustomEvent("MyEvent", "hello", 1)
```

### 2.2 事件过滤

- UGC 组件脚本的 `AddTriggerEvent(TriggerEvent.X, func, filter)` / `AddEvent(ObjectEvent.X, func, filter)` 支持第三个过滤参数（如区域 ID、方块 ID、按键枚举）。
- realG 的 `registerEvent(eventname, func)` 没有过滤参数；需要过滤时在回调里判断，或使用 `addEvent`/事件定义里的过滤字段（`ScriptSupportEvent` 内部按事件名拼接 `?key=val`）。

## 3. 组件/对象事件

- `ObjectEvent`（183 项）是 UGC 组件脚本 `self:AddEvent` 使用的事件枚举；官方列表与参数见 [`ugc/events-component.md`](../ugc/events-component.md)。
- realG 中直接操作对象时，可用 `UGCGetInst("GameObjectMgr"):RegTriggerEvent(eventType, obj, isActorEvent, exparam)` 注册，或用 `GameVM.ScriptSupportEvent` 监听触发事件；对象自身的组件事件仍可通过 UGC 组件脚本的 `self:AddEvent` 处理。
- 组件生命周期回调（`OnStart`、`OnUpdate`、`OnTick`、`OnLoad`、`OnSave`、`OnDestroy` 等 12 个）见 [`ugc/component-lifecycle.md`](../ugc/component-lifecycle.md)。

## 4. realG 触发器 VM 事件名对照表

下表来自 `ScriptSupportTriggerFactor.lua` 的 `TriggerFactorToEvent`、`GameVmSupportEvent.lua` 的系统事件和 `TriggerEvent` 枚举，共 258 个点分事件名。`UGC TriggerEvent 常量` 列给出对应的组件枚举键（如果有）。

| VM 事件名 | UGC TriggerEvent 常量 | 中文 |
| --- | --- | --- |
| `Actor.AddBuff` | `TriggerEvent.ActorAddBuff` | 角色添加 Buff |
| `Actor.AreaIn` | `TriggerEvent.ActorAreaIn` | 角色进入区域 |
| `Actor.AreaOut` | `TriggerEvent.ActorAreaOut` | 角色离开区域 |
| `Actor.Attack` | `TriggerEvent.MobAttack` | 生物攻击 |
| `Actor.AttackHit` | `TriggerEvent.ActorAttackHit` | 角色攻击命中 |
| `Actor.Beat` | `TriggerEvent.ActorBeat` | 角色受击 |
| `Actor.BeHurt` | `TriggerEvent.ActorBeHurt` | 角色被伤害 |
| `Actor.ChangeAttr` | `TriggerEvent.ActorChangeAttr` | 角色属性改变 |
| `Actor.ChangeMotion` | `TriggerEvent.ActorChangeMotion` | 角色动作改变 |
| `Actor.ClickActor` | `TriggerEvent.ActorClickActor` | 角色点击角色 |
| `Actor.Collide` | — | — |
| `Actor.Collide.Begin` | `TriggerEvent.ActorCollide` | 角色碰撞 |
| `Actor.Create` | `TriggerEvent.ActorCreate` | 角色创建 |
| `Actor.Damage` | `TriggerEvent.ActorDamage` | 角色受到伤害 |
| `Actor.Die` | `TriggerEvent.ActorDie` | 角色死亡 |
| `Actor.DismountActor` | `TriggerEvent.MobDismountActor` | 生物下坐骑 |
| `Actor.MountActor` | `TriggerEvent.MobMountActor` | 生物骑乘角色 |
| `Actor.PickupActor` | `TriggerEvent.ActorPickupActor` | 角色拾取角色 |
| `Actor.Projectile.Hit` | `TriggerEvent.ActorProjectileHit` | 角色投掷物命中 |
| `Actor.RemoveBuff` | `TriggerEvent.ActorRemoveBuff` | 角色移除 Buff |
| `AreaObj.AreaIn` | `TriggerEvent.AreaObjAreaIn` | 区域对象进入区域 |
| `AreaObj.AreaOut` | `TriggerEvent.AreaObjAreaOut` | 区域对象离开区域 |
| `AreaObj.CollideAreaObj` | `TriggerEvent.AreaObjCollideToAreaObj` | 区域对象碰撞区域对象 |
| `AreaObj.CollideDropItem` | `TriggerEvent.AreaObjCollideToDropItem` | 区域对象碰撞掉落物 |
| `AreaObj.CollideEntity` | `TriggerEvent.AreaObjCollideToEntity` | 区域对象碰撞实体 |
| `AreaObj.CollideMissile` | `TriggerEvent.AreaObjCollideToMissile` | 区域对象碰撞抛射物 |
| `AreaObj.CollideMob` | `TriggerEvent.AreaObjCollideToMob` | 区域对象碰撞生物 |
| `AreaObj.CollidePlayer` | `TriggerEvent.AreaObjCollideToPlayer` | 区域对象碰撞玩家 |
| `AreaObj.Create` | `TriggerEvent.AreaObjCreate` | 区域对象创建 |
| `Ator.PlayAnim` | `TriggerEvent.AtorPlayAnim` | 角色播放动画 |
| `Backpack.ItemChange` | `TriggerEvent.BackpackItemChange` | 背包道具变化 |
| `Backpack.ItemPutIn` | `TriggerEvent.BackpackItemPutIn` | 背包放入道具 |
| `Backpack.ItemTakeOut` | `TriggerEvent.BackpackItemTakeOut` | 背包取出道具 |
| `Backpack.ReceiveInitialItems` | — | — |
| `Biome.ActorSpawn` | `TriggerEvent.BiomeActorSpawn` | 群系角色生成 |
| `Block.Add` | `TriggerEvent.BlockAdd` | 方块添加 |
| `Block.BeTouched` | `TriggerEvent.BlockBeTouched` | 方块被触摸 |
| `Block.BlockChangeDir` | `TriggerEvent.BlockChangeDir` | 方块改变朝向 |
| `Block.ChangeColor` | `TriggerEvent.BlockChangeColor` | 方块颜色变化 |
| `Block.Chunk.ExtraBuild` | `TriggerEvent.BlockChunkExtraBuild` | 区块额外建造 |
| `Block.DestroyBy` | `TriggerEvent.BlockDestroyBy` | 方块被破坏 |
| `Block.Dig.Begin` | `TriggerEvent.BlockDigBegin` | 方块开始挖掘 |
| `Block.Dig.Cancel` | `TriggerEvent.BlockDigCancel` | 方块取消挖掘 |
| `Block.Dig.End` | `TriggerEvent.BlockDigEnd` | 方块挖掘结束 |
| `Block.DropModReward` | `TriggerEvent.BlockDropModReward` | 方块掉落插件奖励 |
| `Block.Fertilize` | — | — |
| `Block.PlaceBy` | `TriggerEvent.BlockPlaceBy` | 方块被放置 |
| `Block.Remove` | `TriggerEvent.BlockRemove` | 方块移除 |
| `Block.Trigger` | `TriggerEvent.BlockTrigger` | 方块被触发 |
| `BluePrint.BuildBegin` | `TriggerEvent.BluePrintBuildBegin` | 蓝图开始建造 |
| `Build.ActorSpawn` | `TriggerEvent.BuildActorSpawn` | 建造角色生成 |
| `Build.BaseActorSpawn` | `TriggerEvent.BuildBaseActorSpawn` | 建造基地角色生成 |
| `Build.BaseZombieSpawn` | `TriggerEvent.BuildBaseZombieSpawn` | 建造基地僵尸生成 |
| `Build.Place` | `TriggerEvent.BuildPlace` | 建造放置 |
| `Build.Report` | `TriggerEvent.BuildReport` | 建造上报 |
| `Build.ZombieSpawn` | `TriggerEvent.BuildZombieSpawn` | 建造僵尸生成 |
| `City.Report` | `TriggerEvent.CityReport` | 城池上报 |
| `CloudTeleport.MacthRsp` | `TriggerEvent.TeleportMatchRsp` | 云传送匹配响应 |
| `Computer.SendOrderEvent` | `TriggerEvent.ComputerSendOrderEvent` | 计算机发送指令事件 |
| `Craft.end` | `TriggerEvent.CraftEnd` | 合成结束 |
| `Developer.BuyItem` | `TriggerEvent.DeveloperBuyItem` | 开发者商店购买道具 |
| `DropItem.AreaIn` | `TriggerEvent.DropItemAreaIn` | 掉落物进入区域 |
| `DropItem.AreaOut` | `TriggerEvent.DropItemAreaOut` | 掉落物离开区域 |
| `DropItem.CollideAreaObj` | `TriggerEvent.DropItemCollideToAreaObj` | 掉落物碰撞区域对象 |
| `DropItem.CollideDropItem` | `TriggerEvent.DropItemCollideToDropItem` | 掉落物碰撞掉落物 |
| `DropItem.CollideEntity` | `TriggerEvent.DropItemCollideToEntity` | 掉落物碰撞实体 |
| `DropItem.CollideMissile` | `TriggerEvent.DropItemCollideToMissile` | 掉落物碰撞抛射物 |
| `DropItem.CollideMob` | `TriggerEvent.DropItemCollideToMob` | 掉落物碰撞生物 |
| `DropItem.CollidePlayer` | `TriggerEvent.DropItemCollideToPlayer` | 掉落物碰撞玩家 |
| `DropItem.Pickup` | `TriggerEvent.DropItemPickup` | 掉落物被拾取 |
| `Entity.AreaIn` | `TriggerEvent.EntityAreaIn` | 实体进入区域 |
| `Entity.AreaOut` | `TriggerEvent.EntityAreaOut` | 实体离开区域 |
| `Entity.CollideAreaObj` | `TriggerEvent.EntityCollideToAreaObj` | 实体碰撞区域对象 |
| `Entity.CollideDropItem` | `TriggerEvent.EntityCollideToDropItem` | 实体碰撞掉落物 |
| `Entity.CollideEntity` | `TriggerEvent.EntityCollideToEntity` | 实体碰撞实体 |
| `Entity.CollideMissile` | `TriggerEvent.EntityCollideToMissile` | 实体碰撞抛射物 |
| `Entity.CollideMob` | `TriggerEvent.EntityCollideToMob` | 实体碰撞生物 |
| `Entity.CollidePlayer` | `TriggerEvent.EntityCollideToPlayer` | 实体碰撞玩家 |
| `Entity.Create` | `TriggerEvent.EntityCreate` | 实体创建 |
| `Furnace.begin` | `TriggerEvent.FurnaceBegin` | 熔炉开始 |
| `Furnace.end` | `TriggerEvent.FurnaceEnd` | 熔炉结束 |
| `Game.AnyPlayer.Defeat` | `TriggerEvent.GameAnyPlayerDefeat` | 任意玩家失败 |
| `Game.AnyPlayer.EnterGame` | `TriggerEvent.GameAnyPlayerEnterGame` | 任意玩家进入游戏 |
| `Game.AnyPlayer.LeaveGame` | `TriggerEvent.GameAnyPlayerLeaveGame` | 任意玩家离开游戏 |
| `Game.AnyPlayer.Victory` | `TriggerEvent.GameAnyPlayerVictory` | 任意玩家胜利 |
| `Game.CaptureAndUploadScreenshot` | `TriggerEvent.CaptureAndUploadScreenshot` | 截图并上传 |
| `Game.End` | — | — |
| `Game.Hour` | `TriggerEvent.GameHour` | 游戏整点 |
| `Game.Load` | — | — |
| `Game.PayMapShopOrder` | `TriggerEvent.PayMapShopOrder` | 地图商店订单支付 |
| `Game.Run` | — | — |
| `Game.RunTime` | — | — |
| `Game.Start` | `TriggerEvent.GameStart` | 游戏开始 |
| `Game.TimeOver` | — | — |
| `GroupWeather.Changed` | `TriggerEvent.GroupWeatherChanged` | 天气组变化 |
| `Item.AddDuration` | `TriggerEvent.ItemAddDuration` | 道具增加耐久 |
| `Item.Create` | `TriggerEvent.ItemCreate` | 道具创建 |
| `Item.Damage` | `TriggerEvent.ItemDamage` | 道具耐久减少 |
| `Item.Destroy` | `TriggerEvent.ItemDestroy` | 道具销毁 |
| `Item.Disappear` | `TriggerEvent.ItemDisappear` | 道具消失 |
| `Item.DiscardItem` | `TriggerEvent.ItemDiscardItem` | 道具被丢弃 |
| `Item.expend` | `TriggerEvent.ItemExpend` | 道具消耗 |
| `Item.Pickup` | `TriggerEvent.ItemPickup` | 道具被拾取 |
| `ItemTips.Open` | `TriggerEvent.ItemTipsOpen` | 道具提示打开 |
| `MainTask.Check` | `TriggerEvent.MainTaskCheck` | 主线任务检查 |
| `MainTask.Gain` | `TriggerEvent.MainTaskGain` | 主线任务达成 |
| `mapservice.notify` | — | — |
| `minitimer.change` | `TriggerEvent.MinitimerChange` | 小计时器变化 |
| `MiNiVip_1` | — | — |
| `MiNiVip_3` | — | — |
| `Missile.AreaIn` | `TriggerEvent.MissileAreaIn` | 抛射物进入区域 |
| `Missile.AreaOut` | `TriggerEvent.MissileAreaOut` | 抛射物离开区域 |
| `Missile.CollideAreaObj` | `TriggerEvent.MissileCollideToAreaObj` | 抛射物碰撞区域对象 |
| `Missile.CollideDropItem` | `TriggerEvent.MissileCollideToDropItem` | 抛射物碰撞掉落物 |
| `Missile.CollideEntity` | `TriggerEvent.MissileCollideToEntity` | 抛射物碰撞实体 |
| `Missile.CollideMissile` | `TriggerEvent.MissileCollideToMissile` | 抛射物碰撞抛射物 |
| `Missile.CollideMob` | `TriggerEvent.MissileCollideToMob` | 抛射物碰撞生物 |
| `Missile.CollidePlayer` | `TriggerEvent.MissileCollideToPlayer` | 抛射物碰撞玩家 |
| `Missile.Create` | `TriggerEvent.MissileCreate` | 抛射物创建 |
| `Mob.AttrStateChange` | `TriggerEvent.MobAttrStateChange` | 生物属性状态变化 |
| `Mob.BeInteract` | `TriggerEvent.MobBeInteract` | 生物被交互 |
| `Mob.CollideAreaObj` | `TriggerEvent.MobCollideToAreaObj` | 生物碰撞区域对象 |
| `Mob.CollideDropItem` | `TriggerEvent.MobCollideToDropItem` | 生物碰撞掉落物 |
| `Mob.CollideEntity` | `TriggerEvent.MobCollideToEntity` | 生物碰撞实体 |
| `Mob.CollideMissile` | `TriggerEvent.MobCollideToMissile` | 生物碰撞抛射物 |
| `Mob.CollideMob` | `TriggerEvent.MobCollideToMob` | 生物碰撞生物 |
| `Mob.CollidePlayer` | `TriggerEvent.MobCollideToPlayer` | 生物碰撞玩家 |
| `Mob.ModelChange` | `TriggerEvent.MobModelChange` | 生物模型改变 |
| `Mob.MotionStateChange` | `TriggerEvent.MobMotionStateChange` | 生物动作状态变化 |
| `Obj.BeTouched` | `TriggerEvent.ObjBeTouched` | 对象被触摸 |
| `Object.Attack` | `TriggerEvent.ActorAttack` | 角色攻击 |
| `ObsBluePrint.BuildBegin` | `TriggerEvent.ObsBluePrintBuildBegin` | 个人蓝图开始建造 |
| `ObsBluePrint.BuildEnd` | `TriggerEvent.ObsBluePrintBuildEnd` | 个人蓝图建造结束 |
| `ObsBluePrint.Loaded` | `TriggerEvent.ObsBluePrintLoaded` | 个人蓝图加载完成 |
| `ObsBluePrint.UnLoaded` | `TriggerEvent.ObsBluePrintUnLoaded` | 个人蓝图卸载 |
| `Particle.Entity.OnCreate` | `TriggerEvent.ParticleEntityOnCreate` | 粒子实体创建 |
| `Particle.Item.OnCreate` | `TriggerEvent.ParticleItemOnCreate` | 粒子道具创建 |
| `Particle.Mob.OnCreate` | `TriggerEvent.ParticleMobOnCreate` | 粒子生物创建 |
| `Particle.Object.OnCreate` | `TriggerEvent.ParticleObjectOnCreate` | 粒子对象创建 |
| `Particle.Player.OnCreate` | `TriggerEvent.ParticlePlayerOnCreate` | 粒子玩家创建 |
| `Particle.Pos.OnCreate` | `TriggerEvent.ParticlePosOnCreate` | 粒子坐标创建 |
| `Particle.Projectile.OnCreate` | `TriggerEvent.ParticleProjectileOnCreate` | 粒子投掷物创建 |
| `Planet.Created` | `TriggerEvent.PlanetCreated` | 星球创建 |
| `Player.AddBuff` | `TriggerEvent.PlayerAddBuff` | 玩家添加 Buff |
| `Player.AddItem` | `TriggerEvent.PlayerAddItem` | 玩家获得道具 |
| `Player.AnimFinish` | `TriggerEvent.PlayerAnimFinish` | 玩家动画播放完成 |
| `Player.AreaIn` | `TriggerEvent.PlayerAreaIn` | 玩家进入区域 |
| `Player.AreaOut` | `TriggerEvent.PlayerAreaOut` | 玩家离开区域 |
| `Player.Attack` | `TriggerEvent.PlayerAttack` | 玩家攻击 |
| `Player.AttackHit` | `TriggerEvent.PlayerAttackHit` | 玩家攻击命中 |
| `Player.AttrStateChange` | `TriggerEvent.PlayerAttrStateChange` | 玩家属性状态变化 |
| `Player.BackPackAddItem` | `TriggerEvent.PlayerBackPackAddItem` | 玩家背包添加道具 |
| `Player.BackPackChange` | `TriggerEvent.PlayerBackPackChange` | 玩家背包变化 |
| `Player.BackPackRemItem` | `TriggerEvent.PlayerBackPackRemItem` | 玩家背包移除道具 |
| `Player.BeHurt` | `TriggerEvent.PlayerBeHurt` | 玩家被伤害 |
| `Player.ChangeAttr` | `TriggerEvent.PlayerChangeAttr` | 玩家属性改变 |
| `Player.ChangeCoin` | `TriggerEvent.PlayerChangeCoin` | 玩家货币变化 |
| `Player.ChargeItem.Begin` | `TriggerEvent.PlayerChargeItemBegin` | 玩家开始蓄力道具 |
| `Player.ChargeItem.End` | `TriggerEvent.PlayerChargeItemEnd` | 玩家蓄力道具结束 |
| `Player.ClickActor` | `TriggerEvent.PlayerClickActor` | 玩家点击角色 |
| `Player.ClickBlock` | `TriggerEvent.PlayerClickBlock` | 玩家点击方块 |
| `Player.ClickDropItem` | `TriggerEvent.PlayerClickDropItem` | 玩家点击掉落物 |
| `Player.ClickEntity` | `TriggerEvent.PlayerClickEntity` | 玩家点击实体 |
| `Player.ClickMob` | `TriggerEvent.PlayerClickMob` | 玩家点击生物 |
| `Player.ClickPlayer` | `TriggerEvent.PlayerClickPlayer` | 玩家点击玩家 |
| `Player.ClickProjectile` | `TriggerEvent.PlayerClickProjectile` | 玩家点击投掷物 |
| `Player.CloseInnerView` | `TriggerEvent.PlayerCloseInnerView` | 玩家关闭内嵌界面 |
| `Player.Collide` | — | — |
| `Player.Collide.Begin` | `TriggerEvent.PlayerCollide` | 玩家碰撞 |
| `Player.CollideAreaObj` | `TriggerEvent.PlayerCollideToAreaObj` | 玩家碰撞区域对象 |
| `Player.CollideDropItem` | `TriggerEvent.PlayerCollideToDropItem` | 玩家碰撞掉落物 |
| `Player.CollideEntity` | `TriggerEvent.PlayerCollideToEntity` | 玩家碰撞实体 |
| `Player.CollideMissile` | `TriggerEvent.PlayerCollideToMissile` | 玩家碰撞抛射物 |
| `Player.CollideMob` | `TriggerEvent.PlayerCollideToMob` | 玩家碰撞生物 |
| `Player.CollidePlayer` | `TriggerEvent.PlayerCollideToPlayer` | 玩家碰撞玩家 |
| `Player.ConsumeItem` | `TriggerEvent.PlayerConsumeItem` | 玩家消耗道具 |
| `Player.DamageActor` | `TriggerEvent.PlayerDamageActor` | 玩家伤害角色 |
| `Player.DefeatActor` | `TriggerEvent.PlayerDefeatActor` | 玩家击败角色 |
| `Player.Die` | `TriggerEvent.PlayerDie` | 玩家死亡 |
| `Player.DiscardItem` | `TriggerEvent.PlayerDiscardItem` | 玩家丢弃道具 |
| `Player.DismountActor` | `TriggerEvent.PlayerDismountActor` | 玩家下坐骑 |
| `Player.EnterPlanet` | `TriggerEvent.PlayerEnterPlanet` | 玩家进入星球 |
| `Player.EquipAddItem` | `TriggerEvent.PlayerEquipAddItem` | 玩家装备栏添加道具 |
| `Player.EquipChange` | `TriggerEvent.PlayerEquipChange` | 玩家装备变化 |
| `Player.EquipOff` | `TriggerEvent.PlayerEquipOff` | 玩家卸下装备 |
| `Player.EquipOn` | `TriggerEvent.PlayerEquipOn` | 玩家穿戴装备 |
| `Player.EquipRemItem` | `TriggerEvent.PlayerEquipRemItem` | 玩家装备栏移除道具 |
| `Player.GunAction` | `TriggerEvent.PlayerGunAction` | 玩家枪械动作 |
| `Player.Init` | — | — |
| `Player.InputContent` | `TriggerEvent.PlayerInputContent` | 玩家输入内容 |
| `Player.InputKeyClick` | `TriggerEvent.PlayerInputKeyClick` | 玩家按键点击 |
| `Player.InputKeyDown` | `TriggerEvent.PlayerInputKeyDown` | 玩家按键按下 |
| `Player.InputKeyOnPress` | `TriggerEvent.PlayerInputKeyOnPress` | 玩家按键按住 |
| `Player.InputKeyUp` | `TriggerEvent.PlayerInputKeyUp` | 玩家按键抬起 |
| `Player.InvateFriend` | `TriggerEvent.PlayerInvateFriend` | 玩家邀请好友 |
| `Player.JoinTeam` | — | — |
| `Player.LeavePlanet` | `TriggerEvent.PlayerLeavePlanet` | 玩家离开星球 |
| `Player.LevelModelUpgrade` | `TriggerEvent.PlayerLevelModelUpgrade` | 玩家等级模型升级 |
| `Player.ModelChange` | `TriggerEvent.PlayerModelChange` | 玩家模型改变 |
| `Player.MotionStateChange` | `TriggerEvent.PlayerMotionStateChange` | 玩家动作状态变化 |
| `Player.MotionStateChangeEnd` | `TriggerEvent.PlayerMotionStateChangeEnd` | 玩家动作状态变化结束 |
| `Player.MountActor` | `TriggerEvent.PlayerMountActor` | 玩家骑乘角色 |
| `Player.MoveOneBlockSize` | `TriggerEvent.PlayerMoveOneBlockSize` | 玩家移动一格 |
| `Player.NewInputContent` | `TriggerEvent.PlayerNewInputContent` | 玩家新输入内容 |
| `Player.OpenInnerView` | `TriggerEvent.PlayerOpenInnerView` | 玩家打开内嵌界面 |
| `Player.PickUpItem` | `TriggerEvent.PlayerPickUpItem` | 玩家拾取道具 |
| `Player.PlayAction` | `TriggerEvent.PlayerPlayAction` | 玩家播放动作 |
| `Player.RemoveBuff` | `TriggerEvent.PlayerRemoveBuff` | 玩家移除 Buff |
| `Player.Revive` | `TriggerEvent.PlayerRevive` | 玩家复活 |
| `Player.SaveSkinSeat` | `TriggerEvent.PlayerSaveSkinSeat` | 玩家保存皮肤座位 |
| `Player.SelectShortcut` | `TriggerEvent.PlayerSelectShortcut` | 玩家切换快捷栏 |
| `Player.ShortcutAddItem` | `TriggerEvent.PlayerShortcutAddItem` | 玩家快捷栏添加道具 |
| `Player.ShortcutChange` | `TriggerEvent.PlayerShortcutChange` | 玩家快捷栏变化 |
| `Player.ShortcutRemItem` | `TriggerEvent.PlayerShortcutRemItem` | 玩家快捷栏移除道具 |
| `Player.TouchBlock` | `TriggerEvent.PlayerTouchBlock` | 玩家触摸方块 |
| `Player.TouchObj` | `TriggerEvent.PlayerTouchObj` | 玩家触摸对象 |
| `Player.UseBullet` | `TriggerEvent.PlayerUseBullet` | 玩家使用子弹 |
| `Player.UseGiftPack` | `TriggerEvent.PlayerUseGiftPack` | 玩家使用礼包 |
| `Player.UseItem` | `TriggerEvent.PlayerUseItem` | 玩家使用道具 |
| `Plot.begin` | `TriggerEvent.PlotBegin` | 剧情开始 |
| `Plot.end` | `TriggerEvent.PlotEnd` | 剧情结束 |
| `Projectile.Hit.AreaObj` | `TriggerEvent.ProjectileHitAreaObj` | 投掷物击中区域对象 |
| `Projectile.Hit.Block` | `TriggerEvent.ProjectileHitBlock` | 投掷物击中方块 |
| `Projectile.Hit.Entity` | `TriggerEvent.ProjectileHitEntity` | 投掷物击中实体 |
| `Projectile.Hit.Item` | `TriggerEvent.ProjectileHitItem` | 投掷物击中道具 |
| `Projectile.Hit.Mob` | `TriggerEvent.ProjectileHitMob` | 投掷物击中生物 |
| `Projectile.Hit.Player` | `TriggerEvent.ProjectileHitPlayer` | 投掷物击中玩家 |
| `Projectile.Hit.Proj` | `TriggerEvent.ProjectileHitProj` | 投掷物击中投掷物 |
| `QQMusic.PlayBegin` | `TriggerEvent.QQMusicPlayBegin` | QQ 音乐开始播放 |
| `Summoner.CheckSummoner` | `TriggerEvent.CheckSummoner` | 召唤物检查 |
| `Task.Update` | `TriggerEvent.TaskUpdate` | 任务更新 |
| `Timeline.Start` | `TriggerEvent.TimelineStart` | 时间轴开始 |
| `Timeline.Stop` | `TriggerEvent.TimelineStop` | 时间轴停止 |
| `TLFrameEvent.ActorSpawn` | `TriggerEvent.TLEventActorSpawn` | 时间轴事件角色生成 |
| `UI.Button.Click` | `TriggerEvent.UIBtnClick` | 界面按钮点击（旧） |
| `UI.Button.Click<1>` | `TriggerEvent.UIBtnClick` | 界面按钮点击（旧） |
| `UI.Button.LongPress` | `TriggerEvent.UIButtonLongPress` | 界面按钮长按 |
| `UI.Button.NewClick` | `TriggerEvent.UIButtonClick` | 界面按钮点击 |
| `UI.Button.TouchBegin` | `TriggerEvent.UIButtonTouchBegin` | 界面按钮触摸开始 |
| `UI.Button.TouchBegin<1>` | `TriggerEvent.UIButtonTouchBegin` | 界面按钮触摸开始 |
| `UI.Button.TouchEnd` | `TriggerEvent.UIButtonTouchEnd` | 界面按钮触摸结束 |
| `UI.Container.Activity` | `TriggerEvent.UIContainerActivity` | 界面容器激活 |
| `UI.Container.Press` | `TriggerEvent.UIContainerPress` | 界面容器按下 |
| `UI.Container.Release` | `TriggerEvent.UIContainerRelease` | 界面容器释放 |
| `UI.GLoader3D.LongPress` | `TriggerEvent.UIGLoader3DLongPress` | 3D 装载器长按 |
| `UI.GLoader3D.NewClick` | `TriggerEvent.UIGLoader3DTouchClick` | 3D 装载器点击 |
| `UI.GLoader3D.TouchBegin` | `TriggerEvent.UIGLoader3DTouchBegin` | 3D 装载器触摸开始 |
| `UI.GLoader3D.TouchEnd` | `TriggerEvent.UIGLoader3DTouchEnd` | 3D 装载器触摸结束 |
| `UI.Grid.Click` | `TriggerEvent.UIGridClick` | 界面格子点击 |
| `UI.Hide` | `TriggerEvent.UIHide` | 界面隐藏 |
| `UI.LostFocus` | `TriggerEvent.UILostFocus` | 界面失去焦点 |
| `UI.LostFocus<1>` | `TriggerEvent.UILostFocus` | 界面失去焦点 |
| `UI.ScrollPane.ScrollEnd` | `TriggerEvent.UIScrollPaneScrollEnd` | 滚动面板滚动结束 |
| `UI.ScrollPane.TouchBegin` | `TriggerEvent.UIScrollPaneTouchBegin` | 滚动面板触摸开始 |
| `UI.ScrollPane.TouchEnd` | `TriggerEvent.UIScrollPaneTouchEnd` | 滚动面板触摸结束 |
| `UI.Show` | `TriggerEvent.UIShow` | 界面显示 |
| `UI.SpineComplete` | `TriggerEvent.UISpineComplete` | 界面骨骼动画完成 |
| `Weather.Changed` | `TriggerEvent.WeatherChanged` | 天气变化 |

## 5. 事件参数与 CurEventParam

事件回调通常收到一个参数 table（如 `param.blockid`、`param.x`、`param.eventobjid`）。如果某个参数没进 table，可从全局 `CurEventParam` 取。常用字段：

| 字段 | 含义 |
| --- | --- |
| `EventTargetPos` | 事件中的位置 |
| `EventBuff` | 事件中的状态效果 |
| `EventTargetEffect` | 事件中的特效 |
| `EventTargetBlock` | 事件中的方块类型 |
| `EventShortCutIdx` | 事件中的快捷栏 |
| `EquipItemPos` | 事件中的装备栏 |
| `EventElementID` | 事件中的元件 |
| `EventUIID` | 事件中的界面 |
| `EventString` | 事件中的字符串 |
| `SelectUIID` | 当前编辑的界面 |
| `EventAreaid` | 事件中的区域 |
| `Hurtlv` | 事件中伤害值 |
| `TriggerByPlayer` | 触发事件的玩家 |
| `EventTargetPlayer` | 事件中的目标玩家 |
| `TriggerByCreature` | 触发事件的生物 |
| `EventTargetCreature` | 事件中的目标生物 |
| `Actorid` | 触发事件的生物类型 |
| `targetactorid` | 事件中的目标生物类型 |
| `EventTargetItemID` | 事件中的道具类型 |
| `TriggerByMissile` | 事件中的投射物 |
| `EventTargetDropItem` | 事件中的掉落物 |
| `Itemnum` | 事件中的道具数量 |
| `eventworldid` | 事件中的星球 |

> 事件参数名/含义的完整表见 `ugc/events-trigger.md` 与 `ugc/events-trigger.txt`（官方原文）。

## 6. 事件相关全局/管理器

- `TriggerEvent`、`ObjectEvent`：组件事件枚举表。
- `CurEventParam`：当前事件参数 table。
- `GameVM.ScriptSupportListenMgr`：UI/变量监听与同步；方法见 [`GameVM/ScriptSupportListenMgr.md`](GameVM/ScriptSupportListenMgr.md)。
- `GameObjectMgr:RegTriggerEvent` / `OnTriggerEvent` / `PushCustomEvent` / `TriggerCustomEvent`：底层事件注册与分发，见 [`managers.md`](managers.md)。
- `UNRegisterAllEvent()`：清空全部触发器事件监听。

## 7. 示例：事件监听 + 延迟执行

```lua
-- 玩家进入游戏后延迟 2 秒发系统消息
local ev = GameVM.ScriptSupportEvent
ev:registerEvent("Game.AnyPlayer.EnterGame", function(param)
    local uin = param and param.eventobjid or ServiceEnv.Player:GetHostUin()
    GameVM.threadpool:work(function()
        GameVM.threadpool:wait(2)
        ServiceEnv.Chat:SendSystemMsg("欢迎 " .. tostring(uin))
    end)
end)
```

> `GameVM.threadpool:work` 用于在协程中执行等待；`wait` 的用法见 [`GameVM/threadpool.md`](GameVM/threadpool.md)。
