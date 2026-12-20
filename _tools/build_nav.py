# -*- coding: utf-8 -*-
"""以舊版 megamenu.js 的 DATA 資料，組出新版 megamenu.js"""
import re, io, os

BASE = r"D:\_____325WWW______21站\petlogic.org"
old = io.open(os.path.join(BASE, "js", "megamenu.js"), encoding="utf-8-sig").read()
m = re.search(r"var DATA = (\[.*?\]);\s*\n", old, re.S)
assert m, "DATA not found"
data = m.group(1)
print("DATA length:", len(data))

new = io.open(os.path.join(BASE, "js", "megamenu.new.js"), encoding="utf-8").read()
new = new.replace("/*__DATA__*/", data)
assert "/*__DATA__*/" not in new
io.open(os.path.join(BASE, "js", "megamenu.js"), "w", encoding="utf-8", newline="\n").write(new)
print("written megamenu.js", len(new))
