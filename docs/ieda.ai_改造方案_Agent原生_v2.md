---
name: iEDA.ai Agent原生产品站改造方案 v2
overview: 在现有静态站基础上，将站点重新定位为「IC 设计 Agent 专用的 EDA 工具产品介绍站」，引入 40+ 款 Agent 原生工具的产品叙事，参照 Kimi/Cursor/Verce 等 AI 产品站的设计语言，完整重构信息架构、视觉体系与内容矩阵。
todos:
  - id: v2-p0-brand
    content: P0：品牌重定位 — 主标题/副标题/价值主张/定位文案全面刷新
    status: pending
  - id: v2-p1-ia
    content: P1：信息架构重构 — 四层产品体系 + Agent 开发者视角导航
    status: pending
  - id: v2-p2-visual
    content: P2：视觉升级 — 参照 Kimi/Verce 的 AI 产品站设计语言
    status: pending
  - id: v2-p3-products
    content: P3：产品页矩阵 — 40+ 工具的产品卡片页 + 详情落地页
    status: pending
  - id: v2-p4-agent-journey
    content: P4：Agent 开发者旅程 — Quickstart/API/SDK/集成指南
    status: pending
  - id: v2-p5-research
    content: P5：研究矩阵升级 — 与产品工具双向链接
    status: pending
  - id: v2-p6-deploy
    content: P6：预览/抽检/部署与防覆盖
    status: pending
isProject: false
---

# iEDA.ai Agent 原生产品站改造方案 v2

> 日期：2026-07-29
> 工作目录：`/Users/xingquan-li/OSCC/ieda.aieda.cc`
> 产品规划源：`/Users/xingquan-li/AiEDA/Projects/iEDA.ai-native/docs/ai1.0/`
> 上位方案：v1 改造方案（`ieda.ai_改造方案_10234432.plan.md`），本文是 v2 升级版

---

## 一、定位升级

### 1.1 从 v1 到 v2 的核心变化

| 维度 | v1（当前） | v2（目标） |
|------|-----------|-----------|
| **主标题** | 面向 AI 时代的开源 EDA 产品栈 | 为 IC 设计 Agent 而生的 EDA 工具平台 |
| **目标用户** | EDA 工程师 + AI 研究员（双轨） | **IC 设计 Agent 开发者**为第一用户，人类工程师通过 Agent 间接使用 |
| **产品数量** | 11 款点工具 + AiEDA 4 模块 | **40+ 款 Agent 原生工具**，覆盖全流程 + Agent 基础设施 |
| **核心叙事** | 开源工具链 + AI 辅助 | 每个工具都是 **headless API 一等公民**，可被大模型直接调用 |
| **对标参考** | Kimi Features 页 | Kimi + Cursor + Vercel AI SDK + LangChain 的混合设计语言 |
| **学院定位** | 桥接入口 | 降级为 footer 链接，不再占主导航位 |

### 1.2 新 slogan 体系

```
主标题：为 IC 设计 Agent 而生的 EDA 工具平台
副标题：40+ 款 headless EDA 工具，统一数据库，完整 Agent API——让你的大模型直接驱动芯片设计

价值主张（三支柱）：
  · Agent-Native — 每个工具都是 API first，headless 可调用
  · Unified State — 从 RTL 到 GDS 共享同一份设计状态
  · Silicon-Proven — 5 次真实流片验证，不是演示幻灯
```

---

## 二、信息架构重构

### 2.1 产品四层体系

参照 ai1.0 文档（`52-agent-native-implementation-index-ai1.0.md` + `53-agent-native-eda-architecture-v2.0.md`），将所有工具分为四个产品层：

```
┌─────────────────────────────────────────────────┐
│  L4 · Agent 横向服务                             │
│  Agent Planner · Intent Engine · Verification Hub │
│  Tech Knowledge · Experience Memory · Ext Bridge  │
├─────────────────────────────────────────────────┤
│  L3 · Agent 基础设施                             │
│  Agent Runtime · Design Observer · Model Router   │
│  Honey Tool Factory · Data Oracle                │
├─────────────────────────────────────────────────┤
│  L2 · Agent 原生 EDA 工具（扩编）                 │
│  iMap iNO iFP iPDN iPL iCTS iTO iRT iSTA iPA     │
│  iDRC iLVS iECO iRCX iSI iFormal iEM iThermal    │
│  iDFM i3D-iPKG iLO-iTM iPNP                      │
├─────────────────────────────────────────────────┤
│  L1 · 统一底座                                   │
│  iDB · Platform · Interface · Evaluation · Perf  │
└─────────────────────────────────────────────────┘
```

### 2.2 导航结构对照

#### 当前导航：
```
产品 → 项目概览 / 产品介绍 / 团队 / 平台能力
工具链 → 总览 / 平台 / 全部点工具 / iMap / iPL / iRT / iSTA / iFlow
AiEDA → 总览 / Library / Model / Dataset / iPCL
研究 → 研究中心 / 论文矩阵 / 综述 / Benchmark / 课题 / 成果
社区 → 流片 / 活动 / 资讯 / 联系
```

#### v2 目标导航：
```
产品 ─── 平台能力 / EDA 工具矩阵 / Agent 基础设施 / Agent 横向服务
        

工具链 ── 全部点工具（22 款卡片）/ iMap / iFP / iPL / iCTS / iRT / iSTA / iTO
         / iDRC / iPA / iRCX / iLVS / iECO / iFormal / iSI / iEM / iThermal
         / iDFM / i3D-PKG / iFlow 流程

Agent 平台 ─ 总览 / Agent Runtime / Design Observer / Model Router
           / Data Oracle / Honey Tool Factory / Agent Planner
           / Intent Scenario / Verification Hub / Tech Knowledge
           / Experience Memory / External Tool Bridge

开发者 ── Quickstart / API 参考（MCP/Python/Tcl）/ SDK 指南
         / 集成示例 / 工具 Contract 规范

研究 ──── 论文矩阵 / Benchmark / 综述 / 开放课题 / 成果

社区 ──── Blog / 活动 / 资讯 / 联系
```

### 2.3 URL 路由规划

```
/                           # 首页（Agent 视角产品叙事）
/tools/                     # 工具总览
/tools/eda/                 # EDA 点工具矩阵（22 款）
/tools/eda/imap.html        # iMap 详情
/tools/eda/ipl.html         # iPL 详情
...（22 个工具页）
/tools/infra/               # Agent 基础设施
/tools/infra/runtime.html   # Agent Runtime 详情
/tools/infra/observer.html  # Design Observer 详情
/tools/infra/router.html    # Model Router 详情
/tools/infra/oracle.html    # Data Oracle 详情
/tools/infra/factory.html   # Honey Tool Factory 详情
/tools/services/            # Agent 横向服务
/tools/services/planner.html
/tools/services/intent.html
/tools/services/verify.html
/tools/services/tech.html
/tools/services/memory.html
/tools/services/bridge.html
/platform/                  # 统一底座（原 tools/ieda-platform 合并）
/platform/idb.html
/platform/interface.html
/platform/evaluation.html
/developers/                # 开发者入口
/developers/quickstart/
/developers/api/
/developers/sdk/
/developers/contracts/
/aieda/                     # AiEDA 智能层（保留，归入 Agent 平台叙事）
/research/                  # 研究矩阵（保留）
/community/                 # 社区（保留）
```

---

## 三、视觉设计升级（参照 Kimi + Cursor + Vercel）

### 3.1 参考对标分析

| 参考站点 | 可借鉴模式 | 应用于 iEDA.ai |
|---------|-----------|---------------|
| **Kimi Features** | 功能卡片网格 + 大图标的视觉锚点；Products / Features / Resources 三分法导航 | 工具卡片网格，每张卡片一个工具，大 Logo + 一句话描述 + 标签 |
| **Kimi 首页** | 「Ask anything」命令栏作为主交互；侧栏产品切换器 | Hero 区放置「试试让 Agent 跑一次布局」交互演示 |
| **Cursor** | 深色主题 + 终端美学 + 代码块展示；Feature 页用 animated diff 展示能力 | 终端风格 Hero 区展示 Agent 调用工具的命令行；深色默认主题 |
| **Vercel** | Landing 页的产品矩阵；Developer-first 的文档设计；几何图形装饰 | 首页用几何流程图展示 Agent → 工具 → 芯片的链路 |
| **LangChain** | 集成生态展示；多语言 SDK tab；Use case 导航 | 开发者页的多语言 API tab（Python / MCP / Tcl） |

### 3.2 色彩体系升级

当前配色偏「开源技术项目」（绿+青暗色），需要向「AI 产品」方向微调：

```css
/* v2 配色方案 */
:root {
  /* 保留暗色基调（EDA 工程师习惯），但增加暖色点缀 */
  --ai-bg: #050914;           /* 更深邃的暗蓝底 */
  --ai-bg-soft: #0a0f1e;
  --ai-panel: rgba(15, 23, 42, 0.8);

  /* 主色调：从单一绿色改为紫→青→绿渐变体系 */
  --ai-accent-primary: #a78bfa;    /* 紫色 — Agent / AI 感 */
  --ai-accent-secondary: #38bdf8;  /* 天蓝 — EDA 工具 / 计算 */
  --ai-accent-tertiary: #34d399;   /* 翠绿 — 硅验证 / 完成 */

  /* 语义色 */
  --ai-agent: #a78bfa;       /* Agent 相关元素用紫色 */
  --ai-tool: #38bdf8;        /* EDA 工具用蓝色 */
  --ai-silicon: #34d399;     /* 流片/签核用绿色 */
  --ai-warning: #fbbf24;     /* 警告/未完成 */
  --ai-error: #f87171;       /* 错误/D RC 违例 */

  /* 渐变 */
  --ai-gradient-hero: linear-gradient(135deg, #a78bfa, #38bdf8, #34d399);
  --ai-gradient-agent: linear-gradient(135deg, #a78bfa, #818cf8);
  --ai-gradient-tool: linear-gradient(135deg, #38bdf8, #34d399);
}
```

### 3.3 字体体系

```css
/* 保持现有字体选择，优化层级 */
--ai-font-display: "Sora", "Noto Sans SC", sans-serif;  /* 标题 */
--ai-font-body: "Noto Sans SC", "Inter", sans-serif;    /* 正文 */
--ai-font-mono: "JetBrains Mono", "Fira Code", monospace; /* 代码 */
```

### 3.4 关键页面视觉效果

#### Hero 区（首页）

参照 Kimi 的极简命令栏 + Cursor 的终端美学 + Vercel 的几何装饰：

```
┌──────────────────────────────────────────────────────┐
│  [几何光晕动画背景]                                    │
│                                                      │
│  ✦ 为 IC 设计 Agent 而生的 EDA 工具平台               │
│                                                      │
│  40+ 款 headless EDA 工具，统一数据库，               │
│  完整 Agent API。让你的大模型直接驱动芯片设计。         │
│                                                      │
│  ┌─────────────────────────────────────────┐         │
│  │ $ agent.call("iPL.place", {             │         │
│  │     design: "aes_core",                  │         │
│  │     effort: "standard",                  │         │
│  │     intent: intent_ref                   │         │
│  │   })                                     │         │
│  │ → PlacementResult { hpwl, density, ... } │         │
│  └─────────────────────────────────────────┘         │
│                                                      │
│  [开始使用 →]  [查看工具矩阵]  [GitHub ☆]             │
│                                                      │
│  ────────────────────────────────────────            │
│  5 次流片验证  ·  22 款 EDA 工具  ·  12 项 Agent 服务 │
│  400K+ 代码规模  ·  GPL-3.0 开源                      │
└──────────────────────────────────────────────────────┘
```

#### 工具卡片网格

参照 Kimi Features 页的卡片设计：

```
┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐
│  🟣 Agent │ │  🔵 EDA  │ │  🔵 EDA  │ │  🟢 Base  │
│  Runtime  │ │   iPL    │ │   iSTA   │ │   iDB    │
│           │ │          │ │          │ │          │
│ 事务/分支  │ │ 全局/详细 │ │ 静态时序  │ │ 统一设计  │
│ 预算/决策  │ │ 布局引擎  │ │ 分析引擎  │ │ 数据库    │
│           │ │          │ │          │ │          │
│ Agent     │ │ Place    │ │ Timing   │ │ Core     │
│ Platform  │ │ Engine   │ │ Engine   │ │ Service  │
└──────────┘ └──────────┘ └──────────┘ └──────────┘
```

每张卡片结构：
- **彩色顶部色条**（紫/蓝/绿表示 Agent/EDA/Base 分类）
- **工具名** + 图标
- **一句话描述**（15-25 字，面向 Agent 使用场景）
- **分类标签**（Agent Platform / Place Engine / Timing Engine / Core Service）
- **状态指示器**（D0-D4 成熟度 badge）

---

## 四、首页重构方案

### 4.1 首页内容板块（从上到下）

```
Section 1 · Hero
  - 主标题 + 副标题（Agent 视角）
  - 终端演示区（Agent 调用工具的命令行动画）
  - CTA 按钮组
  - 数据指标条

Section 2 · 四层产品体系图
  - 交互式分层架构图（L1 底座 → L2 EDA → L3 基础设施 → L4 横向服务）
  - 每层可点击进入对应产品矩阵

Section 3 · 工具能力矩阵（Bento Grid）
  - 精选 12 个核心工具卡片（3×4 或不对称布局）
  - 按场景分组：RTL 前端 / 物理实现 / 签核验证 / Agent 平台
  - 每张卡片 hover 时显示「Agent 可调用」标签

Section 4 · Agent 开发者旅程
  - 三步流程：选择工具 → 调用 API → 集成 Agent
  - 三个代码对比卡片（Python / MCP / Tcl）
  - CTA：「阅读开发文档 →」

Section 5 · 真实流片证据
  - 5 颗芯片的流片卡片
  - 每张标注工艺节点 / 工具链使用情况 / 硅结果

Section 6 · 研究精选
  - 保留现有卡片矩阵风格，4-6 张代表作卡片

Section 7 · 社区与生态
  - GitHub stats / 贡献者 / 合作伙伴 Logo 墙

Section 8 · CTA
  - 「准备好让你的 Agent 驱动芯片设计了？」
  - 两个按钮：GitHub · 联系合作
```

### 4.2 首页英雄区具体文案

```html
<h1>
  为 IC 设计 Agent 而生的<br/>
  <span class="ai-gradient">EDA 工具平台</span>
</h1>
<p class="ai-lead">
  iEDA.ai 提供 40+ 款 headless EDA 工具，从综合、布局、布线到签核，
  覆盖 RTL→GDS 全流程。每个工具都是 API first，可被大模型直接调用——
  让 Agent 观察设计状态、发起优化动作、验证每次变更。
</p>
```

---

## 五、产品页矩阵

### 5.1 四层产品总览页

每层一个矩阵页，使用卡片网格布局（参照 Kimi Features 页）：

#### L1 · 统一底座（6 个模块）

| 模块 | 路径 | Agent 价值 |
|------|------|-----------|
| iDB | `/platform/idb.html` | 共享设计状态，snapshot/delta/CAS |
| Platform | `/platform/` | DAG 执行、artifact、worker 管理 |
| Interface | `/platform/interface.html` | MCP/Python/Tcl 统一网关 |
| Evaluation | `/platform/evaluation.html` | 指标、门禁、Pareto 比较 |
| Performance | `/platform/perf.html` | Agent 调用/增量/闭环性能追踪 |

#### L2 · Agent 原生 EDA 工具（22 个模块）

**数字前端：**

| 工具 | 路径 | Agent 场景 |
|------|------|-----------|
| iMap | `/tools/eda/imap.html` | 综合候选生成与技术映射 |
| iNO | `/tools/eda/ino.html` | 网表优化：扇出修复、缓冲插入 |
| iLO-iTM | `/tools/eda/ilo-itm.html` | 逻辑优化与工艺映射外部适配 |

**物理实现：**

| 工具 | 路径 | Agent 场景 |
|------|------|-----------|
| iFP | `/tools/eda/ifp.html` | 布图规划：inspect/validate/candidates |
| iPDN-iPNP | `/tools/eda/ipdn.html` | 电源网络：inspect/reinforcement |
| iPL | `/tools/eda/ipl.html` | 布局：local move/legalize/frozen scope |
| iCTS | `/tools/eda/icts.html` | 时钟树：inspect/common timing/txn |
| iTO | `/tools/eda/ito.html` | 时序优化：diagnose/ECO proposal |
| iRT | `/tools/eda/irt.html` | 布线：local reroute/frozen nets |
| iRCX | `/tools/eda/ircx.html` | RC 提取：net inspect/dirty tile |

**签核与分析：**

| 工具 | 路径 | Agent 场景 |
|------|------|-----------|
| iSTA | `/tools/eda/ista.html` | 静态时序：typed timing/dirty cone |
| iPA-iIR | `/tools/eda/ipa.html` | 功耗分析：activity/power→IR trace |
| iDRC | `/tools/eda/idrc.html` | DRC：coverage/incremental check |
| iLVS | `/tools/eda/ilvs.html` | LVS：external adapter/flat compare |
| iECO | `/tools/eda/ieco.html` | ECO：timing + route-DRC workflow |

**扩展能力（ADAPTER-FIRST / GREENFIELD）：**

| 工具 | 路径 | Agent 场景 | 成熟度 |
|------|------|-----------|--------|
| iFormal | `/tools/eda/iformal.html` | 形式验证：CEC/局部证明 | D1 shadow |
| iSI | `/tools/eda/isi.html` | 信号完整性：coupling/SI inspect | D2 |
| iEM-iReliability | `/tools/eda/iem.html` | EM/可靠性：stress/lifetime | D3 |
| iThermal | `/tools/eda/ithermal.html` | 热分析：steady/coupled solve | D3 |
| iDFM | `/tools/eda/idfm.html` | 可制造性：antenna/density/via | D2/D4 |
| i3D-iPKG | `/tools/eda/i3d.html` | 3D/封装：multi-die/bump | D4 孵化 |

#### L3 · Agent 基础设施（5 个模块）

| 工具 | 路径 | 功能 |
|------|------|------|
| Agent Runtime | `/tools/infra/runtime.html` | 实验管理、分支、预算、决策记录 |
| Design Observer | `/tools/infra/observer.html` | 设计状态 summarize/diff/explain |
| Model Router | `/tools/infra/router.html` | 模型注册、校准、OOD 检测、路由 |
| Data Oracle | `/tools/infra/oracle.html` | 配对数据、主动学习、血缘追踪 |
| Honey Tool Factory | `/tools/infra/factory.html` | 受控工具生成与晋级门禁 |

#### L4 · Agent 横向服务（6 个模块）

| 服务 | 路径 | 功能 |
|------|------|------|
| Agent Planner | `/tools/services/planner.html` | 计划生成、critic、recovery |
| Intent Scenario | `/tools/services/intent.html` | 不可变设计意图、约束审计 |
| Verification Hub | `/tools/services/verify.html` | 验证编排、证书签发与失效 |
| Technology Knowledge | `/tools/services/tech.html` | PDK 语义、工艺能力查询 |
| Experience Memory | `/tools/services/memory.html` | 经验轨迹、失败案例检索 |
| External Tool Bridge | `/tools/services/bridge.html` | 商业/开源工具隔离接入 |

### 5.2 工具详情页模板

每个工具详情页统一结构（参照 Cursor 的 Feature 页 + Kimi 的功能页）：

```
┌────────────────────────────────────────────┐
│  Breadcrumb: 首页 > EDA 工具 > iPL         │
├────────────────────────────────────────────┤
│  Hero                                       │
│  - 工具图标 + 名称 + 分类标签               │
│  - 一句话定位（面向 Agent）                  │
│  - 成熟度 badge + 状态（CURRENT/ADAPTER/GREENFIELD） │
│  - API 速览代码块（Python/MCP 最小示例）     │
├────────────────────────────────────────────┤
│  Section: 核心能力                          │
│  - 3-4 个能力卡片（图文）                    │
│  - 每个能力说明 Agent 如何调用               │
├────────────────────────────────────────────┤
│  Section: Agent 调用方式                    │
│  - Python API 示例                          │
│  - MCP Tool 定义                            │
│  - Tcl 命令（兼容人类工程师）                │
│  - Tab 切换三种语言                          │
├────────────────────────────────────────────┤
│  Section: 输入/输出契约                     │
│  - Request Schema                           │
│  - Result Schema                            │
│  - 状态影响（DirtySet / InvalidationSet）    │
├────────────────────────────────────────────┤
│  Section: 在流程中的位置                    │
│  - 流程图标注                               │
│  - 上下游依赖                               │
├────────────────────────────────────────────┤
│  Section: 相关资源                          │
│  - 论文卡片                                 │
│  - Benchmark 结果                           │
│  - GitHub 源码链接                          │
├────────────────────────────────────────────┤
│  Footer CTA                                 │
└────────────────────────────────────────────┘
```

---

## 六、Agent 开发者入口

新增 `/developers/` 区域，面向 Agent 开发者（调用 iEDA 工具构建 IC 设计 Agent 的工程师）：

### 6.1 开发者页面结构

```
/developers/
├── index.html              # 开发者总览
├── quickstart/             # 5 分钟快速开始
│   └── index.html          # 安装 → 调用第一个工具 → 查看结果
├── api/                    # API 参考
│   ├── index.html          # API 总览
│   ├── python.html         # Python SDK
│   ├── mcp.html            # MCP 协议
│   └── tcl.html            # Tcl 接口
├── sdk/                    # SDK 指南
│   └── index.html          # SDK 安装、配置、错误处理
├── contracts/              # 工具 Contract 规范
│   └── index.html          # typed request/result/proposal/delta/certificate
└── examples/               # 集成示例
    └── index.html          # Agent 调用 iPL + iSTA 完成时序修复的完整示例
```

### 6.2 Quickstart 页面内容

```
1. 安装 iEDA SDK
   $ pip install ieda-agent-sdk

2. 初始化客户端
   from ieda import AgentClient
   client = AgentClient()

3. 加载设计
   design = client.load_design("aes_core", tech="sky130")

4. 调用布局工具
   result = client.call("iPL.place", design=design, effort="standard")
   print(f"HPWL: {result.hpwl}, Density: {result.density}")

5. 调用时序分析
   timing = client.call("iSTA.analyze", design=result.design)
   print(f"WNS: {timing.wns}, TNS: {timing.tns}")
```

---

## 七、实施路线图

### Phase 0 — 品牌与壳层（1-2 周）

- [ ] 更新主标题、副标题、meta description
- [ ] 升级色彩体系（紫→蓝→绿渐变）
- [ ] 重构导航结构（产品 / 工具链 / Agent 平台 / 开发者 / 研究 / 社区）
- [ ] 更新首页 Hero 区（终端交互演示 + Agent 视角文案）
- [ ] 统一所有页面的 nav/footer 壳层

### Phase 1 — 首页与核心落地页（2-3 周）

- [ ] 首页完整重构（7 个板块）
- [ ] 产品四层总览页（4 个矩阵页）
- [ ] 开发者总览页
- [ ] Quickstart 页
- [ ] 保留并更新现有 AiEDA / 研究 / 社区页

### Phase 2 — 工具详情页（3-4 周，按优先级分批）

**Batch 1（高优先级 — 已有 kernel 的 CURRENT 工具）：**
- [ ] iDB、Platform、Interface、Evaluation
- [ ] iPL、iSTA、iRT、iTO、iDRC、iCTS、iFP、iPDN
- [ ] iMap、iNO、iPA、iRCX

**Batch 2（中优先级 — ADAPTER-FIRST 工具）：**
- [ ] iLVS、iECO、iFormal、iSI

**Batch 3（低优先级 — GREENFIELD 工具）：**
- [ ] iEM、iThermal、iDFM、i3D-iPKG、iLO-iTM

**Batch 4（Agent 基础设施与服务）：**
- [ ] Agent Runtime、Design Observer、Model Router、Data Oracle
- [ ] Agent Planner、Intent Scenario、Verification Hub
- [ ] Tech Knowledge、Experience Memory、External Tool Bridge

### Phase 3 — 开发者生态（2-3 周）

- [ ] API 参考（Python / MCP / Tcl tab 页）
- [ ] SDK 指南
- [ ] 工具 Contract 规范页
- [ ] 集成示例页（端到端 Agent 场景）

### Phase 4 — 视觉打磨与发布（1-2 周）

- [ ] 动画与微交互（卡片 hover、终端打字效果、页面滚动揭示）
- [ ] 响应式回归（移动端 / 平板 / 桌面三断点）
- [ ] EN 关键页同步
- [ ] 性能优化（CSS/JS 压缩、图片懒加载）
- [ ] 预览抽检 → Netlify 部署

---

## 八、风险与约束

| 风险 | 缓解措施 |
|------|---------|
| 40+ 工具页内容编写工作量巨大 | 优先处理 16 个 CURRENT 工具，其余先放占位卡片+「规划中」badge |
| GREENFIELD 工具尚无可用代码 | 详情页用「产品规格」口径，标注成熟度 D0-D4，提供 Schema 预览 |
| 手工维护 40+ 页的导航一致性 | 强化 `_deep_v2.py` 脚本：从数据源生成 nav/footer 代码块 |
| 视觉大改动可能破坏现有页面 | 新建 `ai-site-v2.css`，渐进切换；旧页保留 v1 样式直到迁移完成 |
| 静态站点无后端 | 保持现状；开发者 API 文档里的代码示例用静态高亮，不连实际后端 |

---

## 九、验收清单

- [ ] 首页主标题为 Agent 视角（「为 IC 设计 Agent 而生的 EDA 工具平台」）
- [ ] 导航包含：产品 / 工具链 / Agent 平台 / 开发者 / 研究 / 社区
- [ ] 产品四层矩阵（L1-L4）可点击进入
- [ ] 每个工具详情页包含：API 代码示例 + 输入输出 Schema + 成熟度 badge
- [ ] 开发者 Quickstart 可在 5 步内完成首次调用流程
- [ ] 色彩体系从单一绿色升级为紫→蓝→绿渐变
- [ ] 研究卡片与产品工具页有双向链接
- [ ] 中英文关键页结构对齐
- [ ] 移动端导航可用，卡片不塌

---

## 十、参考资源

- [Kimi Features](https://www.kimi.com/features/) — 功能卡片网格设计
- [Kimi 首页](https://www.kimi.com/) — 命令栏主交互 + 侧栏产品体系
- [Cursor Features](https://cursor.com/features) — 终端美学 + animated diff 展示
- [Vercel AI SDK](https://sdk.vercel.ai/) — Developer-first 文档设计
- [LangChain](https://www.langchain.com/) — 生态集成展示 + 多语言 SDK tab
- ai1.0 文档索引：[`52-agent-native-implementation-index-ai1.0.md`](AiEDA/Projects/iEDA.ai-native/docs/ai1.0/52-agent-native-implementation-index-ai1.0.md)
- ai1.0 架构总方案：[`53-agent-native-eda-architecture-v2.0.md`](AiEDA/Projects/iEDA.ai-native/docs/ai1.0/53-agent-native-eda-architecture-v2.0.md)
- v1 改造方案：[`ieda.ai_改造方案_10234432.plan.md`](OSCC/ieda.aieda.cc/ieda.ai_改造方案_10234432.plan.md)
