# Изградња помоћу модела Mistral 

## Увод 

У овој лекцији обрадићемо: 
- истраживање различитих модела Mistral 
- разумевање случајева употребе и сценарија за сваки модел 
- истраживање примера кода који приказују јединствене функције сваког модела. 

## Модели Mistral 

У овој лекцији истражићемо 3 различита модела Mistral: 
**Mistral Large**, **Mistral Small** и **Mistral Nemo**. 

За вежбе са хостованим моделима Mistral у наставку потребно је ажурирати животни циклус пре него што буду могле да се користе током шестомесечног периода прегледа. Према провери обављеној **11. децембра 2026.**, `Mistral-Large-3` је у статусу прегледне верзије без објављеног датума повлачења, а `mistral-small-2503` је већ застарео и биће повучен **15. фебруара 2027.**. Погледајте [преглед животног циклуса добављача](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) пре примене.

Избори генеративних модела остају непромењени док се не потврди компатибилна замена Mistral. Предложена замена Small `mistralai-mistral-small-4-119b-2603`, користи управљано рачунарство. Водич за [управљано рачунарство](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) описује исти `/openai/v1/` облик захтева, али захтеви морају да користе **назив примене**, а не ИД модела из каталога. Тај заједнички облик API-ја не потврђује понашање при узорковању нити подршку овог конкретног модела до **11. јуна 2027.**.

Да би се омогућило коришћење хостоване вежбе, одржавалац мора да обезбеди одобрени модел Mistral/верзију и шаблон окружења за извршавање, квоту за акцелераторе у управљаном рачунарству, буџет за инференцију и доказе о животном циклусу за тај начин хостовања. Управљано рачунарство наплаћује додељене акцелераторе и подразумева другачију одговорност за филтрирање садржаја од тренутне хостоване понуде; немојте га обезбеђивати само да бисте омогућили рад са старим називом модела. `mistral-large-4-latest` је такође у статусу прегледне верзије према провереном распореду, па није документована алтернатива за шест месеци. Локалне вежбе са NeMo/Large токенизатором су засебне: повлачење хостоване понуде не значи и повлачење преузетих датотека токенизатора.

Каталог услуге Foundry Local обухвата `mistral-nemo-12b-instruct`. Дана 11. децембра 2026.
преузели смо његову CPU варијанту `mistral-nemo-12b-instruct-generic-cpu:1` (око
7 GB), па је тестирали помоћу Foundry Local CLI 0.14.0 и пакета окружења за извршавање 2.4.1. Одговорио је на кратак упит и превео фразу на шпански. Захтев који је
понудио моделу алатку за функције
није успео и вратио је грешку сервера, па се у тој верзији немојте ослањати на
локално позивање алатки са овом варијантом. Ове кратке провере не
потврђују поређење модела Large/Small нити комплетну вежбу за проналажење информација. У
[матрици локалне компатибилности](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
ова ограничења могућности и животног циклуса приказана су одвојено.

> **Напомена:** GitHub Models је повучен крајем јула 2026, па се у овој лекцији користи Microsoft Foundry Models. Више детаља о прототипирању помоћу модела вештачке интелигенције потражите у [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) . 


## Mistral Large 3
Mistral Large 3 је тренутно водећи модел компаније Mistral и осмишљен је за употребу у предузећима. У услузи Microsoft Foundry доступан је под ИД-ом модела `Mistral-Large-3`.

> **Напомена:** У ранијим верзијама ове лекције коришћен је Mistral Large 2 (`Mistral-large-2407`). Тај модел и његов наследник `Mistral-large-2411` повучени су из услуге Microsoft Foundry, па се у примерима сада користи Mistral Large 3.

У поређењу са ранијим верзијама модела Mistral Large, овај модел нуди
-  већи контекстни прозор — до 256k токена
-  отворене тежине под лиценцом Apache 2.0, уз ретку архитектуру Mixture-of-Experts (MoE) архитектуру
-  високе вишејезичке перформансе — подржани су енглески, француски, немачки, шпански, италијански, португалски, холандски, руски, кинески, јапански, корејски, арапски и хинди.

Захваљујући овим функцијама, Mistral Large се истиче у 
- *генерацији проширеној проналажењем (RAG)* — захваљујући већем контекстном прозору
- *позивању функција* — овај модел има изворну подршку за позивање функција, што омогућава интеграцију са спољним алаткама и API-јима. Ови позиви могу да се обављају паралелно или један за другим, редом. 
- *генерисању кода* — овај модел се истиче у генерисању кода на језицима Python, Java, TypeScript и C++. 

### RAG пример помоћу модела Mistral Large 3 

У овом примеру користимо Mistral Large 3 за примену RAG обрасца над текстуалним документом. Питање је написано на корејском и односи се на активности аутора пре факултета. 

Користи `text-embedding-3-small` (верзију за Azure `1`) за генерисање угнежђивања документа и питања. Угнежђивање **је** листа бројева који представљају значење текста; FAISS претражује те листе како би пронашао сличне одломке. Тиме се замењује хостована понуда компаније Cohere `embed-v-4-0` која се повлачи **1. јуна 2027.**, без измене вежбе за генерисање помоћу модела Mistral.

Примените модел за угнежђивање у истом ресурсу Foundry и поставите `AZURE_INFERENCE_EMBEDDINGS_MODEL` на назив његове примене. Поново покрените целу ћелију за проналажење како бисте поново генерисали **све** векторе документа и упита и поново изградили индекс. Чак и када два модела генеришу исти број вредности, њихови вектори нису међусобно заменљиви. Ова измена угнежђивања не решава препреку у животном циклусу генеративног модела Mistral.

Примери позивају Microsoft Foundry Models помоћу `openai` Python пакета (`pip install openai`) преко крајње тачке компатибилне са OpenAI-јем унутар ресурса Foundry `/openai/v1/` . 

Упит послат моделу Mistral садржи и питања и пронађене одломке који су слични питању. Модел затим генерише одговор на природном језику. 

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
Mistral Small је још један модел из породице Mistral, у оквиру премиум категорије/за предузећа. Као што и назив говори, реч је о малом језичком моделу (SLM). Предности коришћења модела Mistral Small су: 
- нижа цена у поређењу са великим језичким моделима Mistral, као што су Mistral Large и NeMo — цена је нижа за 80%
- мало кашњење — одговор је бржи него код великих језичких модела Mistral
- флексибилност — може да се примени у различитим окружењима уз мање ограничења у погледу потребних ресурса. 


Mistral Small је одличан за: 
- текстуалне задатке као што су сажимање, анализа сентимента и превођење. 
- апликације са честим захтевима, захваљујући исплативости 
- задатке са кодом где је важно мало кашњење, као што су прегледи и предлози кода 

> **Препрека у животном циклусу:** `mistral-small-2503` је проглашен застарелим **9. октобра 2026.** и повлачи се **15. фебруара 2027.**. Немојте покретати нову примену за ову вежбу. Проверите [распоред повлачења модела у Foundry-ју](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst); замена мора да задржи циљ ове лекције у вези са моделима Mistral и да има проверен API уговор.

## Поређење модела Mistral Small и Mistral Large 

Да бисте видели разлике у кашњењу између модела Mistral Small и Large, покрените ћелије у наставку. 

Требало би да уочите разлику у времену одговора од 3–5 секунди. Обратите пажњу и на дужину и стил одговора за исти упит.  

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

Сматра се унапређењем ранијег отвореног великог језичког модела компаније Mistral, Mistral 7B. 

Неке друге функције модела NeMo су: 

- *ефикаснија токенизација:* Овај модел користи токенизатор Tekken уместо чешће коришћеног токенизатора tiktoken. То омогућава боље перформансе на више језика и са кодом. 

- *фино подешавање:* Основни модел је доступан за фино подешавање. То омогућава већу флексибилност у случајевима употребе који могу захтевати фино подешавање. 

- *позивање функција:* Компанија Mistral обучила је NeMo за позивање функција, што значи да модел може да затражи од вашег кода да покрене алатку. И ваше окружење за извршавање мора да подржава позиве алатки. Током овог прегледа, Foundry Local је одбио захтев за алатку функције за NeMo CPU варијанту, па прво тестирајте сопствено подешавање.


### Поређење токенизатора 

У овом примеру ћемо погледати како Mistral NeMo обрађује токенизацију у поређењу са моделом Mistral Large. 

Оба примера користе исти упит. Mistral NeMo је увео токенизатор Tekken, коме је потребно мање токена од старијег токенизатора SentencePiece који су користиле раније верзије модела Mistral Large. Mistral Large 3 сада такође користи Tekken, па би оба примера требало да врате исти број токена. 

> **Напомена:** Mistral NeMo више није доступан у каталогу модела Microsoft Foundry. Примери токенизатора у наставку покрећу се локално помоћу `mistral-common` пакета који преузима датотеку токенизатора сваког модела са Hugging Face-а, тако да им нису потребни ни примена модела ни API кључ.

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

## Учење се овде не завршава — наставите путовање

Када завршите ову лекцију, погледајте нашу [колекцију за учење генеративне вештачке интелигенције](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) и наставите да унапређујете своје знање о генеративној вештачкој интелигенцији!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->