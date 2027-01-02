# Integracija s pozivanjem funkcija

[![Integracija s pozivanjem funkcija](../../../translated_images/hr/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

U prethodnim ste lekcijama dosad mnogo toga naučili. No, možemo to dodatno poboljšati. Možemo, primjerice, osigurati dosljedniji format odgovora kako bi se njime lakše dalje koristiti. Možda ćemo htjeti dodati i podatke iz drugih izvora kako bismo dodatno obogatili svoju aplikaciju.

Ovo su problemi kojima se bavi ovo poglavlje.

## Uvod

U ovoj lekciji obradit ćemo:

- Objasniti što je pozivanje funkcija i koji su njegovi slučajevi upotrebe.
- Stvoriti poziv funkcije pomoću servisa Azure OpenAI.
- Integrirati poziv funkcije u aplikaciju.

## Ciljevi učenja

Na kraju ove lekcije moći ćete:

- Objasniti svrhu pozivanja funkcija.
- Postaviti poziv funkcije pomoću servisa Azure OpenAI.
- Oblikovati učinkovite pozive funkcija za slučaj upotrebe svoje aplikacije.

## Scenarij: poboljšanje našeg chatbota funkcijama

Za ovu lekciju želimo izraditi značajku za svoj obrazovni startup koja korisnicima omogućuje da pomoću chatbota pronađu tehničke tečajeve. Preporučivat ćemo tečajeve koji odgovaraju njihovoj razini znanja, trenutačnoj ulozi i tehnologiji koja ih zanima.

Da bismo ostvarili ovaj scenarij, upotrijebit ćemo kombinaciju sljedećeg:

- `Azure OpenAI` za stvaranje iskustva razgovora za korisnika.
- `Microsoft Learn Catalog API` za pomoć korisnicima pri pronalaženju tečajeva na temelju njihova zahtjeva.
- `Function Calling` za prosljeđivanje korisnikova upita funkciji koja će poslati zahtjev API-ju.

Za početak pogledajmo zašto bismo uopće željeli upotrebljavati pozivanje funkcija:

## Zašto pozivati funkcije

Prije uvođenja pozivanja funkcija odgovori LLM-a bili su nestrukturirani i nedosljedni. Razvojni inženjeri morali su napisati složen kôd za provjeru valjanosti kako bi mogli obraditi svaku varijantu odgovora. Korisnici nisu mogli dobiti odgovore na pitanja poput „Kakvo je trenutačno vrijeme u Stockholmu?”. Razlog je to što su modeli bili ograničeni na razdoblje u kojem su trenirani na podacima.

Pozivanje funkcija značajka je servisa Azure OpenAI koja rješava sljedeća ograničenja:

- **Dosljedan format odgovora**. Ako možemo bolje kontrolirati format odgovora, lakše ćemo ga integrirati u daljnje sustave.
- **Vanjski podaci**. Mogućnost upotrebe podataka iz drugih izvora aplikacije u kontekstu razgovora.

## Prikaz problema kroz scenarij

> Preporučujemo da upotrijebite [priloženu bilježnicu](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) ako želite pokrenuti scenarij u nastavku. Možete samo pratiti i tekst dok prikazujemo problem koji funkcije mogu pomoći riješiti.

Pogledajmo primjer koji prikazuje problem s formatom odgovora:

Pretpostavimo da želimo izraditi bazu podataka o studentima kako bismo im mogli preporučiti odgovarajući tečaj. U nastavku su opisi dvaju studenata koji su vrlo slični po sadržanim podacima.

1. Uspostavite vezu s resursom Azure OpenAI:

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

   U nastavku je Python kôd za konfiguriranje veze sa servisom Azure OpenAI. Budući da upotrebljavamo krajnju točku v1, potrebno je postaviti samo `api_key` i `base_url` (nije `api_version` potrebno).

1. Stvaranje dvaju opisa studenata pomoću varijabli `student_1_description` i `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Želimo poslati gornje opise studenata LLM-u kako bi izdvojio podatke. Te se podatke poslije možemo upotrijebiti u svojoj aplikaciji, poslati ih API-ju ili pohraniti u bazu podataka.

1. Izradimo dva jednaka upita u kojima ćemo LLM-u zadati koje nas informacije zanimaju:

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

   Gornjim upitima zadajemo LLM-u da izdvoji informacije i vrati odgovor u JSON formatu.

1. Nakon postavljanja upita i veze sa servisom Azure OpenAI, upite ćemo poslati LLM-u pomoću `client.responses.create`. Upit pohranjujemo u varijablu `input` i dodjeljujemo ulogu `user`. Time oponašamo poruku koju korisnik upisuje u chatbot.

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

Sada možemo poslati oba zahtjeva LLM-u i pregledati odgovore koje primimo tako da ih dohvatimo ovako `openai_response1.output_text`.

1. Naposljetku, odgovor možemo pretvoriti u JSON format pozivom `json.loads`:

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

   Iako su upiti jednaki, a opisi slični, vrijednosti svojstva `Grades` imaju različito oblikovanje jer ponekad možemo dobiti format `3.7` ili `3.7 GPA` na primjer.

   Taj je rezultat posljedica toga što LLM prima nestrukturirane podatke u obliku napisanog upita te također vraća nestrukturirane podatke. Potreban nam je strukturirani format kako bismo znali što očekivati prilikom pohrane ili upotrebe tih podataka

Kako onda riješiti problem oblikovanja? Pozivanjem funkcija možemo osigurati da dobijemo strukturirane podatke. Pri pozivanju funkcija LLM zapravo ne poziva niti pokreće funkcije. Umjesto toga stvaramo strukturu koju LLM treba slijediti u svojim odgovorima. Zatim te strukturirane odgovore upotrebljavamo kako bismo odredili koju funkciju treba pokrenuti u svojim aplikacijama.

![tijek funkcija](../../../translated_images/hr/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Zatim možemo uzeti ono što funkcija vrati i poslati to natrag LLM-u. LLM će potom odgovoriti prirodnim jezikom na korisnikov upit.

## Slučajevi upotrebe poziva funkcija

Postoji mnogo različitih slučajeva upotrebe u kojima pozivi funkcija mogu poboljšati vašu aplikaciju, primjerice:

- **Pozivanje vanjskih alata**. Chatbotovi odlično odgovaraju na pitanja korisnika. Pozivanjem funkcija chatbotovi mogu upotrijebiti korisničke poruke za izvršavanje određenih zadataka. Primjerice, student može zatražiti od chatbota: „Pošalji e-poštu mojem predavaču i reci mu da mi treba dodatna pomoć s ovim predmetom.” Time se može pozvati funkcija `send_email(to: string, body: string)`

- **Stvaranje upita API-ju ili bazi podataka**. Korisnici mogu pronaći informacije prirodnim jezikom koji se pretvara u oblikovani upit ili zahtjev API-ju. Primjerice, nastavnik može pitati: „Tko su studenti koji su predali posljednji zadatak?”, čime se može pozvati funkcija naziva `get_completed(student_name: string, assignment: int, current_status: string)`

- **Stvaranje strukturiranih podataka**. Korisnici mogu LLM-u dati blok teksta ili CSV datoteku kako bi iz njega izdvojili važne informacije. Primjerice, student može pretvoriti članak s Wikipedije o mirovnim sporazumima u kartice za učenje s pomoću umjetne inteligencije. To se može učiniti funkcijom naziva `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Stvaranje prvog poziva funkcije

Stvaranje poziva funkcije obuhvaća tri glavna koraka:

1. **Pozivanje** sučelja Responses API s popisom svojih funkcija (tools) i korisničkom porukom.
2. **Čitanje** odgovora modela radi izvršavanja radnje, odnosno funkcije ili poziva API-ja.
3. **Slanje** novog poziva sučelju Responses API s odgovorom funkcije kako bi se te informacije upotrijebile za sastavljanje odgovora korisniku.

![Tijek rada LLM-a](../../../translated_images/hr/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### 1. korak – stvaranje poruka

Prvi je korak stvaranje korisničke poruke. Možete je dodijeliti dinamički, preuzimanjem vrijednosti iz tekstnog unosa, ili joj ovdje dodijeliti vrijednost. Ako vam je ovo prvi put da radite sa sučeljem Responses API, trebamo definirati `role` i `content` poruke.

Može biti `role` ili `system` (stvaranje pravila), `assistant` (modela) ili `user` (krajnjeg korisnika). Za pozivanje funkcija postavit ćemo ovo na `user` i primjer pitanja.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Dodjeljivanjem različitih uloga LLM-u jasno dajemo do znanja govori li sustav ili korisnik, što pomaže u stvaranju povijesti razgovora na kojoj LLM može temeljiti daljnje odgovore.

### 2. korak – stvaranje funkcija

Zatim ćemo definirati funkciju i njezine parametre. Ovdje ćemo upotrijebiti samo jednu funkciju naziva `search_courses` no možete stvoriti više funkcija.

> **Važno** : Funkcije su uključene u sistemsku poruku LLM-u i ubrajaju se u broj dostupnih tokena.

U nastavku stvaramo funkcije kao polje elemenata. Svaki je element alat u plošnom formatu sučelja Responses API, sa svojstvima `type`, `name`, `description` i `parameters`:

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

U nastavku ćemo detaljnije opisati svaku instancu funkcije:

- `name` - Naziv funkcije koju želimo pozvati.
- `description` - Opis načina rada funkcije. Važno je da bude precizan i jasan.
- `parameters` - Popis vrijednosti i formata koje želimo da model proizvede u odgovoru. Polje parameters sastoji se od elemenata sa sljedećim svojstvima:
  1.  `type` - Vrsta podataka u kojoj će se pohraniti svojstva.
  1.  `properties` - Popis konkretnih vrijednosti koje će model upotrijebiti u odgovoru
      1. `name` - Ključ je naziv svojstva koje će model upotrijebiti u oblikovanom odgovoru, na primjer, `product`.
      1. `type` - Vrsta podataka tog svojstva, na primjer, `string`.
      1. `description` - Opis konkretnog svojstva.

Postoji i neobavezno svojstvo `required` - svojstvo required, koje je potrebno za dovršetak poziva funkcije.

### 3. korak – pozivanje funkcije

Nakon definiranja funkcije trebamo je uključiti u poziv sučelju Responses API. To činimo dodavanjem `tools` u zahtjev. U ovom slučaju `tools=functions`.

Možemo postaviti i `tool_choice` na `auto`. To znači da ćemo prepustiti LLM-u da na temelju korisničke poruke odluči koju funkciju treba pozvati, umjesto da je odaberemo sami.

U nastavku je kôd kojim pozivamo `client.responses.create`. Obratite pozornost na to da postavljamo `tools=functions` i `tool_choice="auto"` čime LLM-u omogućujemo da odabere kada će pozvati funkcije koje mu ponudimo:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Odgovor koji sada primamo sadrži element `function_call` u `response.output` koji izgleda ovako:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Ovdje možemo vidjeti kako je pozvana funkcija `search_courses` i s kojim argumentima, navedenima u svojstvu `arguments` u JSON odgovoru.

LLM je pronašao podatke koji odgovaraju argumentima funkcije tako što ih je izdvojio iz vrijednosti proslijeđene parametru `input` u pozivu sučelju Responses API. U nastavku je podsjetnik na vrijednost `messages` :

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Kao što vidite, `student`, `Azure` i `beginner` izdvojeno je iz `messages` i postavljeno kao ulazni podatak funkcije. Upotreba funkcija na ovaj način odličan je način za izdvajanje informacija iz upita, ali i za strukturiranje LLM-a te stvaranje funkcionalnosti koju je moguće ponovno upotrijebiti.

Zatim trebamo vidjeti kako to možemo upotrijebiti u svojoj aplikaciji.

## Integracija poziva funkcija u aplikaciju

Nakon što smo testirali oblikovani odgovor LLM-a, možemo ga integrirati u aplikaciju.

### Upravljanje tijekom rada

Da bismo to integrirali u svoju aplikaciju, poduzmimo sljedeće korake:

1. Najprije pozovimo servise OpenAI i izdvojimo elemente poziva funkcije iz odgovora `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Sada ćemo definirati funkciju koja će pozvati API Microsoft Learn i dohvatiti popis tečajeva:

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

   Obratite pozornost na to da sada stvaramo stvarnu Python funkciju koja odgovara nazivima funkcija uvedenima u varijablu `functions` . Također šaljemo stvarne vanjske pozive API-ju kako bismo dohvatili potrebne podatke. U ovom slučaju pretražujemo module za obuku pomoću API-ja Microsoft Learn.

U redu, stvorili smo `functions` varijable i odgovarajuću Python funkciju. Kako LLM-u kažemo da ih poveže kako bi se pozvala naša Python funkcija?

1. Da bismo utvrdili trebamo li pozvati Python funkciju, moramo pregledati odgovor LLM-a i provjeriti sadrži li element `function_call` te pozvati navedenu funkciju. U nastavku je prikaz te provjere:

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

   Ova tri retka omogućuju izdvajanje naziva funkcije i argumenata te njezino pozivanje:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   U nastavku je izlaz dobiven pokretanjem našeg kôda:

   **Izlaz**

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

1. Sada ćemo poslati ažuriranu poruku, `messages` LLM-u kako bismo primili odgovor na prirodnom jeziku umjesto odgovora u JSON formatu s podacima API-ja.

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

   **Izlaz**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## Zadatak

Kako biste nastavili učiti o pozivanju funkcija u Azure OpenAIju, možete izraditi:

- Dodatne parametre funkcije koji bi polaznicima mogli pomoći pronaći više tečajeva.
- Izradite još jedan poziv funkcije koji prikuplja više informacija od polaznika, primjerice njegov materinski jezik
- Izradite obradu pogrešaka kada poziv funkcije i/ili API poziv ne vrate odgovarajuće tečajeve

Savjet: slijedite [dokumentaciju referentnog API-ja za učenje](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) kako biste vidjeli jesu li i gdje ti podaci dostupni.

## Sjajan posao! Nastavite putovanje

Nakon što završite ovu lekciju, pogledajte našu [zbirku sadržaja za učenje o generativnoj umjetnoj inteligenciji](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) kako biste nastavili produbljivati svoje znanje o generativnoj umjetnoj inteligenciji!

Prijeđite na 12. lekciju, u kojoj ćemo pogledati kako [osmisliti UX za aplikacije umjetne inteligencije](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->