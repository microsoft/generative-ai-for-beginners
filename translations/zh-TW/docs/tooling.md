# 存放庫工具

## 將課程匯出為 PDF

使用 Node.js 22 或更新版本。從存放庫根目錄執行：

```shell
npm ci
npm run pdf:install
npm run convert
```

在 Linux 上，Playwright 可能也需要瀏覽器系統相依套件。請安裝這些套件
使用 `npx playwright install --with-deps chromium`.

轉換器會讀取 Markdown 章節連結 `docs/_sidebar.md`，並依序
，且會寫入 `pdf/readme.pdf`。編輯 `docsifytopdf.js` 即可變更內容檔案、
輸出路徑、列印邊界或媒體模式。相對章節圖片會從
其原始目錄解析。即使發生錯誤，也一律會移除暫存 HTML。

匯出功能使用 Markdown-it 和 Playwright 的 Chromium，而非已停用的
docsify-to-pdf 工具鏈。產生的文件中會停用 JavaScript。

## TypeScript 課程相依套件

TypeScript 課程應用程式需要 Node.js 20 或 22 以上版本。它們會暫時
只將 nodemon 的 minimatch 相依套件覆寫為 11 版，因為 nodemon 3.1.14
仍要求使用 10 版。請確保每一份鎖定的 minimatch 副本皆為 11.0.10 版或
更新版本，包括 glob 的傳遞相依套件；nodemon 的覆寫設定不會
涵蓋此相依套件。11.0.6 至 11.0.9 版本受到
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
當 nodemon 上游支援已修補的 minimatch 版本後，請移除覆寫設定。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->