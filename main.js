// ── Typing animation ──────────────────────────────────────────────
const roles = JSON.parse(document.body.dataset.roles || '[]');
const typedEl = document.getElementById('typed-text');

if (typedEl && roles.length) {
  let roleIndex = 0;
  let charIndex = 0;
  let deleting = false;

  function type() {
    const current = roles[roleIndex];

    if (deleting) {
      typedEl.textContent = current.slice(0, charIndex--);
    } else {
      typedEl.textContent = current.slice(0, charIndex++);
    }

    let delay = deleting ? 50 : 100;

    if (!deleting && charIndex > current.length) {
      delay = 1800;          // pause at end
      deleting = true;
    } else if (deleting && charIndex < 0) {
      deleting = false;
      charIndex = 0;
      roleIndex = (roleIndex + 1) % roles.length;
      delay = 400;           // pause before next word
    }

    setTimeout(type, delay);
  }

  type();
}

// ── Skill progress bars (scroll-triggered) ───────────────────────
function animateBars() {
  document.querySelectorAll('.progress-bar[data-width]').forEach(bar => {
    const rect = bar.getBoundingClientRect();
    if (rect.top < window.innerHeight - 50 && bar.style.width === '0%') {
      bar.style.width = bar.dataset.width + '%';
    }
  });
}

window.addEventListener('scroll', animateBars);
window.addEventListener('load', animateBars);

// ── Active nav link on scroll ─────────────────────────────────────
const sections = document.querySelectorAll('section[id]');
const navLinks  = document.querySelectorAll('.nav-link');

window.addEventListener('scroll', () => {
  let current = '';
  sections.forEach(section => {
    if (window.scrollY >= section.offsetTop - 100) {
      current = section.getAttribute('id');
    }
  });
  navLinks.forEach(link => {
    link.classList.remove('active');
    if (link.getAttribute('href') === '#' + current) {
      link.classList.add('active');
    }
  });
});

// ── Fade-in sections on scroll ────────────────────────────────────
const observer = new IntersectionObserver(
  entries => entries.forEach(e => {
    if (e.isIntersecting) {
      e.target.classList.add('visible');
      observer.unobserve(e.target);
    }
  }),
  { threshold: 0.1 }
);

document.querySelectorAll('.section').forEach(s => {
  s.classList.add('fade-ready');
  observer.observe(s);
});
