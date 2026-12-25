# Vafa editorial identity refresh

## Reference direction
Warm charcoal (#1B1A17), ivory paper (#F3EFE8), restrained gold accents, fine rules, expressive serif headings and italic emphasis. Applied to both existing themes across all generated pages. Existing globe, content, URLs, integrations and dealer gallery are preserved. No portrait is placed in a globe hero.

## Implementation
- Central design layer: `public/editorial.css`, loaded after the existing structural stylesheet. Existing layout architecture remains intact.
- Self-hosted Bodoni Moda (regular/italic) and DM Sans (400/500/600). Subset WOFF2 assets total approximately 79KB; source manifest and SIL Open Font License notices included in `public/fonts/`. No Google Fonts requests at runtime.
- Small EV monogram alongside the existing VAFA / CO wordmark.
- Homepage and automotive headlines gain italic second lines. Homepage section emphasis follows the reference's editorial treatment.
- Warm theme metadata and installed-app colors; reduced-motion behavior preserved.
- Mobile-first headline sizes, legible body text, flatter surfaces and finer borders.

## Review
This branch is a visual proposal for founder review before production deployment. No new achievements, client relationships, testimonials or commercial claims were added. Typeface choice interprets the supplied images; it is not claimed to be their exact original font.

## Validation
Results are recorded after the browser and performance checks complete. Lighthouse numbers, when present, are local lab measurements, not production field results or a ranking guarantee.

Final validation:
- Static build and 22-page metadata/JSON-LD/internal-link audit: pass.
- 44 page/theme axe scans: no automated violations.
- 32 homepage/automotive viewport/theme checks at 320, 360, 390, 430, 768, 1024, 1440 and 1920px: no page overflow; primary CTA visible in the first viewport.
- Existing interaction checks: mobile menu/Escape, disclosures, contact topics, lazy calendar, brand search, industry filter, globe pause/offscreen/reduced-motion, no-JS fallback, single analytics event and 200% body text reflow all pass. Updated an outdated QA selector to the existing contact dropdown; production contact behavior was not changed.
- Dedicated industry navigation checks: pass in both themes, including no-JS Automotive link and legacy query URLs.
- Lighthouse, final isolated local run: mobile 100 Performance / 100 Accessibility / 100 Best Practices / 100 SEO; desktop 100 / 100 / 100 / 100. Mobile LCP 1.5s, CLS 0.004, TBT 60ms. Desktop LCP 0.4s, CLS 0.002, TBT 0ms. These are lab results and vary with hardware, network and hosting; they do not establish field INP or full WCAG conformance.
- Rendering filters on the video were removed after performance checks; the signature globe keeps its existing rendering and playback behavior.

Risk: low for content/URLs; visual changes require founder approval. No measurable conversion or ranking uplift is claimed before live data is available.
