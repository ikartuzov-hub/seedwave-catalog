/* SeedWave · общий блок «Ещё на SeedWave» (слой 1 — движок).
   Подключение одной строкой на любой странице экосистемы:
   <script defer src="https://seedwave.pt/nav/sw.js"></script>
   Контент (ссылки, подписи, связи «по теме») — nav.json рядом.
   Правила: вставляется ПЕРЕД первым <footer>; если футера нет — молчит
   (полноэкранные карты, киоски). Отключение: <meta name="sw-eco" content="off">.
   С 10.12.2026 (решение Игоря) сетка ВЫКЛЮЧЕНА по умолчанию: подвал един, а над ним у каждой
   страницы свои «Три двери» (Рядом · Спроси Аватара · третья). Вернуть сетку на странице:
   <meta name="sw-eco" content="on">. PostHog и ссылка «Madeira» → «Введение» работают как прежде.
   Язык: ?lang= → <html lang> → язык браузера. Тема — по data-theme / prefers-color-scheme.
   С 10.12.2026 — «Подсказка Аватара» (техподдержка Хаба, шаг 1): пузырь «Подсказать? Я тут» по признаку
   «застрял» → «Не сейчас» → уплывает в кнопку «?» → Аватар с контекстом страницы. ВЫКЛЮЧЕНО по умолчанию.
   Включение на странице: <meta name="sw-help" content="{продукт}">, например content="elka".
   Правила (Досье «ТЕХПОДДЕРЖКА ХАБА»): не сразу; один раз за визит; после «Не сейчас» пузырь на сайте больше
   не всплывает, остаётся кнопка; текст на телефоне не закрывать. Проверка вида: ?swhelp=show.
   Визит (29.12.2026, PU-956) — пока между заходами меньше 30 минут, как сессия в PostHog. Отметка показа живёт
   на устройстве (localStorage sw.help.at), а не во вкладке: новая вкладка, повторный вход по ссылке из мессенджера
   и перезапуск приложения — тот же визит.
   Единый механизм для всех проектов Хаба (Игорь 10.12.2026, 22:51): раздел 1 — вопросы-ответы проекта
   (контент nav/help/{продукт}.json, по языкам), раздел 2 — Аватар (ИИ в чате). Новый проект = meta + свой json. */
(function () {
  'use strict';
  if (window.__swEco) return;
  window.__swEco = true;

  var SRC = (document.currentScript && document.currentScript.src) || 'https://seedwave.pt/nav/sw.js';
  var BASE = SRC.replace(/sw\.js.*$/, '');
  var LANGS = ['pt', 'en', 'ru', 'es', 'de'];

  // Аналитика: общий счётчик PostHog (без куки) — nav/ph.js. Отключение: <meta name="sw-ph" content="off">
  if (!window.__swPh) {
    var ph = document.createElement('script');
    ph.defer = true; ph.src = BASE + 'ph.js';
    (document.head || document.documentElement).appendChild(ph);
  }

  var CSS = '\
.sw-eco{--sw-fg:var(--ink,#1b2733);--sw-bg:var(--surface,var(--bg,#fff));--sw-line:var(--line,#dfe6ec);--sw-acc:var(--accent,#0e7c86);\
 box-sizing:border-box;max-width:980px;margin:40px auto 24px;padding:18px 16px 4px;border-top:1px solid var(--sw-line);\
 font:15px/1.4 "IBM Plex Sans",system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:var(--sw-fg)}\
.sw-eco *{box-sizing:border-box}\
.sw-eco__h{display:flex;align-items:center;gap:10px;margin:0 0 12px;font-size:14px;letter-spacing:.02em;opacity:.85}\
.sw-eco__h a{color:inherit;text-decoration:none;font-weight:600;display:inline-flex;align-items:center;gap:7px}\
.sw-eco__h svg{width:20px;height:20px;flex:none}\
.sw-eco__grid{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:0;padding:0;list-style:none}\
.sw-eco__grid li{margin:0}\
.sw-eco__card{display:block;padding:10px 12px;border:1px solid var(--sw-line);border-radius:12px;background:var(--sw-bg);color:inherit;text-decoration:none;min-height:100%;transition:border-color .15s,transform .15s}\
.sw-eco__card:hover,.sw-eco__card:focus-visible{border-color:var(--sw-acc);transform:translateY(-1px);outline:none}\
.sw-eco__card b{display:block;font-weight:600;margin-bottom:2px}\
.sw-eco__card small{display:block;font-size:13px;line-height:1.35;opacity:.75}\
.sw-eco__card.is-here{border-style:dashed;opacity:.6;cursor:default;transform:none}\
.sw-eco__card.is-here i{font-style:normal;font-size:11px;text-transform:uppercase;letter-spacing:.06em;opacity:.8}\
.sw-eco__rel{margin:14px 0 0;font-size:14px}\
.sw-eco__rel span{opacity:.7;margin-right:6px}\
.sw-eco__rel a{color:inherit;text-decoration:underline;text-decoration-color:var(--sw-acc);text-underline-offset:4px;display:inline-block;padding:6px 4px;margin-right:4px}\
@media(max-width:560px){.sw-eco{margin-top:32px}.sw-eco__grid{grid-template-columns:1fr 1fr}.sw-eco__card small{display:none}}\
@media(prefers-reduced-motion:reduce){.sw-eco__card{transition:none}.sw-eco__card:hover{transform:none}}';

  var MARK = '<svg viewBox="0 0 100 100" fill="none" stroke="var(--sw-acc)" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M67 31 C67 20 45 18 38 27 C31 36 42 44 51 47 C62 51 69 55 66 65 C63 76 42 78 34 69"/><path d="M20 86 Q30 80 40 86 Q50 92 60 86 Q70 80 80 86"/></svg>';

  function lang() {
    var q = (location.search.match(/[?&]lang=([a-z]{2})/i) || [])[1];
    var h = (document.documentElement.getAttribute('lang') || '').slice(0, 2);
    var n = (navigator.language || 'pt').slice(0, 2);
    var c = [q, h, n].map(function (x) { return (x || '').toLowerCase(); }).filter(function (x) { return LANGS.indexOf(x) >= 0; });
    return c[0] || 'pt';
  }

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  function withLang(url, L) { return url + (url.indexOf('?') >= 0 ? '&' : '?') + 'lang=' + L; }

  function here() {
    var p = location.hostname + location.pathname;
    return p.replace(/\/(index\.html)?$/, '/').replace(/\/(pt|en|ru|es|de)\//, '/');
  }

  function matchLen(data, id, cur) {
    var it = data.items[id]; if (!it || !it.match) return 0;
    return it.match.reduce(function (n, m) { return cur.indexOf(m) === 0 && m.length > n ? m.length : n; }, 0);
  }
  function matchItem(data, id, cur) { return matchLen(data, id, cur) > 0; }
  // «вы здесь» в сетке — только у самого точного совпадения (SIMplifica внутри Ajuda)
  function hereId(data, cur) {
    var best = null, n = 0;
    data.menu.forEach(function (id) { var k = matchLen(data, id, cur); if (k > n) { n = k; best = id; } });
    return best;
  }

  function relatedFor(data, cur) {
    var keys = Object.keys(data.related).sort(function (a, b) { return b.length - a.length; });
    for (var i = 0; i < keys.length; i++) if (cur.indexOf(keys[i]) === 0) return data.related[keys[i]];
    return [];
  }

  function render(data) {
    var L = lang(), ui = data.ui[L] || data.ui.pt, cur = here();
    var curMenu = hereId(data, cur);
    var cards = data.menu.map(function (id) {
      var it = data.items[id]; if (!it) return '';
      var isHere = id === curMenu;
      var lab = esc(it.label[L] || it.label.pt), tag = esc(it.tagline[L] || it.tagline.pt);
      if (isHere) return '<li><span class="sw-eco__card is-here"><b>' + lab + '</b><i>' + esc(ui.current) + '</i></span></li>';
      return '<li><a class="sw-eco__card" href="' + esc(withLang(it.url, L)) + '"><b>' + lab + '</b><small>' + tag + '</small></a></li>';
    }).join('');

    // «по теме» — только то, чего нет в сетке выше, и не текущая страница
    var rel = relatedFor(data, cur).filter(function (id) { return data.menu.indexOf(id) < 0 && data.items[id] && !matchItem(data, id, cur); });
    var relHtml = rel.length ? '<p class="sw-eco__rel"><span>' + esc(ui.related) + ':</span>' + rel.map(function (id) {
      var it = data.items[id];
      return '<a href="' + esc(withLang(it.url, L)) + '" title="' + esc(it.tagline[L] || it.tagline.pt) + '">' + esc(it.label[L] || it.label.pt) + '</a>';
    }).join('') + '</p>' : '';

    return '<p class="sw-eco__h"><a href="' + esc(withLang(data.hub, L)) + '">' + MARK + esc(ui.more) + '</a></p>' +
      '<ul class="sw-eco__grid">' + cards + '</ul>' + relHtml;
  }

  function mount(data) {
    var foot = document.querySelector('footer');
    if (!foot) return;
    var meta = document.querySelector('meta[name="sw-eco"]');
    if (!meta || !/^\s*on\s*$/i.test(meta.content)) return; // по умолчанию выключено (10.12.2026)
    var st = document.createElement('style'); st.textContent = CSS; document.head.appendChild(st);
    var nav = document.createElement('nav'); nav.className = 'sw-eco'; nav.setAttribute('aria-label', 'SeedWave');
    nav.innerHTML = render(data);
    foot.parentNode.insertBefore(nav, foot);
    // язык страницы может переключиться без перезагрузки — перерисовать
    if (window.MutationObserver) new MutationObserver(function () { nav.innerHTML = render(data); })
      .observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
  }

  // «Madeira» (подвал, Хаб, двери приложений — любая ссылка на главную дневника): язык читателя — <html lang>, затем ?lang=.
  // 07.12.2026, решение Игоря: всегда ведём на Введение (аудио голосом автора), дальше читатель уходит в дневник сам.
  function madHref(u, L) {
    var m = /^(?:https?:\/\/seedwave\.pt)?\/madeira\/(?:(pt|en|es|de)\/)?(?:\?([^#]*))?$/.exec(u || '');
    if (!m) return null;
    var q = (m[2] || '').split('&').filter(function (x) { return x && !/^lang=/.test(x); }).join('&');
    return 'https://seedwave.pt/madeira/vvedenie/' + (L === 'ru' ? '' : L + '/') + (q ? '?' + q : '');
  }
  function madLang() {
    var h = (document.documentElement.getAttribute('lang') || '').slice(0, 2).toLowerCase();
    return LANGS.indexOf(h) >= 0 ? h : lang();
  }
  var onMadeira = /^\/madeira\//.test(location.pathname) && location.hostname === 'seedwave.pt';
  function madFix() {
    if (onMadeira) return;
    var L = madLang(), a = document.querySelectorAll('a[href*="/madeira/"]');
    for (var i = 0; i < a.length; i++) {
      var u = a[i].getAttribute('data-mad-src') || a[i].getAttribute('href'), v = madHref(u, L);
      if (v) { a[i].setAttribute('data-mad-src', u); a[i].setAttribute('href', v); }
    }
  }
  // ссылки, которые страница дорисовала позже (карточки Хаба и т.п.), — поправить в момент клика
  if (!onMadeira) document.addEventListener('click', function (ev) {
    var a = ev.target && ev.target.closest ? ev.target.closest('a[href*="/madeira/"]') : null;
    if (!a) return;
    var v = madHref(a.getAttribute('data-mad-src') || a.getAttribute('href'), madLang());
    if (v) a.setAttribute('href', v);
  }, true);


  // ───────── Подсказка Аватара: пузырь → кнопка «?» → Аватар с контекстом (шаг 1, без чата на странице) ─────────
  var HELP_T = {
    ru: { q: 'Подсказать? Я тут', y: 'Да', n: 'Не сейчас', l: 'Буду здесь, если что 👇', a: 'Спросить Аватара', h: 'Частые вопросы', m: 'Не нашёл ответ? Спросить Аватара', x: 'Закрыть' },
    pt: { q: 'Uma dica? Estou aqui', y: 'Sim', n: 'Agora não', l: 'Fico por aqui, se for preciso 👇', a: 'Perguntar ao Avatar', h: 'Perguntas frequentes', m: 'Não encontraste? Pergunta ao Avatar', x: 'Fechar' },
    en: { q: 'Need a hint? I’m here', y: 'Yes', n: 'Not now', l: 'I’ll be right here if you need me 👇', a: 'Ask the Avatar', h: 'Common questions', m: 'No answer here? Ask the Avatar', x: 'Close' },
    es: { q: '¿Una pista? Estoy aquí', y: 'Sí', n: 'Ahora no', l: 'Aquí sigo, por si acaso 👇', a: 'Preguntar al Avatar', h: 'Preguntas frecuentes', m: '¿No está tu duda? Pregunta al Avatar', x: 'Cerrar' },
    de: { q: 'Ein Tipp? Ich bin da', y: 'Ja', n: 'Nicht jetzt', l: 'Ich bleibe hier, falls nötig 👇', a: 'Den Avatar fragen', h: 'Häufige Fragen', m: 'Nichts dabei? Frag den Avatar', x: 'Schließen' }
  };
  var HELP_CSS = '\
.sw-help{--h-fg:var(--ink,#1b2733);--h-bg:var(--surface,#fff);--h-line:var(--line,#dfe6ec);--h-acc:var(--accent,#0e7c86);--h-on:var(--btn-ink,#fff);\
 position:fixed;right:max(14px,env(safe-area-inset-right));bottom:calc(14px + env(safe-area-inset-bottom));z-index:40;\
 font:15px/1.3 "IBM Plex Sans",Manrope,system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:var(--h-fg)}\
.sw-help *{box-sizing:border-box}\
.sw-help__btn{display:grid;place-items:center;width:46px;height:46px;margin-left:auto;border-radius:50%;border:1px solid var(--h-line);background:var(--h-bg);\
 color:var(--h-acc);font-family:inherit;font-weight:800;font-size:22px;line-height:1;cursor:pointer;box-shadow:0 6px 20px rgba(0,0,0,.22);opacity:.82;transition:opacity .2s,transform .2s}\
.sw-help__btn:hover,.sw-help__btn:focus-visible{opacity:1;transform:translateY(-1px);outline:2px solid var(--h-acc);outline-offset:2px}\
.sw-help__btn.is-blink{animation:swHelpBlink 1.6s ease-in-out 3}\
.sw-help__bub{position:absolute;right:0;bottom:0;width:max-content;max-width:min(272px,calc(100vw - 28px));padding:10px 12px;border-radius:18px 18px 6px 18px;\
 border:1px solid var(--h-line);background:var(--h-bg);box-shadow:0 12px 34px rgba(0,0,0,.28);transform-origin:calc(100% - 23px) calc(100% - 23px);\
 animation:swHelpIn .35s cubic-bezier(.2,.9,.3,1.2)}\
.sw-help__row{display:flex;align-items:center;gap:10px}\
.sw-help__row img{width:40px;height:40px;border-radius:50%;flex:none;object-fit:cover;border:2px solid var(--h-acc)}\
.sw-help__row b{font-weight:700;font-size:15px}\
.sw-help__acts{display:flex;gap:8px;margin-top:9px}\
.sw-help__acts button{flex:1;min-height:40px;padding:0 12px;border-radius:999px;border:1.5px solid var(--h-acc);background:transparent;color:var(--h-fg);font-family:inherit;font-weight:700;font-size:14px;line-height:1;cursor:pointer;white-space:nowrap}\
.sw-help__acts button.is-yes{background:var(--h-acc);color:var(--h-on)}\
.sw-help__bub.is-out{animation:swHelpOut .45s ease-in forwards}\
.sw-help.has-bub .sw-help__btn{visibility:hidden}\
.sw-help__pan{position:absolute;right:0;bottom:0;width:min(348px,calc(100vw - 28px));max-height:min(72vh,560px);display:flex;flex-direction:column;border-radius:20px 20px 8px 20px;\
 border:1px solid var(--h-line);background:var(--h-bg);box-shadow:0 16px 44px rgba(0,0,0,.34);animation:swHelpIn .3s cubic-bezier(.2,.9,.3,1.1);overflow:hidden}\
.sw-help__ph{display:flex;align-items:center;gap:10px;padding:12px 12px 10px;border-bottom:1px solid var(--h-line)}\
.sw-help__ph img{width:34px;height:34px;border-radius:50%;flex:none;object-fit:cover;border:2px solid var(--h-acc)}\
.sw-help__ph b{flex:1;font-weight:700;font-size:15px}\
.sw-help__ph button{width:40px;height:40px;margin:-6px -6px -6px 0;border:0;border-radius:50%;background:transparent;color:var(--h-fg);font-size:22px;line-height:1;cursor:pointer;opacity:.7}\
.sw-help__faq{overflow-y:auto;overscroll-behavior:contain;padding:4px 12px;-webkit-overflow-scrolling:touch}\
.sw-help__faq details{border-bottom:1px solid var(--h-line)}\
.sw-help__faq details:last-child{border-bottom:0}\
.sw-help__faq summary{list-style:none;display:flex;gap:8px;align-items:flex-start;padding:12px 0;min-height:44px;font-weight:600;font-size:15px;cursor:pointer}\
.sw-help__faq summary::-webkit-details-marker{display:none}\
.sw-help__faq summary::after{content:"+";margin-left:auto;color:var(--h-acc);font-weight:800;font-size:18px;line-height:1.1}\
.sw-help__faq details[open] summary::after{content:"−"}\
.sw-help__faq p{margin:0 0 12px;font-size:14.5px;line-height:1.45;opacity:.9}\
.sw-help__ask{margin:10px 12px 12px;min-height:46px;padding:0 14px;border-radius:999px;border:0;background:var(--h-acc);color:var(--h-on);font-family:inherit;font-weight:700;font-size:15px;cursor:pointer}\
.sw-help.has-pan .sw-help__btn{visibility:hidden}\
@keyframes swHelpIn{from{opacity:0;transform:translateY(14px) scale(.9)}to{opacity:1;transform:none}}\
@keyframes swHelpOut{to{opacity:0;transform:scale(.12)}}\
@keyframes swHelpBlink{0%,100%{box-shadow:0 6px 20px rgba(0,0,0,.22);opacity:.82}50%{box-shadow:0 0 0 7px var(--glow,rgba(14,124,134,.28));opacity:1}}\
@media(prefers-reduced-motion:reduce){.sw-help__bub,.sw-help__bub.is-out,.sw-help__btn.is-blink,.sw-help__pan{animation:none}.sw-help__btn{transition:none}}\
@media print{.sw-help{display:none}}';

  // ───── «Расскажите свою идею» (решение Игоря 27.12.2026): блок с темами кнопками → Аватар, рабочие WhatsApp и Telegram.
  // Эталон вида — seedwave.pt/ideia/. Стоит на главных страницах сайтов из IDEA_AT; отключить на странице: <meta name="sw-idea" content="off">.
  // where — куда вставить: [селектор, 'before' | 'after']; k — темы (их фразы — в avatar/_src/chat/page.html, IQ).
  var IDEA_AT = { 'painel.seedwave.pt': { id: 'painel', where: ['#abertos', 'before'], k: ['fit', 'own', 'any'] },
    'prazos.seedwave.pt': { id: 'prazos', where: ['main > .hero', 'after'], k: ['date', 'own', 'any'] },
    'ajuda.seedwave.pt': { id: 'ajuda', where: ['.bridge', 'before'], k: ['own', 'any', 'none'] } };
  var IDEA_T = {"ru": {"p": "Аватар Игоря (ИИ) ответит сразу и бесплатно: расспросит о вашем плане, запишет его в три строки и подскажет, с чего начать. Игорь читает каждый разговор.", "m": "Удобнее сообщением?", "w": "Здравствуйте! У меня есть вопрос: ", "fit": "Подобрать под мой план", "own": "Открываю своё дело", "any": "У меня есть идея", "date": "Какие сроки мои?", "none": "Идеи пока нет, ищу", "painel": "Какая программа подходит вам?", "prazos": "Не уверены, что касается вас?", "ajuda": "Есть идея для Мадейры?"},
    "pt": {"p": "O Avatar do Igor (IA) responde logo, de graça: pergunta pelo seu plano, põe-no em três linhas e mostra por onde começar. O Igor lê todas as conversas.", "m": "Prefere escrever numa mensagem?", "w": "Olá! Tenho uma pergunta: ", "fit": "Ver o que se adequa ao meu plano", "own": "Vou abrir um negócio", "any": "Tenho uma ideia", "date": "Que prazos são os meus?", "none": "Ainda não tenho ideia", "painel": "Que programa é para si?", "prazos": "Não sabe o que se aplica a si?", "ajuda": "Tem uma ideia para a Madeira?"},
    "en": {"p": "Igor’s Avatar (AI) answers right away, for free: it asks about your plan, puts it into three lines and shows where to start. Igor reads every conversation.", "m": "Rather send a message?", "w": "Hello! I have a question: ", "fit": "Match my plan", "own": "I’m starting a business", "any": "I have an idea", "date": "Which deadlines are mine?", "none": "No idea yet", "painel": "Which programme is for you?", "prazos": "Not sure what applies to you?", "ajuda": "Do you have an idea for Madeira?"},
    "es": {"p": "El Avatar de Igor (IA) responde al momento y gratis: pregunta por su plan, lo pone en tres líneas y muestra por dónde empezar. Igor lee todas las conversaciones.", "m": "¿Prefiere un mensaje?", "w": "¡Hola! Tengo una pregunta: ", "fit": "Ver qué encaja con mi plan", "own": "Voy a abrir un negocio", "any": "Tengo una idea", "date": "¿Qué plazos son los míos?", "none": "Aún no tengo idea", "painel": "¿Qué programa es para usted?", "prazos": "¿No sabe qué le afecta?", "ajuda": "¿Tiene una idea para Madeira?"},
    "de": {"p": "Igors Avatar (KI) antwortet sofort und kostenlos: Er fragt nach Ihrem Plan, fasst ihn in drei Zeilen und zeigt, womit Sie anfangen. Igor liest jedes Gespräch.", "m": "Lieber eine Nachricht?", "w": "Hallo! Ich habe eine Frage: ", "fit": "Passend zu meinem Plan", "own": "Ich gründe ein Geschäft", "any": "Ich habe eine Idee", "date": "Welche Fristen gelten für mich?", "none": "Noch keine Idee", "painel": "Welches Programm passt zu Ihnen?", "prazos": "Unsicher, was für Sie gilt?", "ajuda": "Haben Sie eine Idee für Madeira?"}};
  var IDEA_CSS = '\
.sw-idea{--i-acc:var(--accent,#0b5a63);box-sizing:border-box;max-width:980px;margin:22px auto;padding:18px 16px;border:1.5px solid #f2a93b;border-radius:18px;background:var(--surface,var(--card,var(--bg,#fff)));color:var(--ink,inherit);font-family:inherit;text-align:left}\
.sw-idea *{box-sizing:border-box}\
.sw-idea--painel{width:calc(100% - 32px)}\
.sw-idea__h{display:flex;gap:12px;align-items:center;font-size:21px;line-height:1.2;font-weight:800;margin:0}\
.sw-idea__h img{width:44px;height:44px;border-radius:50%;flex:none}\
.sw-idea__p{margin:10px 0 14px;font-size:16px;line-height:1.5;opacity:.85}\
.sw-idea__k{display:flex;flex-wrap:wrap;gap:9px}\
.sw-idea .sw-idea__k a{padding:11px 16px;min-height:44px;border-radius:999px;background:var(--i-acc);color:var(--i-on,#fff);font-weight:700;font-size:16px;line-height:1.35;text-decoration:none}\
.sw-idea__m{display:flex;flex-wrap:wrap;gap:2px 14px;margin-top:12px;font-size:15px}\
.sw-idea__m span{flex-basis:100%;opacity:.8}\
.sw-idea .sw-idea__m a{padding:9px 0;font-weight:700;color:var(--i-acc);text-decoration:underline;text-underline-offset:4px}\
@media print{.sw-idea{display:none}}';
  function idea() {
    var at = IDEA_AT[window.__swHost || location.hostname], off = document.querySelector('meta[name="sw-idea"]');
    if (!at || (off && off.content === 'off') || !/^\/((pt|en|ru|es|de)\/)?(index\.html)?$/.test(location.pathname) || document.querySelector('.sw-idea')) return;
    var a = document.querySelector(at.where[0]); if (!a) return;
    var L = madLang(), t = IDEA_T[L] || IDEA_T.pt; if (!IDEA_T[L]) L = 'pt';
    var utm = 'utm_source=' + at.id + '&utm_medium=idea', q = encodeURIComponent(t.w);
    var st = document.createElement('style'); st.textContent = IDEA_CSS; document.head.appendChild(st);
    var s = document.createElement('section'); s.className = 'sw-idea sw-idea--' + at.id; s.lang = L; s.setAttribute('data-sec', 'ideia');
    s.innerHTML = '<div class="sw-idea__h" role="heading" aria-level="2"><img src="' + BASE + 'avatar-face.jpg" alt=""><span>' + esc(t[at.id]) + '</span></div><p class="sw-idea__p">' + esc(t.p) + '</p><div class="sw-idea__k">' +
      at.k.map(function (k) { return '<a data-k="' + k + '" href="https://seedwave.pt/avatar/' + L + '/?room=hub&idea=' + k + '&' + utm + '">' + esc(t[k]) + '</a>'; }).join('') + '</div><div class="sw-idea__m"><span>' + esc(t.m) + '</span>' +
      '<a data-k="whatsapp" target="_blank" rel="noopener" href="https://wa.me/351923106494?text=' + q + '">WhatsApp</a><a data-k="telegram" target="_blank" rel="noopener" href="https://t.me/SeedWaveMadeira?text=' + q + '">Telegram</a></div>';
    a.parentNode.insertBefore(s, at.where[1] === 'before' ? a : a.nextSibling);
    // Текст на кнопке: тёмный на светлом акценте (тёмная тема), белый на тёмном.
    function on() { var c = getComputedStyle(s.querySelector('.sw-idea__k a')).backgroundColor.match(/[\d.]+/g) || [0, 0, 0]; s.style.setProperty('--i-on', (c[0] * 299 + c[1] * 587 + c[2] * 114) / 1000 > 140 ? '#0e1725' : '#fff'); }
    on(); try { new MutationObserver(on).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme', 'class'] }); } catch (e) {}
    s.addEventListener('click', function (e) { var x = e.target.closest('a[data-k]'); if (x) try { window.swTrack && window.swTrack('idea_block_click', { site: at.id, topic: x.getAttribute('data-k') }); } catch (er) {} });
  }

  function help() {
    var meta = document.querySelector('meta[name="sw-help"]');
    var prod = meta ? String(meta.content || '').trim().toLowerCase() : '';
    if (!/^[a-z0-9-]{2,24}$/.test(prod) || document.querySelector('.sw-help')) return;
    var force = /[?&]swhelp=show(&|$)/.test(location.search);
    function sget(st, k) { try { return st.getItem(k); } catch (e) { return null; } }
    function sset(st, k) { try { st.setItem(k, '1'); } catch (e) {} }
    function track(n, p) { p = p || {}; p.help_product = prod; p.help_sec = sec(); try { if (window.swTrack) window.swTrack(n, p); } catch (e) {} }
    // раздел страницы, который сейчас на экране (data-sec) — это и есть «шаг» для Аватара
    function sec() {
      var el = document.querySelectorAll('[data-sec]'), mid = (window.innerHeight || 600) / 2, best = '', d = 1e9;
      for (var i = 0; i < el.length; i++) {
        var r = el[i].getBoundingClientRect(); if (r.bottom < 0 || r.top > mid * 2) continue;
        var k = Math.abs((r.top + r.bottom) / 2 - mid); if (k < d) { d = k; best = el[i].getAttribute('data-sec'); }
      }
      return String(best || '').replace(/[^a-z0-9_-]/gi, '').slice(0, 24);
    }
    function T() { return HELP_T[madLang()] || HELP_T.pt; }
    function url() {
      var L = madLang(), s = sec();
      return 'https://seedwave.pt/avatar/' + L + '/?sup=' + prod + (s ? '&sec=' + s : '') + '&utm_source=' + prod + '&utm_medium=help';
    }
    function open(how) { track('help_open', { how: how }); window.open(url(), '_blank', 'noopener'); }
    // Раздел 1 — вопросы-ответы проекта (слой 3: nav/help/{продукт}.json, по языкам). Раздел 2 — Аватар (ИИ в чате).
    // Нет ответов на языке страницы — «Да» и «?» ведут сразу к Аватару.
    var FAQ = null, pan = null;
    fetch(BASE + 'help/' + prod + '.json', { cache: 'default' }).then(function (r) { return r.ok ? r.json() : null; })
      .then(function (d) { FAQ = d; }).catch(function () {});
    function closePan() { if (pan && pan.parentNode) pan.parentNode.removeChild(pan); pan = null; box.className = 'sw-help'; }
    function panel(how) {
      var t = T(), list = FAQ && FAQ[madLang()];
      if (!list || !list.length) return open(how);
      if (pan) return;
      track('help_panel_open', { how: how });
      pan = document.createElement('div'); pan.className = 'sw-help__pan'; pan.setAttribute('role', 'dialog'); pan.setAttribute('aria-label', t.h);
      pan.innerHTML = '<div class="sw-help__ph"><img src="' + BASE + 'avatar-face.jpg" alt="" width="34" height="34"><b>' + esc(t.h) + '</b><button type="button" aria-label="' + esc(t.x) + '">×</button></div>' +
        '<div class="sw-help__faq">' + list.map(function (it, i) { return '<details data-i="' + i + '"><summary>' + esc(it.q) + '</summary><p>' + esc(it.a) + '</p></details>'; }).join('') + '</div>' +
        '<button type="button" class="sw-help__ask">' + esc(t.m) + ' →</button>';
      pan.querySelector('.sw-help__ph button').addEventListener('click', function () { track('help_panel_close'); closePan(); });
      pan.querySelector('.sw-help__ask').addEventListener('click', function () { track('help_ask_avatar'); open('panel'); });
      var ds = pan.querySelectorAll('details');
      for (var i = 0; i < ds.length; i++) ds[i].addEventListener('toggle', function () {
        if (!this.open) return; track('help_faq_open', { i: +this.getAttribute('data-i'), q: this.querySelector('summary').textContent.slice(0, 80) });
        for (var k = 0; k < ds.length; k++) if (ds[k] !== this) ds[k].open = false;
      });
      box.className = 'sw-help has-pan'; box.appendChild(pan);
    }
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && pan) closePan(); });

    var st = document.createElement('style'); st.textContent = HELP_CSS; document.head.appendChild(st);
    var box = document.createElement('div'); box.className = 'sw-help';
    var btn = document.createElement('button'); btn.type = 'button'; btn.className = 'sw-help__btn'; btn.textContent = '?';
    btn.setAttribute('aria-label', T().a); btn.title = T().a;
    btn.addEventListener('click', function () { track('help_btn_click'); panel('button'); });
    box.appendChild(btn); document.body.appendChild(box);

    var shown = false, bub = null, timer = null;
    // «Один раз за визит»: время показа пишем на устройство и продлеваем, пока человек на сайте (см. шапку).
    var VISIT = 30 * 60 * 1000;
    function inVisit() { try { var v = +localStorage.getItem('sw.help.at') || 0; return v > 0 && Date.now() - v < VISIT; } catch (e) { return false; } }
    function mark() { try { localStorage.setItem('sw.help.at', String(Date.now())); } catch (e) {} }
    if (!force && inVisit()) mark();
    function away(blinkText) {
      if (!bub) return; clearTimeout(timer);
      var b = bub; bub = null;
      if (blinkText) b.innerHTML = '<div class="sw-help__row"><b>' + esc(T().l) + '</b></div>';
      setTimeout(function () {
        b.className += ' is-out';
        setTimeout(function () { if (b.parentNode) b.parentNode.removeChild(b); box.className = 'sw-help'; btn.className = 'sw-help__btn is-blink'; },
          matchMedia('(prefers-reduced-motion: reduce)').matches ? 0 : 440);
      }, blinkText ? 1700 : 0);
    }
    function show(reason) {
      if (shown) return;
      if (!force && (sget(sessionStorage, 'sw.help.seen') || sget(localStorage, 'sw.help.no') || inVisit())) return;
      shown = true; sset(sessionStorage, 'sw.help.seen'); if (!force) mark();
      var t = T();
      bub = document.createElement('div'); bub.className = 'sw-help__bub'; bub.setAttribute('role', 'dialog'); bub.setAttribute('aria-label', t.a);
      bub.innerHTML = '<div class="sw-help__row"><img src="' + BASE + 'avatar-face.jpg" alt="" width="40" height="40"><b>' + esc(t.q) + '</b></div>' +
        '<div class="sw-help__acts"><button type="button" class="is-yes">' + esc(t.y) + '</button><button type="button">' + esc(t.n) + '</button></div>';
      var bs = bub.querySelectorAll('button');
      bs[0].addEventListener('click', function () { track('help_yes', { reason: reason }); clearTimeout(timer); if (bub && bub.parentNode) bub.parentNode.removeChild(bub); bub = null; box.className = 'sw-help'; panel('bubble'); });
      bs[1].addEventListener('click', function () { track('help_later', { reason: reason, by: 'tap' }); sset(localStorage, 'sw.help.no'); away(true); });
      box.className = 'sw-help has-bub'; box.appendChild(bub);
      track('help_bubble_show', { reason: reason });
      timer = setTimeout(function () { track('help_later', { reason: reason, by: 'silence' }); away(true); }, 9000); // молчание — тоже «не сейчас», но без запрета навсегда
    }
    if (force) { setTimeout(function () { show('preview'); }, 900); return; }

    // Признаки «застрял»: долго на одном разделе · листает туда-сюда · собирается уйти. Не раньше 20 секунд на странице.
    var t0 = Date.now(), lastSec = '', secAt = Date.now(), lastY = window.pageYOffset || 0, dir = 0, flips = [], deep = 0;
    function ripe() { return Date.now() - t0 > 20000 && document.visibilityState !== 'hidden'; }
    window.addEventListener('scroll', function () {
      var y = window.pageYOffset || 0, dy = y - lastY; if (Math.abs(dy) < 60) return;
      var d = dy > 0 ? 1 : -1, now = Date.now(); deep = Math.max(deep, y);
      if (dir && d !== dir) { flips.push(now); while (flips.length && now - flips[0] > 30000) flips.shift(); if (flips.length >= 4 && ripe()) show('back_forth'); }
      // телефон: резко пошёл наверх к шапке после того, как ушёл глубоко, — собирается уйти
      if (d < 0 && deep > 900 && y < 160 && ripe()) show('leaving');
      dir = d; lastY = y;
    }, { passive: true });
    var beat = 0;
    setInterval(function () {
      if (document.visibilityState !== 'hidden' && ++beat % 20 === 0 && inVisit()) mark(); // раз в минуту: визит продолжается
      if (shown || document.visibilityState === 'hidden') return;
      var s = sec(); if (s !== lastSec) { lastSec = s; secAt = Date.now(); return; }
      if (s && s !== 'hero' && s !== 'doors' && Date.now() - secAt > 45000 && ripe()) show('dwell');
    }, 3000);
    document.addEventListener('mouseout', function (e) { if (!e.relatedTarget && e.clientY <= 0 && ripe()) show('leaving'); });
  }

  function go() {
    madFix();
    try { help(); } catch (e) {}
    try { idea(); } catch (e) {}
    if (window.MutationObserver) new MutationObserver(madFix)
      .observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
    if (window.MutationObserver) new MutationObserver(function () { var o = document.querySelector('.sw-idea'); if (!o || o.lang === madLang()) return; o.parentNode.removeChild(o); try { idea(); } catch (e) {} })
      .observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
    fetch(BASE + 'nav.json', { cache: 'default' }).then(function (r) { return r.ok ? r.json() : null; })
      .then(function (d) { if (d) mount(d); }).catch(function () {});
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', go); else go();
})();
