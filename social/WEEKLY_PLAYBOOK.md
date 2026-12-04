# 昇揚展覽 每週社群貼文 作業手冊（長文輪播＋三平台分版，2026-12-04 起）

排程每週六早上（台北）自動執行，產出「下週二、三、四」三篇貼文，每篇 FB、IG、Threads 各一，共 9 則，全部放進 Metricool **草稿**，由 Camille 審核後才發。

## 定位（Camille 的方向，優先於舊版）
- 目標是給台灣 B2B 科技廠商**有用的海外市場資訊**，讓人想追蹤；**不是一直賣展**。
- 先講市場發生什麼事，展會只在最後帶一點，三篇裡最多一篇的**文字**提到展會名稱、日期與連結。
- Camille 沒有要表達的「個人觀點」。**不要編造觀點、不要下產業判斷**，也**不要使用「對台灣廠商的意義」**這個標題或寫法。
- 結尾用「**接下來可以留意**」：只列已知的後續（待公布的日期、待定案的政策、調查結果），不寫判斷與建議。
- **同一主題、三平台分版（Camille 2026-12-04 定案）**：輪播圖維持長文（每張內文圖約 150–250 字）；貼文文字依平台另寫，不再要求與圖上文字相同。三版的事實與數字必須一致。寫法見下方「文字規範」。
- 每則最後一張圖固定放「詳情請洽昇揚展覽」＋LINE QR code＋官網洽詢頁，不放展名、展期、展館。

## 固定資料
- Metricool 品牌：昇揚展覽 Sunrise Expo，`blogId` = `6989429`；FB 粉專＋IG `sunriseexpo_tw`
- 發文時間：週二、三、四 08:30（Asia/Taipei），`draft: true`、`autoPublish: true`
- 洽詢：LINE 搜尋 `@225imowp`／https://lin.ee/ldTgBgo／表單 https://sunriseexpo.com/contact/
- 圖庫（公開 repo，只放圖與版型）：`Camille8960/sunrise-line-assets`，圖放 `social/<週二日期>-long/`
  公開網址：`https://raw.githubusercontent.com/Camille8960/sunrise-line-assets/main/social/<週二日期>-long/<檔名>.png`
- 展會（只有「帶展會」的那一篇文字才寫；日期以官網為準，寫前先確認）：
  - AI EXPO KOREA 2027／4/14–16／首爾 COEX／https://sunriseexpo.com/event/aiexpokorea/
  - AI Asia 2027／1/20–21／曼谷 QSNCC／https://sunriseexpo.com/event/ai-asia/
  - Cybersec Asia 2027／1/20–21／曼谷 QSNCC／https://sunriseexpo.com/event/cybersec-asia/
  - 稱呼：只有 AI EXPO KOREA 可寫「台灣官方代理」；其他展不寫「官方代理」。
- 最後一張圖的地區字樣（`region`）：週二「韓國 AI 展會」、週三「泰國 AI 展會」、週四「泰國資安展會」。

## 每週主題
- 週二：韓國（AI、半導體、資料中心）
- 週三：東南亞／泰國（AI、資料中心、雲端）
- 週四：資安（韓國或東南亞的事件、政策）
- 先看 `social/` 資料夾與 Metricool 近兩週貼文，**同一主題不要連兩週重複**。

## 每週步驟
1. **查證**：用 WebSearch／WebFetch 找過去 7 天的新聞（優先 Reuters、Bloomberg、Nikkei Asia、Korea Herald／Times、Yonhap、Bangkok Post、The Nation、政府與主辦單位公告）。
   - 每個數字、日期、事件都要對到來源，並記下來源與刊登日期；對不到就不要用。
   - 用語要和來源狀態一致：「提案」不可寫成「已定案」；「預估」不可寫成「公布」；「可能」不可寫成「將會」。
   - 來源沒明說就不寫「第一個」「首次」；不寫未確認的歸因（例如某工具被用於攻擊）。
   - 過去 7 天找不到足夠的可查證新聞，改用近 30 天並寫明日期，回報時說明。
2. **寫 spec JSON**：圖卡格式見 `social/tools/spec_2026-12-01-long.json`，另加 `captions`（見「文字規範」）。每篇欄位：`file_prefix`、`region`、`label`（如「市場觀察｜韓國」）、`title`（純文字標題，白話一句）、`title_html`（封面用，重點用 `<em>`，用 `<br>` 控制換行，不要在詞中間斷）、`sub`（一句說明）、`pages`（內文頁，**3 頁**：①②為「發生什麼事」依主題分段，③為「接下來可以留意」；每頁有 `tag`、`heading`、`paras` 段落陣列）、`src`（資料參考，含來源與日期）、`hashtags`。
   - 每頁 `paras` 寫成完整句子，總字數約 150–250 字；內容全部要有來源，來源沒說的不寫，不補背景、不寫判斷。
   - 圖卡文字與三平台貼文文字都寫在同一份 spec 裡。
3. **產圖**：`python3 -I social/tools/build_long.py <spec.json> <輸出資料夾>`（需 `pip install --break-system-packages segno`；Playwright 已預裝）。每篇輸出 5 張（封面、3 頁內文、聯絡頁）、1 張 Threads 封面與 `texts.json`（`fb`、`ig`、`threads`、`threads_reply`）。
   用 Read 把每篇拼成總覽圖檢查：文字不溢出（內文頁底部要留空，來源小字不被蓋住）、不要在詞中間換行、沒有簡體字、QR code 可掃（`cv2.QRCodeDetector` 應解出 LINE 網址）。
4. **推圖**：複製到 `social/<週二日期>-long/`，commit、push main（直接推 main，不要開分支）。推完用 curl 確認網址回 200。
5. **建 Metricool 草稿（9 則）**：先用 `getScheduledPosts` 看該週已有哪些貼文，避免重複建。`createScheduledPost`：
   - `date`：`YYYY-MM-DDT08:30:00+08:00`
   - `info`（JSON 字串）：`{"autoPublish":true,"draft":true,"firstCommentText":"","hasNotReadNotes":false,"media":[公開網址],"providers":[{"network":"facebook"|"instagram"|"threads"}],"publicationDate":{"dateTime":"YYYY-MM-DDT08:30:00","timezone":"Asia/Taipei"},"shortener":false,"text":"texts.json 對應平台的文字", 以及 FB 的 "facebookData":{"type":"POST"} 或 IG 的 "instagramData":{"type":"POST","autoPublish":true,"showReelOnFeed":true,"isAiGenerated":false}}`
   - FB 與 IG 各一則，同一組 5 張圖；IG 一定要有圖。
   - Threads 一則：`text` 用 `threads`，`media` 只放 `<prefix>_threads_1.png`，加 `"threadsData":{}`；第二則放 `descendants` 陣列（一個元素，`text` 用 `threads_reply`、`media` 空陣列、同樣的 `providers`、`publicationDate`、`draft`）。建好用 `getScheduledPosts` 確認第二則有在；若沒有成功，把第二則文字列在回報裡讓 Camille 手動貼。
   - 修改用 `updateScheduledPost`（需 id 與 uuid，id 每次更新會變），重送完整內容。
   - 如果有呼叫沒回應，先 `getScheduledPosts` 確認是否已建立，再決定要不要重建，不要重複建。
6. **驗證與回報**：用 `getScheduledPosts` 確認 9 則都在、全為草稿、FB／IG 各 5 張圖、Threads 1 張圖；用 SendUserMessage 回報（簡短）：每則的日期、平台、標題，主要來源，無法查證而略過的項目，需要 Camille 確認的事。

## 文字規範（繁體中文，不用簡體）
寫在 spec 每篇的 `captions` 欄位：`fb`、`ig`、`threads`、`threads_reply`。三版事實一致，不寫成廣告或報告。

| 欄位 | 寫法 | 圖片 |
|---|---|---|
| `fb` | 補足情境與前因後果，寫完整、用口語段落（不用 `■` 小標的報告格式）；含聯絡行（帶連結）、資料參考、5 個 hashtag | 5 張輪播 |
| `ig` | 開頭快（第一行就是重點）、短句自然斷行、有情緒、只留重點，約 100–200 字；一行資料來源、聯絡行（不放可點擊連結）、5 個 hashtag | 同一組 5 張 |
| `threads` | 主串只放最想聊的那一點與吸引人的爆點，2–5 行，不放網址、不放來源清單；上限 500 字 | 封面 1 張（`<prefix>_threads_1.png`） |
| `threads_reply` | 第二則：資料來源（含日期）與洽詢網址；上限 500 字 | 無 |

- 聯絡行：「詳情請洽昇揚展覽」＋ LINE `@225imowp`（https://lin.ee/ldTgBgo）＋ https://sunriseexpo.com/contact/
- **情緒只用在開頭抓注意力**：不編「我最近遇到…」這類 Camille 沒說過的經歷，不替她下觀點；爆點必須是來源裡查得到的事實，不可誇大。
- 前因後果只寫來源有說明的關係，來源沒講因果就不要自己接。
- `■`、`①②③` 只留在圖上；`sub`、`pages` 仍照上面的圖卡規範寫。
- 展會名稱、日期、網址（指展會頁）**預設不寫**。若某週要帶展會，先在回報中提出，由 Camille 決定。
- 不用 emoji；不用「對台灣廠商的意義」。

## Metricool 方案上限
免費方案每個日曆月最多發布 20 則（草稿與排程不計）。每週 9 則會超過。建草稿照做，回報時提醒 Camille 本月已發布幾則、還剩幾則；出現 "You have reached your Metricool account limit" 要放在回報最前面。

## 不可違反
- 一律維持草稿，**不要**改成直接發布。
- 只用查得到來源的事實；不寫展位價格、報名截止日、補助金額。
- 舊稿（日期已過、未發布的草稿，或同時段的其他草稿）**不要刪**，只在回報中列出供 Camille 處理。
- 此 repo 為公開：不放價格、客戶名單、付款資訊、個資。
- GitHub 推送或 Metricool 失敗時停止，在回報最前面說明失敗點與已完成到哪一步，不要用其他圖床取代。

## Camille 隨手提供的素材（不屬於每週排程）
Camille 之後會不定時在對話裡丟想法（展覽攻略、廠商常問的問題、現場照片）。那是**額外貼文**，由當下對話用同一套版型製作，放進 Metricool 草稿，不在這個排程裡處理。
