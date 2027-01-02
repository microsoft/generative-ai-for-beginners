# Интеграция с вызовом функций

[![Интеграция с вызовом функций](../../../translated_images/ru/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

В предыдущих уроках вы уже многое узнали. Однако мы можем пойти дальше. Например, можно добиться более единообразного формата ответов, чтобы упростить их дальнейшую обработку. Кроме того, мы можем добавлять данные из других источников, чтобы сделать наше приложение более функциональным.

В этой главе мы рассмотрим упомянутые выше проблемы.

## Введение

В этом уроке мы рассмотрим:

- Что такое вызов функций и для чего он используется.
- Создание вызова функции с помощью Azure OpenAI.
- Интеграцию вызова функции в приложение.

## Цели обучения

К концу этого урока вы сможете:

- Объяснить назначение вызова функций.
- Настроить вызов функции с помощью Azure OpenAI Service.
- Разрабатывать эффективные вызовы функций для сценариев использования вашего приложения.

## Сценарий: улучшаем чат-бот с помощью функций

В этом уроке мы хотим создать функцию для нашего образовательного стартапа, которая позволит пользователям находить технические курсы с помощью чат-бота. Мы будем рекомендовать курсы, подходящие для их уровня навыков, текущей должности и интересующей их технологии.

Для выполнения этого сценария мы будем использовать сочетание следующих средств:

- `Azure OpenAI` для создания чата с пользователем.
- `Microsoft Learn Catalog API` чтобы помогать пользователям находить курсы на основе их запросов.
- `Function Calling` чтобы передавать запрос пользователя функции, которая выполняет запрос к API.

Для начала разберемся, зачем вообще использовать вызов функций:

## Зачем нужен вызов функций

До появления вызова функций ответы LLM были неструктурированными и непоследовательными. Разработчикам приходилось писать сложный код проверки, чтобы обрабатывать все возможные варианты ответов. Пользователи не могли получать ответы на вопросы вроде «Какая сейчас погода в Стокгольме?». Это связано с тем, что модели были ограничены данными, на которых их обучили.

Вызов функций — это функция Azure OpenAI Service, позволяющая преодолеть следующие ограничения:

- **Единообразный формат ответа**. Если мы сможем лучше контролировать формат ответа, нам будет проще передавать его для дальнейшей обработки в другие системы.
- **Внешние данные**. Возможность использовать в контексте чата данные из других источников приложения.

## Иллюстрация проблемы на примере сценария

> Рекомендуем воспользоваться [прилагаемой записной книжкой](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) если вы хотите выполнить описанный ниже сценарий. Вы также можете просто читать дальше: мы покажем проблему, которую можно решить с помощью функций.

Рассмотрим пример, иллюстрирующий проблему с форматом ответов:

Представим, что мы хотим создать базу данных учащихся, чтобы предлагать им подходящие курсы. Ниже приведены два описания учащихся, данные в которых очень похожи.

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

   Ниже приведен код на Python для настройки подключения к Azure OpenAI. Поскольку мы используем конечную точку v1, нам нужно указать только `api_key` и `base_url` (не `api_version` требуется).

1. Создание двух описаний учащихся с помощью переменных `student_1_description` и `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Мы хотим отправить приведенные выше описания учащихся в LLM для анализа данных. Позже эти данные можно использовать в нашем приложении и отправлять в API или хранить в базе данных.

1. Создадим два одинаковых запроса, в которых укажем LLM, какую именно информацию нужно извлечь:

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

   В приведенных выше запросах LLM предлагается извлечь информацию и вернуть ответ в формате JSON.

1. Настроив запросы и подключение к Azure OpenAI, теперь отправим запросы в LLM с помощью `client.responses.create`Мы сохраняем запрос в переменной `input` и назначаем роль `user`Это имитирует сообщение пользователя, отправленное в чат-бот.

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

Теперь мы можем отправить оба запроса в LLM и изучить полученные ответы, обратившись к ним следующим образом `openai_response1.output_text`.

1. Наконец, мы можем преобразовать ответ в формат JSON, вызвав `json.loads`:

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

   Несмотря на то что запросы одинаковы, а описания похожи, мы видим, что значения свойства `Grades` оформлены по-разному, поскольку иногда мы можем получить формат `3.7` или `3.7 GPA` например.

   Это происходит потому, что LLM получает неструктурированные данные в виде текстового запроса и также возвращает неструктурированные данные. Нам нужен структурированный формат, чтобы знать, чего ожидать при сохранении или использовании этих данных

Как же решить проблему с форматированием? С помощью вызова функций можно обеспечить получение структурированных данных. При вызове функции LLM фактически не вызывает и не выполняет никакие функции. Вместо этого мы задаем структуру, которой LLM должна следовать при формировании ответов. Затем эти структурированные ответы позволяют нам понять, какую функцию запускать в приложениях.

![Поток вызова функции](../../../translated_images/ru/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Затем мы можем взять результат выполнения функции и отправить его обратно в LLM. После этого LLM ответит на запрос пользователя естественным языком.

## Сценарии использования вызовов функций

Существует множество сценариев, в которых вызовы функций могут улучшить ваше приложение, например:

- **Вызов внешних инструментов**. Чат-боты отлично справляются с ответами на вопросы пользователей. Вызовы функций позволяют чат-ботам выполнять определенные задачи на основе сообщений пользователей. Например, учащийся может попросить чат-бота: «Отправь преподавателю электронное письмо о том, что мне нужна дополнительная помощь по этому предмету». Это может вызвать функцию `send_email(to: string, body: string)`

- **Создание запросов к API или базе данных**. Пользователи могут искать информацию на естественном языке, который преобразуется в запрос определенного формата или запрос к API. Например, преподаватель может спросить: «Кто из учащихся выполнил последнее задание?», что может вызвать функцию с именем `get_completed(student_name: string, assignment: int, current_status: string)`

- **Создание структурированных данных**. Пользователи могут передать блок текста или CSV-файл и использовать LLM для извлечения из него важной информации. Например, учащийся может преобразовать статью из Википедии о мирных соглашениях в карточки для обучения с помощью ИИ. Для этого можно использовать функцию с именем `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Создание первого вызова функции

Создание вызова функции состоит из трех основных шагов:

1. **Вызов** Responses API со списком ваших функций (инструментов) и сообщением пользователя.
2. **Чтение** ответа модели для выполнения действия, то есть запуска функции или вызова API.
3. **Выполнение** еще одного вызова Responses API с ответом вашей функции, чтобы использовать эту информацию для формирования ответа пользователю.

![Поток LLM](../../../translated_images/ru/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Шаг 1 — создание сообщений

Сначала нужно создать сообщение пользователя. В него можно динамически подставить значение из текстового поля или задать его здесь вручную. Если вы впервые работаете с Responses API, нам нужно определить `role` и `content` сообщения.

Значение `role` может быть `system` (созданием правил), `assistant` (для модели) или `user` (для конечного пользователя). Для вызова функции мы укажем здесь `user` и пример вопроса.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Назначение разных ролей позволяет ясно указать LLM, кто говорит — система или пользователь. Это помогает сформировать историю диалога, на которую LLM сможет опираться.

### Шаг 2 — создание функций

Далее мы определим функцию и ее параметры. Здесь мы будем использовать только одну функцию с именем `search_courses` но вы можете создать несколько функций.

> **Важно** : функции включаются в системное сообщение для LLM и учитываются в доступном количестве токенов.

Ниже мы создаем функции в виде массива элементов. Каждый элемент представляет собой инструмент в плоском формате Responses API со свойствами `type`, `name`, `description` и `parameters`:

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

Ниже подробнее рассмотрим каждый экземпляр функции:

- `name` — Имя вызываемой функции.
- `description` — Описание работы функции. Важно, чтобы оно было точным и понятным.
- `parameters` — Список значений и форматов, которые модель должна выводить в ответе. Массив параметров состоит из элементов со следующими свойствами:
  1.  `type` — Тип данных, в котором будут храниться свойства.
  1.  `properties` — Список конкретных значений, которые модель будет использовать в ответе.
      1. `name` — Ключ — это имя свойства, которое модель будет использовать в форматированном ответе, например, `product`.
      1. `type` — Тип данных этого свойства, например, `string`.
      1. `description` — Описание конкретного свойства.

Также имеется необязательное свойство `required` — свойство required, обязательное для выполнения вызова функции.

### Шаг 3 — вызов функции

Определив функцию, теперь нужно включить ее в вызов Responses API. Для этого мы добавляем `tools` в запрос. В данном случае `tools=functions`.

Также можно задать `tool_choice` значение `auto`. Это означает, что мы позволяем LLM самостоятельно определить, какую функцию вызвать, исходя из сообщения пользователя, вместо того чтобы выбирать ее самим.

Ниже приведен код вызова `client.responses.create`. Обратите внимание, что мы задаем `tools=functions` и `tool_choice="auto"` и тем самым предоставляем LLM возможность выбирать, когда вызывать предложенные нами функции:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Теперь полученный ответ содержит элемент `function_call` в `response.output` котором указано следующее:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Здесь видно, что функция `search_courses` была вызвана и с какими аргументами, указанными в свойстве `arguments` ответа JSON.

LLM смогла подобрать данные для аргументов функции, извлекая их из значения, переданного параметру `input` в вызове Responses API. Напомним значение `messages` :

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Как видите, `student`, `Azure` и `beginner` были извлечены из `messages` и переданы функции в качестве входных данных. Использование функций таким способом отлично подходит для извлечения информации из запроса, а также позволяет структурировать данные для LLM и повторно использовать функциональность.

Далее посмотрим, как использовать это в нашем приложении.

## Интеграция вызовов функций в приложение

После проверки форматированного ответа LLM мы можем интегрировать его в приложение.

### Управление потоком

Чтобы интегрировать это в приложение, выполним следующие шаги:

1. Сначала вызовем службы OpenAI и извлечем из ответа элементы вызова функции `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Теперь определим функцию, которая будет вызывать Microsoft Learn API для получения списка курсов:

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

   Обратите внимание: теперь мы создаем настоящую функцию Python, соответствующую именам функций, указанным в переменной `functions` . Кроме того, мы выполняем реальные внешние вызовы API, чтобы получить нужные данные. В данном случае мы обращаемся к Microsoft Learn API для поиска учебных модулей.

Итак, мы создали переменные `functions` и соответствующую функцию Python. Как сообщить LLM, как связать их между собой, чтобы была вызвана наша функция Python?

1. Чтобы понять, нужно ли вызывать функцию Python, необходимо проверить ответ LLM и выяснить, содержит ли он элемент `function_call` , а затем вызвать указанную функцию. Ниже показано, как выполнить эту проверку:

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

   Эти три строки позволяют извлечь имя функции и аргументы, а затем вызвать ее:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Ниже показан результат выполнения нашего кода:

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

1. Теперь мы отправим обновленное сообщение `messages` в LLM, чтобы получить ответ на естественном языке, а не ответ в формате JSON от API.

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

## Задание

Чтобы продолжить изучение вызова функций Azure OpenAI, можно создать:

- Дополнительные параметры функции, которые помогут учащимся находить больше курсов.
- Ещё один вызов функции, который запрашивает у учащегося дополнительную информацию, например его родной язык
- Обработку ошибок, если вызов функции и/или вызов API не возвращает подходящих курсов

Подсказка: ознакомьтесь с [документацией по справочнику API Learn](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) , чтобы узнать, какие данные доступны и где их найти.

## Отличная работа! Продолжайте путь

Завершив этот урок, ознакомьтесь с нашей [подборкой материалов по генеративному ИИ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) , чтобы продолжить углублять свои знания о генеративном ИИ!

Перейдите к уроку 12, где мы рассмотрим, как [проектировать UX для приложений на основе ИИ](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->