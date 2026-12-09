# Интеграция с извикване на функции

[![Интеграция с извикване на функции](../../../translated_images/bg/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

До момента сте научили доста в предишните уроци. Все пак, можем да се подобрим още. Някои от нещата, които можем да адресираме, са как да получим по-последователен формат на отговора, за да улесним работата с отговора по-нататък. Също така, може да искаме да добавим данни от други източници, за да обогатим още повече приложението си.

Проблемите, споменати по-горе, са тези, които този раздел цели да разгледа.

## Въведение

Този урок ще обхване:

- Обяснение какво е извикване на функция и кога се използва.
- Създаване на извикване на функция с Azure OpenAI.
- Как да интегрираме извикване на функция в приложение.

## Цели на обучението

Към края на този урок ще можете:

- Да обясните целта на използването на извикване на функции.
- Да настроите извикване на функция с помощта на Azure OpenAI Service.
- Да проектирате ефективни извиквания на функции за конкретния случай на използване на вашето приложение.

## Сценарий: Подобряване на чатбота с функции

За този урок искаме да създадем функционалност за нашия образователен стартъп, която да позволява на потребителите да използват чатбот за намиране на технически курсове. Ще препоръчваме курсове, които отговарят на тяхното ниво на умения, текущата им роля и интересна технология.

За изпълнение на този сценарий ще използваме комбинация от:

- `Azure OpenAI` за създаване на чат преживяване за потребителя.
- `Microsoft Learn Catalog API` за подпомагане на потребителите да намерят курсове според тяхната заявка.
- `Function Calling` за приемане на потребителската заявка и изпращането ѝ към функция за извършване на API заявка.

За да започнем, нека разгледаме защо изобщо бихме искали да използваме извикване на функции:

## Защо Извикване на Функции

Преди извикването на функции, отговорите от големите езикови модели (LLM) бяха неструктурирани и непоследователни. Разработчиците трябваше да пишат сложен код за валидиране, за да могат да обработят всяка възможна вариация на отговор. Потребителите не можеха да получат отговори като „Какво е времето в момента в Стокхолм?“. Това се случваше, защото моделите бяха ограничени до времето, в което са били обучавани данните.

Извикването на Функции е функция на Azure OpenAI Service, за да преодолее следните ограничения:

- **Последователен формат на отговор**. Ако можем да контролираме по-добре формата на отговора, можем по-лесно да интегрираме отговора към други системи.
- **Външни данни**. Възможност за използване на данни от други източници на приложението в чат контекст.

## Илюстриране на проблема чрез сценарий

> Препоръчваме да използвате [включения ноутбук](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst), ако искате да изпълните по-долу описания сценарий. Можете също така просто да четете, тъй като се опитваме да илюстрираме проблем, при когото функциите могат да помогнат за решаването му.

Нека разгледаме пример, който илюстрира проблема с формата на отговора:

Да кажем, че искаме да създадем база данни с данни за студенти, за да можем да им предложим подходящия курс. По-долу имаме два описания на студенти, които са много подобни в съдържащите се данни.

1. Създайте връзка с нашия ресурс Azure OpenAI:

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

   По-долу е представен Python код за конфигуриране на връзката с Azure OpenAI. Тъй като използваме v1 endpoint, е нужно само да зададем `api_key` и `base_url` (не е нужна `api_version`).

1. Създаване на два студентски описания, използвайки променливите `student_1_description` и `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Искаме да изпратим горните описания на студенти към LLM, за да изчете данните. Тези данни може по-късно да се използват в нашето приложение и да бъдат изпратени към API или съхранени в база данни.

1. Нека създадем две идентични заявки, в които инструктираме LLM каква информация ни интересува:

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

   По-горните заявки инструктират LLM да извлече информация и да върне отговора във формат JSON.

1. След като сме настроили заявките и връзката с Azure OpenAI, сега ще изпратим заявките към LLM, използвайки `client.responses.create`. Съхраняваме заявката в променливата `input` и задаваме ролята на `user`. Това има за цел да имитира съобщение от потребител, изпратено към чатбот.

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

Сега можем да изпратим и двете заявки към LLM и да разгледаме получения отговор, като го намерим по следния начин `openai_response1.output_text`.

1. Накрая можем да конвертираме отговора във формат JSON, като извикаме `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   Отговор 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   Отговор 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   Въпреки че заявките са еднакви и описанията са сходни, виждаме, че стойностите на `Grades` свойството са форматирани по различен начин, като понякога получаваме формат `3.7` или например `3.7 GPA`.

   Този резултат е защото LLM приема неструктуриран текст във формата на написаната заявка и връща също неструктуриран текст. Нуждаем се от структуриран формат, за да знаем какво да очакваме при съхранение или използване на тези данни.

Как тогава решаваме проблема с форматирането? Чрез използване на извикване на функции, можем да сме сигурни, че ще получим обратно структурирани данни. При използване на извикване на функции, LLM не извиква или изпълнява никакви функции. Вместо това създаваме структура, която LLM да следва за своите отговори. След това използваме тези структурирани отговори, за да знаем коя функция да изпълним в нашите приложения.

![функционален поток](../../../translated_images/bg/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

След това можем да вземем това, което е върнато от функцията, и да го изпратим обратно на LLM. LLM ще отговори с естествен език, за да отговори на заявката на потребителя.

## Случаи на използване на извикване на функции

Има много различни случаи на използване, където извикванията на функции могат да подобрят приложението ви, като например:

- **Извикване на външни инструменти**. Чатботовете са чудесни за предоставяне на отговори на въпроси от потребителите. Чрез използване на извикване на функции, чатботовете могат да използват съобщения от потребители, за да изпълнят определени задачи. Например, студент може да помоли чатбота да „Изпрати имейл до преподавателя ми, в който казва, че имам нужда от повече помощ по тази тема“. Това може да направи извикване на функция към `send_email(to: string, body: string)`

- **Създаване на API или запитвания към база данни**. Потребителите могат да намират информация, използвайки естествен език, който се превръща във форматирано запитване или API заявка. Един пример би бил преподавател, който пита „Кои са студентите, които са изпълнили последното задание“ и това може да извика функция на име `get_completed(student_name: string, assignment: int, current_status: string)`

- **Създаване на структурирани данни**. Потребителите могат да вземат блок от текст или CSV и да използват LLM, за да извлекат важна информация от него. Например студент може да конвертира статия от Wikipedia за мирни споразумения, за да създаде AI флашкарти. Това може да стане чрез използване на функция, наречена `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Създаване на първото изикване на функция

Процесът на създаване на извикване на функция включва 3 основни стъпки:

1. **Извикване** на Responses API с лист от вашите функции (инструменти) и съобщение от потребител.
2. **Четене** на отговора от модела, за да се извърши действие, т.е. изпълнение на функция или API заявка.
3. **Правене** на друго извикване към Responses API с отговора от вашата функция, за да използвате тази информация за създаване на отговор към потребителя.

![Поток на LLM](../../../translated_images/bg/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Стъпка 1 – създаване на съобщения

Първата стъпка е да създадем съобщение от потребителя. Може да бъде динамично задавано чрез взимане на стойност от текстово поле или можете да зададете стойност тук. Ако това е първият ви път, когато работите с Responses API, трябва да дефинираме `role` и `content` на съобщението.

`role` може да бъде или `system` (създаване на правила), `assistant` (моделът) или `user` (крайния потребител). За извикване на функции ще зададем това като `user` и примерен въпрос.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Чрез задаване на различни роли, става ясно за LLM дали съобщението е на системата или на потребителя, което помага да се изгради история на разговора, върху която LLM може да надгради.

### Стъпка 2 – създаване на функции

След това, ще дефинираме функция и нейните параметри. Тук ще използваме само една функция, наречена `search_courses`, но можете да създадете и множество функции.

> **Важно**: Функциите са включени в системното съобщение за LLM и ще присъстват в количеството на наличните токени, които имате на разположение.

По-долу създаваме функциите като масив от елементи. Всеки елемент е инструмент във формата на Responses API, с свойства `type`, `name`, `description` и `parameters`:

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

Нека опишем всяка функция по-подробно по-долу:

- `name` – Името на функцията, която искаме да бъде извикана.
- `description` – Описание как функцията работи. Тук е важно да бъдем конкретни и ясни.
- `parameters` – Списък от стойности и формати, които моделът трябва да генерира в отговора си. Масивът с параметри съдържа елементи с следните свойства:
  1. `type` – Типът данни, в който ще се съхраняват свойствата.
  1. `properties` – Списък със специфични стойности, които моделът ще използва за отговора си.
      1. `name` – Ключът е името на свойството, което моделът ще използва във форматирания отговор, например `product`.
      1. `type` – Типът данни на това свойство, например `string`.
      1. `description` – Описание на това конкретно свойство.

Има и опционално свойство `required` – задължително свойство за изпълнение на извикването на функцията.

### Стъпка 3 – Извършване на извикването на функцията

След дефинирането на функцията, трябва да я включим в извикването към Responses API. Това правим, като добавим `tools` към заявката. В този случай `tools=functions`.

Има също опция за задаване на `tool_choice` на `auto`. Това означава, че ще позволим на LLM да избере коя функция да извика на база на съобщението на потребителя вместо ние да я задаваме.

По-долу е код, където извикваме `client.responses.create`, забележете как задаваме `tools=functions` и `tool_choice="auto"` и по този начин даваме възможност на LLM да реши кога да извика функциите, които предоставяме:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Върнатият отговор вече включва елемент `function_call` в `response.output`, който изглежда така:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Тук виждаме как функцията `search_courses` е извикана и с какви аргументи, посочени в свойството `arguments` в JSON отговора.

Заключението е, че LLM успява да намери данните, които да съответстват на аргументите на функцията, докато ги извлича от стойността, подадена към `input` параметъра в извикването на Responses API. По-долу е напомнянето за стойността на `messages`:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Както виждате, `student`, `Azure` и `beginner` са извлечени от `messages` и са зададени като вход към функцията. Използването на функции по този начин е отличен начин за извличане на информация от заявка, но и за предоставяне на структура на LLM и осигуряване на използваемост.

След това трябва да видим как можем да използваме това в нашето приложение.

## Интегриране на извиквания на функции в приложение

След като тествахме форматирания отговор от LLM, сега можем да го интегрираме в приложение.

### Управление на потока

За да интегрираме това в приложението, нека предприемем следните стъпки:

1. Първо, нека извършим извикването към OpenAI услугите и извлечем елементите за извикване на функции от отговора `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Сега ще дефинираме функцията, която ще извика Microsoft Learn API, за да получим списък с курсове:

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

   Обърнете внимание как сега създаваме реална Python функция, която съответства на имената на функциите, въведени в променливата `functions`. Също така изпълняваме истински външни API извиквания, за да получим нужните данни. В този случай се обръщаме към Microsoft Learn API, за да търсим учебни модули.

Добре, създадохме променливи `functions` и съответстваща Python функция, как казваме на LLM как да ги свърже така, че да бъде извикана нашата Python функция?

1. За да проверим дали трябва да извикаме Python функция, трябва да погледнем отговора от LLM и да видим дали има елемент `function_call` и да извикаме посочената функция. Ето как можете да направите тази проверка по-долу:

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

   Тези три реда гарантират, че извличаме името на функцията, аргументите и извършваме извикването:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   По-долу е изходът от изпълнението на нашия код:

   **Изход**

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

1. Сега ще изпратим актуализираното съобщение, `messages` към LLM, за да получим отговор на естествен език вместо форматиран JSON отговор от API.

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

   **Изход**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## Задача

За да продължите своето обучение по Azure OpenAI Function Calling, можете да създадете:

- Повече параметри на функцията, които биха помогнали на учащите да намерят повече курсове.
- Създаване на друг повикване на функция, което приема повече информация от учащия, като техния роден език
- Създаване на обработка на грешки, когато повикването на функцията и/или API повикването не връщат подходящи курсове

Подсказка: Следвайте страницата [Learn API reference documentation](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst), за да видите как и къде са налични тези данни.

## Отлична работа! Продължете пътешествието

След завършване на този урок, разгледайте нашата [Generative AI Learning колекция](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), за да продължите да повишавате знанията си за Generative AI!

Отидете към Урок 12, където ще разгледаме как да [проектираме UX за AI приложения](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->