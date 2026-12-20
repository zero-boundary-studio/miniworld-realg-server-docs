# realG 补充类（管理器 / 资源 / 动作 / 地形逻辑）

本目录补充 [`../managers.md`](../managers.md) 中只列了名称的内部类。它们大多是引擎内部管理器/资源/动作/地形逻辑的底层实现，**不是 UGC 官方玩法 API**；直接调用可能改变运行时状态或写资源。

获取方式分两类：

- 有 `GetInst` 的类：`UGCGetInst("ClassName")` 返回单例。
- 没有 `GetInst` 的类：用 `UGCClassList.ClassName.instance(...)` 或 `UGCClassList.ClassName(...)`（动作/运动类）构造；`UGCGetInst` 对它们会报错。

## 管理器

| 类 | 用途 | 获取方式 | 方法数 |
| --- | --- | --- | --- |
| [`PlanetMgr`](PlanetMgr.md) | 星球运行时管理：维护星球对象、世界预制件缓存、星球进入/退出、编辑/运行模式与 Host 判断。 | `UGCGetInst("PlanetMgr")` | 39 |
| [`UnloadedChunkMutationMgr`](UnloadedChunkMutationMgr.md) | 处理未加载区块上的变更：实体生成/删除、快照/票据、区块结算与存档回放。 | `UGCGetInst("UnloadedChunkMutationMgr")` | 155 |

## 资源类

| 类 | 用途 | 获取方式 | 方法数 |
| --- | --- | --- | --- |
| [`UGCResourceServer`](UGCResourceServer.md) | 云资源下载/上传队列、资源列表查询、资源商店、授权（Auth V1/V2）与资源黑名单。 | `UGCGetInst("UGCResourceServer")` | 46 |
| [`UGCResourceServerV3`](UGCResourceServerV3.md) | V3 云资源：文件上传/进度、模型包上传与调试、云文件夹、资源移动/复制、上传限额。 | `UGCGetInst("UGCResourceServerV3")` | 47 |
| [`UGCResourceCopyTaskMgr`](UGCResourceCopyTaskMgr.md) | 资源复制计划：依赖解析、材质/特效依赖链、批量复制任务与结果。 | `UGCGetInst("UGCResourceCopyTaskMgr")` | 40 |
| [`UGCResourceFolder`](UGCResourceFolder.md) | 资源文件夹的名称列表：增删改查文件夹名。 | `UGCClassList.UGCResourceFolder.instance(resType, nameList)` | 8 |
| [`UGCResourceStatic`](UGCResourceStatic.md) | 收集/统计地图资源（UGC2/UGC3、场景节点、显示板、脚本触发器等）并生成报告。 | `UGCGetInst("UGCResourceStatic")` | 16 |
| [`UGCMapResource`](UGCMapResource.md) | 单张地图的资源集合：资源信息/文件夹/依赖、模型来源引用、存档与资源快照。 | `UGCClassList.UGCMapResource.instance(mapId, localOwid, enterType, path)` | 86 |
| [`UGCMapResourceMgr`](UGCMapResourceMgr.md) | 地图资源的加载/保存、资源读写/导入/删除、逻辑 ID 生成、资源缓存与上传上报。 | `UGCGetInst("UGCMapResourceMgr")` | 70 |
| [`UGCMapResourceUpload`](UGCMapResourceUpload.md) | 地图资源上传队列、V3 上传进度与资源列表更新。 | `UGCGetInst("UGCMapResourceUpload")` | 15 |
| [`UGCMapResourceImport`](UGCMapResourceImport.md) | 导入资源（图片/模型/音频）与选择文件/音频的界面流程。 | `UGCGetInst("UGCMapResourceImport")` | 15 |

## 动作/运动类

| 类 | 用途 | 获取方式 | 方法数 |
| --- | --- | --- | --- |
| [`ActionBase`](ActionBase.md) | 运动器动作基类：配置、开始/暂停/恢复/停止、周期回调、事件与存档。 | `UGCClassList.ActionBase(cfg, center, gameObject, transform, index, callback)` | 20 |
| [`ActionPath`](ActionPath.md) | 沿路径点移动的动作（继承 ActionBase）。 | `UGCClassList.ActionPath(cfg, center, gameObject, transform, index, callback)` | 9 |
| [`ActionCircle`](ActionCircle.md) | 绕圆心旋转的动作（继承 ActionBase）。 | `UGCClassList.ActionCircle(cfg, center, gameObject, transform, index, callback)` | 7 |
| [`ActionLine`](ActionLine.md) | 沿直线移动的动作（继承 ActionBase）。 | `UGCClassList.ActionLine(cfg, center, gameObject, transform, index, callback)` | 8 |
| [`ActionPendulum`](ActionPendulum.md) | 来回摆动的动作（继承 ActionBase）。 | `UGCClassList.ActionPendulum(cfg, center, gameObject, transform, index, callback)` | 10 |
| [`ActionScale`](ActionScale.md) | 缩放动作（继承 ActionBase）。 | `UGCClassList.ActionScale(cfg, center, gameObject, transform, index, callback)` | 9 |
| [`MotionTask`](MotionTask.md) | 运动器组件的单个运动任务：运动配置、开始/停止、存档与事件。 | `UGCClassList.MotionTask(cfg, index, motionGroup)` | 16 |

## 地形逻辑类

| 类 | 用途 | 获取方式 | 方法数 |
| --- | --- | --- | --- |
| [`TerrainLogicSubMap`](TerrainLogicSubMap.md) | 地形逻辑树中的子地图节点：房间 ID、群系、范围、边与连通性。 | `UGCClassList.TerrainLogicSubMap.instance(taskid, mapConfig)` | 3 |
| [`TerrainLogicTree`](TerrainLogicTree.md) | 地形逻辑树：根据配置/随机数创建任务节点并连接。 | `UGCClassList.TerrainLogicTree.instance()` | 7 |
| [`TerrainLogicTreeNode`](TerrainLogicTreeNode.md) | 地形逻辑树的任务节点：锁/钥匙、子地图列表、起止子地图与连通。 | `UGCClassList.TerrainLogicTreeNode.instance(config, random)` | 7 |

## 说明

- 方法列表来自源码 `function Class:Name(...)`；返回值为源码中的 `return` 表达式，未做运行时验证。
- 描述由方法名/字段名与源码调用推断；源码行号已标注，遇到语义不明的方法请直接看对应源码。
- 字段表由 `self.<字段> =` 提取；未列出的局部变量或临时表不属于字段。

