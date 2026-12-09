# Kuunganisha na mwito wa vitendakazi

[![Kuunganisha na mwito wa vitendakazi](../../../translated_images/sw/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

Kufikia sasa, umejifunza mengi katika masomo yaliyotangulia. Hata hivyo, tunaweza kuboresha zaidi. Mambo tunayoweza kushughulikia ni jinsi ya kupata fomati ya majibu iliyo thabiti zaidi ili kurahisisha kuyatumia majibu hayo katika hatua zinazofuata. Pia, tunaweza kutaka kuongeza data kutoka vyanzo vingine ili kuboresha zaidi programu yetu.

Sura hii inalenga kushughulikia matatizo yaliyotajwa hapo juu.

## Utangulizi

Somo hili litashughulikia:

- Kueleza mwito wa vitendakazi ni nini na matumizi yake.
- Kuunda mwito wa kitendakazi kwa kutumia Azure OpenAI.
- Jinsi ya kuunganisha mwito wa kitendakazi katika programu.

## Malengo ya Kujifunza

Kufikia mwisho wa somo hili, utaweza:

- Kueleza madhumuni ya kutumia mwito wa vitendakazi.
- Kusanidi Mwito wa Kitendakazi kwa kutumia Huduma ya Azure OpenAI.
- Kubuni miito bora ya vitendakazi kwa matumizi ya programu yako.

## Hali: Kuboresha chatbot yetu kwa kutumia vitendakazi

Katika somo hili, tunataka kuunda kipengele kwa ajili ya kampuni yetu changa ya elimu kinachowaruhusu watumiaji kutumia chatbot kutafuta kozi za teknolojia. Tutapendekeza kozi zinazolingana na kiwango cha ujuzi, jukumu la sasa na teknolojia wanayovutiwa nayo.

Ili kukamilisha hali hii, tutatumia mchanganyiko wa:

- `Azure OpenAI` ili kuunda uzoefu wa mazungumzo kwa mtumiaji.
- `Microsoft Learn Catalog API` ili kuwasaidia watumiaji kupata kozi kulingana na ombi la mtumiaji.
- `Function Calling` ili kuchukua swali la mtumiaji na kulituma kwa kitendakazi ili kufanya ombi la API.

Ili kuanza, hebu tuangalie kwa nini tungependa kutumia mwito wa vitendakazi:

## Kwa nini Mwito wa Vitendakazi

Kabla ya mwito wa vitendakazi, majibu kutoka kwa LLM hayakuwa na muundo na hayakuwa thabiti. Watengenezaji walilazimika kuandika msimbo changamano wa uthibitishaji ili kuhakikisha kwamba wangeweza kushughulikia kila tofauti ya jibu. Watumiaji hawakuweza kupata majibu ya maswali kama "Hali ya hewa ya sasa ikoje Stockholm?". Hii ni kwa sababu modeli zilikuwa na kikomo cha muda ambao data yake ilifunzwa.

Mwito wa Vitendakazi ni kipengele cha Huduma ya Azure OpenAI kinachoshughulikia vizuizi vifuatavyo:

- **Fomati thabiti ya majibu**. Tukidhibiti vyema zaidi fomati ya majibu, tunaweza kuyaunganisha kwa urahisi zaidi katika mifumo mingine katika hatua zinazofuata.
- **Data ya nje**. Uwezo wa kutumia data kutoka vyanzo vingine vya programu katika muktadha wa mazungumzo.

## Kuonyesha tatizo kupitia hali

> Tunapendekeza utumie [notebook iliyojumuishwa](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) ikiwa ungependa kuendesha hali iliyo hapa chini. Unaweza pia kusoma tu tunapoonyesha tatizo ambalo vitendakazi vinaweza kusaidia kulitatua.

Hebu tuangalie mfano unaoonyesha tatizo la fomati ya majibu:

Tuseme tunataka kuunda hifadhidata ya data za wanafunzi ili tuweze kuwapendekezea kozi inayowafaa. Hapa chini tuna maelezo mawili ya wanafunzi yanayofanana sana kwa upande wa data iliyomo.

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

   Hapa chini kuna msimbo wa Python wa kusanidi muunganisho wetu kwenye Azure OpenAI. Kwa kuwa tunatumia endpoint ya v1, tunahitaji tu kuweka `api_key` na `base_url` (hakuna `api_version` inayohitajika).

1. Kuunda maelezo mawili ya wanafunzi kwa kutumia vigezo `student_1_description` na `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Tunataka kutuma maelezo ya wanafunzi yaliyo hapo juu kwa LLM ili ichanganue data. Baadaye data hii inaweza kutumiwa katika programu yetu na kutumwa kwa API au kuhifadhiwa kwenye hifadhidata.

1. Hebu tuunde vidokezo viwili vinavyofanana ambavyo vinampa LLM maelekezo kuhusu taarifa tunazotaka:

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

   Vidokezo vilivyo hapo juu vinampa LLM maelekezo ya kutoa taarifa na kurudisha jibu katika fomati ya JSON.

1. Baada ya kusanidi vidokezo na muunganisho kwenye Azure OpenAI, sasa tutatuma vidokezo kwa LLM kwa kutumia `client.responses.create`. Tunahifadhi kidokezo kwenye kigezo cha `input` na kuweka jukumu kuwa `user`. Hii ni kuiga ujumbe unaoandikwa na mtumiaji kwenye chatbot.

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

Sasa tunaweza kutuma maombi yote mawili kwa LLM na kuchunguza jibu tunalopokea kwa kulipata hivi `openai_response1.output_text`.

1. Mwisho, tunaweza kubadilisha jibu kuwa fomati ya JSON kwa kupiga `json.loads`:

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

   Ingawa vidokezo vinafanana na maelezo yanafanana, tunaona thamani za sifa ya `Grades` zimepangwa kwa namna tofauti, kwa kuwa wakati mwingine tunaweza kupata fomati ya `3.7` au `3.7 GPA` kwa mfano.

   Matokeo haya yanatokana na LLM kupokea data isiyo na muundo katika mfumo wa kidokezo kilichoandikwa na pia kurudisha data isiyo na muundo. Tunahitaji fomati yenye muundo ili tujue cha kutarajia tunapohifadhi au kutumia data hii

Basi, tunatatua vipi tatizo la uumbizaji? Kwa kutumia mwito wa vitendakazi, tunaweza kuhakikisha kwamba tunapokea data yenye muundo. Tunapotumia mwito wa vitendakazi, LLM haiiti wala kuendesha vitendakazi vyovyote. Badala yake, tunaunda muundo ambao LLM itafuata katika majibu yake. Kisha tunatumia majibu hayo yenye muundo ili kujua kitendakazi cha kuendesha katika programu zetu.

![mtiririko wa kitendakazi](../../../translated_images/sw/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Kisha tunaweza kuchukua kilichorejeshwa na kitendakazi na kukituma tena kwa LLM. LLM itajibu kwa kutumia lugha ya kawaida ili kujibu swali la mtumiaji.

## Matumizi ya miito ya vitendakazi

Kuna matumizi mengi tofauti ambapo miito ya vitendakazi inaweza kuboresha programu yako, kama vile:

- **Kuita Zana za Nje**. Chatbot ni nzuri katika kutoa majibu kwa maswali ya watumiaji. Kwa kutumia mwito wa vitendakazi, chatbot zinaweza kutumia ujumbe wa watumiaji kukamilisha kazi fulani. Kwa mfano, mwanafunzi anaweza kuiomba chatbot "Nitumie barua pepe kwa mwalimu wangu nikisema nahitaji usaidizi zaidi kuhusu somo hili". Hili linaweza kupiga mwito wa kitendakazi kwa `send_email(to: string, body: string)`

- **Kuunda Maswali ya API au Hifadhidata**. Watumiaji wanaweza kupata taarifa kwa kutumia lugha ya kawaida inayobadilishwa kuwa swali lililopangwa au ombi la API. Mfano wa hili unaweza kuwa mwalimu anayeuliza "Ni wanafunzi gani waliokamilisha kazi ya mwisho" ambalo linaweza kuita kitendakazi kinachoitwa `get_completed(student_name: string, assignment: int, current_status: string)`

- **Kuunda Data Yenye Muundo**. Watumiaji wanaweza kuchukua kipande cha maandishi au CSV na kutumia LLM kutoa taarifa muhimu kutoka humo. Kwa mfano, mwanafunzi anaweza kubadilisha makala ya Wikipedia kuhusu mikataba ya amani na kuunda kadi za kujifunzia za AI. Hili linaweza kufanywa kwa kutumia kitendakazi kinachoitwa `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Kuunda Mwito Wako wa Kwanza wa Kitendakazi

Mchakato wa kuunda mwito wa kitendakazi una hatua kuu 3:

1. **Kupiga** Responses API kwa orodha ya vitendakazi (zana) vyako na ujumbe wa mtumiaji.
2. **Kusoma** jibu la modeli ili kutekeleza kitendo, yaani kuendesha kitendakazi au Kupiga API.
3. **Kupiga** Responses API tena kwa jibu kutoka kwenye kitendakazi chako ili kutumia taarifa hiyo kuunda jibu kwa mtumiaji.

![Mtiririko wa LLM](../../../translated_images/sw/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Hatua ya 1 - kuunda ujumbe

Hatua ya kwanza ni kuunda ujumbe wa mtumiaji. Huu unaweza kuwekwa kwa nguvu kwa kuchukua thamani ya ingizo la maandishi au unaweza kuweka thamani hapa. Ikiwa hii ni mara yako ya kwanza kufanya kazi na Responses API, tunahitaji kufafanua `role` na `content` ya ujumbe.

`role` inaweza kuwa `system` (kuunda kanuni), `assistant` (modeli) au `user` (mtumiaji wa mwisho). Kwa mwito wa vitendakazi, tutaiweka kuwa `user` na kutumia swali la mfano.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Kuweka majukumu tofauti hufafanua wazi kwa LLM ikiwa ni mfumo au mtumiaji anayesema jambo, jambo linalosaidia kujenga historia ya mazungumzo ambayo LLM inaweza kuendeleza.

### Hatua ya 2 - kuunda vitendakazi

Kisha, tutafafanua kitendakazi na vigezo vya kitendakazi hicho. Hapa tutatumia kitendakazi kimoja tu kinachoitwa `search_courses` lakini unaweza kuunda vitendakazi vingi.

> **Muhimu** : Vitendakazi hujumuishwa katika ujumbe wa mfumo unaotumwa kwa LLM na vitahesabiwa katika idadi ya tokeni zinazopatikana kwako.

Hapa chini, tunaunda vitendakazi kama safu ya vipengee. Kila kipengee ni zana katika fomati ya API ya Responses iliyo tambarare, yenye sifa za `type`, `name`, `description` na `parameters`:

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

Hebu tueleze kila kisa cha kitendakazi kwa undani zaidi hapa chini:

- `name` - Jina la kitendakazi tunachotaka kiitwe.
- `description` - Haya ni maelezo ya jinsi kitendakazi kinavyofanya kazi. Ni muhimu kuwa mahususi na wazi hapa.
- `parameters` - Orodha ya thamani na fomati unayotaka modeli itoe katika jibu lake. Safu ya vigezo ina vipengee vyenye sifa zifuatazo:
  1.  `type` - Aina ya data ambayo sifa zitahifadhiwa kama.
  1.  `properties` - Orodha ya thamani mahususi ambazo modeli itatumia katika jibu lake
      1. `name` - Ufunguo ni jina la sifa ambayo modeli itatumia katika jibu lake lililopangwa, kwa mfano, `product`.
      1. `type` - Aina ya data ya sifa hii, kwa mfano, `string`.
      1. `description` - Maelezo ya sifa mahususi.

Pia kuna sifa ya hiari `required` - sifa inayohitajika ili mwito wa kitendakazi ukamilike.

### Hatua ya 3 - Kupiga mwito wa kitendakazi

Baada ya kufafanua kitendakazi, sasa tunahitaji kukijumuisha katika mwito wa Responses API. Tunafanya hivi kwa kuongeza `tools` kwenye ombi. Katika hali hii, `tools=functions`.

Pia kuna chaguo la kuweka `tool_choice` kuwa `auto`. Hii inamaanisha tutaruhusu LLM iamue kitendakazi kipi kiitwe kulingana na ujumbe wa mtumiaji badala ya kukichagua sisi wenyewe.

Hapa chini kuna msimbo wa kupiga `client.responses.create`, angalia jinsi tunavyoweka `tools=functions` na `tool_choice="auto"` na hivyo kuipa LLM chaguo la lini itapiga miito ya vitendakazi tunayoipatia:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Jibu linalorejeshwa sasa linajumuisha kipengee cha `function_call` katika `response.output` kinachoonekana hivi:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Hapa tunaweza kuona kitendakazi `search_courses` kiliitwa na hoja gani kilitumia, kama ilivyoorodheshwa katika sifa ya `arguments` ya jibu la JSON.

Hitimisho: LLM iliweza kupata data inayolingana na hoja za kitendakazi kwa kuitoa kutoka kwenye thamani iliyotolewa kwa kigezo cha `input` katika mwito wa Responses API. Hapa chini kuna ukumbusho wa thamani ya `messages`:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Kama unavyoona, `student`, `Azure` na `beginner` vilitolewa kutoka `messages` na kuwekwa kama ingizo la kitendakazi. Kutumia vitendakazi kwa njia hii ni njia nzuri ya kutoa taarifa kutoka kwenye kidokezo, na pia kuupa LLM muundo na utendakazi unaoweza kutumika tena.

Kisha, tunahitaji kuona jinsi tunavyoweza kutumia hili katika programu yetu.

## Kuunganisha Miito ya Vitendakazi katika Programu

Baada ya kujaribu jibu lililopangwa kutoka kwa LLM, sasa tunaweza kuliunganisha katika programu.

### Kusimamia mtiririko

Ili kuunganisha hili katika programu yetu, hebu tufuate hatua zifuatazo:

1. Kwanza, hebu tupige mwito kwa huduma za OpenAI na tutoe vipengee vya mwito wa kitendakazi kutoka kwenye jibu `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Sasa tutafafanua kitendakazi kitakachopiga mwito kwa Microsoft Learn API ili kupata orodha ya kozi:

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

   Ona jinsi sasa tunavyounda kitendakazi halisi cha Python kinacholingana na majina ya vitendakazi yaliyoletwa kwenye kigezo cha `functions`. Pia tunapiga miito halisi ya API za nje ili kupata data tunayohitaji. Katika hali hii, tunatumia Microsoft Learn API kutafuta moduli za mafunzo.

Sawa, tumeunda vigezo vya `functions` na kitendakazi sambamba cha Python; tunamwambiaje LLM jinsi ya kuvilinganisha ili kitendakazi chetu cha Python kiitwe?

1. Ili kuona kama tunahitaji kuita kitendakazi cha Python, tunahitaji kuchunguza jibu la LLM na kuona kama lina kipengee cha `function_call`, kisha kuita kitendakazi kilichoonyeshwa. Hivi ndivyo unavyoweza kufanya ukaguzi huo hapa chini:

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

   Mistari hii mitatu inahakikisha tunatoa jina la kitendakazi na hoja zake, kisha tunakipiga:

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

1. Sasa tutatuma ujumbe uliosasishwa, `messages` kwa LLM ili tupokee jibu la lugha ya kawaida badala ya jibu lililopangwa katika fomati ya JSON ya API.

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

## Kazi ya Kufanya

Ili kuendelea kujifunza kuhusu Kuita Kazi za Azure OpenAI, unaweza kutengeneza:

- Vigezo zaidi vya kazi vinavyoweza kuwasaidia wanafunzi kupata kozi zaidi.
- Tengeneza mwito mwingine wa kazi unaochukua maelezo zaidi kutoka kwa mwanafunzi, kama vile lugha yake ya asili
- Unda ushughulikiaji wa hitilafu wakati mwito wa kazi na/au mwito wa API haurudishi kozi zozote zinazofaa

Kidokezo: Fuata ukurasa wa [nyaraka za marejeleo za Learn API](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) ili kuona jinsi na mahali ambapo data hii inapatikana.

## Kazi Nzuri! Endelea na Safari

Baada ya kukamilisha somo hili, angalia [mkusanyiko wetu wa Mafunzo ya AI Zalishi](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ili kuendelea kukuza maarifa yako kuhusu AI Zalishi!

Nenda kwenye Somo la 12, ambapo tutaangalia jinsi ya [kubuni UX kwa programu za AI](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->