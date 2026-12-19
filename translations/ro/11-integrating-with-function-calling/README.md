# Integrarea cu apelarea funcțiilor

[![Integrarea cu apelarea funcțiilor](../../../translated_images/ro/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

Până acum, în lecțiile anterioare, ați învățat destul de multe. Totuși, putem îmbunătăți lucrurile în continuare. Putem aborda, de exemplu, modul în care obținem un format de răspuns mai consecvent, pentru a putea folosi mai ușor răspunsul în etapele ulterioare. De asemenea, am putea dori să adăugăm date din alte surse pentru a ne îmbogăți și mai mult aplicația.

Problemele menționate mai sus sunt cele pe care acest capitol își propune să le abordeze.

## Introducere

În această lecție vom aborda:

- Explicarea apelării funcțiilor și a cazurilor sale de utilizare.
- Crearea unui apel de funcție folosind Azure OpenAI.
- Integrarea unui apel de funcție într-o aplicație.

## Obiective de învățare

La sfârșitul acestei lecții, veți putea să:

- Explicați scopul utilizării apelării funcțiilor.
- Configurați apelarea funcțiilor folosind serviciul Azure OpenAI.
- Proiectați apeluri de funcții eficiente pentru cazul de utilizare al aplicației dvs.

## Scenariu: Îmbunătățirea chatbotului nostru cu funcții

În această lecție, vrem să construim o funcționalitate pentru startupul nostru din domeniul educației, care să le permită utilizatorilor să folosească un chatbot pentru a găsi cursuri tehnice. Vom recomanda cursuri potrivite nivelului lor de competență, rolului actual și tehnologiei de interes.

Pentru a finaliza acest scenariu, vom folosi o combinație de:

- `Azure OpenAI` pentru a crea o experiență de chat pentru utilizator.
- `Microsoft Learn Catalog API` pentru a-i ajuta pe utilizatori să găsească cursuri pe baza solicitării lor.
- `Function Calling` pentru a prelua interogarea utilizatorului și a o trimite unei funcții care să efectueze solicitarea API.

Pentru început, să vedem de ce am dori să folosim apelarea funcțiilor:

## De ce să folosim apelarea funcțiilor

Înainte de apariția apelării funcțiilor, răspunsurile unui LLM erau nestructurate și inconsecvente. Dezvoltatorii trebuiau să scrie cod complex de validare pentru a se asigura că pot gestiona fiecare variație a unui răspuns. Utilizatorii nu puteau primi răspunsuri la întrebări precum „Care este vremea acum în Stockholm?”. Acest lucru se întâmpla deoarece modelele erau limitate la datele disponibile la momentul antrenării.

Apelarea funcțiilor este o caracteristică a serviciului Azure OpenAI care ajută la depășirea următoarelor limitări:

- **Format de răspuns consecvent**. Dacă putem controla mai bine formatul răspunsului, îl putem integra mai ușor, în etapele ulterioare, cu alte sisteme.
- **Date externe**. Posibilitatea de a folosi, într-un context de chat, date din alte surse ale unei aplicații.

## Ilustrarea problemei printr-un scenariu

> Vă recomandăm să folosiți [notebookul inclus](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) dacă doriți să rulați scenariul de mai jos. Puteți și doar să urmăriți explicația, în timp ce ilustrăm o problemă pe care funcțiile o pot rezolva.

Să vedem exemplul care ilustrează problema formatului răspunsurilor:

Să presupunem că vrem să creăm o bază de date cu informațiile studenților, astfel încât să le putem recomanda cursurile potrivite. Mai jos avem două descrieri ale unor studenți, foarte asemănătoare prin datele pe care le conțin.

1. Creați o conexiune la resursa noastră Azure OpenAI:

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

   Mai jos este un fragment de cod Python pentru configurarea conexiunii noastre la Azure OpenAI. Deoarece folosim endpointul v1, trebuie doar să setăm `api_key` și `base_url` (nu `api_version` este necesar).

1. Crearea a două descrieri de studenți folosind variabile `student_1_description` și `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Vrem să trimitem descrierile studenților de mai sus unui LLM pentru a analiza datele. Acestea pot fi folosite ulterior în aplicația noastră și trimise unui API sau stocate într-o bază de date.

1. Să creăm două solicitări identice, în care îi indicăm LLM-ului ce informații ne interesează:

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

   Solicitările de mai sus îi cer LLM-ului să extragă informații și să returneze răspunsul în format JSON.

1. După ce configurăm solicitările și conexiunea la Azure OpenAI, vom trimite solicitările LLM-ului folosind `client.responses.create`. Stocăm solicitarea în variabila `input` și atribuim rolul `user`. Astfel, simulăm un mesaj scris de un utilizator către un chatbot.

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

Acum putem trimite ambele solicitări LLM-ului și examina răspunsul primit, extrăgându-l astfel `openai_response1.output_text`.

1. În cele din urmă, putem converti răspunsul în format JSON apelând `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   Răspunsul 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   Răspunsul 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   Deși solicitările sunt identice, iar descrierile sunt asemănătoare, observăm că valorile proprietății `Grades` sunt formatate diferit, deoarece uneori putem obține formatul `3.7` sau `3.7 GPA` de exemplu.

   Acest rezultat apare deoarece LLM-ul preia date nestructurate sub forma solicitării scrise și returnează, la rândul său, date nestructurate. Avem nevoie de un format structurat, ca să știm la ce să ne așteptăm atunci când stocăm sau folosim aceste date

Așadar, cum rezolvăm problema formatării? Apelarea funcțiilor ne permite să ne asigurăm că primim date structurate. Atunci când folosim apelarea funcțiilor, LLM-ul nu apelează și nu execută efectiv nicio funcție. În schimb, creăm o structură pe care LLM-ul să o urmeze în răspunsuri. Apoi folosim aceste răspunsuri structurate pentru a ști ce funcție să rulăm în aplicațiile noastre.

![fluxul funcțiilor](../../../translated_images/ro/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Putem apoi prelua rezultatul funcției și îl putem trimite înapoi LLM-ului. Acesta va răspunde apoi în limbaj natural la interogarea utilizatorului.

## Cazuri de utilizare a apelurilor de funcții

Există multe cazuri de utilizare în care apelurile de funcții vă pot îmbunătăți aplicația, de exemplu:

- **Apelarea instrumentelor externe**. Chatboții sunt foarte buni la a răspunde întrebărilor utilizatorilor. Prin apelarea funcțiilor, chatboții pot folosi mesajele utilizatorilor pentru a îndeplini anumite sarcini. De exemplu, un student îi poate cere chatbotului: „Trimite-i un e-mail instructorului meu și spune-i că am nevoie de mai mult ajutor la această materie”. Acest lucru poate apela o funcție care să `send_email(to: string, body: string)`

- **Crearea interogărilor API sau de bază de date**. Utilizatorii pot găsi informații folosind limbaj natural, care este transformat într-o interogare formatată sau într-o solicitare API. De exemplu, un profesor poate întreba „Care sunt studenții care au finalizat ultima temă?”, ceea ce poate apela o funcție numită `get_completed(student_name: string, assignment: int, current_status: string)`

- **Crearea datelor structurate**. Utilizatorii pot folosi LLM-ul pentru a extrage informații importante dintr-un bloc de text sau dintr-un fișier CSV. De exemplu, un student poate transforma un articol Wikipedia despre acorduri de pace în carduri de memorare generate cu IA. Acest lucru se poate face folosind o funcție numită `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Crearea primului apel de funcție

Procesul de creare a unui apel de funcție include 3 pași principali:

1. **Apelarea** API-ului Responses cu o listă de funcții (instrumente) și un mesaj de la utilizator.
2. **Citirea** răspunsului modelului pentru a efectua o acțiune, de exemplu, executarea unei funcții sau a unui apel API.
3. **Efectuarea** unui alt apel către API-ul Responses, cu răspunsul funcției, pentru a folosi acele informații și a crea un răspuns pentru utilizator.

![Fluxul LLM](../../../translated_images/ro/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Pasul 1 - crearea mesajelor

Primul pas este crearea unui mesaj de la utilizator. Acesta poate fi atribuit dinamic preluând valoarea unui câmp de introducere a textului sau puteți atribui aici o valoare. Dacă folosiți pentru prima dată API-ul Responses, trebuie să definiți `role` și `content` al mesajului.

Rolul `role` poate fi `system` (crearea regulilor), `assistant` (modelului) sau `user` (utilizatorului final). Pentru apelarea funcțiilor, îl vom seta la `user` și vom adăuga o întrebare ca exemplu.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Prin atribuirea unor roluri diferite, LLM-ul poate distinge clar dacă vorbește sistemul sau utilizatorul, ceea ce ajută la construirea unui istoric al conversației pe care LLM-ul îl poate folosi.

### Pasul 2 - crearea funcțiilor

În continuare, vom defini o funcție și parametrii acesteia. Aici vom folosi o singură funcție, numită `search_courses` , dar puteți crea mai multe funcții.

> **Important** : Funcțiile sunt incluse în mesajul de sistem trimis LLM-ului și vor ocupa din numărul de tokenuri disponibile.

Mai jos, creăm funcțiile ca o matrice de elemente. Fiecare element este un instrument în formatul plat al API-ului Responses și are proprietățile `type`, `name`, `description` și `parameters`:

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

Să descriem mai detaliat fiecare instanță de funcție:

- `name` - Numele funcției pe care vrem să o apelăm.
- `description` - Aceasta este descrierea modului de funcționare a funcției. Este important să fie specifică și clară.
- `parameters` - O listă de valori și formate pe care vrem ca modelul să le genereze în răspuns. Matricea parameters conține elemente care au următoarele proprietăți:
  1.  `type` - Tipul de date în care vor fi stocate proprietățile.
  1.  `properties` - Lista valorilor specifice pe care modelul le va folosi în răspuns.
      1. `name` - Cheia este numele proprietății pe care modelul o va folosi în răspunsul formatat, de exemplu, `product`.
      1. `type` - Tipul de date al acestei proprietăți, de exemplu, `string`.
      1. `description` - Descrierea proprietății specifice.

Există și o proprietate opțională `required` - proprietate required pentru ca apelul funcției să fie finalizat.

### Pasul 3 - efectuarea apelului de funcție

După ce definim o funcție, trebuie să o includem în apelul către API-ul Responses. Facem acest lucru adăugând `tools` la solicitare. În acest caz, `tools=functions`.

Există și opțiunea de a seta `tool_choice` la `auto`. Astfel, lăsăm LLM-ul să decidă ce funcție să apeleze pe baza mesajului utilizatorului, în loc să alegem noi funcția.

Mai jos este un exemplu de cod în care apelăm `client.responses.create`, observați cum setăm `tools=functions` și `tool_choice="auto"` oferindu-i astfel LLM-ului posibilitatea de a alege când să apeleze funcțiile pe care i le punem la dispoziție:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Răspunsul primit include acum un element `function_call` în `response.output` care arată astfel:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Aici putem vedea cum a fost apelată funcția `search_courses` și cu ce argumente, așa cum sunt enumerate în proprietatea `arguments` din răspunsul JSON.

LLM-ul a reușit să identifice datele care se potrivesc argumentelor funcției, extrăgându-le din valoarea furnizată parametrului `input` în apelul către API-ul Responses. Mai jos vă reamintim valoarea `messages` :

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

După cum puteți vedea, `student`, `Azure` și `beginner` au fost extrase din `messages` și setate ca intrări ale funcției. Folosirea funcțiilor în acest mod este o metodă excelentă de a extrage informații dintr-o solicitare, dar și de a oferi structură LLM-ului și funcționalități reutilizabile.

În continuare, trebuie să vedem cum putem folosi acest lucru în aplicația noastră.

## Integrarea apelurilor de funcții într-o aplicație

După ce am testat răspunsul formatat al LLM-ului, îl putem integra acum într-o aplicație.

### Gestionarea fluxului

Pentru a integra acest lucru în aplicația noastră, să parcurgem următorii pași:

1. Mai întâi, să apelăm serviciile OpenAI și să extragem elementele de apelare a funcțiilor din răspuns `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Acum vom defini funcția care va apela API-ul Microsoft Learn pentru a obține o listă de cursuri:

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

   Observați că acum creăm o funcție Python reală, care corespunde numelor funcțiilor introduse în variabila `functions` . De asemenea, efectuăm apeluri reale către API-uri externe pentru a prelua datele de care avem nevoie. În acest caz, folosim API-ul Microsoft Learn pentru a căuta module de instruire.

Bun, am creat variabilele `functions` și o funcție Python corespunzătoare. Cum îi spunem LLM-ului să le asocieze, astfel încât să fie apelată funcția noastră Python?

1. Pentru a afla dacă trebuie să apelăm o funcție Python, trebuie să examinăm răspunsul LLM-ului și să verificăm dacă include un element `function_call` și să apelăm funcția indicată. Mai jos puteți vedea cum să efectuați verificarea menționată:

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

   Aceste trei linii ne permit să extragem numele funcției și argumentele, apoi să o apelăm:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Mai jos este rezultatul obținut la rularea codului nostru:

   **Rezultat**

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

1. Acum vom trimite mesajul actualizat, `messages` către LLM pentru a primi un răspuns în limbaj natural în locul unui răspuns formatat ca JSON de API.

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

   **Rezultat**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## Sarcină

Pentru a-ți continua învățarea despre Azure OpenAI Function Calling, poți construi:

- Mai mulți parametri ai funcției care i-ar putea ajuta pe cursanți să găsească mai multe cursuri.
- Creează un alt apel de funcție care să colecteze mai multe informații de la cursant, precum limba sa maternă
- Adaugă tratarea erorilor atunci când apelul funcției și/sau apelul API nu returnează cursuri potrivite

Indiciu: Urmează [documentația de referință a API-ului Learn](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) pentru a vedea cum și unde sunt disponibile aceste date.

## Treabă excelentă! Continuă călătoria

După ce termini această lecție, consultă colecția noastră [de învățare despre IA generativă](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pentru a-ți aprofunda în continuare cunoștințele despre IA generativă!

Treci la Lecția 12, unde vom vedea cum să [proiectăm experiența utilizatorului pentru aplicațiile IA](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->