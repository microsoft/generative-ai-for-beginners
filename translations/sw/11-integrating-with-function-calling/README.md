# Kuunganisha na utendaji wa kuita vitendaji

[![Kuunganisha na utendaji wa kuita vitendaji](../../../translated_images/sw/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

Umejifunza mengi katika masomo yaliyotangulia. Hata hivyo, tunaweza kuboresha zaidi. Baadhi ya mambo tunayoweza kushughulikia ni jinsi ya kupata muundo wa majibu ulio thabiti zaidi, ili iwe rahisi kutumia jibu baadaye. Pia, huenda tukataka kuongeza data kutoka vyanzo vingine ili kuboresha zaidi programu yetu.

Matatizo yaliyotajwa hapo juu ndiyo ambayo sura hii inalenga kushughulikia.

## Utangulizi

Somo hili litashughulikia:

- Kueleza maana ya kuita vitendaji na matumizi yake.
- Kuunda mwito wa kitendaji kwa kutumia Azure OpenAI.
- Jinsi ya kujumuisha mwito wa kitendaji kwenye programu.

## Malengo ya Kujifunza

Mwisho wa somo hili, utaweza:

- Kueleza madhumuni ya kutumia mwito wa kitendaji.
- Kusanidi Mwito wa Kitendaji kwa kutumia Huduma ya Azure OpenAI.
- Kubuni miito ya vitendaji inayofaa kwa matumizi ya programu yako.

## Hali: Kuboresha chatbot yetu kwa kutumia vitendaji

Katika somo hili, tunataka kuunda kipengele cha kampuni yetu changa ya elimu kinachoruhusu watumiaji kutumia chatbot kutafuta kozi za kiufundi. Tutapendekeza kozi zinazolingana na kiwango chao cha ujuzi, jukumu lao la sasa na teknolojia wanayoipenda.

Ili kukamilisha hali hii, tutatumia mchanganyiko wa:

- `Azure OpenAI` ili kuunda mazungumzo ya gumzo kwa mtumiaji.
- `Microsoft Learn Catalog API` ili kuwasaidia watumiaji kupata kozi kulingana na ombi lao.
- `Function Calling` ili kuchukua swali la mtumiaji na kulituma kwenye kitendaji ili kufanya ombi la API.

Ili kuanza, tuangalie kwa nini tungependa kutumia mwito wa kitendaji:

## Kwa Nini Utumie Mwito wa Kitendaji

Kabla ya mwito wa kitendaji, majibu kutoka kwa LLM hayakuwa na muundo na hayakuwa thabiti. Wasanidi walihitajika kuandika msimbo changamano wa uthibitishaji ili kuhakikisha kuwa wangeweza kushughulikia kila aina ya jibu. Watumiaji hawakuweza kupata majibu ya maswali kama "Hali ya hewa ya sasa mjini Stockholm ikoje?" Hii ni kwa sababu miundo ilikuwa na taarifa zilizofika tu wakati data ilipofunzwa.

Mwito wa Kitendaji ni kipengele cha Huduma ya Azure OpenAI kinachoshughulikia mapungufu yafuatayo:

- **Muundo thabiti wa majibu**. Tukiweza kudhibiti vyema muundo wa jibu, tunaweza kuunganisha jibu hilo kwa urahisi zaidi na mifumo mingine baadaye.
- **Data ya nje**. Uwezo wa kutumia data kutoka vyanzo vingine vya programu katika muktadha wa gumzo.

## Kuonyesha tatizo kupitia hali fulani

> Tunapendekeza utumie [daftari lililojumuishwa](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) ikiwa ungependa kuendesha hali iliyo hapa chini. Unaweza pia kusoma tu tunapoonyesha tatizo ambalo vitendaji vinaweza kusaidia kutatua.

Tuangalie mfano unaoonyesha tatizo la muundo wa majibu:

Tuseme tunataka kuunda hifadhidata ya taarifa za wanafunzi ili tuweze kuwashauri kozi zinazowafaa. Hapa chini tuna maelezo mawili ya wanafunzi yanayofanana sana kwa data iliyomo.

1. Unda muunganisho kwenye rasilimali yetu ya Azure OpenAI:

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

   Hapa chini kuna msimbo wa Python wa kusanidi muunganisho wetu kwenye Azure OpenAI. Kwa kuwa tunatumia endpoint ya v1, tunahitaji tu kuweka `api_key` na `base_url` (hakuna `api_version` kinachohitajika).

1. Kuunda maelezo ya wanafunzi wawili kwa kutumia vigezo `student_1_description` na `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Tunataka kutuma maelezo ya wanafunzi yaliyo hapo juu kwa LLM ili ichanganue data hiyo. Baadaye, data hii inaweza kutumika kwenye programu yetu na kutumwa kwa API au kuhifadhiwa kwenye hifadhidata.

1. Hebu tuunde vidokezo viwili vinavyofanana, ambavyo vinaielekeza LLM kuhusu taarifa tunazotaka:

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

   Vidokezo vilivyo hapo juu vinaielekeza LLM kutoa taarifa na kurudisha jibu katika umbizo la JSON.

1. Baada ya kusanidi vidokezo na muunganisho kwenye Azure OpenAI, sasa tutatuma vidokezo hivyo kwa LLM kwa kutumia `client.responses.create`. Tunahifadhi kidokezo katika kigezo cha `input` na kukipa jukumu la `user`. Hii ni kuiga ujumbe ambao mtumiaji anaandika kwa chatbot.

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

Sasa tunaweza kutuma maombi yote mawili kwa LLM na kuchunguza jibu tunalopokea kwa kulipata kama hivi `openai_response1.output_text`.

1. Mwisho, tunaweza kubadilisha jibu kuwa umbizo la JSON kwa kuita `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   Jibu la 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   Jibu la 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   Ingawa vidokezo vinafanana na maelezo yanafanana, tunaona thamani za kipengele cha `Grades` zikiwa na miundo tofauti, kwa kuwa wakati mwingine tunaweza kupata umbizo la `3.7` au `3.7 GPA` kwa mfano.

   Matokeo haya yanatokana na LLM kuchukua data isiyo na muundo katika kidokezo kilichoandikwa na pia kurudisha data isiyo na muundo. Tunahitaji muundo uliopangwa ili tujue tunachopaswa kutarajia tunapohifadhi au kutumia data hii

Basi tunatatua vipi tatizo la uumbizaji? Kwa kutumia mwito wa kitendaji, tunaweza kuhakikisha kuwa tunapokea data iliyopangwa. Tunapotumia mwito wa kitendaji, LLM haiiti wala kuendesha vitendaji vyovyote kwa kweli. Badala yake, tunaunda muundo ambao LLM inapaswa kufuata katika majibu yake. Kisha tunatumia majibu hayo yaliyopangwa kujua ni kitendaji kipi cha kuendesha katika programu zetu.

![mtiririko wa vitendaji](../../../translated_images/sw/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Kisha tunaweza kuchukua matokeo ya kitendaji na kumtumia LLM. LLM itajibu kwa kutumia lugha ya kawaida ili kujibu swali la mtumiaji.

## Matumizi ya miito ya vitendaji

Kuna matumizi mengi tofauti ambapo miito ya vitendaji inaweza kuboresha programu yako, kama vile:

- **Kuita Zana za Nje**. Chatbot ni nzuri katika kujibu maswali ya watumiaji. Kwa kutumia mwito wa kitendaji, chatbot inaweza kutumia ujumbe wa watumiaji kutekeleza kazi fulani. Kwa mfano, mwanafunzi anaweza kuuliza chatbot, "Mtumie mwalimu wangu barua pepe nikisema kwamba ninahitaji msaada zaidi kuhusu somo hili". Hili linaweza kuita kitendaji cha `send_email(to: string, body: string)`

- **Kuunda Maswali ya API au Hifadhidata**. Watumiaji wanaweza kupata taarifa kwa kutumia lugha ya kawaida inayobadilishwa kuwa swali lenye umbizo maalum au ombi la API. Kwa mfano, mwalimu anaweza kuuliza "Ni wanafunzi gani waliokamilisha kazi ya mwisho?" na hilo linaweza kuita kitendaji kinachoitwa `get_completed(student_name: string, assignment: int, current_status: string)`

- **Kuunda Data Iliyopangwa**. Watumiaji wanaweza kuchukua kipande cha maandishi au CSV na kutumia LLM kutoa taarifa muhimu. Kwa mfano, mwanafunzi anaweza kubadilisha makala ya Wikipedia kuhusu mikataba ya amani na kuunda kadi za kujifunzia za AI. Hili linaweza kufanywa kwa kutumia kitendaji kinachoitwa `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Kuunda Mwito Wako wa Kwanza wa Kitendaji

Mchakato wa kuunda mwito wa kitendaji una hatua kuu 3:

1. **Kuita** Responses API kwa orodha ya vitendaji vyako (zana) na ujumbe wa mtumiaji.
2. **Kusoma** jibu la modeli ili kutekeleza kitendo, yaani kutekeleza kitendaji au kuita API.
3. **Kupiga** mwito mwingine kwa Responses API pamoja na jibu kutoka kwa kitendaji chako, ili kutumia taarifa hiyo kuunda jibu kwa mtumiaji.

![Mtiririko wa LLM](../../../translated_images/sw/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Hatua ya 1 - kuunda ujumbe

Hatua ya kwanza ni kuunda ujumbe wa mtumiaji. Unaweza kuuweka kwa nguvu kwa kuchukua thamani kutoka kwenye ingizo la maandishi, au unaweza kuweka thamani hapa. Ikiwa hii ni mara yako ya kwanza kutumia Responses API, tunahitaji kufafanua `role` na `content` ya ujumbe.

Kipengele cha `role` kinaweza kuwa `system` (kuunda sheria), `assistant` (za modeli) au `user` (mtumiaji wa mwisho). Kwa mwito wa kitendaji, tutakiweka kuwa `user` na swali la mfano.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Kwa kuweka majukumu tofauti, LLM inaelewa wazi kama ni mfumo unaosema jambo au ni mtumiaji, jambo linalosaidia kujenga historia ya mazungumzo ambayo LLM inaweza kuendeleza.

### Hatua ya 2 - kuunda vitendaji

Kisha, tutafafanua kitendaji na vigezo vyake. Hapa tutatumia kitendaji kimoja tu kinachoitwa `search_courses` lakini unaweza kuunda vitendaji vingi.

> **Muhimu** : Vitendaji hujumuishwa kwenye ujumbe wa mfumo unaotumwa kwa LLM, na huhesabiwa katika idadi ya tokeni zinazopatikana kwako.

Hapa chini, tunaunda vitendaji kama safu ya vipengee. Kila kipengee ni zana katika umbizo tambarare la Responses API, lenye sifa `type`, `name`, `description` na `parameters`:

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

Hebu tueleze kila kielelezo cha kitendaji kwa undani zaidi hapa chini:

- `name` - Jina la kitendaji tunachotaka kiitwe.
- `description` - Haya ni maelezo ya jinsi kitendaji kinavyofanya kazi. Ni muhimu kuwa mahususi na wazi hapa.
- `parameters` - Orodha ya thamani na umbizo unalotaka modeli izalishe katika jibu lake. Safu ya parameters ina vipengee, na vipengee hivyo vina sifa zifuatazo:
  1.  `type` - Aina ya data ambayo sifa zitahifadhiwa kama.
  1.  `properties` - Orodha ya thamani mahususi ambazo modeli itatumia kwa jibu lake
      1. `name` - Ufunguo ni jina la sifa ambalo modeli itatumia katika jibu lake lenye umbizo maalum, kwa mfano, `product`.
      1. `type` - Aina ya data ya sifa hii, kwa mfano, `string`.
      1. `description` - Maelezo ya sifa mahususi.

Pia kuna sifa ya hiari `required` - sifa ya required ili mwito wa kitendaji ukamilike.

### Hatua ya 3 - Kuita kitendaji

Baada ya kufafanua kitendaji, sasa tunahitaji kukijumuisha kwenye mwito wa Responses API. Tunafanya hivi kwa kuongeza `tools` kwenye ombi. Katika hali hii `tools=functions`.

Pia kuna chaguo la kuweka `tool_choice` kuwa `auto`. Hii inamaanisha tutairuhusu LLM iamue ni kitendaji kipi kinapaswa kuitwa kulingana na ujumbe wa mtumiaji badala ya kukichagua sisi wenyewe.

Hapa chini kuna msimbo wa kuita `client.responses.create`, angalia jinsi tunavyoweka `tools=functions` na `tool_choice="auto"` na hivyo kuipa LLM chaguo la wakati wa kuita vitendaji tunavyoipatia:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Jibu linalorudishwa sasa lina kipengee cha `function_call` katika `response.output` kinachoonekana hivi:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Hapa tunaweza kuona jinsi kitendaji cha `search_courses` kilivyoitwa na hoja zilizotumiwa, kama zilivyoorodheshwa katika sifa ya `arguments` kwenye jibu la JSON.

Hitimisho: LLM iliweza kupata data inayolingana na hoja za kitendaji ilipokuwa ikiitoa kwenye thamani iliyotolewa kwa `input` parameter katika mwito wa Responses API. Hapa chini kuna ukumbusho wa thamani ya `messages` :

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Kama unavyoona, `student`, `Azure` na `beginner` vilitolewa kutoka kwa `messages` na kuwekwa kama ingizo la kitendaji. Kutumia vitendaji kwa njia hii ni njia nzuri ya kutoa taarifa kutoka kwenye kidokezo, lakini pia kuipa LLM muundo na utendaji unaoweza kutumika tena.

Kisha, tunahitaji kuona jinsi tunavyoweza kutumia hili kwenye programu yetu.

## Kuunganisha Miito ya Vitendaji kwenye Programu

Baada ya kupima jibu lenye umbizo maalum kutoka kwa LLM, sasa tunaweza kuliunganisha kwenye programu.

### Kudhibiti mtiririko

Ili kuunganisha hili kwenye programu yetu, tuchukue hatua zifuatazo:

1. Kwanza, tuite huduma za OpenAI na tutoe vipengee vya mwito wa kitendaji kutoka kwenye jibu `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Sasa tutafafanua kitendaji kitakachoiita Microsoft Learn API ili kupata orodha ya kozi:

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

   Angalia kwamba sasa tunaunda kitendaji halisi cha Python kinacholingana na majina ya vitendaji yaliyotambulishwa kwenye kigezo cha `functions` . Pia tunapiga miito halisi ya API za nje ili kupata data tunayohitaji. Katika hali hii, tunatumia Microsoft Learn API kutafuta moduli za mafunzo.

Sawa, kwa hiyo tumeunda `functions` vigezo na kitendaji cha Python kinacholingana. Tunaielezaje LLM jinsi ya kuviunganisha ili kitendaji chetu cha Python kiitwe?

1. Ili kuona kama tunahitaji kuita kitendaji cha Python, tunahitaji kuchunguza jibu la LLM na kuona kama lina kipengee cha `function_call` na kuita kitendaji kilichoonyeshwa. Hivi ndivyo unavyoweza kufanya ukaguzi huo hapa chini:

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

   Mistari hii mitatu inahakikisha kuwa tunatoa jina la kitendaji na hoja zake, kisha tunakitekeleza:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Hapa chini kuna matokeo ya kuendesha msimbo wetu:

   **Matokeo**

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

1. Sasa tutatuma ujumbe uliosasishwa, `messages` kwa LLM ili tuweze kupokea jibu la lugha ya kawaida badala ya jibu la JSON la API.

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

   **Matokeo**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## Kazi ya kujifunza

Ili kuendelea kujifunza kuhusu Azure OpenAI Function Calling, unaweza kuunda:

- Vigezo zaidi vya chaguo za kukokotoa ambavyo vinaweza kuwasaidia wanafunzi kupata kozi zaidi.
- Unda mwito mwingine wa chaguo za kukokotoa unaokusanya maelezo zaidi kutoka kwa mwanafunzi, kama vile lugha yake ya asili
- Unda ushughulikiaji wa hitilafu wakati mwito wa chaguo za kukokotoa/au mwito wa API haurudishi kozi zozote zinazofaa

Kidokezo: Fuata [Hati za marejeleo za Learn API](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) ukurasa ili kuona jinsi na mahali data hii inavyopatikana.

## Kazi nzuri! Endelea na safari

Baada ya kukamilisha somo hili, angalia [mkusanyiko wetu wa kujifunza kuhusu AI zalishi](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ili kuendelea kuongeza maarifa yako kuhusu AI zalishi!

Nenda kwenye Somo la 12, ambapo tutaangalia jinsi ya [kubuni UX kwa programu za AI](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->