# Integrazione con la chiamata di funzione

[![Integrazione con la chiamata di funzione](../../../translated_images/it/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

Nelle lezioni precedenti hai imparato parecchie cose. Tuttavia, possiamo migliorare ulteriormente. Alcuni aspetti che possiamo affrontare riguardano come ottenere un formato di risposta più coerente, per semplificare l'utilizzo della risposta nelle fasi successive. Inoltre, potremmo voler aggiungere dati provenienti da altre fonti per arricchire ulteriormente la nostra applicazione.

Questo capitolo si propone di affrontare i problemi menzionati sopra.

## Introduzione

In questa lezione tratteremo:

- Spiegare cos'è la chiamata di funzione e i suoi casi d'uso.
- Creare una chiamata di funzione usando Azure OpenAI.
- Come integrare una chiamata di funzione in un'applicazione.

## Obiettivi di apprendimento

Al termine di questa lezione, sarai in grado di:

- Spiegare lo scopo dell'utilizzo della chiamata di funzione.
- Configurare la chiamata di funzione usando il servizio Azure OpenAI.
- Progettare chiamate di funzione efficaci per il caso d'uso della tua applicazione.

## Scenario: migliorare il nostro chatbot con le funzioni

In questa lezione vogliamo sviluppare una funzionalità per la nostra startup nel settore dell'istruzione, che consenta agli utenti di usare un chatbot per trovare corsi tecnici. Consiglieremo corsi adatti al loro livello di competenza, al ruolo attuale e alle tecnologie di loro interesse.

Per completare questo scenario, useremo una combinazione di:

- `Azure OpenAI` per creare un'esperienza di chat per l'utente.
- `Microsoft Learn Catalog API` per aiutare gli utenti a trovare corsi in base alla loro richiesta.
- `Function Calling` per acquisire la query dell'utente e inviarla a una funzione che effettui la richiesta API.

Per iniziare, vediamo perché vorremmo usare la chiamata di funzione:

## Perché usare la chiamata di funzione

Prima della chiamata di funzione, le risposte di un LLM erano prive di struttura e incoerenti. Gli sviluppatori dovevano scrivere codice di convalida complesso per assicurarsi di poter gestire ogni variante di una risposta. Gli utenti non potevano ottenere risposte a domande come «Qual è il meteo attuale a Stoccolma?». Questo perché i modelli erano limitati ai dati disponibili al momento dell'addestramento.

La chiamata di funzione è una funzionalità del servizio Azure OpenAI che permette di superare le seguenti limitazioni:

- **Formato di risposta coerente**. Se possiamo controllare meglio il formato della risposta, possiamo integrarla più facilmente nei sistemi a valle.
- **Dati esterni**. Possibilità di usare dati provenienti da altre fonti dell'applicazione nel contesto di una chat.

## Illustrare il problema con uno scenario

> Ti consigliamo di usare il [notebook incluso](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) se vuoi eseguire lo scenario seguente. Puoi anche semplicemente seguire la spiegazione: vogliamo illustrare un problema che le funzioni possono aiutare a risolvere.

Vediamo l'esempio che illustra il problema del formato delle risposte:

Supponiamo di voler creare un database con i dati degli studenti, così da poter suggerire loro il corso giusto. Di seguito abbiamo due descrizioni di studenti molto simili per i dati che contengono.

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

   Di seguito è riportato del codice Python per configurare la connessione ad Azure OpenAI. Poiché usiamo l'endpoint v1, dobbiamo impostare solo `api_key` e `base_url` (non è richiesto `api_version`).

1. Crea due descrizioni di studenti usando le variabili `student_1_description` e `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Vogliamo inviare le descrizioni degli studenti riportate sopra a un LLM per analizzare i dati. Questi dati potranno poi essere usati nella nostra applicazione e inviati a un'API o archiviati in un database.

1. Creiamo due prompt identici in cui indichiamo al LLM quali informazioni ci interessano:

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

   I prompt riportati sopra indicano al LLM di estrarre le informazioni e restituire la risposta in formato JSON.

1. Dopo aver configurato i prompt e la connessione ad Azure OpenAI, invieremo i prompt al LLM usando `client.responses.create`. Memorizziamo il prompt nella variabile `input` e assegniamo il ruolo `user`. In questo modo simuliamo un messaggio scritto da un utente in una chatbot.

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

Ora possiamo inviare entrambe le richieste al LLM ed esaminare la risposta ricevuta, individuandola in questo modo `openai_response1.output_text`.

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

   Anche se i prompt sono uguali e le descrizioni sono simili, vediamo che i valori della proprietà `Grades` hanno formati diversi: per esempio, a volte possiamo ottenere il formato `3.7` oppure `3.7 GPA`.

   Questo risultato si verifica perché il LLM riceve dati non strutturati sotto forma di prompt scritto e restituisce a sua volta dati non strutturati. Abbiamo bisogno di un formato strutturato, così da sapere cosa aspettarci quando archiviamo o usiamo questi dati

Come possiamo quindi risolvere il problema della formattazione? Usando la chiamata di funzione, possiamo assicurarci di ricevere dati strutturati. Quando si usa la chiamata di funzione, il LLM non richiama né esegue effettivamente alcuna funzione. Creiamo invece una struttura che il LLM deve seguire nelle sue risposte. Usiamo poi queste risposte strutturate per sapere quale funzione eseguire nelle nostre applicazioni.

![flusso delle funzioni](../../../translated_images/it/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Possiamo quindi prendere ciò che viene restituito dalla funzione e inviarlo al LLM. Il LLM risponderà usando il linguaggio naturale per rispondere alla query dell'utente.

## Casi d'uso delle chiamate di funzione

Esistono molti casi d'uso in cui le chiamate di funzione possono migliorare la tua app, ad esempio:

- **Chiamare strumenti esterni**. I chatbot sono ottimi per rispondere alle domande degli utenti. Grazie alla chiamata di funzione, i chatbot possono usare i messaggi degli utenti per completare determinate attività. Per esempio, uno studente può chiedere al chatbot: «Invia un'email al mio insegnante per dirgli che ho bisogno di ulteriore aiuto con questa materia». Questo può generare una chiamata di funzione a `send_email(to: string, body: string)`

- **Creare query API o di database**. Gli utenti possono trovare informazioni usando il linguaggio naturale, che viene convertito in una query formattata o in una richiesta API. Per esempio, un insegnante può chiedere: «Chi sono gli studenti che hanno completato l'ultimo compito?», generando una chiamata alla funzione denominata `get_completed(student_name: string, assignment: int, current_status: string)`

- **Creare dati strutturati**. Gli utenti possono prendere un blocco di testo o un CSV e usare il LLM per estrarne le informazioni importanti. Per esempio, uno studente può convertire un articolo di Wikipedia sugli accordi di pace in schede didattiche create con l'IA. Questo può essere fatto usando una funzione denominata `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Creare la prima chiamata di funzione

Il processo di creazione di una chiamata di funzione comprende 3 passaggi principali:

1. **Chiamare** l'API Responses con un elenco delle proprie funzioni (strumenti) e un messaggio dell'utente.
2. **Leggere** la risposta del modello per eseguire un'azione, ad esempio eseguire una funzione o una chiamata API.
3. **Effettuare** un'altra chiamata all'API Responses con la risposta della funzione, per usare queste informazioni e creare una risposta per l'utente.

![Flusso del LLM](../../../translated_images/it/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Passaggio 1 - creazione dei messaggi

Il primo passaggio consiste nel creare un messaggio dell'utente. Puoi assegnarlo dinamicamente prendendo il valore da un input di testo oppure puoi assegnargli un valore qui. Se è la prima volta che lavori con l'API Responses, dobbiamo definire `role` e `content` del messaggio.

`role` può essere `system` (per creare regole), `assistant` (il modello) oppure `user` (l'utente finale). Per la chiamata di funzione, lo assegneremo a `user` e useremo una domanda di esempio.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Assegnare ruoli diversi chiarisce al LLM se a parlare è il sistema o l'utente e aiuta a creare una cronologia della conversazione su cui il LLM può basarsi.

### Passaggio 2 - creazione delle funzioni

Successivamente, definiremo una funzione e i parametri di tale funzione. Qui useremo una sola funzione, denominata `search_courses`, ma puoi crearne più di una.

> **Importante** : Le funzioni sono incluse nel messaggio di sistema inviato al LLM e concorrono al numero di token disponibili.

Di seguito creiamo le funzioni come array di elementi. Ogni elemento è uno strumento nel formato flat dell'API Responses, con le proprietà `type`, `name`, `description` e `parameters`:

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

Di seguito descriviamo più nel dettaglio ogni istanza della funzione:

- `name` - Il nome della funzione che vogliamo venga chiamata.
- `description` - Descrizione del funzionamento della funzione. È importante essere specifici e chiari.
- `parameters` - Elenco dei valori e del formato che vogliamo che il modello produca nella sua risposta. L'array dei parametri è composto da elementi con le seguenti proprietà:
  1.  `type` - Il tipo di dati in cui saranno memorizzate le proprietà.
  1.  `properties` - Elenco dei valori specifici che il modello userà nella sua risposta
      1. `name` - La chiave è il nome della proprietà che il modello userà nella risposta formattata, ad esempio `product`.
      1. `type` - Il tipo di dati di questa proprietà, ad esempio `string`.
      1. `description` - Descrizione della proprietà specifica.

Esiste anche una proprietà facoltativa `required`, che indica le proprietà obbligatorie per completare la chiamata di funzione.

### Passaggio 3 - effettuare la chiamata di funzione

Dopo aver definito una funzione, dobbiamo includerla nella chiamata all'API Responses. Lo facciamo aggiungendo `tools` alla richiesta. In questo caso `tools=functions`.

È inoltre possibile impostare `tool_choice` su `auto`. In questo modo lasciamo che sia il LLM a decidere quale funzione chiamare in base al messaggio dell'utente, invece di assegnarla noi.

Di seguito è riportato del codice che chiama `client.responses.create`. Nota come impostiamo `tools=functions` e `tool_choice="auto"`, lasciando così al LLM la scelta di quando chiamare le funzioni che gli forniamo:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

La risposta ricevuta ora include un elemento `function_call` in `response.output`, simile al seguente:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Qui possiamo vedere che è stata chiamata la funzione `search_courses` e con quali argomenti, elencati nella proprietà `arguments` della risposta JSON.

La conclusione è che il LLM è riuscito a trovare i dati da assegnare agli argomenti della funzione mentre li estraeva dal valore fornito al parametro `input` nella chiamata all'API Responses. Di seguito ricordiamo il valore di `messages`:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Come puoi vedere, `student`, `Azure` e `beginner` sono stati estratti da `messages` e impostati come input della funzione. Usare le funzioni in questo modo è un ottimo metodo per estrarre informazioni da un prompt, ma anche per fornire una struttura al LLM e disporre di funzionalità riutilizzabili.

Ora dobbiamo vedere come usare tutto questo nella nostra app.

## Integrare le chiamate di funzione in un'applicazione

Dopo aver testato la risposta formattata del LLM, possiamo integrarla in un'applicazione.

### Gestire il flusso

Per integrare tutto questo nella nostra applicazione, seguiamo questi passaggi:

1. Per prima cosa, effettuiamo la chiamata ai servizi OpenAI ed estraiamo gli elementi della chiamata di funzione dalla risposta `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Ora definiremo la funzione che chiamerà l'API Microsoft Learn per ottenere un elenco di corsi:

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

   Nota come ora creiamo una vera funzione Python che corrisponde ai nomi delle funzioni introdotti nella variabile `functions`. Effettuiamo anche vere chiamate API esterne per recuperare i dati necessari. In questo caso, interroghiamo l'API Microsoft Learn per cercare moduli di formazione.

Bene, abbiamo creato le variabili `functions` e una funzione Python corrispondente. Come diciamo al LLM di associare le due cose, in modo che venga chiamata la nostra funzione Python?

1. Per verificare se è necessario chiamare una funzione Python, dobbiamo esaminare la risposta del LLM e controllare se contiene un elemento `function_call`; in tal caso, chiamiamo la funzione indicata. Ecco come effettuare il controllo:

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

   Queste tre righe ci consentono di estrarre il nome della funzione e gli argomenti, quindi di effettuare la chiamata:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Di seguito è riportato l'output ottenuto eseguendo il codice:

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

1. Ora invieremo il messaggio aggiornato, `messages`, al LLM per ricevere una risposta in linguaggio naturale invece di una risposta formattata come JSON dell'API.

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

Per proseguire il tuo apprendimento delle chiamate di funzione di Azure OpenAI, puoi realizzare:

- Altri parametri della funzione che potrebbero aiutare gli studenti a trovare altri corsi.
- Creare un'altra chiamata di funzione che acquisisca più informazioni dallo studente, come la sua lingua madre
- Creare una gestione degli errori nel caso in cui la chiamata di funzione e/o la chiamata API non restituisca corsi adatti

Suggerimento: consulta la pagina della [documentazione di riferimento dell'API Learn](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) per vedere come e dove sono disponibili questi dati.

## Ottimo lavoro! Continua il tuo percorso

Dopo aver completato questa lezione, dai un'occhiata alla nostra [raccolta di risorse di apprendimento sull'IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) per approfondire le tue conoscenze sull'IA generativa!

Passa alla lezione 12, in cui vedremo come [progettare l'esperienza utente per le applicazioni di IA](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->