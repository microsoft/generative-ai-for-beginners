# Pagsasama sa pagtawag ng function

[![Pagsasama sa pagtawag ng function](../../../translated_images/tl/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

Marami ka nang natutuhan sa mga nakaraang aralin. Gayunman, maaari pa nating pagbutihin ito. Kabilang sa mga maaari nating tugunan ang pagkakaroon ng mas pare-parehong format ng tugon upang mas madaling mapakinabangan ang tugon sa mga susunod na hakbang. Maaari rin tayong magdagdag ng data mula sa iba pang mapagkukunan upang higit pang mapahusay ang ating application.

Ang mga problemang nabanggit sa itaas ang layuning tugunan ng kabanatang ito.

## Panimula

Tatalakayin sa araling ito ang:

- Ipaliwanag kung ano ang pagtawag ng function at ang mga gamit nito.
- Paglikha ng function call gamit ang Azure OpenAI.
- Pagsasama ng function call sa isang application.

## Mga Layunin sa Pagkatuto

Sa pagtatapos ng araling ito, magagawa mong:

- Ipaliwanag ang layunin ng paggamit ng pagtawag ng function.
- Mag-set up ng Function Call gamit ang Azure OpenAI Service.
- Magdisenyo ng mabibisang function call para sa gamit ng iyong application.

## Sitwasyon: Pagpapahusay sa aming chatbot gamit ang mga function

Para sa araling ito, gusto naming bumuo ng feature para sa aming startup sa edukasyon na nagbibigay-daan sa mga user na gumamit ng chatbot upang maghanap ng mga teknikal na kurso. Magrerekomenda kami ng mga kursong angkop sa antas ng kanilang kasanayan, kasalukuyang tungkulin, at interes sa teknolohiya.

Upang makumpleto ang sitwasyong ito, gagamit kami ng kumbinasyon ng:

- `Azure OpenAI` upang gumawa ng karanasan sa pakikipag-chat para sa user.
- `Microsoft Learn Catalog API` upang tulungan ang mga user na maghanap ng mga kurso batay sa kanilang kahilingan.
- `Function Calling` upang kunin ang query ng user at ipadala ito sa isang function para gawin ang API request.

Para makapagsimula, tingnan muna natin kung bakit natin gustong gumamit ng pagtawag ng function:

## Bakit Gumamit ng Pagtawag ng Function

Bago nagkaroon ng pagtawag ng function, hindi nakaayos at hindi pare-pareho ang mga tugon mula sa LLM. Kinailangang magsulat ang mga developer ng masalimuot na validation code upang matiyak na kaya nilang pangasiwaan ang bawat posibleng pagkakaiba-iba ng tugon. Hindi makakuha ang mga user ng mga sagot sa mga tanong tulad ng "Ano ang kasalukuyang lagay ng panahon sa Stockholm?". Ito ay dahil limitado ang mga modelo sa panahong ginamit sa pagsasanay ng data.

Isang feature ng Azure OpenAI Service ang Pagtawag ng Function na tumutugon sa mga sumusunod na limitasyon:

- **Pare-parehong format ng tugon**. Kung mas makokontrol natin ang format ng tugon, mas madali nating maisasama ang tugon sa iba pang system sa mga susunod na hakbang.
- **Panlabas na data**. Kakayahang gumamit ng data mula sa iba pang mapagkukunan ng application sa konteksto ng pakikipag-chat.

## Paglalarawan sa problema sa pamamagitan ng isang sitwasyon

> Inirerekomenda naming gamitin mo ang [kasamang notebook](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) kung gusto mong patakbuhin ang sitwasyon sa ibaba. Maaari ka ring sumabay lang sa pagbasa habang inilalarawan namin ang problemang makatutulong lutasin ng mga function.

Tingnan natin ang halimbawang nagpapakita ng problema sa format ng tugon:

Ipagpalagay na gusto nating gumawa ng database ng data ng mga mag-aaral upang makapagmungkahi tayo ng angkop na kurso para sa kanila. Nasa ibaba ang dalawang paglalarawan ng mga mag-aaral na halos magkapareho ang nilalaman ng data.

1. Gumawa ng koneksyon sa aming Azure OpenAI resource:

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

   Nasa ibaba ang Python code para i-configure ang aming koneksyon sa Azure OpenAI. Dahil ginagamit namin ang v1 endpoint, kailangan lang naming itakda ang `api_key` at `base_url` (hindi `api_version` kinakailangan ang).

1. Paglikha ng dalawang paglalarawan ng mag-aaral gamit ang mga variable `student_1_description` at `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Gusto naming ipadala sa LLM ang mga paglalarawan sa itaas ng mga mag-aaral upang ma-parse ang data. Magagamit ang data na ito sa aming application sa susunod at maipapadala sa isang API o maiimbak sa database.

1. Gumawa tayo ng dalawang magkaparehong prompt kung saan ituturo natin sa LLM kung anong impormasyon ang kailangan natin:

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

   Inuutusan ng mga prompt sa itaas ang LLM na kunin ang impormasyon at ibalik ang tugon sa JSON format.

1. Pagkatapos i-set up ang mga prompt at ang koneksyon sa Azure OpenAI, ipapadala na natin ang mga prompt sa LLM gamit ang `client.responses.create`. Iniimbak natin ang prompt sa `input` variable at itinatalaga ang role na `user`. Ginagawa ito upang gayahin ang mensaheng isinulat ng user sa isang chatbot.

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

Maaari na nating ipadala ang dalawang kahilingan sa LLM at suriin ang tugong matatanggap natin sa pamamagitan ng pagkuha nito gaya nito `openai_response1.output_text`.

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

   Bagaman magkapareho ang mga prompt at magkahawig ang mga paglalarawan, makikita natin na iba-iba ang format ng mga value ng `Grades` property; kung minsan, nakukuha natin ang format na `3.7` o `3.7 GPA` halimbawa.

   Nangyayari ito dahil kumukuha ang LLM ng hindi nakaayos na data sa anyo ng nakasulat na prompt at nagbabalik din ito ng hindi nakaayos na data. Kailangan natin ng nakaayos na format upang malaman natin kung ano ang aasahan kapag iniimbak o ginagamit ang data na ito

Kung gayon, paano natin lulutasin ang problema sa pag-format? Sa paggamit ng pagtawag ng function, matitiyak nating makatatanggap tayo ng nakaayos na data. Kapag gumagamit ng pagtawag ng function, hindi talaga tumatawag o nagpapatakbo ng anumang function ang LLM. Sa halip, gumagawa tayo ng istrukturang susundin ng LLM sa mga tugon nito. Pagkatapos, ginagamit natin ang mga nakaayos na tugong iyon upang malaman kung aling function ang patatakbuhin sa ating mga application.

![daloy ng function](../../../translated_images/tl/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Pagkatapos, maaari nating kunin ang ibinalik ng function at ipadala ito pabalik sa LLM. Sasagot naman ang LLM gamit ang natural na wika upang tugunan ang query ng user.

## Mga Gamit ng Pagtawag ng Function

Maraming iba't ibang gamit ang mga function call para mapahusay ang iyong app, gaya ng:

- **Pagtawag sa mga Panlabas na Tool**. Mahusay ang mga chatbot sa pagsagot sa mga tanong ng mga user. Sa paggamit ng pagtawag ng function, magagamit ng mga chatbot ang mga mensahe ng user upang magsagawa ng ilang partikular na gawain. Halimbawa, maaaring hilingin ng isang mag-aaral sa chatbot na "Magpadala ng email sa aking instructor at sabihin na kailangan ko ng higit pang tulong sa paksang ito". Maaari itong gumawa ng function call sa `send_email(to: string, body: string)`

- **Paglikha ng mga API o Database Query**. Makakahanap ng impormasyon ang mga user gamit ang natural na wika na iko-convert sa naka-format na query o API request. Halimbawa, maaaring magtanong ang isang guro ng "Sino-sino ang mga mag-aaral na nakatapos sa huling takdang-aralin?" at maaari itong tumawag sa function na pinangalanang `get_completed(student_name: string, assignment: int, current_status: string)`

- **Paglikha ng Nakaayos na Data**. Maaaring kumuha ang mga user ng isang bloke ng teksto o CSV at gamitin ang LLM upang kunin ang mahahalagang impormasyon mula rito. Halimbawa, maaaring i-convert ng isang mag-aaral ang isang artikulo sa Wikipedia tungkol sa mga kasunduang pangkapayapaan upang gumawa ng mga AI flashcard. Magagawa ito sa pamamagitan ng paggamit ng function na tinatawag na `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Paglikha ng Iyong Unang Function Call

May 3 pangunahing hakbang sa proseso ng paglikha ng function call:

1. **Pagtawag sa** Responses API gamit ang listahan ng iyong mga function (tools) at mensahe ng user.
2. **Pagbasa sa** tugon ng modelo upang magsagawa ng aksyon, gaya ng pagpapatakbo ng function o API Call.
3. **Paggawa ng** isa pang tawag sa Responses API gamit ang tugon mula sa iyong function upang magamit ang impormasyong iyon sa paggawa ng tugon sa user.

![Daloy ng LLM](../../../translated_images/tl/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Hakbang 1 - paggawa ng mga mensahe

Ang unang hakbang ay gumawa ng mensahe ng user. Maaari itong italaga nang pabago-bago sa pamamagitan ng pagkuha sa value ng isang text input, o maaari kang magtalaga rito ng value. Kung ito ang unang beses mong gumamit ng Responses API, kailangan nating tukuyin ang `role` at ang `content` ng mensahe.

Ang `role` ay maaaring `system` (paglikha ng mga panuntunan), `assistant` (sa modelo) o `user` (sa end-user). Para sa pagtawag ng function, itatalaga natin ito bilang `user` at isang halimbawang tanong.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Sa pagtatalaga ng iba't ibang role, nagiging malinaw sa LLM kung ang system o ang user ang nagsasabi ng isang bagay. Nakakatulong ito sa pagbuo ng kasaysayan ng pag-uusap na maaaring pagbatayan ng LLM.

### Hakbang 2 - paggawa ng mga function

Susunod, tutukuyin natin ang isang function at ang mga parameter nito. Iisang function lang ang gagamitin natin dito na tinatawag na `search_courses` ngunit maaari kang gumawa ng maraming function.

> **Mahalaga** : Isinasama ang mga function sa system message para sa LLM, at ibibilang ang mga ito sa dami ng mga token na magagamit mo.

Sa ibaba, ginagawa natin ang mga function bilang array ng mga item. Ang bawat item ay isang tool sa flat na format ng Responses API, na may mga property na `type`, `name`, `description` at `parameters`:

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
- `parameters` - Isang listahan ng mga value at format na gusto mong gawin ng modelo sa tugon nito. Binubuo ang array ng mga parameter ng mga item na may mga sumusunod na property:
  1.  `type` - Dito iimbak ang uri ng data ng mga property.
  1.  `properties` - Listahan ng mga partikular na value na gagamitin ng modelo sa tugon nito
      1. `name` - Ang key ang pangalan ng property na gagamitin ng modelo sa naka-format na tugon nito, halimbawa, `product`.
      1. `type` - Ang uri ng data ng property na ito, halimbawa, `string`.
      1. `description` - Paglalarawan ng partikular na property.

Mayroon ding opsyonal na property na `required` - kinakailangang property upang makumpleto ang function call.

### Hakbang 3 - Pagtawag sa function

Pagkatapos tukuyin ang isang function, kailangan na natin itong isama sa tawag sa Responses API. Ginagawa natin ito sa pamamagitan ng pagdaragdag ng `tools` sa kahilingan. Sa kasong ito, `tools=functions`.

May opsyon din na itakda ang `tool_choice` sa `auto`. Nangangahulugan ito na hahayaan nating magpasya ang LLM kung aling function ang tatawagin batay sa mensahe ng user, sa halip na tayo mismo ang magtalaga nito.

Nasa ibaba ang ilang code kung saan tinatawag natin ang `client.responses.create`, pansinin kung paano natin itinakda ang `tools=functions` at `tool_choice="auto"` at sa gayon ay binibigyan natin ang LLM ng pagpipilian kung kailan tatawagin ang mga function na ibinigay natin dito:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

May kasama na ngayong `function_call` item sa `response.output` ang ibinabalik na tugon, na ganito ang hitsura:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Makikita rito kung paano tinawag ang function na `search_courses` at kung anong mga argumento ang ginamit, gaya ng nakalista sa `arguments` property ng JSON response.

Nakuha ng LLM ang datos na tumutugma sa mga argumento ng function habang kinukuha ito mula sa value na ibinigay sa `input` parameter sa tawag sa Responses API. Nasa ibaba ang paalala tungkol sa value na `messages` :

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Gaya ng makikita mo, `student`, `Azure` at `beginner` ay kinuha mula sa `messages` at itinakda bilang input para sa function. Mahusay gamitin ang mga function sa ganitong paraan upang kumuha ng impormasyon mula sa prompt, magbigay ng istruktura sa LLM, at magkaroon ng functionality na magagamit muli.

Susunod, titingnan natin kung paano ito magagamit sa ating app.

## Pagsasama ng mga Function Call sa isang Application

Ngayong nasubukan na natin ang naka-format na tugon mula sa LLM, maaari na natin itong isama sa isang application.

### Pamamahala sa daloy

Upang maisama ito sa ating application, gawin natin ang mga sumusunod na hakbang:

1. Una, tawagan natin ang mga serbisyo ng OpenAI at kunin ang mga item ng function call mula sa tugon `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Ngayon, tutukuyin natin ang function na tatawag sa Microsoft Learn API upang kumuha ng listahan ng mga kurso:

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

   Pansinin na gumagawa na tayo ngayon ng aktuwal na Python function na tumutugma sa mga pangalan ng function na ipinakilala sa `functions` variable. Gumagawa rin tayo ng aktuwal na mga panlabas na API call upang kunin ang data na kailangan natin. Sa kasong ito, ginagamit natin ang Microsoft Learn API upang maghanap ng mga training module.

Sige, nagawa na natin ang mga `functions` variable at ang katumbas na Python function. Paano natin sasabihin sa LLM kung paano iugnay ang dalawang ito upang matawag ang ating Python function?

1. Upang malaman kung kailangan nating tumawag ng Python function, kailangan nating tingnan ang tugon ng LLM at alamin kung bahagi nito ang isang `function_call` item, at tawagin ang tinukoy na function. Narito kung paano isagawa ang nabanggit na pagsusuri:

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

   Tinitiyak ng tatlong linyang ito na makukuha natin ang pangalan ng function at ang mga argumento, at maisasagawa ang tawag:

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

1. Ngayon, ipapadala natin ang na-update na mensahe, `messages` sa LLM upang makatanggap tayo ng tugon sa natural na wika sa halip na tugong naka-format bilang API JSON.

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

Para maipagpatuloy ang pag-aaral mo tungkol sa Azure OpenAI Function Calling, maaari kang bumuo ng:

- Iba pang parameter ng function na maaaring makatulong sa mga mag-aaral na makahanap ng mas maraming kurso.
- Gumawa ng isa pang function call na kumukuha ng higit pang impormasyon mula sa mag-aaral, gaya ng kanilang katutubong wika
- Gumawa ng pangangasiwa sa error kapag ang function call at/o API call ay hindi nagbalik ng anumang angkop na kurso

Pahiwatig: Sundin ang [dokumentasyon ng sanggunian ng Learn API](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) na pahina para makita kung paano at saan available ang data na ito.

## Mahusay ang ginawa mo! Ipagpatuloy ang paglalakbay

Pagkatapos makumpleto ang araling ito, tingnan ang aming [koleksiyon sa pag-aaral ng Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) upang patuloy na mapalalim ang kaalaman mo sa Generative AI!

Pumunta sa Aralin 12, kung saan titingnan natin kung paano [magdisenyo ng UX para sa mga AI application](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->