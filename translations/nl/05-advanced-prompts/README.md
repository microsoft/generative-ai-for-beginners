# Geavanceerde prompts maken

[![Geavanceerde prompts maken](../../../translated_images/nl/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Laten we enkele inzichten uit het vorige hoofdstuk opfrissen:

> Prompt _engineering_ is het proces waarbij we **het model naar relevantere antwoorden sturen** door nuttigere instructies of context te geven.

Er zijn ook twee stappen bij het schrijven van prompts: de prompt samenstellen door relevante context te geven, en _optimalisatie_, de prompt geleidelijk verbeteren.

Op dit punt begrijpen we de basis van het schrijven van prompts, maar we moeten dieper ingaan op het onderwerp. In dit hoofdstuk ga je van het uitproberen van verschillende prompts naar het begrijpen waarom de ene prompt beter is dan de andere. Je leert hoe je prompts samenstelt met behulp van enkele basistechnieken die op elk LLM kunnen worden toegepast.

## Inleiding

In dit hoofdstuk behandelen we de volgende onderwerpen:

- Breid je kennis van prompt engineering uit door verschillende technieken op je prompts toe te passen.
- Configureer je prompts om de uitvoer te variëren.

## Leerdoelen

Na afloop van deze les kun je:

- Technieken voor prompt engineering toepassen die het resultaat van je prompts verbeteren.
- Prompts maken met variabele of deterministische uitvoer.

## Prompt engineering

Prompt engineering is het proces van het maken van prompts die het gewenste resultaat opleveren. Prompt engineering omvat meer dan alleen het schrijven van een tekstprompt. Het is geen technisch vakgebied, maar eerder een verzameling technieken die je kunt toepassen om het gewenste resultaat te bereiken.

### Een voorbeeld van een prompt

Laten we een eenvoudige prompt zoals deze nemen:

> Genereer 10 vragen over aardrijkskunde.

In deze prompt pas je eigenlijk een reeks verschillende prompttechnieken toe.

Laten we dit eens nader bekijken.

- **Context**, je geeft aan dat het over aardrijkskunde moet gaan.
- **De uitvoer beperken**, je wilt niet meer dan 10 vragen.

### Beperkingen van eenvoudige prompts

Je krijgt mogelijk wel of niet het gewenste resultaat. Je krijgt vragen gegenereerd, maar aardrijkskunde is een breed onderwerp en mogelijk krijg je niet wat je wilt, om de volgende redenen:

- **Breed onderwerp**, je weet niet of het over landen, hoofdsteden, rivieren enzovoort zal gaan.
- **Indeling**, wat als je wilt dat de vragen op een bepaalde manier worden opgemaakt?

Zoals je ziet, komt er veel kijken bij het maken van prompts.

Tot nu toe hebben we een eenvoudig voorbeeld van een prompt gezien, maar generatieve AI kan veel meer en kan mensen in uiteenlopende functies en sectoren helpen. Laten we nu enkele basistechnieken verkennen.

### Technieken voor prompten

Allereerst moeten we begrijpen dat prompten een _emergente_ eigenschap van een LLM is. Dit betekent dat het geen functie is die in het model is ingebouwd, maar iets wat we ontdekken terwijl we het model gebruiken.

Er zijn enkele basistechnieken die we kunnen gebruiken om een LLM prompts te geven. Laten we die verkennen.

- **Zero-shot-prompting**, dit is de meest basale vorm van prompten. Het is één enkele prompt die het LLM om een antwoord vraagt, uitsluitend op basis van de trainingsgegevens.
- **Few-shot-prompting**, bij deze vorm van prompten leid je het LLM door een of meer voorbeelden te geven waarop het kan voortbouwen om een antwoord te genereren.
- **Redeneringsketen**, bij deze vorm van prompten vertel je het LLM hoe het een probleem in stappen moet opsplitsen.
- **Gegenereerde kennis**, om het antwoord op een prompt te verbeteren, kun je naast je prompt gegenereerde feiten of kennis meegeven.
- **Van eenvoudig naar complex**, net als bij redeneringsketens draait deze techniek om het opsplitsen van een probleem in een reeks stappen en het vervolgens laten uitvoeren van die stappen in de juiste volgorde.
- **Zelfverfijning**, bij deze techniek bekritiseer je de uitvoer van het LLM en vraag je het die vervolgens te verbeteren.
- **Maieutisch prompten**. Je wilt er hier voor zorgen dat het antwoord van het LLM klopt en vraagt het verschillende onderdelen van het antwoord uit te leggen. Dit is een vorm van zelfverfijning.

### Zero-shot-prompting

Deze manier van prompten is heel eenvoudig en bestaat uit één enkele prompt. Waarschijnlijk gebruik je deze techniek al wanneer je begint met leren over LLM's. Hier is een voorbeeld:

- Prompt: "Wat is algebra?"
- Antwoord: "Algebra is een tak van de wiskunde die wiskundige symbolen en de regels voor het bewerken van deze symbolen bestudeert."

### Few-shot-prompting

Deze manier van prompten helpt het model door samen met de opdracht enkele voorbeelden te geven. Het bestaat uit één enkele prompt met aanvullende taakgerichte gegevens. Hier is een voorbeeld:

- Prompt: "Schrijf een gedicht in de stijl van Shakespeare. Hier zijn enkele voorbeelden van sonnetten van Shakespeare:
  Sonnet 18: 'Zal ik u vergelijken met een zomerdag? Gij zijt lieflijker en gematigder...'
  Sonnet 116: 'Laat mij geen belemmeringen erkennen bij het huwelijk van twee oprechte zielen. Liefde is geen liefde als zij verandert wanneer zij verandering ziet...'
  Sonnet 132: 'Uw ogen heb ik lief, en zij, alsof zij medelijden met mij hebben, wetend dat uw hart mij met minachting kwelt,...'
  Schrijf nu een sonnet over de schoonheid van de maan."
- Antwoord: "Aan de hemel schittert de maan zachtjes, in zilveren licht dat haar lieflijke gratie verspreidt,..."

Voorbeelden geven het LLM context, een indeling of een stijl voor de gewenste uitvoer. Ze helpen het model de specifieke taak te begrijpen en nauwkeurigere en relevantere antwoorden te genereren.

### Redeneringsketen

Redeneringsketens zijn een heel interessante techniek, omdat je het LLM hierbij door een reeks stappen leidt. Het idee is om het LLM zo instructies te geven dat het begrijpt hoe het iets moet doen. Bekijk het volgende voorbeeld, met en zonder redeneringsketen:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

Het LLM antwoordt met 5, wat onjuist is. Het juiste antwoord is 1 appel, zoals blijkt uit de berekening (5 -3 -2 + 1 = 1).

Hoe kunnen we het LLM dit dan correct leren doen?

Laten we redeneringsketens proberen. Dit houdt in:

1. Geef het LLM een vergelijkbaar voorbeeld.
1. Toon de berekening en laat zien hoe je die correct uitvoert.
1. Geef de oorspronkelijke prompt.

Zo doe je dat:

- Prompt: "Lisa heeft 7 appels, gooit 1 appel weg, geeft 4 appels aan Bart en Bart geeft er één terug:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice heeft 5 appels, gooit 3 appels weg, geeft er 2 aan Bob en Bob geeft er één terug. Hoeveel appels heeft Alice?"
  Antwoord: 1

Merk op dat we aanzienlijk langere prompts schrijven met een extra voorbeeld en een berekening, gevolgd door de oorspronkelijke prompt, en zo komen we op het juiste antwoord: 1.

Zoals je ziet, is redeneren in stappen een zeer krachtige techniek.

### Gegenereerde kennis

Vaak wil je bij het samenstellen van een prompt de gegevens van je eigen bedrijf gebruiken. Een deel van de prompt moet afkomstig zijn van het bedrijf en het andere deel moet de eigenlijke prompt zijn waar je in geïnteresseerd bent.

Als voorbeeld: zo kan je prompt eruitzien als je in de verzekeringsbranche werkt:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Hierboven zie je hoe de prompt met behulp van een sjabloon is samengesteld. In het sjabloon staan een aantal variabelen, aangeduid met `{{variable}}`, die worden vervangen door daadwerkelijke waarden uit een API van het bedrijf.

Hier volgt een voorbeeld van hoe de prompt eruit kan zien nadat de variabelen zijn vervangen door inhoud van je bedrijf:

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

Als je deze prompt aan een LLM geeft, levert dat een antwoord op zoals dit:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Zoals je ziet, stelt het ook een levensverzekering voor, wat niet zou moeten. Dit resultaat geeft aan dat we de prompt moeten optimaliseren door duidelijker te maken wat wel is toegestaan. Na wat _probeerwerk_, komen we tot de volgende prompt:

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

Merk op dat het toevoegen van _type_ en _kosten_ en ook het gebruik van het trefwoord _beperk_ het LLM helpt te begrijpen wat we willen.

Nu krijgen we het volgende antwoord:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Het doel van dit voorbeeld was te laten zien dat we, hoewel we een basistechniek gebruiken zoals _gegenereerde kennis_, de prompt in de meeste gevallen nog steeds moeten optimaliseren om het gewenste resultaat te bereiken.

### Van eenvoudig naar complex

Het idee achter prompting van eenvoudig naar complex is om een groter probleem op te splitsen in deelproblemen. Zo help je het LLM om het grotere probleem te "overwinnen". Een goed voorbeeld is datawetenschap, waarbij je het LLM kunt vragen een probleem als volgt op te splitsen:

> Prompt: Hoe voer je datawetenschap uit in 5 stappen?

Je AI-assistent antwoordt dan met:

1. Gegevens verzamelen
1. Gegevens opschonen
1. Gegevens analyseren
1. Gegevens visualiseren
1. Gegevens presenteren

### Zelfverfijning: de resultaten bekritiseren

Je kunt de uitvoer van generatieve AI en LLM's niet zomaar vertrouwen. Je moet die controleren. Een LLM presenteert immers alleen wat waarschijnlijk het volgende is om te zeggen, niet wat juist is. Daarom is het een goed idee het LLM zichzelf te laten bekritiseren. Dat brengt ons bij de techniek van zelfverfijning.

De werkwijze bestaat uit de volgende stappen:

1. Eerste prompt waarin je het LLM vraagt een probleem op te lossen
1. Het LLM geeft antwoord
1. Je bekritiseert het antwoord en vraagt de AI het te verbeteren
1. Het LLM antwoordt opnieuw, houdt deze keer rekening met de kritiek en stelt oplossingen voor die het zelf heeft bedacht

Je kunt dit proces zo vaak herhalen als je wilt.

Hier is een voorbeeld van deze techniek:

> Prompt: "Maak een Python-web-API met routes voor producten en klanten"

Antwoord van de AI:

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

> Prompt: geef 3 verbeteringen voor de bovenstaande code

Antwoord van de AI:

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

Zoals je ziet, verbetert het bovenstaande AI-antwoord de eerst voorgestelde code dankzij de kritiek op het eerste antwoord.

### Maieutisch prompten

Maieutisch prompten is vergelijkbaar met zelfverfijning, maar draait meer om het vragen aan het LLM om zichzelf uit te leggen. Het doel is inconsistenties in de uitvoer van het LLM te verminderen, zodat het tot het juiste antwoord komt. De te volgen werkwijze is:

1. Vraag het LLM een vraag te beantwoorden
1. Vraag het LLM om elk onderdeel van het antwoord uitgebreider uit te leggen.
1. Verwerp de onderdelen die inconsistent zijn als er tegenstrijdigheden zijn.

Herhaal stap 2 en 3 totdat je alle onderdelen hebt behandeld en tevreden bent met het antwoord.

Hier is een voorbeeldprompt:

> prompt: Hoe kan ik in 5 stappen een crisisplan opstellen om een pandemie te beheersen?
> Antwoord van het LLM:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Het heeft 5 stappen vastgesteld, maar kunnen we bepalen of dit klopt? Laten we het LLM vragen elke stap uit te leggen:

> prompt: Leg de eerste stap gedetailleerder uit. Wat zijn de risico's van een pandemie, in detail?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

Nu willen we zeker weten dat het LLM gelijk heeft. Daarom vragen we het om het eerste risico gedetailleerder uit te leggen en hopen we dat het overeenkomt met het bovenstaande antwoord:

> prompt: Wat is bij een pandemie het grootste risico en waarom?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Wat zijn de twee grootste risico's bij een pandemie?

```text
The two biggest risks are loss of life and loss of business.
```

Op dit punt is het LLM consistent en noemt het "leven" en "zaken" als de twee grootste risico's. We kunnen nu doorgaan naar de volgende stap en redelijk vertrouwen hebben in het resultaat. We moeten het LLM echter niet blindelings vertrouwen; we moeten de uitvoer altijd controleren.

## Varieer je uitvoer

LLM's zijn van nature niet-deterministisch. Dat betekent dat je elke keer andere resultaten krijgt wanneer je dezelfde prompt uitvoert. Probeer bijvoorbeeld de volgende prompt:

> "Genereer code voor een Python-web-API"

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

Als je dezelfde prompt opnieuw uitvoert, krijg je een iets ander antwoord:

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

> Is variabele uitvoer dan een probleem?

Dat hangt ervan af wat je probeert te doen. Als je een specifiek antwoord wilt, is het een probleem. Als je tevreden bent met variabele uitvoer, zoals "Genereer willekeurige 3 vragen over aardrijkskunde", dan is het geen probleem.

### De temperatuur gebruiken om je uitvoer te variëren

Oké, we hebben besloten dat we de uitvoer willen beperken en voorspelbaarder, oftewel deterministischer, willen maken. Hoe doen we dat?

Temperatuur is een waarde tussen 0 en 1, waarbij 0 het meest deterministisch is en 1 de meeste variatie oplevert. De standaardwaarde is 0,7. Laten we eens kijken wat er gebeurt wanneer we dezelfde prompt twee keer uitvoeren met de temperatuur ingesteld op 0,1:

> "Genereer code voor een Python-web-API"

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

Als we de prompt opnieuw uitvoeren, krijgen we dit resultaat:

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

Er is maar een klein verschil tussen deze twee uitvoerresultaten. Laten we het nu omgekeerd proberen en de temperatuur instellen op 0,9:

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

en de tweede poging met een temperatuurwaarde van 0,9:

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

Zoals je ziet, zijn de resultaten zo verschillend als maar kan.

> Let op: er zijn meer parameters die je kunt wijzigen om de uitvoer te variëren, zoals top-k, top-p, repetition penalty, length penalty en diversity penalty, maar die vallen buiten de reikwijdte van deze cursus.

## Goede werkwijzen

Je kunt veel technieken toepassen om te proberen te krijgen wat je wilt. Naarmate je steeds vaker prompts gebruikt, ontwikkel je je eigen stijl.

Naast de technieken die we hebben behandeld, zijn er enkele goede werkwijzen om in gedachten te houden wanneer je prompts voor een LLM schrijft.

Hier zijn enkele goede werkwijzen om in gedachten te houden:

- **Geef context op**. Context is belangrijk. Hoe meer je kunt specificeren, zoals het domein, het onderwerp enzovoort, hoe beter.
- Beperk de uitvoer. Als je een specifiek aantal items of een bepaalde lengte wilt, geef dat dan aan.
- **Geef zowel aan wat als hoe**. Vergeet niet te vermelden wat je wilt én hoe je het wilt, bijvoorbeeld: "Maak een Python-web-API met de routes products en customers en verdeel die over 3 bestanden".
- **Gebruik sjablonen**. Vaak wil je je prompts verrijken met gegevens van je bedrijf. Gebruik hiervoor sjablonen. Sjablonen kunnen variabelen bevatten die je vervangt door daadwerkelijke gegevens.
- **Spel correct**. LLM's kunnen je een correct antwoord geven, maar als je correct spelt, krijg je een beter antwoord.

## Opdracht

Installeer vanuit de hoofdmap van de repository de afhankelijkheden voor de Flask-opdracht en de referentieoplossing.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Voer de startcode uit vanuit de hoofdmap van de repository.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Hier is Python-code die laat zien hoe je met Flask een eenvoudige API bouwt:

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

Gebruik een AI-assistent zoals GitHub Copilot of ChatGPT en pas de techniek 'self-refine' toe om de code te verbeteren.

## Oplossing

Probeer de opdracht op te lossen door geschikte prompts aan de code toe te voegen.

> [!TIP]
> Formuleer een prompt waarin je vraagt om de code te verbeteren. Het is een goed idee om het aantal verbeteringen te beperken. Je kunt ook vragen om de code op een bepaalde manier te verbeteren, bijvoorbeeld qua architectuur, prestaties, beveiliging enzovoort.

[Oplossing](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Stop de startserver en voer de oplossing uit met dezelfde Python-omgeving.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Kenniscontrole

Waarom zou ik chain-of-thought prompting gebruiken? Geef 1 correct antwoord en 2 onjuiste antwoorden.

1. Om de LLM te leren hoe die een probleem kan oplossen.
1. B, Om de LLM te leren fouten in code te vinden.
1. C, Om de LLM verschillende oplossingen te laten bedenken.

A: 1, omdat chain-of-thought draait om de LLM te laten zien hoe die een probleem kan oplossen door een reeks stappen te geven, evenals vergelijkbare problemen en de manier waarop die zijn opgelost.

## 🚀 Uitdaging

Je hebt zojuist in de opdracht de techniek self-refine gebruikt. Neem een programma dat je hebt gebouwd en bedenk welke verbeteringen je erop zou willen toepassen. Gebruik nu de techniek self-refine om de voorgestelde wijzigingen door te voeren. Wat vond je van het resultaat: beter of slechter?

## Goed gedaan! Ga verder met leren

Bekijk na het afronden van deze les onze [leercollectie over generatieve AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) om je kennis van generatieve AI verder te verdiepen!

Ga naar les 6, waar we onze kennis van Prompt Engineering in de praktijk brengen door [apps voor tekstgeneratie te bouwen](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->