# Crearea de prompturi avansate

[![Crearea de prompturi avansate](../../../translated_images/ro/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Să recapitulez câteva învățături din capitolul anterior:

> Ingineria _prompturilor_ este procesul prin care **ghidăm modelul către răspunsuri mai relevante** oferind instrucțiuni sau context mai utile.

Există, de asemenea, doi pași pentru scrierea prompturilor: construirea promptului, prin oferirea de context relevant, și _optimizarea_, cum să îmbunătățim treptat promptul.

Până acum, avem o înțelegere de bază despre cum să scriem prompturi, dar trebuie să mergem mai în profunzime. În acest capitol, vei trece de la încercarea diverselor prompturi la înțelegerea de ce un prompt este mai bun decât altul. Vei învăța cum să construiești prompturi urmând câteva tehnici de bază care se pot aplica oricărui LLM.

## Introducere

În acest capitol, vom acoperi următoarele subiecte:

- Extinde-ți cunoștințele despre ingineria prompturilor aplicând tehnici diferite la prompturile tale.
- Configurarea prompturilor pentru a varia rezultatul.

## Obiectivele învățării

După finalizarea acestei lecții, vei putea:

- Aplica tehnici de inginerie a prompturilor care îmbunătățesc rezultatul prompturilor tale.
- Efectua prompting care este fie variat, fie determinist.

## Ingineria prompturilor

Ingineria prompturilor este procesul de a crea prompturi care vor produce rezultatul dorit. Ingineria prompturilor nu se rezumă doar la scrierea unui prompt de text. Nu este o disciplină inginerească, ci mai degrabă un set de tehnici pe care le poți aplica pentru a obține rezultatul dorit.

### Un exemplu de prompt

Să luăm un prompt simplu ca acesta:

> Generează 10 întrebări despre geografie.

În acest prompt, de fapt aplici un set diferit de tehnici de prompting.

Să descompunem acest lucru.

- **Context**, specifici că ar trebui să fie despre „geografie”.
- **Limitarea rezultatului**, vrei maxim 10 întrebări.

### Limitările promptingului simplu

Este posibil să obții sau să nu obții rezultatul dorit. Vei primi întrebările generate, dar geografia este un domeniu mare și s-ar putea să nu primești ceea ce vrei din următoarele motive:

- **Domeniu vast**, nu știi dacă va fi despre țări, capitale, râuri și așa mai departe.
- **Format**, ce se întâmplă dacă ai vrut ca întrebările să fie formate într-un anumit mod?

După cum vezi, sunt multe de luat în considerare când creezi prompturi.

Până acum am văzut un exemplu simplu de prompt, dar AI generativ este capabil de mult mai mult pentru a ajuta oamenii în diverse roluri și industrii. Să explorăm câteva tehnici de bază în continuare.

### Tehnici pentru prompting

Mai întâi, trebuie să înțelegem că promptingul este o proprietate _emergentă_ a unui LLM, adică nu este o caracteristică inclusă în model, ci ceva ce descoperim pe măsură ce folosim modelul.

Există câteva tehnici de bază pe care le putem folosi pentru a face prompting unui LLM. Să le explorăm.

- **Zero-shot prompting**, este forma cea mai de bază de prompting. Este un singur prompt care cere un răspuns LLM-ului bazat exclusiv pe datele sale de antrenament.
- **Few-shot prompting**, acest tip de prompting ghidează LLM oferindu-i unul sau mai multe exemple pe care se poate baza pentru a genera răspunsul.
- **Chain-of-thought**, acest tip de prompting spune LLM-ului cum să descompună o problemă în pași.
- **Cunoaștere generată**, pentru a îmbunătăți răspunsul unui prompt, poți oferi fapte sau cunoștințe generate suplimentar promptului.
- **Least to most**, ca chain-of-thought, această tehnică presupune descompunerea unei probleme într-o serie de pași și apoi cererea efectuării acestora în ordine.
- **Self-refine**, această tehnică înseamnă să critici ieșirea LLM și apoi să îi ceri să o îmbunătățească.
- **Maieutic prompting**. Scopul este să te asiguri că răspunsul LLM este corect și îi ceri să explice diferite părți ale răspunsului. Aceasta este o formă de self-refine.

### Zero-shot prompting

Acest stil de prompting este foarte simplu, constă într-un singur prompt. Probabil aceasta este tehnica pe care o folosești când înveți despre LLM-uri. Iată un exemplu:

- Prompt: „Ce este Algebra?”
- Răspuns: „Algebra este o ramură a matematicii care studiază simbolurile matematice și regulile pentru manipularea acestora.”

### Few-shot prompting

Acest stil de prompting ajută modelul, oferindu-i câteva exemple împreună cu cererea. Constă într-un singur prompt cu date suplimentare specifice sarcinii. Iată un exemplu:

- Prompt: „Scrie un poem în stilul lui Shakespeare. Iată câteva exemple de sonete shakespeareane:
  Sonetul 18: „Să te compar cu o zi de vară? Ești mai frumos și mai blând...”
  Sonetul 116: „Să nu pun piedici unirii adevăratelor minți. Dragostea nu este dragoste care se schimbă când schimbarea o găsește...”
  Sonetul 132: „Îți iubesc ochii și ei, milostivi, știind cum inima ta mă chinuie cu dispreț,...”
  Acum, scrie un sonet despre frumusețea lunii.”
- Răspuns: „Pe cer, luna strălucește blând, În lumină argintie care aruncă harul său blând,...”

Exemplele oferă LLM-ului contextul, formatul sau stilul rezultatului dorit. Ele ajută modelul să înțeleagă sarcina specifică și să genereze răspunsuri mai exacte și relevante.

### Chain-of-thought

Chain-of-thought este o tehnică foarte interesantă, deoarece este vorba despre a ghida LLM printr-o serie de pași. Ideea este să instruiești LLM astfel încât să înțeleagă cum să facă ceva. Ia în considerare următorul exemplu, cu și fără chain-of-thought:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM răspunde cu 5, care este incorect. Răspunsul corect este 1 măr, dat fiind calculul (5 - 3 - 2 + 1 = 1).

Deci, cum îi putem învăța pe LLM să facă acest lucru corect?

Să încercăm chain-of-thought. Aplicarea chain-of-thought înseamnă:

1. Să-i oferim LLM un exemplu similar.
1. Să arătăm calculul și cum să-l efectuăm corect.
1. Să furnizăm promptul original.

Iată cum:

- Prompt: „Lisa are 7 mere, aruncă 1 măr, dă 4 mere lui Bart și Bart dă unul înapoi:
  7 - 1 = 6
  6 - 4 = 2
  2 + 1 = 3  
  Alice are 5 mere, aruncă 3 mere, dă 2 lui Bob și Bob dă unul înapoi, câte mere are Alice?”
  Răspuns: 1

Observă cum scriem prompturi substanțial mai lungi cu alt exemplu, un calcul și apoi promptul original și ajungem la răspunsul corect, 1.

După cum vezi, chain-of-thought este o tehnică foarte puternică.

### Cunoaștere generată

De multe ori, când vrei să construiești un prompt, vrei să faci asta folosind datele companiei tale. Vrei ca o parte din prompt să provină de la companie, iar cealaltă parte să fie promptul propriu-zis care te interesează.

De exemplu, un prompt ar putea arăta așa dacă ești în domeniul asigurărilor:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Mai sus, vezi cum promptul este construit folosind un șablon. În șablon sunt variabile, notate cu `{{variable}}`, care vor fi înlocuite cu valori reale provenite dintr-un API al companiei.

Iată un exemplu cum ar putea arăta promptul odată ce variabilele au fost înlocuite cu conținut din compania ta:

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

Rularea acestui prompt printr-un LLM va produce un răspuns ca acesta:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

După cum vezi, sugerează și asigurarea de viață, ceea ce nu ar trebui. Acest rezultat indică faptul că trebuie să optimizăm promptul, făcându-l mai clar cu privire la ce poate permite. După ceva _încercări și erori_, ajungem la următorul prompt:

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

Observă cum adăugarea _tipului_ și _costului_, precum și folosirea cuvântului cheie _restrict_ ajută LLM să înțeleagă ce vrem.

Acum primim următorul răspuns:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Scopul acestui exemplu a fost să arate că, deși folosim o tehnică de bază precum _cunoașterea generată_, tot trebuie să optimizăm promptul în majoritatea cazurilor pentru a obține rezultatul dorit.

### Least-to-most

Ideea din spatele prompting-ului Least-to-most este să descompui o problemă mai mare în subprobleme. Astfel, ajuți LLM să „cucerească” problema mai mare. Un exemplu bun poate fi pentru data science, unde poți cere LLM să împartă o problemă astfel:

> Prompt: Cum se face data science în 5 pași?

Asistentul tău AI răspunzând cu:

1. Colectează date
1. Curăță date
1. Analizează date
1. Reprezintă grafic date
1. Prezintă date

### Self-refine, critică rezultatele

Cu AI generative și LLM-uri, nu poți avea încredere oarbă în rezultat. Trebuie să îl verifici. La urma urmei, LLM doar prezintă ce e cel mai probabil să urmeze în propoziție, nu ce este corect. Prin urmare, o idee bună este să ceri LLM să se critice singur, ceea ce ne conduce la tehnica self-refine.

Cum funcționează este să urmezi acești pași:

1. Prompt inițial care cere LLM să rezolve o problemă
1. LLM răspunde
1. Tu critici răspunsul și ceri AI să îl îmbunătățească
1. LLM răspunde din nou, de data aceasta luând în considerare critica și sugerează soluții la care a ajuns

Poți repeta acest proces de câte ori dorești.

Iată un exemplu folosind această tehnică:

> Prompt: „Creează o API Web Python cu rutele produse și clienți”

Răspuns AI:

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

Răspuns AI:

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

După cum vezi, răspunsul AI de mai sus îmbunătățește primul cod sugerat mulțumită criticii primului răspuns.

### Maieutic prompting

Maieutic prompting este o tehnică similară cu self-refine, dar se concentrează mai mult pe a cere LLM să se explice singur. Scopul este să reduci inconsistențele în outputul LLM pentru a te asigura că ajunge la răspunsul corect. Fluxul de lucru este:

1. Cere LLM să răspundă la o întrebare
1. Pentru fiecare parte a răspunsului, cere-i LLM să o explice mai în detaliu.
1. Dacă sunt inconsistențe, elimină părțile inconsistente.

Repetă pașii 2 și 3 până parcurgi toate părțile și ești mulțumit de răspuns.

Iată un exemplu de prompt:

> prompt: Cum pot crea un plan de criză pentru a atenua o pandemie în 5 pași?
> Răspuns LLM:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Au fost identificați 5 pași, dar putem stabili dacă este corect? Să cerem LLM să explice fiecare pas:

> prompt: Explică primul pas mai în detaliu, care sunt riscurile detaliat în cazul unei pandemii?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

În acest moment, vrem să ne asigurăm că LLM este corect, așa că îi cerem să explice primul risc mai în detaliu și sperăm să fie consecvent cu răspunsul de mai sus:

> prompt: Într-o pandemie, care este cel mai mare risc și de ce?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Care sunt cele două riscuri cele mai mari într-o pandemie?

```text
The two biggest risks are loss of life and loss of business.
```

În acest moment, LLM este consecvent și menționează „viața” și „afacerile” ca fiind primele două riscuri. Acum putem continua la pasul următor și să avem destulă încredere. Totuși, nu ar trebui să avem încredere oarbă în LLM, trebuie să verificăm întotdeauna rezultatul.

## Variază-ți rezultatul

LLM-urile sunt în mod natural nedeterministe, ceea ce înseamnă că vei obține rezultate diferite de fiecare dată când rulezi același prompt. Încearcă următorul prompt de exemplu:

> „Generează cod pentru o API Web Python”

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

Rularea aceluiași prompt din nou generează un răspuns puțin diferit:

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

> Așadar, este o problemă rezultatul variat?

Depinde ce încerci să faci. Dacă vrei un răspuns specific, atunci e o problemă. Dacă ești ok cu un rezultat variat, cum ar fi „Generează orice 3 întrebări despre geografie”, atunci nu este o problemă.

### Folosirea temperaturii pentru a varia rezultatul

Ok, deci am decis că vrem să limităm rezultatul pentru a fi mai predictibil, adică mai determinist. Cum facem asta?

Temperatura este o valoare între 0 și 1, unde 0 este cel mai determinist și 1 este cel mai variabil. Valoarea implicita este 0,7. Să vedem ce se întâmplă cu două rulări ale aceluiași prompt cu temperatura setată la 0,1:

> „Generează cod pentru o API Web Python”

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

Rularea repetată a promptului ne oferă acest rezultat:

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

Există doar o mică diferență între aceste două rezultate. Să facem opusul de data aceasta, să setăm temperatura la 0,9:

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

și a doua încercare cu temperatura setată la 0,9:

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

După cum vezi, rezultatele nu puteau fi mai variabile.

> Observație, există și alți parametri pe care îi poți schimba pentru a varia rezultatul, cum ar fi top-k, top-p, penalizarea repetării, penalizarea lungimii și penalizarea diversității, dar aceștia sunt în afara scopului acestui curriculum.

## Bune practici

Există multe practici pe care le poți aplica pentru a încerca să obții ceea ce vrei. Îți vei găsi propriul stil pe măsură ce vei folosi mai mult și mai mult prompting-ul.

Pe lângă tehnicile pe care le-am acoperit, există câteva bune practici de luat în considerare atunci când folosești prompting cu un LLM.

Iată câteva bune practici de luat în considerare:

- **Specifică contextul**. Contextul contează, cu cât poți specifica mai mult cum ar fi domeniul, subiectul, etc., cu atât mai bine.
- Limitează rezultatul. Dacă vrei un număr specific de elemente sau o lungime anume, specifică acest lucru.
- **Specifică atât ce vrei, cât și cum**. Amintește-ți să menționezi atât ce vrei, cât și cum vrei, de exemplu „Creează o API Web Python cu rutele products și customers, împarte-o în 3 fișiere”.
- **Folosește șabloane**. Deseori, vei dori să îmbogățești prompturile tale cu date din compania ta. Folosește șabloane pentru a face asta. Șabloanele pot avea variabile pe care le înlocuiești cu date reale.
- **Ortografia corectă**. LLM-urile ar putea să-ți ofere un răspuns corect, dar dacă scrii corect vei primi un răspuns mai bun.

## Tema

Din rădăcina depozitului, instalează dependențele pentru tema Flask și soluția de referință.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Rulează starter-ul din rădăcina depozitului.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Iată un cod în Python care arată cum să construiești un API simplu folosind Flask:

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

Folosește un asistent AI precum GitHub Copilot sau ChatGPT și aplică tehnica "self-refine" pentru a îmbunătăți codul.

## Soluție

Te rugăm să încerci să rezolvi tema adăugând prompturi potrivite codului.

> [!TIP]
> Formulează un prompt pentru a cere îmbunătățiri, este o idee bună să limitezi câte îmbunătățiri ceri. De asemenea, poți cere să fie îmbunătățit într-un anumit mod, de exemplu arhitectură, performanță, securitate, etc.

[Soluție](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

După ce oprești serverul starter, rulează soluția folosind același mediu Python.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Verificare cunoștințe

De ce aș folosi chain-of-thought prompting? Arată-mi 1 răspuns corect și 2 răspunsuri incorecte.

1. Pentru a învăța LLM-ul cum să rezolve o problemă.
1. B, Pentru a învăța LLM-ul să găsească erori în cod.
1. C, Pentru a instrui LLM-ul să găsească soluții diferite.

A: 1, pentru că chain-of-thought este despre a arăta LLM-ului cum să rezolve o problemă oferindu-i o serie de pași, și probleme similare și cum au fost rezolvate.

## 🚀 Provocare

Tocmai ai folosit tehnica self-refine în tema ta. Ia orice program pe care l-ai construit și gândește-te la ce îmbunătățiri ai vrea să aplici. Acum folosește tehnica self-refine pentru a aplica schimbările propuse. Ce crezi, a fost rezultatul mai bun sau mai rău?

## Treabă grozavă! Continuă să înveți

După ce ai terminat această lecție, verifică colecția noastră [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pentru a-ți continua dezvoltarea cunoștințelor despre Generative AI!

Du-te la Lecția 6 unde vom aplica cunoștințele despre Prompt Engineering construind [aplicații de generare de text](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->