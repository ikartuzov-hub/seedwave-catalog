#!/usr/bin/env python3
"""Под Ёлочку (elka) — игра-вишлист для групп Telegram и WhatsApp (веб-вход по ссылке /w). Страница продукта + листовка.
Запуск из корня репо: python3 elka/_src/build.py [--preview]
Слой 1 — этот сборщик + engine.css/engine.js; слой 2 — elka/ui.{lang}.json; слой 3 — elka/rules.json.
Адреса: /elka/ = PT, /elka/{en,ru,es,de}/; листовка /elka/flyer/ и /elka/flyer/{lang}/ (noindex).
Значок — только из _standards/icons (строка elka в glyphs.json); здесь копируются готовые SVG.
В конце — проверки пререндера; при расхождении сборка падает."""
import html, json, pathlib, re, subprocess, sys, time, io

ROOT = pathlib.Path(__file__).resolve().parents[1]
LANGS = ["pt", "en", "ru", "es", "de"]
LOCALE = {"pt": "pt_PT", "en": "en_GB", "ru": "ru_RU", "es": "es_ES", "de": "de_DE"}
BASE = "https://seedwave.pt/elka/"
url = lambda l: BASE if l == "pt" else f"{BASE}{l}/"
path = lambda l: "/elka/" if l == "pt" else f"/elka/{l}/"
furl = lambda l: f"{BASE}flyer/" if l == "pt" else f"{BASE}flyer/{l}/"
fpath = lambda l: "/elka/flyer/" if l == "pt" else f"/elka/flyer/{l}/"
# «Мадейра» ведёт сразу на «Введение» (решение Игоря 07.12.2026): RU — корень, остальные — /{lang}/
mad = lambda l: "https://seedwave.pt/madeira/vvedenie/" if l == "ru" else f"https://seedwave.pt/madeira/vvedenie/{l}/"
V = time.strftime("%Y%m%d%H%M")
PREVIEW = "--preview" in sys.argv
BG = "#0F1420"

R = json.loads((ROOT / "rules.json").read_text(encoding="utf-8"))
tpl = (ROOT / "_src" / "page.html").read_text(encoding="utf-8")
ftpl = (ROOT / "_src" / "flyer.html").read_text(encoding="utf-8")


def png(svg, out, w, h):
    subprocess.run(["rsvg-convert", "-w", str(w), "-h", str(h), "-o", str(out)], input=svg.encode(), check=True)


def garland():
    """Две нити гирлянды по верху; лампочки мигают вразнобой (CSS .b)."""
    cols = ["#F2C14E", "#D8382E", "#2E8BC9", "#3FA27E"]
    out = []
    for k, (y0, sag) in enumerate([(6, 26), (10, 40)]):
        out.append(f'<path d="M0 {y0} Q150 {y0 + sag} 300 {y0} Q450 {y0 + sag} 600 {y0}"/>')
        n = 13
        for i in range(1, n):
            t = i / n
            seg, u = (0, t * 2) if t < .5 else (1, t * 2 - 1)
            x = seg * 300 + u * 300
            y = (1 - u) ** 2 * y0 + 2 * (1 - u) * u * (y0 + sag) + u ** 2 * y0
            c = cols[(i + k) % 4]
            out.append(f'<circle class="b" cx="{x:.1f}" cy="{y + 4:.1f}" r="{4 if k else 3.4}" fill="{c}" style="animation-delay:{((i * 7 + k * 3) % 11) / 7:.2f}s"/>')
    return "".join(out)


def qr_svg(data):
    import qrcode
    q = qrcode.QRCode(border=1, error_correction=qrcode.constants.ERROR_CORRECT_M)
    q.add_data(data); q.make(fit=True)
    m = q.get_matrix(); n = len(m)
    d = "".join(f"M{x} {y}h1v1h-1z" for y, row in enumerate(m) for x, v in enumerate(row) if v)
    return f'<svg viewBox="0 0 {n} {n}" xmlns="http://www.w3.org/2000/svg" shape-rendering="crispEdges" role="img" aria-label="QR"><path d="{d}" fill="#17624A"/></svg>'


def icons():
    src = ROOT.parent / "_standards" / "icons"
    light = (ROOT / "elka-icon.svg").read_text(encoding="utf-8")
    assert "M20 80 Q30 74 40 80 Q50 86 60 80 Q70 74 80 80" in light, "волна не из стандарта"
    png(light, ROOT / "apple-touch-icon.png", 180, 180)
    png(light, ROOT / "icon-192.png", 192, 192)
    png(light, ROOT / "icon-512.png", 512, 512)


def wrap(text, n):
    out, line = [], ""
    for w in text.split(" "):
        if len(line) + len(w) + 1 > n and line:
            out.append(line); line = w
        else:
            line = (line + " " + w).strip()
    return out + [line]


def og(lang, T):
    import random
    random.seed(7)
    stars = "".join(f'<circle cx="{random.uniform(0, 1200):.0f}" cy="{random.uniform(60, 630):.0f}" r="{random.uniform(1, 2.6):.1f}" fill="#FFD678" opacity="{random.uniform(.35, .95):.2f}"/>' for _ in range(90))
    g = garland().replace('class="b" ', "").replace("<path ", '<path fill="none" stroke="#B9B2A4" stroke-opacity=".5" stroke-width="1.4" ')
    title = wrap(T["brand"], 16)
    sl = wrap(T["slogan"], 26)[:2]
    ts = "".join(f'<text x="330" y="{250 + i * 86}" font-family="Inter Display, Inter, DejaVu Sans" font-weight="800" font-size="84" fill="#F5EDDF">{html.escape(l)}</text>' for i, l in enumerate(title))
    y2 = 250 + len(title) * 86 + 10
    ss = "".join(f'<text x="330" y="{y2 + i * 50}" font-family="Inter Display, Inter, DejaVu Sans" font-weight="700" font-size="42" fill="#F2C14E">{html.escape(l)}</text>' for i, l in enumerate(sl))
    dark = (ROOT / "elka-icon-dark-live.svg").read_text(encoding="utf-8")  # живой кадр: звезда и огоньки (решение Игоря 15.12.2026)
    inner = re.sub(r"^.*?<svg[^>]*>|</svg>\s*$", "", dark, flags=re.S)
    pts = [(random.uniform(0, 1200), random.uniform(40, 630), random.uniform(1.6, 4.2), random.uniform(.45, .9)) for _ in range(110)]
    free = lambda x, y: not (310 < x < 1160 and 105 < y < 410) and not (60 < x < 960 and 535 < y < 600)  # снег не ложится на текст
    snow = "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#FFFFFF" opacity="{o:.2f}"/>' for x, y, r, o in pts if free(x, y))
    glow = '<defs><radialGradient id="ogl"><stop offset="0" stop-color="#F2C14E" stop-opacity=".38"/><stop offset=".55" stop-color="#F2C14E" stop-opacity=".08"/><stop offset="1" stop-color="#F2C14E" stop-opacity="0"/></radialGradient></defs><circle cx="185" cy="275" r="210" fill="url(#ogl)"/>'
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630"><rect width="1200" height="630" fill="{BG}"/>{stars}
{glow}{snow}<g transform="scale(2 1.4)">{g}</g>
<g transform="translate(80 170) scale(2.1)">{inner}</g>
<text x="330" y="150" font-family="Inter, DejaVu Sans" font-weight="700" font-size="24" letter-spacing="3" fill="#3FA27E">{html.escape(T["kicker"].upper())}</text>
{ts}{ss}
<text x="80" y="580" font-family="Inter, DejaVu Sans" font-weight="600" font-size="28" fill="#B9B2A4">seedwave.pt/elka · Telegram · WhatsApp · PT · EN · RU · ES · DE</text></svg>'''
    png(svg, ROOT / f"og-{lang}.png", 1200, 630)
    if lang == "pt":
        png(svg, ROOT / "og-image.png", 1200, 630)


icons()
GAR = garland()
built = {}
for lang in LANGS:
    T = json.loads((ROOT / f"ui.{lang}.json").read_text(encoding="utf-8"))
    assert "помо" not in json.dumps(T, ensure_ascii=False).lower(), f"{lang}: слово «помочь» в текстах"
    hreflang = "\n".join([f'<link rel="alternate" hreflang="{l}" href="{url(l)}">' for l in LANGS]
                         + [f'<link rel="alternate" hreflang="x-default" href="{url("pt")}">'])
    menu = "".join(f'<a href="{path(l)}" hreflang="{l}"{" aria-current=\"true\"" if l == lang else ""}>{l.upper()}</a>' for l in LANGS)
    fmenu = "".join(f'<a href="{fpath(l)}" hreflang="{l}"{" aria-current=\"true\"" if l == lang else ""}>{l.upper()}</a>' for l in LANGS)
    jsonld = json.dumps({
        "@context": "https://schema.org", "@type": "WebApplication", "name": T["brand"], "url": url(lang), "inLanguage": lang,
        "applicationCategory": "GameApplication", "operatingSystem": "Telegram, WhatsApp, Web", "description": T["metaDesc"],
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
        "author": {"@type": "Person", "name": "Igor Kartuzov", "url": "https://www.linkedin.com/in/igor-kartuzov/"},
        "publisher": {"@type": "Organization", "name": "SeedWave", "url": "https://seedwave.pt/"},
    }, ensure_ascii=False)
    common = {"lang": lang, "LANG": lang.upper(), "locale": LOCALE[lang], "v": V, "garland": GAR, "madeiraUrl": mad(lang), "voosUrl": "https://ajuda.seedwave.pt/subsidio/" + ("" if lang == "pt" else lang + "/"),
              "addGroup": html.escape(R["addGroup"], quote=True), "waUrl": html.escape(R["web"] + "?lang=" + lang, quote=True), "bot": html.escape(R["bot"], quote=True)}
    # ---- страница ----
    out = tpl
    for k, v in {**common, "hreflang": hreflang, "langMenu": menu, "jsonld": jsonld, "url": url(lang),
                 "robots": '<meta name="robots" content="noindex">\n' if PREVIEW else ""}.items():
        out = out.replace("{{" + k + "}}", v)
    for key, val in T.items():
        out = out.replace("{{" + key + "}}", html.escape(val, quote=True))
    assert "{{" not in out, f"незаполненный ключ в {lang}: " + out[out.index("{{"):out.index("{{") + 30]
    dest = ROOT / ("index.html" if lang == "pt" else f"{lang}/index.html")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(out, encoding="utf-8")
    built[lang] = out
    # ---- листовка ----
    page = url(lang)
    short = "seedwave.pt/elka" + ("" if lang == "pt" else f"/{lang}")
    fo = ftpl
    for k, v in {**common, "langMenu": fmenu, "flyerUrl": furl(lang), "pageUrl": page, "shortUrl": short,
                 "qr": qr_svg(page + "?utm_source=flyer&utm_medium=qr"),
                 "shareTextJs": json.dumps(T["shareText"], ensure_ascii=False), "brandJs": json.dumps(T["brand"], ensure_ascii=False),
                 "copiedJs": json.dumps(T["shareCopied"], ensure_ascii=False)}.items():
        fo = fo.replace("{{" + k + "}}", v)
    for key, val in T.items():
        fo = fo.replace("{{" + key + "}}", html.escape(val, quote=True))
    assert "{{" not in fo, f"листовка {lang}: " + fo[fo.index("{{"):fo.index("{{") + 30]
    fd = ROOT / ("flyer/index.html" if lang == "pt" else f"flyer/{lang}/index.html")
    fd.parent.mkdir(parents=True, exist_ok=True)
    fd.write_text(fo, encoding="utf-8")
    # ---- манифест на пару «страница × язык» ----
    man = {"id": path(lang), "name": T["brand"], "short_name": T["brand"], "description": T["metaDesc"], "lang": lang,
           "start_url": path(lang), "scope": "/elka/", "display": "standalone", "background_color": BG, "theme_color": BG,
           "icons": [{"src": "/elka/icon-192.png", "sizes": "192x192", "type": "image/png"},
                     {"src": "/elka/icon-512.png", "sizes": "512x512", "type": "image/png"},
                     {"src": "/elka/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]}
    (ROOT / "m").mkdir(exist_ok=True)
    (ROOT / "m" / f"elka-{lang}.webmanifest").write_text(json.dumps(man, ensure_ascii=False, indent=2), encoding="utf-8")
    og(lang, T)

# ---------- проверки пререндера ----------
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
    assert (ROOT / "video" / f"ze_{lang}.mp4").exists(), f"{lang}: нет ролика"
print("ok", ", ".join(built), "| preview" if PREVIEW else "| боевой")
