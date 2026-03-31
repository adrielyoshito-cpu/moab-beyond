# Moab & Beyond — Chart Specifications

This document describes the exact specs for all 5 charts on the demand insights page. Each chart should match these specifications precisely.

---

## Chart 1: Category Demand Bar Chart

**Location:** "What the patterns tell us" section, first chart

**Type:** Horizontal bar chart

**Data Source:** `community_profile.json` → `category_demand` array

**Dimensions:**
- Width: Full container (responsive, max 1200px)
- Height: 400px minimum, scale with bar count
- Padding: 40px left, 20px right, 30px top, 30px bottom
- Bar height: 32px per category
- Gap between bars: 16px

**Bars & Colors:**
Each bar represents one trip category with its average interest score (0–5 scale).

Color assignments:
- **Southwest** (red rock, arches, canyoneering): #C0392B
- **Ocean** (scuba, water trips): #2980B9
- **International** (global trips): #8E44AD
- **Utah** (general Utah outdoor): #D35400
- **Biking**: #27AE60
- **Backpacking**: #7F8C8D

**Typography:**
- Category labels (left side): DM Sans 500, 14px, #1A1A1A, right-aligned, 12px padding from bar
- Values (right side of each bar): DM Mono 400, 12px, #6B6B6B, inside or right of bar end, right-aligned
- Axis label: None (categories self-label)

**Animation:**
- Bars animate in on scroll using a stagger effect (each bar enters 50ms after the previous one)
- Duration: 600ms ease-out
- Direction: Bars grow from left to right

**Interactivity:**
- On hover, bar brightens 15% and shows a tooltip with exact score
- Tooltip format: "[Category Name]: [Score] / 5"

**Data to display:**
- One bar per category
- Sort by score (highest to lowest, top to bottom)
- Show all categories with non-zero demand
- If any category scores 0, exclude it

---

## Chart 2: Intensity vs. Reach Scatter Plot

**Location:** "What the patterns tell us" section, second chart

**Type:** Scatter plot / bubble chart

**Data Source:** `february_survey_data.json` (February only — do not mix with March data)

**Dimensions:**
- Width: Full container (responsive, max 900px)
- Height: 500px
- Padding: 60px bottom, 60px left, 30px top, 30px right
- Dot radius: 6–20px (proportional to weighted_score, min 6, max 20)

**Axes:**
- **X-axis:** `pct_positive` (percent of respondents interested, 0–100)
  - Label: "% of respondents interested"
  - Grid lines: Every 10%, light gray (#E8E0D0)
  - Font: DM Sans 400, 12px, #6B6B6B

- **Y-axis:** `pct_very_interested` (percent who said very interested, 0–80)
  - Label: "% who said Very Interested (intensity)"
  - Grid lines: Every 10%, light gray (#E8E0D0)
  - Font: DM Sans 400, 12px, #6B6B6B

**Dots & Colors:**
- Each dot = one trip
- Dot size: Proportional to `weighted_score` (smaller = lower score, larger = higher priority)
- Color by region: Use a color palette that distinguishes Moab, Zion, La Sal, Other Utah, International. Assign colors that harmonize with brand palette (reds, oranges, blues).
- Dot opacity: 0.75 (slight transparency)
- Tier 1 trips (top ~5–7 trips): Add a subtle red glow effect (box-shadow: 0 0 12px rgba(192, 57, 43, 0.4))

**Quadrants & Labels:**
- Draw dashed lines at the median X and median Y values (light gray, 1px, dashed)
- Label each quadrant with text overlay (DM Sans 500, 14px, #6B6B6B, semi-transparent background):
  - **Top-right:** "Priority launches"
  - **Top-left:** "Passionate niche"
  - **Bottom-right:** "Broad but casual"
  - **Bottom-left:** "Lower priority"

**Animation:**
- Dots fade in on scroll with a stagger effect (each dot enters 30ms after previous)
- Duration: 500ms ease-out
- Entrance: Fade in at actual position (no movement)

**Interactivity:**
- On hover, dot enlarges slightly (radius + 4px) and shows tooltip with trip name, X and Y values
- Tooltip format: "[Trip Name] · [X]% interested · [Y]% very interested · Weighted score: [score]"
- Tooltip background: #FFFFFF, border: 1px solid #C0392B, text: DM Sans 400, 12px

**Labels on dots:**
- Trip names should appear on hover, not by default (keeps chart clean)
- Consider adding trip labels directly on the chart for Tier 1 trips (top 5–7 by weighted_score) — these appear on load, font DM Sans 500, 11px, #1A1A1A

---

## Chart 3: Then vs. Now Format Comparison

**Location:** "What the patterns tell us" section, third chart

**Type:** Grouped horizontal bar chart

**Data Source:** Historical 2021 survey data vs. 2026 implied demand

**Dimensions:**
- Width: Full container (responsive, max 1000px)
- Height: 400px minimum
- Padding: 40px left, 20px right, 30px top, 30px bottom
- Bar height per category: 28px
- Gap between category groups: 24px
- Gap between bars within group: 6px

**Bars & Colors:**
- 2 bars per trip category
- **2021 survey bar:** Sand (#F5F0E8)
- **2026 survey bar:** Red (#C0392B)
- Each bar shows average score out of 5

**Typography:**
- Category labels (left): DM Sans 500, 14px, #1A1A1A, right-aligned, 12px padding
- Bar values: DM Mono 400, 12px, #6B6B6B, right of each bar
- Legend: DM Sans 400, 12px
  - "2021 average score" (with sand color swatch)
  - "2026 demand" (with red color swatch)
  - Position: Top-right, inside chart area or below title

**Data to display:**
- One group per trip category
- Sort by 2026 scores (highest to lowest, top to bottom)
- Both bars show 0–5 scale
- 2021 data from historical survey, 2026 data from combined Feb/March surveys

**Animation:**
- Bars animate in on scroll
- 2021 bars enter first (300ms), then 2026 bars follow (300ms offset)
- Duration: 600ms ease-out
- Direction: Bars grow from left to right

**Caption (below chart):**
"The community has been asking for the same things for 5 years."

---

## Chart 4: Community Activity Profile

**Location:** "What the patterns tell us" section, fourth chart

**Type:** Icon grid or radar chart (prefer icon grid for simplicity)

**Data Source:** `community_profile.json` → `activities` array

**Option A: Icon Grid (Recommended)**

**Dimensions:**
- Width: Full container (responsive, 2–4 columns)
- Height: Auto (grid wraps)
- Padding: 20px
- Gap between items: 20px

**Grid Items:**
- Top 8 activities from community_profile.json
- Each item = 1 icon + activity name + count/percentage
- Icon: 40px × 40px, centered
- Activity name: DM Sans 500, 14px, #1A1A1A, centered below icon
- Count/percentage: DM Mono 400, 12px, #6B6B6B, centered below name

**Colors:**
- Icons use brand palette (red, orange, blue, green, purple, etc.) — one color per activity
- Background of each grid item: Light sand (#F5F0E8), border-radius: 8px, padding: 16px

**Interactivity:**
- On hover, grid item background darkens to #E8E0D0
- Tooltip shows full activity name if truncated

**Option B: Radar Chart (If preferred)**

**Dimensions:**
- Width: 500px (responsive down to 300px)
- Height: 500px
- Center point: Labeled "Community Skills"

**Spokes:**
- 8 spokes (one per top activity)
- Activity names in DM Sans 500, 12px, #1A1A1A, positioned outside polygon
- Scale: 0–100 (relative participation %)

**Polygon:**
- Fill: Red (#C0392B) with 0.2 opacity
- Stroke: Red (#C0392B), 2px
- Grid lines: Every 20%, light gray (#E8E0D0)

**Caption (below chart):**
"What people in this community actually do."

---

## Chart 5: Survey Respondent Experience Level

**Location:** "What the patterns tell us" section, fifth chart

**Type:** Donut chart

**Data Source:** Community profile experience level breakdown

**Dimensions:**
- Width: 400px (responsive down to 280px)
- Height: 400px
- Center hole diameter: 60% of outer diameter (creates donut effect)

**Segments:**
- **Beginner:** Lightest sand color (#F5F0E8)
- **Intermediate:** Medium sand (#E8E0D0)
- **Experienced:** Red (#C0392B)
- **Expert:** Dark red (#922B21)

**Gradient:**
- Segments form a color gradient from sand (beginner) to deep red (expert)

**Labels & Values:**
- Each segment shows:
  - Experience level name: DM Sans 500, 12px
  - Percentage: DM Mono 400, 12px
  - Position: Inside the donut, rotated with segment arc
  - Color: High contrast (white for dark segments, dark gray for light segments)

**Legend:**
- Position: Right of donut, or below
- Format: Color swatch + label + percentage
- Font: DM Sans 400, 12px, #1A1A1A
- Example:
  ```
  ◆ Beginner: 22%
  ◆ Intermediate: 45%
  ◆ Experienced: 28%
  ◆ Expert: 5%
  ```

**Animation:**
- Donut segments animate in on scroll
- Each segment animates from 0 to its final percentage, starting from the top (0°) and rotating clockwise
- Stagger: Each segment starts 80ms after the previous one
- Duration: 800ms ease-out

**Interactivity:**
- On hover over a segment, that segment brightens 20% and shows a tooltip with exact count and percentage
- Tooltip format: "[Experience Level]: [Count] people ([Percentage]%)"

**Caption (below chart):**
"A mix of skill levels — exactly how it should be."

---

## General Chart Guidelines

**Typography Across All Charts:**
- Display/titles: Playfair Display 700 or DM Sans 600, 18–24px, #1A1A1A
- Subtitles: DM Sans 400, 14px, #6B6B6B
- Labels: DM Sans 400 or 500, 12–14px, #1A1A1A or #6B6B6B
- Data values: DM Mono 400, 11–12px, #6B6B6B
- All fonts: Google Fonts

**Color Consistency:**
- Primary accent red: #C0392B
- Secondary accents: #2980B9 (blue), #27AE60 (green), #D35400 (orange)
- Backgrounds: #F5F0E8 (sand) or #FFFFFF
- Text on light: #1A1A1A
- Text on dark: #FFFFFF
- Grid lines: #E8E0D0 or #2C2C2E (with low opacity)

**Responsive Behavior:**
- All charts scale responsively (width 100% up to max-width)
- On screens < 640px, consider stacking multi-chart sections or reducing chart height
- Font sizes scale proportionally (reduce 10–15% on mobile)

**Spacing Around Charts:**
- Title: 30px above chart
- Subtitle: 12px below title, 20px above chart
- Caption: 20px below chart, DM Sans 400, 13px, #6B6B6B, center-aligned or left-aligned

**Performance:**
- Use SVG or Canvas for rendering (avoid heavy raster rendering)
- Lazy-load charts as they scroll into view
- Debounce resize listeners
- Animate on scroll using Intersection Observer API

---

## Data Files Reference

All chart data comes from JSON files in `/data/` folder:

- `community_profile.json` — Category demand, activities, experience levels, demographic info
- `february_survey_data.json` — All 75 Feb responses with trip details, scores, respondent data
- `march_survey_data.json` — All 34 March responses (keep separate from Feb)
- `trips_archive.json` — Historical trip data for "Then vs. Now" comparison

Each file is organized by object with clear key names. Charts pull data by filtering, sorting, and aggregating these JSON files.
