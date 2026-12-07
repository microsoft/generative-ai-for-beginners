# Интеграция с вызовом функций

[![Интеграция с вызовом функций](../../../translated_images/ru/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

В предыдущих уроках вы уже многое узнали. Однако мы можем пойти дальше. Например, можно добиться более единообразного формата ответов, чтобы упростить их дальнейшую обработку. Кроме того, мы можем захотеть добавить данные из других источников, чтобы сделать приложение ещё полезнее.

В этой главе мы рассмотрим перечисленные выше проблемы.

## Введение

В этом уроке мы рассмотрим:

- Что такое вызов функций и где он применяется.
- Создание вызова функции с помощью Azure OpenAI.
- Интеграцию вызова функции в приложение.

## Цели обучения

К концу этого урока вы сможете:

- Объяснить цель использования вызова функций.
- Настроить вызов функции с помощью Azure OpenAI Service.
- Разрабатывать эффективные вызовы функций для сценария использования вашего приложения.

## Сценарий: Улучшение чат-бота с помощью функций

В этом уроке мы хотим создать для нашего образовательного стартапа функцию, которая позволит пользователям находить технические курсы с помощью чат-бота. Мы будем рекомендовать курсы, соответствующие уровню навыков, текущей должности и интересующей технологии пользователя.

Для реализации этого сценария мы воспользуемся сочетанием:

- `Azure OpenAI` для создания чата с пользователем.
- `Microsoft Learn Catalog API` для поиска курсов на основе запроса пользователя.
- `Function Calling` для передачи запроса пользователя функции, которая выполнит API-запрос.

Для начала рассмотрим, почему вообще может понадобиться вызов функций:

## Зачем нужен вызов функций

До появления вызова функций ответы LLM были неструктурированными и непоследовательными. Разработчикам приходилось писать сложный код проверки, чтобы обрабатывать все возможные варианты ответов. Пользователи не могли получить ответы на вопросы вроде «Какая сейчас погода в Стокгольме?». Это объясняется тем, что модели были ограничены датой, на которую были обучены данные.

Вызов функций — это возможность Azure OpenAI Service, позволяющая преодолеть следующие ограничения:

- **Единообразный формат ответов**. Если мы сможем лучше контролировать формат ответа, его будет проще интегрировать в последующие системы.
- **Внешние данные**. Возможность использовать данные из других источников приложения в контексте чата.

## Пример проблемы на основе сценария

> Если вы хотите запустить приведённый ниже сценарий, рекомендуем воспользоваться [включённой записной книжкой](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst). Вы также можете просто читать дальше: мы постараемся показать проблему, которую помогут решить функции.

Рассмотрим пример, иллюстрирующий проблему с форматом ответов:

Предположим, мы хотим создать базу данных со сведениями об учащихся, чтобы предлагать им подходящие курсы. Ниже приведены два описания учащихся, которые содержат очень похожие данные.

1. Создайте подключение к ресурсу Azure OpenAI:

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

   Ниже приведён код Python для настройки подключения к Azure OpenAI. Поскольку мы используем конечную точку v1, достаточно задать `api_key` и `base_url` (параметр `api_version` не требуется).

1. Создайте два описания учащихся с помощью переменных `student_1_description` и `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Мы хотим отправить приведённые выше описания учащихся в LLM для анализа данных. Позднее эти данные можно будет использовать в приложении, передать в API или сохранить в базе данных.

1. Создадим два одинаковых запроса, в которых укажем LLM, какие сведения нас интересуют:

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

   В приведённых выше запросах LLM предлагается извлечь сведения и вернуть ответ в формате JSON.

1. Настроив запросы и подключение к Azure OpenAI, отправим их в LLM с помощью `client.responses.create`. Мы сохраняем запрос в переменную `input` и назначаем ему роль `user`. Так мы имитируем сообщение пользователя, отправленное в чат-бот.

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

Теперь мы можем отправить оба запроса в LLM и изучить полученные ответы, найдя их, например, так: `openai_response1.output_text`.

1. Наконец, преобразуем ответ в формат JSON, вызвав `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   Ответ 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   Ответ 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   Хотя запросы одинаковы, а описания похожи, значения свойства `Grades` отформатированы по-разному: иногда мы получаем, например, формат `3.7` или `3.7 GPA`.

   Это происходит потому, что LLM получает неструктурированные данные в виде текстового запроса и также возвращает неструктурированные данные. Нам нужен структурированный формат, чтобы понимать, чего ожидать при сохранении или использовании этих данных.

Как же решить проблему форматирования? Используя вызов функций, мы можем гарантировать, что получим структурированные данные. При вызове функций LLM на самом деле не вызывает и не выполняет функции. Вместо этого мы задаём структуру, которой LLM должна следовать при формировании ответов. Затем мы используем эти структурированные ответы, чтобы определить, какую функцию выполнять в приложении.

![поток выполнения функции](../../../translated_images/ru/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Затем мы можем взять результат выполнения функции и отправить его обратно в LLM. После этого LLM ответит на запрос пользователя на естественном языке.

## Варианты использования вызовов функций

Существует множество вариантов использования, в которых вызовы функций могут улучшить приложение, например:

- **Вызов внешних инструментов**. Чат-боты отлично отвечают на вопросы пользователей. Вызовы функций позволяют чат-ботам использовать сообщения пользователей для выполнения определённых задач. Например, учащийся может попросить чат-бота: «Отправь моему преподавателю электронное письмо и сообщи, что мне нужна дополнительная помощь по этой теме». Для этого можно вызвать функцию `send_email(to: string, body: string)`

- **Создание запросов к API или базе данных**. Пользователи могут находить информацию на естественном языке, который преобразуется в форматированный запрос или API-запрос. Например, преподаватель может спросить: «Кто из учащихся выполнил последнее задание?», что может привести к вызову функции с именем `get_completed(student_name: string, assignment: int, current_status: string)`

- **Создание структурированных данных**. Пользователи могут передать блок текста или CSV, а LLM извлечёт из него важные сведения. Например, учащийся может преобразовать статью из Википедии о мирных соглашениях в карточки для обучения с помощью ИИ. Для этого можно использовать функцию `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Создание первого вызова функции

Процесс создания вызова функции состоит из трёх основных шагов:

1. **Вызовите** Responses API, передав список функций (инструментов) и сообщение пользователя.
2. **Прочитайте** ответ модели, чтобы выполнить действие, например вызвать функцию или API.
3. **Выполните** ещё один вызов Responses API, передав ответ функции, чтобы использовать эти сведения для формирования ответа пользователю.

![Схема работы LLM](../../../translated_images/ru/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Шаг 1 — создание сообщений

На первом шаге создаётся сообщение пользователя. Его можно задать динамически, взяв значение из текстового поля, или указать здесь самостоятельно. Если вы впервые работаете с Responses API, нужно определить `role` и `content` сообщения.

В качестве `role` можно указать `system` (для задания правил), `assistant` (модель) или `user` (конечный пользователь). Для вызова функции мы зададим значение `user` и добавим пример вопроса.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Назначение разных ролей позволяет чётко указать LLM, кто именно говорит — система или пользователь. Это помогает формировать историю диалога, на основе которой LLM может продолжить беседу.

### Шаг 2 — создание функций

Далее мы определим функцию и её параметры. Здесь мы воспользуемся только одной функцией с именем `search_courses`, но вы можете создать несколько функций.

> **Важно** : функции включаются в системное сообщение для LLM и учитываются в доступном количестве токенов.

Ниже мы создаём функции в виде массива элементов. Каждый элемент — это инструмент в плоском формате Responses API со свойствами `type`, `name`, `description` и `parameters`:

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

Ниже подробнее опишем каждый экземпляр функции:

- `name` — имя вызываемой функции.
- `description` — описание работы функции. Важно сформулировать его точно и понятно.
- `parameters` — список значений и их форматов, которые модель должна выдать в ответе. Массив параметров состоит из элементов со следующими свойствами:
  1.  `type` — тип данных, в котором будут храниться свойства.
  1.  `properties` — список конкретных значений, которые модель будет использовать в ответе.
      1. `name` — ключ — это имя свойства, которое модель использует в форматированном ответе, например `product`.
      1. `type` — тип данных этого свойства, например `string`.
      1. `description` — описание конкретного свойства.

Также существует необязательное свойство `required` — оно задаёт обязательное свойство, без которого вызов функции не может быть выполнен.

### Шаг 3 — вызов функции

Определив функцию, нужно включить её в вызов Responses API. Для этого добавим `tools` в запрос. В данном случае это `tools=functions`.

Также можно задать для `tool_choice` значение `auto`. Это позволит LLM самой выбрать функцию для вызова на основе сообщения пользователя, вместо того чтобы назначать её самостоятельно.

Ниже приведён код вызова `client.responses.create`. Обратите внимание, что мы задали `tools=functions` и `tool_choice="auto"`, предоставив LLM выбор, когда вызывать переданные ей функции:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

В ответе теперь содержится элемент `function_call` в `response.output`, который выглядит так:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Здесь видно, что была вызвана функция `search_courses` и с какими аргументами, указанными в свойстве `arguments` ответа JSON.

Таким образом, LLM смогла найти данные для аргументов функции, извлекая их из значения, переданного параметру `input` при вызове Responses API. Ниже приведено напоминание о значении `messages`:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Как видите, значения `student`, `Azure` и `beginner` были извлечены из `messages` и переданы функции в качестве входных данных. Такой способ использования функций отлично подходит для извлечения сведений из запроса, а также для задания структуры LLM и повторного использования функциональности.

Далее рассмотрим, как использовать это в приложении.

## Интеграция вызовов функций в приложение

Проверив форматированный ответ LLM, теперь мы можем интегрировать его в приложение.

### Управление потоком выполнения

Чтобы интегрировать это в наше приложение, выполним следующие шаги:

1. Сначала вызовем службы OpenAI и извлечём элементы вызова функции из ответа `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Теперь определим функцию, которая будет вызывать API Microsoft Learn для получения списка курсов:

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

   Обратите внимание: мы создаём настоящую функцию Python, которая соответствует именам функций, заданным в переменной `functions`. Кроме того, мы выполняем реальные внешние API-запросы, чтобы получить необходимые данные. В данном случае мы обращаемся к API Microsoft Learn для поиска учебных модулей.

Итак, мы создали переменные `functions` и соответствующую функцию Python. Как сообщить LLM, как сопоставить их, чтобы вызвать нашу функцию Python?

1. Чтобы определить, нужно ли вызывать функцию Python, изучим ответ LLM: если он содержит элемент `function_call`, вызовем указанную функцию. Ниже показано, как выполнить такую проверку:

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

   В этих трёх строках извлекается имя функции и аргументы, а затем выполняется вызов:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Ниже показан результат выполнения кода:

   **Вывод**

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

1. Теперь отправим обновлённое сообщение `messages` в LLM, чтобы получить ответ на естественном языке, а не ответ в формате JSON от API.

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

   **Вывод**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## Задание

Чтобы продолжить изучение вызова функций Azure OpenAI, вы можете создать:

- Дополнительные параметры функции, которые могут помочь учащимся найти больше курсов.
- Создайте ещё один вызов функции, который получает больше информации об учащемся, например его родной язык
- Добавьте обработку ошибок на случай, если вызов функции и/или API не возвращает подходящие курсы

Подсказка: Ознакомьтесь со страницей [справочной документации по API Learn](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst), чтобы узнать, какие данные доступны и где их найти.

## Отличная работа! Продолжайте путь

После завершения этого урока загляните в нашу [подборку материалов по генеративному ИИ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), чтобы продолжить углублять свои знания о генеративном ИИ!

Перейдите к уроку 12, где мы рассмотрим, как [проектировать UX для приложений на основе ИИ](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->