// Smooth scrolling for anchor links
const navLinks = document.querySelectorAll('a[href^="#"]');
navLinks.forEach((link) => {
  link.addEventListener('click', (e) => {
    const href = link.getAttribute('href');
    if (!href || href === '#') return;
    const target = document.querySelector(href);
    if (target) {
      e.preventDefault();
      target.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  });
});

// Mobile nav toggle
const navToggle = document.querySelector('.nav-toggle');
const navMenu = document.querySelector('.nav-links');

if (navToggle && navMenu) {
  navToggle.setAttribute('aria-expanded', 'false');
  navToggle.addEventListener('click', () => {
    navMenu.classList.toggle('open');
    const expanded = navMenu.classList.contains('open') ? 'true' : 'false';
    navToggle.setAttribute('aria-expanded', expanded);
  });

  navMenu.addEventListener('click', (event) => {
    if (event.target.tagName === 'A' && navMenu.classList.contains('open')) {
      navMenu.classList.remove('open');
      navToggle.setAttribute('aria-expanded', 'false');
    }
  });
}

// Intersection Observer for fade-in animations and active nav links
const sections = document.querySelectorAll('section');
const navItems = document.querySelectorAll('.nav-links a[href^="#"]');

if (sections.length) {
  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('active');
          const id = entry.target.getAttribute('id');
          if (id) {
            navItems.forEach((link) => {
              link.classList.remove('active');
              if (link.getAttribute('href') === `#${id}`) {
                link.classList.add('active');
              }
            });
          }
        }
      });
    },
    { threshold: 0.12 }
  );

  sections.forEach((section) => {
    const reveals = section.querySelectorAll('.reveal');
    reveals.forEach((el) => observer.observe(el));
    observer.observe(section);
  });
}

// Dark mode toggle respecting system preference + live changes
const themeToggle = document.getElementById('theme-toggle');
const darkMedia = window.matchMedia('(prefers-color-scheme: dark)');

function applyTheme(theme) {
  document.documentElement.setAttribute('data-theme', theme);
  if (themeToggle) {
    themeToggle.textContent = theme === 'dark' ? '☀️' : '🌙';
    themeToggle.setAttribute('aria-pressed', theme === 'dark' ? 'true' : 'false');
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

// Contact form mailto handler for the static GitHub Pages site
const form = document.getElementById('contact-form');
const formStatus = document.getElementById('form-status');
const INTENT_LABELS = {
  cyber: 'Cybersecurity, Networking & ISC2 CC (45-Min Trial)',
  chess: 'Chess, Board Games & Young Learners (1-to-1)',
  upcoming: 'Upcoming 1-to-1 Courses Waitlist (SWE / Python / JS)',
  software: 'Custom Software Development Project'
};

if (form) {
  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const data = new FormData(form);
    const name = String(data.get('name') || '').trim();
    const email = String(data.get('email') || '').trim();
    const intent = String(data.get('intent') || 'cyber');
    const message = String(data.get('message') || '').trim();
    const intentLabel = INTENT_LABELS[intent] || intent;

    const subject = `Logicbase enquiry: ${intentLabel}`;
    const body = [
      `Name: ${name}`,
      `Email: ${email}`,
      `Interest: ${intentLabel}`,
      '',
      'Message:',
      message
    ].join('\n');
    const mailto = `mailto:admin@baselogic.dev?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;

    const btn = form.querySelector('button[type="submit"]');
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
          formStatus.textContent = 'Email draft opened! You can also message us anytime on WhatsApp.';
        }
        form.reset();
        setTimeout(() => {
          btn.textContent = originalText;
          btn.disabled = false;
        }, 3000);
      }, 900);
    }, 350);
  });
}
