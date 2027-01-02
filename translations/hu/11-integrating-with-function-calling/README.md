# Integráció függvényhívással

[![Integráció függvényhívással](../../../translated_images/hu/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

Az előző leckékben már sok mindent megtanultál&#46; De még tovább javíthatunk a megoldáson&#46; Például gondoskodhatunk arról, hogy a válaszok formátuma egységesebb legyen, így könnyebben feldolgozhatók a későbbiekben&#46; Emellett más forrásokból származó adatokkal is bővíthetjük az alkalmazásunkat&#46;

Ez a fejezet a fent említett problémák megoldásával foglalkozik&#46;

## Bevezetés

Ebben a leckében a következőket vesszük át&#58;

- A függvényhívás jelentése és felhasználási területei&#46;
- Függvényhívás létrehozása az Azure OpenAI használatával&#46;
- Függvényhívás integrálása egy alkalmazásba&#46;

## Tanulási célok

A lecke végére képes leszel a következőkre&#58;

- A függvényhívás céljának ismertetése&#46;
- Függvényhívás beállítása az Azure OpenAI szolgáltatással&#46;
- Az alkalmazás felhasználási esetének megfelelő, hatékony függvényhívások megtervezése&#46;

## Forgatókönyv&#58; chatbotunk továbbfejlesztése függvényekkel

Ebben a leckében egy olyan funkciót szeretnénk létrehozni oktatási startupunk számára, amellyel a felhasználók egy chatbot segítségével műszaki kurzusokat kereshetnek&#46; Olyan kurzusokat ajánlunk majd nekik, amelyek megfelelnek a képzettségi szintjüknek, a jelenlegi szerepkörüknek és az őket érdeklő technológiának&#46;

A forgatókönyv megvalósításához a következőket kombináljuk&#58;

- `Azure OpenAI` felhasználói csevegési élmény létrehozásához&#46;
- `Microsoft Learn Catalog API` hogy a felhasználók kérésük alapján kurzusokat találjanak&#46;
- `Function Calling` a felhasználó lekérdezésének fogadásához és függvénynek történő továbbításához az API&#45;kérés végrehajtása érdekében&#46;

Kezdésként nézzük meg, miért szeretnénk egyáltalán függvényhívást használni&#58;

## Miért használjunk függvényhívást?

A függvényhívás megjelenése előtt az LLM&#45;ek strukturálatlan és következetlen válaszokat adtak&#46; A fejlesztőknek összetett ellenőrzőkódot kellett írniuk ahhoz, hogy a válaszok minden változatát kezelni tudják&#46; A felhasználók nem kaphattak olyan kérdésekre választ, mint például&#58; „Milyen az időjárás most Stockholmban?”&#46; Ennek oka, hogy a modellek csak a betanításuk idején rendelkezésre álló adatokra támaszkodhattak&#46;

Az Azure OpenAI szolgáltatás függvényhívás funkciója a következő korlátozásokat küszöböli ki&#58;

- **Egységes válaszformátum**. Ha jobban szabályozhatjuk a válasz formátumát, könnyebben továbbíthatjuk azt más rendszereknek feldolgozásra&#46;
- **Külső adatok**. Az alkalmazás más forrásaiból származó adatok használata csevegési környezetben&#46;

## A probléma bemutatása egy forgatókönyvön keresztül

> Javasoljuk, hogy használd a [mellékelt jegyzetfüzetet](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) ha szeretnéd lefuttatni az alábbi forgatókönyvet&#46; Az ismertetést követve is haladhatsz; egy olyan problémát mutatunk be, amelynek megoldásában a függvények segíthetnek&#46;

Nézzünk egy példát, amely a válaszformátummal kapcsolatos problémát szemlélteti&#58;

Tegyük fel, hogy létre szeretnénk hozni egy adatbázist a tanulókról, hogy a megfelelő kurzusokat javasolhassuk nekik&#46; Alább két tanuló leírása látható; az általuk tartalmazott adatok nagyon hasonlóak&#46;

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

   Az alábbi Python&#45;kód az Azure OpenAI&#45;kapcsolat beállítását mutatja&#46; Mivel a v1 végpontot használjuk, csak a `api_key` és a `base_url` (nem `api_version` szükséges).

1. Két tanuló leírásának létrehozása változók használatával `student_1_description` és `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   A fenti tanulói leírásokat szeretnénk elküldeni egy LLM&#45;nek, hogy elemezze az adatokat&#46; Ezeket az adatokat később felhasználhatjuk az alkalmazásunkban, elküldhetjük egy API&#45;nak, vagy eltárolhatjuk egy adatbázisban&#46;

1. Hozzunk létre két egyforma promptot, amelyekben megadjuk az LLM&#45;nek, milyen információkra vagyunk kíváncsiak&#58;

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

   A fenti promptok arra utasítják az LLM&#45;et, hogy nyerje ki az információkat, és JSON&#45;formátumban adja vissza a választ&#46;

1. A promptok és az Azure OpenAI&#45;kapcsolat beállítása után most elküldjük a promptokat az LLM&#45;nek a következő használatával&#58; `client.responses.create`&#46; A promptot a `input` változóban tároljuk, a szerepkört pedig hozzárendeljük a `user`értékhez&#46; Ezzel azt utánozzuk, mintha egy felhasználó üzenetet írna egy chatbotnak&#46;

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

Most mindkét kérést elküldhetjük az LLM&#45;nek, majd az alábbi módon lekérve megvizsgálhatjuk a kapott választ `openai_response1.output_text`.

1. Végül a válasz JSON&#45;formátumra alakítható a következő meghívásával&#58; `json.loads`:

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

   Bár a promptok megegyeznek, a leírások pedig hasonlóak, azt látjuk, hogy a `Grades` tulajdonság értéke eltérő formátumú lehet, mivel időnként például a következő formátumot kapjuk&#58; `3.7` vagy `3.7 GPA` &#46;

   Ez azért történik, mert az LLM a szöveges prompt formájában strukturálatlan adatot kap, és szintén strukturálatlan adatot ad vissza&#46; Strukturált formátumra van szükségünk, hogy tudjuk, mire számíthatunk az adatok tárolásakor vagy felhasználásakor

Hogyan oldhatjuk meg a formázási problémát? Függvényhívással biztosíthatjuk, hogy strukturált adatokat kapjunk vissza&#46; Függvényhívás esetén az LLM valójában nem hív meg és nem futtat le függvényeket&#46; Ehelyett létrehozunk egy struktúrát, amelyet az LLM követ a válaszadás során&#46; Ezután ezeket a strukturált válaszokat használjuk annak meghatározására, hogy melyik függvényt kell futtatni az alkalmazásainkban&#46;

![függvényhívási folyamat](../../../translated_images/hu/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Ezután a függvény által visszaadott értéket elküldhetjük az LLM&#45;nek&#46; Az LLM természetes nyelven válaszol majd a felhasználó kérdésére&#46;

## A függvényhívások felhasználási esetei

Számos olyan felhasználási eset van, amelyben a függvényhívások javíthatják az alkalmazást, például&#58;

- **Külső eszközök meghívása**. A chatbotok kiválóan alkalmasak arra, hogy megválaszolják a felhasználók kérdéseit&#46; Függvényhívással a chatbotok a felhasználók üzeneteit bizonyos feladatok elvégzésére használhatják&#46; Egy tanuló például megkérheti a chatbotot, hogy „Küldjön e&#45;mailt az oktatómnak arról, hogy további segítségre van szükségem ebben a témában”&#46; Ez meghívhat egy függvényt, amely a következőt végzi&#58; `send_email(to: string, body: string)`

- **API&#45;lekérdezések vagy adatbázis&#45;lekérdezések létrehozása**. A felhasználók természetes nyelven kereshetnek információkat, amelyeket a rendszer formázott lekérdezéssé vagy API&#45;kéréssé alakít&#46; Például egy tanár megkérdezheti&#58; „Kik azok a tanulók, akik elvégezték az előző feladatot?”, aminek hatására meghívható egy nevű függvény&#58; `get_completed(student_name: string, assignment: int, current_status: string)`

- **Strukturált adatok létrehozása**. A felhasználók egy szövegblokk vagy CSV&#45;fájl segítségével kérhetik meg az LLM&#45;et fontos információk kinyerésére&#46; Egy tanuló például békemegállapodásokról szóló Wikipédia&#45;cikkből készíthet MI&#45;alapú tanulókártyákat&#46; Ehhez egy nevű függvény használható&#58; `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Az első függvényhívás létrehozása

A függvényhívás létrehozásának folyamata három fő lépésből áll&#58;

1. **Meghívjuk** a Responses API&#45;t a függvényeink listájával (eszközökkel) és egy felhasználói üzenettel&#46;
2. **Elolvassuk** a modell válaszát, hogy végrehajtsunk egy műveletet, például egy függvényt vagy API&#45;hívást&#46;
3. **Végrehajtunk** egy újabb hívást a Responses API&#45;hoz a függvény válaszával, hogy az információ felhasználásával választ készítsünk a felhasználónak&#46;

![Az LLM működési folyamata](../../../translated_images/hu/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### 1&#46; lépés – üzenetek létrehozása

Első lépésként létrehozunk egy felhasználói üzenetet&#46; Ezt dinamikusan is megadhatjuk egy szövegbeviteli mező értékének felhasználásával, vagy itt is megadhatunk egy értéket&#46; Ha most dolgozol először a Responses API&#45;val, meg kell határoznunk az üzenet `role` és a `content` értékét&#46;

A `role` lehet `system` (szabályokat meghatározó), `assistant` (a modell számára,) vagy `user` (a végfelhasználó számára)&#46; Függvényhívás esetén ezt a következő értékre állítjuk be&#58; `user` és egy mintakérdésre&#46;

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

A különböző szerepkörök hozzárendelésével egyértelművé válik az LLM számára, hogy a rendszer vagy a felhasználó mond&#45;e valamit&#46; Ez segít olyan beszélgetési előzményt létrehozni, amelyre az LLM építhet&#46;

### 2&#46; lépés – függvények létrehozása

Ezután meghatározunk egy függvényt és annak paramétereit&#46; Most egyetlen, nevű függvényt használunk&#58; `search_courses` de több függvényt is létrehozhatsz&#46;

> **Fontos** &#58; A függvények bekerülnek az LLM&#45;nek küldött rendszerüzenetbe, és beleszámítanak a rendelkezésre álló tokenek számába&#46;

Az alábbiakban egy tömbként hozzuk létre a függvényeket&#46; Minden elem egy eszköz a Responses API egyszerűsített formátumában, a következő tulajdonságokkal&#58; `type`, `name`, `description` és `parameters`:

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

- `name` &#45; A meghívni kívánt függvény neve&#46;
- `description` &#45; A függvény működésének leírása&#46; Itt fontos, hogy pontosak és egyértelműek legyünk&#46;
- `parameters` &#45; A modell válaszában megjelenítendő értékek és formátumok listája&#46; A paraméterek tömbje olyan elemekből áll, amelyek a következő tulajdonságokkal rendelkeznek&#58;
  1.  `type` &#45; Az adattípus, amelyként a tulajdonságok tárolódnak&#46;
  1.  `properties` &#45; Azon konkrét értékek listája, amelyeket a modell használ a válaszában
      1. `name` &#45; A kulcs a tulajdonság neve, amelyet a modell a formázott válaszában használ, például&#58; `product`.
      1. `type` &#45; A tulajdonság adattípusa, például&#58; `string`.
      1. `description` &#45; A konkrét tulajdonság leírása&#46;

Van egy opcionális tulajdonság is&#58; `required` &#45; required tulajdonság ahhoz, hogy a függvényhívás végrehajtható legyen&#46;

### 3&#46; lépés – függvényhívás

A függvény meghatározása után bele kell foglalnunk a Responses API&#45;nak küldött hívásba&#46; Ezt úgy tesszük meg, hogy a kéréshez hozzáadjuk a következőt&#58; `tools` &#46; Ebben az esetben `tools=functions`.

Beállítható továbbá a következő is&#58; `tool_choice` erre&#58; `auto`&#46; Ez azt jelenti, hogy a felhasználói üzenet alapján az LLM döntheti el, melyik függvényt hívja meg, ahelyett hogy mi választanánk ki&#46;

Az alábbi kódrészletben a következőt hívjuk meg&#58; `client.responses.create`&#46; Figyeld meg, hogyan állítjuk be a következőt&#58; `tools=functions` és `tool_choice="auto"` , így az LLM választhatja ki, mikor hívja meg az általunk megadott függvényeket&#58;

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

A visszakapott válasz most egy `function_call` elemet tartalmaz a `response.output` részben, például így&#58;

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Itt láthatjuk, hogy a függvényt `search_courses` hívtuk meg, és azt is, hogy milyen argumentumokkal, ahogyan azt a JSON&#45;válasz `arguments` tulajdonsága felsorolja&#46;

Az LLM a függvény argumentumainak megfelelő adatokat tudott meghatározni, miközben kinyerte azokat a Responses API&#45;hívás `input` paraméterének megadott értékből&#46; Emlékeztetőül alább látható a `messages` értéke&#58;

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Ahogy látható, a `student`, `Azure` és a `beginner` a következőből lett kinyerve&#58; `messages` és a függvény bemeneteként lett megadva&#46; A függvények ilyen módon történő használata kiváló lehetőséget nyújt az információk promptból való kinyerésére, ugyanakkor struktúrát ad az LLM&#45;nek, és újrafelhasználható funkcionalitást biztosít&#46;

Ezután azt kell megnéznünk, hogyan használhatjuk ezt az alkalmazásunkban&#46;

## Függvényhívások integrálása egy alkalmazásba

Miután teszteltük az LLM formázott válaszát, integrálhatjuk azt egy alkalmazásba&#46;

### A folyamat kezelése

Az alkalmazásba való integráláshoz hajtsuk végre a következő lépéseket&#58;

1. Először hívjuk meg az OpenAI&#45;szolgáltatásokat, és nyerjük ki a függvényhívás&#45;elemeket a válaszból `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Most meghatározzuk azt a függvényt, amely meghívja a Microsoft Learn API&#45;t, hogy lekérje a kurzusok listáját&#58;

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

   Figyeld meg, hogy most egy tényleges Python&#45;függvényt hozunk létre, amely megfelel a következőben bevezetett függvényneveknek&#58; `functions` változó&#46; Emellett valódi külső API&#45;hívásokat indítunk a szükséges adatok lekéréséhez&#46; Ebben az esetben a Microsoft Learn API&#45;t használjuk képzési modulok keresésére&#46;

Rendben, létrehoztuk a `functions` változókat és egy hozzájuk tartozó Python&#45;függvényt&#46; Hogyan tudjuk megadni az LLM&#45;nek, hogy hogyan kapcsolja össze ezt a kettőt, hogy meghívja a Python&#45;függvényünket?

1. Annak megállapításához, hogy meg kell&#45;e hívnunk egy Python&#45;függvényt, meg kell vizsgálnunk az LLM válaszát, és ellenőriznünk kell, hogy tartalmaz&#45;e `function_call` elemet; ha igen, meghívjuk a megjelölt függvényt&#46; Az alábbi módon végezheted el az említett ellenőrzést&#58;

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

   Ez a három sor kinyeri a függvény nevét és az argumentumokat, majd meghívja a függvényt&#58;

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Alább látható a kód futtatásának eredménye&#58;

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

1. Most elküldjük a frissített üzenetet, `messages` az LLM&#45;nek, hogy API&#45;válaszként kapott JSON&#45;formátumú válasz helyett természetes nyelvű választ kapjunk&#46;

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

Az Azure OpenAI Function Calling használatával kapcsolatos tanulmányaid folytatásához készíthetsz például:

- További függvényparamétereket, amelyek segíthetnek a tanulóknak további tanfolyamokat találni.
- Egy újabb függvényhívást, amely több információt kér a tanulótól, például az anyanyelvét
- Hibakezelést arra az esetre, ha a függvényhívás és/vagy az API-hívás nem ad vissza megfelelő tanfolyamokat

Tipp: kövesd a [Learn API referencia-dokumentációját](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) oldalt, hogy lásd, hogyan és hol érhető el ez az adat.

## Szép munka! Folytasd az utat

A lecke elvégzése után tekintsd meg a [Generatív MI-tanulási gyűjteményt](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) hogy tovább bővítsd a generatív MI-vel kapcsolatos ismereteidet!

Lépj tovább a 12. leckére, ahol megnézzük, hogyan lehet [UX-et tervezni MI-alkalmazásokhoz](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->