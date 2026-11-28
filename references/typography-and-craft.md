# Typography, Copy Craft, Screenshot Framing & Motion Standards

Distilled from `ppt-master-plus` (`strategist.md §g`, `design-engineering-craft.md`, `screenshot-framing.md`, `swiss_style.md`) and adapted for native offline HTML/CSS presentations.

---

## 1. Typography System & Offline Font Stacks

### Concord vs. Contrast Pairing Rule
Fonts across heading and body MUST form deliberate **contrast** (different family, serif × sans, or dramatic weight inversion) or **concord** (one cohesive family throughout).

**Forbidden look-alike pairings across roles** (allowed inside the same fallback stack, forbidden as heading vs. body):
- `Microsoft YaHei` ↔ `PingFang SC` ↔ `Heiti SC`
- `SimSun` ↔ `Songti SC` ↔ `STSong`
- `Arial` ↔ `Helvetica Neue` ↔ `Segoe UI`
- `Times New Roman` ↔ `Times`
- `Georgia` ↔ `Cambria`

**Curated technical & executive pairings (with zero-CDN offline CJK + Latin fallbacks):**

| Direction | `--font-heading` | `--font-body` | `--font-mono` |
|---|---|---|---|
| **Modern Engineering** | `"Inter", "Helvetica Neue", "PingFang SC", "Microsoft YaHei", sans-serif` | `"Inter", "PingFang SC", "Microsoft YaHei", sans-serif` | `"JetBrains Mono", "SF Mono", Consolas, monospace` |
| **Enterprise Tech (IBM/Cloud)** | `"IBM Plex Sans", "PingFang SC", "Microsoft YaHei", Arial, sans-serif` | `"IBM Plex Sans", "PingFang SC", "Microsoft YaHei", sans-serif` | `"IBM Plex Mono", Consolas, monospace` |
| **Editorial Tech / Consulting** | `"Instrument Serif", Georgia, "Noto Serif SC", "Songti SC", serif` | `"Inter", "PingFang SC", "Microsoft YaHei", sans-serif` | `"JetBrains Mono", Consolas, monospace` |
| **Alibaba / Cloud Product** | `"Alibaba PuHuiTi 2.0", "PingFang SC", "Microsoft YaHei", sans-serif` | `"PingFang SC", "Microsoft YaHei", Arial, sans-serif` | `"JetBrains Mono", Consolas, monospace` |
| **Terminal / DBA Deep-Dive** | `"Fira Code", "JetBrains Mono", Consolas, "PingFang SC", monospace` | `"Inter", "PingFang SC", "Microsoft YaHei", sans-serif` | `"Fira Code", "JetBrains Mono", Consolas, monospace` |
| **Academic / Whitepaper** | `Cambria, Georgia, "Songti SC", SimSun, serif` | `"PingFang SC", "Microsoft YaHei", Arial, sans-serif` | `Consolas, "Courier New", monospace` |

> Never ship unstyled system defaults (`Times` or bare `sans-serif`) and never rely on external Google Fonts CDN links to render legibly offline.

### Modular Px Ramp (`data-density` on `1280×720` Canvas)

Pick ONE density level deck-wide based on reading context — structural roles stay locked at one consistent size across every slide (never shrink titles or footnotes page by page to cram text):

| CSS Token | `text` (DBA / Leave-behind) | `balanced` (**Default**) | `presentation` (Keynote / Room) |
|---|---:|---:|---:|
| `--fs-cover` | `64px` | `76px` | `96px` |
| `--fs-section` | `48px` | `58px` | `72px` |
| `--fs-title` | `36px` | `42px` | `52px` |
| `--fs-kpi` | `48px` | `56px` | `72px` |
| `--fs-subtitle` | `26px` | `32px` | `38px` |
| `--fs-lead` | `24px` | `28px` | `34px` |
| `--fs-body` (**baseline**) | **`20px`** | **`24px`** | **`32px`** |
| `--fs-caption` | `16px` | `18px` | `22px` |
| `--fs-footnote` | `14px` | `14px` | `16px` |
| `--fs-code` | `15px` | `16px` | `18px` |

- **Core-message hierarchy lock**: A slide's main takeaway/lead line MUST stay `>= var(--fs-body)` (`.lead-line`). Never demote the key takeaway smaller than body text.
- **Body shrink floor**: If a single dense block still overflows after reflowing layout, drop ONLY that local block down by at most `4px` (e.g., `24px → 20px`) — never below `16px` for body prose.
- **Chinese heading length tiers** (prevent awkward widow wraps on cover & hero headlines):
  - `.h-zh-short` (≤ 8 chars, 1 line): `var(--fs-cover)` (`line-height: 1.05`)
  - `.h-zh-medium` (9–16 chars, 1–2 lines): `calc(var(--fs-cover) * 0.84)` (`line-height: 1.12`)
  - `.h-zh-long` (17+ chars, 2–3 lines): `calc(var(--fs-cover) * 0.68)` (`line-height: 1.18`)
- **Swiss weight-contrast law** (when `data-style="swiss-minimal"`): the larger the headline, the lighter its weight (`200–300`); the smaller the label/kicker/caption, the heavier its weight (`600`).

---

## 2. McKinsey High-Density Copy Craft

### Tag-Lead Framing (`【关键词】+ 短句`)
In multi-column cards, grids, and technical feature lists, never dump undifferentiated walls of prose. Anchor every item with a bold semantic tag followed by a crisp outcome sentence:
- ❌ *通过全面重构列存索引与执行引擎并优化内存隔离策略，大幅降低了高并发点查的延迟波动，P99 延迟降低了 65%*
- ✅ `<div class="tag-lead"><strong>【高并发点查】</strong> 联合主键与列存剪枝使 P99 延迟降低 <span class="hl">65%</span></div>`

### Inline Key-Information Lifting
Highlight only load-bearing facts inside body copy (`<strong class="hl">...</strong>`):
- **Lift**: numeric results (`10×`, `P99 < 15ms`, `-42% TCO`), crisp contrasts (`冷热分层`), and 1–2 load-bearing nouns per sentence.
- **Do NOT highlight**: conjunctions, generic verbs, structural labels, or every noun.
- **Prose vs. Bullets**: Keep continuous explanatory reasoning as short wrapped prose (`1.45–1.6` line-height); use bullets/tag-leads only for parallel points.

### Mandatory Footer Data-Source Line
Every data, KPI, benchmark, or comparison-table slide MUST reserve a subtle `12–14px` bottom source line (`.source-line`):
- Format: `数据来源：[测试环境 / 基准报告 / 系统名称]（截至 YYYY-MM）`
- Example: `数据来源：Hologres V3.1 TPC-H 1TB 内部基准测试，32CU 计算组，开启冷热分层（2026-10）`

---

## 3. CleanShot X Screenshot Framing (`.screenshot-frame`)

When a user supplies real product UI screenshots (console pages, SQL editor, monitoring dashboards), preserve 100% pixel fidelity — never redraw real UI as fake placeholder boxes. Wrap the `<img>` inside `.screenshot-frame` using semantic modifiers:

| Modifier Class | Visual Behavior | Recommended Pair |
|---|---|---|
| `.screenshot-frame` (default) | Clean subtle backdrop pad (`20px`) + macOS 3-dot window chrome + `object-fit: contain` | `soft-rounded`, `dark-tech`, `glassmorphism` |
| `.screenshot-frame--grid` | Subtle neutral dot/grid backdrop behind the screenshot | Technical console / observability dashboards |
| `.screenshot-frame--flat` | Zero radius, zero shadow, `1px` crisp hairline border, no traffic-light dots | `swiss-minimal`, `editorial`, `brutalist` |
| `.screenshot-frame--spacious` | `32px` generous backdrop padding for text-dense UI screenshots | Dense DBA parameter/monitoring screens |

> Always run `scripts/inline_assets.py` after inserting local screenshot `<img>` files so the deck stays a single offline HTML file.

---

## 4. Emil Kowalski Motion Craft (`data-motion`)

Every transition must serve a concrete purpose (spatial continuity, state cue, preventing jarring cuts) — never "just to look cool":
- **Default**: `data-motion="subtle"` — crisp `220ms cubic-bezier(0.22, 1, 0.36, 1)` (`ease-out`) slide entrance with `6px` subtle shift; set `data-motion="none"` when the user asks for instant zero-animation cuts.
- **Forbidden**: slow `ease-in` starts (feels sluggish); scaling from `scale(0)` (nothing materializes from zero — start from `scale(0.96)` + opacity); animating recurring chrome (header, footer, page number, progress bar, brand logo).
- **Staggered reveals (`.reveal`)**: use sparingly (`180–240ms`, `60ms` stagger cap, max 4 groups per slide).
- **Accessibility**: `@media (prefers-reduced-motion: reduce)` immediately disables all transitions and transforms.
