# -*- coding: utf-8 -*-
"""把 .ph-chips-wrap 移進 </header> 內，讓頂部是一整片連續漸層（可重跑）"""
import io, os, re

BASE = r"D:\_____325WWW______21站\petlogic.org"
files = [os.path.join(BASE, f) for f in os.listdir(BASE) if f.endswith(".html")]
files += [os.path.join(BASE, "posts", f) for f in os.listdir(os.path.join(BASE, "posts")) if f.endswith(".html")]

PAT = re.compile(r'</header>\s*(<div class="ph-chips-wrap">[\s\S]*?</div>\s*</div>)', re.M)

n = 0
for p in files:
    s = io.open(p, encoding="utf-8-sig").read()
    if '<div class="ph-chips-wrap">' not in s:
        continue
    m = PAT.search(s)
    if m:
        block = m.group(1)
        s = s[:m.start()] + block + "\n</header>" + s[m.end():]
        io.open(p, "w", encoding="utf-8", newline="\n").write(s)
        n += 1
print("moved into header:", n)
