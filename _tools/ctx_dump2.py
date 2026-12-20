# -*- coding: utf-8 -*-
import io, os, re
BASE = r"D:\_____325WWW______21站\petlogic.org"

def files():
    for root, dirs, fs in os.walk(BASE):
        dirs[:] = [d for d in dirs if d not in ("_preview","_backup","_存檔","_tools",".git",".wrangler")]
        for f in fs:
            if f.lower().endswith((".html",".xml")):
                yield os.path.join(root,f)

def show(word, n=6):
    print("\n===== %s =====" % word)
    k = 0
    for p in files():
        s = io.open(p, encoding="utf-8-sig", errors="ignore").read()
        for m in re.finditer(re.escape(word), s):
            a = max(0, m.start()-110); b = min(len(s), m.end()+110)
            sn = re.sub(r"\s+"," ", s[a:b])
            print("[%s] ...%s..." % (os.path.relpath(p,BASE), sn))
            k += 1
            if k >= n: return

show("保證", 12)
show("抗菌", 8)
show("藥物", 8)
show("疫苗", 8)
show("接種", 8)
