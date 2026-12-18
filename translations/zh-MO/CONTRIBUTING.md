# 貢獻

本專案歡迎各位作出貢獻及提出建議。大部分貢獻都需要您
同意《貢獻者授權協議》 (CLA) 聲明您有權，並且確實授予我們使用您所提交貢獻的權利。詳情請瀏覽
。
<https://cla.microsoft.com>.

> 重要事項：翻譯此儲存庫中的文字時，請確保不要使用機器翻譯。我們會透過社群核實翻譯，因此請只認領您精通語言的翻譯工作。

提交拉取要求時，CLA-bot 會自動判斷您是否需要
提供 CLA，並為該 PR 加上適當標記 (例如標籤、留言)。只需按照
機械人提供的指示操作即可。您只需在所有使用我們 CLA 的儲存庫中完成此程序一次。

## 行為守則

本專案已採納 [Microsoft 開源行為守則](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
如需更多資訊，請閱讀 [行為守則常見問題](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) 或聯絡 [opencode@microsoft.com](mailto:opencode@microsoft.com) 提出其他問題或意見。

## 有疑問或遇到問題？

一般支援問題請勿在 GitHub 開啟 issues，GitHub 清單應用於提出功能要求和錯誤報告。這樣我們便能更輕易地追蹤實際問題或程式碼錯誤，並將一般討論與實際程式碼分開。

## 錯字、問題、錯誤及貢獻

每當您向 Generative AI for Beginners 儲存庫提交任何變更時，請遵循以下建議。

* 修改前，請先將儲存庫 fork 到自己的帳戶
* 請勿在同一個拉取要求中合併多項變更。例如，請將錯誤修正和文件更新分別提交為不同的 PR
* 如果您的拉取要求顯示有合併衝突，請確保在修改前，先更新本機的 main 分支，使其與主要儲存庫中的內容一致
* 如果您要提交翻譯，請將所有已翻譯檔案放在同一個 PR 中提交，因為我們不接受內容的部分翻譯
* 如果您要提交錯字修正或文件修正，則可在適當情況下將多項修改合併至同一個 PR

## 編輯範圍及第三方產品

本課程專注於 Microsoft 技術及與供應商無關的開放標準。貢獻應具備明確的教育目的，且主要目的不得是引入或推廣第三方商業產品、託管服務、模型路由器、SDK、MCP 伺服器或其他特定供應商的產品。

如有必要為解釋開放標準或互通性情境而提及開源軟件及第三方相依項目，應以中立方式呈現，且內容不應以某供應商的產品或託管端點為中心。如果您擬提交的貢獻包含特定供應商的產品或服務，請先開啟 issue 並取得維護者批准，再提交拉取要求。

貢獻者必須披露其與貢獻中提及的產品或服務相關的任何僱傭、所有權、贊助或其他關係。請勿加入缺乏根據的價格、效能、安全性、私隱或比較聲明。可執行的範例預設不得透過外部第三方服務傳送學習者資料或執行公開操作。

## 撰寫一般指引

- 確保所有 URL 都以方括號括起，後接圓括號，且括號內外均沒有多餘空格 `[]()`.
- 確保任何相對連結 (即連至儲存庫中其他檔案及資料夾的連結) 均以 `./` 開頭，指向目前工作目錄中的檔案或資料夾；或以 `../` 開頭，指向上層工作目錄中的檔案或資料夾。
- 確保任何相對連結 (即連至儲存庫中其他檔案及資料夾的連結) 都附有追蹤 ID (即 `?` 或 `&` 接着 `wt.mc_id=` 或 `WT.mc_id=`) 並置於連至生成的 `translations/` 目錄的連結除外；這些連結仍必須指向現有檔案。
- 確保以下網域中的任何 URL _github.com、microsoft.com、visualstudio.com、aka.ms 和 azure.com_ 都附有追蹤 ID (即 `?` 或 `&` 接着 `wt.mc_id=` 或 `WT.mc_id=`) 並置於末尾。
- 確保連結中不含國家／地區特定的語言地區設定 (即 `/en-us/` 或 `/en/`).
- 確保所有圖片均儲存在 `./images` 資料夾中。
- 確保圖片名稱具有描述性，並使用英文字元、數字及連字號。

## GitHub 工作流程

有關 PDF 匯出設定及 TypeScript 相依項目的維護，請參閱
[儲存庫工具](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

提交拉取要求時，系統會觸發四個不同的工作流程，以驗證上述規則。
只需按照此處列出的指示操作，即可通過工作流程檢查。

- [檢查相對路徑是否失效](#check-broken-relative-paths)
- [檢查路徑是否附有追蹤 ID](#check-paths-have-tracking)
- [檢查 URL 是否附有追蹤 ID](#check-urls-have-tracking)
- [檢查 URL 是否不含地區設定](#check-urls-dont-have-locale)

### 檢查相對路徑是否失效

此工作流程會確保檔案中的所有相對路徑均有效。
此儲存庫會部署至 GitHub Pages，因此輸入連結時必須格外小心，確保不會將任何人引導至錯誤位置。

若要確保連結正常運作，只需使用 VS code 進行檢查。

例如，將游標移至檔案中的任何連結上方時，系統會提示您按下 **ctrl + click**

![VS code 中提示點擊連結以開啟的螢幕截圖](../../translated_images/zh-MO/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

如果您點擊連結後發現它在本機無法使用，那麼工作流程肯定會被觸發，而且連結在 GitHub 上也無法使用。

若要修正此問題，請嘗試使用 VS code 輸入連結。

輸入 `./` 或 `../` 時，VS code 會根據您輸入的內容，提示您從可用選項中選擇。

![VS code 從快顯清單中選取相對路徑的螢幕截圖](../../translated_images/zh-MO/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

點擊所需的檔案或資料夾以沿路徑前往，即可確保路徑有效。

加入正確的相對路徑後，請儲存並推送變更，工作流程便會再次觸發，以驗證您的變更。
通過檢查後，即表示一切妥當。

### 檢查路徑是否附有追蹤 ID

此工作流程會確保相對路徑附有追蹤 ID，但連至生成的 `translations/` 目錄的連結除外。失效路徑檢查仍會驗證這些翻譯目標。
此儲存庫會部署至 GitHub Pages，因此我們需要追蹤不同檔案及資料夾之間的流轉。

若要確保相對路徑附有追蹤 ID，只需檢查路徑末尾是否有 `?wt.mc_id=` 。
如果相對路徑末尾附有此字串，即可通過此檢查。

否則，您可能會看到以下錯誤。

![GitHub 檢查路徑未附追蹤 ID 的留言螢幕截圖](../../translated_images/zh-MO/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

若要修正此問題，請嘗試開啟工作流程標示的檔案路徑，並在相對路徑末尾加入追蹤 ID。

加入追蹤 ID 後，請儲存並推送變更，工作流程便會再次觸發，以驗證您的變更。
通過檢查後，即表示一切妥當。

### 檢查 URL 是否附有追蹤 ID

此工作流程會確保所有網頁 URL 都附有追蹤資訊。
此儲存庫向所有人開放，因此您需要確保追蹤存取情況，以了解流量來自何處。

若要確保 URL 附有追蹤資訊，只需檢查 URL 末尾是否有 `?wt.mc_id=` 。
如果 URL 末尾附有此字串，即可通過此檢查。

否則，您可能會看到以下錯誤。

![GitHub 檢查 URL 未附追蹤 ID 的留言螢幕截圖](../../translated_images/zh-MO/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

若要修正此問題，請嘗試開啟工作流程標示的檔案路徑，並在 URL 末尾加入追蹤 ID。

加入追蹤 ID 後，請儲存並推送變更，工作流程便會再次觸發，以驗證您的變更。
通過檢查後，即表示一切妥當。

### 檢查 URL 是否不含地區設定

此工作流程會確保所有網頁 URL 均不含國家／地區特定的語言地區設定。
此儲存庫向全球所有人開放，因此請確保 URL 不包含您所在國家／地區的語言地區設定。

若要確保 URL 不含國家／地區的語言地區設定，只需檢查 URL 中是否有 `/en-us/` 或 `/en/` 或任何其他語言地區設定。
如果 URL 中沒有此字串，即可通過此檢查。

否則，您可能會看到以下錯誤。

![GitHub 檢查 URL 含國家／地區語言地區設定的留言螢幕截圖](../../translated_images/zh-MO/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

若要修正此問題，請嘗試開啟工作流程標示的檔案路徑，並從 URL 中移除國家／地區的語言地區設定。

移除國家／地區的語言地區設定後，請儲存並推送變更，工作流程便會再次觸發，以驗證您的變更。
通過檢查後，即表示一切妥當。

恭喜! 我們會盡快回覆您，提供有關您所作貢獻的意見。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->