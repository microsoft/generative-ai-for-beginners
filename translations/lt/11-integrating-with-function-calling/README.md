# Integravimas su funkcijų iškvietimu

[![Integravimas su funkcijų iškvietimu](../../../translated_images/lt/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

Ankstesnėse pamokose jau nemažai išmokote. Tačiau galime dar patobulinti. Galime išspręsti kelias problemas: užtikrinti nuoseklesnį atsakymų formatą, kad gautus atsakymus būtų lengviau apdoroti tolesniuose etapuose. Taip pat galbūt norėsime įtraukti duomenų iš kitų šaltinių, kad mūsų programa būtų dar naudingesnė.

Šiame skyriuje siekiama išspręsti pirmiau minėtas problemas.

## Įvadas

Šioje pamokoje aptarsime:

- Paaiškinsime, kas yra funkcijų iškvietimas ir kokiais atvejais jis naudojamas.
- Kaip sukurti funkcijos iškvietimą naudojant „Azure OpenAI“.
- Kaip integruoti funkcijos iškvietimą į programą.

## Mokymosi tikslai

Baigę šią pamoką galėsite:

- Paaiškinti, kokiu tikslu naudojamas funkcijų iškvietimas.
- Nustatyti funkcijos iškvietimą naudojant „Azure OpenAI Service“.
- Sukurti veiksmingus funkcijų iškvietimus, atitinkančius jūsų programos naudojimo atvejį.

## Scenarijus: pokalbių roboto tobulinimas naudojant funkcijas

Šioje pamokoje norime sukurti funkciją mūsų švietimo startuoliui, kuri leistų naudotojams rasti techninius kursus naudojantis pokalbių robotu. Rekomenduosime kursus, atitinkančius jų įgūdžių lygį, dabartines pareigas ir dominančias technologijas.

Šiam scenarijui įgyvendinti naudosime šių priemonių derinį:

- `Azure OpenAI` naudotojo pokalbio patirčiai sukurti.
- `Microsoft Learn Catalog API` kad padėtume naudotojams rasti kursus pagal jų užklausą.
- `Function Calling` kad naudotojo užklausą perduotume funkcijai ir pateiktume API užklausą.

Pradėkime nuo klausimo, kodėl apskritai norėtume naudoti funkcijų iškvietimą:

## Kodėl verta naudoti funkcijų iškvietimą

Iki atsirandant funkcijų iškvietimui, LLM atsakymai buvo nestruktūruoti ir nenuoseklūs. Kūrėjai turėjo rašyti sudėtingą tikrinimo kodą, kad galėtų apdoroti visus atsakymų variantus. Naudotojai negalėjo gauti atsakymų į tokius klausimus kaip „Koks dabar oras Stokholme?“. Taip buvo todėl, kad modeliai apsiribojo laikotarpiu, kurio duomenimis buvo apmokyti.

„Azure OpenAI Service“ funkcijų iškvietimo funkcija padeda įveikti šiuos apribojimus:

- **Nuoseklus atsakymo formatas**. Jei galime geriau kontroliuoti atsakymo formatą, gautą atsakymą bus lengviau integruoti į kitas sistemas tolesniuose apdorojimo etapuose.
- **Išoriniai duomenys**. Galimybė pokalbyje naudoti duomenis iš kitų programos šaltinių.

## Problemos iliustravimas scenarijumi

> Rekomenduojame naudoti [pridėtą bloknotą](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) jei norite išbandyti toliau pateiktą scenarijų. Taip pat galite tiesiog skaityti toliau – parodysime problemą, kurią gali padėti išspręsti funkcijos.

Panagrinėkime pavyzdį, iliustruojantį atsakymo formato problemą:

Tarkime, norime sukurti mokinių duomenų bazę, kad galėtume jiems pasiūlyti tinkamus kursus. Toliau pateikiami dviejų mokinių aprašymai, kuriuose nurodyti labai panašūs duomenys.

1. Užmegzkite ryšį su „Azure OpenAI“ ištekliumi:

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

   Toliau pateikiamas „Python“ kodas, skirtas ryšiui su „Azure OpenAI“ konfigūruoti. Kadangi naudojame v1 galinį punktą, tereikia nustatyti `api_key` ir `base_url` (nereikia `api_version` būtinas).

1. Dviejų mokinių aprašymų kūrimas naudojant kintamuosius `student_1_description` ir `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Norime nusiųsti pirmiau pateiktus mokinių aprašymus LLM, kad jis išanalizuotų duomenis. Vėliau šiuos duomenis galėsime naudoti programoje, siųsti į API arba saugoti duomenų bazėje.

1. Sukurkime du vienodus raginimus, kuriuose nurodysime LLM, kokia informacija mus domina:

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

   Pirmiau pateiktuose raginimuose nurodoma LLM išgauti informaciją ir grąžinti atsakymą JSON formatu.

1. Paruošę raginimus ir ryšį su „Azure OpenAI“, dabar nusiųsime raginimus LLM naudodami `client.responses.create`. Raginimą saugome `input` kintamajame ir priskiriame vaidmenį `user`. Taip imituojama, kad naudotojas parašo žinutę pokalbių robotui.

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

Dabar galime nusiųsti LLM abi užklausas ir išnagrinėti gautus atsakymus, juos išgaudami taip `openai_response1.output_text`.

1. Galiausiai galime konvertuoti atsakymą į JSON formatą iškviesdami `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   1 atsakymas:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   2 atsakymas:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   Nors raginimai vienodi, o aprašymai panašūs, matome, kad ypatybės `Grades` reikšmės suformatuotos skirtingai, nes kartais galime gauti formatą `3.7` arba `3.7 GPA` pavyzdžiui.

   Taip nutinka todėl, kad LLM gauna nestruktūruotus duomenis – parašytą raginimą – ir taip pat grąžina nestruktūruotus duomenis. Mums reikia struktūruoto formato, kad žinotume, ko tikėtis saugodami ar naudodami šiuos duomenis

Kaip išspręsti formatavimo problemą? Naudodami funkcijų iškvietimą galime užtikrinti, kad gausime struktūruotus duomenis. Kai naudojamas funkcijų iškvietimas, LLM iš tikrųjų neiškviečia ir nevykdo jokių funkcijų. Vietoj to sukuriame struktūrą, kurios LLM turi laikytis formuodamas atsakymus. Tada pagal tuos struktūruotus atsakymus nustatome, kurią funkciją vykdyti programoje.

![funkcijų eiga](../../../translated_images/lt/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Tada galime paimti funkcijos grąžintus duomenis ir nusiųsti juos LLM. Tuomet LLM natūralia kalba atsakys į naudotojo užklausą.

## Funkcijų iškvietimo naudojimo atvejai

Yra daug atvejų, kai funkcijų iškvietimas gali patobulinti jūsų programą, pavyzdžiui:

- **Išorinių įrankių iškvietimas**. Pokalbių robotai puikiai atsako į naudotojų klausimus. Naudodami funkcijų iškvietimą, pokalbių robotai gali pasitelkti naudotojų žinutes tam tikroms užduotims atlikti. Pavyzdžiui, mokinys gali paprašyti pokalbių roboto: „Parašykite mano dėstytojui el. laišką, kad man reikia daugiau pagalbos šia tema.“ Tuomet galima iškviesti funkciją `send_email(to: string, body: string)`

- **API arba duomenų bazės užklausų kūrimas**. Naudotojai gali natūralia kalba paprašyti informacijos, kuri paverčiama suformatuota užklausa arba API užklausa. Pavyzdžiui, mokytojas gali paklausti: „Kurie mokiniai atliko paskutinę užduotį?“ – tokiu atveju galima iškviesti funkciją, pavadintą `get_completed(student_name: string, assignment: int, current_status: string)`

- **Struktūruotų duomenų kūrimas**. Naudotojai gali pateikti teksto bloką arba CSV failą ir pasitelkti LLM svarbiai informacijai išgauti. Pavyzdžiui, mokinys gali paversti Vikipedijos straipsnį apie taikos susitarimus DI kortelėmis. Tai galima padaryti naudojant funkciją, pavadintą `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Pirmojo funkcijos iškvietimo kūrimas

Funkcijos iškvietimą sudaro 3 pagrindiniai žingsniai:

1. **Iškviečiame** „Responses API“, pateikdami funkcijų sąrašą (tools) ir naudotojo žinutę.
2. **Perskaitome** modelio atsakymą, kad atliktume veiksmą, t. y. įvykdytume funkciją arba API iškvietimą.
3. **Pateikiame** dar vieną užklausą „Responses API“ su funkcijos atsakymu, kad, pasinaudoję šia informacija, parengtume naudotojui skirtą atsakymą.

![LLM veiksmų seka](../../../translated_images/lt/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### 1 žingsnis – pranešimų kūrimas

Pirmiausia reikia sukurti naudotojo žinutę. Ją galima nustatyti dinamiškai, paimant teksto įvesties reikšmę, arba čia priskirti reikšmę. Jei „Responses API“ naudojate pirmą kartą, turime apibrėžti `role` ir `content` žinutės dalį.

Vaidmuo `role` gali būti `system` (taisykles kurianti), `assistant` (modelis) arba `user` (galutinis naudotojas). Funkcijų iškvietimo atveju priskirsime jį kaip `user` ir pateiksime klausimo pavyzdį.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Priskyrus skirtingus vaidmenis, LLM aišku, ar kalba sistema, ar naudotojas. Tai padeda kurti pokalbio istoriją, kuria LLM gali remtis.

### 2 žingsnis – funkcijų kūrimas

Toliau apibrėšime funkciją ir jos parametrus. Čia naudosime tik vieną funkciją, pavadintą `search_courses` , tačiau galite sukurti kelias funkcijas.

> **Svarbu** : funkcijos įtraukiamos į LLM skirtą sistemos žinutę ir sunaudoja dalį turimų žetonų.

Toliau funkcijas sukuriame kaip elementų masyvą. Kiekvienas elementas yra įrankis plokščiojo „Responses API“ formato struktūroje, turintis ypatybes `type`, `name`, `description` ir `parameters`:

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

Toliau išsamiau aprašysime kiekvieną funkcijos egzempliorių:

- `name` – Funkcijos, kurią norime iškviesti, pavadinimas.
- `description` – Funkcijos veikimo aprašymas. Svarbu, kad jis būtų konkretus ir aiškus.
- `parameters` – Reikšmių ir formato, kuriuos norime gauti modelio atsakyme, sąrašas. Parametrų masyvą sudaro elementai, turintys šias ypatybes:
  1.  `type` – Duomenų tipas, kuriuo bus saugomos ypatybių reikšmės.
  1.  `properties` – Konkrečių reikšmių, kurias modelis naudos atsakyme, sąrašas
      1. `name` – Raktas – ypatybės pavadinimas, kurį modelis naudos suformatuotame atsakyme, pavyzdžiui, `product`.
      1. `type` – Šios ypatybės duomenų tipas, pavyzdžiui, `string`.
      1. `description` – Konkrečios ypatybės aprašymas.

Taip pat yra pasirenkama ypatybė `required` – būtina ypatybė, kad funkcijos iškvietimas būtų įvykdytas.

### 3 žingsnis – funkcijos iškvietimas

Apibrėžę funkciją, turime įtraukti ją į „Responses API“ iškvietimą. Tai padarysime prie užklausos pridėdami `tools` . Šiuo atveju `tools=functions`.

Taip pat galima nustatyti `tool_choice` reikšmę `auto`. Tai reiškia, kad leisime LLM pagal naudotojo žinutę nuspręsti, kurią funkciją iškviesti, užuot pasirinkę ją patys.

Toliau pateiktame kode iškviečiame `client.responses.create`, atkreipkite dėmesį, kad nustatėme `tools=functions` ir `tool_choice="auto"` , taip suteikdami LLM galimybę pasirinkti, kada iškviesti jam pateiktas funkcijas:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Dabar grąžintame atsakyme yra `function_call` elementas, esantis `response.output` ir atrodantis taip:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Čia matome, kaip buvo iškviesta funkcija `search_courses` ir su kokiais argumentais, pateiktais JSON atsakymo ypatybėje `arguments` .

LLM pavyko rasti duomenis, atitinkančius funkcijos argumentus, iš reikšmės, pateiktos `input` parametrui „Responses API“ iškvietime. Toliau primenama `messages` reikšmė:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Kaip matote, `student`, `Azure` ir `beginner` buvo išgauta iš `messages` ir nustatyta kaip funkcijos įvestis. Toks funkcijų naudojimas – puikus būdas iš raginimo išgauti informaciją, suteikti LLM struktūrą ir naudoti funkcijas pakartotinai.

Toliau pažiūrėsime, kaip tai panaudoti programoje.

## Funkcijų iškvietimų integravimas į programą

Išbandę suformatuotą LLM atsakymą, dabar galime jį integruoti į programą.

### Eigos valdymas

Norėdami tai integruoti į programą, atlikime šiuos veiksmus:

1. Pirmiausia iškvieskime „OpenAI“ paslaugas ir iš atsakymo ištraukime funkcijos iškvietimo elementus `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Dabar apibrėšime funkciją, kuri iškvies „Microsoft Learn“ API ir gaus kursų sąrašą:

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

   Atkreipkite dėmesį, kad dabar sukuriame tikrą „Python“ funkciją, atitinkančią kintamajame `functions` nurodytus funkcijų pavadinimus. Taip pat atliekame tikrus išorinius API iškvietimus, kad gautume reikiamus duomenis. Šiuo atveju naudojame „Microsoft Learn“ API mokymo moduliams ieškoti.

Gerai, sukūrėme `functions` kintamuosius ir atitinkamą „Python“ funkciją. Kaip nurodyti LLM, kad šie elementai būtų susieti ir iškviesta mūsų „Python“ funkcija?

1. Norėdami patikrinti, ar reikia iškviesti „Python“ funkciją, turime peržiūrėti LLM atsakymą ir patikrinti, ar jame yra `function_call` elementas, o tada iškviesti nurodytą funkciją. Toliau parodyta, kaip atlikti šį patikrinimą:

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

   Šios trys eilutės leidžia ištraukti funkcijos pavadinimą ir argumentus bei ją iškviesti:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Toliau pateikiama paleidus kodą gauta išvestis:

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

1. Dabar išsiųsime atnaujintą žinutę, `messages` LLM, kad gautume natūralios kalbos atsakymą, o ne JSON formatu pateiktą API atsakymą.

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

Norėdami toliau mokytis apie „Azure OpenAI Function Calling“, galite sukurti:

- Daugiau funkcijos parametrų, kurie galėtų padėti besimokantiesiems rasti daugiau kursų.
- Sukurkite kitą funkcijos iškvietimą, kuriam reikia daugiau informacijos iš besimokančiojo, pavyzdžiui, jo gimtosios kalbos
- Sukurkite klaidų apdorojimą tais atvejais, kai funkcijos iškvietimas ir/arba API iškvietimas negrąžina tinkamų kursų

Patarimas: vadovaukitės [„Learn“ API informacine dokumentacija](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) puslapiu, kad sužinotumėte, kokie duomenys čia pateikiami ir kur juos rasti.

## Puikiai padirbėjote! Tęskite kelionę

Baigę šią pamoką, peržiūrėkite mūsų [generatyvinio DI mokymosi rinktinę](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ir toliau gilinkite žinias apie generatyvinį DI!

Pereikite prie 12-osios pamokos, kurioje aptarsime, kaip [kurti dirbtinio intelekto programų UX](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->