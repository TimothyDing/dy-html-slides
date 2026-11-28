# Expressive & Print Visual Styles (4)

Color-agnostic CSS rules bound to `var(--...)` tokens from the active `[data-theme]`. Copy **only the single locked `[data-style="..."]` block** into the deck's `<style>`.

## 1. `memphis`
- **Shape & Pop Energy**: Bold `2.5px` ink outlines, flat hard-offset sticker shadows (`5px 5px 0 var(--text)`), confident display headlines, bounded exuberant color blocks (`<= 40%` canvas coverage so focal text stays clear).

```css
[data-style="memphis"] {
  --radius-card: 10px; --radius-sm: 6px; --radius-pill: 999px; --border-width: 2.5px;
  --shadow-card: 5px 5px 0 var(--text); --backdrop-blur: none;
  --heading-weight: 900; --heading-tracking: -0.02em; --heading-line-height: 1.08;
  --body-weight: 500; --kicker-tracking: 0.10em;
  --slide-pad-x: 56px; --slide-pad-y: 40px; --grid-gap: 22px; --card-pad: 20px;
}
:where([data-style="memphis"]) .card { border: 2.5px solid var(--text); box-shadow: 5px 5px 0 var(--text); background: var(--surface); }
[data-style="memphis"] .card.card--accent { background: var(--primary-soft); box-shadow: 5px 5px 0 var(--primary); }
```

## 2. `zine`
- **Shape & Risograph Grit**: Print-flat `0px` blocks, raw `1.5px` ink frames, subtle `3px 3px 0` misregistered color offset shadows in `var(--accent)`, dot-matrix halftone pattern on headers or accent zones, poster display headline × plain sans body × typewriter mono annotations.

```css
[data-style="zine"] {
  --radius-card: 0px; --radius-sm: 0px; --radius-pill: 0px; --border-width: 1.5px;
  --shadow-card: 4px 4px 0 var(--accent-soft); --backdrop-blur: none;
  --heading-weight: 800; --heading-tracking: -0.02em; --heading-line-height: 1.06;
  --body-weight: 400; --kicker-tracking: 0.14em;
  --slide-pad-x: 54px; --slide-pad-y: 40px; --grid-gap: 20px; --card-pad: 18px;
  --style-bg-pattern: radial-gradient(var(--grid-line) 1px, transparent 1px);
  --style-bg-size: 16px 16px;
}
:where([data-style="zine"]) .card { border: 1.5px solid var(--text); box-shadow: 4px 4px 0 var(--primary-soft); }
```

## 3. `vintage-poster`
- **Shape & Mid-Century Warmth**: Confident flat color blocks (`8px` rounded-geometric edges), zero gradients, bold retro display hierarchy, generous poster negative space, thick horizontal divider bars separating narrative zones.

```css
[data-style="vintage-poster"] {
  --radius-card: 8px; --radius-sm: 4px; --radius-pill: 999px; --border-width: 2px;
  --shadow-card: none; --backdrop-blur: none;
  --heading-weight: 800; --heading-tracking: 0.01em; --heading-line-height: 1.10;
  --body-weight: 400; --kicker-tracking: 0.16em;
  --slide-pad-x: 64px; --slide-pad-y: 44px; --grid-gap: 24px; --card-pad: 22px;
}
[data-style="vintage-poster"] .slide-header { border-bottom: 4px solid var(--primary); padding-bottom: 12px; }
:where([data-style="vintage-poster"]) .card { border: 2px solid var(--border); background: var(--surface); }
[data-style="vintage-poster"] .card.card--accent { background: var(--primary); color: var(--text-on-primary); border-color: var(--primary); }
```

## 4. `paper-cut`
- **Shape & Tactile Depth**: Layered cut-paper sheets with soft tactile drop shadows (`0 10px 24px rgba(0, 0, 0, 0.10)`), crisp outline-free cards (each color reads as an overlapping paper sheet), cozy generous spacing and friendly rounded sans.

```css
[data-style="paper-cut"] {
  --radius-card: 16px; --radius-sm: 10px; --radius-pill: 999px; --border-width: 0px;
  --shadow-card: 0 10px 24px rgba(0, 0, 0, 0.10), 0 2px 6px rgba(0, 0, 0, 0.06); --backdrop-blur: none;
  --heading-weight: 700; --heading-tracking: -0.01em; --heading-line-height: 1.18;
  --body-weight: 400; --kicker-tracking: 0.08em;
  --slide-pad-x: 60px; --slide-pad-y: 44px; --grid-gap: 24px; --card-pad: 24px;
}
:where([data-style="paper-cut"]) .card { border: none; box-shadow: var(--shadow-card); }
[data-style="paper-cut"] .card.card--accent { background: var(--primary-soft); box-shadow: 0 14px 30px rgba(0, 0, 0, 0.13); }
```
