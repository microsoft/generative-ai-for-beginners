# 貢獻

本項目歡迎各界提交貢獻和建議。大部分貢獻都需要你
同意《貢獻者許可協議》 (CLA) ，聲明你有權
並確實授權我們使用你的貢獻。詳情請瀏覽
<https://cla.microsoft.com>.

> 重要：翻譯此儲存庫中的文字時，請確保不要使用機器翻譯。我們會透過社群核實翻譯，因此請只自願翻譯你熟悉的語言。

提交 pull request 時，CLA-bot 會自動判斷你是否需要
提供 CLA，並為 PR 加上適當標記 (例如標籤、留言)。只需按照
機械人提供的指示操作即可。使用我們 CLA 的所有儲存庫只需完成一次。

## 行為守則

本項目已採納 [Microsoft 開源行為守則](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
如需更多資訊，請閱讀 [行為守則常見問題](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) 或聯絡 [opencode@microsoft.com](mailto:opencode@microsoft.com) 提出其他問題或意見。

## 有疑問或遇到問題？

一般支援問題請勿在 GitHub 開啟 issue，因為 GitHub issue 清單應用於功能要求和錯誤報告。這樣我們便能更輕易追蹤程式碼中的實際問題或錯誤，並將一般討論與程式碼本身分開。

## 錯字、問題、錯誤及貢獻

每當你向 Generative AI for Beginners 儲存庫提交任何變更時，請遵循以下建議。

* 修改前，請先將儲存庫 fork 到自己的帳戶
* 請勿在同一個 pull request 中合併多項變更。例如，請分別透過不同 PR 提交錯誤修正和文件更新
* 如果你的 pull request 顯示有合併衝突，請確保在修改前更新本機 main，使其與主儲存庫中的內容一致
* 如果你要提交翻譯，請將所有已翻譯檔案放在同一個 PR 中，因為我們不接受只翻譯部分內容
* 如果你要提交錯字修正或文件修正，在合適的情況下可以將多項修改合併到同一個 PR

## 編輯範圍及第三方產品

本課程聚焦於 Microsoft 技術和不受供應商限制的開放標準。貢獻內容應具備明確的教育目的，不得主要用於引入或推廣第三方商業產品、託管服務、模型路由器、SDK、MCP 伺服器或其他特定供應商的服務。

如有必要用來解釋開放標準或互通性情境，可在中立呈現且不以任何供應商的產品或託管端點為中心的前提下，提及開源軟件和第三方相依項目。如果你建議的貢獻包含特定供應商的產品或服務，請先開啟 issue 並取得維護者批准，再提交 pull request。

貢獻者必須披露與其貢獻中提及的產品或服務相關的任何僱傭、所有權、贊助或其他關聯。請勿加入缺乏佐證的定價、效能、安全性、私隱或比較性聲稱。可執行範例預設不得透過外部第三方服務傳送學習者資料或執行公開操作。

## 一般寫作指引

- 確保所有 URL 都以方括號括住，後接括號，中間及括號內不得有多餘空格 `[]()`.
- 確保任何相對連結 (即連結至儲存庫中的其他檔案和資料夾) 都以 `./` 指向目前工作目錄中的檔案或資料夾，或 `../` 指向上層工作目錄中的檔案或資料夾。
- 確保任何相對連結 (即連結至儲存庫中的其他檔案和資料夾) 都包含追蹤 ID (即 `?` 或 `&` 再 `wt.mc_id=` 或 `WT.mc_id=`) 並在結尾加上。連結至生成的 `translations/` 目錄可豁免追蹤 ID，但仍必須指向現有檔案。
- 確保以下網域中的任何 URL _github.com、microsoft.com、visualstudio.com、aka.ms 和 azure.com_ 都包含追蹤 ID (即 `?` 或 `&` 再 `wt.mc_id=` 或 `WT.mc_id=`) 並在結尾加上。
- 確保連結中不包含特定國家的地區語言代碼 (即 `/en-us/` 或 `/en/`).
- 確保所有圖片都儲存在 `./images` 資料夾中。
- 確保圖片名稱具描述性，並使用英文字元、數字和連字號。

## GitHub 工作流程

如需 PDF 匯出設定和 TypeScript 相依項目維護的資訊，請參閱
[儲存庫工具](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

提交 pull request 時，系統會觸發四個不同的工作流程，以驗證上述規則。
只需按照此處列出的指示操作，即可通過工作流程檢查。

- [檢查相對路徑是否失效](#check-broken-relative-paths)
- [檢查路徑是否包含追蹤資訊](#check-paths-have-tracking)
- [檢查 URL 是否包含追蹤資訊](#check-urls-have-tracking)
- [檢查 URL 是否不含地區語言代碼](#check-urls-dont-have-locale)

### 檢查相對路徑是否失效

此工作流程會確保檔案中的所有相對路徑都能正常運作。
此儲存庫會部署至 GitHub Pages，因此輸入連結時務必小心，確保連結指向正確位置。

要確認連結正常運作，只需使用 VS Code 檢查即可。

例如，將滑鼠游標移至檔案中的任何連結上時，系統會提示你按 **ctrl + click**

![VS Code 點擊連結提示的螢幕截圖](../../translated_images/zh-HK/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

如果你在本機點擊連結後發現無法運作，該連結肯定會觸發工作流程，並且在 GitHub 上也無法運作。

要修正此問題，請嘗試使用 VS Code 輸入連結。

輸入 `./` 或 `../` VS Code 會根據你輸入的內容，提示你從可用選項中選取。

![VS Code 選取相對路徑的螢幕截圖](../../translated_images/zh-HK/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

點擊所需的檔案或資料夾以沿著路徑前往，便可確保路徑沒有失效。

加入正確的相對路徑後，儲存並推送變更，工作流程便會再次觸發，以驗證你的變更。
通過檢查後即可繼續。

### 檢查路徑是否包含追蹤資訊

此工作流程會確保相對路徑包含追蹤 ID，但連結至生成的 `translations/` 目錄則除外。失效路徑檢查仍會驗證這些翻譯目標。
此儲存庫會部署至 GitHub Pages，因此我們需要追蹤不同檔案和資料夾之間的移動情況。

要確認相對路徑包含追蹤資訊，只需檢查以下文字是否出現 `?wt.mc_id=` 於路徑結尾。
如果相對路徑結尾已附加此文字，你便會通過此檢查。

否則，你可能會看到以下錯誤。

![GitHub 檢查路徑缺少追蹤資訊的留言螢幕截圖](../../translated_images/zh-HK/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

要修正此問題，請嘗試開啟工作流程標示的檔案路徑，並在相對路徑結尾加入追蹤 ID。

加入追蹤 ID 後，儲存並推送變更，工作流程便會再次觸發，以驗證你的變更。
通過檢查後即可繼續。

### 檢查 URL 是否包含追蹤資訊

此工作流程會確保所有網頁 URL 都包含追蹤資訊。
此儲存庫向所有人開放，因此你需要確保追蹤存取情況，以了解流量來源。

要確認 URL 包含追蹤資訊，只需檢查以下文字是否出現 `?wt.mc_id=` 於 URL 結尾。
如果 URL 結尾已附加此文字，你便會通過此檢查。

否則，你可能會看到以下錯誤。

![GitHub 檢查 URL 缺少追蹤資訊的留言螢幕截圖](../../translated_images/zh-HK/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

要修正此問題，請嘗試開啟工作流程標示的檔案路徑，並在 URL 結尾加入追蹤 ID。

加入追蹤 ID 後，儲存並推送變更，工作流程便會再次觸發，以驗證你的變更。
通過檢查後即可繼續。

### 檢查 URL 是否不含地區語言代碼

此工作流程會確保任何網頁 URL 都不含特定國家的地區語言代碼。
此儲存庫向全球所有人開放，因此請確保 URL 不包含你所在國家的地區語言代碼。

要確認 URL 不含地區語言代碼，只需檢查以下文字是否出現 `/en-us/` 或 `/en/` 或 URL 中任何其他語言的地區語言代碼。
如果 URL 中沒有出現這些文字，你便會通過此檢查。

否則，你可能會看到以下錯誤。

![GitHub 檢查 URL 含有國家地區語言代碼的留言螢幕截圖](../../translated_images/zh-HK/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

要修正此問題，請嘗試開啟工作流程標示的檔案路徑，並從 URL 中移除國家地區語言代碼。

移除國家地區語言代碼後，儲存並推送變更，工作流程便會再次觸發，以驗證你的變更。
通過檢查後即可繼續。

恭喜! 我們會盡快回覆你，提供有關你貢獻的意見。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->