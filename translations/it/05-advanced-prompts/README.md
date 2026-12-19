# Creazione di prompt avanzati

[![Creazione di prompt avanzati](../../../translated_images/it/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Ripassiamo alcuni concetti appresi nel capitolo precedente:

> L’ingegneria _dei prompt_ è il processo attraverso il quale **guidiamo il modello verso risposte più pertinenti** fornendo istruzioni o contesto più utili.

La scrittura dei prompt prevede anche due fasi: la costruzione del prompt, fornendo il contesto pertinente, e _l’ottimizzazione_, ovvero il modo per migliorare gradualmente il prompt.

A questo punto abbiamo una conoscenza di base della scrittura dei prompt, ma dobbiamo approfondire l’argomento. In questo capitolo passerai dalla sperimentazione di vari prompt alla comprensione del motivo per cui un prompt è migliore di un altro. Imparerai a costruire prompt seguendo alcune tecniche di base applicabili a qualsiasi LLM.

## Introduzione

In questo capitolo tratteremo i seguenti argomenti:

- Ampliare le conoscenze sull’ingegneria dei prompt applicando tecniche diverse ai prompt.
- Configurare i prompt per variare l’output.

## Obiettivi di apprendimento

Al termine di questa lezione sarai in grado di:

- Applicare tecniche di ingegneria dei prompt che migliorano i risultati dei prompt.
- Creare prompt che producano risultati variabili o deterministici.

## Ingegneria dei prompt

L’ingegneria dei prompt è il processo di creazione di prompt che producono il risultato desiderato. Non consiste soltanto nello scrivere un testo da usare come prompt. Non è una disciplina ingegneristica, ma piuttosto un insieme di tecniche che puoi applicare per ottenere il risultato desiderato.

### Un esempio di prompt

Prendiamo un prompt di base come questo:

> Genera 10 domande di geografia.

In questo prompt stai applicando, in realtà, diverse tecniche di prompting.

Analizziamolo nel dettaglio.

- **Contesto**, specifichi che l’argomento deve essere la «geografia».
- **Limitazione dell’output**, non vuoi più di 10 domande.

### Limiti dei prompt semplici

Potresti ottenere o meno il risultato desiderato. Otterrai le domande, ma la geografia è un argomento vasto e potresti non ottenere ciò che vuoi per i seguenti motivi:

- **Argomento vasto**, non sai se riguarderanno paesi, capitali, fiumi e così via.
- **Formato**, e se volessi che le domande fossero formattate in un modo specifico?

Come puoi vedere, c’è molto da considerare quando si creano prompt.

Finora abbiamo visto un semplice esempio di prompt, ma l’IA generativa può fare molto di più per aiutare persone che ricoprono ruoli diversi e lavorano in settori differenti. Vediamo ora alcune tecniche di base.

### Tecniche di prompting

Per prima cosa, dobbiamo capire che il prompting è una _proprietà emergente_ di un LLM: non è una funzionalità integrata nel modello, ma qualcosa che scopriamo man mano che lo usiamo.

Esistono alcune tecniche di base che possiamo usare per creare prompt per un LLM. Vediamole.

- **Prompting zero-shot**, è la forma più semplice di prompting. Consiste in un singolo prompt che richiede una risposta all’LLM basandosi esclusivamente sui dati di addestramento.
- **Prompting few-shot**, questo tipo di prompting guida l’LLM fornendo uno o più esempi a cui fare riferimento per generare la risposta.
- **Catena di pensiero**, questo tipo di prompting indica all’LLM come scomporre un problema in passaggi.
- **Conoscenza generata**, per migliorare la risposta a un prompt, puoi aggiungere al prompt fatti o conoscenze generati.
- **Dal semplice al complesso**, come la catena di pensiero, questa tecnica consiste nello scomporre un problema in una serie di passaggi e poi chiedere di eseguirli in ordine.
- **Auto-revisione**, questa tecnica consiste nel chiedere all’LLM di valutare il proprio output e poi di migliorarlo.
- **Prompting maieutico**. L’obiettivo è assicurarsi che la risposta dell’LLM sia corretta chiedendogli di spiegare le diverse parti della risposta. È una forma di auto-revisione.

### Prompting zero-shot

Questo stile di prompting è molto semplice e consiste in un unico prompt. Probabilmente è la tecnica che stai usando mentre inizi a imparare a conoscere gli LLM. Ecco un esempio:

- Prompt: «Che cos’è l’algebra?»
- Risposta: «L’algebra è un ramo della matematica che studia i simboli matematici e le regole per manipolarli.»

### Prompting few-shot

Questo stile di prompting aiuta il modello fornendo alcuni esempi insieme alla richiesta. Consiste in un unico prompt con dati aggiuntivi specifici per l’attività. Ecco un esempio:

- Prompt: «Scrivi una poesia nello stile di Shakespeare. Ecco alcuni esempi di sonetti shakespeariani:
  Sonetto 18: «Dovrei paragonarti a un giorno d’estate? Tu sei più amabile e più mite...»
  Sonetto 116: «Non mi sia d’ostacolo al matrimonio di anime sincere alcun impedimento. Amore non è amore se muta quando trova un mutamento...»
  Sonetto 132: «Amo i tuoi occhi, e loro, impietositi da me, sapendo che il tuo cuore mi tormenta con disprezzo,...»
  Ora scrivi un sonetto sulla bellezza della luna.»
- Risposta: «Nel cielo brilla dolcemente la luna, in una luce argentea che diffonde la sua gentile grazia,...»

Gli esempi forniscono all’LLM il contesto, il formato o lo stile dell’output desiderato. Aiutano il modello a comprendere l’attività specifica e a generare risposte più accurate e pertinenti.

### Catena di pensiero

La catena di pensiero è una tecnica molto interessante perché guida l’LLM attraverso una serie di passaggi. L’idea è istruire l’LLM in modo che capisca come fare qualcosa. Considera il seguente esempio, con e senza la catena di pensiero:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

L’LLM risponde 5, che è errato. La risposta corretta è 1 mela, in base al calcolo (5 -3 -2 + 1 = 1).

Come possiamo insegnare all’LLM a farlo correttamente?

Proviamo con la catena di pensiero. Applicarla significa:

1. Fornire all’LLM un esempio simile.
1. Mostrare il calcolo e come eseguirlo correttamente.
1. Fornire il prompt originale.

Ecco come:

- Prompt: «Lisa ha 7 mele, ne butta 1, ne dà 4 a Bart e Bart gliene restituisce una:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice ha 5 mele, ne butta 3, ne dà 2 a Bob e Bob gliene restituisce una. Quante mele ha Alice?»
  Risposta: 1

Nota che scriviamo prompt molto più lunghi, con un altro esempio, un calcolo e poi il prompt originale, e arriviamo alla risposta corretta: 1.

Come puoi vedere, la catena di pensiero è una tecnica molto potente.

### Conoscenza generata

Spesso, quando vuoi costruire un prompt, vuoi farlo usando i dati della tua azienda. Una parte del prompt deve provenire dall’azienda, mentre l’altra deve contenere il prompt vero e proprio a cui sei interessato.

Ad esempio, se lavori nel settore assicurativo, il prompt potrebbe essere simile a questo:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Qui sopra puoi vedere come il prompt viene costruito usando un modello. Nel modello ci sono diverse variabili, indicate da `{{variable}}`, che saranno sostituite con valori effettivi provenienti da un’API aziendale.

Ecco un esempio di come potrebbe apparire il prompt una volta sostituite le variabili con contenuti provenienti dalla tua azienda:

```text
Insurance company: ACME Insurance
Insurance products (cost per month):
- Car, cheap, 500 USD
- Car, expensive, 1100 USD
- Home, cheap, 600 USD
- Home, expensive, 1200 USD
- Life, cheap, 100 USD

Please suggest an insurance given the following budget and requirements:
Budget: $1000
Requirements: Car, Home, and Life insurance
```

Eseguendo questo prompt con un LLM si otterrà una risposta come questa:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Come puoi vedere, suggerisce anche l’assicurazione sulla vita, cosa che non dovrebbe fare. Questo risultato indica che dobbiamo ottimizzare il prompt rendendolo più chiaro su ciò che è consentito. Dopo alcune _prove ed errori_, arriviamo al seguente prompt:

```text
Insurance company: ACME Insurance
Insurance products (cost per month):
- type: Car, cheap, cost: 500 USD
- type: Car, expensive, cost: 1100 USD
- type: Home, cheap, cost: 600 USD
- type: Home, expensive, cost: 1200 USD
- type: Life, cheap, cost: 100 USD

Please suggest an insurance given the following budget and requirements:
Budget: $1000 restrict choice to types: Car, Home
```

Nota che l’aggiunta di _tipo_ e _costo_ e l’uso della parola chiave _limita_ aiutano l’LLM a capire ciò che vogliamo.

Ora otteniamo la seguente risposta:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Lo scopo di questo esempio era mostrare che, anche se usiamo una tecnica di base come la _conoscenza generata_, nella maggior parte dei casi dobbiamo comunque ottimizzare il prompt per ottenere il risultato desiderato.

### Dal semplice al complesso

L’idea alla base del prompting dal semplice al complesso è scomporre un problema più grande in sottoproblemi. In questo modo aiuti a guidare l’LLM su come «risolvere» il problema più grande. Un buon esempio potrebbe riguardare la data science: puoi chiedere all’LLM di suddividere un problema nel modo seguente:

> Prompt: Come si fa data science in 5 passaggi?

L’assistente IA risponde:

1. Raccogliere i dati
1. Pulire i dati
1. Analizzare i dati
1. Rappresentare i dati graficamente
1. Presentare i dati

### Auto-revisione e valutazione dei risultati

Con le IA generative e gli LLM non puoi fidarti dell’output: devi verificarlo. Dopotutto, l’LLM si limita a presentarti ciò che è più probabile che venga detto, non ciò che è corretto. Perciò è una buona idea chiedere all’LLM di valutare sé stesso: questo ci porta alla tecnica dell’auto-revisione.

Il processo consiste nel seguire questi passaggi:

1. Prompt iniziale che chiede all’LLM di risolvere un problema
1. L’LLM risponde
1. Valuti la risposta e chiedi all’IA di migliorarla
1. L’LLM risponde di nuovo, questa volta tenendo conto della valutazione e proponendo le soluzioni individuate

Puoi ripetere questo processo tutte le volte che vuoi.

Ecco un esempio che usa questa tecnica:

> Prompt: «Crea una Web API Python con le route products e customers»

Risposta dell’IA:

```python
import flask
app = Flask(__name__)

@app.route('/products')
def products():
    return 'Products'

@app.route('/customers')
def customers():
    return 'Customers'
```

> Prompt: suggerisci 3 miglioramenti per il codice qui sopra

Risposta dell’IA:

```text
Sure, here are three suggestions to improve the code:

Import the correct module: The first line should import Flask instead of flask. The correct import statement should be from flask import Flask.

Add a main function: Add a if __name__ == '__main__': block to the end of the file to run the application when the file is executed.

Use f-strings: Use f-strings to format the return statements in the route functions. For example, return 'Products' can be changed to return f'This is the {request.path} page'.
```

```python
from flask import Flask, request

app = Flask(__name__)

@app.route('/products')
def products():
    return f'This is the {request.path} page'

@app.route('/customers')
def customers():
    return f'This is the {request.path} page'

if __name__ == '__main__':
    app.run()
```

Come puoi vedere, la risposta dell’IA qui sopra migliora il codice suggerito inizialmente grazie alla valutazione della prima risposta.

### Prompting maieutico

Il prompting maieutico è una tecnica simile all’auto-revisione, ma consiste soprattutto nel chiedere all’LLM di spiegarsi. L’obiettivo è ridurre le incongruenze nell’output dell’LLM, così da assicurarsi che arrivi alla risposta corretta. Il flusso di lavoro da seguire è:

1. Chiedi all’LLM di rispondere a una domanda
1. Per ogni parte della risposta, chiedi all’LLM di spiegarla più approfonditamente.
1. Se ci sono incongruenze, scarta le parti incoerenti.

Ripeti i passaggi 2 e 3 finché non avrai esaminato tutte le parti e non sarai soddisfatto della risposta.

Ecco un esempio di prompt:

> prompt: Come posso creare un piano di crisi in 5 passaggi per mitigare una pandemia?
> Risposta dell’LLM:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Sono stati individuati 5 passaggi, ma possiamo stabilire se sono corretti? Chiediamo all’LLM di spiegare ogni passaggio:

> prompt: Spiega più dettagliatamente il primo passaggio: quali sono i rischi di una pandemia?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

A questo punto vogliamo assicurarci che l’LLM sia corretto, quindi gli chiediamo di spiegare più dettagliatamente il primo rischio e speriamo che la spiegazione sia coerente con la risposta precedente:

> prompt: In una pandemia, qual è il rischio più grande e perché?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Quali sono i due rischi più grandi durante una pandemia?

```text
The two biggest risks are loss of life and loss of business.
```

A questo punto l’LLM è coerente e indica «la vita» e «le attività economiche» come i due rischi principali. Possiamo ora passare al passaggio successivo con una discreta fiducia. Tuttavia, non dobbiamo fidarci ciecamente dell’LLM: dobbiamo sempre verificare l’output.

## Varia il tuo output

Gli LLM sono per natura non deterministici: otterrai risultati diversi ogni volta che esegui lo stesso prompt. Prova, ad esempio, il seguente prompt:

> «Genera codice per una Web API Python»

```python
# Import necessary modules
import flask
from flask import request, jsonify

# Create a Flask app
app = flask.Flask(__name__)

# Create a route for the API
@app.route('/api', methods=['GET'])
def api():
    # Get the data from the request
    data = request.args

    # Process the data
    result = process_data(data)

    # Return the result as JSON
    return jsonify(result)

# Function to process the data
def process_data(data):
    # Do something with the data
    result = data + 1

    # Return the result
    return result

# Run the app
if __name__ == '__main__':
    app.run()

```

Eseguendo di nuovo lo stesso prompt si ottiene una risposta leggermente diversa:

```python
#import necessary packages
import flask
from flask import request, jsonify

#create the Flask application
app = flask.Flask(__name__)
app.config["DEBUG"] = True

#create a list of books
books = [
    {'id': 0,
     'title': 'A Fire Upon the Deep',
     'author': 'Vernor Vinge',
     'first_sentence': 'The coldsleep itself was dreamless.',
     'year_published': '1992'},
    {'id': 1,
     'title': 'The Ones Who Walk Away From Omelas',
     'author': 'Ursula K. Le Guin',
     'first_sentence': 'With a clamor of bells that set the swallows soaring, the Festival of Summer came to the city Omelas, bright-towered by the sea.',
     'published': '1973'},
    {'id': 2,
     'title': 'Dhalgren',
     'author': 'Samuel R. Delany',
     'first_sentence': 'to wound the autumnal city.',
     'published': '1975'}
]

#create an endpoint for the API
@app.route('/', methods=['GET'])
def home():
    return '''<h1>Books API</h1>
<p>A prototype API for retrieving books.</p>'''

#create an endpoint to return all books
@app.route('/api/v1/resources/books/all', methods=['GET'])
def api_all():
    return jsonify(books)

#create an endpoint to return a single book
@app.route('/api/v1/resources/books', methods=['GET'])
def api_id():
    #check if an ID was provided as part of the URL
    #if ID is provided, assign it to a variable
    #if no ID is provided, display an error
    if 'id' in request.args:
        id = int(request.args['id'])
    else:
        return "Error: No id field provided. Please specify an id."

    #create an empty list for our results
    results = []

    #loop through the data and match results that fit the requested ID
    #IDs are unique, but other fields might return many results
    for book in books:
        if book['id'] == id:
            results.append(book)

    #use the jsonify function from Flask to convert our list of
    #Python dictionaries to the JSON format
    return jsonify(results)

app.run()
```

> Quindi, l’output variabile è un problema?

Dipende da ciò che vuoi fare. Se desideri una risposta specifica, è un problema. Se invece ti va bene un output variabile, come «Genera 3 domande qualsiasi di geografia», non è un problema.

### Usare la temperatura per variare l’output

Bene, abbiamo deciso di limitare l’output per renderlo più prevedibile, cioè più deterministico. Come possiamo fare?

La temperatura è un valore compreso tra 0 e 1, dove 0 è il valore più deterministico e 1 quello più variabile. Il valore predefinito è 0,7. Vediamo cosa succede eseguendo due volte lo stesso prompt con la temperatura impostata su 0,1:

> «Genera codice per una Web API Python»

```python
#import necessary libraries
import flask
from flask import request, jsonify

#create an instance of the Flask class
app = flask.Flask(__name__)

#create an endpoint for the API
@app.route('/api/v1/endpoint', methods=['GET'])
def api_endpoint():
    #get the request data
    data = request.get_json()

    #process the data
    result = process_data(data)

    #return the result
    return jsonify(result)

#function to process the data
def process_data(data):
    #process the data
    result = {'result': 'success'}

    #return the result
    return result

#run the Flask app
if __name__ == '__main__':
    app.run()

```

Eseguendo nuovamente il prompt otteniamo questo risultato:

```python
#import necessary libraries
import flask
from flask import request, jsonify

#create a Flask app
app = flask.Flask(__name__)

#create a route for the API
@app.route('/api', methods=['GET'])
def api_call():
    #get the data from the request
    data = request.get_json()

    #process the data
    result = process_data(data)

    #return the result
    return jsonify(result)

#define the process_data function
def process_data(data):
    #do something with the data
    result = data + 1

    #return the result
    return result

#run the app
if __name__ == '__main__':
    app.run()

```

Tra questi due output c’è solo una piccola differenza. Questa volta facciamo il contrario e impostiamo la temperatura su 0,9:

```python
# Import necessary libraries
import flask
from flask import request, jsonify

# Create a Flask app
app = flask.Flask(__name__)

# Create a route for the API
@app.route('/api', methods=['GET'])
def api_call():
    # Get the data from the request
    data = request.args

    # Process the data
    result = process_data(data)

    # Return the result
    return jsonify(result)

# Function to process the data
def process_data(data):
    # Do something with the data
    result = data + 1

    # Return the result
    return result

# Run the app
if __name__ == '__main__':
    app.run()

```

e il secondo tentativo con 0,9 come valore della temperatura:

```python
import flask
from flask import request, jsonify

# create the Flask app
app = flask.Flask(__name__)
app.config['DEBUG'] = True

# create some test data
books = [
    {'id': 0, 'title': 'A Fire Upon The Deep', 'author': 'Vernor Vinge', 'first_sentence': 'The coldsleep itself was dreamless.', 'year_published': '1992'},
    {'id': 1, 'title': 'The Ones Who Walk Away From Omelas', 'author': 'Ursula K. Le Guin', 'first_sentence': 'With a clamor of bells that set the swallows soaring, the Festival of Summer came to the city Omelas, bright-towered by the sea.', 'published': '1973'},
    {'id': 2, 'title': 'Dhalgren', 'author': 'Samuel R. Delany', 'first_sentence': 'to wound the autumnal city.', 'published': '1975'}
]

# create an endpoint
@app.route('/', methods=['GET'])
def home():
    return '''<h1>Welcome to our book API!</h1>'''

@app.route('/api/v1/resources/books

```

Come puoi vedere, i risultati sono estremamente diversi.

> Nota che esistono altri parametri che puoi modificare per variare l’output, come top-k, top-p, penalità di ripetizione, penalità di lunghezza e penalità di diversità, ma esulano dall’ambito di questo percorso formativo.

## Buone pratiche

Ci sono molte pratiche che puoi applicare per cercare di ottenere ciò che vuoi. Man mano che userai sempre più spesso il prompting, troverai il tuo stile.

Oltre alle tecniche che abbiamo trattato, ci sono alcune buone pratiche da tenere a mente quando si scrivono prompt per un LLM.

Ecco alcune buone pratiche da tenere a mente:

- **Specifica il contesto**. Il contesto è importante: più dettagli puoi specificare, come il dominio, l'argomento ecc., meglio è.
- Limita l'output. Se vuoi un numero specifico di elementi o una lunghezza specifica, indicalo.
- **Specifica sia cosa sia come**. Ricorda di indicare sia cosa vuoi sia come lo vuoi; ad esempio: "Crea una Web API in Python con le route products e customers e suddividila in 3 file".
- **Usa modelli**. Spesso vorrai arricchire i tuoi prompt con dati della tua azienda. Usa dei modelli per farlo. I modelli possono contenere variabili da sostituire con dati reali.
- **Scrivi correttamente**. Gli LLM potrebbero fornirti una risposta corretta, ma se scrivi correttamente otterrai una risposta migliore.

## Esercizio

Dalla radice del repository, installa le dipendenze per l'esercizio Flask e la soluzione di riferimento.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Avvia il progetto iniziale dalla radice del repository.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Ecco del codice Python che mostra come creare una semplice API usando Flask:

```python
from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def hello():
    name = request.args.get('name', 'World')
    return f'Hello, {name}!'

if __name__ == '__main__':
    app.run()
```

Usa un assistente AI come GitHub Copilot o ChatGPT e applica la tecnica "self-refine" per migliorare il codice.

## Soluzione

Prova a risolvere l'esercizio aggiungendo prompt adeguati al codice.

> [!TIP]
> Formula un prompt per chiedere di migliorarlo; è una buona idea limitare il numero di miglioramenti. Puoi anche chiedere di migliorarlo in un modo specifico, ad esempio per quanto riguarda l'architettura, le prestazioni, la sicurezza ecc.

[Soluzione](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Dopo aver arrestato il server del progetto iniziale, esegui la soluzione usando lo stesso ambiente Python.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Verifica delle conoscenze

Perché dovrei usare il prompting chain-of-thought? Mostrami 1 risposta corretta e 2 risposte errate.

1. Per insegnare all'LLM come risolvere un problema.
1. B, Per insegnare all'LLM a trovare errori nel codice.
1. C, Per chiedere all'LLM di elaborare soluzioni diverse.

A: 1, perché il chain-of-thought consiste nel mostrare all'LLM come risolvere un problema fornendogli una serie di passaggi, oltre a problemi simili e le relative soluzioni.

## 🚀 Sfida

Nell'esercizio hai appena usato la tecnica self-refine. Scegli un programma che hai creato e valuta quali miglioramenti vorresti apportarvi. Ora usa la tecnica self-refine per applicare le modifiche proposte. Cosa ne pensi del risultato: è migliore o peggiore?

## Ottimo lavoro! Continua il tuo apprendimento

Dopo aver completato questa lezione, dai un'occhiata alla nostra [raccolta di corsi sull'IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) per continuare ad approfondire le tue conoscenze sull'IA generativa!

Vai alla Lezione 6, dove applicheremo le nostre conoscenze di prompt engineering [creando app di generazione del testo](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->