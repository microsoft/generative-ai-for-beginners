# Створення з моделями сімейства Meta 

## Вступ 

У цьому уроці ми розглянемо: 

- Дві основні моделі сімейства Meta — Llama 3.1 і Llama 3.2, а також доступні наразі альтернативи, що використовуються в прикладах коду (Llama 3.3 і Llama 4) 
- Варіанти використання та сценарії для кожної моделі 
- Приклад коду, який демонструє унікальні можливості кожної моделі 


## Сімейство моделей Meta 

У цьому уроці ми розглянемо дві моделі сімейства Meta, або «стада Llama»: Llama 3.1 і Llama 3.2. У наявних прикладах коду використовуються розміщені моделі Llama 3.3 і Llama 4, але їх використання залишається заблокованим на описаний нижче шестимісячний період навчання.

Ці моделі мають різні варіанти й доступні в [каталозі моделей Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Примітка:** GitHub Models припинив роботу наприкінці липня 2026 року. Докладніше про використання [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) для створення прототипів із моделями ШІ.

> **Обмеження життєвого циклу (перевірено 11 грудня 2026 року):** Розміщені `Llama-3.3-70B-Instruct` і `Llama-4-Scout-17B-16E-Instruct` пропозиції, які використовуються нижче, припинять роботу **3 лютого 2027 року**, до **11 червня 2027 року** кінцевої дати. Доступні варіанти генерації залишаються без змін, оскільки сумісну заміну Meta з потрібним строком підтримки не підтверджено. Дивіться [огляд життєвого циклу постачальників](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). Це не означає припинення підтримки завантажуваних ваг Llama і не свідчить про те, що інший видавець є рівноцінною заміною для цього уроку про Meta.

Щоб розблокувати лабораторну роботу з розміщеними моделями, відповідальний за підтримку має вибрати варіант розміщення від того самого видавця з документованим життєвим циклом: затверджене розгортання на керованих обчислювальних ресурсах або окремо підтримуване локальне середовище виконання. Перш ніж змінювати код, перевірте ліцензію Llama, вимоги до прискорювачів або локального обладнання, вартість, а також описані нижче можливості виклику інструментів і обробки зображень. У перевіреному графіку для цих розміщених пропозицій заміну не зазначено; не переходьте до іншого видавця й не вважайте, що завантаження ваг доводить працездатність лабораторної роботи з розміщеними моделями.

Запису Meta/Llama не знайдено в каталозі Foundry Local, перевіреному для цього
огляду. Не стверджується, що існує заміна у Foundry Local або працездатна локальна лабораторна робота з інструментами та/обробкою зображень.
Дивіться [матрицю локальної сумісності](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

Варіанти моделей (як їх було представлено спочатку в цьому уроці): 
- Llama 3.1 — 70B Instruct (знято з підтримки) 
- Llama 3.1 — 405B Instruct (знято з підтримки) 
- Llama 3.2 — 11B Vision Instruct (знято з підтримки) 
- Llama 3.2 — 90B Vision Instruct (знято з підтримки) 

Доступні наразі альтернативи, які використовуються в прикладах коду: 
- Llama 3.3 — 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout — 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Примітка. Згадані вище варіанти Llama 3 залишено для історичного контексту; вони більше недоступні в Microsoft Foundry Models.*

## Llama 3.1 

Маючи 405 мільярдів параметрів, Llama 3.1 належить до категорії великих мовних моделей із відкритим кодом. 

Ця модель є вдосконаленою версією попереднього випуску Llama 3 і має такі переваги: 

- Більше контекстне вікно — 128 тис. токенів замість 8 тис. 
- Більше максимально допустиме число вихідних токенів — 4096 замість 2048 
- Краща багатомовна підтримка завдяки збільшенню кількості навчальних токенів 

Це дає Llama 3.1 змогу працювати зі складнішими сценаріями використання під час створення застосунків GenAI, зокрема: 
- Вбудований виклик функцій — можливість викликати зовнішні інструменти та функції поза робочим процесом LLM
- Краща робота RAG завдяки ширшому контекстному вікну 
- Генерація синтетичних даних — можливість створювати якісні дані для таких завдань, як тонке налаштування 

### Вбудований виклик функцій 

Llama 3.1 було доопрацьовано, щоб ефективніше викликати функції та інструменти. Крім того, вона має два вбудовані інструменти, які модель може визначати як потрібні на основі запиту користувача. Це: 

- **Brave Search** — можна використовувати для отримання актуальної інформації, наприклад прогнозу погоди, за допомогою пошуку в інтернеті 
- **Wolfram Alpha** — можна використовувати для складніших математичних обчислень, тож писати власні функції не потрібно. 

Ви також можете створювати власні інструменти, які зможе викликати LLM. 

У наведеному нижче прикладі коду: 

- Ми визначаємо доступні інструменти (brave_search, wolfram_alpha) у системному запиті. 
- Надсилаємо запит користувача про погоду в певному місті. 
- LLM відповість викликом інструмента Brave Search, який матиме такий вигляд `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Примітка. У цьому прикладі виконується лише виклик інструмента. Щоб отримати результати, потрібно створити безкоштовний обліковий запис на сторінці API Brave і визначити саму функцію.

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

Попри те, що Llama 3.1 є LLM, одним із її обмежень є відсутність мультимодальності. Тобто вона не може використовувати різні типи вхідних даних, як-от зображення, як запити та формувати відповіді. Ця можливість є однією з основних переваг Llama 3.2. До інших особливостей належать: 

- Мультимодальність — можливість обробляти запити як із текстом, так і із зображеннями 
- Варіанти малого та середнього розміру (11B і 90B) — це забезпечує гнучкі варіанти розгортання, 
- Варіанти лише для тексту (1B і 3B) — завдяки цьому модель можна розгортати на периферійних / мобільних пристроях, що забезпечує низьку затримку 

Підтримка мультимодальності є значним кроком у розвитку моделей із відкритим кодом. У наведеному нижче прикладі коду для аналізу зображення передаються і саме зображення, і текстовий запит. Оскільки Llama 3.2 90B Vision Instruct знято з підтримки, у прикладі використовується `Llama-4-Scout-17B-16E-Instruct`, наразі доступна альтернатива з нативною підтримкою мультимодальності. 


### Підтримка мультимодальності (концепція Llama 3.2; у прикладі використовується `Llama-4-Scout-17B-16E-Instruct`)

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

## Навчання на цьому не завершується — продовжуйте свій шлях

Після завершення цього уроку перегляньте нашу [колекцію навчальних матеріалів з генеративного ШІ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) і продовжуйте поглиблювати свої знання про генеративний ШІ!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->