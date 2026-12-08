#!/usr/bin/env python3
"""Avatar · SeedWave — вертикальные ссылки для Telegram (решение Игоря 08.12.2026).
/avatar/v/{lang}/ → превью: вертикальный ролик без текста (человечек под пальмой вверху, Аватар с хлопотами внизу,
в финале мигает seedwave.pt/avatar) + короткая подпись; сама страница сразу ведёт в чат /avatar/{lang}/.
Для WhatsApp, LinkedIn и почты — основная ссылка /avatar/{lang}/ (горизонтальный ролик).
Запуск из корня репо: python3 avatar/_src/v/build.py"""
import html, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]  # avatar/
T = {
 "ru": ("Ты — о главном. Аватар — обо всём остальном", "Рутину Аватар заберёт. Важное не пропустит."),
 "pt": ("Tu tratas do essencial. O Avatar trata do resto", "O Avatar fica com a rotina. E não deixa escapar o importante."),
 "en": ("You focus on what matters. Avatar handles the rest", "Avatar takes the routine. And never misses what matters."),
 "es": ("Tú, a lo importante. Avatar, a todo lo demás", "Avatar se queda con la rutina. Y no deja escapar lo importante."),
 "de": ("Du kümmerst dich ums Wesentliche. Avatar um den Rest", "Avatar übernimmt die Routine. Und verpasst nichts Wichtiges."),
}
V = "https://seedwave.pt/avatar/preview/avatar-vertical"
def page(lang, path, target_js):
    t, d = (html.escape(x, quote=True) for x in T[lang])
    return f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><title>{t} · Avatar · SeedWave</title>
<meta name="description" content="{d}"><link rel="canonical" href="https://seedwave.pt/avatar/{lang}/">
<link rel="icon" type="image/svg+xml" href="/avatar/avatar-icon.svg">
<meta property="og:site_name" content="Avatar · SeedWave"><meta property="og:type" content="website">
<meta property="og:title" content="{t}"><meta property="og:description" content="{d}">
<meta property="og:url" content="https://seedwave.pt/avatar/{path}">
<meta property="og:image" content="{V}.jpg"><meta property="og:image:width" content="720"><meta property="og:image:height" content="1280">
<meta property="og:video" content="{V}.mp4"><meta property="og:video:secure_url" content="{V}.mp4">
<meta property="og:video:type" content="video/mp4"><meta property="og:video:width" content="720"><meta property="og:video:height" content="1280">
<script>{target_js}</script></head>
<body><a href="/avatar/{lang}/">Avatar · SeedWave</a></body></html>
"""
for lang in T:
    d = ROOT / "v" / lang; d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(page(lang, f"v/{lang}/", f"location.replace('/avatar/{lang}/'+location.search+location.hash)"), encoding="utf-8")
# /avatar/v/ — язык выбирает сам (как /avatar/), подпись PT
pick = ("var L=['pt','en','ru','es','de'],l=null;try{l=localStorage.getItem('avatar.lang')}catch(e){}"
        "if(L.indexOf(l)<0){l=(navigator.language||'pt').slice(0,2).toLowerCase();if(L.indexOf(l)<0)l='pt'}"
        "location.replace('/avatar/'+l+'/'+location.search+location.hash)")
(ROOT / "v" / "index.html").write_text(page("pt", "v/", pick), encoding="utf-8")
print("ok /avatar/v/ + 5 языков")
