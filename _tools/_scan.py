# -*- coding: utf-8 -*-
import os, io, re, collections
d = r"D:\_____325WWW______21站\petlogic.org\posts"
c = collections.Counter(); need = []
for f in sorted(os.listdir(d)):
    if not f.endswith(".html"):
        continue
    s = io.open(os.path.join(d, f), encoding="utf-8-sig").read()
    n = len(re.findall(r'class="zt-cmp"', s))
    c[n] += 1
    if n < 2:
        need.append((f, n))
print("dist:", dict(c))
print("need:", need)
for f, n in need[:4]:
    s = io.open(os.path.join(d, f), encoding="utf-8-sig").read()
    i = s.find("zt-cmp-group")
    print("=====", f, n)
    print(s[i - 100:i + 900] if i > 0 else "NO GROUP")
