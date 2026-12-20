# -*- coding: utf-8 -*-
"""
PetLogic v2 — 全站版型套用
1. 置換 header / footer / 麵包屑
2. 注入 site-v2.css、megamenu.css、site-v2.js
用法：py build_pages.py [--dry]
"""
import io, os, re, sys, json, html

BASE = r"D:\_____325WWW______21站\petlogic.org"
DRY = "--dry" in sys.argv

# ---------- 讀 DATA，建立文章 → 分類對照 ----------
nav = io.open(os.path.join(BASE, "js", "megamenu.js"), encoding="utf-8").read()
m = re.search(r"var DATA = (\[.*?\]);\s*\n", nav, re.S)
DATA = json.loads(m.group(1))
POST2CAT = {}
for cat in DATA:
    for g in cat["groups"]:
        for p in g["posts"]:
            POST2CAT[os.path.basename(p["h"]).lower()] = cat

CAT_PAGES = {c["page"].lower(): c for c in DATA}

HEADER = """<header class="ph-header" id="phHeader">
  <div class="ph-bar">
    <a class="ph-brand" href="{R}index.html" aria-label="PetLogic 寵物知識百科 首頁">
      <span class="ph-mark" aria-hidden="true">🐾</span>
      <span class="ph-brand-t"><b>PetLogic</b><i>寵物知識百科</i></span>
    </a>
    <nav class="ph-nav" aria-label="主選單">
      <a href="{R}index.html">首頁</a>
      <button type="button" class="ph-navlink" id="phMegaBtn" aria-expanded="false" aria-controls="phMega">十大專欄<span class="ph-cv">▾</span></button>
      <button type="button" class="ph-navlink" id="phHotBtn" aria-expanded="false" aria-controls="phHot">熱門<span class="ph-cv">▾</span></button>
      <a href="{R}blog.html">文章總覽</a>
      <a href="{R}index.html#about">關於</a>
    </nav>
    <div class="ph-tools">
      <a class="ph-cta" href="{R}blog.html">開始探索<em>→</em></a>
      <button type="button" class="ph-burger" id="phBurger" aria-label="開啟分類目錄">☰</button>
    </div>
  </div>
  <div class="ph-panel ph-mega" id="phMega" hidden></div>
  <div class="ph-panel ph-hot" id="phHot" hidden></div>
</header>
<div class="ph-chips" id="phChips" aria-label="十大專欄快速連結"></div>
"""

FOOTER = """<footer class="ph-footer">
  <div class="ph-f-inner">
    <div class="ph-f-top">
      <div class="ph-f-brand">
        <a class="ph-brand" href="{R}index.html" aria-label="PetLogic 寵物知識百科 首頁">
          <span class="ph-mark" aria-hidden="true">🐾</span>
          <span class="ph-brand-t"><b>PetLogic</b><i>寵物知識百科</i></span>
        </a>
        <p>十大深度專欄，用實驗、數據與研究文獻理解毛孩。每一篇都標明依據來源，難用的商品會直接寫出來。</p>
        <div class="ph-f-soc">
          <a href="https://www.facebook.com/petlogic.org" aria-label="Facebook" rel="noopener">FB</a>
          <a href="https://www.instagram.com/petlogic_org" aria-label="Instagram" rel="noopener">IG</a>
          <a href="https://www.youtube.com/@petlogic_org" aria-label="YouTube" rel="noopener">YT</a>
        </div>
      </div>
      <div class="ph-f-col">
        <h4>行為與訓練</h4>
        <a href="{R}cat-behavior-lab.html">🐱 貓行為實驗室</a>
        <a href="{R}dog-training-science.html">🐕 狗訓練科學</a>
        <a href="{R}puppy-kitten-growth.html">🌱 幼犬幼貓成長誌</a>
      </div>
      <div class="ph-f-col">
        <h4>健康、營養與選物</h4>
        <a href="{R}pet-nutrition-lab.html">🥼 寵物營養實驗室</a>
        <a href="{R}senior-pet-studies.html">🧓 高齡寵物學</a>
        <a href="{R}pet-product-science.html">🛒 寵物商品科學</a>
        <a href="{R}pet-goods-picks.html">🛍️ 順寵好物推薦</a>
      </div>
      <div class="ph-f-col">
        <h4>文化與生活</h4>
        <a href="{R}exotic-species-chronicles.html">🦎 異寵物種誌</a>
        <a href="{R}pets-and-city.html">🏙️ 寵物與城市</a>
        <a href="{R}pet-culture.html">📜 寵物文化誌</a>
        <a href="{R}blog.html">📚 文章總覽</a>
      </div>
    </div>
    <div class="ph-f-sub">
      <div>
        <h4>把毛孩的每一天，變成可觀察的數據</h4>
        <p>訂閱 RSS 取得最新實測報告；有問題也可以直接找我們。</p>
      </div>
      <div class="ph-f-btns">
        <a href="{R}rss.xml">📡 訂閱 RSS</a>
        <a class="ghost" href="tel:+886968222201">☎ 0968-222201</a>
        <a class="ghost" href="{R}index.html#about">LINE：g-FTLSqJAR</a>
      </div>
    </div>
    <div class="ph-f-bottom">
      <div class="ph-f-links">
        <a href="{R}index.html">首頁</a>
        <a href="{R}blog.html">文章總覽</a>
        <a href="{R}sitemap.xml">網站地圖</a>
        <a href="{R}rss.xml">RSS</a>
      </div>
      <p>© <span id="current-year">2026</span> PetLogic 寵物知識百科 · 設計規劃開發：舒安境 · 內容僅供飼養知識參考，不構成醫療建議</p>
    </div>
  </div>
</footer>
"""

CRUMB = """<nav class="ph-crumb" aria-label="麵包屑"><ol>
<li><a href="{R}index.html">首頁</a></li>
{mid}
<li aria-current="page"><span>{title}</span></li>
</ol></nav>
"""


def crumb(r, mid_links, title):
    mid = "".join('<li><a href="%s">%s</a></li>' % (r + href, label) for href, label in mid_links)
    return CRUMB.format(R=r, mid=mid, title=html.escape(title, quote=False))


def h1_of(doc):
    m = re.search(r"<h1[^>]*>(.*?)</h1>", doc, re.S)
    if not m:
        return ""
    txt = re.sub(r"<[^>]+>", "", m.group(1))
    return html.unescape(txt).strip()


def process(path, rel_root, kind, cat=None):
    doc = io.open(path, encoding="utf-8-sig").read()
    orig = doc

    # 1) header
    doc = re.sub(r'<header class="site-header"[\s\S]*?</header>',
                 lambda _m: HEADER.format(R=rel_root), doc, count=1)

    # 2) 舊麵包屑移除
    doc = re.sub(r'<nav aria-label="麵包屑"[\s\S]*?</nav>\s*', "", doc, count=1)

    # 3) footer
    doc = re.sub(r'<footer class="site-footer[\s\S]*?</footer>',
                 lambda _m: FOOTER.format(R=rel_root), doc, count=1)

    # 3.5) 清掉舊的 | 分隔 span
    doc = doc.replace("<span>|</span>", "")

    # 4) 麵包屑（首頁除外；已存在則略過）
    if kind != "home" and 'class="ph-crumb"' not in doc:
        if kind == "post":
            title = h1_of(doc)
            mid = [("%s.html" % cat["page"].replace(".html", ""), "%s %s" % (cat["icon"], cat["name"]))]
        elif kind == "cat":
            title = cat["name"]
            mid = []
        else:
            title = "文章總覽"
            mid = []
        mc = re.search(r"<main[^>]*>", doc)
        if mc:
            doc = doc[:mc.end()] + "\n" + crumb(rel_root, mid, title) + doc[mc.end():]

    # 5) CSS / JS
    css_style = re.search(r'<link rel="stylesheet" href="([^"]*)style\.css[^"]*">', doc)
    if css_style:
        d = css_style.group(1).rsplit("/", 1)[0]
        add = ('<link id="pl-megamenu-css" rel="stylesheet" href="{d}/megamenu.css?v=20261219v2">\n'
               '<link rel="stylesheet" href="{d}/site-v2.css?v=20261219v2">').format(d=d)
        if "site-v2.css" not in doc:
            doc = doc[:css_style.end()] + "\n" + add + doc[css_style.end():]
    if "js/site-v2.js" not in doc:
        doc = doc.replace("</body>", '<script src="%sjs/site-v2.js?v=20261219v2" defer></script>\n</body>' % rel_root)
    doc = re.sub(r'megamenu\.js\?v=[^"]*', "megamenu.js?v=20261219v2", doc)

    if doc != orig and not DRY:
        io.open(path, "w", encoding="utf-8", newline="\n").write(doc)
    return doc != orig


def main():
    changed = 0
    files = []
    for name in sorted(os.listdir(BASE)):
        if name.endswith(".html"):
            files.append((os.path.join(BASE, name), "", name.lower()))
    for name in sorted(os.listdir(os.path.join(BASE, "posts"))):
        if name.endswith(".html"):
            files.append((os.path.join(BASE, "posts", name), "../", name.lower()))

    for path, r, fname in files:
        base = os.path.basename(path)
        if base == "index.html" and r == "":
            kind, cat = "home", None
        elif base in CAT_PAGES:
            kind, cat = "cat", CAT_PAGES[base]
        elif base == "blog.html":
            kind, cat = "page", None
        elif base == "404.html":
            kind, cat = "page", None
        else:
            kind = "post"
            cat = POST2CAT.get(base)
            if cat is None:
                doc = io.open(path, encoding="utf-8-sig").read()
                mm = re.search(r'<span class="post-category">([^<]*)</span>', doc)
                label = mm.group(1) if mm else "寵物知識"
                cat = {"name": label, "icon": "", "page": "blog.html"}
        if process(path, r, kind, cat):
            changed += 1
    print("changed:", changed, "dry" if DRY else "")


main()
