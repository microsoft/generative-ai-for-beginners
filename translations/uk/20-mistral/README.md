# Робота з моделями Mistral 

## Вступ 

У цьому уроці ми розглянемо: 
- різні моделі Mistral 
- варіанти використання та сценарії для кожної моделі 
- приклади коду, що демонструють унікальні можливості кожної моделі. 

## Моделі Mistral 

У цьому уроці ми розглянемо 3 різні моделі Mistral: 
**Mistral Large**, **Mistral Small** і **Mistral Nemo**. 

Наведені нижче вправи з розміщеними моделями Mistral потребують оновлення життєвого циклу, перш ніж їх можна буде використовувати протягом шестимісячного періоду перевірки. Станом на **11 грудня 2026 року**, `Mistral-Large-3` має статус попередньої версії, і дату припинення підтримки не опубліковано, а `mistral-small-2503` вже застаріла й буде вилучена **15 лютого 2027 року**. Див. [огляд життєвого циклу постачальника](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) перш ніж розгортати.

Вибір моделей генерації залишається незмінним, доки не буде перевірено сумісну заміну Mistral. Запропонована заміна Small `mistralai-mistral-small-4-119b-2603`використовує керовані обчислення. У [посібнику з керованих обчислень](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) описано ту саму `/openai/v1/` структуру запиту, але в запитах потрібно використовувати **назву розгортання**, а не ідентифікатор моделі з каталогу. Така сама структура API не підтверджує поведінку семплювання чи підтримку цієї конкретної моделі до **11 червня 2027 року**.

Щоб розблокувати вправу з розміщеною моделлю, супроводжувач має отримати схвалену версію моделі Mistral/і шаблон середовища виконання, квоту на прискорювачі для керованих обчислень, бюджет на виведення та підтвердження життєвого циклу для цього способу розміщення. Керовані обчислення стягують плату за виділені прискорювачі, а відповідальність за фільтрування вмісту відрізняється від поточної пропозиції розміщення; не налаштовуйте їх лише для того, щоб запрацювала стара назва моделі. `mistral-large-4-latest` також має статус попередньої версії згідно з перевіреним графіком, тому не є задокументованою альтернативою на шість місяців. Локальні вправи з токенізатором NeMo/Large — це окремі вправи: припинення підтримки розміщеної пропозиції не означає припинення підтримки завантажених файлів токенізатора.

Каталог Foundry Local містить `mistral-nemo-12b-instruct`. 11 грудня 2026 року
ми завантажили його варіант для CPU, `mistral-nemo-12b-instruct-generic-cpu:1` (розміром приблизно
7 ГБ), і протестували його за допомогою Foundry Local CLI 0.14.0 та пакета середовища виконання 2.4.1. Він
відповів на короткий запит і переклав фразу іспанською. Запит, у якому
моделі пропонували інструмент-функцію, завершився помилкою сервера, тож не покладайтеся на
виклики локальних інструментів у цьому варіанті й випуску. Ці короткі перевірки не
підтверджують порівняння Large/і Small або повну вправу з пошуку. У
[таблиці сумісності локальних моделей](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
ці обмеження можливостей і життєвого циклу розглядаються окремо.

> **Примітка:** Підтримку GitHub Models припинено наприкінці липня 2026 року, тому в цьому уроці використовується Microsoft Foundry Models. Докладніше про створення прототипів із моделями ШІ за допомогою [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) . 


## Mistral Large 3
Mistral Large 3 наразі є флагманською моделлю Mistral, розробленою для корпоративного використання. У Microsoft Foundry вона доступна з ідентифікатором моделі `Mistral-Large-3`.

> **Примітка:** У попередніх версіях цього уроку використовувалася Mistral Large 2 (`Mistral-large-2407`). Цю модель і її наступницю `Mistral-large-2411` вилучено з Microsoft Foundry, тому тепер у прикладах використовується Mistral Large 3.

Порівняно з попередніми версіями Mistral Large, ця модель має такі переваги:
-  більше контекстне вікно — до 256 тис. токенів
-  відкриті ваги за ліцензією Apache 2.0, розріджена архітектура суміші експертів (MoE) архітектури
-  висока багатомовна продуктивність — підтримуються такі мови: англійська, французька, німецька, іспанська, італійська, португальська, нідерландська, російська, китайська, японська, корейська, арабська та гінді.

Завдяки цим можливостям Mistral Large чудово підходить для 
- *генерації з доповненням на основі пошуку (RAG)* — завдяки більшому контекстному вікну
- *виклику функцій* — ця модель має вбудовану підтримку виклику функцій, що дає змогу інтегрувати її із зовнішніми інструментами та API. Ці виклики можна виконувати паралельно або послідовно, один за одним. 
- *генерації коду* — ця модель добре генерує код мовами Python, Java, TypeScript і C++. 

### Приклад RAG із Mistral Large 3 

У цьому прикладі ми використовуємо Mistral Large 3 для реалізації шаблону RAG на основі текстового документа. Запитання корейською мовою стосується занять автора до вступу до коледжу. 

Для створення векторних представлень `text-embedding-3-small` (версію Azure `1`) документа та запитання. Пропозиція **векторне представлення** — це список чисел, що представляють значення тексту; FAISS шукає в цих списках схожі уривки. Це замінює пропозицію розміщення Cohere `embed-v-4-0` підтримку якої буде припинено **1 червня 2027 року**, без змін у вправі з генерації Mistral.

Розгорніть модель векторних представлень у тому самому ресурсі Foundry і задайте значення `AZURE_INFERENCE_EMBEDDINGS_MODEL` її назвою розгортання. Повторно запустіть усю клітинку пошуку, щоб повторно згенерувати **усі** вектори документів і запитів та перебудувати індекс. Навіть якщо дві моделі створюють однакову кількість значень, їхні вектори не є взаємозамінними. Ця зміна моделі векторних представлень не усуває перешкоду, пов’язану з життєвим циклом генерації Mistral.

У прикладах Microsoft Foundry Models викликається за допомогою `openai` пакета Python (`pip install openai`) через сумісну з OpenAI кінцеву точку ресурсу Foundry `/openai/v1/` . 

Запит до моделі Mistral містить запитання та знайдені фрагменти, схожі на нього. Після цього модель формує відповідь природною мовою. 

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
Mistral Small — ще одна модель із сімейства Mistral у преміальній/корпоративній категорії. Як випливає з назви, це мала мовна модель (SLM). Переваги використання Mistral Small: 
- економія коштів порівняно з великими мовними моделями Mistral, як-от Mistral Large і NeMo: ціна нижча на 80%
- низька затримка — відповідає швидше за великі мовні моделі Mistral
- гнучкість — можна розгортати в різних середовищах із менш суворими вимогами до ресурсів. 


Mistral Small чудово підходить для: 
- текстових завдань, як-от узагальнення, аналіз настроїв і переклад; 
- застосунків із частими запитами завдяки економічності; 
- завдань із кодом, де важлива низька затримка, наприклад перевірки та пропозицій щодо коду. 

> **Перешкода життєвого циклу:** `mistral-small-2503` застаріла з **9 жовтня 2026 року** і буде вилучена **15 лютого 2027 року**. Не починайте нове розгортання для цієї вправи. Перевірте [графік вилучення моделей Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst); заміна має зберігати мету цього порівняння моделей Mistral і мати перевірений контракт API.

## Порівняння Mistral Small і Mistral Large 

Щоб побачити різницю в затримці між Mistral Small і Large, виконайте наведені нижче клітинки. 

Має бути помітна різниця в часі відповіді — 3–5 секунд. Також зверніть увагу на довжину та стиль відповідей на той самий запит.  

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

Її вважають покращеною версією попередньої відкритої великої мовної моделі Mistral — Mistral 7B. 

Інші можливості моделі NeMo: 

- *ефективніша токенізація:* Ця модель використовує токенізатор Tekken замість поширенішого tiktoken. Це забезпечує кращу продуктивність для більшої кількості мов і коду. 

- *доопрацювання:* Базову модель можна доопрацьовувати. Це забезпечує більшу гнучкість для сценаріїв використання, у яких може знадобитися доопрацювання. 

- *виклик функцій:* Mistral навчила NeMo викликати функції, тобто модель може попросити ваш код запустити інструмент. Середовище виконання також має підтримувати виклики інструментів. Під час цієї перевірки Foundry Local відхилив запит із функцією-інструментом для варіанта NeMo з CPU, тому спершу протестуйте власне середовище.


### Порівняння токенізаторів 

У цьому прикладі ми розглянемо, як Mistral NeMo виконує токенізацію порівняно з Mistral Large. 

В обох прикладах використовується той самий запит. У Mistral NeMo представлено токенізатор Tekken, якому потрібно менше токенів, ніж старішому токенізатору SentencePiece, що використовувався в попередніх версіях Mistral Large. У Mistral Large 3 також використовується Tekken, тож обидва приклади мають повертати однакову кількість токенів. 

> **Примітка:** Mistral NeMo більше не пропонується в каталозі моделей Microsoft Foundry. Наведені нижче приклади токенізатора запускаються локально за допомогою `mistral-common` пакета, який завантажує файл токенізатора кожної моделі з Hugging Face, тож для них не потрібні розгортання моделі чи ключ API.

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

## Навчання на цьому не закінчується — продовжуйте свій шлях

Після завершення цього уроку перегляньте нашу [колекцію навчальних матеріалів із генеративного ШІ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) і продовжуйте поглиблювати свої знання з генеративного ШІ!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->