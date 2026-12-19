# Crearea de prompturi avansate

[![Crearea de prompturi avansate](../../../translated_images/ro/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Să recapitulăm câteva lucruri învățate în capitolul anterior:

> Ingineria _prompturilor_ este procesul prin care **ghidăm modelul către răspunsuri mai relevante** oferindu-i instrucțiuni sau context mai utile.

Există, de asemenea, doi pași în redactarea prompturilor: construirea promptului prin furnizarea contextului relevant și _optimizarea_, pentru a îmbunătăți treptat promptul.

În acest moment, înțelegem câteva noțiuni de bază despre redactarea prompturilor, dar trebuie să aprofundăm subiectul. În acest capitol, veți trece de la încercarea diverselor prompturi la înțelegerea motivului pentru care un prompt este mai bun decât altul. Veți învăța să construiți prompturi folosind câteva tehnici de bază, aplicabile oricărui LLM.

## Introducere

În acest capitol, vom aborda următoarele subiecte:

- Extindeți-vă cunoștințele despre ingineria prompturilor aplicând diferite tehnici prompturilor voastre.
- Configurați-vă prompturile pentru a varia rezultatul.

## Obiective de învățare

După finalizarea acestei lecții, veți putea:

- Să aplicați tehnici de inginerie a prompturilor care îmbunătățesc rezultatul prompturilor voastre.
- Să formulați prompturi care generează rezultate variate sau deterministe.

## Ingineria prompturilor

Ingineria prompturilor este procesul de creare a unor prompturi care produc rezultatul dorit. Ingineria prompturilor înseamnă mai mult decât simpla redactare a unui prompt text. Nu este o disciplină inginerească, ci mai degrabă un set de tehnici pe care le puteți aplica pentru a obține rezultatul dorit.

### Un exemplu de prompt

Să luăm un prompt de bază, precum acesta:

> Generează 10 întrebări despre geografie.

În acest prompt, aplicați, de fapt, o serie de tehnici diferite de formulare a prompturilor.

Să-l descompunem.

- **Context**, specificați că ar trebui să fie despre „geografie”.
- **Limitarea rezultatului**, doriți să obțineți cel mult 10 întrebări.

### Limitările prompturilor simple

Este posibil să obțineți sau nu rezultatul dorit. Întrebările vor fi generate, dar geografia este un domeniu vast și este posibil să nu obțineți ceea ce doriți din următoarele motive:

- **Domeniu vast**, nu știți dacă întrebările vor fi despre țări, capitale, râuri și așa mai departe.
- **Format**, dar dacă ați dori ca întrebările să fie formatate într-un anumit fel?

După cum puteți vedea, sunt multe lucruri de luat în considerare atunci când creați prompturi.

Până acum, am văzut un exemplu simplu de prompt, însă IA generativă poate face mult mai multe pentru a ajuta oamenii în diverse roluri și industrii. Să explorăm în continuare câteva tehnici de bază.

### Tehnici de formulare a prompturilor

Mai întâi, trebuie să înțelegem că formularea prompturilor este o _proprietate emergentă_ a unui LLM, ceea ce înseamnă că nu este o funcționalitate integrată în model, ci mai degrabă ceva ce descoperim pe măsură ce folosim modelul.

Există câteva tehnici de bază pe care le putem folosi pentru a formula prompturi pentru un LLM. Să le explorăm.

- **Prompting zero-shot**, aceasta este cea mai simplă formă de prompting. Este un singur prompt care solicită un răspuns de la LLM, bazându-se exclusiv pe datele cu care a fost antrenat.
- **Prompting few-shot**, acest tip de prompting ghidează LLM-ul oferindu-i unul sau mai multe exemple pe care se poate baza pentru a genera răspunsul.
- **Lanțul de raționament**, acest tip de prompting îi spune LLM-ului cum să descompună o problemă în pași.
- **Cunoștințe generate**, pentru a îmbunătăți răspunsul la un prompt, puteți adăuga promptului fapte sau cunoștințe generate.
- **De la simplu la complex**, la fel ca lanțul de raționament, această tehnică presupune descompunerea unei probleme într-o serie de pași, apoi solicitarea executării lor în ordine.
- **Autocorectare**, această tehnică presupune criticarea rezultatului LLM-ului și apoi solicitarea îmbunătățirii acestuia.
- **Prompting maieutic**. Aici, doriți să vă asigurați că răspunsul LLM-ului este corect și îi cereți să explice diverse părți ale răspunsului. Aceasta este o formă de autocorectare.

### Prompting zero-shot

Acest stil de prompting este foarte simplu și constă dintr-un singur prompt. Probabil că folosiți această tehnică deja, pe măsură ce începeți să aflați despre LLM-uri. Iată un exemplu:

- Prompt: „Ce este algebra?”
- Răspuns: „Algebra este o ramură a matematicii care studiază simbolurile matematice și regulile de manipulare a acestor simboluri.”

### Prompting few-shot

Acest stil de prompting ajută modelul oferindu-i câteva exemple împreună cu solicitarea. Constă dintr-un singur prompt cu date suplimentare specifice sarcinii. Iată un exemplu:

- Prompt: „Scrie o poezie în stilul lui Shakespeare. Iată câteva exemple de sonete shakespeariene:
  Sonetul 18: «Să te asemăn cu o zi de vară? Tu ești mai minunată și mai blândă...»
  Sonetul 116: «Să nu mi se pună piedici în calea unirii sufletelor sincere. Iubirea nu-i iubire dacă se schimbă când află că schimbarea a venit...»
  Sonetul 132: «Îți iubesc ochii, iar ei, părând să mă compătimească, știind că inima ta mă chinuie cu dispreț,...»
  Acum, scrie un sonet despre frumusețea lunii.”
- Răspuns: „Pe cer, luna strălucește-ncet, cu lumină argintie ce-și revarsă blându-i farmec,...”

Exemplele îi oferă LLM-ului contextul, formatul sau stilul rezultatului dorit. Ele ajută modelul să înțeleagă sarcina specifică și să genereze răspunsuri mai precise și mai relevante.

### Lanțul de raționament

Lanțul de raționament este o tehnică foarte interesantă, deoarece presupune ghidarea LLM-ului printr-o serie de pași. Ideea este să formulăm instrucțiunile astfel încât LLM-ul să înțeleagă cum să facă ceva. Luați în considerare următorul exemplu, cu și fără lanțul de raționament:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM-ul răspunde cu 5, ceea ce este incorect. Răspunsul corect este 1 măr, conform calculului (5 -3 -2 + 1 = 1).

Așadar, cum putem învăța LLM-ul să facă acest lucru corect?

Să încercăm lanțul de raționament. Aplicarea acestei tehnici înseamnă:

1. Să-i oferim LLM-ului un exemplu asemănător.
1. Să-i arătăm calculul și cum se efectuează corect.
1. Să-i oferim promptul inițial.

Iată cum:

- Prompt: „Lisa are 7 mere, aruncă un măr, îi dă 4 mere lui Bart, iar Bart îi dă unul înapoi:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice are 5 mere, aruncă 3 mere, îi dă 2 lui Bob, iar Bob îi dă unul înapoi. Câte mere are Alice?”
  Răspuns: 1

Observați că redactăm prompturi considerabil mai lungi, cu un alt exemplu, un calcul și apoi promptul inițial, iar astfel ajungem la răspunsul corect: 1.

După cum puteți vedea, lanțul de raționament este o tehnică foarte puternică.

### Cunoștințe generate

De multe ori, atunci când doriți să construiți un prompt, vreți să folosiți datele propriei companii. O parte a promptului ar trebui să provină de la companie, iar cealaltă parte să fie promptul propriu-zis care vă interesează.

De exemplu, dacă lucrați în domeniul asigurărilor, promptul vostru ar putea arăta astfel:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Mai sus, puteți vedea cum este construit promptul folosind un șablon. Șablonul conține mai multe variabile, indicate prin `{{variable}}`, care vor fi înlocuite cu valori reale provenite de la un API al companiei.

Iată un exemplu de cum ar putea arăta promptul după înlocuirea variabilelor cu conținut din compania voastră:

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

Rularea acestui prompt printr-un LLM va produce un răspuns precum acesta:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

După cum puteți vedea, sugerează și asigurarea de viață, ceea ce nu ar trebui să facă. Acest rezultat indică faptul că trebuie să optimizăm promptul, reformulându-l astfel încât să fie mai clar ce poate include. După câteva încercări și erori _de tipul încercare și eroare_, ajungem la următorul prompt:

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

Observați că adăugarea _tipului_ și a _costului_ și folosirea, de asemenea, a cuvântului-cheie _restricționează_ ajută LLM-ul să înțeleagă ce dorim.

Acum obținem următorul răspuns:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Scopul acestui exemplu a fost să arate că, deși folosim o tehnică de bază precum _cunoștințele generate_, în majoritatea cazurilor trebuie totuși să optimizăm promptul pentru a obține rezultatul dorit.

### De la simplu la complex

Ideea promptingului de la simplu la complex este să descompunem o problemă mai amplă în subprobleme. Astfel, ajutați la ghidarea LLM-ului în modul de „cucerire” a problemei mai mari. Un exemplu bun ar putea fi știința datelor, unde puteți cere LLM-ului să împartă o problemă astfel:

> Prompt: Cum se desfășoară știința datelor în 5 pași?

Asistentul vostru IA ar putea răspunde:

1. Colectați date
1. Curățați datele
1. Analizați datele
1. Reprezentați datele grafic
1. Prezentați datele

### Autocorectare: criticați rezultatele

Nu puteți avea încredere în rezultatele IA generative și ale LLM-urilor. Trebuie să le verificați. La urma urmei, LLM-ul doar vă prezintă următorul lucru cel mai probabil de spus, nu ceea ce este corect. Prin urmare, o idee bună este să-i cereți LLM-ului să se critice singur, ceea ce ne conduce la tehnica de autocorectare.

Funcționează urmând pașii de mai jos:

1. Prompt inițial prin care îi cereți LLM-ului să rezolve o problemă
1. LLM-ul răspunde
1. Criticați răspunsul și cereți-i IA-ului să-l îmbunătățească
1. LLM-ul răspunde din nou, de data aceasta ținând cont de critică și propunând soluții la care a ajuns

Puteți repeta acest proces de câte ori doriți.

Iată un exemplu care folosește această tehnică:

> Prompt: „Creează un API Web în Python cu rute pentru products și customers”

Răspunsul IA:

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

> Prompt: sugerează 3 îmbunătățiri pentru codul de mai sus

Răspunsul IA:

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

După cum puteți vedea, răspunsul IA de mai sus îmbunătățește primul cod sugerat, datorită criticării primului răspuns.

### Prompting maieutic

Promptingul maieutic este o tehnică asemănătoare autocorectării, dar se concentrează mai mult pe a-i cere LLM-ului să se explice. Scopul este reducerea inconsecvențelor din rezultatul LLM-ului, pentru a ne asigura că ajunge la răspunsul corect. Fluxul de lucru este următorul:

1. Cereți-i LLM-ului să răspundă la o întrebare
1. Pentru fiecare parte a răspunsului, cereți-i LLM-ului să o explice mai detaliat.
1. Dacă există inconsecvențe, eliminați părțile inconsecvente.

Repetați pașii 2 și 3 până când ați parcurs toate părțile și sunteți mulțumiți de răspuns.

Iată un exemplu de prompt:

> prompt: Cum pot crea un plan de criză pentru a atenua efectele unei pandemii în 5 pași?
> Răspunsul LLM-ului:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

A identificat 5 pași, dar putem stabili dacă sunt corecți? Să-i cerem LLM-ului să explice fiecare pas:

> prompt: Explică mai detaliat primul pas. Care sunt, în detaliu, riscurile unei pandemii?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

În acest moment, vrem să ne asigurăm că LLM-ul are dreptate, așa că îi cerem să explice mai detaliat primul risc și sperăm că explicația este consecventă cu răspunsul de mai sus:

> prompt: Într-o pandemie, care este cel mai mare risc și de ce?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Care sunt cele mai mari două riscuri în timpul unei pandemii?

```text
The two biggest risks are loss of life and loss of business.
```

În acest moment, LLM-ul este consecvent și menționează „viața” și „afacerile” drept cele mai mari două riscuri. Acum putem trece la pasul următor cu destulă încredere. Totuși, nu ar trebui să avem încredere oarbă în LLM; trebuie să verificăm întotdeauna rezultatul.

## Variați rezultatul

LLM-urile sunt nedeterministe prin natura lor, ceea ce înseamnă că veți obține rezultate diferite de fiecare dată când rulați același prompt. Încercați, de exemplu, următorul prompt:

> „Generează cod pentru un API Web în Python”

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

Rularea din nou a aceluiași prompt generează un răspuns ușor diferit:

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

> Așadar, este o problemă faptul că rezultatul variază?

Depinde de ceea ce încercați să faceți. Dacă doriți un răspuns specific, atunci este o problemă. Dacă sunteți de acord cu un rezultat variabil, precum „Generează orice 3 întrebări despre geografie”, atunci nu este o problemă.

### Folosirea temperaturii pentru a varia rezultatul

Bine, am decis că vrem să limităm rezultatul pentru a-l face mai previzibil, adică mai determinist. Cum procedăm?

Temperatura este o valoare între 0 și 1, unde 0 este cea mai deterministă, iar 1 produce cea mai mare variație. Valoarea implicită este 0,7. Să vedem ce se întâmplă la două rulări ale aceluiași prompt, cu temperatura setată la 0,1:

> „Generează cod pentru un API Web în Python”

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

Rularea din nou a promptului ne oferă acest rezultat:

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

Există doar o diferență infimă între aceste două rezultate. Să încercăm contrariul de data aceasta și să setăm temperatura la 0,9:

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

iar a doua încercare, cu valoarea temperaturii setată la 0,9:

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

După cum puteți vedea, rezultatele sunt cât se poate de diferite.

> Rețineți că există și alți parametri pe care îi puteți modifica pentru a varia rezultatul, precum top-k, top-p, penalizarea repetiției, penalizarea lungimii și penalizarea diversității, dar aceștia nu fac parte din programa acestui curs.

## Bune practici

Există multe practici pe care le poți aplica pentru a încerca să obții ceea ce dorești. Pe măsură ce folosești din ce în ce mai mult prompturi, îți vei găsi propriul stil.

Pe lângă tehnicile pe care le-am abordat, există și câteva bune practici de care să ții cont atunci când formulezi prompturi pentru un LLM.

Iată câteva bune practici de care să ții cont:

- **Precizează contextul**. Contextul contează: cu cât poți oferi mai multe detalii, precum domeniul, subiectul etc., cu atât mai bine.
- Limitează răspunsul. Dacă dorești un anumit număr de elemente sau o anumită lungime, precizează acest lucru.
- **Precizează atât ce dorești, cât și cum**. Nu uita să menționezi atât ce dorești, cât și cum dorești să fie făcut. De exemplu: „Creează un API web în Python cu rutele products și customers și împarte-l în 3 fișiere.”
- **Folosește șabloane**. Adesea, vei dori să îmbogățești prompturile cu date din compania ta. Folosește șabloane pentru acest lucru. Șabloanele pot conține variabile pe care le înlocuiești cu date reale.
- **Scrie corect**. LLM-urile îți pot oferi un răspuns corect, dar dacă scrii corect, vei primi un răspuns mai bun.

## Temă

Din rădăcina depozitului, instalează dependențele pentru tema Flask și soluția de referință.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Rulează aplicația de pornire din rădăcina depozitului.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Iată un exemplu de cod Python care arată cum să creezi un API simplu folosind Flask:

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

Folosește un asistent AI precum GitHub Copilot sau ChatGPT și aplică tehnica „self-refine” pentru a îmbunătăți codul.

## Soluție

Încearcă să rezolvi tema adăugând prompturi potrivite în cod.

> [!TIP]
> Formulează un prompt prin care să-i ceri să îmbunătățească soluția; este o idee bună să limitezi numărul de îmbunătățiri. Poți, de asemenea, să-i ceri să o îmbunătățească într-un anumit mod, de exemplu în ceea ce privește arhitectura, performanța, securitatea etc.

[Soluție](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

După ce oprești serverul aplicației de pornire, rulează soluția folosind același mediu Python.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Verificarea cunoștințelor

De ce aș folosi promptingul chain-of-thought? Arată-mi 1 răspuns corect și 2 răspunsuri incorecte.

1. Pentru a învăța LLM-ul cum să rezolve o problemă.
1. B, Pentru a învăța LLM-ul să găsească erori în cod.
1. C, Pentru a-i cere LLM-ului să propună soluții diferite.

A: 1, deoarece chain-of-thought presupune să-i arăți LLM-ului cum să rezolve o problemă, oferindu-i o serie de pași, precum și exemple de probleme similare și modul în care au fost rezolvate.

## 🚀 Provocare

Tocmai ai folosit tehnica self-refine în cadrul temei. Alege orice program pe care l-ai creat și gândește-te ce îmbunătățiri ai dori să-i aduci. Apoi folosește tehnica self-refine pentru a aplica modificările propuse. Ce părere ai despre rezultat: este mai bun sau mai rău?

## Treabă excelentă! Continuă să înveți

După ce termini această lecție, consultă colecția noastră [de materiale de învățare despre IA generativă](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pentru a-ți aprofunda în continuare cunoștințele despre IA generativă!

Treci la Lecția 6, unde vom aplica ceea ce știm despre ingineria prompturilor prin [crearea de aplicații de generare a textului](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->