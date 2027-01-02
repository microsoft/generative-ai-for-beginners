# 构建搜索应用程序

[![生成式 AI 和大型语言模型简介](../../../translated_images/zh-CN/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _点击上方图片观看本课视频_

LLM 不仅仅用于聊天机器人和文本生成。还可以使用嵌入构建搜索应用程序。嵌入是数据的数值表示形式，也称为向量，可用于对数据进行语义搜索。

在本课中，你将为我们的教育初创组织构建一个搜索应用程序。我们的初创组织是一个非营利组织，为发展中国家的学生提供免费教育。我们的初创组织有大量 YouTube 视频，学生可以通过这些视频学习 AI。我们的初创组织想要构建一个搜索应用程序，让学生能够通过输入问题来搜索 YouTube 视频。

例如，学生可能会输入“什么是 Jupyter Notebooks？”或“什么是 Azure ML”，搜索应用程序会返回与该问题相关的 YouTube 视频列表；更棒的是，搜索应用程序还会返回视频中包含问题答案的位置链接。

## 简介

在本课中，我们将介绍：

- 语义搜索与关键字搜索。
- 什么是文本嵌入。
- 创建文本嵌入索引。
- 搜索文本嵌入索引。

## 学习目标

完成本课后，你将能够：

- 说出语义搜索与关键字搜索之间的区别。
- 解释什么是文本嵌入。
- 使用嵌入创建用于搜索数据的应用程序。

## 为什么要构建搜索应用程序？

创建搜索应用程序将帮助你了解如何使用嵌入搜索数据。你还将学习如何构建搜索应用程序，让学生能够快速查找信息。

本课包含 Microsoft [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) YouTube 频道视频字幕的嵌入索引。AI Show 是一个教你了解 AI 和机器学习的 YouTube 频道。嵌入索引包含截至 2023 年 10 月各个 YouTube 视频字幕的嵌入。你将使用嵌入索引为我们的初创组织构建搜索应用程序。搜索应用程序会返回视频中包含问题答案的位置链接。这是帮助学生快速找到所需信息的好方法。

以下是一个针对问题“你可以在 Azure ML 中使用 rstudio 吗？”的语义查询示例。查看 YouTube 网址，你会发现网址中包含一个时间戳，可带你跳转到视频中包含问题答案的位置。

![针对问题“你可以在 Azure ML 中使用 rstudio 吗？”的语义查询](../../../translated_images/zh-CN/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## 什么是语义搜索？

你可能会想，什么是语义搜索？语义搜索是一种搜索技术，它利用查询中词语的语义或含义来返回相关结果。

下面是一个语义搜索示例。假设你想买一辆车，你可能会搜索“我的梦想之车”；语义搜索能够理解你并不是在 `dreaming` 一辆车，而是想买一辆 `ideal` 车。语义搜索能够理解你的意图并返回相关结果。另一种方法是 `keyword search`，它会按字面意思搜索关于汽车的梦境，并且通常会返回不相关的结果。

## 什么是文本嵌入？

[文本嵌入](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst)是[自然语言处理](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst)中使用的一种文本表示技术。文本嵌入是文本的语义数值表示形式。嵌入用于以便于机器理解的方式表示数据。构建文本嵌入的模型有很多；在本课中，我们将重点介绍如何使用 OpenAI 嵌入模型生成嵌入。

下面是一个示例，假设以下文本出自 AI Show YouTube 频道某一集的字幕：

```text
Today we are going to learn about Azure Machine Learning.
```

我们会将文本传递给 OpenAI Embedding API，它会返回由 1536 个数字组成的嵌入，也就是一个向量。向量中的每个数字都代表文本的一个不同方面。为简洁起见，下面列出向量中的前 10 个数字。

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## 如何创建嵌入索引？

本课的嵌入索引是通过一系列 Python 脚本创建的。你可以在本课的 'scripts` 文件夹中的 [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) 找到这些脚本以及相关说明。由于我们已为你提供嵌入索引，因此你无需运行这些脚本即可完成本课。

这些脚本执行以下操作：

1. 下载 [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) 播放列表中每个 YouTube 视频的字幕。
2. 使用 [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst)，尝试从 YouTube 视频字幕的前 3 分钟中提取演讲者姓名。每个视频的演讲者姓名都存储在名为 `embedding_index_3m.json` 的嵌入索引中。
3. 然后将字幕文本分块为 **3 分钟的文本片段**。每个片段会与下一片段重叠约 20 个单词，以确保片段的嵌入不会被截断，并提供更好的搜索上下文。
4. 然后将每个文本片段传递给 OpenAI Chat API，将文本总结为 60 个单词。摘要也存储在嵌入索引 `embedding_index_3m.json` 中。
5. 最后，将片段文本传递给 OpenAI Embedding API。Embedding API 会返回一个由 1536 个数字组成的向量，用于表示该片段的语义含义。片段及其 OpenAI 嵌入向量存储在嵌入索引 `embedding_index_3m.json` 中。

### 向量数据库

为了简化本课内容，嵌入索引存储在名为 `embedding_index_3m.json` 的 JSON 文件中，并加载到 Pandas DataFrame 中。但是，在生产环境中，嵌入索引会存储在向量数据库中，例如 [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst)、[Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst)、[Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst)、[Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst) 等等。

## 理解余弦相似度

我们已经了解了文本嵌入；下一步是学习如何使用文本嵌入搜索数据，尤其是如何使用余弦相似度查找与给定查询最相似的嵌入。

### 什么是余弦相似度？

余弦相似度是衡量两个向量相似程度的指标，你也会听到它被称为 `nearest neighbor search`。要执行余弦相似度搜索，你需要使用 OpenAI Embedding API 将 _查询_ 文本进行_向量化_。然后计算查询向量与嵌入索引中每个向量之间的_余弦相似度_。请记住，嵌入索引中包含每个 YouTube 视频字幕文本片段对应的向量。最后，按余弦相似度对结果排序，余弦相似度最高的文本片段与查询最相似。

从数学角度来看，余弦相似度衡量的是投影在多维空间中的两个向量之间夹角的余弦值。这种度量很有用，因为如果两个文档由于大小差异而在欧几里得距离上相距很远，它们之间的夹角仍可能较小，因此余弦相似度较高。有关余弦相似度公式的更多信息，请参阅[余弦相似度](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst)。

## 构建你的第一个搜索应用程序

接下来，我们将学习如何使用嵌入构建搜索应用程序。该搜索应用程序将允许学生通过输入问题来搜索视频。它会返回与问题相关的视频列表，还会返回视频中包含问题答案的位置链接。

此解决方案请使用 Python 3.12 或更高版本；新环境推荐使用 Python 3.14.11。请遵循 [本地设置指南](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) ，在 Windows、macOS 或 Linux 上进行设置，并在单独的环境中安装本课程所需的依赖项。

## 作业 - 构建搜索应用程序，帮助学生

我们在本课开头介绍了我们的初创组织。现在该帮助学生构建搜索应用程序来完成评估了。

在本作业中，你将创建用于构建搜索应用程序的 Azure OpenAI 服务。你将创建以下 Azure OpenAI 服务。完成本作业需要 Azure 订阅。

### 启动 Azure Cloud Shell

1. 登录 [Azure 门户](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst)。
2. 选择 Azure 门户右上角的 Cloud Shell 图标。
3. 选择 **Bash** 作为环境类型。

#### 创建资源组

> 本说明使用位于美国东部、名为“semantic-video-search”的资源组。
> 你可以更改资源组名称，但更改资源的位置时，
> 请查看[模型可用性表](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst)。

```shell
az group create --name semantic-video-search --location eastus
```

#### 创建 Azure OpenAI 服务资源

在 Azure Cloud Shell 中运行以下命令，创建 Azure OpenAI 服务资源。

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### 获取此应用程序所需的终结点和密钥

在 Azure Cloud Shell 中运行以下命令，获取 Azure OpenAI 服务资源的终结点和密钥。

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### 部署 OpenAI 嵌入模型

在 Azure Cloud Shell 中运行以下命令，部署 OpenAI 嵌入模型。

```shell
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name text-embedding-3-small \
    --model-name text-embedding-3-small \
    --model-version "1"  \
    --model-format OpenAI \
    --sku-capacity 100 --sku-name "Standard"
```

## 解决方案

在 GitHub Codespaces 中打开[解决方案笔记本](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst)，并按照 Jupyter Notebook 中的说明操作。

运行笔记本时，系统会提示你输入查询。输入框如下所示：

![供用户输入查询的输入框](../../../translated_images/zh-CN/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## 做得好！继续学习

完成本课后，查看我们的[生成式 AI 学习合集](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst)，继续提升你的生成式 AI 知识！

前往第 9 课，了解如何[构建图像生成应用程序](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)！

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->