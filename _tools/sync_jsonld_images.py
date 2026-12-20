# -*- coding: utf-8 -*-
"""讓 JSON-LD 的 image 清單與頁面實際使用的圖片一致"""
import io, os, re, json

BASE = r"D:\_____325WWW______21站\petlogic.org"
P = os.path.join(BASE, "posts")
changed, bad = 0, []

for f in sorted(os.listdir(P)):
    if not f.endswith(".html"):
        continue
    p = os.path.join(P, f)
    s = io.open(p, encoding="utf-8-sig").read()

    imgs = re.findall(r'<img(?![^>]*post-card-thumb)[^>]*src="\.\./images/([^"]+)"', s)
    if not imgs:
        continue
    urls = []
    for x in imgs:
        u = "https://petlogic.org/images/" + x
        if u not in urls:
            urls.append(u)
    arr = json.dumps(urls, ensure_ascii=False)

    m = re.search(r'"image"\s*:\s*(\[[^\]]*\]|"[^"]*")', s)
    if not m:
        continue
    if m.group(1).strip() == arr:
        continue
    s = s[:m.start(1)] + arr + s[m.end(1):]

    # 驗證 JSON-LD 仍可解析
    for blk in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        try:
            json.loads(blk)
        except Exception as e:
            bad.append((f, str(e)[:60]))
    io.open(p, "w", encoding="utf-8", newline="\n").write(s)
    changed += 1

print("jsonld image updated:", changed)
print("invalid:", len(bad), bad[:5])
