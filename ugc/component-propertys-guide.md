> **链接说明**：本页为官方原文照搬。文中指向 `component_*.md`、`trigger/*.md`、`services/*.md`、`componentattr.md` 等的链接，是官方 Wiki 的组件/服务/属性页面；本资料包未包含这些文件（服务模块页面在 `modules/` 下）。

# 组件属性（Component Attributes）

> 组件属性就是组件面板里那些可配置的字段：**声明在一张 `propertys` 表里**，编辑器据此生成控件，脚本里用 `self.属性名` 直接读写。
>
> 本页对标官方 Wiki [《组件属性》](https://dev-wiki.mini1.cn/ugc-wiki/introduction/componentattr.html)，并在其基础上补齐了引擎实际支持的全部类型、每种类型可用的 `style` 控件、`customDef` 扩展写法，以及 `Mini.*` 上脚本能调的公开函数——数据由 3.0 引擎源码（**241** 个组件、**1353** 条属性声明）自动汇总。

**本页内容**

- [一、属性的声明](#attr-decl)
- [二、属性类型](#attr-types)
- [三、属性函数](#attr-funcs)
- [四、跨组件读写属性](#attr-access)
- [五、常见问题](#attr-faq)
- [六、附：官方 Wiki 未描述的字段](#attr-extra)

## 一、属性的声明 {#attr-decl}

三步：**建一张组件表** → **写 `组件表.propertys`** → **脚本里 `self.属性名` 读写**。

### 1.1 一个真实 mod 脚本的写法 {#attr-decl-sample}

下面节选自一个真实 mod 脚本（组件设置界面），保留了原写法：

```lua
local ToolGui = {}                     -- ① 组件表：普通 table 就行

-- ② 需要下拉/分段控件时，先用 Mini.Enum 定义枚举（返回值就是枚举表）
local itemKind = Mini.Enum({
    Input  = { value = 1, displayName = "输入", sort = 1 },
    Button = { value = 2, displayName = "按钮", sort = 2 },
})

local deviceType = Mini.Enum({
    all    = { value = 1, displayName = "双端",   sort = 1 },
    pc     = { value = 2, displayName = "电脑端", sort = 2 },
    mobile = { value = 3, displayName = "手机端", sort = 3 },
})

-- ③ 属性表：key 就是属性名，也是脚本里的 self.属性名
ToolGui.propertys = {
    title = {
        type = Mini.String,            -- 类型
        default = "设置",              -- 默认值
        displayName = "项目标题",      -- 编辑器里显示的名字
        sort = 1,                      -- 排序
        multiLine = false,             -- 是否多行
        maxLength = 4,                 -- 最多 4 个字
    },
    image = {
        type = Mini.Picture,
        default = "0_22034",
        displayName = "项目图标",
        sort = 2,
    },
    Sort = {
        type = Mini.Array,             -- 数组
        itemType = Mini.CustomData,    -- 元素是结构体
        displayName = "分类",
        customDisplayName = "分类",    -- 列表里显示「分类1」「分类2」…
        hideSize = true,               -- 不显示条目数
        sort = 3,
        customDef = {                  -- 结构体的字段
            name = { type = Mini.String, default = "分类", displayName = "分类项名称",
                     sort = 1, maxLength = 4 },
            device = { type = deviceType, default = deviceType.all,
                       displayName = "显示设备", sort = 2 },
            func = {
                type = Mini.Array,     -- 结构体里再套一个数组
                itemType = Mini.CustomData,
                displayName = "功能",
                hideSize = true,
                customDef = {
                    types = { type = itemKind, default = itemKind.Button,
                              displayName = "类型", sort = 1 },
                    txt   = { type = Mini.String, maxLength = 4, displayName = "文本", sort = 2 },
                },
            },
        },
    },
}

-- ④ 生命周期：拿子组件、注册事件
function ToolGui:ImportCmp()
    SetFunc = self:GetComponent("c766566067973034406676003")
end

function ToolGui:RegisterEvent()
    self:AddTriggerEvent(TriggerEvent.UIShow, function (obj, e)
        local p = e.eventobjid
        CustomUI:SetText(p, ui, ele.Title, self.title)     -- 读属性
        CustomUI:SetTexture(p, ui, ele.TitleImage, self.image)
    end)
end

function ToolGui:OnStart()
    self:ImportCmp()
    self:RegisterEvent()
end

return ToolGui
```

!!! note "这是节选"
    `ui` / `ele` / `CustomUI` / `SetFunc` 是原脚本里另外定义的东西；这里只保留与属性声明、读取相关的部分。

### 1.2 脚本里怎么读 {#attr-decl-read}

```lua
-- 普通属性：直接当字段读
local title = self.title
local icon  = self.image

-- 数组属性：下标从 1 开始，也可以用 ipairs
for i = 1, #self.Sort do
    local s = self.Sort[i]
    print(s.name, s.device)
end

for _, s in ipairs(self.Sort) do
    for _, f in ipairs(s.func) do          -- 结构体里的数组同理
        print(f.types == itemKind.Button, f.txt)
    end
end

-- 枚举比较：用枚举常量，别用裸数字
if s.device == deviceType.mobile then
    -- …
end
```

!!! warning "数组 / 结构体是 userdata，不是普通 table"
    - 可以：`#arr`、`arr[i]`（从 1 开始）、`ipairs(arr)`、`arr:Size()`、`arr:GetAllValue()`、`struct.字段名`
    - 不要：`pairs(arr)`（userdata 没有可遍历的键表）；判断「有没有值」用 `if self.Sort and self.Sort.GetItemType then`
    - 完整的函数清单见 [三、属性函数](#attr-funcs)。

### 1.3 属性声明里能写的键 {#attr-decl-fields}

下面是**所有类型通用**的字段；只对某一种类型有意义的字段（`maxLength`、`customDef`、`itemType`、`checkListDef` …）写在 [二、属性类型](#attr-types) 对应类型的小节里。

| 字段 | 分类 | 作用 | 说明 |
| --- | --- | --- | --- |
| `type` | 必填 | 属性类型，取值是 `Mini.*`，或一个 `Mini.Enum({...})` 枚举表 | 决定控件与值域 |
| `default` | 常用 | 默认值，类型必须与 `type` 匹配（Vec3 写 `Mini.Vec3(...)`、枚举写 `枚举.KEY`、结构体不写） | 不写时由引擎按类型兜底 |
| `displayName` | 常用 | 编辑器里显示的名字；官方组件用 `UGCTools.GetS(文案id)` 取多语言文案 | 缺省用属性名 |
| `sort` | 常用 | 编辑器里的排序，越小越靠前 | 建议从 1 递增 |
| `tips` | 常用 | 鼠标悬停时显示的说明 | 可省略 |
| `style` | 常用 | 控件样式 `ComponentUIStyle.*`，见各类型小节里的样式表 | 按类型有默认样式 |
| [`permission`](#attr-decl-perm) | 进阶 | 属性权限 `CmpProPermission.*`：他人能否读写 | 默认公开 |
| [`editPermission`](#attr-decl-perm) | 进阶 | 编辑器可见性 `CmpUIPermission.*` | 默认显示 |
| [`isSave`](#fd-issave) | 进阶 | 是否写入存档；`false` 表示纯运行期状态 | 默认 true |
| [`isReset`](#fd-isreset) | 进阶 | 重置/复制组件时是否恢复默认值 | 默认 true |
| [`hide`](#fd-hide) | 进阶 | 在编辑器里隐藏该属性 | 内部属性常用 |
| [`initSort`](#fd-initsort) | 进阶 | 初始化顺序（与 `sort` 配合控制读档后谁先赋值） | 少量组件使用 |
| [`sync`](#fd-sync) | 进阶 | 属性变化是否同步到其它端 | 网络组件常开 |
| [`description`](#fd-description) | 进阶 | 长说明文本，显示在属性标题右侧 | 可选 |
| [`Get`](#fd-hook-Get) | 钩子 | 读钩子：`function (self) return 值 end`，`self.属性名` 时调用 | 可做惰性计算/代理 |
| [`Set`](#fd-hook-Set) | 钩子 | 写钩子：`function (self, value, oldValue)`，赋值时调用 | 把属性同步给引擎的地方 |

> 上表里带链接的字段，是官方 Wiki **没有写过**的——点进去看文末「[六、附：官方 Wiki 未描述的字段](#attr-extra)」里的分类说明。

### 1.4 权限：谁可写、谁可见 {#attr-decl-perm}

| 枚举 | 取值 | 含义 |
| --- | --- | --- |
| `CmpProPermission.Private` | 2 | 私有：仅当前组件可改；触发器/官方组件查询里不可见 |
| `CmpProPermission.Public` | 1 | 公开：其他组件可读可改 |
| `CmpProPermission.Read` | 3 | 只读：其他组件可读不可改 |
| `CmpUIPermission.OfficialShow` | 2 | 仅官方可见（官方组件专用） |
| `CmpUIPermission.Show` | 1 | 显示：编辑器里正常展示 |
| `CmpUIPermission.Hide` | 0 | 隐藏：编辑器里不展示 |

用法：`permission = CmpProPermission.Private`（其他组件不可改）、`permission = CmpProPermission.Read`（其他组件只能读）、`editPermission = CmpUIPermission.Hide`（编辑器里不显示）。

### 1.5 命名与结构约定 {#attr-decl-rule}

- `propertys` 的 **key 就是属性名**，同时也是脚本里的 `self.<key>`；改名等于破坏存档兼容。
- 属性表只描述「编辑器怎么展示、怎么存」。实例上不再有 `propertys` 这张表，读写都走 `self.<key>`。
- 需要驱动引擎的属性，在声明里写 `Set = function (self, value) … end` 把值转调给引擎接口；只在编辑器里展示、不驱动引擎的属性可以不写。
- 声明了 `Get` / `Set` 的属性，读档时也会走一遍 `Set`，所以 `Set` 里要能容忍「引擎还没初始化」的情况。

## 二、属性类型 {#attr-types}

`type` 取 `Mini.*` 里的类型；枚举属性的 `type` 直接写枚举表。下面按「基础值 / 枚举 / 容器 / 资源引用」分组，每个类型都给出：**值类型、说明、该类型专属的字段、能配的 `style` 控件、配置举例、源码用量**。

> **数据都来自源码证据**：每个类型下的「专属字段」和「`style` 控件」，都取自全库 713 个 lua（`framework/components` 的组件，加上 `framework/mod/**` 等编辑器 / 模组工具里的属性定义）中「同一个属性块内 `type` + 字段」的真实配对，不做语义推断。
>
> `组件源码用量` 只统计 `framework/components` 的 `propertys`：数字 = 出现次数，`—` = 组件源码没配过、但编辑器 / 模组工具里配过。`style` 的值就是样式名字符串（`NumberSlider = "NumberSlider"`），写 `ComponentUIStyle.NumberSlider` 和写 `"NumberSlider"` 等价。

**类型跳转表**

| 分组 | 类型（点击跳到对应小节） |
| --- | --- |
| 基础值类型 | [`Mini.Number`](#t-number) · [`Mini.String`](#t-string) · [`Mini.Bool`](#t-bool) · [`Mini.Color`](#t-color) · [`Mini.Vec3`](#t-vec3) · [`Mini.Vec2`](#t-vec2) · [`Mini.Scale`](#t-scale) · [`Mini.Rotation`](#t-rotation) |
| 枚举与多选 | [`枚举表`](#t-enum) · [`Mini.CheckList`](#t-checklist) |
| 容器与结构 | [`Mini.Array`](#t-array) · [`Mini.CustomData`](#t-customdata) · [`Mini.GroupView`](#t-groupview) |
| 资源与对象引用 | [`Mini.Item`](#t-item) · [`Mini.Block`](#t-block) · [`Mini.MobType`](#t-mobtype) · [`Mini.Mob`](#t-mob) · [`Mini.Effect`](#t-effect) · [`Mini.Sound`](#t-sound) · [`Mini.Picture`](#t-picture) · [`Mini.Model`](#t-model) · [`Mini.Material`](#t-material) · [`Mini.Buff`](#t-buff) · [`Mini.Tag`](#t-tag) · [`Mini.ModelAction`](#t-modelaction) · [`Mini.Blueprint`](#t-blueprint) · [`Mini.SkeletonPoint`](#t-skeletonpoint) · [`Mini.BiomeType`](#t-biometype) · [`Mini.PlayerType`](#t-playertype) · [`Mini.CustomMsg`](#t-custommsg) · [`Mini.SkyBox`](#t-skybox) · [`Mini.SkyBoxFilter`](#t-skyboxfilter) · [`Mini.Action`](#t-action) |

**类型总览**

| 类型 | 中文 | 值类型 | 源码用量 | 官方 Wiki |
| --- | --- | --- | ---: | --- |
| [`Mini.Number`](#t-number) | 数值 | `number` | 594 | 📘 已收录 |
| [`Mini.String`](#t-string) | 字符串 | `string` | 33 | 📘 已收录 |
| [`Mini.Bool`](#t-bool) | 布尔值 | `boolean` | 177 | 📘 已收录 |
| [`Mini.Color`](#t-color) | 颜色 | `{r, g, b, a}`（0–255） | 9 | 📘 已收录 |
| [`Mini.Vec3`](#t-vec3) | 三维向量 | `{x, y, z}` | 61 | 📘 已收录 |
| [`Mini.Vec2`](#t-vec2) | 二维向量 | `{x, y}` | — | — |
| [`Mini.Scale`](#t-scale) | 缩放 | `{x, y, z}` | — | — |
| [`Mini.Rotation`](#t-rotation) | 旋转 | `{x, y, z}` | — | — |
| [`枚举表`](#t-enum) | 枚举 | 枚举项的 `value`（`number` 或 `string`） | 113 | — |
| [`Mini.CheckList`](#t-checklist) | 多开关 | `{ [key] = boolean }` | 4 | — |
| [`Mini.Array`](#t-array) | 数组 | userdata（`Mini.Array`） | 77 | — |
| [`Mini.CustomData`](#t-customdata) | 结构体 | userdata（`Mini.CustomData`） | 17 | — |
| [`Mini.GroupView`](#t-groupview) | 分组 | 无值（`nil`） | 52 | — |
| [`Mini.Item`](#t-item) | 道具 | `number` / `string` | 13 | 📘 已收录 |
| [`Mini.Block`](#t-block) | 方块 | `number` / `string` | 11 | 📘 已收录 |
| [`Mini.MobType`](#t-mobtype) | 生物类型 | `number` / `string` | 7 | 📘 已收录 |
| [`Mini.Mob`](#t-mob) | 生物实例 | `number` | — | — |
| [`Mini.Effect`](#t-effect) | 特效 | `number` / `string` | 44 | 📘 已收录 |
| [`Mini.Sound`](#t-sound) | 音效 | `number` / `string` | 32 | 📘 已收录 |
| [`Mini.Picture`](#t-picture) | 图片 | `string` | 7 | 📘 已收录 |
| [`Mini.Model`](#t-model) | 外观 | `string` | 3 | 📘 已收录 |
| [`Mini.Material`](#t-material) | 材质 | `string` | 1 | — |
| [`Mini.Buff`](#t-buff) | 状态 | `number` / `string` | 48 | 📘 已收录 |
| [`Mini.Tag`](#t-tag) | 标签 | `string` | — | — |
| [`Mini.ModelAction`](#t-modelaction) | 模型动作 | `string` | 38 | — |
| [`Mini.Blueprint`](#t-blueprint) | 蓝图 | `number` / `string` | — | — |
| [`Mini.SkeletonPoint`](#t-skeletonpoint) | 骨骼挂点 | `string` | 1 | — |
| [`Mini.BiomeType`](#t-biometype) | 生物群系 | `number` | — | — |
| [`Mini.PlayerType`](#t-playertype) | 玩家类型 | `string` | 1 | — |
| [`Mini.CustomMsg`](#t-custommsg) | 自定义消息 | `string` | 5 | — |
| [`Mini.SkyBox`](#t-skybox) | 天空盒 | `number` / `string` | 2 | — |
| [`Mini.SkyBoxFilter`](#t-skyboxfilter) | 天空盒滤镜 | `number` / `string` | 2 | — |
| [`Mini.Action`](#t-action) | 动作 | userdata（`Mini.Action`） | — | — |

> 用法合计 1353 条属性声明；`源码用量` 是各类型在组件源码里被声明了多少次，能直接看出哪些类型是主力。

### 2.1 基础值类型（874 条声明）

#### **`Mini.Number`** · 数值 📘 {#t-number}

- 值类型：`number`
- 说明：最常用的类型。`style` 决定控件形态（步进按钮 / 滑动条 / 输入框），`minValue` / `maxValue` 限范围，`stride` 定步长，`format` 控制显示（`"%.0f米"`）。
- 源码用量：**594** 条，例如 `EmitterMotionController:trajectoryType`、`EmitterMotionController:lifeTime`、`EmitterMotionController:initSpeed`

**该类型专属的字段**

| 字段 | 类型 | 说明 | 默认 / 备注 |
| --- | --- | --- | --- |
| `minValue` | `number` / `table` | 最小值；Vec3 可整体给一个数，也可按分量给 `{x,y,z}` | 默认无下限 |
| `format` | `string` | 数值的显示格式：`"%.0f米"`、`"%.1f"`、`"%d"` | 默认无后缀 |
| `maxValue` | `number` / `table` | 最大值；同 `minValue` | 默认无上限 |
| `stride` | `number` | 滑动条 / 输入框的步长（`0.1` 表示一位小数） | 默认 1 |
| [`isContainerData`](#fd-iscontainerdata) | `boolean` | 属性按方块坐标存进容器数据（每格一份） | 方块类组件用 |
| [`visibleFunc`](#fd-visiblefunc) | `function` | `function(self) return bool end`：动态决定是否显示 | 进阶 |
| [`canbesimple`](#fd-canbesimple) \* | `boolean` | 引擎 / 编辑器支持该字段，但没有官方或注释说明它的语义 | 例：`item:cropblock.lua` |
| [`children`](#fd-children) \* | `table` | 联动/分组：本属性被选中（或分组展开）时要一起显示哪些属性，元素写属性名字符串 | 配 `Jump` / `Title` 用 |
| [`stepCount`](#fd-stepcount) \* | `number` | 引擎 / 编辑器支持该字段，但没有官方或注释说明它的语义 | 例：`produceCount:craftingedit.lua` |

> 带 `*` 的字段组件源码里没有配过，但在**编辑器 / 模组工具**的属性定义里有真实用例（`framework/mod/**`），所以同样适用于该类型。

**可配的 `style` 控件**（`ComponentUIStyle.*`，共 11 个）

| 样式 | 说明 | 组件源码用量 |
| --- | --- | --- |
| `ComponentUIStyle.NumberButton` | 步进按钮（`+ / -`） | 376 |
| `ComponentUIStyle.NumberSlider` | 滑动条 | 35 |
| `ComponentUIStyle.NumberOnlyInput` | 纯输入框（不带滑动条） | 30 |
| `ComponentUIStyle.Effect` | ⚠️ 源码里这么写，但 `ComponentUIStyle` 没有这个样式（取值为 `nil`） | 16 |
| `ComponentUIStyle.SlideBar` | ⚠️ 源码里这么写，但 `ComponentUIStyle` 没有这个样式（取值为 `nil`） | 5 |
| `ComponentUIStyle.Float` | ⚠️ 源码里这么写，但 `ComponentUIStyle` 没有这个样式（取值为 `nil`） | 1 |
| `ComponentUIStyle.BlockTemp` | 方块模板 | — |
| `ComponentUIStyle.Bullet` | 子弹选择器 | — |
| `ComponentUIStyle.CommonItem` | 通用条目控件 | — |
| `ComponentUIStyle.DropItem` | 掉落物配置 | — |
| `ComponentUIStyle.Projectile` | 投掷物选择器 | — |

配置举例：

```lua
{
    type = Mini.Number,
    default = 100,
    displayName = "数字",
    sort = 1,
    minValue = -1000,
    maxValue = 1000,
    format = "%.0f米",
    stride = 1,
    style = ComponentUIStyle.NumberSlider,
}
```

#### **`Mini.String`** · 字符串 📘 {#t-string}

- 值类型：`string`
- 说明：`multiLine = true` 时是多行输入框；`maxLength` 限字符数。
- 源码用量：**33** 条，例如 `EmitterMotionController:motionId`、`BossGroup:bossGroupConfigJson`、`DropItem:interactionDropSubModelNameForYes`

**该类型专属的字段**

| 字段 | 类型 | 说明 | 默认 / 备注 |
| --- | --- | --- | --- |
| `maxLength` | `number` | 字符串最大字符数 | 默认不限 |
| `multiLine` | `boolean` | 字符串是否多行输入 | 默认 false |
| [`isContainerData`](#fd-iscontainerdata) | `boolean` | 属性按方块坐标存进容器数据（每格一份） | 方块类组件用 |
| [`filterAuditStatus`](#fd-filterauditstatus) | `boolean` | 引擎 / 编辑器支持该字段，但没有官方或注释说明它的语义 | 例：`inputContent:uibillboard.lua` |
| [`minLength`](#fd-minlength) \* | `number` | 引擎 / 编辑器支持该字段，但没有官方或注释说明它的语义 | 例：`displayName:bossgroup.lua` |
| [`descParse`](#fd-descparse) \* | `boolean` | 引擎 / 编辑器支持该字段，但没有官方或注释说明它的语义 | 例：`desc:itemedit.lua` |

> 带 `*` 的字段组件源码里没有配过，但在**编辑器 / 模组工具**的属性定义里有真实用例（`framework/mod/**`），所以同样适用于该类型。

- 控件样式：该类型没有专属的 `ComponentUIStyle`，用默认控件。

配置举例：

```lua
{
    type = Mini.String,
    default = "设置",
    displayName = "项目标题",
    sort = 1,
    multiLine = false,
    maxLength = 4,
}
```

#### **`Mini.Bool`** · 布尔值 📘 {#t-bool}

- 值类型：`boolean`
- 说明：开关。配 `style = ComponentUIStyle.Jump` + `children` 就是「打开这个开关才显示下面这些属性」的联动。
- 源码用量：**177** 条，例如 `BaseState:moveGroup`、`BaseState:blockGroup`、`BaseState:itemGroup`

**该类型专属的字段**

| 字段 | 类型 | 说明 | 默认 / 备注 |
| --- | --- | --- | --- |
| [`children`](#fd-children) | `table` | 联动/分组：本属性被选中（或分组展开）时要一起显示哪些属性，元素写属性名字符串 | 配 `Jump` / `Title` 用 |
| [`get`](#fd-hook-get) | `function` | 小写别名，等价于 `Get`（老组件写法） | 向后兼容 |
| [`isContainerData`](#fd-iscontainerdata) | `boolean` | 属性按方块坐标存进容器数据（每格一份） | 方块类组件用 |
| [`optionDesc`](#fd-optiondesc) | `table` | 按取值分组显示子属性：`{ 枚举KEY = { group = { "子属性名", … } } }`，选中该枚举值时只显示这组子属性（与 `children` 配合） | 进阶 |
| [`isPrivate`](#fd-isprivate) | `boolean` | 私有属性，不导出到编辑器/文档 | 少量组件使用 |
| `maxValue` | `number` / `table` | 最大值；同 `minValue` | 默认无上限 |
| `minValue` | `number` / `table` | 最小值；Vec3 可整体给一个数，也可按分量给 `{x,y,z}` | 默认无下限 |
| [`switchCloseShowChildren`](#fd-switchcloseshowchildren) | `table` | 开关关闭时仍要显示的子属性 | 极少用 |
| [`url`](#fd-url) | `string` | 属性相关链接（示例 / 外部跳转） | 少见 |

**可配的 `style` 控件**（`ComponentUIStyle.*`，共 3 个）

| 样式 | 说明 | 组件源码用量 |
| --- | --- | --- |
| `ComponentUIStyle.Jump` | 跳转式开关：打开后展开 `children` 里的子属性 | 2 |
| `ComponentUIStyle.BoolController` | ⚠️ 源码里这么写，但 `ComponentUIStyle` 没有这个样式（取值为 `nil`） | — |
| `ComponentUIStyle.Switch` | 开关（布尔） | — |

配置举例：

```lua
{
    type = Mini.Bool,
    default = true,
    displayName = "是否启用",
    sort = 1,
    style = ComponentUIStyle.Jump,
    children = { "speed", "range" },   -- 勾选后才显示这两项
}
```

#### **`Mini.Color`** · 颜色 📘 {#t-color}

- 值类型：`{r, g, b, a}`（0–255）
- 说明：值是一个带 `r/g/b/a` 四个分量的表，`default` 通常写 `Mini.Color(r, g, b, a)`；也可以直接用 `Mini.Color.RED` 这类预置常量。`displayColors` 可限定色板。
- 源码用量：**9** 条，例如 `UIBillboard:textColor`、`UIBillboard:outlineColor`、`UIBillboard:shadowColor`

**可配的 `style` 控件**（`ComponentUIStyle.*`，共 1 个）

| 样式 | 说明 | 组件源码用量 |
| --- | --- | --- |
| `ComponentUIStyle.ColorGradient` | 颜色渐变编辑器 | — |

配置举例：

```lua
{
    type = Mini.Color,
    default = Mini.Color(255, 255, 255, 255),
    displayName = "主贴图颜色",
    sort = 1,
}
```

#### **`Mini.Vec3`** · 三维向量 📘 {#t-vec3}

- 值类型：`{x, y, z}`
- 说明：`default` 写 `Mini.Vec3(x, y, z)`。`displayNames` 可改三个分量的名字，`minValue` / `maxValue` 可整体也可按分量限制。
- 源码用量：**61** 条，例如 `ActionGroup:center`、`EmitterMotionController:centerPos`、`EmitterMotionController:targetPosition`

**该类型专属的字段**

| 字段 | 类型 | 说明 | 默认 / 备注 |
| --- | --- | --- | --- |
| `format` | `string` | 数值的显示格式：`"%.0f米"`、`"%.1f"`、`"%d"` | 默认无后缀 |
| `stride` | `number` | 滑动条 / 输入框的步长（`0.1` 表示一位小数） | 默认 1 |
| `maxValue` | `number` / `table` | 最大值；同 `minValue` | 默认无上限 |
| `minValue` | `number` / `table` | 最小值；Vec3 可整体给一个数，也可按分量给 `{x,y,z}` | 默认无下限 |
| [`displayColors`](#fd-displaycolors) | `table` | 颜色属性的可选色板（`{r,g,b,a}` 数组） | 进阶 |

**可配的 `style` 控件**（`ComponentUIStyle.*`，共 4 个）

| 样式 | 说明 | 组件源码用量 |
| --- | --- | --- |
| `ComponentUIStyle.Vector3Input` | 三格输入框（Vec3） | 32 |
| `ComponentUIStyle.NumberButton` | 步进按钮（`+ / -`） | 1 |
| `ComponentUIStyle.Vector3AnchorPoint` | 锚点选择器 | 1 |
| `ComponentUIStyle.NumberSlider` | 滑动条 | — |

配置举例：

```lua
{
    type = Mini.Vec3,
    default = Mini.Vec3(0, 0, 0),
    displayName = "位置",
    sort = 1,
    displayNames = { "x", "y", "z" },
    format = "%.2f",
    minValue = -10000,
    maxValue = 10000,
    style = ComponentUIStyle.Vector3Input,
}
```

#### **`Mini.Vec2`** · 二维向量 {#t-vec2}

- 值类型：`{x, y}`
- 说明：`default` 写 `Mini.Vec2(x, y)`。组件源码里目前没有把 Vec2 当属性类型用，它主要作为值/参数类型出现（写法与 Vec3 一致，只是少一个 `z`）。
- 源码用量：组件源码里暂未把它用作属性类型，可作值/参数类型使用。

- 控件样式：该类型没有专属的 `ComponentUIStyle`，用默认控件。

配置举例：

```lua
{
    type = Mini.Vec2,
    default = Mini.Vec2(0, 0),
    displayName = "偏移",
    sort = 1,
    format = "%.2f",
}
```

#### **`Mini.Scale`** · 缩放 {#t-scale}

- 值类型：`{x, y, z}`
- 说明：本质是 `Mini.Vec3` 的别名（`checktype` 同为 3），编辑器里按「缩放」呈现（`paramid = 3110`），三个分量分别对应 x / y / z 的缩放比例。
- 源码用量：组件源码里暂未把它用作属性类型，可作值/参数类型使用。

- 控件样式：该类型没有专属的 `ComponentUIStyle`，用默认控件。

配置举例：

```lua
{
    type = Mini.Scale,
    default = Mini.Vec3(1, 1, 1),   -- 默认不缩放
    displayName = "缩放",
    sort = 1,
    format = "%.2f",
}
```

#### **`Mini.Rotation`** · 旋转 {#t-rotation}

- 值类型：`{x, y, z}`
- 说明：同样继承 `Mini.Vec3`（`paramid = 3109`），编辑器里按「旋转」呈现。
- 源码用量：组件源码里暂未把它用作属性类型，可作值/参数类型使用。

- 控件样式：该类型没有专属的 `ComponentUIStyle`，用默认控件。

配置举例：

```lua
{
    type = Mini.Rotation,
    default = Mini.Vec3(0, 0, 0),
    displayName = "旋转",
    sort = 1,
    format = "%.1f",
}
```

### 2.2 枚举与多选（117 条声明）

#### **枚举表** · 枚举 {#t-enum}

- 值类型：枚举项的 `value`（`number` 或 `string`）
- 说明：枚举属性的 `type` 要写**枚举表本身**（`Mini.Enum({...})` 的返回值），`default` 写 `枚举.KEY`。引擎自带组件习惯再写一遍 `enumDef = 同一个枚举表`，配 `urls` 还能给每一项配图标；真实 mod 脚本里 `enumDef` 可以省略。
- 源码用量：**113** 条，例如 `DropItem:timedDropCondition`、`DropItem:interactionDropType`、`DropItem:interactionRecoverType`

**该类型专属的字段**

| 字段 | 类型 | 说明 | 默认 / 备注 |
| --- | --- | --- | --- |
| [`optionDesc`](#fd-optiondesc) | `table` | 按取值分组显示子属性：`{ 枚举KEY = { group = { "子属性名", … } } }`，选中该枚举值时只显示这组子属性（与 `children` 配合） | 进阶 |
| [`children`](#fd-children) | `table` | 联动/分组：本属性被选中（或分组展开）时要一起显示哪些属性，元素写属性名字符串 | 配 `Jump` / `Title` 用 |
| [`enumDef`](#fd-enumdef) | 枚举表 | 把枚举表再声明一遍（引擎自带组件的写法，便于给枚举项配图标） | 可省略 |
| [`showTitle`](#fd-showtitle) | `boolean` | 显示该属性的标题栏 | 进阶 |
| [`syncLayer2OnValueChanged`](#fd-synclayer2onvaluechanged) | `boolean` | 值变化时同步第 2 层数据 | 极少用 |
| [`urls`](#fd-urls) | `table` | 枚举项 → 图标/资源 id 的映射 | 进阶 |

**可配的 `style` 控件**（`ComponentUIStyle.*`，共 4 个）

| 样式 | 说明 | 组件源码用量 |
| --- | --- | --- |
| `ComponentUIStyle.EnumController` | 分段控制器 | 93 |
| `ComponentUIStyle.EnumDrapdown` | 下拉框（源码拼写如此） | 4 |
| `ComponentUIStyle.Dropdown` | ⚠️ 源码里这么写，但 `ComponentUIStyle` 没有这个样式（取值为 `nil`） | 1 |
| `ComponentUIStyle.EnumList` | 列表单选 | 1 |

> 枚举项的 `value` 可以省略：`KEY = { displayName = "…" }` 时默认取 `value = KEY`。脚本里读到的就是 `value`（上例是 `1 / 2 / 3`）。

配置举例：

```lua
-- ① 先定义枚举：KEY = { value = 存储值, displayName = 显示名, sort = 排序 }
local deviceType = Mini.Enum({
    all    = { value = 1, displayName = "双端",   sort = 1 },
    pc     = { value = 2, displayName = "电脑端", sort = 2 },
    mobile = { value = 3, displayName = "手机端", sort = 3 },
})

-- ② 作为属性类型使用
{
    type = deviceType,                       -- 直接写枚举表
    default = deviceType.all,                -- 默认值写 枚举.KEY
    displayName = "显示设备",
    sort = 1,
    style = ComponentUIStyle.EnumController, -- 分段控件
}
```

#### **`Mini.CheckList`** · 多开关 {#t-checklist}

- 值类型：`{ [key] = boolean }`
- 说明：一组开关的集合，值是 `{ key = true/false }` 形式的表；每一项的名字、图标、默认状态写在 `checkListDef` 里，脚本里用 `:IsCheck(key)` / `:SetCheck(key, bool)` 读写。
- 源码用量：**4** 条，例如 `Demo:checkList`、`Demo:checkList2`、`MyDemo:checkList`

**该类型专属的字段**

| 字段 | 类型 | 说明 | 默认 / 备注 |
| --- | --- | --- | --- |
| [`checkListDef`](#fd-checklistdef) | `table` | 多开关每一项的定义：`displayName` / `resourceId` / `default` / `sort` | `Mini.CheckList` 必填 |
| [`showTitle`](#fd-showtitle) | `boolean` | 显示该属性的标题栏 | 进阶 |

- 控件样式：该类型没有专属的 `ComponentUIStyle`，用默认控件。

配置举例：

```lua
{
    type = Mini.CheckList,
    displayName = "允许的行为",
    sort = 1,
    checkListDef = {
        walk = { displayName = "行走", default = true,  sort = 1 },
        jump = { displayName = "跳跃", default = false, sort = 2 },
    },
}
```

### 2.3 容器与结构（146 条声明）

#### **`Mini.Array`** · 数组 {#t-array}

- 值类型：userdata（`Mini.Array`）
- 说明：`itemType` 必填；元素是结构体时写 `itemType = Mini.CustomData` 并配 `customDef`。`maxNum` 限条数，`itemStyle` 定单条控件的样式，`customDisplayName` 让条目自动编号。
- 源码用量：**77** 条，例如 `ActionGroup:actionArray`、`MotionGroup:motions`、`BossGroup:children`

**该类型专属的字段**

| 字段 | 类型 | 说明 | 默认 / 备注 |
| --- | --- | --- | --- |
| [`itemType`](#fd-itemtype) | `Mini.*` | 数组元素类型 `Mini.*`；元素是结构体时写 `Mini.CustomData` | `Mini.Array` 必填 |
| [`customDef`](#fd-customdef) | `table` | 结构体字段声明：每个字段一套 `type/default/displayName/sort …` | `Mini.CustomData` 必填 |
| [`maxNum`](#fd-maxnum) | `number` | 数组最多条目数 | 数组属性常用 |
| [`customDisplayName`](#fd-customdisplayname) | `string` | 数组条目的显示名前缀，如「分类」→ 列表里显示「分类1」「分类2」 | 进阶 |
| [`hideSize`](#fd-hidesize) | `boolean` | 隐藏数组的条目数量 | 进阶 |
| [`itemStyle`](#fd-itemstyle) | `ComponentUIStyle.*` | 数组里单条元素的控件样式（`Custom*Item` / `Array*Item`） | 按元素选 |
| [`canEdit`](#fd-canedit) | `boolean` | 是否允许编辑 | 默认 true |
| [`multiSelect`](#fd-multiselect) | `boolean` | 数组支持多选批量操作 | 进阶 |
| [`output`](#fd-output) | `table` | 只读输出型属性的展示格式（`format` + `children`） | 进阶 |
| [`customDisplayNameEditable`](#fd-customdisplaynameeditable) | `boolean` | 数组条目名允许用户改 | 进阶 |
| [`customDisplayNameField`](#fd-customdisplaynamefield) | `string` | 数组条目的名字取自哪个子字段（如 `"name"`） | 进阶 |
| [`customDisplayNameMaxLength`](#fd-customdisplaynamemaxlength) | `number` | 数组条目名最大长度 | 进阶 |
| [`isAutoUpdate`](#fd-isautoupdate) | `boolean` | 值变化时自动刷新，不依赖 `OnPropertyChange` | 进阶 |
| [`isContainerData`](#fd-iscontainerdata) | `boolean` | 属性按方块坐标存进容器数据（每格一份） | 方块类组件用 |
| `format` \* | `string` | 数值的显示格式：`"%.0f米"`、`"%.1f"`、`"%d"` | 默认无后缀 |
| `minValue` \* | `number` / `table` | 最小值；Vec3 可整体给一个数，也可按分量给 `{x,y,z}` | 默认无下限 |
| `stride` \* | `number` | 滑动条 / 输入框的步长（`0.1` 表示一位小数） | 默认 1 |

> 带 `*` 的字段组件源码里没有配过，但在**编辑器 / 模组工具**的属性定义里有真实用例（`framework/mod/**`），所以同样适用于该类型。

**可配的 `style` 控件**（`ComponentUIStyle.*`，共 21 个）

| 样式 | 说明 | 组件源码用量 |
| --- | --- | --- |
| `ComponentUIStyle.ArrayAI` | AI 数组 | 3 |
| `ComponentUIStyle.ArrayItem` | 通用数组 | 3 |
| `ComponentUIStyle.AnchorMeshGroup` | 挂点网格组 | 2 |
| `ComponentUIStyle.ArrayFeedItem` | 喂养数组 | 2 |
| `ComponentUIStyle.ActionArray` | 动作数组 | 1 |
| `ComponentUIStyle.ArrayCommonItem` | 通用条目数组 | 1 |
| `ComponentUIStyle.ArrayDropItem` | 掉落数组 | 1 |
| `ComponentUIStyle.ArrayForItemsOffsetPos` | 带偏移坐标的道具数组 | 1 |
| `ComponentUIStyle.ArrayForTags` | 标签数组 | 1 |
| `ComponentUIStyle.ArraySkill` | 技能数组 | 1 |
| `ComponentUIStyle.ArrayStatus` | 状态数组 | 1 |
| `ComponentUIStyle.BossGroupArray` | Boss 组数组 | 1 |
| `ComponentUIStyle.MaterialGroup` | 材质组 | 1 |
| `ComponentUIStyle.ArrayBiomeMonster` | 群系生物数组 | — |
| `ComponentUIStyle.ArrayBlockMaterial` | 方块材质数组 | — |
| `ComponentUIStyle.ArrayBuff` | 状态数组 | — |
| `ComponentUIStyle.ArrayEmitterId` | 发射器数组 | — |
| `ComponentUIStyle.ArrayForItems` | 道具数组 | — |
| `ComponentUIStyle.ArrayMonsterItem` | 生物条目数组 | — |
| `ComponentUIStyle.ArrayStatusEffect` | 状态效果数组 | — |
| `ComponentUIStyle.ArrayStatusEffectInst` | 状态效果实例数组 | — |

**可配的 `itemStyle`**（数组里单条元素的控件，共 13 个）

| 样式 | 说明 | 组件源码用量 |
| --- | --- | --- |
| `ComponentUIStyle.CustomItemAI` | AI 配置条目 | 3 |
| `ComponentUIStyle.CustomFeedItem` | 喂养条目 | 2 |
| `ComponentUIStyle.AnchorMeshGroupItem` | 挂点网格组条目 | 1 |
| `ComponentUIStyle.BossGroupArrayItem` | Boss 组条目 | 1 |
| `ComponentUIStyle.CustomCommonItem` | 通用结构体条目 | 1 |
| `ComponentUIStyle.CustomDropItem` | 掉落条目 | 1 |
| `ComponentUIStyle.CustomItemStatus` | 状态条目 | 1 |
| `ComponentUIStyle.CustomSkillItem` | 技能条目 | 1 |
| `ComponentUIStyle.MaterialGroupItemNew` | 材质组条目（新版） | 1 |
| `ComponentUIStyle.CustomItemStatusEffect` | 状态特效条目 | — |
| `ComponentUIStyle.CustomItemUseEdit` | 使用效果编辑 | — |
| `ComponentUIStyle.CustomRewardItem` | 奖励条目 | — |
| `ComponentUIStyle.MaterialGroupItem` | 材质组条目 | — |

配置举例：

```lua
{
    type = Mini.Array,
    itemType = Mini.CustomData,
    displayName = "分类",
    customDisplayName = "分类",   -- 列表里显示「分类1」「分类2」…
    hideSize = true,              -- 隐藏条目数量
    sort = 1,
    customDef = {
        name = { type = Mini.String, default = "分类", displayName = "名称", sort = 1, maxLength = 4 },
        func = {                   -- 结构体里再套一个数组
            type = Mini.Array,
            itemType = Mini.CustomData,
            displayName = "功能",
            hideSize = true,
            sort = 2,
            customDef = {
                text = { type = Mini.String, maxLength = 40, displayName = "参数", sort = 1 },
            },
        },
    },
}
```

#### **`Mini.CustomData`** · 结构体 {#t-customdata}

- 值类型：userdata（`Mini.CustomData`）
- 说明：单个结构体：字段由 `customDef` 声明，脚本里用 `value.字段名` 读。运行时是 userdata，遍历字段用 `:GetKeys()`，转普通表用 `:ToTable()`。
- 源码用量：**17** 条，例如 `BossGroup:deathPolicy`、`BossGroup:linkLineConfig`、`AutoSprinklerBlock:sprinklerData`

**该类型专属的字段**

| 字段 | 类型 | 说明 | 默认 / 备注 |
| --- | --- | --- | --- |
| [`customDef`](#fd-customdef) | `table` | 结构体字段声明：每个字段一套 `type/default/displayName/sort …` | `Mini.CustomData` 必填 |
| [`isContainerData`](#fd-iscontainerdata) | `boolean` | 属性按方块坐标存进容器数据（每格一份） | 方块类组件用 |

- 控件样式：该类型没有专属的 `ComponentUIStyle`，用默认控件。

配置举例：

```lua
{
    type = Mini.CustomData,
    displayName = "死亡处理",
    sort = 1,
    customDef = {
        delay   = { type = Mini.Number, default = 3,    displayName = "延迟(秒)", sort = 1 },
        respawn = { type = Mini.Bool,   default = true, displayName = "是否重生", sort = 2 },
    },
}
```

#### **`Mini.GroupView`** · 分组 {#t-groupview}

- 值类型：无值（`nil`）
- 说明：纯分组/标题节点，本身没有值，`default` 一般不用写。配 `children` 把后面的属性收进这个分组：`onlyTitle = true` 只显示标题、`shrink = true` 可折叠。
- 源码用量：**52** 条，例如 `ActionGroup:jump_jump2`、`BossGroup:childrenConfig`、`BossGroup:taskGroupsConfig`

**该类型专属的字段**

| 字段 | 类型 | 说明 | 默认 / 备注 |
| --- | --- | --- | --- |
| [`children`](#fd-children) | `table` | 联动/分组：本属性被选中（或分组展开）时要一起显示哪些属性，元素写属性名字符串 | 配 `Jump` / `Title` 用 |
| [`shrink`](#fd-shrink) | `boolean` | 分组可折叠 | 进阶 |
| [`onlyTitle`](#fd-onlytitle) | `boolean` | 只显示标题、不显示内容 | 进阶 |
| [`output`](#fd-output) | `table` | 只读输出型属性的展示格式（`format` + `children`） | 进阶 |
| [`clickFnName`](#fd-clickfnname) | `string` | 点击按钮时调用的组件函数名 | 按钮型属性用 |
| [`startMsg`](#fd-startmsg) | `string` | 开始消息名（点击时派发） | 成对出现 |
| [`startText`](#fd-starttext) | `string` | 开始按钮文案 | 成对出现 |
| [`stopMsg`](#fd-stopmsg) | `string` | 停止消息名 | 成对出现 |
| [`stopText`](#fd-stoptext) | `string` | 停止按钮文案 | 成对出现 |

**可配的 `style` 控件**（`ComponentUIStyle.*`，共 3 个）

| 样式 | 说明 | 组件源码用量 |
| --- | --- | --- |
| `ComponentUIStyle.Jump` | 跳转式开关：打开后展开 `children` 里的子属性 | 30 |
| `ComponentUIStyle.Title` | 分组标题 | 20 |
| `ComponentUIStyle.ActionButton` | 动作按钮 | 2 |

配置举例：

```lua
{
    type = Mini.GroupView,
    displayName = "移动设置",
    sort = 1,
    style = ComponentUIStyle.Title,   -- 标题；也可用 Goup/Group
    onlyTitle = true,
    shrink = true,
    children = { "speed", "range", "jumpHeight" },
}
```

### 2.4 资源与对象引用（215 条声明）

#### **`Mini.Item`** · 道具 📘 {#t-item}

- 值类型：`number` / `string`
- 说明：道具类型 id（如 `11668`）或预制体 id。运行时可用 `Item:GetItemType` 反查类别。
- 源码用量：**13** 条，例如 `Grow:growthItemId`、`Ride:useItem`、`Villager:extendItem`

**该类型专属的字段**

| 字段 | 类型 | 说明 | 默认 / 备注 |
| --- | --- | --- | --- |
| [`isPrivate`](#fd-isprivate) | `boolean` | 私有属性，不导出到编辑器/文档 | 少量组件使用 |
| [`filter`](#fd-filter) \* | `table` | 引擎 / 编辑器支持该字段，但没有官方或注释说明它的语义 | 例：`inst:backpackcomponent.lua` |
| `stride` \* | `number` | 滑动条 / 输入框的步长（`0.1` 表示一位小数） | 默认 1 |

> 带 `*` 的字段组件源码里没有配过，但在**编辑器 / 模组工具**的属性定义里有真实用例（`framework/mod/**`），所以同样适用于该类型。

**可配的 `style` 控件**（`ComponentUIStyle.*`，共 5 个）

| 样式 | 说明 | 组件源码用量 |
| --- | --- | --- |
| `ComponentUIStyle.Projectile` | 投掷物选择器 | 2 |
| `ComponentUIStyle.CommonItem` | 通用条目控件 | 1 |
| `ComponentUIStyle.DropItem` | 掉落物配置 | 1 |
| `ComponentUIStyle.Bullet` | 子弹选择器 | — |
| `ComponentUIStyle.ItemEquip` | 道具装备 | — |

配置举例：

```lua
{
    type = Mini.Item,
    default = 11668,
    displayName = "道具",
    sort = 1,
}
```

#### **`Mini.Block`** · 方块 📘 {#t-block}

- 值类型：`number` / `string`
- 说明：方块类型 id（如 `100`）或预制体 id。
- 源码用量：**11** 条，例如 `DelayPlaceBlock:blockId`、`Reproduction:viviparousRepBlock`、`Reproduction:oviparousRepBlock`

**该类型专属的字段**

| 字段 | 类型 | 说明 | 默认 / 备注 |
| --- | --- | --- | --- |
| [`disable`](#fd-disable) | `ComponentUITouchEvent.*` | 触控事件禁用标记 `ComponentUITouchEvent.*` | UI 类组件用 |
| `format` | `string` | 数值的显示格式：`"%.0f米"`、`"%.1f"`、`"%d"` | 默认无后缀 |
| `maxValue` | `number` / `table` | 最大值；同 `minValue` | 默认无上限 |
| `minValue` | `number` / `table` | 最小值；Vec3 可整体给一个数，也可按分量给 `{x,y,z}` | 默认无下限 |
| `stride` | `number` | 滑动条 / 输入框的步长（`0.1` 表示一位小数） | 默认 1 |

**可配的 `style` 控件**（`ComponentUIStyle.*`，共 1 个）

| 样式 | 说明 | 组件源码用量 |
| --- | --- | --- |
| `ComponentUIStyle.NumberButton` | 步进按钮（`+ / -`） | 1 |

配置举例：

```lua
{
    type = Mini.Block,
    default = 100,
    displayName = "方块",
    sort = 1,
}
```

#### **`Mini.MobType`** · 生物类型 📘 {#t-mobtype}

- 值类型：`number` / `string`
- 说明：生物类型 id（如 `3400`）或预制体 id；编辑器里是生物选择器。
- 源码用量：**7** 条，例如 `GiantBossTransition:summonMobId`、`Grow:targetAdultId`、`HumanoidTransition:phase2MobId`

- 控件样式：该类型没有专属的 `ComponentUIStyle`，用默认控件。

配置举例：

```lua
{
    type = Mini.MobType,
    default = 3400,
    displayName = "生物",
    sort = 1,
}
```

#### **`Mini.Mob`** · 生物实例 {#t-mob}

- 值类型：`number`
- 说明：生物**实例**的对象 id（不是生物类型），一般由事件/触发器取得。
- 源码用量：组件源码里暂未把它用作属性类型，可作值/参数类型使用。

- 控件样式：该类型没有专属的 `ComponentUIStyle`，用默认控件。

配置举例：

```lua
{
    type = Mini.Mob,
    default = 0,          -- 生物实例的对象 id，运行时由事件拿到
    displayName = "目标生物",
    sort = 1,
}
```

#### **`Mini.Effect`** · 特效 📘 {#t-effect}

- 值类型：`number` / `string`
- 说明：特效类型 id（如 `1051`）。
- 源码用量：**44** 条，例如 `BroomFly:tailEffect`、`DropItem:timedDropEffect`、`DropItem:interactionDropEffect`

**可配的 `style` 控件**（`ComponentUIStyle.*`，共 1 个）

| 样式 | 说明 | 组件源码用量 |
| --- | --- | --- |
| `ComponentUIStyle.Effect` | ⚠️ 源码里这么写，但 `ComponentUIStyle` 没有这个样式（取值为 `nil`） | 1 |

配置举例：

```lua
{
    type = Mini.Effect,
    default = 1051,
    displayName = "特效",
    sort = 1,
}
```

#### **`Mini.Sound`** · 音效 📘 {#t-sound}

- 值类型：`number` / `string`
- 说明：音效类型 id（如 `10713`）。
- 源码用量：**32** 条，例如 `DropItem:timedDropSound`、`DropItem:interactionDropSound`、`Feed:succSound`

**该类型专属的字段**

| 字段 | 类型 | 说明 | 默认 / 备注 |
| --- | --- | --- | --- |
| [`blackList`](#fd-blacklist) | `table` | 资源黑名单（排除这些） | 进阶 |
| [`whiteList`](#fd-whitelist) | `table` | 资源白名单（只允许选这些） | 进阶 |

- 控件样式：该类型没有专属的 `ComponentUIStyle`，用默认控件。

配置举例：

```lua
{
    type = Mini.Sound,
    default = 10713,
    displayName = "出场音效",
    sort = 1,
}
```

#### **`Mini.Picture`** · 图片 📘 {#t-picture}

- 值类型：`string`
- 说明：图片 id，字符串形式 `"资源类型_资源ID"`（如 `"0_22034"`）。
- 源码用量：**7** 条，例如 `DropItem:interactionDropIcon`、`UIBillboard:image`、`UIBillboard:progressImage`

**该类型专属的字段**

| 字段 | 类型 | 说明 | 默认 / 备注 |
| --- | --- | --- | --- |
| [`filterAuditStatus`](#fd-filterauditstatus) | `boolean` | 引擎 / 编辑器支持该字段，但没有官方或注释说明它的语义 | 例：`progressImage:uibillboard.lua` |
| [`children`](#fd-children) \* | `table` | 联动/分组：本属性被选中（或分组展开）时要一起显示哪些属性，元素写属性名字符串 | 配 `Jump` / `Title` 用 |

> 带 `*` 的字段组件源码里没有配过，但在**编辑器 / 模组工具**的属性定义里有真实用例（`framework/mod/**`），所以同样适用于该类型。

**可配的 `style` 控件**（`ComponentUIStyle.*`，共 2 个）

| 样式 | 说明 | 组件源码用量 |
| --- | --- | --- |
| `ComponentUIStyle.SinglePicture` | 单图选择 | — |
| `ComponentUIStyle.SkyPicture` | 天空图片 | — |

配置举例：

```lua
{
    type = Mini.Picture,
    default = "0_22034",
    displayName = "项目图标",
    sort = 1,
}
```

#### **`Mini.Model`** · 外观 📘 {#t-model}

- 值类型：`string`
- 说明：模型 id（如 `"mob_3510"`）。
- 源码用量：**3** 条，例如 `Model:model`、`Reproduction:reproductionEggModelId`、`Demo:Model`

**可配的 `style` 控件**（`ComponentUIStyle.*`，共 2 个）

| 样式 | 说明 | 组件源码用量 |
| --- | --- | --- |
| `ComponentUIStyle.AvatarPart` | 角色部件 | — |
| `ComponentUIStyle.BlockModel` | 方块模型 | — |

配置举例：

```lua
{
    type = Mini.Model,
    default = "mob_3510",
    displayName = "外观",
    sort = 1,
}
```

#### **`Mini.Material`** · 材质 {#t-material}

- 值类型：`string`
- 说明：材质资源 id，字符串形式（如 `"mat_79000203"`）。
- 源码用量：**1** 条，例如 `Demo:Material`

- 控件样式：该类型没有专属的 `ComponentUIStyle`，用默认控件。

配置举例：

```lua
{
    type = Mini.Material,
    default = "mat_79000203",
    displayName = "材质",
    sort = 1,
}
```

#### **`Mini.Buff`** · 状态 📘 {#t-buff}

- 值类型：`number` / `string`
- 说明：状态（Buff）类型 id（如 `6002`）或预制体 id。
- 源码用量：**48** 条，例如 `SkillTrapBlock:buff`、`ApplyBuffStatus:status`、`AshenEmberEffect:judgeStatus`

- 控件样式：该类型没有专属的 `ComponentUIStyle`，用默认控件。

配置举例：

```lua
{
    type = Mini.Buff,
    default = 6002,
    displayName = "状态",
    sort = 1,
}
```

#### **`Mini.Tag`** · 标签 {#t-tag}

- 值类型：`string`
- 说明：标签名，配合标签筛选使用；也常作为 `itemType` 组成标签数组。
- 源码用量：组件源码里暂未把它用作属性类型，可作值/参数类型使用。

- 控件样式：该类型没有专属的 `ComponentUIStyle`，用默认控件。

配置举例：

```lua
{
    type = Mini.Tag,
    default = "",
    displayName = "标签",
    sort = 1,
}
```

#### **`Mini.ModelAction`** · 模型动作 {#t-modelaction}

- 值类型：`string`
- 说明：模型动作名，从模型的动作列表里选，值是动作 id 字符串。
- 源码用量：**38** 条，例如 `BroomFly:playerRideAnim`、`BroomFly:rideIdleAirAnim`、`BroomFly:rideFlyAnim`

- 控件样式：该类型没有专属的 `ComponentUIStyle`，用默认控件。

配置举例：

```lua
{
    type = Mini.ModelAction,
    default = "110273",
    displayName = "坐骑飞行动作",
    sort = 1,
}
```

#### **`Mini.Blueprint`** · 蓝图 {#t-blueprint}

- 值类型：`number` / `string`
- 说明：蓝图资源 id。
- 源码用量：组件源码里暂未把它用作属性类型，可作值/参数类型使用。

- 控件样式：该类型没有专属的 `ComponentUIStyle`，用默认控件。

配置举例：

```lua
{
    type = Mini.Blueprint,
    default = 10,
    displayName = "蓝图",
    sort = 1,
}
```

#### **`Mini.SkeletonPoint`** · 骨骼挂点 {#t-skeletonpoint}

- 值类型：`string`
- 说明：骨骼挂点名（坐骑/挂件用来定位挂点），值是挂点序号字符串。
- 源码用量：**1** 条，例如 `Ride:rideBone`

- 控件样式：该类型没有专属的 `ComponentUIStyle`，用默认控件。

配置举例：

```lua
{
    type = Mini.SkeletonPoint,
    default = "200",
    displayName = "坐骑挂点",
    sort = 1,
}
```

#### **`Mini.BiomeType`** · 生物群系 {#t-biometype}

- 值类型：`number`
- 说明：生物群系类型 id。
- 源码用量：组件源码里暂未把它用作属性类型，可作值/参数类型使用。

- 控件样式：该类型没有专属的 `ComponentUIStyle`，用默认控件。

配置举例：

```lua
{
    type = Mini.BiomeType,
    default = 1,
    displayName = "生物群系",
    sort = 1,
}
```

#### **`Mini.PlayerType`** · 玩家类型 {#t-playertype}

- 值类型：`string`
- 说明：玩家类型标识（如世界规则里的「默认玩家」）。
- 源码用量：**1** 条，例如 `WorldRuleStartMode:defaultPlayer`

- 控件样式：该类型没有专属的 `ComponentUIStyle`，用默认控件。

配置举例：

```lua
{
    type = Mini.PlayerType,
    default = "template_player",
    displayName = "玩家类型",
    sort = 1,
}
```

#### **`Mini.CustomMsg`** · 自定义消息 {#t-custommsg}

- 值类型：`string`
- 说明：自定义消息名，常与 `startMsg` / `stopMsg` 一起做消息联动；消息名由引擎侧给出时，用 `Get` 钩子代理。
- 源码用量：**5** 条，例如 `Physics:collideMsg`、`Physics:enterMsg`、`Physics:leaveMsg`

- 控件样式：该类型没有专属的 `ComponentUIStyle`，用默认控件。

配置举例：

```lua
{
    type = Mini.CustomMsg,
    displayName = "碰撞消息",
    sort = 1,
    Get = function (self)               -- 消息名来自别的组件时用 Get 代理
        if self.physicsCmp then
            return self.physicsCmp:GetCollideMsg()
        end
    end,
}
```

#### **`Mini.SkyBox`** · 天空盒 {#t-skybox}

- 值类型：`number` / `string`
- 说明：天空盒资源 id（世界规则类组件用）。
- 源码用量：**2** 条，例如 `WorldRuleSkybox:skybox`、`PlanetEnvironmentSetting:skybox`

- 控件样式：该类型没有专属的 `ComponentUIStyle`，用默认控件。

配置举例：

```lua
{
    type = Mini.SkyBox,
    default = 0,
    displayName = "天空盒",
    sort = 1,
    Set = function (self, value)        -- 属性一变就同步给引擎
        self:SetSkybox(value)
    end,
}
```

#### **`Mini.SkyBoxFilter`** · 天空盒滤镜 {#t-skyboxfilter}

- 值类型：`number` / `string`
- 说明：天空盒滤镜 id。
- 源码用量：**2** 条，例如 `WorldRuleSkybox:filter`、`PlanetEnvironmentSetting:filter`

- 控件样式：该类型没有专属的 `ComponentUIStyle`，用默认控件。

配置举例：

```lua
{
    type = Mini.SkyBoxFilter,
    default = 0,
    displayName = "天空盒滤镜",
    sort = 2,
}
```

#### **`Mini.Action`** · 动作 {#t-action}

- 值类型：userdata（`Mini.Action`）
- 说明：一条动作配置（直线/圆周/摆动/路径/缩放…）。单独用得少，常见写法是`type = Mini.Array, itemType = Mini.Action` 配一串动作。字段是固定的，由 `Mini.Action(data)` 补齐默认值，也可以用 `:ToTable()` 整体取出。
- 源码用量：组件源码里暂未把它用作属性类型，可作值/参数类型使用。

- 控件样式：该类型没有专属的 `ComponentUIStyle`，用默认控件。

配置举例：

```lua
-- 单个动作值（数组用法：type = Mini.Array, itemType = Mini.Action）
{
    type = Mini.Action,
    default = Mini.Action({
        actionType = Mini.Action.ActionType.Line,
        runTime = 3,
        distance = 6,
    }),
    displayName = "动作",
    sort = 1,
}
```

**`Mini.Action` 的固定字段**（`Mini.Action(data)` 里没给的部分会按下表补默认值）

| 字段 | 默认值 | 说明 |
| --- | --- | --- |
| `actionType` | `ActionType.Line` | 动作类型，见下方常量 |
| `isEnable` | `true` | 是否启用 |
| `isLoop` | `true` | 是否循环 |
| `goBackType` | `GoBackType.GoBack` | 播完后怎么回去 |
| `beginType` | `BeginType.Now` | 从什么时刻开始播 |
| `relativeType` | `RelativeType.Local` | 相对世界坐标还是本地坐标 |
| `speedX / speedY / speedZ` | `2 / 0 / 0` | 各轴速度 |
| `angleX / angleY / angleZ` | `0 / 60 / 0` | 各轴角度（圆周/摆动类动作） |
| `runTime` | `3` | 单次动作时长（秒） |
| `distance` | `6` | 位移距离 |
| `delayTime` | `0` | 开始前延迟 |
| `endWaitTime` | `0` | 结束后等待 |
| `scale / scaleX / scaleY / scaleZ` | `1` | 缩放类动作的比例 |
| `paths` | `Mini.Array(Mini.PathPoint)` | 路径点数组（`Path` 类型动作用） |
| `toFistTime` | `1` | 到达首个路径点的时间（源码拼写如此） |
| `displayName` | 自动生成 | 条目显示名 |
| `startMsg / stopMsg` | `nil` | 开始/结束时派发的消息名 |

**`Mini.Action` 的常量表**

- `Mini.Action.ActionType`：`Line` = 1、`Circle` = 2、`Pendulum` = 3、`Path` = 4、`Scale` = 5、`ScaleAll` = 6
- `Mini.Action.BeginType`：`Now` = 1、`Msg` = 2、`PreActionBegin` = 3、`PreActionEnd` = 4
- `Mini.Action.RelativeType`：`Local` = 1、`World` = 2
- `Mini.Action.GoBackType`：`None` = 1、`ToBeginNow` = 2、`GoBack` = 3、`GoToBegin` = 4

### 2.5 没有源码用例的样式 {#attr-style-rest}

下面这 **27** 个样式在全部 713 个 lua 里都没有 `style = ComponentUIStyle.X` 的配对用例，**无法从源码确定它适用于哪种属性类型**，因此没有放进上面各类型小节。名字与含义仅供参考：

| 样式 | 含义推测 |
| --- | --- |
| `ComponentUIStyle.FilterPicture` | 滤镜图片 |
| `ComponentUIStyle.Icon` | 图标选择器 |
| `ComponentUIStyle.OnlyCustomPicture` | 仅自定义图片 |
| `ComponentUIStyle.CustomMaterial` | 自定义材质 |
| `ComponentUIStyle.EffectMaterial` | 特效材质 |
| `ComponentUIStyle.Tag` | 标签选择器 |
| `ComponentUIStyle.AIModelItem` | AI 模型条目 |
| `ComponentUIStyle.AIModelArray` | AI 模型数组 |
| `ComponentUIStyle.ItemModel` | 道具模型 |
| `ComponentUIStyle.PathPoint` | 单个路径点 |
| `ComponentUIStyle.Paths` | 路径点列表 |
| `ComponentUIStyle.PreViewButton` | 预览按钮 |
| `ComponentUIStyle.ModelAttrArray` | 模型属性数组 |
| `ComponentUIStyle.ActionItem` | 动作条目 |
| `ComponentUIStyle.EnumControllerHideValue` | 分段控制器（不显示数值） |
| `ComponentUIStyle.Vector3Selector` | 三格输入 + 场景拾取器 |
| `ComponentUIStyle.ParticleModuleItem` | 粒子模块条目 |
| `ComponentUIStyle.TitleParticleEdit` | 粒子标题编辑 |
| `ComponentUIStyle.NumberOnlyRandom` | 输入框 + 随机按钮 |
| `ComponentUIStyle.Number` | 数值默认控件 |
| `ComponentUIStyle.ArrayParticleBrusts` | 粒子爆发数组 |
| `ComponentUIStyle.ArrayImportAnimation` | 导入动画数组 |
| `ComponentUIStyle.ArrayBurstItem` | （名字自解释） |
| `ComponentUIStyle.SkyTexture` | 天空贴图 |
| `ComponentUIStyle.SunMoonTexture` | 日月贴图 |
| `ComponentUIStyle.GalaxyTexture` | 星空贴图 |
| `ComponentUIStyle.Curve` | 曲线编辑器 |

### 2.6 只在触发器参数里出现的类型 {#attr-types-rest}

下面这些 `Mini.*` 在 `paramstypedef.lua` 里有定义，但**不作为组件属性的 `type`**（组件源码里 0 次声明），主要出现在触发器/事件的参数与返回值里：

`Mini.PathPoint`、`Mini.Prefab`、`Mini.ComponentType`、`Mini.ColorGrandient`、`Mini.UIProject`、`Mini.EntityType`、`Mini.Emitter`、`Mini.LineAnimation`、`Mini.UiElement`、`Mini.UiState`、`Mini.ThrowItem`、`Mini.DropItem`、`Mini.Object`、`Mini.Role`、`Mini.Entity`、`Mini.Area`、`Mini.Player`

## 三、属性函数 {#attr-funcs}

这些函数挂在 `Mini.<类型>` 上，mod 脚本可以直接调用。**只列脚本可调用的公开函数**——`GetRefType`、`IsValueOfType`、`IsInstance`、`IsValid`、`AddEvent` / `SetIsTriggerEvent` / `ClearEvent`、`TreeJsonUnSerialize`、`Action:SetProperty`（编辑器专用）等引擎内部方法一律不列。

```lua
-- 最常用的两个：
local raw = Mini.Vec2.Serialize(v)        -- {v.x, v.y}，可安全存档/传参
local v2  = Mini.Vec2.UnSerialize(raw)    -- 还原成向量
```

### 3.1 数组：`Mini.Array` {#fn-array}

构造：`Mini.Array(itemType)` 或 `Mini.Array(itemType, v1, v2, …)`；`itemType` 传元素类型表（如 `Mini.Number`、`Mini.CustomData`）。

| 函数 | 返回 | 说明 |
| --- | --- | --- |
| `:GetItemType()` | `Mini.*` | 数组元素类型（即声明里的 `itemType`） |
| `:Size()` | `number` | 条目数 |
| `:GetValue(index)` | `any` / `nil` | 取第 `index` 项；越界返回 `nil` |
| `:SetValue(value, index)` | `boolean` | 写第 `index` 项；`index` 等于 `Size()+1` 时等同追加；元素类型不符返回 `false` |
| `:Insert(value, index)` | `boolean` | 在第 `index` 项前插入（`index` 越界则追加到末尾） |
| `:InsertValues(values, index)` | `table` | 批量插入，返回真正插入成功的值列表 |
| `:Replace(index, value)` | — | 替换第 `index` 项（越界时什么都不做） |
| `:Remove(index)` | `any` | 删除第 `index` 项，返回被删掉的值 |
| `:Clear()` | — | 清空所有条目 |
| `:MoveTo(oldIdx, newIdx)` | `boolean` | 把第 `oldIdx` 项移动到第 `newIdx` 位 |
| `:GetAllValue()` | `table` | 拷贝成普通 Lua 数组（最常用的取值方式） |
| `:GetIndexByValue(value)` | `number` / `nil` | 找到第一个等于 `value` 的位置 |
| `:HasValue(value)` | `boolean` | 是否包含 `value` |
| `:GetCountByValue(value)` | `number` | `value` 出现了几次 |
| `:RemoveByValue(value)` | `number` | 删掉所有等于 `value` 的项，返回删除个数 |
| `:RemoveByValues(values)` | `table` | 批量删除，返回实际删到的值列表 |
| `:ReplaceValue(newValue, oldValue)` | `number` | 把 `oldValue` 全部换成 `newValue`，返回替换个数 |
| `:IncreasesValue(value, index)` | `boolean` | 仅数值数组：第 `index` 项 `+= value` |
| `:Sort(isUp)` | `boolean` | `true` 升序、其它降序；Color / Vec3 / Bool 数组返回 `false` |
| `:GetMax()` / `:GetMin()` | `number` / `nil` | 仅数值数组，其它类型返回 `nil` |
| `:RandomValue()` | `any` / `nil` | 随机取一项 |
| `:ToTable()` | `table` | 转成 `{ itemType = 类型枚举, size = 条目数, list = { {default=值}, … } }` |
| `:Copy()` | `Mini.Array` | 逐项 `Serialize` / `UnSerialize` 的深拷贝 |
| `Mini.Array.Serialize(arr)` | `table` | 序列化成三元素数组 `{ 元素类型枚举, 条目数, 值列表 }`（引擎存档用的格式，跨脚本传数组也建议走它） |
| `Mini.Array.UnSerialize(data)` | `Mini.Array` | 把上面这个三元素数组还原成数组对象 |

### 3.2 结构体：`Mini.CustomData` {#fn-customdata}

构造：`Mini.CustomData({ 字段 = 值, … })`。字段直接 `value.字段名` 读写。

| 函数 | 返回 | 说明 |
| --- | --- | --- |
| `:ToTable()` | `table` | 转成 `{ 字段名 = { default = 值 } }` |
| `:GetKeys()` | `table` | 所有字段名组成的数组（遍历字段用） |
| `:CopyToTable()` | `table` | 浅拷贝成 `{ 字段名 = 值 }` |
| `:Copy()` | `Mini.CustomData` | 深拷贝 |
| `Mini.CustomData.Serialize(cd)` | `table` | 序列化成 `{ { 字段名, 类型枚举, 值 }, … }` |
| `Mini.CustomData.UnSerialize(data)` | `Mini.CustomData` | 反序列化 |

### 3.3 枚举：`Mini.Enum` {#fn-enum}

构造：`Mini.Enum({ KEY = { value = 值, displayName = 名, sort = 序号 }, … })`；也支持 `KEY = 数字` 的简写。返回值既是枚举表，也是属性 `type`。

| 函数 | 返回 | 说明 |
| --- | --- | --- |
| `:IsValue(value)` | `boolean` | `value` 是否是该枚举的某个取值 |
| `:GetDefault()` | `any` | 取枚举里的一个值（`pairs` 顺序，不保证是声明里的第一项，所以 `default` 建议显式写 `枚举.KEY`） |
| `:ToTable()` | `table` / `nil` | 转成 `{ KEY = value }`；空枚举返回 `nil` |
| `:GetDes(key)` | `string` / `nil` | 该 KEY 的 `displayName` |
| `:GetSort(key)` | `number` / `nil` | 该 KEY 的 `sort` |
| `:GetDef()` | `table` | `{ KEY = { name = 显示名, sort = 序号 } }` 的深拷贝 |
| `Mini.Enum.Serialize(v)` / `UnSerialize(v)` | `number` / `string` | 原样返回（枚举值本身就是 string/number） |

### 3.4 多开关：`Mini.CheckList` {#fn-checklist}

构造：`Mini.CheckList({ key = true, … })`。

| 函数 | 返回 | 说明 |
| --- | --- | --- |
| `:IsCheck(key)` | `boolean` | 某一项是否被勾选 |
| `:SetCheck(key, isCheck)` | — | 设置某一项 |
| `:ToTable()` | `table` | 原始 `{ key = boolean }` 表 |
| `Mini.CheckList.Serialize(v)` / `UnSerialize(v)` | `table` / `Mini.CheckList` | 存档往返 |

### 3.5 向量：`Mini.Vec2` / `Mini.Vec3` {#fn-vector}

构造：`Mini.Vec2(x, y)` / `Mini.Vec3(x, y, z)`，也可以传 `{x=, y=, z=}` 的表。

| 函数 | 返回 | 说明 |
| --- | --- | --- |
| `:ToTable()` | `table` | 转成 `{ x =, y = }` / `{ x =, y =, z = }` |
| `:Lenght()` | `number` | 模长（源码拼写是 `Lenght`，不是 Length） |
| `:Normalized()` | — | **原地**归一化：改自己，不返回新值 |
| `:lerp(posOrigin, posTarget, t)` | `nil` | ⚠️ 源码里是空实现，调用没有任何效果 |
| `Mini.Vec2.Serialize(v)` | `table` | 转成两元素数组 `{ x, y }` |
| `Mini.Vec3.Serialize(v)` | `table` | 转成三元素数组 `{ x, y, z }`（存档/网络传输常用） |
| `Mini.Vec2.UnSerialize(t)` / `Mini.Vec3.UnSerialize(t)` | `Mini.Vec2` / `Mini.Vec3` | 把上面的数组还原成向量 |
| 运算符 | `Mini.Vec3` | `+` `-` `*` `/` `==`（逐分量运算；Vec2 只有 `+` `-` `==`） |

### 3.6 颜色：`Mini.Color` {#fn-color}

构造：`Mini.Color(r, g, b, a)`（0–255），也可以传 `{ r =, g =, b =, a = }`；预置常量：`Mini.Color.WHITE` / `BLACK` / `RED` / `GREEN` / `BLUE` / `YELLOW` / `ORANGE`。

| 函数 | 返回 | 说明 |
| --- | --- | --- |
| `:ToTable()` | `table` | 转成 `{ r =, g =, b =, a = }` |
| `Mini.Color.Serialize(c)` | `table` | 转成四元素数组 `{ r, g, b, a }`；传颜色渐变（颜色段数组）时原样深拷贝返回 |
| `Mini.Color.UnSerialize(t)` | `Mini.Color` | 把四元素数组还原成颜色 |

### 3.7 基础值：`Mini.String` / `Mini.Number` / `Mini.Bool` {#fn-scalar}

这三个类型本身就是「把值规整一下」的构造器：`Mini.String(v)` → `v or ""`、`Mini.Number(v)` → `v or 0`、`Mini.Bool(v)` → `v`（`nil` 时为 `true`）。

| 函数 | 返回 | 说明 |
| --- | --- | --- |
| `Mini.String.Serialize(v)` / `UnSerialize(v)` | `string` / `nil` | 是字符串则原样返回，否则 `nil` |
| `Mini.Number.Serialize(v)` / `UnSerialize(v)` | `number` / `nil` | 是数字则原样返回，否则 `nil` |
| `Mini.Bool.Serialize(v)` / `UnSerialize(v)` | `boolean` / `nil` | 是布尔则原样返回，否则 `nil` |

### 3.8 资源类型：`CreateDefault()` 与序列化 {#fn-res}

所有资源引用类型（`Mini.Item`、`Mini.Sound`、`Mini.Picture` …）都支持：

| 函数 | 返回 | 说明 |
| --- | --- | --- |
| `Mini.X.CreateDefault()` | 见下表 | 该类型的兜底默认值（引擎补默认值时用） |
| `Mini.X.Serialize(v)` | `number` / `string` | 原样返回（资源引用本身就是 id） |
| `Mini.X.UnSerialize(v)` | 同左 | 原样返回 |

`CreateDefault()` 的返回值（沿继承链得出，`—` 表示继承基类）：

| 类型 | `CreateDefault()` | 值域 |
| --- | --- | --- |
| `Mini.Item` | `11012` | `number` / `string` |
| `Mini.Block` | `100` | `number` / `string` |
| `Mini.MobType` | `3400` | `number` / `string` |
| `Mini.Mob` | `0` | `number` |
| `Mini.Effect` | `""` | `number` / `string` |
| `Mini.Sound` | `10947` | `number` / `string` |
| `Mini.Picture` | `10001` | `number` / `string` |
| `Mini.Model` | `""` | `string` |
| `Mini.Material` | `""` | `string` |
| `Mini.Buff` | `40001` | `number` / `string` |
| `Mini.Tag` | `""` | `string` |
| `Mini.ModelAction` | `""` | `string` |
| `Mini.Blueprint` | `""` | `number` / `string` |
| `Mini.SkeletonPoint` | `""` | `string` |
| `Mini.BiomeType` | `1` | `number` |
| `Mini.PlayerType` | `""` | `string` |
| `Mini.CustomMsg` | `""` | `string` |
| `Mini.SkyBox` | `0` | `number` / `string` |
| `Mini.SkyBoxFilter` | `0` | `number` / `string` |

## 四、跨组件读写属性 {#attr-access}

从别的组件/对象上读写属性，用触发器服务 `Trigger.Component`（完整 21 个接口见 [Trigger·Component](trigger/Component.md)）。与属性直接相关的 4 个：

| 接口 | 签名 | 返回 | 说明 |
| --- | --- | --- | --- |
| `GetComponentProperty` | `(object, cmpName, property)` | `any` / `nil` | 取对象上某组件的属性；组件或属性不存在返回 `nil` |
| `SetComponentProperty` | `(object, cmpName, property, value)` | `boolean` | 等价于 `cmp[property] = value`（会走 `Set` 钩子），成功返回 `true` |
| `IncreasesComponentProperty` | `(object, cmpName, property, value)` | `boolean` | 数值自增：`cmp[property] = cmp[property] + value` |
| `GetBlockComponentPropertyByPos` | `(pos, cmpName, property)` | `any` / `nil` | 按方块坐标定位方块组件再读属性（`pos = {x=,y=,z=}`，可带 `worldId`） |

```lua
local pos = { x = 10, y = 64, z = 10 }

local speed = Trigger.Component:GetComponentProperty(objid, "Move", "speed")
Trigger.Component:SetComponentProperty(objid, "Move", "speed", 20)
Trigger.Component:IncreasesComponentProperty(objid, "Move", "speed", 5)
local fuel  = Trigger.Component:GetBlockComponentPropertyByPos(pos, "Furnace", "fuel")
```

> `object` 既可以传对象表，也可以传对象 id。`permission = Private` 的属性不会出现在触发器/官方组件的属性查询里。

## 五、常见问题 {#attr-faq}

??? question "`self.key` 读出来是 nil？"

    - 属性名拼错，或写在了 `propertys` 之外的表里（只有 `propertys` 的 key 会成为属性）。
    - 在 `Init` 之前访问属性（此时还没读档），用 `default` 兜底或放到 `OnLoad`/`OnStart`。

??? question "改了属性，引擎没反应？"

    属性表只是编辑器/存档层，**不会自动同步给引擎**。凡是需要驱动引擎的属性，都要在声明里写 `Set = function (self, value) self:SetXxx(value) end`。

??? question "数组属性遍历报错 / 拿不到长度？"

    它是 userdata：用 `arr[i]`、`ipairs(arr)`、`arr:Size()`、`arr:GetAllValue()`；不要用 `pairs()`。

??? question "枚举属性的 `default` 写成裸数字，编辑器报错？"

    `type` 写枚举表、`default` 写 `枚举.KEY`。裸数字能跑但丢失语义，以后改枚举值时会跟着错。

??? question "属性在编辑器里不显示？"

    检查 `hide = true`、`editPermission = CmpUIPermission.Hide`、`visibleFunc` 是否返回了 `false`；另外 `children` 里的属性只有父开关打开（或父分组展开）时才显示。

??? question "属性在触发器/官方组件查询里看不到？"

    `permission = CmpProPermission.Private` 的属性不可见、`Read` 的只读，`isSave = false` 的属性也不进存档结构。

## 六、附：官方 Wiki 未描述的字段 {#attr-extra}

官方 Wiki《组件属性》的配置举例里，实际只出现了这些字段：`default`、`displayName`、`displayNames`、`format`、`maxLength`、`maxValue`、`minValue`、`multiLine`、`sort`、`stride`、`style`、`tips`、`type`。

下面这些字段官方文档里**一个字都没写**，信息全部来自全库属性块的真实声明（`components/**` 的组件 + `framework/mod/**` 编辑器/模组工具）；「出现在」列是该字段在各类型声明里出现的次数，示例取自源码真实片段。上文表格里的这些字段名都是链接，指到这里的对应条目。

### 6.1 显示与布局 {#fd-cat-1}

| 字段 | 取值类型 | 说明 | 默认 / 备注 | 出现在 |
| --- | --- | --- | --- | --- |
| <a id="fd-hide"></a>`hide` | `boolean` | 在编辑器里隐藏该属性 | 内部属性常用 | `Mini.Number`(67)、`Mini.String`(11)、`枚举表`(7) |
| <a id="fd-showtitle"></a>`showTitle` | `boolean` | 显示该属性的标题栏 | 进阶 | `Mini.CheckList`(3)、`枚举表`(3) |
| <a id="fd-shrink"></a>`shrink` | `boolean` | 分组可折叠 | 进阶 | `Mini.GroupView`(84) |
| <a id="fd-onlytitle"></a>`onlyTitle` | `boolean` | 只显示标题、不显示内容 | 进阶 | `Mini.GroupView`(81) |
| <a id="fd-canedit"></a>`canEdit` | `boolean` | 是否允许编辑 | 默认 true | `Mini.Array`(7) |
| <a id="fd-visiblefunc"></a>`visibleFunc` | `function` | `function(self) return bool end`：动态决定是否显示 | 进阶 | `Mini.Number`(1) |
| <a id="fd-description"></a>`description` | `string` | 长说明文本，显示在属性标题右侧 | 可选 | `Mini.Bool`(1) |
| <a id="fd-children"></a>`children` | `table` | 联动/分组：本属性被选中（或分组展开）时要一起显示哪些属性，元素写属性名字符串 | 配 `Jump` / `Title` 用 | `Mini.GroupView`(148)、`枚举表`(113)、`Mini.Bool`(80) |
| <a id="fd-output"></a>`output` | `table` | 只读输出型属性的展示格式（`format` + `children`） | 进阶 | `Mini.GroupView`(8)、`Mini.Array`(3) |
| <a id="fd-initsort"></a>`initSort` | `number` | 初始化顺序（与 `sort` 配合控制读档后谁先赋值） | 少量组件使用 | `Mini.Array`(8)、`Mini.Number`(8)、`枚举表`(6) |
| <a id="fd-displaycolors"></a>`displayColors` | `table` | 颜色属性的可选色板（`{r,g,b,a}` 数组） | 进阶 | `Mini.Vec3`(3) |

**示例**

**`hide`** —— 属性不再出现在组件面板上，但声明本身依然生效——脚本里 `self.xxx` 照常可读，值也照常进存档（除非再写 `isSave = false`）。适合放内部中间量。

```lua
runSpeed = {
    type = Mini.Number,
    default = 0,
    minValue = -1,
    format = "%.1f",
    hide = true,          -- 面板上不显示
    sort = 8,
}
```

**`showTitle`** —— 给「一列子项」型的属性（多开关、数组）在顶部补一行属性名，否则子项挤在一起看不出这组是什么。

```lua
checkList = {
    type = Mini.CheckList,
    displayName = "开关列表",
    showTitle = true,     -- 顶部显示「开关列表」这一行标题
    checkListDef = {
        jump = { displayName = "二段跳", default = true, sort = 1 },
    },
}
```

**`shrink`** —— 控制分组是否可折叠收起；`false` 表示默认展开、不折叠（源码里大多显式写 `false`）。

```lua
activationGroup = {
    type = Mini.GroupView,
    style = ComponentUIStyle.Title,
    displayName = "主动技能",
    sort = 3,
    shrink = false,                                       -- 不折叠
    children = { "walkingAbility", "flyingAbility" },
}
```

**`onlyTitle`** —— 让这个分组只当标题用：不显示任何内容，属性只起分隔作用。

```lua
gAnimationTitle = {
    type = Mini.GroupView,
    style = ComponentUIStyle.Title,
    displayName = "动画表现",
    sort = 16,
    onlyTitle = true,     -- 只显示标题，不显示内容
}
```

**`canEdit`** —— 数组属性是否允许在面板上增删/编辑条目；设为 `false` 就是只读列表。

```lua
actionArray = {
    type = Mini.Array,
    itemType = Mini.Action,
    displayName = "动作",
    canEdit = true,       -- 允许增删条目
    maxNum = 20,
    sort = 2,
}
```

**`visibleFunc`** —— 动态决定这个属性显不显示：返回 `true` 才出现在面板上。用来做「开了 A 才需要填 B」这种不进 `children` 的条件联动。

```lua
areaDamageRange = {
    type = Mini.Number,
    displayName = "范围伤害半径",
    sort = 7,
    visibleFunc = function (self)
        return self.enableAreaDamage       -- 没开范围伤害就不显示
    end,
}
```

**`description`** —— 比 `tips` 更长的一段说明，显示在属性标题右侧，用来写「这个值是干什么的」。

```lua
enableAreaDamage = {
    type = Mini.Bool,
    displayName = "范围伤害",
    default = false,
    description = "开启后对命中目标周围所有目标造成伤害",
    sort = 6,
}
```

**`children`** —— 最常用的联动字段：本属性打开（或分组展开）时，才显示 `children` 里列出的属性。元素写**属性名**（字符串），不是属性表。

```lua
enableCollider = {
    type = Mini.Bool,
    style = ComponentUIStyle.Jump,      -- Jump 才会展开子项
    displayName = "启用碰撞",
    sort = 1,
    children = { "colliderShape" },     -- 勾选后才显示它
}
```

**`output`** —— 只影响「属性收起时显示什么摘要」，不会改变属性本身的值。常与 `children` 配对：收起状态下把子属性的当前值显示出来。

```lua
colliderEnable = {
    type = Mini.Bool,
    style = ComponentUIStyle.Jump,
    displayName = "碰撞",
    children = { "colliderShape" },
    output = {
        format = " %s",                 -- 摘要的格式
        children = { "colliderShape" }, -- 收起时显示这个子属性的值
    },
}
```

**`initSort`** —— `sort` 管面板上的先后顺序，`initSort` 管**读档时谁先赋值**（越大越晚）。只在属性之间互相依赖时需要。

```lua
boxCenter = {
    type = Mini.Vec3,
    initSort = 100,       -- 读档时最后才赋值
    isSave = false,
    sort = 26,
    stride = 0.01,
    format = "%.2f",
}
```

**`displayColors`** —— 给颜色/颜色向量属性限定可选色板，元素是 `{r,g,b,a}`（0–255）。

```lua
tint = {
    type = Mini.Vec3,
    displayName = "染色",
    sort = 4,
    displayColors = {
        { r = 255, g = 63, b = 63,  a = 255 },
        { r = 63,  g = 255, b = 63, a = 255 },
        { r = 63,  g = 63, b = 255, a = 255 },
    },
}
```

### 6.2 数组与结构体扩展 {#fd-cat-2}

| 字段 | 取值类型 | 说明 | 默认 / 备注 | 出现在 |
| --- | --- | --- | --- | --- |
| <a id="fd-maxnum"></a>`maxNum` | `number` | 数组最多条目数 | 数组属性常用 | `Mini.Array`(124) |
| <a id="fd-itemtype"></a>`itemType` | `Mini.*` | 数组元素类型 `Mini.*`；元素是结构体时写 `Mini.CustomData` | `Mini.Array` 必填 | `Mini.Array`(174) |
| <a id="fd-itemstyle"></a>`itemStyle` | `ComponentUIStyle.*` | 数组里单条元素的控件样式（`Custom*Item` / `Array*Item`） | 按元素选 | `Mini.Array`(33) |
| <a id="fd-customdef"></a>`customDef` | `table` | 结构体字段声明：每个字段一套 `type/default/displayName/sort …` | `Mini.CustomData` 必填 | `Mini.Array`(136)、`Mini.CustomData`(33) |
| <a id="fd-customdisplayname"></a>`customDisplayName` | `string` | 数组条目的显示名前缀，如「分类」→ 列表里显示「分类1」「分类2」 | 进阶 | `Mini.Array`(95) |
| <a id="fd-customdisplaynamefield"></a>`customDisplayNameField` | `string` | 数组条目的名字取自哪个子字段（如 `"name"`） | 进阶 | `Mini.Array`(2) |
| <a id="fd-customdisplaynameeditable"></a>`customDisplayNameEditable` | `boolean` | 数组条目名允许用户改 | 进阶 | `Mini.Array`(2) |
| <a id="fd-customdisplaynamemaxlength"></a>`customDisplayNameMaxLength` | `number` | 数组条目名最大长度 | 进阶 | `Mini.Array`(2) |
| <a id="fd-hidesize"></a>`hideSize` | `boolean` | 隐藏数组的条目数量 | 进阶 | `Mini.Array`(42) |
| <a id="fd-multiselect"></a>`multiSelect` | `boolean` | 数组支持多选批量操作 | 进阶 | `Mini.Array`(4) |
| <a id="fd-optiondesc"></a>`optionDesc` | `table` | 按取值分组显示子属性：`{ 枚举KEY = { group = { "子属性名", … } } }`，选中该枚举值时只显示这组子属性（与 `children` 配合） | 进阶 | `枚举表`(116)、`Mini.Bool`(2) |

**示例**

**`maxNum`** —— 数组最多能放几条；超出后编辑器不允许再加。

```lua
actionArray = {
    type = Mini.Array,
    itemType = Mini.Action,
    maxNum = 20,                                    -- 最多 20 条
    default = Mini.Array(Mini.Action, Mini.Action()),
    sort = 2,
}
```

**`itemType`** —— 数组元素类型。元素是普通值时写 `Mini.Block` / `Mini.Number` 这类；元素是结构体时写 `Mini.CustomData` 并配 `customDef`。**必填**。

```lua
destroyBlockGroup = {
    type = Mini.Array,
    itemType = Mini.Block,                  -- 元素是方块 id
    default = Mini.Array(Mini.Block),
    sort = 9,
}
```

**`itemStyle`** —— `style` 管整个列表长什么样，`itemStyle` 管**单条元素**长什么样。元素是结构体时用来选这张卡片的控件样式。

```lua
switchBTreeArray = {
    type = Mini.Array,
    itemType = Mini.CustomData,
    style = ComponentUIStyle.ArrayAI,            -- 列表整体样式
    itemStyle = ComponentUIStyle.CustomItemAI,   -- 单条元素的控件
    default = Mini.Array(Mini.CustomData),
    sort = 22,
}
```

**`customDef`** —— 结构体的「有哪些字段」：每个字段又是一套完整的属性声明（`type` / `default` / `displayName` / `sort` …），可以继续套 `Mini.Array` + `customDef` 做多层结构。

```lua
sprinklerData = {
    type = Mini.CustomData,          -- 值是一张结构体
    isContainerData = true,
    permission = CmpProPermission.Private,
    editPermission = CmpUIPermission.Hide,
    customDef = {                    -- 结构体里有哪些字段
        state = { type = Mini.Number },
        mapId = { type = Mini.Number },
    },
}
```

**`customDisplayName`** —— 给数组条目一个名字前缀，面板上自动编号成「运动1」「运动2」…

```lua
motions = {
    type = Mini.Array,
    itemType = Mini.CustomData,
    displayName = "运动列表",
    customDisplayName = "运动",     -- 列表里显示「运动1」「运动2」
    maxNum = 20,
    sort = 1,
}
```

**`customDisplayNameField`** —— 条目名改取某个**子字段**的值（而不是自动编号），子字段里存的就是用户起的名字。

```lua
tasks = {
    type = Mini.Array,
    itemType = Mini.CustomData,
    customDisplayNameField = "displayName",   -- 用子字段 displayName 当条目名
    customDisplayNameEditable = true,
    customDisplayNameMaxLength = 20,
    sort = 10,
}
```

**`customDisplayNameEditable`** —— 允许用户在面板上直接改条目名（配合 `customDisplayNameField` 才有意义）。

```lua
tasks = {
    type = Mini.Array,
    itemType = Mini.CustomData,
    customDisplayNameField = "displayName",
    customDisplayNameEditable = true,     -- 条目名可改
    sort = 10,
}
```

**`customDisplayNameMaxLength`** —— 条目名的最大字符数；超出部分面板上输不进去。

```lua
tasks = {
    type = Mini.Array,
    itemType = Mini.CustomData,
    customDisplayNameField = "displayName",
    customDisplayNameMaxLength = 20,      -- 最多 20 个字符
    sort = 10,
}
```

**`hideSize`** —— 不显示「共 N 条」这个计数，列表更紧凑。

```lua
switchBTreeArray = {
    type = Mini.Array,
    itemType = Mini.CustomData,
    hideSize = true,      -- 不显示条目数量
    maxNum = 20,
    isSave = false,
    sort = 22,
}
```

**`multiSelect`** —— 允许在列表里多选条目后批量操作（批量删除等）。

```lua
destroyBlockGroup = {
    type = Mini.Array,
    itemType = Mini.Block,
    multiSelect = true,   -- 支持多选批量操作
    maxNum = 20,
    sort = 9,
}
```

**`optionDesc`** —— 枚举属性的「按值分组」：选中哪个枚举值，就只显示 `group` 里那一组子属性。比 `children` 更细，一个枚举的每个值可以对应不同的子属性集合。

```lua
followMode = {
    type = BossGroupFollowMode,
    enumDef = BossGroupFollowMode,
    style = ComponentUIStyle.EnumController,
    children = { "followRange", "followOrbitRadius", "orbitDirectionType", "pitch" },
    optionDesc = {
        looseFollow = {                       -- 选「松散跟随」时只显示这三项
            group = { "followRange", "returnTriggerDistance", "returnSpeed" },
        },
        orbitFollow = {                       -- 选「环绕跟随」时只显示这四项
            group = { "followOrbitRadius", "followOrbitSpeed", "orbitDirectionType", "pitch" },
        },
    },
}
```

### 6.3 枚举与多开关 {#fd-cat-3}

| 字段 | 取值类型 | 说明 | 默认 / 备注 | 出现在 |
| --- | --- | --- | --- | --- |
| <a id="fd-enumdef"></a>`enumDef` | 枚举表 | 把枚举表再声明一遍（引擎自带组件的写法，便于给枚举项配图标） | 可省略 | `枚举表`(45) |
| <a id="fd-urls"></a>`urls` | `table` | 枚举项 → 图标/资源 id 的映射 | 进阶 | `枚举表`(1) |
| <a id="fd-checklistdef"></a>`checkListDef` | `table` | 多开关每一项的定义：`displayName` / `resourceId` / `default` / `sort` | `Mini.CheckList` 必填 | `Mini.CheckList`(4) |

**示例**

**`enumDef`** —— 把枚举表再写一遍。真实 mod 脚本里 `type = 枚举表` 就够了，引擎自带组件统一再写 `enumDef`（编辑器据此列选项、配 `urls` 图标）。

```lua
beginType = {
    type = MotionGroup.BeginType,
    enumDef = MotionGroup.BeginType,        -- 与 type 指向同一个枚举表
    default = MotionGroup.BeginType.Now,
    displayName = "开始时机",
    style = ComponentUIStyle.EnumDrapdown,
    sort = 8,
}
```

**`urls`** —— 给枚举的每一项配一张图（下拉框里显示图标）。键是枚举的 `KEY`，`id` 是图片资源 id。

```lua
sex = {
    type = SexEnum,
    enumDef = SexEnum,
    style = ComponentUIStyle.EnumDrapdown,
    urls = {
        MAN   = { id = 10001 },
        WOMAN = { id = 10002 },
    },
}
```

**`checkListDef`** —— 多开关每一项的定义：`displayName` 名字、`default` 默认勾选、`sort` 顺序、`resourceId` 图标。**必填**，否则面板上没有可勾的项。

```lua
checkList = {
    type = Mini.CheckList,
    displayName = "开关列表",
    default = Mini.CheckList({ jump = true, replace = false }),
    checkListDef = {
        jump    = { displayName = "二段跳", default = true,  sort = 1, resourceId = 10001 },
        replace = { displayName = "替换",   default = false, sort = 2 },
    },
}
```

### 6.4 存档与同步 {#fd-cat-4}

| 字段 | 取值类型 | 说明 | 默认 / 备注 | 出现在 |
| --- | --- | --- | --- | --- |
| <a id="fd-issave"></a>`isSave` | `boolean` | 是否写入存档；`false` 表示纯运行期状态 | 默认 true | `Mini.Number`(132)、`Mini.Bool`(46)、`Mini.GroupView`(40) |
| <a id="fd-isreset"></a>`isReset` | `boolean` | 重置/复制组件时是否恢复默认值 | 默认 true | `Mini.Number`(131)、`Mini.Bool`(45)、`Mini.GroupView`(40) |
| <a id="fd-sync"></a>`sync` | `boolean` | 属性变化是否同步到其它端 | 网络组件常开 | `Mini.Bool`(8)、`Mini.Number`(7)、`Mini.Array`(6) |
| <a id="fd-iscontainerdata"></a>`isContainerData` | `boolean` | 属性按方块坐标存进容器数据（每格一份） | 方块类组件用 | `Mini.Number`(6)、`Mini.Bool`(3)、`Mini.CustomData`(3) |
| <a id="fd-isautoupdate"></a>`isAutoUpdate` | `boolean` | 值变化时自动刷新，不依赖 `OnPropertyChange` | 进阶 | `Mini.Array`(2) |
| <a id="fd-synclayer2onvaluechanged"></a>`syncLayer2OnValueChanged` | `boolean` | 值变化时同步第 2 层数据 | 极少用 | `枚举表`(1) |

**示例**

**`isSave`** —— `false` 表示这个值**不写进存档**，每次加载都回到 `default`。纯运行期状态（缓存、临时开关）用得上。

```lua
abilityID = {
    type = Mini.String,
    displayName = "能力 ID",
    isSave = false,       -- 不写存档
    isReset = false,
    hide = true,
}
```

**`isReset`** —— `false` 表示「重置组件 / 复制组件」时**保留当前值**，不回到 `default`。

```lua
boxCenter = {
    type = Mini.Vec3,
    displayName = "碰撞盒中心",
    isReset = false,      -- 重置/复制时保留当前值
    isSave = false,
    sort = 26,
}
```

**`sync`** —— 属性变化是否同步到其它端（客户端↔服务端）。世界规则类、全局开关类属性常开。

```lua
enableAurora = {
    type = Mini.Bool,
    default = true,
    sync = true,          -- 值变化同步到其它端
    displayName = "启用极光规则",
    sort = 1,
}
```

**`isContainerData`** —— 方块类组件专用：属性按方块坐标分别存一份（每格独立），而不是整组件共享一份。

```lua
sprinklerData = {
    type = Mini.CustomData,
    isContainerData = true,          -- 每格方块各存一份
    permission = CmpProPermission.Private,
    editPermission = CmpUIPermission.Hide,
    customDef = {
        state = { type = Mini.Number },
        mapId = { type = Mini.Number },
    },
}
```

**`isAutoUpdate`** —— 值变化时是否自动刷新（不等 `OnPropertyChange`）。设 `false` 表示由脚本自己决定何时刷新。

```lua
specialLocations = {
    type = Mini.Array,
    itemType = Mini.CustomData,
    isAutoUpdate = false,   -- 不自动刷新
    maxNum = 999,
    sort = 9,
}
```

**`syncLayer2OnValueChanged`** —— 值变化时顺带同步「第 2 层数据」（多用于碰撞 / 物理类组件的双层数据结构）。用法极少。

```lua
physicsType = {
    type = Collider.ColliderType,
    enumDef = Collider.ColliderType,
    initSort = 3,
    syncLayer2OnValueChanged = true,
    isSave = false,
    sort = 1,
}
```

### 6.5 权限与资源筛选 {#fd-cat-5}

| 字段 | 取值类型 | 说明 | 默认 / 备注 | 出现在 |
| --- | --- | --- | --- | --- |
| <a id="fd-isprivate"></a>`isPrivate` | `boolean` | 私有属性，不导出到编辑器/文档 | 少量组件使用 | `Mini.Bool`(1)、`Mini.Item`(1) |
| <a id="fd-whitelist"></a>`whiteList` | `table` | 资源白名单（只允许选这些） | 进阶 | `Mini.Sound`(1) |
| <a id="fd-blacklist"></a>`blackList` | `table` | 资源黑名单（排除这些） | 进阶 | `Mini.Sound`(1) |

**示例**

**`isPrivate`** —— 私有属性：不导出到编辑器/文档，常见于官方组件的内部字段。

```lua
extendItem = {
    type = Mini.Item,
    isPrivate = true,                    -- 不导出
    permission = CmpProPermission.Private,
    editPermission = CmpUIPermission.Hide,
    sort = 308,
}
```

**`whiteList`** —— 资源白名单：只允许从这里列的资源 id 里选；空表 `{}` 表示不限制。

```lua
sound = {
    type = Mini.Sound,
    displayName = "音效",
    default = 0,
    whiteList = {},       -- 空表 = 不限制；填了就只能选这些
    sort = 2,
}
```

**`blackList`** —— 资源黑名单：排除这些资源 id，其余都能选；与 `whiteList` 同时写时先过白名单。

```lua
sound = {
    type = Mini.Sound,
    displayName = "音效",
    default = 0,
    blackList = {},       -- 空表 = 不排除
    sort = 2,
}
```

### 6.6 读写钩子 {#fd-cat-6}

| 字段 | 取值类型 | 说明 | 默认 / 备注 | 出现在 |
| --- | --- | --- | --- | --- |
| <a id="fd-hook-Get"></a>`Get` | `function` | 读钩子：`function (self) return 值 end`，`self.属性名` 时调用 | 可做惰性计算/代理 | `Mini.Number`(110)、`Mini.Bool`(55)、`枚举表`(24) |
| <a id="fd-hook-Set"></a>`Set` | `function` | 写钩子：`function (self, value, oldValue)`，赋值时调用 | 把属性同步给引擎的地方 | `Mini.Number`(116)、`Mini.Bool`(100)、`枚举表`(36) |
| <a id="fd-hook-get"></a>`get` | `function` | 小写别名，等价于 `Get`（老组件写法） | 向后兼容 | `Mini.Bool`(3) |

**示例**

**`Get`** —— 读钩子：脚本读 `self.属性名` 时走它，适合把引擎侧的值「代理」成属性值，或在 `default` 之外再兜一层计算。

```lua
moveAbilityGroup = {
    type = Mini.GroupView,
    style = ComponentUIStyle.Jump,
    displayName = "移动能力",
    children = { "walkingAbility", "flyingAbility" },
    Get = function (self)                 -- 读 self.moveAbilityGroup 时调用
        return self:GetAbilityGroupState(EDefaultAbilityGroupID.Group_Movement)
    end,
    Set = function (self, value)          -- 写 self.moveAbilityGroup 时调用
        self:SetAbilityGroupState(EDefaultAbilityGroupID.Group_Movement, value)
    end,
}
```

**`Set`** —— 写钩子：脚本（或编辑器）改 `self.属性名` 时走它，第二参数是旧值。**需要驱动引擎的属性必须写它**，否则改了属性引擎没反应。

```lua
boxCenter = {
    type = Mini.Vec3,
    displayName = "碰撞盒中心",
    sort = 1,
    Set = function (self, value, oldValue)
        self:SetBoxCenter(value)           -- 把值转调给引擎
    end,
}
```

**`get`** —— `Get` 的小写别名，老组件里这么写；两者等价，新代码统一用 `Get`。

```lua
noCheckPointsJumping = {
    type = Mini.Bool,
    displayName = "无检查点跳跃",
    sort = 1,
    get = function (self)                              -- 等价于 Get
        return self:GetCurMapNoCheckPointsJumpingSwitch()
    end,
    Set = function (self, value)
        self:SetNoCheckPointsJumping(value)
    end,
}
```

### 6.7 其它 {#fd-cat-7}

| 字段 | 取值类型 | 说明 | 默认 / 备注 | 出现在 |
| --- | --- | --- | --- | --- |
| <a id="fd-url"></a>`url` | `string` | 属性相关链接（示例 / 外部跳转） | 少见 | `Mini.Bool`(1) |
| <a id="fd-clickfnname"></a>`clickFnName` | `string` | 点击按钮时调用的组件函数名 | 按钮型属性用 | `Mini.GroupView`(2) |
| <a id="fd-starttext"></a>`startText` | `string` | 开始按钮文案 | 成对出现 | `Mini.GroupView`(2) |
| <a id="fd-stoptext"></a>`stopText` | `string` | 停止按钮文案 | 成对出现 | `Mini.GroupView`(2) |
| <a id="fd-startmsg"></a>`startMsg` | `string` | 开始消息名（点击时派发） | 成对出现 | `Mini.GroupView`(2) |
| <a id="fd-stopmsg"></a>`stopMsg` | `string` | 停止消息名 | 成对出现 | `Mini.GroupView`(2) |
| <a id="fd-disable"></a>`disable` | `ComponentUITouchEvent.*` | 触控事件禁用标记 `ComponentUITouchEvent.*` | UI 类组件用 | `Mini.Block`(1) |
| <a id="fd-switchcloseshowchildren"></a>`switchCloseShowChildren` | `table` | 开关关闭时仍要显示的子属性 | 极少用 | `Mini.Bool`(1) |

**示例**

**`url`** —— 源码里只有 `demo.lua` 用过，而且写的是空串 `""`；没有可靠语义，估计是早期「示例 / 外部跳转」的遗留字段，**照抄没有意义**。

```lua
open2 = {
    type = Mini.Bool,
    displayName = "open2",
    default = true,
    url = "",             -- 源码里就是空串
}
```

**`clickFnName`** —— 配合 `style = ComponentUIStyle.ActionButton` 使用：点击这个按钮时，调用组件上的同名函数。

```lua
resetDefaultCity = {
    type = Mini.GroupView,
    style = ComponentUIStyle.ActionButton,     -- 按钮型分组
    displayName = "重置官方城镇",
    clickFnName = "OnResetDefaultCity",        -- 点击时调 self:OnResetDefaultCity()
    startText = "重置官方城镇",
    stopText = "重置官方城镇",
    sort = 7,
}
```

**`startText`** —— 按钮型属性的「开始」按钮文案，与 `stopText` 成对出现。

```lua
resetDefaultCity = {
    type = Mini.GroupView,
    style = ComponentUIStyle.ActionButton,
    clickFnName = "OnResetDefaultCity",
    startText = "重置官方城镇",     -- 开始按钮上的字
    stopText = "重置官方城镇",      -- 停止按钮上的字
    sort = 7,
}
```

**`stopText`** —— 按钮型属性的「停止」按钮文案，与 `startText` 成对出现。

```lua
resetDefaultCity = {
    type = Mini.GroupView,
    style = ComponentUIStyle.ActionButton,
    startText = "播放",
    stopText = "停止",              -- 停止按钮上的字
    startMsg = "playCityAnim",
    stopMsg = "stopCityAnim",
    sort = 7,
}
```

**`startMsg`** —— 点「开始」时派发的消息名；脚本里用 `AddCustomEvent("消息名", fn)` 接。

```lua
resetDefaultCity = {
    type = Mini.GroupView,
    style = ComponentUIStyle.ActionButton,
    startMsg = "resetDefaultCity",   -- 点开始时派发这个消息
    stopMsg = "resetDefaultCity",
    sort = 7,
}
```

**`stopMsg`** —— 点「停止」时派发的消息名，与 `startMsg` 成对出现。

```lua
resetDefaultCity = {
    type = Mini.GroupView,
    style = ComponentUIStyle.ActionButton,
    startMsg = "playCityAnim",
    stopMsg = "stopCityAnim",        -- 点停止时派发这个消息
    sort = 7,
}
```

**`disable`** —— 触控事件禁用标记（`ComponentUITouchEvent.*`）：属性控件不响应点击/拖动，避免误操作。

```lua
blockType = {
    type = Mini.Block,
    displayName = "繁殖方块",
    permission = CmpProPermission.Private,
    editPermission = CmpUIPermission.Hide,
    disable = ComponentUITouchEvent.Disable,   -- 禁用触控
}
```

**`switchCloseShowChildren`** —— `children` 的反向补充：开关**关掉**时仍然要显示的子属性（有些子项在关闭状态下也要让用户看到）。

```lua
timeLocked = {
    type = Mini.Bool,
    displayName = "时间锁定",
    default = true,
    switchCloseShowChildren = { "timeSpeed" },   -- 关掉后仍显示 timeSpeed
    Get = function (self) return self:GetTimeLocked() end,
    Set = function (self, value) self:SetTimeLocked(value) end,
}
```

### 6.8 未确认语义的字段 {#fd-cat-8}

这 6 个字段在属性声明里真实出现（有源码用例），但既没有官方说明、也没有注释能确认含义，**不推荐依赖**；「用例」列给出可以去看的源码位置：

| 字段 | 取值类型 | 出现在 | 用例 |
| --- | --- | --- | --- |
| <a id="fd-canbesimple"></a>`canbesimple` | `boolean` | `Mini.Number`(18) | `item:cropblock.lua` |
| <a id="fd-descparse"></a>`descParse` | `boolean` | `Mini.String`(1) | `desc:itemedit.lua` |
| <a id="fd-filter"></a>`filter` | `table` | `Mini.Item`(1) | `inst:backpackcomponent.lua` |
| <a id="fd-filterauditstatus"></a>`filterAuditStatus` | `boolean` | `Mini.Picture`(2)、`Mini.String`(1) | `inputContent:uibillboard.lua` |
| <a id="fd-minlength"></a>`minLength` | `number` | `Mini.String`(2) | `displayName:bossgroup.lua` |
| <a id="fd-stepcount"></a>`stepCount` | `number` | `Mini.Number`(1) | `produceCount:craftingedit.lua` |

---

> 数据来源：官方 Wiki《组件属性》+ 3.0 引擎源码（`components/**` 的 `propertys` 声明、`paramstypedef.lua` 的 `Mini.*` 类型与函数、`componentdef.lua` 的 `ComponentUIStyle`、`services/trigger/component.lua` 的属性接口）。
