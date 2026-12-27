# Personal portfolio edition

The site now leads with Emod's point of view and original career stories. It provides distinct paths for advisory, leadership, real estate and speaking, with employers, agency accounts and independent client relationships labeled separately.

## Editing

Run `python3 build.py`. The retained generator creates established routes, then `portfolio_redesign.py` supplies the final portfolio edition, shared navigation, six case studies, three field notes, professional directory and discovery files. Edit this module for the new content and `public/portfolio.css` / `public/portfolio.js` for presentation and interactions. `content.json` retains the underlying professional record and corrected education.

No package installation is needed. Fonts and portrait are served locally. No tracking provider, form processor, new paid service or application secret is added. The contact links open email or the existing booking provider.

## Editorial decisions

- Education: York Honours BA in 2011; separate Schulich Business Fundamentals certificate in 2010.
- SearchKings and SEP are separate roles; SEP scope is approximately 25 accounts.
- Exact dates are omitted where contradictory. January 2024 is a tentative user recollection for Intercap and is not published as established.
- .inc ARR growth from $5M to $10M is attributed to the business over two years, with Emod supporting that outcome. Distribution marketing support is distinguished from partner acquisition.
- VerticalScope revenue +75% / CPC -45% are user-confirmed first-party results, not independently audited.
- N5R Australian work: 31 units / A$8.5M in six months, supporting sales rather than personally closing every transaction.
- Muskoka Wharf uses the corrected 19-unit figure, not 25.
- Fosters Law distinguishes approximately 1,000 inquiries over 18 months from signed legal cases.
- Intuitus describes opportunities, not signed public contracts.
- No personal commission amounts, salary expectations, confidential contacts, private family history or authentication data are added.
- Previously approved dealer-logo ordering is retained from `automotive-brands.json`.
- Recommendations are not turned into fabricated quotations or review markup. Speaking topics are proposals, not a claim of past conference appearances.

## Validation

Run `python3 build.py`, `python3 audit_site.py` and `node --check public/portfolio.js`. The audit checks page headings, metadata, structured JSON, internal links, anchors, sitemap coverage and discovery files. The About FAQ uses visible questions and graph-nested schema. The 404 has no canonical and remains noindex.

Browser review and deployment outcomes are reported in the pull request. Old visual assertions target the replaced layout and should not be used as acceptance criteria for this edition.

The redesign is prepared on a review branch. Production promotion is a separate release step; no DNS changes are needed.
