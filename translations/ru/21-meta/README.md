# Создание приложений с моделями семейства Meta 

## Введение 

В этом уроке рассматриваются: 

- Две основные модели семейства Meta — Llama 3.1 и Llama 3.2, а также доступные на данный момент альтернативы, используемые в примерах кода (Llama 3.3 и Llama 4) 
- Варианты применения и сценарии использования каждой модели 
- Примеры кода, демонстрирующие уникальные возможности каждой модели 


## Семейство моделей Meta 

В этом уроке мы рассмотрим две модели семейства Meta, или «стада Llama»: Llama 3.1 и Llama 3.2. В существующих примерах кода используются размещённые предложения Llama 3.3 и Llama 4, но они остаются заблокированными на период обучения в шесть месяцев, описанный ниже.

Эти модели представлены в разных вариантах и доступны в [каталоге моделей Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Примечание:** Поддержка GitHub Models была прекращена в конце июля 2026 года. Подробнее о том, как использовать [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) для прототипирования с помощью моделей ИИ.

> **Блокировка из-за жизненного цикла (проверено 11 декабря 2026 года):** Размещённые `Llama-3.3-70B-Instruct` и `Llama-4-Scout-17B-16E-Instruct` предложения, используемые ниже, прекратят поддержку **3 февраля 2027 года**, до **11 июня 2027 года** установленной даты. Доступные варианты генерации остаются без изменений, поскольку совместимая замена Meta с необходимым сроком поддержки не была подтверждена. См. раздел [проверка жизненного цикла поставщика](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). Это не означает прекращение поддержки загружаемых весов Llama и не значит, что другой издатель является равноценной заменой для этого урока о Meta.

Чтобы разблокировать размещённую практическую работу, сопровождающему необходимо выбрать вариант размещения того же издателя с документированным жизненным циклом: одобренное развертывание на управляемых вычислительных ресурсах или отдельно поддерживаемую локальную среду выполнения. Прежде чем менять код, проверьте лицензию Llama, требования к ускорителю или локальному оборудованию, стоимость, а также используемые ниже возможности вызова инструментов и обработки изображений. В проверенном расписании для этих размещённых предложений не указана замена; не переключайтесь на другого издателя и не считайте, что загрузка весов подтверждает работоспособность размещённой практической работы.

Ни одна запись Meta/Llama не была найдена в каталоге Foundry Local, проверенном для этой
проверки. Замена Foundry Local или работающая локальная практическая работа с инструментами/и зрением не заявляется.
См. [матрицу локальной совместимости](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

Варианты моделей (в первоначальном варианте этого урока): 
- Llama 3.1 — 70B Instruct (поддержка прекращена) 
- Llama 3.1 — 405B Instruct (поддержка прекращена) 
- Llama 3.2 — 11B Vision Instruct (поддержка прекращена) 
- Llama 3.2 — 90B Vision Instruct (поддержка прекращена) 

Доступные сейчас альтернативы, используемые в примерах кода: 
- Llama 3.3 — 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout — 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Примечание. Варианты Llama 3, рассмотренные выше, сохранены для исторического контекста и больше не доступны в Microsoft Foundry Models.*

## Llama 3.1 

Модель Llama 3.1 с 405 миллиардами параметров относится к категории моделей LLM с открытым исходным кодом. 

Эта модель представляет собой усовершенствованную версию предыдущего выпуска Llama 3 и предлагает: 

- Увеличенное контекстное окно — 128 тыс. токенов вместо 8 тыс. 
- Большее максимальное количество выходных токенов — 4096 вместо 2048 
- Улучшенную поддержку нескольких языков благодаря увеличению количества обучающих токенов 

Благодаря этому Llama 3.1 может справляться с более сложными сценариями использования при создании приложений генеративного ИИ, в том числе: 
- Встроенный вызов функций — возможность вызывать внешние инструменты и функции за пределами рабочего процесса LLM
- Улучшенную работу RAG благодаря увеличенному контекстному окну 
- Генерацию синтетических данных — возможность создавать качественные данные для таких задач, как тонкая настройка 

### Встроенный вызов функций 

Llama 3.1 была дообучена, чтобы эффективнее вызывать функции и инструменты. В ней также есть два встроенных инструмента, которые модель может определить как необходимые на основе запроса пользователя. Это: 

- **Brave Search** — можно использовать для получения актуальной информации, например о погоде, выполняя поиск в интернете 
- **Wolfram Alpha** — можно использовать для более сложных математических вычислений, поэтому писать собственные функции не требуется. 

Вы также можете создавать собственные инструменты, которые сможет вызывать LLM. 

В приведённом ниже примере кода: 

- Определяются доступные инструменты (brave_search, wolfram_alpha) в системном запросе. 
- Отправьте запрос пользователя с вопросом о погоде в определённом городе. 
- LLM ответит вызовом инструмента Brave Search, который будет выглядеть следующим образом `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Примечание. В этом примере выполняется только вызов инструмента. Чтобы получить результаты, создайте бесплатную учётную запись на странице API Brave и определите саму функцию.

```python 
import os
from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
# Meta-Llama-3.1-405B-Instruct was retired from Microsoft Foundry on 2026-06-13 with no replacement listed;
# using Llama-3.3-70B-Instruct, a currently available alternative, instead
model_name = "Llama-3.3-70B-Instruct"

# The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
# which serves OpenAI models as well as models like Llama, Mistral, and Phi.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)


tool_prompt=f"""
<|begin_of_text|><|start_header_id|>system<|end_header_id|>

Environment: ipython
Tools: brave_search, wolfram_alpha
Cutting Knowledge Date: December 2023
Today Date: 23 July 2024

You are a helpful assistant<|eot_id|>
"""

messages = [
    {"role": "system", "content": tool_prompt},
    {"role": "user", "content": "What is the weather in Stockholm?"},

]

response = client.chat.completions.create(messages=messages, model=model_name)

print(response.choices[0].message.content)
```

## Llama 3.2 

Несмотря на то что Llama 3.1 — это LLM, одно из её ограничений — отсутствие мультимодальности, то есть невозможность использовать разные типы входных данных, например изображения, в качестве запросов и формировать ответы. Эта возможность — одна из основных особенностей Llama 3.2. К ним также относятся: 

- Мультимодальность — возможность анализировать запросы, содержащие текст и изображения 
- Варианты моделей малого и среднего размера (11B и 90B) — это обеспечивает гибкие варианты развертывания, 
- Текстовые варианты (1B и 3B) — это позволяет развертывать модель на периферийных / мобильных устройствах и обеспечивает низкую задержку 

Поддержка мультимодальности — важный шаг в развитии моделей с открытым исходным кодом. В примере кода ниже для анализа изображения используются изображение и текстовый запрос. Поскольку поддержка Llama 3.2 90B Vision Instruct прекращена, в примере используется `Llama-4-Scout-17B-16E-Instruct`, доступная сейчас нативно мультимодальная альтернатива. 


### Поддержка мультимодальности (Концепция Llama 3.2; в примере используется `Llama-4-Scout-17B-16E-Instruct`)

```python 
import base64
import os
from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
# Llama-3.2-90B-Vision-Instruct was retired from Microsoft Foundry on 2026-06-13 with no replacement listed;
# using Llama-4-Scout-17B-16E-Instruct, a currently available natively multimodal alternative, instead
model_name = "Llama-4-Scout-17B-16E-Instruct"

# The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
# which serves OpenAI models as well as models like Llama, Mistral, and Phi.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)

# Images are sent as a base64-encoded data URL inside the user message
with open("sample.jpg", "rb") as image_file:
    image_data = base64.b64encode(image_file.read()).decode("utf-8")

response = client.chat.completions.create(
    messages=[
        {
            "role": "system",
            "content": "You are a helpful assistant that describes images in detail.",
        },
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "What's in this image?"},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{image_data}",
                        "detail": "low",
                    },
                },
            ],
        },
    ],
    model=model_name,
)

print(response.choices[0].message.content)
```

## На этом обучение не заканчивается — продолжайте свой путь

После завершения этого урока ознакомьтесь с нашей [подборкой материалов по обучению генеративному ИИ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) и продолжайте углублять свои знания в области генеративного ИИ!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->