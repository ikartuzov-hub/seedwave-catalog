#!/usr/bin/env python3
"""seedwave.pt/cerebro — обзор «Здоровье мозга и долголетие на Мадейре». Тексты — content.py рядом.
Из корня репозитория: python3 cerebro/_src/build.py          — страницы + карта сайта
                      python3 cerebro/_src/build.py --preview FILE — один файл со всеми языками, для просмотра до выкладки"""
import html, json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from content import T, U
R = pathlib.Path(__file__).resolve().parents[1]; REPO = R.parent; V = "20261231a"; MOD = "2026-12-31"
L = ["pt", "en", "ru", "es", "de"]; LOC = dict(pt="pt_PT", en="en_GB", ru="ru_RU", es="es_ES", de="de_DE")
B = "https://seedwave.pt/cerebro/"; url = lambda l: B if l == "pt" else f"{B}{l}/"
e = lambda s: html.escape(s, quote=True)
def own(l): return dict(avatar=f"https://seedwave.pt/avatar/{l}/?utm_source=cerebro", home="https://seedwave.pt/hub/?lang=" + l)
def md(s, l):
    u = {**U, **own(l)}; s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"\[(.+?)\]\((\w+)\)", lambda m: f'<a href="{e(u[m[2]])}"' + ("" if m[2] in own(l) else ' target="_blank" rel="noopener"') + f">{m[1]}</a>", s)
    return re.sub(r"(geral\.madeira@alzheimerportugal\.org)", r'<a href="mailto:\1">\1</a>', s)
CSS = """:root{--bg:#fff;--ink:#0c2a33;--soft:#3f5a63;--line:#c9d9dd;--band:#e6f1f2;--accent:#0a6b80;--surface:#fff;--sand:#f4e3c1;--w:#0a6b80;--r:#5b3f8c;--p:#8a5a00;--b:#a8432a}
[data-theme=dark]{--bg:#06141b;--ink:#eaf2f4;--soft:#b9ced5;--line:#24424e;--band:#0b2230;--accent:#5fe0cf;--surface:#0b2230;--w:#5fe0cf;--r:#c3adf0;--p:#f0c877;--b:#ff9b80}
*{box-sizing:border-box;min-width:0}html{scroll-behavior:smooth;scroll-padding-top:20px}body{margin:0;background:var(--bg);color:var(--ink);font:400 18px/1.6 Geologica,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;overflow-x:clip}
a{color:var(--accent);text-underline-offset:4px;text-decoration-thickness:1px}button{font:inherit;color:inherit;cursor:pointer}:focus-visible{outline:3px solid var(--accent);outline-offset:3px}b{font-weight:600}
.skip{position:absolute;left:-999px}.skip:focus{left:16px;top:16px;background:#fff;color:#000;padding:10px;z-index:9}
.hero,section,footer{padding-inline:max(20px,calc((100vw - 1120px)/2))}
.hero{position:relative;background:#071e29;color:#eaf2f4;padding-top:20px;overflow:hidden}
.top{display:flex;justify-content:space-between;align-items:center;position:relative;z-index:3}.brand{display:flex;gap:10px;align-items:center;font-weight:700;color:inherit;text-decoration:none;min-height:44px}
.tools{display:flex;gap:8px;position:relative}.rb{width:44px;height:44px;border-radius:50%;border:1px solid rgba(234,242,244,.4);background:none;font-size:14px;font-weight:600}
.menu{position:absolute;right:52px;top:52px;background:#0b2230;border:1px solid #24424e;border-radius:14px;padding:6px;display:none}.menu.open{display:block}.menu a{display:block;padding:9px 20px;color:#eaf2f4;text-decoration:none;font-weight:600;border-radius:9px}.menu a[aria-current]{background:#5fe0cf;color:#06141b}
h1{margin:clamp(36px,6vw,76px) 0 0;max-width:900px;font-weight:600;font-size:clamp(35px,5.4vw,66px);line-height:1.07;letter-spacing:-.02em;text-wrap:balance}h1 span{display:block;font-weight:300;color:#f4e3c1}
.lead{max-width:760px;margin:24px 0 0;font-size:clamp(18px,1.7vw,21px);color:#d3e2e7}.note{max-width:760px;margin:20px 0 0;font-size:17px;color:#fff;font-weight:600}.chk{margin:14px 0 0;font-size:15px;color:#a9c2c9}
.wave{display:block;width:100vw;margin:8px 0 0 calc(50% - 50vw);height:clamp(130px,19vw,250px)}.pulse{stroke-dasharray:5000;animation:draw 4s ease-out both}@keyframes draw{from{stroke-dashoffset:5000}to{stroke-dashoffset:0}}
.toc{display:flex;gap:4px 26px;flex-wrap:wrap;padding-block:16px;border-bottom:1px solid var(--line)}.toc a{padding:9px 0;font-weight:600}
section{padding-block:clamp(44px,5.5vw,76px)}section.band{background:var(--band)}h2{margin:0 0 22px;font-size:clamp(26px,3.1vw,40px);line-height:1.15;font-weight:600;letter-spacing:-.015em;max-width:860px;text-wrap:balance}h3{margin:0 0 6px;font-size:20px;font-weight:600;line-height:1.35}
p{margin:0 0 16px;max-width:760px}ul{margin:0 0 16px;padding-left:22px;max-width:760px}li{margin-bottom:12px}.sm{font-size:16px;color:var(--soft)}
table{width:100%;border-collapse:collapse}th{text-align:left;font-size:15px;color:var(--soft);font-weight:600;padding:0 20px 10px 0;border-bottom:2px solid var(--ink)}td{padding:16px 20px 16px 0;border-bottom:1px solid var(--line);vertical-align:top}td:first-child{font-weight:600;width:34%}td:last-child,th:last-child{padding-right:0}.q td:last-child{width:27%}
.st{display:flex;gap:10px;align-items:baseline}.st i{flex:none;width:11px;height:11px;border-radius:50%;background:var(--w);border:2px solid var(--w)}.st.r i{background:var(--r);border-color:var(--r)}.st.p i{background:none;border-color:var(--p)}.st.b i{border-color:var(--b);background:linear-gradient(90deg,var(--b) 50%,transparent 50%)}
.big{display:grid;grid-template-columns:repeat(3,1fr);gap:28px;margin:0 0 32px;padding:0;list-style:none;max-width:none}.big li{margin:0;border-top:2px solid var(--accent);padding-top:14px;color:var(--soft);line-height:1.4}.big b{display:block;font-size:clamp(36px,4.6vw,58px);line-height:1.1;color:var(--ink);white-space:nowrap}
.faq{display:grid;grid-template-columns:repeat(2,1fr);gap:30px 56px}.faq p{margin:0}.fut{display:block;margin:28px 0;font-size:clamp(21px,2.4vw,30px);line-height:1.3;font-weight:600}.fut small{display:block;font-size:16px;font-weight:400;color:var(--soft)}
#share{height:52px;padding:0 28px;border-radius:26px;border:0;background:var(--accent);color:var(--bg);font-weight:600}
footer{text-align:center;padding-block:32px 64px;border-top:1px solid var(--line);font-size:15px;color:var(--soft)}footer a{display:inline-block;padding:10px 3px;color:var(--ink)}.entity-card{margin:12px auto 0;max-width:600px;font-size:14px;line-height:1.5}
.toast{position:fixed;left:50%;bottom:24px;transform:translate(-50%,20px);background:var(--ink);color:var(--bg);padding:11px 18px;border-radius:12px;font-weight:600;opacity:0;pointer-events:none;transition:.25s}.toast.on{opacity:1;transform:translate(-50%,0)}
@media(max-width:720px){thead{position:absolute;left:-999px}tr{display:block;padding:16px 0;border-bottom:1px solid var(--line)}td,td:first-child,.q td:last-child{display:block;width:auto;border:0;padding:0 0 6px}.big,.faq{grid-template-columns:1fr;gap:22px}.toc{gap:0 22px}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}html{scroll-behavior:auto}}"""
# одна линия: слева ЭЭГ, справа она же становится хребтом острова
LINE = "M0 150 H70 L84 132 L98 168 L114 108 L132 186 L150 126 L166 158 L182 142 H250 L264 126 L280 178 L300 92 L320 190 L338 130 L354 154 H420 C470 154 500 150 540 146 L600 128 L648 110 L690 118 L742 78 L786 90 L838 42 L880 62 L926 50 L980 84 L1030 92 L1086 118 L1150 126 L1230 146 L1300 152 H1440"
WAVE = f"""<svg class="wave" viewBox="0 0 1440 250" preserveAspectRatio="none" aria-hidden="true"><path d="M500 152 L560 132 L640 96 L720 88 L800 48 L850 24 L910 34 L990 66 L1070 92 L1160 116 L1340 152 Z" fill="#14475a"/><path d="{LINE} V250 H0 Z" fill="#0b3140"/><path d="M0 178 Q180 170 360 178 T720 178 T1080 178 T1440 178 V250 H0 Z" fill="#0a6b80"/><path d="M0 212 Q180 202 360 212 T720 212 T1080 212 T1440 212 V250 H0 Z" fill="#5fe0cf" opacity=".32"/><path class="pulse" d="{LINE}" fill="none" stroke="#f4e3c1" stroke-width="3" stroke-linejoin="round" vector-effect="non-scaling-stroke"/></svg>"""
JS = """(function(){var $=function(s){return document.querySelector(s)},D=document.documentElement;function set(k,v){try{localStorage.setItem('cerebro.'+k,v)}catch(e){}}function tr(n,p){try{window.swTrack&&swTrack(n,p||{})}catch(e){}}
function th(){$('#themeBtn').textContent=D.dataset.theme==='dark'?'☀':'☾'}th();$('#themeBtn').onclick=function(){D.dataset.theme=D.dataset.theme==='dark'?'light':'dark';set('theme',D.dataset.theme);th()};
$('#langBtn').onclick=function(e){e.stopPropagation();this.setAttribute('aria-expanded',$('#langMenu').classList.toggle('open'))};document.addEventListener('click',function(){$('#langMenu').classList.remove('open');$('#langBtn').setAttribute('aria-expanded','false')});
document.addEventListener('keydown',function(e){if(e.key==='Escape')$('#langMenu').classList.remove('open')});
document.querySelectorAll('#langMenu a').forEach(function(a){a.addEventListener('click',function(){set('lang',a.hreflang)})});
document.querySelectorAll('main a[target]').forEach(function(a){a.addEventListener('click',function(){tr('cerebro_source',{host:a.host})})});
document.querySelectorAll('[data-door]').forEach(function(a){a.addEventListener('click',function(){tr('cerebro_door',{door:a.dataset.door})})});
$('#share').onclick=function(){var u=D.dataset.url+'?utm_source=share&utm_medium=friend';tr('cerebro_share');function ok(){var t=$('#toast');t.classList.add('on');setTimeout(function(){t.classList.remove('on')},1800)}
if(navigator.share)navigator.share({title:document.title,url:u}).catch(function(){});else if(navigator.clipboard)navigator.clipboard.writeText(u).then(ok,function(){})};
$('#year').textContent=new Date().getFullYear()})();"""
REDIR = (REPO / "futuro/_src/build.py").read_text("utf-8").split('REDIR = """', 1)[1].split('"""', 1)[0].replace("futuro", "cerebro")
def body(l):
    t = T[l]; m = lambda s: md(s, l); ent = json.loads((REPO / "hub" / f"ui.{l}.json").read_text("utf-8"))["entity"]
    menu = "".join(f'<a href="{url(x).replace("https://seedwave.pt", "")}" hreflang="{x}"{" aria-current=true" if x == l else ""}>{x.upper()}</a>' for x in L)
    P = lambda xs: "".join(f"<p>{m(x)}</p>" for x in xs); UL = lambda xs: "<ul>" + "".join(f"<li>{m(x)}</li>" for x in xs) + "</ul>"
    th = lambda xs: "<thead><tr>" + "".join(f'<th scope="col">{e(x)}</th>' for x in xs) + "</tr></thead>"
    rows = "".join(f'<tr><td>{m(a)}</td><td>{e(b)}</td><td><span class="st {c}"><i></i>{e(s)}</span></td></tr>' for a, b, c, s in t["rows"])
    evs = "".join("<tr>" + "".join(f"<td>{m(c)}</td>" for c in r) + "</tr>" for r in t["ev"])
    fut = "https://seedwave.pt/futuro/" + ("" if l == "pt" else l + "/") + "?utm_source=cerebro"
    return f"""<a class="skip" href="#quem">{e(t["skip"])}</a>
<header class="hero"><div class="top"><a class="brand" href="https://seedwave.pt/hub/?lang={l}"><img src="/hub/icon.svg" alt="" width="36" height="36"><span>SeedWave</span></a>
<div class="tools"><button class="rb" id="langBtn" type="button" aria-haspopup="true" aria-expanded="false">{l.upper()}</button><button class="rb" id="themeBtn" type="button" aria-label="☾ / ☀">☾</button><nav class="menu" id="langMenu">{menu}</nav></div></div>
<h1>{e(t["t"])}<span>{e(t["sub"])}</span></h1><p class="lead">{e(t["lead"])}</p><p class="note">{e(t["note"])}</p><p class="chk"><time datetime="{MOD}">{e(t["chk"])}</time></p>
{WAVE}</header>
<main>
<section id="quem"><nav class="toc" style="margin:-24px 0 40px">{"".join(f'<a href="#{i}">{e(n)}</a>' for i, n in t["nav"][1:])}</nav><h2>{e(t["h1"])}</h2><table class="q">{th(t["th"])}<tbody>{rows}</tbody></table><p class="sm" style="margin-top:18px">{e(t["disc"])}</p></section>
<section id="ciencia" class="band"><h2>{e(t["h2"])}</h2><p>{m(t["s"][0])}</p>{UL(t["s"][1])}<p>{m(t["s"][2])}</p></section>
<section id="hospital"><h2>{e(t["h3"])}</h2><ul class="big">{"".join(f"<li><b>{e(a)}</b>{e(b)}</li>" for a, b in t["big"])}</ul>{P(t["m"])}</section>
<section id="planos" class="band"><h2>{e(t["h4"])}</h2>{UL(t["p"])}</section>
<section id="empresas"><h2>{e(t["h5"])}</h2>{P(t["b"])}</section>
<section id="falta" class="band"><h2>{e(t["h6"])}</h2>{UL(t["g"])}<p>{m(t["ga"])}</p></section>
<section id="agenda"><h2>{e(t["h7"])}</h2><table>{th(t["eh"])}<tbody>{evs}</tbody></table><p style="margin-top:20px">{e(t["en"])}</p></section>
<section id="faq" class="band"><h2>{e(t["h8"])}</h2><div class="faq">{"".join(f'<div class="qa"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in t["q"])}</div><p class="sm" style="margin-top:28px">{m(t["qs"])}</p></section>
<section id="sobre"><h2>{e(t["h9"])}</h2><p>{m(t["who"])}</p><p class="fut"><small>{e(t["fut"])}</small><a data-door="futuro" href="{fut}">{e(t["futl"])}</a></p><button id="share" type="button">{e(t["sh"])}</button></section>
</main>
<footer><span><a href="https://seedwave.pt/hub/?lang={l}">SeedWave.pt</a> · <a data-mad href="https://seedwave.pt/madeira/?lang={l}&amp;utm_source=cerebro&amp;utm_medium=footer">Madeira</a> · <a href="https://www.linkedin.com/in/igor-kartuzov/" target="_blank" rel="noopener">Igor Kartuzov</a></span><br>© <span id="year">2026</span>
<p class="entity-card">{e(ent)}</p></footer>
<div class="toast" id="toast" role="status">{e(t["cp"])}</div>"""
FONT = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Geologica:wght@300;400;600;700&amp;display=swap" rel="stylesheet">'
def page(l):
    t = T[l]; alt = "\n".join(f'<link rel="alternate" hreflang="{x}" href="{url(x)}">' for x in L) + f'\n<link rel="alternate" hreflang="x-default" href="{B}">'
    who = {"@type": "Person", "@id": "https://seedwave.pt/#igor", "name": "Igor Kartuzov", "url": "https://i.seedwave.pt/"}
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": t["t"] + ": " + t["sub"], "description": t["d"], "inLanguage": l, "datePublished": MOD, "dateModified": MOD, "mainEntityOfPage": url(l), "image": f"{B}og-{l}.jpg", "author": who, "publisher": {"@type": "Organization", "@id": "https://seedwave.pt/#organization", "name": "SeedWave", "url": "https://seedwave.pt/"}, "about": [{"@type": "Place", "name": "Madeira"}, {"@type": "Thing", "name": "Brain health"}, {"@type": "Thing", "name": "Longevity"}]},
        {"@type": "FAQPage", "inLanguage": l, "mainEntity": [{"@type": "Question", "name": a, "acceptedAnswer": {"@type": "Answer", "text": b}} for a, b in t["q"]]}]}, ensure_ascii=False).replace("</", "<\\/")
    return f"""<!doctype html>
<html lang="{l}" data-theme="light" data-url="{url(l)}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
{REDIR if l == "pt" else ""}
<title>{e(t["t"])} · {e(t["sub"])}</title>
<meta name="description" content="{e(t["d"])}">
<link rel="canonical" href="{url(l)}">
{alt}
<link rel="icon" type="image/svg+xml" href="/hub/icon.svg"><meta name="theme-color" content="#071e29">
<meta property="og:site_name" content="SeedWave.pt"><meta property="og:type" content="article"><meta property="og:title" content="{e(t["t"])}"><meta property="og:description" content="{e(t["d"])}">
<meta property="og:url" content="{url(l)}"><meta property="og:locale" content="{LOC[l]}"><meta property="og:image" content="{B}og-{l}.jpg?v={V}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{e(t["t"])}">
<meta name="twitter:card" content="summary_large_image">
{FONT}
<script>try{{document.documentElement.dataset.theme={{night:'dark',dark:'dark',day:'light',light:'light'}}[new URLSearchParams(location.search).get('theme')]||localStorage.getItem('cerebro.theme')||(matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light')}}catch(e){{}}</script>
<style>{CSS}</style>
<script type="application/ld+json">{ld}</script>
</head>
<body>
{body(l)}
<script>{JS}</script>
<script defer src="https://seedwave.pt/nav/sw.js"></script>
<script defer src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "8a509477310442638b80e4b22319b89b"}}'></script>
</body></html>
"""
def preview(out):
    icon = "data:image/svg+xml;base64," + __import__("base64").b64encode((REPO / "hub/icon.svg").read_bytes()).decode()
    tpl = "".join(f'<template id="t-{l}">{body(l).replace("/hub/icon.svg", icon)}</template>' for l in L)
    js = "var run=" + JS.strip()[1:].rsplit("})();", 1)[0] + "};var R=document.getElementById('root');function show(l){R.replaceChildren(document.getElementById('t-'+l).content.cloneNode(true));document.documentElement.lang=l;document.documentElement.dataset.url='https://seedwave.pt/cerebro/'+(l==='pt'?'':l+'/');run();R.querySelectorAll('#langMenu a').forEach(function(a){a.onclick=function(e){e.preventDefault();show(a.hreflang);scrollTo(0,0)}})}show('ru');"
    pathlib.Path(out).write_text(f"""<!DOCTYPE html>
<html lang="ru" data-theme="light"><head><meta charset="utf-8"><title>Мозг и долголетие на Мадейре</title>
<meta name="claude:search" content="Просмотр страницы до выкладки: обзор, кто на Мадейре занимается здоровьем мозга, памятью, сном и долголетием. Таблица, события, вопросы и ответы, источники. Пять языков переключаются кнопкой вверху.">
<meta name="viewport" content="width=device-width,initial-scale=1">{FONT}<style>{CSS}</style></head><body><div id="root"></div>{tpl}<script>{js}</script></body></html>""", "utf-8")
if __name__ == "__main__":
    if "--preview" in sys.argv: preview(sys.argv[-1]); print("preview ok"); sys.exit()
    for l in L:
        d = R if l == "pt" else R / l; d.mkdir(exist_ok=True); (d / "index.html").write_text(page(l), "utf-8")
    sm = REPO / "sitemap.xml"; s = sm.read_text("utf-8"); new = "".join(f"  <url><loc>{url(l)}</loc></url>\n" for l in L if f"<loc>{url(l)}</loc>" not in s)
    if new: sm.write_text(s.replace("</urlset>", new + "</urlset>"), "utf-8")
    print("ok", len(new.splitlines()), "адресов добавлено в карту сайта")
