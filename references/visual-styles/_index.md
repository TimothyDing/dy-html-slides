# Visual Styles Catalog (21 Presets)

A **visual style** governs how a presentation **looks and feels** — geometry, corner radius, borders, elevation, whitespace rhythm, texture, and typographic weight character. It carries **NO brand HEX colors**; all colors come from the locked `[data-theme]` layer (`references/themes/`).

Load **only the single category file** containing your chosen `visual_style`.

## 1. Catalog Overview

### A. Corporate & Product — [`corporate-product.md`](corporate-product.md) (8)
| Style ID | Character | Recommended Themes | Best For |
|---|---|---|---|
| `swiss-minimal` | Grid-locked, `0px` corners, weight inversion, ≥35% whitespace, hairline rules | `swiss_style`, `swiss_grid`, `apple`, `mckinsey`, `apsara_yunqi_26_light` | CTO 战略、技术架构评审、高端咨询、产品发布会 |
| `soft-rounded` | `12–16px` rounded cards, gentle resting elevation, friendly clarity | `apsara_yunqi_26_light`, `stripe`, `google`, `alibaba`, `anthropic` | 企业产品介绍、客户方案、培训与功能演进 |
| `glassmorphism` | Translucent frosted `backdrop-filter` panels, subtle ambient radial blooms | `glassmorphism`, `linear`, `flink_ai_style`, `neon_tech` | AI 演示、现代 SaaS、科技大会视觉亮点页 |
| `dark-tech` | Dark canvas, crisp `4–6px` geometry, subtle glow borders, mono eyebrows | `flink_ai_style`, `linear`, `code_terminal`, `dark_graph`, `ffa_shenzhen` | 实时数仓/流计算架构、DBA/开发者大会、技术深潜 |
| `blueprint` | Schematic grid paper, thin single-weight frames, engineering annotations | `dark_graph`, `code_terminal`, `flink_ai_style`, `中国电建_现代` | 系统架构拓扑、数据链路、工程白皮书与运维手册 |
| `marble-luxury` | Asymmetric stone-grain zone, `0px` corners, metallic hairline dividers | `black_gold`, `gold_index`, `cool_white` | 高端品牌提案、董事会汇报、重磅战略发布 |
| `sage-minimal` | Ultra-light CJK headings, generous breathing room, soft tinted washes | `notion`, `anthropic`, `cool_white` | 清新产品发布、ESG/可持续发展、极简叙事 |
| `dark-serif` | Near-black matte ink canvas, refined serif voice, restrained accent rules | `black_gold`, `dark_blue_mag`, `gold_index` | 正式商业计划书、投资备忘录、深度金融/法律汇报 |

### B. Editorial & Publication — [`editorial-publication.md`](editorial-publication.md) (4)
| Style ID | Character | Recommended Themes | Best For |
|---|---|---|---|
| `editorial` | Magazine serif/sans interplay, monospace kickers, column hairlines, prose-first | `magazine`, `notion`, `cool_white`, `mckinsey` | 深度行业洞察、技术白皮书、长篇案例复盘 |
| `photo-editorial` | Full-bleed imagery leads, restrained caption columns, scrim overlays (falls back to `editorial` if no photo) | `apple`, `magazine`, `apsara_yunqi_26_light` | 摄影/展台视觉主导、场景故事与品牌案例 |
| `data-journalism` | Bloomberg/Economist density, multi-column micro-charts, crisp source lines | `spectrum_chart`, `mckinsey`, `cool_white`, `dark_graph` | 性能基准测试报告、市场/财报数据复盘、成本分析 |
| `brutalist` | Heavy rules, sharp `0px` boxes, irregular newspaper columns, display×serif×mono | `swiss_style`, `bain`, `alibaba` | 年度技术复盘、宣言式观点、高密度调研摘要 |

### C. Expressive & Print — [`expressive-print.md`](expressive-print.md) (4)
| Style ID | Character | Recommended Themes | Best For |
|---|---|---|---|
| `memphis` | Bold 2–3px outlines, hard offset sticker shadows, geometric energy | `google`, `xiaomi`, `energy_growth` | 活动预热、年轻消费品牌、创意提案 |
| `zine` | Print-flat cut-and-paste blocks, riso misregistration borders, halftone grit | `swiss_grid`, `sonic_neon`, `anthropic` | 设计分享、独立文化、反模板化技术脱口秀 |
| `vintage-poster` | Bold flat mid-century blocks, generous poster negative space, zero gradients | `pwc`, `magazine`, `招商银行` | 品牌历程、周年里程碑、经典叙事 |
| `paper-cut` | Stacked tactile sheets with soft layered shadows, warm friendly hierarchy | `notion`, `apsara_yunqi_26_light`, `google` | 教学科普、生态全景、轻松引导教程 |

### D. Hand-Drawn & Specialty — [`handdrawn-specialty.md`](handdrawn-specialty.md) (5)
| Style ID | Character | Recommended Themes | Best For |
|---|---|---|---|
| `sketch-notes` | Warm paper field, organic dashed/irregular frames, soft pastel washes | `notion`, `magazine`, `anthropic` | 新人培训、数仓概念入门科普、Workshop 课件 |
| `ink-notes` | Pale field, confident black ink lines, sparse single-accent highlights | `cool_white`, `swiss_style`, `notion` | 方法论拆解、Before/After 架构演进、技术原则 |
| `chalkboard` | Dark slate board, chalk-dashed framing, soft powdery accents | `code_terminal`, `dark_graph`, `linear` | 课堂式教程、DBA 实战训练营、算法原理讲解 |
| `ink-wash` | Vast rice-paper whitespace, calligraphic serif title × sans body, seal-like accent | `magazine`, `重庆大学`, `中国电信` | 东方文化、哲学/顶层理念、新中式品牌发布 |
| `pixel-art` | Crisp stepped `0px` pixel borders, hard offset shading, monospace retro HUD | `code_terminal`, `neon_tech`, `sonic_neon` | 极客技术分享、黑客松、游戏与复古科技 |

## 2. Fast Auto-Selection for Technical & Enterprise Presentations

- **CTO 战略 / 产品选型 / 架构评审**: `swiss-minimal` (light) or `dark-tech` (dark)
- **阿里云 / Hologres 客户综合汇报**: `soft-rounded` or `swiss-minimal` paired with `apsara_yunqi_26_light`
- **DBA / 数仓开发 / 运维深度最佳实践**: `blueprint` or `dark-tech` (dark) / `data-journalism` (light)
- **性能 Benchmark 与成本对比**: `data-journalism` or `swiss-minimal`
- **概念科普 / 客户培训 / Workshop**: `soft-rounded`, `editorial`, or `ink-notes`
