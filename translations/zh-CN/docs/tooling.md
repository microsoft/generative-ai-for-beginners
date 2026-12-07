# 仓库工具

## 将课程导出为 PDF

使用 Node.js 22 或更高版本。在仓库根目录运行：

```shell
npm ci
npm run pdf:install
npm run convert
```

在 Linux 上，Playwright 可能还需要浏览器系统依赖。使用
`npx playwright install --with-deps chromium` 安装。

转换器按顺序读取 `docs/_sidebar.md` 中的 Markdown 章节链接，
并写入 `pdf/readme.pdf`。编辑 `docsifytopdf.js` 以更改内容文件、
输出路径、打印边距或媒体模式。章节图片的相对路径从其原始目录解析。
临时 HTML 始终会被删除，包括发生故障时。

导出使用 Markdown-it 和 Playwright 的 Chromium，而不是已弃用的
docsify-to-pdf 工具链。渲染文档中的 JavaScript 已禁用。

## TypeScript 课程依赖项

TypeScript 课程应用需要 Node.js 20 或 22 及更高版本。它们会临时
将 nodemon 的 minimatch 依赖项覆盖为 11.0.8 或更高版本，因为
nodemon 3.1.14 仍请求存在漏洞的 10 版本。当
nodemon 上游支持已修补的 minimatch 版本后，请移除该覆盖。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->