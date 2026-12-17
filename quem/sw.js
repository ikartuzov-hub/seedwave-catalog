/* nTq · Tenho quem! — офлайн-кэш: страницы, движок, словари, фразы. Собирается из _src/sw.tpl.js (версия = время сборки).
   Сеть первой (данные свежие), при отсутствии сети — из кэша. Шрифты Google — из кэша, если уже загружались. */
const V = 'quem-202612171735';
const SHELL = ["./", "./app/app.css", "./app/app.js", "./app/cliente/", "./app/cliente/de/", "./app/cliente/en/", "./app/cliente/es/", "./app/cliente/ru/", "./app/mestre/", "./data/demo-agenda.json", "./data/masters.json", "./data/phrases-mestre.json", "./data/phrases.json", "./de/", "./en/", "./engine.css", "./engine.js", "./es/", "./lite/", "./lite/de/", "./lite/en/", "./lite/es/", "./lite/ru/", "./mestre/", "./mestre/ficha/", "./quem-icon.svg", "./ru/", "./ui.de.json", "./ui.en.json", "./ui.es.json", "./ui.pt.json", "./ui.ru.json"];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(V).then(c => Promise.all(SHELL.map(u => c.add(new Request(u, { cache: 'reload' })).catch(() => null)))).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('quem-') && k !== V).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const r = e.request;
  if (r.method !== 'GET') return;
  const u = new URL(r.url);
  const font = /fonts\.(googleapis|gstatic)\.com$/.test(u.hostname);
  if (u.origin !== location.origin && !font) return;
  if (u.origin === location.origin && !u.pathname.startsWith(new URL('./', location.href).pathname)) return;
  if (font) {
    e.respondWith(caches.match(r).then(hit => hit || fetch(r).then(res => { const cp = res.clone(); caches.open(V).then(c => c.put(r, cp)); return res; })));
    return;
  }
  e.respondWith(fetch(r).then(res => {
    if (res.ok) { const cp = res.clone(); caches.open(V).then(c => c.put(r, cp)); }
    return res;
  }).catch(() => caches.match(r, { ignoreSearch: true }).then(hit => hit || (r.mode === 'navigate' ? caches.match('./') : Response.error()))));
});
