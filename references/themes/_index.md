# Themes Catalog & CSS Token Contract (50 Presets)

All 50 brand and theme presets ported from `ppt-master-plus` (38 registered brand specs + 12 integrated theme presets). Load **only the single category file** that contains the theme(s) you need for the deck — never read all four files in one run.

## 1. CSS Custom Property Contract

Every `[data-theme="<id>"]` block defines a uniform semantic token set. `deck-shell.html` defaults optional brand media variables to `none` on `:root` so switching themes (`T`) never leaks another brand's logos or KV backgrounds.

| Group | Required Tokens |
|---|---|
| Surfaces | `--bg`, `--bg-subtle`, `--surface`, `--surface-elevated`, `--border`, `--grid-line` |
| Ink | `--text`, `--text-secondary`, `--text-muted`, `--text-on-primary` |
| Accents | `--primary`, `--primary-ink` *(optional accessible text accent when `--primary` is bright orange/green)*, `--primary-soft`, `--accent`, `--accent-soft`, `--accent-2` |
| Semantics | `--positive`, `--warning`, `--danger` |
| Code / Diff | `--code-bg`, `--code-border`, `--code-text`, `--code-kw`, `--code-str`, `--code-num`, `--code-comment`, `--diff-add-bg`, `--diff-add-text`, `--diff-del-bg`, `--diff-del-text` |
| Typography | `--font-heading`, `--font-body`, `--font-mono` |
| Polarity | `--is-dark` (`0` light / `1` dark), `color-scheme: light \| dark` |
| Brand Media *(optional)* | `--brand-bg-cover`, `--brand-bg-toc`, `--brand-bg-content`, `--brand-logo-light`, `--brand-logo-dark` |

## 2. Color Discipline & Curated Free-Design Palettes

- **60–30–10 rule**: 60% canvas & whitespace (`--bg`), 30% structural surfaces & body ink (`--surface`, `--text`), 10% primary/accent emphasis (`--primary`, `--accent`). Max 4 visible colors per slide.
- **WCAG AA contrast**: `--bg` vs `--text` and `--surface` vs `--text` MUST achieve `>= 4.5:1`.
- **Forbidden generic defaults**: avoid unprompted neon cyan/magenta/fuchsia gradients on corporate or technical decks.
- **Data-viz semantic scale**: Positive `#16A34A` / `#2E7D32`, Warning `#D97706` / `#F57C00`, Negative `#DC2626` / `#C62828`.
- **3 curated technical palettes (when no brand fits)**:
  - **Terracotta + Sage**: `--primary: #C86D51; --accent: #5C7F5A; --bg: #FAF8F5; --text: #1F1D1A;`
  - **Teal + Slate**: `--primary: #2A7B88; --accent: #4A5568; --bg: #F8FAFB; --text: #1A202C;`
  - **Amber + Emerald**: `--primary: #D97706; --accent: #059669; --bg: #FFFDF9; --text: #1C1917;`

## 3. Master Lookup Index (50 Themes)

### A. Tech, Cloud & AI — [`tech-cloud.md`](tech-cloud.md) (18)

| Theme ID | Polarity | Primary | Brand Assets | Best For |
|---|---|---|---|---|
| `apsara_yunqi_26_light` | Light | `#0055FF` | KV + Logos | 云栖大会、阿里云/Hologres 浅色客户汇报与产品发布 |
| `alibaba` | Light | `#FF6A00` | Aliyun SVGs | 阿里云方案汇报、商业/平台解决方案 |
| `飞天发布` | Light | `#2609F5` | KV + Logo | 飞天发布时刻风格、阿里云重大技术发布 |
| `flink_ai_style` | Dark | `#04CF82` | Aliyun/Flink SVGs | Flink + Hologres 实时计算与 AI 技术架构深色宣讲 |
| `ffa_shenzhen` | Dark | `#9966F7` | KV + Logos | Flink Forward Asia 峰会、大数据流计算深色技术分享 |
| `anthropic` | Light | `#D97757` | SVG Marks | AI/LLM 技术架构、开发者布道、克制现代产品介绍 |
| `apple` | Light | `#000000` | — | 极简高留白 Keynote、高管汇报、重磅产品发布 |
| `linear` | Dark | `#5E6AD2` | — | 开发者工具、路线图、深色高精度工程与产品指标 |
| `stripe` | Light | `#635BFF` | — | 商业方案、API/平台架构、高质感 B2B 科技产品 |
| `notion` | Light | `#37352F` | — | 温润纸感知识沉淀、最佳实践手册、教程与文档演示 |
| `google` | Light | `#4285F4` | SVG Marks | 多产品生态介绍、开发者大会、技术培训 |
| `microsoft` | Light | `#00A4EF` | — | 企业 IT 架构、云迁移方案、生态赋能 |
| `aws` | Light | `#FF9900` | — | 云架构评审、Well-Architected 最佳实践、成本优化 |
| `nvidia` | Light | `#76B900` | — | AI 算力/GPU/数据中心高性能基准测试汇报 |
| `ibm` | Light | `#0F62FE` | — | 混合云、企业架构、严谨工程与咨询报告 |
| `tencent` | Light | `#3458B0` | — | 互联网平台、云与生态合作汇报 |
| `huawei` | Light | `#CF0A2C` | — | ICT/政企解决方案、能力展示与伙伴赋能 |
| `xiaomi` | Light | `#FF6900` | — | 消费科技发布、产品参数对比、直白产品宣讲 |

### B. Consulting, Finance & Design Systems — [`consulting-design.md`](consulting-design.md) (10)

| Theme ID | Polarity | Primary | Brand Assets | Best For |
|---|---|---|---|---|
| `mckinsey` | Light | `#051C2C` | — | CTO/高管决策汇报、战略诊断、结论先行咨询风 |
| `bcg` | Light | `#147B58` | — | 增长战略、数字化转型、竞争优势分析 |
| `bain` | Light | `#EE3224` | — | 结果导向业务复盘、绩效提升、尽调汇报 |
| `deloitte` | Light | `#86BC25` | — | 治理/合规/风险评估、企业咨询交付物 |
| `pwc` | Light | `#DB4E18` | — | 行业调研、审计与治理汇报 |
| `accenture` | Light | `#A100FF` | — | 数字化转型、系统集成与交付方案 |
| `jpmorgan` | Light | `#117ACA` | — | 金融行业客户方案、稳健研究与治理报告 |
| `swiss_style` | Light | `#0020C2` | — | 瑞士国际主义克莱因蓝、极严密网格与架构评审 |
| `swiss_grid` | Light | `#1D3557` | — | 深海蓝+瑞士红瓷白网格、技术白皮书与方法论 |
| `magazine` | Light | `#262626` | — | 暖纸衬线编辑风、深度洞察与行业观察 |

### C. Chinese Enterprise & Academic — [`china-enterprise.md`](china-enterprise.md) (10)

| Theme ID | Polarity | Primary | Brand Assets | Best For |
|---|---|---|---|---|
| `中国电信` | Light | `#C00000` | Logos + BG | 政企数字化方案、运营商行业汇报 |
| `中国电建` | Light | `#004EA1` | Logos | 能源基建工程项目与技术方案 |
| `中国电建_常规` | Light | `#00418D` | Logos | 浅底工程汇报、商务沟通与年度总结 |
| `中国电建_现代` | Dark | `#0088FF` | Logos | 深海蓝重大工程成果、国际化科技展示 |
| `中汽研` | Light | `#004098` | Logos | 汽车测评认证、行业技术交流 |
| `中汽研_商务` | Light | `#003366` | Logos | 深蓝商务汇报、高端客户交流 |
| `中汽研_常规` | Light | `#004098` | Logos | 标准浅底测评报告与技术规范 |
| `中汽研_现代` | Light | `#1890FF` | Logos | 科技感极浅灰内容页 + 深夜蓝封面 |
| `招商银行` | Light | `#C8152D` | KV + Logos | 金融/银行客户方案、交易银行与案例拆解 |
| `重庆大学` | Light | `#006BB7` | Logos | 学术答辩、高校合作与研究报告 |

### D. Creative & Technical Presets — [`creative-presets.md`](creative-presets.md) (12)

| Theme ID | Polarity | Primary | Brand Assets | Best For |
|---|---|---|---|---|
| `neumorphism` | Light | `#3B82F6` | — | 柔和微浮雕现代产品介绍 |
| `neon_tech` | Dark | `#9333EA` | — | 暗夜紫绿发光、AI/前沿科技发布 |
| `code_terminal` | Dark | `#22C55E` | — | 开发者终端绿/蓝暗色、DBA/运维 SQL 与架构深潜 |
| `glassmorphism` | Light | `#6366F1` | — | 浅灰玻璃糖果毛玻璃质感、现代 SaaS 产品 |
| `spectrum_chart` | Light | `#1E3A8A` | — | 纯白高对比数据图表、咨询级性能基准分析 |
| `dark_graph` | Dark | `#06B6D4` | — | 深炭黑青色节点图谱、数据拓扑与战略架构 |
| `cool_white` | Light | `#1E40AF` | — | 冷白细线白皮书、深度技术文档与学术汇报 |
| `black_gold` | Dark | `#D4AF37` | — | 纯黑哑光金、高端商业提案与发布会 |
| `dark_blue_mag` | Dark | `#F59E0B` | — | 深海蓝琥珀金衬线、高管叙事与故事性汇报 |
| `gold_index` | Dark | `#EAB308` | — | 深板岩灰香槟金、金融财报与核心 KPI 复盘 |
| `energy_growth` | Dark | `#F97316` | — | 深暗底高能橙青强对比、增长复盘与 BP |
| `sonic_neon` | Dark | `#7C3AED` | — | 赛博紫粉暗色、潮流趋势与活动发布 |

## 4. Recommended Bundled Theme Trios (for `T` Live Switcher)

Include the primary theme plus 2–3 compatible alternates in each generated deck:
- **阿里云 / Hologres 客户技术汇报**: `apsara_yunqi_26_light` (default) + `flink_ai_style` + `swiss_style` + `code_terminal`
- **CTO 战略与产品选型**: `mckinsey` (default) + `swiss_grid` + `stripe` + `linear`
- **DBA / 运维 / 开发最佳实践**: `code_terminal` (default) + `cool_white` + `anthropic` + `linear`
- **通用商业 / 深度内容**: `anthropic` (default) + `notion` + `magazine` + `dark_blue_mag`
