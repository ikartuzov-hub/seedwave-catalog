/* Под Ёлочку — слой 1 (движок страницы). Про язык и тексты не знает: берёт ui.{lang}.json и rules.json.
   Вау-механика: небо меняется само — мерцающие тёплые звёзды ↔ падающий снег; дымоход-контроль кнопками. */
(() => {
  'use strict';
  const BASE = '/elka/';
  const LANGS = ['pt', 'en', 'ru', 'es', 'de'];
  const LANG = LANGS.includes(document.documentElement.lang) ? document.documentElement.lang : 'pt';
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const qs = new URLSearchParams(location.search);
  const store = {
    get(k) { try { return localStorage.getItem('elka.' + k); } catch (e) { return null; } },
    set(k, v) { try { localStorage.setItem('elka.' + k, v); } catch (e) { /* приватный режим */ } }
  };
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const seen = {};

  /* ---------- аналитика: очередь до загрузки общего счётчика ---------- */
  const queue = [];
  const track = (name, props) => { if (window.swTrack) window.swTrack(name, props || {}); else queue.push([name, props || {}]); };
  const once = (name, props) => { if (!seen[name]) { seen[name] = 1; track(name, props); } };
  const flush = setInterval(() => { if (!window.swTrack) return; clearInterval(flush); queue.splice(0).forEach(q => window.swTrack(q[0], q[1])); }, 400);
  setTimeout(() => clearInterval(flush), 20000);

  /* ---------- тема ---------- */
  const tq = qs.get('theme');
  let theme = (tq === 'light' || tq === 'dark') ? tq : store.get('theme');
  if (!theme) theme = matchMedia('(prefers-color-scheme: light)').matches ? 'light' : 'dark';
  const applyTheme = () => {
    document.documentElement.dataset.theme = theme;
    const m = $('meta[name="theme-color"]'); if (m) m.content = theme === 'light' ? '#FBF3E4' : '#0F1420';
    const b = $('#themeBtn'); if (b) b.textContent = theme === 'light' ? '☾' : '☀';
  };
  applyTheme();

  /* ---------- язык: путь = язык; авто-выбор только при первом входе на корень ---------- */
  const langPath = l => (l === 'pt' ? BASE : BASE + l + '/');
  const isBot = /bot|crawl|spider|preview|lighthouse/i.test(navigator.userAgent) || navigator.webdriver;
  if (LANG === 'pt' && !store.get('lang') && !isBot) {
    const want = (qs.get('lang') || navigator.language || 'pt').slice(0, 2).toLowerCase();
    if (want !== 'pt' && LANGS.includes(want)) { location.replace(langPath(want) + location.search); return; }
  }
  store.set('lang', LANG);

  let T, R;
  Promise.all([fetch(BASE + 'ui.' + LANG + '.json').then(r => r.json()), fetch(BASE + 'rules.json').then(r => r.json())])
    .then(([ui, rules]) => { T = ui; R = rules; init(); })
    .catch(() => { /* страница уже запечена в HTML — без словаря просто без анимаций */ });

  function init() {
    $('#themeBtn').onclick = () => { theme = theme === 'light' ? 'dark' : 'light'; store.set('theme', theme); applyTheme(); syncLinks(); track('elka_theme', { theme }); };
    const lb = $('#langBtn'), menu = $('#langMenu');
    lb.onclick = e => { e.stopPropagation(); menu.classList.toggle('open'); };
    document.addEventListener('click', () => menu.classList.remove('open'));
    $('#year').textContent = new Date().getFullYear();
    syncLinks();
    track('elka_open', { from: qs.get('utm_source') || '' });

    $$('[data-cta]').forEach(a => a.addEventListener('click', () => track('elka_add_group', { where: a.dataset.cta })));
    $('#ctaLook').addEventListener('click', () => track('elka_look_bot'));
    $$('[data-wa]').forEach(a => a.addEventListener('click', () => track('elka_play_wa', { where: a.dataset.wa })));
    $('#shareBtn').onclick = share;
    $$('.door').forEach(a => a.addEventListener('click', () => track('elka_door', { to: a.dataset.door })));

    video(); demo(); watch(); sky();
  }

  function syncLinks() {
    const t = 'theme=' + theme;
    $('#langMenu').innerHTML = LANGS.map(l => `<a href="${langPath(l)}?${t}" ${l === LANG ? 'aria-current="true"' : ''} hreflang="${l}">${l.toUpperCase()}</a>`).join('');
    const hub = $('#hubLink'); if (hub) hub.href = 'https://seedwave.pt/hub/?lang=' + LANG + '&' + t + '&utm_source=elka&utm_medium=footer';
    const d = $('.door[data-door="hub"]'); if (d) d.href = 'https://seedwave.pt/hub/?lang=' + LANG + '&' + t + '&utm_source=elka&utm_medium=door';
  }

  /* ---------- ролик: играет, когда виден ---------- */
  function video() {
    const el = $('#video video'); if (!el) return;
    el.addEventListener('play', () => once('elka_video_play'));
    el.addEventListener('timeupdate', () => { if (el.duration && el.currentTime > el.duration - 1) once('elka_video_end'); });
    if (!reduced && 'IntersectionObserver' in window) new IntersectionObserver(es => es.forEach(e => { e.isIntersecting ? el.play().catch(() => {}) : el.pause(); }), { threshold: 0.6 }).observe(el);
  }

  /* ---------- дымоход-контроль ---------- */
  function demo() {
    const roof = $('.roof'), smoke = $('#smoke'), elf = $('#elf'), out = $('#verdict');
    let busy = false;
    $('#wishes').addEventListener('click', e => {
      const b = e.target.closest('[data-i]'); if (!b || busy) return;
      const it = R.demo[+b.dataset.i]; busy = true;
      $$('#wishes .chip').forEach(c => c.classList.toggle('on', c === b));
      track('elka_demo', { wish: it.w, ok: it.ok });
      const finish = () => {
        elf.className = 'elf ' + (it.ok ? 'ok' : 'no'); out.textContent = T[it.v];
        if (it.ok) { smoke.classList.remove('puff'); void smoke.getBBox(); smoke.classList.add('puff'); }
        else { roof.classList.remove('shake'); void roof.getBBox(); roof.classList.add('shake'); }
        busy = false;
      };
      if (reduced || !Element.prototype.animate) { finish(); return; }
      const top = roof.querySelector('.chimney-top').getBoundingClientRect(), from = b.getBoundingClientRect();
      const L = document.createElement('div'); L.className = 'letter'; L.textContent = '✉️';
      L.style.left = (from.left + from.width / 2 - 14) + 'px'; L.style.top = (from.top - 10) + 'px';
      document.body.appendChild(L);
      const dx = top.left + top.width / 2 - (from.left + from.width / 2), dy = top.top - from.top - 6;
      const a = L.animate([
        { transform: 'translate(0,0) rotate(0) scale(1)' },
        { transform: `translate(${dx * .5}px,${dy - 70}px) rotate(-20deg) scale(1.15)`, offset: .55 },
        { transform: `translate(${dx}px,${dy}px) rotate(${it.ok ? 0 : 25}deg) scale(${it.ok ? .3 : .9})` }
      ], { duration: 900, easing: 'cubic-bezier(.3,.7,.4,1)', fill: 'forwards' });
      a.onfinish = () => { setTimeout(() => L.remove(), it.ok ? 0 : 500); finish(); };
    });
  }

  /* ---------- небо: тёплые звёзды ↔ снег, меняются сами ---------- */
  function sky() {
    const c = $('#sky'); if (!c || reduced) return;
    const x = c.getContext('2d'); let W, H, dpr, parts = [], mode = 'stars', fade = 1;
    const make = () => {
      const n = Math.round(Math.min(140, W * H / 9000));
      parts = Array.from({ length: n }, () => ({ x: Math.random() * W, y: Math.random() * H, r: Math.random() * 1.6 + .6, p: Math.random() * 6.28, s: Math.random() * .6 + .25, w: Math.random() * .8 + .2 }));
    };
    const size = () => { dpr = Math.min(2, devicePixelRatio || 1); W = innerWidth; H = innerHeight; c.width = W * dpr; c.height = H * dpr; x.setTransform(dpr, 0, 0, dpr, 0, 0); make(); };
    size(); addEventListener('resize', size);
    setInterval(() => { fade = 0; mode = mode === 'stars' ? 'snow' : 'stars'; once('elka_sky_switch'); }, 22000);
    let t0 = performance.now();
    const frame = t => {
      const dt = Math.min(50, t - t0); t0 = t; fade = Math.min(1, fade + dt / 1500);
      x.clearRect(0, 0, W, H);
      const rgb = getComputedStyle(document.documentElement).getPropertyValue('--star').trim() || '255,214,120';
      for (const p of parts) {
        if (mode === 'stars') {
          p.p += dt * .002 * p.s;
          const a = (.35 + .65 * (Math.sin(p.p) * .5 + .5)) * fade;
          x.fillStyle = `rgba(${rgb},${a})`;
          x.beginPath(); x.arc(p.x, p.y, p.r, 0, 6.283); x.fill();
          if (p.r > 1.7) { x.strokeStyle = `rgba(${rgb},${a * .5})`; x.lineWidth = .6; x.beginPath(); x.moveTo(p.x - p.r * 3, p.y); x.lineTo(p.x + p.r * 3, p.y); x.moveTo(p.x, p.y - p.r * 3); x.lineTo(p.x, p.y + p.r * 3); x.stroke(); }
        } else {
          p.y += dt * .03 * p.s * 1.6; p.x += Math.sin((p.y + p.p * 50) / 40) * .3 * p.w;
          if (p.y > H + 4) { p.y = -4; p.x = Math.random() * W; }
          x.fillStyle = theme === 'light' ? `rgba(120,150,170,${.55 * fade})` : `rgba(255,255,255,${.75 * fade})`;
          x.beginPath(); x.arc(p.x, p.y, p.r + .4, 0, 6.283); x.fill();
        }
      }
      if (!document.hidden) requestAnimationFrame(frame); else setTimeout(() => requestAnimationFrame(frame), 500);
    };
    requestAnimationFrame(frame);
  }

  /* ---------- где задержался ---------- */
  function watch() {
    if (!('IntersectionObserver' in window)) return;
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) once('elka_view_' + e.target.dataset.sec, {}); }), { threshold: 0.35 });
    $$('[data-sec]').forEach(el => io.observe(el));
  }

  /* ---------- переслать ---------- */
  function share() {
    track('elka_share');
    const url = R.url + (LANG === 'pt' ? '' : LANG + '/') + '?utm_source=share&utm_medium=friend';
    const data = { title: T.brand, text: T.shareText, url };
    if (navigator.share) { navigator.share(data).catch(() => {}); return; }
    const txt = T.shareText + ' ' + url;
    (navigator.clipboard ? navigator.clipboard.writeText(txt) : Promise.reject()).then(() => toast(T.shareCopied)).catch(() => toast(url));
  }
  function toast(m) { const t = $('#toast'); t.textContent = m; t.classList.add('on'); setTimeout(() => t.classList.remove('on'), 2200); }
})();
