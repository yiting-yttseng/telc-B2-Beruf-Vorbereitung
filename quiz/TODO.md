# 待辦提醒

## 筆記頁錯字（GitHub 頁面要改）

題庫裡的題目已經改正，但原本的 HTML 頁面還沒改：

- [ ] `Schreiben_Grammatik_B2.html`，例句 `k2g-r2`：**wübssten → wüssten**
  （Wir wüssten gerne, ob sich das Problem … lösen ließe …）
- [ ] `Schreiben_Grammatik_B2.html`，例句 `dk-r4`：**rükgängig → rückgängig**
  （Zwar können wir die entstandene Verzögerung nicht mehr rückgängig machen …）

改法：在 HTML 裡搜尋錯字，直接取代即可，不影響勾選記錄。

## 題庫小問題（之後再處理）

- [ ] `mt-vok`：verfallen、abziehen 各出現兩題（不同模擬考都收了這個字）
- [ ] `mt-vok`：題幹「Gegen einen ___ liefern wir auch innerhalb von 24 Stunden.」出現兩題
- [ ] `le-einw`：「Die Mitarbeitenden ...」、「gutschreiben」題幹各重複一次

## 上傳到 GitHub Pages（手機使用）

1. 把整個 `quiz` 資料夾放進 repo（和其他 html 同一層）。必要檔案：`index.html`、`sw.js`、`manifest.webmanifest`、`icons/`、`data/`、`tools/legacy-map.json`。
   （`tools/*.py`、`SCHEMA.md`、`TODO.md`、`data/bundle.js` 可以一起傳，不影響使用）
2. 網址：`https://yiting-yttseng.github.io/telc-B2-Beruf-Vorbereitung/quiz/`
3. 手機用 Safari（iPhone）或 Chrome（Android）開啟網址 → 加入主畫面。第一次要連網，之後可離線使用。
4. 之後更新題庫：跑 `python3 tools/validate.py` → 上傳改過的檔案 → 手機開 app 連網一次，下次開啟就是新版。


## ⏰ 還沒做（請提醒 Yi-Ting）
- [ ] **面試準備題庫**：她最近用德文準備了一場面試，之後會整理內容給我，要做成跟她自己有關的個人德文題庫（重要）。她還沒整理，每次回來要提醒。
- [ ] 「重點題」權重：依課本出現次數＋判斷標記，並在 pick() 加權（尚未決定）。
- [x] 口說對話題庫 sp-dialog（45 題，來源 Sprechen_Teil3_Dialog.docx）已加入。
