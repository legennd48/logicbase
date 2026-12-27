#!/usr/bin/env python3
"""build_site.py: Generate the static multi-page Logicbase website (https://baselogic.dev/).

Produces 10 clean, accessible, SEO-structured HTML pages + sitemap.xml + robots.txt
with shared header navigation, footer, Open Graph metadata, and JSON-LD schema.

Usage:
    python3 _build/build_site.py
"""
from __future__ import annotations

import json
import os
from datetime import date

SITE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE_URL = "https://baselogic.dev"
TODAY_ISO = date.today().isoformat()


def _logo_picture(fetch_high: bool = False) -> str:
    prio = ' fetchpriority="high"' if fetch_high else ""
    return (
        f'<picture>'
        f'<source srcset="assets/logicbase-logo.webp" type="image/webp" />'
        f'<img src="assets/logicbase-logo-sm.png" alt="Logicbase Software &amp; Education Logo" '
        f'class="brand-logo" width="198" height="96"{prio} />'
        f"</picture>"
    )


def _nav_current(slug: str, target: str) -> str:
    return ' aria-current="page"' if slug == target else ""


_ICONS: dict[str, str] = {
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/>',
    "moon": '<path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/>',
    "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>',
    "terminal": '<polyline points="4 17 10 11 4 5"/><line x1="12" y1="19" x2="20" y2="19"/>',
    "server": '<rect x="2" y="2" width="20" height="8" rx="2" ry="2"/><rect x="2" y="14" width="20" height="8" rx="2" ry="2"/><line x1="6" y1="6" x2="6.01" y2="6"/><line x1="6" y1="18" x2="6.01" y2="18"/>',
    "award": '<circle cx="12" cy="8" r="6"/><path d="M15.477 12.89 17 22l-5-3-5 3 1.523-9.11"/>',
    "crown": '<path d="M2 17l3-10 5 5 2-7 2 7 5-5 3 10H2z"/><path d="M4 21h16"/>',
    "code": '<polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/>',
    "layers": '<polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 17 12 22 22 17"/><polyline points="2 12 12 17 22 12"/>',
    "workflow": '<rect x="3" y="3" width="6" height="6" rx="1"/><rect x="15" y="15" width="6" height="6" rx="1"/><path d="M9 6h6v9"/>',
    "cloud": '<path d="M17.5 19H9a7 7 0 1 1 6.71-9h1.79a4.5 4.5 0 1 1 0 9Z"/>',
    "book": '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/>',
    "compass": '<circle cx="12" cy="12" r="10"/><polygon points="16.24 7.76 14.12 14.12 7.76 16.24 9.88 9.88 16.24 7.76"/>',
    "file": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/>',
    "chevron-down": '<polyline points="6 9 12 15 18 9"/>',
}


def _icon(name: str, size: int = 20, cls: str = "") -> str:
    extra = f" {cls}" if cls else ""
    return (
        f'<svg class="icon{extra}" width="{size}" height="{size}" viewBox="0 0 24 24" '
        f'fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" '
        f'stroke-linejoin="round" aria-hidden="true">{_ICONS[name]}</svg>'
    )


def _render_header(slug: str) -> str:
    courses_active = slug in {
        "courses.html", "cybersecurity.html", "python.html", "typescript.html",
        "isc2-cc.html", "chess-and-strategy.html", "track-selector.html",
    }
    trigger_cls = "nav-dropdown-trigger is-current" if courses_active else "nav-dropdown-trigger"
    return f"""  <a href="#main-content" class="skip-link">Skip to main content</a>

  <header class="nav-shell">
    <div class="container nav">
      <div class="brand">
        <a href="{BASE_URL}/" aria-label="Logicbase Home">
          {_logo_picture(fetch_high=True)}
        </a>
        <span class="sr-only">Logicbase Software &amp; 1-to-1 Education</span>
      </div>

      <button type="button" class="nav-toggle" aria-label="Toggle navigation menu">
        <span></span><span></span><span></span>
      </button>

      <nav class="nav-links" aria-label="Primary Navigation">
        <a href="index.html"{_nav_current(slug, "index.html")}>Home</a>

        <div class="nav-dropdown">
          <button type="button" class="{trigger_cls}" aria-expanded="false" aria-controls="courses-dropdown">
            Learn {_icon("chevron-down", 16)}
          </button>
          <ul id="courses-dropdown" class="nav-dropdown-menu" hidden>
            <li><a href="courses.html"{_nav_current(slug, "courses.html")}>All 1-to-1 Courses</a></li>
            <li><a href="cybersecurity.html"{_nav_current(slug, "cybersecurity.html")}>Cybersecurity &amp; Networking</a></li>
            <li><a href="python.html"{_nav_current(slug, "python.html")}>Python, Data &amp; Backend (60 Labs)</a></li>
            <li><a href="isc2-cc.html"{_nav_current(slug, "isc2-cc.html")}>ISC2 CC Exam Prep (23 Labs)</a></li>
            <li><a href="chess-and-strategy.html"{_nav_current(slug, "chess-and-strategy.html")}>Chess, Board Games &amp; Kids</a></li>
            <li><a href="track-selector.html"{_nav_current(slug, "track-selector.html")}>Cyber Track Matcher</a></li>
          </ul>
        </div>

        <a href="software.html"{_nav_current(slug, "software.html")}>Software Studio</a>
        <a href="about.html"{_nav_current(slug, "about.html")}>About</a>
        <a href="contact.html"{_nav_current(slug, "contact.html")}>Contact</a>

        <div class="nav-actions">
          <a class="btn btn-primary btn-sm" href="contact.html">Book a Call</a>
          <button type="button" id="theme-toggle" class="theme-btn" aria-label="Switch to dark mode" aria-pressed="false">
            {_icon("moon", 18, "icon-moon")}{_icon("sun", 18, "icon-sun")}
          </button>
        </div>
      </nav>
    </div>
  </header>"""


FOOTER_HTML = """  <footer class="footer">
    <div class="container footer-grid">
      <div>
        <p class="brand-name">Logicbase Software &amp; Educational Services</p>
        <p class="small">Global 1-to-1 lab-first technical coaching &amp; dependable custom software engineering.</p>
      </div>

      <div class="footer-links" aria-label="Learn With Me">
        <a href="courses.html">All 1-to-1 Courses</a>
        <a href="cybersecurity.html">Cybersecurity Academy</a>
        <a href="python.html">Python, Data &amp; Backend</a>
        <a href="isc2-cc.html">ISC2 CC Exam Prep</a>
        <a href="chess-and-strategy.html">Chess &amp; Strategy</a>
        <a href="track-selector.html">Cyber Track Matcher</a>
      </div>

      <div class="footer-links" aria-label="Hire &amp; Resources">
        <a href="software.html">Software Studio (Hire Me)</a>
        <a href="downloads/LogicBase_Python_1to1_Programme_Guide.pdf" target="_blank" rel="noopener">Python Tuition PDF</a>
        <a href="downloads/LogicBase_1to1_Programme_and_Pricing_Guide.pdf" target="_blank" rel="noopener">Cybersecurity PDF</a>
        <a href="about.html">About Adewale</a>
        <a href="contact.html">Book a Call / Contact</a>
      </div>
    </div>

    <p class="small copyright">&copy; 2026 Logicbase Software &amp; Educational Services &middot; Worldwide 1-to-1 Coaching &amp; Remote Engineering</p>
  </footer>"""


def _render_page(
    *,
    slug: str,
    title: str,
    description: str,
    body_html: str,
    schemas: list[dict] | None = None,
    extra_scripts: str = "",
    robots: str = "index, follow",
) -> str:
    canonical = f"{BASE_URL}/" if slug == "index.html" else f"{BASE_URL}/{slug}"
    schema_tags = ""
    if schemas:
        blocks = [
            f'  <script type="application/ld+json">\n{json.dumps(s, ensure_ascii=False, indent=2)}\n  </script>'
            for s in schemas
        ]
        schema_tags = "\n" + "\n".join(blocks)

    canonical_tag = "" if slug == "404.html" else f'  <link rel="canonical" href="{canonical}" />\n'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="color-scheme" content="light dark" />
  <meta name="robots" content="{robots}" />
  <title>{title}</title>
{canonical_tag}  <link rel="icon" type="image/png" href="logicbase-logo.png" />
  <meta name="description" content="{description}" />
  <meta property="og:type" content="website" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{description}" />
  <meta property="og:url" content="{canonical}" />
  <meta property="og:image" content="{BASE_URL}/logicbase-logo.png" />
  <meta name="twitter:card" content="summary_large_image" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700&family=Space+Grotesk:wght@500;600&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="styles.css" />{schema_tags}
</head>
<body>
{_render_header(slug)}

  <main id="main-content" tabindex="-1">
{body_html}
  </main>

{FOOTER_HTML}

  <script src="script.js"></script>
{extra_scripts}
</body>
</html>
"""


def _breadcrumb(name: str, slug: str) -> dict:
    items = [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{BASE_URL}/"},
    ]
    if slug != "index.html":
        items.append({"@type": "ListItem", "position": 2, "name": name, "item": f"{BASE_URL}/{slug}"})
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}


# ---------------------------------------------------------------------------
# 1. HOME PAGE (index.html)
# ---------------------------------------------------------------------------
def page_index() -> str:
    schemas = [
        {
            "@context": "https://schema.org",
            "@type": "EducationalOrganization",
            "name": "Logicbase Software & Educational Services",
            "url": f"{BASE_URL}/",
            "logo": f"{BASE_URL}/logicbase-logo.png",
            "email": "admin@baselogic.dev",
            "description": "Worldwide 1-to-1 lab-first Cybersecurity, Python for Data Analysis & Automation, Backend Engineering, Networking, and Chess coaching alongside custom software engineering.",
            "areaServed": "Worldwide",
            "founder": {"@type": "Person", "name": "Adewale", "jobTitle": "Software Engineer & Technical Educator"},
        },
        {
            "@context": "https://schema.org",
            "@type": "WebSite",
            "name": "Logicbase",
            "url": f"{BASE_URL}/",
        },
    ]
    body = f"""    <section id="hero" class="hero">
      <div class="container hero-grid">
        <div class="hero-copy reveal">
          <p class="eyebrow">1-to-1 Technical Academy &amp; Software Studio</p>
          <h1>Master real-world tech. Ship dependable software.</h1>
          <p class="lede">Two disciplines built to one standard: <strong>strictly 1-to-1 live coaching</strong> across Cybersecurity, Python &amp; Strategy—and <strong>security-first software engineering</strong> for teams and founders worldwide.</p>

          <div class="cta">
            <a class="btn btn-primary" href="#audience-showcase" data-activate-tab="aud-tab-learn">Explore 1-to-1 Learning</a>
            <a class="btn btn-secondary" href="software.html">Hire Software Studio</a>
          </div>
        </div>

        <div class="hero-visual reveal">
          <div class="lab-peek" id="lab-peek" aria-label="Live academy and engineering preview">
            <div class="lab-peek-head">
              <span class="lab-peek-title">Live Proof Preview &middot; Switch Discipline</span>
              <div class="lab-peek-tabs" role="tablist" aria-label="Sample live previews">
                <button type="button" class="lab-tab-btn" role="tab" id="lab-t1" aria-selected="true" aria-controls="lab-p1">1. Cyber Lab</button>
                <button type="button" class="lab-tab-btn" role="tab" id="lab-t2" aria-selected="false" aria-controls="lab-p2">2. Python Audit</button>
                <button type="button" class="lab-tab-btn" role="tab" id="lab-t3" aria-selected="false" aria-controls="lab-p3">3. System Spec</button>
              </div>
            </div>

            <div class="lab-peek-panel" role="tabpanel" id="lab-p1" aria-labelledby="lab-t1">
              <pre>$ head -c 8 Q4_Invoice_Urgent.pdf | xxd
00000000: 4d5a 9000 0300 0000   MZ......  &lt;-- Windows .exe!
# Expected real PDF header: 2550 4446 (%PDF)</pre>
              <p><strong>Zero-install cyber lab:</strong> Learners catch disguised malware by inspecting raw hex headers rather than trusting filenames.</p>
            </div>

            <div class="lab-peek-panel" role="tabpanel" id="lab-p2" aria-labelledby="lab-t2" hidden>
              <pre>dups = df[df.duplicated("order_id")]       # ZM-104: ₦48,000 leaked!
expired = df[df["sale_date"] &gt; "2025-01-15"]  # ZM-111: ₦14,000 promo
# Total ZumaMart trial leaks caught live in Python: ₦84,500</pre>
              <p><strong>Python trial preview:</strong> Solve <em>Operation Revenue Leak</em> live in your browser during a free 45-minute trial call.</p>
            </div>

            <div class="lab-peek-panel" role="tabpanel" id="lab-p3" aria-labelledby="lab-t3" hidden>
              <pre>Stack:  FastAPI / Django / Node.js + SQL &amp; NoSQL
Auth:   Argon2 + JWT rotation + strict RBAC checks
Ship:   Docker Compose + CI tests + documented handover</pre>
              <p><strong>Software Studio:</strong> Dependable APIs, cloud systems, and offline/online EdTech platforms built with security by default.</p>
            </div>

            <div class="lab-peek-foot">
              <a href="track-selector.html">Cyber Track Matcher &rarr;</a>
              <a href="contact.html">Book a 45-Min Call &rarr;</a>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="metrics-bar" aria-label="Logicbase highlights">
      <div class="container metrics-grid">
        <div class="metric-item"><strong>174+</strong><span>Custom Lab Sessions</span></div>
        <div class="metric-item"><strong>60 Labs</strong><span>Python, Data &amp; Backend</span></div>
        <div class="metric-item"><strong>7 Tracks</strong><span>Cyber Specialisations</span></div>
        <div class="metric-item"><strong>1-to-1</strong><span>Zero Group Cohorts</span></div>
        <div class="metric-item"><strong>Since 2015</strong><span>Private Mentorship</span></div>
      </div>
    </section>

    <section id="audience-showcase" class="section alt">
      <div class="container">
        <div class="section-header reveal">
          <p class="eyebrow">Choose Your Path</p>
          <h2>Built for both learners and hiring teams.</h2>
          <p class="lede">Switch below to inspect your exact path—without wading through details meant for someone else.</p>
        </div>

        <div class="audience-bar reveal">
          <div class="audience-tabs" role="tablist" aria-label="Choose your path">
            <button type="button" class="audience-tab" role="tab" id="aud-tab-learn" aria-selected="true" aria-controls="aud-panel-learn">Learn With Me — 1-to-1 Coaching</button>
            <button type="button" class="audience-tab" role="tab" id="aud-tab-hire" aria-selected="false" aria-controls="aud-panel-hire">Hire Me — Software Studio</button>
          </div>
        </div>

        <div id="aud-panel-learn" class="audience-panel" role="tabpanel" aria-labelledby="aud-tab-learn">
          <div class="track-grid">
            <article class="track-card">
              <span class="icon-badge">{_icon("shield")}</span>
              <span class="status-badge available">Flagship &middot; 114 Labs</span>
              <h3>Cybersecurity, Networking &amp; Linux</h3>
              <p>Go from zero technical background to practitioner capability across DFIR, SOC, Network Security, Pentesting, AppSec, Cloud, or GRC.</p>
              <ul class="feature-benefits">
                <li>100% free local labs (Kali, Wireshark, Packet Tracer)</li>
                <li>72–81 session career tracks + capstone portfolio</li>
              </ul>
              <div class="card-foot"><a class="link" href="cybersecurity.html">View curriculum &amp; labs &rarr;</a></div>
            </article>

            <article class="track-card">
              <span class="icon-badge">{_icon("terminal")}</span>
              <span class="status-badge available">Flagship &middot; 40 Labs</span>
              <h3>Python for Data Analysis, Statistics &amp; ML</h3>
              <p>Code-first 1-to-1 coaching from scratch to cleaning messy datasets, SQLite SQL, A/B hypothesis testing, intro ML, charts &amp; automation.</p>
              <ul class="feature-benefits">
                <li>Pandas, SQLite SQL, <code>scipy</code> A/B tests &amp; <code>scikit-learn</code> ML</li>
                <li>GitHub commits, AI/docs review &amp; PEP 257 docstrings</li>
              </ul>
              <div class="card-foot"><a class="link" href="python.html">Explore 40-session track &rarr;</a></div>
            </article>

            <article class="track-card">
              <span class="icon-badge">{_icon("server")}</span>
              <span class="status-badge available">Flagship &middot; 38 Labs</span>
              <h3>Secure Backend Engineering &amp; APIs</h3>
              <p>Complete 38-session Python Backend track (or 20-session fast-track) plus bespoke Django/Node.js &amp; SQL/NoSQL API coaching.</p>
              <ul class="feature-benefits">
                <li><code>pytest</code>, SQLAlchemy 2.0, FastAPI, JWT/OWASP &amp; Docker</li>
                <li>SQL &amp; NoSQL: PostgreSQL, SQLite, MySQL, MongoDB</li>
              </ul>
              <div class="card-foot"><a class="link" href="python.html#backend">Explore 38-session track &rarr;</a></div>
            </article>

            <article class="track-card">
              <span class="icon-badge">{_icon("award")}</span>
              <span class="status-badge available">Certification &middot; 23 Labs</span>
              <h3>ISC2 CC Exam Prep Path</h3>
              <p>A cherry-picked 23-session path covering 100% of all five official ISC2 CC exam domains through live labs instead of rote cramming.</p>
              <ul class="feature-benefits">
                <li>Optional +7 session Networking pre-sprint</li>
                <li>Full credit into any career track later</li>
              </ul>
              <div class="card-foot"><a class="link" href="isc2-cc.html">Inspect 23-session syllabus &rarr;</a></div>
            </article>

            <article class="track-card">
              <span class="icon-badge warm">{_icon("crown")}</span>
              <span class="status-badge available">Since 2015 &middot; Ages 6+</span>
              <h3>Chess, Board Games &amp; Kids</h3>
              <p>Private coaching in Chess Mastery, Scrabble strategy, logical reasoning, digital literacy, and beginner coding for kids and adults.</p>
              <ul class="feature-benefits">
                <li>Tactics, endgames &amp; tournament readiness</li>
                <li>Visible progress updates shared with parents</li>
              </ul>
              <div class="card-foot"><a class="link" href="chess-and-strategy.html">Explore strategy coaching &rarr;</a></div>
            </article>

            <article class="track-card">
              <span class="icon-badge warm">{_icon("compass")}</span>
              <span class="status-badge coming-soon">Guided Entry &middot; Free Trial</span>
              <h3>Not Sure Where to Start?</h3>
              <p>Match your ideal Cybersecurity specialisation in 2 minutes, browse all 8 offerings (including upcoming JavaScript), or book a live trial.</p>
              <ul class="feature-benefits">
                <li>Interactive 12-question Cyber Track Matcher</li>
                <li>Free 45-minute zero-install trial session</li>
              </ul>
              <div class="card-foot" style="display:flex; gap:14px; flex-wrap:wrap;">
                <a class="link" href="track-selector.html">Track Matcher &rarr;</a>
                <a class="link" href="courses.html">All Courses &rarr;</a>
              </div>
            </article>
          </div>

          <div class="subblock">
            <h3 class="subblock-title">How every 90-minute 1-to-1 session works</h3>
            <p class="small">Zero crowded cohorts and zero paywalled sandboxes—one repeatable coaching rhythm every call.</p>
            <div class="rhythm-strip">
              <div class="rhythm-step">
                <strong>1. Clear Mental Model</strong>
                <span>Plain-English analogies and crisp visuals before acronyms or syntax appear.</span>
              </div>
              <div class="rhythm-step">
                <strong>2. Live Code / Lab Demo</strong>
                <span>Watch real scripts, messy CSVs, SQL queries, or packet captures run and debugged live.</span>
              </div>
              <div class="rhythm-step">
                <strong>3. You Drive Live</strong>
                <span>Share your screen and build every step yourself with calm real-time coaching.</span>
              </div>
              <div class="rhythm-step">
                <strong>4. GitHub &amp; Offline Practice</strong>
                <span>Leave with PDF cheat sheets, offline checkers, and practice labs reviewed next call.</span>
              </div>
            </div>
          </div>

          <div class="subblock">
            <h3 class="subblock-title">Free public guides &amp; syllabi</h3>
            <p class="small">Inspect exact session counts, tools, and transparent tuition before booking.</p>
            <div class="downloads-grid grid-2x2">
              <a class="download-card" href="downloads/LogicBase_Python_1to1_Programme_Guide.pdf" target="_blank" rel="noopener">
                <span class="dl-tag">Free PDF &middot; ₦12k/hr</span>
                <strong>Python Programme &amp; Tuition Guide</strong>
                <span class="small">60-session v2.0 guide: Core, Data/Stats/ML &amp; Secure Backend SWE with exact pack totals.</span>
                <span class="link">Open PDF &rarr;</span>
              </a>
              <a class="download-card" href="downloads/LogicBase_1to1_Programme_and_Pricing_Guide.pdf" target="_blank" rel="noopener">
                <span class="dl-tag">Free PDF &middot; 3 Pages</span>
                <strong>Cybersecurity Programme &amp; Pricing Guide</strong>
                <span class="small">Full 5-tier cyber pathway, flexible entry bundles, monthly pacing &amp; track matrix.</span>
                <span class="link">Open PDF &rarr;</span>
              </a>
              <a class="download-card" href="downloads/00_Roadmaps_Overview.pdf" target="_blank" rel="noopener">
                <span class="dl-tag">Free PDF &middot; 8 Cyber Tracks</span>
                <strong>Cybersecurity Career Tracks Overview</strong>
                <span class="small">Compare session counts, live hours, capstones, and prerequisites across 7 branches.</span>
                <span class="link">Open PDF &rarr;</span>
              </a>
              <a class="download-card" href="downloads/09_ISC2_CC_Exam_Prep_Path.pdf" target="_blank" rel="noopener">
                <span class="dl-tag">Free PDF &middot; 23 Sessions</span>
                <strong>ISC2 CC 23-Session Syllabus</strong>
                <span class="small">100% domain-aligned lab schedule, exam format facts &amp; ISC2 Code of Ethics Canons.</span>
                <span class="link">Open PDF &rarr;</span>
              </a>
            </div>
          </div>

          <div class="callout-bar">
            <div>
              <h3>Ready to experience a real session?</h3>
              <p>Book a free 45-minute live trial for Cybersecurity, Python Data Analysis, or Backend—zero installs required.</p>
            </div>
            <a class="btn btn-primary" href="contact.html">Book Free 45-Min Trial</a>
          </div>
        </div>

        <div id="aud-panel-hire" class="audience-panel" role="tabpanel" aria-labelledby="aud-tab-hire" hidden>
          <div class="grid-2">
            <article class="track-card">
              <span class="icon-badge">{_icon("layers")}</span>
              <h3>Web &amp; Backend Engineering</h3>
              <p>Maintainable backend services and responsive web applications engineered for clarity, security, and dependable uptime.</p>
              <ul class="feature-benefits">
                <li>API-first architecture &amp; clean contracts</li>
                <li>SQL &amp; NoSQL data layers (PostgreSQL, MySQL, SQLite, MongoDB)</li>
                <li>Performance profiling &amp; observability</li>
              </ul>
            </article>

            <article class="track-card">
              <span class="icon-badge">{_icon("workflow")}</span>
              <h3>APIs, Automation &amp; Integrations</h3>
              <p>Connect existing business tools cleanly with automated data pipelines, webhooks, payment flows, and internal dashboards.</p>
              <ul class="feature-benefits">
                <li>REST / JSON API design &amp; authentication</li>
                <li>Third-party SaaS &amp; payment integrations</li>
                <li>Resilient error handling &amp; clean documentation</li>
              </ul>
            </article>

            <article class="track-card">
              <span class="icon-badge">{_icon("cloud")}</span>
              <h3>Secure Cloud &amp; DevOps</h3>
              <p>Harden infrastructure, CI/CD pipelines, and access controls so every deployment stays repeatable and least-privilege.</p>
              <ul class="feature-benefits">
                <li>IAM least-privilege &amp; secret hygiene</li>
                <li>Containerisation (Docker) &amp; automated checks</li>
                <li>Threat modelling &amp; baseline hardening</li>
              </ul>
            </article>

            <article class="track-card">
              <span class="icon-badge warm">{_icon("book")}</span>
              <h3>Custom EdTech &amp; Lab Workbenches</h3>
              <p>Purpose-built learning platforms, offline-capable HTML assessment engines, gradebooks, and automated curriculum tooling.</p>
              <ul class="feature-benefits">
                <li>Tamper-evident offline quizzes &amp; CSV gradebooks</li>
                <li>Interactive browser sandboxes &amp; lab generators</li>
                <li>Accessible multi-device UI design</li>
              </ul>
            </article>
          </div>

          <div class="subblock">
            <h3 class="subblock-title">How engineering engagements run</h3>
            <div class="rhythm-strip">
              <div class="rhythm-step">
                <strong>1. Scope &amp; Threat Model</strong>
                <span>Clarify requirements, bottlenecks, edge cases, and security risks before writing code.</span>
              </div>
              <div class="rhythm-step">
                <strong>2. Clean Architecture</strong>
                <span>Design maintainable data models, API contracts, and clear milestones upfront.</span>
              </div>
              <div class="rhythm-step">
                <strong>3. Build &amp; Harden</strong>
                <span>Iterative delivery with automated tests, validation guards, and least-privilege defaults.</span>
              </div>
              <div class="rhythm-step">
                <strong>4. Documented Handover</strong>
                <span>Ship clean docs, runbooks, and reliable deployments your team can maintain easily.</span>
              </div>
            </div>

            <div class="stack-strip" aria-label="Core engineering technologies">
              <span class="stack-pill">Python</span>
              <span class="stack-pill">FastAPI</span>
              <span class="stack-pill">Django</span>
              <span class="stack-pill">Node.js / NestJS</span>
              <span class="stack-pill">PostgreSQL</span>
              <span class="stack-pill">MySQL</span>
              <span class="stack-pill">SQLite</span>
              <span class="stack-pill">MongoDB</span>
              <span class="stack-pill">Docker</span>
              <span class="stack-pill">Linux</span>
            </div>
          </div>

          <div class="callout-bar">
            <div>
              <h3>Planning a backend build, API, or EdTech platform?</h3>
              <p>Work directly with Adewale—remote worldwide across UK, EU, US/Canada, and West African timezones.</p>
            </div>
            <div style="display:flex; gap:12px; flex-wrap:wrap;">
              <a class="btn btn-primary" href="contact.html?topic=software">Discuss Your Project</a>
              <a class="btn btn-secondary" href="software.html">Full Studio Page</a>
            </div>
          </div>
        </div>
      </div>
    </section>"""
    return _render_page(
        slug="index.html",
        title="Logicbase | 1-to-1 Tech Academy & Software Engineering Studio",
        description="Learn Cybersecurity, Python for Data Analysis, Backend APIs & Chess 1-to-1—or hire Logicbase for secure backend systems, APIs, cloud & EdTech engineering.",
        body_html=body,
        schemas=schemas,
    )


# ---------------------------------------------------------------------------
# 2. CYBERSECURITY ACADEMY (cybersecurity.html)
# ---------------------------------------------------------------------------
def page_cybersecurity() -> str:
    schemas = [
        {
            "@context": "https://schema.org",
            "@type": "Course",
            "name": "Logicbase 1-to-1 Cybersecurity: Zero to Specialised Practitioner",
            "description": "114-session hands-on, lab-first 1-to-1 cybersecurity programme spanning Foundations, Technical Core, Applied Defence, 7 Career Specialisations, and Portfolio Capstones.",
            "provider": {"@type": "Organization", "name": "Logicbase Software & Educational Services", "url": f"{BASE_URL}/"},
            "courseMode": "online",
            "educationalLevel": "Beginner to Mid-Level",
        },
        _breadcrumb("Cybersecurity Academy", "cybersecurity.html"),
    ]
    body = """    <section class="page-hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="index.html">Home</a> <span aria-hidden="true">/</span>
          <a href="courses.html">1-to-1 Courses</a> <span aria-hidden="true">/</span>
          <span>Cybersecurity Academy</span>
        </nav>
        <span class="status-badge available">Flagship Programme &middot; Strictly 1-to-1 &middot; Zero Group Cohorts</span>
        <h1>Cybersecurity, Networking &amp; Linux — Built Around Real Labs</h1>
        <p class="lede">Start from absolute zero (or skip proven fundamentals) and progress through a structured, offline-first curriculum of 114 labs—culminating in 1 of 7 job-aligned specialisations and an end-to-end capstone portfolio.</p>
        <div class="cta">
          <a class="btn btn-primary" href="contact.html?topic=cyber">Book 45-Min Hands-On Trial</a>
          <a class="btn btn-secondary" href="track-selector.html">Take 2-Min Track Matcher</a>
          <a class="btn btn-ghost" href="downloads/00_Roadmaps_Overview.pdf" target="_blank" rel="noopener">Download Roadmap PDF</a>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-header reveal">
          <p class="eyebrow">Full Curriculum Transparency</p>
          <h2>5 Tiers, 23 Modules — Inspect Everything Inside</h2>
          <p class="lede">We never hide what you will actually learn. Switch through all 5 programme tiers below to inspect every module and lab tool.</p>
        </div>

        <div class="tier-tabs" id="tier-tabs" role="tablist" aria-label="Curriculum Tiers">
          <button type="button" class="tier-tab-btn" role="tab" id="tbtn-1" aria-selected="true" aria-controls="tpanel-1">Tier 1: Foundations (M00–M04 · 20)</button>
          <button type="button" class="tier-tab-btn" role="tab" id="tbtn-2" aria-selected="false" aria-controls="tpanel-2">Tier 2: Technical Core (M05–M09 · 20)</button>
          <button type="button" class="tier-tab-btn" role="tab" id="tbtn-3" aria-selected="false" aria-controls="tpanel-3">Tier 3: Applied Defence (M10–M14 · 19)</button>
          <button type="button" class="tier-tab-btn" role="tab" id="tbtn-4" aria-selected="false" aria-controls="tpanel-4">Tier 4: 7 Specialisations (M15–M21 · 52)</button>
          <button type="button" class="tier-tab-btn" role="tab" id="tbtn-5" aria-selected="false" aria-controls="tpanel-5">Tier 5: Capstones &amp; Career (M22 · 3)</button>
        </div>

        <div class="tier-panel" role="tabpanel" id="tpanel-1" aria-labelledby="tbtn-1">
          <div class="module-grid">
            <div class="module-card"><span class="module-code">M00 &middot; 4 Sessions</span><h4>Welcome to Tech &amp; Lab Setup</h4><p>Laptop readiness, WSL2/Kali installation, CPU/RAM/F-D-E cycle, binary &amp; hex encoding, Magic Bytes (<code>xxd</code>/<code>file</code>), VM isolation.</p></div>
            <div class="module-card"><span class="module-code">M01 &middot; 3 Sessions</span><h4>Operating Systems Demystified</h4><p>Kernel vs User Space (<code>strace</code>), PID/PPID process trees, virtual memory, partitions &amp; recovering deleted files from disk images.</p></div>
            <div class="module-card"><span class="module-code">M02 &middot; 6 Sessions</span><h4>Computer Networking From Scratch</h4><p>LAN/WAN, OSI &amp; TCP/IP, ARP/MAC tables, effortless IPv4 subnetting &amp; NAT, TCP vs UDP in Wireshark, DHCP/DNS in Packet Tracer.</p></div>
            <div class="module-card"><span class="module-code">M03 &middot; 3 Sessions</span><h4>How Web &amp; Applications Work</h4><p>HTTP request/response anatomy, cookies &amp; sessions, 3-tier REST APIs (JSON), and writing SQL queries against SQLite.</p></div>
            <div class="module-card"><span class="module-code">M04 &middot; 4 Sessions</span><h4>Cybersecurity Foundations &amp; Law</h4><p>CIA/DAD, AAA &amp; Non-Repudiation, Defence-in-Depth, Least Privilege, Threat Actors, Control Matrices &amp; strict Authorised Ethics.</p></div>
          </div>
        </div>

        <div class="tier-panel" role="tabpanel" id="tpanel-2" aria-labelledby="tbtn-2" hidden>
          <div class="module-grid">
            <div class="module-card"><span class="module-code">M05 &middot; 5 Sessions</span><h4>Linux for Security Practitioners</h4><p>Shell &amp; FHS navigation, log slicing pipes (<code>grep/awk/sort</code>), users &amp; SUID auditing, cron persistence, SSH &amp; <code>ufw</code> hardening.</p></div>
            <div class="module-card"><span class="module-code">M06 &middot; 4 Sessions</span><h4>Windows Internals &amp; Active Directory</h4><p>Core Windows process trees, NTFS ACLs, Registry autostart hives, PowerShell log triage, Event IDs (<code>4624/4625/4688</code>) &amp; Kerberos/AD.</p></div>
            <div class="module-card"><span class="module-code">M07 &middot; 4 Sessions</span><h4>Bash &amp; Python Automation</h4><p>Bash scripts, Python loops &amp; dictionaries, Regex IOC extractors, <code>hashlib</code> verification, TCP sockets &amp; HTTP threat-intel API scripts.</p></div>
            <div class="module-card"><span class="module-code">M08 &middot; 4 Sessions</span><h4>Applied Cryptography, PKI &amp; TLS 1.3</h4><p>Hashing vs salting, AES modes (ECB vs CBC/GCM), RSA/ECC digital signatures, X.509 certificates, Root/Intermediate CAs &amp; TLS inspection.</p></div>
            <div class="module-card"><span class="module-code">M09 &middot; 3 Sessions</span><h4>Identity &amp; Access Management (IAM)</h4><p>MFA resilience (FIDO2/TOTP vs SMS), SSO/OAuth 2.0/OIDC &amp; JWTs, DAC/MAC/RBAC/ABAC, Privileged Access (PAM) &amp; Zero Trust.</p></div>
          </div>
        </div>

        <div class="tier-panel" role="tabpanel" id="tpanel-3" aria-labelledby="tbtn-3" hidden>
          <div class="module-grid">
            <div class="module-card"><span class="module-code">M10 &middot; 5 Sessions</span><h4>Network Security &amp; Perimeters</h4><p>802.1Q VLAN segmentation &amp; DMZs in Packet Tracer, ACLs vs Stateful NGFWs, VPNs (WireGuard/IPsec), Suricata IDS rules &amp; L2 switch hardening.</p></div>
            <div class="module-card"><span class="module-code">M11 &middot; 4 Sessions</span><h4>Threats, Kill Chain &amp; MITRE ATT&amp;CK</h4><p>Malware families &amp; LotL beacons, raw <code>.eml</code> phishing &amp; SPF/DKIM/DMARC triage, Cyber Kill Chain, ATT&amp;CK mapping &amp; Pyramid of Pain.</p></div>
            <div class="module-card"><span class="module-code">M12 &middot; 3 Sessions</span><h4>Vulnerability Management</h4><p>Authorised local Nmap service discovery, CVE/CWE/CVSS v3.1+v4.0 + EPSS &amp; CISA KEV triage, CIS compliance baselines &amp; virtual patching.</p></div>
            <div class="module-card"><span class="module-code">M13 &middot; 4 Sessions</span><h4>Logging, Detection &amp; Mini-SIEM</h4><p>Multi-source UTC log normalisation, Windows Sysmon IDs (<code>1/3/11/22</code>) &amp; auditd, Sigma YAML rules on a local SQLite SIEM &amp; SOC triage.</p></div>
            <div class="module-card"><span class="module-code">M14 &middot; 3 Sessions</span><h4>Incident Response &amp; Continuity</h4><p>SANS PICERL &amp; NIST 800-61r3 containment drills, RFC 3227 Order of Volatility &amp; Chain of Custody, BCP/DRP, RPO/RTO &amp; 3-2-1-1-0 backups.</p></div>
          </div>
        </div>

        <div class="tier-panel" role="tabpanel" id="tpanel-4" aria-labelledby="tbtn-4" hidden>
          <div class="module-grid">
            <div class="module-card"><span class="module-code">M15 &middot; 11 Sessions</span><h4>Digital Forensics &amp; Deep IR</h4><p>Forensic imaging, Timeline/$MFT carving, Registry/Prefetch/Amcache forensics, Volatility 3 memory triage, PCAP carving &amp; static/dynamic triage.</p></div>
            <div class="module-card"><span class="module-code">M16 &middot; 7 Sessions</span><h4>Enterprise Network Security</h4><p>Enterprise DMZ architecture, dynamic ACLs &amp; zone-based policy, IPSec VPNs, DNS/BGP security, TLS decryption tradeoffs &amp; Zero-Trust NAC.</p></div>
            <div class="module-card"><span class="module-code">M17 &middot; 9 Sessions</span><h4>Authorised Security Testing</h4><p>Written RoE &amp; scoping, passive OSINT, active local enumeration, safe vulnerability validation, Windows/Linux privilege audit &amp; executive reporting.</p></div>
            <div class="module-card"><span class="module-code">M18 &middot; 8 Sessions</span><h4>Web &amp; API AppSec (OWASP 2025)</h4><p>Access control/IDOR, SQL/command injection patching, XSS/CSRF/SSRF, authentication/JWT engineering, GraphQL/REST API security &amp; Secure SDLC.</p></div>
            <div class="module-card"><span class="module-code">M19 &middot; 6 Sessions</span><h4>Cloud, Containers &amp; DevSecOps</h4><p>Shared Responsibility, IAM least privilege, VPC/storage hardening, rootless Docker, Kubernetes security posture, Terraform IaC auditing &amp; CloudTrail logs.</p></div>
            <div class="module-card"><span class="module-code">M20 &middot; 6 Sessions</span><h4>GRC, Risk, Audits &amp; Privacy</h4><p>Policy pyramids, SLE/ARO/ALE risk maths, NIST CSF 2.0 &amp; ISO 27001 SoA, PCI DSS v4.0, NDPA/GDPR DPIAs, vendor TPRM &amp; 5-C IT auditing.</p></div>
            <div class="module-card"><span class="module-code">M21 &middot; 5 Sessions</span><h4>Advanced SOC &amp; Threat Hunting</h4><p>Hypothesis-driven hunts, LotL &amp; persistence hunting, Kerberos/AD credential abuse telemetry, high-fidelity Sigma engineering &amp; SOAR playbooks.</p></div>
          </div>
        </div>

        <div class="tier-panel" role="tabpanel" id="tpanel-5" aria-labelledby="tbtn-5" hidden>
          <div class="module-grid">
            <div class="module-card"><span class="module-code">M22-S01 &middot; Capstone Part 1</span><h4>Live Track Simulation &amp; Evidence Triage</h4><p>Track-specific capstone environment (<em>Midnight Ledger, Silent Beacon, Fortress Zuma, Red Shield, Iron Vault, Nimbus Guard, or Trust Anchor</em>).</p></div>
            <div class="module-card"><span class="module-code">M22-S02 &middot; Capstone Part 2</span><h4>Executive Brief, Sanitisation &amp; Portfolio</h4><p>Redact sensitive lab artifacts cleanly, verify cryptographic evidence hashes, and deliver an executive debrief like a real practitioner.</p></div>
            <div class="module-card"><span class="module-code">M22-S03 &middot; Career Launch</span><h4>GitHub Portfolio, CV &amp; Mock Interview</h4><p>Structure a recruiter-ready GitHub portfolio, STAR interview stories, CV bullet verification, and realistic technical panel mock interviews.</p></div>
          </div>
        </div>
      </div>
    </section>

    <section class="section alt">
      <div class="container">
        <div class="section-header reveal">
          <p class="eyebrow">8 Career Specialisations</p>
          <h2>Shared Core + Role-Tailored Specialisation</h2>
          <p class="lede">Every learner builds the exact same 59-session Core (M00–M14) before branching—so you never need to guess blindly on Day 1.</p>
        </div>

        <div class="role-grid reveal">
          <div class="role-card"><span class="role-tag">[DFIR] &middot; 81 Sessions</span><h4>DFIR Engineer</h4><p class="small">121.5 live hrs &middot; Capstone: <em>Operation Midnight Ledger</em></p></div>
          <div class="role-card"><span class="role-tag">[SOC] &middot; 80 Sessions</span><h4>SOC Analyst &amp; Threat Hunter</h4><p class="small">120.0 live hrs &middot; Capstone: <em>Operation Silent Beacon</em></p></div>
          <div class="role-card"><span class="role-tag">[PEN] &middot; 79 Sessions</span><h4>Authorised Penetration Tester</h4><p class="small">118.5 live hrs &middot; Capstone: <em>Operation Red Shield</em></p></div>
          <div class="role-card"><span class="role-tag">[APPSEC] &middot; 75 Sessions</span><h4>Web &amp; API AppSec Engineer</h4><p class="small">112.5 live hrs &middot; Capstone: <em>Operation Iron Vault</em></p></div>
          <div class="role-card"><span class="role-tag">[NET] &middot; 74 Sessions</span><h4>Network Security Engineer</h4><p class="small">111.0 live hrs &middot; Capstone: <em>Operation Fortress Zuma</em></p></div>
          <div class="role-card"><span class="role-tag">[CLD] &middot; 74 Sessions</span><h4>Cloud &amp; DevSecOps Security</h4><p class="small">111.0 live hrs &middot; Capstone: <em>Operation Nimbus Guard</em></p></div>
          <div class="role-card"><span class="role-tag">[GRC] &middot; 72 Sessions</span><h4>GRC &amp; Privacy Analyst</h4><p class="small">108.0 live hrs &middot; Capstone: <em>Operation Trust Anchor</em></p></div>
          <div class="role-card"><span class="role-tag">[FULL] &middot; 114 Sessions</span><h4>Full All-Access Programme</h4><p class="small">171.0 live hrs &middot; Mastery across all 7 branches + Capstone</p></div>
        </div>

        <div class="education-cta reveal">
          <h4>Public Downloads &amp; Pricing Transparency</h4>
          <p>Download the complete PDF roadmaps below, or ask for a tailored local (NGN) or international (USD / GBP) schedule during your 45-minute trial call.</p>
          <div class="cta" style="justify-content:center;">
            <a class="btn btn-primary" href="downloads/LogicBase_1to1_Programme_and_Pricing_Guide.pdf" target="_blank" rel="noopener">Programme &amp; Pricing PDF</a>
            <a class="btn btn-secondary" href="downloads/00_Roadmaps_Overview.pdf" target="_blank" rel="noopener">8-Track Branching PDF</a>
            <a class="btn btn-ghost" href="track-selector.html">Find Your Track Online &rarr;</a>
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-header reveal">
          <p class="eyebrow eyebrow-warm">Frequently Asked Questions</p>
          <h2>Everything prospective learners &amp; parents ask</h2>
        </div>

        <div class="faq-list reveal">
          <details class="faq-item">
            <summary class="faq-trigger">
              <span>Do I need prior coding or IT experience before starting?</span>
              <span class="faq-icon" aria-hidden="true"></span>
            </summary>
            <div class="faq-details-body">
              No. Module M00 starts from hardware, binary/hex, file headers, and setting up your workstation together live on screen share. If you already hold IT, networking, Linux, or security fundamentals, you take our <strong>free 3-part AI-proof Placement &amp; Exemption Gate</strong> after the trial (offline SHA-256 HTML exam &ge; 80% Attempt 1 + hands-on challenge + 5-min live no-AI defence) covering Tier 1–3 (<code>CS-EXEMPT-TIER1..3</code> with per-module partial-skip credit) or individual prerequisite modules <code>M00</code>–<code>M14</code>.
            </div>
          </details>

          <details class="faq-item">
            <summary class="faq-trigger">
              <span>Do I have to pay extra monthly fees for TryHackMe, Hack The Box, or cloud sandboxes?</span>
              <span class="faq-icon" aria-hidden="true"></span>
            </summary>
            <div class="faq-details-body">
              Never. Every lab runs 100% locally and for free on your laptop using Kali Linux (WSL2/VM), Wireshark, Cisco Packet Tracer, OpenSSL, Python, and Logicbase's custom offline packet captures, logs, SQLite databases, and Mini-SIEM.
            </div>
          </details>

          <details class="faq-item">
            <summary class="faq-trigger">
              <span>What laptop specifications are recommended?</span>
              <span class="faq-icon" aria-hidden="true"></span>
            </summary>
            <div class="faq-details-body">
              Any 64-bit Windows 10/11, macOS, or Linux laptop with Core i5 / Ryzen 5 (or Apple Silicon), <strong>8 GB+ RAM</strong> (16 GB comfortable), and ~80 GB free SSD space. For the 45-minute trial lesson, zero downloads or installs are needed—it runs straight in your browser.
            </div>
          </details>

          <details class="faq-item">
            <summary class="faq-trigger">
              <span>Do you offer group classes, or is everything strictly 1-to-1?</span>
              <span class="faq-icon" aria-hidden="true"></span>
            </summary>
            <div class="faq-details-body">
              Everything is strictly 1-to-1 over live webcam and two-way screen share. That lets us slow down on tricky lab steps, debug your actual setup live, and tailor pacing around work, school, or exam deadlines.
            </div>
          </details>
        </div>
      </div>
    </section>"""
    return _render_page(
        slug="cybersecurity.html",
        title="1-to-1 Cybersecurity Academy | Labs, 7 Tracks & Capstones | Logicbase",
        description="Inspect all 23 modules and 114 offline labs across Logicbase's 1-to-1 Cybersecurity coaching programme: DFIR, SOC, Network Security, Pentesting, AppSec, Cloud & GRC.",
        body_html=body,
        schemas=schemas,
    )


# ---------------------------------------------------------------------------
# 3. DEDICATED ISC2 CC PAGE (isc2-cc.html)
# ---------------------------------------------------------------------------
def page_isc2_cc() -> str:
    schemas = [
        {
            "@context": "https://schema.org",
            "@type": "Course",
            "name": "Logicbase 1-to-1 ISC2 Certified in Cybersecurity (CC) Exam Prep Path",
            "description": "Cherry-picked 23-session hands-on lab path mapped 100% to all five official ISC2 CC exam domains (+7 optional networking pre-sprint sessions).",
            "provider": {"@type": "Organization", "name": "Logicbase Software & Educational Services", "url": f"{BASE_URL}/"},
            "courseMode": "online",
        },
        _breadcrumb("ISC2 CC Exam Prep", "isc2-cc.html"),
    ]
    body = """    <section class="page-hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="index.html">Home</a> <span aria-hidden="true">/</span>
          <a href="courses.html">1-to-1 Courses</a> <span aria-hidden="true">/</span>
          <span>ISC2 CC Exam Prep</span>
        </nav>
        <span class="status-badge available">Cherry-Picked Certification Track &middot; 100% 5-Domain Coverage</span>
        <h1>ISC2 Certified in Cybersecurity (CC) — Through Live Labs</h1>
        <p class="lede">Stop memorising flashcards you forget a week later. Follow a targeted <strong>23-session 1-to-1 path</strong> cherry-picked from our practitioner curriculum to hit every single official ISC2 CC domain hands-on—taught by an ISC2 CC certified engineer.</p>
        <div class="cta">
          <a class="btn btn-primary" href="contact.html?topic=isc2">Book 45-Min Trial &amp; Baseline Check</a>
          <a class="btn btn-secondary" href="downloads/09_ISC2_CC_Exam_Prep_Path.pdf" target="_blank" rel="noopener">Download 23-Session Syllabus PDF</a>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container split">
        <div class="reveal">
          <p class="eyebrow">Official Blueprint Coverage</p>
          <h2>Every exam weight covered with practical proof.</h2>
          <p>Why do many beginners stall on ISC2 CC scenario questions? Because reading definitions like <em>RBAC</em>, <em>DMZ</em>, <em>X.509</em>, or <em>RPO/RTO</em> isn't the same as configuring ACLs, inspecting certificates in OpenSSL, and calculating recovery windows yourself.</p>
          <div class="stats" style="margin-top:20px;">
            <div>
              <p class="stat">23 Sessions</p>
              <p class="small">Direct Exam Path (34.5 live hrs &middot; ~12 wks @ 2/wk)</p>
            </div>
            <div>
              <p class="stat">+7 Optional</p>
              <p class="small">Zero-Tech Networking Pre-Sprint if starting from scratch</p>
            </div>
          </div>
        </div>

        <div class="domain-bars reveal" aria-label="ISC2 CC Exam Domain Weights">
          <h3 style="margin:0 0 4px;">Official 5-Domain Exam Weights (100%)</h3>
          <div class="domain-row">
            <div class="domain-row-head"><span>Domain 1: Security Principles, Governance &amp; Risk</span><span>26% (6 Labs)</span></div>
            <div class="domain-track"><div class="domain-fill" style="width:26%; background:#0f172a;"></div></div>
          </div>
          <div class="domain-row">
            <div class="domain-row-head"><span>Domain 4: Network Security &amp; Defence</span><span>24% (5 Labs)</span></div>
            <div class="domain-track"><div class="domain-fill" style="width:24%; background:#0284c7;"></div></div>
          </div>
          <div class="domain-row">
            <div class="domain-row-head"><span>Domain 3: Access Controls Concepts</span><span>22% (2 Labs)</span></div>
            <div class="domain-track"><div class="domain-fill" style="width:22%; background:#6c5ce7;"></div></div>
          </div>
          <div class="domain-row">
            <div class="domain-row-head"><span>Domain 5: Security Operations &amp; Cryptography</span><span>18% (8 Labs)</span></div>
            <div class="domain-track"><div class="domain-fill" style="width:18%; background:#e84c22;"></div></div>
          </div>
          <div class="domain-row">
            <div class="domain-row-head"><span>Domain 2: BC/DR &amp; Incident Response</span><span>10% (2 Labs)</span></div>
            <div class="domain-track"><div class="domain-fill" style="width:10%; background:#059669;"></div></div>
          </div>
        </div>
      </div>
    </section>

    <section class="section alt">
      <div class="container">
        <div class="section-header reveal">
          <p class="eyebrow">Exact Session Mapping</p>
          <h2>The 23 Cherry-Picked Sessions (+7 Optional Pre-Sprint)</h2>
          <p class="lede">Every completed session earns full credit if you later continue into any Logicbase Career Specialisation.</p>
        </div>

        <div class="table-wrap reveal">
          <table class="data-table">
            <thead>
              <tr><th>Stage &amp; Domain</th><th>Weight</th><th>Sessions Included</th><th>What You Actually Do Live</th></tr>
            </thead>
            <tbody>
              <tr><td><strong>Optional Stage 0</strong><br>Zero-Tech Pre-Sprint</td><td>Prep</td><td><code>M00-S01</code> + <code>M02-S01..S06</code> (7 sess.)</td><td>Laptop setup, OSI/TCP-IP, ARP, IPv4 subnetting, TCP/UDP ports, DNS &amp; DHCP in Wireshark/Packet Tracer <em>(waive via our free 3-part <code>CS-EXEMPT-ISC2-NET</code> Stage 0 Networking Waiver Check)</em>.</td></tr>
              <tr><td><strong>Stage 1 &middot; Domain 1</strong><br>Security Principles</td><td>26%</td><td><code>M04-S01..S04</code> + <code>M20-S01..S02</code> (6 sess.)</td><td>CIA/DAD, AAA &amp; Non-Repudiation, Defence-in-Depth, Control Categories, Ethics &amp; Cyber Law, Policies/Standards &amp; Quantitative/Qualitative Risk.</td></tr>
              <tr><td><strong>Stage 2 &middot; Domain 3</strong><br>Access Controls</td><td>22%</td><td><code>M09-S01</code>, <code>M09-S03</code> (2 sess.)</td><td>Know/Have/Are MFA factors, TOTP visualiser, physical/logical controls, DAC/MAC/RBAC/ABAC, PAM/JIT, JML &amp; Zero Trust access reviews.</td></tr>
              <tr><td><strong>Stage 3 &middot; Domain 4</strong><br>Network Security</td><td>24%</td><td><code>M10-S01..S05</code> (5 sess.)</td><td>VLAN 802.1Q segmentation, DMZ design, Stateless ACLs vs Stateful NGFWs, VPNs (WireGuard/IPsec), Suricata IDS/IPS &amp; WPA2/WPA3 switch hardening.</td></tr>
              <tr><td><strong>Stage 4 &middot; Domain 5</strong><br>SecOps &amp; Crypto</td><td>18%</td><td><code>M08-S01..S04</code>, <code>M11-S01..S02</code>, <code>M12-S03</code>, <code>M13-S01</code> (8 sess.)</td><td>Hashing vs AES vs RSA/ECC, Digital Signatures, X.509 PKI &amp; TLS 1.3, Malware &amp; SPF/DKIM/DMARC phishing triage, CIS hardening, NTP &amp; centralised logs.</td></tr>
              <tr><td><strong>Stage 5 &middot; Domain 2</strong><br>BC, DR &amp; Incident Resp.</td><td>10%</td><td><code>M14-S01</code>, <code>M14-S03</code> (2 sess.)</td><td>SANS PICERL / NIST 800-61 containment drills, BCP vs DRP, RPO/RTO maths &amp; 3-2-1-1-0 backup verification drills.</td></tr>
            </tbody>
          </table>
        </div>

        <div class="education-cta reveal">
          <h4>Exam-Day Blueprint + Next Step</h4>
          <p>Official exam format: <strong>100 multiple-choice questions &middot; 2 hours &middot; linear navigation (no going back) &middot; 700/1000 passing score</strong>. Download the complete printable path or book your 45-minute trial—and take the free 3-part <code>CS-EXEMPT-ISC2-NET</code> Stage 0 Waiver Check (offline exam &ge; 80% Attempt 1 + hands-on challenge + 5-min live defence) if you already know networking basics and want the direct 23-session start.</p>
          <div class="cta" style="justify-content:center;">
            <a class="btn btn-primary" href="contact.html?topic=isc2">Book 45-Min Trial Session</a>
            <a class="btn btn-secondary" href="downloads/09_ISC2_CC_Exam_Prep_Path.pdf" target="_blank" rel="noopener">Download ISC2 CC PDF Syllabus</a>
          </div>
        </div>
      </div>
    </section>"""
    return _render_page(
        slug="isc2-cc.html",
        title="ISC2 CC Exam Prep Path (23 Live Labs) | Logicbase 1-to-1",
        description="Pass ISC2 Certified in Cybersecurity (CC) through 23 hands-on 1-to-1 sessions mapped 100% to all 5 official exam domains. Zero flashcards cramming.",
        body_html=body,
        schemas=schemas,
    )


# ---------------------------------------------------------------------------
# 3B. PYTHON, DATA ANALYSIS & BACKEND ENGINEERING (python.html)
# ---------------------------------------------------------------------------
def page_python() -> str:
    schemas = [
        {
            "@context": "https://schema.org",
            "@type": "Course",
            "name": "Logicbase 1-to-1 Python, Data Analysis & Backend Coaching",
            "description": "Code-first, strictly 1-to-1 60-session Python academy covering Core OOP, Pandas data analysis, SQLite SQL, scipy inferential statistics, scikit-learn intro ML, automation, and OWASP-hardened FastAPI/SQLAlchemy/Docker Backend Engineering.",
            "provider": {"@type": "Organization", "name": "Logicbase Software & Educational Services", "url": f"{BASE_URL}/"},
            "courseMode": "online",
            "educationalLevel": "Beginner to Practitioner",
        },
        _breadcrumb("Python, Data & Backend", "python.html"),
    ]
    body = """    <section class="page-hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="index.html">Home</a> <span aria-hidden="true">/</span>
          <a href="courses.html">1-to-1 Courses</a> <span aria-hidden="true">/</span>
          <span>Python, Data &amp; Backend</span>
        </nav>
        <span class="status-badge available">Flagship Programme &middot; Strictly 1-to-1 &middot; Code-First &amp; Lab-First</span>
        <h1>Python, Data Analysis &amp; Backend Engineering — Through Live Coding</h1>
        <p class="lede">Stop trapping yourself in passive video tutorials. Watch live Python code written, broken, and debugged in real time—then share your screen to solve messy real-world datasets, document your functions cleanly (PEP 257), and push every project to GitHub from Session 1.</p>
        <div class="cta">
          <a class="btn btn-primary" href="contact.html?topic=python">Book Free 45-Min Python Trial</a>
          <a class="btn btn-secondary" href="downloads/LogicBase_Python_1to1_Programme_Guide.pdf" target="_blank" rel="noopener">Programme &amp; Tuition PDF</a>
          <a class="btn btn-ghost" href="downloads/02_DATA_Python_for_Data_Analysis_and_Automation.pdf" target="_blank" rel="noopener">Data Track Roadmap PDF</a>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-header reveal">
          <p class="eyebrow">Full Curriculum Transparency &middot; v2.0 Complete</p>
          <h2>60 Built Labs + Trial Workbench — Inspect Every Stage</h2>
          <p class="lede">Every single session across Stage A Core (18), Stage B Data, Stats &amp; ML (22), and Stage C Secure Backend SWE (20) is <strong>100% built and ready now</strong>—with adaptive Core Floor, Target &amp; Stretch labs.</p>
        </div>

        <div class="tier-tabs" id="py-tier-tabs" role="tablist" aria-label="Python Curriculum Stages">
          <button type="button" class="tier-tab-btn" role="tab" id="py-t1" aria-selected="true" aria-controls="py-p1">Stage A: Shared Python Core (M00–M04 · 18)</button>
          <button type="button" class="tier-tab-btn" role="tab" id="py-t2" aria-selected="false" aria-controls="py-p2">Stage B (Flagship): Data, Stats &amp; ML (M05–M10 · 22)</button>
          <button type="button" class="tier-tab-btn" role="tab" id="py-t3" aria-selected="false" aria-controls="py-p3">Stage C (Ready Now): Secure Backend SWE (M11–M15 · 20)</button>
          <button type="button" class="tier-tab-btn" role="tab" id="py-t4" aria-selected="false" aria-controls="py-p4">Free 45-Min Trial: Operation Revenue Leak</button>
        </div>

        <div class="tier-panel" role="tabpanel" id="py-p1" aria-labelledby="py-t1">
          <div class="module-grid">
            <div class="module-card"><span class="module-code">M00 &middot; 3 Sessions</span><h4>Workstation, GitHub Day-1 &amp; Strings</h4><p>Install Python 3.12+ &amp; VS Code, launch your <code>my-python-journey</code> repo (<code>S01</code>), build a <em>SwiftHaul</em> VAT calculator (<code>S02</code>), and clean 15 garbled <em>ZumaMart</em> strings (<code>S03</code>).</p></div>
            <div class="module-card"><span class="module-code">M01 &middot; 4 Sessions</span><h4>Logic, Loops &amp; Debugging Mindset</h4><p>Booleans &amp; triage rules (<code>S01</code>), pure <code>for</code> accumulators (<code>S02</code>), dedicated <code>while</code>/<code>break</code>/<code>continue</code> &amp; nested loops (<code>S03</code>), and VS Code breakpoints + <code>try/except</code> fuel rescue (<code>S04</code>).</p></div>
            <div class="module-card"><span class="module-code">M02 &middot; 4 Sessions</span><h4>Structures, Functions, Docs &amp; AI Review</h4><p>Lists/tuples &amp; comprehensions (<code>S01</code>), dicts/sets clinic lookup (<code>S02</code>), typed functions with <strong>PEP 257 docstrings</strong> (<code>S03</code>), and <strong>Official Docs &amp; Verify-First AI Assistants</strong> (<code>S04</code>).</p></div>
            <div class="module-card"><span class="module-code">M03 &middot; 3 Sessions</span><h4>Files, Regex, <code>venv</code>, PRs &amp; CLI Milestone</h4><p><code>pathlib</code>, CSV/JSON &amp; practical <code>re</code> regex (<code>S01</code>), virtual environments &amp; Git branches/PRs (<code>S02</code>), and the <strong>150-Row <em>SwiftHaul</em> Expense Cleaner CLI</strong> milestone (<code>S03</code>).</p></div>
            <div class="module-card"><span class="module-code">M04 &middot; 4 Sessions</span><h4>OOP, Generators, Decorators &amp; Clinic</h4><p>Classes &amp; <em>Wallet</em>/<em>Shipment</em> modelling (<code>S01</code>), <code>@dataclass</code>, <code>@property</code> &amp; composition (<code>S02</code>), lazy <code>yield</code> generators &amp; <code>@wraps</code> decorators (<code>S03</code>), recursion &amp; <strong>Core Consolidation Clinic</strong> (<code>S04</code>).</p></div>
          </div>
        </div>

        <div class="tier-panel" role="tabpanel" id="py-p2" aria-labelledby="py-t2" hidden>
          <div class="module-grid">
            <div class="module-card"><span class="module-code">M05 &middot; 4 Sessions</span><h4>JupyterLab, NumPy &amp; Pandas Practice</h4><p>Vectorised NumPy SLA notebook (<code>S01</code>), <em>MetroMed</em> CSV audit (<code>S02</code>), <code>.loc</code>/<code>.iloc</code> risk filters (<code>S03</code>), plus extra Pandas drill: <code>.assign()</code>, <code>np.select()</code>, ranking &amp; docs lookup (<code>S04</code>).</p></div>
            <div class="module-card"><span class="module-code">M06 &middot; 4 Sessions</span><h4>Data Cleaning, Reshaping &amp; Merges</h4><p>Dirty <code>₦</code>/<code>TBD</code> currency &amp; timestamp dedup (<code>1,600 &rarr; 1,446</code>, <code>S01</code>), mixed dates &amp; features (<code>S02</code>), <code>groupby</code>/<code>pivot_table</code>/<code>melt()</code> (<code>S03</code>), and multi-table <code>merge</code> cardinality audits (<code>S04</code>).</p></div>
            <div class="module-card"><span class="module-code">M07 &middot; 3 Sessions</span><h4>Analytical SQL with SQLite &amp; Python</h4><p>Query 5-table <code>kudapay_operations.db</code> (<code>S01</code>), catch 6 zero-settled merchants via <code>LEFT JOIN</code> (<code>S02</code>), and run CTEs, <code>DENSE_RANK()</code> &amp; parameterised <code>pd.read_sql_query</code> (<code>S03</code>).</p></div>
            <div class="module-card"><span class="module-code">M08 &middot; 4 Sessions</span><h4>Inferential Statistics &amp; Intro ML</h4><p>Skew, IQR outliers &amp; <strong>95% confidence intervals</strong> (<code>S01</code>), <strong><code>scipy</code> A/B hypothesis tests</strong> (<code>S02</code>), correlation vs causation &amp; <code>LinearRegression</code> (<code>S03</code>), and classification pitfalls: leakage, overfitting &amp; F1 (<code>S04</code>).</p></div>
            <div class="module-card"><span class="module-code">M09 &middot; 4 Sessions</span><h4>Storyboards, Excel &amp; REST APIs</h4><p>Matplotlib/Seaborn exploratory charts (<code>S01</code>), 300-DPI executive storyboard (<code>S02</code>), automated multi-tab <code>openpyxl</code> Excel pipelines (<code>S03</code>), and local REST API HTML briefings (<code>S04</code>).</p></div>
            <div class="module-card"><span class="module-code">M10 &middot; 3 Sessions</span><h4>Portfolio Capstone &amp; Career Launch</h4><p>Reconcile <strong>4 sources</strong> (CSV, Excel, SQLite, JSON), verify Pandas vs SQLite parity + <strong>Welch <em>t</em>-test &amp; 95% CIs</strong>, deliver an 8-min walkthrough, and pass a live interview drill.</p></div>
          </div>
        </div>

        <div class="tier-panel" role="tabpanel" id="py-p3" aria-labelledby="py-t3" hidden>
          <div class="module-grid">
            <div class="module-card"><span class="module-code">M11 &middot; 4 Sessions</span><h4>Architecture, <code>pytest</code> &amp; AI Review</h4><p>Layered <code>router &rarr; service &rarr; repo</code>, custom exceptions &amp; <code>logging</code> (<code>S01</code>), <code>pytest</code> + mutation testing (<code>S02</code>), fixtures, <code>tmp_path</code> &amp; mocking (<code>S03</code>), <code>pyproject.toml</code>, <code>ruff</code>, typing &amp; AI PR review (<code>S04</code>).</p></div>
            <div class="module-card"><span class="module-code">M12 &middot; 4 Sessions</span><h4>3NF, SQLAlchemy 2.0 &amp; Migrations</h4><p>3NF schemas, FKs, indexes &amp; <code>EXPLAIN</code> (<code>S01</code>), typed SQLAlchemy 2.0 models (<code>S02</code>), ACID transfer rollbacks &amp; <code>Alembic</code> migrations (<code>S03</code>), fixing <code>N+1</code> storms (<code>13 &rarr; 2</code>) &amp; pagination (<code>S04</code>).</p></div>
            <div class="module-card"><span class="module-code">M13 &middot; 4 Sessions</span><h4>Modern REST APIs with FastAPI</h4><p>HTTP/REST verbs &amp; FastAPI service (<code>S01</code>), strict Pydantic v2 <code>Create</code>/<code>Read</code> schemas &amp; validators (<code>S02</code>), <code>Depends(get_db)</code> filtering &amp; pagination (<code>S03</code>), and isolated <code>TestClient</code> integration tests (<code>S04</code>).</p></div>
            <div class="module-card"><span class="module-code">M14 &middot; 4 Sessions</span><h4>Auth, RBAC &amp; OWASP API Security</h4><p><code>PBKDF2</code>/<code>Argon2id</code> password hashing (<code>S01</code>), <code>PyJWT</code> access/refresh tokens (<code>S02</code>), RBAC (<code>401</code> vs <code>403</code>) &amp; live <code>IDOR</code>/<code>BOLA</code> patching (<code>S03</code>), OWASP API Top 10, rate limits, CORS &amp; secret scanning (<code>S04</code>).</p></div>
            <div class="module-card"><span class="module-code">M15 &middot; 4 Sessions</span><h4>Docker &amp; <em>KudaPay Ledger API</em> Capstone</h4><p>Multi-stage non-root <code>Dockerfile</code> &amp; Compose (<code>S01</code>), config hygiene, redacted JSON logs &amp; <code>/health</code> probes (<code>S02</code>), idempotent <strong><em>KudaPay Ledger API</em></strong> capstone (<code>S03</code>), audit, 8-min demo &amp; 4-bug interview fix (<code>S04</code>).</p></div>
          </div>
        </div>

        <div class="tier-panel" role="tabpanel" id="py-p4" aria-labelledby="py-t4" hidden>
          <div class="module-grid">
            <div class="module-card"><span class="module-code">Zero Installs Required &middot; Clue 1</span><h4>ZM-104 Duplicate Order (₦48,000)</h4><p>Toggle live Python filters inside your browser workbench to spot double-counted checkout records cleanly with <code>seen = set()</code> and <code>drop_duplicates(subset=['order_id'])</code>.</p></div>
            <div class="module-card"><span class="module-code">Live Validation &middot; Clue 2</span><h4>ZM-107 Negative Price Glitch (-₦22,500)</h4><p>See why silent negative values corrupt revenue totals—and catch defective rows instantaneously with explicit defensive guards.</p></div>
            <div class="module-card"><span class="module-code">Business Logic &middot; Clue 3</span><h4>ZM-111 Expired Promo Leak (₦14,000)</h4><p>Expose an expired <code>XMAS2024</code> coupon quietly draining ₦14,000 on 2025 sales—bringing total audited leakage caught in 15 minutes to <strong>₦84,500</strong>, followed by your 8-Q Track Match.</p></div>
          </div>
        </div>
      </div>
    </section>

    <section id="backend" class="section alt">
      <div class="container">
        <div class="section-header reveal">
          <p class="eyebrow">Project-Driven Live Coaching &middot; Available Now</p>
          <h2>1-to-1 Backend Engineering &amp; API Coaching</h2>
          <p class="lede">Already aiming directly at backend web development, uni software projects, or portfolio APIs? Book 1-to-1 live coaching tailored to your target stack today.</p>
        </div>

        <div class="pillars reveal">
          <div class="pillar">
            <h3>Production REST APIs</h3>
            <p>Build real endpoints, layered services, validation, and frontend-to-backend integrations in <strong>Python (Django or FastAPI)</strong> or <strong>Node.js (NestJS)</strong>—focusing deeply on one stack so you never feel overwhelmed.</p>
          </div>
          <div class="pillar">
            <h3>Pragmatic SQL &amp; NoSQL Databases</h3>
            <p>Learn how to choose and model the right database for the problem across <strong>PostgreSQL, SQLite, MySQL, and MongoDB</strong>—writing clean schemas, joins, migrations, and safe queries.</p>
          </div>
          <div class="pillar">
            <h3>Auth, Security &amp; GitHub Workflow</h3>
            <p>Implement login/signup, password hashing, JWT/sessions, role-based access control, Git branches/PRs, and real traceback debugging on live screen share.</p>
          </div>
        </div>

        <div class="education-cta reveal" style="margin-top:32px;">
          <h4>100% Built &amp; Ready Now — Structured 38-Session Track or Bespoke Coaching</h4>
          <p>Enrol immediately in our complete <strong>38-session Secure Backend SWE Track (<code>M00–M04</code> + <code>M11–M15</code>)</strong>, skip ahead via the <strong>20-session Fast-Track (<code>M11–M15</code>)</strong> after passing our free 3-part <code>PY-EXEMPT-CORE</code> gate (with per-module partial-skip credit across <code>M00</code>–<code>M04</code>), or book bespoke Django / Node.js / SQL / NoSQL API mentoring.</p>
          <div class="cta" style="justify-content:center;">
            <a class="btn btn-primary" href="contact.html?topic=backend">Book Free 45-Min Backend Trial &rarr;</a>
            <a class="btn btn-secondary" href="downloads/03_SWE_Secure_Backend_Engineering_Track.pdf" target="_blank" rel="noopener">Backend Track Roadmap PDF</a>
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-header reveal">
          <p class="eyebrow eyebrow-warm" id="py-tuition-heading">Transparent Pricing &amp; Zero Lock-In</p>
          <h2>Know Your Exact Tuition Liability Upfront</h2>
          <p class="lede">Billed cleanly at <strong>₦12,000/hr base rate</strong> (<strong>₦18,000</strong> per structured 90-min session) with <strong>5h (₦55,000)</strong> and <strong>10h (₦105,000)</strong> prepaid pack savings up to <strong>12.5%</strong>. International learners may request USD / GBP rates directly.</p>
        </div>

        <div tabindex="0" role="region" aria-labelledby="py-tuition-heading" class="table-wrap reveal">
          <table class="data-table">
            <caption class="sr-only">Exact total tuition liability by selected Python and Backend coaching track</caption>
            <thead>
              <tr>
                <th scope="col">Selected Track</th>
                <th scope="col">Sessions &amp; Hours</th>
                <th scope="col">Standard Total (₦12k/hr)</th>
                <th scope="col">Best Prepaid Pack Total</th>
                <th scope="col">Monthly Pace (2&times;90m/wk)</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <th scope="row">Track 1: Shared Python Core (M00–M04)</th>
                <td>18 sessions &middot; 27 hrs (~9 wks)</td>
                <td><strong>₦324,000</strong></td>
                <td><strong>₦289,000</strong> (2&times;10h + 1&times;5h + 2&times;1h &middot; Save ₦35k)</td>
                <td>₦144,000/mo (~₦126k w/ packs)</td>
              </tr>
              <tr>
                <th scope="row">Track 2 (Flagship): Data, Stats &amp; ML (M00–M10)</th>
                <td>40 sessions &middot; 60 hrs (~5 mos)</td>
                <td><strong>₦720,000</strong></td>
                <td><strong>₦630,000</strong> (6&times;10h &middot; Save ₦90k)</td>
                <td>₦144,000/mo (~₦126k w/ packs)</td>
              </tr>
              <tr>
                <th scope="row">Track 2B: Fast-Track Data Branch Only (M05–M10)</th>
                <td>22 sessions &middot; 33 hrs (~2.75 mos)</td>
                <td><strong>₦396,000</strong></td>
                <td><strong>₦351,000</strong> (3&times;10h + 3&times;1h &middot; Save ₦45k)</td>
                <td>₦144,000/mo (~₦126k w/ packs)</td>
              </tr>
              <tr>
                <th scope="row">Track 3 (Ready Now): Secure Backend SWE (M00–M04 + M11–M15)</th>
                <td>38 sessions &middot; 57 hrs (~4.75 mos)</td>
                <td><strong>₦684,000</strong></td>
                <td><strong>₦604,000</strong> (5&times;10h + 1&times;5h + 2&times;1h &middot; Save ₦80k)</td>
                <td>₦144,000/mo (~₦126k w/ packs)</td>
              </tr>
              <tr>
                <th scope="row">Track 3B: Fast-Track Backend Branch Only (M11–M15)</th>
                <td>20 sessions &middot; 30 hrs (~2.5 mos)</td>
                <td><strong>₦360,000</strong></td>
                <td><strong>₦315,000</strong> (3&times;10h &middot; Save ₦45k)</td>
                <td>₦144,000/mo (~₦126k w/ packs)</td>
              </tr>
              <tr>
                <th scope="row">Track 4: Complete Dual-Branch Practitioner (M00–M15)</th>
                <td>60 sessions &middot; 90 hrs (~7.5 mos)</td>
                <td><strong>₦1,080,000</strong></td>
                <td><strong>₦945,000</strong> (9&times;10h &middot; Save ₦135k)</td>
                <td>₦144,000/mo (~₦126k w/ packs)</td>
              </tr>
            </tbody>
          </table>
        </div>

        <div class="downloads-grid reveal" style="margin-top:28px;">
          <a class="download-card" href="downloads/LogicBase_Python_1to1_Programme_Guide.pdf" target="_blank" rel="noopener">
            <span class="dl-tag">Free PDF &middot; Full Pricing</span>
            <strong>Python Programme &amp; Tuition Guide</strong>
            <span class="small">Side-by-side track totals, prepaid pack mixes, module pricing, and hardware guide.</span>
            <span class="link">Open Brochure PDF &rarr;</span>
          </a>
          <a class="download-card" href="downloads/02_DATA_Python_for_Data_Analysis_and_Automation.pdf" target="_blank" rel="noopener">
            <span class="dl-tag">Free PDF &middot; 40 Sessions</span>
            <strong>Data, Stats &amp; ML Track Roadmap</strong>
            <span class="small">Pandas, SQL, scipy A/B tests, scikit-learn ML, automation &amp; 4-source ZumaMart Capstone.</span>
            <span class="link">Open Data PDF &rarr;</span>
          </a>
          <a class="download-card" href="downloads/03_SWE_Secure_Backend_Engineering_Track.pdf" target="_blank" rel="noopener">
            <span class="dl-tag">Free PDF &middot; 38 Sessions</span>
            <strong>Secure Backend SWE Roadmap</strong>
            <span class="small">pytest, SQLAlchemy 2.0, FastAPI, JWT/OWASP security, Docker &amp; KudaPay Ledger API.</span>
            <span class="link">Open Backend PDF &rarr;</span>
          </a>
          <a class="download-card" href="downloads/00_Python_Roadmaps_Overview.pdf" target="_blank" rel="noopener">
            <span class="dl-tag">Free PDF &middot; All 60 Sessions</span>
            <strong>Python Track Comparison Map</strong>
            <span class="small">Visual flowchart comparing Core (18), Data (40), Backend (38) &amp; Full (60) paths.</span>
            <span class="link">Open Overview PDF &rarr;</span>
          </a>
        </div>
      </div>
    </section>

    <section class="section alt">
      <div class="container">
        <div class="section-header reveal">
          <p class="eyebrow">Common Questions</p>
          <h2>Everything Python &amp; Backend learners ask</h2>
        </div>

        <div class="faq-list reveal">
          <details class="faq-item">
            <summary class="faq-trigger">
              <span>Do I need any prior programming or Excel experience before joining?</span>
              <span class="faq-icon" aria-hidden="true"></span>
            </summary>
            <div class="faq-details-body">
              No. Stage A Core (<code>M00-S01</code>) assumes zero prior coding—we install Python 3.12+, VS Code, and Git together live on screen share. If you already write Python classes, virtual environments, and Git branches/PRs comfortably, take our <strong>free 3-part AI-proof Placement &amp; Exemption Gate</strong> after the trial (offline SHA-256 HTML exam &ge; 80% Attempt 1 + hands-on challenge + 5-min live no-AI defence): <code>PY-EXEMPT-CORE</code> skips Core into <code>M05-S01</code> (Data) or <code>M11-S01</code> (Backend) with per-module partial-skip credit, and individual gates cover <code>M00</code>–<code>M09</code> &amp; <code>M11</code>–<code>M14</code> (capstones <code>M10</code> and <code>M15</code> are always built live).
            </div>
          </details>

          <details class="faq-item">
            <summary class="faq-trigger">
              <span>Why does Data Analysis teach SQLite SQL—and do you also teach PostgreSQL, MySQL &amp; MongoDB?</span>
              <span class="faq-icon" aria-hidden="true"></span>
            </summary>
            <div class="faq-details-body">
              In the Data Analysis track (<code>M07</code>), standard SQL queries (<code>JOIN</code>, CTEs, <code>DENSE_RANK()</code>) run locally on SQLite with zero server setup and transfer directly to PostgreSQL and MySQL. Inside our 1-to-1 Backend Engineering track (<code>M12</code>–<code>M15</code>) and bespoke coaching, we work across <strong>SQLite, PostgreSQL, MySQL, and MongoDB</strong> depending on what fits the system best.
            </div>
          </details>

          <details class="faq-item">
            <summary class="faq-trigger">
              <span>Do I have to pay the entire track cost (₦604,000–₦720,000) upfront?</span>
              <span class="faq-icon" aria-hidden="true"></span>
            </summary>
            <div class="faq-details-body">
              Never. You have zero lump-sum lock-in—pay <strong>session-by-session</strong> (₦18,000 per 90-min session), <strong>module-by-module</strong> (₦54,000 for 3-session modules; ₦72,000 for 4-session modules), or save up to 12.5% with optional <strong>5-hour (₦55,000)</strong> and <strong>10-hour (₦105,000)</strong> packs. Choosing 1 steady session per week keeps spend around ₦66,000–₦72,000/month.
            </div>
          </details>

          <details class="faq-item">
            <summary class="faq-trigger">
              <span>What laptop do I need, and are there paid software subscriptions?</span>
              <span class="faq-icon" aria-hidden="true"></span>
            </summary>
            <div class="faq-details-body">
              Any Windows 10/11, macOS 12+, or Linux laptop with <strong>8 GB+ RAM</strong> (16 GB &amp; 40 GB SSD comfortable for Docker in <code>M15</code> Backend) and 20 GB free SSD space works smoothly. All tools—Python, VS Code, Git, JupyterLab, NumPy, Pandas, <code>scipy</code>, <code>scikit-learn</code>, SQLite, Matplotlib, Seaborn, <code>openpyxl</code>, <code>pytest</code>, SQLAlchemy, FastAPI, and Docker Compose—are 100% free.
            </div>
          </details>

          <details class="faq-item">
            <summary class="faq-trigger">
              <span>How do GitHub portfolios and offline verification checkers work without paid CI?</span>
              <span class="faq-icon" aria-hidden="true"></span>
            </summary>
            <div class="faq-details-body">
              In Session 1 you create one normal GitHub repository via VS Code sign-in. Every session bundle includes an offline Python script (<code>check_M##_S##.py</code>) that verifies your script outputs, edge cases, and PEP 257 docstrings locally before you push cleanly to GitHub.
            </div>
          </details>
        </div>
      </div>
    </section>"""
    return _render_page(
        slug="python.html",
        title="1-to-1 Python, Data Analysis & Backend Coaching | Logicbase",
        description="Code-first 1-to-1 coaching in Python, Pandas, SQL, workflow automation, and Backend APIs (Django, FastAPI, Node.js, SQL & NoSQL). Transparent NGN tuition & free 45-min trial.",
        body_html=body,
        schemas=schemas,
    )


# ---------------------------------------------------------------------------
# 4. SCALABLE COURSE CATALOGUE (courses.html)
# ---------------------------------------------------------------------------
def page_courses() -> str:
    schemas = [
        {
            "@context": "https://schema.org",
            "@type": "ItemList",
            "name": "Logicbase 1-to-1 Course Catalogue",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Cybersecurity, Networking & Linux Coaching", "url": f"{BASE_URL}/cybersecurity.html"},
                {"@type": "ListItem", "position": 2, "name": "Python for Data Analysis, Statistics & ML (40 Labs)", "url": f"{BASE_URL}/python.html"},
                {"@type": "ListItem", "position": 3, "name": "Secure Backend Engineering SWE Track (38 Labs)", "url": f"{BASE_URL}/python.html#backend"},
                {"@type": "ListItem", "position": 4, "name": "ISC2 CC Exam Prep Path (23 Sessions)", "url": f"{BASE_URL}/isc2-cc.html"},
                {"@type": "ListItem", "position": 5, "name": "Chess, Board Games & Strategic Coaching", "url": f"{BASE_URL}/chess-and-strategy.html"},
                {"@type": "ListItem", "position": 6, "name": "JavaScript & Modern Web Engineering (Coming Soon)", "url": f"{BASE_URL}/contact.html?topic=upcoming"},
            ],
        },
        _breadcrumb("1-to-1 Courses", "courses.html"),
    ]
    body = """    <section class="page-hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="index.html">Home</a> <span aria-hidden="true">/</span> <span>1-to-1 Course Catalogue</span>
        </nav>
        <span class="status-badge available">100% Strictly 1-to-1 &middot; Lab-First Catalogue</span>
        <h1>All 1-to-1 Courses &amp; Coaching Pathways</h1>
        <p class="lede">Every Logicbase course runs strictly 1-to-1 over live webcam and screen share—no group crowds. Filter our active offerings and upcoming engineering tracks below.</p>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="filter-pills" id="catalogue-filters" role="group" aria-label="Filter courses by category">
          <button type="button" class="filter-btn" data-filter="all" aria-pressed="true">All Offerings (8)</button>
          <button type="button" class="filter-btn" data-filter="available" aria-pressed="false">Available Now (7)</button>
          <button type="button" class="filter-btn" data-filter="cyber" aria-pressed="false">Cybersecurity (2)</button>
          <button type="button" class="filter-btn" data-filter="python" aria-pressed="false">Python &amp; Backend (3)</button>
          <button type="button" class="filter-btn" data-filter="strategy" aria-pressed="false">Chess &amp; Strategy (2)</button>
          <button type="button" class="filter-btn" data-filter="upcoming" aria-pressed="false">Coming Soon (1)</button>
        </div>
        <p id="catalog-count" class="small" aria-live="polite" style="margin-bottom:20px; font-weight:600;">Showing 8 of 8 1-to-1 offerings</p>

        <div class="track-grid">
          <article class="track-card catalog-card" data-tags="available cyber">
            <span class="status-badge available">Available Now &middot; 1-to-1</span>
            <h3>Cybersecurity Career Tracks (7 Branches)</h3>
            <p>72–81 structured lab sessions from zero tech to mid-level readiness in DFIR, SOC, Network Security, Pentesting, AppSec, Cloud, or GRC.</p>
            <ul class="feature-benefits">
              <li>100% free local labs &amp; offline student packs</li>
              <li>Ends with live Capstone + CV/Interview sprint</li>
            </ul>
            <p style="margin-top:16px;"><a class="link" href="cybersecurity.html">Explore full 114-session curriculum &rarr;</a></p>
          </article>

          <article class="track-card catalog-card" data-tags="available python">
            <span class="status-badge available">Available Now &middot; 40 Labs</span>
            <h3>Python for Data Analysis, Statistics &amp; ML</h3>
            <p>40 structured 1-to-1 live-coding labs covering Python 3.12+, OOP, Pandas, SQLite SQL, <code>scipy</code> A/B tests, <code>scikit-learn</code> ML, visualisations &amp; Excel/API automation.</p>
            <ul class="feature-benefits">
              <li>Day-1 GitHub repo, AI/docs review &amp; PEP 257 docstrings</li>
              <li>22-session Fast-Track (<code>M05–M10</code>) for coders</li>
            </ul>
            <p style="margin-top:16px;"><a class="link" href="python.html">Explore 40-session Data track &rarr;</a></p>
          </article>

          <article class="track-card catalog-card" data-tags="available python">
            <span class="status-badge available">Available Now &middot; 1-to-1</span>
            <h3>Backend Engineering &amp; APIs Coaching</h3>
            <p>Project-driven 1-to-1 coaching on REST APIs (Django, FastAPI, Node.js/NestJS), SQL &amp; NoSQL databases (PostgreSQL, MySQL, SQLite, MongoDB), and Auth.</p>
            <ul class="feature-benefits">
              <li>Live screen-shared builds &amp; GitHub PR reviews</li>
              <li>Stage A Python Core ready immediately for beginners</li>
            </ul>
            <p style="margin-top:16px;"><a class="link" href="python.html#backend">Explore 1-to-1 backend coaching &rarr;</a></p>
          </article>

          <article class="track-card catalog-card" data-tags="available cyber">
            <span class="status-badge available">Available Now &middot; 1-to-1</span>
            <h3>ISC2 CC Exam Prep Path (23 Sessions)</h3>
            <p>Cherry-picked practical lab sprint mapped 100% to all 5 official ISC2 Certified in Cybersecurity domains (+7 optional networking sessions).</p>
            <ul class="feature-benefits">
              <li>Full credit toward any career track later</li>
              <li>Interactive offline quizzes &amp; domain checks</li>
            </ul>
            <p style="margin-top:16px;"><a class="link" href="isc2-cc.html">Inspect 23-session path &rarr;</a></p>
          </article>

          <article class="track-card catalog-card" data-tags="available strategy">
            <span class="status-badge available">Available Now &middot; 1-to-1</span>
            <h3>Chess &amp; Scrabble Strategy Coaching</h3>
            <p>Personalised 1-to-1 openings, middlegame tactics, endgames, Scrabble strategy, and analytical calculation taught since 2015.</p>
            <ul class="feature-benefits">
              <li>Beginners to tournament preparation</li>
              <li>Online webcam or local arrangement</li>
            </ul>
            <p style="margin-top:16px;"><a class="link" href="chess-and-strategy.html">Explore strategy coaching &rarr;</a></p>
          </article>

          <article class="track-card catalog-card" data-tags="available strategy">
            <span class="status-badge available">Available Now &middot; Ages 6+</span>
            <h3>Children's Digital Literacy &amp; Beginner Coding</h3>
            <p>Typing accuracy, safe computer skills, visual problem-solving logic, and first Python programs tailored gently to each child's pace.</p>
            <ul class="feature-benefits">
              <li>Clear progress notes shared with parents</li>
              <li>Hands-on mini projects every lesson</li>
            </ul>
            <p style="margin-top:16px;"><a class="link" href="chess-and-strategy.html#kids">See young learner curriculum &rarr;</a></p>
          </article>

          <article class="track-card catalog-card" data-tags="available python">
            <span class="status-badge available">Available Now &middot; 38 Labs</span>
            <h3>Secure Backend SWE Structured Track (M11–M15)</h3>
            <p>Complete 38-session track (18 Core + 20 Backend): <code>pytest</code>, 3NF/SQLAlchemy 2.0/Alembic, FastAPI, Argon2/JWT/RBAC/OWASP API security, Docker &amp; KudaPay Ledger API.</p>
            <ul class="feature-benefits">
              <li>20-session Fast-Track (<code>M11–M15</code>) for experienced coders</li>
              <li>Live exploit-and-patch security labs included</li>
            </ul>
            <p style="margin-top:16px;"><a class="link" href="python.html#backend">Explore 38-session Backend track &rarr;</a></p>
          </article>

          <article class="track-card catalog-card upcoming-card" data-tags="upcoming">
            <span class="status-badge coming-soon">Coming Soon &middot; 1-to-1</span>
            <h3>JavaScript &amp; Modern Web Engineering</h3>
            <p>Semantic HTML, modern responsive CSS, core JavaScript, DOM events, async APIs, and accessible frontend fundamentals without shortcuts.</p>
            <ul class="feature-benefits">
              <li>Understand how browsers &amp; state truly work</li>
              <li>Real UI builds &amp; browser debugging drills</li>
            </ul>
            <p style="margin-top:16px;"><a class="link" href="contact.html?topic=upcoming">Join early interest list &rarr;</a></p>
          </article>
        </div>
      </div>
    </section>"""
    return _render_page(
        slug="courses.html",
        title="1-to-1 Courses Catalogue | Cybersecurity, Python, Backend & Chess | Logicbase",
        description="Browse all active and upcoming strictly 1-to-1 lab-first courses at Logicbase: Cybersecurity career tracks, Python Data Analysis, Backend APIs, ISC2 CC, Chess & JavaScript.",
        body_html=body,
        schemas=schemas,
    )


# ---------------------------------------------------------------------------
# 5. CHESS, STRATEGY & KIDS (chess-and-strategy.html)
# ---------------------------------------------------------------------------
def page_chess() -> str:
    schemas = [
        {
            "@context": "https://schema.org",
            "@type": "Course",
            "name": "Logicbase 1-to-1 Chess, Scrabble & Strategic Foundations",
            "description": "Private 1-to-1 chess coaching, Scrabble strategy, board-game critical thinking, and children's digital & coding foundations since 2015.",
            "provider": {"@type": "Organization", "name": "Logicbase Software & Educational Services", "url": f"{BASE_URL}/"},
        },
        _breadcrumb("Chess & Strategy", "chess-and-strategy.html"),
    ]
    body = f"""    <section class="page-hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="index.html">Home</a> <span aria-hidden="true">/</span>
          <a href="courses.html">1-to-1 Courses</a> <span aria-hidden="true">/</span>
          <span>Chess &amp; Strategy</span>
        </nav>
        <span class="status-badge available">Teaching 1-to-1 Since 2015 &middot; Ages 6+ &amp; Adults</span>
        <h1>Chess, Board Games &amp; Strategic Thinking</h1>
        <p class="lede">Before building software or defending networks, clear multi-step calculation starts with how you think. One-on-one coaching in Chess, Scrabble, Logic Puzzles, and Young Learner Digital Foundations.</p>
        <div class="cta">
          <a class="btn btn-primary" href="contact.html?topic=chess">Book a 1-to-1 Chess or Strategy Call</a>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-header reveal">
          <p class="eyebrow eyebrow-warm">Strategic Board Games</p>
          <h2>Pattern Recognition, Calculation &amp; Calm Under Pressure</h2>
        </div>

        <div class="grid-2 reveal">
          <div class="boardgame-card">
            <span class="icon-badge warm">{_icon("crown")}</span>
            <h3>Chess Mastery (1-to-1)</h3>
            <p>Build sound opening principles, tactical vision, strategic middlegame plans, and confident endgame technique at your own rating level.</p>
            <ul class="game-benefits">
              <li>Opening fundamentals &amp; piece coordination</li>
              <li>Tactical motifs (forks, pins, skewers, discovered checks)</li>
              <li>Practical endgame conversion &amp; game review</li>
              <li>School &amp; amateur tournament preparation</li>
            </ul>
          </div>

          <div class="boardgame-card">
            <span class="icon-badge warm">{_icon("layers")}</span>
            <h3>Scrabble &amp; Strategy Games</h3>
            <p>Sharpen vocabulary, rack management, board geometry, risk-reward evaluation, and quick mental calculation through Scrabble and classic strategy games.</p>
            <ul class="game-benefits">
              <li>High-value word patterns &amp; vowel-consonant balance</li>
              <li>Defensive board control &amp; timing</li>
              <li>Deductive reasoning &amp; logic puzzles</li>
              <li>Confidence in competitive timed play</li>
            </ul>
          </div>
        </div>
      </div>
    </section>

    <section id="kids" class="section alt">
      <div class="container">
        <div class="section-header reveal">
          <p class="eyebrow">Young Learners (Ages 6+)</p>
          <h2>Digital Foundations &amp; Beginner Coding for Children</h2>
          <p class="lede">Gentle 1-to-1 guidance with visible parent feedback so progress stays clear, pressure-free, and encouraging.</p>
        </div>

        <div class="grid-2 reveal">
          <div class="track-card">
            <span class="icon-badge">{_icon("code")}</span>
            <h3>Computer Skills &amp; Digital Safety</h3>
            <p>Build fluent everyday computer confidence—files, folders, touch typing, safe web research, and responsible digital habits.</p>
            <ul class="feature-benefits">
              <li>Operating systems &amp; clean file organisation</li>
              <li>Touch typing speed &amp; accuracy</li>
              <li>Practical online safety &amp; critical thinking</li>
            </ul>
          </div>

          <div class="track-card">
            <span class="icon-badge">{_icon("terminal")}</span>
            <h3>Visual Logic to Python Fundamentals</h3>
            <p>Turn screen time into creation time—start with visual block logic and graduate smoothly to writing real Python mini-projects together.</p>
            <ul class="feature-benefits">
              <li>Loops, variables &amp; step-by-step problem breakdown</li>
              <li>Mini games &amp; interactive exercises</li>
              <li>Regular summary updates shared with parents</li>
            </ul>
          </div>
        </div>

        <div class="callout-bar reveal">
          <div>
            <h4>Interested in 1-to-1 Chess or Young Learner Lessons?</h4>
            <p>Sessions run online globally over webcam (or locally by arrangement) with flexible weekly scheduling.</p>
          </div>
          <a class="btn btn-primary" href="contact.html?topic=chess">Schedule an Intro Lesson &rarr;</a>
        </div>
      </div>
    </section>"""
    return _render_page(
        slug="chess-and-strategy.html",
        title="1-to-1 Chess, Board Games & Kids Coaching | Logicbase",
        description="Private 1-to-1 Chess mastery, Scrabble strategy, logical reasoning, and digital/Python coding foundations for ages 6+ taught since 2015.",
        body_html=body,
        schemas=schemas,
    )


# ---------------------------------------------------------------------------
# 6. SOFTWARE STUDIO (software.html)
# ---------------------------------------------------------------------------
def page_software() -> str:
    schemas = [
        {
            "@context": "https://schema.org",
            "@type": "Service",
            "serviceType": "Custom Software Engineering, APIs, Cloud & EdTech Development",
            "provider": {"@type": "Organization", "name": "Logicbase Software & Educational Services", "url": f"{BASE_URL}/"},
            "areaServed": "Worldwide",
        },
        _breadcrumb("Software Studio", "software.html"),
    ]
    body = f"""    <section class="page-hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="index.html">Home</a> <span aria-hidden="true">/</span> <span>Software Studio</span>
        </nav>
        <span class="status-badge available">Software Engineering Studio &middot; Remote Worldwide</span>
        <h1>Dependable Web Systems, APIs &amp; EdTech Builds</h1>
        <p class="lede">The same engineering rigour behind Logicbase's technical labs goes into every client build: clean architecture, security-first defaults, automated testing, and reliable cloud delivery.</p>
        <div class="cta">
          <a class="btn btn-primary" href="contact.html?topic=software">Discuss Your Project</a>
          <a class="btn btn-secondary" href="index.html#hire">View Overview</a>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-header reveal">
          <p class="eyebrow">Core Engineering Capabilities</p>
          <h2>From data layers to hardened production APIs</h2>
          <p class="lede">Built pragmatically around the tools that best fit your product, budget, and team.</p>
        </div>

        <div class="grid-2 reveal">
          <div class="track-card">
            <span class="icon-badge">{_icon("layers")}</span>
            <h3>Web &amp; Backend Engineering</h3>
            <p>Maintainable backend services and responsive web applications engineered for clarity and uptime.</p>
            <ul class="feature-benefits">
              <li>API-first architecture &amp; clean contracts</li>
              <li>SQL &amp; NoSQL databases (PostgreSQL, MySQL, SQLite, MongoDB)</li>
              <li>Performance profiling &amp; observability</li>
            </ul>
          </div>

          <div class="track-card">
            <span class="icon-badge">{_icon("workflow")}</span>
            <h3>APIs, Automation &amp; Integrations</h3>
            <p>Connect your existing business systems cleanly with automated workflows, webhooks, and custom internal tooling.</p>
            <ul class="feature-benefits">
              <li>REST / JSON API design &amp; authentication</li>
              <li>Third-party payment &amp; SaaS integrations</li>
              <li>Reliable error handling &amp; backwards compatibility</li>
            </ul>
          </div>

          <div class="track-card">
            <span class="icon-badge">{_icon("cloud")}</span>
            <h3>Secure Cloud &amp; DevOps</h3>
            <p>Harden infrastructure, CI/CD pipelines, and access controls so deployments stay repeatable and secure.</p>
            <ul class="feature-benefits">
              <li>IAM least-privilege &amp; secret hygiene</li>
              <li>Containerisation (Docker) &amp; CI automation</li>
              <li>Threat modelling &amp; baseline hardening</li>
            </ul>
          </div>

          <div class="track-card">
            <span class="icon-badge warm">{_icon("book")}</span>
            <h3>Custom EdTech &amp; Lab Workbenches</h3>
            <p>Purpose-built learning platforms, offline-capable HTML assessment engines, and automated curriculum tooling.</p>
            <ul class="feature-benefits">
              <li>Tamper-evident offline quizzes &amp; gradebooks</li>
              <li>Curriculum generators &amp; interactive sandboxes</li>
              <li>Accessible multi-device UI design</li>
            </ul>
          </div>
        </div>
      </div>
    </section>

    <section class="section alt">
      <div class="container">
        <div class="section-header reveal">
          <p class="eyebrow">How We Deliver</p>
          <h2>Predictable, security-first execution</h2>
        </div>

        <div class="rhythm-strip reveal">
          <div class="rhythm-step">
            <strong>1. Scope &amp; Risks</strong>
            <span>Align on outcomes, constraints, edge cases, and threat surfaces before writing production code.</span>
          </div>
          <div class="rhythm-step">
            <strong>2. Architecture &amp; Data Design</strong>
            <span>Select the right SQL or NoSQL model, API contracts, and clean folder boundaries.</span>
          </div>
          <div class="rhythm-step">
            <strong>3. Iterative Build &amp; Testing</strong>
            <span>Ship working vertical slices with validation guards, auth checks, and automated tests.</span>
          </div>
          <div class="rhythm-step">
            <strong>4. Hardened Deploy &amp; Handover</strong>
            <span>Clean container setup, environment hygiene, runbooks, and smooth knowledge transfer.</span>
          </div>
        </div>

        <div class="subblock reveal">
          <h3 class="subblock-title">Engagement models</h3>
          <div class="pillars" style="margin-top:var(--space-5);">
            <div class="pillar">
              <h3>Backend &amp; API Engineering</h3>
              <p>Design and build standalone REST APIs, database migrations, authentication flows, or legacy system refactors.</p>
            </div>
            <div class="pillar">
              <h3>Full-Stack MVP &amp; Internal Tools</h3>
              <p>Rapid, maintainable web apps, admin panels, and automated Python/Node.js reporting pipelines for founders and teams.</p>
            </div>
            <div class="pillar">
              <h3>Custom EdTech &amp; Assessments</h3>
              <p>Interactive browser labs, offline-first course bundles, tamper-evident quizzes, and automated verification checkers.</p>
            </div>
          </div>

          <div class="stack-strip" aria-label="Core studio stack">
            <span class="stack-pill">Python</span>
            <span class="stack-pill">FastAPI</span>
            <span class="stack-pill">Django</span>
            <span class="stack-pill">Node.js / NestJS</span>
            <span class="stack-pill">PostgreSQL</span>
            <span class="stack-pill">MySQL</span>
            <span class="stack-pill">SQLite</span>
            <span class="stack-pill">MongoDB</span>
            <span class="stack-pill">Docker</span>
            <span class="stack-pill">Linux</span>
            <span class="stack-pill">HTML / CSS / JS</span>
          </div>
        </div>

        <div class="callout-bar reveal">
          <div>
            <h3>Need an engineer who builds with security in mind?</h3>
            <p>Share your scope, timeline, or technical bottleneck—I work directly with founders and teams across timezones.</p>
          </div>
          <a class="btn btn-primary" href="contact.html?topic=software">Request a Project Discovery Call</a>
        </div>
      </div>
    </section>"""
    return _render_page(
        slug="software.html",
        title="Software Engineering Studio | Web, APIs, Cloud & EdTech | Logicbase",
        description="Custom backend systems, API integrations, secure cloud DevOps, and interactive EdTech assessment platforms built by Logicbase.",
        body_html=body,
        schemas=schemas,
    )


# ---------------------------------------------------------------------------
# 7. TRACK SELECTOR (track-selector.html)
# ---------------------------------------------------------------------------
def page_track_selector() -> str:
    schemas = [
        {
            "@context": "https://schema.org",
            "@type": "WebApplication",
            "name": "Logicbase Cybersecurity Career Track Matcher",
            "applicationCategory": "EducationalApplication",
            "operatingSystem": "Any Browser",
            "url": f"{BASE_URL}/track-selector.html",
        },
        _breadcrumb("Track Matcher", "track-selector.html"),
    ]
    body = """    <section class="page-hero">
      <div class="container selector-container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="index.html">Home</a> <span aria-hidden="true">/</span>
          <a href="cybersecurity.html">Cybersecurity Academy</a> <span aria-hidden="true">/</span>
          <span>Track Matcher</span>
        </nav>
        <span class="status-badge available">Interactive 2-Minute Diagnostic</span>
        <h1>Find Your Ideal Cybersecurity Career Path</h1>
        <p class="lede">Answer 12 plain-English scenario questions below—no technical experience required. See which of our 7 specialisations matches how you naturally think, then book a 45-minute live trial.</p>
      </div>
    </section>

    <section class="section">
      <div class="container selector-container">
        <div class="selector-progress no-print">
          <div>
            <strong>Progress:</strong> <span id="answeredLabel">0 / 12 Questions Answered</span>
          </div>
          <div style="display:flex; gap:10px; flex-wrap:wrap;">
            <a class="btn btn-ghost" href="downloads/00_Roadmaps_Overview.pdf" target="_blank" rel="noopener">All 8 Tracks PDF</a>
            <button type="button" class="btn btn-ghost" onclick="resetTrackSelector()">Reset Answers</button>
          </div>
        </div>

        <form id="track-selector-form" class="no-print" novalidate>
          <div class="selector-q">
            <div class="selector-profile-grid">
              <div>
                <label for="matcher-goal" style="display:block; font-weight:700; font-size:13.5px; margin-bottom:6px;">Your Current Starting Goal</label>
                <select id="matcher-goal" name="goal" style="width:100%; padding:10px 12px; border-radius:10px; border:1px solid var(--border); background:var(--bg); color:var(--text); font:inherit;">
                  <option value="Complete Beginner / Career Switch">Complete Beginner / Career Switch</option>
                  <option value="ISC2 CC Exam Prep + Career">ISC2 CC Exam Prep &amp; Career Path</option>
                  <option value="University Student">University Student Building Career Direction</option>
                </select>
              </div>
              <div>
                <label for="matcher-pace" style="display:block; font-weight:700; font-size:13.5px; margin-bottom:6px;">Preferred Weekly Live Pace</label>
                <select id="matcher-pace" name="pace" style="width:100%; padding:10px 12px; border-radius:10px; border:1px solid var(--border); background:var(--bg); color:var(--text); font:inherit;">
                  <option value="2">2 &times; 90-min sessions/week (Recommended)</option>
                  <option value="1">1 &times; 90-min session/week (Steady Budget Pace)</option>
                  <option value="3">3 &times; 90-min sessions/week (Accelerated)</option>
                </select>
              </div>
            </div>
            <p class="small" style="color:var(--muted); margin:6px 0 0;">All 7 specialisations share the exact same 59-session Core, so your path stays flexible until Session 59.</p>
          </div>

          <div id="questionsContainer"></div>

          <div style="display:flex; gap:14px; align-items:center; flex-wrap:wrap; margin-top:20px;">
            <button type="submit" class="btn btn-primary">Reveal My Compatible Track &rarr;</button>
            <span id="selectorError" role="alert" style="color:#ef4444; font-weight:600; font-size:14px;"></span>
          </div>
        </form>

        <div id="resultCard" class="selector-result" aria-live="polite">
          <div style="display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:10px;">
            <h2 style="margin:0;">Your Logicbase Track Compatibility Result</h2>
            <span class="status-badge available" id="resultGoalBadge">1-to-1 Lab-First Roadmap</span>
          </div>

          <div class="match-banner" id="matchBanner">
            <span class="match-pill" id="matchPill">TOP MATCH</span>
            <h3 style="margin:0 0 6px; font-size:22px; color:#ffffff;" id="matchTitle">Recommended Track</h3>
            <p style="margin:0; font-size:14.5px; color:rgba(255,255,255,0.95);" id="matchWhy"></p>
          </div>

          <div class="result-metrics">
            <div class="metric-box"><strong>Total Sessions &amp; Live Hours</strong><span id="metricSessions">—</span></div>
            <div class="metric-box"><strong>Estimated Timeline</strong><span id="metricDuration">—</span></div>
            <div class="metric-box"><strong>Final Capstone Mission</strong><span id="metricCapstone">—</span></div>
            <div class="metric-box"><strong>Starting Step</strong><span id="metricStart">45-Min Hands-On Trial Session</span></div>
          </div>

          <h3 style="margin:0 0 10px; font-size:16px;">Compatibility Across All 7 Specialisations</h3>
          <div id="compatBars"></div>
          <p class="small" id="runnerUpNote" style="color:var(--muted); margin-top:10px;"></p>

          <div style="display:flex; flex-wrap:wrap; gap:10px; margin-top:20px;" class="no-print">
            <a id="bookMatchBtn" class="btn btn-primary" href="contact.html?topic=cyber">Book 45-Min Trial for This Track &rarr;</a>
            <a id="whatsappBookBtn" class="btn btn-secondary" href="https://wa.me/+2347069032691" target="_blank" rel="noreferrer">WhatsApp Trial Inquiry</a>
            <a class="btn btn-secondary" href="downloads/LogicBase_1to1_Programme_and_Pricing_Guide.pdf" target="_blank" rel="noopener">Programme &amp; Pricing PDF</a>
            <button type="button" class="btn btn-ghost" onclick="copyTrackResult()">Copy Summary</button>
            <button type="button" class="btn btn-ghost" onclick="window.print()">Print / Save PDF</button>
          </div>
          <p id="copyFeedback" class="small no-print" style="margin:10px 0 0; color:#059669; font-weight:600;"></p>
        </div>
      </div>
    </section>"""

    extra_js = """  <script>
    const TRACK_DATA = {
      DFIR: { code: "DFIR", title: "Digital Forensics & Incident Response Engineer", color: "#0f172a", sessions: 81, hours: 121.5, capstone: "Operation Midnight Ledger", why: "You naturally think like a digital detective—piecing disk, memory, packet captures, and logs cleanly into accurate attack timelines." },
      SOC: { code: "SOC", title: "SOC Analyst & Threat Hunter", color: "#0284c7", sessions: 80, hours: 120.0, capstone: "Operation Silent Beacon", why: "You thrive in fast-paced defence—spotting subtle threat signals inside telemetry, tuning detections, and automating alert response." },
      NET: { code: "NET", title: "Network Security Engineer", color: "#0369a1", sessions: 74, hours: 111.0, capstone: "Operation Fortress Zuma", why: "You enjoy clean infrastructure design—segmenting VLANs, hardening firewall policies, configuring VPNs, and controlling traffic flows." },
      PEN: { code: "PEN", title: "Authorised Security Assessment & Penetration Tester", color: "#e84c22", sessions: 79, hours: 118.5, capstone: "Operation Red Shield", why: "You love ethical security puzzles—enumerating exposed services methodically and validating weaknesses safely under strict written permission." },
      APPSEC: { code: "APPSEC", title: "Web & Application Security Engineer", color: "#6c5ce7", sessions: 75, hours: 112.5, capstone: "Operation Iron Vault", why: "You gravitate toward software architecture and source code—catching injection, broken access control, and API logic flaws early." },
      CLD: { code: "CLD", title: "Cloud & DevSecOps Security Engineer", color: "#059669", sessions: 74, hours: 111.0, capstone: "Operation Nimbus Guard", why: "You prefer modern cloud guardrails—securing IAM identities, Docker containers, Kubernetes clusters, and Infrastructure-as-Code templates." },
      GRC: { code: "GRC", title: "Governance, Risk, Compliance & Privacy Analyst", color: "#b45309", sessions: 72, hours: 108.0, capstone: "Operation Trust Anchor", why: "You connect security technology to business governance, measurable risk maths, privacy regulations, and audit evidence." }
    };

    const TRACK_QUESTIONS = [
      { id: 1, prompt: "When a company laptop acts mysteriously slow after opening a strange email attachment, your first instinct is:", options: [
        ["A","DFIR","Freeze the system, take a forensic snapshot, and trace every file and memory clue backward to find who broke in."],
        ["B","SOC","Search live alerts across company laptops and write an automated detection rule so it never slips past again."],
        ["C","NET","Check firewall and router rules to see what weird external server it contacted and block that traffic cleanly."],
        ["D","PEN","Ask how the attacker crafted a realistic lure that slipped past defences in the first place."],
        ["E","APPSEC","Inspect the application or script code that executed the attachment to patch the bug permanently."],
        ["F","CLD","Check whether cloud IAM keys or container permissions let that process touch cloud storage buckets."],
        ["G","GRC","Review security training, risk severity, and whether a 72-hour breach report is legally required."]
      ]},
      { id: 2, prompt: "Which daily work style gives you the biggest energy boost?", options: [
        ["A","DFIR","Deep investigative detective work reconstructing exact timelines from digital clues."],
        ["B","SOC","Fast-paced defending, threat hunting, and automating alert triage with scripts."],
        ["C","NET","Designing tidy network blueprints, subnets, VLANs, switches, and VPN tunnels."],
        ["D","PEN","Authorised ethical hacking puzzles—testing locks safely before bad actors find them."],
        ["E","APPSEC","Reading and fixing software/API code logic alongside engineers."],
        ["F","CLD","Automating modern cloud guardrails, containers, Kubernetes, and Terraform."],
        ["G","GRC","Writing crisp policies, quantifying business risk, and auditing compliance evidence."]
      ]},
      { id: 3, prompt: "During a group project, friends usually count on you to:", options: [
        ["A","DFIR","Notice the one subtle clue nobody else spotted until the end."],
        ["B","SOC","Build a fast checklist or Python shortcut so repetitive work takes 2 minutes instead of 20."],
        ["C","NET","Draw how every cable, room, and gate connects neatly without traffic jams."],
        ["D","PEN","Stress-test the rules creatively to see what unintended shortcuts exist."],
        ["E","APPSEC","Fix the underlying logic flaw cleanly."],
        ["F","CLD","Configure repeatable cloud environments cleanly from templates."],
        ["G","GRC","Organise clear expectations, deadlines, and team accountability."]
      ]},
      { id: 4, prompt: "Which capstone mission sounds like a project you'd genuinely love to run?", options: [
        ["A","DFIR","Reconstruct a fintech laptop, packet capture, and memory breach down to Patient Zero."],
        ["B","SOC","Hunt a stealthy 90-second malware beacon and automate instant alert response."],
        ["C","NET","Segment a flat enterprise network into a hardened DMZ fortress."],
        ["D","PEN","Execute a scoped authorised security test against exposed company services."],
        ["E","APPSEC","Patch SQL injection, broken access control, and API token leaks inside app code."],
        ["F","CLD","Lock down exposed cloud storage, IAM roles, Docker containers, and Terraform."],
        ["G","GRC","Lead an ISO 27001, PCI DSS, privacy breach, and vendor contract governance audit."]
      ]},
      { id: 5, prompt: "How much do you enjoy working with code, scripts, or configuration?", options: [
        ["A","APPSEC","Love reading application source code and hunting subtle logic flaws."],
        ["B","SOC","Happy scripting Python automations and search queries for live log analysis."],
        ["C","CLD","Prefer cloud YAML/Terraform configs, containers, and policy-as-code."],
        ["D","PEN","Like writing short test scripts and probing web/network inputs."],
        ["E","DFIR","Comfortable parsing forensic logs and binary artifacts when tracing evidence."],
        ["F","NET","Prefer router/switch CLIs, Packet Tracer, and network traffic analysis."],
        ["G","GRC","Prefer business risk, legal privacy frameworks, and audits over heavy coding."]
      ]},
      { id: 6, prompt: "When you read a major cyber breach news story, what makes you shake your head first?", options: [
        ["A","DFIR","'Why did it take them months to identify Patient Zero and what data left the building?'"],
        ["B","SOC","'Why didn't the monitoring team spot those weird script commands earlier?'"],
        ["C","NET","'Why could an office printer reach the core payment database across a flat network?'"],
        ["D","PEN","'Did nobody run an authorised pre-launch security assessment first?'"],
        ["E","APPSEC","'Why were developers still letting raw user input hit SQL queries unsafely?'"],
        ["F","CLD","'How did they leave a cloud bucket public with wildcard admin keys?'"],
        ["G","GRC","'Why did management ignore missing MFA audits and breach notification deadlines?'"]
      ]},
      { id: 7, prompt: "Pick your favourite daily blend of work:", options: [
        ["A","DFIR","Forensic evidence analysis + timeline reconstruction."],
        ["B","SOC","Log hunting + detection rules + alert automation."],
        ["C","NET","Virtual/physical networks, packets & firewalls."],
        ["D","PEN","Live target enumeration + authorised validation testing."],
        ["E","APPSEC","Software engineering + secure code fixes."],
        ["F","CLD","Cloud IAM, Docker, Kubernetes & Infrastructure-as-Code."],
        ["G","GRC","Risk frameworks, compliance standards, privacy & auditing."]
      ]},
      { id: 8, prompt: "Which everyday metaphor clicks most naturally with how your brain works?", options: [
        ["A","DFIR","Crime-scene forensic detective dusting fingerprints."],
        ["B","SOC","Air-traffic controller spotting rogue blips on radar."],
        ["C","NET","City highway engineer designing toll gates & roundabouts."],
        ["D","PEN","Vault locksmith testing bank doors with written permission."],
        ["E","APPSEC","Structural engineer fixing cracks inside building blueprints."],
        ["F","CLD","Modern skyscraper operations & smart badge architect."],
        ["G","GRC","Independent safety inspector pricing risk & enforcing standards."]
      ]},
      { id: 9, prompt: "When a company launches a new payment app, which question hits your mind immediately?", options: [
        ["A","DFIR","'Are diagnostic logs retained cleanly so we can reconstruct an incident if needed?'"],
        ["B","SOC","'Will login anomalies and API spikes feed straight into live alerts?'"],
        ["C","NET","'Is the app isolated inside a segmented network zone away from staff Wi-Fi?'"],
        ["D","PEN","'Can an authorised tester abuse password resets or exposed ports before launch?'"],
        ["E","APPSEC","'Did engineers validate inputs and check user ownership on every API endpoint?'"],
        ["F","CLD","'Are cloud buckets blocked from public access and containers running least-privilege?'"],
        ["G","GRC","'Was a privacy impact assessment completed with a clear breach response plan?'"]
      ]},
      { id: 10, prompt: "What kind of weekend hands-on project sounds MOST fun?", options: [
        ["A","DFIR","Recovering deleted evidence from a suspect disk and memory capture."],
        ["B","SOC","Hunting encoded commands across 25,000 log events and tuning Sigma rules."],
        ["C","NET","Wiring multi-VLAN switches, VPN tunnels, and firewall rules in Packet Tracer."],
        ["D","PEN","Enumerating services safely under a scoped brief and documenting findings."],
        ["E","APPSEC","Catching hidden web/API flaws in code and writing clean automated tests."],
        ["F","CLD","Hardening IAM policies, Dockerfiles, Kubernetes YAML, and Terraform configs."],
        ["G","GRC","Auditing access exports, mapping ISO 27001 controls, and briefing executive risk."]
      ]},
      { id: 11, prompt: "Which workplace strength feels closest to how you handle pressure?", options: [
        ["A","DFIR","Calmly piecing facts together step by step until the full story clicks."],
        ["B","SOC","Rapidly filtering noise from real signal and automating repeatable checks."],
        ["C","NET","Keeping critical routes and perimeter gates tidy and well-documented."],
        ["D","PEN","Thinking laterally to question assumptions other people overlook."],
        ["E","APPSEC","Debugging subtle root causes inside application logic."],
        ["F","CLD","Enforcing clean template-driven guardrails across cloud systems."],
        ["G","GRC","Keeping the big picture, deadlines, and compliance accountability clear."]
      ]},
      { id: 12, prompt: "Fast-forward a year into cybersecurity — which shout-out would make you proudest?", options: [
        ["A","DFIR","'Your forensic timeline found Patient Zero before backups were touched!'"],
        ["B","SOC","'Your detection rule and playbook cut alert triage time by 84%!'"],
        ["C","NET","'Zero lateral spread across departments thanks to your VLAN & firewall redesign!'"],
        ["D","PEN","'Your pre-launch test caught a critical flaw before attackers ever saw it!'"],
        ["E","APPSEC","'Every release shipped cleanly with zero critical OWASP bugs!'"],
        ["F","CLD","'Our Kubernetes and Terraform cloud rollout passed every IAM guardrail check!'"],
        ["G","GRC","'We passed our ISO 27001 and privacy audits with zero major findings!'"]
      ]}
    ];

    function computeTrackMatch(picks, pacePerWeek) {
      const counts = { DFIR: 0, SOC: 0, NET: 0, PEN: 0, APPSEC: 0, CLD: 0, GRC: 0 };
      (picks || []).forEach(c => { if (Object.prototype.hasOwnProperty.call(counts, c)) counts[c] += 1; });
      const order = ["DFIR", "SOC", "NET", "PEN", "APPSEC", "CLD", "GRC"];
      const sorted = order.map(code => ({
        code,
        score: counts[code],
        pct: Math.round((counts[code] / 12) * 100)
      })).sort((a, b) => b.score - a.score || order.indexOf(a.code) - order.indexOf(b.code));
      const top = sorted[0];
      const runnerUp = sorted[1];
      const meta = TRACK_DATA[top.code];
      const pace = Math.max(1, parseInt(pacePerWeek, 10) || 2);
      const weeks = Math.ceil(meta.sessions / pace);
      const months = Math.max(1, Math.round(weeks / 4.3));
      const cluster = sorted.filter(x => (top.score - x.score) <= 1 && x.score >= 2).length;
      return { primary: top, meta, runnerUp, runnerUpMeta: TRACK_DATA[runnerUp.code], sorted, multiTrackBalance: cluster >= 3 || top.score <= 3, pace, weeks, months };
    }

    function renderQuestions() {
      const container = document.getElementById("questionsContainer");
      if (!container) return;
      container.innerHTML = TRACK_QUESTIONS.map(q => `
        <div class="selector-q" id="qcard-${q.id}">
          <fieldset>
            <legend>${q.id}. ${q.prompt}</legend>
            <div class="selector-opts">
              ${q.options.map(([letter, track, text]) => `
                <label class="selector-opt" for="q${q.id}-${letter}">
                  <input id="q${q.id}-${letter}" type="radio" name="sq${q.id}" value="${track}" />
                  <span><strong>${letter})</strong> ${text}</span>
                </label>
              `).join("")}
            </div>
          </fieldset>
        </div>
      `).join("");
    }

    let latestSummaryText = "";

    function updateAnsweredCount() {
      let count = 0;
      for (let i = 1; i <= 12; i++) {
        if (document.querySelector('input[name="sq' + i + '"]:checked')) count += 1;
      }
      const el = document.getElementById("answeredLabel");
      if (el) el.textContent = `${count} / 12 Questions Answered`;
    }

    function resetTrackSelector() {
      document.querySelectorAll('#track-selector-form input[type="radio"]').forEach(el => { el.checked = false; });
      document.querySelectorAll('.selector-q').forEach(el => el.classList.remove("missing"));
      document.getElementById("selectorError").textContent = "";
      document.getElementById("resultCard").classList.remove("show");
      document.getElementById("copyFeedback").textContent = "";
      updateAnsweredCount();
    }

    function copyTrackResult() {
      if (!latestSummaryText) return;
      const fb = document.getElementById("copyFeedback");
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(latestSummaryText).then(() => { fb.textContent = "Copied match summary to clipboard!"; });
      } else {
        const ta = document.createElement("textarea"); ta.value = latestSummaryText; document.body.appendChild(ta); ta.select();
        document.execCommand("copy"); document.body.removeChild(ta);
        fb.textContent = "Copied match summary to clipboard!";
      }
    }

    renderQuestions();
    document.getElementById("questionsContainer").addEventListener("change", updateAnsweredCount);

    document.getElementById("track-selector-form").addEventListener("submit", (e) => {
      e.preventDefault();
      document.querySelectorAll(".selector-q").forEach(el => el.classList.remove("missing"));
      const err = document.getElementById("selectorError");
      err.textContent = "";

      const picks = [];
      let firstMissing = null;
      for (let i = 1; i <= 12; i++) {
        const chosen = document.querySelector('input[name="sq' + i + '"]:checked');
        if (!chosen) {
          const card = document.getElementById("qcard-" + i);
          card.classList.add("missing");
          if (!firstMissing) firstMissing = card;
        } else {
          picks.push(chosen.value);
        }
      }
      if (firstMissing) {
        err.textContent = "Please answer every highlighted question so your track match is accurate.";
        firstMissing.scrollIntoView({ behavior: "smooth", block: "center" });
        return;
      }

      const goal = document.getElementById("matcher-goal").value;
      const pace = document.getElementById("matcher-pace").value;
      const res = computeTrackMatch(picks, pace);

      document.getElementById("resultGoalBadge").textContent = goal;
      const banner = document.getElementById("matchBanner");
      banner.style.background = res.meta.color;
      document.getElementById("matchPill").textContent =
        `TOP MATCH: [${res.meta.code}] · ${res.primary.score}/12 (${res.primary.pct}%)` +
        (res.multiTrackBalance ? " · Strong Multi-Track Fit" : "");
      document.getElementById("matchTitle").textContent = `[${res.meta.code}] ${res.meta.title}`;
      document.getElementById("matchWhy").textContent = res.meta.why;

      document.getElementById("metricSessions").textContent = `${res.meta.sessions} × 90m (${res.meta.hours} live hrs)`;
      document.getElementById("metricDuration").textContent = `~${res.weeks} wks (~${res.months} mos @ ${res.pace}/wk)`;
      document.getElementById("metricCapstone").textContent = res.meta.capstone;
      document.getElementById("metricStart").textContent =
        goal === "ISC2 CC Exam Prep + Career" ? "Trial Session -> Dedicated 23-Session ISC2 CC + Track Credit" : "45-Min Hands-On Trial Session -> M00-S01";

      document.getElementById("compatBars").innerHTML = res.sorted.map(item => `
        <div class="compat-bar-row">
          <strong>[${item.code}]</strong>
          <div class="compat-track"><div class="compat-fill" style="width:${Math.max(4, item.pct)}%; background:${TRACK_DATA[item.code].color};"></div></div>
          <span>${item.score}/12</span>
        </div>
      `).join("");

      document.getElementById("runnerUpNote").innerHTML =
        `<strong>Strong Runner-Up:</strong> [${res.runnerUpMeta.code}] ${res.runnerUpMeta.title} (${res.runnerUp.score}/12). Remember: every track shares the exact same 59-session Core first, so your final choice stays flexible until Session 59.`;

      document.getElementById("bookMatchBtn").href = `contact.html?topic=cyber&track=${encodeURIComponent(res.meta.code)}`;
      const waMsg = `Hi Adewale, I completed the Logicbase Track Matcher. My goal is "${goal}" and my top match is [${res.meta.code}] ${res.meta.title} (${res.primary.score}/12). I'd love to book a 45-minute hands-on Cybersecurity Trial Session!`;
      document.getElementById("whatsappBookBtn").href = `https://wa.me/+2347069032691?text=${encodeURIComponent(waMsg)}`;

      latestSummaryText = [
        "Logicbase Cybersecurity Track Compatibility Result",
        `Goal: ${goal} | Pace: ${res.pace} × 90-min/wk`,
        `Top Match: [${res.meta.code}] ${res.meta.title} (${res.primary.score}/12, ${res.primary.pct}%)`,
        `Runner-Up: [${res.runnerUpMeta.code}] ${res.runnerUpMeta.title} (${res.runnerUp.score}/12)`,
        `Estimated Duration: ~${res.months} months (${res.meta.sessions} sessions total)`
      ].join("\\n");

      const resultEl = document.getElementById("resultCard");
      resultEl.classList.add("show");
      resultEl.scrollIntoView({ behavior: "smooth", block: "start" });
    });
  </script>"""
    return _render_page(
        slug="track-selector.html",
        title="Cybersecurity Career Track Matcher | Logicbase",
        description="Answer 12 plain-English scenario questions to discover which of Logicbase's 7 1-to-1 Cybersecurity Specialisations fits you best.",
        body_html=body,
        schemas=schemas,
        extra_scripts=extra_js,
    )


# ---------------------------------------------------------------------------
# 8. ABOUT, METHODOLOGY & ETHICS (about.html)
# ---------------------------------------------------------------------------
def page_about() -> str:
    schemas = [
        {
            "@context": "https://schema.org",
            "@type": "Person",
            "name": "Adewale",
            "jobTitle": "Software Engineer & 1-to-1 Cybersecurity Educator",
            "worksFor": {"@type": "Organization", "name": "Logicbase Software & Educational Services", "url": f"{BASE_URL}/"},
        },
        _breadcrumb("About & Philosophy", "about.html"),
    ]
    body = """    <section class="page-hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="index.html">Home</a> <span aria-hidden="true">/</span> <span>About &amp; Philosophy</span>
        </nav>
        <span class="status-badge available">Software Engineer &middot; ISC2 CC &middot; Teaching 1-to-1 Since 2015</span>
        <h1>Meet Adewale &amp; the Logicbase Teaching Standard</h1>
        <p class="lede">Building reliable software systems and mentoring learners 1-to-1 worldwide with plain-English clarity and real hands-on labs.</p>
      </div>
    </section>

    <section class="section alt founder-section">
      <div class="container split">
        <div class="founder-image reveal">
          <picture>
            <source srcset="assets/founder-photo.webp" type="image/webp" />
            <img src="assets/founder-photo.png" alt="Adewale, Software Engineer and Instructor at Logicbase" class="founder-photo" width="720" height="720" fetchpriority="high" />
          </picture>
        </div>

        <div class="reveal">
          <p class="eyebrow">Founder &amp; Lead Instructor</p>
          <h2>Adewale</h2>
          <p class="tag">Software Engineer &middot; Cybersecurity Educator &middot; Chess Mentor</p>
          <p>Adewale began teaching chess and strategic games 1-to-1 in 2015 while building real software systems. Coaching one student at a time for over a decade made one truth unmistakable: <strong>passive watching never builds skill—doing does.</strong></p>
          <p>Today, holding the <strong>ISC2 Certified in Cybersecurity (CC)</strong> credential alongside hands-on software engineering across Python (Pandas, FastAPI, Django), Node.js, and SQL/NoSQL databases, he brings that exact lab-first craft to learners globally: beginners starting from scratch, professionals pivoting into Data Analysis or Cybersecurity, and university students building backend skills.</p>
          <div class="cta">
            <a class="btn btn-primary" href="cybersecurity.html">Explore Cybersecurity Labs</a>
            <a class="btn btn-secondary" href="python.html">Python &amp; Data Academy</a>
            <a class="btn btn-ghost" href="contact.html">Book a Trial or Project Call</a>
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-header reveal">
          <p class="eyebrow">Trust &amp; Safe Lab Policy</p>
          <h2>How we guarantee safety, quality &amp; ethical practice</h2>
        </div>

        <div class="pillars reveal">
          <div class="pillar">
            <h3>Strictly Authorised &amp; Offline</h3>
            <p>Every security test runs solely against local loopback apps, custom virtual topologies, and curated evidence bundles inside your own isolated lab environment—never public targets.</p>
          </div>
          <div class="pillar">
            <h3>No Hidden Paywalls</h3>
            <p>We never tie learning progress to external $40/month sandbox subscriptions. Tools like Kali Linux, Wireshark, Packet Tracer, OpenSSL, and Python run cleanly on your laptop.</p>
          </div>
          <div class="pillar">
            <h3>Offline Continuity</h3>
            <p>Every session concludes with a branded cheat sheet PDF, reproducible lab assets, and a self-check assessment so your learning compounds even offline.</p>
          </div>
        </div>
      </div>
    </section>"""
    return _render_page(
        slug="about.html",
        title="About Adewale & Teaching Method | Logicbase",
        description="Meet Adewale—software engineer, ISC2 CC practitioner, and private 1-to-1 educator since 2015—plus Logicbase's strict offline, authorised lab policy.",
        body_html=body,
        schemas=schemas,
    )


# ---------------------------------------------------------------------------
# 9. CONTACT & BOOKING (contact.html)
# ---------------------------------------------------------------------------
def page_contact() -> str:
    schemas = [
        {
            "@context": "https://schema.org",
            "@type": "ContactPage",
            "name": "Book a 45-Minute Trial or Project Call | Logicbase",
            "url": f"{BASE_URL}/contact.html",
        },
        {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": "What happens during the 45-minute Cybersecurity Trial Session?",
                    "acceptedAnswer": {
                        "@type": "Answer",
                        "text": "Zero software installs are required. We inspect your goals, explain one core attack model, let you drive a live browser-based 3-clue investigation over screen share, match your career track, and agree your exact starting point."
                    },
                },
                {
                    "@type": "Question",
                    "name": "What happens during the 45-minute Python & Data Analysis Trial Session?",
                    "acceptedAnswer": {
                        "@type": "Answer",
                        "text": "Zero software installs are required beforehand. Over live screen share, you investigate 12 realistic messy sales rows in an offline browser workbench, expose ₦84,500 in revenue leaks using live Python filters, complete our 8-question Track Selector, and leave with an exact learning plan."
                    },
                },
                {
                    "@type": "Question",
                    "name": "Do you teach students outside Nigeria?",
                    "acceptedAnswer": {
                        "@type": "Answer",
                        "text": "Yes. Live 1-to-1 webcam sessions are scheduled globally across UK, Europe, US/Canada, and West African timezones. International learners can request USD or GBP module/pack rates directly."
                    },
                },
            ],
        },
        _breadcrumb("Book Trial / Contact", "contact.html"),
    ]
    body = """    <section class="page-hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="index.html">Home</a> <span aria-hidden="true">/</span> <span>Book Trial &amp; Contact</span>
        </nav>
        <span class="status-badge available">Worldwide 1-to-1 Scheduling &middot; Email &amp; WhatsApp</span>
        <h1>Book Your 45-Minute Hands-On Trial or Project Call</h1>
        <p class="lede">Whether you are starting Python &amp; Data Analysis, learning Backend APIs, starting cybersecurity from zero, preparing for ISC2 CC, booking chess, or planning a software build—reach out directly below.</p>
      </div>
    </section>

    <section class="section alt">
      <div class="container split">
        <div class="reveal">
          <p class="eyebrow">Direct Channels</p>
          <h2>Let's connect across timezones.</h2>
          <p><strong>What happens on a 45-min Trial:</strong> Zero software downloads beforehand. You share screen, solve either a 3-clue cyber mini-breach or our <em>Operation Revenue Leak</em> Python dataset yourself, test how normal sessions feel, and leave with an honest starting plan.</p>

          <div class="contact-meta" style="margin: 18px 0;">
            <p>Email: <a href="mailto:admin@baselogic.dev">admin@baselogic.dev</a></p>
            <p>WhatsApp: <a href="https://wa.me/+2347069032691?text=Hi%20Adewale%2C%20I%27d%20like%20to%20enquire%20about%20Logicbase%201-to-1%20coaching%20%2F%20projects." target="_blank" rel="noreferrer">Message Adewale on WhatsApp &rarr;</a></p>
          </div>

          <div class="tz-box">
            <strong style="display:block; margin-bottom:6px; color:var(--primary);">Live Coaching Hours in Your Timezone</strong>
            <p class="small" id="local-timezone-hours" style="margin:0;">Core live coaching runs 09:00–21:00 WAT (UTC+1), matching morning/afternoon US &amp; Canada and daytime/evening UK &amp; Europe.</p>
          </div>

          <div class="pillar" style="margin-top:16px;">
            <h3>Local (NGN) &amp; Global (USD / GBP) Rates</h3>
            <p class="small" style="margin:0;">Download our <a class="link" href="downloads/LogicBase_Python_1to1_Programme_Guide.pdf" target="_blank" rel="noopener">Python Programme &amp; Tuition PDF</a> or <a class="link" href="downloads/LogicBase_1to1_Programme_and_Pricing_Guide.pdf" target="_blank" rel="noopener">Cybersecurity Pricing PDF</a>, or mention your country/timezone for tailored international USD/GBP 1-to-1 rates.</p>
          </div>
        </div>

        <form class="contact-form reveal" id="contact-form">
          <div>
            <label for="contact-name">Full Name</label>
            <input id="contact-name" type="text" name="name" placeholder="Your full name" autocomplete="name" required />
          </div>
          <div>
            <label for="contact-email">Email</label>
            <input id="contact-email" type="email" name="email" placeholder="you@example.com" autocomplete="email" required />
          </div>
          <div>
            <label for="contact-timezone">Country / Timezone (helps us suggest matching live slots)</label>
            <input id="contact-timezone" type="text" name="timezone" placeholder="e.g., Lagos (WAT), London (GMT), Toronto (EST)" />
          </div>
          <fieldset class="intent-fieldset">
            <legend>I'm interested in:</legend>
            <div class="intent-options">
              <label class="intent-label" for="intent-python">
                <input id="intent-python" type="radio" name="intent" value="python" required />
                <span>Python for Data Analysis, Statistics &amp; ML (Free 45-Min Trial)</span>
              </label>
              <label class="intent-label" for="intent-backend">
                <input id="intent-backend" type="radio" name="intent" value="backend" required />
                <span>Secure Backend Engineering &amp; APIs — 38-Session Track or Bespoke (Free 45-Min Trial)</span>
              </label>
              <label class="intent-label" for="intent-cyber">
                <input id="intent-cyber" type="radio" name="intent" value="cyber" required />
                <span>Cybersecurity, Networking &amp; Linux (45-Min Live Trial)</span>
              </label>
              <label class="intent-label" for="intent-isc2">
                <input id="intent-isc2" type="radio" name="intent" value="isc2" required />
                <span>ISC2 CC 23-Session Exam Prep (45-Min Live Trial)</span>
              </label>
              <label class="intent-label" for="intent-uni">
                <input id="intent-uni" type="radio" name="intent" value="uni" required />
                <span>University / College Coursework Support (1-to-1)</span>
              </label>
              <label class="intent-label" for="intent-chess">
                <input id="intent-chess" type="radio" name="intent" value="chess" required />
                <span>Chess, Board Games &amp; Young Learners (1-to-1)</span>
              </label>
              <label class="intent-label" for="intent-upcoming">
                <input id="intent-upcoming" type="radio" name="intent" value="upcoming" required />
                <span>Upcoming 1-to-1 Courses Waitlist (JavaScript &amp; Modern Web Engineering)</span>
              </label>
              <label class="intent-label" for="intent-software">
                <input id="intent-software" type="radio" name="intent" value="software" required />
                <span>Custom Software Development Project</span>
              </label>
            </div>
          </fieldset>
          <div>
            <label for="contact-message">Message / Goals</label>
            <textarea id="contact-message" name="message" rows="4" placeholder="Share your background, preferred days/times, or project brief" required></textarea>
          </div>
          <button class="btn btn-primary" type="submit">Send Message</button>
          <p class="form-note" id="form-status" aria-live="polite">Strictly 1-to-1 coaching &middot; I respond within one business day.</p>
        </form>
      </div>
    </section>"""
    return _render_page(
        slug="contact.html",
        title="Book 45-Min Trial or Project Call | Logicbase",
        description="Book a 45-minute hands-on 1-to-1 Cybersecurity trial, ISC2 CC prep, Chess coaching, or Software Engineering project call across global timezones.",
        body_html=body,
        schemas=schemas,
    )


# ---------------------------------------------------------------------------
# 10. 404 PAGE (404.html)
# ---------------------------------------------------------------------------
def page_404() -> str:
    body = """    <section class="page-hero">
      <div class="container" style="text-align:center; padding: 36px 0;">
        <p class="eyebrow eyebrow-warm">404 &middot; Page Not Found</p>
        <h1>This route does not exist</h1>
        <p class="lede">The page may have moved during our upgrade to a multi-page academy layout.</p>
        <div class="cta" style="justify-content:center;">
          <a class="btn btn-primary" href="index.html">Back to Home</a>
          <a class="btn btn-secondary" href="python.html">Python &amp; Data Academy</a>
          <a class="btn btn-secondary" href="cybersecurity.html">Cybersecurity Academy</a>
          <a class="btn btn-ghost" href="track-selector.html">Track Matcher</a>
          <a class="btn btn-ghost" href="contact.html">Contact Us</a>
        </div>
      </div>
    </section>"""
    return _render_page(
        slug="404.html",
        title="Page Not Found | Logicbase",
        description="The requested Logicbase page was not found.",
        body_html=body,
        robots="noindex, follow",
    )


def main() -> int:
    pages = {
        "index.html": page_index(),
        "cybersecurity.html": page_cybersecurity(),
        "isc2-cc.html": page_isc2_cc(),
        "python.html": page_python(),
        "courses.html": page_courses(),
        "chess-and-strategy.html": page_chess(),
        "software.html": page_software(),
        "track-selector.html": page_track_selector(),
        "about.html": page_about(),
        "contact.html": page_contact(),
        "404.html": page_404(),
    }

    for fname, content in pages.items():
        with open(os.path.join(SITE_DIR, fname), "w", encoding="utf-8") as f:
            f.write(content)
        print(f"WROTE {fname} ({len(content)} bytes)")

    # Write robots.txt
    robots_txt = f"User-agent: *\nAllow: /\n\nSitemap: {BASE_URL}/sitemap.xml\n"
    with open(os.path.join(SITE_DIR, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(robots_txt)

    # Write sitemap.xml (excluding 404.html)
    url_entries = []
    for fname in pages:
        if fname == "404.html":
            continue
        loc = f"{BASE_URL}/" if fname == "index.html" else f"{BASE_URL}/{fname}"
        prio = "1.0" if fname == "index.html" else ("0.9" if fname in {"cybersecurity.html", "python.html", "isc2-cc.html", "track-selector.html"} else "0.8")
        url_entries.append(
            f"  <url>\n    <loc>{loc}</loc>\n    <lastmod>{TODAY_ISO}</lastmod>\n    <priority>{prio}</priority>\n  </url>"
        )
    sitemap_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(url_entries)
        + "\n</urlset>\n"
    )
    with open(os.path.join(SITE_DIR, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(sitemap_xml)

    print("WROTE robots.txt + sitemap.xml")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
