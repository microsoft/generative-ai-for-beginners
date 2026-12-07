# 貢獻

本專案歡迎各位貢獻與提供建議。大多數貢獻都需要您
同意貢獻者授權協議 (CLA) 聲明您有權利
並確實授予我們使用您貢獻內容的權利。詳情請參閱
<https://cla.microsoft.com>.

> 重要事項：翻譯此儲存庫中的文字時，請勿使用機器翻譯。我們會透過社群確認翻譯，因此請只自願翻譯您精通的語言。

提交提取要求時，CLA-bot 會自動判斷您是否需要
提供 CLA，並相應地標註 PR (例如，標籤、留言)。只要依照
機器人提供的指示操作即可。使用我們 CLA 的所有儲存庫，只需完成此程序一次。

## 行為準則

本專案已採用 [Microsoft 開放原始碼行為準則](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
如需更多資訊，請閱讀 [行為準則常見問題](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) 或聯絡 [opencode@microsoft.com](mailto:opencode@microsoft.com) 提出其他問題或意見。

## 有疑問或遇到問題？

一般支援問題請勿在 GitHub issues 中提出，因為 GitHub 討論區應用於功能需求和錯誤回報。如此一來，我們就能更輕鬆地追蹤程式碼中的實際問題或錯誤，並將一般討論與程式碼本身分開。

## 錯字、問題、錯誤與貢獻

每當您要提交對 Generative AI for Beginners 儲存庫的任何變更時，請遵循以下建議。

* 進行修改前，請務必先將儲存庫 fork 到您自己的帳戶
* 請勿將多項變更合併到同一個提取要求中。例如，請分別使用不同的 PR 提交錯誤修正和文件更新
* 如果您的提取要求出現合併衝突，請先將本機的 main 更新為與主儲存庫中的內容一致，再進行修改
* 如果您要提交翻譯，請將所有已翻譯的檔案放在同一個 PR 中，因為我們不接受內容的部分翻譯
* 如果您要提交錯字修正或文件修正，適合時可以將多項修改合併到同一個 PR

## 編輯範圍與第三方產品

本課程著重於 Microsoft 技術與廠商中立的開放標準。貢獻內容應具備明確的教育目的，且主要目的不得是介紹或推廣第三方商業產品、託管服務、模型路由器、SDK、MCP 伺服器或其他特定廠商的服務。

若開放原始碼軟體和第三方相依項目是解釋開放標準或互通性情境所必需、以中立方式呈現，且內容不以特定廠商的產品或託管端點為核心，則可以提及。如果您提議的貢獻包含特定廠商的產品或服務，請先提出 issue 並取得維護者核准，再提交提取要求。

貢獻者必須揭露自己與貢獻內容中提及的產品或服務之間任何相關的任職、持有權益、贊助或其他關係。請勿提出缺乏佐證的價格、效能、安全性、隱私或比較性主張。可執行範例預設不得透過外部第三方服務傳送學習者資料或執行公開操作。

## 一般撰寫指引

- 請確保所有 URL 都以方括號括住，後接括號，且括號周圍或內部不得有多餘空格 `[]()`.
- 請確保任何相對連結 (也就是連至儲存庫中其他檔案和資料夾的連結) 都以 `./` （指向目前工作目錄中的檔案或資料夾）或 `../` （指向上層工作目錄中的檔案或資料夾）開頭。
- 請確保任何相對連結 (也就是連至儲存庫中其他檔案和資料夾的連結) 都附有追蹤 ID (也就是 `?` 或 `&` 接著 `wt.mc_id=` 或 `WT.mc_id=`) 作為結尾。
- 請確保下列網域的任何 URL _github.com、microsoft.com、visualstudio.com、aka.ms 和 azure.com_ 都附有追蹤 ID (也就是 `?` 或 `&` 接著 `wt.mc_id=` 或 `WT.mc_id=`) 作為結尾。
- 請確保連結中不含特定國家的地區設定 (也就是 `/en-us/` 或 `/en/`).
- 請確保所有圖片都存放在 `./images` 資料夾中。
- 請確保圖片名稱具描述性，並使用英文字元、數字和連字號。

## GitHub 工作流程

如需 PDF 匯出設定和 TypeScript 相依項目維護資訊，請參閱
[儲存庫工具](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

提交提取要求時，系統會觸發四個不同的工作流程，以驗證是否符合上述規則。
只要依照此處列出的指示操作，即可通過工作流程檢查。

- [檢查相對路徑是否失效](#check-broken-relative-paths)
- [檢查路徑是否包含追蹤資訊](#check-paths-have-tracking)
- [檢查 URL 是否包含追蹤資訊](#check-urls-have-tracking)
- [檢查 URL 是否不含地區設定](#check-urls-dont-have-locale)

### 檢查相對路徑是否失效

此工作流程會確保檔案中的所有相對路徑都有效。
此儲存庫部署於 GitHub Pages，因此輸入連結時務必小心，確保連結不會指向錯誤位置。

若要確認連結是否正常運作，只要使用 VS Code 檢查即可。

例如，將游標停留在檔案中的任何連結上時，系統會提示您按下 **Ctrl + 按一下**

![VS Code 中按下連結的畫面](../../translated_images/zh-TW/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

如果您按一下連結後發現它在本機無法運作，那麼工作流程肯定會觸發錯誤，而且該連結在 GitHub 上也無法運作。

若要修正此問題，請嘗試在 VS Code 的輔助下輸入連結。

輸入 `./` 或 `../` 時，VS Code 會依據您輸入的內容，提示您從可用選項中選擇。

![VS Code 中選取相對路徑的畫面](../../translated_images/zh-TW/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

按一下所需的檔案或資料夾以遵循路徑，就能確保路徑有效。

新增正確的相對路徑後，請儲存並推送變更，工作流程便會再次觸發，以驗證您的變更。
如果通過檢查，就可以繼續進行。

### 檢查路徑是否包含追蹤資訊

此工作流程會確保所有相對路徑都包含追蹤資訊。
此儲存庫部署於 GitHub Pages，因此我們需要追蹤不同檔案和資料夾之間的瀏覽情況。

若要確認相對路徑包含追蹤資訊，只要檢查路徑結尾是否有下列文字 `?wt.mc_id=` 即可。
如果相對路徑末尾附有此內容，就能通過這項檢查。

否則，您可能會看到下列錯誤。

![GitHub 檢查路徑缺少追蹤資訊的留言畫面](../../translated_images/zh-TW/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

若要修正此問題，請開啟工作流程標示的檔案路徑，並在相對路徑末尾加入追蹤 ID。

新增追蹤 ID 後，請儲存並推送變更，工作流程便會再次觸發，以驗證您的變更。
如果通過檢查，就可以繼續進行。

### 檢查 URL 是否包含追蹤資訊

此工作流程會確保所有網頁 URL 都包含追蹤資訊。
此儲存庫對所有人開放，因此您需要追蹤瀏覽情況，以了解流量來源。

若要確認 URL 包含追蹤資訊，只要檢查 URL 結尾是否有下列文字 `?wt.mc_id=` 即可。
如果 URL 末尾附有此內容，就能通過這項檢查。

否則，您可能會看到下列錯誤。

![GitHub 檢查 URL 缺少追蹤資訊的留言畫面](../../translated_images/zh-TW/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

若要修正此問題，請開啟工作流程標示的檔案路徑，並在 URL 末尾加入追蹤 ID。

新增追蹤 ID 後，請儲存並推送變更，工作流程便會再次觸發，以驗證您的變更。
如果通過檢查，就可以繼續進行。

### 檢查 URL 是否不含地區設定

此工作流程會確保所有網頁 URL 都不含特定國家的地區設定。
此儲存庫開放給世界各地的所有人使用，因此請確保 URL 中不包含您所在國家的地區設定。

若要確認 URL 不含國家地區設定，只要檢查 URL 中是否有下列文字 `/en-us/` 或 `/en/` 或 URL 中任何其他語言的地區設定。
如果 URL 中沒有這些內容，就能通過這項檢查。

否則，您可能會看到下列錯誤。

![GitHub 國家地區設定留言畫面](../../translated_images/zh-TW/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

若要修正此問題，請開啟工作流程標示的檔案路徑，並從 URL 中移除國家地區設定。

移除國家地區設定後，請儲存並推送變更，工作流程便會再次觸發，以驗證您的變更。
如果通過檢查，就可以繼續進行。

恭喜! 我們會盡快回覆您，提供有關您貢獻的意見。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->