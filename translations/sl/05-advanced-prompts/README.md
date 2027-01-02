# Ustvarjanje naprednih pozivov

[![Ustvarjanje naprednih pozivov](../../../translated_images/sl/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Povzemimo nekaj spoznanj iz prejšnjega poglavja:

> Pozivno _inženirstvo_ je postopek, s katerim **model usmerjamo k ustreznejšim odgovorom** tako, da mu podamo uporabnejša navodila ali kontekst.

Pri pisanju pozivov sta tudi dva koraka: sestavljanje poziva z zagotavljanjem ustreznega konteksta in _optimizacija_, oziroma postopno izboljševanje poziva.

Zdaj že nekoliko razumemo, kako pisati pozive, vendar se moramo poglobiti. V tem poglavju boste preizkušanje različnih pozivov nadgradili z razumevanjem, zakaj je en poziv boljši od drugega. Naučili se boste sestavljati pozive po nekaterih osnovnih tehnikah, ki jih lahko uporabite pri katerem koli LLM.

## Uvod

V tem poglavju bomo obravnavali naslednje teme:

- Razširite svoje znanje o pozivnem inženirstvu z uporabo različnih tehnik pri svojih pozivih.
- Konfigurirajte pozive tako, da se bo rezultat spreminjal.

## Cilji učenja

Po zaključku te lekcije boste znali:

- Uporabljati tehnike pozivnega inženirstva, ki izboljšajo rezultate vaših pozivov.
- Uporabljati pozive, ki dajejo raznolike ali deterministične rezultate.

## Pozivno inženirstvo

Pozivno inženirstvo je postopek ustvarjanja pozivov, ki dajo želeni rezultat. V pozivnem inženirstvu gre za več kot le pisanje besedilnega poziva. Pozivno inženirstvo ni inženirska disciplina, temveč bolj nabor tehnik, ki jih lahko uporabite za doseganje želenega rezultata.

### Primer poziva

Vzemimo preprost poziv, kot je ta:

> Ustvari 10 vprašanj o geografiji.

V tem pozivu pravzaprav uporabljate nabor različnih tehnik pozivanja.

Razčlenimo ga.

- **Kontekst**, določite, da naj bo tema »geografija«.
- **Omejevanje rezultata**, želite največ 10 vprašanj.

### Omejitve preprostega pozivanja

Želenega rezultata morda ne boste dobili. Vprašanja bodo ustvarjena, vendar je geografija obsežna tema in morda ne boste dobili tistega, kar želite, zaradi naslednjih razlogov:

- **Obsežna tema**, ne veste, ali bodo vprašanja o državah, glavnih mestih, rekah in podobnem.
- **Oblika**, kaj pa, če želite, da so vprašanja oblikovana na določen način?

Kot lahko vidite, je pri ustvarjanju pozivov treba upoštevati marsikaj.

Do zdaj smo videli primer preprostega poziva, vendar lahko generativna umetna inteligenca pomaga ljudem v različnih poklicih in panogah še veliko bolj. Zdaj si oglejmo nekaj osnovnih tehnik.

### Tehnike pozivanja

Najprej moramo razumeti, da je pozivanje _nastajajoča_ lastnost LLM, kar pomeni, da ne gre za funkcijo, vgrajeno v model, temveč za nekaj, kar odkrijemo med njegovo uporabo.

Za pozivanje LLM lahko uporabimo nekaj osnovnih tehnik. Oglejmo si jih.

- **Pozivanje brez primerov**, to je najosnovnejša oblika pozivanja. Gre za en sam poziv, ki zahteva odgovor LLM zgolj na podlagi podatkov, na katerih je bil model naučen.
- **Pozivanje z nekaj primeri**, pri tej vrsti pozivanja LLM usmerjamo tako, da mu podamo enega ali več primerov, na katere se lahko opre pri oblikovanju odgovora.
- **Veriga misli**, pri tej vrsti pozivanja LLM povemo, kako naj problem razdeli na korake.
- **Ustvarjeno znanje**, za izboljšanje odgovora na poziv lahko poleg poziva podate tudi ustvarjena dejstva ali znanje.
- **Od manj zahtevnega k bolj zahtevnemu**, podobno kot pri verigi misli ta tehnika problem razdeli na več zaporednih korakov, nato pa od modela zahteva, da jih izvede po vrsti.
- **Samopopravljanje**, pri tej tehniki kritično ocenimo rezultat LLM in ga nato prosimo, naj ga izboljša.
- **Majevtično pozivanje**. Tu želimo zagotoviti, da je odgovor LLM pravilen, zato ga prosimo, naj pojasni različne dele odgovora. To je oblika samopopravljanja.

### Pozivanje brez primerov

Ta način pozivanja je zelo preprost in obsega en sam poziv. To tehniko verjetno uporabljate, ko se začnete učiti o LLM. Tukaj je primer:

- Poziv: »Kaj je algebra?«
- Odgovor: »Algebra je veja matematike, ki preučuje matematične simbole in pravila za ravnanje z njimi.«

### Pozivanje z nekaj primeri

Ta način pozivanja pomaga modelu tako, da mu poleg zahteve poda nekaj primerov. Sestavljen je iz enega poziva z dodatnimi podatki, specifičnimi za nalogo. Tukaj je primer:

- Poziv: »Napiši pesem v Shakespearovem slogu. Tukaj je nekaj primerov Shakespearovih sonetov:
  Sonet 18: 'Naj te primerjam z lepim poletnim dnem? Ti si lepša in milejša ...'
  Sonet 116: 'Naj ne ovirajo zakon prave ljubezni. Ljubezen ni ljubezen, če se spremeni, ko se sprememba zgodi ...'
  Sonet 132: 'Ljubim tvoje oči; ker se me usmilijo, vem, da mi tvoje srce zaničevanje povzroča ...'
  Zdaj napiši sonet o lepoti lune.«
- Odgovor: »Na nebu luna nežno zažari, v srebrni svetlobi milino razliva ...«

Primeri LLM zagotovijo kontekst, obliko ali slog želenega rezultata. Modelu pomagajo razumeti določeno nalogo ter ustvariti natančnejše in ustreznejše odgovore.

### Veriga misli

Veriga misli je zelo zanimiva tehnika, saj LLM vodi skozi zaporedje korakov. Ideja je, da LLM naročimo, kaj naj naredi, tako da razume, kako izvesti določeno nalogo. Oglejmo si naslednji primer, z uporabo verige misli in brez nje:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM odgovori 5, kar ni pravilno. Pravilen odgovor je 1 jabolko, kot kaže izračun (5 -3 -2 + 1 = 1).

Kako lahko torej LLM naučimo, da bo to naredil pravilno?

Preizkusimo verigo misli. Uporaba verige misli pomeni:

1. LLM podamo podoben primer.
1. Pokažemo izračun in pravilni postopek računanja.
1. Podamo izvirni poziv.

Takole:

- Poziv: »Lisa ima 7 jabolk, eno odvrže, 4 jabolka da Bartu, Bart pa ji eno vrne:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice ima 5 jabolk, 3 odvrže, 2 da Bobu, Bob pa ji eno vrne. Koliko jabolk ima Alice?«
  Odgovor: 1

Opazite, da napišemo precej daljše pozive z dodatnim primerom in izračunom, nato pa podamo izvirni poziv ter dobimo pravilen odgovor 1.

Kot lahko vidite, je veriga misli zelo zmogljiva tehnika.

### Ustvarjeno znanje

Ko želite sestaviti poziv, ga pogosto želite oblikovati na podlagi podatkov svojega podjetja. En del poziva naj izhaja iz podjetja, drugi pa naj vsebuje dejanski poziv, ki vas zanima.

Če na primer delate v zavarovalništvu, je lahko vaš poziv videti takole:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Zgoraj vidite, kako je poziv sestavljen s predlogo. V predlogi je več spremenljivk, označenih z `{{variable}}`, ki bodo nadomeščene z dejanskimi vrednostmi iz API-ja podjetja.

Tukaj je primer, kako bi lahko bil poziv videti, ko spremenljivke nadomestimo z vsebino iz vašega podjetja:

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

Če ta poziv pošljemo LLM, dobimo odgovor, kot je ta:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Kot lahko vidite, predlaga tudi življenjsko zavarovanje, česar ne bi smel. Ta rezultat kaže, da moramo poziv optimizirati in ga jasneje opredeliti glede tega, kaj je dovoljeno. Po nekaj poskusih _in napakah_, pridemo do naslednjega poziva:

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

Opazite, da dodatek _vrsta_ in _strošek_ ter uporaba ključne besede _omeji_ pomagata LLM razumeti, kaj želimo.

Zdaj dobimo naslednji odgovor:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Namen tega primera je bil pokazati, da moramo poziv v večini primerov še vedno optimizirati, da bi dosegli želeni rezultat, četudi uporabljamo osnovno tehniko, kot je _ustvarjeno znanje_, .

### Od manj zahtevnega k bolj zahtevnemu

Ideja pozivanja od manj zahtevnega k bolj zahtevnemu je razdeliti večji problem na podprobleme. Tako LLM usmerite, kako naj »osvoji« večji problem. Dober primer je podatkovna znanost, pri kateri lahko LLM naročite, naj problem razdeli takole:

> Poziv: Kako se podatkovne znanosti lotiti v 5 korakih?

Vaš pomočnik z umetno inteligenco odgovori:

1. Zberite podatke
1. Očistite podatke
1. Analizirajte podatke
1. Prikažite podatke
1. Predstavite podatke

### Samopopravljanje: kritična ocena rezultatov

Rezultatom generativne umetne inteligence in LLM ne morete zaupati. Preveriti jih morate. Navsezadnje vam LLM predstavi le naslednjo najverjetnejšo stvar, ki bi jo lahko povedal, ne pa nujno pravilnega odgovora. Zato je dobro, da LLM prosimo, naj kritično oceni svoj odgovor. To nas pripelje do tehnike samopopravljanja.

Postopek je naslednji:

1. Začetni poziv, v katerem LLM prosimo, naj reši problem
1. LLM odgovori
1. Odgovor kritično ocenite in umetno inteligenco prosite, naj ga izboljša
1. LLM znova odgovori, tokrat upošteva kritično oceno in predlaga rešitve, do katerih je prišel

Ta postopek lahko ponovite, kolikorkrat želite.

Tukaj je primer uporabe te tehnike:

> Poziv: »Ustvari spletni API v Pythonu s potmi products in customers«

Odgovor umetne inteligence:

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

> Poziv: predlagaj 3 izboljšave zgornje kode

Odgovor umetne inteligence:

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

Kot lahko vidite, umetna inteligenca v zgornjem odgovoru izboljša prvo predlagano kodo, ker smo kritično ocenili prvi odgovor.

### Majevtično pozivanje

Majevtično pozivanje je podobno samopopravljanju, vendar gre predvsem za to, da LLM prosimo, naj pojasni svoje odgovore. Cilj je zmanjšati neskladja v rezultatih LLM in tako zagotoviti, da pride do pravilnega odgovora. Potek dela je naslednji:

1. LLM prosite, naj odgovori na vprašanje
1. Za vsak del odgovora prosite LLM za podrobnejšo razlago.
1. Če opazite neskladja, izločite dele, ki si nasprotujejo.

Ponavljajte 2. in 3. korak, dokler ne pregledate vseh delov in niste zadovoljni z odgovorom.

Tukaj je primer poziva:

> poziv: Kako lahko v 5 korakih pripravim krizni načrt za blaženje pandemije?
> Odgovor LLM:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Model je določil 5 korakov, toda ali lahko ugotovimo, ali so pravilni? Prosimo LLM, naj pojasni vsak korak:

> poziv: Podrobneje pojasni prvi korak. Kakšna so podrobna tveganja pandemije?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

Zdaj se želimo prepričati, da je LLM pravilen, zato ga prosimo, naj podrobneje pojasni prvo tveganje, in upamo, da bo pojasnilo skladno z zgornjim odgovorom:

> poziv: Katero je največje tveganje med pandemijo in zakaj?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Kateri sta dve največji tveganji med pandemijo?

```text
The two biggest risks are loss of life and loss of business.
```

Na tej točki so odgovori LLM skladni; kot največji tveganji navaja »življenje« in »poslovanje«. Zdaj lahko nadaljujemo z naslednjim korakom in smo dokaj prepričani. Vendar LLM ne smemo slepo zaupati, ampak moramo rezultate vedno preveriti.

## Spreminjanje rezultatov

LLM so po naravi nedeterministični, kar pomeni, da boste ob vsakem zagonu istega poziva dobili različne rezultate. Poskusite na primer naslednji poziv:

> »Ustvari spletni API v Pythonu«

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

Če isti poziv zaženemo znova, dobimo nekoliko drugačen odgovor:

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

> Ali so torej raznoliki rezultati težava?

Odvisno od tega, kaj želite narediti. Če želite določen odgovor, je to težava. Če vam ustreza raznolik rezultat, kot je »Ustvari poljubna 3 vprašanja o geografiji«, pa ni.

### Uporaba temperature za spreminjanje rezultatov

V redu, odločili smo se, da želimo rezultate omejiti in jih narediti bolj predvidljive oziroma deterministične. Kako to naredimo?

Temperatura je vrednost med 0 in 1, pri čemer 0 pomeni največjo determinističnost, 1 pa največjo raznolikost. Privzeta vrednost je 0,7. Poglejmo, kaj se zgodi pri dveh zagonih istega poziva, ko je temperatura nastavljena na 0,1:

> »Ustvari spletni API v Pythonu«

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

Če poziv zaženemo znova, dobimo naslednji rezultat:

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

Ta dva rezultata se razlikujeta le malenkost. Tokrat naredimo nasprotno in temperaturo nastavimo na 0,9:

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

in drugi poskus z vrednostjo temperature 0,9:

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

Kot lahko vidite, bi bili rezultati težko bolj različni.

> Upoštevajte, da lahko rezultate spreminjate še z drugimi parametri, kot so top-k, top-p, kazen za ponavljanje, kazen za dolžino in kazen za raznolikost, vendar ti presegajo obseg tega učnega programa.

## Dobre prakse

Obstaja veliko praks, s katerimi lahko poskusite doseči, kar želite. Ko boste vse pogosteje uporabljali pozive, boste našli svoj slog.

Poleg tehnik, ki smo jih obravnavali, je pri pisanju pozivov za LLM vredno upoštevati še nekaj dobrih praks.

Upoštevajte naslednje dobre prakse:

- **Navedite kontekst**. Kontekst je pomemben. Čim natančneje opredelite področje, temo in podobno, tem bolje.
- Omejite izhod. Če želite določeno število elementov ali določeno dolžino, to navedite.
- **Navedite tako kaj kot kako**. Ne pozabite navesti, kaj želite in kako naj bo to narejeno. Na primer: »Ustvari spletni API v Pythonu z usmeritvama products in customers ter ga razdeli v 3 datoteke.«
- **Uporabljajte predloge**. Pogosto boste želeli pozive obogatiti s podatki svojega podjetja. Za to uporabite predloge. Predloge lahko vsebujejo spremenljivke, ki jih nadomestite z dejanskimi podatki.
- **Pazite na pravopis**. LLM-ji vam lahko sicer ponudijo pravilen odgovor, vendar boste ob pravilnem črkovanju dobili boljši odgovor.

## Naloga

V korenskem imeniku repozitorija namestite odvisnosti za nalogo v Flasku in referenčno rešitev.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Zaženite začetno različico iz korenskega imenika repozitorija.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Tukaj je koda v Pythonu, ki prikazuje izdelavo preprostega API-ja s Flaskom:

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

Uporabite pomočnika z umetno inteligenco, kot sta GitHub Copilot ali ChatGPT, in izboljšajte kodo s tehniko »self-refine«.

## Rešitev

Poskusite rešiti nalogo tako, da kodi dodate ustrezne pozive.

> [!TIP]
> Oblikujte poziv, v katerem ga prosite za izboljšave. Dobro je omejiti njihovo število. Lahko ga tudi prosite za izboljšave na določen način, na primer glede arhitekture, zmogljivosti ali varnosti.

[Rešitev](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Ko zaustavite začetni strežnik, zaženite rešitev v istem okolju Python.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Preverjanje znanja

Zakaj bi uporabil pozivanje z verigo sklepanja? Pokaži mi en pravilen in dva napačna odgovora.

1. Da bi LLM naučil, kako rešiti problem.
1. B: Da bi LLM naučil iskati napake v kodi.
1. C: Da bi LLM naročil, naj pripravi različne rešitve.

A: 1, ker gre pri verigi sklepanja za to, da LLM-u pokažemo, kako rešiti problem, tako da mu predstavimo zaporedje korakov ter podobne probleme in načine njihovega reševanja.

## 🚀 Izziv

V nalogi ste pravkar uporabili tehniko self-refine. Izberite kateri koli program, ki ste ga izdelali, in razmislite, katere izboljšave bi želeli uvesti. Nato s tehniko self-refine uveljavite predlagane spremembe. Kaj menite o rezultatu: je bil boljši ali slabši?

## Odlično opravljeno! Nadaljujte z učenjem

Po zaključku te lekcije si oglejte našo [zbirko učnih vsebin o generativni umetni inteligenci](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) in še naprej poglabljajte svoje znanje o generativni umetni inteligenci!

Nadaljujte s 6. lekcijo, v kateri bomo svoje znanje o promptnem inženirstvu uporabili za [izdelavo aplikacij za generiranje besedila](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->