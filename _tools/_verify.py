import io, os, re
BASE = r"D:\_____325WWW______21站\petlogic.org\posts"
bad = []
cnt = {}
for f in sorted(os.listdir(BASE)):
    if not f.endswith(".html"):
        continue
    s = io.open(os.path.join(BASE, f), encoding="utf-8-sig").read()
    n = s.count('class="zt-cmp"')
    g = s.count('class="zt-cmp-group"')
    cnt[n] = cnt.get(n, 0) + 1
    if n != 2 or g != 1:
        bad.append((f, n, g))
print("files:", sum(cnt.values()), "table-count dist:", cnt)
print("bad:", len(bad), bad[:8])
# 檢查表格是否在第一個 h2 之前
off = []
for f in sorted(os.listdir(BASE)):
    if not f.endswith(".html"):
        continue
    s = io.open(os.path.join(BASE, f), encoding="utf-8-sig").read()
    i = s.find('<div class="zt-cmp-group">')
    j = s.find("<h2", s.find('class="article-content"') if 'article-content' in s else s.find('post-content'))
    if i < 0 or (j > 0 and i > j):
        off.append(f)
print("not-before-first-h2:", len(off), off[:8])
