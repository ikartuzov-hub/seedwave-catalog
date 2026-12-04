#!/usr/bin/env python3
"""Новости полки Игоря: Notion → page.html (механизм «Новость на полку», 04.12.2026).

Источник правды — Notion «📚 Библиотека — полки», строки с Типом «Новость».
На сайт идут только строки с «Редакция: верхний слой» = 🟢 и с датой публикации.
Тексты карточки на 5 языках лежат в теле строки одним блоком кода json
(поля id, neuro, book, t, where, gist, echo, leads, bookNote?, note?, links) — их кладёт Claude.
Даты и ротацию считает этот скрипт по свойствам строки:
  «Дата публикации»  → date (ДД.ММ.ГГГГ), обязательна;
  «На полке с»       → начало без конца = газета поверх стопки; начало и конец = «была на полке ДД.ММ–ДД.ММ»;
  added              → начало «На полке с», иначе дата создания строки.
Газета всегда одна: если открытых несколько — берётся последняя по началу; если ни одной — самая свежая по дате.

Пишет только строку `const NEWS=…;` в page.html и печатает changed=true|false (и в $GITHUB_OUTPUT).
Пересборку страниц (build.py) запускает Action, только если changed=true.

Запуск: NOTION_TOKEN=… python3 biblioteca/_src/news.py [--dry] [--fixture rows.json]
Без NOTION_TOKEN тихо выходит (changed=false), чтобы Action не падал до настройки ключа.
"""
import argparse, json, os, pathlib, re, sys, urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
PAGE = ROOT / "_src" / "page.html"
DB = "41d52ad37dce815a81d1cc4ef2854fc8"  # 📚 Библиотека — полки
GREEN = "🟢 Принято Игорем"
LANGS = ["ru", "pt", "en", "es", "de"]
NEED5 = ["t", "where", "gist", "echo", "leads"]
LINE = re.compile(r"^const NEWS=(\{.*\});$", re.M)


def api(path, body=None):
    req = urllib.request.Request("https://api.notion.com/v1/" + path, method="POST" if body is not None else "GET",
                                 data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Authorization": "Bearer " + os.environ["NOTION_TOKEN"],
                                          "Notion-Version": "2022-06-28", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def fetch_rows():
    rows, cur = [], None
    while True:
        body = {"filter": {"property": "Тип", "select": {"equals": "Новость"}}, "page_size": 100}
        if cur:
            body["start_cursor"] = cur
        j = api(f"databases/{DB}/query", body)
        for p in j["results"]:
            code, bc = "", None
            while True:
                k = api(f"blocks/{p['id']}/children?page_size=100" + (f"&start_cursor={bc}" if bc else ""))
                for b in k["results"]:
                    if b["type"] == "code":
                        code += "".join(t["plain_text"] for t in b["code"]["rich_text"])
                if not k.get("has_more"):
                    break
                bc = k["next_cursor"]
            rows.append({"props": p["properties"], "created": p["created_time"], "code": code, "url": p["url"]})
        if not j.get("has_more"):
            return rows
        cur = j["next_cursor"]


def dmy(iso):
    y, m, d = iso[:10].split("-")
    return f"{d}.{m}.{y}"


def prop(props, name, kind):
    v = (props.get(name) or {}).get(kind)
    return v


def build_items(rows):
    items, skipped = [], []
    for r in rows:
        p = r["props"]
        title = "".join(t["plain_text"] for t in (prop(p, "Название", "title") or [])) or r["url"]
        green = ((prop(p, "Редакция: верхний слой", "select") or {}).get("name") == GREEN)
        pub = prop(p, "Дата публикации", "date")
        if not green:
            skipped.append((title, "нет 🟢")); continue
        if not pub or not pub.get("start"):
            skipped.append((title, "нет даты публикации")); continue
        try:
            c = json.loads(r["code"])
        except Exception as e:
            skipped.append((title, f"нет блока json с текстами ({e.__class__.__name__})")); continue
        miss = [f"{k}.{l}" for k in NEED5 for l in LANGS if not (c.get(k) or {}).get(l)]
        if miss or not c.get("id") or not c.get("links"):
            skipped.append((title, "не хватает: " + ", ".join(miss[:6] or ["id/links"]))); continue
        if not all(str(l[0]).startswith("https://") for l in c["links"]):
            skipped.append((title, "ссылка не https")); continue
        sh = prop(p, "На полке с", "date") or {}
        it = {k: c[k] for k in ["id", "neuro", "book", "t", "where", "gist", "echo", "leads", "bookNote", "note", "links"] if k in c}
        it["neuro"], it["book"] = bool(c.get("neuro")), bool(c.get("book"))
        it["date"] = dmy(pub["start"])
        it["added"] = dmy(sh.get("start") or r["created"])
        if sh.get("start") and sh.get("end"):
            it["was"] = dmy(sh["start"])[:5] + "–" + dmy(sh["end"])[:5]
        it["_open"] = sh.get("start") if sh.get("start") and not sh.get("end") else None
        it["_key"] = pub["start"][:10]
        items.append(it)
    opened = sorted([i for i in items if i["_open"]], key=lambda i: i["_open"])
    cur = opened[-1] if opened else (max(items, key=lambda i: i["_key"]) if items else None)
    for i in items:
        if i is cur:
            i["shelf"] = True
    items.sort(key=lambda i: (not i.get("shelf"), [-int(x) for x in i["_key"].split("-")]))
    for i in items:
        i.pop("_open"); i.pop("_key")
    if len(opened) > 1:
        skipped.append(("—", f"на полке открыто {len(opened)} новостей; газетой взята последняя, у прежних закрой «На полке с»"))
    return items, skipped


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--fixture")
    a = ap.parse_args()
    out = lambda ch: (print(f"changed={'true' if ch else 'false'}"),
                      os.environ.get("GITHUB_OUTPUT") and open(os.environ["GITHUB_OUTPUT"], "a").write(f"changed={'true' if ch else 'false'}\n"))
    if a.fixture:
        rows = json.load(open(a.fixture, encoding="utf-8"))
    elif os.environ.get("NOTION_TOKEN"):
        rows = fetch_rows()
    else:
        print("NOTION_TOKEN не задан — новости не обновляю"); out(False); return
    items, skipped = build_items(rows)
    for t, why in skipped:
        print(f"пропущено: {t} — {why}")
    if not items:
        print("нет ни одной новости с 🟢 — page.html не трогаю"); out(False); return
    src = PAGE.read_text(encoding="utf-8")
    m = LINE.search(src)
    news = json.loads(m.group(1))
    if news["items"] == items:
        print("новости без изменений"); out(False); return
    news["items"] = items
    print("газета:", next(i["date"] + " · " + i["t"]["ru"] for i in items if i.get("shelf")), "| всего:", len(items))
    if not a.dry:
        PAGE.write_text(src[:m.start()] + "const NEWS=" + json.dumps(news, ensure_ascii=False, separators=(",", ":")) + ";" + src[m.end():], encoding="utf-8")
    out(True)


if __name__ == "__main__":
    main()
