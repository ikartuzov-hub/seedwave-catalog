#!/usr/bin/env python3
"""Palco (palco) — Театр живых аватаров. Страница продукта с листом ожидания + листовка.
Запуск из корня репо: python3 palco/_src/build.py [--preview]
Слой 1 — этот сборщик + engine.css/engine.js; слой 2 — palco/ui.{lang}.json; слой 3 — palco/rules.json.
Адреса: /palco/ = PT, /palco/{en,ru,es,de}/; листовка /palco/flyer/ и /palco/flyer/{lang}/ (noindex).
Значок — только из _standards/icons (строка palco в glyphs.json, оригинальный знак «человек в луче», решение Игоря 20.12.2026).
Лист ожидания — через @SeedWaveBot (решение Игоря 20.12.2026): деп-линк interest_{id}_{lang}.
В конце — проверки пререндера; при расхождении сборка падает."""
import html, json, pathlib, re, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parents[1]
LANGS = ["pt", "en", "ru", "es", "de"]
LOCALE = {"pt": "pt_PT", "en": "en_GB", "ru": "ru_RU", "es": "es_ES", "de": "de_DE"}
BASE = "https://seedwave.pt/palco/"
url = lambda l: BASE if l == "pt" else f"{BASE}{l}/"
path = lambda l: "/palco/" if l == "pt" else f"/palco/{l}/"
furl = lambda l: f"{BASE}flyer/" if l == "pt" else f"{BASE}flyer/{l}/"
fpath = lambda l: "/palco/flyer/" if l == "pt" else f"/palco/flyer/{l}/"
sub = lambda base, l: base if l == "pt" else f"{base}{l}/"
# «Мадейра» ведёт сразу на «Введение» (решение Игоря 07.12.2026): RU — корень, остальные — /{lang}/
mad = lambda l: "https://seedwave.pt/madeira/vvedenie/" if l == "ru" else f"https://seedwave.pt/madeira/vvedenie/{l}/"
V = time.strftime("%Y%m%d%H%M")
PREVIEW = "--preview" in sys.argv
BG = "#140C14"

R = json.loads((ROOT / "rules.json").read_text(encoding="utf-8"))
tpl = (ROOT / "_src" / "page.html").read_text(encoding="utf-8")
ftpl = (ROOT / "_src" / "flyer.html").read_text(encoding="utf-8")


def png(svg, out, w, h):
    subprocess.run(["rsvg-convert", "-w", str(w), "-h", str(h), "-o", str(out)], input=svg.encode(), check=True)


def qr_svg(data):
    import qrcode
    q = qrcode.QRCode(border=1, error_correction=qrcode.constants.ERROR_CORRECT_M)
    q.add_data(data); q.make(fit=True)
    m = q.get_matrix(); n = len(m)
    d = "".join(f"M{x} {y}h1v1h-1z" for y, row in enumerate(m) for x, v in enumerate(row) if v)
    return f'<svg viewBox="0 0 {n} {n}" xmlns="http://www.w3.org/2000/svg" shape-rendering="crispEdges" role="img" aria-label="QR"><path d="{d}" fill="#7A1F3D"/></svg>'


def icons():
    light = (ROOT / "palco-icon.svg").read_text(encoding="utf-8")
    assert "M20 80 Q30 74 40 80 Q50 86 60 80 Q70 74 80 80" in light, "волна не из стандарта"
    square = light.replace('<rect width="100" height="100" rx="22"', '<rect width="100" height="100"')  # iPhone и Android скругляют сами
    png(square, ROOT / "apple-touch-icon.png", 180, 180)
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
    sl = wrap(T["slogan"], 22)[:3]
    ss = "".join(f'<text x="470" y="{352 + i * 62}" font-family="Inter Display, Inter, DejaVu Sans" font-weight="700" font-size="52" fill="#F2C14E">{html.escape(l)}</text>' for i, l in enumerate(sl))
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630"><rect width="1200" height="630" fill="{BG}"/>
<polygon points="230,0 60,520 400,520" fill="#F2C14E" opacity=".20"/>
<ellipse cx="230" cy="522" rx="178" ry="20" fill="#F2C14E" opacity=".22"/>
<circle cx="230" cy="250" r="62" fill="#F07A9B"/><path d="M112 492 Q230 300 348 492 Z" fill="#F07A9B"/>
<path d="M372 120 L384 156 L420 168 L384 180 L372 216 L360 180 L324 168 L360 156 Z" fill="#F2C14E"/>
<path d="M70 566 Q123 540 177 566 Q230 592 283 566 Q337 540 390 566" fill="none" stroke="#F07A9B" stroke-width="16" stroke-linecap="round"/>
<text x="470" y="150" font-family="Inter, DejaVu Sans" font-weight="700" font-size="26" letter-spacing="3" fill="#F07A9B">{html.escape(T["kicker"].upper())}</text>
<text x="466" y="282" font-family="Inter Display, Inter, DejaVu Sans" font-weight="800" font-size="150" fill="#F7EDE2">Palco</text>
{ss}
<text x="470" y="580" font-family="Inter, DejaVu Sans" font-weight="600" font-size="28" fill="#BDAFB5">seedwave.pt/palco · PT · EN · RU · ES · DE</text></svg>'''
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
    fmenu = "".join(f'<a href="{fpath(l)}" hreflang="{l}"{" aria-current=\"true\"" if l == lang else ""}>{l.upper()}</a>' for l in LANGS)
    jsonld = json.dumps({
        "@context": "https://schema.org", "@type": "WebPage", "name": T["title"], "url": url(lang), "inLanguage": lang,
        "description": T["metaDesc"],
        "about": {"@type": "CreativeWork", "name": "Palco", "alternateName": T["kicker"], "creativeWorkStatus": "In development"},
        "author": {"@type": "Person", "name": "Igor Kartuzov", "url": "https://www.linkedin.com/in/igor-kartuzov/"},
        "publisher": {"@type": "Organization", "name": "SeedWave", "url": "https://seedwave.pt/"},
    }, ensure_ascii=False)
    bot = R["bot"] + "?start="

    def join_url(l, who):
        # RU — Telegram-бот (лист ожидания и запись в Notion); PT/EN/ES/DE — WhatsApp с готовым текстом (решение 20.12.2026)
        if l == "ru" or l not in R.get("waText", {}):
            return bot + R["startViewer" if who == "viewer" else "startArtist"].format(lang=l)
        from urllib.parse import quote
        return "https://wa.me/" + R["whatsapp"] + "?text=" + quote(R["waText"][l][who])
    common = {"lang": lang, "LANG": lang.upper(), "locale": LOCALE[lang], "v": V, "madeiraUrl": mad(lang),
              "viewerUrl": html.escape(join_url(lang, "viewer"), quote=True),
              "artistUrl": html.escape(join_url(lang, "artist"), quote=True),
              "capsulaUrl": sub(R["doors"]["capsula"], lang), "bibUrl": sub(R["doors"]["biblioteca"], lang), "flyerPath": fpath(lang), "videoId": R["video"][lang]}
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
    short = "seedwave.pt/palco" + ("" if lang == "pt" else f"/{lang}")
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
    man = {"id": path(lang), "name": f'{T["brand"]} — {T["kicker"]}', "short_name": T["brand"], "description": T["metaDesc"], "lang": lang,
           "start_url": path(lang), "scope": "/palco/", "display": "standalone", "background_color": BG, "theme_color": BG,
           "icons": [{"src": "/palco/icon-192.png", "sizes": "192x192", "type": "image/png"},
                     {"src": "/palco/icon-512.png", "sizes": "512x512", "type": "image/png"},
                     {"src": "/palco/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]}
    (ROOT / "m").mkdir(exist_ok=True)
    (ROOT / "m" / f"palco-{lang}.webmanifest").write_text(json.dumps(man, ensure_ascii=False, indent=2), encoding="utf-8")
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
    if lang == "ru":
        assert "t.me/SeedWaveBot?start=interest_palco_ru" in out, "ru: нет деп-линка листа ожидания"
    else:
        assert out.count("https://wa.me/" + R["whatsapp"] + "?text=") >= 4, f"{lang}: нет кнопок WhatsApp"
print("ok", ", ".join(built), "| preview" if PREVIEW else "| боевой")
