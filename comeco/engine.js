/* Começo — слой 1 (движок). Про язык и правила не знает: берёт ui.{lang}.json и rules.json.
   Ответы не покидают телефон: в аналитику уходят только названия шагов и итоговый путь (без сумм). */
(() => {
  'use strict';
  const BASE = '/comeco/';
  const LANGS = ['pt', 'en', 'ru', 'es', 'de'];
  const LANG = LANGS.includes(document.documentElement.lang) ? document.documentElement.lang : 'pt';
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const qs = new URLSearchParams(location.search);
  const store = {
    get(k) { try { return localStorage.getItem('comeco.' + k); } catch (e) { return null; } },
    set(k, v) { try { localStorage.setItem('comeco.' + k, v); } catch (e) { /* приватный режим */ } }
  };
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const fill = (s, o) => String(s).replace(/\{(\w+)\}/g, (_, k) => (o[k] ?? ''));
  const NF = new Intl.NumberFormat({ pt: 'pt-PT', en: 'en-GB', ru: 'ru-RU', es: 'es-ES', de: 'de-DE' }[LANG], { maximumFractionDigits: 0, useGrouping: 'always' });
  const eur = n => NF.format(Math.round(n)) + ' €';

  const queue = [];
  const track = (name, props) => { if (window.swTrack) window.swTrack(name, props || {}); else queue.push([name, props || {}]); };
  const flush = setInterval(() => { if (!window.swTrack) return; clearInterval(flush); queue.splice(0).forEach(q => window.swTrack(q[0], q[1])); }, 400);
  setTimeout(() => clearInterval(flush), 20000);

  /* ---------- тема: светлая — основная ---------- */
  const tu = qs.get('theme');
  let theme = (tu === 'light' || tu === 'dark') ? tu : store.get('theme');
  if (!theme) theme = matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
  const applyTheme = () => {
    document.documentElement.dataset.theme = theme;
    const m = $('meta[name="theme-color"]'); if (m) m.content = theme === 'light' ? '#FBEAF1' : '#0E1725';
    const b = $('#themeBtn'); if (b) b.textContent = theme === 'light' ? '☾' : '☀';
  };
  applyTheme();

  /* ---------- язык: путь = язык ---------- */
  const langPath = l => (l === 'pt' ? BASE : BASE + l + '/');
  const isBot = /bot|crawl|spider|preview|lighthouse/i.test(navigator.userAgent) || navigator.webdriver;
  if (LANG === 'pt' && !store.get('lang') && !isBot) {
    const want = (qs.get('lang') || navigator.language || 'pt').slice(0, 2).toLowerCase();
    if (want !== 'pt' && LANGS.includes(want)) { location.replace(langPath(want) + location.search); return; }
  }
  store.set('lang', LANG);

  let T, R;
  const A = {};          // ответы
  let hist = [];         // пройденные вопросы

  Promise.all([fetch(BASE + 'ui.' + LANG + '.json').then(r => r.json()), fetch(BASE + 'rules.json').then(r => r.json())])
    .then(([ui, rules]) => { T = ui; R = rules; init(); })
    .catch(() => { const a = $('#quiz'); if (a) a.innerHTML = '<p class="hint">⚠️ Offline?</p>'; });

  function init() {
    $('#themeBtn').onclick = () => { theme = theme === 'light' ? 'dark' : 'light'; store.set('theme', theme); applyTheme(); syncLinks(); };
    $('#themeBtn').setAttribute('aria-label', T.themeLabel);
    const lb = $('#langBtn'), menu = $('#langMenu');
    lb.setAttribute('aria-label', T.langLabel);
    lb.onclick = e => { e.stopPropagation(); menu.classList.toggle('open'); };
    document.addEventListener('click', () => menu.classList.remove('open'));
    $('#year').textContent = new Date().getFullYear();
    const road = $('#roadFill'); if (road) { const L = road.getTotalLength(); road.style.strokeDasharray = L; road.style.strokeDashoffset = L; road.dataset.len = L; }
    syncLinks();
    $$('.door').forEach(a => a.addEventListener('click', () => track('comeco_door', { to: a.dataset.door || 'avatar' })));
    track('comeco_open');
    const saved = store.get('answers');
    if (saved && qs.get('fresh') === null) { try { Object.assign(A, JSON.parse(saved)); if (A.work && A.age && A.buy) { result(true); return; } } catch (e) {} }
    ask();
  }

  function syncLinks() {
    const t = 'theme=' + theme;
    $('#langMenu').innerHTML = LANGS.map(l => `<a href="${langPath(l)}?${t}" ${l === LANG ? 'aria-current="true"' : ''} hreflang="${l}">${l.toUpperCase()}</a>`).join('');
    const hub = $('#hubLink'); if (hub) hub.href = 'https://seedwave.pt/hub/?lang=' + LANG + '&' + t + '&utm_source=comeco&utm_medium=footer';
  }

  /* ---------- вопросы: порядок и ветки ---------- */
  const Q = {
    work: ['emp', 'unemp', 'self'],
    iem: ['y6', 'inv', 'vol', 'no'],
    age: ['u35', '36', '45', '55'],
    subs: ['yes', 'no'],
    past: ['never', 'old', 'recent'],
    buy: ['yes', 'no']
  };
  const flow = () => ['work', ...(A.work === 'unemp' ? ['iem'] : []), 'age', ...(A.work === 'unemp' ? ['subs'] : []), ...(A.work !== 'self' ? ['past'] : []), 'buy'];
  const label = (q, v) => T[(q === 'subs' ? 'a_' : 'a_' + q + '_') + v] || T['a_' + v];

  function progress(n, t) {
    const road = $('#roadFill'); if (!road) return;
    const L = +road.dataset.len || 1; road.style.strokeDashoffset = L * (1 - n / t);
  }

  function ask() {
    const f = flow(); const q = f.find(k => !(k in A));
    if (!q) { result(); return; }
    const n = f.indexOf(q) + 1;
    progress(n - 1, f.length);
    const box = $('#quiz');
    box.innerHTML = `<div class="step-in"><p class="qn">${esc(fill(T.stepOf, { n, t: f.length }))}</p><p class="q">${esc(T['q_' + q])}</p>
      <div class="opts">${Q[q].map(v => `<button class="opt" type="button" data-v="${v}">${esc(label(q, v))}</button>`).join('')}</div>
      <div class="qnav">${hist.length ? `<button class="link" id="back" type="button">${esc(T.back)}</button>` : '<span></span>'}</div></div>`;
    $$('.opt', box).forEach(b => b.onclick = () => {
      A[q] = b.dataset.v; hist.push(q);
      if (q === 'work') ['iem', 'subs', 'past'].forEach(k => delete A[k]);
      track('comeco_q_' + q);
      ask();
    });
    const bk = $('#back'); if (bk) bk.onclick = () => { const p = hist.pop(); delete A[p]; ask(); };
  }

  /* ---------- расчёт ---------- */
  function compute() {
    const m = R.rmmg, cards = [], steps = [];
    const unemp = A.work === 'unemp', emp = A.work === 'emp', self = A.work === 'self';
    const reg = unemp && (A.iem === 'y6' || A.iem === 'inv');
    const young = A.age === 'u35';
    const inv = A.buy === 'yes' ? R.criee.invest * m : 0;
    const invTxt = k => inv ? fill(T[k], { invest: eur(inv) }) : '';
    // CRIEE
    const cm = A.age === '55' ? R.criee.age55 : A.age === '45' ? R.criee.age45 : R.criee.base;
    let c = { t: T.criee_t, src: R.src.criee };
    if (reg) {
      c.st = 'ok'; c.amt = cm * m + inv;
      c.p = fill(T.criee_ok, { mult: cm, rmmg: m, inv: invTxt('criee_inv') }) + (A.iem === 'y6' && cm === R.criee.base ? T.criee_long : '') + (A.subs === 'yes' ? T.criee_sub : '') + (R.rmmgNext ? fill(T.criee_next, { next: NF.format(R.rmmgNext) }) : '');
    } else if (unemp && A.iem === 'no') { c.st = 'wait'; c.p = T.criee_noreg; }
    else if (unemp && A.iem === 'vol') { c.st = 'wait'; c.p = T.criee_vol; }
    else if (emp) { c.st = 'no'; c.p = T.criee_emp; }
    else { c.st = 'maybe'; c.p = T.criee_self; }
    // eJovem (до 35)
    let j = null;
    if (young && unemp) {
      const jm = R.ejovem.base;
      j = { t: T.ejovem_t, src: R.src.ejovem };
      if (A.iem === 'no') { j.st = 'wait'; j.p = fill(T.ejovem_noreg, { mult: jm, rmmg: m }); }
      else { j.st = 'wait'; j.amt = jm * m + inv; j.p = fill(T.ejovem_ok, { mult: jm, rmmg: m, inv: invTxt('criee_inv') }); }
    }
    if (j && j.amt && (!c.amt || j.amt > c.amt)) { cards.push(c, j); } else { cards.push(c); if (j) cards.push(j); }
    // Segurança Social
    const ss = { t: T.ss_t, st: 'info', src: R.src.ss };
    ss.p = emp ? T.ss_emp : self ? T.ss_self : A.past === 'recent' ? T.ss_recent : T.ss_new;
    cards.push(ss);
    // IRS
    // ст. 31 n.º 10–11 CIRS: скидка — только год открытия и следующий, без зарплаты (кат. A/H); нет, если закрыл меньше 5 лет назад
    const irsP = emp ? T.irs_emp : A.past === 'recent' ? T.irs_no5 : A.past === 'old' ? T.irs_old : T.irs_new;
    cards.push({ t: T.irs_t, st: A.past === 'recent' && !emp ? 'no' : 'info', p: irsP, src: R.src.irs31 });
    if (young) cards.push({ t: T.irsj_t, st: 'maybe', p: T.irsj, src: R.src.irsjovem });
    if (A.buy === 'yes') cards.push({ t: T.base_t, st: 'wait', p: T.base, src: R.src.base2030 });
    // порядок шагов
    const prog = young && unemp ? T.prog_both : 'CRIEE';
    let path;
    if (reg) { path = 'apply'; steps.push(fill(T.s_iem_go, { prog }), T.s_wait, T.s_open_after); if (inv) steps.push(T.s_receipts); steps.push(T.s_ss_later); }
    else if (unemp) { path = 'register'; if (A.iem === 'no') steps.push(T.s_reg); steps.push(T.s_dont_open, fill(T.s_then_apply, { prog })); }
    else if (emp) { path = 'employed'; steps.push(T.s_keep_job, T.s_ask_ss, T.s_come_back); }
    else { path = 'already_open'; steps.push(T.s_ask_iem, T.s_come_back); }
    steps.push(T.s_ask_avatar);
    return { cards, steps, path };
  }

  function result(restored) {
    progress(1, 1);
    store.set('answers', JSON.stringify(A));
    const { cards, steps, path } = compute();
    const card = x => `<div class="pc${x.st === 'no' ? ' dim' : ''}"><div class="h"><b>${esc(x.t)}</b><span class="st ${x.st}">${esc(T['st_' + x.st])}</span></div>
      ${x.amt ? `<div class="amt"><small>${esc(T.upTo)}</small>${eur(x.amt)}</div>` : ''}<p>${esc(x.p)}</p>
      ${x.src ? `<a href="${esc(x.src)}" target="_blank" rel="noopener">${esc(new URL(x.src).hostname.replace('www.', ''))} ↗</a>` : ''}</div>`;
    $('#quiz').innerHTML = `<div class="res step-in"><h3>${esc(T.resTitle)}</h3><p class="sub">${esc(T.resSub)}</p>
      ${cards.map(card).join('')}
      <ol class="steps"><h4>${esc(T.stepsT)}</h4>${steps.map(s => `<li>${esc(s)}</li>`).join('')}</ol>
      <div class="ask" id="ask"><b>${esc(T.helpT)}</b><p>${esc(T.helpS)}</p>
        <div class="askrow"><input id="askWho" type="text" inputmode="email" autocomplete="off" placeholder="${esc(T.helpPh)}" aria-label="${esc(T.helpPh)}"><button class="btn" id="askGo" type="button">${esc(T.helpBtn)}</button></div>
        <small>${esc(T.helpNote)}</small><div class="askdone" id="askDone" role="status"></div></div>
      <p class="calc-honest">${esc(T.calcHonest)}</p>
      <div class="row"><button class="btn" id="share" type="button">${esc(T.shareBtn)}</button><button class="btn ghost" id="again" type="button">${esc(T.restart)}</button></div></div>`;
    $('#share').onclick = share;
    $('#askGo').onclick = () => sendMap(cards, steps, path);
    $('#again').onclick = () => { Object.keys(A).forEach(k => delete A[k]); hist = []; store.set('answers', ''); track('comeco_restart'); ask(); };
    if (!restored) { track('comeco_result', { path }); $('#app').scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' }); }
  }

  /* ---------- «Не хочешь разбираться сам?» — карта и контакт уходят Игорю только по нажатию (решение Игоря 18.12.2026) ---------- */
  function sendMap(cards, steps, path) {
    const inp = $('#askWho'), go = $('#askGo'), dn = $('#askDone');
    const who = inp.value.trim();
    const ok = /^[^\s@]+@[^\s@]+\.[a-z]{2,}$/i.test(who) || /^\+?\d{9,15}$/.test(who.replace(/[\s().-]/g, ''));
    if (!ok) { dn.textContent = T.helpErr; inp.focus(); return; }
    const ans = flow().map(q => T['q_' + q] + ' — ' + label(q, A[q])).join('\n');
    const map = cards.map(x => '• ' + x.t + ' — ' + T['st_' + x.st] + (x.amt ? ' (' + T.upTo + ' ' + eur(x.amt) + ')' : '')).join('\n');
    const card = 'Começo · ' + LANG.toUpperCase() + ' · путь ' + path + '\n' + ans + '\n\n' + map;
    go.disabled = true; dn.textContent = '…';
    fetch('https://a2a.seedwave.pt/claim', { method: 'POST', headers: { 'content-type': 'application/json' },
      body: JSON.stringify({ who, want: 'igor', lang: LANG, card, from: 'comeco' }) })
      .then(r => r.json()).then(j => { if (!j.ok) throw 0; inp.disabled = true; go.hidden = true; dn.textContent = T.helpOk; track('comeco_ask_igor', { path }); })
      .catch(() => { dn.textContent = T.helpErr; go.disabled = false; });
  }

  function share() {
    track('comeco_share');
    const url = R.url + (LANG === 'pt' ? '' : LANG + '/') + '?utm_source=share&utm_medium=friend';
    const data = { title: T.brand, text: T.shareText, url };
    if (navigator.share) { navigator.share(data).catch(() => {}); return; }
    const txt = T.shareText + ' ' + url;
    (navigator.clipboard ? navigator.clipboard.writeText(txt) : Promise.reject()).then(() => toast(T.shareCopied)).catch(() => toast(url));
  }
  function toast(m) { const t = $('#toast'); t.textContent = m; t.classList.add('on'); setTimeout(() => t.classList.remove('on'), 2200); }
})();
