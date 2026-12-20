# -*- coding: utf-8 -*-
"""移除導覽中的「關於」項目（桌機主選單 + 手機選單），保留頁面 #about 區塊"""
import io, os

BASE = r"D:\_____325WWW______21站\petlogic.org"
SKIP = ("_preview", "_backup", "_存檔", "_tools", ".git", ".wrangler", "node_modules")

TARGETS = [
    '<a href="index.html#about">關於</a>\n',
    '<a href="../index.html#about">關於</a>\n',
    '<a href="index.html#about">關於<span>About</span></a>\n',
    '<a href="../index.html#about">關於<span>About</span></a>\n',
    # 無換行的情況
    '      <a href="index.html#about">關於</a>',
    '      <a href="../index.html#about">關於</a>',
    '    <a href="index.html#about">關於<span>About</span></a>',
    '    <a href="../index.html#about">關於<span>About</span></a>',
]

def walk():
    for root, dirs, files in os.walk(BASE):
        dirs[:] = [d for d in dirs if d not in SKIP]
        for f in files:
            if f.lower().endswith(".html"):
                yield os.path.join(root, f)

changed = 0
total = 0
for p in walk():
    s = io.open(p, encoding="utf-8-sig", errors="ignore").read()
    o = s
    for t in TARGETS:
        c = s.count(t)
        if c:
            s = s.replace(t, "")
            total += c
    # 收尾：若留下空行堆疊，壓成單一空行
    s = s.replace("\n\n\n", "\n\n")
    if s != o:
        io.open(p, "w", encoding="utf-8", newline="").write(s)
        changed += 1
print("移除錨點數:", total, "｜改動檔案:", changed)

# 驗證殘留
left = 0
for p in walk():
    s = io.open(p, encoding="utf-8-sig", errors="ignore").read()
    for m in ('href="../index.html#about">關於<', 'href="index.html#about">關於<'):
        left += s.count(m)
print("殘留導覽關於連結:", left)
