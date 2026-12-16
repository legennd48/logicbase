# Logicbase Global Multi-Page Website (`https://baselogic.dev/`)

> **Architecture:** Static 10-page Multi-Page Application (MPA) hosted on **GitHub Pages** (`CNAME: baselogic.dev`).  
> **Generator:** `_build/build_site.py` keeps the shared header navigation, footer, Open Graph metadata, canonical tags, JSON-LD schemas, and `sitemap.xml` synchronized across all pages with zero external build dependencies.

## Site Map

- `index.html` — Global landing page with interactive 10-second live lab preview & pillars overview
- `cybersecurity.html` — Flagship 1-to-1 Lab-First Cybersecurity Academy (`Tier 1–5` explorer, `7` Career Tracks + Full All-Access, FAQs)
- `isc2-cc.html` — Dedicated 23-session cherry-picked ISC2 CC Exam Prep Path (`+7` optional pre-sprint)
- `courses.html` — Scalable 1-to-1 course catalogue with category filtering (`Cybersecurity`, `Chess & Strategy`, `Coming Soon` SWE/Python/JS)
- `chess-and-strategy.html` — 1-to-1 Chess, Scrabble, Strategy Games & Children's Digital/Coding Foundations
- `software.html` — Custom Web, APIs, Cloud DevOps & EdTech Engineering Studio
- `track-selector.html` — Interactive 12-question Career Track Compatibility Matcher & printable result card
- `about.html` — Adewale's background, Lab-First methodology & Authorised Local-Only Lab Policy
- `contact.html` — Booking inquiry form with URL query pre-fill (`?topic=`, `?track=`) and live browser timezone converter
- `404.html` · `robots.txt` · `sitemap.xml`

## Public Downloads Boundary (`downloads/`)

Only student-safe public brochures and high-level track overviews live in `downloads/`:
- `downloads/LogicBase_1to1_Programme_and_Pricing_Guide.pdf`
- `downloads/00_Roadmaps_Overview.pdf`
- `downloads/09_ISC2_CC_Exam_Prep_Path.pdf`

All session Teacher Guides, slides, lab files, quizzes, and instructor playbooks remain strictly private in `legennd48/logicbase-cybersecurity-zero-to-hero`.

## Rebuilding & Deploying Updates

1. Edit `_build/build_site.py` (or `styles.css` / `script.js`).
2. Run `python3 -B _build/build_site.py` to regenerate all 10 HTML pages, `robots.txt`, and `sitemap.xml`.
3. Verify syntax (`node --check script.js`), commit, and `git push origin main`.
