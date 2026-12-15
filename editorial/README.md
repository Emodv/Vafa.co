# Field Notes publishing

`articles.json` is the editorial registry. All initial topics are drafts with empty bodies; none produce public pages.

To prepare an approved article, supply:

- A unique lowercase slug, title, category and description.
- `body_html`: reviewed, trusted editorial HTML with an H2/H3 hierarchy (the template supplies the H1). Do not insert private information or third-party scripts.
- `published_on` and optional `updated_on` in ISO date format. No invented or future dates.
- Optional approved local `image`, meaningful `image_alt`, `image_width`, and `image_height`.
- Optional related items as `{title, url}` using existing site paths.
- `approved: true` and `status: published` only after editorial approval.

Then run the build, crawl/editorial checks, and browser checks. The hub, sitemap and llms files update from the published source. The build rejects incomplete/unapproved publications.

The project remains dependency-free at runtime. `scripts/verify_browser.py` and `scripts/run_lighthouse.py` use optional external QA tools (Playwright, Chromium, axe-core and Lighthouse) installed outside the repository. Set `VAFA_QA_CHROME_CONFIG` to a JSON file containing Chromium `path` and `args`, and `VAFA_QA_NODE_ROOT` to the QA tools directory for browser checks. Screenshots/reports under `review-v3/` are ignored by Git and never copied into the public site.
