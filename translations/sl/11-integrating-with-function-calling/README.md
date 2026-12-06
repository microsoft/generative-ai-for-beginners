# Integracija s klicanjem funkcij

[![Integracija s klicanjem funkcij](../../../translated_images/sl/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

V prejšnjih lekcijah ste se že precej naučili. Vendar se lahko še izboljšamo. Med drugim lahko poskrbimo za doslednejšo obliko odgovorov, da bomo z njimi lažje delali v nadaljnjih korakih. Prav tako bomo morda želeli dodati podatke iz drugih virov in tako še obogatiti našo aplikacijo.

To poglavje obravnava zgoraj omenjene težave.

## Uvod

V tej lekciji bomo obravnavali:

- Pojasnili, kaj je klicanje funkcij in za kaj ga lahko uporabimo.
- Ustvarjanje klica funkcije z uporabo Azure OpenAI.
- Integracijo klica funkcije v aplikacijo.

## Cilji učenja

Ob koncu te lekcije boste znali:

- Pojasniti namen uporabe klicanja funkcij.
- Nastaviti klic funkcije z uporabo storitve Azure OpenAI.
- Načrtovati učinkovite klice funkcij za primer uporabe v svoji aplikaciji.

## Scenarij: Izboljšanje našega klepetalnega robota s funkcijami

V tej lekciji želimo za naše izobraževalno zagonsko podjetje zgraditi funkcijo, ki uporabnikom omogoča, da s klepetalnim robotom poiščejo tehnične tečaje. Priporočili jim bomo tečaje, ki ustrezajo njihovi ravni znanja, trenutni vlogi in področju tehnologije, ki jih zanima.

Za izvedbo tega scenarija bomo uporabili kombinacijo:

- `Azure OpenAI` za ustvarjanje klepetalne izkušnje za uporabnika.
- `Microsoft Learn Catalog API` za pomoč uporabnikom pri iskanju tečajev na podlagi njihove zahteve.
- `Function Calling` za zajem uporabnikove poizvedbe in njeno posredovanje funkciji, ki izvede zahtevo API.

Za začetek si oglejmo, zakaj bi sploh želeli uporabiti klicanje funkcij:

## Zakaj klicanje funkcij

Pred uvedbo klicanja funkcij so bili odgovori LLM nestrukturirani in nedosledni. Razvijalci so morali napisati zapleteno kodo za preverjanje veljavnosti, da so se lahko prepričali, da znajo obravnavati vsako različico odgovora. Uporabniki niso mogli dobiti odgovorov na vprašanja, kot je »Kakšno je trenutno vreme v Stockholmu?«. To je zato, ker so bili modeli omejeni na podatke, na katerih so bili naučeni.

Klicanje funkcij je funkcija storitve Azure OpenAI, ki odpravlja naslednje omejitve:

- **Dosledna oblika odgovora**. Če lahko bolje nadzorujemo obliko odgovora, ga lažje vključimo v nadaljnje procese drugih sistemov.
- **Zunanji podatki**. Možnost uporabe podatkov iz drugih virov aplikacije v kontekstu klepeta.

## Prikaz težave s scenarijem

> Če želite izvesti spodnji scenarij, priporočamo uporabo [priloženega zvezka](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst). Lahko pa ga tudi samo spremljate, saj želimo prikazati težavo, pri reševanju katere lahko pomagajo funkcije.

Oglejmo si primer, ki ponazarja težavo z obliko odgovora:

Recimo, da želimo ustvariti zbirko podatkov o študentih, da jim lahko predlagamo ustrezen tečaj. Spodaj sta opisa dveh študentov, ki sta si glede na vsebovane podatke zelo podobna.

1. Vzpostavimo povezavo z našim virom Azure OpenAI:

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

   Spodaj je nekaj kode Python za konfiguracijo povezave z Azure OpenAI. Ker uporabljamo končno točko v1, moramo nastaviti samo `api_key` in `base_url` (`api_version` ni potreben).

1. Ustvarimo dva opisa študentov z uporabo spremenljivk `student_1_description` in `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Zgornja opisa študentov želimo poslati LLM, da razčleni podatke. Te podatke lahko pozneje uporabimo v aplikaciji ter jih pošljemo API-ju ali shranimo v zbirko podatkov.

1. Ustvarimo dva enaka poziva, v katerih LLM naročimo, katere informacije nas zanimajo:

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

   Zgornja poziva LLM-ju naročata, naj izvleče informacije in odgovor vrne v obliki JSON.

1. Ko nastavimo poziva in povezavo z Azure OpenAI, ju bomo zdaj poslali LLM z uporabo `client.responses.create`. Poziv shranimo v spremenljivko `input` in mu dodelimo vlogo `user`. S tem ponazorimo sporočilo, ki ga uporabnik napiše klepetalnemu robotu.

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

Zdaj lahko pošljemo obe zahtevi LLM-ju in pregledamo prejeti odgovor tako, da ga poiščemo na primer tako: `openai_response1.output_text`.

1. Nazadnje lahko odgovor pretvorimo v obliko JSON s klicem `json.loads`:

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

   Čeprav sta poziva enaka in sta si opisa podobna, vidimo, da so vrednosti lastnosti `Grades` oblikovane različno, saj lahko na primer dobimo obliko `3.7` ali `3.7 GPA`.

   Do tega pride, ker LLM kot vhod prejme nestrukturirane podatke v obliki napisanega poziva in vrne tudi nestrukturirane podatke. Potrebujemo strukturirano obliko, da vemo, kaj pričakovati pri shranjevanju ali uporabi teh podatkov.

Kako torej rešimo težavo z oblikovanjem? S klicanjem funkcij lahko zagotovimo, da prejmemo strukturirane podatke. Pri klicanju funkcij LLM dejansko ne kliče ali izvaja nobenih funkcij. Namesto tega ustvarimo strukturo, ki ji LLM sledi pri svojih odgovorih. Te strukturirane odgovore nato uporabimo, da ugotovimo, katero funkcijo naj zaženemo v naših aplikacijah.

![Potek funkcij](../../../translated_images/sl/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Nato lahko rezultat funkcije pošljemo nazaj LLM-ju. LLM se bo odzval v naravnem jeziku in odgovoril na uporabnikovo poizvedbo.

## Primeri uporabe klicev funkcij

Klici funkcij lahko izboljšajo vašo aplikacijo v številnih primerih uporabe, na primer:

- **Klicanje zunanjih orodij**. Klepetalni roboti so odlični pri odgovarjanju na vprašanja uporabnikov. S klicanjem funkcij lahko klepetalni roboti uporabniška sporočila uporabijo za izvedbo določenih opravil. Študent lahko na primer klepetalnega robota prosi: »Pošlji mojemu inštruktorju e-pošto, v kateri mu povej, da potrebujem dodatno pomoč pri tem predmetu.« To lahko sproži klic funkcije `send_email(to: string, body: string)`

- **Ustvarjanje poizvedb API ali zbirke podatkov**. Uporabniki lahko informacije poiščejo z naravnim jezikom, ki se pretvori v oblikovano poizvedbo ali zahtevo API. Primer tega je učitelj, ki vpraša: »Kateri študenti so opravili zadnjo nalogo?« To lahko sproži klic funkcije z imenom `get_completed(student_name: string, assignment: int, current_status: string)`

- **Ustvarjanje strukturiranih podatkov**. Uporabniki lahko vzamejo blok besedila ali CSV in z LLM-jem iz njega izvlečejo pomembne informacije. Študent lahko na primer članek Wikipedije o mirovnih sporazumih pretvori v kartice za učenje z UI. To lahko naredi s klicem funkcije `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Ustvarjanje prvega klica funkcije

Postopek ustvarjanja klica funkcije vključuje tri glavne korake:

1. **Klicanje** API-ja Responses s seznamom vaših funkcij (orodij) in uporabniškim sporočilom.
2. **Branje** odgovora modela za izvedbo dejanja, tj. izvajanje funkcije ali klica API.
3. **Izvedba** novega klica API-ja Responses z odgovorom vaše funkcije, da te informacije uporabite pri pripravi odgovora uporabniku.

![Potek LLM](../../../translated_images/sl/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### 1. korak – ustvarjanje sporočil

Prvi korak je ustvarjanje uporabniškega sporočila. Vrednost lahko dinamično nastavite tako, da uporabite vrednost besedilnega vnosa, ali pa jo določite tukaj. Če prvič uporabljate API Responses, moramo določiti `role` in `content` sporočila.

Vrednost `role` je lahko `system` (za določanje pravil), `assistant` (model) ali `user` (končni uporabnik). Pri klicanju funkcij bomo to nastavili na `user` in dodali vzorčno vprašanje.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Z dodeljevanjem različnih vlog LLM-ju jasno povemo, ali nekaj sporoča sistem ali uporabnik, kar pomaga ustvariti zgodovino pogovora, na kateri lahko LLM gradi.

### 2. korak – ustvarjanje funkcij

Nato bomo določili funkcijo in njene parametre. Tukaj bomo uporabili samo eno funkcijo z imenom `search_courses`, lahko pa ustvarite več funkcij.

> **Pomembno** : Funkcije so vključene v sistemsko sporočilo za LLM in se štejejo v število razpoložljivih žetonov.

Spodaj ustvarimo funkcije kot polje elementov. Vsak element je orodje v ploščati obliki API-ja Responses z lastnostmi `type`, `name`, `description` in `parameters`:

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

Spodaj podrobneje opišimo vsak primerek funkcije:

- `name` - Ime funkcije, ki jo želimo poklicati.
- `description` - Opis delovanja funkcije. Pomembno je, da je opis natančen in jasen.
- `parameters` - Seznam vrednosti in oblik, ki naj jih model ustvari v odgovoru. Polje parametrov je sestavljeno iz elementov z naslednjimi lastnostmi:
  1.  `type` - Podatkovni tip, v katerem bodo shranjene lastnosti.
  1.  `properties` - Seznam določenih vrednosti, ki jih bo model uporabil v svojem odgovoru
      1. `name` - Ključ je ime lastnosti, ki jo bo model uporabil v oblikovanem odgovoru, na primer `product`.
      1. `type` - Podatkovni tip te lastnosti, na primer `string`.
      1. `description` - Opis določene lastnosti.

Na voljo je tudi izbirna lastnost `required` - obvezna lastnost, ki mora biti izpolnjena, da se klic funkcije dokonča.

### 3. korak – izvedba klica funkcije

Ko določimo funkcijo, jo moramo vključiti v klic API-ja Responses. To naredimo tako, da zahtevi dodamo `tools`. V tem primeru je to `tools=functions`.

Na voljo je tudi možnost, da `tool_choice` nastavimo na `auto`. To pomeni, da bomo LLM-ju prepustili odločitev, katero funkcijo naj pokliče na podlagi uporabniškega sporočila, namesto da jo določimo sami.

Spodaj je koda, s katero pokličemo `client.responses.create`. Bodite pozorni, da nastavimo `tools=functions` in `tool_choice="auto"`, s čimer LLM-ju prepustimo izbiro, kdaj bo poklical funkcije, ki smo mu jih ponudili:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Prejeti odgovor zdaj vključuje element `function_call` v `response.output`, ki je videti takole:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Tukaj vidimo, da je bila poklicana funkcija `search_courses` in s katerimi argumenti, ki so navedeni v lastnosti `arguments` v odgovoru JSON.

LLM je poiskal podatke, ki ustrezajo argumentom funkcije, tako da jih je pridobil iz vrednosti, podane parametru `input` v klicu API-ja Responses. Spodaj je opomnik za vrednost `messages`:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Kot lahko vidite, so bili `student`, `Azure` in `beginner` izvlečeni iz `messages` in nastavljeni kot vhodni podatki funkcije. Uporaba funkcij na ta način je odličen način za pridobivanje informacij iz poziva, hkrati pa LLM-ju zagotovimo strukturo in ponovno uporabno funkcionalnost.

Nato si moramo ogledati, kako lahko to uporabimo v naši aplikaciji.

## Integracija klicev funkcij v aplikacijo

Ko preverimo oblikovani odgovor LLM-ja, ga lahko zdaj vključimo v aplikacijo.

### Upravljanje poteka

Za integracijo tega v našo aplikacijo izvedimo naslednje korake:

1. Najprej pokličimo storitve OpenAI in iz odgovora izvlecimo elemente klicev funkcij `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Zdaj določimo funkcijo, ki bo poklicala API Microsoft Learn in pridobila seznam tečajev:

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

   Bodite pozorni, da zdaj ustvarimo dejansko funkcijo Python, ki ustreza imenom funkcij, uvedenim v spremenljivki `functions`. Izvajamo tudi prave klice zunanjega API-ja, da pridobimo potrebne podatke. V tem primeru uporabimo API Microsoft Learn za iskanje modulov za usposabljanje.

Torej, ustvarili smo spremenljivke `functions` in ustrezno funkcijo Python. Kako povemo LLM-ju, naj jih poveže, da bo poklical našo funkcijo Python?

1. Če želimo ugotoviti, ali moramo poklicati funkcijo Python, moramo pregledati odgovor LLM-ja in preveriti, ali je v njem element `function_call`, nato pa poklicati navedeno funkcijo. Spodaj je prikazano, kako izvedemo to preverjanje:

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

   S temi tremi vrsticami izvlečemo ime funkcije in argumente ter izvedemo klic:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Spodaj je izpis ob zagonu naše kode:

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

1. Zdaj bomo posodobljeno sporočilo `messages` poslali LLM-ju, da bomo prejeli odgovor v naravnem jeziku namesto odgovora v obliki JSON iz API-ja.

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

Za nadaljevanje učenja o klicanju funkcij v Azure OpenAI lahko:

- Dodate več parametrov funkcije, ki bi lahko udeležencem pomagali najti več tečajev.
- Ustvarite še en klic funkcije, ki od udeleženca pridobi več informacij, na primer njegov materni jezik.
- Dodate obravnavo napak, kadar klic funkcije in/ali klic API-ja ne vrne nobenega ustreznega tečaja.

Namig: Oglejte si stran [referenčne dokumentacije za Learn API](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst), da preverite, kako in kje so ti podatki na voljo.

## Odlično delo! Nadaljujte svojo pot

Po zaključku te lekcije si oglejte našo [zbirko učnih gradiv o generativni umetni inteligenci](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) in še naprej poglabljajte svoje znanje o generativni umetni inteligenci!

Nadaljujte z lekcijo 12, v kateri si bomo ogledali, kako [oblikovati uporabniško izkušnjo za aplikacije umetne inteligence](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->