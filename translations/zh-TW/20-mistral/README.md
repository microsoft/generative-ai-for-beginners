# 使用 Mistral 模型進行構建

## 介紹

本課程將涵蓋：
- 探索不同的 Mistral 模型
- 了解每個模型的使用案例和情境
- 探討展示各模型獨特功能的程式碼範例。

## Mistral 模型

在本課程中，我們將探討 3 種不同的 Mistral 模型：
**Mistral Large**、**Mistral Small** 和 **Mistral Nemo**。

Mistral Large 和 Mistral Small 可在 [Microsoft Foundry 模型](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 上使用，並按使用量計費至您的 Azure 訂用帳戶。Foundry 已不再提供 Mistral NeMo，因此本課程僅使用其分詞器，該分詞器可在本機執行，無需呼叫 API。

> **注意：** GitHub Models 已於 2026 年 7 月底退役，因此本課程改用 Microsoft Foundry 模型。以下提供更多關於如何使用 [Microsoft Foundry 模型](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) 搭配 AI 模型進行原型設計的詳細資訊。 


## Mistral Large 3
Mistral Large 3 目前是 Mistral 的旗艦模型，專為企業用途而設計。在 Microsoft Foundry 上，它可透過模型 ID `Mistral-Large-3` 使用。

> <strong>注意：</strong>此課程的舊版使用 Mistral Large 2 (`Mistral-large-2407`)。該模型及其後繼者 `Mistral-large-2411` 已從 Microsoft Foundry 下架，因此範例現在改用 Mistral Large 3。

相較於較早期的 Mistral Large 版本，這個模型提供
-  更大的上下文視窗 - 最多 256k 個 token
-  採用稀疏混合專家（MoE）架構，並以 Apache 2.0 授權條款開放權重
-  多語言效能出色 - 支援的語言包括：英文、法文、德文、西班牙文、義大利文、葡萄牙文、荷蘭文、俄文、中文、日文、韓文、阿拉伯文和印地文。

擁有這些特性，Mistral Large 擅長於
- *檢索增強生成 (RAG)* - 由於更大的上下文視窗
- <em>函數呼叫</em> - 此模型具備原生函數呼叫功能，允許整合外部工具與 API。呼叫可同時進行，也能依序執行。
- <em>程式碼生成</em> - 此模型在 Python、Java、TypeScript 和 C++ 生成上表現出色。

### 使用 Mistral Large 3 的 RAG 範例 

在此範例中，我們使用 Mistral Large 3 在文字文件上執行 RAG 模式。問題以韓文撰寫，詢問作者上大學前的活動。 

它使用 Cohere Embed v4 模型 (`embed-v-4-0`) 為文字文件和問題建立嵌入向量。此範例使用 faiss Python 套件作為向量儲存庫。 

範例會使用 Microsoft Foundry Models 搭配 `openai` Python 套件 (`pip install openai`) 透過 Foundry 資源的 OpenAI 相容 `/openai/v1/` 端點。 

發送到 Mistral 模型的提示包含問題和與問題相似的檢索段落。模型接著提供自然語言回應。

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
Mistral Small 是 Mistral 家族中屬於高端/企業類別的另一款模型。顧名思義，此模型為小型語言模型（SLM）。使用 Mistral Small 的優點包括：
- 相較於 Mistral 大型語言模型如 Mistral Large 和 NeMo，成本更低 - 價格降低約 80%
- 延遲低 - 比 Mistral 的大型語言模型回應更快
- 靈活 - 可在不同環境部署，所需資源限制較少。


Mistral Small 非常適合：
- 以文字為基礎的任務，如摘要、情感分析和翻譯。
- 成本效益高的應用場景，頻繁發出請求的情況
- 低延遲的程式碼任務，如程式碼審查與建議

> **注意：** 原本的 `Mistral-small` 模型已從 Microsoft Foundry 退役。這些範例使用 `mistral-small-2503` (Mistral Small 3.1)。模型會隨時間退役，因此請查看 [Foundry 模型退役時程](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst)，如果此模型已退役，請使用 Foundry 目錄中最新的 Mistral Small。

## 比較 Mistral Small 和 Mistral Large

為顯示 Mistral Small 和 Large 之間的延遲差異，可執行下列儲存格。

你應該會看到回應時間差異約 3-5 秒。也請注意在相同提示下的回應長度和風格。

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

它被視為 Mistral 早期開源大型語言模型 Mistral 7B 的升級版。

NeMo 模型的其他特點包括：

- *更高效的分詞：* 該模型使用 Tekken 分詞器，而非較常使用的 tiktoken。這提升了更多語言和程式碼的表現。

- *微調能力：* 基礎模型可進行微調。這對需要微調的使用案例提供了更多彈性。

- <em>原生函數呼叫</em> - 如同 Mistral Large，該模型已訓練函數呼叫功能，使其成為首批具有此能力的開源模型之一。


### 分詞器比較

在此範例中，我們將比較 Mistral NeMo 與 Mistral Large 的分詞表現。

兩個範例使用相同的提示詞。Mistral NeMo 導入了 Tekken 分詞器，與早期 Mistral Large 版本使用的舊版 SentencePiece 分詞器相比，所需的 token 較少。Mistral Large 3 現在也使用 Tekken，因此你應該會看到兩個範例傳回相同數量的 token。 

> **注意：** Mistral NeMo 已不再於 Microsoft Foundry 模型目錄中提供。以下的 tokenizer 範例會在本機使用 `mistral-common` 套件執行，該套件會從 Hugging Face 下載各模型的 tokenizer 檔案，因此不需要部署模型或 API 金鑰。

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

## 學習不止於此，持續前行

完成本課程後，請參考我們的 [生成式 AI 學習集合](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst)，持續提升你的生成式 AI 知識！

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->