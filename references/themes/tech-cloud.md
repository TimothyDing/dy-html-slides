# Tech, Cloud & AI Themes (18)

Copy only the `[data-theme="..."]` blocks needed into the deck's `<style>`. Brand media tokens (`--brand-bg-*`, `--brand-logo-*`) use relative `assets/brands/...` paths that `scripts/inline_assets.py` packs into deduplicated base64 data URIs.

```css
/* 1. apsara_yunqi_26_light — 2026 云栖大会浅色展台主题 (KV + Logos) */
[data-theme="apsara_yunqi_26_light"] {
  --is-dark: 0; color-scheme: light;
  --bg: #FFFFFF; --bg-subtle: #F4F8FF; --surface: #F7F9FC; --surface-elevated: #FFFFFF;
  --border: #DCE5F2; --grid-line: rgba(0, 85, 255, 0.08);
  --text: #101010; --text-secondary: #404040; --text-muted: #5C6675; --text-on-primary: #FFFFFF;
  --primary: #0055FF; --primary-soft: rgba(0, 85, 255, 0.10);
  --accent: #49C57A; --accent-soft: rgba(73, 197, 122, 0.14); --accent-2: #FF6A00;
  --positive: #16A34A; --warning: #EA580C; --danger: #DC2626;
  --code-bg: #0F172A; --code-border: #1E293B; --code-text: #E2E8F0;
  --code-kw: #60A5FA; --code-str: #49C57A; --code-num: #FBBF24; --code-comment: #94A3B8;
  --diff-add-bg: rgba(73, 197, 122, 0.16); --diff-add-text: #86EFAC;
  --diff-del-bg: rgba(239, 68, 68, 0.18); --diff-del-text: #FCA5A5;
  --font-heading: "Alibaba PuHuiTi 2.0", "PingFang SC", "Microsoft YaHei", "Helvetica Neue", sans-serif;
  --font-body: "PingFang SC", "Microsoft YaHei", "Helvetica Neue", Arial, sans-serif;
  --font-mono: "JetBrains Mono", "SF Mono", Consolas, monospace;
  --brand-bg-cover: url("assets/brands/apsara_yunqi_26_light/bg_cover.jpg");
  --brand-bg-toc: url("assets/brands/apsara_yunqi_26_light/bg_toc.jpg");
  --brand-bg-content: url("assets/brands/apsara_yunqi_26_light/bg_content_2.jpg");
  --brand-logo-light: url("assets/brands/apsara_yunqi_26_light/logo_blue.png");
  --brand-logo-dark: url("assets/brands/apsara_yunqi_26_light/logo_white.png");
  --cover-text: #FFFFFF; --cover-subtext: rgba(255, 255, 255, 0.90);
  --cover-scrim: linear-gradient(120deg, rgba(0, 42, 140, 0.42), rgba(0, 85, 255, 0.14));
}

/* 2. alibaba — 阿里橙/黑商业与云解决方案 (Optional Aliyun SVGs in assets/brands/aliyun/) */
[data-theme="alibaba"] {
  --is-dark: 0; color-scheme: light;
  --bg: #FFFFFF; --bg-subtle: #FAF7F5; --surface: #F7F5F3; --surface-elevated: #FFFFFF;
  --border: #E3DEDA; --grid-line: rgba(0, 0, 0, 0.06);
  --text: #141414; --text-secondary: #3B3835; --text-muted: #5F5A55; --text-on-primary: #141414;
  --primary: #FF6A00; --primary-ink: #B84B00; --primary-soft: rgba(255, 106, 0, 0.10);
  --accent: #000000; --accent-soft: rgba(0, 0, 0, 0.07); --accent-2: #0055FF;
  --positive: #16A34A; --warning: #D97706; --danger: #DC2626;
  --code-bg: #18181B; --code-border: #27272A; --code-text: #F4F4F5;
  --code-kw: #FB923C; --code-str: #4ADE80; --code-num: #38BDF8; --code-comment: #A1A1AA;
  --diff-add-bg: rgba(34, 197, 94, 0.16); --diff-add-text: #86EFAC;
  --diff-del-bg: rgba(239, 68, 68, 0.18); --diff-del-text: #FCA5A5;
  --font-heading: "Alibaba PuHuiTi 2.0", "PingFang SC", Arial, "Microsoft YaHei", sans-serif;
  --font-body: "PingFang SC", Arial, "Microsoft YaHei", sans-serif;
  --font-mono: "JetBrains Mono", Consolas, monospace;
  --brand-logo-light: url("assets/brands/aliyun/aliyun-logo-zh.svg");
  --brand-logo-dark: url("assets/brands/aliyun/aliyun-logo-zh.svg");
}

/* 3. 飞天发布 — 飞天发布时刻官方蓝/橙主题 (KV + Logo) */
[data-theme="飞天发布"] {
  --is-dark: 0; color-scheme: light;
  --bg: #FFFFFF; --bg-subtle: #F4F3FF; --surface: #F6F7FB; --surface-elevated: #FFFFFF;
  --border: #E2E5F1; --grid-line: rgba(38, 9, 245, 0.08);
  --text: #000000; --text-secondary: #2E3240; --text-muted: #5E6270; --text-on-primary: #FFFFFF;
  --primary: #2609F5; --primary-soft: rgba(38, 9, 245, 0.10);
  --accent: #FF6A00; --accent-soft: rgba(255, 106, 0, 0.12); --accent-2: #00C5FF;
  --positive: #16A34A; --warning: #EA580C; --danger: #DC2626;
  --code-bg: #0D1025; --code-border: #22274A; --code-text: #EEF0FF;
  --code-kw: #818CF8; --code-str: #34D399; --code-num: #FB923C; --code-comment: #94A3B8;
  --diff-add-bg: rgba(52, 211, 153, 0.16); --diff-add-text: #6EE7B7;
  --diff-del-bg: rgba(248, 113, 113, 0.18); --diff-del-text: #FCA5A5;
  --font-heading: "Alibaba PuHuiTi 2.0", "PingFang SC", Arial, "Microsoft YaHei", sans-serif;
  --font-body: "Alibaba PuHuiTi 2.0", "PingFang SC", Arial, "Microsoft YaHei", sans-serif;
  --font-mono: "JetBrains Mono", Consolas, monospace;
  --brand-bg-cover: url("assets/brands/飞天发布/brand_asset_2.png");
  --brand-bg-content: url("assets/brands/飞天发布/brand_asset_2.png");
  --brand-logo-light: url("assets/brands/飞天发布/logo.png");
  --brand-logo-dark: url("assets/brands/飞天发布/logo.png");
}

/* 4. flink_ai_style — 深海蓝 + Flink 翠绿/紫/青流计算与 AI 暗色主题 */
[data-theme="flink_ai_style"] {
  --is-dark: 1; color-scheme: dark;
  --bg: #0C1838; --bg-subtle: #11214A; --surface: #142654; --surface-elevated: #1B316B;
  --border: rgba(78, 181, 255, 0.24); --grid-line: rgba(78, 181, 255, 0.09);
  --text: #FFFFFF; --text-secondary: #D4E2F8; --text-muted: #93AED8; --text-on-primary: #061224;
  --primary: #04CF82; --primary-soft: rgba(4, 207, 130, 0.16);
  --accent: #9967F7; --accent-soft: rgba(153, 103, 247, 0.18); --accent-2: #4EB5FF;
  --positive: #04CF82; --warning: #F8DE4B; --danger: #FF5350;
  --code-bg: #071026; --code-border: #1E356B; --code-text: #E6F0FF;
  --code-kw: #9967F7; --code-str: #04CF82; --code-num: #4EB5FF; --code-comment: #7B96C4;
  --diff-add-bg: rgba(4, 207, 130, 0.16); --diff-add-text: #5EEAD4;
  --diff-del-bg: rgba(255, 83, 80, 0.18); --diff-del-text: #FCA5A5;
  --font-heading: "Space Grotesk", "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-body: "Space Grotesk", "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-mono: "JetBrains Mono", Consolas, monospace;
  --brand-logo-light: url("assets/brands/aliyun/aliyun-flink-logo-zh.svg");
  --brand-logo-dark: url("assets/brands/aliyun/aliyun-flink-logo-zh.svg");
}

/* 5. ffa_shenzhen — Flink Forward Asia 暗黑霓虹峰会主题 (KV + Logos) */
[data-theme="ffa_shenzhen"] {
  --is-dark: 1; color-scheme: dark;
  --bg: #000000; --bg-subtle: #0B0D14; --surface: #121520; --surface-elevated: #1A1F30;
  --border: rgba(153, 102, 247, 0.30); --grid-line: rgba(77, 181, 255, 0.10);
  --text: #FFFFFF; --text-secondary: #D9D9D9; --text-muted: #A0A0A0; --text-on-primary: #0B0D14;
  --primary: #9966F7; --primary-soft: rgba(153, 102, 247, 0.18);
  --accent: #4DB5FF; --accent-soft: rgba(77, 181, 255, 0.16); --accent-2: #04CF82;
  --positive: #04CF82; --warning: #F8DE4B; --danger: #FF5350;
  --code-bg: #0A0C12; --code-border: #252B3F; --code-text: #F1F5F9;
  --code-kw: #C084FC; --code-str: #04CF82; --code-num: #F8DE4B; --code-comment: #8B95A8;
  --diff-add-bg: rgba(4, 207, 130, 0.16); --diff-add-text: #6EE7B7;
  --diff-del-bg: rgba(255, 83, 80, 0.18); --diff-del-text: #FCA5A5;
  --font-heading: "Inter", "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-body: "Inter", "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-mono: "JetBrains Mono", Consolas, monospace;
  --brand-bg-cover: url("assets/brands/ffa_shenzhen/cover_bg.jpg");
  --brand-bg-toc: url("assets/brands/ffa_shenzhen/chapter_bg.jpeg");
  --brand-bg-content: url("assets/brands/ffa_shenzhen/content_bg.jpeg");
  --brand-logo-light: url("assets/brands/ffa_shenzhen/logo.png");
  --brand-logo-dark: url("assets/brands/ffa_shenzhen/logo.png");
}

/* 6. anthropic — 克制温暖的 AI 研究与开发者风格 (SVG Marks) */
[data-theme="anthropic"] {
  --is-dark: 0; color-scheme: light;
  --bg: #FFFFFF; --bg-subtle: #FBF9F6; --surface: #F8FAFC; --surface-elevated: #FFFFFF;
  --border: #E2E8F0; --grid-line: rgba(25, 25, 25, 0.06);
  --text: #191919; --text-secondary: #374151; --text-muted: #5B6472; --text-on-primary: #191919;
  --primary: #D97757; --primary-ink: #A84A2C; --primary-soft: rgba(217, 119, 87, 0.12);
  --accent: #4A90D9; --accent-soft: rgba(74, 144, 217, 0.12); --accent-2: #10B981;
  --positive: #10B981; --warning: #D97706; --danger: #EF4444;
  --code-bg: #191919; --code-border: #2E2E2E; --code-text: #F3F4F6;
  --code-kw: #E89A7E; --code-str: #6EE7B7; --code-num: #93C5FD; --code-comment: #9CA3AF;
  --diff-add-bg: rgba(16, 185, 129, 0.16); --diff-add-text: #6EE7B7;
  --diff-del-bg: rgba(239, 68, 68, 0.18); --diff-del-text: #FCA5A5;
  --font-heading: "Styrene A", "Helvetica Neue", "PingFang SC", Arial, "Microsoft YaHei", sans-serif;
  --font-body: "Anthropic Sans", "Helvetica Neue", "PingFang SC", Arial, "Microsoft YaHei", sans-serif;
  --font-mono: "JetBrains Mono", "SF Mono", Consolas, monospace;
  --brand-logo-light: url("assets/brands/anthropic/anthropic_mark.svg");
  --brand-logo-dark: url("assets/brands/anthropic/anthropic_mark.svg");
}

/* 7. apple — 极简高留白 Keynote 风格 (WWDC Dark variant: bg #000000, text #F5F5F7, surface #1D1D1F) */
[data-theme="apple"] {
  --is-dark: 0; color-scheme: light;
  --bg: #FFFFFF; --bg-subtle: #F5F5F7; --surface: #F5F5F7; --surface-elevated: #FFFFFF;
  --border: #D2D2D7; --grid-line: rgba(0, 0, 0, 0.05);
  --text: #1D1D1F; --text-secondary: #515154; --text-muted: #6E6E73; --text-on-primary: #FFFFFF;
  --primary: #000000; --primary-soft: rgba(0, 0, 0, 0.06);
  --accent: #0071E3; --accent-soft: rgba(0, 113, 227, 0.10); --accent-2: #FF453A;
  --positive: #1D8F4E; --warning: #C97A00; --danger: #D70015;
  --code-bg: #1D1D1F; --code-border: #323236; --code-text: #F5F5F7;
  --code-kw: #64D2FF; --code-str: #30D158; --code-num: #FFD60A; --code-comment: #98989D;
  --diff-add-bg: rgba(48, 209, 88, 0.16); --diff-add-text: #86EFAC;
  --diff-del-bg: rgba(255, 69, 58, 0.18); --diff-del-text: #FCA5A5;
  --font-heading: "SF Pro Display", -apple-system, "Helvetica Neue", "PingFang SC", "Noto Sans SC", sans-serif;
  --font-body: "SF Pro Text", -apple-system, "Helvetica Neue", "PingFang SC", "Noto Sans SC", sans-serif;
  --font-mono: "SF Mono", "JetBrains Mono", Consolas, monospace;
}

/* 8. linear — 超极简暗色工程美学 (Obsidian default; Pitch #000000 / Gray #18181B) */
[data-theme="linear"] {
  --is-dark: 1; color-scheme: dark;
  --bg: #121214; --bg-subtle: #18181B; --surface: #1A1A1F; --surface-elevated: #222229;
  --border: #2A2A32; --grid-line: rgba(255, 255, 255, 0.06);
  --text: #F1F1F3; --text-secondary: #DFE1E5; --text-muted: #8A8F98; --text-on-primary: #FFFFFF;
  --primary: #5E6AD2; --primary-ink: #8C96F5; --primary-soft: rgba(94, 106, 210, 0.18);
  --accent: #B48AD2; --accent-soft: rgba(180, 138, 210, 0.16); --accent-2: #4DAB9A;
  --positive: #4DAB9A; --warning: #F59E0B; --danger: #EF4444;
  --code-bg: #0B0B0D; --code-border: #26262C; --code-text: #E4E4E7;
  --code-kw: #8B95F2; --code-str: #6EE7B7; --code-num: #C4B5FD; --code-comment: #8E8E99;
  --diff-add-bg: rgba(77, 171, 154, 0.18); --diff-add-text: #6EE7B7;
  --diff-del-bg: rgba(239, 68, 68, 0.18); --diff-del-text: #FCA5A5;
  --font-heading: "Inter", "Helvetica Neue", "PingFang SC", "Noto Sans SC", sans-serif;
  --font-body: "Inter", "PingFang SC", "Noto Sans SC", sans-serif;
  --font-mono: "JetBrains Mono", "SF Mono", Consolas, monospace;
}

/* 9. stripe — 精致靛蓝商业/API 平台美学 (Indigo dark alt: bg #0A2540, text #FFFFFF) */
[data-theme="stripe"] {
  --is-dark: 0; color-scheme: light;
  --bg: #F8F9FC; --bg-subtle: #EFF2F9; --surface: #FFFFFF; --surface-elevated: #FFFFFF;
  --border: #E2E8F0; --grid-line: rgba(10, 37, 64, 0.06);
  --text: #0A2540; --text-secondary: #3C4257; --text-muted: #4F5B66; --text-on-primary: #FFFFFF;
  --primary: #635BFF; --primary-ink: #4B43E6; --primary-soft: rgba(99, 91, 255, 0.10);
  --accent: #00B89C; --accent-soft: rgba(0, 212, 178, 0.14); --accent-2: #0A2540;
  --positive: #059669; --warning: #D97706; --danger: #E11D48;
  --code-bg: #0A2540; --code-border: #1B3B5C; --code-text: #E3E8EE;
  --code-kw: #80E9FF; --code-str: #00D4B2; --code-num: #A5B4FC; --code-comment: #8898AA;
  --diff-add-bg: rgba(0, 212, 178, 0.16); --diff-add-text: #5EEAD4;
  --diff-del-bg: rgba(255, 92, 147, 0.18); --diff-del-text: #FDA4AF;
  --font-heading: "Inter", "Segoe UI", "PingFang SC", "Noto Sans SC", sans-serif;
  --font-body: "Inter", "Segoe UI", "PingFang SC", "Noto Sans SC", sans-serif;
  --font-mono: "JetBrains Mono", Consolas, monospace;
}

/* 10. notion — 温润纸感知识库与最佳实践风格 (Dark alt: bg #191919, text #E3E3E2) */
[data-theme="notion"] {
  --is-dark: 0; color-scheme: light;
  --bg: #F7F6F3; --bg-subtle: #EFECE6; --surface: #FFFFFF; --surface-elevated: #FFFFFF;
  --border: #E3E1DB; --grid-line: rgba(55, 53, 47, 0.07);
  --text: #37352F; --text-secondary: #52504A; --text-muted: #6B6A66; --text-on-primary: #FFFFFF;
  --primary: #37352F; --primary-soft: rgba(55, 53, 47, 0.08);
  --accent: #0F7BC4; --accent-soft: rgba(15, 123, 196, 0.10); --accent-2: #DF5B5B;
  --positive: #2E7D32; --warning: #C88A12; --danger: #DF5B5B;
  --code-bg: #23221F; --code-border: #383631; --code-text: #F1F0EC;
  --code-kw: #7CC4FA; --code-str: #86EFAC; --code-num: #FCD34D; --code-comment: #9B9A97;
  --diff-add-bg: rgba(77, 171, 154, 0.16); --diff-add-text: #6EE7B7;
  --diff-del-bg: rgba(223, 91, 91, 0.18); --diff-del-text: #FCA5A5;
  --font-heading: Georgia, "Noto Serif SC", "Songti SC", Cambria, serif;
  --font-body: "Inter", "Segoe UI", "PingFang SC", "Noto Sans SC", sans-serif;
  --font-mono: "JetBrains Mono", Consolas, monospace;
}

/* 11. google — 明亮现代多色生态与开发者大会风格 (SVG Marks) */
[data-theme="google"] {
  --is-dark: 0; color-scheme: light;
  --bg: #FFFFFF; --bg-subtle: #F8F9FA; --surface: #F8F9FA; --surface-elevated: #FFFFFF;
  --border: #DADCE0; --grid-line: rgba(60, 64, 67, 0.07);
  --text: #202124; --text-secondary: #3C4043; --text-muted: #5F6368; --text-on-primary: #0B172A;
  --primary: #4285F4; --primary-ink: #1A64D1; --primary-soft: rgba(66, 133, 244, 0.10);
  --accent: #34A853; --accent-soft: rgba(52, 168, 83, 0.12); --accent-2: #FBBC05;
  --positive: #1E8E3E; --warning: #F29900; --danger: #EA4335;
  --code-bg: #202124; --code-border: #3C4043; --code-text: #F1F3F4;
  --code-kw: #8AB4F8; --code-str: #81C995; --code-num: #FDD663; --code-comment: #9AA0A6;
  --diff-add-bg: rgba(52, 168, 83, 0.16); --diff-add-text: #81C995;
  --diff-del-bg: rgba(234, 67, 53, 0.18); --diff-del-text: #F28B82;
  --font-heading: "Google Sans", Roboto, "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-body: Roboto, "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-mono: "Roboto Mono", "JetBrains Mono", Consolas, monospace;
  --brand-logo-light: url("assets/brands/google/google_g_logo.svg");
  --brand-logo-dark: url("assets/brands/google/google_g_logo.svg");
}

/* 12. microsoft — 企业 IT / Azure 四象限蓝系 */
[data-theme="microsoft"] {
  --is-dark: 0; color-scheme: light;
  --bg: #FFFFFF; --bg-subtle: #FAF9F8; --surface: #F3F2F1; --surface-elevated: #FFFFFF;
  --border: #E1DFDD; --grid-line: rgba(0, 0, 0, 0.06);
  --text: #1B1A19; --text-secondary: #323130; --text-muted: #605E5C; --text-on-primary: #FFFFFF;
  --primary: #0078D4; --primary-soft: rgba(0, 164, 239, 0.12);
  --accent: #F25022; --accent-soft: rgba(242, 80, 34, 0.10); --accent-2: #7FBA00;
  --positive: #107C10; --warning: #D83B01; --danger: #A4262C;
  --code-bg: #1E1E1E; --code-border: #333333; --code-text: #D4D4D4;
  --code-kw: #569CD6; --code-str: #CE9178; --code-num: #B5CEA8; --code-comment: #6A9955;
  --diff-add-bg: rgba(127, 186, 0, 0.16); --diff-add-text: #A3E635;
  --diff-del-bg: rgba(242, 80, 34, 0.18); --diff-del-text: #FCA5A5;
  --font-heading: "Segoe UI", Arial, "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-body: "Segoe UI", Arial, "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-mono: Consolas, "JetBrains Mono", monospace;
}

/* 13. aws — 云架构评审深海军蓝 + 活力橙 */
[data-theme="aws"] {
  --is-dark: 0; color-scheme: light;
  --bg: #FFFFFF; --bg-subtle: #F7F8F8; --surface: #F2F3F3; --surface-elevated: #FFFFFF;
  --border: #D5DBDB; --grid-line: rgba(37, 47, 62, 0.07);
  --text: #16191F; --text-secondary: #252F3E; --text-muted: #545B64; --text-on-primary: #16191F;
  --primary: #FF9900; --primary-ink: #A65A00; --primary-soft: rgba(255, 153, 0, 0.14);
  --accent: #252F3E; --accent-soft: rgba(37, 47, 62, 0.08); --accent-2: #0073BB;
  --positive: #1D8102; --warning: #D97706; --danger: #D13212;
  --code-bg: #232F3E; --code-border: #37475A; --code-text: #F2F3F3;
  --code-kw: #FF9900; --code-str: #7AA116; --code-num: #5294CF; --code-comment: #9BA7B6;
  --diff-add-bg: rgba(29, 129, 2, 0.22); --diff-add-text: #86EFAC;
  --diff-del-bg: rgba(209, 50, 18, 0.22); --diff-del-text: #FCA5A5;
  --font-heading: Arial, "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-body: Arial, "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-mono: "JetBrains Mono", Consolas, monospace;
}

/* 14. nvidia — 算力/GPU/性能基准绿黑系 */
[data-theme="nvidia"] {
  --is-dark: 0; color-scheme: light;
  --bg: #FFFFFF; --bg-subtle: #F7F9F4; --surface: #F4F6F1; --surface-elevated: #FFFFFF;
  --border: #DCE0D6; --grid-line: rgba(26, 26, 26, 0.06);
  --text: #1A1A1A; --text-secondary: #333830; --text-muted: #5A5F55; --text-on-primary: #111111;
  --primary: #76B900; --primary-ink: #477300; --primary-soft: rgba(118, 185, 0, 0.14);
  --accent: #1A1A1A; --accent-soft: rgba(26, 26, 26, 0.07); --accent-2: #4A7A00;
  --positive: #5A8F00; --warning: #D97706; --danger: #DC2626;
  --code-bg: #111310; --code-border: #2B3026; --code-text: #EEF2EA;
  --code-kw: #9AE61A; --code-str: #76B900; --code-num: #60A5FA; --code-comment: #8D9685;
  --diff-add-bg: rgba(118, 185, 0, 0.20); --diff-add-text: #BEF264;
  --diff-del-bg: rgba(239, 68, 68, 0.18); --diff-del-text: #FCA5A5;
  --font-heading: Arial, "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-body: Arial, "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-mono: "JetBrains Mono", Consolas, monospace;
}

/* 15. ibm — Carbon 工程蓝灰体系 */
[data-theme="ibm"] {
  --is-dark: 0; color-scheme: light;
  --bg: #FFFFFF; --bg-subtle: #F8F8F8; --surface: #F4F4F4; --surface-elevated: #FFFFFF;
  --border: #E0E0E0; --grid-line: rgba(22, 22, 22, 0.07);
  --text: #161616; --text-secondary: #393939; --text-muted: #525252; --text-on-primary: #FFFFFF;
  --primary: #0F62FE; --primary-soft: rgba(15, 98, 254, 0.10);
  --accent: #002D9C; --accent-soft: rgba(0, 45, 156, 0.10); --accent-2: #009D9A;
  --positive: #198038; --warning: #B28600; --danger: #DA1E28;
  --code-bg: #161616; --code-border: #393939; --code-text: #F4F4F4;
  --code-kw: #78A9FF; --code-str: #42BE65; --code-num: #BE95FF; --code-comment: #8D8D8D;
  --diff-add-bg: rgba(66, 190, 101, 0.16); --diff-add-text: #6FDC8C;
  --diff-del-bg: rgba(218, 30, 40, 0.20); --diff-del-text: #FF8389;
  --font-heading: "IBM Plex Sans", Arial, "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-body: "IBM Plex Sans", Arial, "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-mono: "IBM Plex Mono", "JetBrains Mono", Consolas, monospace;
}

/* 16. tencent — 克制沉稳平台蓝 */
[data-theme="tencent"] {
  --is-dark: 0; color-scheme: light;
  --bg: #FFFFFF; --bg-subtle: #F8FAFD; --surface: #F4F6FA; --surface-elevated: #FFFFFF;
  --border: #DCE1EA; --grid-line: rgba(52, 88, 176, 0.07);
  --text: #182235; --text-secondary: #3B465B; --text-muted: #59606E; --text-on-primary: #FFFFFF;
  --primary: #3458B0; --primary-soft: rgba(52, 88, 176, 0.10);
  --accent: #1F3A78; --accent-soft: rgba(31, 58, 120, 0.10); --accent-2: #00A870;
  --positive: #008858; --warning: #D97706; --danger: #D54941;
  --code-bg: #141C2B; --code-border: #28354E; --code-text: #E6ECF5;
  --code-kw: #7AA2F7; --code-str: #4ADE80; --code-num: #FBBF24; --code-comment: #8B98B1;
  --diff-add-bg: rgba(0, 168, 112, 0.16); --diff-add-text: #6EE7B7;
  --diff-del-bg: rgba(213, 73, 65, 0.18); --diff-del-text: #FCA5A5;
  --font-heading: Arial, "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-body: Arial, "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-mono: "JetBrains Mono", Consolas, monospace;
}

/* 17. huawei — 政企/ICT 克制红黑灰 */
[data-theme="huawei"] {
  --is-dark: 0; color-scheme: light;
  --bg: #FFFFFF; --bg-subtle: #FAFAFB; --surface: #F5F5F6; --surface-elevated: #FFFFFF;
  --border: #DEDEE0; --grid-line: rgba(35, 37, 39, 0.06);
  --text: #1F2123; --text-secondary: #3C3E42; --text-muted: #5A5C5E; --text-on-primary: #FFFFFF;
  --primary: #CF0A2C; --primary-soft: rgba(207, 10, 44, 0.09);
  --accent: #232527; --accent-soft: rgba(35, 37, 39, 0.08); --accent-2: #0066CC;
  --positive: #15803D; --warning: #D97706; --danger: #CF0A2C;
  --code-bg: #1B1D1F; --code-border: #323539; --code-text: #F0F1F2;
  --code-kw: #F87171; --code-str: #4ADE80; --code-num: #60A5FA; --code-comment: #9CA3AF;
  --diff-add-bg: rgba(34, 197, 94, 0.16); --diff-add-text: #86EFAC;
  --diff-del-bg: rgba(207, 10, 44, 0.20); --diff-del-text: #FCA5A5;
  --font-heading: Arial, "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-body: Arial, "PingFang SC", "Microsoft YaHei", sans-serif;
  --font-mono: "JetBrains Mono", Consolas, monospace;
}

/* 18. xiaomi — 纯白活力橙参数直白风 */
[data-theme="xiaomi"] {
  --is-dark: 0; color-scheme: light;
  --bg: #FFFFFF; --bg-subtle: #FAFAFA; --surface: #F7F7F7; --surface-elevated: #FFFFFF;
  --border: #E5E5E5; --grid-line: rgba(31, 31, 31, 0.06);
  --text: #1F1F1F; --text-secondary: #444444; --text-muted: #666666; --text-on-primary: #1F1F1F;
  --primary: #FF6900; --primary-ink: #B84B00; --primary-soft: rgba(255, 105, 0, 0.10);
  --accent: #1F1F1F; --accent-soft: rgba(31, 31, 31, 0.07); --accent-2: #007AFF;
  --positive: #16A34A; --warning: #EA580C; --danger: #DC2626;
  --code-bg: #1F1F1F; --code-border: #333333; --code-text: #F5F5F5;
  --code-kw: #FB923C; --code-str: #4ADE80; --code-num: #60A5FA; --code-comment: #A3A3A3;
  --diff-add-bg: rgba(34, 197, 94, 0.16); --diff-add-text: #86EFAC;
  --diff-del-bg: rgba(239, 68, 68, 0.18); --diff-del-text: #FCA5A5;
  --font-heading: "MiSans", "PingFang SC", Arial, "Microsoft YaHei", sans-serif;
  --font-body: "MiSans", "PingFang SC", Arial, "Microsoft YaHei", sans-serif;
  --font-mono: "JetBrains Mono", Consolas, monospace;
}
```
