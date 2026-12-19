# 仓库工具

## 将课程内容导出为 PDF

使用 Node.js 22 或更高版本。在仓库根目录运行：

```shell
npm ci
npm run pdf:install
npm run convert
```

在 Linux 上，Playwright 可能还需要浏览器系统依赖。请安装它们
使用 `npx playwright install --with-deps chromium`.

转换器会按顺序读取 `docs/_sidebar.md`中的 Markdown 章节链接，
并将其写入 `pdf/readme.pdf`。编辑 `docsifytopdf.js` 以更改内容文件、输出路径、打印页边距或媒体模式。相对路径的章节图片会从
各自的原始目录中解析。无论是否发生错误，临时 HTML 都会被删除。
的内容文件、

导出使用 Markdown-it 和 Playwright 的 Chromium，而不是已弃用的
docsify-to-pdf 工具链。渲染文档中的 JavaScript 已禁用。

## TypeScript 课程依赖项

TypeScript 课程应用需要 Node.js 20 或 22 及更高版本。它们会临时
仅将 nodemon 的 minimatch 依赖覆盖为 11 版本，因为 nodemon 3.1.14
仍要求使用 10 版本。请确保每个锁定的 minimatch 副本均为 11.0.10 或
更高版本，包括 glob 的传递依赖；nodemon 的覆盖不会
涵盖该依赖。11.0.6 至 11.0.9 版本受
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
影响。等上游 nodemon 支持已修补的 minimatch 版本后，请移除该覆盖。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->