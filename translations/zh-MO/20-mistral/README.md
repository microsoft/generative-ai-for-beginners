# 使用 Mistral 模型構建

## 介紹

本課程將涵蓋：
- 探索不同的 Mistral 模型
- 了解每個模型的使用案例和情境
- 探索展示每個模型獨特特性的範例程式碼。

## Mistral 模型

在本課程中，我們將探討 3 個不同的 Mistral 模型：
**Mistral Large**、**Mistral Small** 與 **Mistral Nemo**。

Mistral Large 和 Mistral Small 可在 [Microsoft Foundry 模型](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 上使用，並按用量向您的 Azure 訂用帳戶收費。Mistral NeMo 已不再於 Foundry 提供，因此本課程只會使用其分詞器，該分詞器可在本機執行，無需呼叫 API。

> **注意：** GitHub Models 已於 2026 年 7 月底停止服務，因此本課程改用 Microsoft Foundry Models。以下是使用 [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) 以 AI 模型進行原型開發的更多詳情。 


## Mistral Large 3
Mistral Large 3 目前是 Mistral 的旗艦模型，專為企業用途而設。在 Microsoft Foundry 上，此模型的 ID 為 `Mistral-Large-3`。

> **注意：** 此課程的早期版本使用了 Mistral Large 2 (`Mistral-large-2407`)。該模型及其後繼型號 `Mistral-large-2411` 已從 Microsoft Foundry 退役，因此範例現時使用 Mistral Large 3。

與較早版本的 Mistral Large 相比，該模型提供
-  更大的上下文視窗 - 最多 256k 個 tokens
-  採用 Apache 2.0 許可證開放權重，使用稀疏混合專家（MoE）架構
-  出色的多語言效能 - 支援的語言包括：英語、法語、德語、西班牙語、意大利語、葡萄牙語、荷蘭語、俄語、中文、日語、韓語、阿拉伯語及印地語。

憑藉這些功能，Mistral Large 擅長於：
- *檢索增強生成（RAG）* - 得益於更大的上下文視窗
- <em>函式呼叫</em> - 此模型具原生函式呼叫功能，允許與外部工具和 API 整合。這些呼叫可以並行進行，或依序進行。
- <em>程式碼生成</em> - 此模型在 Python、Java、TypeScript 與 C++ 生成上表現優異。

### 使用 Mistral Large 3 的 RAG 範例 

在此示例中，我們使用 Mistral Large 3 在文字文件上執行 RAG 模式。問題以韓文撰寫，詢問作者在上大學之前的活動。 

它使用 Cohere Embed v4 模型 (`embed-v-4-0`) 為文字文件以及問題建立嵌入向量。此範例使用 faiss Python 套件作為向量儲存庫。 

這些範例會使用 Microsoft Foundry Models，並搭配 `openai` Python 套件 (`pip install openai`) 透過 Foundry 資源的 OpenAI 相容 `/openai/v1/` 端點。 

傳送給 Mistral 模型的提示包含問題及與問題相似的檢索片段。模型隨後提供自然語言回應。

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

embed_model_name = "embed-v-4-0" # Cohere Embed v4

# The same client is used to create embeddings
embed_response = client.embeddings.create(
    input=chunks,
    model=embed_model_name
)



text_embeddings = []
for item in embed_response.data:
    length = len(item.embedding)
    text_embeddings.append(item.embedding)
text_embeddings = np.array(text_embeddings)


d = text_embeddings.shape[1]
index = faiss.IndexFlatL2(d)
index.add(text_embeddings)

question = "저자가 대학에 오기 전에 주로 했던 두 가지 일은 무엇이었나요?"

question_embedding = client.embeddings.create(
    input=[question],
    model=embed_model_name
)

question_embeddings = np.array(question_embedding.data[0].embedding)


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
Mistral Small 是 Mistral 家族中另一款屬於頂級/企業類別的模型。如其名，此模型為小型語言模型（SLM）。使用 Mistral Small 的優點在於：
- 相較於 Mistral 大型語言模型（如 Mistral Large 與 NeMo），成本節省 - 價格降低 80%
- 低延遲 - 較 Mistral 大型語言模型回應更快
- 靈活 - 可跨不同環境部署，對所需資源限制較少。


Mistral Small 適合於：
- 以文字為基礎的任務，如摘要、情感分析與翻譯。
- 因成本效益高而頻繁請求的應用場景
- 低延遲的程式碼任務，如程式碼檢查與建議

> **注意：** 原本的 `Mistral-small` 模型已從 Microsoft Foundry 退役。範例使用 `mistral-small-2503`（Mistral Small 3.1）。模型會隨時間退役，因此請查看 [Foundry 模型退役時間表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst)，並在此模型退役後，使用 Foundry 目錄中最新的 Mistral Small。

## 比較 Mistral Small 與 Mistral Large

為了展示 Mistral Small 與 Large 在延遲上的差異，請執行下列 Cells。

您應會見到 3-5 秒的回應時間差異。同時也請注意相同提示下回應的長度與風格。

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

Mistral NeMo 是一個以 Apache 2.0 授權條款發布的開放模型。 

它被視為早期 Mistral 開源大型語言模型 Mistral 7B 的升級版本。

NeMo 模型的其他特點包括：

- *更高效的分詞器：* 此模型採用 Tekken 分詞器，勝過更常用的 tiktoken。這使其在多語言與程式碼上的表現更佳。

- *微調能力：* 基礎模型支持微調，為需要微調的使用案例提供更大彈性。

- <em>原生函式呼叫</em> - 如同 Mistral Large，該模型已經過函式呼叫訓練，使其成為首批擁有此功能的開源模型之一。


### 分詞器比較

在此範例中，我們將觀察 Mistral NeMo 與 Mistral Large 在分詞上的處理差異。

兩個樣本使用相同的提示詞。Mistral NeMo 引入了 Tekken 分詞器，所需的 token 比早期版本的 Mistral Large 使用的舊版 SentencePiece 分詞器少。Mistral Large 3 現在也使用 Tekken，因此你應該會看到兩個樣本傳回相同數量的 token。 

> **注意：** Mistral NeMo 已不再於 Microsoft Foundry 模型目錄中提供。以下的分詞器範例會使用 `mistral-common` 套件在本機執行；該套件會從 Hugging Face 下載各個模型的分詞器檔案，因此無需部署模型或 API 金鑰。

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

## 學習不止於此，繼續前行

完成本課程後，請查看我們的 [生成式 AI 學習集合](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst)，持續提升您的生成式 AI 知識！

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->