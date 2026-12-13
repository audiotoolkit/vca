StudyScore AU | December 2026 release candidate

55 deployed HTML pages, including 16 subject calculators, seven dedicated planning tools, a grouped educational guide hub, legal and feedback pages. No paid service, sign-in, advertising or analytics is required. The site is plain HTML, CSS and JavaScript.

QUICK DEPLOY (preview)
1. Extract this ZIP. The folder containing netlify.toml is the project root.
2. Create a GitHub repository, or upload the public/ folder directly to Netlify. For a GitHub deploy, commit public/ and netlify.toml at the repository root and import the repository in Netlify. Publish directory: public. Build command: none.
3. Enable Netlify Forms detection, redeploy and submit a test feedback message. Never enter personal student details. The actual hosted form has not been tested here.
4. Preview remains noindex and robots.txt allows crawlers to see that directive. No ads, analytics or tracking have been enabled.

PUBLIC SEARCH LAUNCH
Owner action is required: choose the real HTTPS origin, operator identity and a monitored email address. The existing canonical host studyscore-au.netlify.app was retained from the source; ownership has not been confirmed. The root sitemap.xml is a valid candidate sitemap for that origin, outside public/ intentionally, and must not be submitted while noindex is active.
Install the small Python dependency if needed: python -m pip install -r requirements.txt
Run: python configure-domain.py https://YOUR-REAL-DOMAIN --operator 'REAL OPERATOR' --email 'REAL EMAIL'
After approving the site for search indexing, repeat with --approve-indexing. This creates public/sitemap.xml, updates robots.txt, canonical and social URLs, structured data, operator details and eligible page robots directives. No manual HTML coding is needed. Commit and redeploy the updated public/ files. Verify the published sitemap and Search Console ownership. Do not publish the private research files or drafts.

WHAT THE CALCULATORS DO
Subject calculators compute weighted assessment scenarios using the supplied assessment weights. A separate, user-assumed statewide percentile maps to a normal-approximation study score (mean 30, SD 7). Marks and school rank are not converted into a predicted statewide rank. Scenario ranges are sensitivity ranges, not statistical confidence intervals. The result chart shows assessment contributions and the guidance identifies the largest available weighted gain from an illustrative improvement. Print / save PDF uses the browser print dialogue.
The named ATAR planner handles the supported scored studies, English-group requirement, English/EAL equivalence, English and mathematics group restrictions, primary four and eligible increments. Raw scores may be explored in the separate scaling tool using reference points entered by the user; the ATAR planner uses eligible scaled scores. Historical ATAR ranges use user-entered official reference pairs, not fabricated or embedded thresholds. It does not support every VET, higher education or eligibility rule. Read the methodology and official VTAC guidance.
Historical data distribution rights and model validation remain unresolved. No official numerical tables have been embedded; docs/historical-data.json describes the unavailable dataset without fake values. The unverified 2026 VCAA distribution guide remains outside public/.

TESTING
From the root: python tests/check_site.py; node tests/calculator_check.js; python tests/release_check.py
Optional offline Chromium browser suite: install Python Playwright and Chromium, then python tests/render_check.py (default executable /usr/bin/chromium). It renders all pages at desktop, tablet and mobile viewport widths and exercises calculator controls with injected local assets. Hosted navigation and the actual response headers, deployed forms, device testing, performance audits, storage, clipboard and assistive technology need separate verification on the deployed site. See FINAL-CHECKS.txt for exact results.

MAINTENANCE
Run rebuild-layout.py after header/footer template edits and configure-domain.py again if the real origin has changed. Keep source permissions, privacy, indexing and ad launch gates separate. See CHANGELOG.md, NEEDS-HUMAN-CHECK.md and ADSENSE-LAUNCH.md. This package is ready for a preview deploy, not a guarantee of production prediction accuracy or a claim of full live-host QA.
