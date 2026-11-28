# Corporate & Product Visual Styles (8)

All CSS rules below are strictly color-agnostic and bind to `var(--...)` tokens from the active `[data-theme]`. Copy **only the single locked `[data-style="..."]` block** into the deck's `<style>`.

## 1. `swiss-minimal` (Includes Swiss Internationalism Depth)
- **Shape & Grid**: `0px` corners everywhere, strictly flat 2D, no gradients or drop shadows. Snap all columns to a clean 12-column modular grid flush to the `64px` left safe margin; avoid double-padding inside nested grids.
- **Weight Inversion**: Large headlines use light weights (`300`/`200`) with tight tracking (`-0.03em`); body stays `400`; tiny kickers/captions/KPI labels use `600` for crisp legibility.
- **Color Discipline**: Dominant clean canvas (`>= 35%` whitespace), neutral surface cards (`var(--surface)`) with no border or `1px` hairline top rules; apply `var(--accent)` to `< 5%` of visual area (e.g., highlight only ONE hero card or tower per grid).

```css
[data-style="swiss-minimal"] {
  --radius-card: 0px; --radius-sm: 0px; --radius-pill: 0px; --border-width: 1px;
  --shadow-card: none; --backdrop-blur: none;
  --heading-weight: 300; --heading-tracking: -0.03em; --heading-line-height: 1.08;
  --body-weight: 400; --kicker-tracking: 0.14em;
  --slide-pad-x: 64px; --slide-pad-y: 44px; --grid-gap: 24px; --card-pad: 22px;
}
:where([data-style="swiss-minimal"]) .card { border: none; border-top: 2px solid var(--border); box-shadow: none; }
[data-style="swiss-minimal"] .card.card--accent { border-top: 3px solid var(--primary); background: var(--primary-soft); }
[data-style="swiss-minimal"] .slide-header { border-bottom: 1px solid var(--border); padding-bottom: 14px; }
[data-style="swiss-minimal"] .screenshot-frame { border-radius: 0; box-shadow: none; border: 1px solid var(--border); }
```

## 2. `soft-rounded`
- **Shape & Elevation**: Consistent `14px` card corners, pill tags, subtle resting shadows only on elevated cards (keep peer-grid cards light-bordered to avoid muddiness). Friendly, balanced corporate SaaS rhythm.

```css
[data-style="soft-rounded"] {
  --radius-card: 14px; --radius-sm: 8px; --radius-pill: 999px; --border-width: 1px;
  --shadow-card: 0 4px 16px rgba(0, 0, 0, 0.06); --backdrop-blur: none;
  --heading-weight: 700; --heading-tracking: -0.015em; --heading-line-height: 1.18;
  --body-weight: 400; --kicker-tracking: 0.10em;
  --slide-pad-x: 60px; --slide-pad-y: 42px; --grid-gap: 22px; --card-pad: 22px;
}
[data-style="soft-rounded"] .card--accent { border-color: var(--primary); background: var(--primary-soft); }
```

## 3. `glassmorphism`
- **Shape & Material**: Translucent frosted glass panels (`backdrop-filter: blur(16px)`), luminous hairline borders, soft radial ambient blooms rendered via CSS `radial-gradient` on `.slide::before`. Works best on dark themes (`linear`, `flink_ai_style`, `neon_tech`) or `glassmorphism` light theme.

```css
[data-style="glassmorphism"] {
  --radius-card: 16px; --radius-sm: 10px; --radius-pill: 999px; --border-width: 1px;
  --shadow-card: 0 8px 30px rgba(0, 0, 0, 0.12); --backdrop-blur: blur(16px);
  --heading-weight: 600; --heading-tracking: -0.02em; --heading-line-height: 1.15;
  --body-weight: 400; --kicker-tracking: 0.12em;
  --slide-pad-x: 60px; --slide-pad-y: 42px; --grid-gap: 22px; --card-pad: 22px;
  --style-bg-pattern: radial-gradient(circle at 86% 14%, var(--primary-soft), transparent 44%), radial-gradient(circle at 12% 88%, var(--accent-soft), transparent 42%);
}
:where([data-style="glassmorphism"]) .card {
  background: color-mix(in srgb, var(--surface) 74%, transparent);
  backdrop-filter: blur(16px); -webkit-backdrop-filter: blur(16px);
  border: 1px solid color-mix(in srgb, var(--border) 80%, transparent);
}
```

## 4. `dark-tech`
- **Shape & Depth**: Crisp `6px` corners, subtle grid backdrop, hairline glowing borders on featured modules, monospace uppercase kickers, high-contrast luminous numbers. No muddy dark drop-shadows — lift via border light and subtle outer glow.

```css
[data-style="dark-tech"] {
  --radius-card: 6px; --radius-sm: 4px; --radius-pill: 4px; --border-width: 1px;
  --shadow-card: 0 0 0 1px var(--border); --backdrop-blur: none;
  --heading-weight: 600; --heading-tracking: -0.02em; --heading-line-height: 1.15;
  --body-weight: 400; --kicker-tracking: 0.16em;
  --slide-pad-x: 60px; --slide-pad-y: 42px; --grid-gap: 20px; --card-pad: 20px;
  --style-bg-pattern: linear-gradient(to right, var(--grid-line) 1px, transparent 1px), linear-gradient(to bottom, var(--grid-line) 1px, transparent 1px);
  --style-bg-size: 40px 40px;
}
[data-style="dark-tech"] .card.card--accent {
  border-color: var(--primary);
  box-shadow: 0 0 24px var(--primary-soft), inset 0 1px 0 color-mix(in srgb, var(--primary) 40%, transparent);
}
```

## 5. `blueprint`
- **Shape & Engineering Language**: Schematic drawing grid backdrop (`24px` minor + `120px` major lines), thin outlined `1px` frames (`2px` corners), monospace technical tags (`SYS-01`, `LATENCY < 50ms`), zero filled decorative blobs. Annotation *is* the decoration.

```css
[data-style="blueprint"] {
  --radius-card: 2px; --radius-sm: 2px; --radius-pill: 2px; --border-width: 1px;
  --shadow-card: none; --backdrop-blur: none;
  --heading-weight: 600; --heading-tracking: -0.01em; --heading-line-height: 1.18;
  --body-weight: 400; --kicker-tracking: 0.18em;
  --slide-pad-x: 56px; --slide-pad-y: 40px; --grid-gap: 20px; --card-pad: 18px;
  --style-bg-pattern: linear-gradient(to right, var(--grid-line) 1px, transparent 1px), linear-gradient(to bottom, var(--grid-line) 1px, transparent 1px);
  --style-bg-size: 32px 32px;
}
:where([data-style="blueprint"]) .card {
  background: color-mix(in srgb, var(--surface) 60%, transparent);
  border: 1px solid var(--border);
}
[data-style="blueprint"] .card.card--accent { border: 1.5px dashed var(--primary); background: var(--primary-soft); }
```

## 6. `marble-luxury`
- **Shape & Contrast**: Sharp `0px` edges, bilateral editorial poise, ultra-bold display headings (`800`) paired with light supporting text (`300`), metallic-feel `1px` hairline rules in `var(--primary)`, completely flat cards with zero shadows.

```css
[data-style="marble-luxury"] {
  --radius-card: 0px; --radius-sm: 0px; --radius-pill: 0px; --border-width: 1px;
  --shadow-card: none; --backdrop-blur: none;
  --heading-weight: 800; --heading-tracking: 0.01em; --heading-line-height: 1.12;
  --body-weight: 300; --kicker-tracking: 0.22em;
  --slide-pad-x: 72px; --slide-pad-y: 48px; --grid-gap: 28px; --card-pad: 24px;
}
:where([data-style="marble-luxury"]) .card { background: transparent; border: none; border-top: 1px solid var(--primary); }
[data-style="marble-luxury"] .slide-header { border-bottom: 1px solid var(--border); padding-bottom: 16px; }
```

## 7. `sage-minimal`
- **Shape & Whitespace**: Extremely generous padding (`72px` lateral margins), slight `6px` corners, ultra-light headings (`300`), airy `1.65` body line-height, soft tinted wash panels without hard borders or drop shadows.

```css
[data-style="sage-minimal"] {
  --radius-card: 6px; --radius-sm: 4px; --radius-pill: 999px; --border-width: 1px;
  --shadow-card: none; --backdrop-blur: none;
  --heading-weight: 300; --heading-tracking: 0.02em; --heading-line-height: 1.25;
  --body-weight: 400; --kicker-tracking: 0.14em;
  --slide-pad-x: 72px; --slide-pad-y: 50px; --grid-gap: 28px; --card-pad: 26px;
}
:where([data-style="sage-minimal"]) .card { border: none; background: var(--bg-subtle); }
[data-style="sage-minimal"] .slide-body { line-height: 1.65; }
```

## 8. `dark-serif`
- **Shape & Tone**: Ink-dark matte plane, `0px` corners, hairline dividers (`1px`), restrained serif authority (`font-weight: 500` headings — avoid heavy black weights), single accent hairlines `< 5%` canvas, zero glows or shadows.

```css
[data-style="dark-serif"] {
  --radius-card: 0px; --radius-sm: 0px; --radius-pill: 0px; --border-width: 1px;
  --shadow-card: none; --backdrop-blur: none;
  --heading-weight: 500; --heading-tracking: 0.01em; --heading-line-height: 1.18;
  --body-weight: 300; --kicker-tracking: 0.20em;
  --slide-pad-x: 68px; --slide-pad-y: 46px; --grid-gap: 26px; --card-pad: 22px;
}
:where([data-style="dark-serif"]) .card { background: var(--surface); border: none; border-left: 2px solid var(--primary); }
[data-style="dark-serif"] .slide-header { border-bottom: 1px solid var(--border); padding-bottom: 14px; }
```
