"""產生 data/rec.json（推薦題清單）。執行：python3 tools/make_rec.py
 teacher = 老師推薦：NVV 頁面標「★ 重點」的 45 個搭配（tools/rec-teacher-nvv.json），對應到 ws-nvv 的題目
 mine    = 我的推薦：口說對話 sp-dialog 全部（Yi-Ting 自己寫的句子）；App 內按 ★ 收藏的題目會動態加入
 ai      = AI 推薦：Claude 依 B2 職場考試的常用度挑選（下方 AI_PICKS，只挑精選的）
AI_PICKS 的數字是題號後四位。尚未挑選的主題：ws-klett、ws-wf、ws-unreg、le-einw、mt-vok。"""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load(t): return json.load(open(os.path.join(ROOT, "data", t + ".json"), encoding="utf-8"))["questions"]
AI_PICKS = {
 "sb-konn": [1,2,3,4,5,6,7,8,10,11,15,19,21,23,47,74,78,82,83,85,88,91],
 "ws-arbeit": [1,5,6,7,19,26,29,30,31,38,39,40,41,42,51],
 "ws-upgrade": [4,5,6,7,8,9,12,17,20,22,25,33,35,36,43,44],
 "ws-verw": [1,2,5,6,8,9],
 "sr-gram": [1,3,4,6,7,8,9,12,19,22,23,25,28,39,40,47,53,57,58,62,63,72,76,78,79,81,87],
 "sr-beschw": [2,4,5,6,7,8,9,12,16,18,19,20,22,24,25,31,60],
 "sr-forum": [2,4,8,9,10,13,14,15,21,22,25,27,35,37,44,45,46,47,48,49,50],
 "sb-anfr": [1,4,10,12,13,16,17,19,23,24,29,34,41,52,54,61,62,65,83],
}
PRAEP = ["sich bewerben um","sich bedanken für","sich kümmern um","verzichten auf","sich beschweren über","sich entscheiden für","teilnehmen an","abhängen von","sich interessieren für","hinweisen auf","verfügen über","sich beziehen auf","berichten über","sich einigen auf","wert legen auf","sich verlassen auf","sich vorbereiten auf","sich erkundigen nach","sich konzentrieren auf","sich beteiligen an","reagieren auf","informieren über","sorgen für","zuständig sein für","verantwortlich sein für","anspruch haben auf","ankommen auf","ausgehen von","sich entschuldigen bei","sich handeln um","bestehen aus","bestehen auf","sich freuen auf","sich freuen über"]
ai = []
for t, nums in AI_PICKS.items(): ai += [f"{t}-{n:04d}" for n in nums]
# ws-praep：每個核心動詞搭配挑第一題
qs = load("ws-praep"); seen = set()
for p in PRAEP:
    for q in qs:
        z = (q["gloss"][q["ans"]].get("zh", "") + " " + q["why"][:60]).lower()
        if p in z and q["id"] not in seen:
            seen.add(q["id"]); ai.append(q["id"]); break
# teacher
ph = json.load(open(os.path.join(ROOT, "tools", "rec-teacher-nvv.json"), encoding="utf-8"))
teacher = set()
for p in ph:
    k = re.sub(r"\s+(an|auf|über|für|mit|mit/über|zu|von)$", "", p).lower(); parts = k.split("/")
    cand = [k] + ([parts[0], " ".join(parts[0].split(" ")[:-1] + [parts[1]])] if len(parts) == 2 else [])
    for q in load("ws-nvv"):
        g = q["gloss"][q["ans"]]
        if any(c in (g.get("zh", "") + " " + q["why"][:90] + " " + g.get("en", "")).lower() for c in cand): teacher.add(q["id"])
mine = [q["id"] for q in load("sp-dialog")]
out = {"teacher": sorted(teacher), "ai": sorted(set(ai)), "mine": mine}
json.dump(out, open(os.path.join(ROOT, "data", "rec.json"), "w", encoding="utf-8"), ensure_ascii=False)
print({k: len(v) for k, v in out.items()}, "老師∩AI:", len(set(out["teacher"]) & set(out["ai"])))
