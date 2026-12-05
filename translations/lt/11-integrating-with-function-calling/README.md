# Integracija su funkcijų kvietimu

[![Integracija su funkcijų kvietimu](../../../translated_images/lt/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

Iki šiol jūs jau nemažai išmokote ankstesniuose pamokose. Vis dėlto, galime toliau tobulėti. Kai kuriuos dalykus galime spręsti, kaip gauti nuoseklesnį atsakymo formatą, kad būtų lengviau dirbti su atsakymu vėliau. Taip pat galbūt norėsime pridėti duomenų iš kitų šaltinių, kad dar labiau praturtintume mūsų programą.

Aukščiau minimos problemos yra tai, ką šis skyrius sieks spręsti.

## Įvadas

Ši pamoka apims:

- Paaiškinti, kas yra funkcijų kvietimas ir kokiose situacijose jis naudojamas.
- Kaip sukurti funkcijos kvietimą naudojant Azure OpenAI.
- Kaip integruoti funkcijos kvietimą į programą.

## Mokymosi tikslai

Šios pamokos pabaigoje jūs gebėsite:

- Paaiškinti funkcijų kvietimo naudojimo paskirtį.
- Sukonfigūruoti funkcijų kvietimą naudojant Azure OpenAI paslaugą.
- Sukurti efektyvius funkcijų kvietimus pagal jūsų programos poreikius.

## Scenarijus: mūsų pokalbių roboto patobulinimas naudojant funkcijas

Šiai pamokai norime sukurti funkciją mūsų švietimo startuoliui, leidžiančią naudotojams naudotis pokalbių robotu, kad surastų techninius kursus. Mes rekomenduosime kursus, kurie atitinka jų įgūdžių lygį, dabartinę pareigą ir dominančią technologiją.

Norėdami įgyvendinti šį scenarijų, naudosime kombinaciją:

- `Azure OpenAI`, kad sukurtume pokalbių patirtį naudotojui.
- `Microsoft Learn Catalog API`, kuris padės naudotojams rasti kursus pagal jų užklausą.
- `Function Calling`, kuris paims naudotojo užklausą ir išsiųs ją funkcijai, kuri atliks API užklausą.

Pradėkime nuo to, kodėl iš viso norėtume naudoti funkcijų kvietimą:

## Kodėl naudoti funkcijų kvietimą

Prieš atsirandant funkcijų kvietimui, LLM atsakymai buvo nestruktūruoti ir nesuderinti. Kūrėjams reikėjo rašyti sudėtingą tikrinimo kodą, kad galėtų apdoroti kiekvieną atsakymo variantą. Naudotojai negalėjo gauti atsakymų į klausimus tokio pobūdžio kaip „Koks yra dabartinis oras Stokholme?“. Kadangi modeliai buvo apriboti duomenų apmokymo laikotarpiu.

Funkcijų kvietimas yra Azure OpenAI paslaugos funkcija, skirta įveikti šiuos apribojimus:

- **Vienodas atsakymo formatas**. Jei galime geriau kontroliuoti atsakymo formatą, lengviau integruoti atsakymą į kitų sistemų dalį.
- **Išoriniai duomenys**. Galimybė naudoti duomenis iš kitų programos šaltinių pokalbio kontekste.

## Problemos iliustravimas per scenarijų

> Siūlome naudoti [pridedamą užrašų knygelę](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst), jei norite paleisti žemiau pateiktą scenarijų. Taip pat galite tiesiog skaityti toliau, nes mėginame iliustruoti problemą, kurią funkcijos gali padėti išspręsti.

Pažiūrėkime pavyzdį, kuris iliustruoja problemą dėl atsakymo formato:

Tarkime, norime sukurti studentų duomenų bazę, kad galėtume jiems pasiūlyti teisingą kursą. Žemiau pateikiami du studentų aprašymai, kurie yra labai panašūs turimų duomenų atžvilgiu.

1. Sukurkite ryšį su mūsų Azure OpenAI ištekliumi:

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

   Žemiau pateiktas Python kodas skirtas konfigūruoti mūsų ryšį su Azure OpenAI. Kadangi naudojame v1 endpointą, mums reikia tik nustatyti `api_key` ir `base_url` (nereikia `api_version`).

1. Sukurkite du studentų aprašymus naudodami kintamuosius `student_1_description` ir `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Norime išsiųsti aukščiau pateiktus studentų aprašymus LLM, kad jis išanalizuotų duomenis. Šie duomenys vėliau gali būti panaudoti mūsų programoje, išsiųsti į API arba saugomi duomenų bazėje.

1. Sukurkime du identiškus užklausimus, kuriuose nurodome LLM, kokios informacijos norime:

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

   Aukščiau pateikti užklausimai nurodo LLM išgauti informaciją ir pateikti atsakymą JSON formatu.

1. Po užklausimų ir ryšio su Azure OpenAI sukūrimo, dabar išsiųsime užklausimus LLM naudodami `client.responses.create`. Užklausimą saugome kintamajame `input` ir priskiriame vaidmenį `user`. Tai imituoja naudotojo žinutės rašymą pokalbių robotui.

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

Dabar galime išsiųsti abu užklausimus LLM ir išnagrinėti gautą atsakymą, ieškodami kaip `openai_response1.output_text`.

1. Galiausiai galime konvertuoti atsakymą į JSON formatą, iškviesdami `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   Atsakymas 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   Atsakymas 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   Nors užklausimai yra tie patys ir aprašymai panašūs, matome skirtingai suformatuotas `Grades` savybės reikšmes, pavyzdžiui, kartais gauname `3.7` arba `3.7 GPA` formatą.

   Šis rezultatas atsiranda todėl, kad LLM priima nestruktūruotus duomenis iš užrašyto užklausimo ir taip pat grąžina nestruktūruotus duomenis. Mums reikia turėti struktūruotą formatą, kad žinotume, ko tikėtis saugant ar naudojant šiuos duomenis.

Taigi, kaip išspręsti formatavimo problemą? Naudodami funkcijų kvietimą galime užtikrinti, kad gausime atgal struktūruotus duomenis. Naudojant funkcijų kvietimą, LLM iš tiesų nevykdo jokių funkcijų. Vietoj to sukuriame struktūrą, kurios LLM turi laikytis atsakymuose. Tuomet naudojame šiuos struktūruotus atsakymus, kad žinotume, kurią funkciją vykdyti programose.

![funkcijos srautas](../../../translated_images/lt/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Tada galime paimti, kas grąžinta iš funkcijos, ir atsiųsti tai atgal LLM. LLM tada atsakys natūralia kalba, atsakydamas į naudotojo užklausą.

## Funkcijų kvietimų naudojimo atvejai

Yra daugybė įvairių atvejų, kur funkcijų kvietimai gali pagerinti jūsų programą, pavyzdžiui:

- **Išorinių įrankių kvietimas**. Pokalbių robotai puikiai atsako į vartotojų klausimus. Naudodami funkcijų kvietimą, pokalbių robotai gali naudoti vartotojų žinutes tam tikroms užduotims atlikti. Pavyzdžiui, studentas gali paprašyti pokalbių roboto „Išsiųsti el. laišką mano dėstytojui, kad man reikia daugiau pagalbos šia tema“. Tai gali iškviesti funkciją `send_email(to: string, body: string)`

- **API ar duomenų bazės užklausų kūrimas**. Vartotojai gali rasti informaciją naudodami natūralią kalbą, kuri paverčiama į formatuotą užklausą ar API užklausą. Pavyzdžiui, mokytojas gali paprašyti „Kas yra studentai, kurie įvykdė paskutinį užduotį“, kas gali iškviesti funkciją pavadinimu `get_completed(student_name: string, assignment: int, current_status: string)`

- **Struktūruotų duomenų kūrimas**. Vartotojai gali imti teksto bloką ar CSV ir naudoti LLM svarbios informacijos išgavimui. Pavyzdžiui, studentas gali konvertuoti Wikipedia straipsnį apie taikos susitarimus, kad sukurtų AI atmintines. Tai galima padaryti naudojant funkciją pavadinimu `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Kaip sukurti pirmąjį funkcijos kvietimą

Funkcijos kvietimo kūrimo procesas apima 3 pagrindinius žingsnius:

1. **Iškvietimas** Responses API, perduodant funkcijų (įrankių) sąrašą ir naudotojo žinutę.
2. **Atsakymo** iš modelio skaitymas, norint atlikti veiksmą, t.y. vykdyti funkciją arba API kvietimą.
3. **Papildomas kvietimas** į Responses API su funkcijos grąžintu atsakymu, kad būtų sukurta atsakymas naudotojui.

![LLM srautas](../../../translated_images/lt/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### 1 žingsnis – žinučių kūrimas

Pirmasis žingsnis – sukurti naudotojo žinutę. Tai gali būti dinamiškai priskiriama imant teksto įvesties reikšmę arba galite čia priskirti reikšmę. Jei tai pirmas kartas dirbant su Responses API, turime apibrėžti žinutės laikmeną `role` ir `content`.

`role` gali būti arba `system` (taisyklių kūrimas), `assistant` (modelis), arba `user` (galutinis vartotojas). Funkcijų kvietimui priskirsime tai kaip `user` ir pavyzdinį klausimą.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Skiriant skirtingus vaidmenis, LLM aišku, ar tai sistemos žinutė, ar naudotojo, kas padeda kurti pokalbio istoriją, ant kurios LLM gali toliau statyti.

### 2 žingsnis – funkcijų kūrimas

Toliau apibrėšime funkciją ir jos parametrus. Čia naudosime tik vieną funkciją pavadinimu `search_courses`, bet galite kurti kelias funkcijas.

> **Svarbu**: funkcijos įtraukiamos į sistemos žinutę LLM ir įskaičiuojamos į turimų žetonų kiekį.

Žemiau sukuriame funkcijas kaip sąrašą. Kiekvienas elementas yra įrankis Responses API formatu, turintis savybes `type`, `name`, `description` ir `parameters`:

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

Toliau aprašome kiekvieną funkcijos instanciją išsamiau:

- `name` - funkcijos pavadinimas, kurią norime iškviesti.
- `description` - funkcijos aprašymas. Čia svarbu būti konkrečiu ir aiškiu.
- `parameters` - reikšmių ir formato, kurį norite, kad modelis grąžintų, sąrašas. Parametrų masyvas susideda iš elementų, kurių elementai turi šias savybes:
  1. `type` - duomenų tipas, kuriuo ilgalaikiai duomenys bus saugomi.
  1. `properties` - specifinių reikšmių sąrašas, kurias modelis naudos atsakyme.
      1. `name` - šio rakto pavadinimas, kurį modelis naudos formatuotame atsakyme, pavyzdžiui, `product`.
      1. `type` - šios savybės duomenų tipas, pvz., `string`.
      1. `description` - šios savybės aprašymas.

Taip pat yra pasirenkama savybė `required` - būtina funkcijos kvietimui atlikti.

### 3 žingsnis – funkcijos kvietimas

Apibrėžę funkciją, turime ją įtraukti į užklausą Responses API. Tai darome pridėdami savybę `tools` užklausai. Šiuo atveju `tools=functions`.

Taip pat yra galimybė nustatyti `tool_choice` kaip `auto`. Tai reiškia, kad leisime LLM nuspręsti, kurią funkciją iškviesti pagal naudotojo žinutę, o ne priskirsime ją patys.

Žemiau pateiktas kodas, kuriame kviečiame `client.responses.create`, atkreipkite dėmesį, kaip nustatome `tools=functions` ir `tool_choice="auto"`, suteikdami LLM galimybę pasirinkti, kada iškviesti pateiktas funkcijas:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Grįžtantis atsakymas dabar turi `function_call` įrašą `response.output`, kuris atrodo taip:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Čia matome, kaip buvo iškviesta funkcija `search_courses` ir su kokiais argumentais, išvardytais savybėje `arguments` JSON atsakyme.

Išvada – LLM sugebėjo rasti duomenis, atitinkančius funkcijos argumentus, juos ištraukdama iš reikšmės, pateiktos parametro `input` užklausoje Responses API. Žemiau pateikiama priminimas apie reikšmę `messages`:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Kaip galite matyti, `student`, `Azure` ir `beginner` buvo išgauti iš `messages` ir naudojami kaip funkcijos įvestis. Tokiu būdu naudojant funkcijas yra puikus informacijos išgavimas iš užklausimo, bet taip pat suteikiama struktūra LLM ir turi pakartotinai naudojamą funkcionalumą.

Toliau turime pažiūrėti, kaip tai galime pritaikyti mūsų programoje.

## Funkcijų kvietimų integravimas į programą

Išbandę formatuotą atsakymą iš LLM, dabar galime tai integruoti į programą.

### Srauto valdymas

Norėdami integruoti tai į mūsų programą, atlikime šiuos veiksmus:

1. Pirma, paskambinkime OpenAI paslaugoms ir ištraukime funkcijų kvietimo elementus iš atsakymo `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Dabar apibrėšime funkciją, kuri kvies Microsoft Learn API, norėdama gauti kursų sąrašą:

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

   Atkreipkite dėmesį, kad dabar sukūrėme realią Python funkciją, atitinkančią funkcijų pavadinimus, pateiktus kintamajame `functions`. Taip pat atliekame tikrus išorinius API kvietimus, norėdami gauti reikalingus duomenis. Šiuo atveju kreipiamės į Microsoft Learn API, kad ieškotume mokymo modulių.

Gerai, sukūrėme kintamuosius `functions` ir atitinkamą Python funkciją, kaip pasakyti LLM, kaip juos susieti, kad būtų iškviesta mūsų Python funkcija?

1. Norėdami patikrinti, ar reikia iškviesti Python funkciją, turime peržiūrėti LLM atsakymą ir pažiūrėti, ar jis turi `function_call` elementą, ir iškviesti nurodytą funkciją. Štai kaip galima atlikti šią patikrą:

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

   Šios trys eilutės užtikrina, kad mes išgauname funkcijos pavadinimą, argumentus ir atliekame kvietimą:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Žemiau pateikiamas išvestis po kodo vykdymo:

   **Išvestis**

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

1. Dabar atnaujintą žinutę `messages` išsiųsime LLM, kad galėtume gauti natūralios kalbos atsakymą vietoje API JSON formato atsakymo.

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

   **Išvestis**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## Užduotis

Norėdami toliau mokytis apie Azure OpenAI funkcijų kvietimus, galite sukurti:

- Daugiau funkcijos parametrų, kurie galėtų padėti mokiniams rasti daugiau kursų.
- Sukurti kitą funkcijos kvietimą, kuris paimtų daugiau informacijos iš mokinio, pvz., jų gimtąją kalbą
- Sukurti klaidų valdymą, kai funkcijos kvietimas ir/arba API kvietimas negrąžina tinkamų kursų

Užuomina: Sekite [Learn API reference documentation](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) puslapį, kad sužinotumėte, kaip ir kur yra prieinama ši informacija.

## Puikus darbas! Tęskite kelionę

Baigę šią pamoką, peržiūrėkite mūsų [Generatyviosios AI mokymosi kolekciją](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), kad toliau keltumėte savo žinias apie generatyviąją AI!

Eikite į 12 pamoką, kurioje apžvelgsime, kaip [kurti UX AI programoms](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->