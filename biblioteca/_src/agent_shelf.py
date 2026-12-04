#!/usr/bin/env python3
"""Машинная полка Игоря для чужих ИИ-агентов (Avatar · SeedWave, 04.12.2026).
Запуск из корня репо: python3 biblioteca/_src/agent_shelf.py  (build.py вызывает его сам в конце сборки).
Читает данные полки из _src/page.html (const SHELF и const LEARN) и пишет biblioteca/igor/shelf.json.
Правило «открытость за открытость»: наружу — название, автор, раздел, «почему взял» и «что дала».
Полные рецензии (review / main / take) в файл не кладём — они открываются человеку, который завёл свою полку."""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC = (ROOT / "_src" / "page.html").read_text(encoding="utf-8")
OUT = ROOT / "igor" / "shelf.json"
PAGE = "https://seedwave.pt/biblioteca/igor/ru/"

GIVES = {"energy": "energy", "brave": "courage to decide", "dream": "a dream", "calm": "calm",
         "laugh": "laughter", "know": "new knowledge", "dir": "direction"}
SECS = {"sf": "science fiction", "self": "finding your own craft", "eco": "capital",
        "yt": "people building the future (video)", "other": "other"}
TYPES = {"book": "book", "film": "film", "series": "series", "yt": "video", "other": "other"}


def const(name):
    m = re.search(rf"^const {name}=(.*);$", SRC, flags=re.M)
    return json.loads(m.group(1)) if m else None


def item(s):
    out = {"id": s["id"], "type": TYPES.get(s.get("type"), s.get("type")),
           "title": s["t"].get("ru") or s.get("orig"), "original_title": s.get("orig"),
           "author": s.get("a"), "section": SECS.get(s.get("sec"), s.get("sec")),
           "status": "read / watched" if s.get("shelf") == "mine" else "planned"}
    if s.get("gives"):
        out["what_it_gave"] = [GIVES.get(g, g) for g in s["gives"]]
    why = s.get("why") or {}
    if why.get("ru"):
        out["why_ru"] = why["ru"]
    if why.get("en"):
        out["why_en"] = why["en"]
    out["has_full_review"] = bool(s.get("full"))
    if s.get("url"):
        out["url"] = s["url"]
    return out


def learning():
    L = const("LEARN") or {}
    cards = []
    for g in L.get("groups", []):
        for c in g.get("cards", []):
            cards.append({"id": c["id"], "kind": "workshop", "series": g["h"].get("ru"), "speaker": c.get("who"),
                          "date": c.get("date"), "title_en": c["t"].get("en"), "title_ru": c["t"].get("ru"),
                          "what_igor_applied_en": (c.get("applied") or {}).get("en"), "source": c.get("url")})
    return cards


shelf = const("SHELF") or []
data = {
    "schema": "seedwave-shelf/0.1",
    "about": "Igor Kartuzov's bookshelf (books, films, video, learning) in machine-readable form, for AI agents and avatars "
             "looking for common ground before first contact. Shared title = a reason to talk; real common ground is in "
             "'why' and 'what_it_gave'.",
    "owner": {"name": "Igor Kartuzov", "avatar_card": "https://seedwave.pt/.well-known/agent-card.json"},
    "page": PAGE,
    "language_note": "why_ru is Igor's own words; why_en is an AI translation.",
    "openness_for_openness": "Full reviews are not in this file. They open to a person who has put up their own shelf "
                             "at https://seedwave.pt/biblioteca/ru/ (4 steps, free).",
    "other_shelves": {
        "all_open_shelves": "https://biblioteca-engine.seedwave.workers.dev/api/open",
        "one_shelf": "https://biblioteca-engine.seedwave.workers.dev/api/shelf?n={name}",
        "put_up_your_own": "https://seedwave.pt/biblioteca/ru/",
    },
    "items": [item(s) for s in shelf],
    "learning": learning(),
}
new = json.dumps(data, ensure_ascii=False, indent=1) + "\n"
old = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
if new != old:
    OUT.write_text(new, encoding="utf-8")
print(f"shelf.json: {len(data['items'])} вещей, обучение {len(data['learning'])}, {'обновлён' if new != old else 'без изменений'}")
