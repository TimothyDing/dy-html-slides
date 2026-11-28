# Creative & Technical Presets (12)

Ported from the 12 integrated `brand.json` presets in `templates/brands/`. Copy only the `[data-theme="..."]` blocks needed into the deck's `<style>`.

```css
/* 1. neumorphism — 轻拟态风 (Soft light gray with embossed highlights) */
[data-theme="neumorphism"] {
  --is-dark: 0; color-scheme: light;
  --bg: #F0F3F8; --bg-subtle: #E6EBF3; --surface: #F0F3F8; --surface-elevated: #F7F9FC;
  --border: #D9E1EC; --grid-line: rgba(30, 41, 59, 0.06);
  --text: #1E293B; --text-secondary: #334155; --text-muted: #52627A; --text-on-primary: #0B172A;
  --primary: #3B82F6; --primary-ink: #1D4ED8; --primary-soft: rgba(59, 130, 246, 0.12);
  --accent: #2563EB; --accent-soft: rgba(37, 99, 235, 0.10); --accent-2: #0EA5E9;
  --positive: #16A34A; --warning: #D97706; --danger: #DC2626;
  --code-bg: #1E293B; --code-border: #334155; --code-text: #F1F5F9;
  --code-kw: #60A5FA; --code-str: #4ADE80; --code-num: #FBBF24; --code-comment: #94A3B8;
  --diff-add-bg: rgba(34, 197, 94, 0.16); --diff-add-text: #86EFAC;
  --diff-del-bg: rgba(239, 68, 68, 0.18); --diff-del-text: #FCA5A5;
  --font-heading: "Inter", -apple-system, "PingFang SC", "Microsoft YaHei", SimHei, sans-serif;
  --font-body: "Inter", -apple-system, "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-mono: "JetBrains Mono", Consolas, monospace;
}

/* 2. neon_tech — 炫光紫绿暗黑科技发布 */
[data-theme="neon_tech"] {
  --is-dark: 1; color-scheme: dark;
  --bg: #0B0F19; --bg-subtle: #111726; --surface: #151C2C; --surface-elevated: #1D263B;
  --border: #2E3B52; --grid-line: rgba(147, 51, 234, 0.12);
  --text: #F8FAFC; --text-secondary: #E2E8F0; --text-muted: #94A3B8; --text-on-primary: #FFFFFF;
  --primary: #9333EA; --primary-ink: #C084FC; --primary-soft: rgba(147, 51, 234, 0.20);
  --accent: #10B981; --accent-soft: rgba(16, 185, 129, 0.18); --accent-2: #38BDF8;
  --positive: #10B981; --warning: #F59E0B; --danger: #F43F5E;
  --code-bg: #070A12; --code-border: #253047; --code-text: #F1F5F9;
  --code-kw: #C084FC; --code-str: #34D399; --code-num: #38BDF8; --code-comment: #8595B0;
  --diff-add-bg: rgba(16, 185, 129, 0.18); --diff-add-text: #6EE7B7;
  --diff-del-bg: rgba(244, 63, 94, 0.20); --diff-del-text: #FDA4AF;
  --font-heading: "Inter", Roboto, "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-body: "Inter", Roboto, "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-mono: "JetBrains Mono", Consolas, monospace;
}

/* 3. code_terminal — 深浅代码终端风 (DBA / SQL / 运维 / 架构深潜极佳) */
[data-theme="code_terminal"] {
  --is-dark: 1; color-scheme: dark;
  --bg: #0F172A; --bg-subtle: #152036; --surface: #1E293B; --surface-elevated: #27354C;
  --border: #334155; --grid-line: rgba(56, 189, 248, 0.09);
  --text: #E2E8F0; --text-secondary: #CBD5E1; --text-muted: #94A3B8; --text-on-primary: #06180E;
  --primary: #22C55E; --primary-soft: rgba(34, 197, 94, 0.16);
  --accent: #38BDF8; --accent-soft: rgba(56, 189, 248, 0.16); --accent-2: #F59E0B;
  --positive: #22C55E; --warning: #F59E0B; --danger: #F87171;
  --code-bg: #090E1A; --code-border: #2B3A52; --code-text: #E2E8F0;
  --code-kw: #38BDF8; --code-str: #4ADE80; --code-num: #FBBF24; --code-comment: #7E92AE;
  --diff-add-bg: rgba(34, 197, 94, 0.18); --diff-add-text: #86EFAC;
  --diff-del-bg: rgba(248, 113, 113, 0.20); --diff-del-text: #FCA5A5;
  --font-heading: "Fira Code", "JetBrains Mono", Consolas, "PingFang SC", "Microsoft YaHei", monospace;
  --font-body: "Inter", "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-mono: "Fira Code", "JetBrains Mono", Consolas, Monaco, monospace;
}

/* 4. glassmorphism — 玻璃糖果毛玻璃质感 */
[data-theme="glassmorphism"] {
  --is-dark: 0; color-scheme: light;
  --bg: #F1F5F9; --bg-subtle: #E8EEF7; --surface: rgba(255, 255, 255, 0.72); --surface-elevated: rgba(255, 255, 255, 0.88);
  --border: rgba(255, 255, 255, 0.85); --grid-line: rgba(99, 102, 241, 0.08);
  --text: #0F172A; --text-secondary: #334155; --text-muted: #475569; --text-on-primary: #000000;
  --primary: #6366F1; --primary-ink: #4338CA; --primary-soft: rgba(99, 102, 241, 0.12);
  --accent: #EC4899; --accent-soft: rgba(236, 72, 153, 0.12); --accent-2: #0EA5E9;
  --positive: #059669; --warning: #D97706; --danger: #E11D48;
  --code-bg: #0F172A; --code-border: #334155; --code-text: #F1F5F9;
  --code-kw: #A5B4FC; --code-str: #6EE7B7; --code-num: #F9A8D4; --code-comment: #94A3B8;
  --diff-add-bg: rgba(16, 185, 129, 0.16); --diff-add-text: #6EE7B7;
  --diff-del-bg: rgba(236, 72, 153, 0.20); --diff-del-text: #F9A8D4;
  --font-heading: "Inter", -apple-system, "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-body: "Inter", -apple-system, "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-mono: "JetBrains Mono", Consolas, monospace;
}

/* 5. spectrum_chart — 色谱图表高对比咨询分析 */
[data-theme="spectrum_chart"] {
  --is-dark: 0; color-scheme: light;
  --bg: #FFFFFF; --bg-subtle: #F8FAFC; --surface: #F8FAFC; --surface-elevated: #FFFFFF;
  --border: #E2E8F0; --grid-line: rgba(15, 23, 42, 0.07);
  --text: #0F172A; --text-secondary: #334155; --text-muted: #475569; --text-on-primary: #FFFFFF;
  --primary: #1E3A8A; --primary-soft: rgba(30, 58, 138, 0.10);
  --accent: #0D9488; --accent-soft: rgba(13, 148, 136, 0.12); --accent-2: #D97706;
  --positive: #0D9488; --warning: #D97706; --danger: #DC2626;
  --code-bg: #0F172A; --code-border: #1E293B; --code-text: #F1F5F9;
  --code-kw: #60A5FA; --code-str: #2DD4BF; --code-num: #FBBF24; --code-comment: #94A3B8;
  --diff-add-bg: rgba(13, 148, 136, 0.18); --diff-add-text: #5EEAD4;
  --diff-del-bg: rgba(239, 68, 68, 0.18); --diff-del-text: #FCA5A5;
  --font-heading: Arial, "Helvetica Neue", "PingFang SC", "Microsoft YaHei", SimHei, sans-serif;
  --font-body: Arial, "Helvetica Neue", "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-mono: "IBM Plex Mono", Consolas, monospace;
}

/* 6. dark_graph — 深色图谱网络节点架构风 */
[data-theme="dark_graph"] {
  --is-dark: 1; color-scheme: dark;
  --bg: #111827; --bg-subtle: #161F31; --surface: #1F2937; --surface-elevated: #283548;
  --border: #374151; --grid-line: rgba(6, 182, 212, 0.10);
  --text: #F8FAFC; --text-secondary: #E2E8F0; --text-muted: #94A3B8; --text-on-primary: #062027;
  --primary: #06B6D4; --primary-soft: rgba(6, 182, 212, 0.18);
  --accent: #38BDF8; --accent-soft: rgba(56, 189, 248, 0.16); --accent-2: #A78BFA;
  --positive: #10B981; --warning: #F59E0B; --danger: #F87171;
  --code-bg: #0A0F1A; --code-border: #2B3648; --code-text: #F1F5F9;
  --code-kw: #22D3EE; --code-str: #4ADE80; --code-num: #C084FC; --code-comment: #8B9BB2;
  --diff-add-bg: rgba(16, 185, 129, 0.18); --diff-add-text: #6EE7B7;
  --diff-del-bg: rgba(248, 113, 113, 0.20); --diff-del-text: #FCA5A5;
  --font-heading: "Inter", -apple-system, "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-body: "Inter", -apple-system, "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-mono: "JetBrains Mono", Consolas, monospace;
}

/* 7. cool_white — 冷白调研白皮书印品风 */
[data-theme="cool_white"] {
  --is-dark: 0; color-scheme: light;
  --bg: #F8FAFC; --bg-subtle: #F1F5F9; --surface: #FFFFFF; --surface-elevated: #FFFFFF;
  --border: #CBD5E1; --grid-line: rgba(30, 41, 59, 0.06);
  --text: #1E293B; --text-secondary: #334155; --text-muted: #52627A; --text-on-primary: #FFFFFF;
  --primary: #1E40AF; --primary-soft: rgba(30, 64, 175, 0.09);
  --accent: #0F766E; --accent-soft: rgba(15, 118, 110, 0.10); --accent-2: #475569;
  --positive: #15803D; --warning: #B45309; --danger: #B91C1C;
  --code-bg: #1E293B; --code-border: #334155; --code-text: #F8FAFC;
  --code-kw: #93C5FD; --code-str: #6EE7B7; --code-num: #FCD34D; --code-comment: #94A3B8;
  --diff-add-bg: rgba(34, 197, 94, 0.16); --diff-add-text: #86EFAC;
  --diff-del-bg: rgba(239, 68, 68, 0.18); --diff-del-text: #FCA5A5;
  --font-heading: Georgia, "Times New Roman", "Songti SC", "Noto Serif SC", serif;
  --font-body: "PingFang SC", "Microsoft YaHei", "Helvetica Neue", sans-serif;
  --font-mono: "IBM Plex Mono", Consolas, monospace;
}

/* 8. black_gold — 黑金实验高端提案 */
[data-theme="black_gold"] {
  --is-dark: 1; color-scheme: dark;
  --bg: #050505; --bg-subtle: #0C0C0E; --surface: #121212; --surface-elevated: #1C1C1F;
  --border: #27272A; --grid-line: rgba(212, 175, 55, 0.10);
  --text: #F8FAFC; --text-secondary: #E4E4E7; --text-muted: #A1A1AA; --text-on-primary: #09090B;
  --primary: #D4AF37; --primary-soft: rgba(212, 175, 55, 0.16);
  --accent: #E8C967; --accent-soft: rgba(232, 201, 103, 0.14); --accent-2: #A1A1AA;
  --positive: #34D399; --warning: #D4AF37; --danger: #F87171;
  --code-bg: #0D0D0F; --code-border: #27272A; --code-text: #F4F4F5;
  --code-kw: #E8C967; --code-str: #86EFAC; --code-num: #FDE68A; --code-comment: #8E8E98;
  --diff-add-bg: rgba(52, 211, 153, 0.16); --diff-add-text: #6EE7B7;
  --diff-del-bg: rgba(248, 113, 113, 0.18); --diff-del-text: #FCA5A5;
  --font-heading: Cinzel, "Cormorant Garamond", Georgia, "Songti SC", serif;
  --font-body: "PingFang SC", "Microsoft YaHei", "Helvetica Neue", sans-serif;
  --font-mono: "JetBrains Mono", Consolas, monospace;
}

/* 9. dark_blue_mag — 深蓝杂志琥珀金叙事风 */
[data-theme="dark_blue_mag"] {
  --is-dark: 1; color-scheme: dark;
  --bg: #0A192F; --bg-subtle: #0E213D; --surface: #112240; --surface-elevated: #1A3158;
  --border: #233554; --grid-line: rgba(245, 158, 11, 0.09);
  --text: #F1F5F9; --text-secondary: #CBD5E1; --text-muted: #94A3B8; --text-on-primary: #0A192F;
  --primary: #F59E0B; --primary-soft: rgba(245, 158, 11, 0.16);
  --accent: #64FFDA; --accent-soft: rgba(100, 255, 218, 0.14); --accent-2: #60A5FA;
  --positive: #34D399; --warning: #F59E0B; --danger: #F87171;
  --code-bg: #061020; --code-border: #1D3354; --code-text: #E2E8F0;
  --code-kw: #FBBF24; --code-str: #64FFDA; --code-num: #93C5FD; --code-comment: #8899B4;
  --diff-add-bg: rgba(52, 211, 153, 0.16); --diff-add-text: #6EE7B7;
  --diff-del-bg: rgba(248, 113, 113, 0.18); --diff-del-text: #FCA5A5;
  --font-heading: "Playfair Display", Georgia, "Songti SC", "Noto Serif SC", serif;
  --font-body: "PingFang SC", "Microsoft YaHei", "Helvetica Neue", sans-serif;
  --font-mono: "JetBrains Mono", Consolas, monospace;
}

/* 10. gold_index — 金色指数金融复盘风 */
[data-theme="gold_index"] {
  --is-dark: 1; color-scheme: dark;
  --bg: #0F172A; --bg-subtle: #151F36; --surface: #1E293B; --surface-elevated: #29364C;
  --border: #334155; --grid-line: rgba(234, 179, 8, 0.10);
  --text: #F8FAFC; --text-secondary: #E2E8F0; --text-muted: #94A3B8; --text-on-primary: #0F172A;
  --primary: #EAB308; --primary-soft: rgba(234, 179, 8, 0.16);
  --accent: #38BDF8; --accent-soft: rgba(56, 189, 248, 0.15); --accent-2: #FDE047;
  --positive: #22C55E; --warning: #EAB308; --danger: #EF4444;
  --code-bg: #090F1E; --code-border: #2A374E; --code-text: #F1F5F9;
  --code-kw: #FACC15; --code-str: #4ADE80; --code-num: #38BDF8; --code-comment: #8B9BB2;
  --diff-add-bg: rgba(34, 197, 94, 0.16); --diff-add-text: #86EFAC;
  --diff-del-bg: rgba(239, 68, 68, 0.18); --diff-del-text: #FCA5A5;
  --font-heading: "Trebuchet MS", Arial, "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-body: "PingFang SC", "Microsoft YaHei", Arial, sans-serif;
  --font-mono: "JetBrains Mono", Consolas, monospace;
}

/* 11. energy_growth — 高能增长橙青强对比 BP 风 */
[data-theme="energy_growth"] {
  --is-dark: 1; color-scheme: dark;
  --bg: #0D1117; --bg-subtle: #121720; --surface: #161B22; --surface-elevated: #212832;
  --border: #30363D; --grid-line: rgba(249, 115, 22, 0.10);
  --text: #F8FAFC; --text-secondary: #E2E8F0; --text-muted: #94A3B8; --text-on-primary: #0D1117;
  --primary: #F97316; --primary-soft: rgba(249, 115, 22, 0.18);
  --accent: #06B6D4; --accent-soft: rgba(6, 182, 212, 0.16); --accent-2: #FACC15;
  --positive: #22C55E; --warning: #F97316; --danger: #F87171;
  --code-bg: #080B10; --code-border: #262C36; --code-text: #F1F5F9;
  --code-kw: #FB923C; --code-str: #22D3EE; --code-num: #FDE047; --code-comment: #8B949E;
  --diff-add-bg: rgba(34, 197, 94, 0.16); --diff-add-text: #86EFAC;
  --diff-del-bg: rgba(248, 113, 113, 0.18); --diff-del-text: #FCA5A5;
  --font-heading: "Inter", "PingFang SC", "Microsoft YaHei", SimHei, sans-serif;
  --font-body: "Inter", "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-mono: "JetBrains Mono", Consolas, monospace;
}

/* 12. sonic_neon — 声波霓虹赛博紫粉风 */
[data-theme="sonic_neon"] {
  --is-dark: 1; color-scheme: dark;
  --bg: #09090B; --bg-subtle: #111114; --surface: #18181B; --surface-elevated: #242429;
  --border: #27272A; --grid-line: rgba(124, 58, 237, 0.12);
  --text: #FAFAFA; --text-secondary: #E4E4E7; --text-muted: #A1A1AA; --text-on-primary: #FFFFFF;
  --primary: #7C3AED; --primary-ink: #A78BFA; --primary-soft: rgba(124, 58, 237, 0.22);
  --accent: #EC4899; --accent-soft: rgba(236, 72, 153, 0.20); --accent-2: #22D3EE;
  --positive: #34D399; --warning: #FBBF24; --danger: #FB7185;
  --code-bg: #050507; --code-border: #27272A; --code-text: #F4F4F5;
  --code-kw: #C4B5FD; --code-str: #F472B6; --code-num: #22D3EE; --code-comment: #8E8E98;
  --diff-add-bg: rgba(52, 211, 153, 0.18); --diff-add-text: #6EE7B7;
  --diff-del-bg: rgba(251, 113, 133, 0.20); --diff-del-text: #FDA4AF;
  --font-heading: "Inter", Roboto, "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-body: "Inter", Roboto, "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-mono: "JetBrains Mono", Consolas, monospace;
}
```
