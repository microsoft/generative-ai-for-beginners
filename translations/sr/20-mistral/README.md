# Развој помоћу модела Mistral 

## Увод 

У овој лекцији обрадићемо: 
- Упознавање са различитим моделима Mistral 
- Разумевање случајева употребе и сценарија за сваки модел 
- Упознавање са примерима кода који приказују јединствене функције сваког модела. 

## Модели Mistral 

У овој лекцији упознаћемо се са 3 различита модела Mistral: 
**Mistral Large**, **Mistral Small** и **Mistral Nemo**. 

Модели Mistral Large и Mistral Small доступни су на [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) и наплаћују се по принципу плаћања по потрошњи на вашој Azure претплати. Mistral NeMo се више не нуди на Foundry-у, па се у овој лекцији користи само његов токенизатор, који се извршава локално без API позива.

> **Напомена:** GitHub Models је укинут крајем јула 2026, па се у овој лекцији користе Microsoft Foundry Models. Ево више детаља о коришћењу услуге [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) за израду прототипова помоћу модела вештачке интелигенције. 


## Mistral Large 3
Mistral Large 3 је тренутно водећи модел компаније Mistral и намењен је употреби у предузећима. На Microsoft Foundry-у је доступан са ИД-ом модела `Mistral-Large-3`.

> **Напомена:** У ранијим верзијама ове лекције коришћен је Mistral Large 2 (`Mistral-large-2407`). Тај модел и његов наследник `Mistral-large-2411` повучени су из понуде услуге Microsoft Foundry, па се у примерима сада користи Mistral Large 3.

У поређењу са ранијим верзијама модела Mistral Large, овај модел нуди
-  Већи контекстни прозор — до 256k токена
-  Отворене тежине под лиценцом Apache 2.0, уз коришћење ретке архитектуре мешавине стручњака (MoE)
-  Снажне вишејезичке перформансе — језици укључују: енглески, француски, немачки, шпански, италијански, португалски, холандски, руски, кинески, јапански, корејски, арапски и хинди.

Захваљујући овим функцијама, Mistral Large је одличан за 
- *Генерисање уз проширено преузимање података (RAG)* — захваљујући већем контекстном прозору
- *Позивање функција* — овај модел има изворну подршку за позивање функција, што омогућава интеграцију са спољним алатима и API-јима. Ови позиви могу да се извршавају паралелно или један за другим, редом. 
- *Генерисање кода* — овај модел је одличан у генерисању кода на језицима Python, Java, TypeScript и C++. 

### Пример RAG-а помоћу модела Mistral Large 3 

У овом примеру користимо Mistral Large 3 за примену RAG обрасца над текстуалним документом. Питање је написано на корејском и односи се на активности аутора пре факултета. 

За креирање угнежђења текстуалног документа и питања користи се модел Cohere Embed v4 (`embed-v-4-0`). У овом примеру се као складиште вектора користи Python пакет faiss. 

Узорци позивају Microsoft Foundry Models помоћу Python пакета `openai` (`pip install openai`), преко крајње тачке `/openai/v1/` компатибилне са OpenAI-јем ресурса Foundry. 

Упит послат моделу Mistral обухвата и питање и преузете делове текста који су слични питању. Модел затим генерише одговор на природном језику. 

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
Mistral Small је још један модел из породице модела Mistral у премијум/пословној категорији. Као што име говори, овај модел је мали језички модел (SLM). Предности коришћења модела Mistral Small су: 
- Уштеда у трошковима у поређењу са великим језичким моделима Mistral, попут Mistral Large и NeMo — 80% нижа цена
- Мала латенција — бржи одговор у поређењу са великим језичким моделима Mistral
- Флексибилност — може да се примени у различитим окружењима уз мање ограничења у погледу потребних ресурса. 


Mistral Small је одличан за: 
- Задатке засноване на тексту, као што су сажимање, анализа сентимента и превођење. 
- Апликације које често примају захтеве, захваљујући исплативости 
- Задатке са кодом који захтевају малу латенцију, као што су преглед кода и предлози за код 

> **Напомена:** Првобитни модел `Mistral-small` повучен је из понуде услуге Microsoft Foundry. У примерима се користи `mistral-small-2503` (Mistral Small 3.1). Модели се временом повлаче из понуде, зато проверите [распоред повлачења модела из понуде услуге Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) и користите најновији модел Mistral Small доступан у вашем каталогу услуге Foundry ако је овај повучен из понуде.

## Поређење модела Mistral Small и Mistral Large 

Да бисте уочили разлике у латенцији између модела Mistral Small и Large, покрените ћелије у наставку. 

Требало би да уочите разлику у времену одзива од 3–5 секунди. Обратите пажњу и на дужину и стил одговора на исти упит.  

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

Mistral NeMo је отворени модел објављен под лиценцом Apache 2.0. 

Сматра се унапређењем ранијег отвореног језичког модела великог обима (LLM) компаније Mistral, Mistral 7B. 

Неке друге функције модела NeMo су: 

- *Ефикаснија токенизација:* Овај модел користи токенизатор Tekken уместо чешће коришћеног токенизатора tiktoken. То омогућава боље перформансе на већем броју језика и кода. 

- *Фино подешавање:* Основни модел је доступан за фино подешавање. То омогућава већу флексибилност у случајевима употребе у којима је можда потребно фино подешавање. 

- *Изворно позивање функција* — Као и Mistral Large, овај модел је обучаван за позивање функција. Због тога је јединствен као један од првих отворених модела који то могу. 


### Поређење токенизатора 

У овом примеру погледаћемо како Mistral NeMo обавља токенизацију у поређењу са моделом Mistral Large. 

Оба примера користе исти упит. Mistral NeMo је увео токенизатор Tekken, коме је потребно мање токена него старијем токенизатору SentencePiece који су користиле раније верзије модела Mistral Large. Mistral Large 3 сада такође користи Tekken, па би оба примера требало да врате исти број токена. 

> **Напомена:** Mistral NeMo се више не нуди у каталогу модела Microsoft Foundry. Примери токенизатора у наставку извршавају се локално помоћу пакета `mistral-common`, који преузима датотеку токенизатора сваког модела са Hugging Face-а, тако да није потребна примена модела нити API кључ.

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

## Учење се не завршава овде, наставите путовање

Када завршите ову лекцију, погледајте нашу [колекцију за учење о генеративној вештачкој интелигенцији](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) да бисте наставили да унапређујете своје знање о генеративној вештачкој интелигенцији!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->