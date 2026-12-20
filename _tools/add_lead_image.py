# -*- coding: utf-8 -*-
"""每篇文章最前面插入一張主視覺（post-lead）
- 優先使用 images/hero-post-NNN.webp
- 其次使用第一個內文圖
- 最後回退 category-*.webp
用法：py add_lead_image.py [--write]
"""
import io, os, re, sys

BASE = r"D:\_____325WWW______21站\petlogic.org"
POSTS = os.path.join(BASE, "posts")
IMG = os.path.join(BASE, "images")

CAT_MAP = {
    "貓行為實驗室": "category-cat-behavior-lab.webp",
    "狗訓練科學": "category-cat-behavior-lab.webp",
    "寵物營養實驗室": "category-pet-nutrition-science.webp",
    "高齡寵物學": "category-pet-nutrition-science.webp",
    "幼犬幼貓成長誌": "category-cat-behavior-lab.webp",
    "異寵物種誌": "category-exotic-pets.webp",
    "寵物與城市": "category-pets-and-city.webp",
    "寵物文化誌": "category-pet-culture.webp",
    "寵物商品科學": "category-pet-nutrition-science.webp",
    "順寵好物推薦": "category-pet-nutrition-science.webp",
}

WRITE = "--write" in sys.argv


def pick_image(name, html):
    m = re.match(r"post-(\d+)\.html$", name)
    if m:
        hero = "hero-post-%s.webp" % m.group(1)
        if os.path.exists(os.path.join(IMG, hero)):
            return "../images/" + hero
    body = html
    mi = re.search(r'<div class="post-content">', html)
    if mi:
        body = html[mi.end():]
    first = re.search(r'<img[^>]+src="([^"]+)"', body)
    if first:
        return first.group(1)
    cat = re.search(r'<span class="post-category">(.*?)</span>', html)
    if cat:
        key = cat.group(1).split(" ")[-1]
        if key in CAT_MAP:
            return "../images/" + CAT_MAP[key]
    return None




def dedupe(html):
    m = re.search(r'<figure class="post-lead">.*?</figure>', html, re.S)
    if not m:
        return html, 0
    src = re.search(r'src="([^"]+)"', m.group(0)).group(1)
    start = m.end()
    pos = html.find(src, start)
    if pos == -1:
        return html, 0
    fs = html.rfind("<figure", 0, pos)
    fe = html.find("</figure>", pos)
    if fs != -1 and fe != -1 and fs >= start - 12:
        return html[:fs] + html[fe + len("</figure>"):], 1
    is_ = html.rfind("<img", 0, pos + 5)
    ie = html.find(">", pos)
    if is_ != -1 and ie != -1:
        return html[:is_] + html[ie + 1:], 1
    return html, 0


def main():
    changed = 0
    skipped = 0
    noimg = []
    for fn in sorted(os.listdir(POSTS)):
        if not re.match(r"post-\d+\.html$", fn):
            continue
        p = os.path.join(POSTS, fn)
        html = io.open(p, encoding="utf-8-sig").read()
        if 'class="post-lead"' in html:
            skipped += 1
            continue
        src = pick_image(fn, html)
        if not src:
            noimg.append(fn)
            continue
        mt = re.search(r'<h1 class="post-title">(.*?)</h1>', html)
        title = re.sub(r"<[^>]+>", "", mt.group(1)).strip() if mt else ""
        fig = ('\n    <figure class="post-lead">'
               '<img src="%s" alt="%s" loading="eager" decoding="async">'
               "</figure>\n" % (src, title.replace('"', "&quot;")))
        new, n = re.subn(r'(<div class="(?:post-content|article-content)"[^>]*>)', lambda m: m.group(1) + fig, html, count=1)
        if n:
            new, d = dedupe(new)
            changed += 1
            if WRITE:
                io.open(p, "w", encoding="utf-8", newline="\n").write(new)
    print("changed:", changed, "kept:", skipped, "noimg:", noimg)


if __name__ == "__main__":
    main()
