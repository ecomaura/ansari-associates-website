(() => {
  const d = document, $ = (s, c = d) => c.querySelector(s), $$ = (s, c = d) => [...c.querySelectorAll(s)];
  const hdr = $('.hdr'), nt = $('.nt');
  const yr = $('#yr'); if (yr) yr.textContent = new Date().getFullYear();

  // sticky header state
  const onScroll = () => hdr.classList.toggle('sc', scrollY > 10);
  onScroll(); addEventListener('scroll', onScroll, { passive: true });

  // mobile drawer
  const setNav = o => { d.body.classList.toggle('no', o); nt.setAttribute('aria-expanded', o); };
  nt.addEventListener('click', () => setNav(!d.body.classList.contains('no')));
  $('.ov').addEventListener('click', () => setNav(false));
  $$('.nav a').forEach(a => a.addEventListener('click', () => setNav(false)));
  addEventListener('keydown', e => e.key === 'Escape' && setNav(false));
  addEventListener('resize', () => innerWidth > 960 && setNav(false));

  // scroll reveal
  const io = 'IntersectionObserver' in window ? new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }), { threshold: .12, rootMargin: '0px 0px -6% 0px' }) : null;
  $$('[data-r]').forEach(el => io ? io.observe(el) : el.classList.add('in'));

  // counters
  const cio = 'IntersectionObserver' in window ? new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return; cio.unobserve(e.target);
    const el = e.target, n = +el.dataset.n, s = el.dataset.s || '', t0 = performance.now(), D = 1600;
    const step = t => { const p = Math.min((t - t0) / D, 1), v = Math.round(n * (1 - Math.pow(1 - p, 4)));
      el.textContent = v.toLocaleString('en-IN') + s; if (p < 1) requestAnimationFrame(step); };
    requestAnimationFrame(step);
  }), { threshold: .5 }) : null;
  $$('[data-n]').forEach(el => cio ? cio.observe(el) : (el.textContent = el.dataset.n + (el.dataset.s || '')));

  // accordion
  $$('.aq').forEach(b => b.addEventListener('click', () => {
    const it = b.parentElement, o = !it.classList.contains('open');
    it.classList.toggle('open', o); b.setAttribute('aria-expanded', o);
  }));

  // tabs
  $$('.tb').forEach(b => b.addEventListener('click', () => {
    $$('.tb').forEach(x => x.classList.toggle('on', x === b));
    $$('.tpn').forEach(p => p.classList.toggle('on', p.id === b.dataset.t));
  }));

  // contact form -> WhatsApp
  const f = $('#wf');
  if (f) f.addEventListener('submit', e => {
    e.preventDefault();
    const v = n => f.elements[n].value.trim(), err = $('#fe');
    if (v('name').length < 2) { err.textContent = 'Please enter your name.'; f.elements.name.focus(); return; }
    if (!/^[+\d][\d\s-]{8,14}$/.test(v('phone'))) { err.textContent = 'Please enter a valid mobile number.'; f.elements.phone.focus(); return; }
    err.textContent = '';
    const m = `Hello Ansari & Associates,\nName: ${v('name')}\nMobile: ${v('phone')}\nService: ${v('service')}\n` + (v('msg') ? `Message: ${v('msg')}` : '');
    const w = open('https://wa.me/919702803836?text=' + encodeURIComponent(m), '_blank', 'noopener');
    if (!w) location.href = 'https://wa.me/919702803836?text=' + encodeURIComponent(m);
  });

  // smooth page transitions
  $$('a[href]').forEach(a => {
    const h = a.getAttribute('href');
    if (!h || h[0] === '#' || a.target === '_blank' || /^(mailto|tel|https?:)/.test(h)) return;
    a.addEventListener('click', e => {
      if (e.metaKey || e.ctrlKey || e.shiftKey || e.button) return;
      e.preventDefault(); d.body.classList.add('leave');
      setTimeout(() => (location.href = a.href), 240);
    });
  });
  addEventListener('pageshow', e => e.persisted && d.body.classList.remove('leave'));
})();
