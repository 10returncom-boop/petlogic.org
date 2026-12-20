# -*- coding: utf-8 -*-
"""v7：十大專欄／熱門文章 改為獨立連結，並加入手機 dropdown 選單"""
import io, os, re

BASE = r"D:\_____325WWW______21站\petlogic.org"
files = [os.path.join(BASE, f) for f in os.listdir(BASE) if f.endswith(".html")]
files += [os.path.join(BASE, "posts", f) for f in os.listdir(os.path.join(BASE, "posts")) if f.endswith(".html")]

NAV = """<nav class="ph-nav" aria-label="主選單">
      <a href="{R}index.html">首頁</a>
      <a class="ph-navlink" href="{R}index.html#cats" id="phMegaBtn" aria-expanded="false" aria-controls="phMega">十大專欄<span class="ph-cv">▾</span></a>
      <a class="ph-navlink" href="{R}blog.html" id="phHotBtn" aria-expanded="false" aria-controls="phHot">熱門文章<span class="ph-cv">▾</span></a>
      <a href="{R}index.html#about">關於</a>
    </nav>"""

MBTN = '<button type="button" class="ph-mnav-btn" id="phMnavBtn" aria-expanded="false" aria-controls="phMnav">選單<span class="ph-cv">▾</span></button>'

MPANEL = """<div class="ph-mnav" id="phMnav">
    <a href="{R}index.html">首頁<span>Home</span></a>
    <a href="{R}index.html#cats">十大專欄<span>10 分類</span></a>
    <a href="{R}blog.html">熱門文章<span>全部文章</span></a>
    <a href="{R}index.html#about">關於<span>About</span></a>
  </div>"""

done = changed = 0
for p in files:
    s = io.open(p, encoding="utf-8-sig").read()
    orig = s
    m = re.search(r'<a class="ph-brand" href="([^"]*?)index\.html"', s)
    R = m.group(1) if m else ("" if os.path.dirname(p) == BASE else "../")

    # 1) 導覽列
    s = re.sub(r'<nav class="ph-nav"[\s\S]*?</nav>', NAV.format(R=R), s, count=1)

    # 2) 手機選單鈕（放在漢堡鈕前）
    s = re.sub(r'\s*<button type="button" class="ph-mnav-btn"[\s\S]*?</button>', "", s)
    s = s.replace('<button type="button" class="ph-burger"', MBTN + '\n      <button type="button" class="ph-burger"', 1)

    # 3) 手機選單面板（放在 </header> 前）
    s = re.sub(r'\s*<div class="ph-mnav" id="phMnav">[\s\S]*?</header>', "\n</header>", s)
    s = s.replace("</header>", MPANEL.format(R=R) + "\n</header>", 1)

    if s != orig:
        changed += 1
        io.open(p, "w", encoding="utf-8", newline="\n").write(s)
    done += 1

print("files:", done, "changed:", changed)
