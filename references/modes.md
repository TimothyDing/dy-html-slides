# Communication Modes (6 Narrative Structures)

A **communication mode** controls *how you argue and sequence slides*, completely independent of `visual_style` and `theme`. Pick one mode at Design Lock based on audience and goal.

> **Speaker Notes Policy (Opt-In Only):** Do **not** generate `<aside class="notes">` by default (customer-shared HTML decks stay clean and concise). Only write `<aside class="notes">` when the user explicitly asks for speaker notes / 讲稿 / 备注; when requested, match the tone of the locked mode and avoid leaking internal-only objection scripts unless the user specifically asks for internal presenter coaching.

| Mode | Core Argument Arc | Slide Title Style | Evidence & Density | Best For (Enterprise / Tech PM) |
|---|---|---|---|---|
| `pyramid` | **SCQA → Answer First → MECE Proof** (Situation → Complication → Key Recommendation → 3–4 independent proof pillars → Next Steps) | **Assertion titles**: the title *is* the takeaway ("存算分离使大促扩容成本下降 48%") | Every claim paired with a comparison or concrete number; `balanced` or `text` density | **CTO / VP 决策汇报**、方案选型、架构评审、TCO/ROI 分析 |
| `instructional` | **Overview → Decompose → Worked Example → Practice/Checklist** (simple → complex, one concept per slide, parallel structure for sibling concepts) | **Concept/action titles**: clear step or mechanism ("Dynamic Tables 增量刷新机制与配置") | Concrete SQL/code examples + Do/Don't pairs; `balanced` or `text` density | **DBA / 数仓开发 / 运维最佳实践**、产品功能培训、迁移指南 |
| `narrative` | **Context → Tension/Pain → Turning Point → Resolution & Proof** (protagonist-grounded customer/system story arc) | **Beat titles**: move the story forward ("大促零点报表超时：传统 T+1 链路的瓶颈") | Real latency/cost pain points + before/after transformation; mix `breathing` turns with `dense` proof | **客户案例拆解**、产品升级演进故事、行业痛点共鸣 |
| `showcase` | **Big Hook → Dramatic Visual/Metric Beats → Crisp Capability Reveal → Closing Call** | **Short punchy headlines** (≤ 10 Chinese chars where possible) | High whitespace (`presentation` 32px or `balanced` 24px), big hero metrics, minimal bullets | **新品发布**、云栖大会/峰会展台宣讲、客户高层开场秀 |
| `briefing` | **Topic Map → Scannable Reference Blocks → Status/Matrix Summary** (neutral, complete, lookup-oriented — no manufactured thesis) | **Plain topical labels** ("V3.1 核心新特性清单"、"计算组规格与参数对照") | High scannability: tables, feature matrices, status badges; `text` (20px) or `balanced` | **版本发版速览**、参数对照手册、FAQ、项目周报/进展包 |
| `academic` | **Gap & Question → Method/Architecture → Empirical Benchmark → Limitations & Discussion** | **Precise descriptive or finding titles** | Strict attribution, full test-environment footnotes, reproducible methodology; `text` density | **深度内核原理剖析**、论文/白皮书解读、TPC-H/DS 基准评测报告 |
