"""Введение в книгу — seedwave.pt/madeira/vvedenie/ (RU) и /madeira/vvedenie/{pt,en,es,de}/.
Источник — madeira/vvedenie.json (RU — оригинал Игоря, остальные — перевод), фото — madeira/img/vvedenie/.
Вызывается из build.py в конце сборки. v1 05.12.2026: первый экран — фото (без видео и музыки)."""
import html, json, pathlib, re, time
ROOT = pathlib.Path(__file__).resolve().parents[1]
D = json.loads((ROOT / "vvedenie.json").read_text(encoding="utf-8"))
LANGS = ["ru", "pt", "en", "es", "de"]
BASE = "https://seedwave.pt/madeira/"
V = time.strftime("%Y%m%d%H%M")
DREAM = {"ru": "🌊 Начни мечтать", "pt": "🌊 Comece a sonhar", "en": "🌊 Start dreaming", "es": "🌊 Empieza a soñar", "de": "🌊 Beginnen Sie zu träumen"}
CF = "<!-- Cloudflare Web Analytics --><script defer src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{\"token\": \"8a509477310442638b80e4b22319b89b\"}'></script><!-- End Cloudflare Web Analytics -->"
LI = "https://www.linkedin.com/in/igor-kartuzov/"
TG = "https://t.me/madeira_svoimi_glazami"
e = lambda s: html.escape(str(s), quote=True)
page_path = lambda l: "/madeira/vvedenie/" if l == "ru" else f"/madeira/vvedenie/{l}/"
blog_path = lambda l: "/madeira/" if l == "ru" else f"/madeira/{l}/"


def rich(s):
    s = html.escape(s)
    return re.sub(r"\*([^*]+)\*", r"<i>\1</i>", s)


def build(lang):
    U = D["ui"][lang]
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
    langs = "".join(
        f'<a href="{page_path(l)}" hreflang="{l}"{" aria-current=\"page\"" if l == lang else ""}>{l.upper()}</a>' for l in LANGS)
    alt = "".join(f'<link rel="alternate" hreflang="{l}" href="https://seedwave.pt{page_path(l)}">' for l in LANGS)
    door = e(U["door"]).replace("{diary}", f'<a href="{blog_path(lang)}">{e(U["diary"])}</a>')
    title = f'{U["title"]} — {U["q"]}'
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} · {e(U["kick"].split(" · ")[0])}</title>
<meta name="description" content="{e(U["desc"])}">
<link rel="canonical" href="https://seedwave.pt{page_path(lang)}">
{alt}<link rel="alternate" hreflang="x-default" href="https://seedwave.pt{page_path("ru")}">
<link rel="icon" type="image/svg+xml" href="/madeira/madeira-icon.svg">
<meta property="og:type" content="article">
<meta property="og:title" content="{e(U["title"])}: {e(U["sub"])}">
<meta property="og:description" content="{e(U["desc"])}">
<meta property="og:image" content="{BASE}img/vvedenie/hero-alpy.jpg">
<meta property="og:url" content="https://seedwave.pt{page_path(lang)}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Lora:ital,wght@0,400;0,500;1,400&family=Manrope:wght@400;600&display=swap&subset=cyrillic" rel="stylesheet">
<style>
:root{{--ink:#1d2a33;--soft:#6b7780;--sea:#1E8BD6;--paper:#faf8f4}}
*{{box-sizing:border-box}}html{{scroll-behavior:smooth}}
body{{margin:0;background:var(--paper);color:var(--ink);font:19px/1.75 Lora,Georgia,serif}}
a{{color:var(--sea)}}
.hero{{position:relative;height:100svh;min-height:520px;overflow:hidden;background:#0b2a4a}}
.hero img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 38%;transform:scale(1.12);animation:kb 14s ease-out forwards}}
@keyframes kb{{to{{transform:scale(1)}}}}
.veil{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.18),rgba(0,0,0,0) 40%,rgba(0,0,0,.45));pointer-events:none}}
.bar{{position:absolute;top:0;left:0;right:0;display:flex;justify-content:space-between;align-items:center;padding:14px 18px;font:600 13px/1 Manrope,system-ui;z-index:2}}
.bar a{{color:#fff;text-decoration:none;opacity:.85}}.bar a:hover{{opacity:1}}
.langs a{{margin-left:10px}}.langs a[aria-current]{{border-bottom:2px solid #fff;opacity:1}}
.kick{{position:absolute;top:62px;left:0;right:0;text-align:center;color:#fff;font:600 13px/1.3 Manrope,system-ui;letter-spacing:.25em;text-transform:uppercase;opacity:.85;padding:0 12px}}
.q{{position:absolute;left:5%;right:5%;top:15%;text-align:center;color:#fff;font-size:clamp(44px,10vw,112px);font-weight:400;line-height:1.05;margin:0;text-shadow:0 3px 40px rgba(0,0,0,.55);opacity:0;transform:scale(1.08);filter:blur(10px);animation:naplyv 3.2s ease-out .6s forwards}}
@keyframes naplyv{{to{{opacity:1;transform:none;filter:blur(0)}}}}
.down{{position:absolute;left:50%;bottom:3%;transform:translateX(-50%);color:#fff;font:14px Manrope,system-ui;text-decoration:none;opacity:0;animation:dn 1s 4s forwards}}
@keyframes dn{{to{{opacity:.9}}}}
main{{max-width:680px;margin:0 auto;padding:70px 22px 30px}}
h1{{font:600 15px Manrope,system-ui;letter-spacing:.3em;text-transform:uppercase;color:var(--sea);text-align:center;margin:0 0 6px}}
h2{{text-align:center;font-size:clamp(28px,5vw,40px);margin:0 0 50px;font-weight:400;line-height:1.25}}
p.sep{{text-align:center;letter-spacing:.6em;color:#9aa7b0;margin:44px 0}}
p.strong{{font-weight:500;font-size:21px}}
figure{{margin:40px -22px}}figure img{{width:100%;display:block;border-radius:4px}}
figcaption{{font:italic 14px Lora,Georgia;color:#7b8790;text-align:center;margin-top:8px}}
.r{{opacity:0;transform:translateY(24px);transition:opacity 1.1s ease,transform 1.1s ease}}.r.v{{opacity:1;transform:none}}
.final{{text-align:center;margin:60px 0 20px}}.final .ask{{font-size:clamp(30px,6vw,48px);line-height:1.2;margin:0 0 30px}}
.btn{{display:inline-block;background:var(--sea);color:#fff;text-decoration:none;font:600 17px Manrope,system-ui;padding:15px 30px;border-radius:40px}}
.door{{font-size:16px;color:var(--soft);margin-top:22px}}
footer{{max-width:680px;margin:0 auto;padding:30px 22px 50px;border-top:1px solid #e6e1d8;font:14px Manrope,system-ui;color:var(--soft);text-align:center}}
footer a{{color:var(--soft)}}
@media (max-width:600px){{.kick{{font-size:11px;letter-spacing:.14em}}}}
@media (prefers-reduced-motion:reduce){{.hero img,.q,.down{{animation:none;opacity:1;transform:none;filter:none}}.r{{opacity:1;transform:none;transition:none}}}}
</style>
</head>
<body>
<section class="hero">
  <img src="/madeira/img/vvedenie/hero-alpy.jpg" alt="{e(U["heroAlt"])}" fetchpriority="high">
  <div class="veil"></div>
  <nav class="bar"><a href="{blog_path(lang)}">{e(U["back"])}</a><span class="langs">{langs}</span></nav>
  <div class="kick">{e(U["kick"])}</div>
  <p class="q">{e(U["q"])}</p>
  <a class="down" href="#text">{e(U["down"])}</a>
</section>
<main id="text">
<h1>{e(U["title"])}</h1>
<h2>{e(U["sub"])}</h2>
{chr(10).join(out)}
<div class="final r"><p class="ask">{e(U["ask"])}</p><a class="btn" href="{blog_path(lang)}#mechta">{e(DREAM[lang])}</a>
<p class="door">{door}</p></div>
</main>
<footer><a href="{blog_path(lang)}">{e(U["kick"].split(" · ")[0])}</a> · <a href="{TG}">Telegram</a> · <a href="{LI}">Igor Kartuzov · LinkedIn</a></footer>
<script>
(function(){{var els=document.querySelectorAll('.r');if(!('IntersectionObserver' in window)){{els.forEach(function(x){{x.classList.add('v')}});return}}
var io=new IntersectionObserver(function(es){{es.forEach(function(x){{if(x.isIntersecting){{x.target.classList.add('v');io.unobserve(x.target)}}}})}},{{threshold:.12}});
els.forEach(function(x){{io.observe(x)}})}})();
</script>
{CF}
</body>
</html>'''


for lang in LANGS:
    d = ROOT / "vvedenie" if lang == "ru" else ROOT / "vvedenie" / lang
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(build(lang), encoding="utf-8")
print(f"vvedenie ok · {len(LANGS)} языков · блоков {len(D['blocks'])}")
