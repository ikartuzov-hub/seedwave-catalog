/* nTq · Tenho quem! — слой 1 (движок). Про язык и мастеров не знает: берёт ui.{lang}.json, data/masters.json, data/phrases*.json.
   Режимы (body[data-mode]): full — полная версия; lite — одна страница; mestre — презентация мастеру; ficha — карточка мастера.
   Пути относительные (BASE из адреса скрипта) — страница работает и на seedwave.pt/quem/, и в превью ветки. */
(() => {
  'use strict';
  const SRC = (document.currentScript && document.currentScript.src) || location.href;
  const BASE = new URL('.', SRC).href;
  const MODE = document.body.dataset.mode || 'full';
  const CLIENT = MODE === 'full' || MODE === 'lite';
  const LANGS = ['pt', 'en', 'ru', 'es', 'de'];
  const LANG = LANGS.includes(document.documentElement.lang) ? document.documentElement.lang : 'pt';
  const CONTACT = 'i.kartuzov@gmail.com';
  const WHEN = ['asap', 'week', 'next', 'nopress'];
  const HOOK = 'https://hook.eu1.make.com/6m743i4j3hifspxsq8657wtg96qxfcrd'; /* Make «nTq · Заявка → мастеру»: Notion «Заявки» + шаблон pedido_novo мастеру */
  const VOICE = { pt: 'pt-PT', ru: 'ru-RU', en: 'en-GB', es: 'es-ES', de: 'de-DE' };
  const PLAY = '<span class="play" aria-hidden="true"><svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><path d="M7 4l13 8-13 8z"/></svg></span>';
  const $ = (s, r = document) => r.querySelector(s);
  const qs = new URLSearchParams(location.search);
  const DEMO = qs.has('demo'); /* показ мастеру: кнопка WhatsApp активна, чат он выбирает сам */
  const store = {
    get(k) { try { return localStorage.getItem('quem.' + k); } catch (e) { return null; } },
    set(k, v) { try { localStorage.setItem('quem.' + k, v); } catch (e) { /* приватный режим */ } }
  };
  const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const fill = (s, o) => String(s).replace(/\{(\w+)\}/g, (_, k) => (o[k] ?? ''));
  const track = (ev, p) => { try { (window.swTrack || ((e, q) => window.posthog && window.posthog.capture(e, q)))(ev, Object.assign({ product: 'quem', lang: LANG, mode: MODE }, p || {})); } catch (e) { /* без аналитики */ } };

  /* ---------- тема ---------- */
  let theme = qs.get('theme') || store.get('theme') || (matchMedia('(prefers-color-scheme: light)').matches ? 'light' : 'dark');
  const applyTheme = () => {
    document.documentElement.dataset.theme = theme;
    const m = $('meta[name="theme-color"]'); if (m) m.content = theme === 'light' ? '#f6f2ea' : '#06141b';
    const b = $('#themeBtn'); if (b) b.textContent = theme === 'light' ? '☾' : '☀';
  };
  applyTheme();

  /* ---------- язык: путь = язык; авто-выбор только при первом входе на корень (страницы заказчика) ---------- */
  const langPath = l => BASE + (MODE === 'lite' ? 'lite/' : '') + (l === 'pt' ? '' : l + '/');
  const isBot = /bot|crawl|spider|preview|lighthouse/i.test(navigator.userAgent) || navigator.webdriver;
  if (CLIENT && LANG === 'pt' && !qs.get('lang') && !store.get('lang') && !isBot) {
    const nav = (navigator.language || 'pt').slice(0, 2).toLowerCase();
    if (nav !== 'pt' && LANGS.includes(nav)) { store.set('lang', nav); location.replace(langPath(nav) + location.search); return; }
  }
  if (CLIENT) store.set('lang', LANG);

  const S = { jobs: (qs.get('job') || '').split(',').filter(Boolean), when: null };
  let T, P, M, PH, OWNER, offlineReady = false;

  /* ---------- офлайн: кэш страниц и фраз (sw.js), отметка «работает без интернета» ---------- */
  const offlineMark = () => {
    const box = $('#offline');
    if (box && T && offlineReady) { box.classList.add('on'); $('#offlineTxt').textContent = T.offlineOk; }
  };
  if ('serviceWorker' in navigator && /^https?:$/.test(location.protocol)) {
    navigator.serviceWorker.register(BASE + 'sw.js', { scope: new URL(BASE).pathname }).catch(() => { /* без офлайна */ });
    navigator.serviceWorker.ready.then(() => { offlineReady = true; offlineMark(); }).catch(() => { /* без офлайна */ });
  }

  Promise.all([
    fetch(BASE + 'ui.' + LANG + '.json').then(r => r.json()),
    LANG === 'pt' ? null : fetch(BASE + 'ui.pt.json').then(r => r.json()),
    fetch(BASE + 'data/masters.json').then(r => r.json()),
    fetch(BASE + 'data/' + (MODE === 'ficha' ? 'phrases-mestre' : 'phrases') + '.json').then(r => r.json())
  ]).then(([t, p, m, ph]) => {
    T = t; P = p || t; M = m.masters || []; PH = ph.phrases || []; OWNER = m.ownerWhatsApp || '';
    S.jobs = S.jobs.filter(j => T.jobs[j]);
    offlineMark(); chrome();
    if (CLIENT) { render(); if (MODE === 'full') phrases('pt'); }
    else master();
  }).catch(() => { ($('#app') || $('main')).insertAdjacentHTML('afterbegin', '<div class="card"><p>Offline?</p></div>'); });

  /* ---------- шапка, футер ---------- */
  function chrome() {
    $('#year').textContent = new Date().getFullYear();
    $('#themeBtn').onclick = () => { theme = theme === 'light' ? 'dark' : 'light'; store.set('theme', theme); applyTheme(); };
    const menu = $('#langMenu');
    if (menu) {
      $('#langBtn').onclick = e => { e.stopPropagation(); menu.classList.toggle('open'); };
      document.addEventListener('click', () => menu.classList.remove('open'));
      menu.querySelectorAll('a').forEach(a => a.addEventListener('click', () => store.set('lang', a.hreflang)));
    }
    const g = $('#gdprLink'); if (g) g.href = 'mailto:' + CONTACT + '?subject=' + encodeURIComponent('Tenho quem! — remover / remove');
    $('#bigClose').onclick = () => $('#big').classList.remove('open');
  }

  /* ---------- заказчик: работы (можно несколько) → когда → мастера ---------- */
  const fits = m => S.jobs.some(j => m.jobs.includes(j));
  const count = id => M.filter(m => m.jobs.includes(id)).length;

  function render() {
    const jobs = Object.keys(T.jobs).map(id =>
      `<button class="chip" type="button" data-job="${id}" aria-pressed="${S.jobs.includes(id)}">${esc(T.jobs[id])}${count(id) ? `<span class="n">${count(id)}</span>` : ''}</button>`).join('');
    let html = `<div class="card"><p class="label">${esc(T.jobLabel)}</p><div class="grid">${jobs}</div><p class="hint">${esc(T.multi)}</p></div>`;
    if (S.jobs.length) {
      const when = MODE === 'lite' ? '' : `<p class="label">${esc(T.whenLabel)}</p><div class="grid">` + WHEN.map(w =>
        `<button class="chip small" type="button" data-when="${w}" aria-pressed="${S.when === w}">${esc(T.when[w])}</button>`).join('') + '</div>';
      html += `<div class="card" id="res">${when}${masters()}</div>`;
    }
    $('#app').innerHTML = html;
    $('#app').querySelectorAll('[data-job]').forEach(b => b.onclick = () => {
      const id = b.dataset.job, first = !S.jobs.length;
      S.jobs = S.jobs.includes(id) ? S.jobs.filter(j => j !== id) : S.jobs.concat(id);
      track('quem_job', { job: id, on: S.jobs.includes(id) }); render();
      if (first) setTimeout(() => $('#res') && $('#res').scrollIntoView({ behavior: 'smooth', block: 'start' }), 60);
    });
    $('#app').querySelectorAll('[data-when]').forEach(b => b.onclick = () => { S.when = b.dataset.when; render(); });
    $('#app').querySelectorAll('[data-wa]').forEach(a => a.addEventListener('click', () => track('quem_whatsapp', { master: a.dataset.wa, jobs: S.jobs.join(',') })));
    $('#app').querySelectorAll('form[data-req]').forEach(f => f.onsubmit = e => { e.preventDefault(); send(f); });
  }

  /* ---------- заявка через номер Tenho quem!: вебхук Make → строка в Notion → мастеру шаблон с кнопками Aceito / Outro dia / Não posso ---------- */
  function send(f) {
    const m = M.find(x => x.id === f.dataset.req); if (!m) return;
    const v = n => ((f.elements[n] && f.elements[n].value) || '').trim();
    if (v('hp')) return; /* ловушка для ботов */
    const jobs = S.jobs.filter(j => m.jobs.includes(j)).map(j => P.jobsMsg[j]);
    const body = new URLSearchParams({
      trabalho: jobs.join(', '), quando: S.when ? P.whenMsg[S.when] : 'a combinar', onde: v('onde') || 'Funchal',
      mestre: m.name, mestre_id: m.id, tel_mestre: (m.consent && m.phone) || '',
      cliente: v('cliente'), tel_cliente: v('tel').replace(/[^\d+]/g, ''), lang: LANG
    });
    const btn = f.querySelector('button'); btn.disabled = true;
    const out = ok => {
      btn.disabled = ok;
      const r = f.querySelector('.req-msg'); r.hidden = false; r.textContent = ok ? T.reqOk : T.reqErr; r.classList.toggle('bad', !ok);
      if (ok) f.querySelectorAll('input').forEach(i => { i.disabled = true; });
    };
    fetch(HOOK, { method: 'POST', mode: 'no-cors', body })
      .then(() => { out(true); track('quem_pedido', { master: m.id, jobs: S.jobs.join(','), demo: DEMO }); })
      .catch(() => out(false));
  }

  function message(m, D) {
    const jobs = S.jobs.filter(j => m.jobs.includes(j)).map(j => D.jobsMsg[j]);
    const job = jobs.length > 1 ? jobs.slice(0, -1).join(', ') + D.and + jobs[jobs.length - 1] : jobs[0];
    return fill(D.msgT, { name: m.name, job, when: S.when ? D.whenMsg[S.when] : '' }).replace(/\s{2,}/g, ' ');
  }

  function masters() {
    const list = M.filter(fits);
    const top = MODE === 'lite' ? '' : ' style="margin-top:18px"';
    if (!list.length) {
      const href = 'mailto:' + CONTACT + '?subject=' + encodeURIComponent(T.recommendSubject) + '&body=' + encodeURIComponent(T.recommendBody);
      return `<div class="empty"><p>${esc(T.none)}</p><a class="btn ghost" href="${href}">${esc(T.noneCta)}</a></div>`;
    }
    return `<p class="label"${top}>${esc(T.mastersTitle)}</p>` + list.map(card).join('');
  }

  const recs = (m, D, lang) => (m.recs || []).map(r =>
    `<div class="rec"><span class="who">${esc(fill(D.recBy, { who: r.who }))}</span>${esc(r.review[lang] || r.review.pt)}</div>`).join('');
  const avatar = m => m.photo ? `<div class="ava"><img src="${esc(BASE + m.photo)}" alt=""></div>` : `<div class="ava">${esc(m.name[0])}</div>`;

  function card(m) {
    const real = m.consent && m.phone, live = real || DEMO;
    const langs = m.langs.map(l => T.langNames[l] || l).join(', ');
    const busy = m.status === 'busy';
    const st = busy ? fill(T.busy, { d: m.busyUntil || '…' }) : T.free;
    const tags = m.jobs.map(j => `<span class="tag">${esc(T.jobs[j])}</span>`).join('');
    const ptMsg = message(m, P);
    const trMsg = LANG === 'pt' ? '' : `<div class="tr">${esc(T.msgMeaning)}: ${esc(message(m, T))}</div>`;
    const req = live ? `<form class="req" data-req="${esc(m.id)}" autocomplete="on">
        <p class="small-label">${esc(T.reqTitle)}</p>
        <input name="tel" type="tel" inputmode="tel" required minlength="6" placeholder="${esc(T.reqPhone)}" autocomplete="tel">
        <input name="onde" placeholder="${esc(T.reqWhere)}" autocomplete="street-address">
        <input name="cliente" placeholder="${esc(T.reqName)}" autocomplete="name">
        <input name="hp" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
        <button class="btn" type="submit">${esc(T.reqSend)}</button>
        <p class="req-msg" role="status" hidden></p>
        <p class="hint">${esc(T.reqOr)}</p>
      </form>` : '';
    const btn = live
      ? `<a class="btn wa" data-wa="${esc(m.id)}" href="https://wa.me/${esc(m.phone || '')}?text=${encodeURIComponent(ptMsg)}" target="_blank" rel="noopener">${esc(T.write)}</a>`
      : `<a class="btn wa" aria-disabled="true">${esc(T.write)}</a><p class="pending">${esc(T.pending)}</p>`;
    return `<article class="master">
      <div class="m-head">${avatar(m)}<div>
        <p class="m-name">${esc(m.name)}${real ? '' : `<span class="demo">${esc(T.demo)}</span>`}</p>
        <p class="m-sub">${esc(m.area)} · ${esc(T.speaks)}: ${esc(langs)}</p>
        <span class="status${busy ? ' busy' : ''}"><i></i>${esc(st)}</span>
      </div></div>
      <div class="prices"><div class="price"><b>${m.prices.half} €</b><span>${esc(T.half)}</span></div><div class="price"><b>${m.prices.day} €</b><span>${esc(fill(T.day, { h: m.prices.dayHours }))}</span></div></div>
      <div class="tags">${tags}${m.tools ? `<span class="tag">${esc(T.tools)}</span>` : ''}</div>
      <p class="rec-t">${esc(T.recTitle)}</p>${recs(m, T, LANG)}
      <div class="msg"><span class="small-label">${esc(T.msgLabel)}</span><div class="pt">${esc(ptMsg)}</div>${trMsg}</div>
      ${req}${btn}
      <a class="report" href="mailto:${CONTACT}?subject=${encodeURIComponent('Tenho quem! — ' + m.name)}">${esc(T.report)}</a>
    </article>`;
  }

  /* ---------- мастер: презентация (mestre) и карточка (ficha); ?m=id, иначе первый в списке ---------- */
  const wa = text => 'https://wa.me/' + OWNER + '?text=' + encodeURIComponent(text);

  function master() {
    const X = T.mestre, id = qs.get('m') || store.get('mestre');
    const m = M.find(x => x.id === id) || M[0];
    if (!m) return;
    store.set('mestre', m.id);
    const n = { name: m.name, who: (m.recs && m.recs[0] && m.recs[0].who) || 'Igor K.' };
    const jobs = m.jobs.map(j => T.jobs[j]).join(' · ');
    const price = `${m.prices.half} € ${T.half} · ${m.prices.day} € ${fill(T.day, { h: m.prices.dayHours })}`;
    const link = (sel, msg, ev) => { const a = $(sel); a.href = wa(fill(msg, n)); a.target = '_blank'; a.rel = 'noopener'; a.addEventListener('click', () => track(ev, { master: m.id })); };
    if (MODE === 'mestre') {
      $('#mHello').textContent = fill(X.hello, n);
      $('#mLead').textContent = fill(X.lead, n);
      $('#mCard').innerHTML = `<div class="m-head">${avatar(m)}<div><p class="m-name">${esc(m.name)}</p><p class="m-sub">${esc(jobs)}</p></div></div>
        <p style="font-weight:700;margin:12px 0 4px">${esc(price)}</p><p class="m-sub">${esc(fill(T.recBy, { who: n.who }))}</p>`;
      link('#mYes', X.yesMsg, 'quem_mestre_sim');
      $('#mFicha').href += '?m=' + encodeURIComponent(m.id);
      $('#mDemo').href = BASE + '?demo=1&job=' + m.jobs.slice(0, 2).join(',');
      return;
    }
    const langs = m.langs.map(l => T.langNames[l] || l).join(' · ');
    const f = (k, v) => `<div class="field"><span>${esc(k)}</span><b>${v}</b></div>`;
    const ava = m.photo ? avatar(m) : `<div class="ava empty">${esc(X.photo)}</div>`;
    $('#mCard').innerHTML = `<div class="m-head" style="padding-bottom:12px">${ava}<div><p class="m-name">${esc(m.name)}</p><p class="m-sub">${esc(m.area)}</p></div></div>`
      + f(X.jobs, esc(jobs)) + f(X.prices, esc(price)) + f(X.langs, esc(langs))
      + `<div class="field"><span>${esc(X.who)}</span>${recs(m, T, 'pt')}</div>`;
    const busy = m.status === 'busy';
    $('#mFree').setAttribute('aria-pressed', String(!busy)); $('#mBusy').setAttribute('aria-pressed', String(busy));
    link('#mFree', X.freeMsg, 'quem_mestre_livre'); link('#mBusy', X.busyMsg, 'quem_mestre_ocupado');
    link('#mFix', X.fixMsg, 'quem_mestre_corrigir'); link('#mOut', X.outMsg, 'quem_mestre_sair');
    let to = store.get('cliente') || 'en';
    const langBar = () => {
      $('#phrLang').innerHTML = ['ru', 'en', 'de', 'es'].map(l => `<button class="chip small" type="button" data-l="${l}" aria-pressed="${l === to}">${l.toUpperCase()}</button>`).join('');
      $('#phrLang').querySelectorAll('button').forEach(b => b.onclick = () => { to = b.dataset.l; store.set('cliente', to); langBar(); phrases(to); });
    };
    langBar(); phrases(to);
  }

  /* ---------- разговорник: голос телефона + фраза крупно. say — на каком языке произносить ---------- */
  function speak(text, say) {
    if (!window.speechSynthesis) return;
    speechSynthesis.cancel();
    const u = new SpeechSynthesisUtterance(text);
    u.lang = VOICE[say]; u.rate = 0.9;
    const vs = speechSynthesis.getVoices();
    const v = vs.find(x => x.lang.replace('_', '-').toLowerCase() === VOICE[say].toLowerCase())
      || (say === 'pt' ? null : vs.find(x => x.lang.toLowerCase().startsWith(say)));
    if (v) u.voice = v;
    speechSynthesis.speak(u);
  }
  const noVoice = () => { const n = $('#voiceNote'); if (n && window.speechSynthesis) n.hidden = speechSynthesis.getVoices().some(v => /^pt[-_]PT/i.test(v.lang)); };
  if (window.speechSynthesis) { noVoice(); speechSynthesis.onvoiceschanged = noVoice; }

  function phrases(say) {
    const box = $('#phrList');
    /* заказчик: читает на своём языке, телефон говорит по-португальски; мастер: читает по-португальски, телефон говорит на языке клиента */
    const read = MODE === 'ficha' ? 'pt' : LANG;
    box.innerHTML = PH.map((p, i) => {
      const main = MODE === 'ficha' ? p.pt : (p[read] || p.pt), sub = MODE === 'ficha' ? p[say] : (LANG === 'pt' ? '' : p.pt);
      return `<button class="ph" type="button" data-i="${i}" aria-label="${esc(T.say + ': ' + main)}"><span class="txt"><b>${esc(main)}</b>${sub ? `<span>${esc(sub)}</span>` : ''}</span>${PLAY}</button>`;
    }).join('');
    box.querySelectorAll('.ph').forEach(b => b.onclick = () => {
      const p = PH[+b.dataset.i], out = p[say] || p.pt;
      box.querySelectorAll('.ph').forEach(x => x.classList.remove('on')); b.classList.add('on');
      speak(out, say);
      $('#bigPt').textContent = out; $('#bigTr').textContent = say === read ? '' : (p[read] || '');
      $('#bigPt').onclick = () => speak(out, say);
      $('#big').classList.add('open');
      track('quem_phrase', { i: +b.dataset.i, say });
    });
  }
})();
