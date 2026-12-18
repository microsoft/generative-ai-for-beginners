# 貢獻

本專案歡迎各位提出貢獻和建議。大部分貢獻都要求您
同意《貢獻者授權協議》 (CLA) 聲明您有權，
並確實授予我們使用您貢獻內容的權利。詳情請參閱
<https://cla.microsoft.com>.

> 重要提示：翻譯此存放庫中的文字時，請確保不要使用機器翻譯。我們會透過社群核實翻譯，因此請只認領您精通語言的翻譯工作。

提交提取要求時，CLA 機械人會自動判斷您是否需要
提供 CLA，並為 PR 加上適當標記 (例如標籤、留言)。只需按照機械人的
指示操作即可。在所有使用我們 CLA 的存放庫中，您只需執行一次此程序。

## 行為守則

本專案採用 [Microsoft 開源行為守則](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
如需更多資訊，請閱讀 [行為守則常見問題](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) 或聯絡 [opencode@microsoft.com](mailto:opencode@microsoft.com) 提出其他問題或意見。

## 有疑問或遇到問題？

一般支援問題請勿在 GitHub 提交 issue，因為 GitHub 的 issue 清單應用於功能要求和錯誤報告。這樣我們便能更輕易地追蹤程式碼中的實際問題或錯誤，並將一般討論與程式碼本身分開。

## 錯字、問題、錯誤及貢獻

每當您要提交對 Generative AI for Beginners 存放庫的任何變更時，請遵循以下建議。

* 進行修改前，請務必先將存放庫分叉至自己的帳戶
* 請勿在同一個提取要求中合併多項變更。例如，請分別提交錯誤修正和文件更新的 PR
* 如果您的提取要求顯示合併衝突，請先確保本機的 main 與主存放庫中的內容一致，再進行修改
* 如果您要提交翻譯，請將所有已翻譯檔案放在同一個 PR 中提交，因為我們不接受內容的不完整翻譯
* 如果您要提交錯字修正或文件修正，則可在合適情況下將修改合併至單一 PR

## 編輯範圍及第三方產品

本課程專注於 Microsoft 技術和不依賴供應商的開放標準。貢獻內容應有明確的教育用途，不得主要用於引入或推廣第三方商業產品、代管服務、模型路由器、SDK、MCP 伺服器或其他特定供應商的產品。

如有必要用來解釋開放標準或互通性情境，開源軟件和第三方相依項目可以在中立、不以供應商產品或代管端點為重點的情況下提及。如果您建議的貢獻包含特定供應商的產品或服務，請先提交 issue 並取得維護者批准，然後再提交提取要求。

貢獻者必須披露其與貢獻內容中提及的產品或服務有關的任何僱傭、持有權益、贊助或其他關係。請勿加入未經證實的價格、效能、安全性、私隱或比較聲明。可執行範例預設不得透過外部第三方服務傳送學習者資料或執行公開操作。

## 撰寫的一般指引

- 請確保所有 URL 均以方括號括起，並緊接一對括號，兩者之間及括號內都不可有額外空格 `[]()`.
- 請確保任何相對連結 (即指向存放庫中其他檔案和資料夾的連結) 均以 `./` 開頭，表示檔案或資料夾位於目前工作目錄，或以 `../` 開頭，表示檔案或資料夾位於上層工作目錄。
- 請確保任何相對連結 (即指向存放庫中其他檔案和資料夾的連結) 均包含追蹤 ID (即 `?` 或 `&` 接着是 `wt.mc_id=` 或 `WT.mc_id=`) 並置於連結結尾。指向已產生的 `translations/` 目錄的連結毋須包含追蹤 ID，但仍必須指向現有檔案。
- 請確保來自以下網域的任何 URL _github.com、microsoft.com、visualstudio.com、aka.ms 和 azure.com_ 均包含追蹤 ID (即 `?` 或 `&` 接着是 `wt.mc_id=` 或 `WT.mc_id=`) 並置於 URL 結尾。
- 請確保連結不包含特定國家的地區設定 (即 `/en-us/` 或 `/en/`).
- 請確保所有圖片均儲存在 `./images` 資料夾中。
- 請使用英文字元、數字和連字號為圖片命名，以確保圖片名稱具有描述性。

## GitHub 工作流程

如需 PDF 匯出設定和 TypeScript 相依項目維護的資訊，請參閱
[存放庫工具](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

提交提取要求時，系統會觸發四個不同的工作流程，以驗證上述規則。
只需按照此處列出的指示操作，即可通過工作流程檢查。

- [檢查相對路徑是否有效](#check-broken-relative-paths)
- [檢查路徑是否包含追蹤資訊](#check-paths-have-tracking)
- [檢查 URL 是否包含追蹤資訊](#check-urls-have-tracking)
- [檢查 URL 是否不含地區設定](#check-urls-dont-have-locale)

### 檢查相對路徑是否有效

此工作流程會確保檔案中的任何相對路徑均有效。
此存放庫部署於 GitHub Pages，因此輸入連結時必須格外小心，確保連結能正確串連各項內容，不會將任何人帶到錯誤位置。

如要確保連結正常運作，只需使用 VS Code 檢查即可。

例如，將游標停在檔案中的任何連結上時，系統會提示您按下 **Ctrl + 點擊**

![VS Code 點擊連結的螢幕截圖](../../translated_images/zh-MO/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

如果您點擊連結後發現它在本機無法運作，那麼它肯定會觸發工作流程，而且在 GitHub 上也無法運作。

如要修正此問題，請嘗試使用 VS Code 輸入連結。

輸入 `./` 或 `../` 時，VS Code 會根據您輸入的內容，提示您從可用選項中選擇。

![VS Code 選擇相對路徑的螢幕截圖](../../translated_images/zh-MO/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

點擊所需的檔案或資料夾以選取路徑，便可確保路徑有效。

加入正確的相對路徑後，請儲存並推送變更，工作流程便會再次觸發，以驗證您的變更。
如果通過檢查，便大功告成。

### 檢查路徑是否包含追蹤資訊

此工作流程會確保相對路徑包含追蹤 ID，但指向已產生的 `translations/` 目錄的連結除外。路徑有效性檢查仍會驗證這些翻譯目標。
此存放庫部署於 GitHub Pages，因此我們需要追蹤不同檔案和資料夾之間的瀏覽動向。

如要確保相對路徑包含追蹤資訊，只需檢查路徑結尾是否有以下文字 `?wt.mc_id=` 。
如果相對路徑附有此文字，便可通過此檢查。

否則，您可能會看到以下錯誤。

![GitHub 檢查路徑缺少追蹤資訊的留言螢幕截圖](../../translated_images/zh-MO/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

如要修正此問題，請嘗試開啟工作流程標示的檔案路徑，並在相對路徑結尾加入追蹤 ID。

加入追蹤 ID 後，請儲存並推送變更，工作流程便會再次觸發，以驗證您的變更。
如果通過檢查，便大功告成。

### 檢查 URL 是否包含追蹤資訊

此工作流程會確保所有網絡 URL 均包含追蹤資訊。
此存放庫開放予所有人使用，因此您需要追蹤存取情況，以了解流量來源。

如要確保 URL 包含追蹤資訊，只需檢查 URL 結尾是否有以下文字 `?wt.mc_id=` 。
如果 URL 附有此文字，便可通過此檢查。

否則，您可能會看到以下錯誤。

![GitHub 檢查 URL 缺少追蹤資訊的留言螢幕截圖](../../translated_images/zh-MO/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

如要修正此問題，請嘗試開啟工作流程標示的檔案路徑，並在 URL 結尾加入追蹤 ID。

加入追蹤 ID 後，請儲存並推送變更，工作流程便會再次觸發，以驗證您的變更。
如果通過檢查，便大功告成。

### 檢查 URL 是否不含地區設定

此工作流程會確保任何網絡 URL 均不包含特定國家的地區設定。
此存放庫開放予世界各地的人士使用，因此請確保 URL 不包含您所在國家的地區設定。

如要確保 URL 不包含國家地區設定，只需檢查 URL 中是否有以下文字 `/en-us/` 或 `/en/` 或任何其他語言地區設定。
如果 URL 中沒有這些內容，便可通過此檢查。

否則，您可能會看到以下錯誤。

![GitHub 檢查 URL 包含國家地區設定的留言螢幕截圖](../../translated_images/zh-MO/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

如要修正此問題，請嘗試開啟工作流程標示的檔案路徑，並從 URL 中移除國家地區設定。

移除國家地區設定後，請儲存並推送變更，工作流程便會再次觸發，以驗證您的變更。
如果通過檢查，便大功告成。

恭喜! 我們會盡快回覆您，提供有關您這項貢獻的意見。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->