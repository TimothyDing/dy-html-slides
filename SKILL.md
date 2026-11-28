---
name: dy-html-slides
description: >
  Generate self-contained single-file HTML presentations using the ported visual
  styles, brand/theme color palettes, typography ramps, modular layouts, and
  technical diagram/chart craft. Intended for explicit manual invocation when
  the user asks for `dy-html-slides`.
---

# `dy-html-slides` — Single-File HTML Presentation Design System

Produce polished, **zero-dependency single-file `.html` presentations** that open offline via `file://` (ready to present fullscreen to CTOs/engineers, share over DingTalk/email, or export cleanly to 16:9 PDF). All visual craft—21 visual styles, 50 brand/theme palettes with official logos & KV backgrounds, typography ramps, modular + technical layouts, 139 visualization selection rules, and curated SVG icons—lives inside this standalone skill directory with zero external workflow overhead.

Match the user's language (default Chinese when the prompt/materials are Chinese).

---

## 1. Adaptive Workflow (Fast by Default, Zero Popups)

Choose the path based on input complexity—never launch web confirmation servers or pause slide-by-slide:

| Input Situation | Action |
|---|---|
| Prompt is clear/short (explicit topic, outline, ≤10 slides, or style/audience already given) **OR** user says "直接生成" / "直接出" | **Direct Generation**: lock design decisions internally and generate the complete `.html` in one pass. |
| Long/complex source material (e.g., full whitepaper/PRD) **and** audience, target length, or visual style are unspecified | **Quick 10-Second Plain-Text Check**: output ONE compact text block (below), wait for a brief confirmation, then generate the complete `.html` in one pass. |
| User asks to revise/restyle an existing `.html` deck | **Direct Edit**: modify CSS tokens, layouts, or individual `<section class="slide">` blocks in-place without regenerating untouched slides. |

### 10-Second Plain-Text Check Format (Only When Needed)
```text
- 受众与模式：[如 CTO + DBA / pyramid 结论先行]
- 推荐风格与配色：[visual_style + primary theme]（可选备选：[alt 1] / [alt 2]）
- 建议页数与大纲（约 N 页）：
  P01 [anchor / cover-hero] ...
  P02 [breathing / big-number-focus] ...
  P03 [dense / architecture-layered] ...
回复“行”直接生成，或直接改风格/页数。
```

---

## 2. Design Lock & Progressive Disclosure

Before writing HTML, lock **6 internal decisions** so every slide stays visually coherent without drifting mid-deck:

1. **`mode`** — 1 of 6 narrative structures (`pyramid`, `instructional`, `narrative`, `showcase`, `briefing`, `academic`).
2. **`visual_style`** — 1 of 21 geometry/texture styles (color-agnostic).
3. **`theme`** — 1 primary theme from the 50 presets + **2–3 compatible alternates** for live `T` theme switching.
4. **`delivery_density`** — `balanced` (24px body, default), `text` (20px dense DBA/reference leave-behind), or `presentation` (32px keynote).
5. **`icon_style`** — pick **ONE** stylistic pack per deck (`outline-*` OR `solid-*` OR `duotone-*`); `brand-*` logos may co-exist alongside it. Never mix generic icon styles.
6. **`page_plan`** — assign every slide a `data-rhythm` (`anchor` / `dense` / `breathing`), `data-layout`, and (where data/architecture appears) a visualization archetype. Enforce **≥1 `breathing` slide per 4–5 `dense` slides** and **never repeat the same `data-layout` 3 times consecutively**.

### Read ONLY What You Need (Never Glob All Catalogs)

| Need | Read First (Index) | Then Read ONLY the Selected File |
|---|---|---|
| Visual style CSS (21) | `references/visual-styles/_index.md` | One of: `corporate-product.md`, `editorial-publication.md`, `expressive-print.md`, `handdrawn-specialty.md` |
| Theme / Brand CSS (50) | `references/themes/_index.md` | One (or two if mixing alternates) of: `tech-cloud.md`, `consulting-design.md`, `china-enterprise.md`, `creative-presets.md` |
| Layouts & Tech Archetypes | `references/layouts.md` | Always read before authoring slides |
| Typography, Copy & Motion | `references/typography-and-craft.md` | Read when configuring fonts, Chinese heading tiers, tag-lead copy, screenshots, or motion |
| Charts & 15+ Node Diagrams | `references/visualizations.md` | Read whenever the deck includes charts, benchmarks, pipelines, or system architectures |
| Narrative Arc | `references/modes.md` | Read only if unsure how to structure the argument |
| Icons | `assets/icons.svg` | Copy **only** the `<symbol>` definitions actually referenced by `<use href="#..."/>` |

---

## 3. Single-File HTML Assembly Rules

Always start from `assets/deck-shell.html` as the canonical runtime skeleton (do not invent a new player shell or import Reveal.js/Tailwind/Chart.js CDNs):

1. **Root attributes**: Set `data-deck-id="<slug>"`, `data-theme="<primary>"`, `data-style="<style>"`, `data-density="balanced|text|presentation"`, and `data-motion="subtle|none"` on `<html>`.
2. **Inject Orthogonal CSS**:
   - Between `THEME_CSS_START` / `THEME_CSS_END`: paste the primary `[data-theme="..."]` block plus 2–3 compatible alternate themes from `references/themes/*.md`.
   - Between `STYLE_CSS_START` / `STYLE_CSS_END`: paste the single locked `[data-style="..."]` CSS block from `references/visual-styles/*.md`. Never inject hardcoded brand HEX values into `[data-style]`.
   - Between `THEMES_CONFIG_START` / `THEMES_CONFIG_END`: register the same 1–4 themes in `const THEMES = [...]` so the live switcher (`T`) works cleanly.
3. **Brand Logos & KV Backgrounds**:
   - Keep `--brand-bg-cover`, `--brand-bg-toc`, `--brand-bg-content`, `--brand-logo-light`, and `--brand-logo-dark` strictly inside their owning `[data-theme="..."]` selector (using relative `assets/brands/...` paths from `references/themes/*.md`).
   - Add `.slide--brand-cover` on cover slides, `.slide--brand-toc` on agenda slides, `.slide--brand-content` on content slides, and `<div class="brand-logo" aria-hidden="true"></div>` in headers. When the viewer switches to a different theme via `T`, non-brand themes default those tokens to `none`, automatically hiding foreign logos and KV images.
   - For Alibaba Cloud / Hologres decks on themes without a dedicated logo, you may bind `--brand-logo-light: url("assets/brands/aliyun/aliyun-logo-zh.svg");` (or `-en.svg` / `aliyun-flink-logo-zh.svg`).
4. **Offline Icons**: Copy ONLY the used `<symbol id="...">` elements from `assets/icons.svg` into `ICON_SPRITE_START`..`END`, and reference them via `<svg class="icon"><use href="#outline-database"/></svg>`.
5. **Visual Craft & Anti-Slop Discipline**:
   - **1280×720 zero-overflow budget**: keep copy crisp (~120–200 Chinese chars max on dense slides; ≤60 chars on breathing slides). Every slide must fit cleanly inside `1280×720` with generous margins (`>= 35%` whitespace on minimal/breathing pages).
   - **McKinsey Tag-Lead Framing**: inside cards and feature lists, use `<div class="tag-lead"><strong>【关键词】</strong> 简洁结果句</div>` instead of dense paragraphs; lift key metrics with `<strong class="hl">...</strong>`.
   - **De-Noised Inline SVG Charts**: direct numeric labels on bars/nodes, focal series in `var(--primary)`, baselines in muted neutral, faint dashed gridlines, zero thick plot box borders, and mandatory `.source-line` in `.slide-footer`.
   - **Technical Diagrams & Code**: use `.diagram-shell` + `.diagram-viewport` around complex SVG system architectures (10–15+ nodes, with directional `<marker orient="auto">` arrowheads and consistent semantic role colors); use `.code-window` + `.code-diff` + `.code-copy` for SQL/DDL/config comparisons; use `.dodont-grid` for DBA/Dev best practices; use `.screenshot-frame` for real user screenshots.
   - **No AI image generation**: if the user provides local screenshots/photos, embed them via `<img src="<path>">` inside `.screenshot-frame` or photo layouts; when no user images are given, rely purely on CSS gradients, bundled brand KV assets, and inline SVG visuals.
6. **Speaker Notes Are Opt-In Only**:
   - **Default**: omit `<aside class="notes">` completely so customer-shared `.html` files never expose presenter scripts (`deck-shell.html` automatically hides the Notes button and disables `N`).
   - **When explicitly requested** ("带讲稿" / "加演讲备注"): add `<aside class="notes">...</aside>` inside each `<section class="slide">` so `N` activates automatically.

---

## 4. Asset Inlining & Mandatory Verification

Every time a deck references **any** local file (brand KV/logos from `assets/brands/` or user-supplied local screenshots), run the stdlib asset packer first, then always run the validator:

```bash
# 1. Pack local images & CSS url(...) into deduplicated offline base64 data URIs
python3 <skill_dir>/scripts/inline_assets.py <output.html> --asset-root <skill_dir>/assets

# 2. Validate offline purity, WCAG AA contrast (>=4.5:1), placeholders, rhythm & density
python3 <skill_dir>/scripts/check_deck.py <output.html>
```

- **Hard gate**: Fix all `ERROR` findings reported by `check_deck.py` (un-inlined local assets, external CDN URLs, WCAG < 4.5:1 contrast, leftover `{{PLACEHOLDER}}` tokens) before handing the `.html` file to the user.
- Address `WARN` items (3+ consecutive identical layouts, missing `breathing` slide on ≥6-slide decks, high text density overflow risk) whenever practical.

---

## 5. Fast Iterative Editing & Delivery

- Deliver the generated `.html` path clearly along with a brief usage note: open directly in any browser (`file://`), `← →` / `Space` navigate, `G` overview grid, `T` switch bundled themes, `F` fullscreen, `P` print/export 16:9 PDF (and `N` notes only if requested).
- On follow-up edits ("把主题换成 Linear 暗色", "第 4 页改成 SQL Diff 对比", "帮我精简给 CTO 看"), edit the single `.html` file directly—re-run `inline_assets.py` only if new local images/brand assets were added, and re-run `check_deck.py` to confirm zero regressions.
