# Vafa.co — Personal Brand V3 review

Production is unchanged. V3 is a separate development branch based on `62b5db6651bd238115269a071bba054355436ad9`.

## What changed

- **Five-second introduction:** the approved globe remains above Emod's identity, “I build businesses. I grow revenue.”, concise experience copy, and distinct Work With Me / Explore My Experience actions. The original brand statement closes the homepage.
- **Evidence-led sequence:** professional snapshot → expandable career examples → ventures → challenge/contribution/outcome results → founder photograph/story → Field Notes → Grow/Hire/Partner → purposeful contact. The additional brand directory remains available through progressive disclosure.
- **Same design language:** existing charcoal/ivory/blue palette, typography family, light/dark modes, whitespace, personal portrait, and cultural background. No framework, remote font, fabricated endorsement, AI portrait, new paid service, or production setting change.
- **Recruiter clarity:** existing career records and documented relationships are reused, the full experience cards are expandable, and the existing print/save-PDF function remains. No unapproved resume PDF or new employment relationship was invented.
- **Venture clarity:** each business now explains its problem, solution, opportunity, role, direct website, and first-party detail page. CityVerified's old “in development” copy was reconciled with its current public service-discovery site. CBL's universal eligibility line was replaced by provider-led eligibility language.
- **Human identity:** authentic portrait, concise founder story provided in the brief, and a dedicated Beyond business section with the existing Sufi practice and Dance Ontario link. About also contains concise professional facts.
- **Editorial infrastructure:** `/insights/` points to useful existing work. Eight proposed articles remain empty private website drafts in `editorial/articles.json`. Publication requires an explicit published status, approval flag, content, and valid dates. The template supports author, dates, reading time, category, optional original image, related reading, sharing, and Article data. No draft routes, metadata, sitemap entries, or llms excerpts are generated.
- **Entity and SEO consistency:** stable Person/WebSite/ProfilePage/Organization/Article/BreadcrumbList IDs, linked venture affiliations, unique homepage metadata, preserved URLs, and rebuilt sitemap/identity/llms files. Founder is asserted for Banoo only; builder/operator affiliations are not recast as employment or equity ownership.
- **Globe delivery:** same approved 40-second animation, now WebM (247,258 bytes) / MP4 (251,914 bytes), compared with the 985,698-byte animated WebP. Native pause/resume, pause outside the viewport or hidden tab, reduced-motion static poster, no motion request in reduced mode, and fixed dimensions. The old WebP remains available as an existing asset.
- **Contact:** Growth / Executive / Partnership / Speaking / General topics prepare the appropriate email subject. Existing Cal.com direct link and click-to-load embed remain. Copy-email uses the clipboard when available. No account, new collection form, or backend was added.
- **Measurement hooks:** deduplicated event names for pathways, email, LinkedIn, venture/case visits, calendar opening, print intent, and meaningful case/article reading. No free text, query strings, or email addresses are sent. Hooks use one existing provider if available; otherwise they dispatch a local CustomEvent only.

## Strategic reference

Stryker Digital's public homepage emphasizes a commercial outcome, audience fit, relevant results, founder/operator context, objection handling, and an obvious next step. V3 applies those principles without importing its aggressive agency language, testimonials, spending claims, or promises about rankings.

Reviewed: https://stryker-digital.com/ · https://banoo.marketing/ · https://cityverified.ca/ · https://canadabusinessloan.ca/

## Verification

- `python build.py` and a repeat build: deterministic public output.
- `python audit_site.py`: 19 HTML pages; one H1, unique IDs, canonical and description presence, valid JSON-LD, internal links, and fragment targets pass.
- `python scripts/verify_editorial.py`: draft isolation, approval checks, required content, valid dates, and published metadata pass.
- JavaScript syntax and `git diff --check`: pass.
- Actual Chromium viewport checks at 320, 360, 390, 430, 768, 1024, 1440 and 1920 px, each in light and dark modes: no horizontal overflow and primary hero CTA inside first viewport.
- Axe WCAG 2 A/AA, 2.1 A/AA and 2.2 AA tagged checks: zero automated violations across 19 pages in both modes (38 scans). Automated checks do not prove complete WCAG conformance.
- Functional checks: menu/Escape/focus, profile disclosure, intent-to-email, click-to-load calendar, directory search/reset, experience deep links, globe controls/offscreen/reduced motion, no-JavaScript fallbacks, single-event tracking without personal data, and increased body text.
- Homepage screenshots: before/after desktop and mobile; after screenshots also include light mode. Before/after experience and individual mobile sections included in the review evidence package.

### Lighthouse: local homepage lab results

| Mode | Performance | Accessibility | Best Practices | SEO | LCP | CLS | TBT |
|---|---:|---:|---:|---:|---:|---:|---:|
| Mobile | 100 | 100 | 100 | 100 | 1.2 s | 0 | 10 ms |
| Desktop | 100 | 100 | 100 | 100 | 0.3 s | 0 | 0 ms |

These are local static-server lab runs. They are not production field data or guaranteed scores. INP requires real interaction/field measurement; TBT is not INP. Remaining opportunities include unused legacy CSS, image delivery, caching, and compression; the existing style system is retained to preserve the site's identity and detail pages.

## Missing evidence / decisions

1. The public repository reports a team of 10+ at Intercap, while another biography uses 8. V3 does not promote that disputed number as a hero result; confirm the counting convention and underlying records before changing historical case studies. Other performance claims are labelled first-party reports and linked to the existing case-study evidence; they are not independently audited.
2. No additional verified role dates/contribution records were found for EBlock, Unreserved, Car Loans Canada, or separate Get.inc/My.inc entries. These were not invented as standalone employers. Confirm relationships if separate profiles are desired.
3. No approved downloadable resume was present. The existing experience print/save-PDF path remains available.
4. Draft article experiences, images, and publication dates require founder approval. No fictitious first-person articles were published.
5. No analytics provider was installed in the baseline. Hooks are ready, but no persistent conversion data is collected yet. Choose an existing provider if one should receive events. Completed calendar bookings need an authenticated provider completion callback or webhook; a calendar click is not counted as a booking. No contact-form submission is claimed because no collection form was introduced.
6. Sufi video/photography can be added when an approved asset is supplied; the existing cultural text, portrait, and public references are preserved.
7. Search Console indexing, production Core Web Vitals, and actual search/AI citation outcomes require post-publication access and observation. No ranking or conversion uplift is promised.

## Four-audience check

- **CEO:** commercial headline, leadership record, reported results, direct next step.
- **Recruiter:** named roles, accurate relationship labels, full experience/timeline, executive enquiry path.
- **Business owner:** Banoo pathway, problem-to-solution venture copy, acquisition evidence.
- **Partner:** visible ventures, Emod's actual roles, partnership contact intent.
