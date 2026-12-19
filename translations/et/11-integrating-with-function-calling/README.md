# Funktsioonide kutsumise integreerimine

[![Funktsioonide kutsumise integreerimine](../../../translated_images/et/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

Oled eelmistes õppetundides juba päris palju õppinud. Siiski saame veel paremaks minna. Mõned asjad, mida saame lahendada, on see, kuidas saada ühtlasema vorminguga vastus, et seda oleks hiljem lihtsam kasutada. Samuti võime soovida lisada andmeid muudest allikatest, et oma rakendust veelgi täiendada.

Eespool nimetatud probleemidele keskendubki see peatükk.

## Sissejuhatus

Selles õppetunnis käsitleme järgmist:

- Selgita, mis on funktsioonide kutsumine ja millised on selle kasutusjuhud.
- Funktsioonikutse loomine Azure OpenAI abil.
- Funktsioonikutse integreerimine rakendusse.

## Õpieesmärgid

Selle õppetunni lõpuks oskad:

- Selgitada, mis eesmärgil funktsioonide kutsumist kasutatakse.
- Seadistada funktsioonikutse Azure OpenAI teenuse abil.
- Kavandada tõhusaid funktsioonikutseid oma rakenduse kasutusjuhu jaoks.

## Stsenaarium: meie vestlusroboti täiustamine funktsioonide abil

Selles õppetunnis soovime luua oma haridusiduettevõttele funktsiooni, mis võimaldab kasutajatel vestlusroboti abil tehnoloogiakursusi leida. Soovitame kursusi, mis sobivad nende oskustaseme, praeguse ametikoha ja huvipakkuva tehnoloogiaga.

Selle stsenaariumi lahendamiseks kasutame järgmist kombinatsiooni:

- `Azure OpenAI` kasutajale vestluskogemuse loomiseks.
- `Microsoft Learn Catalog API` kasutaja päringu põhjal kursuste leidmisel kasutajate abistamiseks.
- `Function Calling` kasutaja päringu võtmiseks ja API-päringu tegemiseks funktsioonile saatmiseks.

Alustuseks vaatame, miks me üldse sooviksime funktsioonide kutsumist kasutada:

## Miks kasutada funktsioonide kutsumist

Enne funktsioonide kutsumise kasutuselevõttu olid LLM-i vastused struktureerimata ja ebaühtlased. Arendajad pidid kirjutama keeruka valideerimiskoodi, et tagada vastuse iga variandi korrektne käsitlemine. Kasutajad ei saanud esitada küsimusi nagu „Milline on praegune ilm Stockholmis?“. Seda seetõttu, et mudelid olid piiratud andmetega, mille põhjal neid treeniti.

Azure OpenAI teenuse funktsioonide kutsumise funktsioon aitab ületada järgmisi piiranguid:

- **Ühtlane vastusevorming**. Kui saame vastusevormingut paremini kontrollida, on vastust lihtsam hiljem teiste süsteemidega integreerida.
- **Välised andmed**. Võimalus kasutada vestluse kontekstis rakenduse muudest allikatest pärit andmeid.

## Probleemi illustreerimine stsenaariumi abil

> Soovitame kasutada [kaasasolevat märkmikku](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) kui soovid allolevat stsenaariumi käivitada. Võid ka lihtsalt edasi lugeda, sest püüame illustreerida probleemi, mille lahendamisel võivad funktsioonid abiks olla.

Vaatame näidet, mis illustreerib vastuse vormindamise probleemi:

Oletame, et soovime luua õpilaste andmebaasi, et saaksime neile sobivaid kursusi soovitada. Allpool on kahe õpilase kirjeldused, mille andmed on väga sarnased.

1. Loo ühendus Azure OpenAI ressursiga:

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

   Allpool on Python-kood Azure OpenAI-ga ühenduse konfigureerimiseks. Kuna kasutame v1 lõpp-punkti, peame määrama ainult `api_key` ja `base_url` (ei `api_version` on nõutav).

1. Kahe õpilase kirjelduse loomine muutujate abil `student_1_description` ja `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Soovime saata eespool toodud õpilaste kirjeldused LLM-ile andmete sõelumiseks. Neid andmeid saab hiljem meie rakenduses kasutada ning API-le saata või andmebaasi salvestada.

1. Loome kaks ühesugust viipa, milles anname LLM-ile juhised selle kohta, milline teave meid huvitab:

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

   Eespool toodud viibad annavad LLM-ile juhised teabe eraldamiseks ja vastuse tagastamiseks JSON-vormingus.

1. Pärast viipade ja Azure OpenAI ühenduse seadistamist saadame viibad nüüd LLM-ile, kasutades `client.responses.create`. Salvestame viiba muutujasse `input` ja määrame rolliks `user`. Nii jäljendame olukorda, kus kasutaja kirjutab vestlusrobotile sõnumi.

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

Nüüd saame saata mõlemad päringud LLM-ile ja uurida saadud vastust, otsides selle näiteks nii `openai_response1.output_text`.

1. Lõpuks saame vastuse JSON-vormingusse teisendada, kutsudes välja `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   Vastus 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   Vastus 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   Kuigi viibad on samad ja kirjeldused sarnased, näeme, et atribuudi `Grades` väärtused on vormindatud erinevalt, sest mõnikord võime saada vormingu `3.7` või `3.7 GPA` näiteks.

   Tulemus on selline, sest LLM võtab sisendiks struktureerimata andmed kirjaliku viiba kujul ja tagastab samuti struktureerimata andmed. Vajame struktureeritud vormingut, et teaksime, mida oodata nende andmete salvestamisel või kasutamisel

Kuidas siis vormindamise probleemi lahendada? Funktsioonide kutsumise abil saame tagada, et saame vastu struktureeritud andmed. Funktsioonide kutsumisel LLM tegelikult ühtegi funktsiooni ei kutsu ega käivita. Selle asemel loome struktuuri, mida LLM peab oma vastustes järgima. Seejärel kasutame struktureeritud vastuseid, et otsustada, millist funktsiooni meie rakendustes käivitada.

![funktsiooni voog](../../../translated_images/et/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Seejärel saame võtta funktsiooni tagastatud tulemuse ja saata selle tagasi LLM-ile. LLM vastab siis loomulikus keeles, et vastata kasutaja päringule.

## Funktsioonikutsete kasutusjuhud

Funktsioonikutsete abil saab rakendust täiustada mitmel viisil, näiteks:

- **Väliste tööriistade kutsumine**. Vestlusrobotid oskavad kasutajate küsimustele hästi vastata. Funktsioonide kutsumise abil saavad vestlusrobotid kasutada kasutajate sõnumeid teatud toimingute tegemiseks. Näiteks võib õpilane paluda vestlusrobotil „Saada mu juhendajale e-kiri, et vajan selle ainega rohkem abi“. See võib teha funktsioonikutse, et `send_email(to: string, body: string)`

- **API-päringute või andmebaasipäringute loomine**. Kasutajad saavad otsida teavet loomulikus keeles, mille saab teisendada vormindatud päringuks või API-päringuks. Näiteks võib õpetaja küsida „Kes on õpilastest viimase ülesande lõpetanud?“, mis võib kutsuda funktsiooni nimega `get_completed(student_name: string, assignment: int, current_status: string)`

- **Struktureeritud andmete loomine**. Kasutajad saavad võtta tekstiploki või CSV-faili ja kasutada LLM-i sellest olulise teabe eraldamiseks. Näiteks saab õpilane teisendada rahulepinguid käsitleva Vikipeedia artikli tehisintellekti abil loodud õppekaartideks. Selleks saab kasutada funktsiooni nimega `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Esimese funktsioonikutse loomine

Funktsioonikutse loomine koosneb kolmest peamisest sammust:

1. **Päringu tegemine** Responses API-le koos funktsioonide loendiga (tööriistad) ja kasutaja sõnum.
2. **Vastuse lugemine** mudeli vastusest toimingu tegemiseks, näiteks funktsiooni või API-kutse täitmiseks.
3. **Uue päringu tegemine** Responses API-le koos funktsiooni vastusega, et kasutada seda teavet kasutajale vastuse koostamiseks.

![LLM-i voog](../../../translated_images/et/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### 1. samm – sõnumite loomine

Esimene samm on kasutaja sõnumi loomine. Selle saab määrata dünaamiliselt, võttes väärtuse tekstisisestusväljalt, või määrata siin väärtuse. Kui kasutad Responses API-t esimest korda, peame määratlema `role` ja `content` sõnumi.

Võib olla `role` kas `system` (reeglite loomine), `assistant` (mudeli jaoks) või `user` (lõppkasutaja jaoks). Funktsioonide kutsumise korral määrame selle väärtuseks `user` ja lisame näidisküsimuse.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Erinevate rollide määramine teeb LLM-ile selgeks, kas räägib süsteem või kasutaja. See aitab luua vestlusajalugu, millele LLM saab toetuda.

### 2. samm – funktsioonide loomine

Järgmisena määratleme funktsiooni ja selle parameetrid. Kasutame siin ühte funktsiooni nimega `search_courses` kuid luua saab mitu funktsiooni.

> **NB!** : Funktsioonid lisatakse LLM-ile saadetavasse süsteemisõnumisse ning need kulutavad saadaolevaid tokeneid.

Allpool loome funktsioonid üksuste massiivina. Iga üksus on lameda Responses API vormingu tööriist, mille atribuudid on `type`, `name`, `description` ja `parameters`:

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

Kirjeldame allpool iga funktsiooniüksust üksikasjalikumalt:

- `name` - Kutsutava funktsiooni nimi.
- `description` - Funktsiooni tööpõhimõtte kirjeldus. Oluline on olla täpne ja selge.
- `parameters` - Loend väärtustest ja vormingust, mille mudel peab oma vastuses esitama. Parameetrite massiiv koosneb üksustest, millel on järgmised atribuudid:
  1.  `type` - Atribuutide andmetüüp.
  1.  `properties` - Konkreetsete väärtuste loend, mida mudel oma vastuses kasutab
      1. `name` - Võti on atribuudi nimi, mida mudel kasutab vormindatud vastuses, näiteks `product`.
      1. `type` - Selle atribuudi andmetüüp, näiteks `string`.
      1. `description` - Konkreetse atribuudi kirjeldus.

Samuti on olemas valikuline atribuut `required` - vajalik atribuut funktsioonikutse lõpuleviimiseks.

### 3. samm – funktsioonikutse tegemine

Pärast funktsiooni määratlemist peame selle lisama Responses API päringusse. Selleks lisame päringusse `tools` . Antud juhul `tools=functions`.

Samuti saab määrata `tool_choice` väärtuseks `auto`. See tähendab, et laseme LLM-il kasutaja sõnumi põhjal otsustada, millist funktsiooni kutsuda, selle asemel et seda ise määrata.

Allpool on kood, millega kutsume `client.responses.create`. Pane tähele, et määrame `tools=functions` ja `tool_choice="auto"` ning anname seega LLM-ile võimaluse valida, millal meie antud funktsioone kutsuda:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Tagastatud vastus sisaldab nüüd `function_call` üksust `response.output` , mis näeb välja selline:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Siin näeme, kuidas funktsioon `search_courses` välja kutsuti ja milliste argumentidega, nagu on kirjas JSON-vastuse atribuudis `arguments` .

LLM suutis järeldada funktsiooni argumentidele sobivad andmed, eraldades need väärtusest, mis anti Responses API päringu parameetrile `input` . Allpool on meeldetuletuseks toodud `messages` väärtus:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Nagu näha, eraldati `student`, `Azure` ja `beginner` väärtusest `messages` ning määrati funktsiooni sisendiks. Funktsioonide selline kasutamine on suurepärane viis viibast teabe eraldamiseks, aga ka LLM-ile struktuuri ja korduvkasutatava funktsionaalsuse pakkumiseks.

Järgmisena vaatame, kuidas seda oma rakenduses kasutada.

## Funktsioonikutsete integreerimine rakendusse

Pärast LLM-i vormindatud vastuse katsetamist saame selle nüüd rakendusse integreerida.

### Voohalduse korraldamine

Selle rakendusse integreerimiseks toimime järgmiselt:

1. Esmalt teeme päringu OpenAI teenustele ja eraldame vastusest funktsioonikutse üksused `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Nüüd määratleme funktsiooni, mis kutsub Microsoft Learn API-t kursuste loendi hankimiseks:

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

   Pane tähele, et nüüd loome päris Pythoni funktsiooni, mis vastab muutujas `functions` määratletud funktsiooninimedele. Samuti teeme andmete hankimiseks päris väliseid API-päringuid. Antud juhul kasutame Microsoft Learn API-t koolitusmoodulite otsimiseks.

Olgu, lõime muutujad `functions` ja neile vastava Pythoni funktsiooni. Kuidas anname LLM-ile teada, kuidas need kaks omavahel siduda, et meie Pythoni funktsiooni kutsutaks?

1. Selleks et teada saada, kas peame Pythoni funktsiooni kutsuma, tuleb vaadata LLM-i vastust ja kontrollida, kas selles on `function_call` üksus, ning kutsuda välja näidatud funktsioon. Allpool on kirjeldatud, kuidas seda kontrolli teha:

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

   Nende kolme reaga eraldame funktsiooni nime ja argumendid ning kutsume selle välja:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Allpool on meie koodi käivitamise tulemus:

   **Väljund**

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

1. Nüüd saadame uuendatud sõnumi `messages` LLM-ile, et saaksime API JSON-vormingus vastuse asemel loomulikus keeles vastuse.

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

   **Väljund**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## Ülesanne

Azure OpenAI Function Callingu õppimise jätkamiseks saad luua:

- Funktsiooni rohkem parameetreid, mis võivad aidata õppijatel leida rohkem kursusi.
- Loo veel üks funktsioonikutse, mis küsib õppijalt rohkem teavet, näiteks tema emakeelt
- Loo veahaldus juhul, kui funktsioonikutse/või API-kutse ei tagasta ühtegi sobivat kursust

Vihje: vaata [Learn API viitedokumentatsiooni](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) lehte, et näha, kuidas ja kus need andmed saadaval on.

## Suurepärane töö! Jätka teekonda

Pärast selle õppetüki läbimist tutvu meie [Generative AI Learningi kogumikuga](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) et oma Generative AI teadmisi edasi täiendada!

Liigu edasi 12. õppetüki juurde, kus vaatame, kuidas [kujundada tehisintellektirakenduste kasutajakogemust](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->