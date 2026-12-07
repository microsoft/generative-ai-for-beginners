# Creare prompt avanzati

[![Creare prompt avanzati](../../../translated_images/it/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Ricapitoliamo alcuni insegnamenti del capitolo precedente:

> L’_ingegneria_ dei prompt è il processo con cui **guidiamo il modello verso risposte più pertinenti** fornendo istruzioni o contesto più utili.

Esistono inoltre due fasi nella scrittura dei prompt: costruire il prompt fornendo il contesto pertinente e _ottimizzarlo_, ovvero migliorarlo gradualmente.

A questo punto, abbiamo una comprensione di base di come scrivere i prompt, ma dobbiamo approfondire. In questo capitolo passerai dalla sperimentazione con vari prompt alla comprensione del motivo per cui un prompt è migliore di un altro. Imparerai a costruire prompt seguendo alcune tecniche di base applicabili a qualsiasi LLM.

## Introduzione

In questo capitolo tratteremo i seguenti argomenti:

- Ampliare le tue conoscenze sull’ingegneria dei prompt applicando tecniche diverse ai tuoi prompt.
- Configurare i prompt per variare l’output.

## Obiettivi di apprendimento

Al termine di questa lezione, sarai in grado di:

- Applicare tecniche di ingegneria dei prompt che migliorano i risultati dei tuoi prompt.
- Creare prompt che producano risultati variabili o deterministici.

## Ingegneria dei prompt

L’ingegneria dei prompt è il processo di creazione di prompt che producano il risultato desiderato. L’ingegneria dei prompt non consiste soltanto nello scrivere un testo da usare come prompt. Non è una disciplina ingegneristica, ma piuttosto un insieme di tecniche da applicare per ottenere il risultato desiderato.

### Un esempio di prompt

Prendiamo un prompt di base come questo:

> Genera 10 domande di geografia.

Con questo prompt stai applicando in realtà un insieme di tecniche diverse.

Vediamo nel dettaglio.

- **Contesto**, specifichi che l’argomento deve essere la «geografia».
- **Limitazione dell’output**, vuoi che le domande non siano più di 10.

### Limiti dei prompt semplici

Potresti ottenere o meno il risultato desiderato. Le domande verranno generate, ma la geografia è un argomento vasto e potresti non ottenere ciò che vuoi per i seguenti motivi:

- **Argomento vasto**, non sai se riguarderà i paesi, le capitali, i fiumi e così via.
- **Formato**, e se volessi che le domande fossero formattate in un modo specifico?

Come puoi vedere, ci sono molti aspetti da considerare quando si creano prompt.

Finora abbiamo visto un semplice esempio di prompt, ma l’IA generativa è in grado di fare molto di più per aiutare persone che ricoprono ruoli diversi e lavorano in settori differenti. Vediamo ora alcune tecniche di base.

### Tecniche per creare prompt

Per prima cosa, dobbiamo capire che la creazione di prompt è una proprietà _emergente_ di un LLM: non è una funzionalità integrata nel modello, ma piuttosto qualcosa che scopriamo mentre lo usiamo.

Esistono alcune tecniche di base che possiamo usare per creare prompt per un LLM. Vediamole.

- **Prompting zero-shot**, è la forma più semplice di creazione di prompt. Consiste in un singolo prompt che richiede una risposta all’LLM basandosi esclusivamente sui suoi dati di addestramento.
- **Prompting few-shot**, questo tipo di prompting guida l’LLM fornendogli uno o più esempi a cui può fare riferimento per generare la risposta.
- **Catena di pensiero**, questo tipo di prompting indica all’LLM come suddividere un problema in passaggi.
- **Conoscenza generata**, per migliorare la risposta a un prompt, puoi aggiungere al prompt fatti o conoscenze generati.
- **Dal semplice al complesso**, come la catena di pensiero, questa tecnica consiste nel suddividere un problema in una serie di passaggi e poi chiedere che vengano eseguiti nell’ordine.
- **Auto-affinamento**, questa tecnica consiste nel chiedere all’LLM di valutare criticamente il proprio output e poi di migliorarlo.
- **Prompting maieutico**. In questo caso, vuoi assicurarti che la risposta dell’LLM sia corretta, chiedendogli di spiegare diverse parti della risposta. È una forma di auto-affinamento.

### Prompting zero-shot

Questo stile di prompting è molto semplice: consiste in un singolo prompt. Probabilmente è la tecnica che stai usando mentre inizi a imparare a conoscere gli LLM. Ecco un esempio:

- Prompt: «Che cos’è l’algebra?»
- Risposta: «L’algebra è una branca della matematica che studia i simboli matematici e le regole per manipolarli.»

### Prompting few-shot

Questo stile di prompting aiuta il modello fornendo alcuni esempi insieme alla richiesta. Consiste in un singolo prompt con dati aggiuntivi specifici per l’attività. Ecco un esempio:

- Prompt: «Scrivi una poesia nello stile di Shakespeare. Ecco alcuni esempi di sonetti shakespeariani.:
  Sonetto 18: «Dovrò paragonarti a un giorno d’estate? Tu sei più amabile e mite...»
  Sonetto 116: «Non mi sia opposto alcun impedimento all’unione di anime fedeli. Amore non è amore se muta quando trova mutamenti...»
  Sonetto 132: «Amo i tuoi occhi, e loro, come se avessero pietà di me, sapendo che il tuo cuore mi tormenta con disprezzo,...»
  Ora scrivi un sonetto sulla bellezza della luna.»
- Risposta: «Nel cielo la luna dolcemente brilla, in luce argentea che spande la sua grazia soave,...»

Gli esempi forniscono all’LLM il contesto, il formato o lo stile dell’output desiderato. Aiutano il modello a comprendere l’attività specifica e a generare risposte più accurate e pertinenti.

### Catena di pensiero

La catena di pensiero è una tecnica molto interessante, perché guida l’LLM attraverso una serie di passaggi. L’idea è impartire istruzioni all’LLM in modo che capisca come svolgere un’attività. Considera il seguente esempio, con e senza catena di pensiero:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

L’LLM risponde 5, che è sbagliato. La risposta corretta è 1 mela, dato il calcolo (5 -3 -2 + 1 = 1).

Come possiamo quindi insegnare all’LLM a farlo correttamente?

Proviamo con la catena di pensiero. Applicare la catena di pensiero significa:

1. Fornire all’LLM un esempio simile.
1. Mostrare il calcolo e spiegare come eseguirlo correttamente.
1. Fornire il prompt originale.

Ecco come:

- Prompt: «Lisa ha 7 mele, ne lancia 1, ne dà 4 a Bart e Bart gliene restituisce una:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice ha 5 mele, ne lancia 3, ne dà 2 a Bob e Bob gliene restituisce una. Quante mele ha Alice?»
  Risposta: 1

Nota come scriviamo prompt decisamente più lunghi, con un altro esempio, un calcolo e poi il prompt originale, arrivando così alla risposta corretta: 1.

Come puoi vedere, la catena di pensiero è una tecnica molto efficace.

### Conoscenza generata

Spesso, quando vuoi creare un prompt, vuoi farlo usando i dati della tua azienda. Vuoi che una parte del prompt provenga dall’azienda e che l’altra parte sia il prompt vero e proprio a cui sei interessato.

Per esempio, se lavori nel settore assicurativo, il tuo prompt potrebbe essere simile a questo:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Come vedi sopra, il prompt viene costruito usando un modello. Nel modello ci sono diverse variabili, indicate da `{{variable}}`, che verranno sostituite con valori effettivi provenienti da un’API aziendale.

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

Eseguendo questo prompt tramite un LLM si otterrà una risposta come questa:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Come puoi vedere, suggerisce anche l’assicurazione sulla vita, cosa che non dovrebbe fare. Questo risultato indica che dobbiamo ottimizzare il prompt, rendendolo più chiaro su ciò che può consentire. Dopo un po’ di _tentativi ed errori_, arriviamo al seguente prompt:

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

Nota come l’aggiunta di _tipo_ e _costo_, insieme all’uso della parola chiave _limita_, aiuti l’LLM a capire ciò che vogliamo.

Ora otteniamo la seguente risposta:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Lo scopo di questo esempio era mostrare che, anche se usiamo una tecnica di base come la _conoscenza generata_, nella maggior parte dei casi dobbiamo comunque ottimizzare il prompt per ottenere il risultato desiderato.

### Dal semplice al complesso

L’idea del prompting dal semplice al complesso è suddividere un problema più grande in sottoproblemi. In questo modo aiuti a guidare l’LLM su come «conquistare» il problema più grande. Un buon esempio potrebbe riguardare la data science: puoi chiedere all’LLM di suddividere un problema in questo modo:

> Prompt: come si svolge un’attività di data science in 5 passaggi?

Ecco la risposta del tuo assistente IA:

1. Raccogliere i dati
1. Pulire i dati
1. Analizzare i dati
1. Rappresentare i dati in un grafico
1. Presentare i dati

### Auto-affinamento: valutare criticamente i risultati

Con le IA generative e gli LLM non puoi fidarti dell’output. Devi verificarlo. Dopotutto, l’LLM ti presenta semplicemente ciò che è più probabile che venga detto dopo, non ciò che è corretto. Pertanto, è una buona idea chiedere all’LLM di valutare criticamente sé stesso: così si arriva alla tecnica dell’auto-affinamento.

Il procedimento consiste nel seguire questi passaggi:

1. Prompt iniziale che chiede all’LLM di risolvere un problema
1. L’LLM risponde
1. Valuti criticamente la risposta e chiedi all’IA di migliorarla
1. L’LLM risponde di nuovo, questa volta tenendo conto della valutazione critica e suggerendo le soluzioni che ha elaborato

Puoi ripetere questo procedimento tutte le volte che vuoi.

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

> Prompt: suggerisci 3 miglioramenti per il codice precedente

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

Come puoi vedere, la risposta dell’IA qui sopra migliora il codice suggerito inizialmente grazie alla valutazione critica della prima risposta.

### Prompting maieutico

Il prompting maieutico è una tecnica simile all’auto-affinamento, ma consiste soprattutto nel chiedere all’LLM di spiegare le proprie risposte. L’obiettivo è ridurre le incoerenze nell’output dell’LLM per assicurarsi che arrivi alla risposta corretta. Il procedimento da seguire è:

1. Chiedi all’LLM di rispondere a una domanda
1. Per ogni parte della risposta, chiedi all’LLM di spiegarla più approfonditamente.
1. Se ci sono incoerenze, scarta le parti incoerenti.

Ripeti i passaggi 2 e 3 finché non avrai esaminato tutte le parti e non sarai soddisfatto della risposta.

Ecco un esempio di prompt:

> prompt: come posso creare un piano di crisi per mitigare una pandemia in 5 passaggi?
> Risposta dell’LLM:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Ha individuato 5 passaggi, ma possiamo stabilire se sono corretti? Chiediamo all’LLM di spiegare ogni passaggio:

> prompt: spiega più dettagliatamente il primo passaggio; quali sono nel dettaglio i rischi di una pandemia?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

A questo punto vogliamo assicurarci che l’LLM sia corretto, quindi gli chiediamo di spiegare più dettagliatamente il primo rischio e speriamo che la spiegazione sia coerente con la risposta precedente:

> prompt: in una pandemia, qual è il rischio maggiore e perché?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Quali sono i due rischi maggiori in una pandemia?

```text
The two biggest risks are loss of life and loss of business.
```

A questo punto, l’LLM è coerente e indica «vita» e «attività aziendale» come i due rischi principali. Ora possiamo passare al passaggio successivo con una certa fiducia. Tuttavia, non dovremmo fidarci ciecamente dell’LLM: dobbiamo sempre verificare l’output.

## Variare l’output

Gli LLM sono per natura non deterministici: ciò significa che otterrai risultati diversi ogni volta che esegui lo stesso prompt. Prova, per esempio, il seguente prompt:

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

> Quindi, un output variabile è un problema?

Dipende da ciò che stai cercando di fare. Se vuoi una risposta specifica, è un problema. Se ti va bene un output variabile, come «Genera 3 domande qualsiasi di geografia», allora non è un problema.

### Usare la temperatura per variare l’output

Bene, abbiamo deciso di limitare l’output per renderlo più prevedibile, cioè più deterministico. Come facciamo?

La temperatura è un valore compreso tra 0 e 1, dove 0 è il valore più deterministico e 1 quello più variabile. Il valore predefinito è 0.7. Vediamo cosa succede eseguendo due volte lo stesso prompt con la temperatura impostata su 0.1:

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

Eseguendo di nuovo il prompt otteniamo questo risultato:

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

Tra questi due output c’è solo una piccola differenza. Facciamo il contrario, stavolta impostando la temperatura su 0.9:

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

e il secondo tentativo con il valore di temperatura impostato su 0.9:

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

Come puoi vedere, i risultati non potrebbero essere più diversi.

> Nota: ci sono altri parametri che puoi modificare per variare l’output, come top-k, top-p, penalità di ripetizione, penalità di lunghezza e penalità di diversità, ma esulano dall’ambito di questo programma.

## Buone pratiche

Ci sono molte pratiche che puoi applicare per cercare di ottenere ciò che vuoi. Man mano che utilizzerai sempre più spesso il prompting, troverai il tuo stile.

Oltre alle tecniche che abbiamo trattato, ci sono alcune buone pratiche da considerare quando si inviano prompt a un LLM.

Ecco alcune buone pratiche da considerare:

- **Specifica il contesto**. Il contesto è importante: più dettagli puoi specificare, come ambito, argomento e così via, meglio è.
- Limita l'output. Se vuoi un numero specifico di elementi o una lunghezza specifica, indicalo.
- **Specifica sia cosa sia come**. Ricorda di indicare sia cosa vuoi sia come lo vuoi, ad esempio "Crea un'API Web in Python con le route products e customers, suddividila in 3 file".
- **Usa i modelli**. Spesso vorrai arricchire i tuoi prompt con i dati della tua azienda. Usa i modelli per farlo. I modelli possono contenere variabili che sostituisci con dati reali.
- **Scrivi correttamente**. Gli LLM potrebbero fornirti una risposta corretta, ma se scrivi correttamente, otterrai una risposta migliore.

## Esercizio

Dalla radice del repository, installa le dipendenze per l'esercizio Flask e la soluzione di riferimento.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Avvia lo starter dalla radice del repository.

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

Prova a svolgere l'esercizio aggiungendo prompt adeguati al codice.

> [!TIP]
> Formula un prompt per chiedere di migliorare il codice: è una buona idea limitare il numero di miglioramenti. Puoi anche chiedere di migliorarlo in un modo specifico, ad esempio per quanto riguarda l'architettura, le prestazioni, la sicurezza e così via.

[Soluzione](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Dopo aver arrestato il server starter, esegui la soluzione usando lo stesso ambiente Python.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Verifica delle conoscenze

Perché dovrei usare il prompting chain-of-thought? Mostrami 1 risposta corretta e 2 risposte errate.

1. Per insegnare all'LLM come risolvere un problema.
1. B, Per insegnare all'LLM a trovare errori nel codice.
1. C, Per chiedere all'LLM di elaborare diverse soluzioni.

R: 1, perché la catena di pensiero consiste nel mostrare all'LLM come risolvere un problema fornendogli una serie di passaggi, oltre a problemi simili e le relative soluzioni.

## 🚀 Sfida

Nell'esercizio hai appena usato la tecnica self-refine. Scegli un programma che hai creato e valuta quali miglioramenti vorresti apportarvi. Ora usa la tecnica self-refine per applicare le modifiche proposte. Che ne pensi del risultato, è migliore o peggiore?

## Ottimo lavoro! Continua a imparare

Dopo aver completato questa lezione, dai un'occhiata alla nostra [raccolta di risorse per imparare l'IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) per continuare ad approfondire le tue conoscenze sull'IA generativa!

Vai alla lezione 6, in cui applicheremo le nostre conoscenze di Prompt Engineering [creando app per la generazione di testo](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->