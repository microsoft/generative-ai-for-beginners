# Работа с моделями семейства Meta 

## Введение 

В этом уроке рассмотрим: 

- Изучение двух основных моделей семейства Meta — Llama 3.1 и Llama 3.2, а также доступных в настоящее время альтернатив, используемых в примерах кода (Llama 3.3 и Llama 4) 
- Понимание вариантов использования и сценариев для каждой модели 
- Пример кода, демонстрирующий уникальные возможности каждой модели 


## Семейство моделей Meta 

В этом уроке мы рассмотрим две модели из семейства Meta, или «стада Llama», — Llama 3.1 и Llama 3.2. В примерах кода, которые можно запустить, используются Llama 3.3 и Llama 4 — альтернативные модели, доступные в настоящее время в каталоге Microsoft Foundry Models.

Эти модели доступны в разных вариантах в [каталоге моделей Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Примечание:** GitHub Models прекратил работу в конце июля 2026 года. Подробнее о том, как использовать [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) для создания прототипов с моделями ИИ.

> **Примечание:** Конкретные версии моделей, для которых изначально был написан этот урок (Llama 3.1 70B/405B Instruct, Llama 3.2 11B/90B Vision Instruct), с тех пор были удалены из каталога Microsoft Foundry Models. В приведённых ниже примерах кода используются `Llama-3.3-70B-Instruct` и `Llama-4-Scout-17B-16E-Instruct` — доступные сейчас альтернативы из каталога Microsoft Foundry Models, поэтому они по-прежнему работают.

Варианты моделей (в том виде, как изначально рассматривались в этом уроке): 
- Llama 3.1 - 70B Instruct (выведена из эксплуатации) 
- Llama 3.1 - 405B Instruct (выведена из эксплуатации) 
- Llama 3.2 - 11B Vision Instruct (выведена из эксплуатации) 
- Llama 3.2 - 90B Vision Instruct (выведена из эксплуатации) 

В настоящее время доступные альтернативы, используемые в примерах кода: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Примечание: варианты Llama 3, рассмотренные выше, приведены для исторической справки и больше недоступны в моделях Microsoft Foundry.*

## Llama 3.1 

При 405 миллиардах параметров Llama 3.1 относится к категории открытых LLM. 

Модель является улучшением по сравнению с предыдущей версией Llama 3, предлагая: 

- Большое окно контекста — 128k токенов вместо 8k токенов 
- Большое максимальное количество выходных токенов — 4096 вместо 2048 
- Улучшенная многоязычная поддержка — благодаря увеличению количества тренировочных токенов 

Это позволяет Llama 3.1 работать с более сложными сценариями при создании приложений GenAI, включая: 
- Вызов внешних функций — возможность вызывать внешние инструменты и функции за пределами рабочего процесса LLM
- Улучшенная производительность RAG — благодаря большему окну контекста 
- Генерация синтетических данных — возможность создавать эффективные данные для задач тонкой настройки 

### Вызов внешних функций 

Llama 3.1 была тонко настроена для более эффективного вызова функций или инструментов. В ней также есть два встроенных инструмента, которые модель может определить как необходимые для использования на основании запроса пользователя. Эти инструменты: 

- **Brave Search** — может использоваться для получения актуальной информации, например, о погоде, выполняя веб-поиск 
- **Wolfram Alpha** — может использоваться для более сложных математических вычислений, поэтому писать собственные функции не требуется. 

Вы также можете создавать свои собственные инструменты, которые LLM сможет вызывать. 

В примере кода ниже: 

- Определяем доступные инструменты (brave_search, wolfram_alpha) в системном запросе. 
- Отправляем запрос пользователя о погоде в определенном городе. 
- LLM ответит вызовом инструмента Brave Search, что будет выглядеть так `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Примечание: Этот пример только выполняет вызов инструмента, чтобы получить результаты, необходимо создать бесплатный аккаунт на странице Brave API и определить функцию.*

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

Несмотря на то, что Llama 3.1 является LLM, одним из её ограничений является отсутствие мультимодальности — то есть невозможность использовать разные типы входных данных, такие как изображения в качестве подсказок, и предоставлять ответы. Эта возможность является одной из основных особенностей Llama 3.2. К этим особенностям также относятся: 

- Мультимодальность — способность работать с текстовыми и графическими подсказками 
- Варианты малого и среднего размера (11B и 90B) — обеспечивают гибкие варианты развертывания, 
- Варианты только с текстом (1B и 3B) — позволяют развертывать модель на edge / мобильных устройствах с низкой задержкой 

Мультимодальная поддержка — большой шаг в мире моделей с открытым исходным кодом. Пример кода ниже принимает изображение и текстовый запрос, чтобы проанализировать изображение. Поскольку Llama 3.2 90B Vision Instruct больше недоступна, в примере используется `Llama-4-Scout-17B-16E-Instruct` — доступная сейчас изначально мультимодальная альтернатива. 


### Мультимодальная поддержка (концепция Llama 3.2; в примере используется `Llama-4-Scout-17B-16E-Instruct`)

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

## Обучение не заканчивается здесь, продолжайте развитие

После завершения этого урока ознакомьтесь с нашей [коллекцией обучения по Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), чтобы продолжать повышать свои знания в области генеративного ИИ!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->