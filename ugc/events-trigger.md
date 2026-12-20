# 触发器事件管理（UGC 环境原文）

> **说明**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。
> UGC 组件脚本通过 `self:AddTriggerEvent(TriggerEvent.XXX, handler)` 监听；realG 中的等价入口见 `realg/events.md`（`GameVM.ScriptSupportEvent:registerEvent`）。

---


> 完整原文（含 CurEventParam 字段说明、过滤示例与触发脚本示例）见 [`events-trigger.txt`](events-trigger.txt)。

## 事件列表

### 游戏

| 序号 | 事件 | 说明 |
| --- | --- | --- |
| 0 | `TriggerEvent.GroupWeatherChanged` | 当地形组的天气改变 |
| 1 | `TriggerEvent.GameStart` | 游戏创建 |
| 2 | `TriggerEvent.GameHour` | 游戏时间 |
| 3 | `TriggerEvent.MinitimerChange` | 任意计时器改变 |
| 4 | `TriggerEvent.CraftEnd` | 配方合成完毕 |
| 5 | `TriggerEvent.FurnaceBegin` | 当 熔炼 开始 |
| 6 | `TriggerEvent.FurnaceEnd` | 当 熔炼 结束 |

### 玩家

| 序号 | 事件 | 说明 |
| --- | --- | --- |
| 0 | `TriggerEvent.PlayerRevive` | 玩家复活 |
| 1 | `TriggerEvent.PlayerMoveOneBlockSize` | 玩家移动 |
| 2 | `TriggerEvent.PlayerSelectShortcut` | 玩家选中快捷栏 |
| 3 | `TriggerEvent.PlayerInvateFriend` | 玩家邀请好友 |
| 4 | `TriggerEvent.GameAnyPlayerEnterGame` | 当 玩家 进入游戏 |
| 5 | `TriggerEvent.GameAnyPlayerLeaveGame` | 当 玩家 离开游戏 |
| 6 | `TriggerEvent.GameAnyPlayerVictory` | 当 玩家 游戏胜利 |
| 7 | `TriggerEvent.GameAnyPlayerDefeat` | 当 玩家 游戏失败 |
| 8 | `TriggerEvent.PlayerClickBlock` | 当 玩家 点击任意方块 |
| 9 | `TriggerEvent.PlayerClickPlayer` | 当 玩家 点击任意玩家 |
| 10 | `TriggerEvent.PlayerClickMob` | 当 玩家 点击任意生物 |
| 11 | `TriggerEvent.PlayerClickProjectile` | 当 玩家 点击任意投掷物 |
| 12 | `TriggerEvent.PlayerClickDropItem` | 当 玩家 点击任意掉落物 |
| 13 | `TriggerEvent.PlayerClickEntity` | 当 玩家 点击任意实体 |
| 14 | `TriggerEvent.PlayerInputKeyClick` | 当 任意玩家 点击 按键 |
| 15 | `TriggerEvent.PlayerInputKeyDown` | 当 任意玩家 按下 按键 |
| 16 | `TriggerEvent.PlayerInputKeyUp` | 当 任意玩家 抬起 按键 |
| 17 | `TriggerEvent.PlayerInputKeyOnPress` | 当 任意玩家 长按 按键 |
| 18 | `TriggerEvent.PlayerNewInputContent` | 玩家发送聊天信息 |
| 19 | `TriggerEvent.PlayerGunAction` | 当玩家持枪状态改变时 |
| 20 | `TriggerEvent.PlayerMotionStateChange` | 当 玩家进入运动状态 |
| 21 | `TriggerEvent.PlayerMotionStateChangeEnd` | 当 玩家离开运动状态 |
| 22 | `TriggerEvent.PlayerAddItem` | 当 玩家 获得道具 |
| 23 | `TriggerEvent.PlayerUseItem` | 当 玩家 开始使用道具 |
| 24 | `TriggerEvent.PlayerChargeItemBegin` | 当 玩家 开始蓄力道具 |
| 25 | `TriggerEvent.PlayerConsumeItem` | 当 玩家 消耗道具 |
| 26 | `TriggerEvent.PlayerPickUpItem` | 当 玩家 拾取道具 |
| 27 | `TriggerEvent.PlayerDiscardItem` | 当 玩家 丢弃道具 |
| 28 | `TriggerEvent.PlayerChargeItemEnd` | 当 玩家 结束蓄力道具 |
| 29 | `TriggerEvent.PlayerShortcutChange` | 当 玩家的 快捷栏 发生改变 |
| 30 | `TriggerEvent.PlayerShortcutAddItem` | 当 玩家的 快捷栏 放入道具 |
| 31 | `TriggerEvent.PlayerShortcutRemItem` | 当 玩家的 快捷栏 取出道具 |
| 32 | `TriggerEvent.PlayerBackPackChange` | 当 玩家的 背包栏 发生改变 |
| 33 | `TriggerEvent.PlayerBackPackAddItem` | 当 玩家的 背包栏 放入道具 |
| 34 | `TriggerEvent.PlayerBackPackRemItem` | 当 玩家的 背包栏 取出道具 |
| 35 | `TriggerEvent.PlayerEquipChange` | 当 玩家的 装备栏 发生改变 |
| 36 | `TriggerEvent.PlayerEquipAddItem` | 当 玩家的 装备栏 放入道具 |
| 37 | `TriggerEvent.PlayerEquipRemItem` | 当 玩家的 装备栏 取出道具 |
| 38 | `TriggerEvent.PlayerEquipOn` | 当 玩家 穿上 装备 |
| 39 | `TriggerEvent.PlayerEquipOff` | 当 玩家 脱下 装备 |
| 40 | `TriggerEvent.PlayerOpenInnerView` | 当 任意玩家 打开 游戏界面 |
| 41 | `TriggerEvent.PlayerCloseInnerView` | 当 任意玩家 关闭 游戏界面 |

### 方块

| 序号 | 事件 | 说明 |
| --- | --- | --- |
| 0 | `TriggerEvent.BlockAdd` | 方块被创建 |
| 1 | `TriggerEvent.BlockRemove` | 当 方块 被被破坏 |
| 2 | `TriggerEvent.BlockDigBegin` | 当 方块 被被挖掘 |
| 3 | `TriggerEvent.BlockDigEnd` | 当 方块 被被挖掘完毕 |
| 4 | `TriggerEvent.BlockDigCancel` | 当 方块 被被挖掘中断 |
| 5 | `TriggerEvent.BlockTrigger` | 当 方块 开关状态 发生改变 |
| 6 | `TriggerEvent.BlockChangeColor` | 当 方块 颜色 发生改变 |
| 7 | `TriggerEvent.BlockChangeDir` | 当 方块 方向 发生改变 |
| 8 | `TriggerEvent.BlockContainerChange` | 当 储存容器 内 发生改变 |
| 9 | `TriggerEvent.BlockContainerPutIn` | 当 储存容器 内 放入道具 |
| 10 | `TriggerEvent.BlockContainerTakeOut` | 当 储存容器 内 取出道具 |

### 界面

| 序号 | 事件 | 说明 |
| --- | --- | --- |
| 0 | `TriggerEvent.UILostFocus` | 玩家在界面输入字符串 |
| 1 | `TriggerEvent.UISpineComplete` | 当前界面的 元件 动画装载器播放完毕 |
| 2 | `TriggerEvent.UIShow` | 当前界面被打开 |
| 3 | `TriggerEvent.UIHide` | 当前界面被关闭 |
| 4 | `TriggerEvent.UIButtonClick` | 当前界面的元件被点击 |
| 5 | `TriggerEvent.UIButtonTouchBegin` | 当前界面的元件被按下 |
| 6 | `TriggerEvent.UIButtonTouchEnd` | 当前界面的元件被抬起 |
| 7 | `TriggerEvent.UIButtonLongPress` | 当前界面的元件被长按 |
| 8 | `TriggerEvent.UIGLoader3DTouchClick` | 当前界面的元件被点击 |
| 9 | `TriggerEvent.UIGLoader3DTouchBegin` | 当前界面的元件被按下 |
| 10 | `TriggerEvent.UIGLoader3DTouchEnd` | 当前界面的元件被抬起 |
| 11 | `TriggerEvent.UIGLoader3DLongPress` | 当前界面的元件被长按 |
| 12 | `TriggerEvent.UIScrollPaneTouchBegin` | 当前界面的触摸滑动开始 |
| 13 | `TriggerEvent.UIScrollPaneTouchEnd` | 当前界面的触摸滑动结束 |
| 14 | `TriggerEvent.UIScrollPaneScrollEnd` | 当前界面的惯性滑动结束 |

### 特效

| 序号 | 事件 | 说明 |
| --- | --- | --- |
| 0 | `TriggerEvent.ParticlePosOnCreate` | 当 特效 创建在任意位置 |
| 1 | `TriggerEvent.ParticleObjectOnCreate` | 当 特效 创建在任意对象 |
| 2 | `TriggerEvent.ParticlePlayerOnCreate` | 当 特效 创建在任意玩家 |
| 3 | `TriggerEvent.ParticleMobOnCreate` | 当 特效 创建在任意生物 |
| 4 | `TriggerEvent.ParticleProjectileOnCreate` | 当 特效 创建在任意投掷物 |
| 5 | `TriggerEvent.ParticleItemOnCreate` | 当 特效 创建在任意掉落物 |
| 6 | `TriggerEvent.ParticleEntityOnCreate` | 当 特效 创建在任意实体 |

### 开发者

| 序号 | 事件 | 说明 |
| --- | --- | --- |
| 0 | `TriggerEvent.DeveloperBuyItem` | 任意玩家购买或提取开发者商店道具 |

### 对象

| 序号 | 事件 | 说明 |
| --- | --- | --- |
| 0 | `TriggerEvent.PlayerCollideToPlayer` | 当 任意玩家和任意玩家 碰撞开始 |
| 1 | `TriggerEvent.PlayerCollideToMob` | 当 任意玩家和任意生物 碰撞开始 |
| 2 | `TriggerEvent.PlayerCollideToMissile` | 当 任意玩家和任意投掷物 碰撞开始 |
| 3 | `TriggerEvent.PlayerCollideToDropItem` | 当 任意玩家和任意掉落物 碰撞开始 |
| 4 | `TriggerEvent.PlayerCollideToEntity` | 当 任意玩家和任意实体 碰撞开始 |
| 5 | `TriggerEvent.PlayerCollideToAreaObj` | 当 任意玩家和任意区域 碰撞开始 |
| 6 | `TriggerEvent.MobCollideToPlayer` | 当 任意生物和任意玩家 碰撞开始 |
| 7 | `TriggerEvent.MobCollideToMob` | 当 任意生物和任意生物 碰撞开始 |
| 8 | `TriggerEvent.MobCollideToMissile` | 当 任意生物和任意投掷物 碰撞开始 |
| 9 | `TriggerEvent.MobCollideToDropItem` | 当 任意生物和任意掉落物 碰撞开始 |
| 10 | `TriggerEvent.MobCollideToEntity` | 当 任意生物和任意实体 碰撞开始 |
| 11 | `TriggerEvent.MobCollideToAreaObj` | 当 任意生物和任意区域 碰撞开始 |
| 12 | `TriggerEvent.MissileCollideToPlayer` | 当 任意投掷物和任意玩家 碰撞开始 |
| 13 | `TriggerEvent.MissileCollideToMob` | 当 任意投掷物和任意生物 碰撞开始 |
| 14 | `TriggerEvent.MissileCollideToMissile` | 当 任意投掷物和任意投掷物 碰撞开始 |
| 15 | `TriggerEvent.MissileCollideToDropItem` | 当 任意投掷物和任意掉落物 碰撞开始 |
| 16 | `TriggerEvent.MissileCollideToEntity` | 当 任意投掷物和任意实体 碰撞开始 |
| 17 | `TriggerEvent.MissileCollideToAreaObj` | 当 任意投掷物和任意区域 碰撞开始 |
| 18 | `TriggerEvent.DropItemCollideToPlayer` | 当 任意掉落物和任意玩家 碰撞开始 |
| 19 | `TriggerEvent.DropItemCollideToMob` | 当 任意掉落物和任意生物 碰撞开始 |
| 20 | `TriggerEvent.DropItemCollideToMissile` | 当 任意掉落物和任意投掷物 碰撞开始 |
| 21 | `TriggerEvent.DropItemCollideToDropItem` | 当 任意掉落物和任意掉落物 碰撞开始 |
| 22 | `TriggerEvent.DropItemCollideToEntity` | 当 任意掉落物和任意实体 碰撞开始 |
| 23 | `TriggerEvent.DropItemCollideToAreaObj` | 当 任意掉落物和任意区域 碰撞开始 |
| 24 | `TriggerEvent.EntityCollideToPlayer` | 当 任意实体和任意玩家 碰撞开始 |
| 25 | `TriggerEvent.EntityCollideToMob` | 当 任意实体和任意生物 碰撞开始 |
| 26 | `TriggerEvent.EntityCollideToMissile` | 当 任意实体和任意投掷物 碰撞开始 |
| 27 | `TriggerEvent.EntityCollideToDropItem` | 当 任意实体和任意掉落物 碰撞开始 |
| 28 | `TriggerEvent.EntityCollideToEntity` | 当 任意实体和任意实体 碰撞开始 |
| 29 | `TriggerEvent.EntityCollideToAreaObj` | 当 任意实体和任意区域 碰撞开始 |
| 30 | `TriggerEvent.AreaObjCollideToPlayer` | 当 任意区域和任意玩家 碰撞开始 |
| 31 | `TriggerEvent.AreaObjCollideToMob` | 当 任意区域和任意生物 碰撞开始 |
| 32 | `TriggerEvent.AreaObjCollideToMissile` | 当 任意区域和任意投掷物 碰撞开始 |
| 33 | `TriggerEvent.AreaObjCollideToDropItem` | 当 任意区域和任意掉落物 碰撞开始 |
| 34 | `TriggerEvent.AreaObjCollideToEntity` | 当 任意区域和任意实体 碰撞开始 |
| 35 | `TriggerEvent.AreaObjCollideToAreaObj` | 当 任意区域和任意区域 碰撞开始 |
| 36 | `TriggerEvent.PlayerAreaIn` | 当 任意玩家 进入 区域 |
| 37 | `TriggerEvent.PlayerAreaOut` | 当 任意玩家 离开 区域 |
| 38 | `TriggerEvent.MobAreaIn` | 当 任意生物 进入 区域 |
| 39 | `TriggerEvent.MobAreaOut` | 当 任意生物 离开 区域 |
| 40 | `TriggerEvent.MissileAreaIn` | 当 任意投掷物 进入 区域 |
| 41 | `TriggerEvent.MissileAreaOut` | 当 任意投掷物 离开 区域 |
| 42 | `TriggerEvent.DropItemAreaIn` | 当 任意掉落物 进入 区域 |
| 43 | `TriggerEvent.DropItemAreaOut` | 当 任意掉落物 离开 区域 |
| 44 | `TriggerEvent.EntityAreaIn` | 当 任意实体 进入 区域 |
| 45 | `TriggerEvent.EntityAreaOut` | 当 任意实体 离开 区域 |
| 46 | `TriggerEvent.AreaObjAreaIn` | 当 任意区域 进入 区域 |
| 47 | `TriggerEvent.AreaObjAreaOut` | 当 任意区域 离开 区域 |
| 48 | `TriggerEvent.MobCreate` | 当 任意生物 被创建 |
| 49 | `TriggerEvent.EntityCreate` | 当 任意实体 被创建 |
| 50 | `TriggerEvent.AreaObjCreate` | 当 任意区域 被创建 |

### 角色

| 序号 | 事件 | 说明 |
| --- | --- | --- |
| 0 | `TriggerEvent.PlayerBeHurt` | 当 任意玩家 受到伤害 |
| 1 | `TriggerEvent.PlayerDie` | 当 任意玩家 被击败 |
| 2 | `TriggerEvent.MobBeHurt` | 当 任意生物 受到伤害 |
| 3 | `TriggerEvent.MobDie` | 当 任意生物 被击败 |
| 4 | `TriggerEvent.PlayerAttack` | 当 任意玩家 开始攻击 |
| 5 | `TriggerEvent.PlayerAttackHit` | 当 任意玩家 攻击命中 |
| 6 | `TriggerEvent.PlayerDefeatActor` | 当 任意玩家 击败目标 |
| 7 | `TriggerEvent.PlayerDamageActor` | 当 任意玩家 造成伤害 |
| 8 | `TriggerEvent.MobAttack` | 当 任意生物 开始攻击 |
| 9 | `TriggerEvent.MobAttackHit` | 当 任意生物 攻击命中 |
| 10 | `TriggerEvent.MobBeat` | 当 任意生物 击败目标 |
| 11 | `TriggerEvent.MobDamage` | 当 任意生物 造成伤害 |
| 12 | `TriggerEvent.PlayerAddBuff` | 当 任意玩家 获得 状态 |
| 13 | `TriggerEvent.PlayerRemoveBuff` | 当 任意玩家 失去 状态 |
| 14 | `TriggerEvent.MobAddBuff` | 当 任意生物 获得 状态 |
| 15 | `TriggerEvent.MobRemoveBuff` | 当 任意生物 失去 状态 |
| 16 | `TriggerEvent.PlayerChangeAttr` | 当 任意玩家 的属性改变 |
| 17 | `TriggerEvent.MobChangeAttr` | 当 任意生物 的属性改变 |
| 18 | `TriggerEvent.ActorPickupActor` | 当角色举起角色 |
| 19 | `TriggerEvent.PlayerAttrStateChange` | 当 任意玩家权限发生改变 |
| 20 | `TriggerEvent.MobAttrStateChange` | 当 任意生物权限发生改变 |
| 21 | `TriggerEvent.PlayerMountActor` | 当任意玩家 骑乘坐骑/载具 |
| 22 | `TriggerEvent.MobMountActor` | 当任意生物 骑乘坐骑/载具 |
| 23 | `TriggerEvent.PlayerDismountActor` | 当 任意玩家 取消骑乘 |
| 24 | `TriggerEvent.MobDismountActor` | 当 任意生物 取消骑乘 |

### 投掷物

| 序号 | 事件 | 说明 |
| --- | --- | --- |
| 0 | `TriggerEvent.MissileCreate` | 投掷物创建 |
| 1 | `TriggerEvent.ProjectileHitBlock` | 当 投掷物 击中 任意方块 |
| 2 | `TriggerEvent.ProjectileHitPlayer` | 当 投掷物 击中 任意玩家 |
| 3 | `TriggerEvent.ProjectileHitMob` | 当 投掷物 击中 任意生物 |
| 4 | `TriggerEvent.ProjectileHitProj` | 当 投掷物 击中 任意投掷物 |
| 5 | `TriggerEvent.ProjectileHitItem` | 当 投掷物 击中 任意掉落物 |
| 6 | `TriggerEvent.ProjectileHitEntity` | 当 投掷物 击中 任意实体 |

### 掉落物

| 序号 | 事件 | 说明 |
| --- | --- | --- |
| 0 | `TriggerEvent.ItemCreate` | 当掉落物创建 |
| 1 | `TriggerEvent.DropItemPickup` | 当 掉落物 被拾取 |
| 2 | `TriggerEvent.ItemDisappear` | 当 掉落物 消失 |

## 事件参数详情

| 事件 | 说明 | 参数 |
| --- | --- | --- |
| `TriggerEvent.GroupWeatherChanged` | 当地形组的天气改变 | 无 |
| `TriggerEvent.GameStart` | 游戏创建 | 无 |
| `TriggerEvent.GameHour` | 游戏时间 | 无 |
| `TriggerEvent.MinitimerChange` | 任意计时器改变 | 无 |
| `TriggerEvent.CraftEnd` | 配方合成完毕 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; itemid: 事件中的道具类型; itemnum: 事件中的道具数量 |
| `TriggerEvent.FurnaceBegin` | 当 熔炼 开始 | x,y,z: 事件中的位置 |
| `TriggerEvent.FurnaceEnd` | 当 熔炼 结束 | x,y,z: 事件中的位置 |
| `TriggerEvent.PlayerRevive` | 玩家复活 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置 |
| `TriggerEvent.PlayerMoveOneBlockSize` | 玩家移动 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerSelectShortcut` | 玩家选中快捷栏 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; itemid: 事件中的道具类型; shortix: 事件中玩家选中的快捷栏; itemnum: 事件中的道具数量; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerInvateFriend` | 玩家邀请好友 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; eventworldid: 事件中的星球 |
| `TriggerEvent.GameAnyPlayerEnterGame` | 当 玩家 进入游戏 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.GameAnyPlayerLeaveGame` | 当 玩家 离开游戏 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.GameAnyPlayerVictory` | 当 玩家 游戏胜利 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.GameAnyPlayerDefeat` | 当 玩家 游戏失败 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerClickBlock` | 当 玩家 点击任意方块 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; blockid: 事件中的方块类型; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerClickPlayer` | 当 玩家 点击任意玩家 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; blockid: 事件中的方块类型; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerClickMob` | 当 玩家 点击任意生物 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; blockid: 事件中的方块类型; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerClickProjectile` | 当 玩家 点击任意投掷物 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; blockid: 事件中的方块类型; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerClickDropItem` | 当 玩家 点击任意掉落物 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; blockid: 事件中的方块类型; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerClickEntity` | 当 玩家 点击任意实体 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; blockid: 事件中的方块类型; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerInputKeyClick` | 当 任意玩家 点击 按键 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; eventworldid: 事件中的星球; vkey: 按键 |
| `TriggerEvent.PlayerInputKeyDown` | 当 任意玩家 按下 按键 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; eventworldid: 事件中的星球; vkey: 按键 |
| `TriggerEvent.PlayerInputKeyUp` | 当 任意玩家 抬起 按键 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; eventworldid: 事件中的星球; vkey: 按键 |
| `TriggerEvent.PlayerInputKeyOnPress` | 当 任意玩家 长按 按键 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; eventworldid: 事件中的星球; vkey: 按键 |
| `TriggerEvent.PlayerNewInputContent` | 玩家发送聊天信息 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; content: 事件中的字符串; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerGunAction` | 当玩家持枪状态改变时 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerMotionStateChange` | 当 玩家进入运动状态 | x,y,z: 事件中的位置; eventobjid: 触发事件的对象 |
| `TriggerEvent.PlayerMotionStateChangeEnd` | 当 玩家离开运动状态 | x,y,z: 事件中的位置; eventobjid: 触发事件的对象 |
| `TriggerEvent.PlayerAddItem` | 当 玩家 获得道具 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; itemid: 事件中的道具类型; itemnum: 事件中的道具数量 |
| `TriggerEvent.PlayerUseItem` | 当 玩家 开始使用道具 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; itemid: 事件中的道具类型; itemnum: 事件中的道具数量 |
| `TriggerEvent.PlayerChargeItemBegin` | 当 玩家 开始蓄力道具 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; itemid: 事件中的道具类型; itemnum: 事件中的道具数量 |
| `TriggerEvent.PlayerConsumeItem` | 当 玩家 消耗道具 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; itemid: 事件中的道具类型; itemnum: 事件中的道具数量 |
| `TriggerEvent.PlayerPickUpItem` | 当 玩家 拾取道具 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; itemid: 事件中的道具类型; itemnum: 事件中的道具数量 |
| `TriggerEvent.PlayerDiscardItem` | 当 玩家 丢弃道具 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; itemid: 事件中的道具类型; itemnum: 事件中的道具数量 |
| `TriggerEvent.PlayerChargeItemEnd` | 当 玩家 结束蓄力道具 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; itemid: 事件中的道具类型; itemnum: 事件中的道具数量 |
| `TriggerEvent.PlayerShortcutChange` | 当 玩家的 快捷栏 发生改变 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; itemid: 事件中的道具类型; shortix: 事件中玩家选中的快捷栏; itemnum: 事件中的道具数量; itemix: 事件中的装备栏; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerShortcutAddItem` | 当 玩家的 快捷栏 放入道具 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; itemid: 事件中的道具类型; shortix: 事件中玩家选中的快捷栏; itemnum: 事件中的道具数量; itemix: 事件中的装备栏; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerShortcutRemItem` | 当 玩家的 快捷栏 取出道具 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; itemid: 事件中的道具类型; shortix: 事件中玩家选中的快捷栏; itemnum: 事件中的道具数量; itemix: 事件中的装备栏; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerBackPackChange` | 当 玩家的 背包栏 发生改变 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; itemid: 事件中的道具类型; shortix: 事件中玩家选中的快捷栏; itemnum: 事件中的道具数量; itemix: 事件中的装备栏; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerBackPackAddItem` | 当 玩家的 背包栏 放入道具 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; itemid: 事件中的道具类型; shortix: 事件中玩家选中的快捷栏; itemnum: 事件中的道具数量; itemix: 事件中的装备栏; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerBackPackRemItem` | 当 玩家的 背包栏 取出道具 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; itemid: 事件中的道具类型; shortix: 事件中玩家选中的快捷栏; itemnum: 事件中的道具数量; itemix: 事件中的装备栏; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerEquipChange` | 当 玩家的 装备栏 发生改变 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; itemid: 事件中的道具类型; shortix: 事件中玩家选中的快捷栏; itemnum: 事件中的道具数量; itemix: 事件中的装备栏; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerEquipAddItem` | 当 玩家的 装备栏 放入道具 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; itemid: 事件中的道具类型; shortix: 事件中玩家选中的快捷栏; itemnum: 事件中的道具数量; itemix: 事件中的装备栏; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerEquipRemItem` | 当 玩家的 装备栏 取出道具 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; itemid: 事件中的道具类型; shortix: 事件中玩家选中的快捷栏; itemnum: 事件中的道具数量; itemix: 事件中的装备栏; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerEquipOn` | 当 玩家 穿上 装备 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; itemid: 事件中的道具类型; itemix: 事件中的装备栏; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerEquipOff` | 当 玩家 脱下 装备 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; itemid: 事件中的道具类型; itemix: 事件中的装备栏; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerOpenInnerView` | 当 任意玩家 打开 游戏界面 | CustomUI: 事件中的界面; eventobjid: 触发事件的对象; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerCloseInnerView` | 当 任意玩家 关闭 游戏界面 | CustomUI: 事件中的界面; eventobjid: 触发事件的对象; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.BlockAdd` | 方块被创建 | x,y,z: 事件中的位置; blockid: 事件中的方块类型; eventworldid: 事件中的星球 |
| `TriggerEvent.BlockRemove` | 当 方块 被被破坏 | x,y,z: 事件中的位置; blockid: 事件中的方块类型; eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.BlockDigBegin` | 当 方块 被被挖掘 | x,y,z: 事件中的位置; blockid: 事件中的方块类型; eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.BlockDigEnd` | 当 方块 被被挖掘完毕 | x,y,z: 事件中的位置; blockid: 事件中的方块类型; eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.BlockDigCancel` | 当 方块 被被挖掘中断 | x,y,z: 事件中的位置; blockid: 事件中的方块类型; eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.BlockTrigger` | 当 方块 开关状态 发生改变 | x,y,z: 事件中的位置; blockid: 事件中的方块类型; eventworldid: 事件中的星球 |
| `TriggerEvent.BlockChangeColor` | 当 方块 颜色 发生改变 | x,y,z: 事件中的位置; blockid: 事件中的方块类型; eventworldid: 事件中的星球 |
| `TriggerEvent.BlockChangeDir` | 当 方块 方向 发生改变 | x,y,z: 事件中的位置; blockid: 事件中的方块类型; eventworldid: 事件中的星球 |
| `TriggerEvent.BlockContainerChange` | 当 储存容器 内 发生改变 | x,y,z: 事件中的位置; blockid: 事件中的方块类型; itemid: 事件中的道具类型; eventworldid: 事件中的星球 |
| `TriggerEvent.BlockContainerPutIn` | 当 储存容器 内 放入道具 | x,y,z: 事件中的位置; blockid: 事件中的方块类型; itemid: 事件中的道具类型; eventworldid: 事件中的星球 |
| `TriggerEvent.BlockContainerTakeOut` | 当 储存容器 内 取出道具 | x,y,z: 事件中的位置; blockid: 事件中的方块类型; itemid: 事件中的道具类型; eventworldid: 事件中的星球 |
| `TriggerEvent.UILostFocus` | 玩家在界面输入字符串 | eventobjid: 触发事件的对象; content: 事件中的字符串; uielement: 事件中的元件 |
| `TriggerEvent.UISpineComplete` | 当前界面的 元件 动画装载器播放完毕 | eventobjid: 触发事件的对象; uielement: 事件中的元件; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.UIShow` | 当前界面被打开 | CustomUI: 事件中的界面; x,y,z: 事件中的位置; eventobjid: 触发事件的对象; eventworldid: 事件中的星球 |
| `TriggerEvent.UIHide` | 当前界面被关闭 | CustomUI: 事件中的界面; x,y,z: 事件中的位置; eventobjid: 触发事件的对象; eventworldid: 事件中的星球 |
| `TriggerEvent.UIButtonClick` | 当前界面的元件被点击 | eventobjid: 触发事件的对象; uielement: 事件中的元件; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.UIButtonTouchBegin` | 当前界面的元件被按下 | eventobjid: 触发事件的对象; uielement: 事件中的元件; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.UIButtonTouchEnd` | 当前界面的元件被抬起 | eventobjid: 触发事件的对象; uielement: 事件中的元件; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.UIButtonLongPress` | 当前界面的元件被长按 | eventobjid: 触发事件的对象; uielement: 事件中的元件; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.UIGLoader3DTouchClick` | 当前界面的元件被点击 | eventobjid: 触发事件的对象; uielement: 事件中的元件; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.UIGLoader3DTouchBegin` | 当前界面的元件被按下 | eventobjid: 触发事件的对象; uielement: 事件中的元件; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.UIGLoader3DTouchEnd` | 当前界面的元件被抬起 | eventobjid: 触发事件的对象; uielement: 事件中的元件; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.UIGLoader3DLongPress` | 当前界面的元件被长按 | eventobjid: 触发事件的对象; uielement: 事件中的元件; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.UIScrollPaneTouchBegin` | 当前界面的触摸滑动开始 | eventobjid: 触发事件的对象; uielement: 事件中的元件; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.UIScrollPaneTouchEnd` | 当前界面的触摸滑动结束 | eventobjid: 触发事件的对象; uielement: 事件中的元件; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.UIScrollPaneScrollEnd` | 当前界面的惯性滑动结束 | eventobjid: 触发事件的对象; uielement: 事件中的元件; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.ParticlePosOnCreate` | 当 特效 创建在任意位置 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; effectid: 事件中的特效类型; eventworldid: 事件中的星球 |
| `TriggerEvent.ParticleObjectOnCreate` | 当 特效 创建在任意对象 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; effectid: 事件中的特效类型; eventworldid: 事件中的星球 |
| `TriggerEvent.ParticlePlayerOnCreate` | 当 特效 创建在任意玩家 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; effectid: 事件中的特效类型; eventworldid: 事件中的星球 |
| `TriggerEvent.ParticleMobOnCreate` | 当 特效 创建在任意生物 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; effectid: 事件中的特效类型; eventworldid: 事件中的星球 |
| `TriggerEvent.ParticleProjectileOnCreate` | 当 特效 创建在任意投掷物 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; effectid: 事件中的特效类型; eventworldid: 事件中的星球 |
| `TriggerEvent.ParticleItemOnCreate` | 当 特效 创建在任意掉落物 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; effectid: 事件中的特效类型; eventworldid: 事件中的星球 |
| `TriggerEvent.ParticleEntityOnCreate` | 当 特效 创建在任意实体 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; effectid: 事件中的特效类型; eventworldid: 事件中的星球 |
| `TriggerEvent.DeveloperBuyItem` | 任意玩家购买或提取开发者商店道具 | itemid: 事件中的道具类型; eventobjid: 触发事件的对象; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerCollideToPlayer` | 当 任意玩家和任意玩家 碰撞开始 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerCollideToMob` | 当 任意玩家和任意生物 碰撞开始 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerCollideToMissile` | 当 任意玩家和任意投掷物 碰撞开始 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerCollideToDropItem` | 当 任意玩家和任意掉落物 碰撞开始 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerCollideToEntity` | 当 任意玩家和任意实体 碰撞开始 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerCollideToAreaObj` | 当 任意玩家和任意区域 碰撞开始 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.MobCollideToPlayer` | 当 任意生物和任意玩家 碰撞开始 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.MobCollideToMob` | 当 任意生物和任意生物 碰撞开始 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.MobCollideToMissile` | 当 任意生物和任意投掷物 碰撞开始 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.MobCollideToDropItem` | 当 任意生物和任意掉落物 碰撞开始 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.MobCollideToEntity` | 当 任意生物和任意实体 碰撞开始 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.MobCollideToAreaObj` | 当 任意生物和任意区域 碰撞开始 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.MissileCollideToPlayer` | 当 任意投掷物和任意玩家 碰撞开始 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.MissileCollideToMob` | 当 任意投掷物和任意生物 碰撞开始 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.MissileCollideToMissile` | 当 任意投掷物和任意投掷物 碰撞开始 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.MissileCollideToDropItem` | 当 任意投掷物和任意掉落物 碰撞开始 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.MissileCollideToEntity` | 当 任意投掷物和任意实体 碰撞开始 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.MissileCollideToAreaObj` | 当 任意投掷物和任意区域 碰撞开始 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.DropItemCollideToPlayer` | 当 任意掉落物和任意玩家 碰撞开始 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.DropItemCollideToMob` | 当 任意掉落物和任意生物 碰撞开始 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.DropItemCollideToMissile` | 当 任意掉落物和任意投掷物 碰撞开始 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.DropItemCollideToDropItem` | 当 任意掉落物和任意掉落物 碰撞开始 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.DropItemCollideToEntity` | 当 任意掉落物和任意实体 碰撞开始 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.DropItemCollideToAreaObj` | 当 任意掉落物和任意区域 碰撞开始 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.EntityCollideToPlayer` | 当 任意实体和任意玩家 碰撞开始 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.EntityCollideToMob` | 当 任意实体和任意生物 碰撞开始 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.EntityCollideToMissile` | 当 任意实体和任意投掷物 碰撞开始 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.EntityCollideToDropItem` | 当 任意实体和任意掉落物 碰撞开始 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.EntityCollideToEntity` | 当 任意实体和任意实体 碰撞开始 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.EntityCollideToAreaObj` | 当 任意实体和任意区域 碰撞开始 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.AreaObjCollideToPlayer` | 当 任意区域和任意玩家 碰撞开始 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.AreaObjCollideToMob` | 当 任意区域和任意生物 碰撞开始 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.AreaObjCollideToMissile` | 当 任意区域和任意投掷物 碰撞开始 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.AreaObjCollideToDropItem` | 当 任意区域和任意掉落物 碰撞开始 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.AreaObjCollideToEntity` | 当 任意区域和任意实体 碰撞开始 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.AreaObjCollideToAreaObj` | 当 任意区域和任意区域 碰撞开始 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerAreaIn` | 当 任意玩家 进入 区域 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerAreaOut` | 当 任意玩家 离开 区域 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.MobAreaIn` | 当 任意生物 进入 区域 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.MobAreaOut` | 当 任意生物 离开 区域 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.MissileAreaIn` | 当 任意投掷物 进入 区域 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.MissileAreaOut` | 当 任意投掷物 离开 区域 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.DropItemAreaIn` | 当 任意掉落物 进入 区域 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.DropItemAreaOut` | 当 任意掉落物 离开 区域 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.EntityAreaIn` | 当 任意实体 进入 区域 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.EntityAreaOut` | 当 任意实体 离开 区域 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.AreaObjAreaIn` | 当 任意区域 进入 区域 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.AreaObjAreaOut` | 当 任意区域 离开 区域 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.MobCreate` | 当 任意生物 被创建 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; itemid: 事件中的投掷物类型; areaid: 事件中的区域; eventworldid: 事件中的星球 |
| `TriggerEvent.EntityCreate` | 当 任意实体 被创建 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; itemid: 事件中的投掷物类型; areaid: 事件中的区域; eventworldid: 事件中的星球 |
| `TriggerEvent.AreaObjCreate` | 当 任意区域 被创建 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; itemid: 事件中的投掷物类型; areaid: 事件中的区域; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerBeHurt` | 当 任意玩家 受到伤害 | x,y,z: 事件中的位置; eventobjid: 触发事件的对象; toobjid: 事件中的目标对象; actorid: 触发事件的生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerDie` | 当 任意玩家 被击败 | x,y,z: 事件中的位置; eventobjid: 触发事件的对象; toobjid: 事件中的目标对象; actorid: 触发事件的生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.MobBeHurt` | 当 任意生物 受到伤害 | x,y,z: 事件中的位置; eventobjid: 触发事件的对象; toobjid: 事件中的目标对象; actorid: 触发事件的生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.MobDie` | 当 任意生物 被击败 | x,y,z: 事件中的位置; eventobjid: 触发事件的对象; toobjid: 事件中的目标对象; actorid: 触发事件的生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerAttack` | 当 任意玩家 开始攻击 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; hurtlv: 事件中的伤害值; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerAttackHit` | 当 任意玩家 攻击命中 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; hurtlv: 事件中的伤害值; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerDefeatActor` | 当 任意玩家 击败目标 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; hurtlv: 事件中的伤害值; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerDamageActor` | 当 任意玩家 造成伤害 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; hurtlv: 事件中的伤害值; eventworldid: 事件中的星球 |
| `TriggerEvent.MobAttack` | 当 任意生物 开始攻击 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; hurtlv: 事件中的伤害值; eventworldid: 事件中的星球 |
| `TriggerEvent.MobAttackHit` | 当 任意生物 攻击命中 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; hurtlv: 事件中的伤害值; eventworldid: 事件中的星球 |
| `TriggerEvent.MobBeat` | 当 任意生物 击败目标 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; hurtlv: 事件中的伤害值; eventworldid: 事件中的星球 |
| `TriggerEvent.MobDamage` | 当 任意生物 造成伤害 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; hurtlv: 事件中的伤害值; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerAddBuff` | 当 任意玩家 获得 状态 | x,y,z: 事件中的位置; buffid: 事件中的状态; eventobjid: 触发事件的对象; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerRemoveBuff` | 当 任意玩家 失去 状态 | x,y,z: 事件中的位置; buffid: 事件中的状态; eventobjid: 触发事件的对象; eventworldid: 事件中的星球 |
| `TriggerEvent.MobAddBuff` | 当 任意生物 获得 状态 | x,y,z: 事件中的位置; buffid: 事件中的状态; eventobjid: 触发事件的对象; eventworldid: 事件中的星球 |
| `TriggerEvent.MobRemoveBuff` | 当 任意生物 失去 状态 | x,y,z: 事件中的位置; buffid: 事件中的状态; eventobjid: 触发事件的对象; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerChangeAttr` | 当 任意玩家 的属性改变 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.MobChangeAttr` | 当 任意生物 的属性改变 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.ActorPickupActor` | 当角色举起角色 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerAttrStateChange` | 当 任意玩家权限发生改变 | x,y,z: 事件中的位置; eventobjid: 触发事件的对象 |
| `TriggerEvent.MobAttrStateChange` | 当 任意生物权限发生改变 | x,y,z: 事件中的位置; eventobjid: 触发事件的对象 |
| `TriggerEvent.PlayerMountActor` | 当任意玩家 骑乘坐骑/载具 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.MobMountActor` | 当任意生物 骑乘坐骑/载具 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.PlayerDismountActor` | 当 任意玩家 取消骑乘 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.MobDismountActor` | 当 任意生物 取消骑乘 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `TriggerEvent.MissileCreate` | 投掷物创建 | eventobjid: 触发事件的对象; itemid: 事件中的道具类型; actorid: 触发事件的生物类型; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.ProjectileHitBlock` | 当 投掷物 击中 任意方块 | eventobjid: 触发事件的对象; itemid: 事件中的道具类型; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.ProjectileHitPlayer` | 当 投掷物 击中 任意玩家 | eventobjid: 触发事件的对象; itemid: 事件中的道具类型; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.ProjectileHitMob` | 当 投掷物 击中 任意生物 | eventobjid: 触发事件的对象; itemid: 事件中的道具类型; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.ProjectileHitProj` | 当 投掷物 击中 任意投掷物 | eventobjid: 触发事件的对象; itemid: 事件中的道具类型; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.ProjectileHitItem` | 当 投掷物 击中 任意掉落物 | eventobjid: 触发事件的对象; itemid: 事件中的道具类型; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.ProjectileHitEntity` | 当 投掷物 击中 任意实体 | eventobjid: 触发事件的对象; itemid: 事件中的道具类型; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.ItemCreate` | 当掉落物创建 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; itemid: 事件中的道具类型; eventworldid: 事件中的星球 |
| `TriggerEvent.DropItemPickup` | 当 掉落物 被拾取 | eventobjid: 触发事件的对象; itemid: 事件中的道具类型; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `TriggerEvent.ItemDisappear` | 当 掉落物 消失 | eventobjid: 触发事件的对象; itemid: 事件中的道具类型; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |

