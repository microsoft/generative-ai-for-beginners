# Інтеграція з викликом функцій

[![Інтеграція з викликом функцій](../../../translated_images/uk/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

У попередніх уроках ви вже багато чого дізналися. Однак ми можемо піти далі. Наприклад, можемо забезпечити більш узгоджений формат відповіді, щоб її було легше обробляти на наступних етапах. Також можна додати дані з інших джерел, щоб збагатити наш застосунок.

У цьому розділі ми розглянемо способи розв’язання згаданих вище проблем.

## Вступ

У цьому уроці ви дізнаєтеся про таке:

- Пояснення поняття виклику функцій і варіантів його використання.
- Створення виклику функції за допомогою Azure OpenAI.
- Інтеграція виклику функції в застосунок.

## Навчальні цілі

Після завершення цього уроку ви зможете:

- Пояснити призначення виклику функцій.
- Налаштувати виклик функції за допомогою служби Azure OpenAI.
- Розробляти ефективні виклики функцій відповідно до сценаріїв використання вашого застосунку.

## Сценарій: удосконалення нашого чатбота за допомогою функцій

У цьому уроці ми хочемо створити функцію для нашого освітнього стартапу, яка дасть користувачам змогу знаходити технічні курси за допомогою чатбота. Ми рекомендуватимемо курси, що відповідають рівню навичок користувачів, їхній поточній посаді та сфері технологій, яка їх цікавить.

Щоб реалізувати цей сценарій, ми поєднаємо:

- `Azure OpenAI` для створення чату з користувачем.
- `Microsoft Learn Catalog API` щоб допомогти користувачам знаходити курси за їхнім запитом.
- `Function Calling` щоб передавати запит користувача функції для виконання API-запиту.

Перш ніж почати, з’ясуймо, навіщо взагалі використовувати виклик функцій:

## Навіщо потрібен виклик функцій

До появи виклику функцій відповіді LLM були неструктурованими та непослідовними. Розробникам доводилося писати складний код перевірки, щоб обробляти різні варіанти відповідей. Користувачі не могли отримати відповіді на запитання на кшталт «Яка зараз погода у Стокгольмі?». Це пов’язано з тим, що моделі були обмежені даними, на яких їх навчали.

Виклик функцій — це функція служби Azure OpenAI, яка допомагає подолати такі обмеження:

- **Узгоджений формат відповіді**. Якщо ми краще контролюватимемо формат відповіді, то зможемо легше інтегрувати її з іншими системами на наступних етапах.
- **Зовнішні дані**. Можливість використовувати дані з інших джерел застосунку в контексті чату.

## Пояснення проблеми на прикладі сценарію

> Рекомендуємо скористатися [ноутбуком із прикладом](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) якщо хочете виконати наведений нижче сценарій. Також можете просто читати далі: ми покажемо проблему, яку допомагають розв’язати функції.

Розгляньмо приклад, що демонструє проблему з форматом відповіді:

Припустімо, ми хочемо створити базу даних про студентів, щоб рекомендувати їм відповідні курси. Нижче наведено два описи студентів із дуже схожими даними.

1. Підключіться до ресурсу Azure OpenAI:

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

   Нижче наведено код Python для налаштування підключення до Azure OpenAI. Оскільки ми використовуємо кінцеву точку v1, нам потрібно лише встановити `api_key` і `base_url` (не `api_version` не потрібно).

1. Створення описів двох студентів за допомогою змінних `student_1_description` і `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Ми хочемо надіслати наведені вище описи студентів до LLM для аналізу даних. Пізніше ці дані можна буде використовувати в нашому застосунку, надсилати до API або зберігати в базі даних.

1. Створімо два однакові запити, у яких попросимо LLM визначити, яка інформація нас цікавить:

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

   У наведених вище запитах LLM пропонується витягти інформацію та повернути відповідь у форматі JSON.

1. Налаштувавши запити та підключення до Azure OpenAI, надішлемо запити до LLM за допомогою `client.responses.create`. Ми зберігаємо запит у змінній `input` і призначаємо роль `user`. Так ми імітуємо повідомлення, яке користувач надсилає чатботу.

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

Тепер надішлемо обидва запити до LLM і переглянемо отримані відповіді, знайшовши їх ось так `openai_response1.output_text`.

1. Насамкінець перетворимо відповідь на формат JSON, викликавши `json.loads`:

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

   Хоча запити однакові, а описи схожі, значення властивості `Grades` мають різний формат: іноді ми отримуємо формат `3.7` або `3.7 GPA` наприклад.

   Це відбувається тому, що LLM отримує неструктуровані дані у вигляді текстового запиту й також повертає неструктуровані дані. Нам потрібен структурований формат, щоб розуміти, чого очікувати під час збереження або використання цих даних.

Як же розв’язати проблему форматування? За допомогою виклику функцій можна гарантувати, що ми отримаємо структуровані дані. Під час виклику функцій LLM насправді не викликає і не запускає жодних функцій. Натомість ми задаємо структуру, якої LLM має дотримуватися у відповідях. Потім за цими структурованими відповідями визначаємо, яку функцію запустити в нашому застосунку.

![потік виклику функції](../../../translated_images/uk/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Потім ми можемо взяти результат, повернутий функцією, і надіслати його LLM. Після цього LLM відповість природною мовою на запит користувача.

## Варіанти використання викликів функцій

Існує багато сценаріїв, у яких виклики функцій можуть удосконалити ваш застосунок, наприклад:

- **Виклик зовнішніх інструментів**. Чатботи добре відповідають на запитання користувачів. Завдяки виклику функцій чатботи можуть використовувати повідомлення користувачів для виконання певних завдань. Наприклад, студент може попросити чатбота: «Надішли викладачеві електронного листа з проханням допомогти мені краще розібратися в цій темі». Для цього можна викликати функцію `send_email(to: string, body: string)`

- **Створення запитів до API або бази даних**. Користувачі можуть знаходити інформацію за допомогою природної мови, яку перетворюють на форматований запит або запит до API. Наприклад, викладач може запитати: «Хто зі студентів виконав останнє завдання?», що може викликати функцію з назвою `get_completed(student_name: string, assignment: int, current_status: string)`

- **Створення структурованих даних**. Користувачі можуть передати блок тексту або файл CSV і скористатися LLM, щоб видобути з нього важливу інформацію. Наприклад, студент може перетворити статтю з Вікіпедії про мирні угоди на навчальні картки зі штучним інтелектом. Для цього можна використати функцію під назвою `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Створення першого виклику функції

Процес створення виклику функції складається з трьох основних кроків:

1. **Виклик** Responses API зі списком ваших функцій (інструментів) і повідомленням користувача.
2. **Читання** відповіді моделі, щоб виконати дію, наприклад викликати функцію або API.
3. **Надсилання** ще одного запиту до Responses API з відповіддю вашої функції, щоб використати цю інформацію для створення відповіді користувачеві.

![Потік LLM](../../../translated_images/uk/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Крок 1 — створення повідомлень

Спершу потрібно створити повідомлення користувача. Його можна сформувати динамічно, використавши значення текстового поля введення, або задати значення тут. Якщо ви вперше працюєте з Responses API, потрібно визначити `role` і `content` повідомлення.

Поле `role` може містити `system` (правила), `assistant` (для моделі) або `user` (кінцевого користувача). Для виклику функцій ми вкажемо `user` і приклад запитання.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Завдяки різним ролям LLM розуміє, чи говорить система, чи користувач, що допомагає створювати історію розмови, на яку LLM може спиратися.

### Крок 2 — створення функцій

Далі визначимо функцію та її параметри. Тут ми використаємо лише одну функцію під назвою `search_courses` але ви можете створити кілька функцій.

> **Важливо** : функції включаються до системного повідомлення для LLM і займають частину доступної кількості токенів.

Нижче ми створюємо функції як масив елементів. Кожен елемент — це інструмент у пласкому форматі Responses API із властивостями `type`, `name`, `description` і `parameters`:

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

Нижче докладніше розглянемо кожен екземпляр функції:

- `name` - Назва функції, яку потрібно викликати.
- `description` - Опис роботи функції. Тут важливо бути конкретними й чіткими.
- `parameters` - Список значень і форматів, які модель має сформувати у відповіді. Масив параметрів складається з елементів із такими властивостями:
  1.  `type` - Тип даних, у якому зберігатимуться властивості.
  1.  `properties` - Список конкретних значень, які модель використає у відповіді
      1. `name` - Ключ — це назва властивості, яку модель використає у форматованій відповіді, наприклад, `product`.
      1. `type` - Тип даних цієї властивості, наприклад, `string`.
      1. `description` - Опис конкретної властивості.

Також є необов’язкова властивість `required` - властивість required, необхідна для завершення виклику функції.

### Крок 3 — виклик функції

Визначивши функцію, потрібно додати її до виклику Responses API. Для цього додаємо `tools` до запиту. У цьому випадку `tools=functions`.

Також можна встановити `tool_choice` значення `auto`. Це означає, що ми дозволимо LLM самостійно визначити, яку функцію викликати на основі повідомлення користувача, а не призначатимемо її самі.

Нижче наведено код виклику `client.responses.create`. Зверніть увагу, як ми задаємо `tools=functions` і `tool_choice="auto"` і таким чином надаємо LLM можливість вибирати, коли викликати надані нами функції:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

У повернутій відповіді тепер є елемент `function_call` у `response.output` який має такий вигляд:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Тут ми бачимо, як було викликано функцію `search_courses` і з якими аргументами, зазначеними у властивості `arguments` у відповіді JSON.

LLM змогла визначити дані, що відповідають аргументам функції, витягнувши їх зі значення, переданого параметру `input` у виклику Responses API. Нижче наведено нагадування про значення `messages` :

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Як бачите, `student`, `Azure` і `beginner` було отримано з `messages` і встановлено як вхідні дані функції. Використання функцій у такий спосіб — чудовий спосіб витягувати інформацію із запиту, надавати LLM структурований формат і повторно використовувати функціональність.

Далі розглянемо, як використовувати це в нашому застосунку.

## Інтеграція викликів функцій у застосунок

Перевіривши форматовану відповідь LLM, ми можемо інтегрувати її в застосунок.

### Керування потоком

Щоб інтегрувати це в наш застосунок, виконаймо такі кроки:

1. Спершу викличмо служби OpenAI та витягнемо з відповіді елементи виклику функцій `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Тепер визначимо функцію, яка викличе API Microsoft Learn, щоб отримати список курсів:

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

   Зверніть увагу, що тепер ми створюємо справжню функцію Python, яка відповідає назвам функцій, заданим у змінній `functions` . Крім того, ми виконуємо справжні зовнішні виклики API, щоб отримати потрібні дані. У цьому випадку ми звертаємося до API Microsoft Learn для пошуку навчальних модулів.

Гаразд, ми створили змінні `functions` і відповідну функцію Python. Як повідомити LLM, що ці два елементи потрібно пов’язати, щоб викликати нашу функцію Python?

1. Щоб визначити, чи потрібно викликати функцію Python, перевірмо відповідь LLM і з’ясуймо, чи містить вона елемент `function_call` і викличмо зазначену функцію. Нижче показано, як виконати таку перевірку:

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

   Ці три рядки дають змогу отримати назву функції та аргументи й викликати її:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Нижче наведено результат виконання коду:

   **Результат**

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

1. Тепер надішлемо оновлене повідомлення `messages` до LLM, щоб отримати відповідь природною мовою замість відповіді у форматі JSON від API.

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

   **Результат**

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

Щоб продовжити вивчати Azure OpenAI Function Calling, ви можете створити:

- Додаткові параметри функції, які можуть допомогти учням знаходити більше курсів.
- Створіть ще один виклик функції, який отримуватиме від учня більше інформації, наприклад його рідну мову
- Створіть обробку помилок, коли виклик функції та//або виклик API не повертає відповідних курсів

Підказка: перейдіть до [довідкової документації API Learn](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) і дізнайтеся, де та як доступні ці дані.

## Чудова робота! Продовжуйте свій шлях

Після завершення цього уроку перегляньте нашу [колекцію навчальних матеріалів із генеративного ШІ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) щоб і далі поглиблювати свої знання з генеративного ШІ!

Перейдіть до уроку 12, де ми розглянемо, як [проєктувати UX для програм на основі ШІ](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->