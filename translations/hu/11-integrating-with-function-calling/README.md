# Integráció függvényhívással

[![Integráció függvényhívással](../../../translated_images/hu/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

Az előző leckékben már sok mindent megtanultál, de még van hová fejlődnünk&#46; Többek között egységesebb válaszformátumra törekedhetünk, hogy később könnyebb legyen feldolgozni a válaszokat&#46; Más forrásokból származó adatokkal is gazdagíthatjuk az alkalmazásunkat&#46;

Ez a fejezet a fenti problémák megoldásával foglalkozik&#46;

## Bevezetés

Ebben a leckében a következőkről lesz szó&#58;

- Mi a függvényhívás, és mire használható?
- Függvényhívás létrehozása az Azure OpenAI használatával&#46;
- Függvényhívás integrálása egy alkalmazásba&#46;

## Tanulási célok

A lecke végére képes leszel&#58;

- Elmagyarázni a függvényhívás célját&#46;
- Függvényhívást beállítani az Azure OpenAI Service használatával&#46;
- Az alkalmazásod felhasználási esetéhez hatékony függvényhívásokat tervezni&#46;

## Forgatókönyv&#58; chatbotunk továbbfejlesztése függvényekkel

Ebben a leckében egy olyan funkciót szeretnénk létrehozni az oktatási startupunk számára, amely lehetővé teszi a felhasználóknak, hogy chatbot segítségével technikai kurzusokat keressenek&#46; A készségszintjüknek, jelenlegi munkakörüknek és az őket érdeklő technológiának megfelelő kurzusokat fogunk ajánlani&#46;

A forgatókönyv megvalósításához a következőket használjuk együtt&#58;

- `Azure OpenAI` a felhasználói csevegési élmény létrehozásához&#46;
- `Microsoft Learn Catalog API` hogy a felhasználók kérésük alapján kurzusokat találjanak&#46;
- `Function Calling` a felhasználó kérésének fogadásához és egy függvényhez továbbításához, amely elküldi az API&#45;kérést&#46;

Kezdésként nézzük meg, miért is érdemes függvényhívást használni&#58;

## Miért használjunk függvényhívást?

A függvényhívás megjelenése előtt az LLM&#45;ek válaszai strukturálatlanok és következetlenek voltak&#46; A fejlesztőknek összetett ellenőrző kódot kellett írniuk, hogy a válaszok minden változatát kezelni tudják&#46; A felhasználók nem kaphattak választ például arra, hogy „Milyen most az idő Stockholmban?”&#46; Ennek oka, hogy a modellek ismeretei a tanítóadatok időbeli határáig terjedtek&#46;

A függvényhívás az Azure OpenAI Service egyik funkciója, amely a következő korlátok leküzdésére szolgál&#58;

- **Egységes válaszformátum**. Ha jobban szabályozhatjuk a válasz formátumát, könnyebben továbbíthatjuk azt más rendszereknek feldolgozásra&#46;
- **Külső adatok**. Lehetővé teszi, hogy egy alkalmazás más forrásokból származó adatokat használjon fel a csevegésben&#46;

## A probléma szemléltetése egy forgatókönyvvel

> Javasoljuk, hogy használd a [mellékelt notebookot](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) , ha futtatni szeretnéd az alábbi forgatókönyvet&#46; Akár csak követheted is a leírást, hiszen egy olyan problémát szemléltetünk, amelynek megoldásában a függvények segíthetnek&#46;

Nézzünk egy példát, amely szemlélteti a válaszformátummal kapcsolatos problémát&#58;

Tegyük fel, hogy adatbázist szeretnénk létrehozni a tanulók adataiból, hogy megfelelő kurzusokat ajánlhassunk nekik&#46; Az alábbiakban két tanuló leírása látható, amelyek nagyon hasonló adatokat tartalmaznak&#46;

1. Hozzunk létre kapcsolatot az Azure OpenAI&#45;erőforrásunkkal&#58;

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

   Az alábbi Python&#45;kód konfigurálja az Azure OpenAI&#45;kapcsolatunkat&#46; Mivel a v1 végpontot használjuk, csak a következőket kell beállítanunk&#58; `api_key` és `base_url` (a `api_version` megadása nem szükséges).

1. Hozzunk létre két tanulói leírást a következő változók használatával&#58; `student_1_description` és `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   A fenti tanulói leírásokat elküldjük egy LLM&#45;nek az adatok feldolgozására&#46; Ezeket az adatokat később felhasználhatjuk az alkalmazásunkban, elküldhetjük egy API&#45;nak vagy tárolhatjuk egy adatbázisban&#46;

1. Hozzunk létre két azonos promptot, amelyekben megadjuk az LLM&#45;nek, milyen információk érdekelnek minket&#58;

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

   A fenti promptok arra utasítják az LLM&#45;et, hogy nyerje ki az információkat, és JSON formátumban adja vissza a választ&#46;

1. A promptok és az Azure OpenAI&#45;kapcsolat beállítása után a promptokat a következő segítségével küldjük el az LLM&#45;nek&#58; `client.responses.create`&#46; A promptot a következő változóban tároljuk&#58; `input` és a következő szerepkört rendeljük hozzá&#58; `user`&#46; Ezzel azt utánozzuk, ahogyan egy felhasználó üzenetet ír egy chatbotnak&#46;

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

Most mindkét kérést elküldhetjük az LLM&#45;nek, és megvizsgálhatjuk a kapott válaszokat a következő segítségével&#58; `openai_response1.output_text`.

1. Végül a következő meghívásával JSON formátumra alakíthatjuk a választ&#58; `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   1&#46; válasz&#58;

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   2&#46; válasz&#58;

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   Bár a promptok azonosak, és a leírások hasonlóak, láthatjuk, hogy a következő tulajdonság értékei eltérő formátumúak&#58; `Grades` &#46; Előfordulhat például, hogy a következő formátumot kapjuk&#58; `3.7` vagy `3.7 GPA` &#46;

   Ez azért történik, mert az LLM a leírt prompt formájában strukturálatlan adatokat kap, és szintén strukturálatlan adatokat ad vissza&#46; Strukturált formátumra van szükségünk, hogy tudjuk, mire számíthatunk az adatok tárolásakor vagy felhasználásakor&#46;

Hogyan oldhatjuk meg tehát a formázási problémát? Függvényhívással biztosíthatjuk, hogy strukturált adatokat kapjunk vissza&#46; Függvényhívás használatakor az LLM valójában nem hív meg és nem futtat függvényeket&#46; Ehelyett létrehozunk egy struktúrát, amelyet az LLM a válaszaiban követ&#46; A strukturált válaszok alapján tudjuk eldönteni, melyik függvényt futtassuk az alkalmazásunkban&#46;

![Függvényhívás folyamata](../../../translated_images/hu/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Ezután a függvény által visszaadott eredményt elküldhetjük az LLM&#45;nek&#46; Az LLM természetes nyelven válaszolja meg a felhasználó kérdését&#46;

## A függvényhívások felhasználási esetei

A függvényhívások számos módon javíthatják az alkalmazást, például&#58;

- **Külső eszközök meghívása**. A chatbotok kiválóan alkalmasak a felhasználók kérdéseinek megválaszolására&#46; Függvényhívással a chatbotok bizonyos feladatokat is elvégezhetnek a felhasználói üzenetek alapján&#46; Egy tanuló például megkérheti a chatbotot&#58; „Küldj e&#45;mailt az oktatómnak arról, hogy további segítségre van szükségem ebben a témában&#46;” Ez meghívhatja a következő függvényt&#58; `send_email(to: string, body: string)`

- **API&#45; vagy adatbázis&#45;lekérdezések létrehozása**. A felhasználók természetes nyelven kereshetnek információt, amelyet a rendszer formázott lekérdezéssé vagy API&#45;kéréssé alakít&#46; Például egy tanár megkérdezheti&#58; „Mely tanulók teljesítették az utolsó feladatot?”, ami meghívhatja a következő nevű függvényt&#58; `get_completed(student_name: string, assignment: int, current_status: string)`

- **Strukturált adatok létrehozása**. A felhasználók egy szövegblokkból vagy CSV&#45;adatokból az LLM segítségével kinyerhetik a fontos információkat&#46; Egy tanuló például egy békeszerződésekről szóló Wikipédia&#45;cikkből AI&#45;alapú tanulókártyákat készíthet&#46; Ehhez a következő nevű függvény használható&#58; `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Az első függvényhívás létrehozása

A függvényhívás létrehozása három fő lépésből áll&#58;

1. **Hívás küldése** a Responses API&#45;nak a függvények listájával (tools) és egy felhasználói üzenettel&#46;
2. **A modell válaszának kiolvasása** egy művelet, például egy függvény vagy API&#45;hívás végrehajtásához&#46;
3. **Újabb hívás küldése** a Responses API&#45;nak a függvény válaszával, hogy az információk alapján választ készítsen a felhasználónak&#46;

![Az LLM folyamata](../../../translated_images/hu/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### 1&#46; lépés – üzenetek létrehozása

Az első lépés egy felhasználói üzenet létrehozása&#46; Ezt dinamikusan is megadhatjuk egy szövegbeviteli mező értékéből, de itt is hozzárendelhetünk egy értéket&#46; Ha most használjuk először a Responses API&#45;t, meg kell határoznunk az üzenet következő mezőit&#58; `role` és `content` &#46;

A `role` értéke lehet `system` (szabályok létrehozása), `assistant` (a modell) vagy `user` (a végfelhasználó)&#46; Függvényhívásnál a következőt állítjuk be&#58; `user` , és megadunk egy példakérdést&#46;

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

A különböző szerepkörök hozzárendelésével egyértelművé válik az LLM számára, hogy a rendszer vagy a felhasználó mond&#45;e valamit&#46; Ez segít olyan beszélgetési előzményt kialakítani, amelyre az LLM építhet&#46;

### 2&#46; lépés – függvények létrehozása

Ezután meghatározunk egy függvényt és annak paramétereit&#46; Itt csak egy függvényt használunk, amelynek neve `search_courses` , de több függvényt is létrehozhatunk&#46;

> **Fontos** &#58; A függvények az LLM&#45;nek küldött rendszerüzenet részét képezik, és beleszámítanak a rendelkezésre álló tokenkeretbe&#46;

Az alábbiakban a függvényeket elemek tömbjeként hozzuk létre&#46; Minden elem egy eszköz a Responses API lapos formátumában, a következő tulajdonságokkal&#58; `type`, `name`, `description` és `parameters`:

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

Az alábbiakban részletesebben ismertetjük az egyes függvénypéldányokat&#58;

- `name` – A meghívni kívánt függvény neve&#46;
- `description` – A függvény működésének leírása&#46; Fontos, hogy pontos és egyértelmű legyen&#46;
- `parameters` – Az értékek listája és a formátum, amelyet a modelltől a válaszában várunk&#46; A paraméterek tömbjének elemei a következő tulajdonságokkal rendelkeznek&#58;
  1.  `type` – A tulajdonságok tárolásához használt adattípus&#46;
  1.  `properties` – Azon konkrét értékek listája, amelyeket a modell a válaszához használ&#46;
      1. `name` – A kulcs annak a tulajdonságnak a neve, amelyet a modell a formázott válaszában használ, például `product`.
      1. `type` – A tulajdonság adattípusa, például `string`.
      1. `description` – Az adott tulajdonság leírása&#46;

Van egy opcionális tulajdonság is&#58; `required` – a függvényhívás teljesítéséhez szükséges tulajdonság&#46;

### 3&#46; lépés – a függvényhívás végrehajtása

A függvény meghatározása után be kell foglalnunk azt a Responses API&#45;nak küldött hívásba&#46; Ehhez hozzáadjuk a következőt&#58; `tools` a kéréshez&#46; Ebben az esetben&#58; `tools=functions`.

Arra is van lehetőség, hogy a következő értékét&#58; `tool_choice` erre állítsuk&#58; `auto`&#46; Ez azt jelenti, hogy a felhasználói üzenet alapján az LLM&#45;re bízzuk annak eldöntését, melyik függvényt hívja meg, ahelyett hogy mi választanánk ki&#46;

Az alábbi kódban meghívjuk a következőt&#58; `client.responses.create`&#46; Figyeld meg, hogyan állítjuk be a következőket&#58; `tools=functions` és `tool_choice="auto"` , így az LLM döntheti el, mikor hívja meg az általunk megadott függvényeket&#58;

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

A visszaérkező válasz most már tartalmaz egy `function_call` elemet a következőben&#58; `response.output` , amely így néz ki&#58;

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Itt láthatjuk, hogyan hívtuk meg a következő függvényt&#58; `search_courses` , és milyen argumentumokkal, amelyeket a JSON&#45;válasz következő tulajdonsága sorol fel&#58; `arguments` &#46;

A következtetés az, hogy az LLM megtalálta a függvény argumentumainak megfelelő adatokat, mivel kinyerte azokat a Responses API&#45;hívás következő paraméterének megadott értékből&#58; `input` &#46; Emlékeztetőül itt látható a következő értéke&#58; `messages` &#58;

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Amint látható, a `student`, `Azure` és `beginner` értékét kinyerte a következőből&#58; `messages` , és a függvény bemeneteként állította be&#46; A függvények ilyen használatával hatékonyan nyerhetünk ki információkat egy promptból, miközben struktúrát biztosítunk az LLM számára, és újrafelhasználható funkciókat hozunk létre&#46;

Ezután nézzük meg, hogyan használhatjuk ezt az alkalmazásunkban&#46;

## Függvényhívások integrálása egy alkalmazásba

Miután teszteltük az LLM formázott válaszát, integrálhatjuk ezt egy alkalmazásba&#46;

### A folyamat kezelése

Az alkalmazásunkba történő integráláshoz hajtsuk végre a következő lépéseket&#58;

1. Először indítsuk el a hívást az OpenAI&#45;szolgáltatások felé, és nyerjük ki a függvényhívási elemeket a válaszból a következővel&#58; `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Most meghatározzuk azt a függvényt, amely meghívja a Microsoft Learn API&#45;t a kurzusok listájának lekéréséhez&#58;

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

   Figyeld meg, hogy most egy tényleges Python&#45;függvényt hozunk létre, amely a következő változóban megadott függvénynevekhez van hozzárendelve&#58; `functions` &#46; Valódi külső API&#45;hívásokat is indítunk a szükséges adatok lekéréséhez&#46; Ebben az esetben a Microsoft Learn API segítségével keresünk képzési modulokat&#46;

Rendben, létrehoztuk a `functions` változókat és egy megfelelő Python&#45;függvényt&#46; Hogyan jelezzük az LLM&#45;nek, hogyan kapcsolja össze őket, hogy meghívja a Python&#45;függvényünket?

1. Annak megállapításához, hogy meg kell&#45;e hívnunk egy Python&#45;függvényt, meg kell vizsgálnunk az LLM válaszát, és ellenőriznünk kell, hogy szerepel&#45;e benne egy `function_call` elem, majd meg kell hívnunk a megjelölt függvényt&#46; Az alábbiakban látható, hogyan végezhető el az említett ellenőrzés&#58;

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

   Ez a három sor biztosítja, hogy kinyerjük a függvény nevét és argumentumait, majd végrehajtsuk a hívást&#58;

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Az alábbiakban a kód futtatásának kimenete látható&#58;

   **Kimenet**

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

1. Most elküldjük a frissített üzenetet, `messages` az LLM&#45;nek, hogy API&#45;ból származó JSON formátumú válasz helyett természetes nyelvű választ kapjunk&#46;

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

   **Kimenet**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## Feladat

Az Azure OpenAI függvényhívásokról szerzett ismereteid bővítéséhez készíthetsz:

- További függvényparamétereket, amelyek segíthetnek a tanulóknak több kurzust találni.
- Hozz létre egy másik függvényhívást, amely további információkat kér a tanulóról, például az anyanyelvét
- Hozz létre hibakezelést arra az esetre, ha a függvényhívás és/vagy az API-hívás nem ad vissza megfelelő kurzusokat

Tipp: A [Learn API-referenciadokumentáció](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) oldalán megtudhatod, hogy ezek az adatok hol és hogyan érhetők el.

## Szép munka! Folytasd az utat

A lecke elvégzése után tekintsd meg a [Generatív MI-tanulási gyűjteményünket](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), hogy tovább mélyítsd a generatív MI-vel kapcsolatos tudásodat!

Lépj tovább a 12. leckére, ahol megnézzük, hogyan [tervezzünk felhasználói élményt MI-alkalmazásokhoz](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->