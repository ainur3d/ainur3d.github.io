(() => {
  document.documentElement.classList.add('js');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // lightbox with prev / next through every video card
  const lb = document.querySelector('.lb'), lbv = lb.querySelector('video');
  const lbt = lb.querySelector('figcaption b'), lbn = lb.querySelector('figcaption small');
  const items = [...document.querySelectorAll('button[data-src]')];
  let cur = -1, lastFocus = null;
  const show = i => {
    cur = (i + items.length) % items.length;
    const el = items[cur];
    lbv.src = el.dataset.src; lbt.textContent = el.dataset.title || ''; lbn.textContent = el.dataset.note || '';
    lbv.muted = false; lbv.play().catch(() => {});
  };
  const open = el => { lastFocus = el; lb.classList.add('open'); document.body.style.overflow = 'hidden'; show(items.indexOf(el)); lb.querySelector('.x').focus(); };
  const close = () => { lb.classList.remove('open'); document.body.style.overflow = ''; lbv.pause(); lbv.removeAttribute('src'); lbv.load(); lastFocus && lastFocus.focus(); };
  items.forEach(el => el.addEventListener('click', () => open(el)));
  lb.querySelector('.x').onclick = close;
  lb.querySelector('.pv').onclick = () => show(cur - 1);
  lb.querySelector('.nx').onclick = () => show(cur + 1);
  lb.addEventListener('click', e => { if (e.target === lb) close(); });
  document.addEventListener('keydown', e => {
    if (!lb.classList.contains('open')) return;
    if (e.key === 'Escape') close();
    if (e.key === 'ArrowLeft') show(cur - 1);
    if (e.key === 'ArrowRight') show(cur + 1);
  });

  // cards play muted on their own while they are on screen (not on Save-Data or reduced motion)
  const saveData = navigator.connection && navigator.connection.saveData;
  const cards = [...document.querySelectorAll('.card[data-src]')];
  if (!reduce && !saveData && 'IntersectionObserver' in window) {
    const vio = new IntersectionObserver(es => es.forEach(e => {
      const card = e.target, v = card.querySelector('video');
      if (e.isIntersecting && e.intersectionRatio >= .55) {
        if (!v.src) v.src = v.dataset.src;
        v.play().then(() => card.classList.add('playing')).catch(() => {});
      } else { v.pause(); }
    }), { threshold: [0, .55, 1] });
    cards.forEach(c => vio.observe(c));
  }

  // swipe rails: arrows, progress bar, mouse drag
  document.querySelectorAll('.rail').forEach(rail => {
    const tr = rail.querySelector('.track'), bar = rail.querySelector('.bar i');
    const prev = rail.querySelector('.prev'), next = rail.querySelector('.next');
    const upd = () => {
      const max = tr.scrollWidth - tr.clientWidth;
      rail.classList.toggle('fits', max < 4);
      const vis = tr.clientWidth / tr.scrollWidth;
      bar.style.width = Math.min(100, (vis + (1 - vis) * (max > 0 ? tr.scrollLeft / max : 0)) * 100) + '%';
      prev.disabled = tr.scrollLeft < 4; next.disabled = tr.scrollLeft > max - 4;
    };
    const step = d => tr.scrollBy({ left: d * tr.clientWidth * .7, behavior: reduce ? 'auto' : 'smooth' });
    prev.onclick = () => step(-1); next.onclick = () => step(1);
    tr.addEventListener('scroll', upd, { passive: true }); addEventListener('resize', upd); upd();
    let sx = 0, sl = 0, down = false, moved = false;
    tr.addEventListener('pointerdown', e => { if (e.pointerType !== 'mouse') return; down = true; moved = false; sx = e.clientX; sl = tr.scrollLeft; });
    addEventListener('pointermove', e => {
      if (!down) return;
      const dx = e.clientX - sx;
      if (!moved && Math.abs(dx) > 6) { moved = true; tr.classList.add('drag'); }
      if (moved) tr.scrollLeft = sl - dx;
    });
    addEventListener('pointerup', () => {
      if (!down) return; down = false;
      if (moved) { setTimeout(() => tr.classList.remove('drag'), 0); }
    });
    tr.addEventListener('click', e => { if (moved) { e.stopPropagation(); e.preventDefault(); moved = false; } }, true);
  });

  // cursor label over videos (desktop)
  const curEl = document.querySelector('.cur');
  if (!reduce && matchMedia('(hover:hover) and (pointer:fine)').matches) {
    let x = -200, y = -200, on = false;
    addEventListener('mousemove', e => {
      x = e.clientX; y = e.clientY;
      const t = e.target.closest && e.target.closest('.card[data-src], .stage .reel');
      const drag = document.querySelector('.track.drag');
      on = !!t && !drag;
      curEl.classList.toggle('on', on);
      curEl.style.transform = `translate3d(${x}px,${y}px,0) scale(${on ? 1 : 0})`;
    }, { passive: true });
  }

  document.querySelectorAll('.lang').forEach(a => a.addEventListener('click', () => { try { localStorage.setItem('lang', a.hreflang); } catch (e) {} }));

  // nav: border on scroll, active section, to-top
  const nav = document.querySelector('.nav'), tt = document.querySelector('.totop');
  addEventListener('scroll', () => { nav.classList.toggle('scrolled', scrollY > 8); tt.classList.toggle('show', scrollY > 700); }, { passive: true });
  tt.addEventListener('click', () => scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' }));
  const links = new Map([...document.querySelectorAll('.nav ul a')].map(a => [a.getAttribute('href').slice(1), a]));
  const secs = [...document.querySelectorAll('section[id]')];
  const spy = () => {
    let id = null;
    for (const s of secs) if (s.getBoundingClientRect().top < innerHeight * .45) id = s.dataset.nav || s.id;
    links.forEach((a, k) => a.classList.toggle('on', k === id));
  };
  addEventListener('scroll', spy, { passive: true }); spy();

  // reveal on scroll
  if (!reduce && 'IntersectionObserver' in window) {
    const els = document.querySelectorAll('.sec .row, .sec .rail, .sec .sh, .sec .nda, .about > *, .contact > *');
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.remove('rv'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px' });
    els.forEach(el => { if (el.getBoundingClientRect().top > innerHeight) { el.classList.add('rv'); io.observe(el); } });
  }

  // hero reel: pause button, reduced motion, offscreen
  const hv = document.querySelector('.reel video'), rp = document.querySelector('.rp');
  document.querySelector('.reel-open').addEventListener('click', () => document.querySelector('.stage .reel').click());
  // muted preview skips the name title cards at the start and end of the reel
  const IN = 2.0, OUT = 31.8;
  hv.addEventListener('timeupdate', () => { if (hv.currentTime >= OUT || hv.currentTime < IN - .3) hv.currentTime = IN; });
  hv.addEventListener('ended', () => { hv.currentTime = IN; hv.play().catch(() => {}); });
  let paused = reduce;
  const sync = () => { rp.setAttribute('aria-label', paused ? '__PLAY__' : '__PAUSE__'); rp.setAttribute('aria-pressed', String(paused)); };
  if (paused) { hv.removeAttribute('autoplay'); hv.pause(); }
  sync();
  rp.addEventListener('click', e => { e.stopPropagation(); paused = !paused; paused ? hv.pause() : hv.play().catch(() => {}); sync(); });
  new IntersectionObserver(([e]) => { (e.isIntersecting && !paused) ? hv.play().catch(() => {}) : hv.pause(); }).observe(hv);
})();
