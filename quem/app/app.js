/* nTq · Tenho quem! — Приложения (страница с иконкой на экране). Слой 1, движок.
   body[data-mode]: app-mestre — Приложение мастера (PT-PT): новые заявки, агенда, карта, календарь, месяц;
                    app-cliente — Приложение заказчика (5 языков): адрес один раз, новая заявка кнопками, мои заявки.
   Тексты — ui.{lang}.json → app; мастера — data/masters.json; демо-агенда — data/demo-agenda.json (даты от «сегодня»).
   Техподдержка — общий «?» Аватара из nav/sw.js (meta sw-help=quem). */
(() => {
  'use strict';
  const SRC = (document.currentScript && document.currentScript.src) || location.href;
  const BASE = new URL('..', SRC).href; /* …/quem/ */
  const VQ = '?v=' + (new URL(SRC).searchParams.get('v') || Date.now()); /* мимо кэша CDN после выкладки */
  const MODE = document.body.dataset.mode;
  const LANG = document.documentElement.lang || 'pt';
  const LOC = { pt: 'pt-PT', en: 'en-GB', ru: 'ru-RU', es: 'es-ES', de: 'de-DE' }[LANG] || 'pt-PT';
  const HOOK = 'https://hook.eu1.make.com/6m743i4j3hifspxsq8657wtg96qxfcrd';
  const HOURS = [9, 10, 11, 12], LATER = [13, 14, 15, 16, 17, 18, 19]; /* утро кнопками + «Позже» — после обеда, тоже кнопками */
  const $ = (s, r = document) => r.querySelector(s);
  const qs = new URLSearchParams(location.search);
  const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const fill = (s, o) => String(s).replace(/\{(\w+)\}/g, (_, k) => (o[k] ?? ''));
  const store = {
    get(k) { try { return JSON.parse(localStorage.getItem('quem.app.' + k)); } catch (e) { return null; } },
    set(k, v) { try { localStorage.setItem('quem.app.' + k, JSON.stringify(v)); } catch (e) { /* приватный режим */ } }
  };
  const track = (ev, p) => { try { window.swTrack && window.swTrack(ev, Object.assign({ product: 'quem', lang: LANG, mode: MODE }, p || {})); } catch (e) { /* без аналитики */ } };
  const toast = msg => { const t = $('#toast'); t.textContent = msg; t.classList.add('show'); clearTimeout(toast.t); toast.t = setTimeout(() => t.classList.remove('show'), 3200); };

  /* ---------- тема ---------- */
  let theme = qs.get('theme') || (() => { try { return localStorage.getItem('quem.theme'); } catch (e) { return null; } })() || (matchMedia('(prefers-color-scheme: light)').matches ? 'light' : 'dark');
  const applyTheme = () => { document.documentElement.dataset.theme = theme; const b = $('#themeBtn'); if (b) b.textContent = theme === 'light' ? '☾' : '☀'; };
  applyTheme();
  $('#themeBtn').onclick = () => { theme = theme === 'light' ? 'dark' : 'light'; try { localStorage.setItem('quem.theme', theme); } catch (e) { /* */ } applyTheme(); };
  $('#year').textContent = new Date().getFullYear();
  const menu = $('#langMenu');
  if (menu) { $('#langBtn').onclick = e => { e.stopPropagation(); menu.classList.toggle('open'); }; document.addEventListener('click', () => menu.classList.remove('open')); }
  if ('serviceWorker' in navigator && /^https?:$/.test(location.protocol)) navigator.serviceWorker.register(BASE + 'sw.js', { scope: new URL(BASE).pathname }).catch(() => { /* без офлайна */ });

  /* ---------- даты ---------- */
  const day0 = () => { const d = new Date(); d.setHours(0, 0, 0, 0); return d; };
  const addDays = (d, n) => { const x = new Date(d); x.setDate(x.getDate() + n); return x; };
  const at = (dayOffset, h, m = 0) => { const d = addDays(day0(), dayOffset); d.setHours(h, m, 0, 0); return d; };
  const fmtDay = (d, A) => {
    const diff = Math.round((new Date(d).setHours(0, 0, 0, 0) - day0()) / 864e5);
    if (diff === 0) return A.today; if (diff === 1) return A.tomorrow;
    const wd = new Intl.DateTimeFormat(LOC, { weekday: 'short' }).format(d).replace(/[.,]/g, '').slice(0, 3);
    return wd + ' ' + d.getDate() + '/' + (d.getMonth() + 1);
  };
  const fmtTime = d => new Intl.DateTimeFormat(LOC, { hour: '2-digit', minute: '2-digit' }).format(d);
  const hourChips = (sel, open, A, fmt) => HOURS.map(h => `<button class="chip small" type="button" data-h="${h}" aria-pressed="${sel === h}">${fmt(h)}</button>`).join('')
    + (open || LATER.includes(sel) ? LATER.map(h => `<button class="chip small" type="button" data-h="${h}" aria-pressed="${sel === h}">${fmt(h)}</button>`).join('')
      : `<button class="chip small later" type="button" data-later="1">${esc(A.later)}</button>`);
  const days7 = (A, from = 1) => Array.from({ length: 7 }, (_, i) => { const d = addDays(day0(), i + from); return { i: i + from, label: fmtDay(d, A), d }; });   // заказчик видит и «сегодня» (from=0, решение 18.12.2026)

  /* ---------- карта и календарь ---------- */
  const mapEmbed = addr => `<iframe class="map" loading="lazy" referrerpolicy="no-referrer-when-downgrade" title="Map" src="https://www.google.com/maps?q=${encodeURIComponent(addr)}&output=embed"></iframe>`;
  const routeUrl = addr => 'https://www.google.com/maps/dir/?api=1&travelmode=driving&destination=' + encodeURIComponent(addr);
  function ics(title, start, hours, where, note) {
    const p = n => String(n).padStart(2, '0');
    const f = d => d.getUTCFullYear() + p(d.getUTCMonth() + 1) + p(d.getUTCDate()) + 'T' + p(d.getUTCHours()) + p(d.getUTCMinutes()) + '00Z';
    const end = new Date(start.getTime() + hours * 36e5);
    const clean = s => String(s || '').replace(/[,;]/g, m => '\\' + m).replace(/\n/g, '\\n');
    const body = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//SeedWave//Tenho quem//PT', 'BEGIN:VEVENT',
      'UID:' + start.getTime() + '-quem@seedwave.pt', 'DTSTAMP:' + f(new Date()), 'DTSTART:' + f(start), 'DTEND:' + f(end),
      'SUMMARY:' + clean(title), 'LOCATION:' + clean(where), 'DESCRIPTION:' + clean(note),
      'BEGIN:VALARM', 'TRIGGER:-PT1H', 'ACTION:DISPLAY', 'DESCRIPTION:' + clean(title), 'END:VALARM', 'END:VEVENT', 'END:VCALENDAR'].join('\r\n');
    const a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([body], { type: 'text/calendar' }));
    a.download = 'tenho-quem.ics'; document.body.appendChild(a); a.click();
    setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 1500);
  }

  Promise.all([
    fetch(BASE + 'ui.' + LANG + '.json' + VQ).then(r => r.json()),
    fetch(BASE + 'ui.pt.json' + VQ).then(r => r.json()),
    fetch(BASE + 'data/masters.json' + VQ).then(r => r.json()),
    MODE === 'app-mestre' ? fetch(BASE + 'data/demo-agenda.json' + VQ).then(r => r.json()) : null
  ]).then(([T, P, M, D]) => {
    if (MODE === 'app-mestre') mestre(T, P, M.masters || [], D);
    else cliente(T, P, M.masters || []);
  }).catch(() => { $('#app').innerHTML = '<div class="card"><p>Offline?</p></div>'; });

  /* ================= Приложение мастера (PT-PT) ================= */
  function mestre(T, P, M, D) {
    const A = T.app.mestre, m = M.find(x => x.id === (qs.get('m') || 'joao')) || M[0];
    let free = store.get('free') ?? true;
    const items = (store.get('agenda') || D.items).map(x => Object.assign({}, x));
    const save = () => store.set('agenda', items);
    const when = x => at(x.day, x.h, x.min || 0);
    const jobs = x => x.jobs.map(j => P.jobsMsg[j]).join(', ');

    function card(x) {
      const st = { novo: A.stNew, espera: A.stWait, confirmado: A.stOk, recusado: A.stNo }[x.status];
      const top = `<div class="it-head"><b>${esc(fmtDay(when(x), A))} · ${esc(fmtTime(when(x)))}</b><span class="st st-${x.status}">${esc(st)}</span></div>
        <p class="it-job">${esc(jobs(x))}</p>
        <p class="it-who">${esc(x.client)} · <span class="muted">${esc(fill(A.speaks, { l: T.langNames[x.lang] || x.lang }))}</span></p>
        <p class="it-addr">📍 ${esc(x.addr)}</p>`;
      const map = x.open ? mapEmbed(x.addr) : '';
      const tools = `<div class="row">
          <button class="mini" data-act="map" type="button">🗺 ${esc(x.open ? A.mapHide : A.map)}</button>
          <a class="mini" href="${routeUrl(x.addr)}" target="_blank" rel="noopener" data-act="route">🚗 ${esc(A.route)}</a>
          ${x.status === 'confirmado' ? `<button class="mini" data-act="cal" type="button">📅 ${esc(A.cal)}</button>` : ''}
        </div>`;
      let acts = '';
      if (x.status === 'novo' && !x.pick) acts = `<div class="acts"><button class="btn" data-act="ok" type="button">${esc(A.aceito)}</button>
          <button class="btn ghost" data-act="other" type="button">${esc(A.outro)}</button><button class="btn ghost" data-act="no" type="button">${esc(A.nao)}</button></div>`;
      if (x.pick) acts = `<p class="label">${esc(A.pickDay)}</p><div class="grid g4">${days7(A).map(d => `<button class="chip small" type="button" data-day="${d.i}" aria-pressed="${x.pd === d.i}">${esc(d.label)}</button>`).join('')}</div>
          <p class="label" style="margin-top:12px">${esc(A.pickTime)}</p><div class="grid g4">${hourChips(x.ph, x.later, A, h => h + 'h00')}</div>
          <button class="btn" data-act="propose" type="button" ${x.pd && x.ph ? '' : 'disabled'}>${esc(A.propose)}</button>`;
      return `<article class="it" data-id="${x.id}">${top}${map}${tools}${acts}</article>`;
    }

    function render() {
      const list = items.filter(x => x.status !== 'recusado').sort((a, b) => when(a) - when(b));
      const nov = list.filter(x => x.status === 'novo');
      const ag = list.filter(x => x.status !== 'novo');
      const group = (title, arr) => arr.length ? `<p class="label">${esc(title)}</p>` + arr.map(card).join('') : '';
      const today = ag.filter(x => x.day === 0), tom = ag.filter(x => x.day === 1), later = ag.filter(x => x.day > 1);
      const done = D.month, earned = done.jobs * (m.prices.day * 0.8);
      $('#app').innerHTML = `
        <section class="hero" data-sec="hero"><p class="kicker">${esc(A.kicker)}</p><h1>${esc(fill(A.hello, { name: m.name }))}</h1><p>${esc(A.lead)}</p></section>
        <div class="toggle" role="group" aria-label="${esc(A.statusLabel)}"><button type="button" data-free="1" aria-pressed="${free}">● ${esc(A.free)}</button><button type="button" data-free="0" aria-pressed="${!free}">● ${esc(A.busy)}</button></div>
        <section class="card" data-sec="novos"><p class="label">${esc(A.newT)} <span class="n">${nov.length}</span></p>${nov.length ? nov.map(card).join('') : `<p class="muted">${esc(A.none)}</p>`}</section>
        <section class="card" data-sec="agenda"><p class="label big-l">📅 ${esc(A.agendaT)}</p>
          ${group(A.today, today) || `<p class="muted">${esc(A.today)}: ${esc(A.free)}</p>`}${group(A.tomorrow, tom)}${group(A.next, later)}</section>
        <section class="card" data-sec="mes"><p class="label">${esc(A.monthT)}</p><div class="stats"><div><b>${done.jobs}</b><span>${esc(A.jobsN)}</span></div><div><b>${Math.round(earned)} €</b><span>${esc(A.earned)}</span></div><div><b>${done.recs}</b><span>${esc(A.recsN)}</span></div></div></section>
        <section class="card" data-sec="mais"><a class="btn ghost" href="${BASE}mestre/ficha/?m=${encodeURIComponent(m.id)}">🗣 ${esc(A.phrases)}</a><a class="btn ghost" href="${BASE}mestre/ficha/?m=${encodeURIComponent(m.id)}">👤 ${esc(A.ficha)}</a></section>
        <p class="demo-note">${esc(A.demo)}</p>
        <p class="install">📲 ${esc(A.install)}</p>`;
      $('#app').querySelectorAll('[data-free]').forEach(b => b.onclick = () => { free = b.dataset.free === '1'; store.set('free', free); track('quem_app_status', { free }); toast(free ? A.freeToast : A.busyToast); render(); });
      $('#app').querySelectorAll('article.it').forEach(el => {
        const x = items.find(i => i.id === el.dataset.id);
        el.querySelectorAll('[data-act]').forEach(b => b.addEventListener('click', () => {
          const a = b.dataset.act; track('quem_app_' + a, { id: x.id });
          if (a === 'map') { x.open = !x.open; render(); }
          if (a === 'cal') ics('Tenho quem! · ' + jobs(x), when(x), 3, x.addr, x.client + ' · ' + jobs(x));
          if (a === 'ok') { x.status = 'confirmado'; save(); toast(A.accepted); render(); }
          if (a === 'no') { x.status = 'recusado'; save(); toast(A.declined); render(); }
          if (a === 'other') { x.pick = true; render(); }
          if (a === 'propose') { x.day = x.pd; x.h = x.ph; x.pick = false; x.status = 'espera'; save(); toast(fill(A.proposed, { l: T.langNames[x.lang] || x.lang })); render(); }
        }));
        el.querySelectorAll('[data-day]').forEach(b => b.onclick = () => { x.pd = +b.dataset.day; render(); });
        el.querySelectorAll('[data-h]').forEach(b => b.onclick = () => { x.ph = +b.dataset.h; render(); });
        el.querySelectorAll('[data-later]').forEach(b => b.onclick = () => { x.later = true; render(); });
      });
    }
    render();
    if (qs.has('reset')) { store.set('agenda', null); location.replace(location.pathname); }
  }

  /* ================= Приложение заказчика (5 языков) ================= */
  function cliente(T, P, M) {
    const A = T.app.cliente;
    const S = { jobs: [], day: null, h: null, m: null, later: false };
    let me = store.get('me') || null; /* {addr, tel, name} — один раз */
    let mine = store.get('mine') || [];

    function setup() {
      $('#app').innerHTML = `
        <section class="hero" data-sec="hero"><p class="kicker">${esc(A.kicker)}</p><h1>${esc(A.welcome)}</h1><p>${esc(A.welcomeSub)}</p></section>
        <form class="card req" id="meF" data-sec="setup" autocomplete="on">
          <p class="label">${esc(A.addrT)}</p><p class="hint" style="margin:0 0 6px">${esc(A.addrHint)}</p>
          <input name="addr" required minlength="5" placeholder="${esc(A.addrPh)}" autocomplete="street-address" value="${esc(me && me.addr)}">
          <input name="tel" type="tel" inputmode="tel" required minlength="6" placeholder="${esc(A.telPh)}" autocomplete="tel" value="${esc(me && me.tel)}">
          <input name="name" placeholder="${esc(A.namePh)}" autocomplete="name" value="${esc(me && me.name)}">
          <div id="mapPrev"></div>
          <button class="btn" type="submit">${esc(A.save)}</button>
        </form>`;
      const f = $('#meF'), addr = f.elements.addr;
      const prev = () => { const v = addr.value.trim(); $('#mapPrev').innerHTML = v.length > 8 ? mapEmbed(v) + `<p class="hint">${esc(A.mapHint)}</p>` : ''; };
      addr.addEventListener('change', prev); prev();
      f.onsubmit = e => { e.preventDefault(); me = { addr: addr.value.trim(), tel: f.elements.tel.value.replace(/[^\d+]/g, ''), name: f.elements.name.value.trim() }; store.set('me', me); track('quem_app_setup'); render(); };
    }

    function render() {
      if (!me) return setup();
      const fits = M.filter(m => S.jobs.length && S.jobs.some(j => m.jobs.includes(j)));
      if (S.m && !fits.find(m => m.id === S.m)) S.m = null;
      if (!S.m && fits.length === 1) S.m = fits[0].id;
      const ready = S.jobs.length && S.day != null && S.h && S.m;
      const jobsT = Object.keys(T.jobs).map(id => `<button class="chip" type="button" data-job="${id}" aria-pressed="${S.jobs.includes(id)}">${esc(T.jobs[id])}</button>`).join('');
      const masters = fits.length ? fits.map(m => `<button class="mcard" type="button" data-m="${m.id}" aria-pressed="${S.m === m.id}"><span class="ava">${esc(m.name[0])}</span><span><b>${esc(m.name)}</b>${m.consent && m.phone ? '' : `<span class="demo">${esc(T.demo)}</span>`}<small>${m.prices.half} € ${esc(T.half)} · ${m.prices.day} € ${esc(fill(T.day, { h: m.prices.dayHours }))}</small><small>${esc(fill(T.recBy, { who: (m.recs[0] || {}).who || '' }))}</small></span></button>`).join('')
        : (S.jobs.length ? `<p class="muted">${esc(T.none)}</p>` : `<p class="muted">${esc(A.pickJobFirst)}</p>`);
      $('#app').innerHTML = `
        <section class="hero" data-sec="hero"><p class="kicker">${esc(A.kicker)}</p><h1>${esc(A.title)}</h1></section>
        <section class="card me" data-sec="me"><div class="it-head"><b>📍 ${esc(me.addr)}</b><button class="mini" id="meEdit" type="button">${esc(A.change)}</button></div><p class="muted">${esc(me.tel)}${me.name ? ' · ' + esc(me.name) : ''}</p></section>
        <section class="card" data-sec="novo"><p class="label">${esc(A.newT)}</p>
          <p class="label">${esc(T.jobLabel)}</p><div class="grid">${jobsT}</div>
          <p class="label" style="margin-top:16px">${esc(A.dayT)}</p><div class="grid g4">${days7(A, 0).map(d => `<button class="chip small" type="button" data-day="${d.i}" aria-pressed="${S.day === d.i}">${esc(d.label)}</button>`).join('')}</div>
          <p class="label" style="margin-top:16px">${esc(A.timeT)}</p><div class="grid g4">${hourChips(S.h, S.later, A, h => h + ':00')}</div>
          <p class="label" style="margin-top:16px">${esc(T.mastersTitle)}</p>${masters}
          <button class="btn" id="send" type="button" ${ready ? '' : 'disabled'}>${esc(A.send)}</button>
          <p class="hint">${esc(A.sendNote)}</p>
        </section>
        <section class="card" data-sec="mine"><p class="label">${esc(A.mineT)}</p>${mine.length ? mine.slice().reverse().map(x => `<div class="it"><div class="it-head"><b>${esc(fmtDay(new Date(x.at), A))} · ${esc(fmtTime(new Date(x.at)))}</b><span class="st st-espera">${esc(A.stWait)}</span></div><p class="it-job">${esc(x.jobs)}</p><p class="it-who">${esc(x.master)}</p></div>`).join('') : `<p class="muted">${esc(A.mineEmpty)}</p>`}</section>
        <section class="card" data-sec="mais"><a class="btn ghost" href="${BASE}${LANG === 'pt' ? '' : LANG + '/'}#phrList">🗣 ${esc(T.phrasesBtn)}</a></section>
        <p class="install">📲 ${esc(A.install)}</p>`;
      $('#meEdit').onclick = () => { setup(); };
      $('#app').querySelectorAll('[data-job]').forEach(b => b.onclick = () => { const id = b.dataset.job; S.jobs = S.jobs.includes(id) ? S.jobs.filter(j => j !== id) : S.jobs.concat(id); render(); });
      $('#app').querySelectorAll('[data-day]').forEach(b => b.onclick = () => { S.day = +b.dataset.day; render(); });
      $('#app').querySelectorAll('[data-h]').forEach(b => b.onclick = () => { S.h = +b.dataset.h; render(); });
      $('#app').querySelectorAll('[data-later]').forEach(b => b.onclick = () => { S.later = true; render(); });
      $('#app').querySelectorAll('[data-m]').forEach(b => b.onclick = () => { S.m = b.dataset.m; render(); });
      $('#send').onclick = send;
    }

    function send() {
      const m = M.find(x => x.id === S.m), when = at(S.day, S.h);
      const ptDay = new Intl.DateTimeFormat('pt-PT', { weekday: 'long', day: 'numeric', month: 'numeric' }).format(when);
      const jobsPt = S.jobs.filter(j => m.jobs.includes(j)).map(j => P.jobsMsg[j]).join(', ');
      const body = new URLSearchParams({ trabalho: jobsPt, quando: ptDay + ', ' + S.h + 'h00', onde: me.addr, mestre: m.name, mestre_id: m.id,
        tel_mestre: (m.consent && m.phone) || '', cliente: me.name, tel_cliente: me.tel, lang: LANG, data_iso: when.toISOString(), via: 'app' });
      const b = $('#send'); b.disabled = true;
      fetch(HOOK, { method: 'POST', mode: 'no-cors', body }).then(() => {
        mine.push({ at: when.getTime(), jobs: S.jobs.map(j => T.jobs[j]).join(', '), master: m.name }); store.set('mine', mine);
        track('quem_pedido', { master: m.id, via: 'app' }); S.jobs = []; S.day = S.h = null; S.later = false; toast(A.sent); render();
      }).catch(() => { b.disabled = false; toast(A.err); });
    }
    render();
  }
})();
