# -*- coding: utf-8 -*-
"""清掉移除後留下的純空白行"""
import io, os, re
BASE = r"D:\_____325WWW______21站\petlogic.org"
SKIP = ("_preview","_backup","_存檔","_tools",".git",".wrangler","node_modules")
n = 0; c = 0
for root, dirs, files in os.walk(BASE):
    dirs[:] = [d for d in dirs if d not in SKIP]
    for f in files:
        if not f.lower().endswith(".html"):
            continue
        p = os.path.join(root, f)
        s = io.open(p, encoding="utf-8-sig", errors="ignore").read()
        s2 = re.sub(r"\n[ \t]+\n", "\n", s)
        if s2 != s:
            io.open(p, "w", encoding="utf-8", newline="").write(s2)
            c += 1
print("清理檔案:", c)
