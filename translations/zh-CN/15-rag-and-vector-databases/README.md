# 检索增强生成 (RAG) 与向量数据库

[![检索增强生成 (RAG) 与向量数据库](../../../translated_images/zh-CN/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

在搜索应用课程中，我们简要学习了如何将自己的数据集成到大型语言模型中 (LLM)。本课程将深入探讨如何在 LLM 应用中 grounding 数据、这一过程的运作机制，以及数据存储方法，包括嵌入和文本。

> <strong>视频即将推出</strong>

## 简介

本课程将涵盖以下内容：

- RAG 简介：它是什么，以及为什么在人工智能中使用它 (人工智能).

- 了解什么是向量数据库，并为我们的应用创建一个。

- 如何将 RAG 集成到应用中的实践示例。

## 学习目标

完成本课程后，你将能够：

- 阐释 RAG 在数据检索和处理中的重要性。

- 搭建 RAG 应用，并使用你的数据为 LLM 提供依据

- 在 LLM 应用中有效地集成 RAG 和向量数据库。

## 我们的场景：使用自有数据增强 LLM

在本课程中，我们想要将自己的笔记添加到教育初创公司的应用中，让聊天机器人能够获取有关不同主题的更多信息。利用这些笔记，学习者可以更好地学习和理解不同主题，从而更轻松地备考。为了创建这个场景，我们将使用：

- `Azure OpenAI:` 用于创建聊天机器人的 LLM

- `AI for beginners' lesson on Neural Networks`：这将是我们用来为 LLM 提供依据的数据

- `Azure AI Search` 以及 `Azure Cosmos DB:` 用于存储数据并创建搜索索引的向量数据库

用户可以根据笔记创建练习测验和复习闪卡，并将笔记总结成简明的概览。首先，让我们了解什么是 RAG 以及它如何工作：

## 检索增强生成 (RAG)

由 LLM 驱动的聊天机器人会处理用户提示并生成回复。它旨在提供交互体验，并与用户讨论各种主题。不过，它的回复受限于所提供的上下文和基础训练数据。例如，GPT-4 的知识截止时间是 2021 年 9 月，这意味着它不了解此后发生的事件。此外，用于训练 LLM 的数据不包含个人笔记或公司产品手册等机密信息。

### RAG 的 (检索增强生成) 工作原理

![展示 RAG 工作原理的示意图](../../../translated_images/zh-CN/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

假设你想部署一个能根据笔记创建测验的聊天机器人，就需要将它连接到知识库。这正是 RAG 可以发挥作用的地方。RAG 的工作流程如下：

- **知识库:** 在检索之前，需要先摄取并预处理这些文档，通常会将大型文档拆分成较小的文本块，将其转换为文本嵌入，并存储在数据库中。

- **用户查询:** 用户提出问题

- **检索:** 用户提出问题时，嵌入模型会从我们的知识库中检索相关信息，为提示提供更多上下文。

- **增强生成:** LLM 会根据检索到的数据完善回复。这样生成的回复不仅基于预训练数据，还会包含所添加上下文中的相关信息。检索到的数据用于增强 LLM 的回复。随后，LLM 会返回对用户问题的回答。

![展示 RAG 架构的示意图](../../../translated_images/zh-CN/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG 将检索器与生成器结合起来：查询会转换为向量，与文档索引进行匹配以找到相关文本块；这些文本块会作为上下文提供给 LLM，由 LLM 生成回复。检索器和生成器可以使用不同的模型；RAG 并不要求使用编码器-解码器 Transformer。

根据提出该方法的论文，RAG 有两种实现方式： [面向知识密集型 NLP 任务的检索增强生成 (自然语言处理软件) 任务](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) 包括：

- **_RAG-Sequence_** 使用检索到的文档来预测对用户查询的最佳答案

- **RAG-Token** 使用文档生成下一个 token，然后检索文档以回答用户查询

### 为什么要使用 RAG？ 

- **信息丰富度:** 确保文本回复保持最新。因此，通过访问内部知识库，它可以提升特定领域任务的表现。

- 利用知识库中的 <strong>可验证数据</strong> 为用户查询提供上下文，从而减少编造内容。

- 它 <strong>经济高效</strong> 因为与微调 LLM 相比，成本更低

## 创建知识库

我们的应用基于个人数据，即 AI for Beginners 课程中的神经网络课程内容。

### 向量数据库

与传统数据库不同，向量数据库是一种专门用于存储、管理和搜索嵌入向量的数据库。它存储文档的数值表示。将数据转换为数值嵌入后，AI 系统可以更轻松地理解和处理这些数据。

由于 LLM 对输入 token 数量有限制，我们会在嵌入文档之前将其拆分成文本块。用户提出问题时，与查询最相似的嵌入会用于识别相关文本块，并将这些文本块与提示一同返回。分块还能减少传递给 LLM 的 token 数量，因此有助于降低成本。

一些常用的向量数据库包括 Azure Cosmos DB、Clarifyai、Pinecone、Chromadb、ScaNN、Qdrant 和 DeepLake。你可以使用以下命令通过 Azure CLI 创建 Azure Cosmos DB 模型：

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### 从文本到嵌入

在存储数据之前，我们需要先将其转换为向量嵌入。如果你处理的是大型文档或长文本，可以根据预期查询将它们拆分成文本块。分块可以按句子或段落进行。由于分块会从周围的词语中提取含义，你还可以为文本块添加其他上下文，例如添加文档标题，或附上文本块前后的一些内容。你可以按如下方式对数据分块：

```python
def split_text(text, max_length, min_length):
    words = text.split()
    chunks = []
    current_chunk = []

    for word in words:
        current_chunk.append(word)
        if len(' '.join(current_chunk)) < max_length and len(' '.join(current_chunk)) > min_length:
            chunks.append(' '.join(current_chunk))
            current_chunk = []

    # If the last chunk didn't reach the minimum length, add it anyway
    if current_chunk:
        chunks.append(' '.join(current_chunk))

    return chunks
```

分块完成后，我们就可以使用不同的嵌入模型对文本进行嵌入。可用模型包括 word2vec、OpenAI 的 ada-002、Azure Computer Vision 等。选择模型时，应考虑你使用的语言、编码内容的类型 (文本/图像/音频)、模型可编码的输入大小以及嵌入输出的长度。

使用 OpenAI 的 `text-embedding-ada-002` 模型生成的文本嵌入示例如下：
![单词 cat 的嵌入](../../../translated_images/zh-CN/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## 检索与向量搜索

用户提出问题时，检索器会使用查询编码器将其转换为向量，然后在文档搜索索引中搜索与输入相关的文档向量。完成后，它会将输入向量和文档向量都转换为文本，并传递给 LLM。

### 检索

当系统尝试从索引中快速查找符合搜索条件的文档时，就会进行检索。检索器的目标是获取可用于提供上下文、并以你的数据为 LLM 提供依据的文档。

我们可以通过多种方式在数据库中执行搜索，例如：

- <strong>关键词搜索</strong> - 用于文本搜索

- <strong>向量搜索</strong> - 使用嵌入模型将文档从文本转换为向量表示，从而支持 <strong>语义搜索</strong> 根据词语的含义进行搜索。检索时会查询向量表示与用户问题最接近的文档。

- <strong>混合搜索</strong> - 结合关键词搜索和向量搜索。

检索面临的一个挑战是：如果数据库中没有与查询相似的回复，系统就只能返回它能找到的最佳信息。不过，你可以采用一些策略，例如设置相关性的最大距离，或者使用结合关键词搜索和向量搜索的混合搜索。本课程将使用混合搜索，即结合向量搜索和关键词搜索。我们会将数据存储在一个数据框中，其中的列包含文本块及其嵌入。

### 向量相似度

检索器会在知识库中搜索彼此接近的嵌入，也就是最近邻，因为它们代表相似的文本。在此场景中，用户提交查询后，系统会先将其转换为嵌入，再与相似的嵌入进行匹配。比较向量相似度最常用的指标是余弦相似度，它基于两个向量之间的夹角。

其他可用于衡量相似度的指标包括欧几里得距离（向量端点之间的直线距离）和点积（衡量两个向量对应元素乘积之和）。

### 搜索索引

执行检索时，我们需要先为知识库构建搜索索引。索引会存储嵌入，即使在大型数据库中也能快速检索最相似的文本块。我们可以使用以下方法在本地创建索引：

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### 重排序

查询数据库后，你可能需要按照相关性对结果进行排序。重排序 LLM 使用机器学习提升搜索结果的相关性，并按相关程度从高到低排列结果。使用 Azure AI Search 时，系统会自动使用语义重排序器进行重排序。以下是使用最近邻进行重排序的示例：

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### 可选练习：拒绝没有支持段落的问题

上面的索引使用默认的欧几里得距离： <strong>距离越小越好</strong>. `kneighbors` 即使没有任何段落能回答问题，它仍会返回最近的段落。尝试在使用这些段落之前设置最大距离：

1. 制作一个带标签的校准集，其中包含若干可由课程数据回答的问题，例如“感知机执行哪种分类？”和“课程讨论了哪些神经网络框架？”，以及若干刻意设置为无法回答的问题，例如“日本的首都是哪里？”和“如何烤酸面包？”。检查来源段落以确认标签。
2. 使用 `create_embeddings`，对每个问题进行嵌入，并使用 `nbrs.kneighbors([query_vector])`，记录最近距离 (`distances[0][0]`) 及其标签。比较这些示例的距离，并据此选择最大值；两类示例的距离可能会重叠，因此还要考虑被拒绝的可回答问题和被接受的不可回答问题。
3. 在未用于校准的其他可回答和不可回答问题上测试所选最大值。检查检索到的段落，并将判断结果与标签进行比较。如果结果不理想，请重新检查校准集，并使用新的留出问题再次评估。
4. 作为下面聊天机器人的扩展，将返回的每个距离与其索引配对，并且只包含距离 <strong>小于或等于</strong> 最大值的文本块。如果没有文本块符合条件，应在调用模型之前返回类似“所提供的文档中没有足够的证据来回答此问题。”的信息。否则，只使用符合条件的文本块作为上下文。

距离只是启发式指标，并不能证明某个段落能够回答问题。如果语料库或嵌入发生变化，请重新校准最大值；不要将某个阈值直接用于不同的距离或相似度指标。

## 整合所有内容

最后一步是加入 LLM，让它能够生成以我们的数据为依据的回复。我们可以按如下方式实现：

```python
user_input = "what is a perceptron?"

def chatbot(user_input):
    # Convert the question to a query vector
    query_vector = create_embeddings(user_input)

    # Find the most similar documents
    distances, indices = nbrs.kneighbors([query_vector])

    # add documents to query  to provide context
    history = []
    for index in indices[0]:
        history.append(flattened_df['chunks'].iloc[index])

    # combine the history and the user input
    history.append(user_input)

    # create a message object
    messages=[
        {"role": "system", "content": "You are an AI assistant that helps with AI questions."},
        {"role": "user", "content": "\n\n".join(history) }
    ]

    # use the Responses API to generate a response
    response = client.responses.create(
        model="gpt-6-luna",
        max_output_tokens=800,
        reasoning={"effort": "none"},
        input=messages,
        store=False,
    )

    return response.output_text

chatbot(user_input)
```

## 评估我们的应用

### 评估指标

- 回复质量：确保回复听起来自然、流畅且像人类所写

- 数据依据性：评估回复是否基于所提供的文档

- 相关性：评估回复是否切题并与所提问题相关

- 流畅度：评估回复在语法上是否通顺

## RAG 的应用场景 (检索增强生成) 和向量数据库的应用场景

RAG 可以改善应用的场景有很多，例如：

- 问答：将公司数据接入聊天应用，供员工提问。

- 推荐系统：创建一个系统来匹配最相似的内容，例如电影、餐厅等。

- 聊天机器人服务：可以存储聊天记录，并根据用户数据个性化对话。

- 基于向量嵌入的图像搜索，可用于图像识别和异常检测。

## 总结

本课程介绍了 RAG 的基础知识，涵盖从向应用添加数据，到处理查询并生成回复的整个过程。Semantic Kernel 和 LangChain 等框架可以帮助组织检索流程。如果你的应用需要一个代理来决定何时检索信息或调用其他工具，请继续学习 [第 17 课：构建 AI 代理](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)，本课程将使用 Microsoft Agent Framework 和 Microsoft Foundry。

## 作业

要继续学习检索增强生成 (RAG) ，你可以：

- 使用你选择的框架为应用构建前端

- 使用 LangChain 或 Semantic Kernel 框架之一，重新创建你的应用。

恭喜你完成本课程 👏。

## 学习之旅尚未结束，继续探索

完成本课程后，请查看我们的 [生成式 AI 学习合集](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ，继续提升你的生成式 AI 知识!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->