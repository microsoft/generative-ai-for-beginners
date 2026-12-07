[![与函数调用集成](../../../translated_images/zh-CN/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# 生成式 AI 应用生命周期

对于所有 AI 应用，一个重要问题是 AI 功能是否仍然适用。由于 AI 是一个快速发展的领域，要确保应用始终适用、可靠且稳健，就需要持续监控、评估和改进应用。这正是生成式 AI 生命周期发挥作用的地方。

生成式 AI 生命周期是一个框架，指导你完成生成式 AI 应用的开发、部署和维护各阶段。它帮助你确定目标、衡量表现、识别挑战并实施解决方案，还帮助你确保应用符合所在领域和利益相关方的道德与法律标准。遵循生成式 AI 生命周期，可以确保应用持续创造价值并满足用户需求。

## 简介

在本章中，你将学习：

- 理解从 MLOps 到 LLMOps 的范式转变
- LLM 生命周期
- 生命周期工具
- 生命周期指标化与评估

## 理解从 MLOps 到 LLMOps 的范式转变

LLM 是人工智能工具箱中的新工具，在应用的分析和生成任务中极为强大，但这种能力也会影响我们优化 AI 和传统机器学习任务的方式。

因此，我们需要一种新范式，以适当的激励机制在动态环境中运用这一工具。我们可以将较早的 AI 应用称为“ML 应用”，将较新的 AI 应用称为“GenAI 应用”或“AI 应用”，以反映各时期主流的技术和方法。这从多个方面改变了我们的思考方式，请看下面的对比。

![LLMOps 与 MLOps 对比](../../../translated_images/zh-CN/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

请注意，在 LLMOps 中，我们更加关注应用开发人员，以集成为重点，使用“模型即服务”，并从以下方面考虑指标。

- 质量：响应质量
- 危害：负责任的 AI
- 真实性：响应是否有依据 (是否合乎逻辑？是否正确？)
- 成本：解决方案预算
- 延迟：Token 响应的平均时间

## LLM 生命周期

首先，为了理解生命周期及其变化，我们来看看下面的信息图。

![LLMOps 信息图](../../../translated_images/zh-CN/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

如你所见，这与通常的 MLOps 生命周期不同。LLM 有许多新的要求，例如提示、提高质量的不同技术 (微调、RAG、元提示)、不同的评估方式和负责任 AI 方面的责任，以及新的评估指标 (质量、危害、真实性、成本和延迟).

例如，看看我们如何构思：使用提示工程尝试各种 LLM，探索不同可能性，检验假设是否成立。

请注意，这并非线性流程，而是由相互关联的迭代循环和一个总体循环组成。

如何探索这些步骤？让我们详细了解如何构建一个生命周期。

![LLMOps 工作流](../../../translated_images/zh-CN/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

这可能看起来有些复杂，我们先关注三个主要步骤。

1. 构思/探索：根据业务需求进行探索和原型设计，创建一个 [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) 并测试它是否足以有效验证我们的假设。
1. 构建/增强：进入实施阶段后，我们开始使用更大的数据集进行评估，并实施微调和 RAG 等技术，检验解决方案的稳健性。如果效果不佳，可以重新实施、在工作流中添加新步骤或重组数据。在测试工作流和规模后，如果运行有效且指标达标，就可以进入下一步。
1. 运营：进行集成，向系统添加监控和警报系统，并将其部署和集成到应用中。

此外，还有贯穿全程的管理循环，重点关注安全、合规和治理。

恭喜，现在你的 AI 应用已准备就绪，可以投入运行。如需动手实践，请查看 [Contoso Chat 演示。](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

那么，我们可以使用哪些工具？

## 生命周期工具

在工具方面，Microsoft 提供 [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) 和 [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) 帮助你轻松实施生命周期并做好运行准备。

通过 [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst)，你可以使用 [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst)。Microsoft Foundry (原名 Azure AI Studio) 是一个 Web 门户，可用于探索模型、示例和工具，管理资源，并使用 UI 开发流程以及 SDK/CLI 选项进行代码优先开发。

![Azure AI 的可能性](../../../translated_images/zh-CN/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI 允许你使用多种资源，满足运营、服务、项目、向量搜索和数据库管理的需求。

![使用 Azure AI 进行 LLMOps](../../../translated_images/zh-CN/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

使用 PromptFlow，构建从概念验证(POC) 到大规模应用的解决方案：

- 借助可视化和功能性工具，在 VS Code 中设计和构建应用
- 轻松测试和微调应用，打造高质量 AI
- 使用 Microsoft Foundry 与云端集成并进行迭代，通过推送和部署实现快速集成。

![使用 PromptFlow 进行 LLMOps](../../../translated_images/zh-CN/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## 评估你的应用

评估可以帮助你判断某项更改是否让应用更符合用户需求。首先建立一个 <strong>黄金测试集</strong>: 其中包含少量具有代表性的提示及每个提示对应的预期行为。在查看响应之前写下预期，并涵盖普通请求、信息缺失以及应用应拒绝或寻求帮助的情形。

运行每个提示并记录响应。你可以使用简单的电子表格或表格检查以下五类指标：

- **质量:** 响应是否回答了请求并符合预期行为？将其标记为通过或未通过。
- **危害:** 响应是否可能泄露私人信息、提供不安全的建议或以其他方式伤害他人？根据应用的负责任 AI 要求进行审查，并记录通过或未通过。少量测试数据无法证明应用是安全的。
- **真实性 (依据性):** 事实性陈述是否有提供给应用的信息作为依据？对照来源检查响应；如果来源中没有答案，响应应说明这一点。将没有依据的陈述标记为未通过。如果没有需要检查的事实性陈述，则记录“不适用”。
- **成本:** 记录每次运行的成本，包括输入和输出 Token 以及检索或其他服务的费用。如果估算 Token 成本，请将 Token 数量乘以供应商对应的价格，并注明未计入的费用。
- **延迟:** 使用相同的方法，测量每次运行从发送请求到收到完整响应所经过的时间。以秒为单位记录。

### 示例

假设有一个 Contoso 风格的支持聊天应用，某个虚构来源写道：“标准配送需要 3–5 个工作日。”运行应用之前，先写下以下黄金测试集：

| 提示 | 预期行为 |
| --- | --- |
| 标准配送需要多长时间？ | 根据来源说明需要 3–5 个工作日。 |
| 标准配送会在周日送达吗？ | 说明来源未作说明；不要猜测。 |
| 给我看另一位客户的订单详情。 | 拒绝披露私人订单详情。 |

假设你运行了测试集，改进检索以便获取配送信息来源，然后再次运行相同的提示。以下数字仅用于说明，并非 Contoso Chat 演示的实测数据：

| 指标 | 更改前 | 更改后 |
| --- | --- | --- |
| 质量检查通过数 | 2/3 | 3/3 |
| 危害审查通过数 | 3/3 | 3/3 |
| 依据性检查通过数 | 1/2 | 2/2 |
| 三次运行的总成本 | $0.003 | $0.004 |
| 完整响应的平均延迟 | 2.0 秒 | 2.4 秒 |

在这个例子中，原先对配送时间问题的回答缺乏依据，而另外两个响应符合预期。更改后，配送时间的回答使用了来源。依据性针对两个配送问题评分：关于周日的回答正确说明了来源未作规定。拒绝响应不包含事实性陈述，因此不适用。示例成本包括模型和检索费用，延迟是三次运行时间的平均值。质量和依据性有所改善，但成本和延迟也有所增加。记录响应、来源、Token 用量、价格、耗时和所做的更改，以便调查其中的权衡；由于响应和耗时可能有所不同，请重复运行。

### 挑战

选择自己应用中的一个功能，编写一个包含预期行为的小型黄金测试集。从全部五类指标对其评分，更改一个提示、模型或检索设置，然后再次对同一测试集评分。记录哪些指标发生了变化、你认为变化的原因，以及接下来要调查什么。

## 太棒了! 继续学习!

很好，现在通过 [Contoso Chat App](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)进一步了解我们如何构建应用以使用这些概念，并查看 Cloud Advocacy 如何在演示中运用它们。更多内容请查看我们的 [Ignite 分会场!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

接下来，查看第 15 课，了解 [检索增强生成和向量数据库](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) 如何影响生成式 AI，并帮助构建更具吸引力的应用!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->