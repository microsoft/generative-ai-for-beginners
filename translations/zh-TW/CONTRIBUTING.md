# 貢獻

本專案歡迎各界貢獻與提供建議。大多數貢獻都需要您
同意貢獻者授權協議 (CLA) 聲明您有權授予我們使用您貢獻內容的權利，並且
確實授予我們這些權利。詳情請參閱
<https://cla.microsoft.com>.

> 重要：翻譯此儲存庫中的文字時，請確保不要使用機器翻譯。我們會透過社群確認翻譯，因此請只認領您精通語言的翻譯工作。

提交提取要求時，CLA 機器人會自動判斷您是否需要
提供 CLA，並以適當方式標示 PR (例如標籤、留言)。只要按照
機器人提供的指示操作即可。您只需在所有使用我們 CLA 的儲存庫中完成一次。

## 行為準則

本專案採用 [Microsoft 開放原始碼行為準則](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
如需更多資訊，請閱讀 [行為準則常見問題](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) 或聯絡 [opencode@microsoft.com](mailto:opencode@microsoft.com) 提出其他問題或意見。

## 有問題或遇到困難？

一般支援問題請勿在 GitHub 開啟問題回報，因為 GitHub 的問題清單應用於功能要求和錯誤回報。如此一來，我們就能更輕鬆地追蹤程式碼中的實際問題或錯誤，並將一般討論與程式碼本身分開。

## 錯字、問題、錯誤與貢獻

每當您要向 Generative AI for Beginners 儲存庫提交任何變更時，請遵循以下建議。

* 進行修改前，請務必先將儲存庫分支到自己的帳戶
* 請勿將多項變更合併在同一個提取要求中。例如，請分別提交錯誤修正和文件更新的 PR
* 如果您的提取要求有合併衝突，請務必先更新本機的 main，使其與主要儲存庫中的內容同步，再進行修改
* 如果您要提交翻譯，請將所有已翻譯檔案放在同一個 PR 中，因為我們不接受內容的部分翻譯
* 如果您要提交錯字修正或文件修正，則可視情況將多項修改合併在同一個 PR 中

## 編輯範圍與第三方產品

本課程著重於 Microsoft 技術和不受廠商限制的開放標準。貢獻內容應具備明確的教育目的，且主要目的不得是介紹或推廣第三方商業產品、託管服務、模型路由器、SDK、MCP 伺服器或其他特定廠商提供的服務。

若開放原始碼軟體和第三方相依性是解說開放標準或互通性情境所必需，且以中立方式呈現，而非以廠商的產品或託管端點為核心，則可在內容中提及。如果您提議的貢獻包含特定廠商的產品或服務，請先開啟問題回報並取得維護者核准，再提交提取要求。

貢獻者必須揭露自己與貢獻中提及的產品或服務相關的任何任職、持有權益、贊助或其他關係。請勿提出缺乏佐證的價格、效能、安全性、隱私或比較性主張。可執行範例預設不得透過外部第三方服務傳送學習者資料或執行公開操作。

## 一般撰寫指引

- 請確保所有 URL 都以方括號括住，後接括號，且括號內外都沒有多餘空格 `[]()`.
- 請確保所有相對連結 (也就是連至儲存庫中其他檔案和資料夾的連結) 都以 `./` 開頭，表示檔案或資料夾位於目前工作目錄中，或 `../` 表示檔案或資料夾位於上一層工作目錄中。
- 請確保所有相對連結 (也就是連至儲存庫中其他檔案和資料夾的連結) 都附有追蹤 ID (也就是 `?` 或 `&` 接著 `wt.mc_id=` 或 `WT.mc_id=`) 結尾。連至產生的 `translations/` 目錄的連結無須附上追蹤 ID，但仍必須指向現有檔案。
- 請確保下列網域中的所有 URL _github.com、microsoft.com、visualstudio.com、aka.ms 和 azure.com_ 都附有追蹤 ID (也就是 `?` 或 `&` 接著 `wt.mc_id=` 或 `WT.mc_id=`) 結尾。
- 請確保連結中不含特定國家的地區設定 (也就是 `/en-us/` 或 `/en/`).
- 請確保所有圖片都存放在 `./images` 資料夾中。
- 請使用英文字元、數字和連字號為圖片命名，並確保檔名具有描述性。

## GitHub 工作流程

如需 PDF 匯出設定和 TypeScript 相依性維護的資訊，請參閱
[儲存庫工具](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

提交提取要求時，系統會觸發四個不同的工作流程，以驗證上述規則。
只要按照此處列出的指示操作，即可通過工作流程檢查。

- [檢查相對路徑是否失效](#check-broken-relative-paths)
- [檢查路徑是否附有追蹤資訊](#check-paths-have-tracking)
- [檢查 URL 是否附有追蹤資訊](#check-urls-have-tracking)
- [檢查 URL 是否不含地區設定](#check-urls-dont-have-locale)

### 檢查相對路徑是否失效

此工作流程會確保檔案中的所有相對路徑都能正常運作。
此儲存庫會部署至 GitHub Pages，因此輸入連結時務必格外小心，確保不會將任何人帶到錯誤位置。

只要使用 VS Code 檢查，就能確認連結是否正常運作。

例如，將游標停留在檔案中的任何連結上時，系統會提示您按下 **ctrl + click**

![VS Code 中按一下連結以開啟的畫面截圖](../../translated_images/zh-TW/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

如果您按一下連結後發現它在本機無法運作，那麼它一定會觸發工作流程檢查，而且在 GitHub 上也無法運作。

若要修正此問題，請嘗試使用 VS Code 輸入連結。

輸入 `./` 或 `../` 時，VS Code 會根據您輸入的內容，提示您從可用選項中選取。

![VS Code 中從清單選取相對路徑的畫面截圖](../../translated_images/zh-TW/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

按一下所需的檔案或資料夾以開啟路徑，即可確保路徑有效。

新增正確的相對路徑後，請儲存並推送變更，工作流程就會再次觸發，以驗證您的變更。
如果通過檢查，就表示一切就緒。

### 檢查路徑是否附有追蹤資訊

此工作流程會確保相對路徑附有追蹤 ID，但連至產生的 `translations/` 目錄的連結除外。失效路徑檢查仍會驗證這些翻譯目標。
此儲存庫會部署至 GitHub Pages，因此我們需要追蹤不同檔案和資料夾之間的流向。

若要確認相對路徑是否包含追蹤資訊，請檢查路徑結尾是否有以下文字 `?wt.mc_id=` 。
如果相對路徑末尾附有此文字，就能通過這項檢查。

否則，您可能會看到以下錯誤。

![GitHub 檢查路徑缺少追蹤資訊留言的畫面截圖](../../translated_images/zh-TW/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

若要修正此問題，請嘗試開啟工作流程標示的檔案路徑，並在相對路徑末尾加上追蹤 ID。

新增追蹤 ID 後，請儲存並推送變更，工作流程就會再次觸發，以驗證您的變更。
如果通過檢查，就表示一切就緒。

### 檢查 URL 是否附有追蹤資訊

此工作流程會確保所有網頁 URL 都包含追蹤資訊。
此儲存庫開放所有人使用，因此您需要確保追蹤存取來源，以瞭解流量來自何處。

若要確認 URL 是否包含追蹤資訊，請檢查 URL 結尾是否有以下文字 `?wt.mc_id=` 。
如果 URL 末尾附有此文字，就能通過這項檢查。

否則，您可能會看到以下錯誤。

![GitHub 檢查 URL 缺少追蹤資訊留言的畫面截圖](../../translated_images/zh-TW/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

若要修正此問題，請嘗試開啟工作流程標示的檔案路徑，並在 URL 末尾加上追蹤 ID。

新增追蹤 ID 後，請儲存並推送變更，工作流程就會再次觸發，以驗證您的變更。
如果通過檢查，就表示一切就緒。

### 檢查 URL 是否不含地區設定

此工作流程會確保網頁 URL 不含特定國家的地區設定。
此儲存庫開放全球各地的人使用，因此請確保 URL 中不含您所在國家的地區設定。

若要確認 URL 中不含國家地區設定，請檢查是否有以下文字 `/en-us/` 或 `/en/` 或 URL 中任何其他語言的地區設定。
如果 URL 中沒有這些內容，就能通過這項檢查。

否則，您可能會看到以下錯誤。

![GitHub 檢查 URL 含有國家地區設定留言的畫面截圖](../../translated_images/zh-TW/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

若要修正此問題，請嘗試開啟工作流程標示的檔案路徑，並從 URL 中移除國家地區設定。

移除國家地區設定後，請儲存並推送變更，工作流程就會再次觸發，以驗證您的變更。
如果通過檢查，就表示一切就緒。

恭喜! 我們會盡快回覆您，提供有關您貢獻內容的意見回饋。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->