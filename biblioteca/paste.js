/* «Вставить списком» — Библиотека SeedWave (08.12.2026, по запросу первого участника — Ирины).
   Человек вставляет список как есть (из ChatGPT, заметок, Goodreads) → разбираем строки на книги/фильмы,
   сверяем с Общей (match.json) → галочки → в свою библиотеку одним нажатием (/api/bulk).
   Своей полки нет — список ждёт в localStorage (biblioteca.pasteq), мастер «Своя полка» → после него полка сама предлагает загрузить.
   Вклад в Общую: всё, чего нет в каталоге, становится новыми карточками Общей Библиотеки (sources.py) — человек видит, сколько принёс.
   API: bibPaste.box(host, {n,k, onDone}) · bibPaste.button(host) · bibPaste.parse(text) · bibPaste.contrib(items, cb) */
(function () {
  var API = "https://biblioteca-engine.seedwave.workers.dev", QK = "biblioteca.pasteq";
  var L = {
    ru: {btn: "📋 Вставить свой список", h: "Вставить списком", sub: "Скопируй список откуда угодно — из ChatGPT, заметок, Goodreads — и вставь как есть. По строке на книгу или фильм; заголовки «Книги:», «Фильмы:» мы поймём сами.",
      ph: "1. Даниэль Канеман — «Думай медленно, решай быстро»\n2. Юваль Ной Харари — «Sapiens»\nФильмы:\n— Интерстеллар", parse: "Разобрать список", none: "Не нашёл в тексте ни одной книги или фильма — по строке на вещь, пожалуйста.",
      found: function (n) { return "Нашёл " + n + " — сними галочку с лишнего"; }, inLib: "в Общей ✓", fresh: "✨ новое в Общей", dest: "Куда положить", done_: "Прочитано / посмотрено", want: "Хочу прочитать / посмотреть",
      add: function (n) { return "Добавить в мою библиотеку · " + n; }, ok: function (a) { return "✓ В твоей библиотеке +" + a; },
      gift: function (m) { return "🌱 " + m + " из них — новые для Общей Библиотеки. Через 15 минут их увидят все: ты пополнил(а) её для каждого, кто ищет, что почитать."; },
      dup: function (d) { return "Уже были у тебя — пропустил: " + d; }, full: "Библиотека заполнена (100 вещей) — остальное не поместилось.", err: "Не получилось. Попробуй ещё раз чуть позже.",
      need: "Чтобы сохранить список, нужна своя полка — 4 нажатия, без пароля. Список подождёт.", needGo: "Завести полку и загрузить список →",
      wait: function (n) { return "Твой список ждёт: " + n + " — загрузить в библиотеку?"; }, more: "Вставить ещё список",
      contrib: function (m) { return "🌱 Твой вклад в Общую Библиотеку: " + m; }, types: {book: "книга", film: "фильм", yt: "YouTube", other: "другое"}},
    pt: {btn: "📋 Colar a minha lista", h: "Colar uma lista", sub: "Copie uma lista de onde quiser — do ChatGPT, de notas, do Goodreads — e cole tal como está. Uma linha por livro ou filme; títulos como «Livros:», «Filmes:» percebemos sozinhos.",
      ph: "1. Daniel Kahneman — «Pensar, Depressa e Devagar»\n2. Yuval Noah Harari — «Sapiens»\nFilmes:\n— Interstellar", parse: "Analisar a lista", none: "Não encontrei nenhum livro ou filme no texto — uma linha por obra, por favor.",
      found: function (n) { return "Encontrei " + n + " — tire o visto ao que sobra"; }, inLib: "na Biblioteca ✓", fresh: "✨ novo na Biblioteca", dest: "Onde guardar", done_: "Lido / visto", want: "Quero ler / ver",
      add: function (n) { return "Juntar à minha biblioteca · " + n; }, ok: function (a) { return "✓ Na sua biblioteca +" + a; },
      gift: function (m) { return "🌱 " + m + " são novos para a Biblioteca de Todos. Daqui a 15 minutos todos os veem: enriqueceu-a para quem procura o que ler."; },
      dup: function (d) { return "Já os tinha — saltei: " + d; }, full: "A biblioteca está cheia (100 obras) — o resto não coube.", err: "Não foi possível. Tente outra vez daqui a pouco.",
      need: "Para guardar a lista precisa de uma estante sua — 4 toques, sem palavra-passe. A lista espera.", needGo: "Criar a estante e carregar a lista →",
      wait: function (n) { return "A sua lista espera: " + n + " — carregar na biblioteca?"; }, more: "Colar outra lista",
      contrib: function (m) { return "🌱 O seu contributo para a Biblioteca de Todos: " + m; }, types: {book: "livro", film: "filme", yt: "YouTube", other: "outro"}},
    en: {btn: "📋 Paste my list", h: "Paste a list", sub: "Copy a list from anywhere — ChatGPT, notes, Goodreads — and paste it as is. One line per book or film; headings like “Books:”, “Films:” we work out ourselves.",
      ph: "1. Daniel Kahneman — “Thinking, Fast and Slow”\n2. Yuval Noah Harari — “Sapiens”\nFilms:\n— Interstellar", parse: "Read the list", none: "I found no books or films in the text — one line per item, please.",
      found: function (n) { return "Found " + n + " — untick anything extra"; }, inLib: "in the Library ✓", fresh: "✨ new to the Library", dest: "Where to put them", done_: "Read / watched", want: "Want to read / watch",
      add: function (n) { return "Add to my library · " + n; }, ok: function (a) { return "✓ In your library +" + a; },
      gift: function (m) { return "🌱 " + m + " of them are new to Everyone’s Library. In 15 minutes everyone will see them: you enriched it for anyone looking for something to read."; },
      dup: function (d) { return "Already had these — skipped: " + d; }, full: "Your library is full (100 items) — the rest did not fit.", err: "That did not work. Please try again in a moment.",
      need: "To save the list you need your own shelf — 4 taps, no password. The list will wait.", needGo: "Start a shelf and load the list →",
      wait: function (n) { return "Your list is waiting: " + n + " — load it into your library?"; }, more: "Paste another list",
      contrib: function (m) { return "🌱 Your contribution to Everyone’s Library: " + m; }, types: {book: "book", film: "film", yt: "YouTube", other: "other"}},
    es: {btn: "📋 Pegar mi lista", h: "Pegar una lista", sub: "Copia una lista de donde sea — ChatGPT, notas, Goodreads — y pégala tal cual. Una línea por libro o película; títulos como «Libros:», «Películas:» los entendemos solos.",
      ph: "1. Daniel Kahneman — «Pensar rápido, pensar despacio»\n2. Yuval Noah Harari — «Sapiens»\nPelículas:\n— Interstellar", parse: "Leer la lista", none: "No encontré ningún libro ni película en el texto — una línea por obra, por favor.",
      found: function (n) { return "Encontré " + n + " — quita la marca a lo que sobre"; }, inLib: "en la Biblioteca ✓", fresh: "✨ nuevo en la Biblioteca", dest: "Dónde guardarlo", done_: "Leído / visto", want: "Quiero leer / ver",
      add: function (n) { return "Añadir a mi biblioteca · " + n; }, ok: function (a) { return "✓ En tu biblioteca +" + a; },
      gift: function (m) { return "🌱 " + m + " son nuevos para la Biblioteca de Todos. En 15 minutos los verán todos: la enriqueciste para quien busca qué leer."; },
      dup: function (d) { return "Ya los tenías — omitidos: " + d; }, full: "La biblioteca está llena (100 obras) — el resto no cupo.", err: "No se pudo. Inténtalo de nuevo en un momento.",
      need: "Para guardar la lista necesitas tu estantería — 4 toques, sin contraseña. La lista espera.", needGo: "Crear la estantería y cargar la lista →",
      wait: function (n) { return "Tu lista espera: " + n + " — ¿cargarla en la biblioteca?"; }, more: "Pegar otra lista",
      contrib: function (m) { return "🌱 Tu aporte a la Biblioteca de Todos: " + m; }, types: {book: "libro", film: "película", yt: "YouTube", other: "otro"}},
    de: {btn: "📋 Meine Liste einfügen", h: "Liste einfügen", sub: "Kopier eine Liste von irgendwo — ChatGPT, Notizen, Goodreads — und füg sie einfach ein. Eine Zeile pro Buch oder Film; Überschriften wie „Bücher:“, „Filme:“ erkennen wir selbst.",
      ph: "1. Daniel Kahneman — „Schnelles Denken, langsames Denken“\n2. Yuval Noah Harari — „Sapiens“\nFilme:\n— Interstellar", parse: "Liste lesen", none: "Im Text habe ich kein Buch und keinen Film gefunden — bitte eine Zeile pro Werk.",
      found: function (n) { return n + " gefunden — entferne das Häkchen bei allem Überflüssigen"; }, inLib: "in der Bibliothek ✓", fresh: "✨ neu in der Bibliothek", dest: "Wohin damit", done_: "Gelesen / gesehen", want: "Will ich lesen / sehen",
      add: function (n) { return "In meine Bibliothek · " + n; }, ok: function (a) { return "✓ In deiner Bibliothek +" + a; },
      gift: function (m) { return "🌱 " + m + " davon sind neu für die Bibliothek für alle. In 15 Minuten sehen sie alle: Du hast sie für jeden bereichert, der etwas zum Lesen sucht."; },
      dup: function (d) { return "Hattest du schon — übersprungen: " + d; }, full: "Deine Bibliothek ist voll (100 Werke) — der Rest passte nicht.", err: "Das hat nicht geklappt. Bitte versuch es gleich noch einmal.",
      need: "Zum Speichern brauchst du ein eigenes Regal — 4 Tipps, ohne Passwort. Die Liste wartet.", needGo: "Regal anlegen und Liste laden →",
      wait: function (n) { return "Deine Liste wartet: " + n + " — in die Bibliothek laden?"; }, more: "Noch eine Liste einfügen",
      contrib: function (m) { return "🌱 Dein Beitrag zur Bibliothek für alle: " + m; }, types: {book: "Buch", film: "Film", yt: "YouTube", other: "anderes"}}
  };
  function lang() { var l = (document.documentElement.lang || "pt").slice(0, 2); return L[l] ? l : "pt"; }
  function T() { return L[lang()]; }
  function el(t, c, x) { var e = document.createElement(t); if (c) e.className = c; if (x !== undefined) e.textContent = x; return e; }
  function norm(s) { return String(s || "").normalize("NFKD").replace(/[̀-ͯ]/g, "").toLowerCase().replace(/ё/g, "е").replace(/[^a-z0-9а-я]+/g, " ").trim(); }
  function store(k, v) { try { if (v === undefined) return JSON.parse(localStorage.getItem(k) || "null"); if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, JSON.stringify(v)); } catch (e) { return null; } }
  function mine() { var m = store("biblioteca.mine"); return m && m.n && m.k ? m : null; }
  function track(n, p) { try { window.swTrack && window.swTrack(n, p || {}); } catch (e) {} }

  /* ---------- match.json: каталог Общей (ключи названий на всех языках) ---------- */
  var MJ = null, mjWait = [];
  function loadMatch(cb) {
    if (MJ) return cb(MJ); mjWait.push(cb); if (mjWait.length > 1) return;
    fetch("/biblioteca/match.json").then(function (r) { return r.json(); }).then(function (j) { MJ = j; })
      .catch(function () { MJ = {keys: {}, t: {}}; }).then(function () { var w = mjWait; mjWait = []; w.forEach(function (f) { f(MJ); }); });
  }
  function findId(title, author) {
    if (!MJ) return null; var k = MJ.keys || {};
    return k[norm(title)] || k[norm(String(title).replace(/\s*\(.*?\)\s*/g, " "))] || (author ? k[norm(author + " " + title)] : null) || null;
  }

  /* ---------- разбор списка ---------- */
  var SEC = [[/(книг|book|livro|libro|bücher|buch|литератур|reading)/i, "book"], [/(фильм|кино|сериал|film|movie|filme|película|pelicula|série|serie|séries|tv|мульт)/i, "film"], [/(youtube|ютуб|видео|video|podcast|подкаст|канал)/i, "yt"]];
  var FILMW = /(^|[^a-zа-яё])(фильм|сериал|кино|film|movie|series|série|serie|сезон|season|мультфильм|documentário|documentary)([^a-zа-яё]|$)/i;
  // похоже на имя человека: 2–4 слова, каждое с заглавной (или инициал), без цифр — «Марк Аврелий», «Stephen Pinker», «Ю. Н. Харари»
  var NAME = /^(?:[A-ZА-ЯЁ][a-zа-яё'’-]+|[A-ZА-ЯЁ]\.)(?:[ ,]+(?:[A-ZА-ЯЁ][a-zа-яё'’-]+|[A-ZА-ЯЁ]\.|de|da|von|van|ди|де)){1,4}$/;
  var QUOTE = /[«“"„]([^»”"“]{2,150})[»”"“]/;
  function cleanLine(s) {
    return String(s).replace(/\*\*|__|`|~~/g, "").replace(/^\s*(?:#{1,6}\s*)?(?:[-*•–—·▪●◦✓✔☑]|\d{1,3}[.)]|\[[ xX]\])\s*/, "")
      .replace(/^\s*(?:📚|📖|🎬|🎥|📺|▶️|✅)\s*/, "").replace(/\s+/g, " ").trim();
  }
  function parseLine(raw, sec) {
    var marked = /^\s*(?:[-*•–—·▪●◦✓✔☑]|\d{1,3}[.)]|\[[ xX]\])/.test(raw), s = cleanLine(raw);
    if (!s || s.length < 2) return null;
    // заголовок раздела: «Книги:», «## Фильмы», «Что посмотреть:»
    if (/:\s*$/.test(s) && s.length < 60 && !QUOTE.test(s)) { for (var i = 0; i < SEC.length; i++) if (SEC[i][0].test(s)) return {sec: SEC[i][1]}; return {sec: sec || "book", head: 1}; }
    if (/^#{1,6}\s/.test(raw) && s.length < 60) { for (var j = 0; j < SEC.length; j++) if (SEC[j][0].test(s)) return {sec: SEC[j][1]}; return null; }
    // болтовня ChatGPT вокруг списка — длинные предложения без маркера и без кавычек
    if (!marked && !QUOTE.test(s) && (s.length > 90 || /\?/.test(s) || (/[.!]$/.test(s) && s.split(" ").length > 6))) return null;
    var type = sec || "book", title = "", author = "", m;
    if (FILMW.test(s)) type = "film";
    if ((m = s.match(QUOTE))) {
      title = m[1].trim();
      var before = s.slice(0, m.index).replace(/[\s—–\-:,]+$/, "").trim(), after = s.slice(m.index + m[0].length).replace(/^[\s—–\-:,]+/, "").trim();
      author = before && before.length <= 60 ? before : (after && after.length <= 50 && !/[.!?]/.test(after) ? after.replace(/^(by|автор|de|von)\s+/i, "") : "");
    } else {
      var parts = s.split(/\s+[—–-]\s+|\s*:\s+(?=[A-ZА-ЯЁ])/), p0 = parts[0].trim(), p1 = (parts[1] || "").replace(/\s*\(\d{4}\)\s*$/, "").trim();
      title = p0;
      if (p1 && NAME.test(p0) && !NAME.test(p1) && p1.length <= 110) { title = p1; author = p0; }        // «Автор — Название»
      else if (p1 && p1.length <= 45 && p1.split(" ").length <= 5 && !/[.!?]$/.test(p1)) author = p1;   // «Название — Автор»
      var by = title.match(/^(.+?)\s+(?:by|von|de)\s+([A-Z][^,]{2,40})$/); if (by) { title = by[1]; author = by[2]; }
    }
    // скобки: год — убрать; «(фильм)» — тип; автор в скобках
    title = title.replace(/\s*\((\d{4})(?:[–-]\d{2,4})?\)\s*/g, " ").trim();
    var pm = title.match(/^(.+?)\s*\(([^)]{2,50})\)$/);
    if (pm) { if (FILMW.test(pm[2])) { type = "film"; title = pm[1].trim(); } else if (!author && !/\d/.test(pm[2])) { author = pm[2].trim(); title = pm[1].trim(); } }
    author = author.replace(/\s*\(\d{4}\)\s*/g, " ").replace(/[.;,]+$/, "").trim();
    title = title.replace(/^[«“"„]|[»”"“]$/g, "").replace(/[.;,]+$/, "").trim();
    if (!title || title.length < 2 || title.length > 110 || /https?:|www\./i.test(title)) return null;
    // «Автор — Название» без кавычек: если название похоже на имя, а «автор» — нет, ничего не меняем; сверка с каталогом решит ниже
    return {title: title, author: author, type: type};
  }
  function parse(text) {
    var out = [], seen = {}, sec = "";
    String(text || "").split(/\r?\n/).forEach(function (raw) {
      var r = parseLine(raw, sec); if (!r) return;
      if (r.sec) { sec = r.sec; return; }
      var id = findId(r.title, r.author) || (r.author ? findId(r.author, r.title) : null);
      if (id && !findId(r.title, r.author) && r.author) { var x = r.title; r.title = r.author; r.author = x; }   // перепутаны местами
      var t = MJ && id ? MJ.t[id] || {} : {};
      var item = {title: r.title, author: r.author, type: id && t.ty ? (t.ty === "book" ? "book" : t.ty === "yt" ? "yt" : "film") : r.type, id: id || ""};
      // в Общей — название как в каталоге на языке страницы, чтобы вещь сошлась на всех полках
      if (id) item.canon = t[lang()] || (lang() === "ru" ? t.ru : null) || t.orig || r.title;
      var key = norm(item.canon || item.title); if (!key || seen[key]) return; seen[key] = 1;
      out.push(item);
    });
    return out;
  }
  function apiTitle(it) { return it.canon || (it.author ? it.author + " — «" + it.title + "»" : it.title); }

  /* ---------- стиль ---------- */
  var CSS = ".bpH{margin:0 0 6px;font:700 19px/1.25 var(--head,Georgia,serif)}.bpSub{margin:0 0 10px;color:var(--ink-soft,#7a5f54);font-size:15px}"
    + ".bpTa{width:100%;min-height:150px;border:1px solid var(--line,rgba(158,59,50,.18));border-radius:12px;padding:11px 13px;font:15px/1.5 var(--body,system-ui);background:var(--bg,#fbf6f0);color:var(--ink,#2b1a14);resize:vertical}"
    + ".bpB{display:inline-block;border:0;border-radius:14px;background:var(--accent,#9e3b32);color:var(--accent-ink,#fff);padding:13px 20px;font:800 16px/1.2 var(--body,system-ui);cursor:pointer;margin:10px 0 0;text-decoration:none}.bpB[disabled]{opacity:.5}"
    + ".bpB.gh{background:transparent;color:var(--accent,#9e3b32);border:1.5px solid var(--accent,#9e3b32)}.bpFull{display:block;width:100%;text-align:center}"
    + ".bpL{list-style:none;margin:10px 0 0;padding:0;max-height:420px;overflow:auto;border-top:1px solid var(--line,rgba(158,59,50,.18))}"
    + ".bpL li{display:flex;gap:10px;align-items:flex-start;padding:9px 2px;border-bottom:1px solid var(--line,rgba(158,59,50,.18))}.bpL input{width:20px;height:20px;margin:2px 0 0;flex:none;accent-color:var(--accent,#9e3b32)}"
    + ".bpT{flex:1;min-width:0}.bpT b{display:block;font-weight:700;line-height:1.3}.bpT small{color:var(--ink-soft,#7a5f54);font-size:13px}"
    + ".bpTy{flex:none;border:1px solid var(--line,rgba(158,59,50,.18));background:transparent;color:var(--ink-soft,#7a5f54);border-radius:999px;padding:4px 9px;font:600 12px/1 var(--body,system-ui);cursor:pointer}"
    + ".bpTag{display:block;margin-top:3px;font:700 12px/1.2 var(--body,system-ui);color:var(--accent,#9e3b32)}.bpTag.in{color:var(--ink-soft,#7a5f54)}"
    + ".bpD{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0 0}.bpD button{border:1.5px solid var(--line,rgba(158,59,50,.18));background:transparent;color:var(--ink,#2b1a14);border-radius:999px;padding:8px 14px;font:600 14px/1 var(--body,system-ui);cursor:pointer}"
    + ".bpD button[aria-pressed=true]{background:var(--accent,#9e3b32);border-color:var(--accent,#9e3b32);color:var(--accent-ink,#fff)}"
    + ".bpMsg{margin:10px 0 0;font-size:15px}.bpOk{background:rgba(46,125,79,.1);border-radius:12px;padding:12px 14px;margin:12px 0 0;font-size:15px;line-height:1.5}.bpOk b{display:block;font-size:17px;margin-bottom:4px}"
    + ".bpCo{display:inline-block;margin:6px 0 0;font:700 14px/1.3 var(--body,system-ui);color:#2e7d4f}"
    + ".bpModal{position:fixed;inset:0;background:rgba(28,18,16,.45);z-index:60;display:flex;align-items:flex-end;justify-content:center}.bpCard{background:var(--surface,#fff);color:var(--ink,#2b1a14);width:100%;max-width:560px;max-height:92vh;overflow:auto;border-radius:20px 20px 0 0;padding:18px 18px 26px}"
    + ".bpX{float:right;border:0;background:transparent;font:400 28px/1 system-ui;color:var(--ink-soft,#7a5f54);cursor:pointer}@media(min-width:700px){.bpModal{align-items:center}.bpCard{border-radius:20px}}";
  function css() { if (document.getElementById("bpCss")) return; var s = el("style"); s.id = "bpCss"; s.textContent = CSS; document.head.appendChild(s); }

  /* ---------- окно «Вставить списком» ---------- */
  // o: {n,k} — своя полка; onDone(shelf) — обновить страницу; text — заранее вставленный текст (из очереди)
  function box(host, o) {
    o = o || {}; css(); var t = T(); host.innerHTML = "";
    var ta = el("textarea", "bpTa"); ta.placeholder = t.ph; ta.setAttribute("aria-label", t.h); if (o.text) ta.value = o.text;
    var go = el("button", "bpB", t.parse), res = el("div"), msg = el("p", "bpMsg", "");
    host.appendChild(el("p", "bpSub", t.sub)); host.appendChild(ta); host.appendChild(go); host.appendChild(msg); host.appendChild(res);
    function show(items) {
      res.innerHTML = ""; msg.textContent = "";
      if (!items.length) { msg.textContent = t.none; return; }
      track("biblioteca_paste_parse", {n: items.length, inlib: items.filter(function (x) { return x.id; }).length});
      var on = items.map(function () { return true; }), st = "done";
      res.appendChild(el("p", "bpH", t.found(items.length)));
      var ul = el("ul", "bpL");
      items.forEach(function (it, i) {
        var li = el("li"), cb = el("input"); cb.type = "checkbox"; cb.checked = true;
        cb.addEventListener("change", function () { on[i] = cb.checked; upd(); });
        var tx = el("div", "bpT"); tx.appendChild(el("b", "", it.canon || it.title));
        if (it.author) tx.appendChild(el("small", "", it.author));
        tx.appendChild(el("span", "bpTag" + (it.id ? " in" : ""), it.id ? t.inLib : t.fresh));
        var ty = el("button", "bpTy", t.types[it.type] || t.types.other);
        ty.addEventListener("click", function () { var o2 = ["book", "film", "yt", "other"]; it.type = o2[(o2.indexOf(it.type) + 1) % 4]; ty.textContent = t.types[it.type]; });
        li.appendChild(cb); li.appendChild(tx); li.appendChild(ty); ul.appendChild(li);
      });
      res.appendChild(ul);
      var d = el("div", "bpD"), b1 = el("button", "", t.done_), b2 = el("button", "", t.want);
      function seg() { b1.setAttribute("aria-pressed", st === "done"); b2.setAttribute("aria-pressed", st === "want"); }
      b1.addEventListener("click", function () { st = "done"; seg(); }); b2.addEventListener("click", function () { st = "want"; seg(); }); seg();
      res.appendChild(el("p", "bpSub", t.dest)); d.appendChild(b1); d.appendChild(b2); res.appendChild(d);
      var add = el("button", "bpB bpFull"), out = el("div");
      function upd() { var c = on.filter(Boolean).length; add.textContent = t.add(c); add.disabled = !c; }
      upd(); res.appendChild(add); res.appendChild(out);
      add.addEventListener("click", function () {
        var pick = items.filter(function (_, i) { return on[i]; });
        var m = o.n && o.k ? o : mine();
        if (!m) {   // своей полки нет — список ждёт, сначала мастер
          store(QK, {text: ta.value, at: Date.now()}); track("biblioteca_paste_need_shelf", {n: pick.length});
          out.innerHTML = ""; out.appendChild(el("p", "bpMsg", t.need));
          var g = el("button", "bpB bpFull", t.needGo);
          g.addEventListener("click", function () { close(); if (window.bibQuick) bibQuick.open({from: "paste", picks: pick.slice(0, 5).map(function (x) { return {title: apiTitle(x), type: x.type, k: x.id || ""}; })}); });
          out.appendChild(g); return;
        }
        add.disabled = true;
        var body = JSON.stringify({n: m.n, k: m.k, st: st, items: pick.map(function (x) { return {title: apiTitle(x), type: x.type}; })});
        fetch(API + "/api/bulk", {method: "POST", headers: {"Content-Type": "application/json"}, body: body}).then(function (r) { return r.json(); }).then(function (j) {
          if (!j.ok) { add.disabled = false; out.innerHTML = ""; out.appendChild(el("p", "bpMsg", t.err)); return; }
          store(QK, null);
          var fresh = pick.filter(function (x) { return !x.id; }).length;
          track("biblioteca_paste_add", {added: j.added, dup: j.dup, fresh: fresh, st: st});
          res.innerHTML = ""; ta.value = "";
          var ok = el("div", "bpOk"); ok.appendChild(el("b", "", t.ok(j.added)));
          if (fresh && j.added) ok.appendChild(el("span", "", t.gift(Math.min(fresh, j.added))));
          if (j.dup) ok.appendChild(el("p", "bpMsg", t.dup(j.dup)));
          if (j.full) ok.appendChild(el("p", "bpMsg", t.full));
          res.appendChild(ok);
          if (o.onDone && j.shelf) setTimeout(function () { o.onDone(j.shelf); }, 2600);
        }).catch(function () { add.disabled = false; out.innerHTML = ""; out.appendChild(el("p", "bpMsg", t.err)); });
      });
    }
    go.addEventListener("click", function () { go.disabled = true; loadMatch(function () { go.disabled = false; show(parse(ta.value)); }); });
    if (o.text) loadMatch(function () { show(parse(ta.value)); });
    loadMatch(function () {});
  }
  // кнопка для Общей и полки Игоря: своя полка есть → окно со списком сразу в неё; нет → окно, список ждёт мастера
  var modal = null;
  function close() { if (modal && modal.parentNode) modal.parentNode.removeChild(modal); modal = null; }
  function openModal(o) {
    css(); close(); var t = T();
    modal = el("div", "bpModal"); var c = el("div", "bpCard"), x = el("button", "bpX", "×"); x.setAttribute("aria-label", "×");
    x.addEventListener("click", close); modal.addEventListener("click", function (e) { if (e.target === modal) close(); });
    c.appendChild(x); c.appendChild(el("h3", "bpH", t.h)); var h = el("div"); c.appendChild(h); modal.appendChild(c); document.body.appendChild(modal);
    var m = mine(); box(h, Object.assign({}, o || {}, m ? {n: m.n, k: m.k, onDone: function () {}} : {}));
    track("biblioteca_paste_open", {own: m ? 1 : 0, from: (o && o.from) || ""});
  }
  function button(host, o) {
    if (!host) return; css(); var b = el("button", "bpB gh", T().btn);
    b.addEventListener("click", function () { openModal(o); }); host.appendChild(b); return b;
  }
  // вклад участника в Общую: сколько его вещей не было в каталоге
  function contrib(items, cb, who) {
    loadMatch(function () { cb((items || []).filter(function (it) {
      var id = findId(it.title) || findId(String(it.title).replace(/^.*?[«“"]|[»”"].*$/g, ""));
      return !id || (who && MJ.t[id] && MJ.t[id].by === who);   // ещё не в Общей (появится за 15 мин) или уже в Общей с подписью «принёс(ла)»
    }).length); });
  }
  function pending() { var q = store(QK); return q && q.text && Date.now() - (q.at || 0) < 7 * 864e5 ? q : null; }
  window.bibPaste = {box: box, button: button, open: openModal, parse: parse, contrib: contrib, pending: pending, label: function (k) { return T()[k]; }};
})();
