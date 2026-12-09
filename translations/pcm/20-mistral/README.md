# Building wit Mistral Models 

## Introduction 

Dis lesson go cover: 
- Exploring di different Mistral Models 
- Understanding di use-cases and scenarios for each model 
- Exploring code samples wey show di unique features of each model. 

## Di Mistral Models 

For dis lesson, we go explore 3 different Mistral models: 
**Mistral Large**, **Mistral Small** and **Mistral Nemo**. 

Mistral Large and Mistral Small dey available for [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) and dem dey charge pay-as-you-go for your Azure subscription. Mistral NeMo no dey offered again for Foundry, so dis lesson just dey use im tokenizer, wey dey run locally without API call.

> **Note:** GitHub Models comot for use end of July 2026, so dis lesson dey use Microsoft Foundry Models. Here be more details on how to use [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) to prototype wit AI models. 


## Mistral Large 3
Mistral Large 3 na di flagship model from Mistral right now and e design for enterprise use. For Microsoft Foundry e dey available with di model ID `Mistral-Large-3`.

> **Note:** Earlier version of dis lesson use Mistral Large 2 (`Mistral-large-2407`). Dat model and di one wey come after am `Mistral-large-2411` don retire from Microsoft Foundry, so di samples now dey use Mistral Large 3.

Compared to earlier Mistral Large versions, di model get
-  Bigger Context Window - up to 256k tokens
-  Open weights under di Apache 2.0 License, wey use sparse Mixture-of-Experts (MoE) architecture
-  Strong multilingual performance - languages wey e sabi include: English, French, German, Spanish, Italian, Portuguese, Dutch, Russian, Chinese, Japanese, Korean, Arabic, and Hindi.

Wit these features, Mistral Large excel for 
- *Retrieval Augmented Generation (RAG)* - because of di bigger context window
- *Function Calling* - dis model get native function calling wey fit join with external tools and APIs. Dem calls fit run both parallel or one after another for sequence. 
- *Code Generation* - dis model dey very sharp for Python, Java, TypeScript and C++ generation. 

### RAG Example wit Mistral Large 3 

For dis example, we dey use Mistral Large 3 to run RAG pattern over text document. Di question write for Korean and e dey ask about wetin di author dey do before college. 

E use Cohere Embed v4 model (`embed-v-4-0`) to create embeddings of di text document and di question. For dis sample, e dey use di faiss Python package as vector store. 

Di samples dey call Microsoft Foundry Models wit di `openai` Python package (`pip install openai`) through di Foundry resource's OpenAI-compatible `/openai/v1/` endpoint. 

Di prompt wey dem send to di Mistral model get di questions and di retrieved chunks wey be similar to di question. Di Model then give natural language answer. 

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
Mistral Small na another model for di Mistral family under di premier/enterprise category. As di name talk am, dis model na Small Language Model (SLM). Di advantages of using Mistral Small na: 
- Cost Saving compared to Mistral LLMs like Mistral Large and NeMo - 80% price drop
- Low latency - response fast pass Mistral's LLMs
- Flexible - fit deploy for different environments wit less wahala on required resources. 


Mistral Small good for: 
- Text based tasks like summarization, sentiment analysis and translation. 
- Applications wey get frequent requests because e cheap 
- Low latency code tasks like code review and suggestions 

> **Note:** Di original `Mistral-small` model don retire from Microsoft Foundry. Di samples dey use `mistral-small-2503` (Mistral Small 3.1). Models dey retire over time, so check di [Foundry model retirement schedule](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) and use di newest Mistral Small wey dey your Foundry catalog if dis one don retire.

## Comparing Mistral Small and Mistral Large 

To show di latency difference between Mistral Small and Large, run di cells below. 

You go see say di response time go differ from 3-5 seconds. Also note di response length and style for di same prompt.  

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

E dey consider as upgrade to di earlier open source LLM from Mistral, Mistral 7B. 

Some other features of di NeMo model na: 

- *More efficient tokenization:* Dis model dey use di Tekken tokenizer instead of di more common tiktoken. Dis dey allow better performance for more languages and code. 

- *Finetuning:* Di base model dey available for finetuning. Dis dey give more flexibility for use-cases wey need finetuning. 

- *Native Function Calling* - Like Mistral Large, dis model don train on function calling. Dis one unique as e be one of di first open source models wey get am. 


### Comparing Tokenizers 

For dis sample, we go see how Mistral NeMo dey handle tokenization compared to Mistral Large. 

Both samples take di same prompt. Mistral NeMo bring di Tekken tokenizer, wey need fewer tokens pass di older SentencePiece tokenizer wey di earlier Mistral Large versions dey use. Mistral Large 3 now dey use Tekken too, so you suppose see both samples return di same number of tokens. 

> **Note:** Mistral NeMo no dey again for Microsoft Foundry model catalog. Di tokenizer samples below dey run locally wit di `mistral-common` package, wey dey download each model tokenizer file from Hugging Face, so dem no need model deployment or API key.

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

## Learning no stop here, continue di journey

After you finish dis lesson, check out our [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) to continue to improve your Generative AI knowledge!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->