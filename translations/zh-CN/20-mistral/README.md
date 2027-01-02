# 使用 Mistral 模型构建 

## 简介 

本课将介绍： 
- 探索不同的 Mistral 模型 
- 了解每种模型的用例和适用场景 
- 探索展示每种模型独特功能的代码示例。 

## Mistral 模型 

在本课中，我们将探索 3 种不同的 Mistral 模型： 
**Mistral Large**, **Mistral Small** 和 **Mistral Nemo**. 

以下托管版 Mistral 练习需要更新生命周期信息，才能在六个月的审核期内使用。经核查，截至 **2026 年 12 月 11 日**, `Mistral-Large-3` 处于预览状态，尚未公布退役日期；而 `mistral-small-2503` 已弃用，将于 **2027 年 2 月 15 日**. 请参阅 [提供商生命周期审核](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) 再进行部署。

在验证出兼容的 Mistral 替代模型之前，生成模型选项保持不变。建议用作 Small 替代方案的 `mistralai-mistral-small-4-119b-2603`使用托管计算。 [托管计算指南](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) 记录了相同的 `/openai/v1/` 请求格式，但请求必须使用 <strong>部署名称</strong>, 而不是目录中的模型 ID。相同的 API 格式并不能证明此特定模型的采样行为，也不能证明其支持期限可持续至 **2027 年 6 月 11 日**.

若要解除托管练习的阻碍，维护人员需要获批的 Mistral 模型/版本和运行时模板、托管计算加速器配额、推理预算，以及该托管路径的生命周期证据。托管计算会按已分配的加速器计费，其内容筛选责任也不同于当前的托管服务；不要仅为了让旧模型名称继续可用而配置托管计算。 `mistral-large-4-latest` 在核查的计划中也处于预览状态，因此不能视为有文档依据的六个月替代方案。本地 NeMo/Large 分词器练习是独立的：托管服务退役并不意味着已下载的分词器文件也会退役。

Foundry Local 的目录中包含 `mistral-nemo-12b-instruct`。2026 年 12 月 11 日，
我们下载了它的 CPU 版本， `mistral-nemo-12b-instruct-generic-cpu:1` (约
7 GB)，并使用 Foundry Local CLI 0.14.0 和运行时包 2.4.1 对其进行了测试。它
回答了一个简短提示，并将一个短语翻译成西班牙语。向模型
提供函数工具的请求返回了服务器错误，因此在该版本中，请勿依赖此变体的本地工具调用功能。这些简短测试并未
验证 Large 与
Small 的对比，也未验证完整的检索练习。/本地兼容性矩阵
[将这些功能限制与生命周期限制分别列出。](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
这些功能限制与生命周期限制彼此独立。

> **注意:** GitHub Models 已于 2026 年 7 月底退役，因此本课改用 Microsoft Foundry Models。以下是有关使用 [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) 借助 AI 模型进行原型设计的更多详情。 


## Mistral Large 3
Mistral Large 3 目前是 Mistral 的旗舰模型，专为企业用途设计。在 Microsoft Foundry 上，它以模型 ID `Mistral-Large-3`.

> **注意:** 本课的早期版本使用的是 Mistral Large 2 (`Mistral-large-2407`)。该模型及其后继模型 `Mistral-large-2411` 均已从 Microsoft Foundry 退役，因此示例现在改用 Mistral Large 3。

与早期的 Mistral Large 版本相比，该模型提供
-  更大的上下文窗口——最高可达 256k 个 token
-  采用 Apache 2.0 许可证的开放权重，并使用稀疏混合专家 (MoE) 架构
-  强大的多语言性能——支持的语言包括：英语、法语、德语、西班牙语、意大利语、葡萄牙语、荷兰语、俄语、中文、日语、韩语、阿拉伯语和印地语。

凭借这些特性，Mistral Large 擅长处理 
- *检索增强生成 (RAG)* ——得益于更大的上下文窗口
- <em>函数调用</em> ——此模型原生支持函数调用，可与外部工具和 API 集成。这些调用既可以并行进行，也可以按顺序逐一进行。 
- <em>代码生成</em> ——此模型擅长生成 Python、Java、TypeScript 和 C++ 代码。 

### 使用 Mistral Large 3 的 RAG 示例 

在此示例中，我们使用 Mistral Large 3 对文本文档运行 RAG 模式。问题以韩语写成，询问作者上大学前的活动。 

它使用 `text-embedding-3-small` (Azure 版本 `1`) 为文档和问题生成嵌入。 <strong>嵌入</strong> 是表示文本含义的一组数字；FAISS 会搜索这些数字列表，查找相似段落。此操作将取代托管版 Cohere `embed-v-4-0` 服务，该服务将于 **2027 年 6 月 1 日**, 退役，但不会改变 Mistral 生成练习。

在同一个 Foundry 资源中部署嵌入模型，并将 `AZURE_INFERENCE_EMBEDDINGS_MODEL` 设为其部署名称。重新运行整个检索单元，以重新生成 <strong>所有</strong> 文档和查询向量并重建索引。即使两个模型生成的数值个数相同，其向量也不能互换。更改嵌入模型并不能解决 Mistral 生成模型的生命周期阻碍。

示例通过 Foundry 资源的 OpenAI 兼容 `openai` Python 包 (`pip install openai`) 调用 Microsoft Foundry Models `/openai/v1/` 终结点。 

发送给 Mistral 模型的提示同时包含问题和检索到的、与问题相似的文本块。随后，模型会给出自然语言回答。 

```python 
pip install faiss-cpu
```

```python 
import requests
import numpy as np
import faiss
import os

from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "Mistral-Large-3"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# The openai SDK uses the Foundry resource's OpenAI-compatible /openai/v1/ route.
# This works whether your endpoint is the resource URL, ends in /models, or is a project endpoint.
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
from urllib.parse import urlsplit

parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = requests.get('https://raw.githubusercontent.com/run-llama/llama_index/main/docs/examples/data/paul_graham/paul_graham_essay.txt')
text = response.text

chunk_size = 2048
chunks = [text[i:i + chunk_size] for i in range(0, len(text), chunk_size)]
len(chunks)

# Deploy text-embedding-3-small version 1; use it for both documents and queries.
embed_model_name = os.environ.get("AZURE_INFERENCE_EMBEDDINGS_MODEL", "text-embedding-3-small")

# The same client is used to create embeddings
embed_response = client.embeddings.create(
    input=chunks,
    model=embed_model_name
)



text_embeddings = []
for item in embed_response.data:
    length = len(item.embedding)
    text_embeddings.append(item.embedding)
text_embeddings = np.array(text_embeddings, dtype=np.float32)


d = text_embeddings.shape[1]
# Rebuild from these new document vectors; do not reuse an index from another model.
index = faiss.IndexFlatL2(d)
index.add(text_embeddings)

question = "저자가 대학에 오기 전에 주로 했던 두 가지 일은 무엇이었나요?"

question_embedding = client.embeddings.create(
    input=[question],
    model=embed_model_name
)

question_embeddings = np.array(question_embedding.data[0].embedding, dtype=np.float32)


D, I = index.search(question_embeddings.reshape(1, -1), k=2) # distance, index
retrieved_chunks = [chunks[i] for i in I.tolist()[0]]

prompt = f"""
Context information is below.
---------------------
{retrieved_chunks}
---------------------
Given the context information and not prior knowledge, answer the query.
Query: {question}
Answer:
"""


chat_response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": prompt},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(chat_response.choices[0].message.content)
```

## Mistral Small 
Mistral Small 是 Mistral 系列中的另一款模型，属于高端/企业类别。顾名思义，它是一种小型语言模型 (SLM)。使用 Mistral Small 的优点包括： 
- 与 Mistral Large 和 NeMo 等 Mistral 大语言模型相比，可节省成本——价格降低 80%
- 低延迟——响应速度比 Mistral 的大语言模型更快
- 灵活——可部署在不同环境中，对所需资源的限制较少。 


Mistral Small 非常适合用于： 
- 基于文本的任务，例如摘要、情感分析和翻译。 
- 由于成本效益高，适用于需要频繁发出请求的应用 
- 低延迟代码任务，例如代码审查和代码建议 

> **生命周期阻碍:** `mistral-small-2503` 已于 **2026 年 10 月 9 日** 弃用，并将于 **2027 年 2 月 15 日**. 退役。请勿为此练习启动新的部署。请查看 [Foundry 模型退役计划](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst)；替代模型必须保留此对比的 Mistral 目标，并且其 API 契约已得到验证。

## 比较 Mistral Small 和 Mistral Large 

要展示 Mistral Small 和 Large 的延迟差异，请运行下面的单元格。 

你应该会看到响应时间相差 3-5 秒。另请留意在相同提示下，响应长度和风格的差异。  

```python 

import os 
from urllib.parse import urlsplit
from openai import OpenAI

endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "mistral-small-2503"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# Point the openai SDK at the Foundry resource's /openai/v1/ route
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful coding assistant."},
        {"role": "user", "content": "Can you write a Python function to the fizz buzz test?"},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(response.choices[0].message.content)

```

```python 

import os
from urllib.parse import urlsplit
from openai import OpenAI

endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "Mistral-Large-3"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# Point the openai SDK at the Foundry resource's /openai/v1/ route
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful coding assistant."},
        {"role": "user", "content": "Can you write a Python function to the fizz buzz test?"},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(response.choices[0].message.content)

```

## Mistral NeMo

Mistral NeMo 是一款采用 Apache 2.0 许可证发布的开放模型。 

它被视为 Mistral 早期开放源代码大语言模型 Mistral 7B 的升级版。 

NeMo 模型的其他一些特性包括： 

- *更高效的分词:* 此模型使用 Tekken 分词器，而不是更常用的 tiktoken。这让它在更多语言和代码上的表现更好。 

- *微调:* 基础模型可供微调。这让它在可能需要微调的用例中更加灵活。 

- *函数调用:* Mistral 针对函数调用训练了 NeMo，这意味着模型可以请求你的代码运行工具。你的运行时也必须支持工具调用。在本次审核中，Foundry Local 拒绝了针对 NeMo CPU 版本的函数工具请求，因此请先测试你自己的设置。


### 比较分词器 

在此示例中，我们将比较 Mistral NeMo 与 Mistral Large 的分词处理方式。 

两个示例使用相同的提示。Mistral NeMo 引入了 Tekken 分词器，相比早期 Mistral Large 版本使用的旧版 SentencePiece 分词器，它所需的 token 更少。Mistral Large 3 现在也使用 Tekken，因此你应该会看到两个示例返回相同数量的 token。 

> **注意:** Microsoft Foundry 模型目录已不再提供 Mistral NeMo。以下分词器示例在本地运行，使用 `mistral-common` 包从 Hugging Face 下载各模型的分词器文件，因此无需部署模型或使用 API 密钥。

```bash
pip install "mistral-common[hf-hub]"
```

```python 
# Import needed packages:
from mistral_common.protocol.instruct.messages import (
    UserMessage,
)
from mistral_common.protocol.instruct.request import ChatCompletionRequest
from mistral_common.protocol.instruct.tool_calls import (
    Function,
    Tool,
)
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer

# Load the Mistral tokenizer from Hugging Face

model_name = "mistralai/Mistral-Nemo-Instruct-2407"

tokenizer = MistralTokenizer.from_hf_hub(model_name)

# Tokenize a list of messages
tokenized = tokenizer.encode_chat_completion(
    ChatCompletionRequest(
        tools=[
            Tool(
                function=Function(
                    name="get_current_weather",
                    description="Get the current weather",
                    parameters={
                        "type": "object",
                        "properties": {
                            "location": {
                                "type": "string",
                                "description": "The city and state, e.g. San Francisco, CA",
                            },
                            "format": {
                                "type": "string",
                                "enum": ["celsius", "fahrenheit"],
                                "description": "The temperature unit to use. Infer this from the user's location.",
                            },
                        },
                        "required": ["location", "format"],
                    },
                )
            )
        ],
        messages=[
            UserMessage(content="What's the weather like today in Paris"),
        ],
        model=model_name,
    )
)
tokens, text = tokenized.tokens, tokenized.text

# Count the number of tokens
print(len(tokens))
```

```python
# Import needed packages:
from mistral_common.protocol.instruct.messages import (
    UserMessage,
)
from mistral_common.protocol.instruct.request import ChatCompletionRequest
from mistral_common.protocol.instruct.tool_calls import (
    Function,
    Tool,
)
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer

# Load the Mistral tokenizer from Hugging Face

model_name = "mistralai/Mistral-Large-3-675B-Instruct-2512"

tokenizer = MistralTokenizer.from_hf_hub(model_name)

# Tokenize a list of messages
tokenized = tokenizer.encode_chat_completion(
    ChatCompletionRequest(
        tools=[
            Tool(
                function=Function(
                    name="get_current_weather",
                    description="Get the current weather",
                    parameters={
                        "type": "object",
                        "properties": {
                            "location": {
                                "type": "string",
                                "description": "The city and state, e.g. San Francisco, CA",
                            },
                            "format": {
                                "type": "string",
                                "enum": ["celsius", "fahrenheit"],
                                "description": "The temperature unit to use. Infer this from the user's location.",
                            },
                        },
                        "required": ["location", "format"],
                    },
                )
            )
        ],
        messages=[
            UserMessage(content="What's the weather like today in Paris"),
        ],
        model=model_name,
    )
)
tokens, text = tokenized.tokens, tokenized.text

# Count the number of tokens
print(len(tokens))
```

## 学习之旅不会止步于此，继续探索

完成本课后，请查看我们的 [生成式 AI 学习合集](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ，继续提升你的生成式 AI 知识水平！!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->