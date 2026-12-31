// Smooth scrolling for same-page anchor links + optional tab activation
document.querySelectorAll('a[href^="#"]').forEach((link) => {
  link.addEventListener('click', (e) => {
    const activateTabId = link.getAttribute('data-activate-tab');
    if (activateTabId) {
      const targetTab = document.getElementById(activateTabId);
      if (targetTab) targetTab.click();
    }
    const href = link.getAttribute('href');
    if (!href || href === '#') return;
    const target = document.querySelector(href);
    if (target) {
      e.preventDefault();
      target.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  });
});

// Mobile nav drawer + Learn dropdown menu (semantic button + hidden)
const navToggle = document.querySelector('.nav-toggle');
const navMenu = document.querySelector('.nav-links');

if (navToggle && navMenu) {
  navToggle.setAttribute('aria-expanded', 'false');
  navToggle.addEventListener('click', () => {
    const open = navMenu.classList.toggle('open');
    navToggle.setAttribute('aria-expanded', open ? 'true' : 'false');
  });

  navMenu.addEventListener('click', (event) => {
    if (event.target.tagName === 'A' && navMenu.classList.contains('open')) {
      navMenu.classList.remove('open');
      navToggle.setAttribute('aria-expanded', 'false');
    }
  });
}

document.querySelectorAll('.nav-dropdown').forEach((wrap) => {
  const btn = wrap.querySelector('.nav-dropdown-trigger');
  const menu = wrap.querySelector('.nav-dropdown-menu');
  if (!btn || !menu) return;

  const setOpen = (isOpen) => {
    btn.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
    menu.hidden = !isOpen;
  };

  btn.addEventListener('click', (e) => {
    e.stopPropagation();
    setOpen(menu.hidden);
  });

  wrap.addEventListener('focusout', (e) => {
    if (e.relatedTarget && !wrap.contains(e.relatedTarget)) {
      setOpen(false);
    }
  });

  document.addEventListener('click', (e) => {
    if (!wrap.contains(e.target)) setOpen(false);
  });

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && !menu.hidden) {
      setOpen(false);
      btn.focus();
    }
  });
});

// Subtle scroll-reveal animations
const revealTargets = document.querySelectorAll('.reveal');
if (revealTargets.length && 'IntersectionObserver' in window) {
  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('active');
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.08 }
  );
  revealTargets.forEach((el) => observer.observe(el));
} else {
  revealTargets.forEach((el) => el.classList.add('active'));
}

// Dark mode toggle (icons swap cleanly via CSS [data-theme="dark"])
const themeToggle = document.getElementById('theme-toggle');
const darkMedia = window.matchMedia('(prefers-color-scheme: dark)');

function applyTheme(theme) {
  document.documentElement.setAttribute('data-theme', theme);
  if (themeToggle) {
    const isDark = theme === 'dark';
    themeToggle.setAttribute('aria-pressed', isDark ? 'true' : 'false');
    themeToggle.setAttribute('aria-label', isDark ? 'Switch to light mode' : 'Switch to dark mode');
  }
}

const savedTheme = localStorage.getItem('theme');
applyTheme(savedTheme || (darkMedia.matches ? 'dark' : 'light'));

darkMedia.addEventListener('change', (e) => {
  if (!localStorage.getItem('theme')) {
    applyTheme(e.matches ? 'dark' : 'light');
  }
});

if (themeToggle) {
  themeToggle.addEventListener('click', () => {
    const current = document.documentElement.getAttribute('data-theme');
    const next = current === 'dark' ? 'light' : 'dark';
    localStorage.setItem('theme', next);
    applyTheme(next);
  });
}

// Generic accessible tablist helper (Proof Console, Stage/Tier Explorers & Audience Switcher)
function wireTabGroup(tabSelector) {
  const tabs = Array.from(document.querySelectorAll(tabSelector));
  if (!tabs.length) return null;

  function activateTab(selectedBtn, scrollIntoView = true) {
    tabs.forEach((btn) => {
      const isSelected = btn === selectedBtn;
      btn.setAttribute('aria-selected', isSelected ? 'true' : 'false');
      const targetId = btn.getAttribute('aria-controls');
      const panel = targetId ? document.getElementById(targetId) : null;
      if (panel) panel.hidden = !isSelected;
    });
    if (scrollIntoView && selectedBtn && typeof selectedBtn.scrollIntoView === 'function') {
      selectedBtn.scrollIntoView({ block: 'nearest', inline: 'nearest' });
    }
  }

  tabs.forEach((btn, idx) => {
    btn.addEventListener('click', () => activateTab(btn));
    btn.addEventListener('keydown', (e) => {
      let nextIdx = null;
      if (e.key === 'ArrowRight') nextIdx = (idx + 1) % tabs.length;
      if (e.key === 'ArrowLeft') nextIdx = (idx - 1 + tabs.length) % tabs.length;
      if (nextIdx !== null) {
        e.preventDefault();
        tabs[nextIdx].focus();
        activateTab(tabs[nextIdx]);
      }
    });
  });

  return activateTab;
}

wireTabGroup('.lab-tab-btn');
wireTabGroup('.tier-tab-btn');
const activateAudienceTab = wireTabGroup('.audience-tab');

// Deep-link support for homepage #learn / #hire switcher
if (activateAudienceTab) {
  const syncHash = () => {
    const hash = window.location.hash;
    if (hash === '#hire') {
      const btn = document.getElementById('aud-tab-hire');
      if (btn) activateAudienceTab(btn, false);
    } else if (hash === '#learn') {
      const btn = document.getElementById('aud-tab-learn');
      if (btn) activateAudienceTab(btn, false);
    }
  };
  syncHash();
  window.addEventListener('hashchange', syncHash);
}

// Course Catalogue Filtering (courses.html)
const filterButtons = document.querySelectorAll('.filter-btn');
const catalogCards = document.querySelectorAll('.catalog-card');
const catalogCount = document.getElementById('catalog-count');

if (filterButtons.length && catalogCards.length) {
  filterButtons.forEach((btn) => {
    btn.addEventListener('click', () => {
      const cat = btn.getAttribute('data-filter') || 'all';
      filterButtons.forEach((b) => b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'));
      let shown = 0;
      catalogCards.forEach((card) => {
        const tags = (card.getAttribute('data-tags') || '').split(/\s+/);
        const match = cat === 'all' || tags.includes(cat);
        card.hidden = !match;
        if (match) shown += 1;
      });
      if (catalogCount) {
        catalogCount.textContent = `Showing ${shown} of ${catalogCards.length} 1-to-1 offerings`;
      }
    });
  });
}

// Contact page: URL prefill + global browser timezone hours + mailto handler
const contactForm = document.getElementById('contact-form');
const formStatus = document.getElementById('form-status');
const INTENT_LABELS = {
  cyber: 'Cybersecurity, Networking & Linux (45-Min Trial)',
  python: 'Python for Data Analysis & Automation (Free 45-Min Trial)',
  typescript: 'TypeScript & Node.js Backend Systems — Express 5 & NestJS 11 (Free 45-Min Trial)',
  backend: '1-to-1 Backend Engineering & APIs — Python/Node.js & SQL/NoSQL (Free 45-Min Trial)',
  isc2: 'ISC2 CC 23-Session Exam Prep (45-Min Trial)',
  uni: 'University / Coursework Lab Support (1-to-1)',
  chess: 'Chess, Board Games & Young Learners (1-to-1)',
  n8n: 'n8n & AI Workflow Automation (Free 45-Min Trial or Done-For-You)',
  software: 'Custom Software Engineering Project'
};

if (contactForm) {
  const params = new URLSearchParams(window.location.search);
  const topic = params.get('topic');
  const track = params.get('track');
  if (topic && INTENT_LABELS[topic]) {
    const radio = contactForm.querySelector(`input[name="intent"][value="${topic}"]`);
    if (radio) radio.checked = true;
  }
  const msgEl = document.getElementById('contact-message');
  if (msgEl && !msgEl.value && (topic || track)) {
    if (track) {
      msgEl.value = `Hi Adewale, I completed the Logicbase Track Matcher and matched with [${track}]. I would like to book a 45-minute hands-on trial session.`;
    } else if (topic === 'python') {
      msgEl.value = 'Hi Adewale, I would like to book the free 45-minute Python for Data Analysis & Automation trial session (Operation Revenue Leak).';
    } else if (topic === 'typescript') {
      msgEl.value = 'Hi Adewale, I would like to book the free 45-minute TypeScript & Node.js Backend Systems trial session (Operation Webhook Storm).';
    } else if (topic === 'backend') {
      msgEl.value = 'Hi Adewale, I am interested in 1-to-1 Backend Engineering & API coaching (Python/Node.js & SQL/NoSQL). Let us schedule a 45-minute trial.';
    } else if (topic === 'isc2') {
      msgEl.value = 'Hi Adewale, I would like to book a 45-minute trial session for the 23-session ISC2 CC Exam Prep Path.';
    } else if (topic === 'chess') {
      msgEl.value = 'Hi Adewale, I am interested in 1-to-1 Chess / Strategy Board Games coaching.';
    } else if (topic === 'n8n') {
      msgEl.value = 'Hi Adewale, I would like to book the free 45-minute n8n & AI Workflow Automation trial session (Operation Lead Flood), or discuss a done-for-you workflow build.';
    } else if (topic === 'software') {
      msgEl.value = 'Hi Adewale, I would like to discuss a custom software engineering or EdTech build.';
    }
  }

  contactForm.addEventListener('submit', (e) => {
    e.preventDefault();
    const data = new FormData(contactForm);
    const name = String(data.get('name') || '').trim();
    const email = String(data.get('email') || '').trim();
    const timezone = String(data.get('timezone') || '').trim();
    const intent = String(data.get('intent') || 'cyber');
    const message = String(data.get('message') || '').trim();
    const intentLabel = INTENT_LABELS[intent] || intent;

    const subject = `Logicbase enquiry: ${intentLabel}`;
    const body = [
      `Name: ${name}`,
      `Email: ${email}`,
      timezone ? `Timezone / Country: ${timezone}` : '',
      `Interest: ${intentLabel}`,
      '',
      'Message:',
      message
    ].filter(Boolean).join('\n');
    const mailto = `mailto:admin@baselogic.dev?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;

    const btn = contactForm.querySelector('button[type="submit"]');
    const originalText = btn.textContent;
    btn.textContent = 'Opening mail client...';
    btn.disabled = true;
    if (formStatus) {
      formStatus.textContent = 'Preparing your email message for admin@baselogic.dev...';
    }

    setTimeout(() => {
      window.location.href = mailto;
      setTimeout(() => {
        btn.textContent = 'Message Ready!';
        if (formStatus) {
          formStatus.textContent = 'Email draft opened! Prefer WhatsApp? Use the WhatsApp link on this page.';
        }
        contactForm.reset();
        setTimeout(() => {
          btn.textContent = originalText;
          btn.disabled = false;
        }, 3000);
      }, 900);
    }, 350);
  });
}

// Live Global Timezone Availability Display (contact.html)
const tzDisplay = document.getElementById('local-timezone-hours');
if (tzDisplay) {
  try {
    const userTz = Intl.DateTimeFormat().resolvedOptions().timeZone || 'your local timezone';
    const startUtc = new Date('2026-12-16T08:00:00Z'); // 09:00 WAT (UTC+1)
    const endUtc = new Date('2026-12-16T20:00:00Z');   // 21:00 WAT (UTC+1)
    const fmt = new Intl.DateTimeFormat(undefined, { hour: '2-digit', minute: '2-digit', timeZoneName: 'short' });
    tzDisplay.textContent = `Core live coaching hours (09:00–21:00 WAT) equal ${fmt.format(startUtc)} – ${fmt.format(endUtc)} in ${userTz}.`;
  } catch (err) {
    tzDisplay.textContent = 'Live 1-to-1 sessions run flexibly across UK, EU, US/Canada, and West African timezones (09:00–21:00 WAT / UTC+1).';
  }
}
