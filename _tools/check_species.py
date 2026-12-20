# -*- coding: utf-8 -*-
import io, os, re, json

BASE = r"D:\_____325WWW______21站\petlogic.org"
P = os.path.join(BASE, "posts")

HERO = {
 12:"cat",13:"cat",14:"cat",15:"cat",16:"cat",17:"cat",18:"cat",19:"cat",20:"cat",
 21:"dog",22:"dog",23:"dog",24:"dog",25:"dog",26:"dog",27:"dog",28:"dog",29:"dog",
 30:"cat",31:"cat",32:"neutral",33:"neutral",34:"cat",35:"neutral",36:"neutral",
 37:"cat",38:"cat",39:"cat",40:"dog",41:"dog",42:"dog",43:"dog",44:"cat",45:"dog",
 46:"dog",47:"dog",48:"both",49:"cat",50:"dog",51:"cat",52:"dog",53:"cat",54:"dog",
 55:"cat",56:"dog",57:"exotic",58:"exotic",59:"exotic",60:"exotic",61:"exotic",
 62:"cat",63:"exotic",64:"exotic",65:"exotic",66:"dog",67:"both",68:"dog",69:"cat",
 70:"dog",71:"dog",72:"dog",73:"dog",74:"cat",75:"cat",76:"cat",77:"dog",78:"neutral",
 79:"cat",80:"dog",81:"cat",82:"dog",83:"cat",84:"neutral",85:"neutral",86:"neutral",
 87:"cat",88:"cat",89:"dog",90:"neutral",91:"neutral",92:"neutral",93:"neutral",
 94:"cat",95:"neutral",96:"cat",97:"cat",98:"dog",99:"neutral",100:"cat",101:"neutral",
}
OTHER = {
 "article-cat-alone-home.webp":"cat","article-cat-food-test.webp":"neutral",
 "article-cat-history-temple-sofa.webp":"cat","article-cat-litter-comparison.webp":"cat",
 "article-cat-purring.webp":"cat","article-dog-clicker-training.webp":"dog",
 "article-dog-park-design.webp":"dog","article-leopard-gecko.webp":"exotic",
 "article-pet-products-recommendation.webp":"neutral","article-puppy-development.webp":"dog",
 "article-senior-dog-dementia.webp":"dog","cat-japanese-room.webp":"cat",
 "cat-kitten-paw-up.webp":"cat","cat-lion-costume.webp":"cat","cat-roof-sleeping.webp":"cat",
 "category-cat-behavior-lab.webp":"cat","category-exotic-pets.webp":"exotic",
 "category-pet-culture.webp":"cat","category-pet-nutrition-science.webp":"neutral",
 "category-pets-and-city.webp":"dog","dog-pet-stroller.webp":"dog",
}

def cls(src):
    n = src.split("/")[-1]
    m = re.search(r"hero-post-(\d+)\.webp", n)
    if m:
        return HERO.get(int(m.group(1)), "?")
    return OTHER.get(n, "?")

def topic(title, fname):
    t = title + " " + fname
    if any(k in t for k in ("貓", "喵")) and any(k in t for k in ("狗", "犬")):
        return "both"
    for kws, c in ((("貓", "喵"), "cat"), (("狗", "犬", "汪"), "dog"),
                   (("兔", "倉鼠", "蜜袋鼯", "蜥", "蛇", "龜", "鳥", "鸚鵡", "爬蟲", "異寵", "昆蟲", "守宮"), "exotic")):
        if any(k in t for k in kws):
            return c
    return "?"

def ok(tc, ic):
    if tc == "?": return True
    if ic == "neutral": return True
    if tc == "both": return ic in ("cat", "dog", "both")
    if ic == "both": return True
    return tc == ic

rows = []
for f in sorted(os.listdir(P)):
    if not f.endswith(".html"): continue
    s = io.open(os.path.join(P, f), encoding="utf-8-sig").read()
    title = re.sub(r"<[^>]+>", "", re.search(r"<title>(.*?)</title>", s, re.S).group(1)).split("｜")[0].strip()
    tc = topic(title, f)
    imgs = re.findall(r'<img(?![^>]*post-card-thumb)[^>]*src="\.\./images/([^"]+)"', s)
    for i, src in enumerate(imgs):
        ic = cls(src)
        if not ok(tc, ic):
            rows.append((f, title[:30], tc, src, ic))

print("非縮圖 mismatch:", len(rows))
for r in rows:
    print("  %-28s %-30s %-6s <- %-24s(%s)" % r)
json.dump(rows, io.open(os.path.join(BASE, "_tools", "mismatch.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
