# Работа с моделите Mistral 

## Въведение 

В този урок ще разгледаме: 
- Разглеждане на различните модели Mistral 
- Запознаване със случаите и сценариите на употреба за всеки модел 
- Разглеждане на примерен код, който показва уникалните характеристики на всеки модел. 

## Моделите Mistral 

В този урок ще разгледаме 3 различни модела Mistral: 
**Mistral Large**, **Mistral Small** и **Mistral Nemo**. 

Хостваните упражнения с Mistral по-долу се нуждаят от актуализация на жизнения цикъл, преди да могат да се използват през шестмесечния период на преглед. При проверката на **11 декември 2026 г.**, `Mistral-Large-3` е в предварителна версия без обявена дата за извеждане от употреба, а `mistral-small-2503` вече е остарял и ще бъде изведен от употреба на **15 февруари 2027 г.**. Вижте [прегледа на жизнения цикъл на доставчика](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) преди внедряване.

Изборът на генерационен модел остава непроменен, докато не бъде проверен съвместим заместител на Mistral. Предложеният заместител Small `mistralai-mistral-small-4-119b-2603`, използва управлявани изчислителни ресурси. В [ръководството за управлявани изчислителни ресурси](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) е документиран същият `/openai/v1/` формат на заявката, но заявките трябва да използват **име на внедряване**, вместо ИД на модела в каталога. Този общ формат на API не потвърждава поведението при семплиране или поддръжката на този конкретен модел до **11 юни 2027 г.**.

За да се отблокира хостваното упражнение, поддържащ екип трябва да одобри версия на модел Mistral/и шаблон за изпълнение, квота за ускорители в управляваната изчислителна среда, бюджет за изводи и доказателства за жизнения цикъл на този път за хостване. Управляваните изчислителни ресурси таксуват за заделените ускорители и имат различни отговорности за филтриране на съдържанието в сравнение с текущото хоствано предложение; не ги осигурявайте само за да накарате старото име на модела да работи. `mistral-large-4-latest` също е в предварителна версия според проверения график, така че не е документирана шестмесечна алтернатива. Локалните упражнения с токенизатора на NeMo/Large са отделни: извеждането от употреба на хоствано предложение не означава извеждане от употреба на изтеглените файлове на токенизатора.

Каталогът на Foundry Local включва `mistral-nemo-12b-instruct`. На 11 декември 2026 г.
изтеглихме неговия вариант за CPU, `mistral-nemo-12b-instruct-generic-cpu:1` (около
7 GB), и го тествахме с Foundry Local CLI 0.14.0 и пакет за изпълнение 2.4.1. Той
отговори на кратка заявка и преведе фраза на испански. Заявка, която
предлагаше на модела инструмент за функция, завърши със сървърна грешка, затова не разчитайте на
извикване на инструменти локално с този вариант в тази версия. Тези кратки проверки не
потвърждават сравнението между Large/и Small или цялото упражнение за извличане. В
[таблицата за съвместимост при локална работа](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
тези ограничения за възможностите и жизнения цикъл са разгледани отделно.

> **Забележка:** GitHub Models беше изведен от употреба в края на юли 2026 г., затова в този урок се използва Microsoft Foundry Models. Ето още подробности за използването на [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) за създаване на прототипи с модели на ИИ. 


## Mistral Large 3
Понастоящем Mistral Large 3 е водещият модел на Mistral и е предназначен за корпоративна употреба. В Microsoft Foundry той е достъпен с ИД на модела `Mistral-Large-3`.

> **Забележка:** В по-ранни версии на този урок се използваше Mistral Large 2 (`Mistral-large-2407`). Този модел и неговият наследник `Mistral-large-2411` са изведени от Microsoft Foundry, затова в примерите вече се използва Mistral Large 3.

В сравнение с по-ранните версии на Mistral Large, моделът предлага
-  По-голям контекстен прозорец — до 256k токена
-  Отворени тегла по лиценза Apache 2.0, с разредена архитектура Mixture-of-Experts (MoE) архитектура
-  Силни многоезични възможности — сред поддържаните езици са английски, френски, немски, испански, италиански, португалски, нидерландски, руски, китайски, японски, корейски, арабски и хинди.

Благодарение на тези характеристики Mistral Large се справя отлично със 
- *генериране с допълнено извличане (RAG)* — благодарение на по-големия контекстен прозорец
- *извикване на функции* — този модел поддържа вградено извикване на функции, което позволява интеграция с външни инструменти и API. Тези извиквания могат да се изпълняват паралелно или последователно, едно след друго. 
- *генериране на код* — този модел се справя отлично с генериране на Python, Java, TypeScript и C++. 

### Пример за RAG с Mistral Large 3 

В този пример използваме Mistral Large 3, за да приложим модел RAG към текстов документ. Въпросът е написан на корейски и пита за заниманията на автора преди постъпването му в колеж. 

Той използва `text-embedding-3-small` (версията за Azure `1`) за създаване на векторни представяния както на документа, така и на въпроса. Едно **векторно представяне** е списък от числа, представящи значението на текста; FAISS търси в тези списъци подобни откъси. Това заменя хостваното предложение на Cohere `embed-v-4-0` което се извежда от употреба **на 1 юни 2027 г.**, без промяна на упражнението за генериране с Mistral.

Внедрете модела за векторни представяния в същия ресурс на Foundry и задайте `AZURE_INFERENCE_EMBEDDINGS_MODEL` като негово име на внедряване. Изпълнете отново цялата клетка за извличане, за да генерирате отново **всички** векторни представяния на документите и заявките и да изградите отново индекса. Дори когато два модела генерират еднакъв брой стойности, техните вектори не са взаимозаменяеми. Тази промяна на модела за векторни представяния не решава блокиращия проблем с жизнения цикъл на генерационния модел Mistral.

Примерите извикват Microsoft Foundry Models с `openai` пакета за Python (`pip install openai`) чрез съвместимата с OpenAI `/openai/v1/` крайна точка на ресурса Foundry. 

Заявката, изпратена до модела Mistral, съдържа както въпросите, така и извлечените откъси, подобни на въпроса. След това моделът генерира отговор на естествен език. 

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
Mistral Small е друг модел от семейството модели Mistral в премиум/корпоративната категория. Както подсказва името, това е малък езиков модел (SLM). Предимствата на Mistral Small са: 
- По-ниска цена в сравнение с големите езикови модели на Mistral, като Mistral Large и NeMo — 80% по-ниска цена
- Ниска латентност — по-бърз отговор в сравнение с големите езикови модели на Mistral
- Гъвкавост — може да се внедрява в различни среди с по-малко ограничения по отношение на необходимите ресурси. 


Mistral Small е отличен за: 
- Текстови задачи като обобщаване, анализ на настроенията и превод. 
- Приложения с чести заявки благодарение на ниската цена 
- Задачи с код, изискващи ниска латентност, като преглед и предложения за код 

> **Блокиращ проблем с жизнения цикъл:** `mistral-small-2503` беше изведен от употреба на **9 октомври 2026 г.** и ще бъде окончателно изведен от употреба на **15 февруари 2027 г.**. Не започвайте ново внедряване за това упражнение. Проверете [графика за извеждане на модели от употреба в Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst); заместителят трябва да запази целта на това сравнение с Mistral и да има проверен договор за API.

## Сравнение между Mistral Small и Mistral Large 

За да видите разликите в латентността между Mistral Small и Large, изпълнете клетките по-долу. 

Трябва да забележите разлика във времето за отговор от 3 до 5 секунди. Обърнете внимание и на дължината и стила на отговорите при една и съща заявка.  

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

Mistral NeMo е отворен модел, публикуван по лиценза Apache 2.0. 

Смята се за подобрение спрямо по-ранния модел с отворен код на Mistral — Mistral 7B. 

Някои други характеристики на модела NeMo са: 

- *По-ефективна токенизация:* Този модел използва токенизатора Tekken вместо по-разпространения tiktoken. Това осигурява по-добра производителност при работа с повече езици и код. 

- *Допълнително обучение:* Базовият модел може да бъде допълнително обучаван. Това осигурява по-голяма гъвкавост за случаите на употреба, при които може да е необходимо допълнително обучение. 

- *Извикване на функции:* Mistral обучи NeMo за извикване на функции, което означава, че моделът може да поиска от кода ви да изпълни инструмент. Вашата среда за изпълнение също трябва да поддържа извиквания на инструменти. При този преглед Foundry Local отхвърли заявка за инструмент за функция с варианта NeMo за CPU, затова първо тествайте собствената си настройка.


### Сравнение на токенизаторите 

В този пример ще разгледаме как Mistral NeMo токенизира текст в сравнение с Mistral Large. 

И двата примера използват една и съща заявка. Mistral NeMo въведе токенизатора Tekken, който се нуждае от по-малко токени от по-стария токенизатор SentencePiece, използван в по-ранните версии на Mistral Large. Mistral Large 3 вече използва Tekken, така че и двата примера трябва да върнат един и същ брой токени. 

> **Забележка:** Mistral NeMo вече не се предлага в каталога на модели на Microsoft Foundry. Примерите с токенизатори по-долу се изпълняват локално с `mistral-common` пакета, който изтегля файла с токенизатора на всеки модел от Hugging Face, така че не е необходимо внедряване на модел или API ключ.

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

## Обучението продължава — продължете пътешествието си

След като завършите този урок, разгледайте нашата [колекция за обучение по генеративен ИИ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) и продължете да задълбочавате знанията си за генеративния ИИ!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->