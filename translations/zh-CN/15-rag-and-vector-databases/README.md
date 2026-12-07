# 检索增强生成（RAG）与向量数据库

[![检索增强生成（RAG）与向量数据库](../../../translated_images/zh-CN/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

在搜索应用课程中，我们简要了解了如何将自己的数据集成到大型语言模型（LLM）中。在本课程中，我们将进一步探讨如何在 LLM 应用中使用自己的数据作为依据、这一过程的机制，以及数据存储方法，包括嵌入和文本。

> <strong>视频即将推出</strong>

## 简介

本课程将介绍以下内容：

- RAG 简介、它是什么以及它在 AI（人工智能）中的用途。

- 了解什么是向量数据库，并为我们的应用创建一个向量数据库。

- 如何将 RAG 集成到应用中的实际示例。

## 学习目标

完成本课程后，你将能够：

- 解释 RAG 在数据检索和处理中的重要性。

- 设置 RAG 应用，并使用你的数据为 LLM 提供依据

- 在 LLM 应用中有效集成 RAG 和向量数据库。

## 我们的场景：使用自有数据增强 LLM

在本课程中，我们希望将自己的笔记添加到教育初创公司的应用中，让聊天机器人能够获取不同学科的更多信息。借助我们的笔记，学习者可以更好地学习并理解不同主题，从而更轻松地准备考试。为构建此场景，我们将使用：

- `Azure OpenAI:`：我们将用来创建聊天机器人的 LLM

- `AI for beginners' lesson on Neural Networks`：这将作为我们为 LLM 提供依据的数据

- `Azure AI Search` 和 `Azure Cosmos DB:` 向量数据库，用于存储数据并创建搜索索引

用户将能够根据笔记创建练习测验和复习闪卡，并将笔记总结为简洁的概览。首先，让我们了解什么是 RAG 以及它的工作原理：

## 检索增强生成（RAG）

由 LLM 驱动的聊天机器人会处理用户提示并生成回复。它旨在实现交互式体验，并与用户就各种主题进行交流。但是，它的回复受限于所提供的上下文及其基础训练数据。例如，GPT-4 的知识截止时间为 2021 年 9 月，这意味着它不了解此日期之后发生的事件。此外，用于训练 LLM 的数据不包含个人笔记或公司产品手册等机密信息。

### RAG（检索增强生成）的工作原理

![展示 RAG 工作原理的示意图](../../../translated_images/zh-CN/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

假设你想部署一个可以根据笔记创建测验的聊天机器人，就需要将它连接到知识库。RAG 正是解决这一问题的方法。RAG 的工作方式如下：

- **知识库：** 检索之前，需要先导入并预处理这些文档，通常会将大型文档拆分为较小的文本块，将它们转换为文本嵌入，并存储在数据库中。

- **用户查询：** 用户提出问题

- **检索：** 用户提出问题时，嵌入模型会从知识库中检索相关信息，为提示提供更多上下文。

- **增强生成：** LLM 会根据检索到的数据增强回复。这样生成的回复不仅基于预训练数据，还会利用添加的上下文中的相关信息。检索到的数据用于增强 LLM 的回复。随后，LLM 会回答用户的问题。

![展示 RAG 架构的示意图](../../../translated_images/zh-CN/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG 将检索器与生成器结合起来：查询会被转换为向量，与文档索引进行匹配以查找相关文本块，然后将这些文本块作为上下文提供给 LLM，由 LLM 生成回复。检索器和生成器可以使用不同的模型；RAG 并不要求使用编码器-解码器 Transformer。

根据提出的论文 [面向知识密集型 NLP（自然语言处理软件）任务的检索增强生成](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst)，实现 RAG 有两种方法：

- **_RAG-Sequence_** 使用检索到的文档来预测对用户查询最合适的答案

- **RAG-Token** 使用文档生成下一个 token，然后检索文档来回答用户的查询

### 为什么要使用 RAG？

- **信息丰富度：** 确保文本回复始终保持最新。因此，通过访问内部知识库，提升特定领域任务的性能。

- 利用知识库中的<strong>可验证数据</strong>为用户查询提供上下文，减少编造信息的情况。

- <strong>成本效益高</strong>，与微调 LLM 相比更加经济

## 创建知识库

我们的应用基于个人数据，即 AI for Beginners 课程中的神经网络课程内容。

### 向量数据库

与传统数据库不同，向量数据库是一种专门用于存储、管理和搜索嵌入向量的数据库。它存储文档的数值表示。将数据转换为数值嵌入后，AI 系统便更容易理解和处理这些数据。

由于 LLM 对输入 token 的数量有限制，我们会在嵌入文档之前将其拆分为文本块。用户提出问题时，与查询最相似的嵌入会标识出相关文本块，并将它们与提示一起返回。分块还可以减少传递给 LLM 的 token 数量，从而降低成本。

一些常见的向量数据库包括 Azure Cosmos DB、Clarifyai、Pinecone、Chromadb、ScaNN、Qdrant 和 DeepLake。你可以使用 Azure CLI 通过以下命令创建 Azure Cosmos DB 模型：

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### 从文本到嵌入

存储数据之前，我们需要先将其转换为向量嵌入。如果你处理的是大型文档或长文本，可以根据预期的查询对其进行分块。分块可以按句子或段落进行。由于分块会根据周围的词语推导含义，你可以为文本块添加一些其他上下文，例如添加文档标题，或包含文本块前后的部分文本。你可以按如下方式对数据进行分块：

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

分块后，我们可以使用不同的嵌入模型来嵌入文本。可用的模型包括 word2vec、OpenAI 的 ada-002、Azure Computer Vision 等。模型的选择取决于你使用的语言、编码内容的类型（文本/图像/音频）、模型可编码的输入大小以及嵌入输出的长度。

以下是使用 OpenAI 的 `text-embedding-ada-002` 模型生成的文本嵌入示例：
![单词“cat”的嵌入](../../../translated_images/zh-CN/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## 检索与向量搜索

用户提出问题时，检索器会使用查询编码器将其转换为向量，然后在文档搜索索引中搜索与输入相关的文档向量。完成后，它会将输入向量和文档向量都转换为文本，并将其传递给 LLM。

### 检索

检索是指系统尝试从索引中快速查找符合搜索条件的文档。检索器的目标是获取可用于提供上下文并以你的数据为 LLM 提供依据的文档。

在数据库中执行搜索有多种方式，例如：

- <strong>关键词搜索</strong> - 用于文本搜索

- <strong>向量搜索</strong> - 使用嵌入模型将文档从文本转换为向量表示，从而能够根据词语含义进行<strong>语义搜索</strong>。检索时会查询向量表示与用户问题最接近的文档。

- <strong>混合搜索</strong> - 结合关键词搜索和向量搜索。

检索的一个挑战是数据库中可能没有与查询相似的回复，此时系统会返回它能找到的最佳信息。不过，你可以采用一些方法，例如设置相关性的最大距离，或使用结合关键词搜索和向量搜索的混合搜索。本课程将使用混合搜索，即结合向量搜索和关键词搜索。我们会将数据存储在一个数据框中，其中的列包含文本块和嵌入。

### 向量相似度

检索器会在知识数据库中搜索彼此接近的嵌入——也就是最近邻，因为它们代表相似的文本。在此场景中，用户提交查询后，系统会先将查询嵌入，然后与相似的嵌入进行匹配。最常用于比较向量相似度的度量是余弦相似度，它基于两个向量之间的夹角。

其他相似度度量还包括欧几里得距离，即向量端点之间的直线距离；以及点积，即两个向量对应元素乘积之和。

### 搜索索引

检索时，我们需要先为知识库构建搜索索引，然后再执行搜索。索引会存储嵌入，并能在大型数据库中快速检索出最相似的文本块。我们可以使用以下方法在本地创建索引：

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### 重排序

查询数据库后，你可能需要按照相关性对结果进行排序。重排序 LLM 使用机器学习来提升搜索结果的相关性，将结果按相关程度从高到低排序。使用 Azure AI Search 时，系统会通过语义重排序器自动为你进行重排序。以下是使用最近邻进行重排序的示例：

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

上面的索引使用默认的欧几里得距离：<strong>距离越小越好</strong>。`kneighbors` 即使没有任何段落能够回答问题，也仍会返回最近的段落。尝试在使用这些段落之前设置最大距离：

1. 创建一个带标签的校准集，其中包含若干可由课程数据回答的问题，例如“感知机执行哪种分类？”和“课程讨论了哪些神经网络框架？”，以及若干明确不受数据支持的问题，例如“日本的首都是哪里？”和“如何烤酸面包？”。检查来源段落以确认标签。
2. 使用 `create_embeddings` 嵌入每个问题，查询 `nbrs.kneighbors([query_vector])`，并将最近距离（`distances[0][0]`）与对应标签一起记录下来。比较这些距离，并根据带标签的示例选择最大距离；两类距离可能会有重叠，因此也要考虑被拒绝的可回答问题和被接受的不可回答问题。
3. 在未用于校准的其他可回答和不可回答问题上测试所选的最大距离。检查检索到的段落，并将判断结果与标签进行比较。如果结果不理想，请重新检查校准集，并使用新的留出问题再次评估。
4. 作为对下方聊天机器人的扩展，将每个返回的距离与其索引配对，只包含距离<strong>小于或等于</strong>最大值的文本块。如果没有文本块符合条件，请在调用模型之前返回类似“所提供的文档中没有足够的证据来回答这个问题。”的消息。否则，只使用符合条件的文本块作为上下文。

距离是一种启发式指标，并不能证明某个段落能够回答问题。如果语料库或嵌入发生变化，请重新校准最大距离；不要套用基于不同距离或相似度度量得出的阈值。

## 整合所有内容

最后一步是将 LLM 集成进来，以便获得基于我们数据的回复。我们可以按如下方式实现：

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
        model="gpt-5-mini",
        max_output_tokens=800,
        input=messages,
        store=False,
    )

    return response.output_text

chatbot(user_input)
```

## 评估我们的应用

### 评估指标

- 回复质量：确保回复听起来流畅自然，像人类所说的话

- 数据依据性：评估回复是否来自所提供的文档

- 相关性：评估回复是否与所提问题匹配且相关

- 流畅度：评估回复在语法上是否通顺

## RAG（检索增强生成）和向量数据库的使用场景

RAG 可以改进应用的使用场景有很多，例如：

- 问答：将公司的数据作为聊天依据，供员工提问使用。

- 推荐系统：创建一个系统，用于匹配最相似的内容，例如电影、餐厅等。

- 聊天机器人服务：存储聊天记录，并根据用户数据个性化对话。

- 基于向量嵌入的图像搜索，适用于图像识别和异常检测。

## 总结

本课程介绍了 RAG 的基础知识，从向应用添加数据，到处理查询并生成回复。Semantic Kernel 和 LangChain 等框架有助于组织检索管道。如果你的应用需要一个代理来决定何时检索信息或调用其他工具，请继续学习[第 17 课：构建 AI 代理](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)，该课程将使用 Microsoft Agent Framework 和 Microsoft Foundry。

## 作业

为了继续学习检索增强生成（RAG），你可以构建：

- 使用你选择的框架为应用构建前端

- 使用 LangChain 或 Semantic Kernel 等框架，重新创建你的应用。

恭喜你完成本课程 👏。

## 学习永无止境，继续探索

完成本课程后，请查看我们的[生成式 AI 学习合集](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst)，继续提升你的生成式 AI 知识！

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->