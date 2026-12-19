# 贡献

本项目欢迎贡献和建议。大多数贡献都要求您
同意贡献者许可协议 (CLA) 声明您有权
并且确实授予我们使用您贡献内容的权利。详情请访问
<https://cla.microsoft.com>.

> 重要提示：翻译此存储库中的文本时，请确保不要使用机器翻译。我们将通过社区验证翻译，因此请仅自愿翻译您精通的语言。

提交拉取请求时，CLA-bot 会自动确定您是否需要
提供 CLA，并相应地标记 PR (例如，标签、评论)。只需按照
机器人提供的说明操作即可。对于所有使用我们 CLA 的存储库，您只需完成一次此操作。

## 行为准则

本项目采用了 [Microsoft 开源行为准则](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
如需了解更多信息，请阅读 [行为准则常见问题解答](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) 或联系 [opencode@microsoft.com](mailto:opencode@microsoft.com) 提出其他问题或意见。

## 有疑问或遇到问题？

请勿针对一般支持问题创建 GitHub 问题，因为 GitHub 问题列表应当用于功能请求和错误报告。这样我们就能更轻松地跟踪代码中的实际问题或错误，并将一般讨论与代码本身分开。

## 错别字、问题、错误和贡献

向 Generative AI for Beginners 存储库提交任何更改时，请遵循以下建议。

* 进行修改前，请务必先将存储库分叉到自己的帐户
* 不要将多项更改合并到一个拉取请求中。例如，错误修复和文档更新应分别通过不同的 PR 提交
* 如果您的拉取请求显示存在合并冲突，请确保在进行修改前更新本地 main，使其与主存储库中的内容保持一致
* 如果您要提交翻译，请将所有已翻译文件放在一个 PR 中提交，因为我们不接受内容的不完整翻译
* 如果您要提交错别字修正或文档修复，在合适的情况下可以将修改合并到一个 PR 中

## 编辑范围和第三方产品

本课程重点介绍 Microsoft 技术和与供应商无关的开放标准。贡献应具有明确的教育目的，不得主要用于引入或推广第三方商业产品、托管服务、模型路由器、SDK、MCP 服务器或其他特定供应商的产品。

在说明开放标准或互操作性场景所必需、以中立方式呈现且不以某个供应商的产品或托管终结点为中心时，可以提及开源软件和第三方依赖项。如果您提议的贡献涉及特定供应商的产品或服务，请先创建问题并获得维护者批准，然后再提交拉取请求。

贡献者必须披露与其贡献中提及的产品或服务相关的雇佣关系、所有权、赞助或其他从属关系。请勿加入缺乏依据的定价、性能、安全、隐私或比较性声明。默认情况下，可运行示例不得通过外部第三方服务传输学习者数据或执行公开操作。

## 写作一般指南

- 确保所有 URL 都用方括号括起来，后接圆括号，且括号内外都没有多余空格 `[]()`.
- 确保任何相对链接 (即指向存储库中其他文件和文件夹的链接) 均以 `./` 开头，表示文件或文件夹位于当前工作目录中，或者以 `../` 开头，表示文件或文件夹位于父级工作目录中。
- 确保任何相对链接 (即指向存储库中其他文件和文件夹的链接) 都带有跟踪 ID (即 `?` 或 `&` 接着 `wt.mc_id=` 或 `WT.mc_id=`) 并将其放在末尾。指向生成的 `translations/` 目录的链接无需跟踪 ID，但仍必须指向现有文件。
- 确保来自以下域名的任何 URL _github.com、microsoft.com、visualstudio.com、aka.ms 和 azure.com_ 都带有跟踪 ID (即 `?` 或 `&` 接着 `wt.mc_id=` 或 `WT.mc_id=`) 并将其放在末尾。
- 确保链接中不含特定国家/地区的语言区域 (即 `/en-us/` 或 `/en/`).
- 确保所有图像都存储在 `./images` 文件夹中。
- 确保图像名称具有描述性，并使用英文字母、数字和连字符。

## GitHub 工作流

有关 PDF 导出设置和 TypeScript 依赖项维护，请参阅
[存储库工具](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

提交拉取请求时，将触发四个不同的工作流来验证上述规则。
只需按照此处列出的说明操作，即可通过工作流检查。

- [检查相对路径是否有效](#check-broken-relative-paths)
- [检查路径是否包含跟踪信息](#check-paths-have-tracking)
- [检查 URL 是否包含跟踪信息](#check-urls-have-tracking)
- [检查 URL 是否不含语言区域](#check-urls-dont-have-locale)

### 检查相对路径是否有效

此工作流会确保文件中的所有相对路径均有效。
此存储库部署在 GitHub Pages 上，因此输入用于连接各项内容的链接时务必格外小心，避免将任何人引向错误的位置。

要确保链接正常工作，只需使用 VS Code 进行检查。

例如，将鼠标悬停在文件中的任何链接上时，系统会提示您按 **Ctrl + 单击**

![VS Code 跟随链接的截图](../../translated_images/zh-CN/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

如果您单击某个链接后在本地无法正常打开，那么工作流肯定也会触发失败，在 GitHub 上也无法正常工作。

要解决此问题，请尝试借助 VS Code 输入链接。

输入 `./` 或 `../` 时，VS Code 会根据您输入的内容提示您从可用选项中进行选择。

![VS Code 选择相对路径的截图](../../translated_images/zh-CN/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

单击所需的文件或文件夹以沿路径选择，这样就能确保路径有效。

添加正确的相对路径后，保存并推送更改，工作流就会再次触发以验证您的更改。
如果通过检查，就可以继续了。

### 检查路径是否包含跟踪信息

此工作流会确保相对路径带有跟踪 ID，但指向生成的 `translations/` 目录的链接除外。路径有效性检查仍会验证这些翻译目标。
此存储库部署在 GitHub Pages 上，因此我们需要跟踪不同文件和文件夹之间的跳转。

要确保相对路径包含跟踪信息，只需检查路径末尾是否有以下文本 `?wt.mc_id=` 。
如果相对路径末尾附加了此内容，就能通过此检查。

如果没有，您可能会看到以下错误。

![GitHub 检查路径缺少跟踪信息的评论截图](../../translated_images/zh-CN/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

要解决此问题，请尝试打开工作流指出的文件路径，并在相对路径末尾添加跟踪 ID。

添加跟踪 ID 后，保存并推送更改，工作流就会再次触发以验证您的更改。
如果通过检查，就可以继续了。

### 检查 URL 是否包含跟踪信息

此工作流会确保所有 Web URL 都包含跟踪信息。
此存储库面向所有人开放，因此您需要确保跟踪访问情况，以了解流量来自哪里。

要确保 URL 包含跟踪信息，只需检查 URL 末尾是否有以下文本 `?wt.mc_id=` 。
如果 URL 末尾附加了此内容，就能通过此检查。

如果没有，您可能会看到以下错误。

![GitHub 检查 URL 缺少跟踪信息的评论截图](../../translated_images/zh-CN/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

要解决此问题，请尝试打开工作流指出的文件路径，并在 URL 末尾添加跟踪 ID。

添加跟踪 ID 后，保存并推送更改，工作流就会再次触发以验证您的更改。
如果通过检查，就可以继续了。

### 检查 URL 是否不含语言区域

此工作流会确保所有 Web URL 都不包含特定国家/地区的语言区域。
此存储库面向全球用户开放，因此请确保 URL 中不包含您所在国家/地区的语言区域。

要确保 URL 中不含国家/地区语言区域，只需检查其中是否有以下文本 `/en-us/` 或 `/en/` 或 URL 中任何其他位置的其他语言区域代码。
如果 URL 中没有这些内容，就能通过此检查。

如果有，您可能会看到以下错误。

![GitHub 检查 URL 中包含国家/地区语言区域的评论截图](../../translated_images/zh-CN/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

要解决此问题，请尝试打开工作流指出的文件路径，并从 URL 中移除国家/地区语言区域。

移除国家/地区语言区域后，保存并推送更改，工作流就会再次触发以验证您的更改。
如果通过检查，就可以继续了。

恭喜! 我们会尽快向您提供有关您所作贡献的反馈。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->