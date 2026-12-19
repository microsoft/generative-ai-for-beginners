# Build wit Mistral Models 

## Introduction 

Dis lesson go cover: 
- Explore di different Mistral Models 
- Understand di use cases and situations wey each model fit 
- Explore code samples wey show di special features of each model. 

## Di Mistral Models 

For dis lesson, we go explore 3 different Mistral models: 
**Mistral Large**, **Mistral Small** and **Mistral Nemo**. 

Di hosted Mistral exercises wey dey below need lifecycle update before dem fit use am throughout di six-month review period. As we check am on **11 December 2026**, `Mistral-Large-3` dey for preview and dem never publish retirement date for am, and `mistral-small-2503` don already become deprecated and go retire on **15 February 2027**. See di [provider lifecycle review](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) before you deploy am.

Di generation model options no go change until person verify say compatible Mistral replacement dey. Di Small replacement wey dem suggest, `mistralai-mistral-small-4-119b-2603`, dey use managed compute. Di [managed compute guide](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) document di same `/openai/v1/` request format, but requests must use a **deployment name**, no be di catalog model ID. Di fact say dem get di same API format no prove how dis particular model dey sample or say e go get support reach **11 June 2027**.

To make di hosted exercise work, one maintainer need approved Mistral model/version and runtime template, accelerator quota for managed compute, inference budget, and proof say dat hosting path still dey supported. Managed compute dey charge for accelerators wey dem allocate and get different content-filtering responsibilities from di current hosted offer; no provision am just to make di old model name work. `mistral-large-4-latest` dey for preview too according to di schedule wey we check, so e no be documented six-month alternative. Di local NeMo/Large tokenizer exercises na separate matter: when dem retire hosted offer, e no mean say dem retire tokenizer files wey you download.

Foundry Local catalog get `mistral-nemo-12b-instruct`. On 11 December 2026,
we download di CPU version, wey be `mistral-nemo-12b-instruct-generic-cpu:1` (about
7 GB), and test am wit Foundry Local CLI 0.14.0 and runtime package 2.4.1. E
answer one short prompt and translate one phrase go Spanish. One request wey
give di model function tool fail wit server error, so no depend on
local tool calling wit dis version for dat release. Dis short checks no
confirm di comparison between Large and/Small or di complete retrieval exercise. Di
[local compatibility matrix](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
keep these limits for capability and lifecycle separate.

> **Note:** Dem retire GitHub Models for end of July 2026, so dis lesson dey use Microsoft Foundry Models. See more details on how to use [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) to test AI models small-small. 


## Mistral Large 3
Mistral Large 3 na currently Mistral flagship model and dem design am for enterprise use. For Microsoft Foundry, e dey available wit model ID `Mistral-Large-3`.

> **Note:** Earlier versions of dis lesson dey use Mistral Large 2 (`Mistral-large-2407`). Dem don retire dat model and di one wey follow am `Mistral-large-2411` from Microsoft Foundry, so di samples now dey use Mistral Large 3.

Compared wit earlier Mistral Large versions, di model get
-  Bigger Context Window - reach 256k tokens
-  Open weights under Apache 2.0 License, wey use sparse Mixture-of-Experts (MoE) architecture
-  Strong multilingual performance - languages include: English, French, German, Spanish, Italian, Portuguese, Dutch, Russian, Chinese, Japanese, Korean, Arabic, and Hindi.

Wit these features, Mistral Large dey do well for 
- *Retrieval Augmented Generation (RAG)* - because di context window big pass
- *Function Calling* - dis model get native function calling wey dey allow am connect wit external tools and APIs. E fit make these calls at di same time or one after another in order. 
- *Code Generation* - dis model dey do well for Python, Java, TypeScript and C++ generation. 

### RAG Example wey use Mistral Large 3 

For dis example, we dey use Mistral Large 3 to run RAG pattern on one text document. Di question dey written for Korean and e dey ask wetin di author dey do before college. 

E dey use `text-embedding-3-small` (Azure version `1`) to create embeddings for both di document and di question. One **embedding** na list of numbers wey represent di meaning of text; FAISS dey search these lists to find similar passages. Dis dey replace di hosted Cohere `embed-v-4-0` offer, wey go retire on **1 June 2027**, without changing di Mistral generation exercise.

Deploy di embedding model for di same Foundry resource and set `AZURE_INFERENCE_EMBEDDINGS_MODEL` make e be di deployment name. Run di whole retrieval cell again to create **all** document and query vectors again and rebuild di index. Even if two models produce di same number of values, their vectors no fit replace each other. Dis embedding change no solve di Mistral generation lifecycle blocker.

Di samples dey call Microsoft Foundry Models wit di `openai` Python package (`pip install openai`) through di Foundry resource OpenAI-compatible `/openai/v1/` endpoint. 

Di prompt wey dem send to di Mistral model get both di questions and di retrieved chunks wey resemble di question. Di Model come give natural language response. 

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
Mistral Small na another model for di Mistral model family under di premier/enterprise category. As di name show, dis model na Small Language Model (SLM). Di benefits of using Mistral Small be say e dey: 
- Save Cost compared to Mistral LLMs like Mistral Large and NeMo - price drop of 80%
- Low latency - e dey answer faster pass Mistral LLMs
- Flexible - dem fit deploy am for different environments wit fewer restrictions on di resources wey e need. 


Mistral Small dey good for: 
- Text-based tasks like summarization, sentiment analysis and translation. 
- Applications wey get plenty requests because e no cost too much 
- Low latency code tasks like review and code suggestions 

> **Lifecycle blocker:** `mistral-small-2503` dem mark am as deprecated on **9 October 2026** and e go retire on **15 February 2027**. No start new deployment for dis exercise. Check di [Foundry model retirement schedule](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst); any replacement must keep di Mistral goal of dis comparison and get API contract wey dem don verify.

## Compare Mistral Small and Mistral Large 

To show di difference in latency between Mistral Small and Large, run di cells wey dey below. 

You suppose see difference for response times of 3-5 seconds. Also note di response length and style for di same prompt.  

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

Mistral NeMo na open model wey dem release under Apache 2.0 License. 

People see am as upgrade to Mistral earlier open source LLM, Mistral 7B. 

Some other features of di NeMo model be: 

- *Tokenization wey dey more efficient:* Dis model dey use Tekken tokenizer instead of di more common tiktoken. Dis dey help am perform better across more languages and code. 

- *Finetuning:* Dem fit finetune di base model. Dis dey give more flexibility for use cases wey fit need finetuning. 

- *Function calling:* Mistral train NeMo for function calling, wey mean say di model fit ask your code to run one tool. Your runtime must support tool calls too. For dis review, Foundry Local reject one function-tool request for di NeMo CPU version, so test your own setup first.


### Compare Tokenizers 

For dis sample, we go check how Mistral NeMo dey handle tokenization compared to Mistral Large. 

Both samples dey use di same prompt. Mistral NeMo bring Tekken tokenizer, wey need fewer tokens pass di older SentencePiece tokenizer wey earlier Mistral Large versions dey use. Mistral Large 3 dey use Tekken now too, so both samples suppose return di same number of tokens. 

> **Note:** Dem no dey offer Mistral NeMo for Microsoft Foundry model catalog again. Di tokenizer samples wey dey below dey run locally wit di `mistral-common` package, wey dey download each model tokenizer file from Hugging Face, so dem no need model deployment or API key.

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

## Learning no stop here, continue your journey

After you finish dis lesson, check out our [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) to continue to improve your Generative AI knowledge!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->