# Izrada naprednih upita

[![Izrada naprednih upita](../../../translated_images/hr/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Ponovimo neka saznanja iz prethodnog poglavlja:

> Inženjerstvo _upita_ postupak je kojim **usmjeravamo model prema relevantnijim odgovorima** davanjem korisnijih uputa ili konteksta.

Postoje i dva koraka u pisanju upita: sastavljanje upita pružanjem relevantnog konteksta i _optimizacija_, odnosno postupno poboljšavanje upita.

Dosad smo stekli osnovno razumijevanje pisanja upita, no trebamo proučiti temu detaljnije. U ovom ćete poglavlju prijeći s isprobavanja različitih upita na razumijevanje zašto je jedan upit bolji od drugoga. Naučit ćete sastavljati upite primjenom osnovnih tehnika koje se mogu primijeniti na bilo koji LLM.

## Uvod

U ovom ćemo poglavlju obraditi sljedeće teme:

- Proširite znanje o inženjerstvu upita primjenom različitih tehnika na svoje upite.
- Konfiguriranje upita za variranje izlaznih rezultata.

## Ciljevi učenja

Nakon završetka ove lekcije moći ćete:

- Primijeniti tehnike inženjerstva upita kojima se poboljšavaju rezultati upita.
- Sastavljati upite s raznolikim ili determinističkim rezultatima.

## Inženjerstvo upita

Inženjerstvo upita postupak je izrade upita koji će dati željeni rezultat. Inženjerstvo upita obuhvaća više od samog pisanja tekstualnog upita. To nije inženjerska disciplina, već skup tehnika koje možete primijeniti da biste dobili željeni rezultat.

### Primjer upita

Uzmimo jednostavan upit poput ovoga:

> Sastavi 10 pitanja o zemljopisu.

U ovom upitu zapravo primjenjujete skup različitih tehnika sastavljanja upita.

Raščlanimo ga.

- **Kontekst**, navodite da bi se trebao odnositi na „zemljopis”.
- **Ograničavanje izlaznog rezultata**, želite najviše 10 pitanja.

### Ograničenja jednostavnog sastavljanja upita

Možda ćete dobiti željeni rezultat, a možda i ne. Dobit ćete sastavljena pitanja, no zemljopis je široka tema i možda nećete dobiti ono što želite iz sljedećih razloga:

- **Široka tema**, ne znate hoće li se pitanja odnositi na države, glavne gradove, rijeke i slično.
- **Oblikovanje**, što ako želite da pitanja budu oblikovana na određeni način?

Kao što vidite, pri sastavljanju upita treba uzeti u obzir mnogo toga.

Dosad smo vidjeli primjer jednostavnog upita, no generativna umjetna inteligencija može učiniti mnogo više kako bi pomogla ljudima u različitim ulogama i djelatnostima. Zatim ćemo istražiti nekoliko osnovnih tehnika.

### Tehnike sastavljanja upita

Najprije moramo razumjeti da je sastavljanje upita _emergentno_ svojstvo LLM-a, što znači da to nije značajka ugrađena u model, već nešto što otkrivamo dok ga upotrebljavamo.

Postoje neke osnovne tehnike koje možemo upotrijebiti za sastavljanje upita za LLM. Istražimo ih.

- **Sastavljanje upita bez primjera**, ovo je najosnovniji oblik sastavljanja upita. Riječ je o jednom upitu kojim se od LLM-a traži odgovor isključivo na temelju njegovih podataka za učenje.
- **Sastavljanje upita s nekoliko primjera**, ovim se oblikom sastavljanja upita LLM usmjerava tako što mu se pruži jedan ili više primjera na koje se može osloniti pri generiranju odgovora.
- **Lanac razmišljanja**, ovim se oblikom sastavljanja upita LLM-u govori kako da problem raščlani na korake.
- **Generirano znanje**, da biste poboljšali odgovor na upit, uz upit možete dodatno navesti generirane činjenice ili znanje.
- **Od jednostavnog prema složenom**, poput lanca razmišljanja, ova se tehnika temelji na raščlanjivanju problema na niz koraka, a zatim se od modela traži da ih izvede redom.
- **Samostalno poboljšavanje**, ovom se tehnikom kritizira izlazni rezultat LLM-a, a zatim se od njega traži da ga poboljša.
- **Majevtičko sastavljanje upita**. Ovdje želite osigurati da LLM odgovori točno, pa od njega tražite da objasni različite dijelove odgovora. To je oblik samostalnog poboljšavanja.

### Sastavljanje upita bez primjera

Ovaj je način sastavljanja upita vrlo jednostavan i sastoji se od samo jednog upita. Vjerojatno ćete se njime služiti dok počinjete učiti o LLM-ovima. Evo primjera:

- Upit: „Što je algebra?”
- Odgovor: „Algebra je grana matematike koja proučava matematičke simbole i pravila za rukovanje tim simbolima.”

### Sastavljanje upita s nekoliko primjera

Ovaj način sastavljanja upita pomaže modelu tako što uz zahtjev navodi nekoliko primjera. Sastoji se od jednog upita s dodatnim podacima specifičnima za zadatak. Evo primjera:

- Upit: „Napiši pjesmu u Shakespeareovu stilu. Evo nekoliko primjera Shakespeareovih soneta:
  Sonet 18: „Hoću li te usporediti s ljetnim danom? Ti si ljepši i blaži...”
  Sonet 116: „Neka ne bude zapreka spajanju vjernih srca. Ljubav nije ljubav ako se mijenja kad se promjena pojavi...”
  Sonet 132: „Volim tvoje oči, koje me, sažalijevajući me, znajući da me tvoje srce muči prezirom...”
  A sada napiši sonet o ljepoti mjeseca.”
- Odgovor: „Na nebu mjesec nježno blista, srebrnom svjetlošću koja blago miluje...”

Primjeri LLM-u pružaju kontekst, oblik ili stil željenog izlaznog rezultata. Pomažu modelu da razumije konkretan zadatak i generira točnije i relevantnije odgovore.

### Lanac razmišljanja

Lanac razmišljanja vrlo je zanimljiva tehnika jer LLM vodi kroz niz koraka. Ideja je dati upute LLM-u na način koji mu pomaže razumjeti kako nešto učiniti. Pogledajmo sljedeći primjer s lancem razmišljanja i bez njega:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM odgovara s 5, što nije točno. Točan je odgovor 1 jabuka, prema izračunu (5 -3 -2 + 1 = 1).

Kako onda možemo naučiti LLM da to ispravno učini?

Isprobajmo lanac razmišljanja. Primjena lanca razmišljanja znači:

1. Dati LLM-u sličan primjer.
1. Prikazati izračun i objasniti kako ga ispravno izvesti.
1. Navesti izvorni upit.

Ovako:

- Upit: „Lisa ima 7 jabuka, baci 1 jabuku, da 4 jabuke Bartu, a Bart joj vrati jednu:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice ima 5 jabuka, baci 3 jabuke, da 2 Bobu, a Bob joj vrati jednu. Koliko jabuka ima Alice?”
  Odgovor: 1

Primijetite da pišemo znatno dulje upite s dodatnim primjerom i izračunom, a zatim navodimo izvorni upit te dolazimo do točnog odgovora 1.

Kao što vidite, lanac razmišljanja vrlo je moćna tehnika.

### Generirano znanje

Često pri sastavljanju upita želite upotrijebiti podatke vlastite tvrtke. Dio upita trebao bi se temeljiti na podacima tvrtke, a drugi dio trebao bi biti sam upit koji vas zanima.

Primjerice, ako se bavite osiguranjem, upit bi mogao izgledati ovako:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Iznad vidite kako se upit sastavlja pomoću predloška. Predložak sadrži nekoliko varijabli označenih s `{{variable}}`, koje će biti zamijenjene stvarnim vrijednostima iz API-ja tvrtke.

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

Pokretanjem ovog upita kroz LLM dobit ćete odgovor poput ovoga:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Kao što vidite, predlaže se i životno osiguranje, a to ne bi trebalo biti slučaj. Ovaj rezultat pokazuje da trebamo optimizirati upit tako da jasnije navedemo što može uključivati. Nakon malo _pokušaja i pogrešaka_, dolazimo do sljedećeg upita:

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

Primijetite da dodavanje riječi _vrsta_ i _cijena_ te upotreba ključne riječi _ograniči_ pomažu LLM-u da razumije što želimo.

Sada dobivamo sljedeći odgovor:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Svrha ovog primjera bila je pokazati da čak i kada upotrebljavamo osnovnu tehniku poput _generiranog znanja_, u većini slučajeva i dalje trebamo optimizirati upit da bismo dobili željeni rezultat.

### Od jednostavnog prema složenom

Ideja sastavljanja upita od jednostavnog prema složenom jest raščlaniti veći problem na potprobleme. Tako pomažete usmjeriti LLM da „riješi” veći problem. Dobar primjer može biti znanost o podacima, gdje od LLM-a možete zatražiti da problem podijeli ovako:

> Upit: Kako provesti analizu podataka u 5 koraka?

AI pomoćnik odgovara:

1. Prikupiti podatke
1. Očistiti podatke
1. Analizirati podatke
1. Prikazati podatke na grafu
1. Predstaviti podatke

### Samostalno poboljšavanje i kritička procjena rezultata

Ne možete vjerovati izlaznim rezultatima generativne umjetne inteligencije i LLM-ova. Morate ih provjeriti. Naposljetku, LLM vam samo iznosi ono što je najvjerojatnije sljedeće za reći, a ne ono što je točno. Zato je dobro zatražiti od LLM-a da kritički procijeni vlastiti odgovor, što nas dovodi do tehnike samostalnog poboljšavanja.

Postupak se sastoji od sljedećih koraka:

1. Početni upit kojim se od LLM-a traži rješenje problema
1. LLM odgovara
1. Kritički procjenjujete odgovor i tražite od AI-ja da ga poboljša
1. LLM ponovno odgovara, ovaj put uzimajući u obzir kritiku i predlažući rješenja do kojih je došao

Ovaj postupak možete ponavljati koliko god puta želite.

Evo primjera primjene ove tehnike:

> Upit: „Izradi Python Web API s rutama products i customers”

Odgovor AI-ja:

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

> Upit: predloži 3 poboljšanja prethodnog koda

Odgovor AI-ja:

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

Kao što vidite, prethodni odgovor AI-ja poboljšava prvi predloženi kod zahvaljujući kritičkoj procjeni prvog odgovora.

### Majevtičko sastavljanje upita

Majevtičko sastavljanje upita slična je tehnika samostalnom poboljšavanju, no više se usredotočuje na traženje od LLM-a da sam sebe objasni. Cilj je smanjiti nedosljednosti u izlaznom rezultatu LLM-a i tako osigurati da dođe do točnog odgovora. Slijedite ovaj postupak:

1. Zatražite od LLM-a da odgovori na pitanje
1. Za svaki dio odgovora zatražite od LLM-a da ga detaljnije objasni.
1. Ako postoje nedosljednosti, odbacite nedosljedne dijelove.

Ponavljajte 2. i 3. korak dok ne prođete sve dijelove i ne budete zadovoljni odgovorom.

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

Navedeno je 5 koraka, no možemo li utvrditi jesu li točni? Zatražimo od LLM-a da objasni svaki korak:

> upit: Detaljnije objasni prvi korak. Koji su konkretni rizici povezani s pandemijom?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

U ovom trenutku želimo biti sigurni da je LLM u pravu, pa tražimo da detaljnije objasni prvi rizik i nadamo se da je to u skladu s prethodnim odgovorom:

> upit: Koji je najveći rizik u pandemiji i zašto?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Koja su dva najveća rizika u pandemiji?

```text
The two biggest risks are loss of life and loss of business.
```

U ovom je trenutku LLM dosljedan i navodi „život” i „poslovanje” kao dva glavna rizika. Sada možemo prijeći na sljedeći korak s prilično velikim povjerenjem. Ipak, ne bismo trebali slijepo vjerovati LLM-u; izlazni rezultat uvijek trebamo provjeriti.

## Variranje izlaznog rezultata

LLM-ovi su po svojoj prirodi nedeterministički, što znači da ćete svaki put kada pokrenete isti upit dobiti drukčije rezultate. Primjerice, isprobajte sljedeći upit:

> „Generiraj kôd za Python Web API”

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

Ponovnim pokretanjem istog upita dobiva se malo drukčiji odgovor:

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

> Je li, dakle, variranje izlaznog rezultata problem?

Ovisi o tome što pokušavate postići. Ako želite konkretan odgovor, onda jest problem. Ako vam odgovara raznolik rezultat, poput upita „Generiraj bilo koja 3 pitanja o zemljopisu”, onda nije problem.

### Upotreba temperature za variranje izlaznog rezultata

U redu, odlučili smo ograničiti izlazni rezultat kako bi bio predvidljiviji, odnosno determinističkiji. Kako to učiniti?

Temperatura je vrijednost između 0 i 1, pri čemu je 0 najdeterminističkija, a 1 najraznolikija vrijednost. Zadana je vrijednost 0,7. Pogledajmo što se događa pri dvama pokretanjima istog upita s temperaturom postavljenom na 0,1:

> „Generiraj kôd za Python Web API”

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

Razlika između ovih dvaju izlaznih rezultata vrlo je mala. Pokušajmo sada suprotno i postavimo temperaturu na 0,9:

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

i drugi pokušaj s vrijednošću temperature 0,9:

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

Kao što vidite, rezultati se više ne bi mogli razlikovati.

> Imajte na umu da možete mijenjati i druge parametre kako biste varirali izlazni rezultat, primjerice top-k, top-p, kaznu za ponavljanje, kaznu za duljinu i kaznu za raznolikost, no oni nisu obuhvaćeni ovim nastavnim programom.

## Dobre prakse

Postoje mnoge prakse koje možete primijeniti kako biste pokušali dobiti ono što želite. Kako budete sve više koristili prompting, pronaći ćete vlastiti stil.

Osim tehnika koje smo obradili, postoje i neke dobre prakse koje treba uzeti u obzir pri promptingu LLM-a.

Evo nekoliko dobrih praksi koje treba uzeti u obzir:

- **Navedite kontekst**. Kontekst je važan; što više pojedinosti navedete, primjerice o domeni, temi itd., to bolje.
- Ograničite izlaz. Ako želite određeni broj stavki ili određenu duljinu, navedite to.
- **Navedite i što želite i kako to želite**. Ne zaboravite navesti i što želite i kako to želite, na primjer: "Izradite web API u Pythonu s rutama products i customers te ga podijelite u 3 datoteke".
- **Koristite predloške**. Često ćete htjeti obogatiti svoje promptove podacima iz svoje tvrtke. Za to upotrijebite predloške. Predlošci mogu sadržavati varijable koje zamjenjujete stvarnim podacima.
- **Pišite ispravno**. LLM-ovi vam mogu dati točan odgovor, ali ako pišete ispravno, dobit ćete bolji odgovor.

## Zadatak

U korijenskom direktoriju repozitorija instalirajte ovisnosti za Flaskov zadatak i referentno rješenje.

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

Upotrijebite AI asistenta kao što su GitHub Copilot ili ChatGPT i primijenite tehniku "self-refine" kako biste poboljšali kod.

## Rješenje

Pokušajte riješiti zadatak dodavanjem odgovarajućih promptova u kod.

> [!TIP]
> Sročite prompt kojim ćete zatražiti da ga poboljša; dobro je ograničiti broj poboljšanja. Možete zatražiti i poboljšanje na određeni način, primjerice u pogledu arhitekture, performansi, sigurnosti itd.

[Rješenje](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Nakon što zaustavite poslužitelj početnog projekta, pokrenite rješenje u istom Pythonovu okruženju.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Provjera znanja

Zašto bih koristio prompting s lancem razmišljanja? Prikažite 1 točan odgovor i 2 netočna odgovora.

1. Kako bi se LLM naučio rješavati problem.
1. B, Kako bi se LLM naučio pronalaziti pogreške u kodu.
1. C, Kako bi se LLM-u zadalo da smisli različita rješenja.

A: 1, jer se lanac razmišljanja odnosi na pokazivanje LLM-u kako riješiti problem davanjem niza koraka, sličnih problema i načina na koji su riješeni.

## 🚀 Izazov

Upravo ste u zadatku upotrijebili tehniku self-refine. Uzmite bilo koji program koji ste izradili i razmislite o poboljšanjima koja biste željeli primijeniti. Zatim tehnikom self-refine primijenite predložene izmjene. Što mislite o rezultatu: je li bolji ili lošiji?

## Odlično odrađeno! Nastavite učiti

Nakon što završite ovu lekciju, pogledajte našu [kolekciju sadržaja za učenje generativne umjetne inteligencije](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) kako biste nastavili produbljivati svoje znanje o generativnoj umjetnoj inteligenciji!

Prijeđite na lekciju 6, u kojoj ćemo primijeniti svoje znanje o prompt engineeringu tako što ćemo izrađivati [aplikacije za generiranje teksta](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->