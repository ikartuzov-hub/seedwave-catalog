# Avatar · SeedWave — артефакт Claude «Лайт» (исходники)

- `lite.tpl.html` + `build_lite.py` → артефакт «Avatar · SeedWave — Лайт» (claude.ai/artifact/ShRqbpC5eHgvKXSt5EgZ6H, slug d0198633-5a66-4182-92a5-5ed352f9c55a). **Основная версия** (решение Игоря 04.12.2026: «Лайт — единый стандарт для ИИ»).
- `page.tpl.html` + `build.py` → прежняя версия (claude.ai/artifact/8wTHRFyxcbpkwgcKR8UUE9) — запасная, не развивается.
- Сборка ожидает рабочую папку `/home/claude/avatar-artifact/` (пути в скриптах) и берёт: правила Аватара из `avatar/_src/a2a-worker.js`, полку из `biblioteca/igor/shelf.json`, новости из `biblioteca/_src/page.html`, словари 5 языков из `avatar/_src/chat/build.py`.
- Отвечает Claude гостя (`sample`), итог «Забрать полку» — в базу артефакта `notes/{id гостя}` (читать: db_query по slug).
