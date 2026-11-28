# Editorial & Publication Visual Styles (4)

Color-agnostic CSS rules bound to `var(--...)` tokens from the active `[data-theme]`. Copy **only the single locked `[data-style="..."]` block** into the deck's `<style>`.

## 1. `editorial` (Includes Magazine Depth)
- **Shape & Hierarchy**: Column rules and `1px` hairlines instead of boxed cards; `2px` max corners; monospaced uppercase kicker eyebrow above every slide title (`SECTION 02 // ARCHITECTURE`); serif headline × clean sans body; printed-photograph thin frame around figures and screenshots.
- **Cadence**: Comfortable, quiet 6%+ outer margins (`72px`), prose-friendly rhythm (`line-height: 1.55`), accent reserved strictly for kickers, pull-quote rules, and key numbers.

```css
[data-style="editorial"] {
  --radius-card: 2px; --radius-sm: 2px; --radius-pill: 2px; --border-width: 1px;
  --shadow-card: none; --backdrop-blur: none;
  --heading-weight: 700; --heading-tracking: -0.015em; --heading-line-height: 1.14;
  --body-weight: 400; --kicker-tracking: 0.16em;
  --slide-pad-x: 72px; --slide-pad-y: 46px; --grid-gap: 28px; --card-pad: 20px;
}
[data-style="editorial"] .slide-header { border-bottom: 1px solid var(--text); padding-bottom: 14px; }
:where([data-style="editorial"]) .card { background: transparent; border: none; border-top: 1px solid var(--border); padding-left: 0; padding-right: 0; }
[data-style="editorial"] .card.card--accent { border-top: 2px solid var(--accent); background: var(--bg-subtle); padding: 18px 20px; }
```

## 2. `photo-editorial`
- **Shape & Rule**: Full-bleed imagery carries the page; text sits in quiet columns or behind a dark/light gradient scrim (`rgba(0,0,0,0.55)`). **Hard fallback**: if a slide has no real photograph/screenshot, render that slide using `editorial` column rules instead of an empty dashed image box.

```css
[data-style="photo-editorial"] {
  --radius-card: 0px; --radius-sm: 0px; --radius-pill: 2px; --border-width: 1px;
  --shadow-card: none; --backdrop-blur: none;
  --heading-weight: 600; --heading-tracking: -0.02em; --heading-line-height: 1.12;
  --body-weight: 400; --kicker-tracking: 0.16em;
  --slide-pad-x: 64px; --slide-pad-y: 44px; --grid-gap: 24px; --card-pad: 20px;
}
:where([data-style="photo-editorial"]) .card { background: var(--surface); border: none; border-left: 2px solid var(--accent); }
```

## 3. `data-journalism`
- **Shape & Density**: Bloomberg / Economist news-infographic precision. Tight structured multi-column grid (`48px` margins), inline micro-charts and data tables, hairline cell rules, monospace tabular numerals (`font-variant-numeric: tabular-nums`), mandatory source footer line. Zero ornamental shadows or gradients.

```css
[data-style="data-journalism"] {
  --radius-card: 2px; --radius-sm: 2px; --radius-pill: 2px; --border-width: 1px;
  --shadow-card: none; --backdrop-blur: none;
  --heading-weight: 700; --heading-tracking: -0.015em; --heading-line-height: 1.14;
  --body-weight: 400; --kicker-tracking: 0.12em;
  --slide-pad-x: 48px; --slide-pad-y: 36px; --grid-gap: 18px; --card-pad: 16px;
}
[data-style="data-journalism"] .slide { font-variant-numeric: tabular-nums; }
[data-style="data-journalism"] .slide-header { border-top: 3px solid var(--primary); padding-top: 10px; border-bottom: 1px solid var(--border); padding-bottom: 10px; }
:where([data-style="data-journalism"]) .card { background: var(--surface); border: 1px solid var(--border); }
```

## 4. `brutalist`
- **Shape & Grid**: Newspaper-dense raw structure, `0px` corners, heavy `2px` solid ink borders, visible masthead bars, irregular asymmetric column splits, stark display headline × dense body × monospace data contrast. Completely flat — zero shadows or soft gradients.

```css
[data-style="brutalist"] {
  --radius-card: 0px; --radius-sm: 0px; --radius-pill: 0px; --border-width: 2px;
  --shadow-card: none; --backdrop-blur: none;
  --heading-weight: 900; --heading-tracking: -0.03em; --heading-line-height: 1.02;
  --body-weight: 400; --kicker-tracking: 0.10em;
  --slide-pad-x: 44px; --slide-pad-y: 34px; --grid-gap: 14px; --card-pad: 16px;
}
[data-style="brutalist"] .slide-header { border-bottom: 3px solid var(--text); padding-bottom: 10px; }
:where([data-style="brutalist"]) .card { border: 2px solid var(--text); background: var(--bg); }
[data-style="brutalist"] .card.card--accent { background: var(--primary); color: var(--text-on-primary); border-color: var(--text); }
```
