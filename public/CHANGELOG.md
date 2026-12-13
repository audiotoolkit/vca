# Changelog: Phase 1, batch 1 (roadmap 1–5)

- Expanded two existing guides and added three subject grade-distribution guides. Preserved existing URLs. Added links from guide index, relevant subject calculators and related guides.
- Ran rebuild-layout.py using installed BeautifulSoup. Corrected stale footer template to retain the original operator/contact line; restored byte-identical original versions of semantically unchanged pages after rebuilding. No operator details changed.
- Corrected pre-existing duplicate feedback confirmation metadata.
- JSON-LD retained as inert structured data, not executable JavaScript; CSP untouched. No ad activation, analytics, ads.txt or sitemap. data.js and app.js unchanged.
- Official sources documented in NEEDS-HUMAN-CHECK.md. Checks in PHASE1-CHECKS.txt. Existing roadmap kept unchanged for continuation.

## Changed files
- `public/404.html`
- `public/accounting-study-score-calculator.html`
- `public/atar-aggregate-calculator.html`
- `public/atar-calculator.html`
- `public/biology-study-score-calculator.html`
- `public/blog.html`
- `public/business-management-study-score-calculator.html`
- `public/chemistry-study-score-calculator.html`
- `public/economics-study-score-calculator.html`
- `public/english-language-study-score-calculator.html`
- `public/english-study-score-calculator.html`
- `public/exam-mark-calculator.html`
- `public/exam-preparation.html`
- `public/feedback-thanks.html`
- `public/feedback.html`
- `public/general-mathematics-study-score-calculator.html`
- `public/good-study-score.html`
- `public/grade-distributions.html`
- `public/health-and-human-development-study-score-calculator.html`
- `public/how-study-scores-work.html`
- `public/how-to-calculate-atar.html`
- `public/index.html`
- `public/legal-studies-study-score-calculator.html`
- `public/literature-study-score-calculator.html`
- `public/mathematical-methods-study-score-calculator.html`
- `public/methods-grade-distribution.html`
- `public/percentile-calculator.html`
- `public/physical-education-study-score-calculator.html`
- `public/physics-study-score-calculator.html`
- `public/privacy.html`
- `public/psychology-study-score-calculator.html`
- `public/raw-vs-scaled.html`
- `public/sac-moderation.html`
- `public/specialist-mathematics-study-score-calculator.html`
- `public/study-score-scaling-calculator.html`
- `public/subjects.html`
- `public/target-study-score-calculator.html`
- `public/terms.html`
- `public/tools.html`
- `public/what-sac-marks-for-40.html`
- `templates/footer.html`

## Added files
- `NEEDS-HUMAN-CHECK.md`
- `PHASE1-CHECKS.txt`
- `public/biology-grade-distribution.html`
- `public/chemistry-grade-distribution.html`
- `public/english-grade-distribution.html`
- `CHANGELOG.md`


# Phase 1 batch 2 (2026-12-11)

Compared against the original Batch1 ZIP, not a working-tree approximation. No deleted files.

## Decisions
- Fix all 44 existing footers. Mark only the matching header menu item (the home brand duplicates the home menu href). Preserve non-link breadcrumb markers. Neither layout template contains aria-current.
- Roadmap 6–9: four new guides. Roadmap 10: non-deployed draft because official 2026 release could not be confirmed. Do not publish or link before confirmation.
- Retain existing non-executable JSON-LD, strict CSP, noindex, domain/operator/contact, calculator logic and data. SVG presentation uses external CSS and no inline styles.

## Bug-fix-only checkpoint (before content edits)
46 files differed: 44 HTML pages, templates/footer.html and rebuild-layout.py. The other 28 files were byte-identical. All 44 existing HTML pages had byte-identical content outside header/footer.

## Final modified files (exact names and reasons)
- `CHANGELOG.md`: Record complete batch diff.
- `NEEDS-HUMAN-CHECK.md`: Source register and release gate.
- `README.txt`: Correct deployed page count and document draft.
- `public/404.html`: Footer correction only; all bytes outside header/footer identical.
- `public/about.html`: Footer correction only; all bytes outside header/footer identical.
- `public/accounting-study-score-calculator.html`: Add Accounting guide link; footer correction also applied.
- `public/atar-aggregate-calculator.html`: Footer correction only; all bytes outside header/footer identical.
- `public/atar-calculator.html`: Footer correction only; all bytes outside header/footer identical.
- `public/biology-grade-distribution.html`: Footer correction only; all bytes outside header/footer identical.
- `public/biology-study-score-calculator.html`: Footer correction only; all bytes outside header/footer identical.
- `public/blog.html`: Add four guide tiles; footer correction also applied.
- `public/business-management-study-score-calculator.html`: Footer correction only; all bytes outside header/footer identical.
- `public/chemistry-grade-distribution.html`: Footer correction only; all bytes outside header/footer identical.
- `public/chemistry-study-score-calculator.html`: Footer correction only; all bytes outside header/footer identical.
- `public/economics-study-score-calculator.html`: Footer correction only; all bytes outside header/footer identical.
- `public/english-grade-distribution.html`: Footer correction only; all bytes outside header/footer identical.
- `public/english-language-study-score-calculator.html`: Footer correction only; all bytes outside header/footer identical.
- `public/english-study-score-calculator.html`: Footer correction only; all bytes outside header/footer identical.
- `public/exam-mark-calculator.html`: Footer correction only; all bytes outside header/footer identical.
- `public/exam-preparation.html`: Link to Physics exam paper guide; footer correction also applied.
- `public/feedback-thanks.html`: Footer correction only; all bytes outside header/footer identical.
- `public/feedback.html`: Footer correction only; all bytes outside header/footer identical.
- `public/general-mathematics-study-score-calculator.html`: Footer correction only; all bytes outside header/footer identical.
- `public/good-study-score.html`: Footer correction only; all bytes outside header/footer identical.
- `public/grade-distributions.html`: Link to Accounting and Physics grade guides; footer correction also applied.
- `public/health-and-human-development-study-score-calculator.html`: Footer correction only; all bytes outside header/footer identical.
- `public/how-study-scores-work.html`: Footer correction only; all bytes outside header/footer identical.
- `public/how-to-calculate-atar.html`: Footer correction only; all bytes outside header/footer identical.
- `public/index.html`: Footer correction only; all bytes outside header/footer identical.
- `public/legal-studies-study-score-calculator.html`: Footer correction only; all bytes outside header/footer identical.
- `public/literature-study-score-calculator.html`: Footer correction only; all bytes outside header/footer identical.
- `public/mathematical-methods-study-score-calculator.html`: Footer correction only; all bytes outside header/footer identical.
- `public/methods-grade-distribution.html`: Footer correction only; all bytes outside header/footer identical.
- `public/percentile-calculator.html`: Footer correction only; all bytes outside header/footer identical.
- `public/physical-education-study-score-calculator.html`: Footer correction only; all bytes outside header/footer identical.
- `public/physics-study-score-calculator.html`: Link to both Physics guides; footer correction also applied.
- `public/privacy.html`: Footer correction only; all bytes outside header/footer identical.
- `public/psychology-study-score-calculator.html`: Footer correction only; all bytes outside header/footer identical.
- `public/raw-vs-scaled.html`: Link to 2025 scaling report guide; footer correction also applied.
- `public/sac-moderation.html`: Footer correction only; all bytes outside header/footer identical.
- `public/specialist-mathematics-study-score-calculator.html`: Footer correction only; all bytes outside header/footer identical.
- `public/study-score-scaling-calculator.html`: Link to 2025 scaling report guide; footer correction also applied.
- `public/style.css`: Shared diagram styling and crosslink spacing; dark and print rules.
- `public/subjects.html`: Footer correction only; all bytes outside header/footer identical.
- `public/target-study-score-calculator.html`: Footer correction only; all bytes outside header/footer identical.
- `public/terms.html`: Footer correction only; all bytes outside header/footer identical.
- `public/tools.html`: Footer correction only; all bytes outside header/footer identical.
- `public/what-sac-marks-for-40.html`: Footer correction only; all bytes outside header/footer identical.
- `rebuild-layout.py`: Clear nav/footer markers; mark one matching header menu link; skip unchanged writes.
- `templates/footer.html`: Remove hardcoded current-page attribute.

## Added files
- `BATCH2-CHECKS.txt`: Automated validation and byte comparison.
- `drafts/vcaa-grade-distributions-2026.html`: Roadmap 10 draft only, release not verified.
- `public/accounting-grade-distribution.html`: Roadmap 6.
- `public/physics-exam-papers.html`: Roadmap 7.
- `public/physics-grade-distribution.html`: Roadmap 8.
- `public/vce-scaling-report-2025.html`: Roadmap 9.

## Byte-identical original files (24)
- `.gitignore`
- `ADSENSE-LAUNCH.md`
- `NETLIFY-SETUP.md`
- `PHASE1-CHECKS.txt`
- `TRAFFIC-PLAN.md`
- `V7-CHANGES.txt`
- `configure-domain.py`
- `guide-roadmap.csv`
- `keyword-map.csv`
- `netlify.toml`
- `permission-requests.txt`
- `public/_headers`
- `public/_redirects`
- `public/app.js`
- `public/data.js`
- `public/favicon.svg`
- `public/icon-180.png`
- `public/icon-192.png`
- `public/icon-512.png`
- `public/manifest.webmanifest`
- `public/robots.txt`
- `public/social.png`
- `requirements.txt`
- `templates/header.html`

Total: 50 modified, 6 added, 24 byte-identical, 0 removed.

## Implementation upgrade checkpoint
- FINAL-CHECKS.txt: Upgrade implementation, tests or documentation.
- NEEDS-HUMAN-CHECK.md: Upgrade implementation, tests or documentation.
- PROGRESS.md: Upgrade implementation, tests or documentation.
- README.txt: Upgrade implementation, tests or documentation.
- docs/historical-data.json: Upgrade implementation, tests or documentation.
- public/404.html: Responsive layout/footer and social metadata.
- public/about.html: Responsive layout/footer and social metadata.
- public/accounting-grade-distribution.html: Responsive layout/footer and social metadata.
- public/accounting-study-score-calculator.html: Responsive layout/footer and social metadata; subject-specific practice and common mistakes.
- public/app.js: Upgrade implementation, tests or documentation.
- public/atar-aggregate-calculator.html: Responsive layout/footer and social metadata.
- public/atar-calculator.html: Responsive layout/footer and social metadata.
- public/biology-grade-distribution.html: Responsive layout/footer and social metadata.
- public/biology-study-score-calculator.html: Responsive layout/footer and social metadata; subject-specific practice and common mistakes.
- public/blog.html: Responsive layout/footer and social metadata.
- public/business-management-study-score-calculator.html: Responsive layout/footer and social metadata; subject-specific practice and common mistakes.
- public/chemistry-grade-distribution.html: Responsive layout/footer and social metadata.
- public/chemistry-study-score-calculator.html: Responsive layout/footer and social metadata; subject-specific practice and common mistakes.
- public/economics-study-score-calculator.html: Responsive layout/footer and social metadata; subject-specific practice and common mistakes.
- public/english-grade-distribution.html: Responsive layout/footer and social metadata.
- public/english-language-study-score-calculator.html: Responsive layout/footer and social metadata; subject-specific practice and common mistakes.
- public/english-study-score-calculator.html: Responsive layout/footer and social metadata; subject-specific practice and common mistakes.
- public/exam-mark-calculator.html: Responsive layout/footer and social metadata.
- public/exam-preparation.html: Responsive layout/footer and social metadata.
- public/feedback-thanks.html: Responsive layout/footer and social metadata.
- public/feedback.html: Responsive layout/footer and social metadata.
- public/general-mathematics-study-score-calculator.html: Responsive layout/footer and social metadata; subject-specific practice and common mistakes.
- public/good-study-score.html: Responsive layout/footer and social metadata.
- public/grade-distributions.html: Responsive layout/footer and social metadata.
- public/health-and-human-development-study-score-calculator.html: Responsive layout/footer and social metadata; subject-specific practice and common mistakes.
- public/how-study-scores-work.html: Responsive layout/footer and social metadata.
- public/how-to-calculate-atar.html: Responsive layout/footer and social metadata.
- public/index.html: Responsive layout/footer and social metadata.
- public/legal-studies-study-score-calculator.html: Responsive layout/footer and social metadata; subject-specific practice and common mistakes.
- public/literature-study-score-calculator.html: Responsive layout/footer and social metadata; subject-specific practice and common mistakes.
- public/mathematical-methods-study-score-calculator.html: Responsive layout/footer and social metadata; subject-specific practice and common mistakes.
- public/methods-grade-distribution.html: Responsive layout/footer and social metadata.
- public/percentile-calculator.html: Responsive layout/footer and social metadata.
- public/physical-education-study-score-calculator.html: Responsive layout/footer and social metadata; subject-specific practice and common mistakes.
- public/physics-exam-papers.html: Responsive layout/footer and social metadata.
- public/physics-grade-distribution.html: Responsive layout/footer and social metadata.
- public/physics-study-score-calculator.html: Responsive layout/footer and social metadata; subject-specific practice and common mistakes.
- public/privacy.html: Responsive layout/footer and social metadata.
- public/psychology-study-score-calculator.html: Responsive layout/footer and social metadata; subject-specific practice and common mistakes.
- public/raw-vs-scaled.html: Responsive layout/footer and social metadata.
- public/sac-moderation.html: Responsive layout/footer and social metadata.
- public/specialist-mathematics-study-score-calculator.html: Responsive layout/footer and social metadata; subject-specific practice and common mistakes.
- public/study-score-scaling-calculator.html: Responsive layout/footer and social metadata.
- public/style.css: Upgrade implementation, tests or documentation.
- public/subjects.html: Responsive layout/footer and social metadata.
- public/target-study-score-calculator.html: Responsive layout/footer and social metadata; subject-specific practice and common mistakes.
- public/terms.html: Responsive layout/footer and social metadata.
- public/tools.html: Responsive layout/footer and social metadata.
- public/vce-scaling-report-2025.html: Responsive layout/footer and social metadata.
- public/what-sac-marks-for-40.html: Responsive layout/footer and social metadata.
- templates/footer.html: Upgrade implementation, tests or documentation.
- tests/browser_check.py: Upgrade implementation, tests or documentation.
- tests/calculator_check.js: Upgrade implementation, tests or documentation.
- tests/check_site.py: Upgrade implementation, tests or documentation.

## December 2026 release candidate (after upgrade checkpoint)
- CHANGELOG.md: Record all post-checkpoint edits.
- FINAL-CHECKS.txt: Updated reproducible test results.
- NEEDS-HUMAN-CHECK.md: Owner, rights and hosted QA limitations.
- PROGRESS.md: Updated completed and outstanding items.
- README.txt: Current preview deployment and indexing instructions.
- public/app.js: Assessment and ATAR result charts, print/PDF, school rank context, improved subject gain guidance, comparison tool and group-aware guide search.
- public/atar-calculator.html: Historical reference guidance and 2026 guide link.
- public/blog.html: Grouped guide hub and additional guide links.
- public/calculator-without-results.html: New educational guide with original explanations and internal links.
- public/english-atar.html: New educational guide with original explanations and internal links.
- public/exam-mark-calculator.html: Updated scenario content.
- public/four-five-six-studies.html: New educational guide with original explanations and internal links.
- public/index.html: Optional rank context and scenario sensitivity inputs.
- public/revision-from-marks.html: New educational guide with original explanations and internal links.
- public/study-score-scaling-calculator.html: Link to the 2026 reference guide.
- public/style.css: Result charts, reduced-motion-aware cards and print rules.
- public/tools.html: Working scenario comparison form.
- public/understanding-atar.html: New educational guide with original explanations and internal links.
- public/vce-results-day.html: New educational guide with original explanations and internal links.
- public/vce-scaling-report-2025.html: Link to the new reference year.
- public/vce-scaling-report-2026.html: New educational guide with original explanations and internal links.
- sitemap.xml: Candidate canonical sitemap, outside public/ until indexing is approved.
- tests/check_site.py: Strengthen unique metadata and aria-current assertions.
- tests/release_check.py: Sitemap and deployment-safety validation.
- tests/render_check.py: Offline Chromium rendering and actual form interactions; isolated script execution on each rendered page.
- The provisional deployed sitemap from the intermediate working tree was relocated to the root to preserve the noindex gate. No original public URL removed.

- Removed non-header aria-current attributes found by the stricter final check in physics-exam-papers.html, how-to-calculate-atar.html, accounting-grade-distribution.html, physics-grade-distribution.html, what-sac-marks-for-40.html, study-score-scaling-calculator.html, english-grade-distribution.html, methods-grade-distribution.html, vce-scaling-report-2025.html, 404.html, chemistry-grade-distribution.html, grade-distributions.html, biology-grade-distribution.html.

## 13 December 2026
- Slimmer homepage hero, calculator tabs, target score box, sidebar duplicate removed.
- Results day page: 2026 key dates and official links.
- Practice tasks and weighted-target example on 16 subject pages; content-check note on About.
- Not done: indexing (needs real domain/operator/email), VTAC data tables (needs permission), 2027 weights (needs VCAA check).
- Light/dark toggle (light by default, choice remembered).
- Renamed visible brand to ScorePlan (name availability and trademark not verified).
- Subject pages: self-check questions, 2027 confirmation note.
- Owner approved indexing: index,follow on public pages, sitemap.xml and robots.txt published.
