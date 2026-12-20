# GameEffect 游戏特效接口

> **realG 环境调用方式**：本页为《迷你世界API大全 v1.2》中 UGC 3.0 环境官方文档的原文照搬。
> 在 realG 中，请把调用前缀 `GameEffect:` 替换为 `ServiceEnv.GameEffect:`（推荐，带框架包装与限频/日志）；也可用未包装的 `Service.GameEffect:`。
> 方法签名末尾的参数列表、返回值、说明与示例均保持官方 UGC 环境写法，参数语义不变。

---


> 本页方法**签名以 3.0 引擎源码 `services/GameEffect.lua` 为准**；**说明优先采用官方 Wiki**，官方未收录的接口由源码推断生成。
> **调用前缀**：`GameEffect` （即源码中的 `local GameEffect = {}` 类）。
> 说明来源约定：标注「（来源：官方 Wiki）」的为官方文档原文；标注「由源码推断」的为基于引擎源码的推断，请以游戏内实际表现为准。

本类共提取 **5** 个公开方法（其中 **0** 个有官方 Wiki 说明）。

> API 可用性（DevApiCfg）：可调用 **0** ｜ 🔒 仅 services **5** ｜ 🚫 未登记 **0**。
> 调用限制（DevApiCfg）：🔐 白名单 **0** ｜ ⏱ 限频 **0** ｜ 🔁 同步参数/重发 **0**（逐条写在每个接口的「调用限制」里）。
> 标记说明：**无标记** = 登记于 `devServices`，组件脚本可直接调用；🔒 = 仅在 `services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）；🚫 = `services` / `devServices` 均未登记；🔐 = 带 `[DevApiRType.WhiteList]` 白名单限制（需命中白名单才可调用）；⏱ = 带 `TimeLimit` / `Uin_TimeLimit` 限频。标记可叠加，如 `🔒🔐`、`🔐⏱`。

## 方法列表

| 方法 | 简介 |
| --- | --- |
| [ClosePsychedelicVision](#closepsychedelicvision) 🔒 | 💡 关闭指定玩家的迷幻视觉效果（token 为开启时返回的凭据） |
| [CloseScreenEffect](#closescreeneffect) 🔒 | 💡 关闭屏幕特效 |
| [ShowPsychedelicVision](#showpsychedelicvision) 🔒 | 💡 为指定玩家显示迷幻视觉效果（content 为效果配置表） |
| [ShowScreenEffect](#showscreeneffect) 🔒 | 💡 显示屏幕特效 |
| [ApplyPsychedelicVisionClient](#applypsychedelicvisionclient) 🔒 | 💡 在本地客户端应用迷幻视觉效果 |

## 详细接口

## ClosePsychedelicVision [​](#closepsychedelicvision)

`GameEffect:ClosePsychedelicVision(uin, token)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - token: [**`any`**](../enums.md#lua_type) 开启迷幻视觉时使用的凭据(token)，需与当前效果一致才会关闭

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  关闭指定玩家的迷幻视觉效果（token 为开启时返回的凭据）。token 与当前效果不一致时忽略；关闭时还原后处理与相机视野。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 关闭指定玩家的迷幻视觉效果（token 为开启时返回的凭据）
    local result = GameEffect:ClosePsychedelicVision(Player:GetHostUin(), 1)
    print(result)
```

**说明**

关闭指定玩家的迷幻视觉效果。以 `token` 与当前效果的 token 比对，一致才关闭（不一致则忽略）；关闭时还原后处理设置并恢复相机视野。

```lua
GameEffect:ClosePsychedelicVision(Player:GetHostUin(), token)  -- token 须与开启时一致
```

> ⚠️ 未登记于 DevApiCfg；`WorldMgr` 不可用时返回 false。


## CloseScreenEffect [​](#closescreeneffect)

`GameEffect:CloseScreenEffect(uin)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  关闭屏幕特效。本机玩家本地重置屏幕特效，其余玩家经 SandboxLuaMsg 下发客户端关闭。WorldMgr 不可用时返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 关闭屏幕特效
    local result = GameEffect:CloseScreenEffect(Player:GetHostUin())
    print(result)
```

**说明**

关闭屏幕特效。本机玩家本地重置，其余玩家经 `SandboxLuaMsg` 下发客户端关闭。

```lua
GameEffect:CloseScreenEffect(Player:GetHostUin())
```

> ⚠️ 未登记于 DevApiCfg；`WorldMgr` 不可用时返回 false。


## ShowPsychedelicVision [​](#showpsychedelicvision)

`GameEffect:ShowPsychedelicVision(uin, content)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - content: [**`table`**](../enums.md#lua_type) 效果配置表（字段同 ApplyPsychedelicVisionClient）

- 参数结构说明：

  **`content`**

  `content` 字段与 `ApplyPsychedelicVisionClient` 完全一致（`uin` / `isshow` 由本方法自动补全）：

  | 字段 | 类型 | 说明 |
  | --- | --- | --- |
  | `waveIntensity` | number | 波动强度（0~100），核心开关量 |
  | `gainR` / `gainG` / `gainB` | number | 调色增益 |
  | `contrast` / `saturation` | number | 对比度 / 饱和度 |
  | `bloomIntensity` / `exposureIntensity` | number | 泛光 / 曝光强度 |
  | `vignetteIntensity` | number | 暗角强度（0~1） |
  | `screenEffectType` / `screenEffectSpeed` | number | 屏幕特效类型 / 递增速度 |
  | `useScreenEffect` / `usePostProcess` | boolean | 两个子效果开关 |
  | `token` | any | 关闭凭据 |

  ```lua
  GameEffect:ShowPsychedelicVision(Player:GetHostUin(), { waveIntensity = 80, token = 1 })
  GameEffect:ClosePsychedelicVision(Player:GetHostUin(), 1)
  ```

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  为指定玩家显示迷幻视觉效果（content 为效果配置表）。本机玩家直接本地应用，其他玩家经 SandboxLuaMsg 下发客户端；WorldMgr 不可用时返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
local playerid = Player:GetHostUin()

-- token 用于配对关闭；waveIntensity 为波动强度（0~100）
GameEffect:ShowPsychedelicVision(playerid, {
    waveIntensity = 80,
    gainR = 255, gainG = 120, gainB = 255,
    contrast = 70, saturation = 90,
    bloomIntensity = 8, exposureIntensity = 60,
    vignetteIntensity = 0.45,
    screenEffectType = 3, screenEffectSpeed = 0.04,
    token = 1,
})

-- 结束效果（凭据需与开启时一致）
GameEffect:ClosePsychedelicVision(playerid, 1)
```

**说明**

为指定玩家显示迷幻视觉效果。本机玩家（拥有 UI 控制权）直接本地应用，其他玩家经 `SandboxLuaMsg` 下发客户端；内部会补 `uin`、`isshow=true`。

```lua
GameEffect:ShowPsychedelicVision(Player:GetHostUin(), { waveIntensity = 80 })
```

> ⚠️ 未登记于 DevApiCfg；`WorldMgr` 不可用时返回 false。


## ShowScreenEffect [​](#showscreeneffect)

`GameEffect:ShowScreenEffect(uin, ctype, isloop, incspeed)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - uin: [**`number`**](../enums.md#lua_type) 玩家Uin
  - ctype: [**`number`**](../enums.md#lua_type) 屏幕特效类型 ID
  - isloop: [**`boolean`**](../enums.md#lua_type) 开关/是否(默认false)
  - incspeed: [**`number`**](../enums.md#lua_type) 递增速度（默认约 0.04）

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  显示屏幕特效。ctype 为特效类型、isloop 是否循环、incspeed 递增速度；本机玩家本地显示，其余下发客户端。WorldMgr 不可用时返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
    -- 显示屏幕特效
    local result = GameEffect:ShowScreenEffect(Player:GetHostUin(), 3, true, 0.04)
    print(result)
```

**说明**

显示屏幕特效。本机玩家本地显示，其余玩家经 `SandboxLuaMsg` 下发客户端。

**参数说明**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `uin` | number | 目标玩家 Uin |
| `ctype` | number | 屏幕特效类型 ID |
| `isloop` | boolean | 是否循环播放 |
| `incspeed` | number | 递增速度（默认约 0.04） |

```lua
GameEffect:ShowScreenEffect(Player:GetHostUin(), 3, true, 0.04)
```

> ⚠️ 未登记于 DevApiCfg；`WorldMgr` 不可用时返回 false。


## ApplyPsychedelicVisionClient [​](#applypsychedelicvisionclient)

`GameEffect:ApplyPsychedelicVisionClient(content)`

- **API 信息**：🔒 仅登记于 `DevApiCfg.services`（未进入 devServices，ScriptSrc=3的组件脚本不可调用，ScriptSrc=1且归属于模组的组件脚本可调用）

- 参数及类型：
  - content: [**`table`**](../enums.md#lua_type) 迷幻视觉配置表（isshow、token、useScreenEffect、screenEffectType、screenEffectSpeed、usePostProcess、gainR/gainG/gainB、contrast、saturation、bloomIntensity、exposureIntensity、vignetteIntensity、waveIntensity 等）

- 参数结构说明：

  **`content`**

  `content` 为迷幻视觉配置表：

  | 字段 | 类型 | 默认 | 说明 |
  | --- | --- | --- | --- |
  | `isshow` | boolean | `true` | `false` 表示关闭效果 |
  | `token` | any | `nil` | 关闭凭据，需与开启时一致才会关闭 |
  | `uin` | number | `nil` | 目标玩家（带相机波动时使用） |
  | `useScreenEffect` | boolean | `true` | 是否叠加屏幕特效 |
  | `screenEffectType` | number | `3` | 屏幕特效类型 ID |
  | `screenEffectSpeed` | number | `0.04` | 屏幕特效递增速度 |
  | `usePostProcess` | boolean | `true` | 是否启用后处理调色 |
  | `gainR` / `gainG` / `gainB` | number | `255/120/255` | 调色增益（0~255） |
  | `contrast` | number | `70` | 对比度 |
  | `saturation` | number | `90` | 饱和度 |
  | `bloomIntensity` | number | `8` | 泛光强度 |
  | `exposureIntensity` | number | `60` | 曝光强度 |
  | `vignetteIntensity` | number | `0.45` | 暗角强度（0~1） |
  | `waveIntensity` | number | `0` | 波动强度（0~100），`0` 表示不波动 |

  ```lua
  GameEffect:ApplyPsychedelicVisionClient({
      isshow = true,
      waveIntensity = 60,
      vignetteIntensity = 0.4,
      token = 1,
  })
  ```

- 返回值及类型：
  - result: [**`boolean`**](../enums.md#lua_type) 返回操作结果（true 表示成功，false 表示失败）

- 该方法的其他说明：
  在本地客户端应用迷幻视觉效果。按 content 同时启用屏幕特效、后处理调色（增益/对比/饱和/泛光/曝光/暗角）与波浪动画，并记录当前后处理以便还原。content 为空返回 false。
  *（说明来源：源码推断，官方 Wiki 未单独收录此方法）*

- 具体使用案例如下：

```lua
-- 客户端本地应用（仅本机生效）
GameEffect:ApplyPsychedelicVisionClient({
    isshow = true,
    waveIntensity = 60,
    token = 1,
})

-- 关闭：isshow = false
GameEffect:ApplyPsychedelicVisionClient({ isshow = false, token = 1 })
```

**说明**

在客户端应用迷幻视觉效果：按 `content` 同时启用三部分——屏幕特效（`useScreenEffect`）、后处理调色（`usePostProcess`：增益/对比/饱和/泛光/曝光/暗角）与波浪动画（`waveIntensity` 驱动增益/泛光/对比/饱和/暗角及相机 FOV 波动）。首次启用会记录当前后处理设置，以便关闭时还原。

**参数说明**

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `content` | table | 效果配置表：`isshow`、`token`、`useScreenEffect`、`screenEffectType`、`screenEffectSpeed`、`usePostProcess`、`gainR`/`gainG`/`gainB`、`contrast`、`saturation`、`bloomIntensity`、`exposureIntensity`、`vignetteIntensity`、`waveIntensity` |

```lua
GameEffect:ApplyPsychedelicVisionClient({
    isshow = true, token = 1,
    useScreenEffect = true, usePostProcess = true,
    waveIntensity = 60, gainR = 255, gainG = 120, gainB = 255,
})
GameEffect:ApplyPsychedelicVisionClient({ isshow = false, token = 1 })  -- 关闭并还原
```

> ⚠️ 未登记于 DevApiCfg；`content` 为空返回 false；仅在客户端（本机）生效。
