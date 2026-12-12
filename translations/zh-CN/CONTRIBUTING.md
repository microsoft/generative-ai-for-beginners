# 贡献指南

本项目欢迎贡献和建议。大多数贡献都需要您
同意《贡献者许可协议》 (CLA) 声明您有权授予我们
并且确实授予我们使用您贡献内容的权利。详情请访问
<https://cla.microsoft.com>.

> 重要提示：翻译此存储库中的文本时，请确保不要使用机器翻译。我们会通过社区审核翻译，因此请只报名翻译您熟练掌握的语言。

提交拉取请求时，CLA 机器人会自动确定您是否需要
提供 CLA，并对拉取请求进行相应标注 (例如，添加标签或评论)。只需按照
机器人提供的说明操作即可。对于所有使用我们 CLA 的存储库，您只需完成一次此流程。

## 行为准则

本项目已采用 [Microsoft 开源行为准则](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
如需了解更多信息，请阅读 [行为准则常见问题](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) 或联系 [opencode@microsoft.com](mailto:opencode@microsoft.com) 提出其他问题或意见。

## 有疑问或遇到问题？

请不要为一般支持问题创建 GitHub issue，因为 GitHub 问题列表应用于功能请求和错误报告。这样我们就能更轻松地跟踪代码中的实际问题或错误，并将一般讨论与代码本身分开。

## 错别字、问题、错误和贡献

向 Generative AI for Beginners 存储库提交任何更改时，请遵循以下建议。

* 进行修改前，请始终先将存储库复刻到您自己的帐户
* 不要在一个拉取请求中合并多项更改。例如，修复错误和更新文档应分别通过不同的拉取请求提交
* 如果您的拉取请求显示存在合并冲突，请确保在进行修改前，将本地 main 更新为与主存储库中的内容一致
* 如果您要提交翻译，请将所有已翻译文件放在一个拉取请求中提交，因为我们不接受内容的部分翻译
* 如果您要提交错别字修正或文档修复，可以酌情将多项修改合并到一个拉取请求中

## 编辑范围和第三方产品

本课程重点介绍 Microsoft 技术和厂商中立的开放标准。贡献内容应有明确的教育目的，不得主要用于引入或推广第三方商业产品、托管服务、模型路由器、SDK、MCP 服务器或其他特定厂商的产品。

如果开源软件和第三方依赖项对于解释开放标准或互操作场景确有必要，可以在保持中立、且不以某厂商的产品或托管端点为中心的前提下提及。如果您拟提交的贡献包含特定厂商的产品或服务，请先创建 issue 并获得维护者批准，然后再提交拉取请求。

贡献者必须披露与贡献中提及的产品或服务有关的任何雇佣关系、所有权、赞助或其他关联。请勿提供缺乏依据的定价、性能、安全性、隐私或比较性声明。默认情况下，可运行示例不得传输学习者数据，也不得通过外部第三方服务执行公开操作。

## 编写通用指南

- 确保所有 URL 都用方括号括起来，后面紧跟圆括号，括号内外均不得有多余空格 `[]()`.
- 确保任何相对链接 (即指向存储库中其他文件和文件夹的链接) 都以 `./` 表示文件或文件夹位于当前工作目录中，或者 `../` 表示文件或文件夹位于父级工作目录中。
- 确保任何相对链接 (即指向存储库中其他文件和文件夹的链接) 都包含跟踪 ID (即 `?` 或 `&` 然后 `wt.mc_id=` 或 `WT.mc_id=`) 并将其放在末尾。指向生成的 `translations/` 目录中的链接无需包含跟踪 ID，但仍必须指向现有文件。
- 确保以下域名中的所有 URL _github.com、microsoft.com、visualstudio.com、aka.ms 和 azure.com_ 都包含跟踪 ID (即 `?` 或 `&` 然后 `wt.mc_id=` 或 `WT.mc_id=`) 并将其放在末尾。
- 确保链接中不包含特定国家/地区的语言区域代码 (即 `/en-us/` 或 `/en/`).
- 确保所有图像都存储在 `./images` 文件夹中。
- 确保图像名称具有描述性，并使用英文字母、数字和连字符。

## GitHub 工作流

有关 PDF 导出设置和 TypeScript 依赖项维护，请参阅
[存储库工具](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

提交拉取请求后，会触发四个不同的工作流来验证上述规则。
只需按照此处列出的说明操作，即可通过工作流检查。

- [检查相对路径是否有效](#check-broken-relative-paths)
- [检查路径是否包含跟踪信息](#check-paths-have-tracking)
- [检查 URL 是否包含跟踪信息](#check-urls-have-tracking)
- [检查 URL 是否包含语言区域代码](#check-urls-dont-have-locale)

### 检查相对路径是否有效

此工作流会确保文件中的所有相对路径均有效。
此存储库部署在 GitHub Pages 上，因此输入链接时务必格外小心，确保它们不会将任何人引向错误位置。

要确保链接正常工作，只需使用 VS Code 进行检查。

例如，将鼠标悬停在文件中的任何链接上时，系统会提示您按 **Ctrl + 单击**

![VS Code 中跟随链接的屏幕截图](../../translated_images/zh-CN/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

如果单击链接后它在本地无法正常工作，那么它肯定也会触发工作流检查失败，并且在 GitHub 上无法正常工作。

要解决此问题，请尝试借助 VS Code 输入链接。

输入 `./` 或 `../` 时，VS Code 会根据您输入的内容提示您从可用选项中进行选择。

![VS Code 中选择相对路径的屏幕截图](../../translated_images/zh-CN/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

单击所需的文件或文件夹以沿路径导航，这样就能确保路径有效。

添加正确的相对路径后，保存并推送更改，工作流就会再次触发，以验证您的更改。
如果通过检查，就说明可以继续了。

### 检查路径是否包含跟踪信息

此工作流会确保相对路径包含跟踪 ID，但指向生成的 `translations/` 目录的链接除外。路径有效性检查仍会验证这些翻译目标。
此存储库部署在 GitHub Pages 上，因此我们需要跟踪不同文件和文件夹之间的跳转。

要确保相对路径包含跟踪信息，只需检查路径末尾是否有 `?wt.mc_id=` 。
如果相对路径末尾附加了该内容，就能通过此检查。

如果没有，您可能会看到以下错误。

![GitHub 检查提示路径缺少跟踪信息的评论截图](../../translated_images/zh-CN/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

要解决此问题，请尝试打开工作流指出的文件路径，并在相对路径末尾添加跟踪 ID。

添加跟踪 ID 后，保存并推送更改，工作流就会再次触发，以验证您的更改。
如果通过检查，就说明可以继续了。

### 检查 URL 是否包含跟踪信息

此工作流会确保所有 Web URL 都包含跟踪信息。
此存储库面向所有人开放，因此您需要确保跟踪访问情况，以便了解流量来自何处。

要确保 URL 包含跟踪信息，只需检查 URL 末尾是否有 `?wt.mc_id=` 。
如果 URL 末尾附加了该内容，就能通过此检查。

如果没有，您可能会看到以下错误。

![GitHub 检查提示 URL 缺少跟踪信息的评论截图](../../translated_images/zh-CN/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

要解决此问题，请尝试打开工作流指出的文件路径，并在 URL 末尾添加跟踪 ID。

添加跟踪 ID 后，保存并推送更改，工作流就会再次触发，以验证您的更改。
如果通过检查，就说明可以继续了。

### 检查 URL 是否不含语言区域代码

此工作流会确保任何 Web URL 中都不包含特定国家/地区的语言区域代码。
此存储库面向世界各地的所有人开放，因此请确保 URL 中不包含您所在国家/地区的语言区域代码。

要确保 URL 中不含国家/地区语言区域代码，只需检查 URL 中是否有 `/en-us/` 或 `/en/` 或 URL 中任意位置的其他语言区域代码。
如果 URL 中不存在这些内容，就能通过此检查。

如果存在，您可能会看到以下错误。

![GitHub 检查提示 URL 中包含国家/地区语言区域代码的评论截图](../../translated_images/zh-CN/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

要解决此问题，请尝试打开工作流指出的文件路径，并从 URL 中移除国家/地区语言区域代码。

移除国家/地区语言区域代码后，保存并推送更改，工作流就会再次触发，以验证您的更改。
如果通过检查，就说明可以继续了。

恭喜! 我们会尽快回复您，并提供有关您贡献的反馈。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->