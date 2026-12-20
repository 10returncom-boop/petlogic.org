# -*- coding: utf-8 -*-
"""
PetLogic — 每篇文章固定 2 個分析比較表
A 表（依可用資料擇一）：數字速查 / 常見問題速查 / 情境對照
B 表：重點對照（主題段落 × 核心重點 × 行動建議），資料不足時退化為（段落 × 一句話重點）
舊版單張「一表總結」會被移除，改以這兩張表取代。
用法：py build_tables.py --stats | --preview 檔名 | --write
"""
import io, os, re, sys, html

BASE = r"D:\_____325WWW______21站\petlogic.org"
POSTS = os.path.join(BASE, "posts")

UNIT = r"(?:%|％|小時|分鐘|秒|天|週|個月|年|公斤|公克|公分|公釐|毫升|度|℃|次|倍|元|Hz|mg|ml|cc|kcal|大卡|歲)"
NUM = re.compile(r"(\d+(?:[.,]\d+)?)\s*(" + UNIT + r")")
ADVICE = ("建議", "可以", "應該", "最好", "避免", "不要", "需要", "記得", "務必", "優先", "改用", "換成", "檢查", "步驟")
JUNK = ("✅", "⚠️", "❌", "🔴", "🟢")


def clean(s):
    s = re.sub(r"<br\s*/?>", " ", s)
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s).replace("\u3000", " ")
    return re.sub(r"\s+", " ", s).strip()


def div_span(doc, start):
    depth = 0
    for m in re.finditer(r"<div\b|</div>", doc[start:]):
        if m.group(0).startswith("<div"):
            depth += 1
        else:
            depth -= 1
            if depth == 0:
                return start, start + m.end()
    return start, len(doc)


def content_span(doc):
    m = re.search(r'<div class="(?:post-content|article-content)"[^>]*>', doc)
    if not m:
        return None
    i = m.end()
    depth = 1
    for t in re.finditer(r"<div\b|</div>", doc[i:]):
        depth += 1 if t.group(0).startswith("<div") else -1
        if depth == 0:
            return i, i + t.start()
    return i, len(doc)


def strip_old_groups(doc):
    while True:
        m = re.search(r'<div class="zt-cmp-group">', doc)
        if not m:
            return doc
        a, b = div_span(doc, m.start())
        doc = doc[:a] + doc[b:]


def blocks(seg):
    out = []
    for m in re.finditer(r"<(h2|h3|p|li)\b[^>]*>(.*?)</\1>", seg, re.S | re.I):
        txt = clean(m.group(2))
        if len(txt) >= 4 and not txt.startswith(JUNK):
            out.append((m.group(1).lower(), txt))
    return out


def split_sent(t, keep=12):
    raw = [p.strip() for p in re.split(r"(?<=[。！？!?])", t) if p.strip()]
    out = []
    for p in raw:
        if out and len(p) < keep:
            out[-1] += p
        else:
            out.append(p)
    return [p for p in out if len(p) >= 6]


def trim(s, n):
    s = s.strip("，、。；：,;: ")
    if len(s) <= n:
        return s
    cut = s[:n]
    for p in ("，", "、", "；", "。", "：", ","):
        k = cut.rfind(p)
        if k > n * 0.5:
            return cut[:k] + "…"
    return cut + "…"


def numeric_rows(bl):
    rows, seen = [], set()
    for tag, txt in bl:
        if tag in ("h2", "h3"):
            continue
        for s in split_sent(txt):
            m = NUM.search(s)
            if not m or m.start() < 3:
                continue
            subj = re.split(r"[，。；：,;:]", s[:m.start()])[-1]
            subj = re.sub(r"^(而|但|所以|因此|其中|另外|如果|當|在|約|平均|大約|只有|僅|也就是)", "", subj).strip(" 的為是有佔達約")
            if len(subj) < 2 or re.search(r"[0-9]", subj):
                continue
            subj = subj[-14:] if len(subj) > 14 else subj
            val = m.group(0).replace(" ", "")
            rest = s[m.end():].strip("，、；：,;: ")
            rest = re.sub(r"^(，|、|是|為|代表|相當於|等於)", "", rest)
            if len(rest) < 5 or rest in seen:
                continue
            seen.add(rest)
            rows.append((subj, val, trim(rest, 40)))
            if len(rows) >= 4:
                return rows
    return rows


def faq_rows(doc):
    """FAQ 區塊：h3 問句 + 後方第一個 p 當解答"""
    k = -1
    m0 = re.search(r"<h2[^>]*>[^<]*❓", doc)
    if m0:
        k = m0.start()
    elif "❓" in doc:
        k = doc.rfind("❓")
    else:
        k = doc.rfind("常見問題")
    if k < 0:
        return []
    seg = doc[k:]
    e = seg.find("延伸閱讀")
    if e > 0:
        seg = seg[:e]
    rows = []
    for m in re.finditer(r"<h3[^>]*>(.*?)</h3>(.{0,2000}?)</p>", seg, re.S):
        q = clean(m.group(1))
        q = re.sub(r"^[QＱ][：:\s]*", "", q)
        a = clean(m.group(2))
        if len(q) < 4 or len(a) < 8:
            continue
        rows.append((trim(q, 22), trim(split_sent(a)[0], 46)))
        if len(rows) >= 4:
            break
    return rows


def situation_rows(bl):
    rows = []
    for tag, txt in bl:
        if tag != "li":
            continue
        m = re.match(r"^([^：:]{2,14})[：:]\s*(.+)$", txt)
        if not m:
            continue
        rows.append((m.group(1).strip(), trim(m.group(2), 42)))
        if len(rows) >= 4:
            break
    return rows


def section_rows(bl):
    secs, cur = [], None
    for tag, txt in bl:
        if tag == "h2":
            cur = {"t": txt, "p": []}
            secs.append(cur)
        elif cur is not None and tag in ("p", "li"):
            cur["p"].append(txt)
    rows = []
    for s in secs:
        if not s["p"]:
            continue
        sents = split_sent(s["p"][0])
        core = ""
        for x in sents:
            if len(x) >= 14 and not x.rstrip().endswith(("？", "?")):
                core = trim(x, 44)
                break
        if not core and sents:
            core = trim(sents[0], 44)
        if not core:
            continue
        adv = ""
        for t in s["p"][1:] + s["p"][:1]:
            for x in split_sent(t):
                head = x[:8]
                if any(k in head for k in ADVICE) and len(x) >= 12 and x != core:
                    adv = trim(x, 44)
                    break
            if adv:
                break
        title = re.sub(r"^[^\u4e00-\u9fa5A-Za-z0-9（(]+", "", s["t"]).strip()
        if len(title) > 15:
            title = title[:14] + "…"
        rows.append((title, core, adv))
        if len(rows) >= 4:
            break
    return rows


def table(title, sub, head, rows, note=None):
    th = "".join("<th>%s</th>" % h for h in head)
    tr = "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % c for c in r) for r in rows)
    return ('<div class="zt-cmp"><h3 class="zt-cmp-title">%s</h3>'
            '<p class="zt-cmp-sub">%s</p><div class="zt-cmp-wrap">'
            '<table class="zt-table"><thead><tr>%s</tr></thead><tbody>%s</tbody></table>'
            "</div></div>") % (title, sub, th, tr)


def step_rows(bl):
    """h3 小節（步驟型）→ (小節, 做法)"""
    rows, cur = [], None
    for tag, txt in bl:
        if tag == "h3":
            cur = [txt, ""]
            rows.append(cur)
        elif cur and tag == "p" and not cur[1]:
            ss = split_sent(txt)
            if ss:
                cur[1] = trim(ss[0], 44)
    out = [(r[0], r[1]) for r in rows if r[1]]
    return out[:4]


def plan(name):
    """回傳 (doc, parts, 診斷)"""
    path = os.path.join(POSTS, name)
    doc = io.open(path, encoding="utf-8-sig").read()
    # 已手寫兩張好表 → 保留內容、只搬到第一個 h2 之前
    gm = re.search(r'<div class="zt-cmp-group">', doc)
    if gm:
        a, b = div_span(doc, gm.start())
        grp = doc[a:b]
        if grp.count('class="zt-cmp"') == 2:
            doc2 = doc[:a] + doc[b:]
            sp0 = content_span(doc2)
            if not sp0:
                return None, None, "no-content"
            hm0 = re.search(r"<h2\b", doc2[sp0[0]:sp0[1]])
            pos0 = sp0[0] + hm0.start() if hm0 else sp0[0]
            doc2 = doc2[:pos0] + grp + "\n" + doc2[pos0:]
            return doc2, None, "keep"
    doc = strip_old_groups(doc)
    sp = content_span(doc)
    if not sp:
        return None, None, "no-content"
    i, j = sp
    bl = blocks(doc[i:j])
    if len([1 for t, _ in bl if t == "h2"]) < 2:
        return None, None, "too-few-h2"

    parts = ['<div class="zt-cmp-group"><p class="zt-cmp-lead">🧮 兩張表，先懂再往下讀</p>']
    diag = {}

    nrows = numeric_rows(bl)
    frows = faq_rows(doc)
    srows = situation_rows(bl)
    crows = section_rows(bl)
    trows = step_rows(bl)

    if len(nrows) >= 3:
        parts.append(table("📊 數字速查：這篇的關鍵數據",
                           "先把文章裡的關鍵數字抓出來，讀內文時對照著看。",
                           ["觀察指標", "數值", "白話解讀"], nrows[:4]))
        diag["A"] = "num%d" % len(nrows)
    elif len(frows) >= 3:
        parts.append(table("📊 常見問題速查：先找你的問題",
                           "把這篇最常被問到的問題集中起來，答案都只有一句話。",
                           ["常見問題", "一句話解答"], frows[:4]))
        diag["A"] = "faq%d" % len(frows)
    elif len(srows) >= 3:
        parts.append(table("📊 快速盤點：先把情境列出來",
                           "這篇會處理到的情境與觀察重點，先掃一遍再讀細節。",
                           ["情境", "觀察重點"], srows[:4]))
        diag["A"] = "sit%d" % len(srows)
    elif len(crows) >= 3:
        parts.append(table("📊 段落導讀：四段話看懂這篇",
                           "先看每一段在回答什麼問題，再挑你要的段落細讀。",
                           ["段落", "這段在說什麼"], [(r[0], r[1]) for r in crows[:4]]))
        diag["A"] = "read%d" % len(crows)
    else:
        return None, None, "no-A(num%d/faq%d/sit%d/sec%d)" % (len(nrows), len(frows), len(srows), len(crows))

    good = [r for r in crows if r[2]]
    if len(good) >= 3:
        parts.append(table("✅ 重點對照：主題 × 該做什麼",
                           "每一段在講什麼、讀完該做什麼，一張表看完。",
                           ["主題段落", "核心重點", "行動建議"], good[:4]))
        diag["B"] = "adv%d" % len(good)
    elif len(trows) >= 3:
        parts.append(table("🧭 步驟對照：照順序做就好",
                           "把文章裡的操作步驟抽出來，左邊是步驟、右邊是做法。",
                           ["步驟", "具體做法"], trows[:4]))
        diag["B"] = "step%d" % len(trows)
    elif len(crows) >= 3:
        parts.append(table("🗂️ 段落速查：這篇的骨架",
                           "四段話看完文章結構，再決定從哪一段開始細讀。",
                           ["段落", "一句話重點"], [(r[0], r[1]) for r in crows[:4]]))
        diag["B"] = "skel%d" % len(crows)
    else:
        return None, None, "no-B"

    parts.append('<p class="zt-cmp-note">兩張表是導讀，不是結論；真正的判斷依據在下面的段落與引用的研究。</p></div>')
    return doc, "".join(parts), diag


def main():
    files = [f for f in sorted(os.listdir(POSTS)) if f.endswith(".html")]
    if "--preview" in sys.argv:
        name = sys.argv[sys.argv.index("--preview") + 1]
        doc, block, diag = plan(name)
        print("DIAG:", diag)
        if doc:
            print(block[:2600])
        return
    if "--stats" in sys.argv:
        import collections
        c = collections.Counter(); bad = []
        for f in files:
            doc, block, diag = plan(f)
            if doc is None:
                bad.append((f, diag))
            else:
                c[str(diag)] += 1
        print("ok:", sum(c.values()), dict(c))
        print("bad:", len(bad), bad[:10])
        return

    done, failed, kept = 0, [], 0
    for f in files:
        doc, block, diag = plan(f)
        path = os.path.join(POSTS, f)
        if doc is None:
            failed.append((f, diag))
            continue
        if diag == "keep":
            io.open(path, "w", encoding="utf-8", newline="\n").write(doc)
            kept += 1
            continue
        i, j = content_span(doc)
        hm = re.search(r"<h2\b", doc[i:j])
        pos = i + hm.start() if hm else i
        out = doc[:pos] + block + "\n" + doc[pos:]
        io.open(path, "w", encoding="utf-8", newline="\n").write(out)
        done += 1
    print("written:", done, "kept:", kept)
    print("failed:", len(failed), failed[:10])


if __name__ == "__main__":
    main()
