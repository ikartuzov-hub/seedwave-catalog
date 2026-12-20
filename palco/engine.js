/* Palco — слой 1 (движок страницы). Про язык и тексты не знает: берёт ui.{lang}.json и rules.json.
   Вау-механика: луч прожектора ищет аватара на тёмной сцене. Сам ходит по сцене, а за пальцем или мышью — следует.
   Поймал — аватар «оживает», искра мерцает. «Зал выбирает»: три кнопки, три начала, цвет луча меняется. */
(() => {
  'use strict';
  const BASE = '/palco/';
  const LANGS = ['pt', 'en', 'ru', 'es', 'de'];
  const LANG = LANGS.includes(document.documentElement.lang) ? document.documentElement.lang : 'pt';
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const qs = new URLSearchParams(location.search);
  const store = {
    get(k) { try { return localStorage.getItem('palco.' + k); } catch (e) { return null; } },
    set(k, v) { try { localStorage.setItem('palco.' + k, v); } catch (e) { /* приватный режим */ } }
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
    const m = $('meta[name="theme-color"]'); if (m) m.content = theme === 'light' ? '#FBF3E4' : '#140C14';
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
    .catch(() => { /* страница уже запечена в HTML — без словаря просто без живых частей */ });

  function film() {
    document.querySelectorAll('.yt[data-yt]').forEach(b => b.addEventListener('click', () => {
      const f = document.createElement('iframe');
      f.src = 'https://www.youtube-nocookie.com/embed/' + b.dataset.yt + '?autoplay=1&rel=0&playsinline=1';
      f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen'; f.allowFullscreen = true; f.title = b.getAttribute('aria-label');
      b.replaceWith(f); track('palco_video_play', { video: b.dataset.yt, from: qs.get('utm_source') || '' });
    }));
    document.querySelectorAll('[data-bridge]').forEach(a => a.addEventListener('click', () => track('palco_bridge', { to: a.dataset.bridge })));
    // ?play=1 — пришли с кнопки «▶ Ролик» (Хаб): сразу к ролику и запуск
    if (qs.get('play') === '1') {
      const sec = document.getElementById('film'), b = sec && sec.querySelector('.yt[data-yt]');
      if (sec) setTimeout(() => { sec.scrollIntoView({ behavior: 'smooth', block: 'start' }); if (b) b.click(); }, 300);
    }
  }

  function init() {
    $('#themeBtn').onclick = () => { theme = theme === 'light' ? 'dark' : 'light'; store.set('theme', theme); applyTheme(); syncLinks(); track('palco_theme', { theme }); };
    const lb = $('#langBtn'), menu = $('#langMenu');
    lb.onclick = e => { e.stopPropagation(); menu.classList.toggle('open'); };
    document.addEventListener('click', () => menu.classList.remove('open'));
    $('#year').textContent = new Date().getFullYear();
    syncLinks();
    track('palco_open', { from: qs.get('utm_source') || '' });

    $$('[data-join]').forEach(a => a.addEventListener('click', () => track('palco_join_' + a.dataset.join, { where: a.dataset.where })));
    $('#shareBtn').onclick = share;
    $$('.door').forEach(a => a.addEventListener('click', () => track('palco_door', { to: a.dataset.door })));
    const fl = $('#flyerLink'); if (fl) fl.addEventListener('click', () => track('palco_flyer_link'));

    scene(); demo(); watch(); film();
  }

  function syncLinks() {
    const t = 'theme=' + theme;
    $('#langMenu').innerHTML = LANGS.map(l => `<a href="${langPath(l)}?${t}" ${l === LANG ? 'aria-current="true"' : ''} hreflang="${l}">${l.toUpperCase()}</a>`).join('');
    const hub = $('#hubLink'); if (hub) hub.href = 'https://seedwave.pt/hub/?lang=' + LANG + '&' + t + '&utm_source=palco&utm_medium=footer';
  }

  /* ---------- сцена: луч ищет аватара ---------- */
  function scene() {
    const svg = $('#scene'); if (!svg) return;
    const beam = $('.beam', svg), pool = $('.pool', svg);
    const CX = 300, FLOOR = 236, HALF = 62;
    let x = CX, target = CX, manual = 0, wasLit = false;
    const draw = () => {
      beam.setAttribute('points', `300,0 ${(x - HALF).toFixed(1)},${FLOOR} ${(x + HALF).toFixed(1)},${FLOOR}`);
      pool.setAttribute('cx', x.toFixed(1));
      const lit = Math.abs(x - CX) < 46;
      if (lit !== wasLit) { svg.classList.toggle('lit', lit); wasLit = lit; if (lit && manual) once('palco_beam_found'); }
    };
    if (reduced) { x = CX; draw(); return; }
    const point = e => {
      const r = svg.getBoundingClientRect(); const p = e.touches ? e.touches[0] : e;
      target = Math.max(70, Math.min(530, (p.clientX - r.left) / r.width * 600)); manual = performance.now();
      once('palco_beam_touch');
    };
    svg.addEventListener('pointermove', point); svg.addEventListener('pointerdown', point);
    const frame = t => {
      if (!manual || t - manual > 3500) { manual = 0; target = CX + 215 * Math.sin(t / 1900) * Math.cos(t / 5300); }
      x += (target - x) * 0.09; draw();
      if (!document.hidden) requestAnimationFrame(frame); else setTimeout(() => requestAnimationFrame(frame), 500);
    };
    requestAnimationFrame(frame);
  }

  /* ---------- зал выбирает ---------- */
  function demo() {
    const box = $('#choices'), say = $('#say'), line = $('#line');
    if (!box) return;
    box.addEventListener('click', e => {
      const b = e.target.closest('[data-i]'); if (!b) return;
      const it = R.demo[+b.dataset.i];
      $$('#choices .chip').forEach(c => c.classList.toggle('on', c === b));
      line.textContent = T[it.a]; say.classList.add('on');
      document.documentElement.dataset.tone = it.tone;
      track('palco_demo', { choice: it.c });
    });
  }

  /* ---------- где задержался ---------- */
  function watch() {
    if (!('IntersectionObserver' in window)) return;
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) once('palco_view_' + e.target.dataset.sec, {}); }), { threshold: 0.35 });
    $$('[data-sec]').forEach(el => io.observe(el));
  }

  /* ---------- переслать ---------- */
  function share() {
    track('palco_share', { where: 'page' });
    const url = R.url + (LANG === 'pt' ? '' : LANG + '/') + '?utm_source=share&utm_medium=friend';
    const data = { title: T.brand, text: T.shareText, url };
    if (navigator.share) { navigator.share(data).catch(() => {}); return; }
    const txt = T.shareText + ' ' + url;
    (navigator.clipboard ? navigator.clipboard.writeText(txt) : Promise.reject()).then(() => toast(T.shareCopied)).catch(() => toast(url));
  }
  function toast(m) { const t = $('#toast'); t.textContent = m; t.classList.add('on'); setTimeout(() => t.classList.remove('on'), 2200); }
})();
