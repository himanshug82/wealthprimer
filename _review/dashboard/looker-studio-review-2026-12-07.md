# Growth dashboard: review and rebuild spec (7 December 2026)

Source reviewed: `wealthprimer.in_Growth_Dashboard.pdf` (8 pages, exported 7 December 2026, data roughly 9 November – 5 December 2026), the GA4 code in `_includes/analytics.html`, and the 30 November notes in `TODO.md`.

## 1. The one-paragraph verdict

The report is well organised for a site that is *getting* search traffic. Wealth Primer currently isn't: Google impressions collapsed on 25 October (31–94 a day before, 0–6 since) and indexed pages fell from about 128 to 49. The dashboard doesn't show that. Its site-health page still shows indexed pages *rising* to about 128, because its sheet stops on 26 October. Every other page then fine-tunes 14 impressions and 23 sessions. Most of those sessions look like bots or the owner (see 2.10). The rebuild below puts **indexing first**, makes every number either a trustworthy count or clearly marked as noise, and adds an **opportunity layer**: lists of specific pages to act on. Charts alone don't give you that.

None of the 30 November fixes in `TODO.md` show up in this export yet.

## 2. Page-by-page findings

Severity: **P0** gives a wrong or misleading number, **P1** is a broken or unusable element, **P2** is polish.

### Page 1: scorecards and trends

| # | Finding | Sev |
|---|---|---|
| 2.1 | **Comparison deltas compare against the pre-collapse period** (−97.8% impressions) and against the period before the 23 November internal-traffic filter (+431% engagement rate). They are arithmetic, not insight. | P0 |
| 2.2 | **"Average position 3, −86.9%" is shown green.** It's driven by the brand query alone (13 of 14 impressions). Position is "lower is better", but the scorecard has no way to know the mix changed. Hide position on the overview, or show it only for non-brand queries. | P0 |
| 2.3 | **Key events 46 = the scroll_depth event count.** `scroll_depth` is still a key event, so "key events" is just scroll noise. | P0 |
| 2.4 | The clicks line sits on its own −1…1 axis, flat at 0. A dual axis for a series that is all zeros wastes half the chart. | P1 |
| 2.5 | 28 days of daily points at 0–6 a day is too noisy to read. Show 90 days with a 7-day average, and a reference line at 25 October so the collapse and any recovery are visible. | P1 |

### Page 2: search queries

| # | Finding | Sev |
|---|---|---|
| 2.6 | **"Low CTR → Fix title" fires on the brand query with 13 impressions.** There's no impression threshold and no brand exclusion. Following it would mean retitling the homepage for a navigational query. (Memory rule: wait for about 100 impressions before you retitle.) | P0 |
| 2.7 | Only one query is visible. Search Console anonymises rare queries, so on a small site the query table will usually look empty. Page-level data (URL impressions) is where the signal is. Make the page table the primary one and the query table secondary. | P1 |
| 2.8 | Column headers are truncated ("Impressi…", "Rewrite…", "Low CTR…"). The red row fill makes the whole table look like an alarm. | P2 |

### Page 3: funnel and sections

| # | Finding | Sev |
|---|---|---|
| 2.9 | **The "engagement funnel" isn't a funnel.** `scroll_depth` (46) adds up the 25, 50, 75 and 100% hits, so it's bigger than `page_view` (23). Split it by the `percent` parameter. *Correction, 7 Dec 2026:* `percent` was already registered as "Scroll depth percent" (event scope) on 25 Oct 2026; this row first said it wasn't. | P0 |

### Page 4: organic, deep reads, series

| # | Finding | Sev |
|---|---|---|
| 2.10 | Three scorecards are labelled "Sessions / Event count / Event count". A caption explains them, which a scorecard name should do. Read-through rate and organic share are described but never calculated. | P1 |
| 2.11 | "Deep reads = scroll depth 75 or 90". The site sends 25/50/75/100, so 90 can only match GA4's enhanced-measurement `scroll` event (90%) if it's switched on. If both are counted, deep reads double-count. **Verify** in GA4 (Admin → Data streams → Enhanced measurement → Scrolls) and use the site's own `scroll_depth`, percent = 75, only. | P0 |
| 2.12 | "Sessions by content series": `content_series` is event-scoped, so sessions double-count across series in one visit. Use **Views**. "(not set)" (the largest bar) is just non-post pages. Label it. | P1 |

### Page 5: landing pages, Search Console + GA4 blend

| # | Finding | Sev |
|---|---|---|
| 2.13 | Sorted by URL clicks, which are 0 on every row, so the order is effectively random. Sort by impressions. | P1 |
| 2.14 | **GA4 sessions are all channels, not organic.** Pages with 0 impressions show 1–2 "sessions" (direct and bot visits), so the blend implies search activity that didn't happen. Filter the GA4 side to Organic Search, or rename the column "All sessions". | P0 |
| 2.15 | Search CTR shows "0.00%" on some rows and "0" on others (null vs zero after the blend). Wrap it: `IFNULL(...,0)` and format as percent. | P2 |
| 2.16 | Only 29 of **186 live pages** appear. The other 157 got no impression and no visit, which is exactly the indexing problem, and the report can't show them because neither source lists pages it never saw. Fix: blend in `inventory.csv` as the left table (section 4). | P0 |

### Page 6: channel, device, country

| # | Finding | Sev |
|---|---|---|
| 2.17 | **Organic Search shows 11 sessions while Google shows 0 clicks.** That's Bing, DuckDuckGo, Yahoo or Ecosia, or misattribution. You can't tell without a *source* column. Add Session source, and add Bing Webmaster Tools as its own source of truth. | P1 |
| 2.18 | **Traffic quality.** 22 desktop vs 2 mobile on an Indian personal-finance blog, 100% engagement from Honduras, Singapore and the US, Russia and "(not set)" at 0%. That pattern looks like bots or the owner, not readers. Add a "likely real" segment (mobile or Indian city known, engaged, not internal) and report it beside the raw totals. Device rows sum to 24 against 23 sessions, a normal GA4 thresholding/rounding effect, but note it. | P1 |
| 2.19 | "AI Assistant" is a new GA4 default channel. Keep it. It's an early signal for answer-engine visibility. | P2 |

### Page 7: site health

| # | Finding | Sev |
|---|---|---|
| 2.20 | **Data stops on 26 October and the lines are straight interpolations. It shows indexed pages rising to about 128 while the real count fell to 49.** This is the single most misleading element in the report. Update the sheet weekly or remove the page. | P0 |
| 2.21 | "week_start" holds daily dates (22, 23, 24… October), the notes column is truncated, and the table is sorted by posts_published, not date. | P1 |

### Page 8: organic filter page

| # | Finding | Sev |
|---|---|---|
| 2.22 | **The GA4 channel filter is applied to a Search Console table.** Search Console has no channel field, so the filter does nothing. The table also shows 41 impressions where page 2 shows 13, which means **pages use different date ranges**. Use one report-level date control and scope filter controls to GA4 charts only. | P0 |

## 3. The rebuilt report (7 pages)

Design rules for every page:

- One report-level date control (default: last 28 days, compared with the previous period). Page 1 overrides its trend charts to 90 days.
- Every chart title says the source and the unit ("Google impressions, 7-day average").
- Every page has a one-line note at the top, in grey: what to do with it.
- Brand split everywhere search is shown: calculated field `Query type` (below).
- Colour: one accent for "act on this" flags, grey for everything else. No red fills.
- GA4 numbers carry a footnote until **23 December 2026**, a full 28-day period after the internal-traffic filter went live.

### Page 1: "Are we visible?" (health)

The page you open first. It answers whether Google is indexing and showing the site.

| Element | Source | Detail |
|---|---|---|
| Scorecard: **Indexed / live pages** | Sheet `health` + `inventory` | e.g. 49 / 186 = 26%. The number to watch until it recovers |
| Scorecard: Google impressions (28 d) | Search Console, Site | Comparison to previous period, **non-brand only** |
| Scorecard: Google clicks (28 d) | Search Console | |
| Scorecard: Organic sessions, Google vs Bing (28 d) | GA4 | Two numbers, filtered by Session source |
| Scorecard: Progress to the D4 bar | GA4 | Organic sessions this month ÷ 5,000 |
| Time series, 90 days: Google impressions, 7-day average | Search Console | Reference line on 25 October 2026, "impressions collapse". Add another for the Change of Address date once it's done |
| Time series, weekly: Indexed vs Not indexed vs Live pages | Sheet `health` | Three lines; the gap between "live" and "indexed" is the backlog |
| Table: `site:dummynotes.com` result count by week | Sheet `health` | Should fall to 0 after the Change of Address |

### Page 2: "Which pages can't Google see?" (indexing queue)

The page that tells you what to do this week, until indexing recovers.

Blend: **left** `inventory` (live = yes), **join** Search Console URL table on `page_path`, last 90 days.

| Column | Formula / note |
|---|---|
| page_path, title, series, publish_date, days_live | from inventory |
| Impressions (90 d) | SC |
| Last impression date | SC, MAX(Date) where Impressions > 0 (separate blend; optional) |
| `Visibility status` | `CASE WHEN Impressions IS NULL OR Impressions = 0 THEN IF(days_live >= 14, "Invisible – request indexing", "New – wait") WHEN Impressions < 10 THEN "Barely seen" ELSE "Visible" END` |

Default filter: Visibility status = "Invisible – request indexing", sorted by days_live descending. That's the list for the roughly 10 URL Inspection requests a day. Add a bar chart: **live pages by publish month × visibility status**. That shows whether the October batch (101 posts) is the one Google won't index.

### Page 3: "Where can we win search?" (opportunities)

Only meaningful once impressions return, but build it now so it switches on by itself.

Source: Search Console **URL** table (page + query), non-brand, last 28 days.

Calculated fields:

```
Query type     = CASE WHEN REGEXP_MATCH(LOWER(Query), ".*(wealth ?primer|dummy ?notes).*") THEN "Brand" ELSE "Non-brand" END
Opportunity    = CASE
                   WHEN Impressions < 100 THEN "Not enough data"
                   WHEN Average Position <= 10 AND URL CTR < 0.02 THEN "Snippet: rewrite title/description"
                   WHEN Average Position > 10 AND Average Position <= 20 THEN "Striking distance: strengthen the page"
                   WHEN Average Position > 20 THEN "Deep: add depth and internal links"
                   ELSE "Holding"
                 END
```

The thresholds (100 impressions, 2% CTR, positions 10 and 20) are owner-set working rules, not industry benchmarks. Tune them once there's data.

| Element | Detail |
|---|---|
| Table A: **Page opportunities** | Page, Impressions, Clicks, CTR, Avg position, Opportunity, # queries. Filter Opportunity ≠ "Not enough data" / "Holding" |
| Table B: **Striking-distance queries** | Query, page, position 8–20, impressions ≥ 20. The page to improve is in the row |
| Table C: **Cannibalisation** | Query, COUNT_DISTINCT(Landing page) ≥ 2, non-brand. Two posts competing for one query, so pick an owner post and link to it (fits the CLUSTERS list in `build_inventory.py`) |
| Table D: **Rising and falling pages** | Impressions this 28 d vs previous 28 d, with a delta column; top 10 each way |
| Scatter: position (x, reversed) vs CTR (y), bubble = impressions | The pages below the cloud have the worst snippets |

### Page 4: "What do readers do?" (engagement)

All GA4. `percent` is registered as "Scroll depth percent" (since 25 Oct 2026).

| Element | Detail |
|---|---|
| **Read funnel** (bar or funnel chart, one bar per step) | page_view → scroll 25 → 50 → 75 → 100 → internal_click. Each step a scorecard-style metric with an event filter, or one bar chart on dimension `Funnel step` = `CASE WHEN Event name="page_view" THEN "1 View" WHEN Event name="scroll_depth" AND percent="25" THEN "2 Scroll 25%" … WHEN Event name="internal_click" THEN "6 Clicked on" END`, metric Event count, filter step not null |
| Scorecard: **Read-through rate** | Blend the same GA4 source twice: (Event count, scroll_depth, percent = 75) ÷ (Event count, page_view). GA4-connector fields can't be re-aggregated inside a CASE, so a blend is the reliable way |
| Scorecard: **Click-on rate** | internal_click ÷ page_view, same blend method |
| Table: **Posts by read-through** | Page path, Views, Read-through rate, internal_click. Views ≥ 20 only. High views and low read-through means the intro doesn't match the title's promise |
| Bar: internal_click by `link_location` | Which modules move people on (related, tool_callout, guide_next, body…) |
| Bar: Views by **series** | `content_series`, with "(not set)" relabelled "Non-post pages" (`IFNULL` / CASE) |

### Page 5: "Do the tools get used?" (calculators and guides)

| Element | Detail |
|---|---|
| Table by `calculator_id` | calculator_start, calculator_complete, completion rate, and views of the tool page. For the January review |
| Bar: calculator_click (Google Sheets, notebooks) by link_url | |
| Table by `guide_id` | Views of guide pages, internal_click from guides, by link_location (guide_step, guide_next…) |
| Scorecard: outbound_click | Readers checking our sources: a trust signal |

### Page 6: "Who is real?" (audience quality)

| Element | Detail |
|---|---|
| Table: Channel × **Session source** | Sessions, Engaged sessions, Engagement rate. Shows Google vs Bing vs DuckDuckGo inside "Organic Search", and the AI assistants (chatgpt.com, perplexity.ai, gemini…) |
| Segment comparison: All vs **"Likely readers"** | Filter: not Unassigned, Country ≠ (not set), engaged session = true. Show both totals side by side |
| Device and country | Kept, but as small tables under a note: "small counts; don't read percentages under 30 sessions" |
| Bing Webmaster Tools | No native Looker connector. Paste weekly impressions/clicks into the sheet's `bing` tab and chart beside Google |

### Page 7: "Notes and definitions"

Text only: what each metric means, the brand regex, the thresholds, the 23 November filter date, the 25 October event, and the sheet update routine (below). The report should explain itself to you in six months.

## 4. Data sources to set up

| Source | Connector | Notes |
|---|---|---|
| Search Console: **Site impression** | Native | Totals, queries. Site-level dedupes across URLs |
| Search Console: **URL impression** | Native, add as a second source | Page × query tables, blends on `Landing Page` |
| GA4 | Native | Register `percent` first |
| Google Sheet "wealthprimer weekly log" (the existing one) | Sheets | Tabs: `inventory` (from `scripts/export_dashboard_inventory.py`), `health` (date, indexed, not_indexed, live_pages, crawled_not_indexed, discovered_not_indexed, dummynotes_site_results, indexed_share, source, is_latest), `bing` (week_start, impressions, clicks, notes), `events` (date, event, type). The original `Untitled` tab still feeds the old, now hidden, site-health page |

**Join key.** The Search Console `Landing Page` is a full URL. Make a calculated field `page_path = REGEXP_REPLACE(Landing Page, "^https?://[^/]+", "")` and join on it. GA4's `Landing page` and `Page path` are already paths but may carry query strings: `REGEXP_REPLACE(Landing page, "\\?.*$", "")`.

**Weekly routine (10 minutes, every Monday):**
1. When posts were added: `python3 scripts/export_dashboard_inventory.py` and paste `_review/dashboard/inventory.csv` into the `inventory` tab (File → Import → Replace current sheet). `days_since_publish` is computed in Looker, so scheduled posts appear on their own once published; only new files need a re-export.
2. Search Console → Pages: add one row to `health` (date, indexed, not indexed, live pages from the inventory, crawled/discovered not indexed); copy the `indexed_share` and `is_latest` formulas down from the row above. Run `site:dummynotes.com` and log the count.
3. Bing Webmaster → Search performance: log the week's impressions and clicks.
4. Open page 2, and send the top 10 "Invisible" pages to URL Inspection.

## 5. Tracking changes this needs (GA4 admin, owner)

1. Register `percent` (event scope, parameter `percent`) as a custom dimension.
2. Key events: **unmark `scroll_depth`**; mark `calculator_complete`, `calculator_click` and `internal_click` where `link_type = feed` (the follow/RSS box). If `internal_click` stays unmarked overall, the read funnel still works.
3. Check Enhanced measurement → Scrolls. If it's on, turn it off. The site sends its own `scroll_depth` and the built-in `scroll` (90%) just adds a second, overlapping measure.
4. Add Bing Webmaster Tools (import from Search Console takes about 2 minutes) and submit the sitemap there.

## 6. What this rebuild can't do

- It can't fix the collapse. Indexing recovery depends on the domain-move actions in `TODO.md` (Change of Address, one-hop redirect). The dashboard only makes progress visible.
- Search Console anonymises low-volume queries, so the query tables will stay thin until impressions are in the hundreds a day.
- Sessions this small (under 30 per segment) don't support percentages. The report labels them but can't make them meaningful.
- Looker Studio's free connectors pull Search Console data with a lag of about 2–3 days and cap the rows a table loads. That's fine at this size. Search Console's bulk export to BigQuery is the upgrade if the site gets large.

## 7. Build log (7 December 2026)

Built in the live report (Looker Studio, edited in the owner's browser):

- **Sheet:** `inventory`, `health`, `bing`, `events` tabs added to "wealthprimer weekly log". `health` holds weekly snapshots from 4 October to 4 December. The October–November values were read off the bars of the Search Console Pages chart (±2). 4 December is exact (49 indexed, 156 not indexed, 107 crawled-not-indexed, 43 discovered-not-indexed). `is_latest` flags the newest row for the scorecards.
- **Data sources added:** `health`, `inventory` (`page_path` and `url` forced to Text; `days_since_publish` = `DATE_DIFF(TODAY(), publish_date)`), and "SC - URL impression (pages)" (fields `page_path`, `Query type`). Blend "Inventory + SC pages (indexing queue)": inventory LEFT OUTER JOIN Search Console URL on `page_path`, inventory filtered to `days_since_publish ≥ 0`.
- **Page "1 · Are we visible? (indexing health)":** scorecards (indexed 49, live 183, 26.78% indexed, 107 crawled-not-indexed; filter "Latest health snapshot" = `is_latest` yes), 90-day Google impressions chart, indexed vs live pages chart, and a guidance note.
- **Page "2 · Which pages can't Google see?":** all 186 live pages, with the chart field `Visibility status` (1 Invisible / 2 New / 3 Barely seen / 4 Visible), last 28 days, sorted invisible first and then oldest first.
- Both pages moved to the front. **"Site health and publish log" is hidden in view mode** (not deleted), because page 1 replaces it.

Second pass, same day:

- **Page "3 · Where can we win search?"** (source "SC - URL impression (pages)", last 28 days, canvas 1200 × 1800):
  - **Top table:** every page except the homepage (filter "SC posts only (exclude homepage)"), with Average Position, Impressions, `Opportunity`, Url Clicks, URL CTR, a previous-period comparison, and sorting by impressions. The position Δ arrows use Looker's default colours, so a green arrow on position means it got *worse*; the page note says so.
  - **Middle table (striking distance):** Query and page; filters "SC non-brand (exclude brand queries)" and "Striking distance (position 8-20, 20+ impressions)".
  - **Bottom table (cannibalisation):** Query, chart field `Our pages showing` = `COUNT_DISTINCT(page_path)` and Impressions, non-brand, sorted by pages descending. The sort chip shows "New Field", a Looker label quirk; the sort itself works.
- **`Opportunity` now saves**, as a data-source field on the SC URL source. The fix was to drop `SUM()`: the Search Console metrics are already aggregated, so `Impressions`, `Average Position` and `URL CTR` mix freely. Labels are numbered (0 Not enough data / 1 Snippet / 2 Striking distance / 3 Deep / 4 Holding) so they sort.
- **Why the query tables are empty:** once a chart uses `Query` or `Query type`, Search Console drops anonymised queries, and on this site nearly all non-brand impressions are anonymised. Brand searches also land on post pages (e.g. "wealthprimer" → `/2026/08/28/ebitda-margin/`), not only on the homepage. So the top table is "all impressions on posts", not "non-brand".
- **Old-page fixes:**
  - "Series nav clicks" filter value set to `series_nav_click`.
  - Search queries: `Low CTR flag` = `CASE WHEN Impressions < 100 THEN "Not enough data" WHEN Average Position <= 10 AND Site CTR < 0.01 THEN "Fix title" ELSE "OK" END`, so the brand query no longer shows red "Fix title" (finding 2.6).
  - Landing pages: sorted by Impressions instead of all-zero Url Clicks (2.13).

Still open:

- **Owner, GA4 Admin:** unmark `scroll_depth` as a key event and add `calculator_complete` as one. (`percent` turned out to be registered already, and enhanced-measurement Scrolls is on: the built-in `scroll` event fires.) Original item: register `percent` as an event-scoped custom dimension, unmark `scroll_depth` as a key event, and check enhanced-measurement Scrolls (2.3, 2.9, 2.11). Until then, "Key events" on Overview is scroll noise and the "Deep reads 75-90" filter can't be fixed.
- Pages 4–7 of the spec. Page 4 has its read funnel (third pass, below); its scorecards, table and two bar charts are still to build.
- Old pages: 2.1/2.2 (scorecard comparisons and position), 2.12, 2.14 (GA4 side of the landing-page blend is all channels), 2.17/2.18 (source column and "likely real" segment), and 2.22. "Organic and query opportunities" overlaps page 3; hide it once page 3 is trusted.
- No scatter chart and no rising/falling top-10 split on page 3 yet. The top table's Δ columns cover rising and falling for now.

### Third pass (7 Dec 2026): page 4 read funnel

- **New page "4 · What do readers do?"**, placed after page 3.
- **New data-source field `Funnel step`** on the GA4 source:
  `CASE WHEN Event name = "page_view" THEN "1 Viewed a page" WHEN Event name = "scroll_depth" AND Scroll depth percent = "25" THEN "2 Scrolled 25%" … "100" THEN "5 Scrolled 100%" WHEN Event name = "internal_click" THEN "6 Clicked to another page" END`.
  Every other event is null.
- **Bar chart on that page:**
  - dimension `Funnel step`, metric Event count, sorted by step ascending, data labels on;
  - new chart filter "Read funnel steps only" (Exclude `Funnel step` Is Null);
  - report default date range.
- **Note above the chart** explains that the bars count events, and that 75% ÷ views is the read-through rate. It also says not to draw conclusions below about 100 views.
- **First reading, last 28 days:** 23 views; 16 reached 25%, 14 reached 50%, 9 reached 75%, 7 reached 100%. That makes the read-through rate 9 ÷ 23 ≈ 39%.
- **No internal_click bar yet:** none fired in the period.
- **Still to build on page 4:**
  - the read-through and click-on scorecards;
  - posts by read-through;
  - internal_click by `link_location`;
  - views by series.
- **The old "Content and funnel" page** still has the summed `scroll_depth` funnel (2.9). Hide or delete it once page 4 is trusted.
