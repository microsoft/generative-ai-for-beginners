# Работа с моделите Mistral

## Въведение

Този урок ще разгледа:
- Изследване на различните модели Mistral
- Разбиране на случаите и сценариите на използване за всеки модел
- Разглеждане на примери с код, които показват уникалните функции на всеки модел.

## Моделите Mistral

В този урок ще разгледаме 3 различни модела Mistral:
**Mistral Large**, **Mistral Small** и **Mistral Nemo**.

Mistral Large и Mistral Small са налични в [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) и се таксуват според използването в абонамента ви за Azure. Mistral NeMo вече не се предлага в Foundry, така че този урок използва само неговия токенизатор, който работи локално без нужда от API повикване.

> **Забележка:** GitHub Models беше премахнат в края на юли 2026, затова този урок използва Microsoft Foundry Models. Повече информация за използването на [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) за прототипиране с AI модели може да намерите тук.


## Mistral Large 3
Mistral Large 3 в момента е водещият модел от Mistral и е предназначен за корпоративна употреба. В Microsoft Foundry е наличен с моделния идентификатор `Mistral-Large-3`.

> **Забележка:** По-ранни версии на този урок използваха Mistral Large 2 (`Mistral-large-2407`). Този модел и неговият наследник `Mistral-large-2411` са вече извадени от Microsoft Foundry, затова примерите сега използват Mistral Large 3.

В сравнение с по-ранните версии на Mistral Large, моделът предлага
- По-голям контекстов прозорец – до 256k токена
- Отворени тежести под лиценза Apache 2.0, използващи архитектура Sparse Mixture-of-Experts (MoE)
- Силна многоезична производителност – включва езици: английски, френски, немски, испански, италиански, португалски, нидерландски, руски, китайски, японски, корейски, арабски и хинди.

С тези функции, Mistral Large превъзхожда в
- *Генериране с възстановяване на информация (RAG)* – поради по-големия контекстов прозорец
- *Извикване на функции* – този модел има вградена функционалност за извикване на функции, която позволява интеграция с външни инструменти и API-та. Тези извиквания могат да се изпълняват паралелно или едно след друго в последователен ред.
- *Генериране на код* – моделът е отличен в генериране на Python, Java, TypeScript и C++ код.

### Пример за RAG с използване на Mistral Large 3

В този пример използваме Mistral Large 3, за да изпълним RAG модел върху текстов документ. Въпросът е написан на корейски и пита за дейностите на автора преди университета.

Използва се моделът Cohere Embed v4 (`embed-v-4-0`) за създаване на вграждания на текстовия документ, както и на въпроса. За този пример се използва Python пакетът faiss като векторно хранилище.

Примерите извикват Microsoft Foundry Models с Python пакета `openai` (`pip install openai`) чрез OpenAI-съвместимия `/openai/v1/` крайна точка на ресурса Foundry.

Подаденият към модела Mistral промпт включва както въпросите, така и извлечените текстови части, които са подобни на въпроса. След това моделът генерира отговор на естествен език.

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
Mistral Small е друг модел от семейството на Mistral в категорията премиум/корпоративни. Както подсказва името, този модел е малък езиков модел (SLM). Предимствата на използването на Mistral Small са:
- Спестяване на разходи в сравнение с големите езикови модели като Mistral Large и NeMo – намаление на цената с 80%
- Ниско закъснение – по-бърз отговор в сравнение с езиковите модели на Mistral
- Гъвкав – може да бъде внедрен в различни среди с по-малко ограничения по отношение на необходимите ресурси.


Mistral Small е подходящ за:
- Задачи, базирани на текст като обобщение, анализ на настроения и превод.
- Приложения с чести заявки заради ефективната цена
- Задачи с ниско закъснение, като преглед и предложения за код

> **Забележка:** Оригиналният модел `Mistral-small` беше премахнат от Microsoft Foundry. Примерите използват `mistral-small-2503` (Mistral Small 3.1). Моделите се премахват с времето, затова проверявайте [графика за спиране на модели в Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) и използвайте най-новия Mistral Small, наличен във вашия каталог Foundry, ако този е спрян.

## Сравнение между Mistral Small и Mistral Large

За да видите разлики в латентността между Mistral Small и Large, изпълнете следващите клетки.

Трябва да видите разлика във времето за отговор от 3-5 секунди. Също така обърнете внимание на дължината и стила на отговорите при еднакъв промпт.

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

Mistral NeMo е отворен модел, пуснат под лиценза Apache 2.0.

Той се разглежда като ъпгрейд на по-ранния отворен LLM модел на Mistral, Mistral 7B.

Някои други характеристики на модела NeMo са:

- *По-ефективна токенизация:* Този модел използва токенизатора Tekken вместо по-често използвания tiktoken. Това позволява по-добра производителност при повече езици и кодове.

- *Финетюнинг:* Базовият модел е достъпен за финетюнинг. Това осигурява повече гъвкавост за случаи на използване, където може да е необходим завършващ тренинг.

- *Вградени извиквания на функции* – Подобно на Mistral Large, този модел е обучен за извикване на функции. Това го прави уникален като един от първите отворени модели с такава възможност.


### Сравнение на токенизаторите

В този пример ще разгледаме как Mistral NeMo обработва токенизацията в сравнение с Mistral Large.

И двата примера приемат един и същ промпт. Mistral NeMo въведе токенизатора Tekken, който изисква по-малко токени в сравнение с по-стария SentencePiece токенизатор, използван от по-ранните версии на Mistral Large. Mistral Large 3 сега също използва Tekken, така че трябва да видите и двата примера да връщат същия брой токени.

> **Забележка:** Mistral NeMo вече не се предлага в каталога модели на Microsoft Foundry. Примерите за токенизатори по-долу работят локално с пакета `mistral-common`, който изтегля токенизаторния файл на всеки модел от Hugging Face, така че не е необходима разполагане на модел или API ключ.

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

## Ученето не спира тук, продължете пътуването

След като завършите този урок, разгледайте нашата [колекция за генеративно AI обучение](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), за да продължите да развивате знанията си в Генеративния AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->