# UGC 3.0 realG 环境服务端文档

本目录文档描述 **在 realG 环境（游戏真实 `_G`）里写 UGC 3.0 服务端/主机端脚本** 所需的模块导入方式、接口、属性、事件与代码示例。

## 先读哪一页

1. [`realg/environment.md`](realg/environment.md) — realG 与 UGC 环境的差异、同名陷阱、运行/加载方式。
2. [`realg/module-import.md`](realg/module-import.md) — `ServiceEnv`、`Service`、`GameVM`、`require`、`UGCGetInst` 怎么用。
3. [`realg/global-functions.md`](realg/global-functions.md) — 全局函数/辅助对象。
4. [`realg/GameVM/README.md`](realg/GameVM/README.md) — 触发器 VM 37 个模块、869 个方法的索引。
5. [`realg/events.md`](realg/events.md) — 事件注册、VM 事件名对照表、参数。
6. [`realg/managers.md`](realg/managers.md) — `UGCGetInst` 管理器与常用方法。
7. [`realg/properties.md`](realg/properties.md) — 组件 `propertys` 与 realG 属性/字段。
8. [`realg/managers/README.md`](realg/managers/README.md) — 补充类：PlanetMgr、未加载区块、云/地图资源、动作/运动、地形逻辑。
9. [`ugc/README.md`](ugc/README.md) — UGC API（官方文档照搬）与 realG 调用前缀对照。

## 两种环境一句话区分

- **UGC 环境**（`miniworld_lua_exec env="default"`）：API大全 描述的环境；`Actor`、`Player`、`World`、`Chat` 等直接可用。
- **realG 环境**（`env="realG"`）：游戏真实全局；UGC API 走 `ServiceEnv.*` / `Service.*`，触发器 VM 走 `GameVM.*`。

```lua
-- realG：获取主机玩家位置
local host = ServiceEnv.Player:GetHostUin()
local ret, x, y, z = GameVM.Actor:getPosition(host)
if ret == ErrorCode.OK then
    print(x, y, z)
end
```

## 目录结构

```text
ugc3-realg-server-docs/
├─ README.md
├─ realg/
│  ├─ environment.md / module-import.md / global-functions.md
│  ├─ managers.md / events.md / properties.md
│  ├─ managers/  (补充类：PlanetMgr、未加载区块、云/地图资源、动作/运动、地形逻辑)
│  └─ GameVM/  (README + 37 个模块页)
└─ ugc/
   ├─ README.md
   ├─ modules/  (36 个官方服务模块页，照搬)
   ├─ events-trigger.md / events-component.md / events-*.txt
   ├─ global-functions.md / component-functions.md / component-properties.md
   ├─ component-lifecycle.md / component-propertys-guide.md
   ├─ enums.md / hidden-functions.md / trigger-script-interaction.md
   ├─ api-quick-reference.txt / official-wiki-3.0.txt
   └─ ...
```

## 生成与来源

- realG 的全局清单、`Service`/`ServiceEnv`/`GameVM`/管理器结构来自 `_G_dump.lua`（2026-12-18 生成）和当前游戏进程的实测。
- GameVM 方法来自 `script/luascript/ugc/logic/api/*.lua`、`GameVmSupportEvent.lua`、`GameVmListenMgr.lua`、`Trigger.lua`、`GameVMThreadpool.lua`；方法说明优先取 `GameVmApiConfig.lua` 的中文 SS 接口描述，其次取 UGC 官方文档，最后按命名推断。
- UGC API 服务模块页（`ugc/modules/*.md`）来自《迷你世界API大全 v1.2》（UGC 3.0 环境），只加了 realG 调用前缀横幅，正文照搬；事件/全局函数/组件函数页由官方 Wiki 原文整理，原始文本保留在 `ugc/*.txt` 与 `ugc/official-wiki-3.0.txt`。
- 生成脚本在 `tools/`；重新生成：`python tools/parse_extra_classes.py && python tools/gen_extra_managers.py`（补充类），或 `python tools/gen_ugc.py && python tools/gen_gamem.py && python tools/gen_realg.py`（主体文档）。

