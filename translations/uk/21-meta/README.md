# Побудова з моделями родини Meta 

## Вступ 

У цьому уроці буде розглянуто: 

- Ознайомлення з двома основними моделями родини Meta - Llama 3.1 та Llama 3.2, а також з поточними альтернативами, які використовуються в прикладах коду (Llama 3.3 та Llama 4) 
- Розуміння сценаріїв використання кожної моделі 
- Приклад коду, щоб продемонструвати унікальні особливості кожної моделі 


## Родина моделей Meta 

У цьому уроці ми ознайомимося з 2 моделями родини Meta або "стадом Ллама" - Llama 3.1 та Llama 3.2. Приклади коду, які можна виконати, використовують Llama 3.3 та Llama 4, які наразі доступні як альтернативи в каталозі Microsoft Foundry Models.

Ці моделі існують у різних варіантах і доступні в [каталозі Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Примітка:** GitHub Models був виведений з експлуатації наприкінці липня 2026 року. Більше деталей про використання [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) для прототипування з AI-моделями можна знайти тут.

> **Примітка:** Конкретні версії моделей, на яких спочатку базувався цей урок (Llama 3.1 70B/405B Instruct, Llama 3.2 11B/90B Vision Instruct), згодом були виведені з каталогу Microsoft Foundry Models. Нижченаведені приклади коду використовують `Llama-3.3-70B-Instruct` та `Llama-4-Scout-17B-16E-Instruct` як поточні альтернативи, які й досі працюють.

Варіанти моделей (як розглядалося спочатку в цьому уроці): 
- Llama 3.1 - 70B Instruct (знято з експлуатації) 
- Llama 3.1 - 405B Instruct (знято з експлуатації) 
- Llama 3.2 - 11B Vision Instruct (знято з експлуатації) 
- Llama 3.2 - 90B Vision Instruct (знято з експлуатації) 

Поточні альтернативи, що використовуються в прикладах коду: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Примітка: Вказані вище варіанти Llama 3 зберігаються лише для історичного контексту і більше не доступні в Microsoft Foundry Models.*

## Llama 3.1 

З 405 мільярдами параметрів, Llama 3.1 відноситься до категорії відкритих LLM. 

Модель є оновленням попередньої версії Llama 3, пропонуючи: 

- Більше контекстне вікно - 128 тис. токенів проти 8 тис. токенів 
- Більше максимальна кількість вихідних токенів - 4096 проти 2048 
- Краща підтримка багатомовності - за рахунок збільшення кількості токенів у тренуванні 

Це дозволяє Llama 3.1 виконувати більш складні завдання при створенні GenAI додатків, включно з: 
- Рідний виклик функцій - можливість викликати зовнішні інструменти та функції поза робочим процесом LLM
- Покращена продуктивність RAG - завдяки більшому контекстному вікну 
- Генерація синтетичних даних - можливість створювати ефективні дані для налаштування моделей 

### Рідний виклик функцій 

Llama 3.1 була додатково натренована для більш ефективного виконання викликів функцій або інструментів. Вона також має два вбудовані інструменти, які модель може ідентифікувати як необхідні для використання на основі запиту користувача. Ці інструменти: 

- **Brave Search** - може використовуватися для отримання актуальної інформації, наприклад погоди, шляхом веб-пошуку 
- **Wolfram Alpha** - підходить для складніших математичних обчислень, тож немає потреби писати власні функції. 

Ви також можете створити власні інструменти, які LLM зможе викликати. 

У прикладі коду нижче: 

- Ми визначаємо доступні інструменти (brave_search, wolfram_alpha) у системному запиті. 
- Надсилаємо запит користувача, що запитує про погоду в певному місті. 
- LLM відповідає викликом інструменту Brave Search, який виглядатиме так `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Примітка: цей приклад лише робить виклик інструменту, щоб отримати результати, потрібно створити безкоштовний акаунт на сторінці Brave API та визначити саму функцію.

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

Незважаючи на те, що Llama 3.1 є LLM, одним з її обмежень є відсутність мультимодальності. Тобто, неможливість використовувати різні типи вводу, такі як зображення, як підказки та надавати на них відповіді. Ця здатність є однією з основних особливостей Llama 3.2. До інших особливостей належать: 

- Мультимодальність - здатність обробляти як текстові, так і зображеневі підказки 
- Варіанти малого та середнього розміру (11B та 90B) - що надає гнучкість у розгортанні, 
- Варіанти лише з текстом (1B та 3B) - що дозволяє розгортати модель на edge / мобільних пристроях з низькою затримкою 

Підтримка мультимодальності є великим кроком у світі відкритих моделей. Наведений приклад коду приймає як зображення, так і текстову підказку для аналізу зображення. Через те, що Llama 3.2 90B Vision Instruct було знято з експлуатації, у прикладі використовується `Llama-4-Scout-17B-16E-Instruct` — доступна наявна мультимодальна альтернатива. 


### Підтримка мультимодальності (концепція Llama 3.2; приклад використовує `Llama-4-Scout-17B-16E-Instruct`)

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

## Навчання на цьому не завершується, продовжуйте шлях

Після завершення цього уроку ознайомтеся з нашою [колекцією для вивчення генеративного AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), щоб продовжувати підвищувати свої знання з Генеративного AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->