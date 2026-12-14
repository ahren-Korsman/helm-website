(() => {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.documentElement.classList.add('js');

  // Stagger index for children of animated groups
  document.querySelectorAll('[data-reveal="stagger"], [data-reveal="plans"], [data-reveal="steps"], .report__rows').forEach((g) =>
    [...g.children].forEach((c, i) => c.style.setProperty('--k', i)));


  // Reveal on scroll
  const items = document.querySelectorAll('[data-reveal]');
  if ('IntersectionObserver' in window && !reduce) {
    const io = new IntersectionObserver((es) => es.forEach((e) => {
      if (!e.isIntersecting) return;
      e.target.classList.add('in'); io.unobserve(e.target);
    }), { threshold: 0.18, rootMargin: '0px 0px -40px 0px' });
    items.forEach((el) => io.observe(el));
  } else items.forEach((el) => el.classList.add('in'));

  // Sticky nav once the page header scrolls away
  const head = document.querySelector('.hero, .head');
  const nav = head && head.querySelector('.nav');
  if (nav && 'IntersectionObserver' in window) {
    const fixed = nav.cloneNode(true); fixed.classList.add('nav--fixed'); fixed.setAttribute('aria-hidden', 'true');
    fixed.querySelectorAll('a,button').forEach((a) => a.setAttribute('tabindex', '-1'));
    document.body.appendChild(fixed);
    fixed.querySelector('.burger').addEventListener('click', () => document.querySelector('.burger').click());
    new IntersectionObserver(([e]) => fixed.classList.toggle('is-on', !e.isIntersecting), { rootMargin: '-120px 0px 0px 0px' }).observe(head);
  }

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
  const top = document.querySelector('.hero, .head');
  const end = document.querySelector('.closing, .footer');
  if (bar && top && 'IntersectionObserver' in window) {
    let pastTop = false, atEnd = false;
    const sync = () => bar.classList.toggle('is-on', pastTop && !atEnd);
    new IntersectionObserver(([e]) => { pastTop = !e.isIntersecting; sync(); }).observe(top);
    if (end) new IntersectionObserver(([e]) => { atEnd = e.isIntersecting; sync(); }).observe(end);
  }

  // Consultation form
  const form = document.getElementById('check-form');
  if (form) {
    const pre = new URLSearchParams(location.search).get('plan');
    const sel = form.querySelector('select[name="membership"]');
    if (pre && sel && [...sel.options].some((o) => o.value === pre)) sel.value = pre;
    const messages = {
      name: 'Please enter your name.',
      phone: 'Please enter a phone number so we can call you.',
      email: 'Please enter a valid email address.',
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
        .catch(() => { fail.hidden = false; btn.disabled = false; btn.textContent = 'Book a free boat check'; });
    });
  }
})();
