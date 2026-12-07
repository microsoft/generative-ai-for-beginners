# 儲存庫工具

## 將課程內容匯出為 PDF

使用 Node.js 22 或以上版本。在儲存庫根目錄執行：

```shell
npm ci
npm run pdf:install
npm run convert
```

在 Linux 上，Playwright 可能亦需要瀏覽器系統相依項目。請使用
安裝 `npx playwright install --with-deps chromium`.

轉換器會讀取 Markdown 章節連結所在的 `docs/_sidebar.md`，並依序
寫入 `pdf/readme.pdf`。編輯 `docsifytopdf.js` 以變更內容檔案、
輸出路徑、列印邊界或媒體模式。相對章節圖片會從
其原始目錄解析。即使執行失敗，也一律會移除暫存 HTML。

匯出功能使用 Markdown-it 和 Playwright 的 Chromium，而非已停止維護的
docsify-to-pdf 工具鏈。渲染文件中的 JavaScript 已停用。

## TypeScript 課程的相依項目

TypeScript 課程應用程式需要 Node.js 20 或 22 及以上版本。它們會暫時
只將 nodemon 的 minimatch 相依項目覆寫為 11.0.8 或以上版本，因為
nodemon 3.1.14 仍要求使用有漏洞的 10 版。當
nodemon 在上游支援已修補的 minimatch 版本時，請移除這項覆寫。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->