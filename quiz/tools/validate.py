#!/usr/bin/env python3
"""檢查題庫 JSON 是否符合 SCHEMA.md。

用法：
  python3 tools/validate.py            # 一般檢查
  python3 tools/validate.py --public   # 另外統計例句來源
"""
import json, re, sys, os, pathlib
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
KINDS = {"vocab", "collocation", "preposition", "confusable", "verb-form", "word-family",
         "connector", "cloze", "grammar", "redemittel", "translate", "reading"}
GLOSS_KEYS = {"zh", "en", "ex", "exZh", "exSrc", "note", "pos", "src", "de"}
Q_KEYS = {"id", "srcq", "kind", "prompt", "sub", "q", "hint", "passage", "opts", "ans", "why",
          "gloss", "legacy", "added"}

errors, warnings = [], []
def err(m): errors.append(m)
def warn(m): warnings.append(m)

reg = json.loads((DATA / "topics.json").read_text(encoding="utf8"))
group_ids = {g["id"] for g in reg["groups"]}
all_ids, texts, notes_examples = set(), Counter(), 0

for t in reg["topics"]:
    tid = t["id"]
    if t["group"] not in group_ids:
        err(f"topics.json: {tid} 的 group「{t['group']}」不存在")
    f = DATA / f"{tid}.json"
    if not f.exists():
        err(f"缺少 {f.name}"); continue
    doc = json.loads(f.read_text(encoding="utf8"))
    if doc.get("topic") != tid:
        err(f"{f.name}: topic 欄位應為 {tid}")
    qs = doc.get("questions", [])
    if t.get("count") != len(qs):
        warn(f"topics.json: {tid} 的 count={t.get('count')}，實際 {len(qs)} 題（請更新）")
    subs = {s["id"] for s in t.get("subs", [])}
    last_n = 0
    for q in qs:
        qid = q.get("id", "?")
        where = f"{f.name} {qid}"
        extra = set(q) - Q_KEYS
        if extra: err(f"{where}: 未定義的欄位 {sorted(extra)}")
        m = re.fullmatch(rf"{re.escape(tid)}-(\d{{4}})", qid)
        if not m: err(f"{where}: id 格式應為 {tid}-0001")
        else:
            n = int(m.group(1))
            if n <= last_n: err(f"{where}: id 沒有依序遞增（新題只能加在檔案最後）")
            last_n = n
        if qid in all_ids: err(f"{where}: id 重複")
        all_ids.add(qid)
        if q.get("kind") not in KINDS: err(f"{where}: kind「{q.get('kind')}」不在清單內")
        if q.get("sub") and subs and q["sub"] not in subs:
            err(f"{where}: sub「{q['sub']}」沒有列在 topics.json 的 subs")
        opts = q.get("opts", [])
        if not 2 <= len(opts) <= 4: err(f"{where}: 選項數應為 2–4 個")
        if len(set(opts)) != len(opts): err(f"{where}: 選項重複")
        if not isinstance(q.get("ans"), int) or not 0 <= q["ans"] < len(opts):
            err(f"{where}: ans 超出選項範圍")
        if q.get("kind") not in ("translate", "reading") and "___" not in q.get("q", ""):
            err(f"{where}: 題目缺少空格 ___")
        if not q.get("why"): err(f"{where}: 缺少講解 why")
        gl = q.get("gloss", [])
        if len(gl) != len(opts): err(f"{where}: gloss 數量應與選項相同")
        for i, g in enumerate(gl):
            if set(g) - GLOSS_KEYS: err(f"{where}: gloss[{i}] 有未定義欄位 {sorted(set(g)-GLOSS_KEYS)}")
            if not g.get("zh"): err(f"{where}: gloss[{i}] 缺少中文解釋 zh")
            if g.get("exSrc") == "notes": notes_examples += 1
        key = re.sub(r"\s+", " ", q.get("q", "")).strip().lower()
        texts[key] += 1

for k, c in texts.items():
    if c > 1: warn(f"題目文字重複 {c} 次：{k[:60]}")

print(f"共 {len(all_ids)} 題，{len(reg['topics'])} 個主題")
if "--public" in sys.argv:
    print(f"例句來源：{notes_examples} 句取自學習網站（exSrc=notes）")
for w in warnings: print("⚠️ ", w)
for e in errors: print("❌", e)
print("✓ 通過" if not errors else f"✗ {len(errors)} 個錯誤")
if not errors:
    import subprocess
    subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_bundle.py")])
sys.exit(1 if errors else 0)
