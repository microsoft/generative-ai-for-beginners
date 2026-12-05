# Інтеграція з викликом функцій

[![Інтеграція з викликом функцій](../../../translated_images/uk/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

Ви вже багато чого дізналися у попередніх уроках. Однак ми можемо покращити ще більше. Деякі питання, які ми можемо вирішити — це як отримати більш стабільний формат відповіді, щоб було легше працювати з відповіддю далі. Також можливо, ми захочемо додати дані з інших джерел, щоб додатково збагачувати наш додаток.

Вищезазначені проблеми — це те, що ця глава має на меті розглянути.

## Вступ

У цьому уроці ми розглянемо:

- Пояснення, що таке виклик функції і які варіанти застосування.
- Створення виклику функції за допомогою Azure OpenAI.
- Як інтегрувати виклик функції у додаток.

## Цілі навчання

До кінця цього уроку ви зможете:

- Пояснити мету використання виклику функцій.
- Налаштувати виклик функції за допомогою служби Azure OpenAI.
- Розробити ефективні виклики функцій відповідно до вашого сценарію використання додатка.

## Сценарій: покращення нашого чатбота за допомогою функцій

Для цього уроку ми хочемо створити функцію для нашого освітнього стартапу, що дозволяє користувачам використовувати чатбота для пошуку технічних курсів. Ми рекомендуватимемо курси, які відповідають їхньому рівню навичок, поточній ролі й зацікавленості в технологіях.

Для виконання цього сценарію ми використаємо комбінацію:

- `Azure OpenAI` для створення чат-досвіду для користувача.
- `Microsoft Learn Catalog API`, щоб допомагати користувачам знаходити курси за запитом користувача.
- `Function Calling`, щоб взяти запит користувача і передати його функції для виконання API-запиту.

Почнемо з того, чому ми хочемо використовувати виклик функції взагалі:

## Чому виклик функції

До виклику функції відповіді від LLM були неструктуровані та нестабільні. Розробникам доводилось писати складний код перевірки, щоб гарантувати, що вони можуть правильно обробити кожен варіант відповіді. Користувачі не могли отримати відповіді на запитання типу "Яка зараз погода в Стокгольмі?". Це тому, що моделі обмежені часом, коли були навчальні дані.

Виклик функції — це можливість у службі Azure OpenAI, щоб подолати такі обмеження:

- **Стабільний формат відповіді**. Якщо ми можемо краще контролювати формат відповіді, інтегрувати відповідь далі у інші системи буде легше.
- **Зовнішні дані**. Можливість використовувати дані з інших джерел додатка у контексті чату.

## Ілюстрація проблеми через сценарій

> Ми рекомендуємо користуватися [вкладеним ноутбуком](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst), якщо ви хочете відтворити наведений нижче сценарій. Також ви можете просто читати далі, оскільки ми намагаємося проілюструвати проблему, яку функции можуть допомогти вирішити.

Розглянемо приклад, що ілюструє проблему формату відповіді:

Припустимо, ми хочемо створити базу даних студентських даних, щоб пропонувати їм правильний курс. Нижче у нас є два описи студентів, які дуже схожі за даними.

1. Створіть підключення до нашого ресурсу Azure OpenAI:

   ```python
   import os
   import json
   from openai import OpenAI
   from dotenv import load_dotenv
   load_dotenv()

   # The Responses API is served from the Azure OpenAI (Microsoft Foundry) v1
   # endpoint, so we point the OpenAI client at <your-endpoint>/openai/v1/.
   endpoint = os.environ['AZURE_OPENAI_ENDPOINT']
   client = OpenAI(
   api_key=os.environ['AZURE_OPENAI_API_KEY'],
   base_url=f"{endpoint.rstrip('/')}/openai/v1/",
   )

   deployment=os.environ['AZURE_OPENAI_DEPLOYMENT']
   ```

   Нижче наведено Python-код для налаштування підключення до Azure OpenAI. Оскільки ми використовуємо кінцеву точку v1, нам потрібно встановити лише `api_key` та `base_url` (без необхідності у `api_version`).

1. Створюємо два описи студентів за допомогою змінних `student_1_description` та `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Ми хочемо надіслати ці описи студентів до LLM для аналізу даних. Ці дані пізніше можуть бути використані у додатку, відправлені до API або збережені у базі даних.

1. Створимо два однакові запити, де ми інструктуємо LLM, яку інформацію хочемо отримати:

   ```python
   prompt1 = f'''
   Please extract the following information from the given text and return it as a JSON object:

   name
   major
   school
   grades
   club

   This is the body of text to extract the information from:
   {student_1_description}
   '''

   prompt2 = f'''
   Please extract the following information from the given text and return it as a JSON object:

   name
   major
   school
   grades
   club

   This is the body of text to extract the information from:
   {student_2_description}
   '''
   ```

   Вищевказані запити доручають LLM витягти інформацію і повернути відповідь у форматі JSON.

1. Після налаштування запитів і підключення до Azure OpenAI, тепер ми надсилаємо запити до LLM за допомогою `client.responses.create`. Ми зберігаємо запит у змінній `input` і призначаємо роль `user`. Це імітує повідомлення від користувача чатботу.

   ```python
   # response from prompt one
   openai_response1 = client.responses.create(
   model=deployment,
   input = [{'role': 'user', 'content': prompt1}],
   store=False,
   )
   openai_response1.output_text

   # response from prompt two
   openai_response2 = client.responses.create(
   model=deployment,
   input = [{'role': 'user', 'content': prompt2}],
   store=False,
   )
   openai_response2.output_text
   ```

Тепер ми можемо надіслати обидва запити до LLM і дослідити відповідь, яку отримали, шукаючи її так `openai_response1.output_text`.

1. Нарешті, ми можемо перетворити відповідь у формат JSON, викликавши `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   Відповідь 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   Відповідь 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   Хоча запити однакові, а описи схожі, ми бачимо, що значення властивості `Grades` форматуються по-різному, іноді отримуючи формат `3.7` або `3.7 GPA`, наприклад.

   Цей результат зумовлений тим, що LLM бере неструктуровані дані у вигляді тексту запиту і повертає теж неструктуровані дані. Нам потрібен структурований формат, щоб знати, чого очікувати при збереженні або використанні цих даних.

Отже, як розв’язати проблему форматування? Використанням виклику функцій ми можемо впевнитися, що отримаємо структуровані дані. При виклику функцій LLM фактично не виконує жодних функцій. Замість цього ми створюємо структуру, за якою LLM має будувати відповіді. Потім ми використовуємо ці структуровані відповіді, щоб знати, яку функцію викликати у додатках.

![послідовність функцій](../../../translated_images/uk/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Потім ми беремо те, що повернула функція, і надсилаємо назад до LLM. LLM відповідає природною мовою, щоб відповісти на запит користувача.

## Варіанти використання виклику функцій

Існує багато різних випадків, коли виклик функції може покращити ваш додаток, наприклад:

- **Виклик зовнішніх інструментів**. Чатботи чудово відповідають на запитання користувачів. Використовуючи виклик функцій, чатботи можуть виконувати завдання за повідомленнями користувачів. Наприклад, студент може попросити чатбота "Відправити листа моєму викладачу з проханням про додаткову допомогу з цим предметом". Це може викликати функцію `send_email(to: string, body: string)`

- **Створення запитів до API або бази даних**. Користувачі можуть знаходити інформацію за допомогою природної мови, що перетворюється у відформатований запит або виклик API. Наприклад, викладач може запитати "Хто з студентів виконав останнє завдання", що викликає функцію з ім’ям `get_completed(student_name: string, assignment: int, current_status: string)`

- **Створення структурованих даних**. Користувачі можуть взяти блок тексту або CSV і використати LLM для витягання важливої інформації. Наприклад, студент може перетворити статтю Вікіпедії про мирні угоди для створення AI-флешокарток. Це можна зробити, використовуючи функцію `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Створення вашого першого виклику функції

Процес створення виклику функції включає 3 основні кроки:

1. **Виклик** Responses API зі списком ваших функцій (інструментів) і повідомленням від користувача.
2. **Читання** відповіді моделі, щоб виконати дію, тобто викликати функцію або API.
3. **Здійснення** іншого виклику Responses API з відповіддю з вашої функції, щоб використати цю інформацію для створення відповіді користувачу.

![Послідовність LLM](../../../translated_images/uk/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Крок 1 - створення повідомлень

Перший крок – створити повідомлення користувача. Його можна динамічно задати зі значення текстового вводу, або призначити тут. Якщо ви вперше працюєте з Responses API, нам треба визначити `role` та `content` повідомлення.

`role` може бути або `system` (створення правил), `assistant` (модель) або `user` (кінцевий користувач). Для виклику функції ми призначимо це `user` та приклад запитання.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Призначення різних ролей допомагає LLM зрозуміти, чи говорить система чи користувач, що допомагає будувати історію розмови, на якій LLM може базуватися.

### Крок 2 - створення функцій

Далі ми визначимо функцію та її параметри. Тут ми використаємо лише одну функцію під назвою `search_courses`, але ви можете створити кілька функцій.

> **Важливо**: Функції включаються в системне повідомлення до LLM і враховуються в ліміті доступних токенів.

Нижче ми створюємо функції як масив елементів. Кожен елемент — це інструмент у форматі Responses API, з властивостями `type`, `name`, `description` та `parameters`:

```python
functions = [
   {
      "type":"function",
      "name":"search_courses",
      "description":"Retrieves courses from the search index based on the parameters provided",
      "parameters":{
         "type":"object",
         "properties":{
            "role":{
               "type":"string",
               "description":"The role of the learner (i.e. developer, data scientist, student, etc.)"
            },
            "product":{
               "type":"string",
               "description":"The product that the lesson is covering (i.e. Azure, Power BI, etc.)"
            },
            "level":{
               "type":"string",
               "description":"The level of experience the learner has prior to taking the course (i.e. beginner, intermediate, advanced)"
            }
         },
         "required":[
            "role"
         ]
      }
   }
]
```

Опис кожного екземпляру функції докладніше нижче:

- `name` - Ім'я функції, яку ми хочемо викликати.
- `description` - Опис того, як функція працює. Тут важливо бути конкретним і ясним.
- `parameters` - Список значень і формат, який ви хочете отримати у відповіді моделі. Масив параметрів складається з елементів, які мають такі властивості:
  1.  `type` - Тип даних, у якому зберігатимуться властивості.
  1.  `properties` - Список конкретних значень, які модель буде використовувати у відповіді.
      1. `name` - Ключ — назва властивості, яку модель використовуватиме у відформатованій відповіді, наприклад, `product`.
      1. `type` - Тип даних цієї властивості, наприклад, `string`.
      1. `description` - Опис конкретної властивості.

Існує також необов’язкове поле `required` — обов’язкове поле для завершення виклику функції.

### Крок 3 - виконання виклику функції

Після визначення функції потрібно включити її у виклик Responses API. Для цього додаємо `tools` до запиту. В цьому випадку `tools=functions`.

Також є опція встановити `tool_choice` у `auto`. Це означає, що LLM сам обирає, яку функцію викликати на основі повідомлення користувача, а не ми самі призначаємо.

Нижче наведено код, де ми викликаємо `client.responses.create`, зверніть увагу, як ми встановлюємо `tools=functions` і `tool_choice="auto"`, таким чином даючи LLM вибір, коли викликати надані функції:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

У відповіді тепер з’являється елемент `function_call` у `response.output`, що виглядає так:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Тут ми бачимо, як була викликана функція `search_courses` і з якими аргументами, вказаними у властивості `arguments` у JSON-відповіді.

Висновок: LLM зміг знайти дані, які відповідали аргументам функції, бо витягував їх із значення, переданого параметру `input` у виклику Responses API. Нижче нагадування про значення `messages`:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Як бачите, `student`, `Azure` і `beginner` були витягнуті з `messages` і передані як вхідні дані функції. Використання функцій таким чином — чудовий спосіб витягувати інформацію з запиту, а також надавати структуру LLM і мати повторно використовувану функціональність.

Тепер дивимось, як ми можемо це використовувати у нашому додатку.

## Інтеграція виклику функцій у додаток

Після тестування форматованої відповіді від LLM ми можемо інтегрувати це у додаток.

### Управління потоками

Щоб інтегрувати це у наш додаток, виконаємо такі кроки:

1. Спочатку викличемо служби OpenAI і витягнемо елементи виклику функції з відповіді `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Тепер визначимо функцію, яка викликатиме Microsoft Learn API, щоб отримати список курсів:

   ```python
   import requests

   def search_courses(role, product, level):
     url = "https://learn.microsoft.com/api/catalog/"
     params = {
        "role": role,
        "product": product,
        "level": level
     }
     response = requests.get(url, params=params)
     modules = response.json()["modules"]
     results = []
     for module in modules[:5]:
        title = module["title"]
        url = module["url"]
        results.append({"title": title, "url": url})
     return str(results)
   ```

   Зверніть увагу, як ми тепер створюємо реальну функцію Python, що співпадає з іменами функцій, визначених у змінній `functions`. Також ми виконуємо реальні API-запити, щоб отримати потрібні дані. У цьому випадку ми звертаємося до Microsoft Learn API для пошуку навчальних модулів.

Отже, ми створили змінні `functions` і відповідну функцію Python, як сказати LLM, як зіставити ці два, щоб викликати нашу Python-функцію?

1. Щоб перевірити, чи потрібно викликати Python-функцію, потрібно подивитись у відповідь LLM і перевірити, чи є в ній елемент `function_call`, і викликати вказану функцію. Ось як можна здійснити цю перевірку:

   ```python
   # Check if the model wants to call a function
   if tool_calls:
    for tool_call in tool_calls:
     print("Recommended Function call:")
     print(tool_call.name)
     print()

     # Call the function.
     function_name = tool_call.name

     available_functions = {
             "search_courses": search_courses,
     }
     function_to_call = available_functions[function_name]

     function_args = json.loads(tool_call.arguments)
     function_response = function_to_call(**function_args)

     print("Output of function call:")
     print(function_response)
     print(type(function_response))

     # Add the function call and its result back to the conversation.
     # The model's function_call item must be appended before its output.
     messages.append(tool_call)  # the assistant's function_call item
     messages.append( # the function result
         {
             "type": "function_call_output",
             "call_id": tool_call.call_id,
             "output": function_response,
         }
     )
   ```

   Ці три рядки забезпечують витягнення імені функції, аргументів і виконання виклику:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Нижче наведено вивід із запуску нашого коду:

   **Вивід**

   ```Recommended Function call:
   {
     "name": "search_courses",
     "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
   }

   Output of function call:
   [{'title': 'Describe concepts of cryptography', 'url': 'https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?
   WT.mc_id=api_CatalogApi'}, {'title': 'Introduction to audio classification with TensorFlow', 'url': 'https://learn.microsoft.com/en-
   us/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi'}, {'title': 'Design a Performant Data Model in Azure SQL
   Database with Azure Data Studio', 'url': 'https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?
   WT.mc_id=api_CatalogApi'}, {'title': 'Getting started with the Microsoft Cloud Adoption Framework for Azure', 'url':
   'https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi'}, {'title': 'Set up the
   Rust development environment', 'url': 'https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi'}]
   <class 'str'>
   ```

1. Тепер надішлемо оновлене повідомлення, `messages`, до LLM, щоб отримати відповідь природною мовою натомість JSON-відповіді API.

   ```python
   print("Messages in next request:")
   print(messages)
   print()

   second_response = client.responses.create(
      input=messages,
      model=deployment,
      tool_choice="auto",
      tools=functions,
      store=False,
         )  # get a new response from the model where it can see the function response


   print(second_response.output_text)
   ```

   **Вивід**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## Завдання

Щоб продовжити вивчення Azure OpenAI Function Calling, ви можете створити:

- Більше параметрів функції, які можуть допомогти учням знайти більше курсів.
- Створити інший виклик функції, який приймає більше інформації від учня, наприклад, їх рідну мову.
- Створити обробку помилок, коли виклик функції та/або виклик API не повертає відповідних курсів.

Підказка: Дотримуйтесь сторінки [Документація API для навчання](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst), щоб побачити, як і де ці дані доступні.

## Відмінна робота! Продовжуйте подорож

Після завершення цього уроку перегляньте нашу [колекцію для вивчення генеративного ІІ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), щоб продовжити підвищувати свої знання про генеративний ІІ!

Перейдіть до уроку 12, де ми розглянемо, як [проектувати UX для AI-додатків](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->