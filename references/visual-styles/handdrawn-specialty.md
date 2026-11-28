# Hand-Drawn & Specialty Visual Styles (5)

Color-agnostic CSS rules bound to `var(--...)` tokens from the active `[data-theme]`. Copy **only the single locked `[data-style="..."]` block** into the deck's `<style>`.

## 1. `sketch-notes`
- **Shape & Warmth**: Friendly notebook aesthetic, soft paper canvas with faint dot grid, organic asymmetric border radii (`255px 15px 225px 15px / 15px 225px 15px 255px` subtle hand-drawn contour), pastel wash fills, completely flat 2D.

```css
[data-style="sketch-notes"] {
  --radius-card: 16px 12px 18px 14px; --radius-sm: 10px; --radius-pill: 999px; --border-width: 2px;
  --shadow-card: none; --backdrop-blur: none;
  --heading-weight: 700; --heading-tracking: 0em; --heading-line-height: 1.22;
  --body-weight: 400; --kicker-tracking: 0.08em;
  --slide-pad-x: 60px; --slide-pad-y: 44px; --grid-gap: 24px; --card-pad: 22px;
  --style-bg-pattern: radial-gradient(var(--grid-line) 1.5px, transparent 1.5px);
  --style-bg-size: 24px 24px;
}
:where([data-style="sketch-notes"]) .card { border: 2px solid var(--text); background: var(--primary-soft); }
```

## 2. `ink-notes`
- **Shape & Whiteboard Clarity**: Confident ink outlines on a pale field, crisp `4px` corners, sparse single-accent underlines and arrow callouts, high legibility for architecture whiteboarding, before/after trade-offs, and technical principles.

```css
[data-style="ink-notes"] {
  --radius-card: 4px; --radius-sm: 3px; --radius-pill: 4px; --border-width: 1.5px;
  --shadow-card: none; --backdrop-blur: none;
  --heading-weight: 700; --heading-tracking: -0.01em; --heading-line-height: 1.18;
  --body-weight: 400; --kicker-tracking: 0.10em;
  --slide-pad-x: 62px; --slide-pad-y: 44px; --grid-gap: 22px; --card-pad: 20px;
}
:where([data-style="ink-notes"]) .card { background: transparent; border: 1.5px solid var(--text); }
[data-style="ink-notes"] .card.card--accent { border-color: var(--primary); background: var(--primary-soft); }
[data-style="ink-notes"] .slide-header { border-bottom: 2px solid var(--text); padding-bottom: 12px; }
```

## 3. `chalkboard`
- **Shape & Classroom Pedagogy**: Dark slate ground, dashed/chalky `1.5px` borders, soft powdery accent highlights, generous room between concepts for teaching, DBA training camps, and step-by-step concept walkthroughs.

```css
[data-style="chalkboard"] {
  --radius-card: 8px; --radius-sm: 6px; --radius-pill: 999px; --border-width: 1.5px;
  --shadow-card: none; --backdrop-blur: none;
  --heading-weight: 600; --heading-tracking: 0.01em; --heading-line-height: 1.20;
  --body-weight: 400; --kicker-tracking: 0.12em;
  --slide-pad-x: 60px; --slide-pad-y: 44px; --grid-gap: 24px; --card-pad: 22px;
}
:where([data-style="chalkboard"]) .card { background: color-mix(in srgb, var(--surface) 45%, transparent); border: 1.5px dashed var(--border); }
[data-style="chalkboard"] .card.card--accent { border-color: var(--primary); background: var(--primary-soft); }
```

## 4. `ink-wash`
- **Shape & Literati Whitespace**: Vast rice-paper emptiness (`76px` lateral margins), calligraphic serif headings × clean sans body, borderless open blocks anchored only by thin vertical/horizontal rules and a single seal-like accent mark.

```css
[data-style="ink-wash"] {
  --radius-card: 0px; --radius-sm: 0px; --radius-pill: 2px; --border-width: 1px;
  --shadow-card: none; --backdrop-blur: none;
  --heading-weight: 500; --heading-tracking: 0.06em; --heading-line-height: 1.24;
  --body-weight: 400; --kicker-tracking: 0.22em;
  --slide-pad-x: 76px; --slide-pad-y: 52px; --grid-gap: 30px; --card-pad: 20px;
}
:where([data-style="ink-wash"]) .card { background: transparent; border: none; border-left: 2px solid var(--border); padding-top: 6px; padding-bottom: 6px; }
[data-style="ink-wash"] .card.card--accent { border-left: 3px solid var(--primary); }
```

## 5. `pixel-art`
- **Shape & Retro HUD**: Strict `0px` corners, crisp `2px` pixel outlines, hard `4px 4px 0` stepped drop shadows, monospace titles & HUD bars, flat layered color blocks with zero blur or gradients.

```css
[data-style="pixel-art"] {
  --radius-card: 0px; --radius-sm: 0px; --radius-pill: 0px; --border-width: 2px;
  --shadow-card: 4px 4px 0 var(--border); --backdrop-blur: none;
  --heading-weight: 700; --heading-tracking: 0.02em; --heading-line-height: 1.15;
  --body-weight: 400; --kicker-tracking: 0.14em;
  --slide-pad-x: 52px; --slide-pad-y: 40px; --grid-gap: 20px; --card-pad: 18px;
}
:where([data-style="pixel-art"]) .card { border: 2px solid var(--border); box-shadow: 4px 4px 0 var(--border); }
[data-style="pixel-art"] .card.card--accent { border-color: var(--primary); box-shadow: 4px 4px 0 var(--primary); }
```
