# Ustvarjanje naprednih pozivov

[![Ustvarjanje naprednih pozivov](../../../translated_images/sl/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Ponovimo nekaj spoznanj iz prejšnjega poglavja:

> _Inženiring_ pozivov je proces, s katerim **model usmerjamo k ustreznejšim odgovorom** tako, da mu podamo uporabnejša navodila ali kontekst.

Pisanje pozivov poteka v dveh korakih: sestavljanje poziva z zagotavljanjem ustreznega konteksta in _optimizacija_, torej postopno izboljševanje poziva.

Zdaj že imamo nekaj osnovnega razumevanja pisanja pozivov, vendar moramo temo podrobneje raziskati. V tem poglavju boste prešli od preizkušanja različnih pozivov do razumevanja, zakaj je en poziv boljši od drugega. Naučili se boste sestavljati pozive z uporabo nekaterih osnovnih tehnik, ki jih je mogoče uporabiti pri vsakem LLM.

## Uvod

V tem poglavju bomo obravnavali naslednje teme:

- Razširite svoje znanje o inženiringu pozivov z uporabo različnih tehnik pri svojih pozivih.
- Konfiguriranje pozivov za spreminjanje izhoda.

## Cilji učenja

Po zaključku te lekcije boste znali:

- Uporabljati tehnike inženiringa pozivov, ki izboljšajo rezultate vaših pozivov.
- Ustvarjati pozive, ki dajejo raznolike ali deterministične rezultate.

## Inženiring pozivov

Inženiring pozivov je proces ustvarjanja pozivov, ki bodo ustvarili želeni rezultat. Inženiring pozivov vključuje več kot le pisanje besedilnega poziva. Ne gre za inženirsko disciplino, temveč bolj za nabor tehnik, ki jih lahko uporabite za doseganje želenega rezultata.

### Primer poziva

Oglejmo si takšen osnovni poziv:

> Ustvari 10 vprašanj o geografiji.

S tem pozivom dejansko uporabljate nabor različnih tehnik oblikovanja pozivov.

Razčlenimo ga.

- **Kontekst**: določite, da naj bo tema »geografija«.
- **Omejevanje izhoda**: ne želite več kot 10 vprašanj.

### Omejitve preprostih pozivov

Morda boste dosegli želeni rezultat, morda pa tudi ne. Ustvarjena vprašanja boste dobili, toda geografija je obsežna tema in zaradi naslednjih razlogov morda ne boste dobili tistega, kar želite:

- **Obsežna tema**: ne veste, ali bodo vprašanja o državah, glavnih mestih, rekah in podobnem.
- **Oblika**: kaj, če želite, da so vprašanja oblikovana na določen način?

Kot lahko vidite, je pri ustvarjanju pozivov treba upoštevati veliko stvari.

Doslej smo si ogledali preprost primer poziva, vendar lahko generativna umetna inteligenca pomaga veliko več ljudem v različnih vlogah in panogah. V nadaljevanju si oglejmo nekaj osnovnih tehnik.

### Tehnike oblikovanja pozivov

Najprej moramo razumeti, da je oblikovanje pozivov _nastajajoča_ lastnost LLM, kar pomeni, da to ni funkcija, vgrajena v model, temveč nekaj, kar odkrijemo med njegovo uporabo.

Za oblikovanje pozivov za LLM lahko uporabimo nekaj osnovnih tehnik. Oglejmo si jih.

- **Pozivanje brez primerov (zero-shot prompting)** je najosnovnejša oblika pozivanja. Gre za en sam poziv, ki od LLM zahteva odgovor, temelječ izključno na podatkih, s katerimi je bil naučen.
- **Pozivanje z nekaj primeri (few-shot prompting)** usmerja LLM tako, da mu poda enega ali več primerov, na katere se lahko opre pri ustvarjanju odgovora.
- **Veriga misli (chain-of-thought)** je tehnika pozivanja, pri kateri LLM povemo, kako naj problem razčleni na korake.
- **Ustvarjeno znanje (generated knowledge)**: če želite izboljšati odgovor na poziv, lahko pozivu dodate ustvarjena dejstva ali znanje.
- **Od najmanjšega k največjemu (least to most)** je podobno verigi misli; pri tej tehniki problem razčlenimo na niz korakov in nato zahtevamo, da se ti koraki izvedejo po vrsti.
- **Samopopravljanje (self-refine)** je tehnika, pri kateri kritično ocenimo izhod LLM in ga nato prosimo, naj ga izboljša.
- **Mai evtično pozivanje (maieutic prompting)**. Cilj je zagotoviti, da je odgovor LLM pravilen, zato ga prosimo, naj pojasni različne dele odgovora. To je oblika samopopravljanja.

### Pozivanje brez primerov

Ta način pozivanja je zelo preprost in je sestavljen iz enega samega poziva. To tehniko verjetno uporabljate, ko se začnete učiti o LLM. Tukaj je primer:

- Poziv: »Kaj je algebra?«
- Odgovor: »Algebra je veja matematike, ki preučuje matematične simbole in pravila za njihovo uporabo.«

### Pozivanje z nekaj primeri

Ta način pozivanja pomaga modelu tako, da mu skupaj z zahtevo poda nekaj primerov. Sestavljen je iz enega samega poziva z dodatnimi podatki, značilnimi za nalogo. Tukaj je primer:

- Poziv: »Napiši pesem v Shakespearovem slogu. Tukaj je nekaj primerov Shakespearovih sonetov.:
  Sonet 18: 'Naj te primerjam s poletnim dnem? Ti si lepši in milejši...'
  Sonet 116: 'Naj ne stojim na poti združitvi dveh zvestih src. Ljubezen ni ljubezen, če se spremeni, ko naleti na spremembo...'
  Sonet 132: 'Ljubim tvoje oči, ki se me usmilijo, saj vem, da mi srce mučiš s prezirom,...'
  Zdaj napiši sonet o lepoti lune.«
- Odgovor: »Na nebu luna nežno zažari, v srebrni svetlobi, ki milino razprostre,...«

Primeri LLM zagotovijo kontekst, obliko ali slog želenega izhoda. Modelu pomagajo razumeti konkretno nalogo ter ustvariti natančnejše in ustreznejše odgovore.

### Veriga misli

Veriga misli je zelo zanimiva tehnika, saj LLM vodi skozi zaporedje korakov. Ideja je, da LLM damo navodila tako, da razume, kako naj nekaj naredi. Oglejmo si naslednji primer z verigo misli in brez nje:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM odgovori s 5, kar je napačno. Pravilen odgovor je 1 jabolko, glede na izračun (5 -3 -2 + 1 = 1).

Kako lahko torej LLM naučimo, da to naredi pravilno?

Poskusimo z verigo misli. Uporaba verige misli pomeni:

1. LLM podamo podoben primer.
1. Pokažemo izračun in pojasnimo, kako ga pravilno izvesti.
1. Podamo izvirni poziv.

Takole:

- Poziv: »Lisa ima 7 jabolk, eno jabolko vrže stran, Bartu da 4 jabolka, Bart pa ji eno vrne:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice ima 5 jabolk, 3 jabolka vrže stran, Bobu da 2 jabolki, Bob pa ji eno vrne. Koliko jabolk ima Alice?«
  Odgovor: 1

Upoštevajte, da napišemo precej daljše pozive z dodatnim primerom in izračunom, nato pa podamo izvirni poziv, s čimer pridemo do pravilnega odgovora 1.

Kot lahko vidite, je veriga misli zelo zmogljiva tehnika.

### Ustvarjeno znanje

Pogosto želite poziv sestaviti z uporabo podatkov svojega podjetja. Del poziva naj vsebuje podatke podjetja, drugi del pa dejanski poziv, ki vas zanima.

Če na primer delate v zavarovalništvu, bi lahko bil vaš poziv videti takole:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Zgoraj vidite, kako je poziv sestavljen s predlogo. Predloga vsebuje več spremenljivk, označenih z `{{variable}}`, ki bodo nadomeščene z dejanskimi vrednostmi iz API-ja podjetja.

Takole bi lahko bil videti poziv, ko spremenljivke nadomestimo z vsebino iz vašega podjetja:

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

Če ta poziv pošljemo LLM, bo ustvaril takšen odgovor:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Kot lahko vidite, predlaga tudi življenjsko zavarovanje, česar ne bi smel. Ta rezultat kaže, da moramo poziv optimizirati in ga narediti jasnejšega glede tega, kaj sme predlagati. Po nekaj _poskusih in napakah_ pridemo do naslednjega poziva:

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

Upoštevajte, da LLM lažje razume, kaj želimo, če dodamo besedi _vrsta_ in _cena_ ter uporabimo tudi ključno besedo _omeji_.

Zdaj dobimo naslednji odgovor:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Namen tega primera je bil pokazati, da moramo poziv v večini primerov še vedno optimizirati, da dosežemo želeni rezultat, čeprav uporabljamo osnovno tehniko, kot je _ustvarjeno znanje_.

### Od najmanjšega k največjemu

Ideja pozivanja od najmanjšega k največjemu je razčleniti večji problem na podprobleme. Tako LLM usmerjate, kako naj »osvoji« večji problem. Dober primer je podatkovna znanost, kjer lahko LLM prosite, naj problem razdeli takole:

> Poziv: Kako izvajati podatkovno znanost v 5 korakih?

Vaš pomočnik z umetno inteligenco bi odgovoril:

1. Zberite podatke
1. Očistite podatke
1. Analizirajte podatke
1. Prikažite podatke
1. Predstavite podatke

### Samopopravljanje: kritična ocena rezultatov

Izhodu generativne umetne inteligence in LLM ne morete zaupati. Preveriti ga morate. Navsezadnje vam LLM samo predstavi, kaj je najverjetneje naslednje, kar bi lahko povedal, ne pa nujno, kaj je pravilno. Zato je dobro, da LLM prosite, naj kritično oceni samega sebe, kar nas pripelje do tehnike samopopravljanja.

Deluje tako, da sledite naslednjim korakom:

1. LLM z začetnim pozivom prosite, naj reši problem.
1. LLM odgovori.
1. Kritično ocenite odgovor in prosite umetno inteligenco, naj ga izboljša.
1. LLM znova odgovori, tokrat upošteva kritiko in predlaga rešitve, do katerih je prišel.

Ta postopek lahko ponovite, kolikorkrat želite.

Tukaj je primer uporabe te tehnike:

> Poziv: »Ustvari spletni API v Pythonu z usmeritvami za izdelke in stranke«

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

Kot lahko vidite, je zgornji odgovor umetne inteligence izboljšava prve predlagane kode, ki je nastala na podlagi kritične ocene prvega odgovora.

### Mai evtično pozivanje

Mai evtično pozivanje je tehnika, podobna samopopravljanju, vendar gre pri njej predvsem za to, da LLM prosimo, naj pojasni svoje odgovore. Cilj je zmanjšati nedoslednosti v izhodu LLM in tako zagotoviti, da pride do pravilnega odgovora. Potek dela je naslednji:

1. LLM prosite, naj odgovori na vprašanje.
1. LLM prosite, naj vsak del odgovora podrobneje pojasni.
1. Če so deli nedosledni, zavrzite nedosledne dele.

Ponavljajte 2. in 3. korak, dokler ne pregledate vseh delov in niste zadovoljni z odgovorom.

Tukaj je primer poziva:

> poziv: Kako lahko v 5 korakih pripravim krizni načrt za ublažitev pandemije?
> odgovor LLM:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Določil je 5 korakov, toda ali lahko ugotovimo, ali so pravilni? Prosimo LLM, naj pojasni vsak korak:

> poziv: Podrobneje pojasni prvi korak. Kakšna so podrobna tveganja pri pandemiji?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

Zdaj se želimo prepričati, da je LLM pravilen, zato ga prosimo, naj podrobneje pojasni prvo tveganje, in upamo, da bo odgovor skladen z zgornjim:

> poziv: Pri pandemiji, katero je največje tveganje in zakaj?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Kateri sta dve največji tveganji pri pandemiji?

```text
The two biggest risks are loss of life and loss of business.
```

Zdaj je LLM dosleden in kot največji tveganji navaja »življenje« in »poslovanje«. Zdaj lahko nadaljujemo z naslednjim korakom in smo dokaj samozavestni. Vendar LLM ne smemo slepo zaupati; izhod moramo vedno preveriti.

## Spreminjanje izhoda

LLM so po naravi nedeterministični, kar pomeni, da boste ob vsakem zagonu istega poziva dobili različne rezultate. Poskusite na primer naslednji poziv:

> »Ustvari kodo za spletni API v Pythonu«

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

> Je torej raznolik izhod težava?

Odvisno od tega, kaj želite doseči. Če želite določen odgovor, je to težava. Če vam ustreza raznolik izhod, na primer »Ustvari poljubna 3 vprašanja o geografiji«, pa to ni težava.

### Spreminjanje izhoda s temperaturo

Prav, odločili smo se, da želimo omejiti izhod, da bo bolj predvidljiv oziroma determinističen. Kako to naredimo?

Temperatura je vrednost med 0 in 1, pri čemer je 0 najbolj deterministična, 1 pa najbolj raznolika. Privzeta vrednost je 0.7. Oglejmo si, kaj se zgodi pri dveh zagonih istega poziva, če temperaturo nastavimo na 0.1:

> »Ustvari kodo za spletni API v Pythonu«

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

Med tema izhodoma je le majhna razlika. Tokrat naredimo nasprotno in temperaturo nastavimo na 0.9:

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

drugi poskus pa izvedemo pri vrednosti temperature 0.9:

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

Kot lahko vidite, bi si težko zamislili bolj raznolike rezultate.

> Opomba: izhod lahko spreminjate tudi z drugimi parametri, kot so top-k, top-p, kazen za ponavljanje, kazen za dolžino in kazen za raznolikost, vendar ti presegajo obseg tega učnega načrta.

## Dobre prakse

Uporabite lahko številne prakse, da poskusite doseči, kar želite. Ko boste vse pogosteje uporabljali pozivanje, boste našli svoj slog.

Poleg tehnik, ki smo jih obravnavali, velja pri pozivanju LLM-a upoštevati še nekaj dobrih praks.

Tukaj je nekaj dobrih praks, ki jih velja upoštevati:

- **Navedite kontekst**. Kontekst je pomemben. Več podrobnosti lahko navedete, na primer področje, temo itd., bolje je.
- Omejite izhod. Če želite določeno število elementov ali določeno dolžino, to navedite.
- **Navedite tako kaj kot kako**. Ne pozabite navesti, kaj želite in kako želite, da se to izvede, na primer »Ustvari spletni API v Pythonu s potmi za izdelke in stranke ter ga razdeli v 3 datoteke«.
- **Uporabite predloge**. Pogosto boste želeli pozive obogatiti s podatki iz svojega podjetja. Za to uporabite predloge. Predloge lahko vsebujejo spremenljivke, ki jih nadomestite z dejanskimi podatki.
- **Pišite pravilno**. LLM-ji vam lahko pripravijo pravilen odgovor, vendar boste dobili boljši odgovor, če boste tudi sami pisali pravilno.

## Naloga

V korenski mapi repozitorija namestite odvisnosti za nalogo Flask in referenčno rešitev.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Zaženite začetno različico iz korenske mape repozitorija.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Tukaj je koda v Pythonu, ki prikazuje, kako z uporabo Flaska zgraditi preprost API:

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

Uporabite pomočnika z umetno inteligenco, kot sta GitHub Copilot ali ChatGPT, in s tehniko »self-refine« izboljšajte kodo.

## Rešitev

Poskusite rešiti nalogo tako, da v kodo dodate ustrezne pozive.

> [!TIP]
> Oblikujte poziv, s katerim ga prosite za izboljšavo. Dobro je omejiti število izboljšav. Lahko ga tudi prosite, naj izboljša določen vidik, na primer arhitekturo, zmogljivost, varnost itd.

[Rešitev](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Ko zaustavite začetni strežnik, zaženite rešitev z istim okoljem Python.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Preverjanje znanja

Zakaj bi uporabil pozivanje z verigo razmišljanja? Prikaži mi 1 pravilen in 2 nepravilna odgovora.

1. Da LLM naučim, kako rešiti problem.
1. B, Da LLM naučim iskati napake v kodi.
1. C, Da LLM naročim, naj pripravi različne rešitve.

A: 1, ker gre pri verigi razmišljanja za to, da LLM-u pokažemo, kako rešiti problem, tako da mu predstavimo zaporedje korakov ter podobne probleme in načine njihovega reševanja.

## 🚀 Izziv

V nalogi ste pravkar uporabili tehniko »self-refine«. Izberite kateri koli program, ki ste ga ustvarili, in razmislite, katere izboljšave bi želeli uvesti. Zdaj s tehniko »self-refine« uveljavite predlagane spremembe. Kaj menite o rezultatu – je boljši ali slabši?

## Odlično opravljeno! Nadaljujte z učenjem

Po končani lekciji si oglejte našo [zbirko učnih gradiv o generativni umetni inteligenci](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) in še poglobite svoje znanje o generativni umetni inteligenci!

Nadaljujte z lekcijo 6, kjer bomo uporabili znanje o inženiringu pozivov in [izdelali aplikacije za generiranje besedila](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->