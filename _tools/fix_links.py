# -*- coding: utf-8 -*-
"""把所有站內相對連結補上 .html；../ 或 ./ 這種目錄連結補 index.html"""
import io, os, re

BASE = r"D:\_____325WWW______21站\petlogic.org"
files = [os.path.join(BASE, f) for f in os.listdir(BASE) if f.endswith(".html")]
files += [os.path.join(BASE, "posts", f) for f in os.listdir(os.path.join(BASE, "posts")) if f.endswith(".html")]

fixed = 0
unresolved = []

for p in files:
    s = io.open(p, encoding="utf-8-sig").read()
    d = os.path.dirname(p)

    def repl(m):
        global fixed
        h = m.group(1)
        if h.startswith(("http", "mailto:", "tel:", "#", "javascript:", "/", "data:")):
            return m.group(0)
        path, tail = h, ""
        for sep in ("#", "?"):
            k = path.find(sep)
            if k >= 0:
                tail = path[k:] + tail
                path = path[:k]
        if not path or os.path.splitext(path)[1]:
            return m.group(0)

        if os.path.exists(os.path.normpath(os.path.join(d, path)) + ".html"):
            fixed += 1
            return 'href="%s.html%s"' % (path, tail)

        if path.rstrip("/").split("/")[-1] in ("..", "."):
            idx = os.path.normpath(os.path.join(d, path, "index.html"))
            if os.path.exists(idx):
                fixed += 1
                return 'href="%sindex.html%s"' % (path if path.endswith("/") else path + "/", tail)

        unresolved.append((os.path.relpath(p, BASE), h))
        return m.group(0)

    s2 = re.sub(r'href="([^"]+)"', repl, s)
    if s2 != s:
        io.open(p, "w", encoding="utf-8", newline="\n").write(s2)

print("fixed hrefs:", fixed)
print("unresolved:", len(unresolved), unresolved[:10])
