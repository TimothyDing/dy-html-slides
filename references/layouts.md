# Slide Layouts, Rhythm & Technical Product Archetypes

All layouts run on a fixed **`1280px × 720px`** logical canvas (`overflow: hidden` enforced on every `.slide`, auto-scaled cleanly to any viewport by `deck-shell.html`). Safe area: **`1152px × 632px`** (default `64px` horizontal, `44px` vertical padding).

---

## 1. Page Rhythm & Anti-Repetition Discipline

Every slide declares `data-rhythm="anchor|dense|breathing"` and `data-layout="<archetype>"`:

| Rhythm | Role | Hard Discipline |
|---|---|---|
| `anchor` | Cover, TOC/Agenda, Section Divider, Closing CTA | Structural pacing; covers deliver a concrete hook + metadata, closings deliver an actionable thesis/CTA — never a bare centered "Thank You". |
| `dense` | Structured comparisons, architectures, SQL diffs, benchmarks, tables | Baseline information carrier; use clear grids, tag-leads, and visual anchors. |
| `breathing` | Hero statement, single big KPI, pull-quote, Swiss KPI tower | **No multi-card grids** (no 3-card rows or 2×2 boxes). Use naked type, `>= 40%` whitespace, hairline rules, or one dominant focal element. Include **at least 1 `breathing` slide per 4–5 `dense` slides**. |

**Anti-Repetition Rule (Zero AI-Slop Uniformity):**
- Never repeat the same `data-layout` 3 times consecutively (checked by `scripts/check_deck.py`).
- Vary column counts, split ratios (`50/50` → `65/35` → `1-col` → `3-col`), and content forms (cards → diagram → code-diff → chart → table → breathing hero).
- *Allowed exceptions*: deliberate Before/After paired slides or side-by-side benchmark comparison series.

### 11 Core Structural Patterns (Proportion Follows Information Weight)
1. Single-column centered (`820–960px` max width — covers, hero statements)
2. Symmetric 5:5 split (`.grid-2` — equal-weight comparisons)
3. Asymmetric 65:35 / 35:65 split (`.split-65-35`, `.split-35-65` — diagram/chart/code + insight rail)
4. Three-column synthesis (`.grid-3` — max 1 consecutive slide)
5. Four-quadrant 2×2 matrix (`.quadrant-grid` — trade-offs, architecture dimensions)
6. Top-bottom split (`.stack-v` — wide pipeline/timeline over concise summary bar)
7. KPI row + evidence panel (`.kpi-grid` + main chart/table below)
8. Process / milestone timeline (`.timeline-h` horizontal or `.timeline-v` vertical)
9. Full-bleed background + scrim (`.slide--brand-cover`, `.cover-bleed`)
10. Editorial sidebar + wide narrative rail (`.split-30-70`)
11. Negative-space focal hero (`45–60%` open canvas around 1 claim or 1 metric)

---

## 2. General Slide Archetypes (HTML Skeletons)

### Anchor Archetypes
- **`cover-hero`**: Add `.slide--brand-cover` when using a KV-equipped brand theme (`apsara_yunqi_26_light`, `飞天发布`, `ffa_shenzhen`, `招商银行`). Place `.brand-logo` in top-left, monospace `.kicker`, `.h-zh-medium` main title, concise subtitle, and bottom metadata bar (product version / date / presenter).
- **`toc-agenda`**: Add `.slide--brand-toc` if brand provides TOC KV. Two-column numbered agenda (`.agenda-list`) with `01`–`05` monospace index numerals and 1-line scope blurbs.
- **`section-divider`**: Giant low-opacity or primary chapter numeral (`02`) flush-left + chapter title + 1-sentence bridge explaining what the audience will learn next.
- **`closing-cta`**: Closing core thesis on left + 3 concrete next steps / POC milestones / resource links on right.

### Breathing Archetypes
- **`hero-statement`**: Open canvas, `.kicker` eyebrow, one dominant `.hero-claim` (`48–60px`), thin `64px` accent rule, and 1–2 line qualifier underneath.
- **`big-number-focus`**: Oversized `.hero-metric` (`96–128px` monospace/display in `var(--primary)`) + unit + crisp 1-line business/engineering interpretation + optional compact baseline comparison strip.
- **`quote-pull`**: `3px` left accent rule + large serif/editorial quote + concise attribution (`— 某头部电商数仓负责人`).
- **`swiss-kpi-tower`**: 3 staggered bottom-aligned `.kpi-tower` columns of increasing height; ONLY the rightmost hero tower carries `.kpi-tower--accent` (`var(--primary-soft)` + `3px` top accent rule).

### Dense General Archetypes
- **`asymmetric-split`** (`.split-65-35` / `.split-35-65`): Heavy side carries diagram, chart, code, or table; narrow rail carries 3 `tag-lead` takeaways + bottom `.callout-box`.
- **`two-col-compare`** (`.grid-2`): Paired heading bars + contrasting bullet/tag-lead cards (e.g., Legacy Architecture vs. Unified Lakehouse).
- **`three-pillar`** (`.grid-3`): 3 parallel `.card` blocks with 1 icon (`<svg class="icon"><use href="#outline-..."/></svg>`), crisp title, and 2–3 `tag-lead` lines. Highlight at most 1 card with `.card--accent`.
- **`quadrant-2x2`** (`.quadrant-grid`): 2×2 cells separated by clean axis labels and hairlines.
- **`kpi-dashboard`**: Top `.kpi-grid` (3–4 `.kpi-card` metrics with delta pills `.pill--pos`/`.pill--neg`) + bottom full-width evidence chart or summary panel.
- **`process-timeline`**: `.timeline-h` (4–5 numbered stage nodes connected by hairline track) or `.timeline-v` (vertical milestones with status badges).
- **`table-matrix`**: `.data-table` with inverted primary `<thead>`, subtle zebra rows, monospace right-aligned numbers, semantic status pills (`✓ 原生支持`, `△ 部分支持`, `✗ 不支持`), and bottom `.source-line`.

---

## 3. First-Class Technical & Data-Product Archetypes (CTO / DBA / DW Dev / Ops)

Use these exact HTML structures whenever explaining product architecture, data pipelines, SQL/config optimizations, benchmarks, or operational best practices.

### A. `architecture-layered` (Multi-Layer System Architecture + Interactive `.diagram-shell`)
Wrap complex SVGs (especially 10–15+ nodes) in `.diagram-shell` so viewers can zoom (`+`/`-`/Ctrl+wheel), drag to pan, and reset offline. Assign **one semantic color per functional role** end-to-end (layer border, heading, icons, and directional SVG arrowheads).

```html
<section class="slide slide--brand-content" data-rhythm="dense" data-layout="architecture-layered">
  <header class="slide-header">
    <div>
      <div class="kicker">ARCHITECTURE // 存算分离</div>
      <h2 class="slide-title">统一引擎承载实时写入与亚秒级多维分析</h2>
    </div>
    <div class="brand-logo" aria-hidden="true"></div>
  </header>
  <div class="slide-body split-65-35">
    <div class="diagram-shell" data-diagram-title="HSAP 架构拓扑">
      <div class="diagram-viewport">
        <!-- Inline SVG architecture with directional <marker id="arrow"> arrowheads -->
        <svg viewBox="0 0 720 440" width="100%" height="100%"><!-- ... --></svg>
      </div>
    </div>
    <div class="stack-v">
      <div class="card card--accent">
        <div class="card-title">核心机制</div>
        <div class="tag-lead"><strong>【计算组隔离】</strong> 读写/分析独立扩缩容，避免大查询挤占线上点查</div>
        <div class="tag-lead"><strong>【行列共存】</strong> 单份数据同时服务高并发 KV 点查与 OLAP 聚合</div>
      </div>
      <div class="callout-box"><strong>架构收益：</strong> 省去同步链路，端到端延迟由分钟级降至 <strong class="hl">&lt; 1 秒</strong></div>
    </div>
  </div>
  <footer class="slide-footer">
    <span class="source-line">架构参考：Hologres 存算分离多计算组架构</span>
    <span class="slide-num">03 / 08</span>
  </footer>
</section>
```

### B. `pipeline-dataflow` (Streaming & Batch Data Pipeline)
Horizontal `.pipeline-flow` stages connected by SVG/CSS chevrons, each stage carrying a role badge, component title, concise throughput/latency metric, and output artifact pill.

```html
<div class="pipeline-flow">
  <div class="pipe-stage">
    <span class="pill">01 采集</span>
    <h4>业务库 Binlog / Kafka</h4>
    <p>CDC 实时捕获变更事件</p>
    <div class="pipe-artifact">输出：变更流 JSON/Avro</div>
  </div>
  <div class="pipe-arrow" aria-hidden="true">→</div>
  <div class="pipe-stage pipe-stage--accent">
    <span class="pill pill--accent">02 实时加工</span>
    <h4>Flink 实时计算</h4>
    <p>关联维表与窗口聚合</p>
    <div class="pipe-artifact">延迟：&lt; 200ms</div>
  </div>
  <div class="pipe-arrow" aria-hidden="true">→</div>
  <div class="pipe-stage">
    <span class="pill">03 实时服务</span>
    <h4>Hologres 统一服务</h4>
    <p>高并发点查 + 即席 OLAP</p>
    <div class="pipe-artifact">QPS：100K+ / P99 &lt; 15ms</div>
  </div>
</div>
```

### C. `code-showcase` & `code-diff` (SQL / DDL / Parameter Tuning Comparison)
Always include a language header bar with offline Copy button (`.code-copy` wired automatically by `deck-shell.html`) and pair code with engineering impact annotations on the right rail.

```html
<div class="split-65-35">
  <div class="code-window">
    <div class="code-header">
      <span class="code-lang">SQL DIFF · 表属性与索引调优</span>
      <button class="code-copy" type="button">Copy</button>
    </div>
    <pre class="code-diff"><code><span class="diff-ctx">  CREATE TABLE orders_rt (order_id BIGINT, user_id TEXT, dt TEXT, amt NUMERIC);</span>
<span class="diff-del">- CALL set_table_property('orders_rt', 'orientation', 'row');</span>
<span class="diff-del">- -- 无聚类键与分布键，聚合查询全表扫描</span>
<span class="diff-add">+ CALL set_table_property('orders_rt', 'orientation', 'column');</span>
<span class="diff-add">+ CALL set_table_property('orders_rt', 'distribution_key', 'user_id');</span>
<span class="diff-add">+ CALL set_table_property('orders_rt', 'clustering_key', 'dt:desc,user_id');</span>
<span class="diff-add">+ CALL set_table_property('orders_rt', 'bitmap_columns', 'dt,status');</span></code></pre>
  </div>
  <div class="stack-v">
    <div class="card card--accent">
      <div class="card-title">调优收益</div>
      <div class="tag-lead"><strong>【局部裁剪】</strong> <code>clustering_key</code> 将扫描数据量降低 <strong class="hl">91%</strong></div>
      <div class="tag-lead"><strong>【避免 Shuffle】</strong> <code>distribution_key</code> 对齐关联键消除跨 Shard 重分布</div>
    </div>
    <div class="card">
      <div class="card-title">适用边界</div>
      <div class="tag-lead"><strong>【DBA 建议】</strong> 基数高于 100 万的列勿建 <code>bitmap_columns</code></div>
    </div>
  </div>
</div>
```

### D. `benchmark-insight` (De-Noised Direct-Labeled SVG Chart + Takeaway Rail)
Left/main column holds a clean inline SVG chart (direct numeric labels on bars/points, 1 focal series in `var(--primary)` and comparison baselines in muted gray, faint dashed gridlines, zero heavy box border); right column holds `.kpi-mini` headline gain + 2–3 `tag-lead` takeaways; footer carries mandatory `.source-line` with cluster spec and date.

### E. `best-practice-dodont` (Operational & SQL Best Practices)
Two-column `.dodont-grid` pairing `.dodont-card--do` (green accent bar + `✓ 推荐做法`) against `.dodont-card--dont` (red accent bar + `✗ 常见反模式`), mixing compact inline `<code>` snippets with concrete production consequences (`OOM`, `Shard 倾斜`, `锁等待`).

### F. `screenshot-focus` (CleanShot X Product Console Framing)
Asymmetric `.split-65-35`: `.screenshot-frame` wraps the real product UI screenshot (`<img src="...">`, inlined to base64 by `inline_assets.py`; if no screenshot is supplied yet, render a clean labeled mockup frame), paired with numbered callout annotations (`01`, `02`, `03`) on the right rail explaining key UI controls.
