# Gaps review: source, Search Console, GA4, Looker Studio (7 December 2026)

What was checked, and how:

- **Blog source:** `main` at `40e4186`, built as the live site sees it (173 posts, 209 pages), plus `audit_site.py`. Live site checked with `curl`.
- **Search Console:** read in the owner's Chrome, property `sc-domain:wealthprimer.in`:
  - Performance;
  - Page indexing;
  - Sitemaps;
  - Crawl stats (last updated 5 Dec);
  - Core Web Vitals;
  - Manual actions;
  - URL Inspection on three posts.
- **GA4:** property 557229363, read in Chrome:
  - Events;
  - Custom definitions;
  - Data retention;
  - Search Console link;
  - Traffic acquisition for the last 28 days.
- **Looker Studio:** checked against the open list in `_review/dashboard/looker-studio-review-2026-12-07.md`.

## The short version

The site is technically clean. Google has simply stopped paying attention to it.

- **Crawling has nearly stopped.** It fell to almost nothing in late November and early December.
- **The sitemap is stale for Google.** It was last read on 21 November.
- **New posts aren't being found.** The post published on 4 December is "unknown to Google".
- **Pages crawled in October haven't been revisited.** That includes pages whose indexing was requested on 21 November.
- **Indexing hasn't moved.** It's 49 indexed against 156 not indexed, the same as on 30 November.

Nothing in the source explains this, and the source audit found no errors or warnings. The likely causes are site-level:

- the unfinished domain move, filed today;
- a new YMYL (Your Money or Your Life) domain publishing 101 posts in one month.

The gaps that matter most are about getting Google, and Bing, to come back. The pages themselves don't need repair.

GA4 and Looker Studio are mostly set up correctly. With 23 sessions in 28 days, though, no behaviour metric is yet worth acting on.

## P0: discovery and indexing

| # | Gap | Evidence | Fix | Who |
|---|---|---|---|---|
| 1 | **Google hasn't re-read the sitemap since 21 Nov** | Sitemaps report shows last read 21 Nov 2026 with 179 URLs, but the live `sitemap.xml` has 205. URL Inspection on *effective tax rate* (published 4 Dec) says "URL is unknown to Google". On *trend lines* it says "Sitemaps: Temporary processing error". | Resubmit `https://wealthprimer.in/sitemap.xml` in Search Console. Also submit `https://wealthprimer.in/feed.xml` as a second sitemap; Google reads RSS/Atom as a sitemap and it lists the newest posts. Then check Last read after a few days. | Owner (or Claude in Chrome with OK) |
| 2 | **Crawl demand has collapsed** | Crawl stats over 90 days: 1,491 requests, but recent days run near 0–20. 56% of requests are images and only 32% are HTML. *Trend lines* was last crawled 12 Oct, despite the 21 Nov indexing request. *GNPA* was re-crawled on 21 Nov after its request and still isn't indexed. | Indexing requests alone don't move it, so treat it as a site-level trust signal. Finish the domain move (done today: Change of Address and one-hop forwarding). Then see gap 3. | Wait and watch |
| 3 | **Publishing still outpaces indexing** | Posts live by month: Aug 7, Sep 38, Oct 101, Nov 20, Dec 7 so far. 156 of 205 known URLs are not indexed. D6 (2–3 posts a week) said to revisit if the indexed share doesn't rise, and it hasn't. | Decide whether to pause scheduled posts until indexed pages rise for two consecutive checks, or to slow to one a week. Scheduled posts aren't lost; re-dating is a front-matter change. | Owner decision |
| 4 | **No Bing Webmaster Tools and no IndexNow** | No `msvalidate` tag, `BingSiteAuth.xml` or IndexNow key in the source. GA4 shows **11 Organic Search sessions** in the last 28 days, while Google shows **0 clicks**, so other engines already send all of the organic traffic. | Verify the site in Bing Webmaster Tools; it can import from Search Console in one step. Submit the sitemap there. Add IndexNow: a key file plus a ping from the Pages workflow on deploy. Bing, Yandex, Seznam and Naver are told about new URLs within minutes, independent of Google. | Owner (Bing sign-in); Claude for the IndexNow PR |

## P1: on-page signals (source)

| # | Gap | Evidence | Fix |
|---|---|---|---|
| 5 | **Few posts answer the question up top** | 4 of 173 live posts open with an "In short" answer (7 once PR #76 merges). Median post length is about 1,590 words, so the answer is often several paragraphs down. | Keep working the IMPROVE queue, pages with past impressions first, about five posts per small PR. This is a quality signal, not a guaranteed fix. |
| 6 | **The homepage and feed expose few posts** | The homepage links 4 posts directly; it relies on guides and hubs. `feed.xml` carries only 10 entries. | Raise `feed.xml` to the most recent 30–50 posts (jekyll-feed `posts_limit` in `_config.yml`; the default is 10) so feed-as-sitemap (gap 1) covers more. The homepage is fine as a guide-led page. |
| 7 | **Weakly linked recent posts** | Fewest post-to-post link instances: *effective tax rate* (2), *meet Desi Bites Foods* (3), and *ELSS*, *inflation and real returns*, *Budget day*, *insurance as risk transfer*, *relative strength*, *REITs and InvITs* (4 each). | Add one in-body link to each from a related, already-indexed post. Indexed pages are the ones Google re-crawls, so links from them carry discovery. |
| 8 | **No local Lighthouse run** | The skill's runner needs a Chromium path on this Mac. Core Web Vitals has "not enough usage data" for mobile and desktop. | Low priority. Run with `CHROME_PATH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"` when convenient. |

Clean, no action:

- **Audit:** 0 errors and 0 warnings. Titles, descriptions, canonicals, headings, image dimensions, orphans and JSON-LD are all fine.
- **Structured data:** all 173 posts carry BlogPosting, BreadcrumbList and Person markup, with `dateModified`.
- **Redirects:** `http://`, `www` and old dummynotes.com URLs all reach `https://wealthprimer.in` in one 301. `robots.txt` allows everything, unknown URLs return a real 404, and the GA4 tag is live.
- **Search Console:** no manual actions. Change of Address is active (banner: "1 of your other sites is moving to this site").

## GA4

| # | Gap | Evidence | Fix |
|---|---|---|---|
| 9 | **Key events count scrolling, not outcomes** | Key events are `scroll_depth`, `outbound_click`, `series_nav_click` and `purchase` (the default). The last 7 days show 13 key events from 7 sessions, nearly all scroll. `calculator_complete` isn't a key event. | Unstar `scroll_depth`. Add `calculator_complete` as a key event (Admin → Events → Create key event, since it hasn't fired in the last 28 days). Keep `outbound_click`. |
| 10 | **Correction: `percent` is already registered** | Custom definitions list "Scroll depth percent" (`percent`, event scope), created 25 Oct 2026. The dashboard spec (2.9, 2.11, and the "Still open" list) says it isn't. | Drop that owner action. The read funnel (page_view → 25 → 50 → 75 → 100 → internal_click) can be built in Looker now. |
| 11 | **Enhanced-measurement Scrolls is on** | GA4 receives the built-in `scroll` event (90%) alongside the site's `scroll_depth`. | Use only `scroll_depth` with `percent` = 75 for deep reads. Optionally turn off enhanced-measurement Scrolls to remove the duplicate. |
| 12 | **Too little traffic for behaviour metrics** | 23 sessions in the last 28 days: Organic Search 11, Direct 10, AI Assistant 1, Unassigned 1. `internal_click`, `outbound_click`, `series_nav_click` and `calculator_complete` fired 0 times. `calculator_click` did fire and the tracking code is on the live pages, so this is volume, not a bug. | No change. Treat funnel and click metrics as not decision-grade until about 100 sessions a month. |

Fine:

- Data retention is 14 months.
- GA4 is linked to the `wealthprimer.in` Search Console Domain property (since 3 Oct).
- The internal-traffic switch is in the site code.

## Looker Studio

| # | Gap | Fix |
|---|---|---|
| 13 | **Pages 4–7 of the spec aren't built.** The old-page fixes 2.1/2.2, 2.12, 2.14, 2.17/2.18 and 2.22 are still open. | Given gap 12, build only what helps the indexing question. On page 1 or 2, add: indexed share (49 of 205), sitemap last read, and crawl requests per week (from a monthly hand entry in the Sheets log, since Looker has no connector for them). Then add the read funnel (gap 10). Defer the rest until traffic is real. |
| 14 | **The query-level tables on page 3 are empty by design** | Anonymised queries vanish once a chart uses `Query`; noted in the spec. They will fill as impressions return; no change. |
| 15 | **No Bing data** | After gap 4, export Bing performance monthly into the Sheets log and add one Bing scorecard, so non-Google organic traffic is visible beside Google's. |
| 16 | **The spec's "Still open" list is stale on `percent`** | Update the spec when acting on gap 10. |

## Suggested order

1. ~~Resubmit the sitemap and add the feed as a sitemap (gap 1).~~ **Done 7 Dec 2026** with the owner's approval: `sitemap.xml` was read the same day (Success, 206 discovered pages, up from 179), and `feed.xml` was added as an Atom sitemap (Success, 11 pages).
2. Bing Webmaster Tools plus IndexNow (gap 4).
3. Decide on publishing pace (gap 3).
4. Fix the GA4 key events (gap 9).
5. Raise the feed limit and add the missing internal links (gaps 6 and 7). One small PR.
6. Continue the IMPROVE batches (gap 5).
7. Re-check around 14 December 2026: sitemap last read, crawl requests, indexed count, and `site:dummynotes.com`.
