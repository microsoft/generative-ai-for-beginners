# Интегриране с извикване на функции

[![Интегриране с извикване на функции](../../../translated_images/bg/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

Досега в предишните уроци научихте доста. Но можем да подобрим нещата още. Някои от проблемите, които можем да решим, са как да получаваме по-последователен формат на отговорите, за да е по-лесно да работим с тях в следващите етапи. Може също да искаме да добавим данни от други източници, за да обогатим допълнително приложението си.

Тази глава разглежда именно споменатите по-горе проблеми.

## Въведение

В този урок ще разгледаме:

- Обяснение какво представлява извикването на функции и какви са приложенията му.
- Създаване на извикване на функция с Azure OpenAI.
- Интегриране на извикване на функция в приложение.

## Цели на обучението

До края на този урок ще можете да:

- Обясните предназначението на извикването на функции.
- Настроите извикване на функция с помощта на услугата Azure OpenAI.
- Проектирате ефективни извиквания на функции за конкретния случай на употреба на приложението си.

## Сценарий: Подобряване на нашия чатбот с функции

В този урок искаме да създадем функция за нашия образователен стартъп, която позволява на потребителите да използват чатбот, за да намират технически курсове. Ще препоръчваме курсове, съобразени с нивото на уменията им, текущата им длъжност и интереса им към определени технологии.

За да изпълним този сценарий, ще използваме комбинация от:

- `Azure OpenAI` за създаване на чат преживяване за потребителя.
- `Microsoft Learn Catalog API` за подпомагане на потребителите при намирането на курсове въз основа на заявката им.
- `Function Calling` за предаване на потребителската заявка към функция, която да изпрати API заявката.

Нека започнем, като разгледаме защо изобщо бихме искали да използваме извикване на функции:

## Защо да използваме извикване на функции

Преди въвеждането на извикването на функции отговорите на LLM бяха неструктурирани и непоследователни. Разработчиците трябваше да пишат сложен код за валидиране, за да се уверят, че могат да обработят всеки вариант на отговор. Потребителите не можеха да получат отговори на въпроси като „Какво е времето в момента в Стокхолм?“. Това е така, защото моделите бяха ограничени до данните, с които са били обучени.

Извикването на функции е функция на услугата Azure OpenAI, която преодолява следните ограничения:

- **Последователен формат на отговорите**. Ако можем да контролираме по-добре формата на отговора, ще можем по-лесно да го интегрираме в следващите етапи с други системи.
- **Външни данни**. Възможност за използване в контекста на чата на данни от други източници в приложението.

## Илюстриране на проблема чрез сценарий

> Препоръчваме ви да използвате [включения бележник](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) ако искате да изпълните сценария по-долу. Можете и просто да проследите обяснението, докато илюстрираме проблем, който може да бъде решен с помощта на функции.

Нека разгледаме пример, който илюстрира проблема с формата на отговорите:

Да предположим, че искаме да създадем база данни с информация за ученици, за да можем да им предложим подходящия курс. По-долу са представени две описания на ученици, които съдържат много сходни данни.

1. Създайте връзка към ресурса ни в Azure OpenAI:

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

   По-долу е даден Python код за конфигуриране на връзката ни с Azure OpenAI. Тъй като използваме крайната точка v1, трябва само да зададем `api_key` и `base_url` (не `api_version` е необходим).

1. Създаване на две описания на ученици с помощта на променливи `student_1_description` и `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Искаме да изпратим описанията на учениците по-горе към LLM, за да анализира данните. По-късно тези данни могат да бъдат използвани в приложението ни и изпратени към API или съхранени в база данни.

1. Нека създадем две еднакви подкани, в които посочваме на LLM каква информация ни интересува:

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

   Горните подкани указват на LLM да извлече информация и да върне отговора във формат JSON.

1. След като настроихме подканите и връзката с Azure OpenAI, сега ще изпратим подканите до LLM, като използваме `client.responses.create`. Съхраняваме подканата в променливата `input` и задаваме ролята на `user`. Така симулираме съобщение, което потребител пише на чатбот.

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

Сега можем да изпратим и двете заявки до LLM и да разгледаме получения отговор, като го извлечем по следния начин `openai_response1.output_text`.

1. Накрая можем да преобразуваме отговора във формат JSON, като извикаме `json.loads`:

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

   Макар подканите да са еднакви, а описанията да си приличат, виждаме, че стойностите на свойството `Grades` са форматирани по различен начин, тъй като понякога форматът може да бъде `3.7` или `3.7 GPA` например.

   Този резултат се дължи на това, че LLM приема неструктурирани данни под формата на писмена подкана и също връща неструктурирани данни. Нуждаем се от структуриран формат, за да знаем какво да очакваме, когато съхраняваме или използваме тези данни

Как тогава да решим проблема с форматирането? Използвайки извикване на функции, можем да гарантираме, че ще получим структурирани данни. При извикването на функции LLM всъщност не извиква и не изпълнява никакви функции. Вместо това създаваме структура, която LLM да следва в отговорите си. След това използваме тези структурирани отговори, за да определим коя функция да изпълним в приложението си.

![поток на функциите](../../../translated_images/bg/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

След това можем да вземем върнатото от функцията и да го изпратим обратно към LLM. Тогава LLM ще отговори на потребителската заявка на естествен език.

## Случаи на употреба на извикванията на функции

Има много различни случаи на употреба, при които извикванията на функции могат да подобрят приложението ви, например:

- **Извикване на външни инструменти**. Чатботовете са чудесни за отговаряне на въпросите на потребителите. С помощта на извикване на функции те могат да използват съобщенията от потребителите, за да изпълняват определени задачи. Например ученик може да поиска от чатбота: „Изпрати имейл на преподавателя ми, че имам нужда от допълнителна помощ по този предмет“. Това може да задейства извикване на функция за `send_email(to: string, body: string)`

- **Създаване на API заявки или заявки към база данни**. Потребителите могат да намират информация на естествен език, който се преобразува във форматирана заявка или API заявка. Например преподавател може да попита: „Кои ученици са изпълнили последната задача?“, което може да извика функция с името `get_completed(student_name: string, assignment: int, current_status: string)`

- **Създаване на структурирани данни**. Потребителите могат да подадат блок текст или CSV и да използват LLM, за да извлекат важната информация. Например ученик може да преобразува статия от Wikipedia за мирни споразумения в генерирани с ИИ учебни флашкарти. Това може да се направи с помощта на функция с името `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Създаване на първото ви извикване на функция

Процесът на създаване на извикване на функция включва 3 основни стъпки:

1. **Извикване** на Responses API със списък от ваши функции (инструменти) и потребителско съобщение.
2. **Четене** на отговора на модела, за да се извърши действие, например изпълнение на функция или API извикване.
3. **Изпращане** на друго извикване към Responses API с отговора от функцията ви, за да използвате тази информация за създаване на отговор към потребителя.

![Поток на LLM](../../../translated_images/bg/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Стъпка 1 – създаване на съобщения

Първата стъпка е да създадете потребителско съобщение. То може да бъде зададено динамично чрез стойността от текстово поле за въвеждане или можете да зададете стойност тук. Ако използвате Responses API за първи път, трябва да дефинираме `role` и `content` на съобщението.

Полето `role` може да бъде `system` (за създаване на правила), `assistant` (за модела) или `user` (за крайния потребител). При извикване на функции задаваме това като `user` и примерен въпрос.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Задаването на различни роли дава яснота на LLM дали говори системата или потребителят и помага за изграждането на история на разговора, върху която LLM може да надгражда.

### Стъпка 2 – създаване на функции

След това ще дефинираме функция и нейните параметри. Тук ще използваме само една функция, наречена `search_courses` , но можете да създадете няколко функции.

> **Важно** : функциите се включват в системното съобщение към LLM и заемат част от наличния брой токени.

По-долу създаваме функциите като масив от елементи. Всеки елемент е инструмент във формата на плоския Responses API, със свойства `type`, `name`, `description` и `parameters`:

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

Нека разгледаме по-подробно всеки екземпляр на функция:

- `name` - Името на функцията, която искаме да бъде извикана.
- `description` - Описание на начина на работа на функцията. Тук е важно да сме конкретни и ясни.
- `parameters` - Списък със стойности и формат, които искаме моделът да създаде в отговора си. Масивът от параметри се състои от елементи със следните свойства:
  1.  `type` - Типът данни, в който ще се съхраняват стойностите на свойствата.
  1.  `properties` - Списък с конкретните стойности, които моделът ще използва в отговора си
      1. `name` - Ключът е името на свойството, което моделът ще използва във форматирания си отговор, например `product`.
      1. `type` - Типът данни на това свойство, например `string`.
      1. `description` - Описание на конкретното свойство.

Има и незадължително свойство `required` - Свойство required, необходимо за изпълнението на извикването на функцията.

### Стъпка 3 – извикване на функцията

След като дефинирахме функция, трябва да я включим в извикването към Responses API. Правим това, като добавяме `tools` към заявката. В този случай `tools=functions`.

Има и опция за задаване на `tool_choice` на `auto`. Това означава, че ще оставим LLM да реши коя функция да бъде извикана въз основа на потребителското съобщение, вместо да избираме функцията сами.

По-долу е даден код, с който извикваме `client.responses.create`, обърнете внимание, че задаваме `tools=functions` и `tool_choice="auto"` и така даваме на LLM възможност да избира кога да извика предоставените от нас функции:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Върнатият отговор вече включва елемент `function_call` в `response.output` със следния вид:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Тук виждаме, че функцията `search_courses` е извикана и с какви аргументи, посочени в свойството `arguments` на отговора във формат JSON.

LLM успя да установи, че данните отговарят на аргументите на функцията, като ги извлече от стойността, предоставена за параметъра `input` в извикването към Responses API. По-долу е напомняне за стойността `messages` :

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Както виждате, `student`, `Azure` и `beginner` бяха извлечени от `messages` и зададени като входни данни за функцията. Използването на функции по този начин е чудесен метод за извличане на информация от подкана, който също така осигурява структура за LLM и функционалност, подходяща за многократна употреба.

След това трябва да видим как можем да използваме това в приложението си.

## Интегриране на извиквания на функции в приложение

След като изпробвахме форматирания отговор от LLM, вече можем да интегрираме това в приложение.

### Управление на потока

За да интегрираме това в приложението си, нека изпълним следните стъпки:

1. Първо, нека изпратим заявката към услугите на OpenAI и извлечем елементите за извикване на функции от отговора `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Сега ще дефинираме функцията, която ще извика Microsoft Learn API, за да получи списък с курсове:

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

   Обърнете внимание, че сега създаваме действителна функция на Python, съответстваща на имената на функциите, въведени в променливата `functions` . Също така изпращаме реални заявки към външен API, за да получим нужните данни. В този случай използваме Microsoft Learn API за търсене на обучителни модули.

Добре, създадохме променливи `functions` и съответстваща функция на Python. Как да укажем на LLM как да свърже тези две неща, за да бъде извикана функцията ни на Python?

1. За да разберем дали трябва да извикаме функция на Python, трябва да разгледаме отговора на LLM и да проверим дали съдържа елемент `function_call` и да извикаме посочената функция. Ето как можете да извършите тази проверка:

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

   Тези три реда гарантират, че ще извлечем името на функцията и аргументите и ще я извикаме:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   По-долу е показан резултатът от изпълнението на кода ни:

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

1. Сега ще изпратим актуализираното съобщение, `messages` до LLM, за да получим отговор на естествен език, а не отговор във формат JSON от API.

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

## Задание

За да продължите обучението си по извикване на функции в Azure OpenAI, можете да създадете:

- Още параметри на функцията, които биха могли да помогнат на учащите да откриват още курсове.
- Създайте друго извикване на функция, което получава повече информация от учащия, например родния му език
- Създайте обработка на грешки, когато извикването на функцията и/или извикването на API не връщат подходящи курсове

Подсказка: Следвайте [справочната документация за Learn API](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) страница, за да видите как и къде са налични тези данни.

## Чудесна работа! Продължете пътешествието

След като завършите този урок, разгледайте нашата [колекция за обучение по генеративен ИИ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) за да продължите да задълбочавате познанията си за генеративния ИИ!

Преминете към урок 12, където ще разгледаме как да [проектирате UX за приложения с ИИ](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->