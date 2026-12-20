import io, os, glob
BASE = r"D:\_____325WWW______21站\petlogic.org"
OLD, NEW = "寵物知識百科", "毛毛邏輯"
targets = []
targets += glob.glob(os.path.join(BASE, "*.html"))
targets += glob.glob(os.path.join(BASE, "posts", "*.html"))
targets += glob.glob(os.path.join(BASE, "*.xml"))
targets += glob.glob(os.path.join(BASE, "js", "*.js"))

total, touched = 0, 0
for p in targets:
    try:
        s = io.open(p, encoding="utf-8-sig").read()
    except UnicodeDecodeError:
        continue
    n = s.count(OLD)
    if n:
        io.open(p, "w", encoding="utf-8", newline="\n").write(s.replace(OLD, NEW))
        total += n
        touched += 1
print("replaced:", total, "files:", touched, "scanned:", len(targets))
