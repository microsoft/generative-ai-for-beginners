# Integracija s pozivanjem funkcija

[![Integracija s pozivanjem funkcija](../../../translated_images/hr/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

U prethodnim ste lekcijama dosad naučili dosta toga. No, možemo dodatno unaprijediti rješenje. Neke od stvari koje možemo poboljšati jesu dobivanje dosljednijeg formata odgovora kako bi se s njim lakše radilo u daljnjoj obradi. Također, možda ćemo u aplikaciju htjeti dodati podatke iz drugih izvora kako bismo je dodatno obogatili.

Ovaj se odjeljak bavi prethodno spomenutim problemima.

## Uvod

U ovoj ćete lekciji naučiti:

- Objasniti što je pozivanje funkcija i koje su njegove primjene.
- Izraditi poziv funkcije pomoću servisa Azure OpenAI.
- Integrirati poziv funkcije u aplikaciju.

## Ciljevi učenja

Na kraju ove lekcije moći ćete:

- Objasniti svrhu upotrebe pozivanja funkcija.
- Postaviti poziv funkcije pomoću servisa Azure OpenAI.
- Osmisliti učinkovite pozive funkcija za slučaj upotrebe svoje aplikacije.

## Scenarij: Unaprjeđenje našeg chatbota pomoću funkcija

U ovoj lekciji želimo izraditi značajku za naš obrazovni startup koja korisnicima omogućuje pronalaženje tehničkih tečajeva pomoću chatbota. Preporučivat ćemo tečajeve koji odgovaraju njihovoj razini vještina, trenutačnoj ulozi i tehnologiji koja ih zanima.

Kako bismo ostvarili ovaj scenarij, upotrijebit ćemo kombinaciju sljedećeg:

- `Azure OpenAI` za stvaranje iskustva razgovora za korisnika.
- `Microsoft Learn Catalog API` kako bismo korisnicima pomogli pronaći tečajeve na temelju njihova zahtjeva.
- `Function Calling` za preuzimanje korisnikova upita i njegovo slanje funkciji koja će poslati API zahtjev.

Za početak pogledajmo zašto bismo uopće htjeli upotrebljavati pozivanje funkcija:

## Zašto pozivati funkcije

Prije pozivanja funkcija odgovori velikih jezičnih modela (LLM-ova) bili su nestrukturirani i nedosljedni. Razvojni inženjeri morali su pisati složen kod za provjeru valjanosti kako bi bili sigurni da mogu obraditi svaku varijantu odgovora. Korisnici nisu mogli dobiti odgovore na pitanja poput „Kakvo je trenutačno vrijeme u Stockholmu?”. Razlog je to što su modeli bili ograničeni na razdoblje u kojem su podaci za njihovo treniranje bili dostupni.

Pozivanje funkcija značajka je servisa Azure OpenAI koja uklanja sljedeća ograničenja:

- **Dosljedan format odgovora**. Ako možemo bolje kontrolirati format odgovora, lakše ćemo ga integrirati u druge sustave u daljnjoj obradi.
- **Vanjski podaci**. Mogućnost upotrebe podataka iz drugih izvora aplikacije u kontekstu razgovora.

## Prikaz problema na primjeru scenarija

> Preporučujemo da upotrijebite [priloženu bilježnicu](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) ako želite pokrenuti scenarij u nastavku. Možete i samo pratiti tekst jer ćemo prikazati problem koji funkcije mogu pomoći riješiti.

Pogledajmo primjer koji prikazuje problem s formatom odgovora:

Recimo da želimo izraditi bazu podataka s podacima o studentima kako bismo im mogli predložiti odgovarajući tečaj. U nastavku imamo dva opisa studenata koji sadrže vrlo slične podatke.

1. Uspostavite vezu s našim resursom Azure OpenAI:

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

   U nastavku je Python kod za konfiguraciju naše veze s Azure OpenAI. Budući da upotrebljavamo krajnju točku v1, trebamo postaviti samo `api_key` i `base_url` (`api_version` nije potrebno).

1. Izradite dva opisa studenata pomoću varijabli `student_1_description` i `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Želimo poslati gornje opise studenata LLM-u kako bi analizirao podatke. Te podatke kasnije možemo upotrijebiti u aplikaciji te ih poslati API-ju ili pohraniti u bazu podataka.

1. Izradimo dva jednaka upita u kojima ćemo LLM-u navesti koje nas informacije zanimaju:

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

   Gornji upiti upućuju LLM da izdvoji informacije i vrati odgovor u JSON formatu.

1. Nakon postavljanja upita i uspostave veze s Azure OpenAI, poslat ćemo upite LLM-u pomoću `client.responses.create`. Upit pohranjujemo u varijablu `input` i dodjeljujemo mu ulogu `user`. Time oponašamo poruku koju korisnik upisuje u chatbot.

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

Sada možemo poslati oba zahtjeva LLM-u i pregledati primljeni odgovor tako da ga pronađemo ovako: `openai_response1.output_text`.

1. Naposljetku možemo pretvoriti odgovor u JSON format pozivom funkcije `json.loads`:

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

   Iako su upiti jednaki, a opisi slični, vidimo da su vrijednosti svojstva `Grades` različito oblikovane; primjerice, ponekad možemo dobiti format `3.7` ili `3.7 GPA`.

   Rezultat je takav zato što LLM prima nestrukturirane podatke u obliku pisanog upita, a zatim vraća nestrukturirane podatke. Potreban nam je strukturirani format kako bismo znali što očekivati prilikom pohrane ili upotrebe tih podataka.

Kako onda riješiti problem oblikovanja? Pozivanjem funkcija možemo osigurati da ćemo dobiti strukturirane podatke. Pri pozivanju funkcija LLM zapravo ne poziva niti izvršava funkcije. Umjesto toga stvaramo strukturu koju LLM treba slijediti u svojim odgovorima. Zatim te strukturirane odgovore upotrebljavamo kako bismo odredili koju funkciju treba pokrenuti u našim aplikacijama.

![tijek funkcije](../../../translated_images/hr/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Zatim možemo preuzeti rezultat funkcije i poslati ga LLM-u. LLM će odgovoriti prirodnim jezikom kako bi odgovorio na korisnikov upit.

## Slučajevi upotrebe pozivanja funkcija

Postoji mnogo različitih slučajeva u kojima pozivanje funkcija može unaprijediti vašu aplikaciju, primjerice:

- **Pozivanje vanjskih alata**. Chatbotovi odlično odgovaraju na korisnička pitanja. Pozivanjem funkcija chatbotovi mogu upotrijebiti korisničke poruke za izvršavanje određenih zadataka. Na primjer, student može zatražiti od chatbota: „Pošalji e-poruku mojem predavaču i reci mu da mi treba dodatna pomoć s ovom temom.” Time se može pozvati funkcija `send_email(to: string, body: string)`

- **Izrada API upita ili upita bazi podataka**. Korisnici mogu pronaći informacije pomoću prirodnog jezika koji se pretvara u oblikovani upit ili API zahtjev. Primjerice, nastavnik može pitati: „Tko su studenti koji su dovršili posljednji zadatak?”, čime se može pozvati funkcija naziva `get_completed(student_name: string, assignment: int, current_status: string)`

- **Izrada strukturiranih podataka**. Korisnici mogu uzeti blok teksta ili CSV datoteku i upotrijebiti LLM za izdvajanje važnih informacija. Na primjer, student može pretvoriti članak s Wikipedije o mirovnim sporazumima u kartice za učenje izrađene pomoću umjetne inteligencije. To se može učiniti funkcijom naziva `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Izrada prvog poziva funkcije

Postupak izrade poziva funkcije sastoji se od tri glavna koraka:

1. **Pozivanje** Responses API-ja s popisom vaših funkcija (alata) i korisničkom porukom.
2. **Čitanje** odgovora modela radi izvršavanja radnje, npr. izvršavanja funkcije ili API poziva.
3. **Upućivanje** novog poziva Responses API-ju s odgovorom funkcije kako bi se te informacije upotrijebile za sastavljanje odgovora korisniku.

![Tijek rada LLM-a](../../../translated_images/hr/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### 1. korak – izrada poruka

Prvi je korak izrada korisničke poruke. Možete je dinamički dodijeliti tako da preuzmete vrijednost iz tekstnog polja za unos ili ovdje dodijeliti vrijednost. Ako prvi put radite s Responses API-jem, trebamo definirati `role` i `content` poruke.

`role` može biti `system` (za izradu pravila), `assistant` (model) ili `user` (krajnji korisnik). Za pozivanje funkcija dodijelit ćemo joj vrijednost `user` i primjer pitanja.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Dodjeljivanjem različitih uloga LLM-u jasno dajemo do znanja govori li sustav ili korisnik, što pomaže u stvaranju povijesti razgovora na kojoj LLM može temeljiti svoje odgovore.

### 2. korak – izrada funkcija

Zatim ćemo definirati funkciju i njezine parametre. Ovdje ćemo upotrijebiti samo jednu funkciju naziva `search_courses`, no možete ih izraditi više.

> **Važno** : Funkcije su uključene u sistemsku poruku LLM-u i uračunavaju se u ukupan broj dostupnih tokena.

U nastavku izrađujemo funkcije kao polje stavki. Svaka je stavka alat u ravnom formatu Responses API-ja sa svojstvima `type`, `name`, `description` i `parameters`:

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
- `description` - Opis načina rada funkcije. Važno je da bude konkretan i jasan.
- `parameters` - Popis vrijednosti i formata koje želimo da model proizvede u odgovoru. Polje parametara sastoji se od stavki sa sljedećim svojstvima:
  1.  `type` - Vrsta podataka u kojoj će se pohraniti vrijednosti svojstava.
  1.  `properties` - Popis konkretnih vrijednosti koje će model upotrijebiti u odgovoru.
      1. `name` - Ključ je naziv svojstva koje će model upotrijebiti u oblikovanom odgovoru, primjerice `product`.
      1. `type` - Vrsta podataka ovog svojstva, primjerice `string`.
      1. `description` - Opis konkretnog svojstva.

Postoji i neobavezno svojstvo `required` — svojstvo koje je obavezno za dovršetak poziva funkcije.

### 3. korak – upućivanje poziva funkcije

Nakon definiranja funkcije trebamo je uključiti u poziv Responses API-ju. To činimo dodavanjem `tools` zahtjevu. U ovom slučaju to je `tools=functions`.

Možemo i postaviti `tool_choice` na `auto`. To znači da ćemo LLM-u prepustiti odluku o tome koju funkciju treba pozvati na temelju korisničke poruke, umjesto da je sami odredimo.

U nastavku je primjer koda u kojem pozivamo `client.responses.create`. Obratite pozornost na to da postavljamo `tools=functions` i `tool_choice="auto"`, čime LLM-u dajemo mogućnost da odluči kada će pozvati funkcije koje mu nudimo:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Vraćeni odgovor sada uključuje stavku `function_call` u `response.output` koja izgleda ovako:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Ovdje možemo vidjeti da je pozvana funkcija `search_courses` i s kojim argumentima, navedenima u svojstvu `arguments` JSON odgovora.

LLM je pronašao podatke koji odgovaraju argumentima funkcije tako što ih je izdvojio iz vrijednosti navedene za parametar `input` u pozivu Responses API-ju. U nastavku je podsjetnik na vrijednost `messages`:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Kao što vidite, vrijednosti `student`, `Azure` i `beginner` izdvojene su iz `messages` i postavljene kao ulazni podaci funkcije. Upotreba funkcija na ovaj način odličan je način za izdvajanje informacija iz upita, ali i za pružanje strukture LLM-u te omogućavanje ponovne upotrebe funkcionalnosti.

Zatim trebamo vidjeti kako to možemo upotrijebiti u svojoj aplikaciji.

## Integracija poziva funkcija u aplikaciju

Nakon što testiramo oblikovani odgovor LLM-a, možemo ga integrirati u aplikaciju.

### Upravljanje tijekom rada

Da bismo to integrirali u aplikaciju, poduzmimo sljedeće korake:

1. Najprije uputimo poziv servisima OpenAI i izdvojimo stavke poziva funkcija iz odgovora `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Sada ćemo definirati funkciju koja poziva Microsoft Learn API kako bi dohvatila popis tečajeva:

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

   Obratite pozornost na to da sada izrađujemo stvarnu Python funkciju koja odgovara nazivima funkcija uvedenima u varijabli `functions`. Ujedno upućujemo stvarne pozive vanjskom API-ju kako bismo dohvatili potrebne podatke. U ovom slučaju upotrebljavamo Microsoft Learn API za pretraživanje modula za učenje.

Dobro, izradili smo varijable `functions` i odgovarajuću Python funkciju. Kako LLM-u možemo reći da ih poveže kako bi se pozvala naša Python funkcija?

1. Da bismo provjerili trebamo li pozvati Python funkciju, moramo pregledati odgovor LLM-a, utvrditi sadrži li stavku `function_call` i pozvati navedenu funkciju. U nastavku je prikazano kako izvršiti tu provjeru:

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

   U ove tri linije izdvajamo naziv funkcije i argumente te je pozivamo:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   U nastavku je izlaz dobiven pokretanjem našeg koda:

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

1. Sada ćemo poslati ažuriranu poruku `messages` LLM-u kako bismo primili odgovor na prirodnom jeziku umjesto odgovora oblikovanog kao JSON API-ja.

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

Kako biste nastavili učiti o pozivanju funkcija u Azure OpenAIu, možete izraditi:

- Više parametara funkcije koji bi polaznicima mogli pomoći da pronađu više tečajeva.
- Izradite još jedan poziv funkcije koji prikuplja više informacija od polaznika, kao što je njihov materinski jezik
- Izradite rukovanje pogreškama za slučaj da poziv funkcije i/ili API-ja ne vrati odgovarajuće tečajeve

Savjet: slijedite stranicu [referentne dokumentacije za Learn API](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) kako biste vidjeli koji su podaci dostupni i gdje se nalaze.

## Odlično! Nastavite svoje putovanje

Nakon što završite ovu lekciju, pogledajte našu [kolekciju za učenje o generativnoj umjetnoj inteligenciji](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) kako biste nastavili širiti svoje znanje o generativnoj umjetnoj inteligenciji!

Prijeđite na 12. lekciju, u kojoj ćemo pogledati kako [dizajnirati korisničko iskustvo za aplikacije umjetne inteligencije](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->