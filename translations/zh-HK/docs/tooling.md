# 儲存庫工具

## 將課程內容匯出為 PDF

請使用 Node.js 22 或更新版本。在儲存庫根目錄執行：

```shell
npm ci
npm run pdf:install
npm run convert
```

在 Linux 上，Playwright 可能亦需要瀏覽器系統相依套件。請安裝它們
時使用 `npx playwright install --with-deps chromium`.

轉換器會讀取 `docs/_sidebar.md`中的 Markdown 章節連結，並依序
然後寫入 `pdf/readme.pdf`。編輯 `docsifytopdf.js` 以變更目錄檔案、
輸出路徑、列印邊界或媒體模式。相對章節圖片會從
其原始目錄解析。臨時 HTML 一律會移除，即使發生錯誤也一樣。

匯出功能使用 Markdown-it 和 Playwright 的 Chromium，而非已停用的
docsify-to-pdf 工具鏈。轉譯文件中的 JavaScript 會停用。

## TypeScript 課程相依套件

TypeScript 課程應用程式需要 Node.js 20 或 22 及更新版本。它們會暫時
只將 nodemon 的 minimatch 相依套件覆寫為 11 版，因為 nodemon 3.1.14
仍要求使用 10 版。請確保每份鎖定的 minimatch 副本皆為 11.0.10 或
更新版本，包括 glob 的傳遞相依套件；nodemon 的覆寫並不涵蓋該相依套件。
11.0.6 至 11.0.9 版本受
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
影響。當 nodemon 在上游支援已修補的 minimatch 版本後，請移除覆寫設定。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->