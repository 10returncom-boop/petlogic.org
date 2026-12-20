# -*- coding: utf-8 -*-
"""把 chips 包進 .ph-chips-wrap，讓右側可以有柔和漸層淡出（可重跑）"""
import io, os, re

BASE = r"D:\_____325WWW______21站\petlogic.org"
files = [os.path.join(BASE, f) for f in os.listdir(BASE) if f.endswith(".html")]
files += [os.path.join(BASE, "posts", f) for f in os.listdir(os.path.join(BASE, "posts")) if f.endswith(".html")]

OLD_RE = re.compile(r'<div class="ph-chips" id="phChips" aria-label="十大專欄快速連結"></div>')
NEW = ('<div class="ph-chips-wrap">\n'
       '  <div class="ph-chips" id="phChips" aria-label="十大專欄快速連結"></div>\n'
       '</div>')

n = 0
for p in files:
    s = io.open(p, encoding="utf-8-sig").read()
    if OLD_RE.search(s):
        s = OLD_RE.sub(NEW, s, count=1)
        io.open(p, "w", encoding="utf-8", newline="\n").write(s)
        n += 1
print("wrapped:", n)
