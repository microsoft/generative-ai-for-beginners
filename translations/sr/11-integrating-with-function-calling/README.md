# Integracija sa pozivanjem funkcija

[![Integracija sa pozivanjem funkcija](../../../translated_images/sr/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

До сада сте доста научили у претходним лекцијама. Ипак, можемо и додатно да унапредимо решење. Неке ствари којима можемо да се позабавимо су како да добијемо доследнији формат одговора, како бисмо лакше могли да га користимо у наредним корацима. Такође, можда бисмо желели да додамо податке из других извора како бисмо додатно обогатили нашу апликацију.

Ово поглавље се бави управо поменутим проблемима.

## Увод

У овој лекцији обрадићемо:

- Објаснићемо шта је позивање функција и који су његови случајеви употребе.
- Креирање позива функције помоћу услуге Azure OpenAI.
- Како интегрисати позив функције у апликацију.

## Циљеви учења

До краја ове лекције моћи ћете да:

- Објасните сврху коришћења позивања функција.
- Подесите позив функције помоћу услуге Azure OpenAI.
- Осмислите ефикасне позиве функција за случај употребе ваше апликације.

## Сценарио: Унапређење нашег чет-бота помоћу функција

У овој лекцији желимо да направимо функцију за наше образовно стартап предузеће која корисницима омогућава да помоћу чет-бота пронађу техничке курсеве. Препоручиваћемо курсеве који одговарају њиховом нивоу вештина, тренутној улози и технологији која их занима.

Да бисмо довршили овај сценарио, користићемо комбинацију:

- `Azure OpenAI` за креирање чет искуства за корисника.
- `Microsoft Learn Catalog API` за помоћ корисницима при проналажењу курсева на основу њиховог захтева.
- `Function Calling` за преузимање упита корисника и његово слање функцији ради упућивања API захтева.

За почетак, погледајмо зашто бисмо уопште желели да користимо позивање функција:

## Зашто позивање функција

Пре увођења позивања функција, одговори LLM-а били су неструктурирани и недоследни. Програмери су морали да пишу сложен код за валидацију како би били сигурни да могу да обраде сваку варијанту одговора. Корисници нису могли да добију одговоре попут „Какво је тренутно време у Стокхолму?“. Разлог за то је што су модели били ограничени на период у ком су подаци за њихову обуку били доступни.

Позивање функција је функција услуге Azure OpenAI која превазилази следећа ограничења:

- **Доследан формат одговора**. Ако можемо боље да контролишемо формат одговора, лакше ћемо га интегрисати са другим системима у наредним корацима.
- **Спољни подаци**. Могућност коришћења података из других извора апликације у контексту ћаскања.

## Илустрација проблема помоћу сценарија

> Препоручујемо да користите [приложену бележницу](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) ако желите да покренете сценарио у наставку. Можете и само да пратите текст док покушавамо да илуструјемо проблем у чијем решавању функције могу да помогну.

Погледајмо пример који илуструје проблем са форматом одговора:

Рецимо да желимо да направимо базу података о ученицима како бисмо могли да им предложимо одговарајући курс. У наставку имамо два описа ученика који садрже веома сличне податке.

1. Успоставите везу са нашим Azure OpenAI ресурсом:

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

   У наставку је дат Python код за подешавање везе са услугом Azure OpenAI. Пошто користимо крајњу тачку v1, потребно је да подесимо само `api_key` и `base_url` (није потребан `api_version`).

1. Креирајте два описа ученика помоћу променљивих `student_1_description` и `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Желимо да пошаљемо горенаведене описе ученика LLM-у како би обрадио податке. Ови подаци касније могу да се користе у нашој апликацији, пошаљу API-ју или сачувају у бази података.

1. Креирајмо два идентична упита у којима LLM-у задајемо инструкције о томе које нас информације занимају:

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

   Горенаведени упити задају LLM-у инструкције да издвоји информације и врати одговор у JSON формату.

1. Након подешавања упита и везе са услугом Azure OpenAI, сада ћемо послати упите LLM-у користећи `client.responses.create`. Упит чувамо у променљивој `input` и додељујемо му улогу `user`. Тако опонашамо поруку коју корисник уписује у чет-бот.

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

Сада можемо да пошаљемо оба захтева LLM-у и испитамо добијени одговор тако што ћемо га пронаћи на следећи начин `openai_response1.output_text`.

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

   Иако су упити исти, а описи слични, видимо да су вредности својства `Grades` различито форматиране, јер понекад можемо да добијемо формат `3.7` или, на пример, `3.7 GPA`.

   Овај резултат настаје зато што LLM преузима неструктуриране податке у виду написаног упита и такође враћа неструктуриране податке. Потребан нам је структуриран формат како бисмо знали шта да очекујемо када чувамо или користимо ове податке

Како онда решавамо проблем форматирања? Коришћењем позивања функција можемо да обезбедимо да добијемо структуриране податке. При коришћењу позивања функција, LLM заправо не позива нити покреће функције. Уместо тога, креирамо структуру коју LLM треба да прати приликом састављања одговора. Затим користимо те структуриране одговоре да бисмо знали коју функцију треба да покренемо у својим апликацијама.

![Ток функције](../../../translated_images/sr/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Затим можемо да преузмемо оно што функција врати и пошаљемо то назад LLM-у. LLM ће затим одговорити природним језиком како би одговорио на упит корисника.

## Случајеви употребе позива функција

Постоји много различитих случајева употребе у којима позиви функција могу да унапреде вашу апликацију, као што су:

- **Позивање спољних алата**. Чет-ботови су одлични у пружању одговора на питања корисника. Коришћењем позивања функција, чет-ботови могу да користе поруке корисника за обављање одређених задатака. На пример, ученик може да затражи од чет-бота: „Пошаљи имејл мом инструктору и реци да ми је потребна додатна помоћ око овог предмета“. Ово може да покрене позив функције `send_email(to: string, body: string)`

- **Креирање API упита или упита бази података**. Корисници могу да пронађу информације користећи природни језик који се претвара у форматирани упит или API захтев. Пример за то би био наставник који пита: „Који ученици су завршили последњи задатак?“, чиме би могао да се покрене позив функције под називом `get_completed(student_name: string, assignment: int, current_status: string)`

- **Креирање структурираних података**. Корисници могу да узму блок текста или CSV датотеку и употребе LLM за издвајање важних информација. На пример, ученик може да претвори чланак са Википедије о мировним споразумима у AI картице за учење. То може да се уради помоћу функције под називом `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Креирање првог позива функције

Процес креирања позива функције обухвата 3 главна корака:

1. **Позивање** API-ја Responses са листом ваших функција (алата) и корисничком поруком.
2. **Читање** одговора модела ради обављања неке радње, нпр. извршавања функције или API позива.
3. **Упућивање** још једног позива API-ју Responses са одговором ваше функције како би се те информације употребиле за састављање одговора кориснику.

![Ток LLM-а](../../../translated_images/sr/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Корак 1 — креирање порука

Први корак је креирање корисничке поруке. Њој можете динамички да доделите вредност из уноса текста или да јој овде доделите вредност. Ако вам је ово први пут да радите са API-јем Responses, потребно је да дефинишете `role` и `content` поруке.

`role` може да буде `system` (за креирање правила), `assistant` (модел) или `user` (крајњи корисник). За позивање функција доделићемо јој вредност `user` и пример питања.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Додељивањем различитих улога LLM-у јасно стављамо до знања да ли нешто говори систем или корисник, што помаже у изградњи историје разговора на којој LLM може да надограђује своје одговоре.

### Корак 2 — креирање функција

Затим ћемо дефинисати функцију и њене параметре. Овде ћемо користити само једну функцију под називом `search_courses`, али можете да креирате више функција.

> **Важно** : Функције су укључене у системску поруку LLM-у и рачунају се у расположиви број токена.

У наставку креирамо функције као низ ставки. Свака ставка је алат у равном формату API-ја Responses, са својствима `type`, `name`, `description` и `parameters`:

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

У наставку детаљније описујемо сваку инстанцу функције:

- `name` - Назив функције коју желимо да позовемо.
- `description` - Опис начина на који функција ради. Важно је да буде прецизан и јасан.
- `parameters` - Листа вредности и формата које желите да модел произведе у свом одговору. Низ параметара састоји се од ставки које имају следећа својства:
  1.  `type` - Тип података у ком ће се чувати својства.
  1.  `properties` - Листа конкретних вредности које ће модел користити за свој одговор
      1. `name` - Кључ је назив својства које ће модел користити у форматираном одговору, на пример, `product`.
      1. `type` - Тип података овог својства, на пример, `string`.
      1. `description` - Опис конкретног својства.

Постоји и опционално својство `required` — обавезно својство да би позив функције могао да се доврши.

### Корак 3 — упућивање позива функције

Након дефинисања функције, треба да је укључимо у позив API-ју Responses. То радимо тако што захтеву додамо `tools`. У овом случају, `tools=functions`.

Постоји и опција да се `tool_choice` постави на `auto`. То значи да ћемо препустити LLM-у да на основу корисничке поруке одлучи коју функцију треба позвати, уместо да је сами доделимо.

У наставку је код у ком позивамо `client.responses.create`. Обратите пажњу на то како постављамо `tools=functions` и `tool_choice="auto"`, чиме LLM-у дајемо могућност да одлучи када ће позвати функције које смо му понудили:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Добијени одговор сада садржи ставку `function_call` у `response.output`, која изгледа овако:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Овде видимо да је позвана функција `search_courses` и са којим аргументима, наведеним у својству `arguments` JSON одговора.

LLM је успео да пронађе податке који одговарају аргументима функције тако што их је издвојио из вредности наведене у параметру `input` позива API-ја Responses. У наставку је подсетник на вредност `messages`:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Као што видите, `student`, `Azure` и `beginner` издвојени су из `messages` и постављени као улазни подаци функције. Овакво коришћење функција је одличан начин за издвајање информација из упита, али и за обезбеђивање структуре за LLM и поновну употребу функционалности.

Затим треба да видимо како ово можемо да користимо у својој апликацији.

## Интеграција позива функција у апликацију

Након што смо тестирали форматирани одговор LLM-а, сада можемо да га интегришемо у апликацију.

### Управљање током

Да бисмо ово интегрисали у нашу апликацију, предузмимо следеће кораке:

1. Прво упутимо позив услугама OpenAI и издвојимо ставке позива функција из одговора `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Сада ћемо дефинисати функцију која ће позвати API Microsoft Learn да би преузела листу курсева:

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

   Обратите пажњу на то да сада креирамо праву Python функцију која одговара називима функција уведеним у променљивој `functions`. Такође упућујемо стварне позиве спољном API-ју како бисмо преузели потребне податке. У овом случају позивамо API Microsoft Learn да бисмо претражили модуле за обуку.

У реду, креирали смо променљиве `functions` и одговарајућу Python функцију. Како да кажемо LLM-у како да их повеже тако да се позове наша Python функција?

1. Да бисмо проверили да ли треба да позовемо Python функцију, морамо да погледамо одговор LLM-а и видимо да ли садржи ставку `function_call`, па да позовемо означену функцију. У наставку је приказано како можете да обавите ову проверу:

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

   Ова три реда осигуравају да издвојимо назив функције и аргументе, а затим упутимо позив:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   У наставку је излаз након покретања нашег кода:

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

1. Сада ћемо послати ажурирану поруку, `messages`, LLM-у како бисмо добили одговор природним језиком уместо одговора форматираног као API JSON.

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

Да бисте наставили да учите о позивању функција у Azure OpenAI-ју, можете да направите:

- Више параметара функције који би могли да помогну полазницима да пронађу још курсева.
- Још један позив функције који преузима више информација о полазнику, као што је његов матерњи језик
- Обраду грешака за случај када позив функције и/или API позив не врати ниједан одговарајући курс

Савет: Пратите страницу [референтне документације за Learn API](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) да бисте видели како и где су ови подаци доступни.

## Одлично! Наставите путовање

Када завршите ову лекцију, погледајте нашу [колекцију материјала за учење о генеративној вештачкој интелигенцији](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) да бисте наставили да унапређујете своје знање о генеративној вештачкој интелигенцији!

Пређите на лекцију 12, где ћемо погледати како да [дизајнирате корисничко искуство за апликације вештачке интелигенције](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->