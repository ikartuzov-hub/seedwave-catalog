#!/usr/bin/env python3
"""Começo — своё дело на Мадейре: какие деньги положены и в каком порядке (CRIEE, eJovem, SS, IRS). Этап 1 — Мадейра.
Запуск из корня репо: python3 comeco/_src/build.py [--preview]
Слой 1 — этот сборщик + engine.css/engine.js; слой 2 — comeco/ui.{lang}.json; слой 3 — comeco/rules.json.
Адреса: /comeco/ = PT, /comeco/{en,ru,es,de}/. --preview ставит noindex (страница жива, но не в поиске).
Значок — только общим сборщиком _standards/icons (строка «comeco» в glyphs.json, буква Ç)."""
import html, json, pathlib, re, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parents[1]
LANGS = ["pt", "en", "ru", "es", "de"]
STUDIO = {"pt": "SeedWave.pt — estúdio de Igor Kartuzov no Funchal (Madeira): guias gratuitos sobre prazos, apoios e serviços públicos em Portugal e assistentes de IA para pequenos negócios, em 5 línguas.", "en": "SeedWave.pt — Igor Kartuzov's studio in Funchal, Madeira: free guides to deadlines, subsidies and public services in Portugal, and AI assistants for small businesses, in 5 languages.", "ru": "SeedWave.pt — студия Игоря Картузова в Фуншале (Мадейра): бесплатные гиды по срокам, субсидиям и госуслугам Португалии и ИИ-помощники для малого бизнеса, на 5 языках.", "es": "SeedWave.pt — el estudio de Igor Kartuzov en Funchal (Madeira): guías gratuitas sobre plazos, ayudas y servicios públicos en Portugal y asistentes de IA para pequeños negocios, en 5 idiomas.", "de": "SeedWave.pt — das Studio von Igor Kartuzov in Funchal (Madeira): kostenlose Ratgeber zu Fristen, Förderungen und Behördengängen in Portugal und KI-Assistenten für kleine Unternehmen, in 5 Sprachen."}  # карточка студии — та же фраза, что в _src/prerender_hub.py
AV_ALT = {"pt": "Avatar do Igor Kartuzov, assistente de IA da SeedWave.pt", "en": "Igor Kartuzov’s Avatar, AI assistant at SeedWave.pt", "ru": "Аватар Игоря Картузова, ИИ-помощник SeedWave.pt", "es": "Avatar de Igor Kartuzov, asistente de IA de SeedWave.pt", "de": "Avatar von Igor Kartuzov, KI-Assistent von SeedWave.pt"}  # подпись к фото Аватара
LOCALE = {"pt": "pt_PT", "en": "en_GB", "ru": "ru_RU", "es": "es_ES", "de": "de_DE"}
BASE = "https://seedwave.pt/comeco/"
url = lambda l: BASE if l == "pt" else f"{BASE}{l}/"
path = lambda l: "/comeco/" if l == "pt" else f"/comeco/{l}/"
V = time.strftime("%Y%m%d%H%M")
PREVIEW = "--preview" in sys.argv
BG, ACC, PAPER, LIGHT = "#0E1725", "#F472A6", "#FBEAF1", "#B8326B"
STATIC = ["title", "metaDesc", "brand", "slogan", "kicker", "heroTitle", "heroSub", "trapT", "trap", "appTitle", "appHint",
          "avT", "avS", "doorsTitle", "doorsSub", "whoBtn", "doorHubT", "doorHubS", "doorQuemT", "doorQuemS",
          "doorPainelT", "doorPainelS", "doorMadeiraT", "doorMadeiraS", "srcTitle", "src", "srcLink", "honest"]
tpl = (ROOT / "_src" / "page.html").read_text(encoding="utf-8")
ICON = (ROOT / "comeco-icon-dark.svg").read_text(encoding="utf-8")
INNER = re.search(r"<svg[^>]*>(.*)</svg>", ICON, re.S).group(1)


def png(svg, out, w, h):
    subprocess.run(["rsvg-convert", "-w", str(w), "-h", str(h), "-o", str(out)], input=svg.encode(), check=True)


def icons():
    light = (ROOT / "comeco-icon.svg").read_text(encoding="utf-8")
    full = light.replace('rx="22" ', '')  # телефон сам скругляет
    png(full, ROOT / "apple-touch-icon.png", 180, 180)
    png(full, ROOT / "icon-192.png", 192, 192)
    png(full, ROOT / "icon-512.png", 512, 512)


def wrap(text, n):
    out, line = [], ""
    for w in text.split(" "):
        if len(line) + len(w) + 1 > n and line:
            out.append(line); line = w
        else:
            line = (line + " " + w).strip()
    return out + [line]


def og(lang, T):
    hook = wrap(T["ogHook"], 34)[:2]
    hs = "".join(f'<text x="80" y="{470 + i * 46}" font-family="Inter, DejaVu Sans" font-weight="700" font-size="36" fill="#F3EAF0">{html.escape(l)}</text>' for i, l in enumerate(hook))
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630"><rect width="1200" height="630" fill="{BG}"/>
<circle cx="1060" cy="120" r="300" fill="{ACC}" opacity=".08"/>
<g transform="translate(80 60) scale(1.0)">{INNER.replace('fill="#0E1725"', 'fill="#152133"')}</g>
<text x="200" y="128" font-family="Inter Display, Inter, DejaVu Sans" font-weight="800" font-size="50" fill="#F3EAF0">Começo</text>
<text x="80" y="232" font-family="Inter, DejaVu Sans" font-weight="800" font-size="30" letter-spacing="1" fill="#FFC46B">⚠ MADEIRA · 2027</text>
<text x="74" y="388" font-family="Inter Display, Inter, DejaVu Sans" font-weight="900" font-size="148" fill="{ACC}">{html.escape(T["ogNum"])}</text>
{hs}
<text x="80" y="590" font-family="Inter, DejaVu Sans" font-weight="600" font-size="28" fill="#B3A4AE">seedwave.pt/comeco</text></svg>'''
    png(svg, ROOT / f"og-{lang}.png", 1200, 630)
    if lang == "pt":
        png(svg, ROOT / "og-image.png", 1200, 630)


icons()
built = {}
for lang in LANGS:
    T = json.loads((ROOT / f"ui.{lang}.json").read_text(encoding="utf-8"))
    assert "помо" not in json.dumps(T, ensure_ascii=False).lower(), f"{lang}: слово «помочь» в текстах"
    hreflang = "\n".join([f'<link rel="alternate" hreflang="{l}" href="{url(l)}">' for l in LANGS]
                         + [f'<link rel="alternate" hreflang="x-default" href="{url("pt")}">'])
    menu = "".join(f'<a href="{path(l)}" hreflang="{l}"{" aria-current=\"true\"" if l == lang else ""}>{l.upper()}</a>' for l in LANGS)
    jsonld = json.dumps({
        "@context": "https://schema.org", "@type": "WebApplication", "name": T["brand"], "url": url(lang), "inLanguage": lang,
        "applicationCategory": "BusinessApplication", "operatingSystem": "Any", "description": T["metaDesc"], "areaServed": "Madeira, Portugal",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
        "author": {"@type": "Person", "name": "Igor Kartuzov", "url": "https://www.linkedin.com/in/igor-kartuzov/"},
        "publisher": {"@type": "Organization", "name": "SeedWave", "url": "https://seedwave.pt/"},
    }, ensure_ascii=False)
    out = tpl
    for k, v in {"hreflang": hreflang, "langMenu": menu, "jsonld": jsonld,
                 "robots": '<meta name="robots" content="noindex">\n' if PREVIEW else "",
                 "lang": lang, "LANG": lang.upper(), "url": url(lang),
                 "madeiraUrl": ("https://seedwave.pt/madeira/vvedenie/" if lang == "ru" else f"https://seedwave.pt/madeira/vvedenie/{lang}/"),
                 "locale": LOCALE[lang], "v": V}.items():
        out = out.replace("{{" + k + "}}", v)
    for key in STATIC:
        out = out.replace("{{" + key + "}}", html.escape(T[key], quote=True))
    out = out.replace("{{studio}}", html.escape(STUDIO[lang], quote=False))
    out = out.replace("{{avAlt}}", html.escape(AV_ALT[lang], quote=True))
    assert "{{" not in out, f"незаполненный ключ в {lang}: " + out[out.index("{{"):out.index("{{") + 30]
    dest = ROOT / ("index.html" if lang == "pt" else f"{lang}/index.html")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(out, encoding="utf-8")
    built[lang] = out
    man = {"id": path(lang), "name": T["brand"], "short_name": T["brand"], "description": T["metaDesc"], "lang": lang,
           "start_url": path(lang), "scope": "/comeco/", "display": "standalone", "background_color": PAPER, "theme_color": PAPER,
           "icons": [{"src": "/comeco/icon-192.png", "sizes": "192x192", "type": "image/png"},
                     {"src": "/comeco/icon-512.png", "sizes": "512x512", "type": "image/png"},
                     {"src": "/comeco/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]}
    (ROOT / "m").mkdir(exist_ok=True)
    (ROOT / "m" / f"comeco-{lang}.webmanifest").write_text(json.dumps(man, ensure_ascii=False, indent=2), encoding="utf-8")
    og(lang, T)

CYR = re.compile("[а-яё]", re.I)
for lang, out in built.items():
    text = re.sub(r"<script.*?</script>|<style.*?</style>|<[^>]+>", " ", out, flags=re.S)
    assert len(text.split()) > 150, f"{lang}: мало текста без JS"
    assert out.count('hreflang="') == 6 + 5, f"{lang}: hreflang/меню"
    assert f'<link rel="canonical" href="{url(lang)}">' in out, f"{lang}: canonical"
    assert f'<html lang="{lang}"' in out
    assert bool(CYR.search(text)) == (lang == "ru"), f"{lang}: язык текста не совпал с адресом"
    assert not re.search(r'<img(?![^>]*alt=")', out), f"{lang}: картинка без alt"
    assert ("noindex" in out) == PREVIEW
print("ok", ", ".join(built), "| preview" if PREVIEW else "| боевой")
