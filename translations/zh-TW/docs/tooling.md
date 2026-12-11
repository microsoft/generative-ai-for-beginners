# 儲存庫工具

## 將課程內容匯出為 PDF

使用 Node.js 22 或更新版本。從儲存庫根目錄執行：

```shell
npm ci
npm run pdf:install
npm run convert
```

在 Linux 上，Playwright 可能也需要瀏覽器系統相依項目。請安裝這些項目
使用 `npx playwright install --with-deps chromium`.

轉換器會依序讀取 `docs/_sidebar.md`中的 Markdown 章節連結，
並寫入 `pdf/readme.pdf`。編輯 `docsifytopdf.js` 以變更內容檔案、
輸出路徑、列印邊界或媒體模式。相對章節圖片會從
其原始目錄解析。即使發生失敗，也一定會移除暫存 HTML。

匯出功能使用 Markdown-it 和 Playwright 的 Chromium，而非已淘汰的
docsify-to-pdf 工具鏈。轉譯文件中的 JavaScript 已停用。

## TypeScript 課程相依項目

TypeScript 課程應用程式需要 Node.js 20 或 22 及更新版本。它們會暫時
僅將 nodemon 的 minimatch 相依項目覆寫為 11 版，因為 nodemon 3.1.14
仍要求 10 版。所有鎖定的 minimatch 副本都應維持在 11.0.10 或
更新版本，包括 glob 的傳遞相依項目；nodemon 覆寫不會涵蓋該項目。
11.0.6 至 11.0.9 版本受到
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
影響。當 nodemon 上游支援已修補的 minimatch 版本時，請移除覆寫。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->