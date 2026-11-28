# Chinese Enterprise & Academic Themes (10)

Copy only the `[data-theme="..."]` blocks needed into the deck's `<style>`. Shared enterprise logos are deduplicated under `assets/brands/中国电建/` and `assets/brands/中汽研/`.

```css
/* 1. 中国电信 — 政企红银灰权威汇报 (Logos + Skyline BG) */
[data-theme="中国电信"] {
  --is-dark: 0; color-scheme: light;
  --bg: #FFFFFF; --bg-subtle: #F7F8FA; --surface: #F3F4F6; --surface-elevated: #FFFFFF;
  --border: #CFCFCF; --grid-line: rgba(43, 47, 51, 0.07);
  --text: #111827; --text-secondary: #2B2F33; --text-muted: #5A6270; --text-on-primary: #FFFFFF;
  --primary: #C00000; --primary-soft: rgba(192, 0, 0, 0.09);
  --accent: #E55B5B; --accent-soft: rgba(229, 91, 91, 0.12); --accent-2: #DCEAF8;
  --positive: #15803D; --warning: #D97706; --danger: #C00000;
  --code-bg: #181C22; --code-border: #2D333D; --code-text: #F3F4F6;
  --code-kw: #F87171; --code-str: #4ADE80; --code-num: #60A5FA; --code-comment: #9CA3AF;
  --diff-add-bg: rgba(34, 197, 94, 0.16); --diff-add-text: #86EFAC;
  --diff-del-bg: rgba(192, 0, 0, 0.22); --diff-del-text: #FCA5A5;
  --font-heading: "PingFang SC", "Microsoft YaHei", SimHei, sans-serif;
  --font-body: "PingFang SC", "Microsoft YaHei", Arial, sans-serif;
  --font-mono: Consolas, "Courier New", monospace;
  --brand-logo-light: url("assets/brands/中国电信/logo.png");
  --brand-logo-dark: url("assets/brands/中国电信/logo.png");
}

/* 2. 中国电建 — POWERCHINA 集团蓝洋红标准版 (Logos) */
[data-theme="中国电建"] {
  --is-dark: 0; color-scheme: light;
  --bg: #FFFFFF; --bg-subtle: #F7F9FC; --surface: #F4F6F8; --surface-elevated: #FFFFFF;
  --border: #D8E0EA; --grid-line: rgba(0, 78, 161, 0.07);
  --text: #1A1A1A; --text-secondary: #333C48; --text-muted: #4A5568; --text-on-primary: #FFFFFF;
  --primary: #004EA1; --primary-soft: rgba(0, 78, 161, 0.10);
  --accent: #C90A4F; --accent-soft: rgba(201, 10, 79, 0.10); --accent-2: #0066CC;
  --positive: #15803D; --warning: #C9A227; --danger: #C90A4F;
  --code-bg: #0D1E36; --code-border: #1E3A5F; --code-text: #EDF2F7;
  --code-kw: #60A5FA; --code-str: #4ADE80; --code-num: #F472B6; --code-comment: #8FA3BF;
  --diff-add-bg: rgba(34, 197, 94, 0.16); --diff-add-text: #86EFAC;
  --diff-del-bg: rgba(201, 10, 79, 0.22); --diff-del-text: #FDA4AF;
  --font-heading: "Microsoft YaHei", "PingFang SC", SimHei, Arial, sans-serif;
  --font-body: "Microsoft YaHei", "PingFang SC", Arial, sans-serif;
  --font-mono: Consolas, monospace;
  --brand-logo-light: url("assets/brands/中国电建/电建logo.png");
  --brand-logo-dark: url("assets/brands/中国电建/电建logo.png");
}

/* 3. 中国电建_常规 — 浅底工程蓝 + 中国红点缀 */
[data-theme="中国电建_常规"] {
  --is-dark: 0; color-scheme: light;
  --bg: #FFFFFF; --bg-subtle: #F7F9FC; --surface: #F4F6F8; --surface-elevated: #FFFFFF;
  --border: #D6DEE8; --grid-line: rgba(0, 65, 141, 0.07);
  --text: #1A1A1A; --text-secondary: #334155; --text-muted: #4A5568; --text-on-primary: #FFFFFF;
  --primary: #00418D; --primary-soft: rgba(0, 65, 141, 0.10);
  --accent: #C41E3A; --accent-soft: rgba(196, 30, 58, 0.10); --accent-2: #0066CC;
  --positive: #15803D; --warning: #C9A227; --danger: #C41E3A;
  --code-bg: #0A1D37; --code-border: #1B3B63; --code-text: #EDF2F7;
  --code-kw: #60A5FA; --code-str: #4ADE80; --code-num: #FCD34D; --code-comment: #8EA4C0;
  --diff-add-bg: rgba(34, 197, 94, 0.16); --diff-add-text: #86EFAC;
  --diff-del-bg: rgba(196, 30, 58, 0.22); --diff-del-text: #FCA5A5;
  --font-heading: "Microsoft YaHei", "PingFang SC", SimHei, Arial, sans-serif;
  --font-body: "Microsoft YaHei", "PingFang SC", Arial, sans-serif;
  --font-mono: Consolas, monospace;
  --brand-logo-light: url("assets/brands/中国电建/电建logo.png");
  --brand-logo-dark: url("assets/brands/中国电建/电建logo.png");
}

/* 4. 中国电建_现代 — 深海科技蓝暗底宏大叙事版 */
[data-theme="中国电建_现代"] {
  --is-dark: 1; color-scheme: dark;
  --bg: #001F45; --bg-subtle: #052854; --surface: #072C61; --surface-elevated: #0C3A78;
  --border: rgba(226, 232, 240, 0.22); --grid-line: rgba(0, 136, 255, 0.12);
  --text: #FFFFFF; --text-secondary: #E2E8F0; --text-muted: #A3B8D4; --text-on-primary: #00142E;
  --primary: #0088FF; --primary-soft: rgba(0, 136, 255, 0.20);
  --accent: #FFD700; --accent-soft: rgba(255, 215, 0, 0.16); --accent-2: #C41E3A;
  --positive: #34D399; --warning: #FFD700; --danger: #F87171;
  --code-bg: #00142E; --code-border: #12396B; --code-text: #E2E8F0;
  --code-kw: #38BDF8; --code-str: #4ADE80; --code-num: #FFD700; --code-comment: #7C9BC2;
  --diff-add-bg: rgba(52, 211, 153, 0.18); --diff-add-text: #6EE7B7;
  --diff-del-bg: rgba(248, 113, 113, 0.20); --diff-del-text: #FCA5A5;
  --font-heading: "Microsoft YaHei", "PingFang SC", SimHei, Arial, sans-serif;
  --font-body: "Microsoft YaHei", "PingFang SC", Arial, sans-serif;
  --font-mono: Consolas, monospace;
  --brand-logo-light: url("assets/brands/中国电建/电建logo.png");
  --brand-logo-dark: url("assets/brands/中国电建/电建logo.png");
}

/* 5. 中汽研 — CATARC 权威技术咨询蓝 (Logos) */
[data-theme="中汽研"] {
  --is-dark: 0; color-scheme: light;
  --bg: #FFFFFF; --bg-subtle: #F8FAFC; --surface: #F8FAFC; --surface-elevated: #FFFFFF;
  --border: #E0E0E0; --grid-line: rgba(0, 64, 152, 0.07);
  --text: #262626; --text-secondary: #333333; --text-muted: #595959; --text-on-primary: #FFFFFF;
  --primary: #004098; --primary-soft: rgba(0, 64, 152, 0.10);
  --accent: #003B82; --accent-soft: rgba(0, 59, 130, 0.10); --accent-2: #CC0000;
  --positive: #15803D; --warning: #D97706; --danger: #CC0000;
  --code-bg: #0D1B2F; --code-border: #1E3556; --code-text: #E2E8F0;
  --code-kw: #60A5FA; --code-str: #4ADE80; --code-num: #FBBF24; --code-comment: #8FA3BF;
  --diff-add-bg: rgba(34, 197, 94, 0.16); --diff-add-text: #86EFAC;
  --diff-del-bg: rgba(204, 0, 0, 0.22); --diff-del-text: #FCA5A5;
  --font-heading: "Microsoft YaHei", "PingFang SC", SimHei, Arial, sans-serif;
  --font-body: "Microsoft YaHei", "PingFang SC", Arial, Calibri, sans-serif;
  --font-mono: Consolas, monospace;
  --brand-logo-light: url("assets/brands/中汽研/右上角 logo.png");
  --brand-logo-dark: url("assets/brands/中汽研/右上角 logo.png");
}

/* 6. 中汽研_商务 — 深蓝商务汇报版 */
[data-theme="中汽研_商务"] {
  --is-dark: 0; color-scheme: light;
  --bg: #FFFFFF; --bg-subtle: #F6F8FB; --surface: #F0F2F5; --surface-elevated: #FFFFFF;
  --border: #D9E0E8; --grid-line: rgba(0, 51, 102, 0.07);
  --text: #1F2937; --text-secondary: #374151; --text-muted: #5A6475; --text-on-primary: #FFFFFF;
  --primary: #003366; --primary-soft: rgba(0, 51, 102, 0.10);
  --accent: #0050B3; --accent-soft: rgba(0, 80, 179, 0.10); --accent-2: #D32F2F;
  --positive: #15803D; --warning: #D97706; --danger: #D32F2F;
  --code-bg: #001F4D; --code-border: #173E73; --code-text: #EDF2F7;
  --code-kw: #60A5FA; --code-str: #4ADE80; --code-num: #FBBF24; --code-comment: #93A8C4;
  --diff-add-bg: rgba(34, 197, 94, 0.16); --diff-add-text: #86EFAC;
  --diff-del-bg: rgba(211, 47, 47, 0.22); --diff-del-text: #FCA5A5;
  --font-heading: "Microsoft YaHei", "PingFang SC", SimHei, Arial, sans-serif;
  --font-body: "Microsoft YaHei", "PingFang SC", Arial, sans-serif;
  --font-mono: Consolas, monospace;
  --brand-logo-light: url("assets/brands/中汽研/右上角 logo.png");
  --brand-logo-dark: url("assets/brands/中汽研/右上角 logo.png");
}

/* 7. 中汽研_常规 — 标准浅底深蓝红标版 */
[data-theme="中汽研_常规"] {
  --is-dark: 0; color-scheme: light;
  --bg: #FFFFFF; --bg-subtle: #FAFAFA; --surface: #F5F5F5; --surface-elevated: #FFFFFF;
  --border: #E0E0E0; --grid-line: rgba(0, 64, 152, 0.06);
  --text: #333333; --text-secondary: #4D4D4D; --text-muted: #666666; --text-on-primary: #FFFFFF;
  --primary: #004098; --primary-soft: rgba(0, 64, 152, 0.10);
  --accent: #CC0000; --accent-soft: rgba(204, 0, 0, 0.09); --accent-2: #0066CC;
  --positive: #2E7D32; --warning: #D97706; --danger: #CC0000;
  --code-bg: #141C2B; --code-border: #2A3852; --code-text: #EEF2F7;
  --code-kw: #60A5FA; --code-str: #4ADE80; --code-num: #FBBF24; --code-comment: #94A3B8;
  --diff-add-bg: rgba(76, 175, 80, 0.18); --diff-add-text: #86EFAC;
  --diff-del-bg: rgba(204, 0, 0, 0.22); --diff-del-text: #FCA5A5;
  --font-heading: "Microsoft YaHei", "PingFang SC", SimHei, Arial, sans-serif;
  --font-body: "Microsoft YaHei", "PingFang SC", Arial, sans-serif;
  --font-mono: Consolas, monospace;
  --brand-logo-light: url("assets/brands/中汽研/右上角 logo.png");
  --brand-logo-dark: url("assets/brands/中汽研/右上角 logo.png");
}

/* 8. 中汽研_现代 — 极地灰内容页 + 科技蓝/霓虹青 */
[data-theme="中汽研_现代"] {
  --is-dark: 0; color-scheme: light;
  --bg: #F7F9FC; --bg-subtle: #EEF3F9; --surface: #FFFFFF; --surface-elevated: #FFFFFF;
  --border: #DCE4EE; --grid-line: rgba(0, 21, 41, 0.07);
  --text: #001529; --text-secondary: #374151; --text-muted: #5A6475; --text-on-primary: #001529;
  --primary: #1890FF; --primary-ink: #096DD9; --primary-soft: rgba(24, 144, 255, 0.12);
  --accent: #00B5D8; --accent-soft: rgba(0, 229, 255, 0.14); --accent-2: #001529;
  --positive: #15803D; --warning: #D97706; --danger: #DC2626;
  --code-bg: #001529; --code-border: #002B52; --code-text: #E6F7FF;
  --code-kw: #40A9FF; --code-str: #00E5FF; --code-num: #FBBF24; --code-comment: #8BA3BD;
  --diff-add-bg: rgba(0, 229, 255, 0.16); --diff-add-text: #67E8F9;
  --diff-del-bg: rgba(239, 68, 68, 0.18); --diff-del-text: #FCA5A5;
  --font-heading: "Microsoft YaHei", "PingFang SC", Arial, sans-serif;
  --font-body: "Microsoft YaHei", "PingFang SC", Arial, sans-serif;
  --font-mono: "JetBrains Mono", Consolas, monospace;
  --brand-logo-light: url("assets/brands/中汽研/右上角 logo.png");
  --brand-logo-dark: url("assets/brands/中汽研/右上角 logo.png");
}

/* 9. 招商银行 — 招行红 + 金融蓝精炼汇报 (KV + Logos) */
[data-theme="招商银行"] {
  --is-dark: 0; color-scheme: light;
  --bg: #FFFFFF; --bg-subtle: #FDF9F9; --surface: #F7F7F7; --surface-elevated: #FFFFFF;
  --border: #E9E9E9; --grid-line: rgba(200, 21, 45, 0.06);
  --text: #1F1F1F; --text-secondary: #3D3D3D; --text-muted: #666666; --text-on-primary: #FFFFFF;
  --primary: #C8152D; --primary-soft: rgba(200, 21, 45, 0.09);
  --accent: #2175D9; --accent-soft: rgba(33, 117, 217, 0.10); --accent-2: #8F0F1B;
  --positive: #15803D; --warning: #C87A00; --danger: #C8152D;
  --code-bg: #1B1718; --code-border: #382B2E; --code-text: #F5F3F4;
  --code-kw: #F87171; --code-str: #4ADE80; --code-num: #60A5FA; --code-comment: #A3989B;
  --diff-add-bg: rgba(34, 197, 94, 0.16); --diff-add-text: #86EFAC;
  --diff-del-bg: rgba(200, 21, 45, 0.22); --diff-del-text: #FCA5A5;
  --font-heading: "PingFang SC", "Microsoft YaHei", Arial, sans-serif;
  --font-body: "PingFang SC", "Microsoft YaHei", Arial, sans-serif;
  --font-mono: Consolas, monospace;
  --brand-bg-cover: url("assets/brands/招商银行/cover_bg.png");
  --brand-logo-light: url("assets/brands/招商银行/logo_dark.png");
  --brand-logo-dark: none;
  --cover-text: #FFFFFF; --cover-subtext: rgba(255, 255, 255, 0.88);
  --cover-scrim: linear-gradient(120deg, rgba(143, 15, 27, 0.45), rgba(200, 21, 45, 0.18));
}

/* 10. 重庆大学 — 重大蓝 + 晨曦金学术答辩 (Logos) */
[data-theme="重庆大学"] {
  --is-dark: 0; color-scheme: light;
  --bg: #FAFCFF; --bg-subtle: #F0F6FD; --surface: #EBF4FC; --surface-elevated: #FFFFFF;
  --border: #D0E2F5; --grid-line: rgba(0, 107, 183, 0.08);
  --text: #1A2E44; --text-secondary: #333D4A; --text-muted: #566678; --text-on-primary: #FFFFFF;
  --primary: #006BB7; --primary-soft: #E3F2FD;
  --accent: #004A82; --accent-soft: rgba(0, 74, 130, 0.10); --accent-2: #D4A84B;
  --positive: #15803D; --warning: #B8871F; --danger: #C62828;
  --code-bg: #102133; --code-border: #213B57; --code-text: #EEF5FC;
  --code-kw: #60A5FA; --code-str: #4ADE80; --code-num: #E8C675; --code-comment: #8FA8C2;
  --diff-add-bg: rgba(34, 197, 94, 0.16); --diff-add-text: #86EFAC;
  --diff-del-bg: rgba(239, 68, 68, 0.18); --diff-del-text: #FCA5A5;
  --font-heading: "Songti SC", "Noto Serif SC", "Microsoft YaHei", serif;
  --font-body: "PingFang SC", "Microsoft YaHei", Arial, sans-serif;
  --font-mono: Consolas, monospace;
  --brand-logo-light: url("assets/brands/重庆大学/重庆大学logo.png");
  --brand-logo-dark: url("assets/brands/重庆大学/重庆大学logo2.png");
}
```
