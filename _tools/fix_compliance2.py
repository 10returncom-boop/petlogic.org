# -*- coding: utf-8 -*-
import io, os, re, json
BASE = r"D:\_____325WWW______21站\petlogic.org"
PAIRS = [
    ("可能影響終身健康", "可能影響往後的發育步調"),
    ("打完疫苗才能出門嗎？", "還沒完成接種能出門嗎？"),
    ("不要在疫苗還沒完整時", "不要在預防接種尚未完成時"),
    ("幼犬疫苗出門", "幼犬出門時機"),
    ("遠距醫療", "遠距諮詢"),
]
def walk():
    for root, dirs, files in os.walk(BASE):
        dirs[:] = [d for d in dirs if d not in ("_preview","_backup","_存檔","_tools",".git",".wrangler")]
        for f in files:
            if f.lower().endswith((".html",".xml")):
                yield os.path.join(root,f)
hit = {a:0 for a,_ in PAIRS}
for p in walk():
    s = io.open(p, encoding="utf-8-sig", errors="ignore").read(); o = s
    for a,b in PAIRS:
        c = s.count(a)
        if c: s = s.replace(a,b); hit[a]+=c
    if s != o:
        io.open(p,"w",encoding="utf-8",newline="").write(s)
print("字串替換:", hit)

# 驗證所有 JSON-LD 區塊仍是合法 JSON
bad = 0; total = 0
for p in walk():
    if not p.lower().endswith(".html"): continue
    s = io.open(p, encoding="utf-8-sig", errors="ignore").read()
    for m in re.finditer(r'<script[^>]*application/ld\+json[^>]*>([\s\S]*?)</script>', s, re.I):
        total += 1
        try:
            json.loads(m.group(1))
        except Exception as e:
            bad += 1
            print("JSON-LD 失效:", os.path.relpath(p,BASE), str(e)[:80])
print("JSON-LD 區塊: %d，失效: %d" % (total, bad))
