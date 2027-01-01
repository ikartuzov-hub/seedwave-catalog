#!/usr/bin/env python3
"""Пререндер Хаба seedwave.pt/hub/ для поисковиков и ИИ-краулеров.

Что делает (идемпотентно, можно запускать после каждой правки projects.*.json):
  1. В hub/index.html (корень, x-default) вставляет между маркерами
     <!--HUB-STATIC-START--> … <!--HUB-STATIC-END--> статический список всех
     проектов с настоящими <a href> (язык корня = manifest.defaultLang).
  2. Собирает hub/{lang}/index.html для каждого живого языка: тот же Хаб,
     <base href="/hub/">, window.HUB_LANG, свои title/description/canonical,
     статический список на этом языке.
  3. Во все версии кладёт hreflang (все языки + x-default).
  4. Дописывает адреса языковых версий в sitemap.xml (если их там нет).
  5. Кладёт тот же HTML, что /hub/, в корень сайта (index.html) — корень не заглушка.

JS-витрина не меняется: при загрузке она, как и раньше, перерисовывает #app.
Запуск: python3 _src/prerender_hub.py  (из корня репозитория)
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HUB = ROOT / "hub"
BASE_URL = "https://seedwave.pt/hub/"
START, END = "<!--HUB-STATIC-START-->", "<!--HUB-STATIC-END-->"
HEAD_START, HEAD_END = "<!--HUB-HEAD-START-->", "<!--HUB-HEAD-END-->"

# Заголовки и описания: что такое SeedWave — одной строкой, без «Deal Flow».
META = {
    "pt": ("SeedWave — guias gratuitos e projetos na Madeira",
           "SeedWave — estúdio de Igor Kartuzov no Funchal (Madeira): guias gratuitos sobre prazos, apoios e serviços públicos em Portugal e assistentes de IA para pequenos negócios, em 5 línguas."),
    "en": ("SeedWave — free guides and projects in Madeira",
           "SeedWave — Igor Kartuzov's studio in Funchal, Madeira: free guides to deadlines, subsidies and public services in Portugal, and AI assistants for small businesses, in 5 languages."),
    "ru": ("SeedWave — бесплатные гиды и проекты на Мадейре",
           "SeedWave — студия Игоря Картузова в Фуншале (Мадейра): бесплатные гиды по срокам, субсидиям и госуслугам Португалии и ИИ-помощники для малого бизнеса, на 5 языках."),
    "es": ("SeedWave — guías gratuitas y proyectos en Madeira",
           "SeedWave — el estudio de Igor Kartuzov en Funchal (Madeira): guías gratuitas sobre plazos, ayudas y servicios públicos en Portugal y asistentes de IA para pequeños negocios, en 5 idiomas."),
    "de": ("SeedWave — kostenlose Ratgeber und Projekte auf Madeira",
           "SeedWave — das Studio von Igor Kartuzov in Funchal (Madeira): kostenlose Ratgeber zu Fristen, Förderungen und Behördengängen in Portugal und KI-Assistenten für kleine Unternehmen, in 5 Sprachen."),
}

esc = lambda s: html.escape(str(s or ""), quote=True)


def lang_url(code):
    return BASE_URL + code + "/"


def full_guide(url):
    """…/acidente/lite/de/ → …/acidente/de/ (полная версия гида)."""
    return re.sub(r"/lite/", "/", url) if url and "/lite/" in url else None


def static_block(code, ui, projects, codes):
    title, desc = META[code]
    items = []
    for p in projects:
        demo = p.get("demoLink")
        more = p.get("moreLink")
        main = full_guide(demo) or more or demo or f"{BASE_URL}project.html?id={p['id']}&lang={code}"
        links = []
        if demo and demo != main:
            links.append(f'<a href="{esc(demo)}">{esc(ui.get("btnDemo", "Demo"))}</a>')
        links.append(f'<a href="{BASE_URL}project.html?id={esc(p["id"])}&amp;lang={code}">{esc(ui.get("btnMore", "Mais"))}</a>')
        hook = f"<p>{esc(p.get('hook'))}</p>" if p.get("hook") else ""
        items.append(
            f'<li><h2><a href="{esc(main)}">{esc(p.get("name"))}</a></h2>{hook}'
            f'<p class="hs-links">{" · ".join(links)}</p></li>'
        )
    langs = " · ".join(f'<a href="{lang_url(c)}" hreflang="{c}">{c.upper()}</a>' for c in codes)
    return (
        f'{START}\n<section class="hub-static" aria-label="{esc(title)}">'
        f"<h1>{esc(title)}</h1><p>{esc(desc)}</p>"
        f"<ul>{''.join(items)}</ul><p class=\"hs-langs\">{langs}</p></section>\n{END}"
    )


def head_block(code, codes, canonical, default):
    title, desc = META[code]
    title = title.replace("SeedWave —", "SeedWave.pt —", 1)  # в поиске и превью имя сайта — SeedWave.pt
    alts = "".join(f'<link rel="alternate" hreflang="{c}" href="{lang_url(c)}">' for c in codes)
    alts += f'<link rel="alternate" hreflang="x-default" href="{lang_url(default)}">'
    return (
        f"{HEAD_START}\n<title>{esc(title)}</title>\n"
        f'<meta name="description" content="{esc(desc)}" />\n'
        f'<link rel="canonical" href="{canonical}">\n'
        f'<meta property="og:title" content="{esc(title)}" />\n'
        f'<meta property="og:description" content="{esc(desc)}" />\n'
        f'<meta property="og:url" content="{canonical}" />\n{alts}\n{HEAD_END}'
    )


STYLE = ("<style>.hub-static{padding:24px 0 48px}.hub-static h1{font-family:var(--display);font-size:1.8rem;margin:8px 0}"
         ".hub-static ul{list-style:none;display:grid;gap:14px;margin-top:20px}.hub-static li{padding:14px 16px;border:1px solid var(--line);border-radius:14px}"
         ".hub-static h2{font-size:1.05rem}.hub-static a{color:var(--teal-bright)}.hub-static p{color:var(--ink-soft)}</style>")


def replace_between(text, start, end, new):
    pat = re.compile(re.escape(start) + r".*?" + re.escape(end), re.S)
    return pat.sub(lambda m: new, text, count=1) if pat.search(text) else None


def build(template, code, codes, projects, ui, sub, default):
    t = template
    # корень /hub/ отдаёт тот же текст, что /hub/{defaultLang}/ — canonical на языковую версию,
    # иначе Google считает /hub/ копией (Search Console 07.12: «выбран другой канонический»).
    canonical = lang_url(code)
    hb = head_block(code, codes, canonical, default)
    # head: убрать исходные title/description/canonical и вставить свой блок
    r = replace_between(t, HEAD_START, HEAD_END, hb)
    if r is None:
        t = re.sub(r"<title>.*?</title>\n?", "", t, count=1, flags=re.S)
        t = re.sub(r'<meta name="description"[^>]*>\n?', "", t, count=1)
        t = re.sub(r'<link rel="canonical"[^>]*>\n?', "", t, count=1)
        t = t.replace("<meta charset=\"UTF-8\" />", "<meta charset=\"UTF-8\" />\n" + hb + "\n" + STYLE, 1)
    else:
        t = r
    t = re.sub(r'<html lang="[^"]*">', f'<html lang="{code}">', t, count=1)
    sb = static_block(code, ui, projects, codes)
    r = replace_between(t, START, END, sb)
    if r is None:
        t = t.replace('<div class="loading" id="loading">…</div>',
                      '<div class="loading" id="loading">…</div>\n' + sb, 1)
    else:
        t = r
    if sub:
        t = re.sub(r'<span id="langCode">[A-Z]{2}</span>', f'<span id="langCode">{code.upper()}</span>', t, count=1)
        t = t.replace("<head>", f'<head>\n<base href="/hub/">\n<script>window.HUB_LANG="{code}"</script>', 1)
    return t


def main():
    manifest = json.loads((HUB / "manifest.json").read_text())
    codes = [l["code"] for l in manifest["languages"] if l.get("live")]
    template = (HUB / "index.html").read_text()
    assert "window.HUB_LANG ||" in template, "hub/index.html: язык из window.HUB_LANG не подключён"
    data = {}
    for c in codes:
        data[c] = (json.loads((HUB / f"projects.{c}.json").read_text())["projects"],
                   json.loads((HUB / f"ui.{c}.json").read_text()))
    d = manifest["defaultLang"]
    root_hub = build(template, d, codes, *data[d], sub=False, default=d)
    (HUB / "index.html").write_text(root_hub)
    # 25.12.2026 (PU-957, «да» Игоря): корень seedwave.pt — настоящая страница Хаба, а не заглушка
    # с переадресацией: на корень ведут все внешние ссылки, и в индексе Google стояла именно пустая заглушка.
    # Тот же HTML, что /hub/ (язык гостю — по браузеру), пути через <base href="/hub/">,
    # canonical — на /hub/{defaultLang}/, как у /hub/.
    (ROOT / "index.html").write_text(
        root_hub.replace("<head>", '<head>\n<base href="/hub/">\n<!-- собрано _src/prerender_hub.py, руками не править -->', 1))
    for c in codes:
        out = HUB / c / "index.html"
        out.parent.mkdir(exist_ok=True)
        out.write_text(build(template, c, codes, *data[c], sub=True, default=d))
    sm = ROOT / "sitemap.xml"
    s = sm.read_text()
    add = "".join(f"  <url><loc>{lang_url(c)}</loc></url>\n" for c in codes if f"<loc>{lang_url(c)}</loc>" not in s)
    if add:
        sm.write_text(s.replace("</urlset>", add + "</urlset>", 1))
    print("ok:", codes, "sitemap +", add.count("<loc>"))


if __name__ == "__main__":
    main()
