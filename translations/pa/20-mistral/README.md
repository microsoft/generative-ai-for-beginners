# ਮਿਸਟਰਾਲ ਮਾਡਲਾਂ ਨਾਲ ਨਿਰਮਾਣ 

## ਜਾਣ ਪਹਚਾਣ 

ਇਸ ਪਾਠ ਵਿੱਚ ਕੁਝ ਇਨ੍ਹਾਂ ਚੀਜ਼ਾਂ ਨੂੰ ਕਵਰ ਕੀਤਾ ਜਾਵੇਗਾ: 
- ਵੱਖ-ਵੱਖ ਮਿਸਟਰਾਲ ਮਾਡਲਾਂ ਦੀ ਖੋਜ 
- ਹਰ ਮਾਡਲ ਦੇ ਇਸਤੇਮਾਲ ਮਾਮਲਿਆਂ ਅਤੇ ਸਥਿਤੀਆਂ ਨੂੰ ਸਮਝਣਾ 
- ਹਰ ਮਾਡਲ ਦੀਆਂ ਵਿਲੱਖਣ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਦਰਸਾਉਂਦੇ ਕੋਡ ਨਮੂਨੇ ਦੀ ਖੋਜ। 

## ਮਿਸਟਰਾਲ ਮਾਡਲ 

ਇਸ ਪਾਠ ਵਿੱਚ, ਅਸੀਂ 3 ਵੱਖ-ਵੱਖ ਮਿਸਟਰਾਲ ਮਾਡਲਾਂ ਦੀ ਖੋਜ ਕਰਾਂਗੇ: 
**ਮਿਸਟਰਾਲ ਲਾਰਜ**, **ਮਿਸਟਰਾਲ ਸੌਂਘਾ** ਅਤੇ **ਮਿਸਟਰਾਲ ਨੇਮੋ**। 

Mistral Large ਅਤੇ Mistral Small [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 'ਤੇ ਉਪਲਬਧ ਹਨ ਅਤੇ ਤੁਹਾਡੀ Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਤੋਂ ਵਰਤੋਂ ਦੇ ਆਧਾਰ 'ਤੇ ਬਿਲ ਕੀਤੇ ਜਾਂਦੇ ਹਨ। Mistral NeMo ਹੁਣ Foundry 'ਤੇ ਪੇਸ਼ ਨਹੀਂ ਕੀਤਾ ਜਾਂਦਾ, ਇਸ ਲਈ ਇਹ ਪਾਠ ਸਿਰਫ਼ ਇਸਦਾ ਟੋਕਨਾਈਜ਼ਰ ਵਰਤਦਾ ਹੈ, ਜੋ API ਕਾਲ ਤੋਂ ਬਿਨਾਂ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਚੱਲਦਾ ਹੈ।

> **ਨੋਟ:** GitHub Models ਨੂੰ ਜੁਲਾਈ 2026 ਦੇ ਅੰਤ ਵਿੱਚ ਬੰਦ ਕਰ ਦਿੱਤਾ ਗਿਆ ਸੀ, ਇਸ ਲਈ ਇਸ ਪਾਠ ਵਿੱਚ Microsoft Foundry Models ਦੀ ਵਰਤੋਂ ਕੀਤੀ ਗਈ ਹੈ। AI ਮਾਡਲਾਂ ਨਾਲ ਪ੍ਰੋਟੋਟਾਈਪ ਬਣਾਉਣ ਲਈ [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) ਦੀ ਵਰਤੋਂ ਬਾਰੇ ਹੋਰ ਜਾਣਕਾਰੀ ਇੱਥੇ ਹੈ। 


## Mistral Large 3
Mistral Large 3 ਇਸ ਵੇਲੇ Mistral ਦਾ ਪ੍ਰਮੁੱਖ ਮਾਡਲ ਹੈ ਅਤੇ ਐਂਟਰਪ੍ਰਾਈਜ਼ ਵਰਤੋਂ ਲਈ ਡਿਜ਼ਾਈਨ ਕੀਤਾ ਗਿਆ ਹੈ। Microsoft Foundry 'ਤੇ ਇਹ ਮਾਡਲ ID `Mistral-Large-3` ਨਾਲ ਉਪਲਬਧ ਹੈ।

> **ਨੋਟ:** ਇਸ ਪਾਠ ਦੇ ਪਹਿਲਾਂ ਵਾਲੇ ਸੰਸਕਰਣਾਂ ਵਿੱਚ Mistral Large 2 (`Mistral-large-2407`) ਵਰਤਿਆ ਜਾਂਦਾ ਸੀ। ਉਹ ਮਾਡਲ ਅਤੇ ਇਸਦਾ ਉੱਤਰਾਧਿਕਾਰੀ `Mistral-large-2411` ਹੁਣ Microsoft Foundry ਤੋਂ ਸੇਵਾਮੁਕਤ ਕਰ ਦਿੱਤੇ ਗਏ ਹਨ, ਇਸ ਲਈ ਹੁਣ ਨਮੂਨਿਆਂ ਵਿੱਚ Mistral Large 3 ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ।

ਪਹਿਲਾਂ ਦੇ Mistral Large ਸੰਸਕਰਣਾਂ ਦੇ ਮੁਕਾਬਲੇ, ਮਾਡਲ ਪੇਸ਼ ਕਰਦਾ ਹੈ
-  ਵੱਡਾ ਸੰਦਰਭ ਵਿੰਡੋ - 256k ਟੋਕਨਾਂ ਤੱਕ
-  Apache 2.0 ਲਾਇਸੈਂਸ ਅਧੀਨ ਓਪਨ ਵਜ਼ਨ, ਸਪਾਰਸ Mixture-of-Experts (MoE) ਆਰਕੀਟੈਕਚਰ ਦੀ ਵਰਤੋਂ ਕਰਦੇ ਹੋਏ
-  ਮਜ਼ਬੂਤ ਬਹੁਭਾਸ਼ਾਈ ਪ੍ਰਦਰਸ਼ਨ - ਭਾਸ਼ਾਵਾਂ ਵਿੱਚ ਸ਼ਾਮਲ ਹਨ: ਅੰਗਰੇਜ਼ੀ, ਫ੍ਰੈਂਚ, ਜਰਮਨ, ਸਪੈਨਿਸ਼, ਇਤਾਲਵੀ, ਪੁਰਤਗਾਲੀ, ਡੱਚ, ਰੂਸੀ, ਚੀਨੀ, ਜਪਾਨੀ, ਕੋਰੀਆਈ, ਅਰਬੀ ਅਤੇ ਹਿੰਦੀ।

ਇਹਨਾਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਨਾਲ, ਮਿਸਟਰਾਲ ਲਾਰਜ ਸ਼ਾਨਦਾਰ ਹੈ: 
- *ਰੀਟਰੀਵਲ ਆਗਮੈਂਟਡ ਜਨਰੇਸ਼ਨ (RAG)* - ਵੱਡੇ ਕਾਂਟੈਕਸਟ ਵਿਂਡੋ ਕਾਰਨ 
- *ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ* - ਇਸ ਮਾਡਲ ਵਿੱਚ ਨੈਟਿਵ ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ ਹੈ ਜੋ ਬਾਹਰੀ ਟੂਲਾਂ ਅਤੇ APIs ਨਾਲ ਇੰਟੀਗ੍ਰੇਸ਼ਨ ਦੀ ਆਗਿਆ ਦਿੰਦਾ ਹੈ। ਇਹ ਕਾਲਾਂ ਸੰਤੁਲਨਤ ਜਾਂ ਇੱਕ-ਦੂਜੇ ਦੀ ਪਿੱਛੇ ਕ੍ਰਮਵਾਰ ਕੀਤੀਆਂ ਜਾ ਸਕਦੀਆਂ ਹਨ। 
- *ਕੋਡ ਜਨਰੇਸ਼ਨ* - ਇਹ ਮਾਡਲ ਪਾਇਥਾਨ, ਜਾਵਾ, ਟਾਈਪਸਕ੍ਰਿਪਟ ਅਤੇ C++ ਜਨਰੇਸ਼ਨ 'ਚ ਸ਼ਾਨਦਾਰ ਹੈ। 

### Mistral Large 3 ਦੀ ਵਰਤੋਂ ਕਰਕੇ RAG ਉਦਾਹਰਨ 

ਇਸ ਉਦਾਹਰਨ ਵਿੱਚ, ਅਸੀਂ ਇੱਕ ਪਾਠ ਦਸਤਾਵੇਜ਼ ਉੱਤੇ RAG ਪੈਟਰਨ ਚਲਾਉਣ ਲਈ Mistral Large 3 ਦੀ ਵਰਤੋਂ ਕਰ ਰਹੇ ਹਾਂ। ਸਵਾਲ ਕੋਰੀਆਈ ਭਾਸ਼ਾ ਵਿੱਚ ਲਿਖਿਆ ਗਿਆ ਹੈ ਅਤੇ ਲੇਖਕ ਦੀਆਂ ਕਾਲਜ ਤੋਂ ਪਹਿਲਾਂ ਦੀਆਂ ਗਤੀਵਿਧੀਆਂ ਬਾਰੇ ਪੁੱਛਦਾ ਹੈ। 

ਇਹ Cohere Embed v4 ਮਾਡਲ (`embed-v-4-0`) ਦੀ ਵਰਤੋਂ ਟੈਕਸਟ ਦਸਤਾਵੇਜ਼ ਦੇ ਨਾਲ-ਨਾਲ ਸਵਾਲ ਦੀਆਂ ਐਮਬੈਡਿੰਗਾਂ ਬਣਾਉਣ ਲਈ ਕਰਦਾ ਹੈ। ਇਸ ਉਦਾਹਰਨ ਲਈ, ਇਹ ਵੈਕਟਰ ਸਟੋਰ ਵਜੋਂ faiss Python ਪੈਕੇਜ ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ। 

ਨਮੂਨੇ Microsoft Foundry Models ਨੂੰ ਕਾਲ ਕਰਨ ਲਈ `openai` Python ਪੈਕੇਜ (`pip install openai`) Foundry ਸਰੋਤ ਦੇ OpenAI-ਅਨੁਕੂਲ `/openai/v1/` ਐਂਡਪੌਇੰਟ। 

ਮਿਸਟਰਾਲ ਮਾਡਲ ਨੂੰ ਭੇਜਿਆ ਗਿਆ ਪ੍ਰਾਂਪਟ ਵਿੱਚ ਸਵਾਲ ਅਤੇ ਪ੍ਰਾਪਤ ਚੰਕ ਦੋਹਾਂ ਸ਼ਾਮਲ ਹੁੰਦੇ ਹਨ ਜੋ ਸਵਾਲ ਦੇ ਸਮਾਨ ਹੁੰਦੇ ਹਨ। ਮਾਡਲ ਫਿਰ ਕੁਦਰਤੀ ਭਾਸ਼ਾ ਵਿੱਚ ਜਵਾਬ ਦਿੰਦਾ ਹੈ। 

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

## ਮਿਸਟਰਾਲ ਸੌਂਘਾ 
ਮਿਸਟਰਾਲ ਸੌਂਘਾ ਮਿਸਟਰਾਲ ਪਰਿਵਾਰ ਦਾ ਇੱਕ ਹੋਰ ਮਾਡਲ ਹੈ, ਜੋ ਪ੍ਰੀਮੀਅਰ/ਐਂਟਰਪ੍ਰਾਈਜ਼ ਸ਼੍ਰੇਣੀ ਵਿੱਚ ਹੈ। ਨਾਮ ਤੋਂ ਹੀ ਸਮਝ आता ਹੈ ਕਿ ਇਹ ਮਾਡਲ ਇੱਕ ਛੋਟਾ ਭਾਸ਼ਾ ਮਾਡਲ (SLM) ਹੈ। ਮਿਸਟਰਾਲ ਸੌਂਘਾ ਦੀ ਵਰਤੋਂ ਦੇ ਫਾਇਦੇ ਹਨ: 
- ਮਿਸਟਰਾਲ LLMs ਜਿਵੇਂ ਕਿ ਮਿਸਟਰਾਲ ਲਾਰਜ ਅਤੇ ਨੇਮੋ ਨਾਲ ਤੁਲਨਾ ਵਿੱਚ ਲਾਗਤ ਬਚਤ - 80% ਕੀਮਤ ਘਟਾਉ 
- ਘੱਟ ਲੇਟੈਂਸੀ - ਮਿਸਟਰਾਲ ਦੇ LLMs ਨਾਲ ਤੁਲਨਾ ਵਿੱਚ ਤੇਜ਼ ਜਵਾਬ 
- ਲਚਕੀਲਾ - ਵੱਖ-ਵੱਖ ਮਾਹੌਲਾਂ ਵਿੱਚ ਘੱਟ ਸਰੋਤਾਂ ਦੀਆਂ ਪਾਬੰਦੀਆਂ ਨਾਲ ਤੈਅ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ। 


ਮਿਸਟਰਾਲ ਸੌਂਘਾ ਲਈ ਵਧੀਆ ਹੈ: 
- ਟੈਕਸਟ ਅਧਾਰਿਤ ਕੰਮ ਜਿਵੇਂ ਕਿ ਸੰਖੇਪ ਬਣਾਉਣਾ, ਭਾਵਨਾ ਵਿਸ਼ਲੇਸ਼ਣ ਅਤੇ ਅਨੁਵਾਦ। 
- ਐਪਲੀਕੇਸ਼ਨ ਜਿੱਥੇ ਲਾਗਤ ਪ੍ਰਭਾਵਸ਼ੀਲਤਾ ਕਾਰਨ ਬਾਰੰਬਾਰ ਬੇਨਤੀਆਂ ਕੀਤੀਆਂ ਜਾਂਦੀਆਂ ਹਨ 
- ਘੱਟ ਲੇਟੈਂਸੀ ਕੋਡ ਕੰਮ ਜਿਵੇਂ ਸਮੀਖਿਆ ਅਤੇ ਕੋਡ ਸੁਝਾਵਾਂ 

> **ਨੋਟ:** ਅਸਲ `Mistral-small` ਮਾਡਲ ਨੂੰ Microsoft Foundry ਤੋਂ ਰਿਟਾਇਰ ਕਰ ਦਿੱਤਾ ਗਿਆ ਹੈ। ਨਮੂਨਿਆਂ ਵਿੱਚ `mistral-small-2503` (Mistral Small 3.1) ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ। ਸਮੇਂ ਦੇ ਨਾਲ ਮਾਡਲ ਰਿਟਾਇਰ ਹੁੰਦੇ ਰਹਿੰਦੇ ਹਨ, ਇਸ ਲਈ [Foundry ਮਾਡਲ ਰਿਟਾਇਰਮੈਂਟ ਸ਼ਡਿਊਲ](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) ਵੇਖੋ ਅਤੇ ਜੇ ਇਹ ਮਾਡਲ ਰਿਟਾਇਰ ਹੋ ਚੁੱਕਾ ਹੈ, ਤਾਂ ਆਪਣੇ Foundry ਕੈਟਾਲੌਗ ਵਿੱਚ ਉਪਲਬਧ ਸਭ ਤੋਂ ਨਵਾਂ Mistral Small ਵਰਤੋ।

## ਮਿਸਟਰਾਲ ਸੌਂਘਾ ਅਤੇ ਮਿਸਟਰਾਲ ਲਾਰਜ ਦੀ ਤੁਲਨਾ 

ਮਿਸਟਰਾਲ ਸੌਂਘਾ ਅਤੇ ਲਾਰਜ ਦੇ ਵਿਚਕਾਰ ਲੇਟੈਂਸੀ ਦੇ ਫਰਕ ਨੂੰ ਦਰਸਾਉਣ ਲਈ, ਹੇਠਾਂ ਦਿੱਤੇ ਸੈੱਲ ਚਲਾਓ। 

ਤੁਹਾਨੂੰ ਜਵਾਬ ਦੇ ਸਮਿਆਂ ਵਿੱਚ 3-5 ਸਕਿੰਟ ਦਾ ਅੰਤਰ ਦੇਖਣ ਨੂੰ ਮਿਲੇਗਾ। ਇਹ ਵੀ ਧਿਆਨ ਦਿਓ ਕਿ ਇੱਕੋ ਹੀ ਪ੍ਰਾਂਪਟ ਤੇ ਜਵਾਬ ਦੀ ਲੰਬਾਈ ਅਤੇ ਅੰਦਾਜ਼ ਵੀ ਵੇਖੋ।  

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

## ਮਿਸਟਰਾਲ ਨੇਮੋ

Mistral NeMo ਇੱਕ ਓਪਨ ਮਾਡਲ ਹੈ ਜੋ Apache 2.0 ਲਾਇਸੈਂਸ ਦੇ ਤਹਿਤ ਜਾਰੀ ਕੀਤਾ ਗਿਆ ਹੈ। 

ਇਸ ਨੂੰ ਮਿਸਟਰਾਲ ਦੇ ਪਹਿਲਾਂ ਦੇ ਖੁੱਲ੍ਹੇ ਸਰੋਤ LLM, ਮਿਸਟਰਾਲ 7B ਦਾ ਅੱਪਗਰੇਡ ਸਮਝਿਆ ਜਾਂਦਾ ਹੈ। 

ਨੇਮੋ ਮਾਡਲ ਦੀਆਂ ਕੁਝ ਹੋਰ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਹਨ: 

- *ਅਧਿਕ ਕਾਰੀਗਰ ਟੋਕਨਾਈਜ਼ੇਸ਼ਨ:* ਇਹ ਮਾਡਲ ਟਿਕਟੋਕਨ ਦੀ ਜਗ੍ਹਾ ਟੇੱਕਨ ਟੋਕਨਾਈਜ਼ਰ ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ। ਇਸ ਨਾਲ ਵੱਧ ਭਾਸ਼ਾਵਾਂ ਅਤੇ ਕੋਡ 'ਤੇ ਬਿਹਤਰ ਪ੍ਰਦਰਸ਼ਨ ਹਾਸਲ ਹੁੰਦਾ ਹੈ। 

- *ਫਾਈਨਟਿਊਨਿੰਗ:* ਆਧਾਰ ਮਾਡਲ ਫਾਈਨਟਿਊਨਿੰਗ ਲਈ ਉਪਲਬਧ ਹੈ। ਇਸ ਨਾਲ ਉਹਮਰੇਜ਼ ਇਹਨਾਂ ਮਾਮਲਿਆਂ ਵਿੱਚ ਜਿੱਥੇ ਫਾਈਨਟਿਊਨਿੰਗ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ, ਵਧੇਰੇ ਲਚਕੀਲਾਪਨ ਮਿਲਦਾ ਹੈ। 

- *ਨੈਟਿਵ ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ* - ਮਿਸਟਰਾਲ ਲਾਰਜ ਵਾਂਗ, ਇਸ ਮਾਡਲ ਨੂੰ ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ 'ਤੇ ਟਰੇਨ ਕੀਤਾ ਗਿਆ ਹੈ। ਇਹ ਇਸ ਨੂੰ ਪਹਿਲਾਂ ਖੁੱਲ੍ਹੇ ਸਰੋਤ ਮਾਡਲਾਂ ਵਿੱਚੋਂ ਇੱਕ ਵੱਖਰਾ ਬਣਾਉਂਦਾ ਹੈ। 


### ਟੋਕਨਾਈਜ਼ਰਾਂ ਦੀ ਤੁਲਨਾ 

ਇਸ ਨਮੂਨੇ ਵਿੱਚ, ਅਸੀਂ ਵੇਖਾਂਗੇ ਕਿ ਮਿਸਟਰਾਲ ਨੇਮੋ ਟੋਕਨਾਈਜ਼ੇਸ਼ਨ ਮਿਸਟਰਾਲ ਲਾਰਜ ਨਾਲ ਕਿਵੇਂ ਨਿਭਾਉਂਦਾ ਹੈ। 

ਦੋਵੇਂ ਨਮੂਨੇ ਇੱਕੋ ਪ੍ਰੌਂਪਟ ਲੈਂਦੇ ਹਨ। Mistral NeMo ਨੇ Tekken ਟੋਕਨਾਈਜ਼ਰ ਪੇਸ਼ ਕੀਤਾ, ਜਿਸਨੂੰ ਪੁਰਾਣੇ SentencePiece ਟੋਕਨਾਈਜ਼ਰ ਨਾਲੋਂ ਘੱਟ ਟੋਕਨਾਂ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ, ਜੋ ਪਹਿਲਾਂ ਦੇ Mistral Large ਵਰਜਨਾਂ ਵਿੱਚ ਵਰਤਿਆ ਜਾਂਦਾ ਸੀ। Mistral Large 3 ਹੁਣ Tekken ਵੀ ਵਰਤਦਾ ਹੈ, ਇਸ ਲਈ ਤੁਹਾਨੂੰ ਦੋਵੇਂ ਨਮੂਨਿਆਂ ਵੱਲੋਂ ਇੱਕੋ ਜਿਹੀ ਗਿਣਤੀ ਵਿੱਚ ਟੋਕਨ ਵਾਪਸ ਕੀਤੇ ਜਾਣੇ ਚਾਹੀਦੇ ਹਨ। 

> **ਨੋਟ:** Mistral NeMo ਹੁਣ Microsoft Foundry ਮਾਡਲ ਕੈਟਾਲਾਗ ਵਿੱਚ ਉਪਲਬਧ ਨਹੀਂ ਹੈ। ਹੇਠਾਂ ਦਿੱਤੇ ਟੋਕਨਾਈਜ਼ਰ ਨਮੂਨੇ `mistral-common` ਪੈਕੇਜ ਨਾਲ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਚੱਲਦੇ ਹਨ, ਜੋ Hugging Face ਤੋਂ ਹਰੇਕ ਮਾਡਲ ਦੀ ਟੋਕਨਾਈਜ਼ਰ ਫ਼ਾਈਲ ਡਾਊਨਲੋਡ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ ਉਹਨਾਂ ਨੂੰ ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਜਾਂ API ਕੁੰਜੀ ਦੀ ਲੋੜ ਨਹੀਂ ਹੁੰਦੀ।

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

## ਸਿੱਖਣਾ ਇੱਥੇ ਖਤਮ ਨਹੀਂ ਹੁੰਦਾ, ਯਾਤਰਾ ਜਾਰੀ ਰੱਖੋ

ਇਸ ਪਾਠ ਨੂੰ ਮੁਕੰਮਲ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਸਾਡੀ [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ਦਾ ਜਾਇਜ਼ਾ ਲਓ ਤਾਂ ਜੋ ਤੁਸੀਂ ਆਪਣੇ ਜਨਰੇਟਿਵ AI ਗਿਆਨ ਨੂੰ ਅੱਗੇ ਵਧਾ ਸਕੋ!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->