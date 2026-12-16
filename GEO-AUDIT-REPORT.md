# SEO and AI-search readiness audit — Afaf Loudini

## Remediation update — 16 December 2026

The findings and scores below are the **baseline audit before remediation**. Source line links in that baseline describe the earlier template; the template has since changed. The baseline score has not been reassigned or presented as a measured ranking improvement.

Implemented locally after the audit:

- Replaced deprecated ProfessionalService with LocalBusiness, retaining the cabinet identifier, and added the existing logo, factual description and locality.
- Connected WebSite, Person, cabinet and page entities. Added ContactPage, ProfilePage and six Service entities with valid provider and page references.
- Added descriptive service/location H1s while keeping the original welcoming slogan.
- Expanded service and first-contact explanations, added contextual profile/contact links, and created `afaf-loudini.html` using existing documented background and public source links.
- Added `confidentialite.html` with site ownership/contact and factual hosting/contact-provider information.
- Increased small labels, enlarged text-link targets and matched the navigation script to the responsive breakpoint.
- Generated the six-URL public sitemap from the route list, with explicit per-page editorial dates that remain unchanged on rebuild.
- Extended validation to cover metadata uniqueness, indexing rules, graph references, service anchors and sitemap/schema date consistency.

Validation: seven HTML pages pass the site checker; JavaScript syntax and whitespace checks pass; a second build produces identical HTML and sitemap output. Browser checks covered desktop layout and navigation, profile links, mobile service layout, menu expansion/Escape and privacy-page loading. No horizontal overflow was observed in the tested layouts. Preview screenshots were captured.

Remaining: owner-confirmed exact qualifications, institutions, languages, fees/duration and access details; owned Google/Bing profile verification; Search Console/indexation and real performance measurements; production publication. No unverified credentials, hours, ratings or clinical outcomes were added. Website changes are local and have not been deployed.

---

**Date:** 16 December 2026  
**Website:** https://afafloudini.com/  
**Business:** Local psychology practice, Casablanca Maârif  
**Scope:** Four indexable pages and the custom error page in the local redesign; public HTTP, crawl-policy, sitemap and redirect checks; limited public brand research.

## Executive assessment

The site has a strong technical foundation: readable static HTML, unique page metadata, coherent canonical URLs, consistent contact details, and accessible consultation and contact links. No critical crawling or rendering blocker was found within the checks performed. The main opportunities are to explain the services more fully, make professional qualifications easier to verify, and verify the practice's local search profiles. Structured data needs a modest vocabulary and entity-linking update.

**The redesign is still local.** All four public pages responded successfully but differ from the redesigned files. The public website currently serves the previous design. Publishing is a release prerequisite for the new design, rather than evidence that the existing site is offline or unindexable. No website code, public account, or deployment was changed during this audit.

**Composite GEO readiness: 75/100.** This is an editorial diagnostic based on the rubric below, not a Google SEO score, Lighthouse score, ranking, citation probability or traffic forecast. Technical source readiness is **90/100**; content and expertise readiness is **64/100**. Unknown account and field-performance data were not recorded as failures.

| Category | Assessment | Weight | Weighted contribution |
|---|---:|---:|---:|
| AI citability | 79/100 | 25% | 19.75 |
| Brand authority signals | 73/100 | 20% | 14.6 |
| Content and E-E-A-T | 64/100 | 20% | 12.8 |
| Technical foundations | 90/100 | 15% | 13.5 |
| Structured data | 75/100 | 10% | 7.5 |
| Platform readiness | 70/100 | 10% | 7.0 |
| **Composite** | **75/100** | **100%** | **75.15, rounded to 75** |

The score combines inspected source, limited third-party evidence and public delivery checks. It does not establish how Google or an AI system currently ranks or cites the site.

## Confirmed live-site checks

Public requests used normal certificate verification and followed redirects. Results were captured during this audit; the checks are a snapshot.

| Check | Observed result | Interpretation |
|---|---|---|
| Homepage, services, interventions and contact URLs | All HTTP 200 | Main public pages are reachable |
| Public robots.txt | HTTP 200; wildcard `Allow: /` | No crawler-specific denial in this file |
| Public sitemap.xml | HTTP 200; four canonical public URLs | Discovery file is accessible and matches the local copy |
| HTTP homepage | Ends at HTTPS non-www homepage | HTTPS preference works for this tested URL |
| HTTPS www homepage | Ends at HTTPS non-www homepage | Host preference works for this tested URL |
| `/index.html` | HTTP 200; same HTML as `/`; canonical points to `/` | Duplicate route has a consolidation hint; redirect would be optional |
| A nonexistent URL | HTTP 404 | No soft-404 behavior observed for this probe |
| `/llms.txt` | HTTP 404 | Optional file absent; not a Google SEO blocker |
| Public HTML indexing directives | No meta noindex or X-Robots-Tag found on the four main responses | No indexing prohibition observed in these responses |
| Local/public version comparison | All four HTML files differ | Redesign has not reached these public URLs |

The public host identifies itself as GitHub Pages. No bot-specific firewall challenge test, exhaustive redirect audit or server-log review was performed. A wildcard robots allowance is policy permission; it does not prove every bot can fetch every resource. An initial restricted-environment DNS failure was resolved by the network-enabled check and is not an outage finding.

## Priority findings

### Critical

**None confirmed within the audited scope.** This does not mean indexing, rankings or field performance have been independently certified.

### High — explain services beyond short introductory cards

Six consultations and group formats share a single services page, with roughly one short paragraph per service. The three-step appointment process and FAQs help, but many decisions still require contacting the practice.

Expand the existing sections first: who each format serves, what the first meeting involves, how the next steps are agreed, and practical arrangements for cabinet versus remote sessions. Add contextual links to the profile and contact/access page. Confirm all details with the practitioner. Consider distinct pages for individual, couple and remote consultations only where there is genuinely distinct, useful material; do not create repetitive location or keyword variations.

**Evidence:** [service definitions](/home/rechchkernit/Desktop/psy/scripts/build_site.py:40), [service rendering](/home/rechchkernit/Desktop/psy/scripts/build_site.py:62), [appointment process](/home/rechchkernit/Desktop/psy/scripts/build_site.py:79).

### High — make practitioner expertise more verifiable

The biography names clinical psychology, infant/adolescent psychopathology and ethnopsychoanalysis, but gives little visible detail about qualifications, institutions, professional experience or approach. Readers considering a psychology consultation need more context to judge suitability.

Expand the existing biography or add a practitioner page with owner-confirmed qualifications, institutions, relevant experience, languages and scope of practice. Link corroborating professional or institutional sources near the claims. Do not infer doctoral status from a media headline or add unconfirmed degrees, registration numbers or years in practice. Clear authorship and background support trust, especially for health-related topics. [Google's people-first content guidance](https://developers.google.com/search/docs/fundamentals/creating-helpful-content).

**Evidence:** [current biography](/home/rechchkernit/Desktop/psy/scripts/build_site.py:74), [documented research and factual limits](/home/rechchkernit/Desktop/psy/RESEARCH.md:3).

### High-priority verification — Google Business Profile and Search Console

The site has consistent name, address and telephone information, but the audit did not access an owned Google Business Profile or Search Console property. Their absence is **not** established.

Verify the actual profile, business category, address pin, phone, website, real photos and accurate appointment information. Align owned profiles and relevant practitioner listings. Google identifies relevance, distance and prominence as local-ranking considerations. [Google's local ranking guidance](https://support.google.com/business/answer/7091).

In Search Console, verify the production property, inspect the four canonical URLs, check selected canonicals and indexing reasons, and submit the sitemap. These are the next steps for determining actual indexation; a search-engine `site:` query alone cannot establish complete coverage.

### Medium — update the cabinet's structured-data type

Every local page contains parseable JSON-LD with Person, ProfessionalService and WebPage nodes. The business already supplies name and address, plus phone, email and image. There is no missing-all-schema problem.

However, Schema.org explicitly deprecates the general `ProfessionalService` type. It still inherits from LocalBusiness, so calling the current site devoid of local-business markup would be incorrect. Replace that type with `LocalBusiness`, preserve the existing `#cabinet` identifier, and keep truthful fields. [Schema.org ProfessionalService definition](https://schema.org/ProfessionalService).

Add the existing logo and a factual cabinet description, and connect page, practitioner and cabinet entities more clearly. An optional WebSite node and ContactPage subtype would improve semantics. No invented opening hours, coordinates, price range, ratings or medical-professional type should be added. Validate complete markup after editing; valid markup does not guarantee a rich result. [Google LocalBusiness documentation](https://developers.google.com/search/docs/appearance/structured-data/local-business), [structured-data policies](https://developers.google.com/search/docs/appearance/structured-data/sd-policies).

**Evidence:** [shared graph generator](/home/rechchkernit/Desktop/psy/scripts/build_site.py:95).

### Medium — publish useful original resources and practical details

The interventions page is a media/events archive, with concise descriptions and external links. It is useful evidence of public work; it is not a substantial collection of original onsite guidance. The correctly dated 2023 material should remain an archive rather than be relabeled as new.

If educational discovery is a goal, start with a practitioner-authored or reviewed explanation of a first consultation, then couple-session expectations or preparing for a remote appointment. Use genuine author/review dates and appropriate clinical sources. Preserve the media references. Add confirmed access details, languages and optional pricing/duration information where the practitioner wishes to publish them.

Add clear ownership/contact and privacy information appropriate to the actual map and contact providers. This is a visitor-transparency recommendation, not a jurisdiction-specific legal compliance determination.

**Evidence:** [media archive](/home/rechchkernit/Desktop/psy/scripts/build_site.py:81), [contact page and map](/home/rechchkernit/Desktop/psy/scripts/build_site.py:83), [footer](/home/rechchkernit/Desktop/psy/scripts/build_site.py:35).

### Medium at release — keep sitemap dates accurate

All four lastmod dates are 7 November 2026. They match the current public sitemap, but meaningful local content and link changes were made in this redesign. Review dates when those changes are published; preserve each page's actual significant-update date. The build currently regenerates HTML without maintaining sitemap dates. Google uses lastmod when it is consistently accurate and ignores sitemap priority values. [Google sitemap guidance](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap).

**Evidence:** [sitemap](/home/rechchkernit/Desktop/psy/sitemap.xml:5), [HTML generation loop](/home/rechchkernit/Desktop/psy/scripts/build_site.py:93).

### Low — sharpen main headings and refine small text

The main titles are welcoming but broad. Role and location already appear in title tags, eyebrow labels and body text, so the site is not missing its subject. A more descriptive main heading can help visitors understand the page immediately. Google's title-link systems also consider main headings and other prominent text. [Google title-link guidance](https://developers.google.com/search/docs/appearance/title-link).

Possible copy direction:

- Homepage: “Afaf Loudini, psychologue clinicienne à Casablanca Maârif”, retaining the welcoming slogan nearby.
- Services: “Consultations et accompagnements psychologiques à Casablanca”.
- Contact: “Le cabinet d’Afaf Loudini à Casablanca Maârif”.

Increase very small supporting mobile labels and improve compact link spacing. The body text is 16px and the earlier desktop, tablet and phone checks found no horizontal overflow. Responsive image variants are optional after performance measurement; current images are already WebP.

## Category deep dives and scoring

### Technical foundations — 90/100

Rubric: static delivery 25/25, metadata 18/20, crawl/sitemap structure 18/20, mobile-source and interaction readiness 12/15, assets 13/15, URL clarity 4/5. The score concerns observable implementation; unknown field metrics were excluded.

Strengths include unique titles/descriptions, one H1 per page, correct production canonicals, French language markup, crawlable links, native FAQs, image dimensions, lazy below-fold images, a prioritized hero image, social metadata and a custom noindexed error page. Shared CSS is approximately 21.5 KB and JavaScript 1.1 KB before compression; the homepage hero WebP is approximately 41 KB. Small source assets are encouraging but do not prove fast real-user performance.

The existing local validation script passed all five pages for local routes/assets/fragments, H1 uniqueness, image attributes, JSON-LD parsing, canonical/social URLs and sitemap/domain configuration. JavaScript syntax checks also passed during the redesign. Syntax checks do not establish Google rich-result eligibility.

### Content and E-E-A-T — 64/100

Rubric: experience 16/25, expertise 14/25, authority 17/25 and trust 17/25. Named ownership, restrained claims, consistent contacts and real-world references are positives. Detailed expertise and service explanations are the largest gaps. These are editorial judgments, not Google's internal ratings. E-E-A-T is not itself one specific ranking factor. [Google's explanation](https://developers.google.com/search/docs/fundamentals/creating-helpful-content).

### Structured data — 75/100

Rubric: syntax/delivery 25/25, type choice 15/20, local details 18/20, entity linkage 9/20 and page semantics 8/15. No critical JSON syntax or obvious required-name/address issue was found. The most useful changes are the deprecated type replacement and clearer relationships, not a large volume of additional markup.

### AI citability and brand authority

**AI citability: 79/100.** An editorial passage assessment used answer quality (25%), self-containment (20%), structure (20%), factual specificity (20%) and practice-specific information (15%). Each page score averages its five strongest paragraphs, then the four pages are averaged. This is deliberately a measure of the best available factual answer blocks, not the average quality of every sentence or a measured citation rate. Appointment instructions, the precise address and identifiable media records are strongest; practical service detail is weaker.

**Brand authority: 73/100.** Rubric: identity consistency 24/25, independent topical corroboration 21/25, connected profile/source evidence 18/25 and current onsite biography 10/25. This is a bounded source sample, not a backlink-index score.

| Primary source | Evidence found | Limitation |
|---|---|---|
| [L’ODJ interview](https://www.lodj.ma/Seisme-au-Maroc-comprendre-l-impact-psychologique-avec-Dr-Afaf-Loudini_a78071.html) | Retrievable named interview by Basma Berrada, dated 14 September 2023 | Historical coverage; not confirmation of present hours or exact degrees |
| [SUP’RH listening service](https://suprh.com/cellule-decoute-psychologique/) | Indexed institutional extract names the practitioner and professional background | Direct access challenged; corroboration assessed through indexed extracts |
| [Professional LinkedIn profile](https://ma.linkedin.com/in/afaf-loudini-447746131) | Indexed profile identity, Casablanca practice and phone agree with onsite facts | Self-reported profile; direct fetch unavailable |

No Wikipedia or Reddit presence was established or required. No absence penalty or artificial mention campaign is recommended for this practice.

A safe draft answer, using existing site facts, is: “Pour prendre rendez-vous avec Afaf Loudini, psychologue clinicienne à Casablanca Maârif, appelez le +212 610 09 86 45 ou écrivez au cabinet sur WhatsApp. Le créneau est confirmé directement avec Afaf Loudini.” This is an editorial proposal, not a live website change.

### Platform readiness

**70/100**, using crawlable public HTML 25/25, clear official/local identity 21/25, useful original answers 12/25 and expertise/attribution 12/25. Account access, actual ranking and citation counts are excluded.

| Platform | Foundation | Next useful verification or improvement |
|---|---|---|
| Google local / Maps | Consistent name, address and contact details | Owner review of actual Business Profile and precise place link |
| Google AI Overviews / AI Mode | Crawlable pages and clear factual FAQs | Check Search Console coverage; improve original service explanations |
| ChatGPT web search | Official identity and location source | Improve verifiable biography; actual citation/search-crawler access remains untested |
| Perplexity | Readable HTML and no robots-specific exclusion | Provide useful, attributed answers; investigate bot access only if evidence shows a problem |
| Gemini | Local identity, images and referenced media | Confirm local-business details and add useful text context |
| Bing / Copilot | Static pages, sitemap and professional links | Review Bing Webmaster Tools and any existing Bing Places profile with owner access |

No platform is assigned an invented ranking or separate citation-probability score. A shared improvement in clear service explanations and attribution is more defensible than speculative platform-specific tricks.

### AI crawler policy and llms.txt

The same wildcard robots rule permits Googlebot, Bingbot and named AI crawlers in the file examined; no individual-agent exclusions exist. Actual agent-specific access, training use and search-citation behavior were not tested. Training crawlers and search retrieval have different roles; allowing a training bot is not a prerequisite for a Google Search result.

No llms.txt exists locally or at the tested public path. It can be an optional convenience for consumers that support it, but it is not a priority defect. Google explicitly states that its Search systems ignore llms.txt and require no special AI markup. Traditional crawlability and useful content remain the relevant foundation. [Google's current AI-search guidance](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide).

## Page inventory

Main-word counts exclude shared navigation/footer and include closed FAQ answers and action labels. They describe scope; there is no minimum word-count target. Repeated practical FAQs are not automatically a duplicate-content problem.

| Canonical URL | Title | Main words | Main opportunity |
|---|---|---:|---|
| https://afafloudini.com/ | Afaf Loudini · Psychologue clinicienne à Casablanca | 438 | Expand qualifications and approach |
| https://afafloudini.com/departments.html | Accompagnements · Afaf Loudini, psychologue à Casablanca | 385 | Enrich actual service decisions and contextual links |
| https://afafloudini.com/articles.html | Interventions et médias · Afaf Loudini | 187 | Preserve archive; add separate original resources if useful |
| https://afafloudini.com/localisation.html | Contact et accès au cabinet · Afaf Loudini | 200 | Confirm access details and owned local profile |
| Custom error page | Page introuvable · Afaf Loudini | 29 | Keep noindex and production 404 behavior |

## Quick wins and 30-day action plan

| Timing | Action | Effort | Dependency / validation |
|---|---|---|---|
| Week 1 | Replace deprecated schema type, add logo/description and clear entity links | 1–2 hours | No invented fields; validate full output |
| Week 1 | Review main-heading specificity and small-text/link spacing | 1–3 hours | Preserve tone; recheck phone/tablet layout |
| Week 1 | Verify Search Console and actual Google Business Profile state | 1–3 hours if access exists | Requires account owner access; record actual findings |
| At release | Publish authorized changes, preserve URLs, review sitemap dates | Hosting dependent | Compare live output; retest 200/404/canonicals |
| Week 2 | Expand practitioner biography with verified background | 1–2 working days | Owner supplies/approves factual details |
| Week 2–3 | Expand the most useful consultation sections | 2–3 working days | Confirm process and practical arrangements |
| Week 3 | Add one genuinely useful reviewed resource and visitor information | 1–3 working days | Practitioner review and accurate provider details |
| Week 4 | Review indexation, query data and real performance | Ongoing | Search Console, GBP and PageSpeed/CrUX evidence |

Edit the template in `scripts/build_site.py`, regenerate with `python3 scripts/build_site.py`, then run `python3 scripts/check_site.py` and `node --check js/site.js`. Retain established `.html` URLs unless a supported redirect plan justifies changing them.

## What remains unmeasured

- Search Console indexation, Google-selected canonicals, impressions, clicks, query positions and manual actions.
- Google Business Profile ownership, completeness, reviews and local-pack position.
- Field Core Web Vitals (LCP, INP, CLS), PageSpeed/Lighthouse scores and actual mobile transfer times.
- Full backlink coverage, competitor performance, keyword volumes and traffic/conversion data.
- Real prompt-by-prompt AI citation frequency or recommendations.

No traffic, revenue or ranking improvement is forecast. Future progress should be measured against actual account and field data. Optional files, FAQ schema, IndexNow and extra schema types should not displace the higher-value content and local-business work identified above.
