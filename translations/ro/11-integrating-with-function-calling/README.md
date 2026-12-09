# Integrarea cu apelarea funcțiilor

[![Integrarea cu apelarea funcțiilor](../../../translated_images/ro/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

Ai învățat destul de multe până acum în lecțiile anterioare. Totuși, putem să ne perfecționăm și mai mult. Câteva aspecte pe care le putem aborda sunt modul în care putem obține un format de răspuns mai consecvent pentru a face mai ușoară lucrul cu răspunsul ulterior. De asemenea, este posibil să vrem să adăugăm date din alte surse pentru a îmbogăți și mai mult aplicația noastră.

Problemele menționate mai sus sunt cele pe care acest capitol dorește să le rezolve.

## Introducere

Această lecție va acoperi:

- Explicarea ce este apelarea funcțiilor și cazurile ei de utilizare.
- Crearea unui apel de funcție folosind Azure OpenAI.
- Cum să integrezi un apel de funcție într-o aplicație.

## Obiective de învățare

La finalul acestei lecții vei fi capabil să:

- Explici scopul utilizării apelării funcțiilor.
- Configurezi Apelul Funcției folosind serviciul Azure OpenAI.
- Proiectezi apeluri eficiente ale funcțiilor pentru cazul de utilizare al aplicației tale.

## Scenariu: Îmbunătățirea chatbot-ului nostru cu funcții

Pentru această lecție, vrem să construim o caracteristică pentru startup-ul nostru educațional care permite utilizatorilor să utilizeze un chatbot pentru a găsi cursuri tehnice. Vom recomanda cursuri care corespund nivelului lor de abilități, rolului actual și tehnologiei de interes.

Pentru a realiza acest scenariu, vom folosi o combinație de:

- `Azure OpenAI` pentru a crea o experiență de chat pentru utilizator.
- `Microsoft Learn Catalog API` pentru a ajuta utilizatorii să găsească cursuri în funcție de solicitarea lor.
- `Function Calling` pentru a prelua întrebarea utilizatorului și a o trimite către o funcție care să facă cererea API.

Ca să începem, să vedem de ce am vrea să folosim apelarea funcțiilor în primul rând:

## De ce Apelarea Funcțiilor

Înainte de apelarea funcțiilor, răspunsurile de la un LLM erau nestructurate și inconsistente. Dezvoltatorii trebuiau să scrie coduri complexe de validare pentru a se asigura că pot gestiona fiecare variație a unui răspuns. Utilizatorii nu puteau obține răspunsuri la întrebări precum „Care este vremea curentă în Stockholm?”. Acest lucru se datorează faptului că modelele erau limitate la momentul pentru care datele fuseseră antrenate.

Apelarea Funcțiilor este o caracteristică a serviciului Azure OpenAI pentru a depăși următoarele limitări:

- **Format de răspuns consecvent**. Dacă putem controla mai bine formatul răspunsului, putem integra mai ușor răspunsul ulterior în alte sisteme.
- **Date externe**. Capacitatea de a utiliza date din alte surse ale unei aplicații într-un context de chat.

## Ilustrarea problemei printr-un scenariu

> Îți recomandăm să folosești [notebook-ul inclus](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) dacă vrei să execuți scenariul de mai jos. De asemenea, poți doar să citești în continuare, deoarece încercăm să ilustrăm o problemă în care funcțiile pot ajuta să o rezolvi.

Să ne uităm la exemplul care ilustră problema formatării răspunsului:

Să spunem că vrem să creăm o bază de date cu datele studenților pentru a le sugera cursul potrivit. Mai jos avem două descrieri ale studenților care sunt foarte asemănătoare în datele conținute.

1. Creează o conexiune la resursa noastră Azure OpenAI:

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

   Mai jos este un cod Python pentru configurarea conexiunii noastre la Azure OpenAI. Deoarece folosim punctul final v1, trebuie doar să setăm `api_key` și `base_url` (nu este necesar `api_version`).

1. Crearea a două descrieri ale studenților folosind variabilele `student_1_description` și `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Vrem să trimitem descrierile studenților de mai sus către un LLM pentru a analiza datele. Aceste date pot fi utilizate ulterior în aplicația noastră și pot fi trimise către un API sau stocate într-o bază de date.

1. Să creăm două prompturi identice în care instruim LLM-ul ce informații ne interesează:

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

   Prompturile de mai sus instruiesc LLM-ul să extragă informațiile și să returneze răspunsul în format JSON.

1. După ce am configurat prompturile și conexiunea la Azure OpenAI, vom trimite prompturile către LLM folosind `client.responses.create`. Depozităm promptul în variabila `input` și atribuim rolul `user`. Acest lucru imită un mesaj scris de un utilizator către un chatbot.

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

Acum putem trimite ambele cereri către LLM și examina răspunsurile primite căutându-le astfel `openai_response1.output_text`.

1. În final, putem converti răspunsul în format JSON apelând `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   Răspuns 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   Răspuns 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   Deși prompturile sunt aceleași și descrierile sunt similare, vedem valori ale proprietății `Grades` formatate diferit, deoarece uneori putem primi formatul `3.7` sau `3.7 GPA` de exemplu.

   Acest rezultat se datorează faptului că LLM ia date nestructurate sub forma promptului scris și returnează tot date nestructurate. Avem nevoie de un format structurat ca să știm la ce să ne așteptăm când stocăm sau folosim aceste date.

Deci cum rezolvăm problema formatării? Folosind apelarea funcțiilor, ne asigurăm că primim înapoi date structurate. Când folosim apelarea funcțiilor, LLM-ul nu apelează sau rulează efectiv funcții. În schimb, noi creăm o structură pe care LLM-ul trebuie să o urmeze în răspunsuri. Apoi folosim aceste răspunsuri structurate ca să știm ce funcție să rulăm în aplicațiile noastre.

![fluxul funcțiilor](../../../translated_images/ro/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Putem lua apoi ce este returnat de funcție și să trimitem înapoi la LLM. LLM va răspunde apoi folosind limbaj natural pentru a răspunde la întrebarea utilizatorului.

## Cazuri de utilizare pentru apelarea funcțiilor

Există multe cazuri diferite unde apelarea funcțiilor poate îmbunătăți aplicația ta, precum:

- **Apelarea Instrumentelor Externe**. Chatbot-urile sunt excelente pentru a oferi răspunsuri la întrebările utilizatorilor. Folosind apelarea funcțiilor, chatbot-urile pot folosi mesajele utilizatorilor pentru a realiza anumite sarcini. De exemplu, un student poate cere chatbot-ului să „Trimită un email instructorului meu spunând că am nevoie de mai multă asistență la acest subiect”. Aceasta poate face un apel de funcție către `send_email(to: string, body: string)`

- **Crearea de Interogări API sau Bază de Date**. Utilizatorii pot găsi informații folosind limbaj natural care este convertit în interogări formatate sau solicitări API. Un exemplu ar fi un profesor care cere „Cine sunt studenții care au terminat ultima temă?” ceea ce poate apela o funcție numită `get_completed(student_name: string, assignment: int, current_status: string)`

- **Crearea Datelor Structurate**. Utilizatorii pot prelua un bloc de text sau CSV și pot folosi LLM pentru a extrage informații importante. De exemplu, un student poate converti un articol Wikipedia despre acorduri de pace pentru a crea fișe AI. Acest lucru se poate face folosind o funcție numită `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Crearea primului apel de funcție

Procesul de creare a unui apel de funcție include 3 pași principali:

1. **Apelarea** API-ului de răspunsuri cu o listă a funcțiilor (instrumentelor) tale și un mesaj de la utilizator.
2. **Citirea** răspunsului modelului pentru a executa o acțiune, adică rularea unei funcții sau apel API.
3. **Făcând** un alt apel la API-ul de răspunsuri cu răspunsul funcției tale pentru a folosi acea informație ca să creezi un răspuns pentru utilizator.

![Flux LLM](../../../translated_images/ro/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Pasul 1 - crearea mesajelor

Primul pas este să creezi un mesaj al utilizatorului. Poate fi atribuit dinamic prin preluarea valorii unui câmp de text sau poți atribui o valoare aici. Dacă este prima dată când folosești API-ul de răspunsuri, trebuie să definim `role` și `content` ale mesajului.

`role` poate fi fie `system` (crearea regulilor), `assistant` (modelul) sau `user` (utilizatorul final). Pentru apelarea funcțiilor, vom atribui `user` și o întrebare exemplu.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Prin atribuirea rolurilor diferite, este clar pentru LLM dacă sistemul spune ceva sau utilizatorul, ceea ce ajută la construirea unui istoric al conversației pe care LLM-ul îl poate utiliza.

### Pasul 2 - crearea funcțiilor

Următorul pas este să definim o funcție și parametrii ei. Vom folosi o singură funcție aici numită `search_courses`, dar poți crea mai multe funcții.

> **Important** : Funcțiile sunt incluse în mesajul de sistem către LLM și vor fi incluse în limita de tokeni disponibili.

Mai jos creăm funcțiile ca un array de itemi. Fiecare item este un instrument în formatul plat al API-ului de răspunsuri, cu proprietățile `type`, `name`, `description` și `parameters`:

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

Să descriem fiecare instanță a funcției mai detaliat mai jos:

- `name` - Numele funcției pe care vrem să o apelăm.
- `description` - Aceasta este descrierea modului în care funcția funcționează. Aici este important să fii specific și clar.
- `parameters` - O listă de valori și formate pe care vrei să le producă modelul în răspunsul său. Array-ul de parametri conține elemente care au următoarele proprietăți:
  1.  `type` - Tipul de date în care vor fi stocate proprietățile.
  1.  `properties` - Lista valorilor specifice pe care modelul le va folosi în răspunsul său
      1. `name` - Cheia este numele proprietății pe care modelul o va folosi în răspunsul formatat, de exemplu, `product`.
      1. `type` - Tipul de date al acestei proprietăți, de exemplu, `string`.
      1. `description` - Descrierea proprietății specifice.

Există și o proprietate opțională `required` - proprietate obligatorie pentru ca apelarea funcției să fie completă.

### Pasul 3 - Efectuarea apelului funcției

După ce am definit o funcție, trebuie să o includem în apelul către API-ul de răspunsuri. Facem acest lucru adăugând `tools` la cerere. În acest caz `tools=functions`.

Există și opțiunea de a seta `tool_choice` la `auto`. Aceasta înseamnă că lăsăm LLM să decidă ce funcție trebuie apelată în funcție de mesajul utilizatorului, în loc să o atribuim noi.

Mai jos este un cod în care apelăm `client.responses.create`, observă cum setăm `tools=functions` și `tool_choice="auto"` și astfel oferim LLM-ului posibilitatea de a decide când să apeleze funcțiile pe care i le oferim:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Răspunsul primit conține acum un element `function_call` în `response.output` care arată astfel:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Aici putem vedea cum funcția `search_courses` a fost apelată și cu ce argumente, listate în proprietatea `arguments` din răspunsul JSON.

Concluzia este că LLM a reușit să găsească datele pentru a se potrivi argumentelor funcției, extrăgându-le din valoarea oferită parametrului `input` în apelul API Responses. Mai jos este un memento al valorii `messages`:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

După cum vezi, `student`, `Azure` și `beginner` au fost extrase din `messages` și setate ca intrare pentru funcție. Folosirea funcțiilor în acest mod este o metodă excelentă pentru a extrage informații dintr-un prompt dar și pentru a oferi structură LLM-ului și a avea funcționalitate reutilizabilă.

Acum trebuie să vedem cum putem folosi asta în aplicația noastră.

## Integrarea Apelurilor Funcțiilor într-o Aplicație

După ce am testat răspunsul formatat de LLM, îl putem integra acum într-o aplicație.

### Gestionarea fluxului

Pentru a integra asta în aplicația noastră, să urmăm pașii următori:

1. Mai întâi, să facem apelul către serviciile OpenAI și să extragem elementele apelurilor funcției din răspuns `output`.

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

   Observă cum creăm o funcție Python reală care corespunde numelor de funcții introduse în variabila `functions`. De asemenea, facem apeluri reale către API-uri externe pentru a prelua datele necesare. În acest caz, apelăm API-ul Microsoft Learn pentru a căuta module de training.

Ok, deci am creat variabile `functions` și o funcție Python corespunzătoare, cum îi spunem LLM-ului cum să le mapăm astfel încât să fie apelată funcția noastră Python?

1. Ca să vedem dacă trebuie să apelăm o funcție Python, trebuie să verificăm răspunsul LLM să vedem dacă un element `function_call` face parte din el și să apelăm funcția indicată. Iată cum faci această verificare mai jos:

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

   Aceste trei linii asigură extragerea numelui funcției, a argumentelor și efectuarea apelului:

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

1. Acum vom trimite mesajul actualizat, `messages` la LLM pentru a primi un răspuns în limbaj natural în loc de un răspuns formatat JSON API.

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

## Exercițiu

Pentru a-ți continua învățarea despre Apelarea Funcțiilor Azure OpenAI poți construi:

- Mai mulți parametri ai funcției care ar putea ajuta cursanții să găsească mai multe cursuri.
- Crearea unui alt apel de funcție care să preia mai multe informații de la cursant, cum ar fi limba lor maternă
- Crearea gestionării erorilor atunci când apelul funcției și/sau apelul API nu returnează niciun curs potrivit

Sugestie: Urmează pagina [Documentației de referință API pentru învățare](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) pentru a vedea cum și unde sunt disponibile aceste date.

## Efort excelent! Continuă călătoria

După ce ai terminat această lecție, consultă colecția noastră de [Învățare AI Generativ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pentru a-ți continua perfecționarea cunoștințelor despre AI Generativ!

Mergi la Lecția 12, unde vom vedea cum să [proiectăm UX pentru aplicații AI](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->