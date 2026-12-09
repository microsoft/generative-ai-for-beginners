# Робота з моделями Mistral 

## Вступ 

У цьому уроці розглянемо: 
- Огляд різних моделей Mistral 
- Розуміння випадків використання та сценаріїв для кожної моделі 
- Огляд прикладів коду, які демонструють унікальні функції кожної моделі. 

## Моделі Mistral 

У цьому уроці ми розглянемо 3 різні моделі Mistral: 
**Mistral Large**, **Mistral Small** та **Mistral Nemo**. 

Mistral Large та Mistral Small доступні на [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) та оплачуються за принципом pay-as-you-go через вашу підписку Azure. Mistral NeMo більше не доступна у Foundry, тому у цьому уроці використовується лише її токенізатор, що працює локально без виклику API.

> **Примітка:** Моделі GitHub Models були припинені наприкінці липня 2026 року, тому цей урок використовує Microsoft Foundry Models. Ось додаткова інформація про використання [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) для прототипування з AI-моделями. 


## Mistral Large 3
Mistral Large 3 наразі є флагманською моделлю від Mistral і розроблена для корпоративного використання. У Microsoft Foundry вона доступна з ідентифікатором моделі `Mistral-Large-3`.

> **Примітка:** Раніші версії цього уроку використовували Mistral Large 2 (`Mistral-large-2407`). Ця модель та її наступник `Mistral-large-2411` були припинені у Microsoft Foundry, тому в прикладах тепер використовується Mistral Large 3.

У порівнянні з ранішими версіями Mistral Large, модель пропонує
-  Більше контекстне вікно - до 256 тис. токенів
-  Відкриті ваги згідно з ліцензією Apache 2.0, із використанням розрідженої архітектури Mixture-of-Experts (MoE)
-  Високу мультимовність - підтримуються мови: англійська, французька, німецька, іспанська, італійська, португальська, нідерландська, російська, китайська, японська, корейська, арабська та хінді.

Завдяки цим характеристикам, Mistral Large відмінно підходить для 
- *Retrieval Augmented Generation (RAG)* - через більший контекст
- *Function Calling* - ця модель має вбудований виклик функцій, що дозволяє інтегруватися з зовнішніми інструментами та API. Виклики можна робити паралельно або послідовно один за одним. 
- *Генерації коду* - ця модель відмінно працює з Python, Java, TypeScript та C++.

### Приклад RAG з використанням Mistral Large 3 

У цьому прикладі ми використовуємо Mistral Large 3, щоб застосувати патерн RAG до текстового документу. Питання написане корейською та стосується діяльності автора до вступу в коледж. 

Використовується модель Cohere Embed v4 (`embed-v-4-0`) для створення вбудувань текстового документу та питання. Для цього прикладу використовується бібліотека faiss Python як сховище векторів. 

Приклади викликають Microsoft Foundry Models через Python-пакет `openai` (`pip install openai`) через OpenAI-сумісний `/openai/v1/` кінцевий пункт Foundry ресурсу. 

У запиті до моделі Mistral включені як запитання, так і знайдені фрагменти, схожі на запитання. Модель потім надає відповідь природною мовою. 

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
Mistral Small — це інша модель із сімейства Mistral у преміум/корпоративній категорії. Як випливає з назви, це Small Language Model (SLM). Переваги використання Mistral Small: 
- Економія коштів у порівнянні з LLM Mistral, такими як Mistral Large та NeMo — зниження вартості на 80%
- Низька затримка — швидша відповідь у порівнянні з LLM Mistral
- Гнучкість — може бути розгорнута в різних середовищах з меншими вимогами до ресурсів. 


Mistral Small добре підходить для: 
- Завдань на основі тексту, таких як реферування, аналіз настроїв, переклад.
- Застосувань із частими запитами завдяки своїй економічності
- Завдань з низькою затримкою, як-от перегляд коду та пропозиції до коду

> **Примітка:** Оригінальна модель `Mistral-small` була припинена в Microsoft Foundry. У прикладах використовується `mistral-small-2503` (Mistral Small 3.1). Моделі зі часом припиняють підтримку, тому перевірте [графік припинення підтримки моделей Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) і використовуйте найновішу Mistral Small у вашому каталозі Foundry, якщо ця вже припинена.

## Порівняння Mistral Small та Mistral Large 

Щоб побачити різницю у затримках між Mistral Small та Large, запустіть наведені нижче блоки коду. 

Ви побачите різницю у часі відповіді близько 3-5 секунд. Також зверніть увагу на довжину та стиль відповіді на той самий запит.  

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

Mistral NeMo — це відкрита модель, випущена за ліцензією Apache 2.0. 

Вона розглядається як оновлення раннішої відкритої LLM від Mistral, Mistral 7B. 

Деякі інші особливості моделі NeMo: 

- *Більш ефективна токенізація:* ця модель використовує токенізатор Tekken замість більш поширеного tiktoken. Це забезпечує кращу продуктивність для більшої кількості мов та коду. 

- *Дононсування (finetuning):* базова модель доступна для додаткового навчання. Це дає більшу гнучкість для випадків, коли потрібне дононсування. 

- *Рідний виклик функцій* - як і Mistral Large, ця модель навчена виклику функцій. Це робить її унікальною, адже вона одна з перших відкритих моделей з такою функцією. 


### Порівняння токенізаторів 

У цьому прикладі розглянемо, як Mistral NeMo обробляє токенізацію у порівнянні з Mistral Large. 

Обидва приклади беруть однаковий запит. Mistral NeMo представила токенізатор Tekken, що потребує менше токенів, ніж старіший токенізатор SentencePiece, який використовували раніші версії Mistral Large. Зараз Mistral Large 3 також використовує Tekken, тож обидва приклади повинні повертати однакову кількість токенів. 

> **Примітка:** Mistral NeMo більше не пропонується у каталозі моделей Microsoft Foundry. Приклади токенізатора нижче запускаються локально за допомогою пакету `mistral-common`, який завантажує файли токенізаторів моделей з Hugging Face, тому не потребують розгортання моделей або ключів API.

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

## Навчання не зупиняється, продовжуйте шлях

Після завершення цього уроку перегляньте нашу [колекцію навчання Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), щоб продовжити розвивати свої знання про генеративний ШІ!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->