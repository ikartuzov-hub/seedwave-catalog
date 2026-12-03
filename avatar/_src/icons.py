#!/usr/bin/env python3
"""Avatar · SeedWave — иконки телефона и OG-превью из значка серии (стандарт значков v2).
Запуск из корня репо: python3 avatar/_src/icons.py   (нужен rsvg-convert и Pillow)
Главный значок avatar-icon.svg / -dark.svg собирает _standards/icons/build.py — этот файл его не трогает."""
import io, pathlib, subprocess
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parents[1]
ACCENT, LIGHT_BG, INK, SEA = "#D9622B", "#FDEEE4", "#1C2430", "#0E7F8F"
LETTER = "M27 70 L50 17 L73 70 M36 51 H64"
WAVE = "M20 80 Q30 74 40 80 Q50 86 60 80 Q70 74 80 80"


def png(svg, size):
    out = subprocess.run(["rsvg-convert", "-w", str(size), "-h", str(size)], input=svg.encode(), capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(out)).convert("RGBA")


home = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" fill="{ACCENT}"/>'
        f'<g transform="translate(5.83 5.08) scale(0.8833)"><path d="{LETTER}" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></g>'
        f'<path d="{WAVE}" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/></svg>')
for name, size in [("apple-touch-icon.png", 180), ("icon-192.png", 192), ("icon-512.png", 512)]:
    png(home, size).convert("RGB").save(ROOT / name, optimize=True)
    print("ok", name)

og = Image.new("RGB", (1200, 630), LIGHT_BG)
d = ImageDraw.Draw(og)
d.rectangle([0, 600, 1200, 630], fill=ACCENT)
tile = png((ROOT / "avatar-icon.svg").read_text(encoding="utf-8").replace(LIGHT_BG, "#FFFFFF"), 200)
og.paste(tile, (80, 70), tile)
F = "/usr/share/fonts/truetype/dejavu/"
f1 = ImageFont.truetype(F + "DejaVuSans-Bold.ttf", 84)
f2 = ImageFont.truetype(F + "DejaVuSans-Bold.ttf", 50)
f3 = ImageFont.truetype(F + "DejaVuSans.ttf", 28)
d.text((310, 95), "Avatar", font=f1, fill=INK)
d.text((310, 195), "· SeedWave", font=f3, fill="#5B6573")
for i, line in enumerate(["Пока ты занят своим делом,", "твой аватар знакомится", "с нужными людьми"]):
    d.text((80, 320 + i * 64), line, font=f2, fill=INK if i < 2 else ACCENT)
d.text((80, 535), "seedwave.pt/avatar  ·  SeedWave · Madeira · Igor Kartuzov", font=f3, fill="#5B6573")
og.save(ROOT / "og-image.png", optimize=True)
print("ok og-image.png")
