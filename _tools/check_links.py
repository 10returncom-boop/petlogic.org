# -*- coding: utf-8 -*-
"""檢查站內連結是否都能對應到實際檔案"""
import io, os, re
BASE = r"D:\_____325WWW______21站\petlogic.org"
files = [os.path.join(BASE, f) for f in os.listdir(BASE) if f.endswith(".html")]
files += [os.path.join(BASE, "posts", f) for f in os.listdir(os.path.join(BASE, "posts")) if f.endswith(".html")]

bad = []
for p in files:
    s = io.open(p, encoding="utf-8-sig").read()
    d = os.path.dirname(p)
    for m in re.finditer(r'(?:href|src)="([^"]+)"', s):
        h = m.group(1)
        if h.startswith(("http", "mailto:", "tel:", "#", "javascript:", "data:", "/")):
            continue
        path = h.split("#")[0].split("?")[0]
        if not path:
            continue
        t = os.path.normpath(os.path.join(d, path))
        if not os.path.exists(t):
            bad.append((os.path.relpath(p, BASE), h))
print("broken:", len(bad))
seen = set()
for r, h in bad:
    k = (r, h)
    if k in seen: continue
    seen.add(k)
    if len(seen) <= 15:
        print("  ", r, "->", h)
