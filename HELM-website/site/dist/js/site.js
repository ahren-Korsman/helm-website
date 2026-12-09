(() => {
  // Mobile menu
  const menu = document.getElementById('menu');
  const open = document.querySelector('.burger');
  if (menu && open) {
    const close = menu.querySelector('.menu__close');
    const set = (o) => {
      menu.classList.toggle('is-open', o);
      open.setAttribute('aria-expanded', o);
      document.body.style.overflow = o ? 'hidden' : '';
      (o ? close : open).focus();
    };
    open.addEventListener('click', () => set(true));
    close.addEventListener('click', () => set(false));
    menu.querySelectorAll('a').forEach((a) => a.addEventListener('click', () => set(false)));
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && menu.classList.contains('is-open')) set(false); });
  }

  // Sticky consultation bar on mobile: appears after the first header, hides near the closing call to action and footer
  const bar = document.querySelector('.m-bar');
  const top = document.querySelector('.hero, .page-head');
  const end = document.querySelector('.closing, .footer');
  if (bar && top && 'IntersectionObserver' in window) {
    let pastTop = false, atEnd = false;
    const sync = () => bar.classList.toggle('is-on', pastTop && !atEnd);
    new IntersectionObserver(([e]) => { pastTop = !e.isIntersecting; sync(); }).observe(top);
    if (end) new IntersectionObserver(([e]) => { atEnd = e.isIntersecting; sync(); }).observe(end);
  }

  // Consultation form
  const form = document.getElementById('consult-form');
  if (form) {
    const pre = new URLSearchParams(location.search).get('membership');
    if (pre) { const r = form.querySelector(`input[name="membership"][value="${CSS.escape(pre)}"]`); if (r) r.checked = true; }
    const messages = {
      name: 'Please enter your name.',
      phone: 'Please enter a phone number so we can call you.',
      email: 'Please enter a valid email address.',
      length: 'Please choose your boat’s length.',
      kept: 'Please tell us where your boat is kept.',
    };
    const check = (el) => {
      const field = el.closest('.field');
      const err = field && field.querySelector('.err');
      const ok = el.checkValidity();
      if (field) field.classList.toggle('invalid', !ok);
      if (err) err.textContent = ok ? '' : messages[el.name] || 'Please complete this field.';
      el.setAttribute('aria-invalid', !ok);
      return ok;
    };
    form.querySelectorAll('[required]').forEach((el) => el.addEventListener('blur', () => check(el)));
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const bad = [...form.querySelectorAll('[required]')].filter((el) => !check(el));
      if (bad.length) { bad[0].focus(); return; }
      // Sent to Netlify Forms, which emails each request (set the address in Netlify: Forms > Form notifications).
      const btn = form.querySelector('button[type="submit"]');
      const fail = form.querySelector('.form-fail');
      btn.disabled = true; btn.textContent = 'Sending…'; fail.hidden = true;
      fetch('/', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams(new FormData(form)).toString() })
        .then((r) => { if (!r.ok) throw new Error(r.status); form.classList.add('is-sent'); form.querySelector('.form-done').focus(); })
        .catch(() => { fail.hidden = false; btn.disabled = false; btn.textContent = 'Request a Consultation'; });
    });
  }
})();
