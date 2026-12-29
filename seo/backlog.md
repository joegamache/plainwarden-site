# SEO backlog

Pick the highest item not yet done. Mark items `[x]` with the PR link when merged. Add new ideas at the bottom with the search intent and the evidence (Search Console query, competitor gap, customer question).

## Articles (`/learn/`)
- [x] IRS Publication 5708 explained: what the sample WISP covers and what it leaves to you (#1)
- [x] PTIN renewal and the WISP question: what preparers are confirming (start from Form W-12, Rev. October 2026, line 11) (#4)
- [x] Do I need a WISP if I work from home? (solo and home-office preparers) (#9)
- [x] WISP template vs. a plan built from your answers: what auditors and insurers look for (#14)
- [x] What to do if your tax practice has a data breach: first 48 hours (IRS Stakeholder Liaison, FTC 500-consumer notice, state notice) (#18)
- [x] Section 7216 consent for tax preparers: when you need it and what it must say (overview; refer to adviser) (#22)
- [ ] Multi-factor authentication for tax software: why the IRS and FTC require it
- [ ] Security training for tax office staff: what to cover each year
- [ ] Vendor oversight for small tax firms: reviewing your tax software, email and IT providers
- [ ] Record retention for tax preparers: how long to keep returns, workpapers and Form 8879
- [ ] Using AI tools in a tax practice without exposing client data
- [ ] FTC Safeguards Rule: the fewer-than-5,000-consumers exemption explained
- [x] IRS Publication 4557 explained, and how it differs from 5708. Evidence: three 4557 queries, 20 impressions at positions 79–86, no page covered it (Search Console snapshot 2026-12-16). (#25)
- [ ] Broker wire fraud policy: what a small brokerage's written policy should include, linking to /real-estate-cybersecurity-policy. Do only if a newer snapshot still shows broker queries (Dec 14: "wire fraud" broker, 5 impressions, position 9.4). Owner request 2026-12-16.

## Existing pages to rework
- [x] "Do tax preparers need a WISP?": add "WISP" and "data security plan" to title, H1 and intro. Evidence: most-shown page (255 impressions) at position ~73; top query "data security plan for tax preparers" (54 impressions, position 82). (#25)

## Guides (`/guides/`) to deepen
- [ ] Add "common mistakes" sections to the top 5 guides by impressions
- [x] Titles, descriptions and intros for pages near page one: /guides/vendor-security (position 6.5, 30 impressions, 0 clicks), /guides/updates-antimalware (11.8), /learn/tax-practice-data-breach-first-48-hours (12.0). Evidence: Search Console snapshot 2026-12-16. (#27)
- [ ] Kit pages: titles, descriptions and intros matched to "template" and "questionnaire" searches on /vendor-security-questionnaire (187 impressions, position 55) and /ransomware-tabletop-exercise (61 impressions, position 38). Evidence: Search Console snapshot 2026-12-23. (PR open 2026-12-28)
- [ ] Add product-neutral screenshots or step tables where search queries show demand

## Technical / site
- [ ] Free "WISP readiness check" (5-minute self-assessment, scores the firm, links to start a plan) — propose design to the owner first. Note: the owner shipped a free email/website security check (/security-check, #16, #17); a WISP self-assessment would be separate.
- [ ] Glossary page (WISP, Qualified Individual, PTIN, EFIN, GLBA, Safeguards Rule, §7216)
- [x] FTC Safeguards article: add that §314.6 excepts only the written part of the risk assessment, so firms under 5,000 consumers still assess risks under §314.4(b). Evidence: 16 CFR 314.4(b), 314.6; already clarified in "Do tax preparers need a WISP?" (2026-11-02). (Done in the 2026-12-07 monthly refresh, #18)
- [ ] Guides: JSON-LD `dateModified` is still fixed at 2026-10-31. Give guides a real reviewed date when one is next refreshed. Evidence: `build/seo.py`. Partly done 2026-12-21: `GUIDE_UPDATED` in `build/guides.py` now sets the date for vendor-security and updates-antimalware; add other guides there when they are reviewed.

## Outreach (drafts only; the owner sends)
- [ ] Pitch: guest article for a state NATP/NAEA chapter newsletter (drafted 2026-11-02: `seo/outreach/2026-11-chapter-newsletter-guest-article.md`; owner to send)
- [ ] Pitch: tax-pro podcast appearance on security planning before filing season (drafted 2026-12-07: `seo/outreach/2026-12-podcast-filing-season-security.md`; owner to send)
- [ ] Pitch: IT providers serving CPA firms (partner/referral)
