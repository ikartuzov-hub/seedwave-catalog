# -*- coding: utf-8 -*-
"""Карточка сущности SeedWave под строкой © в подвалах seedwave.pt (PU-809, утверждено 10.12.2026).

Идемпотентно: старая строка class="entity-card" снимается и ставится заново на языке страницы
(<html lang>). Подвалы, которые строит JS-шаблон (${...}), не трогаются — для Хаба строка
берётся из ui.{язык}.json → "entity". Генераторы, которые пишут страницы заново (Библиотека),
должны ставить ту же строку сами — или после них прогнать этот скрипт.

Запуск из корня репозитория: python3 _src/entity_footer.py
"""
import io, os, re, sys, json

ADD = "--add" in sys.argv   # дописать карточку и на страницы, где её ещё нет

ENTITY = {l: json.load(io.open("hub/ui.%s.json" % l, encoding="utf-8"))["entity"]
          for l in ("pt", "ru", "en", "es", "de")}
P_RE = re.compile(r'\n?<p class="entity-card"[^>]*>.*?</p>\n?', re.S)
CARD_RE = re.compile(r'(<p class="entity-card"[^>]*>)(.*?)(</p>)', re.S)
SKIP = ("./.git", "./_archive", "./_src", "./_standards")


def lang_of(h):
    m = re.search(r'<html[^>]*\blang="([a-zA-Z]+)', h)
    l = (m.group(1).lower() if m else "pt")[:2]
    return l if l in ENTITY else "en"


def fix(h, add):
    i = h.rfind("</footer>")
    if i < 0:
        return h
    j = h.rfind("<footer", 0, i)
    if "${" in h[j:i]:          # подвал из JS-шаблона — не наш случай
        return h
    old = CARD_RE.findall(h)
    if len(old) == 1:           # строка уже есть — меняем только текст, оформление страницы не трогаем
        return CARD_RE.sub(lambda m: m.group(1) + ENTITY[lang_of(h)] + m.group(3), h)
    if not old and not add:     # карточки нет: новую ставим только в Библиотеке или с ключом --add
        return h
    h = P_RE.sub("", h)
    i = h.rfind("</footer>")
    p = ('\n<p class="entity-card" style="margin:10px auto 0;max-width:640px;font-size:13px;'
         'line-height:1.45;opacity:.85">%s</p>\n' % ENTITY[lang_of(h)])
    return h[:i] + p + h[i:]


n = 0
for d, _, files in os.walk("."):
    if d.startswith(SKIP) or "_src" in d.split(os.sep):   # шаблоны сборщиков не трогаем
        continue
    for f in files:
        if not f.endswith(".html"):
            continue
        p = os.path.join(d, f)
        h0 = io.open(p, encoding="utf-8").read()
        h = fix(h0, ADD or d.startswith("./biblioteca"))
        if h != h0:
            io.open(p, "w", encoding="utf-8").write(h)
            n += 1
print("entity_footer: изменено страниц %d" % n)
