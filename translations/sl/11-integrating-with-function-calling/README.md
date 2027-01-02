# Integracija s klicanjem funkcij

[![Integracija s klicanjem funkcij](../../../translated_images/sl/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

V prejšnjih lekcijah ste se že precej naučili. Vendar lahko stvari še izboljšamo. Med drugim lahko poskrbimo za doslednejšo obliko odgovorov, da jih bomo pozneje lažje obdelali. Poleg tega bomo morda želeli dodati podatke iz drugih virov in tako še obogatiti svojo aplikacijo.

To poglavje obravnava zgoraj omenjene težave.

## Uvod

V tej lekciji bomo obravnavali:

- Pojasniti, kaj je klicanje funkcij in za kaj se uporablja.
- Ustvariti klic funkcije z uporabo Azure OpenAI.
- Vključiti klic funkcije v aplikacijo.

## Cilji učenja

Ob koncu te lekcije boste znali:

- Pojasniti namen uporabe klicanja funkcij.
- Nastaviti klic funkcije z uporabo storitve Azure OpenAI.
- Načrtovati učinkovite klice funkcij za primere uporabe v svoji aplikaciji.

## Scenarij: Izboljšanje našega klepetalnega robota s funkcijami

V tej lekciji želimo za naše izobraževalno zagonsko podjetje zgraditi funkcijo, ki uporabnikom omogoča iskanje tehničnih tečajev s klepetalnim robotom. Priporočali jim bomo tečaje, ki ustrezajo njihovi ravni znanja, trenutni vlogi in zanimanju za tehnologijo.

Za izvedbo tega scenarija bomo uporabili kombinacijo:

- `Azure OpenAI` za ustvarjanje klepetalne izkušnje za uporabnika.
- `Microsoft Learn Catalog API` za pomoč uporabnikom pri iskanju tečajev glede na njihovo zahtevo.
- `Function Calling` za posredovanje uporabnikove poizvedbe funkciji, ki bo izvedla zahtevo API.

Za začetek si poglejmo, zakaj bi sploh želeli uporabiti klicanje funkcij:

## Zakaj klicanje funkcij

Pred uvedbo klicanja funkcij so bili odgovori jezikovnih modelov (LLM) nestrukturirani in nedosledni. Razvijalci so morali napisati zapleteno kodo za preverjanje, da so lahko obravnavali vse različice odgovora. Uporabniki niso mogli dobiti odgovorov na vprašanja, kot je »Kakšno je trenutno vreme v Stockholmu?«. To je zato, ker so bili modeli omejeni na podatke, na katerih so bili naučeni.

Klicanje funkcij je funkcija storitve Azure OpenAI, ki odpravlja naslednje omejitve:

- **Dosledna oblika odgovora**. Če lahko bolje nadzorujemo obliko odgovora, ga lažje vključimo v nadaljnjo obdelavo v drugih sistemih.
- **Zunanji podatki**. Možnost uporabe podatkov iz drugih virov aplikacije v kontekstu klepeta.

## Prikaz težave s scenarijem

> Priporočamo, da uporabite [priloženi zvezek](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) če želite izvesti spodnji scenarij. Lahko pa samo sledite razlagi, saj želimo prikazati težavo, pri reševanju katere lahko pomagajo funkcije.

Oglejmo si primer, ki ponazarja težavo z obliko odgovora:

Recimo, da želimo ustvariti zbirko podatkov o študentih, da jim bomo lahko priporočili ustrezen tečaj. Spodaj sta opisa dveh študentov, ki vsebujeta zelo podobne podatke.

1. Vzpostavimo povezavo z virom Azure OpenAI:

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

   Spodaj je nekaj kode Python za konfiguracijo povezave z Azure OpenAI. Ker uporabljamo končno točko v1, moramo nastaviti samo `api_key` in `base_url` (ni `api_version` potreben).

1. Ustvarjanje dveh opisov študentov z uporabo spremenljivk `student_1_description` in `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Zgornja opisa študentov želimo poslati jezikovnemu modelu LLM, da razčleni podatke. Te podatke lahko pozneje uporabimo v aplikaciji ter jih pošljemo v API ali shranimo v zbirko podatkov.

1. Ustvarimo dva enaka poziva, v katerih modelu LLM naročimo, katere informacije nas zanimajo:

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

   Zgornja poziva naročata modelu LLM, naj izlušči informacije in odgovor vrne v obliki JSON.

1. Ko nastavimo poziva in povezavo z Azure OpenAI, ju bomo zdaj poslali modelu LLM z uporabo `client.responses.create`. Poziv shranimo v spremenljivko `input` in dodelimo vlogo `user`. S tem posnemamo sporočilo, ki ga uporabnik napiše klepetalnemu robotu.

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

Zdaj lahko obe zahtevi pošljemo modelu LLM in pregledamo prejeti odgovor, tako da ga poiščemo na naslednji način `openai_response1.output_text`.

1. Nazadnje lahko odgovor pretvorimo v obliko JSON tako, da pokličemo `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   Odgovor 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   Odgovor 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   Čeprav sta poziva enaka in sta si opisa podobna, vidimo, da so vrednosti lastnosti `Grades` oblikovane različno, saj lahko včasih dobimo obliko `3.7` ali `3.7 GPA` na primer.

   Do tega pride, ker model LLM prejme nestrukturirane podatke v obliki napisanega poziva in vrne prav tako nestrukturirane podatke. Potrebujemo strukturirano obliko, da vemo, kaj lahko pričakujemo, ko te podatke shranjujemo ali uporabljamo.

Kako torej rešimo težavo z oblikovanjem? S klicanjem funkcij lahko zagotovimo, da prejmemo strukturirane podatke. Pri klicanju funkcij model LLM funkcij dejansko ne pokliče ali izvede. Namesto tega določimo strukturo, ki naj ji model sledi pri svojih odgovorih. Te strukturirane odgovore nato uporabimo za določanje, katero funkcijo naj zaženemo v aplikaciji.

![potek funkcije](../../../translated_images/sl/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Nato lahko rezultat funkcije pošljemo nazaj modelu LLM. Ta bo odgovoril v naravnem jeziku in tako odgovoril na uporabnikovo poizvedbo.

## Primeri uporabe klicev funkcij

Klici funkcij lahko izboljšajo aplikacijo v številnih različnih primerih uporabe, na primer:

- **Klicanje zunanjih orodij**. Klepetalni roboti odlično odgovarjajo na vprašanja uporabnikov. S klicanjem funkcij lahko na podlagi uporabnikovih sporočil izvedejo določena opravila. Študent lahko na primer prosi klepetalnega robota: »Pošlji e-pošto mojemu predavatelju in mu povej, da pri tem predmetu potrebujem dodatno pomoč.« To lahko sproži klic funkcije `send_email(to: string, body: string)`

- **Ustvarjanje poizvedb API ali zbirk podatkov**. Uporabniki lahko informacije poiščejo v naravnem jeziku, ki se pretvori v oblikovano poizvedbo ali zahtevo API. Primer je učitelj, ki vpraša: »Kateri študenti so opravili zadnjo nalogo?« To lahko sproži klic funkcije z imenom `get_completed(student_name: string, assignment: int, current_status: string)`

- **Ustvarjanje strukturiranih podatkov**. Uporabniki lahko jezikovni model LLM uporabijo za izluščenje pomembnih informacij iz besedilnega bloka ali datoteke CSV. Študent lahko na primer članek Wikipedije o mirovnih sporazumih pretvori v učne kartice z umetno inteligenco. To lahko naredi s funkcijo z imenom `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Ustvarjanje prvega klica funkcije

Postopek ustvarjanja klica funkcije vključuje tri glavne korake:

1. **Klicanje** API-ja Responses s seznamom svojih funkcij (orodij) in uporabniškim sporočilom.
2. **Branje** odgovora modela za izvedbo dejanja, na primer izvajanje funkcije ali klica API.
3. **Izvedba** novega klica API-ja Responses z odgovorom funkcije, da te informacije uporabimo za pripravo odgovora uporabniku.

![Potek LLM](../../../translated_images/sl/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### 1. korak – ustvarjanje sporočil

Prvi korak je ustvariti uporabniško sporočilo. Vrednost lahko dinamično dodelite tako, da jo pridobite iz besedilnega vnosa, ali pa jo določite tukaj. Če API Responses uporabljate prvič, moramo določiti `role` in `content` sporočila.

Vloga `role` je lahko `system` (ustvarjanje pravil), `assistant` (modela) ali `user` (končnega uporabnika). Pri klicanju funkcij jo bomo nastavili na `user` in dodali vzorčno vprašanje.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Z dodelitvijo različnih vlog modelu LLM jasno povemo, ali nekaj sporoča sistem ali uporabnik. Tako lahko zgradimo zgodovino pogovora, na kateri lahko model LLM gradi naprej.

### 2. korak – ustvarjanje funkcij

Nato bomo določili funkcijo in njene parametre. Tukaj bomo uporabili samo eno funkcijo z imenom `search_courses` , lahko pa ustvarite več funkcij.

> **Pomembno** : Funkcije so vključene v sistemsko sporočilo za model LLM in se vštevajo v razpoložljivo število žetonov.

Spodaj ustvarimo funkcije kot polje elementov. Vsak element je orodje v ploski obliki API-ja Responses z lastnostmi `type`, `name`, `description` in `parameters`:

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

Podrobneje si oglejmo vsak primerek funkcije:

- `name` - Ime funkcije, ki jo želimo poklicati.
- `description` - Opis delovanja funkcije. Pomembno je, da je natančen in jasen.
- `parameters` - Seznam vrednosti in njihove oblike, ki naj jih model ustvari v odgovoru. Polje parameters je sestavljeno iz elementov z naslednjimi lastnostmi:
  1.  `type` - Vrsta podatkov, v kateri bodo shranjene lastnosti.
  1.  `properties` - Seznam določenih vrednosti, ki jih bo model uporabil v odgovoru.
      1. `name` - Ključ je ime lastnosti, ki jo bo model uporabil v oblikovanem odgovoru, na primer `product`.
      1. `type` - Vrsta podatkov te lastnosti, na primer `string`.
      1. `description` - Opis določene lastnosti.

Obstaja tudi izbirna lastnost `required` - lastnost required, ki je potrebna za dokončanje klica funkcije.

### 3. korak – izvedba klica funkcije

Ko določimo funkcijo, jo moramo vključiti v klic API-ja Responses. To naredimo tako, da zahtevi dodamo `tools` . V tem primeru `tools=functions`.

Na voljo je tudi možnost nastavitve `tool_choice` na `auto`. Tako prepustimo modelu LLM, da na podlagi uporabniškega sporočila izbere funkcijo, ki naj jo pokliče, namesto da jo določimo sami.

Spodaj je koda, v kateri pokličemo `client.responses.create`. Opazite, kako nastavimo `tools=functions` in `tool_choice="auto"` ter tako modelu LLM omogočimo izbiro, kdaj bo poklical funkcije, ki smo mu jih ponudili:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Prejeti odgovor zdaj vključuje element `function_call` v `response.output` ki je videti takole:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Tukaj vidimo, kako je bila poklicana funkcija `search_courses` in s katerimi argumenti, kot je navedeno v lastnosti `arguments` v odgovoru JSON.

Model LLM je iz ponujene vrednosti lahko izluščil podatke, ki ustrezajo argumentom funkcije, `input` parametru v klicu API-ja Responses. Spodaj je opomnik za vrednost `messages` :

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Kot lahko vidite, sta bila `student`, `Azure` in `beginner` izluščena iz `messages` in nastavljena kot vhodna podatka za funkcijo. Uporaba funkcij na ta način je odličen način za izluščenje informacij iz poziva, hkrati pa modelu LLM zagotavlja strukturo in ponovno uporabno funkcionalnost.

Nato moramo preveriti, kako lahko to uporabimo v aplikaciji.

## Vključevanje klicev funkcij v aplikacijo

Ko preizkusimo oblikovani odgovor modela LLM, ga lahko vključimo v aplikacijo.

### Upravljanje poteka

Če želimo to vključiti v aplikacijo, izvedimo naslednje korake:

1. Najprej pokličimo storitve OpenAI in iz odgovora izluščimo elemente klica funkcije `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Zdaj bomo določili funkcijo, ki bo poklicala API Microsoft Learn in pridobila seznam tečajev:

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

   Opazite, da zdaj ustvarimo dejansko funkcijo Python, ki ustreza imenom funkcij, uvedenim v spremenljivki `functions` . Izvajamo tudi prave zunanje klice API, da pridobimo potrebne podatke. V tem primeru uporabimo API Microsoft Learn za iskanje učnih modulov.

V redu, ustvarili smo `functions` spremenljivke in ustrezno funkcijo Python. Kako modelu LLM povemo, naj ju poveže, da bo poklical našo funkcijo Python?

1. Če želimo ugotoviti, ali moramo poklicati funkcijo Python, moramo pregledati odgovor modela LLM in preveriti, ali je v njem element `function_call` , nato pa poklicati navedeno funkcijo. Tako lahko izvedete omenjeno preverjanje:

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

   S temi tremi vrsticami izluščimo ime funkcije in argumente ter izvedemo klic:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Spodaj je izhod ob izvajanju naše kode:

   **Izhod**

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

1. Zdaj bomo posodobljeno sporočilo `messages` poslali modelu LLM, da bomo namesto odgovora v obliki JSON API prejeli odgovor v naravnem jeziku.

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

   **Izhod**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## Naloga

Za nadaljevanje učenja o Azure OpenAI Function Calling lahko izdelate:

- Več parametrov funkcije, ki bi lahko učencem pomagali najti več tečajev.
- Ustvarite še en klic funkcije, ki od učenca pridobi več informacij, na primer njegov materni jezik
- Ustvarite obravnavo napak, kadar klic funkcije in/ali klic API-ja ne vrne nobenih ustreznih tečajev

Namig: Sledite [dokumentaciji za referenčni API Learn](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) in si oglejte, kako in kje so ti podatki na voljo.

## Odlično opravljeno! Nadaljujte potovanje

Po zaključku te lekcije si oglejte našo zbirko [zbirko učnih gradiv o generativni umetni inteligenci](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) in še poglobite svoje znanje o generativni umetni inteligenci!

Pojdite na lekcijo 12, kjer bomo pogledali, kako [oblikovati uporabniško izkušnjo za aplikacije umetne inteligence](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->