# Täiustatud päringute loomine

[![Creating Advanced Prompts](../../../translated_images/et/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Korraks meenutame mõningaid õpitut eelmises peatükis:

> Päringu _tehniline kavandamine_ on protsess, mille käigus me **juhime mudelit asjakohasemate vastuste suunas**, pakkudes kasulikumaid juhiseid või konteksti.

Päringute kirjutamisel on kaks sammu: päringu koostamine, pakkudes asjakohast konteksti, ja _optimeerimine_, kuidas päringut järk-järgult parandada.

Praegu on meil olemas põhiline arusaam päringute kirjutamisest, kuid peame süvitsi minema. Selles peatükis liigud sa erinevate päringute proovimisest arusaamiseni, miks üks päring on parem kui teine. Õpid, kuidas päringuid koostada järgides mõningaid põhilisi tehnikaid, mida saab rakendada igale LLM-ile.

## Sissejuhatus

Selles peatükis käsitleme järgmisi teemasid:

- Laienda oma teadmisi päringute tehnilisest kavandamisest, rakendades erinevaid tehnikaid oma päringutele.
- Konfigureerides oma päringud väljundi varieerimiseks.

## Õpieesmärgid

Pärast selle õppetüki läbimist oskad sa:

- Rakendada päringute tehnikad, mis parandavad sinu päringute tulemust.
- Teha päringuid, mis on kas varieeruvad või deterministlikud.

## Päringute tehniline kavandamine

Päringute tehniline kavandamine on protsess päringute loomisel, mis annavad soovitud tulemuse. Päringute kavandamine ei ole pelgalt tekstipäringu kirjutamine. See ei ole inseneriteadus, vaid pigem tehnikaid kasutav komplekt, mille abil saad soovitud tulemust.

### Näide päringust

Võtame lihtsa päringu nagu see:

> Genereeri 10 küsimust geograafia teemal.

Selle päringuga rakendad sa tegelikult erinevaid päringutehnikaid.

Vaatame seda lähemalt.

- **Kontekst**, määrad, et see peaks olema seotud "geograafiaga".
- **Väljundi piiramine**, soovite saada mitte rohkem kui 10 küsimust.

### Lihtsate päringute piirangud

Sa võid saada soovitud tulemuse või ka mitte. Sa saad küll küsimused genereeritud, kuid geograafia on lai teema ja sa ei pruugi saada täpselt seda, mida tahad, järgmiste põhjuste tõttu:

- **Suur teema**, sa ei tea, kas see puudutab riike, pealinnu, jõgesid jne.
- **Vormindus**, mida kui sa soovid, et küsimused vormindataks kindlal viisil?

Nagu näed, on päringute loomisel palju kaaluda.

Siiani oleme näinud lihtsat päringu näidet, kuid genereeriv tehisintellekt suudab palju enamat aidata inimestel erinevates rollides ja valdkondades. Järgmisena uurime mõningaid põhilisi tehnikaid.

### Päringutamise tehnikad

Esiteks peame mõistma, et päringutamine on LLM-i _esilekerkiv_ omadus, mis tähendab, et see pole mudelisse sisse ehitatud funktsioon, vaid midagi, mida avastame mudelit kasutades.

On mõned põhilised tehnikad, mida saame kasutada LLM-i päringutamisel. Vaatame neid.

- **Null-kauguse päring (Zero-shot)**, see on kõige lihtsam päringu vorm. Üheainsa päringuga palutakse mudelil vastata ainult selle treeningandmete põhjal.
- **Mõni-kauguse päring (Few-shot)**, see päring juhib mudelit, pakkudes ühte või enamat näidet, mille põhjal vastus genereeritakse.
- **Mõttekäigu ahel (Chain-of-thought)**, see päring näitab mudelile, kuidas jagada ülesanne sammudeks.
- **Genereeritud teadmised (Generated knowledge)**, päringu vastuse parandamiseks võid lisada päringule genereeritud fakte või teadmisi.
- **Vähemast Rohkemani (Least to most)**, nagu mõttekäigu ahel, on see tehnika suurema probleemi sammudeks jagamine ja sammude järjestikune sooritamine.
- **Eneseparandus (Self-refine)**, see tehnika seisneb mudeli vastuse kriitikas ja seejärel parenduse küsimises.
- **Maieutiline päring (Maieutic prompting)**, siin püüad veenduda, et mudel vastaks õigesti, paludes selgitada vastuse erinevaid osi. See on eneseparanduse vorm.

### Null-kauguse päring

See päringustiil on väga lihtne, koosneb ühest päringust. See tehnika on tõenäoliselt see, mida kasutad LLM-ide õppimisel. Näide:

- Päring: "Mis on algebra?"
- Vastus: "Algebra on matemaatika haru, mis uurib matemaatilisi sümboleid ja nende sümbolite manipuleerimise reegleid."

### Mõni-kauguse päring

See päringustiil aitab mudelit, pakkudes päringule lisaks mõnda näidet. See koosneb ühest päringust koos täiendava ülesandespetsiifilise infoga. Näide:

- Päring: "Kirjuta luuletus Shakespeare'i stiilis. Siin on mõned näited Shakespeare'i sonettidest:
  Sonett 18: 'Kas võrdlen sind suvepäevaga? Sa oled kaunim ja tasakaalukam...'
  Sonett 116: 'Ma ei luba tõeliste mõtete liidul takistusi. Armastus ei ole armastus, mis muutub, kui leiab muutust...'
  Sonett 132: 'Ma armastan su silmi, ja nad, halastavalt mulle, teades su südant, piinavad mu põlastusega,...'
  Nüüd kirjuta sonett kuu ilust."
- Vastus: "Taevavõlvil kuu õrnalt helgib, hõbedases valguses, mis heidab pehme armu,..."

Näited annavad mudelile konteksti, vormingu või soovitud stiili. Need aitavad mudelil mõista konkreetset ülesannet ja genereerida täpsemaid ning asjakohasemaid vastuseid.

### Mõttekäigu ahel

Mõttekäigu ahel on väga huvitav tehnika, mis seisneb mudeli juhendamises samm-haaval probleemi lahendamisel. Idee on õpetada mudelit selliselt, et see mõistab, kuidas midagi teha. Vaata järgmist näidet, mõttekäigu ahelaga ja ilma:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM vastab 5, mis on vale. Õige vastus on 1 õun, tuginedes arvutusele (5 -3 -2 + 1 = 1).

Kuidas me siis õpetame LLM-i seda õigesti tegema?

Proovime mõttekäigu ahelat. Selle rakendamine tähendab:

1. Anna mudelile sarnane näide.
1. Näita arvutust ja kuidas seda õigesti teha.
1. Esita algne päring.

Siin on, kuidas:

- Päring: "Lisal on 7 õuna, ta viskab ühe ära, annab 4 Batile ja Bat annab ühe tagasi:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alicel on 5 õuna, ta viskab 3 ära, annab 2 Bobile ja Bob annab ühe tagasi, mitu õuna Alicel on?"
  Vastus: 1

Nagu näed, kirjutame palju pikema päringu, mis sisaldab teist näidet, arvutust ja seejärel algset päringut ning jõuame õige vastuseni 1.

Nagu näha, on mõttekäigu ahel väga võimas tehnika.

### Genereeritud teadmised

Sageli, kui soovid päringut koostada, tahad kasutada oma ettevõtte andmeid. Soovid, et osa päringust oleks ettevõttest pärit ja teine osa tegelik päring, mis sind huvitab.

Näiteks võib su päring kindlustuse valdkonnas välja näha järgmine:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Ülal näed, kuidas päring on koostatud malliga. Malls on mitu muutujat, tähistatud `{{variable}}`, mis asendatakse ettevõtte API-st pärinevate tegelike väärtustega.

Siin on näide, kuidas päring võiks välja näha, kui muutujad on asendatud sinu ettevõtte sisuga:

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

Selle päringu läbiminek LLM-ist toob järgmise vastuse:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Nagu näed, soovitatakse ka elukindlustust, mida ei peaks juhtuma. See tulemus näitab, et peame päringut optimeerima, muutes selle selgemaks, mida lubada. Mõningase katse-eksituse järel jõuame järgmise päringuni:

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

Märka, kuidas _tüüp_ ja _kulu_ lisamine ning ka märksõna _piira_ kasutamine aitab LLM-il paremini mõista, mida me soovime.

Nüüd saame järgmise vastuse:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Selle näite eesmärk oli näidata, et isegi kui kasutame põhilist tehnikat nagu _genereeritud teadmised_, peame enamasti päringut optimeerima, et saada soovitud tulemus.

### Vähemast Rohkemani (Least-to-most)

Vähemast Rohkemani päringu idee on jagada suurem probleem alamprobleemideks. Sel viisil aitad LLM-il juhistada, kuidas "vallutada" suurem probleem. Hea näide võiks olla andmeteadus, kus saad paluda LLM-il probleemi järgmiselt jaotada:

> Päring: Kuidas teha andmeteadust 5 sammuga?

Sinu tehisintellekti assistent vastab:

1. Andmete kogumine
1. Andmete puhastamine
1. Andmete analüüs
1. Andmete graafikute koostamine
1. Andmete esitamine

### Eneseparandus, kriitika tulemuste suhtes

Genereeriva AI ja LLM-ide puhul ei saa väljundile täielikult usaldada. Pead seda kontrollima. Lõppude lõpuks esitab LLM lihtsalt kõige tõenäolisemat järgmist öeldavat asja, mitte seda, mis on õige. Seetõttu on hea mõte lasta LLM-il ennast kritiseerida, mis toob meid eneseparanduse tehnikani.

See toimib järgnevalt:

1. Algne päring, kus palutakse LLM-il probleemi lahendada
1. LLM vastab
1. Sa kritiseerid vastust ja palud AI-l seda parandada
1. LLM vastab uuesti, võttes kriitika arvesse ja pakkudes lahendusi

Seda protsessi võid korrata nii palju kordi kui tahad.

Näide selle tehnikaga:

> Päring: "Loo Python Web API koos marsruutidega products ja customers"

AI vastus:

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

> Päring: soovita 3 parendust ülaltoodud koodile

AI vastus:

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

Nagu näed, parendab ülaltoodud AI vastus esimest soovitatud koodi tänu esmasele kriitikale.

### Maieutiline päring

Maieutiline päring on tehnika, mis on sarnane eneseparandusega, kuid keskendub pigem mudeli palumisele selgitada end. Eesmärk on vähendada mudeli väljundi ebajärjekindlust ning tagada õigele vastusele jõudmine. Töökäik on järgmine:

1. Palu mudelil küsimusele vastata
1. Iga vastuse osa kohta palu mudelil seda süvitsi selgitada
1. Kui leitakse vastuolusid, eira vastuolulisi osi

Korda samme 2 ja 3 seni, kuni oled kõik osad läbi käinud ja vastusega rahul.

Näide päringust:

> päring: Kuidas luua kriisiplaan pandeemia leevendamiseks 5 sammuga?
> LLM vastus:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

On määratletud 5 sammu, aga kas see on õige? Palume mudelil iga sammu selgitada:

> päring: Selgita esimest sammu põhjalikumalt, millised on pandeemia ohud üksikasjalikult?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

Siin tahame olla kindlad mudeli õiguses, nii et palume selgitada esimene oht põhjalikumalt ja loodame, et see on ühtne eelmise vastusega:

> päring: Pandeemia korral, milline on suurim oht ja miks?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Millised on kaks suurimat ohtu pandeemias?

```text
The two biggest risks are loss of life and loss of business.
```

Sel hetkel on mudel ühtne ning nimetab "elu" ja "äri" kaheks suurimaks ohuks. Nüüd saame jätkata järgmise sammuga ja tunda end üsna kindlalt. Kuid me ei tohiks mudelit pimesi usaldada, vaid alati kontrollida väljundit.

## Varieeri oma väljundit

LLM-id on olemuselt mitteterminitised, mis tähendab, et saad iga kord sama päringu käivitamisel erinevaid tulemusi. Proovi näiteks järgmist päringut:

> "Genereeri kood Python Web API jaoks"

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

Sama päringu järjekordne käivitamine genereerib veidi erineva vastuse:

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

> Kas varieeruv väljund on probleem?

Sõltub, mida sa tahad teha. Kui soovid konkreetset vastust, on see probleem. Kui oled rahul varieeruva väljundiga nagu "Genereeri suvalised 3 küsimust geograafia teemal", siis see pole probleem.

### Kasuta temperatuuri väljundi varieerimiseks

Mõistlik on piirata väljundit, et see oleks ennustatavam ehk deterministlikum. Kuidas seda teha?

Temperatuur on väärtus vahemikus 0 kuni 1, kus 0 on kõige deterministlikum ja 1 kõige varieeruvam. Vaikimisi on see 0.7. Vaatame kahe samas päringus tehtud jooksu tulemusi temperatuuri väärtusega 0.1:

> "Genereeri kood Python Web API jaoks"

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

Sama päringu uuesti käivitamine annab järgmise tulemuse:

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

Nende kahe väljundi vahe on vaid väike. Teeme vastupidiselt ja määrame temperatuuri väärtuseks 0.9:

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

ja teine katse väärtusega 0.9:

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

Nagu näha, on tulemused vägagi varieeruvad.

> Märkus, et väljundi varieerimiseks on olemas veel teisi parameetreid nagu top-k, top-p, korduvuse trahv, pikkuse trahv ja mitmekesisuse trahv, kuid need jäävad selle õppekava raamidest välja.

## Head tavad

On palju praktikaid, mida võid kasutada, et saada seda, mida tahad. Oma stiili leiad, kui kasutad järjest rohkem promptimist.

Lisaks tehnikatele, mida oleme käsitlenud, on LLM-i promptimisel mõned head praktikad, mida kaaluda.

Siin on mõned head praktikad, mida kaaluda:

- **Määra kontekst**. Kontekst on oluline, mida täpsemalt saad määrata nagu valdkond, teema jne, seda parem.
- Piira väljundit. Kui soovid kindlat arvu elemente või kindlat pikkust, määra see.
- **Määra nii mis kui kuidas**. Ära unusta mainida nii mida tahad kui kuidas, näiteks "Loo Python Web API marsruutidega products ja customers, jaga see 3 failiks".
- **Kasuta malle**. Tihti soovid rikastada oma promte andmetega oma ettevõttest. Kasuta selleks malle. Mallidel võivad olla muutujad, mida asendad tegelike andmetega.
- **Õige õigekiri**. LLM-id võivad anda õige vastuse, aga kui kirjutad õigesti, saad parema vastuse.

## Ülesanne

Paigalda repos juurest Flask ülesande ja lahenduse sõltuvused.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Käivita starter repos juurest.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Siin on Python kood, mis näitab, kuidas ehitada lihtne API Flaskiga:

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

Kasuta AI assistenti nagu GitHub Copilot või ChatGPT ja rakenda "self-refine" tehnikat koodi parandamiseks.

## Lahendus

Proovi lahendada ülesanne, lisades koodi sobivaid promte.

> [!TIP]
> Formuleeri prompt nii, et see küsib parendust, on hea piirata, mitu parendust soovid. Võid ka paluda parandust konkreetsest vaatenurgast, näiteks arhitektuur, jõudlus, turvalisus jne.

[Lahendus](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Pärast starteri serveri peatamist käivita lahendus samas Python keskkonnas.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Teadmiste kontroll

Miks kasutaksin chain-of-thought promptimist? Näita 1 õiget ja 2 valet vastust.

1. Et õpetada LLM-ile, kuidas probleem lahendada.
1. B, Et õpetada LLM-i koodis vigu leidma.
1. C, Et juhendada LLM-i leidma erinevaid lahendusi.

A: 1, sest chain-of-thought tähendab näitamist LLM-ile, kuidas probleem lahendatakse, pakkudes samm-sammult ning sarnaseid probleeme ja lahendusi.

## 🚀 Väljakutse

Kasutasid just ülesandes self-refine tehnikat. Võta üks suvaline programm, mida oled ehitanud, ja mõtle, milliseid parandusi tahaksid rakendada. Kasuta self-refine tehnikat ettepanekute rakendamiseks. Kuidas arvasid, kas tulemus oli parem või halvem?

## Suurepärane töö! Jätka õppimist

Pärast selle tunni lõpetamist tutvu meie [Generative AI õppekogumikuga](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), et jätkata oma Generative AI teadmiste täiendamist!

Mine edasi 6. tunni juurde, kus rakendame promptimise teadmisi, [ehitades tekstigeneraatori rakendusi](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->