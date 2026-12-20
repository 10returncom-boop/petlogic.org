# -*- coding: utf-8 -*-
"""掃描全站醫療行為與保障/保證字眼，輸出計數與上下文樣本"""
import io, os, re, json, sys

BASE = r"D:\_____325WWW______21站\petlogic.org"
SKIP_DIRS = ("_preview", "_backup", "_存檔", "_tools", ".git", ".wrangler", "node_modules")

MED = ["醫療", "療效", "治療", "治癒", "根治", "診斷", "處方", "用藥", "藥物", "藥效",
       "劑量", "臨床", "療程", "復健", "手術", "打針", "注射", "抗生素", "類固醇",
       "消炎", "止痛藥", "殺菌", "抗菌", "抗癌", "腫瘤", "疾病", "病症", "生病",
       "預防疾病", "醫學", "病理", "感染", "發炎", "寄生蟲", "驅蟲", "疫苗",
       "獸醫診斷", "看診", "開藥", "保健食品", "療育"]

GUAR = ["保障", "保證", "擔保", "100%", "百分之百", "絕對", "零風險", "無風險",
        "穩賺", "獲利", "報酬", "收益", "必買", "最便宜", "最低價", "第一品牌",
        "no.1", "No.1", "NO.1", "唯一", "永久", "終身", "無效退費", "包退", "療效保證",
        "神效", "特效", "立即見效", "藥到病除"]

def walk():
    for root, dirs, files in os.walk(BASE):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in files:
            if f.lower().endswith((".html", ".xml", ".json", ".md", ".txt")):
                yield os.path.join(root, f)

terms = MED + GUAR
hit = {}
samples = {}
for p in walk():
    try:
        s = io.open(p, encoding="utf-8-sig", errors="ignore").read()
    except Exception as e:
        print("READ FAIL", p, e)
        continue
    if p.lower().endswith(".html"):
        body = re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>", " ", s, flags=re.I)
    else:
        body = s
    for t in terms:
        c = body.count(t)
        if c:
            hit.setdefault(t, {"files": 0, "total": 0})
            hit[t]["files"] += 1
            hit[t]["total"] += c
            samples.setdefault(t, [])
            for m in re.finditer(re.escape(t), body):
                a = max(0, m.start() - 45); b = min(len(body), m.end() + 45)
                samples[t].append((os.path.relpath(p, BASE), re.sub(r"\s+", " ", body[a:b])))
                if len(samples[t]) >= 6:
                    break

for t, v in sorted(hit.items(), key=lambda x: -x[1]["total"]):
    print("%-8s files=%-4d total=%d" % (t, v["files"], v["total"]))
print("\n===== SAMPLES =====")
for t in sorted(hit, key=lambda x: -hit[x]["total"]):
    print("\n### " + t)
    for rel, sn in samples[t][:4]:
        print("  [%s] %s" % (rel, sn))
