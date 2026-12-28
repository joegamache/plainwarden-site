# SEO weekly log

Newest first. One entry per run: date, Search Console highlights (clicks, impressions, top queries, new pages indexed), what was proposed (PR link), what's next.

## 2026-12-28 — weekly run
- Search Console: not reachable directly (no browser tools on this scheduled cloud run). Used the snapshot in the project doc "plainwarden-seo-priorities" (read 2026-12-23, data through 2026-12-21). Numbers relied on, last 28 days: /vendor-security-questionnaire 187 impressions, 0 clicks, position 55.1; /ransomware-tabletop-exercise 61 impressions, position 38.1. Queries: vendor questionnaire 17, 31.6; vendor questionnaire template 17, 39.4; security questionnaire for vendors 16, 43.8; cyber security questionnaire for vendors 15, 33.1; vendor security assessment questionnaire template 13, 54.7; vendor security questionnaire 33, 85.9; ransomware tabletop exercise 32, 38.7; ransomware tabletop exercise template 8, 6.5; ransomware tabletop exercise examples 7, 46.9. Week of Dec 15–21: 271 impressions, 0 clicks, average position 48.1.
- Open PRs: none. Last SEO PR #27 was merged, so new work went ahead. Not the first run of the month, so no monthly refresh or outreach draft.
- Technical check (priority a): the snapshot's indexing report (2026-12-17) lists only expected exclusions (old .html alternates, noindex legal pages, redirects, /learn/ discovered). No fix needed.
- Queue: item 1 done (#27). Task: item 2, kit pages. Item 3 (broker wire fraud article) stays deferred: no broker queries in Dec 15–21.
  - /vendor-security-questionnaire: title tag now "Vendor Security Questionnaire Template with Scoring Sheet"; new meta description (148 characters) leading with "vendor security questionnaire template"; lead now says up front it is a ready-to-use template with 25 questions and an Excel scoring sheet; new short section "What the questionnaire asks vendors" lists the six sections already named in the FAQ; links to /guides/vendor-security for the how-to, so the guide stays the how-to and this page the template. H1 unchanged.
  - /ransomware-tabletop-exercise: title tag and H1 now "Ransomware tabletop exercise template for small businesses"; new meta description (151 characters) with "template" and "example scenario"; lead names the example scenario, script and inject cards; "The scenario" heading now "The example scenario: ransomware late on a Friday"; new link to the free /guides/tabletop guide.
  - Prices, licenses, Payhip links and the disclaimer note unchanged. No new regulatory claims; every product statement repeats what the page already said.
- Backlog: marked the near-page-one item done (#27); added the kit-page item (PR open).
- Checks: build OK, check_seo.py PASS (41 pages / 36 sitemap URLs), canonical and JSON-LD present, sitemap entries present, no horizontal scroll at 390px on both pages.
- Next: if the next snapshot shows broker queries again, the broker wire fraud article; otherwise "Multi-factor authentication for tax software". First run of January: monthly refresh and outreach draft (IT providers serving CPA firms).

## 2026-12-21 — weekly run
- Search Console: not reachable directly (no browser tools on this scheduled cloud run). Used the snapshot in the project doc "plainwarden-seo-priorities" (read 2026-12-16, data through 2026-12-14; no newer snapshot yet). Numbers relied on: /guides/vendor-security position 6.5, 30 impressions, 0 clicks; /guides/updates-antimalware position 11.8, 10 impressions; /learn/tax-practice-data-breach-first-48-hours position 12.0, 5 impressions. Since launch: 601 impressions, 3 clicks, 31 pages indexed, 10 not.
- Open PRs: none. Last SEO PR #25 (WISP rework + Pub 4557 article) was merged, so new work went ahead. Not the first run of the month, so no monthly refresh or outreach draft.
- Technical check (priority a): canonicals and sitemap use clean URLs; the 41 impressions on the old /learn/do-tax-preparers-need-a-wisp.html address look like pre-November leftovers, not a current problem. No indexing detail was available for the 10 unindexed pages.
- Task: priority queue item 1, titles, descriptions and intros on the three pages nearest page one.
  - /guides/vendor-security: title tag now "How to check a vendor's security: steps for small firms" (was "Check a vendor's security"); new meta description and lead; "why it matters" now names the three 16 CFR 314.4(f) duties; a short note links to /vendor-security-questionnaire, so the guide stays the how-to and the questionnaire stays the template. H1 unchanged.
  - /guides/updates-antimalware: title tag now "Software updates and anti-malware for a small tax office"; new meta description and lead; adds the Pub 4557 anti-malware recommendation and the Windows 10 end-of-support example. H1 unchanged.
  - /learn/tax-practice-data-breach-first-48-hours: new meta description (152 characters, names the Stakeholder Liaison) and a "short version" paragraph that answers the question first; title kept. Updated date 2026-12-21.
- Technical: guides can now carry their own reviewed date (`GUIDE_UPDATED`), used in the footer and JSON-LD dateModified; set for the two edited guides.
- Sources checked today: eCFR 16 CFR 314.4(f) and (j); IRS Publication 4557 (Rev. 6-2024); IRS "Data theft information for tax professionals" (last reviewed Nov. 30, 2026); Microsoft "Windows 10 Extended Security Updates" page.
- Backlog: marked the Pub 4557 article and the WISP rework done (#25).
- Checks: build OK, check_seo.py PASS (41 pages / 36 sitemap URLs), canonical and JSON-LD present, sitemap entries present, no horizontal scroll at 390px on the three pages and the guides index.
- Next: queue item 2 (broker wire fraud article) only if the next snapshot still shows broker queries; otherwise "Multi-factor authentication for tax software". First run of January: monthly refresh and outreach draft (IT providers serving CPA firms).

## 2026-12-16 — owner-requested changes (not a scheduled run)
- Requested by the owner from the Search Console snapshot in the project doc "plainwarden-seo-priorities" (read 2026-12-16, data through 2026-12-14). This run itself still couldn't open Search Console.
- Rework: "Do tax preparers need a written security plan?" → "Do tax preparers need a WISP (data security plan)?" New title, description and intro use both terms; new short section explains that WISP, data security plan and information security program are the same document; H2s now say WISP and data security plan. The anchor text in all 15 guides' related links now reads "Do tax preparers need a WISP?". Target query: "data security plan for tax preparers" / "wisp for tax preparers".
- New article: IRS Publication 4557 explained, and how it differs from 5708 (`/learn/irs-publication-4557-explained.html`). Target query: "irs publication 4557" / "pub 4557" / "publication 4557 vs 5708".
- Sources checked today: Pub 4557 (Rev. 6-2024, on IRS.gov in December 2026), IRS Tax Tip 2024-93 ("Tax professional tips for creating a data security plan", archival), 16 CFR 314.3 (eCFR). Pub 5708 and Form W-12 line 11 facts reuse the Nov 2 and Nov 9 checks.
- Internal links: new article linked from the Pub 5708, FTC Safeguards and "Do tax preparers need a WISP?" articles. Links out to the 5708, PTIN, data breach and FTC articles and six guides.
- Broker wire fraud article: held until a newer snapshot shows broker queries again (added to backlog).
- Backlog: marked Section 7216 done (#22).
- Checks: build OK, check_seo.py PASS (41 pages / 36 sitemap URLs), canonical and JSON-LD present, sitemap entry present, no horizontal scroll at 390px on both articles, the Learn index and a guide.

## 2026-12-14 — weekly run
- Search Console: not reachable (no browser tools on this scheduled cloud run), so no clicks, impressions or indexing data. Worked from the backlog.
- Open PRs: none. Last SEO PR #18 (data breach article + FTC refresh) was merged 2026-12-07, so new work went ahead. #20 and #21 (kits pages) are not SEO-agent PRs. Not the first run of the month, so no monthly refresh or outreach draft.
- New article: Section 7216 consent for tax preparers: when you need it (`/learn/section-7216-consent-for-tax-preparers.html`). Target query: "section 7216 consent" / "7216 consent form requirements" / "tax preparer client consent disclose".
- Scope kept to an overview: who's covered, common no-consent exceptions (301.7216-2(c), (d), (h), (k), (m), (n)), common consent situations, consent mechanics (301.7216-3), Form 1040 format (Rev. Proc. 2013-14) and penalties (7216, 6713). Every section points to the adviser; no sample consent wording is reproduced, and the article tells readers to use the Rev. Proc. 2013-14 statements word for word.
- Sources checked today: 26 U.S.C. 7216 and 6713, Treas. Reg. 301.7216-1, -2 and -3 (Cornell LII text), Rev. Proc. 2013-14 (IRB 2013-3 on irs.gov). The IRS Section 7216 FAQ page is marked historical and no longer updated (reviewed June 28, 2026), so the article cites the statute and regulations instead.
- Internal links: inbound from the WISP checklist (its §7216 item). Outbound to the Safeguards Rule and checklist articles and the section-7216, vendor security, retention and AI tools guides.
- Backlog: marked the data breach article and the FTC risk-assessment item done (#18).
- Checks: build OK, check_seo.py PASS (40 pages / 35 sitemap URLs), canonical and JSON-LD present, sitemap entry present, no horizontal scroll at 390px on the new article and the checklist.
- Next: "Multi-factor authentication for tax software". First run of January: monthly refresh and outreach draft (IT providers serving CPA firms). Read Search Console first if reachable.

## 2026-12-07 — weekly run (first run of December)
- Search Console: not reachable (no browser tools on this scheduled cloud run), so no clicks, impressions or indexing data. Worked from the backlog.
- Open PRs: none. Last SEO PR #14 (WISP template article) was merged 2026-11-30, so new work went ahead. No run is logged for 2026-11-30.
- New article: Tax practice data breach: what to do in the first 48 hours (`/learn/tax-practice-data-breach-first-48-hours.html`). Target query: "tax preparer data breach what to do" / "tax practice data breach" / "irs stakeholder liaison data breach".
- Sources checked today: IRS "Data breach and tax professionals" (reviewed Dec. 2, 2026), IRS "Data theft information for tax professionals" (reviewed Nov. 30, 2026), Tax Tips 2023-106 and 2026-49, 16 CFR 314.2, 314.4(h) and (j), 314.6, FTC "Data Breach Response: A Guide for Business". The "48 hours" is a practical frame, not a legal deadline; the article says so implicitly by citing only the IRS "speed is critical" and the FTC 30-day rule.
- Monthly refresh: FTC Safeguards article. Risk-assessment item now says every firm assesses risks and only the written criteria are excepted (closes that backlog item); incident response plan and yearly report marked as excepted under 5,000; breach section adds the discovery rule, the access-presumption and that 314.6 doesn't cover the FTC notice; meta description cut to 144 characters (was 165). Links added to the new article and the template article.
- Accuracy fix: the tabletop guide said the rule "requires a written incident response plan" for everyone; now says 5,000 or more consumers, and that the IRS recommends a data theft response plan for every practice.
- Internal links: check_seo.py found no broken links. New article gets inbound links from the FTC and Pub 5708 articles; links out to the FTC, Pub 5708 articles and the two-step login, sign-in alerts, EFIN, encryption, backups and tabletop guides.
- Outreach draft: `seo/outreach/2026-12-podcast-filing-season-security.md` (the owner sends).
- Backlog: marked the template article done (#14).
- Checks: build OK, check_seo.py PASS (34 pages / 29 sitemap URLs), canonical and JSON-LD present, sitemap entry present, no horizontal scroll at 390px on the new article, FTC article and tabletop guide.
- Next: "Section 7216 consent for tax preparers". Read Search Console first if reachable.

## 2026-11-23 — weekly run
- Search Console: not reachable (no browser tools on this scheduled cloud run), so no clicks, impressions or indexing data. Worked from the backlog.
- Open PRs: #13 (partner program) is not an SEO PR; last SEO PR #9 was merged, so new work went ahead. Not the first run of the month, so no monthly refresh or outreach draft.
- New article: WISP template vs. a plan built from your answers (`/learn/wisp-template-vs-plan-from-your-answers.html`). Target query: "wisp template" / "wisp template vs" / "irs wisp template tax preparer".
- Neutral comparison: presents the free IRS Publication 5708 sample as a good option; insurer section stays general ("what insurers ask varies; ask your broker") because no primary source covers insurer requirements.
- Inbound links added from "Do tax preparers need a WISP?" (its template paragraph) and "IRS Publication 5708 explained" (its closing paragraph). Outbound links to the Safeguards Rule, Pub 5708, checklist and home-office articles and the tabletop, two-step login, encryption and vendor guides.
- Backlog: marked the home-office article done (#9).
- Checks: build OK, check_seo.py PASS (30 pages / 26 sitemap URLs), canonical and JSON-LD present, sitemap entry present, no horizontal scroll at 390px.
- Next: "What to do if your tax practice has a data breach: first 48 hours". Read Search Console first if reachable.

## 2026-11-16 — weekly run
- Search Console: not reachable (no browser tools on this scheduled cloud run), so no clicks, impressions or indexing data. Worked from the backlog.
- Open PRs: none, so new work went ahead. Not the first run of the month, so no monthly refresh or outreach draft.
- New article: Do I need a WISP if I work from home? (`/learn/wisp-for-home-based-tax-preparers.html`). Target query: "wisp work from home" / "home based tax preparer wisp" / "solo tax preparer wisp".
- Inbound link added from "Do tax preparers need a WISP?" (its solo/home sentence). Outbound links to the Safeguards Rule, Pub 5708, checklist and PTIN articles and eight guides (encryption, two-step login, Wi-Fi, updates, retention, backups, vendors, access, tabletop).
- Backlog: marked the Pub 5708 (#1) and PTIN (#4) articles done.
- Checks: build OK, check_seo.py PASS (29 pages / 25 sitemap URLs), canonical and JSON-LD present, sitemap entry present, no horizontal scroll at 390px.
- Next: "WISP template vs. a plan built from your answers". Read Search Console first if reachable.

## 2026-11-09 — requested technical, intent and conversion audit
- Existing project retained; production crawl found 24/24 sitemap pages returning 200, working HTTPS/apex redirects and a genuine 404.
- Search Console: unauthenticated landing page only; no verified clicks, impressions, indexing or Core Web Vitals. PageSpeed API returned quota exhaustion (429).
- Proposed: clean canonical/OG/schema/internal/sitemap URLs; remove duplicate social metadata; clearer homepage WISP title/H1 and hub titles; article/guide start/pricing links; real article updated dates; primary source links and precise small-firm/consent wording; one sample-page H1; font preconnects.
- Target intents: WISP for tax preparers, WISP checklist, FTC Safeguards Rule and the fewer-than-5,000-consumers exception.
- Validation: build and build/check_seo.py pass (28 HTML pages / 24 indexable URLs); 390px browser checks pass on homepage, FTC article and sample. Tally entry opens; no forms/payments submitted.
- GitHub connector/direct Git upload were unavailable. Owner signed into the browser; uploaded through GitHub website on a review branch. Updated against main after PR #6 merged and rebuilt to preserve its thank-you-page instructions.
- Full findings and fact-check sources: seo/audit-2026-11-09.md. Netlify configuration, prices, checkout/form destinations, legal source text and tracking unchanged. Owner review/merge required by repository workflow.

## 2026-11-09 — weekly run
- Search Console: not reachable (no browser tools on this scheduled cloud run), so no clicks, impressions or indexing data. Worked from the backlog.
- Open PRs: only #3 (Terms Revision 3, held for attorney), not an SEO PR, so new work went ahead.
- New article: PTIN renewal and the WISP question (`/learn/ptin-renewal-wisp-question.html`). Target query: "ptin renewal wisp" / "form w-12 line 11". Timed for 2027 PTIN renewal season (IR-2026-130, Nov. 4, 2026).
- Inbound link added from "Do tax preparers need a WISP?" (its Form W-12 line 11 mention). Outbound links to the Safeguards Rule, Pub 5708 and checklist articles and the two-step login, vendor security and tabletop guides.
- Checks: build OK, canonical and JSON-LD present, sitemap entry present, no broken relative links, no horizontal scroll at 390px.
- Next: "Do I need a WISP if I work from home?". Read Search Console first if reachable.

## 2026-11-02 — first weekly run (first run of November)
- Search Console: not reachable (no browser tools on this scheduled cloud run), so no clicks, impressions or indexing data. Worked from the backlog.
- New article: IRS Publication 5708 explained (`/learn/irs-publication-5708-explained.html`). Target query: "irs publication 5708" / "pub 5708 wisp".
- Monthly refresh: "Do tax preparers need a WISP?" Added Form W-12 line 11 and IR-2026-92, tightened §314.6 wording and the FTC deadline, replaced an unsourced "usually the owner".
- Internal links: no broken links. The FTC Safeguards article had one inbound link (the Learn index), so it now gets links from the refreshed page and the new article.
- Technical fix: article JSON-LD dates were fixed at 2026-10-31; they now come from each article's META header.
- Outreach draft: `seo/outreach/2026-11-chapter-newsletter-guest-article.md` (the owner sends).
- PR: this pull request.
- Next: "PTIN renewal and the WISP question". Read Search Console first if reachable.

## 2026-10-31 — setup
- Sitemap submitted to Search Console; indexing requested for home, sample plan and "Do tax preparers need a WISP?".
- 3 articles, 15 guides, sample plan live. Structured data, canonical and Open Graph tags added.
