# Consulting, Finance & Design-System Themes (10)

Copy only the `[data-theme="..."]` blocks needed into the deck's `<style>`.

```css
/* 1. mckinsey — 深海军蓝 + 电光蓝高管咨询决策风 */
[data-theme="mckinsey"] {
  --is-dark: 0; color-scheme: light;
  --bg: #FFFFFF; --bg-subtle: #F7F9FB; --surface: #F2F4F6; --surface-elevated: #FFFFFF;
  --border: #D9DEE3; --grid-line: rgba(5, 28, 44, 0.07);
  --text: #051C2C; --text-secondary: #2B3E4D; --text-muted: #5A6872; --text-on-primary: #FFFFFF;
  --primary: #051C2C; --primary-soft: rgba(5, 28, 44, 0.08);
  --accent: #2251FF; --accent-soft: rgba(34, 81, 255, 0.10); --accent-2: #00A9F4;
  --positive: #0E7C5B; --warning: #C87A00; --danger: #C62828;
  --code-bg: #051C2C; --code-border: #16364D; --code-text: #ECF2F7;
  --code-kw: #60A5FA; --code-str: #34D399; --code-num: #FBBF24; --code-comment: #8FA4B5;
  --diff-add-bg: rgba(16, 185, 129, 0.16); --diff-add-text: #6EE7B7;
  --diff-del-bg: rgba(239, 68, 68, 0.18); --diff-del-text: #FCA5A5;
  --font-heading: Georgia, "Noto Serif SC", "Songti SC", serif;
  --font-body: Arial, "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-mono: "IBM Plex Mono", Consolas, monospace;
}

/* 2. bcg — 森林绿增长战略与数字化转型风 */
[data-theme="bcg"] {
  --is-dark: 0; color-scheme: light;
  --bg: #FFFFFF; --bg-subtle: #F8FAF8; --surface: #F4F6F4; --surface-elevated: #FFFFFF;
  --border: #D8DED9; --grid-line: rgba(20, 123, 88, 0.07);
  --text: #13221C; --text-secondary: #34443D; --text-muted: #5B6660; --text-on-primary: #FFFFFF;
  --primary: #147B58; --primary-soft: rgba(20, 123, 88, 0.10);
  --accent: #0A3D2C; --accent-soft: rgba(10, 61, 44, 0.09); --accent-2: #22C55E;
  --positive: #147B58; --warning: #C87A00; --danger: #C62828;
  --code-bg: #0A241A; --code-border: #1C4233; --code-text: #ECFDF5;
  --code-kw: #6EE7B7; --code-str: #A7F3D0; --code-num: #FDE68A; --code-comment: #86A899;
  --diff-add-bg: rgba(34, 197, 94, 0.16); --diff-add-text: #86EFAC;
  --diff-del-bg: rgba(239, 68, 68, 0.18); --diff-del-text: #FCA5A5;
  --font-heading: Arial, "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-body: Arial, "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-mono: "IBM Plex Mono", Consolas, monospace;
}

/* 3. bain — 猩红结果导向绩效复盘风 */
[data-theme="bain"] {
  --is-dark: 0; color-scheme: light;
  --bg: #FFFFFF; --bg-subtle: #FAFAFA; --surface: #F5F5F5; --surface-elevated: #FFFFFF;
  --border: #DCDCDC; --grid-line: rgba(0, 0, 0, 0.06);
  --text: #1A1A1A; --text-secondary: #3D3D3D; --text-muted: #5C5C5C; --text-on-primary: #0A0A0A;
  --primary: #EE3224; --primary-ink: #C41E14; --primary-soft: rgba(238, 50, 36, 0.09);
  --accent: #8C1B12; --accent-soft: rgba(140, 27, 18, 0.09); --accent-2: #1A1A1A;
  --positive: #15803D; --warning: #C87A00; --danger: #C62828;
  --code-bg: #1C1917; --code-border: #36302C; --code-text: #F5F5F4;
  --code-kw: #FCA5A5; --code-str: #86EFAC; --code-num: #FCD34D; --code-comment: #A8A29E;
  --diff-add-bg: rgba(34, 197, 94, 0.16); --diff-add-text: #86EFAC;
  --diff-del-bg: rgba(238, 50, 36, 0.20); --diff-del-text: #FCA5A5;
  --font-heading: Arial, "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-body: Arial, "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-mono: Consolas, monospace;
}

/* 4. deloitte — 德勤绿黑治理与咨询风 */
[data-theme="deloitte"] {
  --is-dark: 0; color-scheme: light;
  --bg: #FFFFFF; --bg-subtle: #F9FAF9; --surface: #F5F6F5; --surface-elevated: #FFFFFF;
  --border: #DBDEDB; --grid-line: rgba(0, 0, 0, 0.06);
  --text: #141514; --text-secondary: #3D403D; --text-muted: #63666A; --text-on-primary: #111111;
  --primary: #86BC25; --primary-ink: #4A7300; --primary-soft: rgba(134, 188, 37, 0.14);
  --accent: #000000; --accent-soft: rgba(0, 0, 0, 0.07); --accent-2: #0076A8;
  --positive: #4E8A00; --warning: #C87A00; --danger: #C62828;
  --code-bg: #141714; --code-border: #2C322C; --code-text: #F1F5F1;
  --code-kw: #A3E635; --code-str: #6EE7B7; --code-num: #60A5FA; --code-comment: #9CA3AF;
  --diff-add-bg: rgba(134, 188, 37, 0.20); --diff-add-text: #BEF264;
  --diff-del-bg: rgba(239, 68, 68, 0.18); --diff-del-text: #FCA5A5;
  --font-heading: Arial, "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-body: Arial, "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-mono: Consolas, monospace;
}

/* 5. pwc — 暖橙至深红光谱专业咨询风 */
[data-theme="pwc"] {
  --is-dark: 0; color-scheme: light;
  --bg: #FFFFFF; --bg-subtle: #FAF9F8; --surface: #F6F5F4; --surface-elevated: #FFFFFF;
  --border: #DEDBD8; --grid-line: rgba(0, 0, 0, 0.06);
  --text: #1F1C1A; --text-secondary: #403B38; --text-muted: #5C5754; --text-on-primary: #0A0A0A;
  --primary: #DB4E18; --primary-ink: #B2390B; --primary-soft: rgba(219, 78, 24, 0.10);
  --accent: #E88D14; --accent-soft: rgba(232, 141, 20, 0.12); --accent-2: #AD1B02;
  --positive: #15803D; --warning: #D97706; --danger: #AD1B02;
  --code-bg: #1C1816; --code-border: #362E2A; --code-text: #F7F5F4;
  --code-kw: #FB923C; --code-str: #FDE047; --code-num: #F472B6; --code-comment: #A8A29E;
  --diff-add-bg: rgba(34, 197, 94, 0.16); --diff-add-text: #86EFAC;
  --diff-del-bg: rgba(173, 27, 2, 0.22); --diff-del-text: #FCA5A5;
  --font-heading: Georgia, "Noto Serif SC", "Microsoft YaHei", serif;
  --font-body: Arial, "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-mono: Consolas, monospace;
}

/* 6. accenture — 锐利紫黑数字化转型风 */
[data-theme="accenture"] {
  --is-dark: 0; color-scheme: light;
  --bg: #FFFFFF; --bg-subtle: #FAF8FC; --surface: #F5F3F7; --surface-elevated: #FFFFFF;
  --border: #DCD8E0; --grid-line: rgba(161, 0, 255, 0.07);
  --text: #141118; --text-secondary: #3A3440; --text-muted: #5B5560; --text-on-primary: #FFFFFF;
  --primary: #A100FF; --primary-soft: rgba(161, 0, 255, 0.10);
  --accent: #000000; --accent-soft: rgba(0, 0, 0, 0.07); --accent-2: #460073;
  --positive: #15803D; --warning: #D97706; --danger: #DC2626;
  --code-bg: #14101A; --code-border: #2C2338; --code-text: #F5F3F7;
  --code-kw: #D8B4FE; --code-str: #6EE7B7; --code-num: #60A5FA; --code-comment: #9B90A6;
  --diff-add-bg: rgba(34, 197, 94, 0.16); --diff-add-text: #86EFAC;
  --diff-del-bg: rgba(239, 68, 68, 0.18); --diff-del-text: #FCA5A5;
  --font-heading: Arial, "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-body: Arial, "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-mono: "JetBrains Mono", Consolas, monospace;
}

/* 7. jpmorgan — 机构金融蓝稳健研究风 */
[data-theme="jpmorgan"] {
  --is-dark: 0; color-scheme: light;
  --bg: #FFFFFF; --bg-subtle: #F8FAFC; --surface: #F4F6F8; --surface-elevated: #FFFFFF;
  --border: #DDE2E7; --grid-line: rgba(0, 75, 135, 0.07);
  --text: #0F2030; --text-secondary: #314150; --text-muted: #54606C; --text-on-primary: #FFFFFF;
  --primary: #117ACA; --primary-soft: rgba(17, 122, 202, 0.10);
  --accent: #004B87; --accent-soft: rgba(0, 75, 135, 0.10); --accent-2: #0F2030;
  --positive: #157F3C; --warning: #B45309; --danger: #B91C1C;
  --code-bg: #0D1B2A; --code-border: #1F354D; --code-text: #EDF2F7;
  --code-kw: #60A5FA; --code-str: #4ADE80; --code-num: #FBBF24; --code-comment: #8A9EB2;
  --diff-add-bg: rgba(34, 197, 94, 0.16); --diff-add-text: #86EFAC;
  --diff-del-bg: rgba(239, 68, 68, 0.18); --diff-del-text: #FCA5A5;
  --font-heading: Georgia, "Noto Serif SC", Arial, serif;
  --font-body: Arial, "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-mono: Consolas, monospace;
}

/* 8. swiss_style — 瑞士国际主义克莱因蓝 (Alt accents: Safety Orange #FF6700 / Lime #16A34A) */
[data-theme="swiss_style"] {
  --is-dark: 0; color-scheme: light;
  --bg: #FFFFFF; --bg-subtle: #F7F7F7; --surface: #F5F5F5; --surface-elevated: #EAEAEA;
  --border: #D4D4D4; --grid-line: rgba(10, 10, 10, 0.08);
  --text: #0A0A0A; --text-secondary: #333333; --text-muted: #4B4B4B; --text-on-primary: #FFFFFF;
  --primary: #0020C2; --primary-soft: #E0E4FC;
  --accent: #0020C2; --accent-soft: #E0E4FC; --accent-2: #0A0A0A;
  --positive: #15803D; --warning: #C2410C; --danger: #DC2626;
  --code-bg: #0F0F12; --code-border: #26262B; --code-text: #F5F5F5;
  --code-kw: #818CF8; --code-str: #4ADE80; --code-num: #FBBF24; --code-comment: #9CA3AF;
  --diff-add-bg: rgba(34, 197, 94, 0.16); --diff-add-text: #86EFAC;
  --diff-del-bg: rgba(239, 68, 68, 0.18); --diff-del-text: #FCA5A5;
  --font-heading: "Inter", "Helvetica Neue", Arial, "PingFang SC", "Noto Sans SC", sans-serif;
  --font-body: "Inter", "Helvetica Neue", Arial, "PingFang SC", "Noto Sans SC", sans-serif;
  --font-mono: "JetBrains Mono", "Courier New", monospace;
}

/* 9. swiss_grid — 深海蓝 + 瑞士红瓷白网格 */
[data-theme="swiss_grid"] {
  --is-dark: 0; color-scheme: light;
  --bg: #F1FAEE; --bg-subtle: #E6F4E4; --surface: #FFFFFF; --surface-elevated: #FFFFFF;
  --border: #A8DADC; --grid-line: rgba(29, 53, 87, 0.09);
  --text: #1D3557; --text-secondary: #2B4B75; --text-muted: #456585; --text-on-primary: #FFFFFF;
  --primary: #1D3557; --primary-soft: rgba(29, 53, 87, 0.09);
  --accent: #E63946; --accent-soft: rgba(230, 57, 70, 0.11); --accent-2: #457B9D;
  --positive: #15803D; --warning: #D97706; --danger: #E63946;
  --code-bg: #14243B; --code-border: #263E5F; --code-text: #F1FAEE;
  --code-kw: #F87171; --code-str: #A8DADC; --code-num: #FCD34D; --code-comment: #89A8C2;
  --diff-add-bg: rgba(34, 197, 94, 0.16); --diff-add-text: #86EFAC;
  --diff-del-bg: rgba(230, 57, 70, 0.22); --diff-del-text: #FCA5A5;
  --font-heading: "PingFang SC", "Microsoft YaHei", SimHei, "Helvetica Neue", sans-serif;
  --font-body: Arial, "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-mono: Consolas, "JetBrains Mono", "Courier New", monospace;
}

/* 10. magazine — 暖纸墨水编辑出版风 (Alt palettes: Indigo #F7F9FC/#1A2F4C, Kraft #F5EFE6/#4B3621, Dune #FAF6F0/#3A2E2B) */
[data-theme="magazine"] {
  --is-dark: 0; color-scheme: light;
  --bg: #FBFBF9; --bg-subtle: #F4F2EC; --surface: #F5EFE6; --surface-elevated: #FFFFFF;
  --border: #DCD7CD; --grid-line: rgba(38, 38, 38, 0.07);
  --text: #262626; --text-secondary: #444444; --text-muted: #5C5C5C; --text-on-primary: #FBFBF9;
  --primary: #262626; --primary-soft: rgba(38, 38, 38, 0.07);
  --accent: #1A2F4C; --accent-soft: rgba(26, 47, 76, 0.10); --accent-2: #5F7F69;
  --positive: #2E5A3C; --warning: #9A6324; --danger: #9B2C2C;
  --code-bg: #242220; --code-border: #3B3734; --code-text: #F5EFE6;
  --code-kw: #93C5FD; --code-str: #86EFAC; --code-num: #FCD34D; --code-comment: #A3A3A3;
  --diff-add-bg: rgba(95, 127, 105, 0.22); --diff-add-text: #86EFAC;
  --diff-del-bg: rgba(185, 28, 28, 0.22); --diff-del-text: #FCA5A5;
  --font-heading: "Playfair Display", "Noto Serif SC", "Songti SC", Georgia, serif;
  --font-body: "Inter", "Helvetica Neue", "PingFang SC", "Noto Sans SC", sans-serif;
  --font-mono: "JetBrains Mono", Courier, monospace;
}
```
