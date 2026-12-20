# 组件事件管理（UGC 环境原文）

> **说明**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。
> UGC 组件脚本通过 `self:AddEvent(ObjectEvent.XXX, handler)` 监听对象事件；realG 中的等价入口见 `realg/events.md`。

---


> 完整原文（含 CurEventParam 字段说明、过滤示例与触发脚本示例）见 [`events-component.txt`](events-component.txt)。

## 事件列表

### 玩家

| 序号 | 事件 | 说明 |
| --- | --- | --- |
| 0 | `ObjectEvent.PlayerEnterGame` | 当 此玩家 进入游戏 |
| 1 | `ObjectEvent.PlayerLeaveGame` | 当 此玩家 离开游戏 |
| 2 | `ObjectEvent.PlayerVictory` | 当 此玩家 游戏胜利 |
| 3 | `ObjectEvent.PlayerDefeat` | 当 此玩家 游戏失败 |
| 4 | `ObjectEvent.PlayerClickBlock` | 当 此玩家 点击任意方块 |
| 5 | `ObjectEvent.PlayerClickPlayer` | 当 此玩家 点击任意玩家 |
| 6 | `ObjectEvent.PlayerClickMob` | 当 此玩家 点击任意生物 |
| 7 | `ObjectEvent.PlayerClickProjectile` | 当 此玩家 点击任意投掷物 |
| 8 | `ObjectEvent.PlayerClickDropItem` | 当 此玩家 点击任意掉落物 |
| 9 | `ObjectEvent.PlayerClickEntity` | 当 此玩家 点击任意实体 |
| 10 | `ObjectEvent.PlayerInputKeyClick` | 当 此玩家 点击 按键 |
| 11 | `ObjectEvent.PlayerInputKeyDown` | 当 此玩家 按下 按键 |
| 12 | `ObjectEvent.PlayerInputKeyUp` | 当 此玩家 抬起 按键 |
| 13 | `ObjectEvent.PlayerInputKeyOnPress` | 当 此玩家 长按 按键 |
| 14 | `ObjectEvent.PlayerNewInputContent` | 此玩家发送聊天信息 |
| 15 | `ObjectEvent.ObjectMotionStateChange` | 当 此玩家进入运动状态 |
| 16 | `ObjectEvent.ObjectMotionStateChangeEnd` | 当 此玩家离开运动状态 |
| 17 | `ObjectEvent.PlayerAddItem` | 当 此玩家获得道具 |
| 18 | `ObjectEvent.PlayerUseItem` | 当 此玩家开始使用道具 |
| 19 | `ObjectEvent.PlayerChargeItemBegin` | 当 此玩家开始蓄力道具 |
| 20 | `ObjectEvent.PlayerConsumeItem` | 当 此玩家消耗道具 |
| 21 | `ObjectEvent.PlayerPickUpItem` | 当 此玩家拾取道具 |
| 22 | `ObjectEvent.PlayerChargeItemEnd` | 当 此玩家结束蓄力道具 |
| 23 | `ObjectEvent.PlayerShortcutChange` | 当 此玩家 快捷栏的 发生改变 |
| 24 | `ObjectEvent.PlayerShortcutAddItem` | 当 此玩家 快捷栏的 放入道具 |
| 25 | `ObjectEvent.PlayerShortcutRemItem` | 当 此玩家 快捷栏的 取出道具 |
| 26 | `ObjectEvent.PlayerBackPackChange` | 当 此玩家 背包栏的 发生改变 |
| 27 | `ObjectEvent.PlayerBackPackAddItem` | 当 此玩家 背包栏的 放入道具 |
| 28 | `ObjectEvent.PlayerBackPackRemItem` | 当 此玩家 背包栏的 取出道具 |
| 29 | `ObjectEvent.PlayerEquipChange` | 当 此玩家 装备栏的 发生改变 |
| 30 | `ObjectEvent.PlayerEquipAddItem` | 当 此玩家 装备栏的 放入道具 |
| 31 | `ObjectEvent.PlayerEquipRemItem` | 当 此玩家 装备栏的 取出道具 |
| 32 | `ObjectEvent.PlayerEquipOn` | 当 此玩家 穿上 装备 |
| 33 | `ObjectEvent.PlayerEquipOff` | 当 此玩家 脱下 装备 |
| 34 | `ObjectEvent.PlayerRevive` | 此玩家复活 |
| 35 | `ObjectEvent.PlayerMoveOneBlockSize` | 此玩家移动 |
| 36 | `ObjectEvent.PlayerInvateFriend` | 此玩家邀请好友 |
| 37 | `ObjectEvent.PlayerSelectShortcut` | 此玩家选中快捷栏 |

### 方块

| 序号 | 事件 | 说明 |
| --- | --- | --- |
| 0 | `ObjectEvent.BlockAdd` | 此类方块被创建 |
| 1 | `ObjectEvent.BlockClicked` | 当此类方块被被点击 |
| 2 | `ObjectEvent.BlockRemove` | 当此类方块被被破坏 |
| 3 | `ObjectEvent.BlockDigBegin` | 当此类方块被被挖掘 |
| 4 | `ObjectEvent.BlockDigEnd` | 当此类方块被被挖掘完毕 |
| 5 | `ObjectEvent.BlockDigCancel` | 当此类方块被被挖掘中断 |
| 6 | `ObjectEvent.OnInteract` | 当此类方块开关状态发生改变 |
| 7 | `ObjectEvent.BlockChangeColor` | 当此类方块颜色发生改变 |
| 8 | `ObjectEvent.BlockChangeDir` | 当此类方块方向发生改变 |
| 9 | `ObjectEvent.BlockContainerChange` | 当 储存容器 内 发生改变 |
| 10 | `ObjectEvent.BlockContainerPutIn` | 当 储存容器 内 放入道具 |
| 11 | `ObjectEvent.BlockContainerTakeOut` | 当 储存容器 内 取出道具 |

### 对象

| 序号 | 事件 | 说明 |
| --- | --- | --- |
| 0 | `ObjectEvent.OnPropertyChange` | 当对象的当前组件属性发生改变 |
| 1 | `ObjectEvent.ObjectPlayAnim` | 当此对象播放动画时 |

### 角色

| 序号 | 事件 | 说明 |
| --- | --- | --- |
| 0 | `ObjectEvent.ObjectCollideByPlayer` | 当 此角色和任意玩家 碰撞开始 |
| 1 | `ObjectEvent.ObjectCollideByMob` | 当 此角色和任意生物 碰撞开始 |
| 2 | `ObjectEvent.ObjectCollideByMissile` | 当 此角色和任意投掷物 碰撞开始 |
| 3 | `ObjectEvent.ObjectCollideByDropItem` | 当 此角色和任意掉落物 碰撞开始 |
| 4 | `ObjectEvent.ObjectCollideByEntity` | 当 此角色和任意实体 碰撞开始 |
| 5 | `ObjectEvent.ObjectCollideByAreaObj` | 当 此角色和任意区域 碰撞开始 |
| 6 | `ObjectEvent.ObjectBeClick` | 此角色被玩家点击 |
| 7 | `ObjectEvent.ObjectBeHurt` | 当 此角色 受到伤害 |
| 8 | `ObjectEvent.ObjectDie` | 当 此角色 被击败 |
| 9 | `ObjectEvent.ObjectAttack` | 当 此角色开始攻击 |
| 10 | `ObjectEvent.ObjectAttackHit` | 当 此角色攻击命中 |
| 11 | `ObjectEvent.ObjectDefeat` | 当 此角色击败目标 |
| 12 | `ObjectEvent.ObjectDamage` | 当 此角色造成伤害 |
| 13 | `ObjectEvent.ObjectAddBuff` | 当 此角色获得 状态 |
| 14 | `ObjectEvent.ObjectRemoveBuff` | 当 此角色失去 状态 |
| 15 | `ObjectEvent.ObjectAttrStateChange` | 当此角色权限改变 |
| 16 | `ObjectEvent.ObjectChangeAttr` | 当此角色属性改变 |
| 17 | `ObjectEvent.ObjectMountActor` | 此角色骑乘 |
| 18 | `ObjectEvent.ObjectDismountActor` | 此角色取消骑乘 |

## 事件参数详情

| 事件 | 说明 | 参数 |
| --- | --- | --- |
| `ObjectEvent.PlayerEnterGame` | 当 此玩家 进入游戏 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `ObjectEvent.PlayerLeaveGame` | 当 此玩家 离开游戏 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `ObjectEvent.PlayerVictory` | 当 此玩家 游戏胜利 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `ObjectEvent.PlayerDefeat` | 当 此玩家 游戏失败 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `ObjectEvent.PlayerClickBlock` | 当 此玩家 点击任意方块 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; blockid: 事件中的方块类型; eventworldid: 事件中的星球 |
| `ObjectEvent.PlayerClickPlayer` | 当 此玩家 点击任意玩家 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; blockid: 事件中的方块类型; eventworldid: 事件中的星球 |
| `ObjectEvent.PlayerClickMob` | 当 此玩家 点击任意生物 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; blockid: 事件中的方块类型; eventworldid: 事件中的星球 |
| `ObjectEvent.PlayerClickProjectile` | 当 此玩家 点击任意投掷物 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; blockid: 事件中的方块类型; eventworldid: 事件中的星球 |
| `ObjectEvent.PlayerClickDropItem` | 当 此玩家 点击任意掉落物 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; blockid: 事件中的方块类型; eventworldid: 事件中的星球 |
| `ObjectEvent.PlayerClickEntity` | 当 此玩家 点击任意实体 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; blockid: 事件中的方块类型; eventworldid: 事件中的星球 |
| `ObjectEvent.PlayerInputKeyClick` | 当 此玩家 点击 按键 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; eventworldid: 事件中的星球; vkey: 按键 |
| `ObjectEvent.PlayerInputKeyDown` | 当 此玩家 按下 按键 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; eventworldid: 事件中的星球; vkey: 按键 |
| `ObjectEvent.PlayerInputKeyUp` | 当 此玩家 抬起 按键 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; eventworldid: 事件中的星球; vkey: 按键 |
| `ObjectEvent.PlayerInputKeyOnPress` | 当 此玩家 长按 按键 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; eventworldid: 事件中的星球; vkey: 按键 |
| `ObjectEvent.PlayerNewInputContent` | 此玩家发送聊天信息 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; content: 事件中的字符串; eventworldid: 事件中的星球 |
| `ObjectEvent.ObjectMotionStateChange` | 此玩家进入运动状态 | x,y,z: 事件中的位置; eventobjid: 触发事件的对象 |
| `ObjectEvent.ObjectMotionStateChangeEnd` | 当 此玩家离开运动状态 | x,y,z: 事件中的位置; eventobjid: 触发事件的对象 |
| `ObjectEvent.PlayerAddItem` | 当 此玩家获得道具 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; itemid: 事件中的道具类型; itemnum: 事件中的道具数量 |
| `ObjectEvent.PlayerUseItem` | 当 此玩家开始使用道具 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; itemid: 事件中的道具类型; itemnum: 事件中的道具数量 |
| `ObjectEvent.PlayerChargeItemBegin` | 当 此玩家开始蓄力道具 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; itemid: 事件中的道具类型; itemnum: 事件中的道具数量 |
| `ObjectEvent.PlayerConsumeItem` | 当 此玩家消耗道具 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; itemid: 事件中的道具类型; itemnum: 事件中的道具数量 |
| `ObjectEvent.PlayerPickUpItem` | 当 此玩家拾取道具 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; itemid: 事件中的道具类型; itemnum: 事件中的道具数量 |
| `ObjectEvent.PlayerChargeItemEnd` | 当 此玩家结束蓄力道具 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; itemid: 事件中的道具类型; itemnum: 事件中的道具数量 |
| `ObjectEvent.PlayerShortcutChange` | 当 此玩家 快捷栏的 发生改变 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; itemid: 事件中的道具类型; shortix: 事件中玩家选中的快捷栏; itemnum: 事件中的道具数量; itemix: 事件中的装备栏; eventworldid: 事件中的星球 |
| `ObjectEvent.PlayerShortcutAddItem` | 当 此玩家 快捷栏的 放入道具 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; itemid: 事件中的道具类型; shortix: 事件中玩家选中的快捷栏; itemnum: 事件中的道具数量; itemix: 事件中的装备栏; eventworldid: 事件中的星球 |
| `ObjectEvent.PlayerShortcutRemItem` | 当 此玩家 快捷栏的 取出道具 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; itemid: 事件中的道具类型; shortix: 事件中玩家选中的快捷栏; itemnum: 事件中的道具数量; itemix: 事件中的装备栏; eventworldid: 事件中的星球 |
| `ObjectEvent.PlayerBackPackChange` | 当 此玩家 背包栏的 发生改变 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; itemid: 事件中的道具类型; shortix: 事件中玩家选中的快捷栏; itemnum: 事件中的道具数量; itemix: 事件中的装备栏; eventworldid: 事件中的星球 |
| `ObjectEvent.PlayerBackPackAddItem` | 当 此玩家 背包栏的 放入道具 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; itemid: 事件中的道具类型; shortix: 事件中玩家选中的快捷栏; itemnum: 事件中的道具数量; itemix: 事件中的装备栏; eventworldid: 事件中的星球 |
| `ObjectEvent.PlayerBackPackRemItem` | 当 此玩家 背包栏的 取出道具 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; itemid: 事件中的道具类型; shortix: 事件中玩家选中的快捷栏; itemnum: 事件中的道具数量; itemix: 事件中的装备栏; eventworldid: 事件中的星球 |
| `ObjectEvent.PlayerEquipChange` | 当 此玩家 装备栏的 发生改变 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; itemid: 事件中的道具类型; shortix: 事件中玩家选中的快捷栏; itemnum: 事件中的道具数量; itemix: 事件中的装备栏; eventworldid: 事件中的星球 |
| `ObjectEvent.PlayerEquipAddItem` | 当 此玩家 装备栏的 放入道具 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; itemid: 事件中的道具类型; shortix: 事件中玩家选中的快捷栏; itemnum: 事件中的道具数量; itemix: 事件中的装备栏; eventworldid: 事件中的星球 |
| `ObjectEvent.PlayerEquipRemItem` | 当 此玩家 装备栏的 取出道具 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; itemid: 事件中的道具类型; shortix: 事件中玩家选中的快捷栏; itemnum: 事件中的道具数量; itemix: 事件中的装备栏; eventworldid: 事件中的星球 |
| `ObjectEvent.PlayerEquipOn` | 当 此玩家 穿上 装备 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; itemid: 事件中的道具类型; itemix: 事件中的装备栏; eventworldid: 事件中的星球 |
| `ObjectEvent.PlayerEquipOff` | 当 此玩家 脱下 装备 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; itemid: 事件中的道具类型; itemix: 事件中的装备栏; eventworldid: 事件中的星球 |
| `ObjectEvent.PlayerRevive` | 此玩家复活 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `ObjectEvent.PlayerMoveOneBlockSize` | 此玩家移动 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `ObjectEvent.PlayerInvateFriend` | 此玩家邀请好友 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; eventworldid: 事件中的星球 |
| `ObjectEvent.PlayerSelectShortcut` | 此玩家选中快捷栏 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; itemid: 事件中的道具类型; shortix: 事件中玩家选中的快捷栏; itemnum: 事件中的道具数量; eventworldid: 事件中的星球 |
| `ObjectEvent.BlockAdd` | 此类方块被创建 | x,y,z: 事件中的位置; blockid: 事件中的方块类型; eventobjid: 触发事件的对象; eventworldid: 事件中的星球 |
| `ObjectEvent.BlockClicked` | 当此类方块被被点击 | x,y,z: 事件中的位置; blockid: 事件中的方块类型; eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; eventworldid: 事件中的星球 |
| `ObjectEvent.BlockRemove` | 当此类方块被被破坏 | x,y,z: 事件中的位置; blockid: 事件中的方块类型; eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; eventworldid: 事件中的星球 |
| `ObjectEvent.BlockDigBegin` | 当此类方块被被挖掘 | x,y,z: 事件中的位置; blockid: 事件中的方块类型; eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; eventworldid: 事件中的星球 |
| `ObjectEvent.BlockDigEnd` | 当此类方块被被挖掘完毕 | x,y,z: 事件中的位置; blockid: 事件中的方块类型; eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; eventworldid: 事件中的星球 |
| `ObjectEvent.BlockDigCancel` | 当此类方块被被挖掘中断 | x,y,z: 事件中的位置; blockid: 事件中的方块类型; eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; eventworldid: 事件中的星球 |
| `ObjectEvent.OnInteract` | 当此类方块开关状态发生改变 | x,y,z: 事件中的位置; blockid: 事件中的方块类型; eventworldid: 事件中的星球 |
| `ObjectEvent.BlockChangeColor` | 当此类方块颜色发生改变 | x,y,z: 事件中的位置; blockid: 事件中的方块类型; eventworldid: 事件中的星球 |
| `ObjectEvent.BlockChangeDir` | 当此类方块方向发生改变 | x,y,z: 事件中的位置; blockid: 事件中的方块类型; eventworldid: 事件中的星球 |
| `ObjectEvent.BlockContainerChange` | 当 储存容器 内 发生改变 | x,y,z: 事件中的位置; blockid: 事件中的方块类型; itemid: 事件中的道具类型; eventworldid: 事件中的星球 |
| `ObjectEvent.BlockContainerPutIn` | 当 储存容器 内 放入道具 | x,y,z: 事件中的位置; blockid: 事件中的方块类型; itemid: 事件中的道具类型; eventworldid: 事件中的星球 |
| `ObjectEvent.BlockContainerTakeOut` | 当 储存容器 内 取出道具 | x,y,z: 事件中的位置; blockid: 事件中的方块类型; itemid: 事件中的道具类型; eventworldid: 事件中的星球 |
| `ObjectEvent.OnPropertyChange` | 当对象的当前组件属性发生改变 | 无 |
| `ObjectEvent.ObjectPlayAnim` | 当此对象播放动画时 | eventobjid: 触发事件的对象; actorid: 触发事件的生物类型; x,y,z: 事件中的位置 |
| `ObjectEvent.ObjectCollideByPlayer` | 当 此角色和任意玩家 碰撞开始 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; eventworldid: 事件中的星球 |
| `ObjectEvent.ObjectCollideByMob` | 当 此角色和任意生物 碰撞开始 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; eventworldid: 事件中的星球 |
| `ObjectEvent.ObjectCollideByMissile` | 当 此角色和任意投掷物 碰撞开始 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; eventworldid: 事件中的星球 |
| `ObjectEvent.ObjectCollideByDropItem` | 当 此角色和任意掉落物 碰撞开始 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; eventworldid: 事件中的星球 |
| `ObjectEvent.ObjectCollideByEntity` | 当 此角色和任意实体 碰撞开始 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; eventworldid: 事件中的星球 |
| `ObjectEvent.ObjectCollideByAreaObj` | 当 此角色和任意区域 碰撞开始 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; eventworldid: 事件中的星球 |
| `ObjectEvent.ObjectBeClick` | 此角色被玩家点击 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; eventworldid: 事件中的星球 |
| `ObjectEvent.ObjectBeHurt` | 当 此角色 受到伤害 | x,y,z: 事件中的位置; eventobjid: 触发事件的对象; toobjid: 事件中的目标对象; actorid: 触发事件的生物类型; eventworldid: 事件中的星球 |
| `ObjectEvent.ObjectDie` | 当 此角色 被击败 | x,y,z: 事件中的位置; eventobjid: 触发事件的对象; toobjid: 事件中的目标对象; actorid: 触发事件的生物类型; eventworldid: 事件中的星球 |
| `ObjectEvent.ObjectAttack` | 当 此角色开始攻击 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; hurtlv: 事件中的伤害值; eventworldid: 事件中的星球 |
| `ObjectEvent.ObjectAttackHit` | 当 此角色攻击命中 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; hurtlv: 事件中的伤害值; eventworldid: 事件中的星球 |
| `ObjectEvent.ObjectDefeat` | 当 此角色击败目标 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; hurtlv: 事件中的伤害值; eventworldid: 事件中的星球 |
| `ObjectEvent.ObjectDamage` | 当 此角色造成伤害 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; hurtlv: 事件中的伤害值; eventworldid: 事件中的星球 |
| `ObjectEvent.ObjectAddBuff` | 当 此角色获得 状态 | x,y,z: 事件中的位置; buffid: 事件中的状态; eventobjid: 触发事件的对象; eventworldid: 事件中的星球 |
| `ObjectEvent.ObjectRemoveBuff` | 当 此角色失去 状态 | x,y,z: 事件中的位置; buffid: 事件中的状态; eventobjid: 触发事件的对象; eventworldid: 事件中的星球 |
| `ObjectEvent.ObjectAttrStateChange` | 当此角色权限改变 | x,y,z: 事件中的位置; eventobjid: 触发事件的对象 |
| `ObjectEvent.ObjectChangeAttr` | 当此角色属性改变 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; eventworldid: 事件中的星球 |
| `ObjectEvent.ObjectMountActor` | 此角色骑乘 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |
| `ObjectEvent.ObjectDismountActor` | 此角色取消骑乘 | eventobjid: 触发事件的对象; x,y,z: 事件中的位置; toobjid: 事件中的目标对象; targetactorid: 事件中的目标生物类型; eventworldid: 事件中的星球 |

