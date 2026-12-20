# -*- coding: utf-8 -*-
import io, os, re
BASE = r"D:\_____325WWW______21站\petlogic.org"
WORDS = ["空腹","保健品","過敏","關節炎","泌尿","腎","症狀","預防針","打針"]
def files():
    for root, dirs, fs in os.walk(BASE):
        dirs[:] = [d for d in dirs if d not in ("_preview","_backup","_存檔","_tools",".git",".wrangler")]
        for f in fs:
            if f.lower().endswith(".html"):
                yield os.path.join(root,f)
for w in WORDS:
    print("\n===== %s =====" % w)
    n=0
    for p in files():
        s = io.open(p, encoding="utf-8-sig", errors="ignore").read()
        for m in re.finditer(re.escape(w), s):
            a=max(0,m.start()-90); b=min(len(s),m.end()+90)
            sn=re.sub(r"\s+"," ", re.sub(r"<[^>]+>"," ", s[a:b]))
            print("[%s] ...%s..." % (os.path.relpath(p,BASE), sn))
            n+=1
            if n>=5: break
        if n>=5: break
