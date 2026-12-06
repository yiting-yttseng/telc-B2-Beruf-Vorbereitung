"""題庫完整度稽核：python3 tools/audit.py [主題id]
列出每個主題的選項解說還缺什麼（pos 詞性 / zh 缺中文 / en 英文 / ex 例句 / exZh 例句翻譯 / 例句不含該選項）。
加 -v 顯示前幾筆缺漏的題號。"""
import json, glob, os, re, sys, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CJK = re.compile(r"[一-鿿]")
want = [a for a in sys.argv[1:] if not a.startswith("-")]; verbose = "-v" in sys.argv
tot = collections.Counter(); rows = []
for f in sorted(glob.glob(os.path.join(ROOT, "data", "*.json"))):
    t = os.path.basename(f)[:-5]
    if t in ("topics",) or (want and t not in want): continue
    d = json.load(open(f, encoding="utf-8")); c = collections.Counter(); ex = collections.defaultdict(list)
    for q in d["questions"]:
        for o, g in zip(q["opts"], q["gloss"]):
            c["opts"] += 1
            de = bool(re.search(r"[A-Za-zÄÖÜäöüß]{2}", o))
            def bad(k): c[k] += 1; ex[k].append(q["id"])
            if not g.get("pos"): bad("缺詞性")
            if not CJK.search(g.get("zh", "")): bad("缺中文")
            if not g.get("en"): bad("缺英文")
            if not g.get("ex"): bad("缺例句")
            elif not g.get("exZh"): bad("缺例句翻譯")
            elif de and q["kind"] not in ("translate", "reading"):
                stem = o.split(" … ")[0].lower()[:max(3, len(o) - 3)]
                if stem not in g["ex"].lower() and not g.get("note"): bad("例句不含選項")
            if not de and not g.get("de"): bad("中文選項缺德文")
    rows.append((t, c, ex)); tot.update(c)
for t, c, ex in rows:
    miss = {k: v for k, v in c.items() if k != "opts"}
    print(f"{t:10s} 選項 {c['opts']:5d}  " + ("✓ 完整" if not miss else "  ".join(f"{k} {v}" for k, v in miss.items())))
    if verbose:
        for k, ids in ex.items(): print("    ", k, ids[:8])
print("—" * 40); print("合計 選項", tot["opts"], {k: v for k, v in tot.items() if k != "opts"})
