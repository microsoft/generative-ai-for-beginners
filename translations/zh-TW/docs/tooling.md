# 儲存庫工具

## 將課程內容匯出為 PDF

使用 Node.js 22 或更新版本。在儲存庫根目錄執行：

```shell
npm ci
npm run pdf:install
npm run convert
```

在 Linux 上，Playwright 可能也需要瀏覽器系統相依套件。請安裝這些套件
，方法是使用 `npx playwright install --with-deps chromium`.

轉換器會依序讀取 `docs/_sidebar.md`中的 Markdown 章節連結，
並寫入 `pdf/readme.pdf`。編輯 `docsifytopdf.js` 以變更內容檔案、
輸出路徑、列印邊界或媒體模式。相對章節圖片路徑會以
其原始目錄為基準解析。即使發生錯誤，也一律會移除暫存 HTML。

匯出作業使用 Markdown-it 和 Playwright 的 Chromium，而非已淘汰的
docsify-to-pdf 工具鏈。產生文件中的 JavaScript 已停用。

## TypeScript 課程相依套件

TypeScript 課程應用程式需要 Node.js 20 或 22 以上版本。它們會暫時
僅將 nodemon 的 minimatch 相依套件覆寫為 11.0.8 或更新版本，因為
nodemon 3.1.14 仍會要求使用有漏洞的 10 版。當
nodemon 上游支援已修補的 minimatch 版本時，請移除這項覆寫。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->