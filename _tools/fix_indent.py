# -*- coding: utf-8 -*-
"""修正移除後殘留的縮排（收尾標籤前多餘空白）"""
import io, os, re
BASE = r"D:\_____325WWW______21站\petlogic.org"
SKIP = ("_preview","_backup","_存檔","_tools",".git",".wrangler","node_modules")
c = 0
for root, dirs, files in os.walk(BASE):
    dirs[:] = [d for d in dirs if d not in SKIP]
    for f in files:
        if not f.lower().endswith(".html"):
            continue
        p = os.path.join(root, f)
        s = io.open(p, encoding="utf-8-sig", errors="ignore").read()
        s2 = s.replace('<a href="tags.html">主題標籤</a>\n          </nav>',
                       '<a href="tags.html">主題標籤</a>\n    </nav>')
        s2 = s2.replace('<a href="../tags.html">主題標籤</a>\n          </nav>',
                        '<a href="../tags.html">主題標籤</a>\n    </nav>')
        s2 = s2.replace('<a href="blog.html">熱門文章<span>全部文章</span></a>\n      </div>',
                        '<a href="blog.html">熱門文章<span>全部文章</span></a>\n  </div>')
        s2 = s2.replace('<a href="../blog.html">熱門文章<span>全部文章</span></a>\n      </div>',
                        '<a href="../blog.html">熱門文章<span>全部文章</span></a>\n  </div>')
        if s2 != s:
            io.open(p, "w", encoding="utf-8", newline="").write(s2)
            c += 1
print("修正縮排檔案:", c)
