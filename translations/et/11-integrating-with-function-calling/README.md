# Funktsioonikõnede integreerimine

[![Funktsioonikõnede integreerimine](../../../translated_images/et/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

Oled eelnevates õppetundides juba üsna palju õppinud. Siiski saame veel edasi areneda. Mõningad asjad, mida saame parandada, on see, kuidas saada järjekindlam vastuse formaat, et vastusega oleks allapoole töötamine lihtsam. Samuti võime soovida lisada andmeid muude allikate kaudu, et meie rakendust veelgi rikastada.

Ülalmainitud probleemid on need, millele see peatükk püüab lahendust pakkuda.

## Sissejuhatus

See õppetund käsitleb:

- Selgitada, mis on funktsioonikõne ja selle kasutusvõimalused.
- Funktsioonikõne loomist Azure OpenAI abil.
- Kuidas integreerida funktsioonikõne rakendusse.

## Õpieesmärgid

Selle õppetunni lõpuks oskad:

- Selgitada, miks kasutada funktsioonikõnesid.
- Seadistada funktsioonikõne Azure OpenAI teenuse abil.
- Kujundada tõhusaid funktsioonikõnesid oma rakenduse vajadustele vastavalt.

## Stsenaarium: chatbot'i täiustamine funktsioonidega

Selle õppetunni jaoks soovime luua funktsiooni meie haridusettevõttele, mis võimaldab kasutajatel leida tehnilisi kursusi chatbot'i abil. Soovitame kursuseid, mis vastavad nende oskuste tasemele, hetkeametile ja huvipakkuvale tehnoloogiale.

Selle stsenaariumi lõpetamiseks kasutame kombinatsiooni:

- `Azure OpenAI` kasutamiseks kasutajakogemuse loomiseks vestluses.
- `Microsoft Learn Catalog API` kasutamiseks kasutajate kursuste leidmiseks nende päringu põhjal.
- `Function Calling` kasutamiseks kasutaja päringu saatmiseks funktsioonile API päringu tegemiseks.

Alustuseks vaatame, miks me üldse soovime kasutada funktsioonikõnesid:

## Miks funktsioonikõned

Enne funktsioonikõnede kasutusele võttu olid vastused LLM-ist struktureerimata ja ebajärjekindlad. Arendajad pidid kirjutama keerukat valideerimiskoodi, et käsitleda iga vastuse variatsiooni. Kasutajad ei saanud vastuseid sellistele küsimustele nagu "Mis on praegune ilm Stockholmis?". See tulenes sellest, et mudelid olid piiratud andmete treenimise ajaga.

Funktsioonikõne on Azure OpenAI teenuse funktsioon, mis aitab ületada järgmiseid piiranguid:

- **Järjekindel vastuse formaat**. Kui suudame vastuse formaati paremini kontrollida, saame vastust hõlpsamalt teistesse süsteemidesse integreerida.
- **Välised andmed**. Võimalus kasutada rakenduse teistest allikatest pärinevaid andmeid vestluses.

## Probleemi illustreerimine stsenaariumi kaudu

> Soovitame kasutada [kaasasolevat märkmikku](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst), kui soovid allpooltoodud stsenaariumi läbi viia. Võid ka lihtsalt lugeda, kuna püüame illustreerida probleemi, mida funktsioonid aitavad lahendada.

Vaatame näidet, mis illustreerib vastuse formaadi probleemi:

Oletame, et soovime luua õpilaste andmebaasi, et neile sobivat kursust soovitada. Allpool on kaks õpilaste kirjeldust, mis sisaldavad väga sarnaseid andmeid.

1. Loo ühendus meie Azure OpenAI ressursiga:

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

   Allpool on Python kood, mis konfigureerib meie ühenduse Azure OpenAI-ga. Kuna kasutame v1 lõpp-punkti, peame määrama ainult `api_key` ja `base_url` (ei ole vaja `api_version`).

1. Loome kaks õpilaste kirjeldust muutujatega `student_1_description` ja `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Tahame saata need õpilaste kirjeldused LLM-ile, et andmeid parsida. Need andmed saab hiljem rakenduses kasutada ja saata API-le või talletada andmebaasis.

1. Loome kaks identselt prompti, kus juhendame LLM-i, millist infot soovime:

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

   Ülaltoodud promptid juhendavad LLM-i ekstraktima infot ja tagastama vastuse JSON-formaadis.

1. Pärast promptide ja Azure OpenAI ühenduse seadistamist saadame promptid LLM-ile, kasutades `client.responses.create`. Salvestame prompti muutujasse `input` ja määrame rolliks `user`. See matkib kasutaja sõnumi kirjutamist chatbot'i.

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

Nüüd saame saata mõlemad päringud LLM-ile ja uurida vastust, leidmaks seda selliselt: `openai_response1.output_text`.

1. Lõpuks saame konverteerida vastuse JSON-formaadiks, kutsudes `json.loads`:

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

   Kuigi promptid on samad ja kirjeldused sarnased, näeme `Grades` atribuudi väärtused vormindatuna erinevalt, kuna mõnikord saame näite formaadis `3.7` või `3.7 GPA`.

   See tulemus tuleneb sellest, et LLM võtab vastu struktureerimata andmeid kirjutatud prompti kujul ja tagastab samuti struktureerimata andmeid. Meil on vaja struktureeritud vormingut, et teada, mida oodata, kui seda andmet kasutame või talletame.

Kuidas siis vormindamisprobleemi lahendada? Funktsioonikõnede abil saame tagada, et saame tagasi struktureeritud andmed. Funktsioonikõnede kasutamisel LLM tegelikult ei kutsu ega käivita ühtegi funktsiooni. Selle asemel loome struktuuri, mida LLM peaks oma vastuste puhul järgima. Seejärel kasutame neid struktureeritud vastuseid, et teada, millist funktsiooni oma rakenduses käivitada.

![funktsioonide voog](../../../translated_images/et/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Seejärel võime võtta funktsioonist tagastatu ja saata selle tagasi LLM-ile. LLM vastab siis loomulikus keeles, et vastata kasutaja päringule.

## Funktsioonikõnede kasutusjuhtumid

Funktsioonikõned võivad parandada sinu rakendust mitmel viisil, näiteks:

- **Väliste tööriistade kutsumine**. Chatbotid on head kasutajate küsimustele vastuste andmisel. Funktsioonikõnede abil saavad chatbotid kasutada kasutaja sõnumeid teatud ülesannete täitmiseks. Näiteks võib õpilane paluda chatbot'il "Saada minu juhendajale e-kiri, et vajan selle teema kohta rohkem abi". See võib teha funktsioonikõne `send_email(to: string, body: string)`

- **API või andmebaasi päringute loomine**. Kasutajad leiavad informatsiooni loomulikus keeles, mis konverteeritakse vormindatud päringuks või API päringuks. Näiteks võib õpetaja küsida "Kes lõpetasid viimase ülesande", mis kutsub välja funktsiooni nimega `get_completed(student_name: string, assignment: int, current_status: string)`

- **Struktureeritud andmete loomine**. Kasutajad saavad võtta teksti või CSV ja kasutada LLM-i olulise info ekstraktimiseks. Näiteks võib õpilane konverteerida Wikipedia artikli rahulepingutest AI mälukaartide loomiseks. Seda saab teha, kasutades funktsiooni nimega `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Esimese funktsioonikõne loomine

Funktsioonikõne loomise protsess sisaldab 3 peamist sammu:

1. **Kutsumine** Responses API-le koos nimekirjaga oma funktsioonidest (tööriistadest) ja kasutaja sõnumiga.
2. **Lugemine** mudeli vastusest, et teha toiming – näiteks käivitada funktsioon või API päring.
3. **Teine kutsumine** Responses API-le koos funktsioonist saadud vastusega, et seda infot kasutada kasutajale vastamiseks.

![LLM voog](../../../translated_images/et/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Samm 1 - sõnumite loomine

Esimene samm on luua kasutajasõnum. Seda saab dünaamiliselt määrata teksti sisendist või määrata siin väärtuse. Kui see on sinu esimene kord Responses API-ga töötamisel, peame määratlema sõnumi `role` ja `content`.

`role` võib olla kas `system` (reeglite loomine), `assistant` (mudel) või `user` (lõppkasutaja). Funktsioonikõnede jaoks määrame selle väärtuseks `user` ja näidisena küsimuse.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Erinevate rollide määramisega saab LLM selgemalt aru, kas süsteem ütleb midagi või kasutaja, mis aitab koostada vestluse ajalugu, millele LLM saab toetuda.

### Samm 2 - funktsioonide loomine

Järgmine samm on defineerida funktsioon ja selle parameetrid. Kasutame siin ainult ühte funktsiooni nimega `search_courses`, aga võid luua mitu funktsiooni.

> **Oluline** : Funktsioonid on kaasatud LLM-ile edastatud süsteemseteadetesse ja neid loetakse kaasatud tokenite hulka.

Allpool loome funktsioonid Response API formaadis massiivina. Igal üksusel on omadused `type`, `name`, `description` ja `parameters`:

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

Kirjeldame iga funktsiooninäidise üksikasju allpool:

- `name` - Funktsiooni nimi, mida soovime kutsuda.
- `description` - Kirjeldus funktsiooni toimimisest. Siin on oluline olla konkreetne ja selge.
- `parameters` - Loend väärtustest ja formaadist, mida mudel peaks vastuses kasutama. Parameetrite massiiv koosneb üksustest, millel on järgmised omadused:
  1.  `type` - Andmetüüp, milles omadused talletatakse.
  1.  `properties` - Konkreetsete väärtuste loend, mida mudel kasutab oma vastustes.
      1. `name` - Võti on omaduse nimi, mida mudel kasutab vormindatud vastuses, näiteks `product`.
      1. `type` - Selle omaduse andmetüüp, näiteks `string`.
      1. `description` - Konkreetse omaduse kirjeldus.

On olemas ka valikuline omadus `required` - mis tähendab, et see atribuut on vajalik funktsioonikõne lõpetamiseks.

### Samm 3 - funktsioonikõne tegemine

Pärast funktsiooni määratlemist peame selle lisama kutsele Responses API-le. Teeme seda lisades `tools` päringusse. Antud juhul `tools=functions`.

Samuti saab määrata `tool_choice` väärtuseks `auto`. See tähendab, et laseme LLM-il otsustada, millist funktsiooni kutsuda, lähtudes kasutajasõnumist, mitte määrame selle ise.

Allpool on kood, kus kutsume `client.responses.create`, märkides, kuidas määrame `tools=functions` ja `tool_choice="auto"`, andes LLM-ile võimaluse valida, millal meie pakutud funktsioone kutsuda:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Tagastatud vastus sisaldab nüüd `function_call` üksust `response.output`, mis näeb välja järgmiselt:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Siin näeme, kuidas funktsioon `search_courses` kutsuti välja ning milliste argumentidega, mis on kirjas `arguments` atribuudis JSON vastuses.

Järeldus on, et LLM suutis leida andmed funktsiooni argumentide täitmiseks, kuna ekstraktis need väärtusest, mis anti `input` parameetrile Responses API kutsel. Allpool on meeldetuletus `messages` väärtusest:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Nagu näed, ekstraktiti `student`, `Azure` ja `beginner` muutujast `messages` ning määrati sisendiks funktsioonile. Funktsioonide kasutamine selle viisi abil on suurepärane info ekstraheerimiseks promptist, aga ka struktuuri pakkumiseks LLM-ile ning korduvkasutatava funktsionaalsuse loomiseks.

Järgmiseks vaatame, kuidas seda oma rakenduses kasutada.

## Funktsioonikõnede integreerimine rakendusse

Pärast LLM-ilt vormindatud vastuse testimist saame selle nüüd rakendusse integreerida.

### Voo juhtimine

Et seda rakendusse integreerida, võtame järgmised sammud:

1. Kõigepealt teeme päringu OpenAI teenustele ja ekstraheerime funktsioonikõne üksused vastusest `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Definimeerime funktsiooni, mis kutsub Microsoft Learn API välja, et saada kursuste nimekiri:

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

   Märka, et nüüd loome tegeliku Python funktsiooni, mis vastab `functions` muutujas määratud funktsiooninimedele. Samuti teeme reaalseid väliseid API kutsusid, et saada vajaminevaid andmeid. Antud juhul teeme päringu Microsoft Learn API-le koolitusmodulite otsimiseks.

Ok, oleme loonud `functions` muutujad ja vastava Python funktsiooni, kuidas siis LLM-ile öelda, kuidas need kaks omavahel siduda, et meie Python funktsioon kutsutaks?

1. Paistab, et funktsiooni tuleb kutsuda, kui LLM vastuses on `function_call` üksus, mida kontrollime ja kutsume viidatud funktsiooni. Allpool on näide, kuidas seda kontrolli teha:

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

   Need kolm rida tagavad, et ekstraheerime funktsiooni nime, argumendid ja teeme funktsioonikõne:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Allpool on väljund, mis tekib meie koodi käivitamisel:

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

1. Nüüd saadame uuendatud sõnumi, `messages` LLM-ile, et saada vastuseks loomulikus keeles vastus, mitte API JSON vormingus.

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

Azure OpenAI funktsioonikõnede õppimise jätkamiseks võid teha:

- Funktsiooni rohkem parameetreid, mis võivad aidata õppijatel leida rohkem kursusi.
- Loo teine funktsioonikõne, mis võtab õppijalt rohkem teavet, näiteks nende emakeele
- Loo veahaldus, kui funktsioonikõne ja/või API kõne ei tagasta sobivaid kursusi

Vihje: Järgi [Learn API viite dokumentatsiooni](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) lehte, et näha, kuidas ja kus see teave on saadaval.

## Tubli töö! Jätka teekonda

Pärast selle õppetüki lõpetamist vaata meie [Generatiivse tehisintellekti õppimiskogu](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), et jätkata generatiivse tehisintellekti teadlikkuse tõstmist!

Mine õppetükki 12, kus vaatleme, kuidas [kujundada kasutajakogemust tehisintellekti rakendustele](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->