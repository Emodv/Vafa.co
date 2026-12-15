# Vafa.co — UI, crawlability, and answer discovery review

## Findings

- All 17 URLs in the production sitemap returned HTTP 200. An invented URL returned HTTP 404. robots.txt, identity.json, and llms.txt returned HTTP 200.
- Main mobile weakness: two logo collections and 23 large client tiles before case studies. The homepage mixed employers, clients, and employer-owned properties under a clients heading.
- Main technical opportunity: the pages were already server-rendered static HTML, but lacked WebSite/WebPage/ProfilePage relationships, visible breadcrumbs, and explicit 404 noindex metadata.
- llms.txt existed. It is a discovery convenience, not a ranking mechanism. Google's own guidance says Google Search ignores llms.txt for ranking and visibility: https://developers.google.com/search/docs/fundamentals/ai-optimization-guide

## Changes

- Preserve the approved hero and animated globe. Add section jump links and compact industry entry points.
- Bring case studies ahead of the logo directory. Consolidate duplicate Intercap proof into the spotlight.
- Show six consistent logo cards initially, with all remaining businesses in native HTML details; add search, category selection, clear filters, and an announced result count.
- Link documented businesses to first-party experience; label external destinations as official websites. Do not invent roles for references that are still being documented.
- Add plain-language answers with links to the existing evidence.
- Make booking click-to-load, with a direct no-JavaScript booking link. Update privacy text for theme storage and optional booking embed.
- Add stable WebSite/WebPage/ProfilePage/BreadcrumbList graph relationships, visible breadcrumbs, index directives, 404 noindex, raster social image, image description, and identity discovery link.
- Generate llms.txt and llms-full.txt from the current public source and HTML rather than keeping a second hand-written biography. Preserve robots.txt and sitemap URLs.
- Remove a shared, hard-coded article publication date rather than asserting an unverified date.

## Validation

Run `python build.py`, `python audit_site.py`, `node --check public/site.js`, and `node --check public/experience.js`.

The crawl audit checks one H1 per page, unique IDs, canonical/description presence, valid JSON-LD, internal destinations, and fragment targets. Local images and scripts were checked separately. Browser viewport and interaction verification is still needed; this execution environment has no working Chromium binary.

## Remaining checks

- Verify role dates, attribution, and reported metrics against the underlying records. Public content states team size 10+; a separate biography has used 8. This review does not establish which counting convention is correct.
- Confirm Search Console ownership/indexing and inspect live Core Web Vitals. No Search Console performance or field-speed data was available in this review.
- Test at 360, 390, 430, and 1440 px, with keyboard navigation, increased text, reduced motion, light mode, no JavaScript, directory filters, and calendar loading before final visual sign-off.
- Measure qualified booking enquiries and engagement with results/experience. No conversion uplift or search/LLM ranking improvement has been measured or promised.
