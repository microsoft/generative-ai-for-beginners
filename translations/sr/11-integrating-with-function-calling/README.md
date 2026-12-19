# Интеграција са позивањем функција

[![Интеграција са позивањем функција](../../../translated_images/sr/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

У претходним лекцијама сте до сада научили доста тога. Ипак, можемо још да унапредимо решење. Једна од ствари којима можемо да се позабавимо јесте како да добијемо доследнији формат одговора, како бисмо лакше могли да обрађујемо одговор у наредним корацима. Такође, можда ћемо желети да додамо податке из других извора и тиме додатно обогатимо нашу апликацију.

Ово поглавље се бави управо наведеним проблемима.

## Увод

У овој лекцији обрадићемо:

- Објаснити шта је позивање функција и у којим случајевима се користи.
- Креирање позива функције помоћу услуге Azure OpenAI.
- Како интегрисати позив функције у апликацију.

## Циљеви учења

До краја ове лекције моћи ћете да:

- Објасните сврху позивања функција.
- Подесите позив функције помоћу услуге Azure OpenAI.
- Осмислите ефикасне позиве функција за случај употребе ваше апликације.

## Сценарио: Унапређивање нашег четбота помоћу функција

У овој лекцији желимо да развијемо функцију за наш образовни стартап која корисницима омогућава да помоћу четбота пронађу техничке курсеве. Препоручиваћемо курсеве који одговарају њиховом нивоу вештина, тренутној улози и технологији која их занима.

Да бисмо остварили овај сценарио, користићемо комбинацију:

- `Azure OpenAI` за креирање разговора са корисником.
- `Microsoft Learn Catalog API` за помоћ корисницима при проналажењу курсева на основу њиховог захтева.
- `Function Calling` за прослеђивање корисничког упита функцији која ће упутити API захтев.

За почетак, погледајмо зашто бисмо уопште желели да користимо позивање функција:

## Зашто користити позивање функција

Пре увођења позивања функција, одговори LLM-а били су неструктурирани и недоследни. Програмери су морали да пишу сложен код за валидацију како би били сигурни да могу да обраде сваку варијанту одговора. Корисници нису могли да добију одговоре на питања попут „Какво је тренутно време у Стокхолму?“. Разлог је то што су модели били ограничени на период у ком су подаци за њихову обуку прикупљени.

Позивање функција је функција услуге Azure OpenAI која превазилази следећа ограничења:

- **Доследан формат одговора**. Ако можемо боље да контролишемо формат одговора, лакше ћемо моћи да га интегришемо у наредним корацима са другим системима.
- **Спољни подаци**. Могућност коришћења података из других извора апликације у контексту разговора.

## Приказ проблема кроз сценарио

> Препоручујемо да користите [приложену свеску](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) ако желите да покренете сценарио у наставку. Можете и само да читате док приказујемо проблем који функције могу да помогну да се реши.

Погледајмо пример који илуструје проблем са форматом одговора:

Рецимо да желимо да направимо базу података о студентима како бисмо могли да им предложимо одговарајући курс. У наставку су два описа студената који су веома слични по подацима које садрже.

1. Успоставите везу са својим ресурсом Azure OpenAI:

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

   У наставку је Python код за конфигурисање везе са услугом Azure OpenAI. Пошто користимо крајњу тачку v1, потребно је само да подесимо `api_key` и `base_url` (није `api_version` потребно).

1. Креирање два описа студената помоћу променљивих `student_1_description` и `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Желимо да LLM-у пошаљемо горенаведене описе студената како би обрадио податке. Ти подаци се касније могу користити у нашој апликацији и послати API-ју или сачувати у бази података.

1. Хајде да креирамо два истоветна упита у којима LLM-у задајемо које нас информације занимају:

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

   Горенаведени упити налажу LLM-у да издвоји информације и врати одговор у JSON формату.

1. Када подесимо упите и везу са услугом Azure OpenAI, послаћемо упите LLM-у помоћу `client.responses.create`. Упит чувамо у променљивој `input` и додељујемо улогу `user`. Овим опонашамо поруку коју корисник шаље четботу.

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

Сада можемо да пошаљемо оба захтева LLM-у и проверимо примљени одговор тако што ћемо га пронаћи на следећи начин `openai_response1.output_text`.

1. На крају, одговор можемо да претворимо у JSON формат позивом `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   Одговор 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   Одговор 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   Иако су упити исти, а описи слични, видимо да су вредности својства `Grades` форматиране на различите начине, јер понекад можемо добити формат `3.7` или `3.7 GPA` на пример.

   До овог резултата долази зато што LLM прима неструктуриране податке у облику писаног упита и такође враћа неструктуриране податке. Потребан нам је структуриран формат како бисмо знали шта да очекујемо приликом чувања или коришћења ових података

Како онда решавамо проблем форматирања? Позивањем функција можемо да обезбедимо да добијемо структуриране податке. При позивању функција, LLM заправо не позива нити покреће функције. Уместо тога, дефинишемо структуру коју LLM треба да прати у својим одговорима. Затим користимо те структуриране одговоре да бисмо знали коју функцију треба да покренемо у својој апликацији.

![Ток функција](../../../translated_images/sr/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Затим можемо да узмемо оно што је функција вратила и пошаљемо то назад LLM-у. LLM ће потом одговорити природним језиком на корисников упит.

## Случајеви употребе позива функција

Постоји много различитих случајева употребе у којима позиви функција могу да унапреде вашу апликацију, на пример:

- **Позивање спољних алата**. Четботови су одлични за пружање одговора на питања корисника. Позивањем функција четботови могу да користе поруке корисника за обављање одређених задатака. На пример, студент може да затражи од четбота: „Пошаљи имејл мом инструктору и реци му да ми је потребна додатна помоћ у вези са овим предметом.“ То може да покрене позив функције за `send_email(to: string, body: string)`

- **Креирање API упита или упита за базу података**. Корисници могу да пронађу информације користећи природни језик, који се затим претвара у форматирани упит или API захтев. На пример, наставник може да затражи „Који студенти су урадили последњи задатак?“, што може да позове функцију под називом `get_completed(student_name: string, assignment: int, current_status: string)`

- **Креирање структурираних података**. Корисници могу да проследе блок текста или CSV датотеку и да помоћу LLM-а из ње издвоје важне информације. На пример, студент може да претвори чланак са Википедије о мировним споразумима у картице за учење које генерише AI. То се може урадити помоћу функције под називом `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Креирање првог позива функције

Креирање позива функције обухвата 3 главна корака:

1. **Позивање** Responses API-ја са листом ваших функција (алата) и корисничком поруком.
2. **Читање** одговора модела ради извршавања неке радње, тј. покретања функције или API позива.
3. **Упућивање** другог позива Responses API-ју са одговором ваше функције, како би се те информације употребиле за креирање одговора кориснику.

![Ток LLM-а](../../../translated_images/sr/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### 1. корак — креирање порука

Први корак је креирање корисничке поруке. Њена вредност може динамички да се додели преузимањем вредности из текстуалног поља за унос, а можете и овде да јој доделите вредност. Ако вам је ово први пут да радите са Responses API-јем, треба да дефинишете `role` и `content` поруке.

Порука `role` може бити `system` (за дефинисање правила), `assistant` (моделу) или `user` (крајњем кориснику). За позивање функција поставићемо ово на `user` и пример питања.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Додељивањем различитих улога LLM-у се јасно ставља до знања да ли нешто говори систем или корисник, што помаже у изградњи историје разговора на коју LLM може да се надовезује.

### 2. корак — креирање функција

Затим ћемо дефинисати функцију и њене параметре. Овде ћемо користити само једну функцију под називом `search_courses` али можете да креирате више функција.

> **Важно** : Функције су укључене у системску поруку упућену LLM-у и урачунавају се у број доступних токена.

У наставку креирамо функције као низ елемената. Сваки елемент је алат у равном формату Responses API-ја, са својствима `type`, `name`, `description` и `parameters`:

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

У наставку ћемо детаљније описати сваку инстанцу функције:

- `name` - Назив функције коју желимо да позовемо.
- `description` - Опис начина на који функција ради. Овде је важно бити прецизан и јасан.
- `parameters` - Листа вредности и формата које желите да модел произведе у свом одговору. Низ параметара садржи елементе са следећим својствима:
  1.  `type` - Тип података у ком ће се чувати својства.
  1.  `properties` - Листа конкретних вредности које ће модел користити у свом одговору
      1. `name` - Кључ је назив својства које ће модел користити у форматираном одговору, на пример, `product`.
      1. `type` - Тип података овог својства, на пример, `string`.
      1. `description` - Опис конкретног својства.

Постоји и опционално својство `required` — својство за обавезна поља која су потребна да би се позив функције довршио.

### 3. корак — упућивање позива функције

Након дефинисања функције, треба да је укључимо у позив Responses API-ју. То радимо додавањем `tools` захтеву. У овом случају `tools=functions`.

Постоји и опција да се постави `tool_choice` на `auto`. То значи да ћемо препустити LLM-у да на основу корисничке поруке одлучи коју функцију треба позвати, уместо да је сами одредимо.

У наставку је код којим упућујемо позив `client.responses.create`, обратите пажњу на то како постављамо `tools=functions` и `tool_choice="auto"` и тиме дајемо LLM-у могућност да одлучи када ће позвати функције које смо му задали:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Одговор који сада добијамо садржи елемент `function_call` у оквиру `response.output` који изгледа овако:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Овде можемо да видимо како је позвана функција `search_courses` и са којим аргументима, наведеним у својству `arguments` JSON одговора.

Закључак је да је LLM успео да пронађе податке који одговарају аргументима функције тако што их је издвојио из вредности прослеђене параметру `input` у позиву Responses API-ју. У наставку је подсетник на вредност `messages` :

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Као што видите, `student`, `Azure` и `beginner` издвојено је из `messages` и прослеђено функцији као улазни податак. Оваква употреба функција одличан је начин за издвајање информација из упита, као и за обезбеђивање структуре за LLM и поновно коришћење функционалности.

Затим треба да видимо како ово можемо да употребимо у својој апликацији.

## Интеграција позива функција у апликацију

Пошто смо тестирали форматирани одговор LLM-а, сада можемо да га интегришемо у апликацију.

### Управљање током

Да бисмо ово интегрисали у апликацију, следимо ове кораке:

1. Прво, упутимо позив услугама OpenAI и издвојимо елементе позива функција из одговора `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Сада ћемо дефинисати функцију која ће позвати Microsoft Learn API да би добила листу курсева:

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

   Обратите пажњу на то да сада креирамо стварну Python функцију која одговара називима функција наведеним у променљивој `functions` . Такође упућујемо стварне спољне API позиве да бисмо преузели потребне податке. У овом случају претражујемо модуле за обуку помоћу API-ја Microsoft Learn.

Добро, направили смо `functions` променљиве и одговарајућу Python функцију; како да кажемо LLM-у да их повеже како би позвао нашу Python функцију?

1. Да бисмо проверили да ли треба да позовемо Python функцију, треба да погледамо одговор LLM-а и утврдимо да ли је његов део елемент `function_call` и да позовемо назначену функцију. У наставку је приказано како можете да обавите поменуту проверу:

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

   Ова три реда кода обезбеђују издвајање назива функције и аргумената, као и упућивање позива:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   У наставку је излаз добијен покретањем нашег кода:

   **Излаз**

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

1. Сада ћемо послати ажурирану поруку, `messages` LLM-у како бисмо добили одговор на природном језику уместо одговора у API JSON формату.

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

   **Излаз**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## Задатак

Да бисте наставили да учите о Azure OpenAI Function Calling, можете да направите:

- Још параметара функције који би могли да помогну полазницима да пронађу још курсева.
- Направите још један позив функције који прикупља више информација од полазника, као што је њихов матерњи језик
- Направите обраду грешака када позив функције и/или позив API-ја не врати одговарајуће курсеве

Савет: Пратите [документацију Learn API reference](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) да бисте видели како и где су ови подаци доступни.

## Одлично урађено! Наставите путовање

Када завршите ову лекцију, погледајте нашу [колекцију за учење генеративне вештачке интелигенције](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) да бисте наставили да унапређујете своје знање о генеративној вештачкој интелигенцији!

Пређите на лекцију 12, где ћемо погледати како да [дизајнирате UX за AI апликације](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->