#!/usr/bin/env python3
"""Стандарт значков SeedWave v2 (принят Игорем 17.11.2026).
Буква проекта вписывается в рамку y 17–70 (низ буквы ровно на 70), ширина ≤60, по центру x=50 (поле 100×100);
волна ОДНА на всех: M20 80 Q30 74 40 80 Q50 86 60 80 Q70 74 80 80, толщина 7, круглые концы
(форма волны Хаба/Apoios/Cápsula). Светлая тема — плитка rx 22 на светлом фоне продукта (сайты, фавикон);
тёмная — фон #0E1725 (эталон Apoios), яркий акцент (аватарки WhatsApp/Telegram и т.п.).
Дополнение 20.12.2026 (решение Игоря, кейс Palco): оригинальный проект может иметь простой ЗНАК вместо буквы —
поле "sign" в glyphs.json. Знак рисуется сразу в поле 100×100 (в рамку не вписывается, над волной),
цвета-заглушки: "C" — основной (он же цвет волны), "C2" и "C3" — дополнительные (light2/dark2, light3/dark3).
Узнаваемость с Хабом даёт волна внизу — она не меняется никогда."""
import json, re, subprocess, pathlib, sys
from PIL import Image
OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
WAVE = "M20 80 Q30 74 40 80 Q50 86 60 80 Q70 74 80 80"
DARK_BG = "#0E1725"
TOP, BOTTOM, MAXW = 17, 70, 60
SRC = json.load(open(pathlib.Path(__file__).with_name("glyphs.json"), encoding="utf-8"))

def render(svg, size, path):
    p = OUT / "_tmp.svg"; p.write_text(svg, encoding="utf-8")
    subprocess.run(["rsvg-convert", "-w", str(size), "-h", str(size), "-o", str(path), str(p)], check=True)

def bbox(g):
    u = g["unit"]
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {u} {u}" width="{u*20}" height="{u*20}">{g["letter"].replace("C", "#000") if False else g["letter"].replace(chr(34)+"C"+chr(34), chr(34)+"#000"+chr(34))}</svg>'
    render(svg, u * 20, OUT / "_bb.png")
    b = Image.open(OUT / "_bb.png").getchannel("A").getbbox()
    return [v / 20 for v in b]  # x0 y0 x1 y1 в единицах исходника

def paint(markup, g, theme, ink):
    for k in ("C2", "C3"):
        markup = markup.replace(f'"{k}"', f'"{g.get(theme + k[1], ink)}"')
    return markup.replace('"C"', f'"{ink}"')

def compose(g, bg, ink, tile=True, theme="light"):
    back = f'<rect width="100" height="100" rx="22" fill="{bg}"/>' if tile else f'<rect width="100" height="100" fill="{bg}"/>'
    if "sign" in g:  # оригинальный знак (20.12.2026): готовая композиция 100×100, сверху единая волна
        clip = '<clipPath id="t"><rect width="100" height="100" rx="22"/></clipPath>' if tile else '<clipPath id="t"><rect width="100" height="100"/></clipPath>'
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">\n'
                f'  <!-- {g["name"]} · стандарт значков SeedWave v2 + дополнение 20.12.2026: оригинальный знак + единая волна -->\n'
                f'  {clip}\n  {back}\n  <g clip-path="url(#t)">{paint(g["sign"], g, theme, ink)}</g>\n'
                f'  <path d="{WAVE}" fill="none" stroke="{ink}" stroke-width="7" stroke-linecap="round"/>\n</svg>\n')
    x0, y0, x1, y1 = bbox(g); w, h = x1 - x0, y1 - y0
    bot = g.get("bottom", BOTTOM)  # исключение по решению Игоря: буква выше над волной (Avatar, 04.12.2026)
    s = min((bot - TOP) / h, MAXW / w)
    tx, ty = 50 - (x0 + w / 2) * s, bot - y1 * s
    letter = g["letter"].replace('"C"', f'"{ink}"')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">\n'
            f'  <!-- {g["name"]} · стандарт значков SeedWave v2 (17.11.2026): буква + единая волна -->\n'
            f'  {back}\n  <g transform="translate({tx:.2f} {ty:.2f}) scale({s:.4f})">{letter}</g>\n'
            f'  <path d="{WAVE}" fill="none" stroke="{ink}" stroke-width="7" stroke-linecap="round"/>\n</svg>\n')

for g in SRC:
    i = g["id"]
    light = compose(g, g["light_bg"], g["light"])
    dark = compose(g, DARK_BG, g["dark"], theme="dark")
    # Исключение (решение Игоря 07.12.2026): у проекта с "primary": "dark" основная плитка — тёмная (Avatar — флагман).
    main = dark if g.get("primary") == "dark" else light
    (OUT / f"{i}-icon.svg").write_text(main, encoding="utf-8")
    (OUT / f"{i}-icon-dark.svg").write_text(dark, encoding="utf-8")
    if main is dark: (OUT / f"{i}-icon-light.svg").write_text(light, encoding="utf-8")
    render(compose(g, DARK_BG, g["dark"], tile=False, theme="dark"), 640, OUT / f"{i}-avatar-dark-640.png")
    render(main, 512, OUT / f"{i}-icon-512.png" if main is dark else OUT / f"{i}-icon-light-512.png")
    print("ok", i)
for t in ("_tmp.svg", "_bb.png"): (OUT / t).unlink()
