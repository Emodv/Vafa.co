# Automotive landing page

- URL: `/automotive/`; existing URLs preserved.
- New page: authentic existing portrait, seven years of automotive experience (five eDealer, two VerticalScope / AutoGuide), five ad channels, vehicle-specific inventory campaigns, integrations, and sales collaboration.
- Nine dealer groups explicitly identified as accounts managed through eDealer, not direct clients or endorsements.
- Content source: Emod's explicit confirmation in this task. No new performance metrics or guessed career dates.
- Replaced conflicting eDealer 2014–2016 labels in the experience and timeline source with the confirmed five-year duration. Exact start/end years remain to be confirmed.
- Discoverable from Experience, its automotive profiles, homepage eDealer profile, sitemap, llms.txt and full public text.
- Preserved original portrait, globe, themes, integrations and existing static architecture. No runtime dependencies added.

Validation: static build; 22-page crawl/metadata/JSON-LD/internal-link audit; editorial safeguards; 16 responsive checks (320, 360, 390, 430, 768, 1024, 1440, 1920 in both themes); two axe accessibility scans; dealer list, disclosure and experience links checked. All passed. Automated scans do not establish full WCAG conformance. No sales or conversion uplift claimed.

## Mobile dealer-gallery refinement

Removed the portrait from the hero entirely. Nine official dealer logos now appear in a native swipe gallery, each linking to the dealer's site in a new tab. MacDonald's group domain redirects to its current used-car site. Authentic white marks receive dark backgrounds; logo artwork is unchanged. Source URLs and retrieval date are recorded in automotive-brands.json. Images are local, lazy-loaded, dimensioned, and total approximately 68KB. No third-party carousel or automatic movement.

Mobile controls have 44px targets, keyboard arrows, visible progress, reduced-motion support and a functional no-JavaScript scroll fallback. All nine groups remain crawlable HTML links. Register future dealer assets in the JSON manifest.

Validation: 16 viewport/theme checks (320 through 1920px), first-viewport CTA, zero hero portraits, nine decoded logos, next/keyboard scrolling, two axe scans, no-JS gallery, reduced motion and no JS errors. Static 22-page audit and JavaScript syntax pass. Regression script: scripts/verify_automotive_gallery.py.
