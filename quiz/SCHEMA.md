# 德文 B2 題庫：資料格式（schema 1）

這份文件定義題庫的檔案結構、題目格式、各主題的題型，以及作答記錄的格式。
之後寫 app（第 2 階段）和批量出題（第 3 階段）都依照這份規格。

---

## 1. 檔案結構

```
quiz/
  index.html            ← app 本體
  SCHEMA.md             ← 本文件
  TODO.md               ← 待辦提醒（筆記頁錯字等）
  data/
    topics.json         ← 分類總表：大類、主題、子章節、目標題數
    ws-nvv.json         ← 每個主題一個檔案，檔名 = 主題 id
    ws-praep.json
    …
    bundle.js           ← 所有 JSON 打包成一個檔（自動產生，直接從電腦開啟 index.html 時使用）
  tools/
    validate.py         ← 檢查題庫格式（每次新增題目後都要跑；通過後自動更新 bundle.js）
    build_bundle.py     ← 產生 data/bundle.js
    legacy-map.json     ← 舊 app 題號 → 新題號對照（A1 → ws-klett-0001）
```

app 啟動時先讀 `topics.json`，再讀各主題的 JSON。新增題目只需要改主題 JSON 和 `topics.json` 的 `count`，不用改 app 程式。

---

## 2. 分類總表 `topics.json`

```json
{
  "schema": 1,
  "groups": [ { "id": "wortschatz", "title": "Wortschatz 單字" }, … ],
  "topics": [
    {
      "id": "ws-klett",
      "group": "wortschatz",
      "title": "Klett Aspekte Beruf B2 單字",
      "titleDe": "Klett Aspekte Beruf B2",
      "source": "Wortschatz_Klett-Aspekte-Beruf-B2.html",
      "kinds": ["vocab"],
      "target": 200,
      "count": 13,
      "subs": [ { "id": "b2-k1", "title": "B2 Kapitel 1 · Im Beruf ankommen" }, … ]
    }
  ]
}
```

| 欄位 | 說明 |
|---|---|
| `id` | 主題代號，也是題目 id 的前綴和檔名，**定了就不能改** |
| `group` | 所屬大類 |
| `source` | 對應的 GitHub 頁面路徑，app 的「出處」按鈕會連過去 |
| `kinds` | 這個主題使用的題型（見第 4 節） |
| `target` | 目標題數（用來顯示「還差多少題」） |
| `count` | 目前題數，新增題目後要更新（`validate.py` 會提醒） |
| `subs` | 選填。子章節，題目用 `sub` 欄位歸類 |

### 大類與主題

| 大類 | 主題 id | 主題 | 題型 | 目標 |
|---|---|---|---|---|
| Wortschatz | `ws-nvv` | Nomen-Verben-Verbindungen | collocation | 202 |
| | `ws-praep` | Verben/Nomen/Adj mit Präpositionen | preposition | 175 |
| | `ws-klett` | Klett Aspekte Beruf B2（子章節：B1/B2 K1–4、B2 K1–10） | vocab | 203 |
| | `ws-arbeit` | Adj & Nomen für Arbeit（子章節：Soft Skills／Anforderungen／Emotionen） | vocab | 84 |
| | `ws-upgrade` | A2→B2 Upgrade | vocab | 47 |
| | `ws-verw` | Verwechslungswörter | confusable | 59 |
| | `ws-unreg` | Unregelmäßige Verben | verb-form | 123 |
| | `ws-wf` | Wortfamilien | word-family | 73 |
| Sprachbausteine | `sb-konn` | Teil 1 · Konnektoren | connector, translate | 100 |
| | `sb-anfr` | Teil 2 · Anfragen & Reagieren | cloze | 89 |
| Schreiben | `sr-beschw` | Teil 1 · Beschwerde beantworten | grammar, redemittel, translate, vocab | 73 |
| | `sr-forum` | Teil 2 · Forumsbeitrag | connector, grammar, translate | 64 |
| | `sr-gram` | Grammatik B2 | grammar, translate | 89 |
| Lesen | `le-einw` | Teil 2 · Einweisungen und Unterweisungen | reading, translate | 177 |
| ModellTest | `mt-vok` | ModellTest Vokabeln（子章節：PT、WS1、MT1–MT12） | vocab, translate | 1,030 |
| | | | **合計** | **2,588** |

---

## 3. 題目格式（主題 JSON）

```json
{
  "topic": "ws-unreg",
  "schema": 1,
  "questions": [
    {
      "id": "ws-unreg-0001",
      "kind": "verb-form",
      "q": "Er ___ im Vorstellungsgespräch.",
      "hint": "Präteritum von lügen",
      "opts": ["log", "lügte", "lag"],
      "ans": 0,
      "why": "lügen → log → hat gelogen；lügte 是常見錯誤。…",
      "gloss": [
        { "zh": "lügen → log → hat gelogen 說謊",
          "en": "lied (past of lügen)",
          "ex": "Wer im Vorstellungsgespräch lügt, schadet sich selbst.",
          "exZh": "在面試中說謊的人，只會害到自己。",
          "exSrc": "notes" },
        { "zh": "錯誤的規則變化；lügen 是不規則動詞",
          "note": "lügen 的 Präteritum 是 log，不是 lügte",
          "en": "(incorrect form)" },
        { "zh": "liegen 的 Präteritum（位於）", "ex": "Das Büro lag im Zentrum der Stadt.", "…": "…" }
      ],
      "legacy": "D9",
      "added": "2026-10-12"
    }
  ]
}
```

### 題目欄位

| 欄位 | 必填 | 說明 |
|---|---|---|
| `id` | ✓ | `{主題id}-{4位數流水號}`，例如 `ws-nvv-0021` |
| `kind` | ✓ | 題型（第 4 節） |
| `q` | ✓ | 題幹，空格用 `___`。一題有兩個空格就寫兩個 `___`，選項用 ` … ` 分隔兩格答案（如 `senkt … sinkt`） |
| `opts` | ✓ | 選項，2–4 個，不可重複。**正確答案放哪個位置都可以，app 顯示時會打亂順序** |
| `ans` | ✓ | 正確選項在 `opts` 裡的索引（從 0 開始） |
| `why` | ✓ | 繁體中文講解：為什麼對、其他選項為什麼錯、常見錯誤 |
| `gloss` | ✓ | 每個選項各一個解釋，順序和 `opts` 相同 |
| `sub` | | 子章節 id（要列在 `topics.json` 的 `subs` 裡） |
| `hint` | | 括號提示，例如 `Präteritum von lügen`，顯示在題幹下方 |
| `prompt` | | 題目指示，例如 `中翻德`。translate 題的 `q` 是中文句子 |
| `passage` | | reading 題的短文（德文；可引用筆記頁裡的課本／模考原文，來源寫在 `prompt`） |
| `legacy` | | 舊每日複習 app 的題號，用來轉移舊的作答記錄 |
| `added` | | 加入題庫的日期 `YYYY-MM-DD` |

### 選項解釋 `gloss` 欄位

| 欄位 | 必填 | 說明 |
|---|---|---|
| `zh` | ✓ | 中文解釋（含搭配、格位、變化） |
| `en` | | 英文意思 |
| `ex` | | 德文例句（點一下發音） |
| `exZh` | | 例句中文翻譯 |
| `pos` | | 詞性標籤（顯示在德文旁邊的小標籤），例如「動詞」「名詞 m.（der …）」「形容詞」「副詞」「介系詞」「連接副詞」「片語」 |
| `de` | | 當選項本身是中文（德翻中題）時，這個選項對應的德文詞，顯示成粗體標題 |
| `exSrc` | | 例句來源：`notes` = 取自學習網站的 HTML 頁面（可直接使用，出處就是主題的 `source`），`extra` = 另外補寫的新句子 |
| `note` | | 錯誤選項的說明（例如「正確：in Kauf nehmen」），取代例句顯示 |

---

## 4. 題型 `kind`

所有題型都用同一個介面（題幹＋選項），差別只在出題方式：

| kind | 用在 | 出題方式 | 範例 |
|---|---|---|---|
| `vocab` | ws-klett、ws-arbeit、ws-upgrade、mt-vok | 例句挖空，選出意思最合適的字；干擾選項選同詞性、易混淆的字 | Bitte ___ Sie das aktuelle Formular. → verwenden |
| `collocation` | ws-nvv | 挖掉名詞或動詞，選出固定搭配 | eine Entscheidung ___ → getroffen |
| `preposition` | ws-praep | 挖掉介系詞（含縮寫 beim、zum），`why` 要寫出格位 | sich ärgern ___ + A. → über |
| `confusable` | ws-verw | 一組易混淆字放在一起當選項 | senken／sinken |
| `verb-form` | ws-unreg | 用 `hint` 指定時態（Präteritum／Partizip II），干擾選項是常見的錯誤規則變化 | lügen → log／lügte |
| `word-family` | ws-wf | 同一字族的不同詞性（名詞／動詞／形容詞） | gewöhnen／gewöhnlich／Gewohnheit |
| `connector` | sb-konn、sr-forum | 連接詞或副詞挖空，`why` 要說明語序 | obwohl／trotzdem／deshalb |
| `cloze` | sb-anfr | 正式信件裡的克漏字（固定句型、介系詞、冠詞） | Ich nehme Bezug ___ Ihr Schreiben … |
| `grammar` | sr-gram、sr-beschw | 文法結構（Konjunktiv II、Passiv 替代、關係子句、詞尾） | Der Antrag ___ bis Freitag einzureichen. → ist |
| `redemittel` | sr-beschw、sr-forum | 選出最適合寫作情境的句子 | 道歉、提出解決方法、表達意見的句型 |
| `translate` | sb-konn、sr-gram | `q` 是中文，選出正確的德文句子 | 中翻德 |
| `reading` | le-einw | 一段 `passage` 短文＋理解問題（richtig/falsch 或選句尾） | — |

---

## 5. 規則（新增題目時一定要遵守）

1. **id 一旦給了就不能改、不能刪、不能重複使用。** 新題目一律加在檔案最後，流水號接著往下編。作答記錄靠 id 對應，改了會讓使用者的記錄對不上。
2. **不要刪題。** 題目有錯就直接修正內容，id 不變。
3. 每次新增或修改後，跑 `python3 tools/validate.py`，通過了才上傳。
4. 每題都要有 `why` 和完整的 `gloss`（每個選項都有中文解釋）。
5. 題幹和例句優先使用 HTML 頁面裡現有的句子（`exSrc: notes`）；重要的搭配可以另外造新句子出第二題，或當作錯誤選項的例句（`exSrc: extra`）。
6. 講解用繁體中文，題目、選項、例句用德文。

---

## 6. 作答記錄格式（存在使用者自己的瀏覽器）

app 用 localStorage key `b2quiz.progress.v1` 儲存，匯出／匯入的 JSON 檔也用同樣的格式，檔名 `b2quiz-progress.json`：

```json
{
  "schema": 1,
  "exportedAt": "2026-11-14T10:00:00+01:00",
  "answers": {
    "ws-nvv-0003": { "seen": 4, "correct": 2, "wrong": 2, "streak": 1,
                     "last": "2026-11-12", "lastWrong": "2026-11-10" }
  },
  "starred": ["ws-praep-0005"],
  "daily": { "2026-11-14": { "n": 23, "c": 18 } },
  "settings": { "dailyGoal": 20, "session": 10, "theme": "auto", "rate": 0.9 }
}
```

| 欄位 | 說明 |
|---|---|
| `seen`／`correct`／`wrong` | 作答次數、答對次數、答錯次數 |
| `streak` | 目前連續答對次數。**錯題本 = `wrong > 0` 且 `streak < 3`**，連續答對 3 次就移出 |
| `last`／`lastWrong` | 最後一次作答日期、最後一次答錯日期 |
| `daily` | 每天的作答題數 `n` 和答對題數 `c`，用來算今日目標和連續天數 |
| `settings` | 每日目標、每組題數、外觀（auto/light/dark）、朗讀速度 |

錯題複習的出題權重：`wrong` 越多、`streak` 越低、越久沒做的題目越優先。
「新題優先」模式：每組約 30% 錯題，其餘是沒做過的新題；新題做完後補最久沒做的題目。
「已完成」= `seen > 0`；「正確率」= `correct / seen`。

舊每日複習 app 的作答記錄可以用 `tools/legacy-map.json` 轉成新格式，每個舊題號對應一個新 id。app 的「設定 → 匯入舊版記錄」會讀舊版匯出的 JSON（`{wrong, stats}`），把次數加進目前的記錄。


## 選項解說（gloss）標準格式（2026-12-06 起）
每個選項（含錯誤選項）都要有，顯示順序：
1. **德文**（粗體）＋`pos` 詞性標籤＋🔊
2. `zh` · `en`（同一行，灰色細體）。動詞要寫不定式的中文意思；名詞標 der/die/das
3. `ex` 德文例句（🔊）＋`exZh` 中文翻譯。例句必須真的包含該選項（或其變化形）
4. 錯誤選項若在別處有正確用法 → 給那個用法的例句；若根本沒有這種說法 → `zh` 直接寫「沒有這種用法」，並用 `note` 寫正確的說法
`tools/audit.py` 會列出每個主題還缺哪些欄位。
