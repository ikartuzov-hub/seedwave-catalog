#!/usr/bin/env python3
"""nTq · Tenho quem! — сборка: полная версия и Лайт на 5 языках, страницы мастера (PT-PT), манифесты, офлайн-кэш sw.js.
Запуск из корня репо: python3 quem/_src/build.py
Контент — quem/ui.{lang}.json и quem/data/*.json; шаблоны — quem/_src/{page,lite,mestre,ficha}.html, sw.tpl.js.
NOINDEX=True, пока у мастеров нет согласия (превью); перед запуском — False. Страницы мастера — noindex всегда.
Значки собирает общий сборщик _standards/icons/build.py (строка quem в glyphs.json)."""
import html, json, pathlib, time
NOINDEX = True
ROOT = pathlib.Path(__file__).resolve().parents[1]
LANGS = ["pt", "en", "ru", "es", "de"]
LOCALE = {"pt": "pt_PT", "en": "en_GB", "ru": "ru_RU", "es": "es_ES", "de": "de_DE"}
BASE = "https://seedwave.pt/quem/"
V = time.strftime("%Y%m%d%H%M")
ld = lambda l: "" if l == "pt" else l + "/"
url = lambda l, lite=False: BASE + ("lite/" if lite else "") + ld(l)
tpl = lambda n: (ROOT / "_src" / n).read_text(encoding="utf-8")
esc = lambda s: html.escape(s, quote=True)
KEYS = ["title", "liteTitle", "metaDesc", "kicker", "heroTitle", "heroSub", "liteHero", "liteSub", "jobLabel", "phrasesTitle",
        "phrasesSub", "phrasesBtn", "voiceNote", "howTitle", "honest", "gdpr", "close", "langLabel", "themeLabel",
        "toFull", "toLite", "offlineHint"]
shell = ["./engine.js", "./engine.css", "./app/app.js", "./app/app.css", "./data/demo-agenda.json", "./quem-icon.svg", "./data/masters.json", "./data/phrases.json",
         "./data/phrases-mestre.json", "./mestre/", "./mestre/ficha/"]

def write(dest, out):
    assert "{{" not in out, f"незаполненный ключ в {dest}: " + out[out.index("{{"):out.index("{{") + 30]
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(out, encoding="utf-8")

def manifest(name, lang, start, desc):
    man = {"id": start, "name": "Tenho quem!", "short_name": "Tenho quem!", "description": desc, "lang": lang,
           "start_url": start, "scope": "/quem/", "display": "standalone", "background_color": "#06141b", "theme_color": "#06141b",
           "icons": [{"src": "/quem/icon-192.png", "sizes": "192x192", "type": "image/png"},
                     {"src": "/quem/icon-512.png", "sizes": "512x512", "type": "image/png"},
                     {"src": "/quem/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]}
    (ROOT / "m").mkdir(exist_ok=True)
    (ROOT / "m" / f"{name}.webmanifest").write_text(json.dumps(man, ensure_ascii=False, indent=2), encoding="utf-8")

def page(lang, T, lite):
    rel = ("../" if lite else "./") if lang == "pt" else ("../../" if lite else "../")
    sub = "lite/" if lite else ""
    hreflang = "\n".join([f'<link rel="alternate" hreflang="{l}" href="{url(l, lite)}">' for l in LANGS]
                         + [f'<link rel="alternate" hreflang="x-default" href="{url("pt", lite)}">'])
    menu = "".join(f'<a href="{rel}{sub}{ld(l)}" hreflang="{l}"{" aria-current=\"true\"" if l == lang else ""}>{l.upper()}</a>' for l in LANGS)
    jsonld = json.dumps({
        "@context": "https://schema.org", "@type": "WebApplication", "name": "Tenho quem!", "url": url(lang, lite),
        "inLanguage": lang, "applicationCategory": "LifestyleApplication", "operatingSystem": "Any",
        "description": T["metaDesc"], "areaServed": "Madeira, Portugal",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
        "author": {"@type": "Person", "name": "Igor Kartuzov", "url": "https://www.linkedin.com/in/igor-kartuzov/"},
        "publisher": {"@type": "Organization", "name": "SeedWave", "url": "https://seedwave.pt/"},
    }, ensure_ascii=False)
    man = f"quem-{'lite-' if lite else ''}{lang}"
    out = tpl("lite.html" if lite else "page.html").replace(f"m/quem-{{{{lang}}}}.webmanifest", f"m/{man}.webmanifest")
    raw = {"hreflang": hreflang, "langMenu": menu, "jsonld": jsonld,
           "howList": "".join(f"<li>{html.escape(x)}</li>" for x in T["how"]),
           "robots": '<meta name="robots" content="noindex">' if NOINDEX else "",
           "rel": rel, "langDir": ld(lang), "lang": lang, "LANG": lang.upper(), "canon": url(lang, lite),
           "locale": LOCALE[lang], "v": V, "liteHref": f"{rel}lite/{ld(lang)}", "fullHref": f"{rel}{ld(lang)}"}
    for k, v in raw.items():
        out = out.replace("{{" + k + "}}", v)
    for key in KEYS:
        out = out.replace("{{" + key + "}}", esc(T[key]))
    write(ROOT / sub / ld(lang) / "index.html", out)
    manifest(man, lang, f"/quem/{sub}{ld(lang)}", T["metaDesc"])
    shell.extend([f"./{sub}{ld(lang)}", f"./ui.{lang}.json"])

def mestre(T):
    M = T["mestre"]
    points = "".join(f"<li><b>{html.escape(a)}</b> {html.escape(b)}</li>" for a, b in M["points"])
    for name, rel, canon in (("mestre.html", "../", BASE + "mestre/"), ("ficha.html", "../../", BASE + "mestre/ficha/")):
        out = tpl(name).replace("m/quem-{{lang}}.webmanifest", "m/quem-mestre.webmanifest")
        raw = {"rel": rel, "lang": "pt", "LANG": "PT", "canon": canon, "locale": "pt_PT", "v": V, "mPoints": points}
        for k, v in raw.items():
            out = out.replace("{{" + k + "}}", v)
        for key in ["metaDesc", "close", "themeLabel", "offlineHint"]:
            out = out.replace("{{" + key + "}}", esc(T[key]))
        for k, v in M.items():
            if isinstance(v, str):
                out = out.replace("{{m" + k[0].upper() + k[1:] + "}}", esc(v))
        write(ROOT / canon[len(BASE):] / "index.html", out)
    manifest("quem-mestre", "pt", "/quem/mestre/ficha/", M["title"])

def app(lang, T, who):
    """Приложения (страница с иконкой): мастер — /quem/app/mestre/ (PT-PT), заказчик — /quem/app/cliente/{lang}/. Всегда noindex."""
    A = T["app"][who]
    sub = f"app/{who}/" + (ld(lang) if who == "cliente" else "")
    rel = "../" * sub.count("/")
    man = f"quem-app-{who}" + (f"-{lang}" if who == "cliente" else "")
    menu = "".join(f'<a href="{rel}app/cliente/{ld(l)}" hreflang="{l}"{" aria-current=\"true\"" if l == lang else ""}>{l.upper()}</a>' for l in LANGS)
    tool = (f'<button class="rb" id="langBtn" type="button" aria-label="{esc(T["langLabel"])}">{lang.upper()}</button>'
            f'<nav class="menu" id="langMenu">{menu}</nav>') if who == "cliente" else ""
    raw = {"lang": lang, "rel": rel, "canon": BASE + sub, "v": V, "man": man, "mode": "app-" + who, "langTool": tool,
           # в nav/help/quem.json набор pt — для мастера; португальскому заказчику — свой файл (23.12.2026)
           "help": "quem-cliente" if who == "cliente" and lang == "pt" else "quem",
           "aTitle": esc(A["title"]), "aShort": esc(A["short"]), "metaDesc": esc(T["metaDesc"]), "themeLabel": esc(T["themeLabel"])}
    out = tpl("app.html")
    for k, v in raw.items():
        out = out.replace("{{" + k + "}}", v)
    write(ROOT / sub / "index.html", out)
    m = {"id": f"/quem/{sub}", "name": A["title"], "short_name": A["short"], "description": T["metaDesc"], "lang": lang,
         "start_url": f"/quem/{sub}", "scope": "/quem/", "display": "standalone", "background_color": "#06141b", "theme_color": "#06141b",
         "icons": [{"src": "/quem/icon-192.png", "sizes": "192x192", "type": "image/png"},
                   {"src": "/quem/icon-512.png", "sizes": "512x512", "type": "image/png"},
                   {"src": "/quem/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]}
    (ROOT / "m" / f"{man}.webmanifest").write_text(json.dumps(m, ensure_ascii=False, indent=2), encoding="utf-8")
    shell.append(f"./{sub}")

for lang in LANGS:
    T = json.loads((ROOT / f"ui.{lang}.json").read_text(encoding="utf-8"))
    app(lang, T, "cliente")
    if lang == "pt":
        app(lang, T, "mestre")
    page(lang, T, False); page(lang, T, True)
    if lang == "pt":
        mestre(T)
    print("ok", lang)
(ROOT / "sw.js").write_text(tpl("sw.tpl.js").replace("{{v}}", V).replace("{{shell}}", json.dumps(sorted(set(shell)))), encoding="utf-8")
print("ok sw", V)
