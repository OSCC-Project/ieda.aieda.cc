#!/usr/bin/env python3
"""Mirror CN Agent-native pages to /en/ and rewrite EN homepage to match CN IA."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path("/home/lxq/AiEDA-Web/ieda.aieda.cc")

# Longest-first phrase map for UI + common marketing copy
PHRASES: list[tuple[str, str]] = [
    ("为 IC 设计 Agent 而生的 EDA 工具平台", "EDA tooling built for IC design Agents"),
    ("为 IC 设计 Agent<br/>开发者而生", "Built for IC design<br/>Agent developers"),
    ("为 IC 设计 Agent 而生的<br/><span class=\"ai-gradient\">EDA 工具平台</span>",
     "EDA tooling built for<br/><span class=\"ai-gradient\">IC design Agents</span>"),
    ("40+ 款 headless EDA 工具，统一数据库，完整 Agent API——让你的大模型直接驱动芯片设计。从 RTL 到 GDS，每一步都可以被 Agent 调用、观察与决策。",
     "40+ headless EDA tools, one unified database, and a full Agent API—so your LLM can drive chip design end to end. From RTL to GDS, every step can be called, observed, and decided by an Agent."),
    ("40+ 款 headless EDA 工具，统一数据库，完整 Agent API——让你的大模型直接驱动芯片设计。",
     "40+ headless EDA tools, one unified database, and a full Agent API—so your LLM can drive chip design."),
    ("准备好让你的 Agent 驱动芯片设计了？", "Ready to let your Agent drive chip design?"),
    ("四层产品架构，Agent-Native by Design", "Four-layer architecture, Agent-Native by Design"),
    ("从统一数据底座到 Agent 横向服务，每一层都为「被大模型调用」而设计。",
     "From the unified data base to Agent services—every layer is designed to be called by LLMs."),
    ("三步让你的 Agent 驱动芯片设计", "Three steps to let your Agent drive chip design"),
    ("从选择工具到集成大模型，统一的 Agent API 让整个过程顺畅无阻。",
     "From picking tools to wiring your LLM—one Agent API keeps the path smooth."),
    ("12 款核心 EDA 工具", "12 core EDA tools"),
    ("覆盖从前端综合到后端签核的完整流程，每款工具均可被 Agent 直接调用。",
     "Full flow from front-end synthesis to back-end signoff—each tool is directly callable by Agents."),
    ("查看全部 22 款工具 →", "See all 22 tools →"),
    ("真实流片验证", "Silicon-proven tape-outs"),
    ("工具链已支撑多工艺节点、多颗芯片流片，硅数据持续回流到工程与数据集。",
     "The toolchain has taped out chips across process nodes; silicon data keeps feeding engineering and datasets."),
    ("研究以卡片呈现", "Research as cards"),
    ("从设计表征到版图预训练，研究驱动工具演进。",
     "From design representation to layout pretraining—research drives the tools."),
    ("人才培训与知识传播 → 学院", "Talent training & knowledge → Academy"),
    ("课程、水滴计划与实践教程不再作为本站产品叙事的一部分。需要系统学习时，从学院入口进入（当前仍托管在同源路径，后续可独立域名）。",
     "Courses and hands-on tutorials are no longer part of the product narrative. Enter via Academy when you need systematic learning (hosted on the same origin for now; may move later)."),
    ("前往学院 ↗", "Go to Academy ↗"),
    ("继续浏览开发者文档", "Continue to developer docs"),
    ("开始使用 →", "Get started →"),
    ("查看工具矩阵", "Tool matrix"),
    ("平台文档 →", "Platform docs →"),
    ("工具总览", "Tools overview"),
    ("工具矩阵 →", "Tool matrix →"),
    ("EDA 工具目录", "EDA tool catalog"),
    ("基础设施 →", "Infrastructure →"),
    ("开发文档", "Developer docs"),
    ("横向服务 →", "Services →"),
    ("AiEDA 智能层", "AiEDA intelligence layer"),
    ("浏览工具矩阵 →", "Browse tool matrix →"),
    ("阅读开发文档 →", "Read developer docs →"),
    ("快速开始", "Quickstart"),
    ("流片系列 →", "Tape-out series →"),
    ("完整论文矩阵", "Full paper matrix"),
    ("查看完整论文矩阵 →", "Browse full paper matrix →"),
    ("详情 →", "Details →"),
    ("联系合作", "Contact & partner"),
    ("由 iEDA.ai 开源社区共同构建", "Built together by the iEDA.ai open-source community"),
    ("跳到主要内容", "Skip to content"),
    ("统一底座", "Unified base"),
    ("EDA 工具", "EDA tools"),
    ("Agent 平台", "Agent platform"),
    ("开发者", "Developers"),
    ("开发者总览", "Developers overview"),
    ("API 参考", "API reference"),
    ("SDK 指南", "SDK guide"),
    ("Contract 规范", "Contract spec"),
    ("论文矩阵", "Paper matrix"),
    ("综述资源", "Survey resources"),
    ("开放课题", "Open subjects"),
    ("成果沉淀", "Achievements"),
    ("活动", "Activities"),
    ("资讯", "News"),
    ("学院", "Academy"),
    ("产品", "Product"),
    ("工具链", "Toolchain"),
    ("研究", "Research"),
    ("社区", "Community"),
    ("平台能力", "Platform"),
    ("EDA 工具矩阵", "EDA tool matrix"),
    ("Agent 基础设施", "Agent infrastructure"),
    ("Agent 横向服务", "Agent services"),
    ("全部点工具", "All point tools"),
    ("iFlow 流程", "iFlow"),
    ("逻辑综合与工艺映射", "Logic synthesis & tech mapping"),
    ("布图规划与 IO/宏单元", "Floorplan & IO/macros"),
    ("全局 / 合法化 / 详细布局", "Global / legalize / detailed place"),
    ("时钟树综合", "Clock tree synthesis"),
    ("全局与详细布线", "Global & detailed routing"),
    ("静态时序分析", "Static timing analysis"),
    ("时序与 DRV 优化", "Timing & DRV optimization"),
    ("设计规则检查", "Design rule check"),
    ("功耗与 IR-Drop 分析", "Power & IR-drop analysis"),
    ("脚本化端到端跑通", "Scripted end-to-end flow"),
    ("实验事务、分支与决策", "Experiment transactions, branches & decisions"),
    ("设计状态 summarize/diff/explain", "Design-state summarize/diff/explain"),
    ("模型注册、校准与路由", "Model registry, calibration & routing"),
    ("目标分解与执行监控", "Goal decomposition & execution monitor"),
    ("验证编排与证书签发", "Verification orchestration & certificates"),
    ("SDK · API · 集成指南", "SDK · API · integration guides"),
    ("5 分钟快速开始", "5-minute quickstart"),
    ("Python / MCP / Tcl", "Python / MCP / Tcl"),
    ("安装、配置与最佳实践", "Install, configure & best practices"),
    ("Typed API 契约", "Typed API contracts"),
    ("48+ 期刊与会议卡片", "48+ journal & conference cards"),
    ("可复现评测与榜单", "Reproducible evals & leaderboards"),
    ("AIEDA / EDA / PDA / AIPDA", "AIEDA / EDA / PDA / AIPDA"),
    ("Flow / PD 研究方向", "Flow / PD research directions"),
    ("专利 · 软件 · 获奖", "Patents · software · awards"),
    ("技术分享与版本发布", "Tech posts & releases"),
    ("会议 · 竞赛 · 交流", "Conferences · contests · meetups"),
    ("发布与动态", "Releases & updates"),
    ("加入社区", "Join the community"),
    ("22 款 RTL→GDS 全流程工具", "22 RTL→GDS point tools"),
    ("Runtime · Observer · Router · Oracle · Factory", "Runtime · Observer · Router · Oracle · Factory"),
    ("Planner · Intent · Verify · Tech · Memory · Bridge", "Planner · Intent · Verify · Tech · Memory · Bridge"),
    ("Agent 原生工具", "Agent-native tools"),
    ("统一数据库 iDB", "Unified DB iDB"),
    ("真实流片验证", "Silicon-proven tape-outs"),
    ("论文成果", "Papers"),
    ("代码规模", "Codebase size"),
    ("开源许可", "License"),
    ("布尔优化与单元库映射，支持学习驱动的算子选择。", "Boolean optimization & library mapping with learning-driven operator choice."),
    ("综合后扇出修复与缓冲，为物理实现准备干净网表。", "Post-synthesis fanout fix & buffering for a clean netlist."),
    ("Die/Core、IO、宏单元与标准单元行生成。", "Die/Core, IO, macros, and standard-cell row generation."),
    ("电源地网格规划，连接标准单元轨到顶层 mesh。", "Power/ground mesh planning from cell rails to top mesh."),
    ("解析全局布局、合法化与详细布局，优化线长与密度。", "Analytical global place, legalization, and detailed place for wirelength & density."),
    ("Skew / latency / load 感知的时钟树综合。", "Skew / latency / load-aware clock tree synthesis."),
    ("建立/保持修复、DRV 修复、缓冲与门尺寸调整。", "Setup/hold fix, DRV repair, buffering & gate sizing."),
    ("引脚访问、轨道分配与规则约束下的详细布线。", "Pin access, track assignment, and rule-constrained detailed routing."),
    ("NLDM / Elmore / CCS；多周期、OCV 与路径诊断。", "NLDM / Elmore / CCS; multicycle, OCV, and path diagnostics."),
    ("静态/动态功耗估计与 IR-drop 分析。", "Static/dynamic power estimation and IR-drop analysis."),
    ("间距、宽度、包围与连通性等几何规则检查。", "Spacing, width, enclosure, and connectivity geometric checks."),
    ("寄生参数提取，3D 电容与电阻网络建模。", "Parasitic extraction with 3D C/R network modeling."),
    ("选择工具", "Pick tools"),
    ("调用 API", "Call the API"),
    ("集成 Agent", "Integrate your Agent"),
    ("浏览 40+ 款 Agent 原生工具矩阵——22 款 EDA 点工具覆盖 RTL 到 GDS 全流程，加上 Agent 基础设施与横向服务。每款工具都有清晰的 API 文档与调用示例。",
     "Browse 40+ Agent-native tools—22 EDA point tools covering RTL→GDS, plus Agent infra and services. Each tool ships with clear API docs and call examples."),
    ("统一的 Agent API 支持 Python、MCP 与 Tcl 三语言。同一语义空间，同一返回格式——无论你用哪种方式调用，结果都可被 Agent 直接消费。",
     "One Agent API across Python, MCP, and Tcl. Same semantics, same return shape—results are ready for Agents to consume."),
    ("将你的大模型接入 iEDA Agent API。Planner 把自然语言指令分解为工具调用序列，Runtime 管理实验与状态，Observer 提供中间结果反馈——你的 Agent 就能像资深工程师一样驱动芯片设计流程。",
     "Connect your LLM to the iEDA Agent API. Planner decomposes natural-language goals into tool calls; Runtime manages experiments; Observer feeds intermediate results—so your Agent can drive the flow like a seasoned engineer."),
    ("110nm 验证芯片", "110nm validation chip"),
    ("全流程打通，iEDA 工具链首次硅验证闭环，覆盖 RTL 到 GDS 全步骤。",
     "Full-flow bring-up; first silicon loop for the iEDA toolchain from RTL to GDS."),
    ("28nm SoC 流片", "28nm SoC tape-out"),
    ("先进工艺节点验证，时序收敛与功耗优化在真实硅片上获得确认。",
     "Advanced-node validation; timing closure and power opts confirmed on silicon."),
    ("28nm 加速器芯片", "28nm accelerator chip"),
    ("面向领域专用加速器的全流程实现，硅数据反馈优化工具算法。",
     "Domain-specific accelerator full flow; silicon data feeds tool algorithms."),
    ("110nm 混合信号芯片", "110nm mixed-signal chip"),
    ("数字与模拟混合设计流程验证，扩展工具链应用边界。",
     "Digital+analog mixed-signal flow validation, expanding toolchain coverage."),
    ("28nm 科研项目流片", "28nm research tape-out"),
    ("持续迭代，硅数据回流驱动工具改进与数据集构建。",
     "Continuous iteration—silicon data drives tool improvements and datasets."),
    ("开源 AI 辅助设计库，把设计状态导出为可学习向量。",
     "Open AI-assisted design library exporting design state as learnable vectors."),
    ("面向版图的预训练范式，连接表征、生成与评估。",
     "Layout pretraining paradigm linking representation, generation, and evaluation."),
    ("48+ 张卡片，支持按期刊/会议筛选，每张可进详情或原文。",
     "48+ cards with journal/conference filters; open details or the paper."),
    ("以 iDB 统一数据库为中枢，所有工具共享同一份设计状态。标准化 Interface 将每款工具的能力暴露为 api 一等公民，配套 evaluation 框架度量工具与 Agent 的表现。",
     "iDB is the hub—every tool shares one design state. A standard Interface makes each capability a first-class API, with evaluation measuring tools and Agents."),
    ("对工具开发者：一套接口即可接入生态。对 Agent 开发者：所有工具共享同一语义空间。",
     "For tool authors: one interface joins the ecosystem. For Agent authors: one shared semantic space."),
    ("综合、布图、电源、布局、时钟、优化、布线、时序、功耗、DRC、参数提取——每一款工具都是 headless 设计，提供统一 Agent API。可以被独立调用，也可由 iFlow 编排成端到端流。",
     "Synthesis, floorplan, power, place, clock, optimize, route, timing, power, DRC, extraction—each tool is headless with a unified Agent API. Call them alone or orchestrate with iFlow."),
    ("每个工具都可被 Agent 直接调用，返回结构化结果。",
     "Every tool is directly callable by Agents and returns structured results."),
    ("Agent 运行时环境提供实验管理与状态观察；Observer 监控工具执行与中间状态变化；Router 根据任务特征调度最优模型；Oracle 提供 ground-truth 参考信号；Factory 批量生产训练样本。",
     "Runtime manages experiments and state; Observer watches tool runs; Router picks models by task; Oracle supplies ground truth; Factory produces training samples."),
    ("让 Agent 的实验可管理、状态可观察、模型智能路由。",
     "Make Agent experiments manageable, state observable, and model routing smart."),
    ("Planner 将自然语言设计意图分解为工具调用序列；Intent 捕捉与形式化设计约束；Verify 自动检查中间结果是否满足约束；Tech 注入工艺知识；Memory 跨会话保持设计上下文；Bridge 连接外部模型与知识库。",
     "Planner turns natural-language intent into tool sequences; Intent captures constraints; Verify checks intermediates; Tech injects process knowledge; Memory keeps context; Bridge connects external models and knowledge bases."),
    ("计划、意图、验证、知识——让 Agent 真正理解芯片设计。",
     "Plan, intent, verify, knowledge—so Agents truly understand chip design."),
    ("22 款 RTL→GDS 全流程工具", "22 RTL→GDS full-flow tools"),
    ("Agent 原生 EDA 的<br/>统一底座", "Unified base for<br/>Agent-native EDA"),
    ("iDB 统一设计数据库 + Platform 执行平面 + Interface 多协议网关 + Evaluation 质量门禁 + Performance 可观测性——让 Agent 的每次调用都有确定性的状态、产物与反馈。",
     "iDB + Platform + Interface + Evaluation + Performance—so every Agent call has deterministic state, artifacts, and feedback."),
    ("五大模块", "Five modules"),
    ("从数据到执行、从接入到质量、从观察到反馈——每一层都让 Agent 有确定性的边界。",
     "From data to execution, ingress to quality, observation to feedback—each layer gives Agents deterministic boundaries."),
    ("iDB · 统一设计数据库", "iDB · Unified design database"),
    ("无论你用 Python 直接调用、通过 MCP 协议集成、还是用 Tcl 脚本编排——iEDA.ai 提供一致的 API 体验。五分钟即可让你的大模型驱动第一颗芯片的布局。",
     "Call from Python, integrate via MCP, or orchestrate with Tcl—iEDA.ai keeps one API experience. In five minutes, let your LLM drive the first placement."),
    ("5 分钟快速开始 →", "5-minute quickstart →"),
    ("三种协议，同一种体验", "Three protocols, one experience"),
    ("无论你偏好哪种调用方式，底层的 iDB 和工具链保持一致。",
     "Whichever call style you prefer, iDB and the toolchain stay the same."),
    ("更多", "More"),
    ("综合", "Synth"),
    ("网表", "Netlist"),
    ("布图", "Floorplan"),
    ("电源", "Power"),
    ("布局", "Place"),
    ("时钟", "Clock"),
    ("优化", "Opt"),
    ("布线", "Route"),
    ("时序", "Timing"),
    ("功耗", "Power"),
    ("签核", "Signoff"),
    ("提取", "Extract"),
    ("实验管理", "Experiments"),
    ("状态观察", "Observe"),
    ("模型路由", "Route models"),
    ("参考信号", "Reference"),
    ("样本生产", "Samples"),
    ("任务分解", "Plan"),
    ("意图捕捉", "Intent"),
    ("自动验证", "Verify"),
    ("工艺知识", "Tech"),
    ("上下文记忆", "Memory"),
    ("模型连接", "Bridge"),
    ("每个工具都可被 Agent 直接调用", "Each tool is directly callable by Agents"),
    ("共享设计状态，API 一等公民", "Shared design state · API first-class"),
    ("实验管理、状态观察、模型路由", "Experiments · observation · model routing"),
    ("计划、意图、验证、知识", "Plan · intent · verify · knowledge"),
    ("（Python / MCP / Tcl 标准接口）", "(Python / MCP / Tcl standard interface)"),
    ("统一设计数据库 · 共享内存状态", "Unified design DB · shared in-memory state"),
    ("流程编排       质量度量", "Flow orchestration   Quality metrics"),
    ("# Agent 直接调用 EDA 工具", "# Agent calls EDA tools directly"),
    ("用户: \"用标准约束跑 aes_core 布局\"", 'User: "Place aes_core with standard constraints"'),
    ("你的大模型 (LLM)", "Your LLM"),
    ("# Agent loads design, takes snapshot, calls tools", "# Agent loads design, takes snapshot, calls tools"),
    ("# One API, three protocols", "# One API, three protocols"),
    ("# Same iDB, same result", "# Same iDB, same result"),
]

# Sort longest first
PHRASES.sort(key=lambda x: len(x[0]), reverse=True)

AGENT_SECTIONS = [
    "platform",
    "developers",
    "community",
    "tools/eda",
    "tools/infra",
    "tools/services",
]

SHARED_PREFIXES = (
    "/assets/",
    "/res/",
    "/search-pro.worker.js",
    "/service-worker.js",
    "/manifest.webmanifest",
    "https://",
    "http://",
    "mailto:",
    "#",
)


def translate_text(html: str) -> str:
    for cn, en in PHRASES:
        html = html.replace(cn, en)
    return html


def rewrite_hrefs_to_en(html: str) -> str:
    def repl(m: re.Match[str]) -> str:
        q = m.group(1)
        url = m.group(2)
        if url.startswith(SHARED_PREFIXES) or url.startswith("/en/"):
            return m.group(0)
        if url == "/":
            return f"href={q}/en/{q}"
        if url.startswith("/"):
            return f"href={q}/en{url}{q}"
        return m.group(0)

    return re.sub(r'href=(["\'])(.*?)\1', repl, html)


def set_lang_en(html: str) -> str:
    html = html.replace('lang="zh-CN"', 'lang="en"')
    html = html.replace('lang="zh"', 'lang="en"')
    return html


def set_language_switch(html: str, cn_path: str) -> str:
    # EN page should link back to CN counterpart
    target = "/" if cn_path in ("", "index.html") else "/" + cn_path.replace("index.html", "").rstrip("/") + "/"
    if cn_path.endswith(".html") and not cn_path.endswith("index.html"):
        target = "/" + cn_path
    # normalize double slashes
    target = re.sub(r"/{2,}", "/", target)
    if not target.endswith(".html") and not target.endswith("/"):
        target += "/"
    html = re.sub(
        r'<a class="ai-language" href="[^"]*">EN</a>',
        f'<a class="ai-language" href="{target}">中文</a>',
        html,
    )
    html = re.sub(
        r'<a class="ai-language" href="[^"]*">中文</a>',
        f'<a class="ai-language" href="{target}">中文</a>',
        html,
    )
    return html


def convert_cn_page(src: Path, rel: str) -> str:
    html = src.read_text(encoding="utf-8")
    html = set_lang_en(html)
    html = rewrite_hrefs_to_en(html)
    html = set_language_switch(html, rel)
    html = translate_text(html)
    # brand home on EN pages
    html = html.replace('href="/en/" class="ai-brand"', 'href="/en/" class="ai-brand"')
    return html


def write_en_homepage() -> None:
    cn = (ROOT / "index.html").read_text(encoding="utf-8")
    html = set_lang_en(cn)
    html = rewrite_hrefs_to_en(html)
    html = set_language_switch(html, "index.html")
    html = translate_text(html)
    # title/description leftovers
    html = html.replace(
        "<title>iEDA.ai — EDA tooling built for IC design Agents</title>",
        "<title>iEDA.ai — EDA tooling built for IC design Agents</title>",
    )
    if "EDA tooling built for IC design Agents" not in html:
        html = re.sub(
            r"<title>.*?</title>",
            "<title>iEDA.ai — EDA tooling built for IC design Agents</title>",
            html,
            count=1,
        )
    html = re.sub(
        r'<meta content="[^"]*" name="description"/>',
        '<meta content="iEDA.ai: 40+ headless EDA tools, unified database, full Agent API—let your LLM drive chip design." name="description"/>',
        html,
        count=1,
    )
    out = ROOT / "en" / "index.html"
    out.write_text(html, encoding="utf-8")
    print(f"wrote {out.relative_to(ROOT)}")


def mirror_agent_pages() -> None:
    count = 0
    for section in AGENT_SECTIONS:
        src_root = ROOT / section
        if not src_root.exists():
            print(f"skip missing {section}")
            continue
        for src in sorted(src_root.rglob("*.html")):
            rel = str(src.relative_to(ROOT))
            dst = ROOT / "en" / src.relative_to(ROOT)
            dst.parent.mkdir(parents=True, exist_ok=True)
            html = convert_cn_page(src, rel)
            dst.write_text(html, encoding="utf-8")
            count += 1
            print(f"mirrored {rel} -> en/{rel}")
    print(f"mirrored {count} pages")


def sync_cn_nav_language_links() -> None:
    """Ensure CN Agent pages language switch points to existing EN mirrors."""
    for section in AGENT_SECTIONS:
        src_root = ROOT / section
        if not src_root.exists():
            continue
        for src in sorted(src_root.rglob("*.html")):
            rel = str(src.relative_to(ROOT))
            html = src.read_text(encoding="utf-8")
            en_href = "/en/" + rel.replace("index.html", "").rstrip("/")
            if rel.endswith("index.html"):
                en_href = "/en/" + rel[: -len("index.html")]
            else:
                en_href = "/en/" + rel
            en_href = re.sub(r"/{2,}", "/", en_href)
            if not en_href.endswith(".html") and not en_href.endswith("/"):
                en_href += "/"
            new_html, n = re.subn(
                r'<a class="ai-language" href="[^"]*">EN</a>',
                f'<a class="ai-language" href="{en_href}">EN</a>',
                html,
            )
            if n:
                src.write_text(new_html, encoding="utf-8")
                print(f"fixed CN lang link {rel} -> {en_href}")


def main() -> None:
    write_en_homepage()
    mirror_agent_pages()
    sync_cn_nav_language_links()
    # also fix CN homepage EN link (already /en/)
    print("done")


if __name__ == "__main__":
    main()
