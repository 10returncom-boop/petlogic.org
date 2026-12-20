# -*- coding: utf-8 -*-
import io, os, re
BASE = r"D:\_____325WWW______21站\petlogic.org"
PATS = r"(可以|建議|直接)(餵|塗|擦|服用|吃藥|用藥|打)|藥浴|滴劑|驅蟲|偏方|食療|消炎|止痛|抗生素|類固醇|打疫苗|接種|結紮|洗牙|手術|麻醉|開刀|驗血|X光|超音波檢查|疫苗|治療|劑量|抗菌|藥物|生病|疾病|感染|處方"
for f in ["dog-city-noise.html", "posts/post-008.html", "posts/post-009.html", "posts/post-049.html",
          "puppy-kitten-growth.html", "posts/post-007.html", "posts/post-084.html",
          "exotic-species-chronicles.html", "posts/post-002.html", "posts/post-011.html",
          "pet-goods-picks.html", "posts/post-101.html", "dog-training-science.html"]:
    p = os.path.join(BASE, f.replace("/", os.sep))
    if not os.path.exists(p):
        print("MISSING", f); continue
    s = io.open(p, encoding="utf-8-sig", errors="ignore").read()
    body = re.sub(r'<script[\s\S]*?</script>|<style[\s\S]*?</style>', " ", s, flags=re.I)
    body = re.sub(r"<[^>]+>", " ", body)
    body = re.sub(r"\s+", " ", body)
    print("\n######## " + f)
    done = set()
    for m in re.finditer(PATS, body):
        key = body[max(0, m.start()-30):m.end()+30]
        if any(key[:25] in d for d in done):
            continue
        done.add(key)
        a = max(0, m.start()-90); b = min(len(body), m.end()+90)
        print("  <%s> ...%s..." % (m.group(0), body[a:b]))
