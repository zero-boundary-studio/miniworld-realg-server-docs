# realG 原生接口索引

本目录记录 realG 环境（真实 `_G`）中**服务端**可用的 UGC 服务访问入口、触发器 VM（`GameVM`）和主要管理器。

| 页面 | 内容 |
| --- | --- |
| [environment.md](environment.md) | realG 与 UGC 环境差异、全局布局、同名陷阱、代码加载 |
| [module-import.md](module-import.md) | `ServiceEnv`/`Service`/`GameVM`/`require`/`UGCGetInst` 导入方式 |
| [global-functions.md](global-functions.md) | 全局函数与辅助对象 |
| [managers.md](managers.md) | 管理器单例与常用方法 |
| [managers/README.md](managers/README.md) | 补充类：PlanetMgr、未加载区块、云/地图资源、动作/运动、地形逻辑 |
| [events.md](events.md) | 事件注册、VM 事件名对照、CurEventParam |
| [properties.md](properties.md) | 组件 `propertys`、规则属性、运行字段 |
| [GameVM/README.md](GameVM/README.md) | 触发器 VM 模块索引（37 页、869 个方法） |

UGC API（`ServiceEnv.*`）的官方页面在 [`../ugc/`](../ugc/README.md)。
