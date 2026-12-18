# 貢獻

本專案歡迎各位作出貢獻及提出建議。大部分貢獻都需要你
同意《貢獻者授權協議》 (CLA) 聲明你有權
並確實授予我們使用你所提交貢獻的權利。詳情請瀏覽
<https://cla.microsoft.com>.

> 重要：翻譯此存放庫中的文字時，請確保不要使用機器翻譯。我們會透過社群核實翻譯，因此請只自願翻譯你熟悉的語言。

提交拉取要求時，CLA-bot 會自動判斷你是否需要
提供 CLA，並相應地標示 PR (例如標籤、留言)。只需按照
機械人提供的指示操作即可。凡使用我們 CLA 的存放庫，只需完成一次。

## 行為守則

本專案已採納 [Microsoft 開源行為守則](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
如需更多資訊，請閱讀 [行為守則常見問題](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) 或聯絡 [opencode@microsoft.com](mailto:opencode@microsoft.com) 提出其他問題或意見。

## 有疑問或遇到問題？

一般支援問題請勿在 GitHub 開啟 issue；GitHub issue 清單應用於功能要求及錯誤報告。這樣我們便能更輕鬆地追蹤程式碼中的實際問題或錯誤，並將一般討論與程式碼本身分開。

## 錯字、問題、錯誤及貢獻

每當你向 Generative AI for Beginners 存放庫提交任何變更時，請遵循以下建議。

* 修改前，請務必先將存放庫 fork 到自己的帳戶
* 請勿在同一個拉取要求中合併多項變更。例如，請以不同 PR 提交錯誤修正和文件更新
* 如果你的拉取要求顯示有合併衝突，請先更新本機 main，使其與主要存放庫中的內容一致，然後再作修改
* 如果你要提交翻譯，請以一個 PR 提交所有已翻譯的檔案，因為我們不接受內容的部分翻譯
* 如果你要提交錯字修正或文件修正，可在合適情況下將修改合併到同一個 PR

## 編輯範圍及第三方產品

本課程專注於 Microsoft 技術及供應商中立的開放標準。貢獻應具備明確的教育目的，且主要目的不得是引入或推廣第三方商業產品、託管服務、模型路由器、SDK、MCP 伺服器或其他特定供應商的服務。

如有必要用於解釋開放標準或互通情境，可提及開源軟件及第三方相依項目；提及時須保持中立，亦不得以供應商的產品或託管端點為重心。如果你建議的貢獻包含特定供應商的產品或服務，請先開啟 issue 並取得維護者批准，再提交拉取要求。

貢獻者必須披露其與貢獻中提及的產品或服務相關的任何僱傭、所有權、贊助或其他聯繫。請勿加入缺乏依據的價格、效能、安全、私隱或比較聲稱。可執行範例預設不得透過外部第三方服務傳送學習者資料或執行公開操作。

## 撰寫的一般指引

- 確保所有 URL 都以方括號括住，後接括號，兩者周圍及內部均不可有多餘空格 `[]()`.
- 確保任何相對連結 (即指向存放庫中其他檔案及資料夾的連結) 均以 `./` 指向目前工作目錄中的檔案或資料夾，或 `../` 指向上層工作目錄中的檔案或資料夾。
- 確保任何相對連結 (即指向存放庫中其他檔案及資料夾的連結) 都包含追蹤 ID (即 `?` 或 `&` 然後 `wt.mc_id=` 或 `WT.mc_id=`) 並置於結尾。連結至已產生的 `translations/` 目錄則毋須追蹤 ID，但仍必須指向現有檔案。
- 確保以下網域中的任何 URL _github.com、microsoft.com、visualstudio.com、aka.ms 及 azure.com_ 都包含追蹤 ID (即 `?` 或 `&` 然後 `wt.mc_id=` 或 `WT.mc_id=`) 並置於結尾。
- 確保連結不包含特定國家的地區設定 (即 `/en-us/` 或 `/en/`).
- 確保所有圖片都儲存在 `./images` 資料夾中。
- 確保圖片名稱具描述性，並使用英文字元、數字及連字符。

## GitHub 工作流程

如需 PDF 匯出設定及 TypeScript 相依項目維護的資訊，請參閱
[存放庫工具](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

提交拉取要求時，系統會觸發四個不同的工作流程，以驗證你是否遵守上述規則。
只需按照此處列出的指示操作，即可通過工作流程檢查。

- [檢查相對路徑是否有效](#check-broken-relative-paths)
- [檢查路徑是否包含追蹤資訊](#check-paths-have-tracking)
- [檢查 URL 是否包含追蹤資訊](#check-urls-have-tracking)
- [檢查 URL 是否不含地區設定](#check-urls-dont-have-locale)

### 檢查相對路徑是否有效

此工作流程會確保檔案中的所有相對路徑都有效。
此存放庫部署於 GitHub Pages，因此輸入連結時務必格外小心，確保連結能帶使用者前往正確位置。

只需使用 VS Code 檢查連結是否正常運作即可。

例如，將游標懸停在檔案中的任何連結上時，系統會提示你按下 **ctrl + click**

![VS Code 中按一下連結前往目標的螢幕截圖](../../translated_images/zh-HK/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

如果你按一下連結後發現它在本機無法運作，工作流程肯定也會因此觸發，而且該連結在 GitHub 上同樣無法運作。

要修正此問題，請嘗試使用 VS Code 輸入連結。

輸入 `./` 或 `../` 時，VS Code 會根據你輸入的內容，提示你從可用選項中選擇。

![VS Code 從彈出式清單選取相對路徑的螢幕截圖](../../translated_images/zh-HK/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

按一下所需的檔案或資料夾以選取路徑，這樣便能確保路徑有效。

加入正確的相對路徑後，儲存並推送變更，工作流程便會再次觸發，以驗證你的變更。
如果通過檢查，就大功告成。

### 檢查路徑是否包含追蹤資訊

此工作流程會確保相對路徑包含追蹤 ID，但連結至已產生的 `translations/` 目錄則除外。相對路徑檢查仍會驗證這些翻譯目標。
此存放庫部署於 GitHub Pages，因此我們需要追蹤不同檔案及資料夾之間的流向。

只需檢查相對路徑的結尾是否包含以下文字，即可確保路徑包含追蹤資訊 `?wt.mc_id=` 並位於路徑結尾。
如果相對路徑附有此文字，你便會通過檢查。

否則，你可能會看到以下錯誤。

![GitHub 檢查路徑缺少追蹤資訊的留言螢幕截圖](../../translated_images/zh-HK/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

要修正此問題，請嘗試開啟工作流程標示的檔案路徑，並在相對路徑結尾加入追蹤 ID。

加入追蹤 ID 後，儲存並推送變更，工作流程便會再次觸發，以驗證你的變更。
如果通過檢查，就大功告成。

### 檢查 URL 是否包含追蹤資訊

此工作流程會確保所有網絡 URL 都包含追蹤資訊。
此存放庫向所有人開放，因此你需要追蹤存取情況，以了解流量來源。

只需檢查 URL 的結尾是否包含以下文字，即可確保 URL 包含追蹤資訊 `?wt.mc_id=` 並位於 URL 結尾。
如果 URL 附有此文字，你便會通過檢查。

否則，你可能會看到以下錯誤。

![GitHub 檢查 URL 缺少追蹤資訊的留言螢幕截圖](../../translated_images/zh-HK/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

要修正此問題，請嘗試開啟工作流程標示的檔案路徑，並在 URL 結尾加入追蹤 ID。

加入追蹤 ID 後，儲存並推送變更，工作流程便會再次觸發，以驗證你的變更。
如果通過檢查，就大功告成。

### 檢查 URL 是否不含地區設定

此工作流程會確保網絡 URL 不包含特定國家的地區設定。
此存放庫供世界各地的人士使用，因此請確保 URL 不包含你所在國家的地區設定。

只需檢查 URL 是否包含以下文字，即可確保 URL 不含國家地區設定 `/en-us/` 或 `/en/` 或 URL 中任何位置的其他語言地區設定。
如果 URL 中沒有這些內容，你便會通過檢查。

否則，你可能會看到以下錯誤。

![GitHub 檢查 URL 包含國家地區設定的留言螢幕截圖](../../translated_images/zh-HK/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

要修正此問題，請嘗試開啟工作流程標示的檔案路徑，並從 URL 中移除國家地區設定。

移除國家地區設定後，儲存並推送變更，工作流程便會再次觸發，以驗證你的變更。
如果通過檢查，就大功告成。

恭喜! 我們會盡快回覆你，提供有關你所作貢獻的意見。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->