#!/usr/bin/env python3
"""seedwave.pt/futuro — фирменный хук Игоря: ролик с островом → три клика (идея → Аватар → Хаб) (решение Игоря 29.12.2026).
Шаг 1 из трёх; шаг 2 «Лестница» и шаг 3 «Ведёт Аватар» — в Досье Аватара. Сделано из ideia/_src/build.py.
Запуск из корня репозитория: python3 futuro/_src/build.py
Сменить ролик: заменить futuro-{язык}.mp4 и poster-{язык}.jpg, поднять V."""
import html, json, pathlib
from urllib.parse import quote
R = pathlib.Path(__file__).resolve().parents[1]; REPO = R.parent; V = "20261229a"
L = ["pt", "en", "ru", "es", "de"]; LOC = dict(pt="pt_PT", en="en_GB", ru="ru_RU", es="es_ES", de="de_DE")
VID = dict(pt="pt", en="en", ru="ru", es="es", de="en")
B = "https://seedwave.pt/futuro/"; url = lambda l: B if l == "pt" else f"{B}{l}/"
come = lambda l: "https://seedwave.pt/comeco/" + ("" if l == "pt" else l + "/")
pain = lambda l: "https://painel.seedwave.pt/" + ("" if l == "pt" else l + "/")
estante = lambda l: "https://seedwave.pt/biblioteca/igor/" + ("" if l == "pt" else l + "/")
T = {
"pt": dict(t="Viver muito. Pensar com clareza.", d="Um filme de 16 segundos: a Madeira, cérebro saudável, um Avatar ao lado e a ligação entre o cérebro e a IA sem gadgets.", h="Viver muito. Pensar com clareza.", q="Começamos na Madeira.",
  lead="O Igor Kartuzov escreve e constrói um futuro em que a IA acelera o pensamento humano. Começou pela Madeira e por si próprio. Três passos para ver como.", hint="Três passos. Comece pelo primeiro.",
  a=("A ideia: dez vezes mais cérebro", "Primeiro um cérebro saudável, depois a ligação à IA. Com um comentário do Claude. 2 minutos."), b=("Falar com o Avatar do Igor", "A cópia digital já trabalha: responde logo, na sua língua."), c=("O que já está construído", "Hub SeedWave: guias e serviços para quem vive e trabalha na ilha."),
  ph="Onde estamos", p1=("Funciona", "o Avatar, a Biblioteca, o Hub com guias, serviços e o Painel de apoios."), p2=("Em construção", "a cópia digital de uma pessoa, verificada por ela própria; os Contos e o Livro sobre o futuro da ilha."), p3=("Horizonte", "a ligação entre o cérebro e a IA sem cirurgia e sem gadgets; um dia, a continuação da pessoa na sua cópia digital. É um horizonte, não uma promessa."),
  ih="Vê aqui o seu lugar?", ip="Escreva. Responde o Avatar (IA); o Igor entra na conversa quando é preciso.", iw="Olá! Vi a página sobre neurotecnologia na Madeira. Gostava de falar sobre: ",
  snd="Com som", sh="Reencaminhar", sht="Viver muito. Pensar com clareza. Começamos na Madeira.", cp="Link copiado", ai="Animação criada com IA."),
"en": dict(t="Live long. Think clearly.", d="A 16-second film: Madeira, a healthy brain, an Avatar by your side and a link between brain and AI with no gadgets.", h="Live long. Think clearly.", q="We start in Madeira.",
  lead="Igor Kartuzov writes and builds a future where AI speeds up human thought. He started with Madeira and with himself. Three steps to see how.", hint="Three steps. Start with the first.",
  a=("The idea: ten times more brain", "A healthy brain first, then the link to AI. With a comment by Claude. 2 minutes."), b=("Talk to Igor’s Avatar", "The digital copy is already at work: it answers right away, in your language."), c=("What is already built", "SeedWave Hub: guides and services for people who live and work on the island."),
  ph="Where we are", p1=("Working", "the Avatar, the Library, the Hub with guides, services and the grants board."), p2=("Being built", "a digital copy of a person, checked by that person; the Stories and the Book about the island’s future."), p3=("Horizon", "a link between brain and AI with no surgery and no gadgets; one day, a person continuing in their digital copy. It is a horizon, not a promise."),
  ih="See your place here?", ip="Write to us. The Avatar (AI) answers; Igor joins the conversation when needed.", iw="Hello! I saw the page about neurotech in Madeira. I would like to discuss: ",
  snd="Sound on", sh="Forward", sht="Live long. Think clearly. We start in Madeira.", cp="Link copied", ai="Animation made with AI."),
"ru": dict(t="Жить долго. Мыслить ясно.", d="Ролик на 16 секунд: Мадейра, здоровый мозг, Аватар рядом и связь мозга с ИИ без гаджетов.", h="Жить долго. Мыслить ясно.", q="Начинаем с Мадейры.",
  lead="Игорь Картузов пишет и строит будущее, в котором ИИ ускоряет мысль человека. Начал с Мадейры и с себя. Три шага, чтобы увидеть, как.", hint="Три шага. Начните с первого.",
  a=("Идея: в десять раз больше мозга", "Сначала здоровый мозг, потом связь с ИИ. С комментарием Claude. 2 минуты."), b=("Поговорить с Аватаром Игоря", "Цифровая копия уже в работе: отвечает сразу, на вашем языке."), c=("Что уже построено", "Хаб SeedWave: гиды и сервисы для тех, кто живёт и работает на острове."),
  ph="Где мы сейчас", p1=("Работает", "Аватар, Библиотека, Хаб с гидами, сервисами и Табло субсидий."), p2=("Строим", "цифровую копию человека, которую он сам проверил; Рассказы и Книгу о будущем острова."), p3=("Горизонт", "связь мозга и ИИ без операции и без гаджетов; однажды — продолжение человека в его цифровой копии. Это горизонт, а не обещание."),
  ih="Видите здесь своё место?", ip="Напишите. Отвечает Аватар (ИИ); Игорь подключается к разговору, когда нужно.", iw="Здравствуйте! Посмотрел страницу о нейротехе на Мадейре. Хочу обсудить: ",
  snd="Со звуком", sh="Переслать", sht="Жить долго. Мыслить ясно. Начинаем с Мадейры.", cp="Ссылка скопирована", ai="Анимация создана с ИИ."),
"es": dict(t="Vivir mucho. Pensar con claridad.", d="Un vídeo de 16 segundos: Madeira, cerebro sano, un Avatar a tu lado y la conexión entre el cerebro y la IA sin gadgets.", h="Vivir mucho. Pensar con claridad.", q="Empezamos en Madeira.",
  lead="Igor Kartuzov escribe y construye un futuro en el que la IA acelera el pensamiento humano. Empezó por Madeira y por sí mismo. Tres pasos para ver cómo.", hint="Tres pasos. Empieza por el primero.",
  a=("La idea: diez veces más cerebro", "Primero un cerebro sano, después la conexión con la IA. Con un comentario de Claude. 2 minutos."), b=("Hablar con el Avatar de Igor", "La copia digital ya trabaja: responde al momento, en tu idioma."), c=("Lo que ya está construido", "Hub SeedWave: guías y servicios para quien vive y trabaja en la isla."),
  ph="Dónde estamos", p1=("Funciona", "el Avatar, la Biblioteca, el Hub con guías, servicios y el Panel de ayudas."), p2=("En construcción", "la copia digital de una persona, verificada por ella misma; los Relatos y el Libro sobre el futuro de la isla."), p3=("Horizonte", "la conexión entre el cerebro y la IA sin cirugía y sin gadgets; algún día, la continuación de la persona en su copia digital. Es un horizonte, no una promesa."),
  ih="¿Ves aquí tu lugar?", ip="Escríbenos. Responde el Avatar (IA); Igor entra en la conversación cuando hace falta.", iw="¡Hola! He visto la página sobre neurotecnología en Madeira. Me gustaría hablar de: ",
  snd="Con sonido", sh="Reenviar", sht="Vivir mucho. Pensar con claridad. Empezamos en Madeira.", cp="Enlace copiado", ai="Animación creada con IA."),
"de": dict(t="Lange leben. Klar denken.", d="Ein Film von 16 Sekunden: Madeira, ein gesundes Gehirn, ein Avatar an der Seite und die Verbindung von Gehirn und KI ohne Gadgets.", h="Lange leben. Klar denken.", q="Wir beginnen auf Madeira.",
  lead="Igor Kartuzov schreibt und baut an einer Zukunft, in der KI das menschliche Denken beschleunigt. Begonnen hat er mit Madeira und mit sich selbst. Drei Schritte zeigen, wie.", hint="Drei Schritte. Beginnen Sie mit dem ersten.",
  a=("Die Idee: zehnmal mehr Gehirn", "Zuerst ein gesundes Gehirn, dann die Verbindung zur KI. Mit einem Kommentar von Claude. 2 Minuten."), b=("Mit Igors Avatar sprechen", "Die digitale Kopie arbeitet schon: Sie antwortet sofort, in Ihrer Sprache."), c=("Was schon gebaut ist", "SeedWave Hub: Guides und Services für alle, die auf der Insel leben und arbeiten."),
  ph="Wo wir stehen", p1=("Läuft", "der Avatar, die Bibliothek, der Hub mit Guides, Services und der Fördertafel."), p2=("Im Bau", "die digitale Kopie eines Menschen, von ihm selbst geprüft; die Erzählungen und das Buch über die Zukunft der Insel."), p3=("Horizont", "die Verbindung von Gehirn und KI ohne Operation und ohne Gadgets; eines Tages das Weiterleben eines Menschen in seiner digitalen Kopie. Das ist ein Horizont, kein Versprechen."),
  ih="Sehen Sie hier Ihren Platz?", ip="Schreiben Sie uns. Es antwortet der Avatar (KI); Igor kommt ins Gespräch, wenn es nötig ist.", iw="Hallo! Ich habe die Seite über Neurotech auf Madeira gesehen. Ich möchte sprechen über: ",
  snd="Mit Ton", sh="Weiterleiten", sht="Lange leben. Klar denken. Wir beginnen auf Madeira.", cp="Link kopiert", ai="Animation mit KI erstellt."),
}
hubu = lambda l: "https://seedwave.pt/hub/?lang=" + l
WA, TG = '351923106494', 'SeedWaveMadeira'
CSS = """:root{--bg:#fdf6ea;--ink:#0d2a3f;--ink-soft:#4d6472;--line:#e3dccb;--accent:#0b5a63;--surface:#fff;--glow:#f2a93b;--chip-on:#e4f1f0}
[data-theme=dark]{--bg:#071427;--ink:#eaf2f6;--ink-soft:#a9bcc8;--line:#21384f;--accent:#7fd0cc;--surface:#0f2338;--glow:#ffd27a;--chip-on:#153249}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.5 Manrope,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
.wrap{max-width:620px;margin:0 auto;padding:0 16px}a{color:inherit}button{font:inherit;color:inherit;cursor:pointer}
.top{display:flex;align-items:center;justify-content:space-between;padding:12px 0;position:relative}.brand{display:flex;gap:10px;align-items:center;font-weight:800;text-decoration:none}
.tools{display:flex;gap:8px}.rb{width:40px;height:40px;border-radius:50%;border:1px solid var(--line);background:transparent;font-size:13px;font-weight:700}
.menu{position:absolute;right:48px;top:56px;background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:6px;display:none;z-index:5;box-shadow:0 10px 30px rgba(0,0,0,.18)}.menu.open{display:block}
.menu a{display:block;padding:9px 18px;border-radius:9px;text-decoration:none;font-weight:700}.menu a[aria-current]{background:var(--chip-on);color:var(--accent)}
.film{position:relative;border-radius:20px;overflow:hidden;background:#071427;box-shadow:0 18px 40px -22px rgba(7,20,39,.6)}.film video{display:block;width:100%;aspect-ratio:1/1}
.snd{position:absolute;right:12px;bottom:12px;border:0;border-radius:999px;background:rgba(7,20,39,.78);color:#fff;font-weight:700;font-size:15px;padding:11px 16px}.snd[hidden]{display:none}
h1{font-size:clamp(28px,7.4vw,40px);line-height:1.1;letter-spacing:-.02em;font-weight:800;margin:24px 0 4px}h1 span{display:block;color:var(--accent)}.hint{margin:0 0 14px;color:var(--ink-soft)}
.lights{list-style:none;margin:0;padding:0;position:relative;display:grid;gap:12px}.lights:before{content:"";position:absolute;left:31px;top:42px;bottom:42px;width:2px;background:linear-gradient(var(--glow),transparent 120%);opacity:.55}
.l{display:grid;grid-template-columns:32px 1fr 18px;gap:14px;align-items:center;min-height:84px;padding:14px 16px;border:1px solid var(--line);border-radius:18px;background:var(--surface);text-decoration:none;position:relative;transition:border-color .2s,transform .2s}
.l:hover,.l:focus-visible{border-color:var(--glow);transform:translateY(-1px);outline:none}.l b{display:block;font-size:18px;line-height:1.25}.l small{display:block;color:var(--ink-soft);font-size:15px;line-height:1.4;margin-top:3px}.ar{color:var(--accent);font-weight:800}
.dot{width:14px;height:14px;border-radius:50%;margin:0 auto;background:var(--line);position:relative;z-index:1;transition:.35s}.l:hover .dot,.l:focus-visible .dot,.l.on .dot{background:#fff3cf;box-shadow:0 0 0 4px var(--glow),0 0 22px 9px color-mix(in srgb,var(--glow) 55%,transparent)}
.l.next .dot{background:var(--glow);animation:br 2.2s ease-in-out infinite}@keyframes br{50%{box-shadow:0 0 0 3px color-mix(in srgb,var(--glow) 40%,transparent),0 0 18px 7px color-mix(in srgb,var(--glow) 45%,transparent)}}
.idea{margin:22px 0 22px;padding:18px 16px 16px;border-radius:20px;border:1.5px solid var(--glow);background:var(--surface)}.idea h2{display:flex;gap:12px;align-items:center;margin:0;font-size:22px;line-height:1.2}.idea h2 img{border-radius:50%}.idea p{margin:10px 0 14px;color:var(--ink-soft);font-size:16px}
.ch{display:flex;flex-wrap:wrap;gap:9px}.ch a{padding:11px 15px;border-radius:999px;background:var(--accent);color:var(--bg);font-weight:700;font-size:16px;text-decoration:none}.ch a:last-child{background:transparent;color:var(--accent);box-shadow:inset 0 0 0 1.5px var(--accent)}
.ms{display:flex;flex-wrap:wrap;gap:4px 22px;align-items:center;margin-top:4px;font-size:15px;color:var(--ink-soft)}.ms span{flex-basis:100%}.ms a{font-weight:800;color:var(--accent);padding:9px 0;text-underline-offset:4px}
.lead{margin:8px 0 18px;font-size:18px}.path{margin:22px 0 0;padding:16px;border-radius:18px;background:var(--chip-on)}.path h2{margin:0 0 8px;font-size:19px}.path p{margin:6px 0 0;font-size:16px}.path b{color:var(--accent)}
.web{margin:16px 0 0;padding:13px 16px;border-radius:14px;background:var(--chip-on)}.web a{font-weight:800;color:var(--accent);white-space:nowrap}
.two{display:grid;gap:10px;margin:26px 0 0}.big{display:block;width:100%;text-align:center;border:0;border-radius:14px;background:var(--accent);color:var(--bg);font-weight:800;padding:15px 18px}
.av{display:grid;grid-template-columns:44px 1fr 18px;gap:12px;align-items:center;padding:12px 14px;border:1px solid var(--line);border-radius:16px;text-decoration:none}.av img{border-radius:50%;display:block}.av small{display:block;color:var(--ink-soft);font-size:15px}
.ai{font-size:14px;color:var(--ink-soft);margin:18px 0 0;text-align:center}
footer{text-align:center;padding:26px 0 64px;font-size:15px;color:var(--ink-soft)}footer a{display:inline-block;padding:8px 3px;text-decoration:underline;text-decoration-color:var(--accent);text-underline-offset:4px}.fl{display:block;white-space:nowrap}.fy{display:block;font-size:12px}.entity-card{margin:10px auto 0;max-width:640px;font-size:13px;line-height:1.45;opacity:.85}
.toast{position:fixed;left:50%;bottom:24px;transform:translate(-50%,20px);background:var(--ink);color:var(--bg);padding:11px 18px;border-radius:12px;font-weight:700;opacity:0;pointer-events:none;transition:.25s}.toast.on{opacity:1;transform:translate(-50%,0)}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}"""
JS = """(function(){var $=function(s){return document.querySelector(s)},K='futuro.',q=new URLSearchParams(location.search),D=document.documentElement;
function get(k){try{return localStorage.getItem(K+k)}catch(e){return null}}function set(k,v){try{localStorage.setItem(K+k,v)}catch(e){}}function tr(n,p){try{window.swTrack&&swTrack(n,p||{})}catch(e){}}
function th(){$('#themeBtn').textContent=D.dataset.theme==='dark'?'☀':'☾'}th();$('#themeBtn').onclick=function(){D.dataset.theme=D.dataset.theme==='dark'?'light':'dark';set('theme',D.dataset.theme);th()};
$('#langBtn').onclick=function(e){e.stopPropagation();var o=$('#langMenu').classList.toggle('open');this.setAttribute('aria-expanded',o)};document.addEventListener('click',function(){$('#langMenu').classList.remove('open')});
document.querySelectorAll('#langMenu a').forEach(function(a){a.addEventListener('click',function(){set('lang',a.hreflang);a.href=a.getAttribute('href').split('?')[0]+location.search})});
var from=q.get('utm_source')||'';document.querySelectorAll('[data-door]').forEach(function(a){try{var u=new URL(a.href);if(from)u.searchParams.set('utm_content',from.slice(0,40));a.href=u}catch(e){}});
var v=$('#film'),s=$('#snd'),seen=0;if(!matchMedia('(prefers-reduced-motion: reduce)').matches){v.muted=true;var p=v.play();p&&p.catch(function(){})}else v.controls=true;
s.onclick=function(){v.muted=false;v.currentTime=0;v.controls=true;v.play();s.hidden=true;tr('futuro_sound',{from:from})};
v.addEventListener('timeupdate',function(){if(!seen&&v.currentTime>14){seen=1;tr('futuro_watched',{from:from})}});
var ls=[].slice.call(document.querySelectorAll('.l')),on=(get('on')||'').split(',').filter(Boolean);
function paint(){var n=0;ls.forEach(function(a){var i=on.indexOf(a.dataset.door)>=0;a.classList.toggle('on',i);a.classList.toggle('next',!i&&!n&&(n=1)===1)})}paint();
ls.forEach(function(a){a.addEventListener('click',function(){if(on.indexOf(a.dataset.door)<0)on.push(a.dataset.door);set('on',on.join(','));paint();tr('futuro_door',{door:a.dataset.door,from:from})})});
addEventListener('pageshow',function(){on=(get('on')||'').split(',').filter(Boolean);paint()});
document.querySelectorAll('[data-idea]').forEach(function(a){a.addEventListener('click',function(){tr('futuro_idea',{topic:a.dataset.idea,from:from})})});
$('#share').onclick=function(){var u=D.dataset.url+'?utm_source=share&utm_medium=friend',t=this.dataset.t;tr('futuro_share',{from:from});if(navigator.share){navigator.share({title:document.title,text:t,url:u}).catch(function(){})}else{navigator.clipboard.writeText(t+' '+u).then(function(){var x=$('#toast');x.classList.add('on');setTimeout(function(){x.classList.remove('on')},1800)})}};
$('#year').textContent=new Date().getFullYear()})();"""
REDIR = """<script>(()=>{try{var L=["en","ru","es","de"],n=navigator,q=new URLSearchParams(location.search);if(n.webdriver||/bot|crawl|spider|slurp|preview|facebookexternalhit|whatsapp|telegram|linkedin|lighthouse/i.test(n.userAgent||""))return;var ql=q.get("lang");if(ql==="pt"||(document.referrer||"").indexOf(location.host+"/futuro")>=0)return;var s=null;try{s=localStorage.getItem("futuro.lang")}catch(_){}var w=L.indexOf(ql)>=0?ql:s||((n.languages||[n.language||"pt"]).map(x=>String(x).slice(0,2).toLowerCase()).filter(x=>x==="pt"||L.indexOf(x)>=0)[0]);if(L.indexOf(w)>=0){q.delete("lang");var z=q.toString();location.replace("/futuro/"+w+"/"+(z?"?"+z:"")+location.hash)}}catch(e){}})();</script>"""
e = lambda s: html.escape(s, quote=True)
for l in L:
    t = T[l]; v = VID[l]; ent = json.loads((REPO / "hub" / f"ui.{l}.json").read_text("utf-8"))["entity"]
    utm = "utm_source=futuro&amp;utm_medium=door"
    door = lambda k, href, x, ic="": f'<li><a class="l" data-door="{k}" href="{href}"><span class="dot" aria-hidden="true"></span><span><b>{ic}{e(x[0])}</b><small>{e(x[1])}</small></span><span class="ar" aria-hidden="true">→</span></a></li>'
    alt = "\n".join(f'<link rel="alternate" hreflang="{x}" href="{url(x)}">' for x in L) + f'\n<link rel="alternate" hreflang="x-default" href="{B}">'
    menu = "".join(f'<a href="{url(x).replace("https://seedwave.pt","")}" hreflang="{x}"{" aria-current=true" if x == l else ""}>{x.upper()}</a>' for x in L)
    ld = json.dumps({"@context": "https://schema.org", "@type": "VideoObject", "name": t["t"], "description": t["d"], "inLanguage": v, "uploadDate": "2026-12-29T10:30:00+00:00", "duration": "PT16S", "thumbnailUrl": f"{B}og-{l}.jpg", "contentUrl": f"{B}futuro-{v}.mp4", "author": {"@type": "Person", "name": "Igor Kartuzov", "url": "https://www.linkedin.com/in/igor-kartuzov/"}}, ensure_ascii=False)
    page = f"""<!doctype html>
<html lang="{l}" data-theme="light" data-url="{url(l)}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
{REDIR if l == "pt" else ""}
<title>{e(t["t"])} · SeedWave</title>
<meta name="description" content="{e(t["d"])}">
<link rel="canonical" href="{url(l)}">
{alt}
<link rel="icon" type="image/svg+xml" href="/hub/icon.svg">
<meta name="theme-color" content="#071427">
<meta property="og:site_name" content="SeedWave"><meta property="og:type" content="website"><meta property="og:title" content="{e(t["t"])}"><meta property="og:description" content="{e(t["d"])}">
<meta property="og:url" content="{url(l)}"><meta property="og:locale" content="{LOC[l]}"><meta property="og:image" content="{B}og-{l}.jpg?v={V}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{e(t["t"])}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;700;800&amp;display=swap" rel="stylesheet">
<script>try{{document.documentElement.dataset.theme=new URLSearchParams(location.search).get('theme')||localStorage.getItem('futuro.theme')||(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light')}}catch(e){{}}</script>
<style>{CSS}</style>
<script type="application/ld+json">{ld}</script>
</head>
<body><div class="wrap">
<header class="top"><a class="brand" href="https://seedwave.pt/hub/?lang={l}"><img src="/hub/icon.svg" alt="" width="36" height="36"><span>SeedWave</span></a>
<div class="tools"><button class="rb" id="langBtn" type="button" aria-haspopup="true" aria-expanded="false">{l.upper()}</button><button class="rb" id="themeBtn" type="button" aria-label="theme">☾</button><nav class="menu" id="langMenu">{menu}</nav></div></header>
<main>
<div class="film"><video id="film" playsinline muted preload="auto" poster="/futuro/poster-{v}.jpg?v={V}" src="/futuro/futuro-{v}.mp4?v={V}"></video><button class="snd" id="snd" type="button">🔊 {e(t["snd"])}</button></div>
<h1>{e(t["h"])}<span>{e(t["q"])}</span></h1>
<p class="lead">{e(t["lead"])}</p>
<ul class="lights">
{door("ideia", estante(l) + "?" + (("lang=pt&amp;") if l == "pt" else "") + utm + "#ideia", t["a"], "🧠 ")}
{door("avatar", f"https://seedwave.pt/avatar/{l}/?room=hub&amp;{utm}", t["b"])}
{door("hub", hubu(l) + "&amp;" + utm, t["c"])}
</ul>
<section class="path"><h2>{e(t["ph"])}</h2>
<p><b>{e(t["p1"][0])}:</b> {e(t["p1"][1])}</p><p><b>{e(t["p2"][0])}:</b> {e(t["p2"][1])}</p><p><b>🧠 {e(t["p3"][0])}:</b> {e(t["p3"][1])}</p></section>
<section class="idea"><h2><img src="/nav/avatar-face.jpg" alt="" width="44" height="44">{e(t["ih"])}</h2><p>{e(t["ip"])}</p>
<div class="ms"><a data-idea="whatsapp" href="https://wa.me/{WA}?text={quote(t["iw"])}" target="_blank" rel="noopener">WhatsApp</a><a data-idea="telegram" href="https://t.me/{TG}?text={quote(t["iw"])}" target="_blank" rel="noopener">Telegram</a></div></section>
<div class="two"><button class="big" id="share" type="button" data-t="{e(t["sht"])}">{e(t["sh"])}</button>
</div>
<p class="ai">{e(t["ai"])}</p>
</main>
<footer><span class="fl"><a href="https://seedwave.pt/hub/?lang={l}">SeedWave</a> · <a data-mad href="https://seedwave.pt/madeira/?lang={l}&amp;utm_source=futuro&amp;utm_medium=footer">Madeira</a> · <a href="https://www.linkedin.com/in/igor-kartuzov/" target="_blank" rel="noopener">Igor Kartuzov</a></span><span class="fy">© <span id="year">2026</span></span>
<p class="entity-card">{e(ent)}</p>
</footer></div>
<div class="toast" id="toast" role="status">{e(t["cp"])}</div>
<script>{JS}</script>
<script defer src="https://seedwave.pt/nav/sw.js"></script>
<script defer src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "8a509477310442638b80e4b22319b89b"}}'></script>
</body></html>
"""
    d = R if l == "pt" else R / l; d.mkdir(exist_ok=True); (d / "index.html").write_text(page, "utf-8")
sm = REPO / "sitemap.xml"; s = sm.read_text("utf-8"); new = "".join(f"  <url><loc>{url(l)}</loc></url>\n" for l in L if f"<loc>{url(l)}</loc>" not in s)
if new: sm.write_text(s.replace("</urlset>", new + "</urlset>"), "utf-8")
print("ok", len(new.splitlines()), "адресов добавлено в карту сайта")
