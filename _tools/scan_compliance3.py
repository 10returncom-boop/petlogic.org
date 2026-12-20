# -*- coding: utf-8 -*-
import io, os, re
BASE = r"D:\_____325WWW______21站\petlogic.org"
PATS = r"預防針|打針|口服|空腹|擦藥|點藥|保健品|保健食品|營養補充品|幾週打|第幾劑|一天(餵|擦|塗)|療效|療程|治|病|症狀|關節炎|腎|泌尿|結石|皮膚病|過敏|嘔吐|腹瀉|發燒|血便"
def files():
    for root, dirs, fs in os.walk(BASE):
        dirs[:] = [d for d in dirs if d not in ("_preview","_backup","_存檔","_tools",".git",".wrangler")]
        for f in fs:
            if f.lower().endswith((".html",)):
                yield os.path.join(root,f)
cnt = {}
for p in files():
    s = io.open(p, encoding="utf-8-sig", errors="ignore").read()
    body = re.sub(r'<script[\s\S]*?</script>|<style[\s\S]*?</style>'," ",s,flags=re.I)
    body = re.sub(r"<[^>]+>"," ",body); body = re.sub(r"\s+"," ",body)
    for m in re.finditer(PATS, body):
        cnt.setdefault(m.group(0), []).append((os.path.relpath(p,BASE), body[max(0,m.start()-70):m.end()+70]))
for k,v in sorted(cnt.items(), key=lambda x:-len(x[1])):
    print("%-6s %d" % (k, len(v)))
print("\n--- 打針/預防針/口服/擦藥/點藥 樣本 ---")
for k in ("預防針","打針","口服","擦藥","點藥","療效","療程"):
    for rel,sn in cnt.get(k,[])[:4]:
        print("<%s> [%s] %s" % (k, rel, sn))
