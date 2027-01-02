# 儲存庫工具

## 將課程內容匯出為 PDF

請使用 Node.js 22 或更新版本。在儲存庫根目錄執行：

```shell
npm ci
npm run pdf:install
npm run convert
```

在 Linux 上，Playwright 可能亦需要瀏覽器系統相依套件。請使用
以下指令 `npx playwright install --with-deps chromium`.

轉換器會讀取 `docs/_sidebar.md`中的 Markdown 章節連結，並依序
寫入 `pdf/readme.pdf`。編輯 `docsifytopdf.js` 即可變更內容檔案、
輸出路徑、列印邊距或媒體模式。相對路徑的章節圖片會以
其原始目錄為基準解析。即使發生錯誤，也一定會移除臨時 HTML。

匯出功能使用 Markdown-it 和 Playwright 的 Chromium，而非已棄用的
docsify-to-pdf 工具鏈。所呈現文件中的 JavaScript 會被停用。

## TypeScript 課程依賴項

TypeScript 課程應用程式需要 Node.js 20 或 22 及更新版本。它們會暫時
只將 nodemon 的 minimatch 依賴項覆寫為 11 版，因為 nodemon 3.1.14
仍要求使用 10 版。請確保所有已鎖定的 minimatch 副本均為 11.0.10 或更新版本，
包括 glob 的傳遞依賴項；nodemon 的覆寫設定並不涵蓋該依賴項。
11.0.6 至 11.0.9 版本受
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
當 nodemon 在上游支援已修補的 minimatch 版本後，請移除覆寫設定。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->