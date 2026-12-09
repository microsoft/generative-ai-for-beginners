# Pagsasama sa pagtawag ng function

[![Pagsasama sa pagtawag ng function](../../../translated_images/tl/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

Marami ka nang natutuhan sa mga nakaraang aralin. Gayunpaman, maaari pa nating pagbutihin ito. May ilang bagay tayong maaaring tugunan, gaya ng kung paano makakakuha ng mas pare-parehong format ng tugon para mas madaling magamit ang tugon sa mga susunod na hakbang. Maaari rin tayong magdagdag ng data mula sa iba pang mga source para higit pang mapahusay ang ating application.

Ang mga problemang nabanggit sa itaas ang siyang tutugunan ng kabanatang ito.

## Panimula

Tatalakayin sa araling ito ang:

- Ipaliwanag kung ano ang pagtawag ng function at ang mga gamit nito.
- Gumawa ng function call gamit ang Azure OpenAI.
- Paano isasama ang function call sa isang application.

## Mga Layunin sa Pagkatuto

Sa pagtatapos ng araling ito, magagawa mong:

- Ipaliwanag ang layunin ng paggamit ng pagtawag ng function.
- I-setup ang Function Call gamit ang Azure OpenAI Service.
- Magdisenyo ng mga epektibong function call para sa gamit ng iyong application.

## Sitwasyon: Pagpapahusay sa ating chatbot gamit ang mga function

Para sa araling ito, gusto nating bumuo ng feature para sa ating startup sa edukasyon na nagbibigay-daan sa mga user na gumamit ng chatbot para maghanap ng mga kursong teknikal. Magrerekomenda tayo ng mga kursong babagay sa antas ng kasanayan, kasalukuyang posisyon, at teknolohiyang kinaiinteresan nila.

Para makumpleto ang sitwasyong ito, gagamit tayo ng kombinasyon ng:

- `Azure OpenAI` para gumawa ng karanasan sa chat para sa user.
- `Microsoft Learn Catalog API` para tulungan ang mga user na maghanap ng mga kurso batay sa kahilingan ng user.
- `Function Calling` para kunin ang query ng user at ipadala ito sa isang function para gawin ang kahilingan sa API.

Para makapagsimula, tingnan natin kung bakit natin gugustuhing gumamit ng pagtawag ng function:

## Bakit gagamit ng Pagtawag ng Function

Bago nagkaroon ng pagtawag ng function, walang istruktura at hindi pare-pareho ang mga tugon mula sa isang LLM. Kinailangang magsulat ang mga developer ng masalimuot na code sa validation para matiyak na kaya nilang pangasiwaan ang bawat pagkakaiba-iba ng tugon. Hindi makakuha ng mga sagot ang mga user sa mga tanong na gaya ng "Ano ang kasalukuyang lagay ng panahon sa Stockholm?". Ito ay dahil limitado ang mga modelo sa panahong sinanay ang data.

Isang feature ng Azure OpenAI Service ang Function Calling na tumutugon sa mga sumusunod na limitasyon:

- **Pare-parehong format ng tugon**. Kung mas makokontrol natin ang format ng tugon, mas madali nating maisasama ang tugon sa mga susunod na hakbang sa iba pang system.
- **Panlabas na data**. Kakayahang gumamit ng data mula sa iba pang source ng isang application sa konteksto ng chat.

## Paglalarawan sa problema sa pamamagitan ng isang sitwasyon

> Inirerekomenda naming gamitin mo ang [kasamang notebook](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) kung gusto mong patakbuhin ang sitwasyon sa ibaba. Maaari mo ring basahin na lang ito habang inilalarawan namin ang isang problemang makatutulong lutasin ng mga function.

Tingnan natin ang halimbawang naglalarawan sa problema sa format ng tugon:

Ipagpalagay na gusto nating gumawa ng database ng data ng mag-aaral para makapagmungkahi tayo sa kanila ng angkop na kurso. Nasa ibaba ang dalawang paglalarawan ng mga mag-aaral na halos magkapareho ang nilalaman ng data.

1. Gumawa ng koneksyon sa ating Azure OpenAI resource:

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

   Nasa ibaba ang ilang Python code para i-configure ang ating koneksyon sa Azure OpenAI. Dahil ginagamit natin ang v1 endpoint, kailangan lang nating itakda ang `api_key` at `base_url` (hindi kailangan ang `api_version`).

1. Gumawa ng dalawang paglalarawan ng mag-aaral gamit ang mga variable na `student_1_description` at `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Gusto nating ipadala sa isang LLM ang mga paglalarawan ng mag-aaral sa itaas para ma-parse ang data. Magagamit ang data na ito sa ating application sa susunod at maipapadala sa isang API o maiimbak sa isang database.

1. Gumawa tayo ng dalawang magkaparehong prompt kung saan itinuturo natin sa LLM kung anong impormasyon ang gusto nating makuha:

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

   Inuutusan ng mga prompt sa itaas ang LLM na kumuha ng impormasyon at ibalik ang tugon sa JSON format.

1. Pagkatapos i-setup ang mga prompt at ang koneksyon sa Azure OpenAI, ipapadala na natin ang mga prompt sa LLM gamit ang `client.responses.create`. Iniimbak natin ang prompt sa variable na `input` at itinatalaga ang role na `user`. Ginagawa natin ito para gayahin ang mensaheng isinusulat ng isang user sa chatbot.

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

Ngayon ay maaari na nating ipadala ang dalawang kahilingan sa LLM at suriin ang tugong matatanggap natin sa pamamagitan ng paghahanap nito gaya nito `openai_response1.output_text`.

1. Panghuli, maaari nating i-convert ang tugon sa JSON format sa pamamagitan ng pagtawag sa `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   Tugon 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   Tugon 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   Kahit magkapareho ang mga prompt at magkahawig ang mga paglalarawan, makikita nating magkaiba ang format ng mga value ng property na `Grades`; halimbawa, maaari nating makuha ang format na `3.7` o `3.7 GPA`.

   Ito ang kinalabasan dahil kumukuha ang LLM ng walang istrukturang data mula sa nakasulat na prompt at nagbabalik din ito ng walang istrukturang data. Kailangan natin ng may-istrukturang format para malaman natin kung ano ang aasahan kapag iniimbak o ginagamit ang data na ito

Kung gayon, paano natin lulutasin ang problema sa pag-format? Sa paggamit ng pagtawag ng function, matitiyak nating makakakuha tayo ng may-istrukturang data. Kapag gumagamit ng pagtawag ng function, hindi talaga tumatawag o nagpapatakbo ng anumang function ang LLM. Sa halip, gumagawa tayo ng istrukturang susundin ng LLM para sa mga tugon nito. Pagkatapos ay ginagamit natin ang mga nakaayos na tugong iyon para malaman kung aling function ang patatakbuhin sa ating mga application.

![daloy ng function](../../../translated_images/tl/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Pagkatapos, maaari nating kunin ang ibinalik ng function at ipadala ito pabalik sa LLM. Sasagot naman ang LLM gamit ang natural na wika para sagutin ang query ng user.

## Mga Gamit ng mga function call

Maraming iba't ibang gamit ang mga function call na makapagpapahusay sa app mo, gaya ng:

- **Pagtawag sa mga Panlabas na Tool**. Mahusay ang mga chatbot sa pagsagot sa mga tanong ng user. Sa paggamit ng pagtawag ng function, magagamit ng mga chatbot ang mga mensahe ng user para kumpletuhin ang ilang partikular na gawain. Halimbawa, maaaring hilingin ng isang mag-aaral sa chatbot na "Magpadala ng email sa aking instructor para sabihing kailangan ko ng higit pang tulong sa paksang ito". Maaari itong gumawa ng function call sa `send_email(to: string, body: string)`

- **Paggawa ng mga Query sa API o Database**. Makakahanap ng impormasyon ang mga user gamit ang natural na wika na nako-convert sa naka-format na query o kahilingan sa API. Halimbawa nito ang gurong nagtatanong ng "Sino-sino ang mga mag-aaral na nakatapos sa huling takdang-aralin" na maaaring tumawag sa function na pinangalanang `get_completed(student_name: string, assignment: int, current_status: string)`

- **Paglikha ng May-istrukturang Data**. Maaaring gumamit ang mga user ng LLM para kumuha ng mahalagang impormasyon mula sa isang bloke ng teksto o CSV. Halimbawa, maaaring i-convert ng isang mag-aaral ang artikulo sa Wikipedia tungkol sa mga kasunduan sa kapayapaan para gumawa ng mga AI flashcard. Magagawa ito gamit ang function na tinatawag na `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Paggawa ng Iyong Unang Function Call

May 3 pangunahing hakbang sa proseso ng paggawa ng function call:

1. **Tawagan** ang Responses API gamit ang listahan ng mga function (tool) mo at mensahe ng user.
2. **Basahin** ang tugon ng modelo para magsagawa ng aksyon, gaya ng pagpapatakbo ng function o API Call.
3. **Gumawa** ng isa pang tawag sa Responses API gamit ang tugon mula sa function mo para magamit ang impormasyong iyon sa paggawa ng tugon para sa user.

![Daloy ng LLM](../../../translated_images/tl/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Hakbang 1 - paggawa ng mga mensahe

Ang unang hakbang ay gumawa ng mensahe ng user. Maaari itong italaga nang dinamiko sa pamamagitan ng pagkuha sa value ng input ng teksto, o maaari kang magtalaga ng value dito. Kung ito ang unang beses mong gagamitin ang Responses API, kailangan nating tukuyin ang `role` at ang `content` ng mensahe.

Maaaring `role` ang `system` (gumagawa ng mga panuntunan), `assistant` (ang modelo), o `user` (ang end-user). Para sa pagtawag ng function, itatalaga natin ito bilang `user` at isang halimbawang tanong.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Sa pagtatalaga ng iba't ibang role, nagiging malinaw sa LLM kung ang system o ang user ang nagsasabi ng isang bagay, na nakatutulong sa pagbuo ng kasaysayan ng pag-uusap na magagamit ng LLM.

### Hakbang 2 - paggawa ng mga function

Susunod, tutukuyin natin ang isang function at ang mga parameter nito. Isang function lang ang gagamitin natin dito na tinatawag na `search_courses`, pero maaari kang gumawa ng maraming function.

> **Mahalaga** : Isinasama ang mga function sa system message para sa LLM at kabilang ang mga ito sa bilang ng mga available na token mo.

Sa ibaba, ginagawa natin ang mga function bilang array ng mga item. Bawat item ay isang tool sa flat Responses API format, na may mga property na `type`, `name`, `description` at `parameters`:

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

Ilarawan natin nang mas detalyado sa ibaba ang bawat instance ng function:

- `name` - Ang pangalan ng function na gusto nating matawag.
- `description` - Ito ang paglalarawan kung paano gumagana ang function. Mahalagang maging tiyak at malinaw dito.
- `parameters` - Listahan ng mga value at format na gusto mong likhain ng modelo sa tugon nito. Binubuo ang array ng mga parameter ng mga item na may mga sumusunod na property:
  1.  `type` - Ang uri ng data kung saan iimbak ang mga property.
  1.  `properties` - Listahan ng mga partikular na value na gagamitin ng modelo sa tugon nito
      1. `name` - Ang key ang pangalan ng property na gagamitin ng modelo sa naka-format nitong tugon, halimbawa, `product`.
      1. `type` - Ang uri ng data ng property na ito, halimbawa, `string`.
      1. `description` - Paglalarawan ng partikular na property.

Mayroon ding opsyonal na property na `required` - kinakailangang property para makumpleto ang function call.

### Hakbang 3 - Paggawa ng function call

Pagkatapos tukuyin ang isang function, kailangan na natin itong isama sa tawag sa Responses API. Ginagawa natin ito sa pamamagitan ng pagdaragdag ng `tools` sa kahilingan. Sa kasong ito, `tools=functions`.

Maaari ring itakda ang `tool_choice` sa `auto`. Nangangahulugan ito na hahayaan nating magpasya ang LLM kung aling function ang tatawagin batay sa mensahe ng user, sa halip na tayo mismo ang magtalaga nito.

Nasa ibaba ang ilang code kung saan tinatawag natin ang `client.responses.create`. Pansinin kung paano natin itinatakda ang `tools=functions` at `tool_choice="auto"` at sa gayon ay binibigyan natin ang LLM ng pagpipilian kung kailan tatawagin ang mga function na ibinibigay natin dito:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

May kasama na ngayong item na `function_call` ang tugong bumabalik sa loob ng `response.output`, na ganito ang hitsura:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Makikita natin dito kung paano tinawag ang function na `search_courses` at kung anu-anong argumento ang ginamit dito, gaya ng nakalista sa property na `arguments` sa JSON response.

Napagpasyahan ng LLM kung aling data ang babagay sa mga argumento ng function habang kinukuha ito mula sa value na ibinigay sa parameter na `input` sa tawag sa Responses API. Nasa ibaba ang paalala tungkol sa value na `messages`:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Gaya ng nakikita mo, nakuha ang `student`, `Azure` at `beginner` mula sa `messages` at itinakda bilang input sa function. Mahusay na paraan ang paggamit ng mga function nang ganito para kumuha ng impormasyon mula sa isang prompt, pero nakatutulong din ito sa pagbibigay ng istruktura sa LLM at sa pagkakaroon ng functionality na magagamit muli.

Susunod, titingnan natin kung paano natin ito magagamit sa ating app.

## Pagsasama ng mga Function Call sa isang Application

Pagkatapos nating subukan ang naka-format na tugon mula sa LLM, maaari na natin itong isama sa isang application.

### Pamamahala sa daloy

Para maisama ito sa ating application, sundin natin ang mga hakbang na ito:

1. Una, tawagan natin ang mga serbisyo ng OpenAI at kunin ang mga item ng function call mula sa tugon na `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Ngayon ay tutukuyin natin ang function na tatawag sa Microsoft Learn API para kumuha ng listahan ng mga kurso:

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

   Pansinin kung paano tayo gumagawa ngayon ng aktuwal na Python function na tumutugma sa mga pangalan ng function na ipinakilala sa variable na `functions`. Gumagawa rin tayo ng mga aktuwal na panlabas na API call para kunin ang data na kailangan natin. Sa kasong ito, ginagamit natin ang Microsoft Learn API para maghanap ng mga training module.

Sige, nakagawa na tayo ng mga variable na `functions` at kaukulang Python function. Paano natin sasabihin sa LLM kung paano iugnay ang dalawang ito para matawag ang ating Python function?

1. Para malaman kung kailangan nating tumawag ng Python function, kailangan nating tingnan ang tugon ng LLM at alamin kung bahagi nito ang isang item na `function_call`, at tawagin ang tinukoy na function. Ganito mo maisasagawa ang nabanggit na pagsusuri:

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

   Tinitiyak ng tatlong linyang ito na makukuha natin ang pangalan ng function at ang mga argumento, at matatawag natin ito:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Nasa ibaba ang output mula sa pagpapatakbo ng ating code:

   **Output**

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

1. Ngayon ay ipapadala natin ang na-update na mensaheng `messages` sa LLM para makatanggap tayo ng tugon sa natural na wika sa halip na tugong naka-format bilang API JSON.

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

   **Output**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## Takdang-aralin

Upang maipagpatuloy ang iyong pag-aaral tungkol sa Azure OpenAI Function Calling, maaari mong buuin ang mga sumusunod:

- Magdagdag ng mga parameter sa function na maaaring makatulong sa mga mag-aaral na makahanap ng higit pang mga kurso.
- Gumawa ng isa pang function call na kumukuha ng higit pang impormasyon mula sa mag-aaral, gaya ng kanilang katutubong wika
- Gumawa ng paghawak ng error kapag walang angkop na kursong naibabalik ang function call at/o API call

Pahiwatig: Sundan ang pahina ng [dokumentasyon ng sanggunian sa Learn API](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) upang makita kung paano at saan makukuha ang data na ito.

## Mahusay! Ipagpatuloy ang Paglalakbay

Pagkatapos makumpleto ang araling ito, tingnan ang aming [koleksiyon ng pag-aaral tungkol sa Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) upang patuloy na palalimin ang iyong kaalaman sa Generative AI!

Pumunta sa Aralin 12, kung saan titingnan natin kung paano [magdisenyo ng UX para sa mga AI application](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->