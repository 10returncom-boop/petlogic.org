import io, os, re
BASE = r"D:\_____325WWW______21站\petlogic.org"
files = [os.path.join(BASE, f) for f in os.listdir(BASE) if f.endswith(".html")]
files += [os.path.join(BASE, "posts", f) for f in os.listdir(os.path.join(BASE, "posts")) if f.endswith(".html")]

pat = re.compile(
    r'(<button[^>]*id="phHotBtn"[^>]*>)熱門(<span class="ph-cv">▾</span></button>)\s*'
    r'<a href="[^"]*blog\.html">文章總覽</a>'
)
done, miss = 0, []
for p in files:
    s = io.open(p, encoding="utf-8-sig").read()
    s2, n = pat.subn(r'\1熱門文章\2', s)
    if n:
        io.open(p, "w", encoding="utf-8", newline="\n").write(s2)
        done += n
    elif 'id="phHotBtn"' in s:
        miss.append(p)
print("merged:", done, "files:", len(files))
print("unmerged:", len(miss), [os.path.basename(x) for x in miss[:5]])
