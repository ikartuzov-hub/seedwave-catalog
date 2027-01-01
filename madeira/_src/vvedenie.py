"""Введение в книгу — seedwave.pt/madeira/vvedenie/ (RU) и /madeira/vvedenie/{pt,en,es,de}/.
Слой 1 — общий движок дневника (engine.css / engine.js: шапка с кнопками язык и тема, футер серии, «Переслать другу»);
слой 2 — madeira/ui.json + ui-блок madeira/vvedenie.json; слой 3 — тексты madeira/vvedenie.json, фото madeira/img/vvedenie/.
Вызывается из build.py в конце сборки. v2 05.12.2026: по стандарту SeedWave (шапка, футер, sw.js, манифест, JSON-LD)."""
import html, json, pathlib, re, time
ROOT = pathlib.Path(__file__).resolve().parents[1]
D = json.loads((ROOT / "vvedenie.json").read_text(encoding="utf-8"))
UI = json.loads((ROOT / "ui.json").read_text(encoding="utf-8"))
LANGS = ["ru", "pt", "en", "es", "de"]
V = time.strftime("%Y%m%d%H%M")
DREAM = {"ru": "🌊 Начни мечтать", "pt": "🌊 Comece a sonhar", "en": "🌊 Start dreaming", "es": "🌊 Empieza a soñar", "de": "🌊 Beginnen Sie zu träumen"}
CF = "<!-- Cloudflare Web Analytics --><script defer src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{\"token\": \"8a509477310442638b80e4b22319b89b\"}'></script><!-- End Cloudflare Web Analytics -->"
LI = "https://www.linkedin.com/in/igor-kartuzov/"
e = lambda s: html.escape(str(s), quote=True)
page_path = lambda l: "/madeira/vvedenie/" if l == "ru" else f"/madeira/vvedenie/{l}/"
blog_path = lambda l: "/madeira/" if l == "ru" else f"/madeira/{l}/"
abs_url = lambda path: "https://seedwave.pt" + path


def rich(s):
    return re.sub(r"\*([^*]+)\*", r"<i>\1</i>", html.escape(s))


SPK = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path class="spk1" d="M4 9.5h3.5L12 6v12l-4.5-3.5H4z"/>'
       '<path class="w1" d="M15.5 9.5a3.5 3.5 0 0 1 0 5"/><path class="w2" d="M18 7a7 7 0 0 1 0 10"/>'
       '<path class="x" d="M16 9.5l5 5m0-5l-5 5"/></svg>')


def player(lang, U):
    """Аудио-плеер Введения: голос автора + гитара. Файл madeira/audio/vvedenie-{lang}.mp3 (96 kbps)."""
    f = ROOT / "audio" / f"vvedenie-{lang}.mp3"
    if not f.exists():
        return ""
    sec = round(f.stat().st_size * 8 / 96000)
    mins = max(1, round(sec / 60))
    dur = f"{sec // 60}:{sec % 60:02d}"
    return f'''<div class="au" id="au" data-play="{e(U["au_play"])}" data-pause="{e(U["au_pause"])}" data-off="{e(U["au_off"])}" data-on="{e(U["au_on"])}">
      <audio id="auA" preload="none" src="/madeira/audio/vvedenie-{lang}.mp3?v={int(f.stat().st_mtime)}"></audio>
      <button type="button" class="aup" id="auP" aria-label="{e(U["au_play"])}" title="{e(U["au_play"])}"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="pl" d="M8 5.5v13l11-6.5z"/><path class="pa" d="M7 5h3.6v14H7zM13.4 5H17v14h-3.6z"/></svg></button>
      <div class="aum"><div class="aut"><b>{e(U["au_t"])}</b><span>{e(U["au_by"])} · {mins} {e(U["au_min"])}</span></div>
        <div class="aubar"><span id="auC">0:00</span><input type="range" id="auS" min="0" max="{sec}" step="1" value="0" aria-label="{e(U["au_seek"])}"><span id="auD">{dur}</span></div></div>
      <span class="spkw" id="spkw"><span class="spkp"><div><input type="range" id="tvol" min="0" max="1" step="0.05" aria-label="{e(U["au_vol"])}"></div></span><button type="button" id="tspk" class="spk" aria-label="{e(U["au_off"])}" title="{e(U["au_off"])}">{SPK}</button></span>
    </div>'''


def hero_listen(lang, U):
    f = ROOT / "audio" / f"vvedenie-{lang}.mp3"
    if not f.exists():
        return ""
    mins = max(1, round(f.stat().st_size * 8 / 96000 / 60))
    return f'<button type="button" class="hl" id="heroListen"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"/></svg>{e(U["au_hero"])}<span>· {mins} {e(U["au_min"])}</span></button>'


def build(lang):
    U, T = D["ui"][lang], UI[lang]
    out = []
    for b in D["blocks"]:
        t = b["t"]
        if t == "p":
            out.append(f'<p class="r">{rich(b[lang])}</p>')
        elif t == "b":
            out.append(f'<p class="r strong">{rich(b[lang])}</p>')
        elif t == "sep":
            out.append('<p class="sep r" aria-hidden="true">* * *</p>')
        elif t == "fig":
            out.append(f'<figure class="r"><img src="/madeira/img/vvedenie/{b["img"]}" alt="{e(b[lang])}" loading="lazy"><figcaption>{e(b[lang])}</figcaption></figure>')
    menu = "".join(f'<a href="{page_path(l)}" hreflang="{l}"' + (' aria-current="true"' if l == lang else "") + f'>{l.upper()}</a>' for l in LANGS)
    alt = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{abs_url(page_path(l))}">' for l in LANGS)
    door = e(U["door"]).replace("{diary}", f'<a href="{blog_path(lang)}">{e(U["diary"])}</a>')
    url = abs_url(page_path(lang))
    ld = json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": f'{U["title"]}: {U["sub"]}',
                     "inLanguage": lang, "url": url, "datePublished": "2026-12-05", "image": abs_url("/madeira/img/vvedenie/hero-alpy.jpg"),
                     "author": {"@type": "Person", "name": "Igor Kartuzov", "url": LI},
                     "isPartOf": {"@type": "Blog", "name": T["h1"], "url": abs_url(blog_path(lang))}}, ensure_ascii=False)
    return f'''<!DOCTYPE html>
<html lang="{lang}" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(U["title"])} — {e(U["sub"])} · {e(T["h1"])}</title>
<meta name="description" content="{e(U["desc"])}">
<link rel="canonical" href="{url}">
{alt}
<link rel="alternate" hreflang="x-default" href="{abs_url(page_path("en"))}">
<link rel="icon" type="image/svg+xml" href="/madeira/madeira-icon.svg">
<link rel="apple-touch-icon" href="/madeira/apple-touch-icon.png">
<link rel="manifest" href="/madeira/m/madeira-{lang}.webmanifest">
<meta name="theme-color" content="#f4f9fd">
<meta property="og:type" content="article">
<meta property="og:title" content="{e(U["title"])}: {e(U["sub"])}">
<meta property="og:description" content="{e(U["desc"])}">
<meta property="og:image" content="{abs_url("/madeira/img/vvedenie/hero-alpy.jpg")}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="{ {"ru":"ru_RU","pt":"pt_PT","en":"en_GB","es":"es_ES","de":"de_DE"}[lang] }">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{ld}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Lora:ital,wght@0,400;0,500;0,700;1,400;1,500&family=Manrope:wght@400;600;800&display=swap&subset=cyrillic" rel="stylesheet">
<link rel="stylesheet" href="/madeira/engine.css?v={V}">
<script>try{{var t=new URLSearchParams(location.search).get('theme')||localStorage.getItem('madeira.theme')||'light';document.documentElement.dataset.theme=t}}catch(e){{}}</script>
<style>
.vh{{position:relative;height:calc(100svh - 70px);min-height:480px;overflow:hidden;background:#0b2a4a}}
.vh img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 38%;transform:scale(1.12);animation:kb 14s ease-out forwards}}
@keyframes kb{{to{{transform:scale(1)}}}}
.vh .veil{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.18),rgba(0,0,0,0) 40%,rgba(0,0,0,.45));pointer-events:none}}
.vh .kick{{position:absolute;top:28px;left:0;right:0;text-align:center;color:#fff;font:600 13px/1.3 var(--body);letter-spacing:.25em;text-transform:uppercase;opacity:.88;padding:0 12px;margin:0}}
.vh .q{{position:absolute;left:5%;right:5%;top:13%;text-align:center;color:#fff;font:400 clamp(44px,10vw,112px)/1.05 var(--display);margin:0;text-shadow:0 3px 40px rgba(0,0,0,.55);opacity:0;transform:scale(1.08);filter:blur(10px);animation:naplyv 3.2s ease-out .6s forwards}}
@keyframes naplyv{{to{{opacity:1;transform:none;filter:blur(0)}}}}
.vh .down{{position:absolute;left:50%;bottom:3%;transform:translateX(-50%);color:#fff;font:15px var(--body);text-decoration:none;opacity:0;animation:dn 1s 4s forwards}}
@keyframes dn{{to{{opacity:.9}}}}
.vh .hl{{position:absolute;left:50%;bottom:11%;transform:translateX(-50%);display:inline-flex;align-items:center;gap:10px;white-space:nowrap;border:0;border-radius:999px;padding:15px 26px 15px 20px;background:rgba(255,255,255,.94);color:#0b2a4a;font:800 17px var(--body);cursor:pointer;box-shadow:0 10px 40px rgba(0,0,0,.35);opacity:0;animation:dn 1s 3.4s forwards,hlp 2.4s 4.6s ease-out 3}}
.vh .hl svg{{width:22px;height:22px;fill:#2b86d6}}.vh .hl span{{font-weight:600;opacity:.65}}
@keyframes hlp{{0%{{box-shadow:0 10px 40px rgba(0,0,0,.35),0 0 0 0 rgba(255,255,255,.6)}}100%{{box-shadow:0 10px 40px rgba(0,0,0,.35),0 0 0 22px rgba(255,255,255,0)}}}}
.vt{{padding:56px 0 10px}}
.vt h1{{font:800 14px var(--body);letter-spacing:.3em;text-transform:uppercase;color:var(--accent);text-align:center;margin:0 0 6px}}
.vt h2{{text-align:center;font:400 clamp(28px,5vw,40px)/1.25 var(--display);margin:0 0 44px}}
.vt p{{font:400 19px/1.75 var(--display);margin:0 0 1.1em}}
.vt p.sep{{text-align:center;letter-spacing:.6em;color:var(--ink-soft);margin:40px 0}}
.vt p.strong{{font-weight:700;font-size:21px}}
.vt figure{{margin:36px -18px}}.vt figure img{{width:100%;display:block;border-radius:var(--r)}}
.vt figcaption{{font:italic 14px var(--display);color:var(--ink-soft);text-align:center;margin-top:8px}}
.vt .r{{opacity:0;transform:translateY(24px);transition:opacity 1.1s ease,transform 1.1s ease}}.vt .r.v{{opacity:1;transform:none}}
.vt .final{{text-align:center;margin:56px 0 10px}}.vt .final .ask{{font-size:clamp(30px,6vw,46px);line-height:1.2;margin:0 0 26px}}
.vt .final .row{{justify-content:center}}
.vt .door{{font:16px var(--body);color:var(--ink-soft);margin-top:20px}}
.au{{display:flex;align-items:center;gap:14px;background:var(--surface);border:1px solid var(--line);border-radius:18px;padding:12px 14px;margin:-18px 0 40px;box-shadow:0 8px 28px rgba(11,42,74,.08)}}
.au.dock{{position:fixed;left:50%;bottom:12px;transform:translateX(-50%);width:min(680px,calc(100% - 20px));margin:0;z-index:40;box-shadow:0 10px 34px rgba(0,0,0,.22)}}
.aup{{flex:none;width:52px;height:52px;border-radius:50%;border:0;background:var(--accent);color:var(--accent-ink);display:grid;place-items:center;cursor:pointer}}
.aup svg{{width:24px;height:24px;fill:currentColor}}.aup .pa{{display:none}}.au.on .aup .pa{{display:inline}}.au.on .aup .pl{{display:none}}
.aum{{flex:1;min-width:0}}.aut{{display:flex;flex-wrap:wrap;gap:2px 10px;align-items:baseline;font:14px/1.3 var(--body)}}.aut b{{font-weight:800}}.aut span{{color:var(--ink-soft)}}
.aubar{{display:flex;align-items:center;gap:8px;font:12px var(--body);color:var(--ink-soft);font-variant-numeric:tabular-nums;margin-top:6px}}
.aubar input{{flex:1;min-width:0;accent-color:var(--accent);margin:0;cursor:pointer}}
.spkw{{position:relative;flex:none;display:flex}}
.spk{{width:44px;height:44px;border-radius:50%;background:transparent;color:var(--ink);border:1.5px solid var(--line);display:grid;place-items:center;cursor:pointer;padding:0}}
.spk svg{{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}}
.spk .spk1{{fill:currentColor}}.spk .x{{display:none}}.spk.mute .x{{display:inline}}.spk.mute .w1,.spk.mute .w2{{display:none}}.spk.low .w2{{display:none}}.spk.mute{{color:var(--ink-soft)}}
.spkp{{display:none;position:absolute;bottom:100%;left:50%;transform:translateX(-50%);padding-bottom:10px}}
.spkp div{{background:var(--surface);border:1px solid var(--line);border-radius:999px;padding:9px 14px;box-shadow:0 6px 20px rgba(0,0,0,.14);display:flex}}
.spkp input{{width:120px;accent-color:var(--accent);cursor:pointer;margin:0}}
.spkw:hover .spkp,.spkw:focus-within .spkp{{display:block}}
@media (max-width:600px){{.au{{gap:10px;padding:10px}}.aup{{width:46px;height:46px}}.aut span{{font-size:12px}}}}
@media (max-width:600px){{.vh .hl{{font-size:15px;padding:13px 20px 13px 16px}}}}
@media (max-width:600px){{.vh .kick{{font-size:11px;letter-spacing:.14em}}.vh{{height:calc(100svh - 64px)}}}}
@media (prefers-reduced-motion:reduce){{.vh .hl{{animation:none;opacity:1}}.vh img,.vh .q,.vh .down{{animation:none;opacity:1;transform:none;filter:none}}.vt .r{{opacity:1;transform:none;transition:none}}}}
</style>
</head>
<body>
<div class="wrap">
  <header class="top">
    <a class="brand" href="{blog_path(lang)}"><img src="/madeira/madeira-icon.svg" alt="{e(T["h1"])}" width="36" height="36"><span>{e(T["h1"])}</span></a>
    <div class="tools">
      <button class="rb" id="langBtn" type="button" aria-label="{e(T["langLabel"])}">{lang.upper()}</button>
      <button class="rb" id="themeBtn" type="button" aria-label="{e(T["themeLabel"])}">☾</button>
      <nav class="menu" id="langMenu">{menu}</nav>
    </div>
  </header>
</div>
<section class="vh">
  <img src="/madeira/img/vvedenie/hero-alpy.jpg" alt="{e(U["heroAlt"])}" fetchpriority="high">
  <div class="veil"></div>
  <p class="kick">{e(U["title"])}</p>
  <p class="q">{e(U["q"])}</p>
  {hero_listen(lang, U)}
  <a class="down" href="#text">{e(U["down"])}</a>
</section>
<div class="wrap">
  <main class="vt" id="text">
    <h1>{e(U["title"])}</h1>
    <h2>{e(U["sub"])}</h2>
    {player(lang, U)}
{chr(10).join(out)}
    <div class="final r"><p class="ask">{e(U["ask"])}</p>
      <div class="row"><a class="btn" href="{blog_path(lang)}">{e(U["toDiary"])}</a><a class="btn ghost" href="{blog_path(lang)}#mechta">{e(DREAM[lang])}</a><button class="btn ghost" id="shareBtn" type="button" data-url="{url}" data-text="{e(U["title"])}: {e(U["sub"])}" data-copied="{e(T["copied"])}">{e(T["share"])}</button></div>
      <p class="door">{door}</p></div>
  </main>
  <footer class="sw">© <span id="year">2026</span> <a id="hubLink" href="https://seedwave.pt/hub/?lang={lang}">SeedWave.pt</a> · <a href="{blog_path(lang)}">Madeira</a> · <a href="{LI}" target="_blank" rel="noopener">Igor Kartuzov</a></footer>
</div>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script>
(function(){{var y=document.getElementById('year');if(y)y.textContent=new Date().getFullYear();
var els=document.querySelectorAll('.vt .r');if(!('IntersectionObserver' in window)){{els.forEach(function(x){{x.classList.add('v')}});return}}
var io=new IntersectionObserver(function(es){{es.forEach(function(x){{if(x.isIntersecting){{x.target.classList.add('v');io.unobserve(x.target)}}}})}},{{threshold:.12}});
els.forEach(function(x){{io.observe(x)}})}})();
</script>
<script>
(function(){{var W=document.getElementById('au');if(!W)return;var A=document.getElementById('auA'),P=document.getElementById('auP'),S=document.getElementById('auS'),C=document.getElementById('auC'),Dd=document.getElementById('auD'),K=document.getElementById('tspk'),R=document.getElementById('tvol'),SW=document.getElementById('spkw');
var VOL=0.8,MUTE=false;try{{var v=parseFloat(localStorage.getItem('madeira.vol'));if(!isNaN(v))VOL=v;MUTE=localStorage.getItem('madeira.mute')==='1'}}catch(e){{}}
function t(x){{x=Math.max(0,Math.floor(x||0));return Math.floor(x/60)+':'+('0'+x%60).slice(-2)}}
function ui(){{A.volume=VOL;A.muted=MUTE||VOL===0;R.value=VOL;var m=A.muted;K.classList.toggle('mute',m);K.classList.toggle('low',!m&&VOL<0.45);var l=m?W.dataset.on:W.dataset.off;K.setAttribute('aria-label',l);K.title=l;try{{localStorage.setItem('madeira.vol',VOL);localStorage.setItem('madeira.mute',MUTE?'1':'0')}}catch(e){{}}}}
function setVol(v){{VOL=Math.round(Math.min(1,Math.max(0,v))*20)/20;if(VOL>0)MUTE=false;ui()}}
ui();
try{{localStorage.setItem('madeira.intro','1')}}catch(e){{}}
var H=document.getElementById('heroListen');if(H)H.onclick=function(){{A.play();document.getElementById('text').scrollIntoView({{behavior:'smooth'}})}};
P.onclick=function(){{if(A.paused){{A.play()}}else{{A.pause()}}}};
A.addEventListener('play',function(){{W.classList.add('on');P.setAttribute('aria-label',W.dataset.pause);P.title=W.dataset.pause}});
A.addEventListener('pause',function(){{W.classList.remove('on');P.setAttribute('aria-label',W.dataset.play);P.title=W.dataset.play}});
A.addEventListener('ended',function(){{W.classList.remove('dock')}});
A.addEventListener('loadedmetadata',function(){{if(isFinite(A.duration)){{S.max=Math.round(A.duration);Dd.textContent=t(A.duration)}}}});
var drag=false;A.addEventListener('timeupdate',function(){{if(!drag)S.value=A.currentTime;C.textContent=t(A.currentTime)}});
S.addEventListener('input',function(){{drag=true;C.textContent=t(S.value)}});
S.addEventListener('change',function(){{drag=false;if(A.preload==='none'&&A.readyState===0){{A.preload='metadata';A.load()}}A.currentTime=+S.value}});
K.onclick=function(){{if(A.muted){{MUTE=false;if(VOL===0)VOL=0.5}}else{{MUTE=true}}ui()}};
R.addEventListener('input',function(){{setVol(+R.value)}});
SW.addEventListener('wheel',function(ev){{ev.preventDefault();setVol(VOL+(ev.deltaY<0?0.05:-0.05))}},{{passive:false}});
if('IntersectionObserver' in window){{var ph=document.createElement('div');W.parentNode.insertBefore(ph,W);
function dock(){{ph.style.height=W.offsetHeight+'px';W.classList.add('dock')}}A.addEventListener('play',function(){{if(ph.getBoundingClientRect().top<0)dock()}});
new IntersectionObserver(function(es){{es.forEach(function(x){{if(!x.isIntersecting&&x.boundingClientRect.top<0&&!A.paused){{dock()}}else if(x.isIntersecting){{ph.style.height='0';W.classList.remove('dock')}}}})}}).observe(ph)}}
}})();
</script>
<script defer src="/madeira/engine.js?v={V}"></script>
<script defer src="https://seedwave.pt/nav/sw.js"></script>
{CF}
</body>
</html>'''


for lang in LANGS:
    d = ROOT / "vvedenie" if lang == "ru" else ROOT / "vvedenie" / lang
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(build(lang), encoding="utf-8")
print(f"vvedenie ok · {len(LANGS)} языков · блоков {len(D['blocks'])}")
