#!/usr/bin/env python3
"""Translate residual Chinese on /en/train pages (visible text + titles)."""

from __future__ import annotations

import json
import re
import time
from pathlib import Path

from deep_translator import GoogleTranslator

ROOT = Path("/home/lxq/AiEDA-Web/ieda.aieda.cc")
EN_TRAIN = ROOT / "en" / "train"
CACHE = ROOT / "docs" / "en_train_zh_en_cache.json"
CJK = re.compile(r"[\u4e00-\u9fff]")

# Prefer these over machine translation for IA consistency.
OVERRIDES: dict[str, str] = {
    "学院": "Academy",
    "水滴计划": "Water Drop",
    "算法与数据结构": "Algorithms & data structures",
    "芯片与电路": "Chip & circuits",
    "EDA 模型": "EDA models",
    "数字电路": "Digital circuits",
    "光子 IC": "Photonic IC",
    "AI 线": "AI track",
    "C 语言线": "C track",
    "EDA 线": "EDA track",
    "Rust 线（选修）": "Rust track (optional)",
    "水滴计划 · 机器学习周次。": "Water Drop · machine-learning weeks.",
    "水滴计划 · Vibe 编程周次。": "Water Drop · Vibe programming weeks.",
    "水滴计划 · EDA 周次。": "Water Drop · EDA weeks.",
    "水滴计划 · Rust 周次。": "Water Drop · Rust weeks.",
    "从图论、动态规划到几何与数值方法。": "From graph theory and DP to geometry and numerical methods.",
    "从芯片类型、设计文件到物理设计流程与标准单元。": "From chip types and design files to PD flow and standard cells.",
    "布局等问题的建模与方法。": "Modeling and methods for placement and related problems.",
    "逻辑综合、物理设计与时序功耗。": "Logic synthesis, physical design, timing and power.",
    "硅光器件与版图验证。": "Silicon-photonic devices and layout verification.",
    "1 · 芯片基础": "1 · Chip basics",
    "2 · 设计文件": "2 · Design files",
    "3 · 设计流程": "3 · Design flow",
    "4 · 关键概念": "4 · Key concepts",
    "5 · 标准单元": "5 · Standard cells",
    "6 · 数据结构": "6 · Data structures",
    "7 · 算法": "7 · Algorithms",
    "1 问题背景": "1 Problem background",
    "1. 问题背景": "1. Problem background",
    "2 问题描述": "2 Problem description",
    "2. 问题描述": "2. Problem description",
    "2.1 描述": "2.1 Description",
    "2.2 问题case": "2.2 Problem cases",
    "2.2 问题Case": "2.2 Problem cases",
    "2.3 输出要求": "2.3 Output requirements",
    "2.3 输出文件": "2.3 Output files",
    "2.4 比赛环境": "2.4 Contest environment",
    "2.4 环境": "2.4 Environment",
    "3 输入输出": "3 Inputs & outputs",
    "3. 评分标准": "3. Scoring",
    "4 评估指标": "4 Evaluation metrics",
    "5 参考实现": "5 Reference implementation",
    "5 参考模型": "5 Reference models",
    "6 评测排名": "6 Evaluation ranking",
    "一、具体要求": "I. Requirements",
    "二、学习成果展示": "II. Learning outcomes",
    "二、实训题目": "II. Practice tasks",
    "三、参考资料": "III. References",
    "三、学习成果展示": "III. Learning outcomes",
    "四、参考资料": "IV. References",
    "基本概念": "Basic concepts",
    "谢谢": "Thank you",
    "引用": "References",
    "参考资料": "References",
    "例题": "Examples",
    "代码": "Code",
    "代码实现": "Code implementation",
    "定义": "Definition",
    "实现": "Implementation",
    "概述": "Overview",
    "介绍": "Introduction",
    "1 介绍": "1 Introduction",
    "前言": "Preface",
    "注意": "Notes",
    "习题": "Exercises",
    "证明": "Proof",
    "性质": "Properties",
    "应用": "Applications",
    "时间复杂度": "Time complexity",
    "时间复杂度？": "Time complexity?",
    "递推式": "Recurrence",
    "通项公式": "Closed-form formula",
    "链接": "Links",
    "链接：": "Link:",
    "文章来源": "Source",
    "参考：": "Reference:",
    "参考代码": "Reference code",
    "完整代码": "Full code",
    "输入格式": "Input format",
    "输出格式": "Output format",
    "输入样例": "Sample input",
    "输出样例": "Sample output",
    "输入输出样例": "Sample I/O",
    "题目概述": "Problem overview",
    "实战部分": "Hands-on section",
    "预备知识": "Prerequisites",
    "背景：": "Background:",
    "介绍：": "Introduction:",
    "A1-布局合法化算法实现": "A1 — Placement legalization",
    "A2-功能向量时序电路故障模拟": "A2 — Functional-vector timing fault simulation",
    "A3-增量式时序优化算法": "A3 — Incremental timing optimization",
    "A4-FPGA工艺映射算法及优化": "A4 — FPGA technology mapping & optimization",
    "A5-GPU加速布局优化算法": "A5 — GPU-accelerated placement optimization",
    "A6-GPU加速方程求解": "A6 — GPU-accelerated equation solving",
    "A7-VLSI 电路单元的自动布局": "A7 — Automatic VLSI cell placement",
    "M1-布局线长预测时延": "M1 — Wirelength-based delay prediction",
    "M2-时序矫正": "M2 — Timing correction",
    "M3-3D电容提取": "M3 — 3D capacitance extraction",
    "S1-数据流处理与分析": "S1 — Dataflow processing & analysis",
    "S2-标准格式文件压缩": "S2 — Standard-format file compression",
    "S3-内存数据拷贝与恢复": "S3 — In-memory copy & restore",
    "数据流处理与分析": "Dataflow processing & analysis",
    "牛顿迭代法": "Newton iteration",
    "康托展开": "Cantor expansion",
    "张量": "Tensors",
    "拉格朗日插值": "Lagrange interpolation",
    "数值优化SIMD": "Numerical optimization with SIMD",
    "数列（1）排列组合基础": "Sequences (1): permutations & combinations",
    "数列（2）卡特兰数": "Sequences (2): Catalan numbers",
    "数列（3）第一类斯特林数": "Sequences (3): Stirling numbers of the first kind",
    "数列（4）第二类斯特林数": "Sequences (4): Stirling numbers of the second kind",
    "7.3.13 特征多项式": "7.3.13 Characteristic polynomial",
    "特征多项式": "Characteristic polynomial",
    "凸包": "Convex hull",
    "高斯消元": "Gaussian elimination",
    "FFT快速傅里叶": "FFT (fast Fourier transform)",
    "快速傅里叶变换FFT": "Fast Fourier transform (FFT)",
    "7.4.1 图论基础": "7.4.1 Graph theory basics",
    "7.4.11 强连通分量和Kosaraju算法": "7.4.11 SCCs and Kosaraju",
    "7.4.12 最小费用流": "7.4.12 Min-cost flow",
    "7.4.2 搜索回溯": "7.4.2 Search & backtracking",
    "7.4.4 上下界网络": "7.4.4 Networks with lower/upper bounds",
    "7.4.5 二分图最大权匹配": "7.4.5 Maximum-weight bipartite matching",
    "7.4.7 双向搜索": "7.4.7 Bidirectional search",
    "DFS算法": "DFS",
    "二分图的最大匹配": "Maximum bipartite matching",
    "哈密顿回路和哈密顿路径": "Hamiltonian cycles and paths",
    "Floyd算法求多源最短路": "Floyd multi-source shortest paths",
    "图染色与匈牙利算法": "Graph coloring & Hungarian algorithm",
    "多边形三角剖分 (Triangulation)": "Polygon triangulation",
    "扫描线": "Sweep line",
    "扫描线 (sweep line)算法": "Sweep-line algorithm",
    "几何规划": "Geometric programming",
    "方程组的系统解法—高斯消元法": "Systematic solution of equations — Gaussian elimination",
    "芯片设计基础open documentation": "Chip design basics",
    "标准格式文件open documentation": "Standard design files",
    "芯片设计环节open documentation": "Chip design stages",
    "芯片设计概念open documentation": "Chip design concepts",
    "标准单元open documentation": "Standard cells",
    "7.1 几何算法open documentation": "7.1 Geometry algorithms",
    "7.2 动态规划open documentation": "7.2 Dynamic programming",
    "7.3 数值计算open documentation": "7.3 Numerical computing",
    "7.4 图论open documentation": "7.4 Graph theory",
    "EDA算法open documentation": "EDA algorithms",
}


def load_cache() -> dict[str, str]:
    if CACHE.exists():
        return json.loads(CACHE.read_text(encoding="utf-8"))
    return {}


def save_cache(cache: dict[str, str]) -> None:
    CACHE.write_text(json.dumps(cache, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def visible_cjk_lines(html: str) -> list[str]:
    t = re.sub(r"<script[\s\S]*?</script>", "", html)
    t = re.sub(r"<style[\s\S]*?</style>", "", t)
    text = re.sub(r"<[^>]+>", "\n", t)
    out = []
    for ln in text.splitlines():
        s = ln.strip()
        if s and s != "中文" and CJK.search(s):
            out.append(s)
    return out


def translate_phrase(text: str, translator: GoogleTranslator, cache: dict[str, str]) -> str:
    if text in OVERRIDES:
        return OVERRIDES[text]
    # Strip academy suffix for cache key consistency
    suffix = " | iEDA Academy"
    base, had_suffix = (text[: -len(suffix)], True) if text.endswith(suffix) else (text, False)
    if base in OVERRIDES:
        return OVERRIDES[base] + (suffix if had_suffix else "")
    # Drop polluted "open documentation"
    cleaned = re.sub(r"\s*open documentation\b", "", base).strip()
    if cleaned in OVERRIDES:
        return OVERRIDES[cleaned] + (suffix if had_suffix else "")
    key = cleaned
    if key in cache:
        en = cache[key]
    else:
        # Keep leading numbering / markers, translate body
        try:
            en = translator.translate(key)
            time.sleep(0.05)
        except Exception as exc:  # noqa: BLE001
            print(f"  translate fail: {key!r}: {exc}")
            en = key
        cache[key] = en
    if had_suffix:
        en = f"{en} | iEDA Academy"
    return en


def protect_attrs(html: str) -> tuple[str, list[str]]:
    held: list[str] = []

    def keep(m: re.Match[str]) -> str:
        held.append(m.group(0))
        return f"__ATTR_{len(held) - 1}__"

    # Protect href/src/action/data-* urls and id/name that may contain CJK filenames
    html = re.sub(
        r'\b(?:href|src|action|data-[\w-]+|id|name|aria-labelledby|aria-describedby)=("[^"]*"|\'[^\']*\')',
        keep,
        html,
        flags=re.I,
    )
    return html, held


def restore_attrs(html: str, held: list[str]) -> str:
    for i, val in enumerate(held):
        html = html.replace(f"__ATTR_{i}__", val)
    return html


def apply_replacements(html: str, mapping: list[tuple[str, str]]) -> str:
    html, held = protect_attrs(html)
    # Also protect language switch label
    html = html.replace(">中文<", ">__LANG_ZH__<")
    for zh, en in mapping:
        if zh in html:
            html = html.replace(zh, en)
    html = html.replace(">__LANG_ZH__<", ">中文<")
    # Clean leftover "open documentation" pollution in English titles
    html = re.sub(r"open documentation", "", html)
    html = re.sub(r"\s{2,}", " ", html)
    html = re.sub(r"\s+\| iEDA Academy", " | iEDA Academy", html)
    return restore_attrs(html, held)


def collect_phrases() -> list[str]:
    found: set[str] = set()
    for path in EN_TRAIN.rglob("*.html"):
        html = path.read_text(encoding="utf-8")
        for ln in visible_cjk_lines(html):
            found.add(ln)
            if ln.endswith(" | iEDA Academy"):
                found.add(ln[: -len(" | iEDA Academy")])
    return sorted(found, key=lambda s: (-len(s), s))


def main() -> None:
    cache = load_cache()
    translator = GoogleTranslator(source="zh-CN", target="en")
    phrases = collect_phrases()
    print(f"unique CJK phrases: {len(phrases)}")
    mapping: list[tuple[str, str]] = []
    for i, zh in enumerate(phrases, 1):
        en = translate_phrase(zh, translator, cache)
        if en != zh:
            mapping.append((zh, en))
        if i % 50 == 0:
            save_cache(cache)
            print(f"  translated {i}/{len(phrases)}")
    save_cache(cache)
    # longest first
    mapping.sort(key=lambda x: len(x[0]), reverse=True)

    changed = 0
    for path in sorted(EN_TRAIN.rglob("*.html")):
        raw = path.read_text(encoding="utf-8")
        new = apply_replacements(raw, mapping)
        if new != raw:
            path.write_text(new, encoding="utf-8")
            changed += 1
    print(f"updated files: {changed}")

    # Verify residual visible CJK
    left = 0
    samples = []
    for path in EN_TRAIN.rglob("*.html"):
        lines = visible_cjk_lines(path.read_text(encoding="utf-8"))
        if lines:
            left += 1
            samples.append((str(path), lines[:3]))
    print(f"files still with visible CJK: {left}")
    for p, s in samples[:15]:
        print(" ", p, "->", s)


if __name__ == "__main__":
    main()
