# Создание приложений с моделями Mistral 

## Введение 

В этом уроке мы рассмотрим: 
- различия между моделями Mistral 
- варианты использования и сценарии для каждой модели 
- примеры кода, демонстрирующие уникальные возможности каждой модели. 

## Модели Mistral 

В этом уроке мы рассмотрим три разные модели Mistral: 
**Mistral Large**, **Mistral Small** и **Mistral Nemo**. 

Приведённые ниже упражнения с размещёнными моделями Mistral необходимо обновить с учётом жизненного цикла, прежде чем их можно будет использовать в течение шестимесячного периода проверки. По состоянию на **11 декабря 2026 года**, `Mistral-Large-3` имеет статус предварительной версии, и опубликованная дата вывода из эксплуатации отсутствует, а `mistral-small-2503` уже устарела и будет выведена из эксплуатации **15 февраля 2027 года**. Перед развертыванием ознакомьтесь с [обзором жизненного цикла у поставщика](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) .

Варианты моделей для генерации остаются без изменений, пока не будет проверена совместимая замена Mistral. Предлагаемая замена Small `mistralai-mistral-small-4-119b-2603`, использует управляемые вычислительные ресурсы. В [руководстве по управляемым вычислительным ресурсам](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) описан такой же `/openai/v1/` формат запроса, но вместо идентификатора модели из каталога нужно использовать **имя развертывания**, . Однако совпадение формата API не подтверждает поведение этой конкретной модели при выборке или её доступность до **11 июня 2027 года**.

Чтобы разблокировать упражнение с размещённой моделью, сопровождающему нужно утвердить модель Mistral/и шаблон среды выполнения, квоту на ускорители для управляемых вычислительных ресурсов, бюджет на вывод и подтверждение жизненного цикла для этого варианта размещения. Управляемые вычислительные ресурсы тарифицируются по выделенным ускорителям, а ответственность за фильтрацию содержимого при их использовании отличается от текущего предложения с размещённой моделью; не выделяйте ресурсы только ради того, чтобы заработало старое имя модели. `mistral-large-4-latest` также имеет статус предварительной версии согласно проверенному графику, поэтому это не документированная альтернатива на шесть месяцев. Упражнения с локальным токенизатором NeMo/Large — отдельная задача: вывод предложения с размещённой моделью из эксплуатации не затрагивает загруженные файлы токенизатора.

В каталоге Foundry Local есть `mistral-nemo-12b-instruct`. 11 декабря 2026 года
мы загрузили её вариант для CPU `mistral-nemo-12b-instruct-generic-cpu:1` (размером около
7 ГБ)и протестировали его с Foundry Local CLI 0.14.0 и пакетом среды выполнения 2.4.1. Модель
ответила на короткий запрос и перевела фразу на испанский. Запрос, в котором модели
предлагался инструмент-функция, завершился ошибкой сервера, поэтому в этом выпуске не следует полагаться на
вызов инструментов в локальном режиме с этим вариантом. Эти краткие проверки не
подтверждают сопоставимость Large и/Small или работоспособность всего упражнения по поиску. В
[таблице совместимости локальных моделей](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
ограничения по возможностям и жизненному циклу рассматриваются отдельно.

> **Примечание:** GitHub Models был выведен из эксплуатации в конце июля 2026 года, поэтому в этом уроке используются Microsoft Foundry Models. Подробнее о создании прототипов с помощью моделей ИИ в [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) . 


## Mistral Large 3
Mistral Large 3 — флагманская модель Mistral, предназначенная для корпоративного использования. В Microsoft Foundry она доступна с идентификатором модели `Mistral-Large-3`.

> **Примечание:** В предыдущих версиях этого урока использовалась Mistral Large 2 (`Mistral-large-2407`). Эта модель и её преемница `Mistral-large-2411` больше не доступны в Microsoft Foundry, поэтому теперь в примерах используется Mistral Large 3.

По сравнению с предыдущими версиями Mistral Large эта модель предлагает
-  увеличенное контекстное окно — до 256 тыс. токенов
-  открытые веса по лицензии Apache 2.0 и разреженную архитектуру «смеси экспертов» (MoE) «смесь экспертов»
-  высокую многоязычную производительность — поддерживаются английский, французский, немецкий, испанский, итальянский, португальский, нидерландский, русский, китайский, японский, корейский, арабский и хинди.

Благодаря этим возможностям Mistral Large отлично подходит для 
- *генерации с дополненной выборкой (RAG)* благодаря увеличенному контекстному окну
- *вызова функций* — модель поддерживает встроенный вызов функций, что позволяет интегрировать её с внешними инструментами и API. Такие вызовы можно выполнять параллельно или последовательно, один за другим. 
- *генерации кода* — модель отлично справляется с генерацией кода на Python, Java, TypeScript и C++. 

### Пример RAG с использованием Mistral Large 3 

В этом примере мы используем Mistral Large 3 для реализации шаблона RAG на основе текстового документа. Вопрос задан на корейском языке и касается занятий автора до поступления в колледж. 

Для создания векторных представлений документа и вопроса используется `text-embedding-3-small` (версия Azure `1`) . Векторное представление **— это** список чисел, отражающих смысл текста; FAISS ищет в таких списках похожие фрагменты. Это заменяет размещённое предложение Cohere `embed-v-4-0` , которое будет выведено из эксплуатации **1 июня 2027 года**, , не меняя упражнения по генерации с помощью Mistral.

Разверните модель векторных представлений в том же ресурсе Foundry и задайте `AZURE_INFERENCE_EMBEDDINGS_MODEL` в качестве её имени развертывания. Повторно выполните всю ячейку поиска, чтобы заново создать **все** векторы документа и запроса и перестроить индекс. Даже если две модели создают одинаковое количество значений, их векторы не взаимозаменяемы. Это изменение модели векторных представлений не устраняет препятствие, связанное с жизненным циклом модели генерации Mistral.

В примерах для вызова Microsoft Foundry Models используется `openai` пакет Python (`pip install openai`) через совместимую с OpenAI конечную точку ресурса Foundry `/openai/v1/` . 

Запрос, отправляемый модели Mistral, содержит вопросы и найденные фрагменты, похожие на вопрос. Затем модель формирует ответ на естественном языке. 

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
Mistral Small — ещё одна модель из семейства Mistral, относящаяся к премиальной категории/для корпоративного использования. Как следует из названия, это малая языковая модель (SLM). Преимущества Mistral Small: 
- экономия средств по сравнению с большими языковыми моделями Mistral, такими как Mistral Large и NeMo: цена ниже на 80%
- низкая задержка — ответы приходят быстрее, чем у больших языковых моделей Mistral
- гибкость — модель можно развертывать в разных средах с менее строгими требованиями к ресурсам. 


Mistral Small отлично подходит для: 
- текстовых задач, таких как суммаризация, анализ тональности и перевод; 
- приложений с частыми запросами благодаря низкой стоимости; 
- задач с кодом, где важна низкая задержка, например проверки и предложения по улучшению кода. 

> **Препятствие, связанное с жизненным циклом:** `mistral-small-2503` была признана устаревшей **9 октября 2026 года** и будет выведена из эксплуатации **15 февраля 2027 года**. Не начинайте новое развертывание для этого упражнения. Ознакомьтесь с [графиком вывода моделей Foundry из эксплуатации](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst); замена должна соответствовать цели этого сравнения моделей Mistral, а её контракт API должен быть проверен.

## Сравнение Mistral Small и Mistral Large 

Чтобы сравнить задержку Mistral Small и Large, выполните приведённые ниже ячейки. 

Разница во времени ответа должна составить 3–5 секунд. Также сравните длину и стиль ответов на один и тот же запрос.  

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

Mistral NeMo — открытая модель, выпущенная по лицензии Apache 2.0. 

Её считают улучшенной версией предыдущей открытой большой языковой модели Mistral — Mistral 7B. 

Другие особенности модели NeMo: 

- *более эффективная токенизация:* В этой модели используется токенизатор Tekken вместо более распространённого tiktoken. Благодаря этому повышается производительность при работе с большим количеством языков и кодом. 

- *дообучение:* Базовую модель можно дообучать. Это даёт больше гибкости в сценариях, где может потребоваться дообучение. 

- *вызов функций:* Mistral обучила NeMo вызывать функции, то есть модель может попросить ваш код запустить инструмент. Среда выполнения тоже должна поддерживать вызовы инструментов. В ходе этой проверки Foundry Local отклонил запрос на вызов инструмента для варианта NeMo для CPU, поэтому сначала протестируйте собственную конфигурацию.


### Сравнение токенизаторов 

В этом примере мы рассмотрим, как Mistral NeMo обрабатывает токенизацию по сравнению с Mistral Large. 

В обоих примерах используется один и тот же запрос. В Mistral NeMo появился токенизатор Tekken, которому требуется меньше токенов, чем более старому токенизатору SentencePiece, использовавшемуся в предыдущих версиях Mistral Large. Теперь в Mistral Large 3 тоже используется Tekken, поэтому оба примера должны возвращать одинаковое количество токенов. 

> **Примечание:** Mistral NeMo больше не предлагается в каталоге моделей Microsoft Foundry. Приведённые ниже примеры работы с токенизаторами выполняются локально с помощью `mistral-common` пакета, который загружает файл токенизатора каждой модели из Hugging Face, поэтому для них не нужны развертывание модели или ключ API.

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

## Обучение продолжается — двигайтесь дальше

Закончив этот урок, ознакомьтесь с нашей [подборкой материалов по генеративному ИИ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) , чтобы продолжить углублять знания о генеративном ИИ!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->