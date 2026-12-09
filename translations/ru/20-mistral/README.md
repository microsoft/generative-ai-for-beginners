# Работа с моделями Mistral

## Введение

В этом уроке будут рассмотрены:
- Исследование различных моделей Mistral
- Понимание сценариев использования каждой модели
- Изучение примеров кода, показывающих уникальные особенности каждой модели.

## Модели Mistral

В этом уроке мы рассмотрим 3 разные модели Mistral:
**Mistral Large**, **Mistral Small** и **Mistral Nemo**.

Mistral Large и Mistral Small доступны в [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst), оплата взимается по факту использования с вашей подписки Azure. Mistral NeMo больше не предлагается в Foundry, поэтому в этом уроке используется только его токенизатор, который работает локально без вызова API.

> **Примечание:** GitHub Models был выведен из эксплуатации в конце июля 2026 года, поэтому в этом уроке используются Microsoft Foundry Models. Подробнее о том, как использовать [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) для создания прототипов с помощью моделей ИИ. 


## Mistral Large 3
Mistral Large 3 — флагманская модель Mistral, предназначенная для корпоративного использования. В Microsoft Foundry она доступна с идентификатором модели `Mistral-Large-3`.

> **Примечание:** В более ранних версиях этого урока использовалась Mistral Large 2 (`Mistral-large-2407`). Эта модель и её преемник `Mistral-large-2411` выведены из эксплуатации в Microsoft Foundry, поэтому в примерах теперь используется Mistral Large 3.

По сравнению с предыдущими версиями Mistral Large, модель предлагает
-  Увеличенное контекстное окно — до 256 тыс. токенов
-  Открытые веса по лицензии Apache 2.0, используется разреженная архитектура смеси экспертов (MoE)
-  Высокая эффективность при работе с несколькими языками — поддерживаются: английский, французский, немецкий, испанский, итальянский, португальский, нидерландский, русский, китайский, японский, корейский, арабский и хинди.

Благодаря этим возможностям, Mistral Large отлично подходит для:
- *Retrieval Augmented Generation (RAG)* — благодаря более длинному окну контекста
- *Вызова функций* — эта модель поддерживает нативный вызов функций, что позволяет интегрироваться с внешними инструментами и API. Вызовы могут выполняться параллельно или последовательно.
- *Генерации кода* — модель отлично работает с генерацией Python, Java, TypeScript и C++.

### Пример RAG с использованием Mistral Large 3 

В этом примере мы используем Mistral Large 3 для реализации шаблона RAG на текстовом документе. Вопрос задан на корейском языке и касается занятий автора до поступления в колледж. 

Он использует модель Cohere Embed v4 (`embed-v-4-0`) для создания эмбеддингов текстового документа, а также вопроса. В этом примере в качестве векторного хранилища используется пакет Python faiss. 

В примерах вызываются модели Microsoft Foundry Models с помощью пакета Python `openai` (`pip install openai`) через совместимую с OpenAI конечную точку `/openai/v1/` ресурса Foundry. 

В подсказке, отправляемой в модель Mistral, включены и вопросы, и извлечённые блоки текста, похожие на вопрос. Модель затем возвращает ответ на естественном языке.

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
Mistral Small — это ещё одна модель из семейства Mistral в категории премиум/корпоративных моделей. Как следует из названия, это небольшая языковая модель (Small Language Model, SLM). Преимущества использования Mistral Small заключаются в том, что она:
- Позволяет экономить средства по сравнению с большими моделями, такими как Mistral Large и NeMo — цена снижена на 80%
- Обеспечивает низкую задержку — быстрее отвечает, чем большие модели Mistral
- Гибкая — может быть развернута в разных средах с меньшими ограничениями по ресурсам


Mistral Small отлично подходит для:
- Текстовых задач, таких как суммирование, анализ тональности и перевод
- Приложений с частыми запросами благодаря своей экономичности
- Задач с кодом, требующих низкой задержки, например, обзора и предложений по коду

> **Примечание:** Исходная модель `Mistral-small` снята с эксплуатации в Microsoft Foundry. В примерах используется `mistral-small-2503` (Mistral Small 3.1). Со временем модели снимаются с эксплуатации, поэтому проверьте [график снятия моделей Foundry с эксплуатации](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) и используйте самую новую доступную в каталоге Foundry модель Mistral Small, если эта модель уже снята с эксплуатации.

## Сравнение Mistral Small и Mistral Large

Чтобы показать разницу в задержке между Mistral Small и Large, выполните приведённые ниже ячейки.

Вы увидите разницу во времени отклика в пределах от 3 до 5 секунд. Также обратите внимание на длину и стиль ответов на одинаковый запрос.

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

Mistral NeMo — это открытая модель, выпущенная по лицензии Apache 2.0. 

Она рассматривается как обновление ранее выпущенной открытой модели Mistral 7B.

Некоторые другие особенности модели NeMo:

- *Более эффективная токенизация:* эта модель использует токенизатор Tekken вместо более распространённого tiktoken. Это обеспечивает лучшую производительность на большем количестве языков и с кодом.

- *Файнтьюнинг:* базовая модель доступна для дообучения. Это обеспечивает большую гибкость для случаев, когда требуется тонкая настройка.

- *Нативный вызов функций* — как и Mistral Large, эта модель обучена работе с вызовом функций. Это делает её уникальной, будучи одной из первых открытых моделей с такой функциональностью.


### Сравнение токенизаторов

В этом примере мы рассмотрим, как Mistral NeMo обрабатывает токенизацию по сравнению с Mistral Large.

В обоих примерах используется один и тот же запрос. В Mistral NeMo был представлен токенизатор Tekken, которому требуется меньше токенов, чем более старому токенизатору SentencePiece, использовавшемуся в предыдущих версиях Mistral Large. Теперь в Mistral Large 3 также используется Tekken, поэтому оба примера должны возвращать одинаковое количество токенов. 

> **Примечание:** Mistral NeMo больше не представлен в каталоге моделей Microsoft Foundry. Приведённые ниже примеры работы токенизатора выполняются локально с помощью пакета `mistral-common`, который загружает файл токенизатора каждой модели с Hugging Face, поэтому для них не требуется развертывание модели или ключ API.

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

## Обучение не заканчивается, продолжайте путь

После завершения этого урока ознакомьтесь с нашей [коллекцией по обучению генеративному ИИ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), чтобы продолжать повышать свои знания в области генеративного ИИ!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->