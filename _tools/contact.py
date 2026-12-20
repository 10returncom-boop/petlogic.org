# -*- coding: utf-8 -*-
"""把所有圖片做成帶編號的 contact sheet，方便人工/視覺分類"""
import os
from PIL import Image, ImageDraw, ImageFont

BASE = r"D:\_____325WWW______21站\petlogic.org"
IMG = os.path.join(BASE, "images")
OUT = os.path.join(BASE, "_preview", "contact")
os.makedirs(OUT, exist_ok=True)

files = sorted(f for f in os.listdir(IMG) if f.lower().endswith((".webp", ".jpg", ".jpeg", ".png")))
skip = {"logo.webp", "og-image.png", "apple-touch-icon.png", "favicon.png"}
files = [f for f in files if f not in skip]

CELL, COLS, PAD = 260, 6, 26
per = 24
try:
    font = ImageFont.truetype("C:/Windows/Fonts/msjh.ttc", 20)
except Exception:
    font = ImageFont.load_default()

for s in range(0, len(files), per):
    chunk = files[s:s + per]
    rows = (len(chunk) + COLS - 1) // COLS
    sheet = Image.new("RGB", (COLS * CELL, rows * (CELL + PAD)), "white")
    d = ImageDraw.Draw(sheet)
    for i, f in enumerate(chunk):
        try:
            im = Image.open(os.path.join(IMG, f)).convert("RGB")
        except Exception:
            continue
        im.thumbnail((CELL - 8, CELL - 8))
        x = (i % COLS) * CELL
        y = (i // COLS) * (CELL + PAD)
        sheet.paste(im, (x + 4, y + 4))
        label = str(s + i + 1) + " " + f.replace(".webp", "")[:28]
        d.text((x + 4, y + CELL), label, fill="black", font=font)
    p = os.path.join(OUT, "sheet%d.jpg" % (s // per + 1))
    sheet.save(p, quality=88)
    print("saved", p, len(chunk))
