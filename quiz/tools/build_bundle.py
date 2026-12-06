"""把 data/*.json 打包成 data/bundle.js。
用途：直接從電腦雙擊開啟 index.html（file://）時，瀏覽器不允許讀取 JSON，
app 會改讀這個 bundle。放到 GitHub Pages 時 app 會優先讀 JSON，bundle 只是備用。
validate.py 通過後會自動執行本檔。"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "data")
topics = json.load(open(os.path.join(D, "topics.json"), encoding="utf-8"))
data = {t["id"]: json.load(open(os.path.join(D, t["id"] + ".json"), encoding="utf-8")) for t in topics["topics"]}
legacy = json.load(open(os.path.join(ROOT, "tools", "legacy-map.json"), encoding="utf-8"))
recp = os.path.join(D, "rec.json")
rec = json.load(open(recp, encoding="utf-8")) if os.path.exists(recp) else {}
b = {"topics": topics, "data": data, "legacy": legacy, "rec": rec}
with open(os.path.join(D, "bundle.js"), "w", encoding="utf-8") as f:
    f.write("// 自動產生，請勿手動編輯（tools/build_bundle.py）\nwindow.B2Q_BUNDLE=")
    json.dump(b, f, ensure_ascii=False, separators=(",", ":"))
    f.write(";\n")
print("data/bundle.js 已更新", round(os.path.getsize(os.path.join(D, "bundle.js")) / 1e6, 2), "MB")
