# -*- coding: utf-8 -*-
"""第二輪：聚焦療效/療程/用藥指示/保證句型，排除 CSS 與結構性誤判"""
import io, os, re

BASE = r"D:\_____325WWW______21站\petlogic.org"
SKIP = ("_preview", "_backup", "_存檔", "_tools", ".git", ".wrangler", "node_modules")

PATTERNS = [
    r"療效", r"療程", r"治(療|癒|好|病)", r"根治", r"醫治", r"用藥", r"服藥", r"投藥",
    r"開藥", r"藥膏", r"藥水", r"打針", r"注射", r"抗生素", r"類固醇", r"止痛", r"消炎",
    r"抗發炎", r"排毒", r"提升免疫", r"增強免疫", r"免疫系統", r"保健功效", r"功效",
    r"預防(疾病|生病|感染|結石|腎|關節)", r"改善(疾病|症狀|病情)",
    r"保證(有效|見效|改善|治好|療效)", r"無效退費", r"包退", r"療效保證",
    r"100%\s*(有效|見效|安全|無毒|天然|純)", r"百分之百(有效|安全|無毒)",
    r"絕對(安全|有效|無毒|不會|零)", r"零風險", r"無風險", r"穩賺", r"獲利", r"報酬",
    r"必買", r"唯一(選擇|推薦|有效)", r"第一品牌", r"最低價", r"最便宜",
    r"獸醫(指示|處方|建議用藥)", r"自行(用藥|停藥|加藥)", r"劑量", r"處方",
]

def walk():
    for root, dirs, files in os.walk(BASE):
        dirs[:] = [d for d in dirs if d not in SKIP]
        for f in files:
            if f.lower().endswith((".html", ".xml", ".json")):
                yield os.path.join(root, f)

rows = []
for p in walk():
    s = io.open(p, encoding="utf-8-sig", errors="ignore").read()
    if p.lower().endswith(".html"):
        body = re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>", " ", s, flags=re.I)
        body = re.sub(r'style="[^"]*"', " ", body)
    else:
        body = s
    for pat in PATTERNS:
        for m in re.finditer(pat, body):
            a = max(0, m.start() - 60); b = min(len(body), m.end() + 60)
            sn = re.sub(r"<[^>]+>", " ", body[a:b])
            sn = re.sub(r"\s+", " ", sn).strip()
            rows.append((os.path.relpath(p, BASE), m.group(0), sn))

print("總命中:", len(rows))
seen = set()
for rel, kw, sn in rows:
    k = (rel, kw, sn[:40])
    if k in seen:
        continue
    seen.add(k)
    print("[%s] <%s> %s" % (rel, kw, sn))
