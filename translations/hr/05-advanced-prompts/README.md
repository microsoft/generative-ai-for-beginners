# Izrada naprednih upita

[![Izrada naprednih upita](../../../translated_images/hr/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Ponovimo neke zaključke iz prethodnog poglavlja:

> _Inženjering_ upita postupak je kojim **usmjeravamo model prema relevantnijim odgovorima** davanjem korisnijih uputa ili konteksta.

Postoje i dva koraka u pisanju upita: sastavljanje upita pružanjem relevantnog konteksta i _optimizacija_, odnosno postupno poboljšavanje upita.

U ovom trenutku imamo osnovno razumijevanje pisanja upita, ali moramo ići dublje. U ovom ćete poglavlju prijeći od isprobavanja raznih upita do razumijevanja zašto je jedan upit bolji od drugoga. Naučit ćete sastavljati upite primjenom nekih osnovnih tehnika koje se mogu primijeniti na bilo koji LLM.

## Uvod

U ovom ćemo poglavlju obraditi sljedeće teme:

- Proširite svoje znanje o inženjeringu upita primjenom različitih tehnika na svoje upite.
- Konfiguriranje upita za mijenjanje izlaza.

## Ciljevi učenja

Nakon što završite ovu lekciju, moći ćete:

- Primijeniti tehnike inženjeringa upita kojima se poboljšava rezultat upita.
- Postavljati upite tako da odgovori budu raznoliki ili deterministički.

## Inženjering upita

Inženjering upita postupak je stvaranja upita koji će proizvesti željeni rezultat. Inženjering upita obuhvaća više od samog pisanja tekstualnog upita. Inženjering upita nije inženjerska disciplina, već skup tehnika koje možete primijeniti da biste dobili željeni rezultat.

### Primjer upita

Uzmimo jednostavan upit poput ovoga:

> Generiraj 10 pitanja iz geografije.

U ovom upitu zapravo primjenjujete skup različitih tehnika zadavanja upita.

Raščlanimo ga.

- **Kontekst**: navodite da se upit treba odnositi na „geografiju”.
- **Ograničavanje izlaza**: želite najviše 10 pitanja.

### Ograničenja jednostavnog zadavanja upita

Možda ćete dobiti željeni rezultat, a možda i ne. Dobit ćete generirana pitanja, ali geografija je široka tema i možda nećete dobiti ono što želite zbog sljedećih razloga:

- **Široka tema**: ne znate hoće li pitanja biti o državama, glavnim gradovima, rijekama i tako dalje.
- **Format**: što ako želite da pitanja budu oblikovana na određeni način?

Kao što vidite, pri stvaranju upita treba uzeti u obzir mnogo toga.

Dosad smo vidjeli primjer jednostavnog upita, ali generativna umjetna inteligencija može učiniti mnogo više kako bi pomogla ljudima u raznim ulogama i djelatnostima. U nastavku ćemo istražiti neke osnovne tehnike.

### Tehnike zadavanja upita

Prije svega, moramo razumjeti da je zadavanje upita _emergentno_ svojstvo LLM-a, što znači da to nije značajka ugrađena u model, već nešto što otkrivamo dok se služimo modelom.

Postoje neke osnovne tehnike kojima možemo zadavati upite LLM-u. Istražimo ih.

- **Zadavanje upita bez primjera (zero-shot)** najosnovniji je oblik zadavanja upita. Riječ je o jednom upitu kojim se od LLM-a traži odgovor isključivo na temelju podataka na kojima je treniran.
- **Zadavanje upita s nekoliko primjera (few-shot)** vrsta je zadavanja upita koja usmjerava LLM tako da mu pruža jedan ili više primjera na koje se može osloniti pri generiranju odgovora.
- **Lanac misli (chain-of-thought)** vrsta je zadavanja upita kojom se LLM-u govori kako raščlaniti problem na korake.
- **Generirano znanje**: da biste poboljšali odgovor na upit, uz upit možete pružiti dodatne generirane činjenice ili znanje.
- **Od jednostavnijeg prema složenijem**: poput lanca misli, ova se tehnika temelji na raščlanjivanju problema na niz koraka, a zatim na traženju da se ti koraci izvedu redom.
- **Samopoboljšanje**: ova se tehnika temelji na kritičkoj procjeni izlaza LLM-a i traženju da ga poboljša.
- **Majeutičko zadavanje upita**. Cilj je osigurati da je odgovor LLM-a točan, pa od njega tražite da objasni različite dijelove odgovora. Ovo je oblik samopoboljšanja.

### Zadavanje upita bez primjera

Ovaj je način zadavanja upita vrlo jednostavan i sastoji se od jednog upita. Vjerojatno se upravo ovom tehnikom služite dok tek počinjete učiti o LLM-ovima. Evo primjera:

- Upit: „Što je algebra?”
- Odgovor: „Algebra je grana matematike koja proučava matematičke simbole i pravila za manipuliranje tim simbolima.”

### Zadavanje upita s nekoliko primjera

Ovaj način zadavanja upita pomaže modelu tako što uz zahtjev pruža nekoliko primjera. Sastoji se od jednog upita s dodatnim podacima specifičnima za zadatak. Evo primjera:

- Upit: „Napiši pjesmu u Shakespeareovu stilu. Evo nekoliko primjera Shakespeareovih soneta.:
  Sonet 18: 'Usporedit ću te s ljetnim danom? Ljepši si i blaži od njega...'
  Sonet 116: 'Ne stavljaj zapreke u brak vjernih duša. Ljubav nije ljubav ako se mijenja kad se promjena pojavi...'
  Sonet 132: 'Volim tvoje oči, a one, kao da me sažalijevaju, znajući da mi srce mučiš prezirom,...'
  Sada napiši sonet o ljepoti mjeseca.”
- Odgovor: „Na nebu mjesec blago sja, srebrnim sjajem što nježnošću obasjava,...”

Primjeri pružaju LLM-u kontekst, format ili stil željenog izlaza. Pomažu modelu da razumije konkretan zadatak i generira točnije i relevantnije odgovore.

### Lanac misli

Lanac misli vrlo je zanimljiva tehnika jer se temelji na vođenju LLM-a kroz niz koraka. Ideja je dati LLM-u upute na način koji mu omogućuje da razumije kako nešto učiniti. Razmotrite sljedeći primjer, s lancem misli i bez njega:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM odgovara s 5, što je netočno. Točan je odgovor 1 jabuka, prema izračunu (5 -3 -2 + 1 = 1).

Kako onda možemo naučiti LLM da to ispravno učini?

Isprobajmo lanac misli. Primjena lanca misli znači:

1. Dati LLM-u sličan primjer.
1. Prikazati izračun i objasniti kako ga ispravno izvesti.
1. Navesti izvorni upit.

Evo kako:

- Upit: „Lisa ima 7 jabuka, baci 1 jabuku, da Bartu 4 jabuke, a Bart joj jednu vrati:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice ima 5 jabuka, baci 3 jabuke, da Bobu 2, a Bob joj jednu vrati. Koliko jabuka ima Alice?”
  Odgovor: 1

Primijetite da pišemo znatno duže upite s još jednim primjerom i izračunom, a zatim navodimo izvorni upit te dolazimo do točnog odgovora 1.

Kao što vidite, lanac misli vrlo je moćna tehnika.

### Generirano znanje

Kad sastavljate upit, često ga želite sastaviti koristeći podatke vlastite tvrtke. Želite da jedan dio upita dolazi iz tvrtke, a da drugi dio bude sam upit koji vas zanima.

Primjerice, ako se bavite osiguranjem, vaš upit može izgledati ovako:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Kao što vidite, upit je sastavljen pomoću predloška. Predložak sadrži nekoliko varijabli, označenih s `{{variable}}`, koje će biti zamijenjene stvarnim vrijednostima iz API-ja tvrtke.

Evo primjera kako bi upit mogao izgledati nakon što se varijable zamijene sadržajem iz vaše tvrtke:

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

Prosljeđivanjem ovog upita LLM-u dobit ćemo odgovor poput ovoga:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Kao što vidite, predlaže i životno osiguranje, što ne bi smio učiniti. Taj rezultat pokazuje da moramo optimizirati upit tako da ga izmijenimo i jasnije navedemo što smije dopustiti. Nakon nekoliko _pokušaja i pogrešaka_ dolazimo do sljedećeg upita:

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

Primijetite da dodavanje riječi _type_ i _cost_, kao i uporaba ključne riječi _restrict_, pomažu LLM-u da razumije što želimo.

Sada dobivamo sljedeći odgovor:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Svrha ovog primjera bila je pokazati da, iako se služimo osnovnom tehnikom poput _generiranog znanja_, u većini slučajeva i dalje moramo optimizirati upit da bismo dobili željeni rezultat.

### Od jednostavnijeg prema složenijem

Ideja zadavanja upita od jednostavnijeg prema složenijem jest raščlaniti veći problem na manje potprobleme. Tako pomažete usmjeriti LLM i pokazujete mu kako „svladati” veći problem. Dobar primjer može biti znanost o podacima, gdje možete tražiti od LLM-a da podijeli problem ovako:

> Upit: Kako provoditi znanost o podacima u 5 koraka?

Vaš će AI pomoćnik odgovoriti ovako:

1. Prikupiti podatke
1. Očistiti podatke
1. Analizirati podatke
1. Prikazati podatke grafički
1. Predstaviti podatke

### Samopoboljšanje: kritička procjena rezultata

Generativnoj umjetnoj inteligenciji i LLM-ovima ne možete vjerovati na riječ. Morate provjeriti njihov izlaz. Naposljetku, LLM vam samo prikazuje ono što je najvjerojatnije sljedeće za reći, a ne ono što je točno. Zato je dobro tražiti od LLM-a da kritički procijeni vlastiti odgovor, što nas dovodi do tehnike samopoboljšanja.

Postupak se sastoji od sljedećih koraka:

1. Početni upit kojim se od LLM-a traži da riješi problem
1. LLM odgovara
1. Kritički procjenjujete odgovor i tražite od umjetne inteligencije da ga poboljša
1. LLM ponovno odgovara, ovaj put uzimajući u obzir kritiku i predlažući rješenja do kojih je došao

Ovaj postupak možete ponavljati koliko god puta želite.

Evo primjera primjene ove tehnike:

> Upit: „Izradi Python Web API s rutama za proizvode i kupce”

Odgovor umjetne inteligencije:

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

> Upit: predloži 3 poboljšanja gornjeg koda

Odgovor umjetne inteligencije:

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

Kao što vidite, gornji odgovor umjetne inteligencije poboljšava prvi predloženi kod zahvaljujući kritičkoj procjeni prvog odgovora.

### Majeutičko zadavanje upita

Majeutičko zadavanje upita tehnika je slična samopoboljšanju, ali više se temelji na traženju od LLM-a da objasni vlastiti odgovor. Cilj je smanjiti nedosljednosti u izlazu LLM-a kako bi se osiguralo da dođe do točnog odgovora. Postupak je sljedeći:

1. Zatražite od LLM-a da odgovori na pitanje
1. Za svaki dio odgovora zatražite od LLM-a da ga detaljnije objasni.
1. Ako postoje nedosljednosti, odbacite nedosljedne dijelove.

Ponavljajte 2. i 3. korak dok ne obradite sve dijelove i budete zadovoljni odgovorom.

Evo primjera upita:

> upit: Kako mogu izraditi krizni plan za ublažavanje pandemije u 5 koraka?
> Odgovor LLM-a:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Utvrdio je 5 koraka, ali možemo li odrediti je li to točno? Zatražimo od LLM-a da objasni svaki korak:

> upit: Detaljnije objasni prvi korak; koji su rizici pandemije?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

U ovom trenutku želimo biti sigurni da je LLM u pravu, pa tražimo da detaljnije objasni prvi rizik i nadamo se da je objašnjenje dosljedno prethodnom odgovoru:

> upit: Koji je najveći rizik tijekom pandemije i zašto?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Koja su dva najveća rizika tijekom pandemije?

```text
The two biggest risks are loss of life and loss of business.
```

U ovom je trenutku LLM dosljedan i navodi „život” i „poslovanje” kao dva najveća rizika. Sada možemo prijeći na sljedeći korak i biti prilično sigurni. Ipak, LLM-u ne bismo smjeli slijepo vjerovati; uvijek trebamo provjeriti izlaz.

## Mijenjanje izlaza

LLM-ovi su po svojoj prirodi nedeterministički, što znači da ćete svaki put kad pokrenete isti upit dobiti različite rezultate. Pokušajte, primjerice, sa sljedećim upitom:

> „Generiraj kod za Python Web API”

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

Ponovnim pokretanjem istog upita generira se malo drukčiji odgovor:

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

> Je li onda raznolik izlaz problem?

Ovisi o tome što pokušavate učiniti. Ako želite konkretan odgovor, onda je to problem. Ako vam odgovara raznolik izlaz, primjerice „Generiraj bilo koja 3 pitanja iz geografije”, onda to nije problem.

### Mijenjanje izlaza pomoću temperature

Dobro, odlučili smo da želimo ograničiti izlaz kako bi bio predvidljiviji, odnosno determinističkiji. Kako to učiniti?

Temperatura je vrijednost između 0 i 1, pri čemu je 0 najdeterminističkija vrijednost, a 1 najraznolikija. Zadana je vrijednost 0.7. Pogledajmo što se dogodi kad dvaput pokrenemo isti upit s temperaturom postavljenom na 0.1:

> „Generiraj kod za Python Web API”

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

Ponovnim pokretanjem upita dobivamo sljedeći rezultat:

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

Između ova dva izlaza postoji samo mala razlika. Ovaj put učinimo suprotno i postavimo temperaturu na 0.9:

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

a ovo je drugi pokušaj s vrijednošću temperature 0.9:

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

Kao što vidite, rezultati se ne mogu više razlikovati.

> Napomena: postoje i drugi parametri kojima možete mijenjati izlaz, poput top-k, top-p, kazne za ponavljanje, kazne za duljinu i kazne za raznolikost, ali oni nisu obuhvaćeni ovim nastavnim programom.

## Dobre prakse

Postoje mnoge prakse koje možete primijeniti kako biste pokušali dobiti ono što želite. Kako budete sve više koristili promptove, pronaći ćete vlastiti stil.

Osim tehnika koje smo obradili, postoje neke dobre prakse koje treba uzeti u obzir pri sastavljanju promptova za LLM.

Evo nekoliko dobrih praksi koje treba uzeti u obzir:

- **Navedite kontekst**. Kontekst je važan; što više toga možete navesti, primjerice područje, temu itd., to bolje.
- Ograničite izlaz. Ako želite određeni broj stavki ili određenu duljinu, navedite to.
- **Navedite i što želite i kako to želite**. Ne zaboravite navesti i što želite i kako to želite, na primjer: "Izradite Python Web API s rutama products i customers, podijelite ga u 3 datoteke".
- **Koristite predloške**. Često ćete htjeti obogatiti svoje promptove podacima iz svoje tvrtke. Za to koristite predloške. Predlošci mogu sadržavati varijable koje zamjenjujete stvarnim podacima.
- **Pravilno pišite**. LLM-ovi vam mogu dati točan odgovor, ali ako pravilno pišete, dobit ćete bolji odgovor.

## Zadatak

U korijenskom direktoriju repozitorija instalirajte ovisnosti za zadatak s Flaskom i referentno rješenje.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Pokrenite početni projekt iz korijenskog direktorija repozitorija.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Evo koda u Pythonu koji pokazuje kako izraditi jednostavan API pomoću Flaska:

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

Upotrijebite AI asistenta kao što su GitHub Copilot ili ChatGPT i primijenite tehniku „self-refine” kako biste poboljšali kod.

## Rješenje

Pokušajte riješiti zadatak dodavanjem odgovarajućih promptova u kod.

> [!TIP]
> Sastavite prompt kojim ćete zatražiti poboljšanje; dobro je ograničiti broj poboljšanja. Možete zatražiti i poboljšanje na određeni način, primjerice u pogledu arhitekture, performansi, sigurnosti itd.

[Rješenje](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Nakon zaustavljanja početnog poslužitelja, pokrenite rješenje u istom Pythonovu okruženju.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Provjera znanja

Zašto bih koristio promptiranje pomoću lanca misli? Pokaži mi 1 točan odgovor i 2 netočna odgovora.

1. Kako bi se LLM naučio riješiti problem.
1. B, Kako bi se LLM naučio pronaći pogreške u kodu.
1. C, Kako bi se LLM-u dalo uputu da smisli različita rješenja.

O: 1, jer se lanac misli odnosi na to da se LLM-u pokaže kako riješiti problem tako da mu se pruži niz koraka te slični problemi i načini na koje su riješeni.

## 🚀 Izazov

Upravo ste primijenili tehniku self-refine u zadatku. Odaberite bilo koji program koji ste izradili i razmislite koja biste poboljšanja željeli primijeniti. Zatim tehnikom self-refine primijenite predložene promjene. Što mislite o rezultatu — je li bolji ili lošiji?

## Odlično! Nastavite učiti

Nakon što završite ovu lekciju, posjetite našu [zbirku materijala za učenje o generativnoj umjetnoj inteligenciji](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) kako biste nastavili usavršavati svoje znanje o generativnoj umjetnoj inteligenciji!

Prijeđite na lekciju 6, gdje ćemo primijeniti svoje znanje o inženjerstvu promptova tako što ćemo [izraditi aplikacije za generiranje teksta](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->