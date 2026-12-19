# Täiustatud viipade koostamine

[![Täiustatud viipade koostamine](../../../translated_images/et/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Võtame kokku eelmises peatükis õpitu:

> Viipade _koostamine_ on protsess, mille käigus me **suuname mudelit andma asjakohasemaid vastuseid** esitades kasulikumaid juhiseid või konteksti.

Viipade kirjutamisel on ka kaks etappi: viiba koostamine asjakohase konteksti lisamise abil ning _optimeerimine_, ehk viiba järkjärguline täiustamine.

Praeguseks mõistame juba viipade kirjutamise põhitõdesid, kuid peame teemasse sügavamale süüvima. Selles peatükis liigud eri viipade katsetamiselt selleni, et mõistad, miks üks viip on teisest parem. Õpid viipasid koostama, kasutades mõningaid põhilisi võtteid, mida saab rakendada mis tahes LLM-iga.

## Sissejuhatus

Selles peatükis käsitleme järgmisi teemasid:

- Täienda oma teadmisi viipade koostamisest, rakendades viipadele eri võtteid.
- Viipade seadistamine väljundi varieerimiseks.

## Õpieesmärgid

Pärast selle õppetüki läbimist oskad:

- rakendada viipade koostamise võtteid, mis parandavad viipade tulemust.
- koostada viipasid, mis annavad varieeruva või deterministliku tulemuse.

## Viipade koostamine

Viipade koostamine on viipade loomine soovitud tulemuse saamiseks. See hõlmab enamat kui lihtsalt tekstviiba kirjutamist. Viipade koostamine pole inseneridistsipliin, vaid pigem võtetekogum, mida saab soovitud tulemuse saavutamiseks rakendada.

### Viiba näide

Vaatame näiteks sellist lihtsat viipa:

> Koosta 10 küsimust geograafia kohta.

Selles viibas rakendad tegelikult mitut eri viibavõtet.

Vaatame seda lähemalt.

- **Kontekst**, määrad, et küsimused peaksid käima „geograafia” kohta.
- **Väljundi piiramine**, soovid, et küsimusi oleks kõige rohkem 10.

### Lihtsa viipamise piirangud

Sa ei pruugi soovitud tulemust saada. Küsimused küll koostatakse, kuid geograafia on lai teema ning järgmistel põhjustel ei pruugi tulemus vastata sinu soovidele:

- **Lai teema**, sa ei tea, kas küsimused käsitlevad riike, pealinnu, jõgesid või midagi muud.
- **Vorming**, mis siis, kui sooviksid küsimusi kindlas vormingus?

Nagu näed, tuleb viipade koostamisel paljuga arvestada.

Oleme seni vaadanud lihtsat viiba näidet, kuid generatiivne tehisintellekt suudab palju enamat ning aitab eri valdkondade ja ametite esindajaid. Vaatame nüüd mõningaid põhivõtteid.

### Viipamise võtted

Kõigepealt peame mõistma, et viipamine on LLM-i _esilekerkiv_ omadus: see pole mudelisse sisse ehitatud funktsioon, vaid midagi, mille avastame mudelit kasutades.

LLM-ile viipade esitamiseks saab kasutada mõningaid põhivõtteid. Vaatame neid lähemalt.

- **Nullnäitega viipamine**, see on viipamise kõige lihtsam vorm. See on üks viip, milles palutakse LLM-ilt vastust, mis põhineb üksnes mudeli treeningandmetel.
- **Väheste näidetega viipamine**, selle viipamisviisi puhul suunatakse LLM-i ühe või mitme näitega, mille põhjal saab see vastuse koostada.
- **Mõttekäigu ahel**, selle viipamisviisi puhul juhendatakse LLM-i, kuidas probleem osadeks ja sammudeks jagada.
- **Teadmiste genereerimine**, viiba vastuse täiustamiseks saad viibale lisaks anda genereeritud fakte või teadmisi.
- **lihtsamalt keerulisemale**, nagu mõttekäigu ahel, hõlmab see võte probleemi jagamist sammudeks ning seejärel palutakse need sammud järjest läbi teha.
- **Enesetäiustamine**, selle võtte puhul palutakse LLM-il oma väljundit hinnata ja seejärel täiustada.
- **Majeutiline viipamine**. Siin soovid veenduda, et LLM-i vastus on õige, ning palud tal vastuse eri osi selgitada. See on enesetäiustamise vorm.

### Nullnäitega viipamine

See viipamisviis on väga lihtne: see koosneb ühest viibast. Tõenäoliselt kasutad seda võtet LLM-idega tutvust alustades. Siin on näide:

- Viip: „Mis on algebra?”
- Vastus: „Algebra on matemaatika haru, mis uurib matemaatilisi sümboleid ja nende käsitlemise reegleid.”

### Väheste näidetega viipamine

Selle viipamisviisi puhul antakse mudelile päringu kõrval mõned näited. See koosneb ühest viibast ja täiendavatest ülesandepõhistest andmetest. Siin on näide:

- Viip: „Kirjuta luuletus Shakespeare'i stiilis. Siin on mõned Shakespeare'i sonettide näited:
  Sonett 18: „Kas võrdlen sind suvepäevaga? Sa oled kaunim, mahedam...”
  Sonett 116: „Ärgu takistagu miski tõeliste südamete liitu. Armastus pole armastus, kui ta muutub, kui muutust märkab...”
  Sonett 132: „Su silmi armastan, sest näen, kuidas nad mind haletsevad; tean, et su süda piinab mind põlgusega...”
  Kirjuta nüüd sonett kuu ilust.”
- Vastus: „Taevas kuu tasa hiilgab, hõbedaselt valgub helgus, õrn ja mahe...”

Näited annavad LLM-ile soovitud väljundi konteksti, vormingu või stiili. Need aitavad mudelil konkreetset ülesannet mõista ning koostada täpsemaid ja asjakohasemaid vastuseid.

### Mõttekäigu ahel

Mõttekäigu ahel on väga huvitav võte, sest selle puhul juhitakse LLM läbi mitme sammu. Mõte on anda LLM-ile juhised nii, et see mõistaks, kuidas midagi teha. Vaata järgmist näidet mõttekäigu ahelaga ja ilma selleta:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM vastab 5, mis on vale. Arvutuse põhjal on õige vastus 1 õun (5 -3 -2 + 1 = 1).

Kuidas õpetada LLM-i seda õigesti tegema?

Proovime mõttekäigu ahelat. Selle rakendamine tähendab järgmist:

1. Anna LLM-ile sarnane näide.
1. Näita arvutust ja seda, kuidas õigesti arvutada.
1. Esita algne viip.

Näiteks nii:

- Viip: „Lisal on 7 õuna, ta viskab ühe õuna ära, annab Bartile 4 õuna ja Bart annab ühe tagasi:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alicel on 5 õuna, ta viskab 3 õuna ära, annab Bobile 2 õuna ja Bob annab ühe tagasi. Mitu õuna on Alicel?”
  Vastus: 1

Pane tähele, et kirjutame tunduvalt pikema viiba, milles on veel üks näide, arvutus ja seejärel algne viip, ning jõuame õige vastuseni: 1.

Nagu näed, on mõttekäigu ahel väga võimas võte.

### Teadmiste genereerimine

Sageli soovid viipa koostada oma ettevõtte andmeid kasutades. Osa viibast võib pärineda ettevõttelt, teine osa aga koosneda tegelikust päringust, millele soovid vastust.

Näiteks võib kindlustusvaldkonnas viip välja näha järgmine:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Eespool näed, kuidas viip koostatakse malli abil. Mall sisaldab mitut muutujat, mida tähistab `{{variable}}`, ning mis asendatakse ettevõtte API-st saadud tegelike väärtustega.

Siin on näide, milline võib viip välja näha pärast muutujate asendamist ettevõtte sisuga:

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

Selle viiba esitamisel LLM-ile saadakse näiteks selline vastus:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Nagu näed, soovitab see ka elukindlustust, mida see teha ei tohiks. See tulemus näitab, et peame viipa optimeerima ja selgemalt määratlema, mida see lubada võib. Pärast mõningast _katsetamist ja eksimist_, jõuame järgmise viibani:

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

Pane tähele, et lisades sõnad _tüüp_ ja _maksumus_ ning kasutades ka märksõna _piira_ aitame LLM-il mõista, mida me soovime.

Nüüd saame järgmise vastuse:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Selle näite eesmärk oli näidata, et isegi sellise lihtsa võtte nagu _teadmiste genereerimise_, kasutamisel peame soovitud tulemuse saamiseks enamasti viipa optimeerima.

### Lihtsamalt keerulisemale

Lihtsamalt keerulisemale viipamise idee on jagada suurem probleem alamprobleemideks. Nii aitad LLM-il mõista, kuidas suurem probleem „seljatada”. Hea näide võiks olla andmeteadus: võid paluda LLM-il probleemi näiteks järgmiselt osadeks jagada:

> Viip: kuidas teha andmeteadust 5 sammuga?

Tehisintellekti abiline vastab:

1. Kogu andmeid
1. Puhasta andmeid
1. Analüüsi andmeid
1. Joonista andmed graafikule
1. Esitle andmeid

### Enesetäiustamine ja tulemuste kriitika

Generatiivse tehisintellekti ja LLM-ide väljundit ei saa pimesi usaldada. Seda tuleb kontrollida. LLM esitab sulle lihtsalt selle, mida on kõige tõenäolisem järgmisena öelda, mitte tingimata seda, mis on õige. Seetõttu tasub paluda LLM-il oma vastust hinnata. See viib meid enesetäiustamise võtteni.

See toimib nii, et järgid järgmisi samme:

1. Esita algne viip, milles palud LLM-il probleem lahendada
1. LLM vastab
1. Hinda vastust ja palu tehisintellektil seda täiustada
1. LLM vastab uuesti, võttes seekord arvesse kriitikat ja pakkudes enda leitud lahendusi

Võid seda protsessi korrata nii mitu korda, kui soovid.

Siin on näide selle võtte kasutamisest:

> Viip: „Loo Pythoni veebiliides, mille marsruudid on products ja customers”

Tehisintellekti vastus:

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

> Viip: paku ülaltoodud koodile 3 täiustust

Tehisintellekti vastus:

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

Nagu näed, täiustab tehisintellekti vastus eespool esitatud esialgset koodi tänu esimese vastuse hindamisele.

### Majeutiline viipamine

Majeutiline viipamine sarnaneb enesetäiustamisega, kuid selle puhul palutakse LLM-il pigem oma vastuseid selgitada. Eesmärk on vähendada LLM-i väljundi vastuolusid, et see jõuaks õige vastuseni. Järgitav töövoog on järgmine:

1. Palu LLM-il küsimusele vastata
1. Palu LLM-il vastuse iga osa põhjalikumalt selgitada.
1. Kui vastuses on vastuolusid, jäta vastuolulised osad kõrvale.

Korda samme 2 ja 3, kuni oled kõik osad läbi vaadanud ja vastusega rahul.

Siin on näidisviip:

> viip: Kuidas koostada 5 sammuga pandeemia leevendamise kriisiplaan?
> LLM-i vastus:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

See esitas 5 sammu, aga kas saame kindlaks teha, kas need on õiged? Palume LLM-il iga sammu selgitada:

> viip: Selgita esimest sammu üksikasjalikumalt. Millised on pandeemiaga seotud riskid?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

Nüüd tahame veenduda, et LLM-il on õigus. Palume tal esimest riski üksikasjalikumalt selgitada ja loodame, et selgitus on eespool toodud vastusega kooskõlas:

> viip: Milline on pandeemia suurim risk ja miks?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Millised on pandeemia kaks suurimat riski?

```text
The two biggest risks are loss of life and loss of business.
```

Nüüd on LLM-i vastus järjepidev: see nimetab kahe suurima riskina „elu” ja „äritegevuse”. Võime järgmise sammu juurde liikuda ja end üsna kindlalt tunda. Siiski ei tohiks LLM-i pimesi usaldada, vaid väljundit tuleb alati kontrollida.

## Väljundi varieerimine

LLM-id on oma olemuselt mittedeterministlikud, mis tähendab, et sama viiba käivitamisel saad iga kord erineva tulemuse. Proovi näiteks järgmist viipa:

> „Genereeri Pythoni veebiliidese kood”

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

Sama viiba uuesti käivitamisel saad veidi teistsuguse vastuse:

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

> Kas varieeruv väljund on siis probleem?

See sõltub sellest, mida soovid teha. Kui vajad kindlat vastust, on see probleem. Kui sulle sobib varieeruv tulemus, näiteks „Koosta mis tahes 3 küsimust geograafia kohta”, pole see probleem.

### Väljundi varieerimine temperatuuri abil

Oleme otsustanud väljundit piirata, et muuta see ennustatavamaks ehk deterministlikumaks. Kuidas seda teha?

Temperatuur on väärtus vahemikus 0 kuni 1: 0 on kõige deterministlikum ja 1 kõige varieeruvam. Vaikeväärtus on 0,7. Vaatame, mis juhtub, kui käivitame sama viiba kaks korda temperatuuriga 0,1:

> „Genereeri Pythoni veebiliidese kood”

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

Viiba uuesti käivitamisel saame järgmise tulemuse:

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

Nende kahe väljundi vahel on vaid väike erinevus. Proovime nüüd vastupidist ja määrame temperatuuriks 0,9:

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

ja teine katse temperatuuriväärtusega 0,9:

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

Nagu näed, ei saaks tulemused olla veelgi erinevamad.

> Pane tähele, et väljundi varieerimiseks saab muuta veel mitut parameetrit, näiteks top-k, top-p, korduste karistus, pikkuse karistus ja mitmekesisuse karistus, kuid need ei kuulu selle õppekava käsitlusalasse.

## Head tavad

Saad soovitud tulemuse saavutamiseks kasutada mitmesuguseid võtteid. Mida rohkem viipade koostamist harjutad, seda enam kujuneb välja sinu enda stiil.

Lisaks käsitletud võtetele tasub LLM-ile viipade koostamisel meeles pidada ka mõningaid häid tavasid.

Siin on mõned head tavad, mida tasub järgida:

- **Määratle kontekst**. Kontekst on oluline: mida täpsemalt kirjeldad valdkonda, teemat jne, seda parem.
- Piira väljundi mahtu. Kui soovid kindlat arvu üksusi või kindla pikkusega vastust, täpsusta seda.
- **Määratle nii mida kui ka kuidas**. Pea meeles mainida nii seda, mida soovid, kui ka seda, kuidas soovid seda saada, näiteks „Loo Pythonis veebiliides (API), mille marsruudid on products ja customers, ning jaga see kolmeks failiks.”
- **Kasuta malle**. Sageli soovid oma viipadesse lisada ettevõtte andmeid. Selleks kasuta malle. Mallides võivad olla muutujad, mille asendad tegelike andmetega.
- **Kirjuta õigesti**. LLM-id võivad anda õige vastuse, kuid õigesti kirjutades saad parema vastuse.

## Ülesanne

Paigalda hoidla juurkataloogist Flaski ülesande ja näidislahenduse sõltuvused.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Käivita alustusrakendus hoidla juurkataloogist.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Siin on Pythoni kood, mis näitab, kuidas Flaski abil lihtsat API-t luua:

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

Kasuta tehisintellekti assistenti, näiteks GitHub Copilotit või ChatGPT-d, ja rakenda koodi täiustamiseks „self-refine”-tehnikat.

## Lahendus

Proovi ülesanne lahendada, lisades koodi sobivad viibad.

> [!TIP]
> Sõnasta viip, milles palud koodi täiustada. Hea mõte on piirata täiustuste arvu. Võid paluda koodi täiustada ka kindlal viisil, näiteks parandada arhitektuuri, jõudlust või turvalisust.

[Lahendus](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Pärast alustusrakenduse serveri seiskamist käivita lahendus samas Pythoni keskkonnas.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Teadmiste kontroll

Miks kasutada mõttekäigu-põhist viipamist? Näita mulle üht õiget ja kaht valet vastust.

1. LLM-ile probleemi lahendamise õpetamiseks.
1. B. LLM-ile koodis vigade leidmise õpetamiseks.
1. C. Selleks, et LLM pakuks välja erinevaid lahendusi.

A: 1, sest mõttekäigu-põhine viipamine tähendab LLM-ile probleemi lahendamise õpetamist, esitades talle sammude jada ning sarnaseid probleeme ja nende lahenduskäike.

## 🚀 Väljakutse

Kasutasid ülesandes just self-refine-tehnikat. Vali üks enda loodud programm ja mõtle, milliseid täiustusi sooviksid selles teha. Seejärel kasuta self-refine-tehnikat, et kavandatud muudatused ellu viia. Mida arvad tulemusest – kas see oli parem või halvem?

## Tubli töö! Jätka õppimist

Pärast selle õppetunni läbimist tutvu ka meie [generatiivse tehisintellekti õppematerjalide kogumikuga](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) et oma teadmisi generatiivsest tehisintellektist veelgi täiendada!

Liigu edasi 6. õppetunni juurde, kus rakendame oma viipade koostamise teadmisi, luues [teksti genereerivaid rakendusi](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->