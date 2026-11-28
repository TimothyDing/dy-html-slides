# Visualization Selection Grammar & SVG Chart Craft (139 Archetypes)

Ported from `ppt-master-plus` (`templates/charts/charts_index.json`, `executor-base.md`, `design-engineering-craft.md`, `strategist.md`). All charts and diagrams in `dy-html-slides` are authored as **clean inline SVG + semantic HTML** so decks work 100% offline with zero JS chart CDN dependencies.

---

## 1. McKinsey Chart De-Noising & Elevation Craft

1. **Strip visual noise**: Never draw thick plot borders, opaque gray plot boxes, redundant legends, or harsh gridlines. If gridlines help reading, use hairline dashed strokes (`stroke="var(--grid-line)" stroke-dasharray="3 3"`).
2. **Direct data labeling**: Place exact values directly above bars, beside horizontal bar ends, or next to key line nodes (`font-family="var(--font-mono)" font-variant-numeric="tabular-nums"`). Never force viewers to bounce between a legend and bars.
3. **Color as insight**: Highlight **only** the focal series/product (e.g., Hologres) in `var(--primary)`; render baseline/competitor series in muted neutral (`var(--border)` or `color-mix(in srgb, var(--text-muted) 45%, transparent)`).
4. **Avoid flat AI-slop blocks** (unless `swiss-minimal` / `brutalist` explicitly calls for pure flat geometry):
   - **Bar / Column**: top hairline cap (`2px` in `var(--accent)`), subtle vertical gradient opacity (`1.0 → 0.72`), crisp floating value label.
   - **Line / Area**: `stroke-width="2.5"`, soft vertical gradient fill beneath focal curve (`0.22 → 0`), ringed node dots (`fill="var(--bg)" stroke="var(--primary)" stroke-width="2.5"`).
   - **Donut**: prefer donut over pie, place the dominant metric in the center hole, direct outer callout labels.
   - **Table / Matrix**: inverted `var(--primary)` header with `var(--text-on-primary)` ink, alternating `0.04` row tint, right-aligned tabular numbers.
   - *Decoration budget*: at most 1 structural embellishment + 1 typographic embellishment per chart.
5. **Mandatory footer source line**: Every chart or benchmark slide includes `.source-line` citing dataset, test cluster spec, and date.

---

## 2. Architecture Diagrams & 15+ Node Hybrid Layout Rule

- **Semantic role color consistency**: Assign one theme color per architectural role (e.g., Ingestion = `var(--accent-2)`, Compute = `var(--primary)`, Storage = `var(--accent)`, Monitoring/Alert = `var(--warning)`) and apply it consistently across lane border, lane heading, icons, and directional connector arrowheads.
- **Mandatory directional arrowheads**: Every flow connector in a pipeline or architecture diagram MUST define an SVG `<marker orient="auto">` arrowhead (`>= 8×8`) colored to match the source stroke — a flow without arrowheads reads as an ambiguous adjacency diagram.
- **Semi-transparent layered panels**: Architecture lanes use subtle surface fills (`fill="var(--surface)" fill-opacity="0.92"`) over the canvas rather than heavy opaque slabs.
- **15+ Node Hybrid Layout Rule**: Never cram 15+ nodes into one unreadable spider-web flowchart. Split the slide into a **Hybrid Layout**: compact high-level SVG topology inside `.diagram-shell` (zoom/pan/reset enabled automatically by `deck-shell.html`) on the left/top + structured HTML detail cards (`.tag-lead`) on the right/bottom.

---

## 3. Complete 139 Visualization Selection Catalog (`Pick for / Skip if`)

Match the slide's data shape against the selection rule below before choosing a visual form:

### Architecture, Code & Systems (10)

| Visualization Key | Selection Rule (`Pick for` / `Skip if`) |
|---|---|
| `client_server_flow` | Pick for left-side clients + right-side servers with labeled bidirectional arrows for key interactions (request/response/push). Each module = name + 1-line description; each arrow must have an action label. Skip for non-distributed flows (use process_flow). |
| `code_diff` | Pick for technical code reviews, API refactoring comparisons, and code change diffs showing added (+ green) and removed (- red) lines. Skip for generic architecture (use diagram_shell). |
| `diagram_shell` | Pick for 15+ node complex architectures, technical flowcharts, and system container diagrams requiring zoom/pan/reset interactive controls. Skip for simple 3-5 step linear flows (use process_flow). |
| `diamond_center_two_sides` | Pick for a dark layout with a central diamond image shape and two side text panels. High visual impact. |
| `four_corner_radial_nodes` | Pick for 4 nodes placed in four corners, all connected to a central circle with concept or icon. Good for showing 4-attribute frameworks. |
| `layered_architecture` | Pick for 3-4 horizontal architecture layers (presentation/service/data), 2-4 module cards per layer, each card = title + 1-line description (description required, even if source brief). Skip if no per-module descriptions (use icon_grid) or no horizontal layering (use module_composition). |
| `module_composition` | Pick for one parent container wrapping 3-N child module cards, each = title + 2-3 bullets — fits 'Feature X contains 3 parts, each with its own description'. Skip if source has only labels without descriptions (use numbered_steps or icon_grid). |
| `pipeline_with_stages` | Pick for 3-5 horizontal pipeline stages, each = title + 1-line description + output artifact, connected by arrows (data pipelines, ETL, build pipelines). Skip if any stage lacks an artifact (use process_flow or numbered_steps). |
| `scatter_chart` | Pick for x-y correlation, cluster, or outlier scan. Skip if a size dimension also matters (use bubble_chart). |
| `section_divider_bold` | Pick for a section divider page with a giant ghost number, bold section number, and title on a dark background. |

### Quantitative Comparison & KPIs (20)

| Visualization Key | Selection Rule (`Pick for` / `Skip if`) |
|---|---|
| `bar_chart` | Pick for single-series category value comparison, 3-8 categories. Skip for >12 long-label items (use horizontal_bar_chart) or multi-series (use grouped_bar_chart). |
| `bar_of_pie_chart` | Pick for pie composition where small long-tail slices should be expanded into a stacked bar detail. Skip if secondary detail should stay circular (use pie_of_pie_chart) or flat shares suffice (use pie_chart). |
| `bullet_chart` | Pick for 3-7 KPIs each with explicit target + actual. Skip for single metric (use gauge_chart) or items with only completion % and no target baseline (use progress_bar_chart). |
| `butterfly_chart` | Pick for two mirrored datasets sharing a common axis (age pyramid, A/B, income vs expense). Skip for >2 sides (use grouped_bar_chart). |
| `column_chart` | Pick for single-series category value comparison, 3-8 categories. Skip for >12 long-label items (use horizontal_bar_chart) or multi-series (use grouped_bar_chart). |
| `dumbbell_chart` | Pick for before-vs-after or two-state difference across 5-10 items. Skip for single snapshot (use bar_chart) or 3+ states (use grouped_bar_chart). |
| `gauge_chart` | Pick for one hero metric's goal achievement rate. Skip for multiple metrics (use bullet_chart for target+actual or progress_bar_chart for completion %). |
| `grouped_bar_chart` | Pick for 2-4 series side-by-side across the same categories (e.g. YoY/QoQ). Skip if showing composition within each category (use stacked_bar_chart). |
| `horizontal_bar_chart` | Pick for ranking 5-12 items, especially with long labels. Skip if <=8 short-label items (use bar_chart). |
| `image_right_three_bullets` | Pick for a full-height image column on the right, and 3 bullet-point boxes on the left with title and descriptions. |
| `isometric_stairs` | Pick for 4-7 ascending stages emphasizing growth/maturity progression visually. Skip for flat sequential steps (use numbered_steps) or formal hierarchy (use pyramid_chart). |
| `kpi_cards` | Pick for 4-8 standalone numeric metrics shown as overview cards (2x2 or 1x4) — exec summary opener, dashboard headline, quarterly recap, results-at-a-glance. Skip if metrics have target baselines (use bullet_chart) or single hero number (use gauge_chart). |
| `left_bar_content_rows` | Pick for a dark left sidebar with the title rotated, and 4 content rows with colored accent bars on the right side. |
| `pareto_chart` | Pick to show 80/20 contribution: descending bars + cumulative line. Skip if cumulative line is not the message (use bar_chart). |
| `progress_bar_chart` | Pick for 3-8 items each with a completion %. Skip if items have explicit target+actual values (use bullet_chart). |
| `pyramid_isometric` | Pick for 4-tier maturity/achievement model with presentation drama (review reports, capability tiers). Tier count fixed at 4 (hand-tuned vertices). Skip for documentary tone (use pyramid_chart) or tier count != 4. |
| `radar_chart` | Pick for 4-8 capability dimensions scored across 1-3 entities. Skip for >3 entities (becomes unreadable; use grouped_bar_chart) or <4 dimensions. |
| `simple_bar_chart` | Pick for a static stylistic bar chart visualization (4 columns). |
| `stacked_bar_chart` | Pick when each category splits into 2-4 internal parts and total still matters. Skip if only comparing totals (use bar_chart). |
| `waterfall_chart` | Pick for stepwise additive/subtractive breakdown bridging a starting value to an ending value. Skip if no running total (use bar_chart). |

### Trends, Timelines & Roadmaps (13)

| Visualization Key | Selection Rule (`Pick for` / `Skip if`) |
|---|---|
| `alternating_milestone_timeline` | Pick for a 4-step horizontal timeline where milestone nodes alternate above and below the axis — steps 1 & 3 branch downward with offset icon circles below, steps 2 & 4 branch upward with offset icon circles above, each pair linked by a double-headed connector arrow. Skip for uniform single-direction timelines (use four_step_timeline or horizontal_timeline) or for more than 4 steps (use six_step_timeline). |
| `area_chart` | Pick for 1-2 cumulative trend series emphasizing volume over time. Skip for >=3 series (use stacked_area_chart) or pure direction without volume (use line_chart). |
| `dual_axis_line_chart` | Pick when 2 metrics with different units/scales must be compared over time. Skip if both metrics share the same unit (use line_chart). |
| `four_quarters_timeline` | Pick for a horizontal timeline split into Q1, Q2, Q3, Q4 with distinct colors. |
| `four_step_timeline` | Pick for a 4-step horizontal timeline process, connected by a line, with circular nodes. |
| `gantt_chart` | Pick for project schedule with 6-12 tasks, durations, and dependencies. Skip for simple milestones without duration (use timeline) or vertical roadmap (use roadmap_vertical). |
| `horizontal_timeline` | Pick for a multi-node horizontal timeline showing milestone highlights by year. Skip for vertical roadmaps (use roadmap_vertical). |
| `line_chart` | Pick for 1-3 time-series on a continuous axis showing direction. Skip if cumulative volume matters (use area_chart) or different units (use dual_axis_line_chart). |
| `roadmap_vertical` | Pick for 4-8 milestones on a vertical timeline with status indicators. Skip for horizontal time emphasis (use timeline) or tasks with durations (use gantt_chart). |
| `six_step_timeline` | Pick for a 6-step horizontal timeline process, connected by a dashed line, with circular nodes. |
| `stacked_area_chart` | Pick for 2-4 series showing both total and composition over time. Skip if individual series matter more than total (use line_chart). |
| `timeline` | Pick for 3-8 milestone events on a horizontal time axis (no duration). Skip for tasks with start/end ranges (use gantt_chart) or vertical layout (use roadmap_vertical). |
| `timeline_three_years` | Pick for a 3-year horizontal timeline with dates and text. |

### Comparison, Tables & Matrices (16)

| Visualization Key | Selection Rule (`Pick for` / `Skip if`) |
|---|---|
| `basic_table` | Pick for plain tabular text/number grid, 3-8 columns. Skip if cells need visual bars (use consulting_table) or qualitative scores (use harvey_balls_table). |
| `classic_swot` | Pick for SWOT analysis with four quadrants (Strengths, Weaknesses, Opportunities, Threats) and a central badge. Skip for generic quadrants without central badges (use quadrant_text_bullets). |
| `comparison_columns` | Pick for 2-4 pricing/service tier cards in side-by-side columns (marketing layout). Skip for dense feature comparison (use comparison_table). |
| `comparison_rows` | Pick for listing multiple comparison points in horizontal rows, each having a distinct pill label. Skip for side-by-side table comparisons (use comparison_table). |
| `comparison_table` | Pick for 2-4 plans/products compared across many feature rows (dense matrix). Skip for pricing-tier marketing layout (use comparison_columns). |
| `consulting_table` | Pick for high-density tables with embedded micro bar visuals (consulting/financial reports). Skip for plain text data (use basic_table). |
| `feature_matrix_table` | Pick for competitive feature checklist with checkmarks across products. Skip for qualitative scores (use harvey_balls_table) or pricing tier marketing (use comparison_columns). |
| `financial_statement_table` | Pick for income statement / balance sheet style with right-aligned numbers and strong total rows. Skip for non-financial tabular data (use basic_table). |
| `harvey_balls_table` | Pick for qualitative scoring grid using 0-100% Harvey balls (vendor/skill assessment). Skip for binary checkmarks (use feature_matrix_table) or numeric values (use basic_table). |
| `matrix_2x2` | Pick for items plotted on Impact x Effort or similar generic 2-axis prioritization. Skip for named-quadrant text frameworks (use quadrant_text_bullets) or bubble-sized portfolios (use quadrant_bubble_scatter). |
| `project_schedule_table` | Pick for table-style task tracker (task / owner / status / timeline). Skip for true Gantt with dependencies (use gantt_chart) or schedule without ownership (use roadmap_vertical). |
| `pros_cons_chart` | Pick for bilateral pros/cons list, 2-5 items per side. Skip for full feature comparison (use comparison_table) or numeric A/B mirror data (use butterfly_chart). |
| `quadrant_bubble_scatter` | Pick for 2×2 portfolio where items are plotted as bubbles sized by a third metric — BCG Growth × Share with Stars/Cash Cows/Question Marks/Dogs, revenue-weighted portfolio matrix. Skip for textual named quadrants (use quadrant_text_bullets) or generic prioritization without bubble size (use matrix_2x2). |
| `quadrant_text_bullets` | Pick for any 2×2 framework where each quadrant holds a titled bullet list — SWOT (Strengths/Weaknesses/Opportunities/Threats, internal-external × helpful-harmful), Ansoff (Existing/New Markets × Existing/New Products), or any named two-axis matrix with text content. Skip for items plotted as points (use matrix_2x2) or bubble-sized portfolios (use quadrant_bubble_scatter). |
| `swot_analysis_cross` | Pick for a SWOT analysis (Strengths, Weaknesses, Opportunities, Threats) in a 2x2 layout. |
| `two_column_comparison` | Pick for comparing two options (Option A vs Option B) side-by-side. |

### Part-to-Whole, Flows & Funnels (12)

| Visualization Key | Selection Rule (`Pick for` / `Skip if`) |
|---|---|
| `classic_funnel` | Pick for 4-stage funnel conversion flow with a light layout style. Skip for dark themes (use funnel_chart). |
| `classic_venn` | Pick for 3-set overlapping relation Venn diagram in light gray style. Skip for dark themes (use venn_diagram). |
| `concentric_circles` | Pick for 3-5 priority rings from core to periphery — bullseye/onion model, sphere of influence, stakeholder rings, core-to-ecosystem priority layers, target-vs-extended audience. Skip for non-prioritized layers (use pyramid_chart). |
| `donut_chart` | Pick for 3-6 part proportions where a center KPI/total deserves emphasis. Skip if no center value to feature (use pie_chart). |
| `funnel_chart` | Pick for 3-5 sequential conversion stages with monotonic drop-off. Skip if flow branches/merges (use sankey_chart) or steps don't entail loss (use process_flow). |
| `pie_chart` | Pick for simple 3-6 part proportions of one whole. Skip for >=7 parts (use donut_chart or treemap_chart) or hierarchical composition (use treemap_chart). |
| `pie_of_pie_chart` | Pick for pie composition where small slices need a secondary pie detail. Skip if the secondary detail is easier to compare as bars (use bar_of_pie_chart) or hierarchy matters (use sunburst_chart). |
| `rag_concentric_flow` | Pick for RAG (Retrieval-Augmented Generation), vector retrieval loop, or AI agent workflow consisting of a central real-time context hub and 4 orbiting nodes (such as Events, Vector Store, LLM, Agent) connected in a continuous feedback loop. Skip for simple timelines (use horizontal_timeline) or hierarchy structures (use top_down_tree). |
| `sankey_chart` | Pick for 3-stage flow with magnitude (sources -> nodes -> sinks). Skip for simple linear conversion without splits (use funnel_chart). |
| `sunburst_chart` | Pick for hierarchical part-to-whole composition across 2-3 levels where each ring should stay visible. Skip if rectangular area comparison is clearer (use treemap_chart) or shares are flat (use donut_chart). |
| `treemap_chart` | Pick for hierarchical/grouped area proportion with many parts of varying size. Skip for flat 3-6 parts (use pie_chart or donut_chart). |
| `venn_diagram` | Pick for 2-3 overlapping sets where the intersection is the message. Skip if no overlap exists (use icon_grid). |

### Distribution & Correlation (5)

| Visualization Key | Selection Rule (`Pick for` / `Skip if`) |
|---|---|
| `box_plot_chart` | Pick for distribution shape per group (median, quartiles, outliers). Skip if only the average per group matters (use bar_chart). |
| `bubble_chart` | Pick for 3-axis data (x position, y position, size). Skip for plain x-y correlation (use scatter_chart). |
| `bubble_constellation` | Pick for a 3-tier radial network showing one hero metric (large double-ring central hub), two secondary category metrics (medium double-ring hubs), and 8-12 satellite node items (small lettered circles) connected by directional lines — entity clusters, market segments, ecosystem maps. Skip for uniform radial layout without tiers (use satellite_radial) or for simple hub-and-spoke without satellites (use hub_spoke). |
| `heatmap_chart` | Pick for 2D matrix where each cell is an intensity value (activity grid, correlation matrix). Skip for ranked categories (use bar_chart). |
| `histogram_chart` | Pick for numeric distribution across many observations or bins. Skip if comparing named categories (use column_chart) or comparing distributions per group (use box_plot_chart). |

### Processes, Cycles & Flows (12)

| Visualization Key | Selection Rule (`Pick for` / `Skip if`) |
|---|---|
| `chevron_chain_with_tail` | Pick for 4-6 sequential chevron blocks plus a final wedge representing aggregate outcome — Porter's value chain (primary + support activities mapped to margin), process leading to a summary deliverable, contribution chain to a result. Skip for plain chevron flow without summary tail (use chevron_process) or non-chevron pipeline (use pipeline_with_stages). |
| `chevron_process` | Pick for 3-6 phase methodology with chunky arrow-chain progression and deliverables per phase. Skip for <=2 phases or non-linear flow (use process_flow), or chain ending in an aggregate outcome wedge (use chevron_chain_with_tail). |
| `circular_percentages` | Pick for displaying 4 distinct circular percentage gauges side-by-side. Skip if displaying simple numbers without progress gauges (use kpi_cards). |
| `circular_stages` | Pick for 4-6 stage closed loop where stages compose a cycle — PDCA, flywheel compounding loops (Attract → Engage → Delight), lifecycle, continuous improvement. Skip for linear flow (use process_flow), one-shot sequence (use numbered_steps), or wedge-based central topic (use segmented_wheel). |
| `compass_process` | Pick for a lifecycle process laid out as a circular compass with cardinal markers. Skip for simple linear step process (use process_flow). |
| `five_step_process` | Pick for a 5-step sequential process using connected chevron arrow shapes. |
| `horizontal_steps` | Pick for a linear, horizontal 4-step process showing milestone sequence. Skip for cyclical compass loops (use compass_process). |
| `journey_map` | Pick for multi-phase customer experience matrix with actions, emotion curve, and pain points per phase. Skip for simple linear funnel (use funnel_chart). |
| `numbered_steps` | Pick for 3-6 horizontal sequential steps with numeric emphasis — how-it-works section, getting-started guide, methodology overview, implementation phases. Skip if steps need connector arrows (use process_flow) or named output artifacts (use pipeline_with_stages). |
| `process_flow` | Pick for 3-8 sequential steps connected by simple arrows — approval workflows, customer onboarding, request handling, lifecycle stages. Skip if cyclical (use circular_stages) or stages produce named outputs (use pipeline_with_stages). |
| `snake_flow` | Pick for 6-10 winding sequential steps fitting a long journey/lifecycle on one slide. Skip for <=5 steps (use numbered_steps). |
| `staircase_process` | Pick for a staircase/pyramid showing 5 progressive layers from top (narrow Vision) to bottom (wide Foundation). Excellent for hierarchical models. |

### Frameworks, Hierarchies & Conceptual Models (51)

| Visualization Key | Selection Rule (`Pick for` / `Skip if`) |
|---|---|
| `agenda_list` | Pick for table of contents, meeting agendas, or presentation roadmap — numbered items + brief description + duration / owner per row. Skip for substantive content lists (use vertical_list) or single-page section dividers (use a cover layout). |
| `alternating_triangle_five` | Pick for exactly 5 parallel items displayed as interlocking alternating up/down triangles across the full width — 3 upward triangles (labels below) and 2 downward triangles filling the gaps (labels above) — complementary pairs, 5-force models, interleaved categories, feature showcases with visual contrast. Skip for fewer than 5 items (use icon_grid or feature_cards) or sequential steps (use process_flow or numbered_steps). |
| `arc_anchored_list` | Pick for 3-5 parallel tracks/pillars unified by a left-edge radial fan as visual anchor (each lane = numbered wedge + title + body + right-end color square). Skip for plain numbered enumeration without unifying core (use vertical_list or numbered_steps), or sequential phases (use process_flow). |
| `callout_stages` | Pick for a 3-step vertical callout timeline process, each stage has a top circular image frame and a callout speech box below it. Skip if the process has 4 stages or cyclical compass flow (use horizontal_steps / compass_process). |
| `chain_drop_triangle_six` | Pick for exactly 6 sequential steps displayed as a horizontal chain line with circle nodes, each dropping a vertical connector to a downward-pointing filled triangle that acts as an icon container, with a step label above the chain and title+description below the triangle — communication flows, 6-phase processes, pipeline stages, workflow steps. Skip for fewer than 6 steps (use four_step_timeline or six_step_timeline) or for items that don't benefit from a visual icon container per step (use numbered_steps). |
| `classic_org_chart` | Pick for a vertical tree hierarchy organization chart, ideal for team structures and role levels. Skip for horizontal flow (use process_flow). |
| `classic_target_rings` | Pick for concentric circle layers showing hierarchy from core focus to outer dimensions. Skip if pure Venn relations are desired (use classic_venn). |
| `code_text_split` | Pick for presenting technical code blocks (such as Flink SQL or Python API scripts) side-by-side with 2-3 business outcomes or operational action cards. Skip if showing plain non-technical side-by-side comparisons (use two_column_comparison or comparison_table). |
| `contrast_triangle` | Pick for comparing two opposite choices or states using left/right visual triangle stacks. Skip for simple list comparison (use comparison_rows). |
| `dark_light_split_layout` | Pick for a half-dark (left) / half-light (right) layout. Left side has title and 2 numbered points; right side shows 4 content cards in a 2x2 grid. |
| `diamond_compass_cross` | Pick for exactly 4 items arranged as a compass cross (N/S/E/W diamond nodes with letter labels A/B/C/D) where each item's body text occupies one of the 4 diagonal corner panels — strategic frameworks, 4-pillar models, ABCD attribute matrices, cross-functional quadrants. Skip for items that fit a 2×2 rectangular grid (use quadrant_text_bullets) or for a single central diamond with two sides (use diamond_center_two_sides). |
| `fishbone_diagram` | Pick for cause-and-effect root cause analysis with 4-6 cause branches (Ishikawa, 6M). Skip for sequential flow (use process_flow). |
| `five_pillar_cards` | Pick for a 5-item horizontal list/cards. Good for 5 pillars, 5 features, or 5 parallel concepts. |
| `four_circles_connected` | Pick for 4 circles connected horizontally with lines, each with a label above and below. Good for 4 key concepts or roles. |
| `four_concept_cards` | Pick for 4 parallel concepts or columns, each showing a circle icon badge at the top of a white card panel. Skip for simple text list quadrants (use quadrant_text_bullets). |
| `four_item_grid` | Pick for a 4-item (2x2) grid layout. Good for 4 pillars, core values, or quadrants. |
| `four_large_stats` | Pick for highlighting 4 large numeric statistics or KPIs. |
| `four_numbered_list_rows` | Pick for 4-row numbered list with oversized ghost numbers as background. Clean minimal style. |
| `four_phase_cards_vertical` | Pick for 4 vertical dark cards side-by-side, each with title area and content body divided by line. Good for lifecycle phases. |
| `grouped_numbered_circles` | Pick for 6 sequential steps or phases organized as 3 paired groups — each circle shows a large bold numeral, each pair is bracketed above with a group label. Skip for unpaired 6-step sequences (use six_step_timeline) or fewer steps (use numbered_steps or four_step_timeline). |
| `hexagon_six_options` | Pick for 6 items radiating from a central core, like a hub and spoke or hexagon layout. |
| `hub_inward_arrows` | Pick for 1 center subject + 4-5 surrounding forces with arrows pointing inward — Porter's Five Forces (central rivalry, threat of new entrants/substitutes, bargaining power of buyers/suppliers), threat-model with central asset, pressure-on-core diagrams. Skip for outward radiation from center capability (use hub_spoke) or non-directional cluster (use mind_map). |
| `hub_spoke` | Pick for 1 core capability + 4-8 surrounding capabilities (platform/ecosystem); each spoke = title or title + 1-2 line description. Skip if center is a system containing parts with their own descriptions (use module_composition), or surroundings exert inward pressure on the center (use hub_inward_arrows). |
| `icon_grid` | Pick for 4-9 parallel features/capabilities/services as icon cards — feature grid, service lineup, benefits matrix, brand values, product highlights. Skip for sequential ordering (use numbered_steps) or hierarchical layers (use pyramid_chart). |
| `labeled_card` | Pick for 3-4 parallel aspects of one subject with per-aspect titles + short body (self-introduction, four-pillar overview, capability quadrant). Skip for plain feature lists (use icon_grid), sequential steps (use numbered_steps), or strategic quadrants (use quadrant_text_bullets / matrix_2x2). |
| `left_accent_cards` | Pick for 3 parallel categories, principles, or architectural pillars where dark-mode cards with sharp vertical color-accent blocks on the left edge provide high visual weight and alignment. Skip if not using a dark theme or if columns are sequential steps (use horizontal_steps or process_flow). |
| `mind_map` | Pick for one core topic radiating into 3-6 brainstorm branches. Skip for capability hub-and-spoke (use hub_spoke) or strict hierarchy (use top_down_tree). |
| `pyramid_chart` | Pick for 3-6 stratified hierarchy layers in flat 2D side-view — Maslow's hierarchy, maturity models, value hierarchy, capability tiers, market segments, audience pyramid. Skip for dramatic tone (use pyramid_isometric), flat priority list (use vertical_list), or org reporting (use top_down_tree). |
| `quote_slide` | Pick for a prominent quotation slide with a dark background. |
| `ring_stat_four` | Pick for exactly 4 parallel metrics, scores, or KPIs each displayed as a large circular ring badge (two-tone arc: dark foreground arc + light track) with a center icon and title+description below — customer satisfaction scores, brand health metrics, category ratings, survey results. Skip for more than 4 items (use kpi_dashboard or icon_grid), a single hero metric (use gauge_chart), items without a completion/status visual accent, or charts needing precise percentage proportions. |
| `rotated_diamond_cards` | Pick for 4-item feature showcases or category overviews where bold rotated-diamond shapes create visual impact in a horizontal row. Skip if items need more than two lines of copy or if the palette requires light backgrounds inside the cards. |
| `satellite_radial` | Pick for displaying 6 orbiting satellite nodes connected to a central hub circle (core principles, radial categories, central badge focus). Skip for linear milestones or steps (use process_flow). |
| `segmented_wheel` | Pick for one central topic split into 4-8 equally-weighted parallel dimensions (5W1H, 4P, 5S, 6-aspect review), each wedge paired with a description card. Skip for sequential cycles (use circular_stages), proportional shares (use pie_chart), or hub with non-wedge spokes (use hub_spoke). |
| `stock_chart` | Pick for open-high-low-close price movement over dates. Skip if showing only close-price direction (use line_chart) or category volume comparison (use column_chart). |
| `team_profile_three` | Pick for introducing 3 team members with their photo, role, and description. |
| `team_roster` | Pick for 3-12 leadership/team profile cards (photo + name + title + short bio). Skip for reporting hierarchy (use top_down_tree). |
| `three_icon_features` | Pick for 3 horizontal columns, each featuring a large icon placeholder on top. |
| `three_percentage_indicators` | Pick for displaying 3 key percentage metrics using circular progress indicators. Dark background. |
| `three_photos_right_text` | Pick for a layout with 3 tall photo placeholders on the left and 3 title+text pairs on the right. |
| `tilted_callout_five` | Pick for 5 key points or list items using numbered dark circle nodes connected by short lines to slightly-tilted rounded-rect callout cards arranged in a staggered 3+2 row layout. Skip if items exceed 5 or if a uniform horizontal alignment without tilt is required. |
| `top_down_tree` | Pick for hierarchical top-down tree 2-4 levels deep with parent→children reporting/decomposition lines — org charts (CEO → VPs → Directors), OKR cascades (Objective → Key Results → Initiatives), WBS decomposition. Skip for non-hierarchical brainstorm (use mind_map) or flat team showcase (use team_roster). |
| `triangle_contrast` | Pick for a 3-part pyramid/triangle relationship (e.g. Vision, Strategy, Execution). |
| `triangle_cut_photo_right_title` | Pick for a layout with a large angled/triangular photo on the left and large title + description on the right. |
| `two_large_percentages` | Pick for emphasizing two prominent large percentage statistics on a dark background. |
| `vertical_diamond_chain` | Pick for exactly 2 complementary nodes (capability vs. execution, problem vs. solution, location vs. configuration) where each node has 2 text panels on left and right sides connected by horizontal lines, and the two nodes are chained vertically. Skip for more than 2 nodes (use top_down_tree) or nodes without bilateral text panels (use diamond_center_two_sides). |
| `vertical_diamond_spine` | Pick for a 3-step sequential process, methodology, or approach where each stage needs a heading and 2-line description, displayed as numbered diamond nodes on a central vertical spine — strategy phases, project stages, 3-pillar framework. Skip for more than 3 steps (use numbered_steps or snake_flow) or for content requiring bilateral text panels on both sides of each node (use vertical_diamond_chain). |
| `vertical_list` | Pick for 3-6 numbered key points each with a short description — design principles, core tenets, action items, key takeaways, recommendations, executive summary points. Skip for icon-style cards (use icon_grid) or sequential steps (use numbered_steps). |
| `vertical_node_bilateral_panels` | Pick for 3-section timelines or process flows where alternating left-right dark banner panels connect to a central spine via node circles. Skip if more than 3 sections are needed or if the content blocks require equal visual weight on both sides. |
| `vertical_pillars` | Pick for 1×3 / 1×4 / 1×5 vertical column layout where each pillar = one independent category with title + bullets — PEST (Political/Economic/Social/Technological), four-pillar strategy overview, side-by-side independent categories. Skip for 2×2 quadrant (use quadrant_text_bullets), pricing tiers (use comparison_columns), or 2×2 parallel aspects (use labeled_card). |
| `word_cloud` | Pick for 20-30 keywords sized by frequency/weight. Skip if individual keyword position carries meaning (use icon_grid). |
| `yes_no_checklist` | Pick for a 2-column checklist table with Yes/No indicators. Good for requirements or assessment slides. |
