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
<link rel="alternate" hreflang="x-default" href="{abs_url(page_path("ru"))}">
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
@media (max-width:600px){{.vh .kick{{font-size:11px;letter-spacing:.14em}}.vh{{height:calc(100svh - 64px)}}}}
@media (prefers-reduced-motion:reduce){{.vh img,.vh .q,.vh .down{{animation:none;opacity:1;transform:none;filter:none}}.vt .r{{opacity:1;transform:none;transition:none}}}}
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
  <a class="down" href="#text">{e(U["down"])}</a>
</section>
<div class="wrap">
  <main class="vt" id="text">
    <h1>{e(U["title"])}</h1>
    <h2>{e(U["sub"])}</h2>
{chr(10).join(out)}
    <div class="final r"><p class="ask">{e(U["ask"])}</p>
      <div class="row"><a class="btn" href="{blog_path(lang)}#mechta">{e(DREAM[lang])}</a><button class="btn ghost" id="shareBtn" type="button" data-url="{url}" data-text="{e(U["title"])}: {e(U["sub"])}" data-copied="{e(T["copied"])}">{e(T["share"])}</button></div>
      <p class="door">{door}</p></div>
  </main>
  <footer class="sw">© <span id="year">2026</span> <a id="hubLink" href="https://seedwave.pt/hub/?lang={lang}">SeedWave</a> · <a href="{blog_path(lang)}">Madeira</a> · <a href="{LI}" target="_blank" rel="noopener">Igor Kartuzov</a></footer>
</div>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script>
(function(){{var y=document.getElementById('year');if(y)y.textContent=new Date().getFullYear();
var els=document.querySelectorAll('.vt .r');if(!('IntersectionObserver' in window)){{els.forEach(function(x){{x.classList.add('v')}});return}}
var io=new IntersectionObserver(function(es){{es.forEach(function(x){{if(x.isIntersecting){{x.target.classList.add('v');io.unobserve(x.target)}}}})}},{{threshold:.12}});
els.forEach(function(x){{io.observe(x)}})}})();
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
