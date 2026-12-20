# Integrazione con la chiamata di funzioni

[![Integrazione con la chiamata di funzioni](../../../translated_images/it/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

Nelle lezioni precedenti hai già imparato parecchio. Tuttavia, possiamo fare di più. Possiamo, ad esempio, rendere il formato delle risposte più coerente, così da facilitarne l'elaborazione nelle fasi successive. Potremmo anche voler aggiungere dati provenienti da altre fonti per arricchire ulteriormente la nostra applicazione.

Questo capitolo affronta i problemi menzionati sopra.

## Introduzione

In questa lezione vedremo:

- Spiegare cos'è la chiamata di funzioni e quali sono i suoi casi d'uso.
- Creare una chiamata di funzione usando Azure OpenAI.
- Integrare una chiamata di funzione in un'applicazione.

## Obiettivi di apprendimento

Al termine di questa lezione, sarai in grado di:

- Spiegare lo scopo dell'uso della chiamata di funzioni.
- Configurare una chiamata di funzione con Azure OpenAI Service.
- Progettare chiamate di funzione efficaci per il caso d'uso della tua applicazione.

## Scenario: migliorare il nostro chatbot con le funzioni

In questa lezione vogliamo creare una funzionalità per la nostra startup nel settore dell'istruzione, che consenta agli utenti di trovare corsi tecnici usando un chatbot. Consiglieremo corsi adatti al loro livello di competenza, al ruolo attuale e alle tecnologie di loro interesse.

Per realizzare questo scenario, useremo una combinazione di:

- `Azure OpenAI` per creare un'esperienza di chat per l'utente.
- `Microsoft Learn Catalog API` per aiutare gli utenti a trovare corsi in base alla loro richiesta.
- `Function Calling` per prendere la richiesta dell'utente e inviarla a una funzione che effettui la chiamata API.

Per iniziare, vediamo perché vorremmo usare la chiamata di funzioni:

## Perché usare la chiamata di funzioni

Prima della chiamata di funzioni, le risposte di un LLM erano prive di struttura e incoerenti. Gli sviluppatori dovevano scrivere codice di convalida complesso per assicurarsi di poter gestire ogni variante di una risposta. Gli utenti non potevano ottenere risposte a domande come «Che tempo fa adesso a Stoccolma?». Questo perché i modelli erano limitati ai dati su cui erano stati addestrati.

La chiamata di funzioni è una funzionalità di Azure OpenAI Service che consente di superare i seguenti limiti:

- **Formato di risposta coerente**. Se possiamo controllare meglio il formato della risposta, possiamo integrarla più facilmente nei sistemi a valle.
- **Dati esterni**. Possibilità di usare dati provenienti da altre fonti dell'applicazione in un contesto di chat.

## Illustrare il problema con uno scenario

> Ti consigliamo di usare il [notebook incluso](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) se vuoi eseguire lo scenario seguente. Puoi anche semplicemente continuare a leggere: cercheremo di illustrare un problema che le funzioni possono aiutare a risolvere.

Vediamo l'esempio che illustra il problema del formato delle risposte:

Supponiamo di voler creare un database di dati degli studenti, così da poter consigliare loro il corso giusto. Di seguito sono riportate due descrizioni di studenti molto simili per i dati che contengono.

1. Crea una connessione alla nostra risorsa Azure OpenAI:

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

   Di seguito trovi del codice Python per configurare la connessione ad Azure OpenAI. Poiché usiamo l'endpoint v1, dobbiamo impostare solo `api_key` e `base_url` (non è necessario impostare `api_version` in questa configurazione).

1. Creare due descrizioni degli studenti usando variabili `student_1_description` e `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Vogliamo inviare le descrizioni degli studenti sopra riportate a un LLM affinché analizzi i dati. In seguito, questi dati potranno essere usati nella nostra applicazione e inviati a un'API o memorizzati in un database.

1. Creiamo due prompt identici in cui indichiamo all'LLM quali informazioni ci interessano:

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

   I prompt sopra riportati chiedono all'LLM di estrarre informazioni e restituire la risposta in formato JSON.

1. Dopo aver configurato i prompt e la connessione ad Azure OpenAI, invieremo i prompt all'LLM usando `client.responses.create`. Memorizziamo il prompt nella variabile `input` e assegniamo il ruolo a `user`. In questo modo simuliamo un messaggio scritto da un utente a un chatbot.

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

Ora possiamo inviare entrambe le richieste all'LLM ed esaminare le risposte ricevute, recuperandole nel modo seguente `openai_response1.output_text`.

1. Infine, possiamo convertire la risposta in formato JSON chiamando `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   Risposta 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   Risposta 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   Anche se i prompt sono identici e le descrizioni sono simili, vediamo che i valori della proprietà `Grades` sono formattati in modo diverso, perché a volte possiamo ottenere il formato `3.7` oppure `3.7 GPA` ad esempio.

   Il risultato è dovuto al fatto che l'LLM riceve dati non strutturati sotto forma di prompt scritto e restituisce a sua volta dati non strutturati. Abbiamo bisogno di un formato strutturato, così da sapere cosa aspettarci quando memorizziamo o usiamo questi dati

Come possiamo quindi risolvere il problema della formattazione? Usando la chiamata di funzioni possiamo assicurarci di ricevere dati strutturati. Con la chiamata di funzioni, l'LLM non chiama né esegue effettivamente alcuna funzione. Creiamo invece una struttura che l'LLM deve seguire nelle sue risposte. Usiamo poi queste risposte strutturate per sapere quale funzione eseguire nelle nostre applicazioni.

![flusso delle funzioni](../../../translated_images/it/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Possiamo quindi prendere ciò che viene restituito dalla funzione e inviarlo all'LLM. L'LLM risponderà usando il linguaggio naturale per soddisfare la richiesta dell'utente.

## Casi d'uso della chiamata di funzioni

La chiamata di funzioni può migliorare la tua applicazione in molti modi, ad esempio:

- **Chiamare strumenti esterni**. I chatbot sono ottimi per rispondere alle domande degli utenti. Con la chiamata di funzioni, possono usare i messaggi degli utenti per svolgere determinate attività. Ad esempio, uno studente può chiedere al chatbot: «Invia un'e-mail al mio insegnante per dirgli che ho bisogno di più aiuto con questa materia». Questo può attivare una chiamata di funzione per `send_email(to: string, body: string)`

- **Creare query API o di database**. Gli utenti possono trovare informazioni usando il linguaggio naturale, che viene convertito in una query formattata o in una richiesta API. Ad esempio, un insegnante potrebbe chiedere: «Quali studenti hanno completato l'ultimo compito?» e attivare una funzione chiamata `get_completed(student_name: string, assignment: int, current_status: string)`

- **Creare dati strutturati**. Gli utenti possono fornire un blocco di testo o un CSV e usare l'LLM per estrarne le informazioni importanti. Ad esempio, uno studente può convertire un articolo di Wikipedia sugli accordi di pace in schede didattiche generate dall'IA. È possibile farlo usando una funzione chiamata `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Creare la prima chiamata di funzione

Il processo di creazione di una chiamata di funzione prevede 3 passaggi principali:

1. **Chiamare** l'API Responses con un elenco delle proprie funzioni (strumenti) e un messaggio dell'utente.
2. **Leggere** la risposta del modello per eseguire un'azione, ovvero una funzione o una chiamata API.
3. **Effettuare** un'altra chiamata all'API Responses con la risposta della funzione, per usare quelle informazioni e creare una risposta per l'utente.

![Flusso dell'LLM](../../../translated_images/it/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Passaggio 1 - creazione dei messaggi

Il primo passaggio consiste nel creare un messaggio dell'utente. Puoi assegnargli un valore dinamicamente, prendendolo da un campo di testo, oppure specificare qui un valore. Se è la prima volta che usi l'API Responses, dobbiamo definire il `role` e il `content` del messaggio.

Il `role` può essere `system` (per creare regole), `assistant` (per il modello) oppure `user` (per l'utente finale). Per la chiamata di funzioni, lo imposteremo come `user` e come domanda di esempio.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Assegnando ruoli diversi, si chiarisce all'LLM se sta parlando il sistema o l'utente. Questo aiuta a costruire una cronologia della conversazione su cui l'LLM può basarsi.

### Passaggio 2 - creazione delle funzioni

Successivamente, definiremo una funzione e i relativi parametri. Qui useremo una sola funzione, chiamata `search_courses` ma puoi crearne più di una.

> **Importante** : le funzioni sono incluse nel messaggio di sistema inviato all'LLM e rientrano nel numero di token disponibili.

Di seguito, creiamo le funzioni come array di elementi. Ogni elemento è uno strumento nel formato flat dell'API Responses, con le proprietà `type`, `name`, `description` e `parameters`:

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

Descriviamo più nel dettaglio ogni istanza di funzione:

- `name` - Il nome della funzione che vogliamo venga chiamata.
- `description` - Descrive il funzionamento della funzione. È importante essere specifici e chiari.
- `parameters` - Un elenco di valori e formati che vuoi che il modello produca nella risposta. L'array dei parametri contiene elementi con le seguenti proprietà:
  1.  `type` - Il tipo di dati in cui verranno memorizzati i valori delle proprietà.
  1.  `properties` - Elenco dei valori specifici che il modello userà nella risposta
      1. `name` - La chiave è il nome della proprietà che il modello userà nella risposta formattata, ad esempio `product`.
      1. `type` - Il tipo di dati di questa proprietà, ad esempio `string`.
      1. `description` - Descrizione della proprietà specifica.

È disponibile anche una proprietà facoltativa `required` - proprietà obbligatoria per completare la chiamata di funzione.

### Passaggio 3 - esecuzione della chiamata di funzione

Dopo aver definito una funzione, dobbiamo includerla nella chiamata all'API Responses. Lo facciamo aggiungendo `tools` alla richiesta. In questo caso `tools=functions`.

È inoltre possibile impostare `tool_choice` su `auto`. In questo modo lasciamo decidere all'LLM quale funzione chiamare in base al messaggio dell'utente, invece di scegliere noi.

Di seguito trovi il codice con cui chiamiamo `client.responses.create`, nota come impostiamo `tools=functions` e `tool_choice="auto"` lasciando così all'LLM la scelta di quando chiamare le funzioni che gli forniamo:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

La risposta ricevuta ora include un elemento `function_call` in `response.output` simile al seguente:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Qui possiamo vedere come è stata chiamata la funzione `search_courses` e con quali argomenti, come indicato nella proprietà `arguments` nella risposta JSON.

L'LLM è riuscito a individuare i dati corrispondenti agli argomenti della funzione estraendoli dal valore fornito al parametro `input` nella chiamata all'API Responses. Di seguito ricordiamo il valore `messages` :

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Come puoi vedere, `student`, `Azure` e `beginner` sono stati estratti da `messages` e impostati come input della funzione. Usare le funzioni in questo modo è un ottimo metodo per estrarre informazioni da un prompt, ma anche per fornire una struttura all'LLM e disporre di funzionalità riutilizzabili.

Ora vediamo come usare questa funzionalità nella nostra applicazione.

## Integrare le chiamate di funzione in un'applicazione

Dopo aver verificato la risposta formattata dell'LLM, possiamo integrarla in un'applicazione.

### Gestire il flusso

Per integrare questa funzionalità nella nostra applicazione, seguiamo questi passaggi:

1. Per prima cosa, effettuiamo la chiamata ai servizi OpenAI ed estraiamo dalla risposta gli elementi delle chiamate di funzione `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Ora definiamo la funzione che chiamerà l'API Microsoft Learn per ottenere un elenco di corsi:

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

   Nota che ora creiamo una vera funzione Python, corrispondente ai nomi delle funzioni introdotti nella variabile `functions` . Effettuiamo anche vere chiamate API esterne per recuperare i dati necessari. In questo caso, interroghiamo l'API Microsoft Learn per cercare moduli di formazione.

Bene, abbiamo creato le variabili `functions` e una funzione Python corrispondente. Come diciamo all'LLM di collegare le due cose, così da chiamare la nostra funzione Python?

1. Per verificare se dobbiamo chiamare una funzione Python, dobbiamo esaminare la risposta dell'LLM e controllare se contiene un elemento `function_call` e chiamare la funzione indicata. Ecco come eseguire il controllo menzionato:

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

   Queste tre righe estraggono il nome della funzione e gli argomenti, quindi effettuano la chiamata:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Di seguito è riportato l'output generato eseguendo il nostro codice:

   **Output**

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

1. Ora invieremo il messaggio aggiornato, `messages` all'LLM per ricevere una risposta in linguaggio naturale anziché una risposta formattata come JSON dell'API.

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

   **Output**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## Compito

Per continuare il tuo percorso di apprendimento sull’uso delle chiamate di funzione di Azure OpenAI, puoi realizzare:

- Altri parametri della funzione che potrebbero aiutare chi apprende a trovare altri corsi.
- Crea un’altra chiamata di funzione che raccolga più informazioni da chi apprende, come la sua lingua madre
- Crea una gestione degli errori nel caso in cui la chiamata alla funzione e/o la chiamata API non restituiscano corsi adeguati

Suggerimento: segui la [documentazione di riferimento di Learn API](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) per vedere come e dove sono disponibili questi dati.

## Ottimo lavoro! Continua il percorso

Dopo aver completato questa lezione, dai un’occhiata alla nostra [raccolta di risorse didattiche sull’IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) per continuare ad approfondire le tue conoscenze sull’IA generativa!

Vai alla lezione 12, in cui vedremo come [progettare l’esperienza utente per le applicazioni di IA](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->