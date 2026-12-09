# Geavanceerde prompts maken

[![Geavanceerde prompts maken](../../../translated_images/nl/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Laten we een paar inzichten uit het vorige hoofdstuk samenvatten:

> Prompt _engineering_ is het proces waarbij we **het model naar relevantere antwoorden leiden** door nuttigere instructies of context te geven.

Er zijn ook twee stappen bij het schrijven van prompts: de prompt samenstellen door relevante context te bieden, en _optimalisatie_: de prompt geleidelijk verbeteren.

Op dit punt hebben we enig basisinzicht in het schrijven van prompts, maar we moeten dieper ingaan op de materie. In dit hoofdstuk ga je van het uitproberen van verschillende prompts naar het begrijpen waarom de ene prompt beter is dan de andere. Je leert hoe je prompts samenstelt aan de hand van een aantal basistechnieken die op elke LLM kunnen worden toegepast.

## Inleiding

In dit hoofdstuk behandelen we de volgende onderwerpen:

- Breid je kennis van prompt engineering uit door verschillende technieken op je prompts toe te passen.
- Je prompts zo configureren dat de uitvoer varieert.

## Leerdoelen

Na het voltooien van deze les kun je:

- Prompt-engineeringtechnieken toepassen die het resultaat van je prompts verbeteren.
- Prompting uitvoeren met gevarieerde of deterministische resultaten.

## Prompt engineering

Prompt engineering is het proces van het maken van prompts die het gewenste resultaat opleveren. Er komt meer kijken bij prompt engineering dan alleen het schrijven van een tekstprompt. Prompt engineering is geen technische discipline, maar eerder een reeks technieken die je kunt toepassen om het gewenste resultaat te krijgen.

### Een voorbeeld van een prompt

Laten we een eenvoudige prompt nemen, zoals deze:

> Genereer 10 vragen over aardrijkskunde.

In deze prompt pas je eigenlijk een reeks verschillende prompttechnieken toe.

Laten we dit uitsplitsen.

- **Context**: je geeft aan dat het over 'aardrijkskunde' moet gaan.
- **De uitvoer beperken**: je wilt niet meer dan 10 vragen.

### Beperkingen van eenvoudige prompting

Misschien krijg je wel, misschien krijg je niet het gewenste resultaat. Je krijgt je vragen gegenereerd, maar aardrijkskunde is een breed onderwerp en misschien krijg je niet wat je wilt om de volgende redenen:

- **Breed onderwerp**: je weet niet of het over landen, hoofdsteden, rivieren enzovoort zal gaan.
- **Opmaak**: wat als je de vragen in een bepaalde vorm opgemaakt wilt hebben?

Zoals je ziet, moet je bij het maken van prompts met veel zaken rekening houden.

Tot nu toe hebben we een eenvoudig voorbeeld van een prompt gezien, maar generatieve AI kan nog veel meer en kan mensen in verschillende functies en sectoren helpen. Laten we nu enkele basistechnieken bekijken.

### Promptingtechnieken

Ten eerste moeten we begrijpen dat prompting een _emergente_ eigenschap van een LLM is. Dat betekent dat dit geen functie is die in het model is ingebouwd, maar iets wat we ontdekken terwijl we het model gebruiken.

Er zijn enkele basistechnieken die we kunnen gebruiken om een LLM prompts te geven. Laten we ze bekijken.

- **Zero-shot prompting**: dit is de meest basale vorm van prompting. Het is één enkele prompt die de LLM om een antwoord vraagt dat uitsluitend op de trainingsgegevens is gebaseerd.
- **Few-shot prompting**: bij deze vorm van prompting wordt de LLM aangestuurd door een of meer voorbeelden te geven waarop het model zich kan baseren om een antwoord te genereren.
- **Chain-of-thought**: bij deze vorm van prompting vertel je de LLM hoe die een probleem in stappen moet opsplitsen.
- **Gegenereerde kennis**: om het antwoord op een prompt te verbeteren, kun je naast je prompt gegenereerde feiten of kennis toevoegen.
- **Van weinig naar veel**: net als bij chain-of-thought draait deze techniek om het opsplitsen van een probleem in een reeks stappen en vervolgens vragen om die stappen in de juiste volgorde uit te voeren.
- **Zelfverfijning**: bij deze techniek bekritiseer je de uitvoer van de LLM en vraag je het model die vervolgens te verbeteren.
- **Maieutische prompting**. Hierbij wil je ervoor zorgen dat het antwoord van de LLM correct is en vraag je het model om verschillende onderdelen van het antwoord uit te leggen. Dit is een vorm van zelfverfijning.

### Zero-shot prompting

Deze stijl van prompting is heel eenvoudig en bestaat uit één enkele prompt. Dit is waarschijnlijk de techniek die je gebruikt wanneer je begint met leren over LLM's. Hier is een voorbeeld:

- Prompt: "Wat is algebra?"
- Antwoord: "Algebra is een tak van de wiskunde waarin wiskundige symbolen en de regels voor het bewerken van deze symbolen worden bestudeerd."

### Few-shot prompting

Deze stijl van prompting helpt het model door bij de opdracht enkele voorbeelden te geven. Het bestaat uit één enkele prompt met aanvullende taakspecifieke gegevens. Hier is een voorbeeld:

- Prompt: "Schrijf een gedicht in de stijl van Shakespeare. Hier zijn enkele voorbeelden van sonnetten van Shakespeare:
  Sonnet 18: 'Zal ik je vergelijken met een zomerdag? Jij bent lieflijker en gematigder...'
  Sonnet 116: 'Laat me geen hinderpalen opwerpen voor het huwelijk van ware zielen. Liefde is geen liefde die verandert wanneer zij verandering aantreft...'
  Sonnet 132: 'Jouw ogen heb ik lief, en zij, alsof ze medelijden met me hebben, wetend dat jouw hart me met minachting kwelt,...'
  Schrijf nu een sonnet over de schoonheid van de maan."
- Antwoord: "Hoog aan de hemel straalt de maan zo zacht, in zilv'ren licht, dat sierlijk over alles waakt,..."

Voorbeelden geven de LLM context, opmaak of stijl van de gewenste uitvoer. Ze helpen het model de specifieke taak te begrijpen en nauwkeurigere en relevantere antwoorden te genereren.

### Chain-of-thought

Chain-of-thought is een bijzonder interessante techniek, omdat je de LLM daarbij door een reeks stappen leidt. Het idee is om de LLM zo te instrueren dat het model begrijpt hoe het iets moet doen. Bekijk het volgende voorbeeld, met en zonder chain-of-thought:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

De LLM antwoordt met 5, wat onjuist is. Het juiste antwoord is 1 appel, op basis van de berekening (5 -3 -2 + 1 = 1).

Hoe kunnen we de LLM dan leren dit goed te doen?

Laten we chain-of-thought proberen. Chain-of-thought toepassen betekent:

1. Geef de LLM een vergelijkbaar voorbeeld.
1. Laat de berekening zien en hoe je die correct uitvoert.
1. Geef de oorspronkelijke prompt.

Zo doe je dat:

- Prompt: "Lisa heeft 7 appels, gooit 1 appel weg, geeft 4 appels aan Bart en Bart geeft er één terug:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice heeft 5 appels, gooit 3 appels weg, geeft er 2 aan Bob en Bob geeft er één terug. Hoeveel appels heeft Alice?"
  Antwoord: 1

Merk op dat we aanzienlijk langere prompts schrijven, met een ander voorbeeld, een berekening en vervolgens de oorspronkelijke prompt, en zo komen we tot het juiste antwoord: 1.

Zoals je ziet, is chain-of-thought een zeer krachtige techniek.

### Gegenereerde kennis

Vaak wil je bij het samenstellen van een prompt daarvoor gegevens van je eigen bedrijf gebruiken. Je wilt dat een deel van de prompt afkomstig is van het bedrijf en het andere deel bestaat uit de eigenlijke prompt waarin je geïnteresseerd bent.

Zo zou je prompt er bijvoorbeeld uit kunnen zien als je in de verzekeringsbranche werkt:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Hierboven zie je hoe de prompt met behulp van een sjabloon wordt samengesteld. In het sjabloon staan een aantal variabelen, aangeduid met `{{variable}}`, die worden vervangen door echte waarden uit een API van het bedrijf.

Zo zou de prompt eruit kunnen zien nadat de variabelen zijn vervangen door inhoud van je bedrijf:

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

Als je deze prompt aan een LLM voorlegt, krijg je een antwoord zoals dit:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Zoals je ziet, stelt het model ook een levensverzekering voor, wat het niet zou moeten doen. Dit resultaat geeft aan dat we de prompt moeten optimaliseren door die duidelijker te maken over wat wel is toegestaan. Na wat _trial-and-error_ komen we tot de volgende prompt:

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

Merk op dat het toevoegen van _type_ en _cost_ en het gebruik van het trefwoord _restrict_ de LLM helpt te begrijpen wat we willen.

Nu krijgen we het volgende antwoord:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Het doel van dit voorbeeld was te laten zien dat we, ook als we een basistechniek zoals _gegenereerde kennis_ gebruiken, de prompt in de meeste gevallen nog steeds moeten optimaliseren om het gewenste resultaat te krijgen.

### Van weinig naar veel

Het idee achter prompting van weinig naar veel is om een groter probleem op te splitsen in deelproblemen. Zo help je de LLM om het grotere probleem te 'overwinnen'. Een goed voorbeeld is datawetenschap, waarbij je de LLM kunt vragen een probleem als volgt op te delen:

> Prompt: Hoe voer je datawetenschap uit in 5 stappen?

Je AI-assistent antwoordt dan met:

1. Gegevens verzamelen
1. Gegevens opschonen
1. Gegevens analyseren
1. Gegevens in een grafiek weergeven
1. Gegevens presenteren

### Zelfverfijning: de resultaten bekritiseren

Je kunt de uitvoer van generatieve AI's en LLM's niet vertrouwen. Je moet die controleren. De LLM geeft je immers alleen weer wat het volgende meest waarschijnlijke is om te zeggen, niet wat correct is. Daarom is het een goed idee om de LLM zichzelf te laten bekritiseren. Dat brengt ons bij de techniek van zelfverfijning.

De techniek werkt als volgt:

1. Eerste prompt waarin je de LLM vraagt een probleem op te lossen
1. De LLM antwoordt
1. Je bekritiseert het antwoord en vraagt de AI om het te verbeteren
1. De LLM antwoordt opnieuw, dit keer met inachtneming van de kritiek en met suggesties voor oplossingen die het model heeft bedacht

Je kunt dit proces zo vaak herhalen als je wilt.

Hier is een voorbeeld van deze techniek:

> Prompt: "Maak een Python-web-API met routes voor producten en klanten"

AI-antwoord:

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

> Prompt: stel 3 verbeteringen voor voor de bovenstaande code

AI-antwoord:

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

### Maieutische prompting

Maieutische prompting is een techniek die lijkt op zelfverfijning, maar draait meer om de LLM te vragen zichzelf uit te leggen. Het doel is tegenstrijdigheden in de uitvoer van de LLM te verminderen en ervoor te zorgen dat het model tot het juiste antwoord komt. De te volgen werkwijze is:

1. Vraag de LLM om een vraag te beantwoorden
1. Vraag de LLM om elk onderdeel van het antwoord uitgebreider uit te leggen.
1. Als er tegenstrijdigheden zijn, verwerp dan de onderdelen die niet consistent zijn.

Herhaal stap 2 en 3 totdat je alle onderdelen hebt doorgenomen en tevreden bent met het antwoord.

Hier is een voorbeeldprompt:

> prompt: Hoe kan ik in 5 stappen een crisisplan opstellen om een pandemie te beperken?
> Antwoord van de LLM:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Er zijn 5 stappen vastgesteld, maar kunnen we bepalen of ze correct zijn? Laten we de LLM vragen elke stap uit te leggen:

> prompt: Leg de eerste stap uitgebreider uit. Wat zijn de risico's van een pandemie, in detail?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

Op dit punt willen we zeker weten dat de LLM het bij het rechte eind heeft. Daarom vragen we het model het eerste risico uitgebreider uit te leggen en hopen we dat dit overeenkomt met het bovenstaande antwoord:

> prompt: Wat is tijdens een pandemie het grootste risico en waarom?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Wat zijn de twee grootste risico's tijdens een pandemie?

```text
The two biggest risks are loss of life and loss of business.
```

Op dit punt is de LLM consistent en noemt het 'leven' en 'bedrijfsleven' als de twee grootste risico's. We kunnen nu doorgaan naar de volgende stap en redelijk veel vertrouwen hebben. We moeten de LLM echter niet blindelings vertrouwen; we moeten de uitvoer altijd controleren.

## Varieer je uitvoer

LLM's zijn van nature niet-deterministisch, wat betekent dat je elke keer dat je dezelfde prompt uitvoert andere resultaten krijgt. Probeer bijvoorbeeld de volgende prompt:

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

> Is gevarieerde uitvoer dus een probleem?

Dat hangt ervan af wat je probeert te doen. Als je een specifiek antwoord wilt, is het een probleem. Als je een gevarieerde uitvoer zoals 'Genereer 3 willekeurige vragen over aardrijkskunde' prima vindt, is het geen probleem.

### De temperatuur gebruiken om je uitvoer te variëren

Oké, we hebben dus besloten dat we de uitvoer willen beperken om die voorspelbaarder en dus deterministischer te maken. Hoe doen we dat?

De temperatuur is een waarde tussen 0 en 1, waarbij 0 het meest deterministisch is en 1 de meeste variatie oplevert. De standaardwaarde is 0,7. Laten we bekijken wat er gebeurt als we dezelfde prompt twee keer uitvoeren met de temperatuur ingesteld op 0,1:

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

Als je de prompt opnieuw uitvoert, krijg je dit resultaat:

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

Er is slechts een klein verschil tussen deze twee resultaten. Laten we het tegenovergestelde proberen en de temperatuur instellen op 0,9:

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

en de tweede poging met 0,9 als temperatuurwaarde:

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

> Opmerking: er zijn meer parameters die je kunt aanpassen om de uitvoer te variëren, zoals top-k, top-p, repetition penalty, length penalty en diversity penalty, maar die vallen buiten het bestek van deze cursus.

## Goede werkwijzen

Er zijn veel praktijken die je kunt toepassen om te proberen te krijgen wat je wilt. Je zult je eigen stijl vinden naarmate je steeds vaker prompts gebruikt.

Naast de technieken die we hebben behandeld, zijn er enkele goede praktijken om in gedachten te houden wanneer je een LLM een prompt geeft.

Hier zijn enkele goede praktijken om in gedachten te houden:

- **Specificeer de context**. Context is belangrijk; hoe meer je kunt specificeren, zoals het domein, onderwerp, enzovoort, hoe beter.
- Beperk de uitvoer. Als je een specifiek aantal items of een specifieke lengte wilt, geef dat dan aan.
- **Specificeer zowel wat als hoe**. Vergeet niet te vermelden wat je wilt én hoe je het wilt, bijvoorbeeld: "Maak een Python Web API met de routes products en customers en verdeel deze over 3 bestanden".
- **Gebruik sjablonen**. Vaak wil je je prompts verrijken met gegevens van je bedrijf. Gebruik hiervoor sjablonen. Sjablonen kunnen variabelen bevatten die je vervangt door daadwerkelijke gegevens.
- **Spel correct**. LLM's geven je misschien een correct antwoord, maar als je correct spelt, krijg je een beter antwoord.

## Opdracht

Installeer vanuit de hoofdmap van de repository de afhankelijkheden voor de Flask-opdracht en de referentieoplossing.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Voer de starter uit vanuit de hoofdmap van de repository.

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

Gebruik een AI-assistent zoals GitHub Copilot of ChatGPT en pas de techniek "self-refine" toe om de code te verbeteren.

## Oplossing

Probeer de opdracht op te lossen door geschikte prompts aan de code toe te voegen.

> [!TIP]
> Formuleer een prompt om het te vragen iets te verbeteren; het is een goed idee om het aantal verbeteringen te beperken. Je kunt ook vragen om het op een bepaalde manier te verbeteren, bijvoorbeeld op het gebied van architectuur, prestaties, beveiliging, enzovoort.

[Oplossing](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Stop de starterserver en voer de oplossing vervolgens uit met dezelfde Python-omgeving.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Kennistest

Waarom zou ik chain-of-thought-prompting gebruiken? Geef me 1 juist antwoord en 2 onjuiste antwoorden.

1. Om de LLM te leren hoe die een probleem moet oplossen.
1. B, Om de LLM te leren fouten in code te vinden.
1. C, Om de LLM opdracht te geven met verschillende oplossingen te komen.

A: 1, omdat chain-of-thought inhoudt dat je de LLM laat zien hoe die een probleem kan oplossen door een reeks stappen te geven, evenals vergelijkbare problemen en de manier waarop die zijn opgelost.

## 🚀 Uitdaging

Je hebt zojuist de self-refine-techniek gebruikt bij de opdracht. Kies een programma dat je hebt gebouwd en bedenk welke verbeteringen je erop zou willen toepassen. Gebruik nu de self-refine-techniek om de voorgestelde wijzigingen toe te passen. Wat vond je van het resultaat: beter of slechter?

## Goed gedaan! Ga verder met leren

Bekijk na het voltooien van deze les onze [Generatieve AI-leercollectie](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) om je kennis van generatieve AI verder uit te breiden!

Ga naar les 6, waar we onze kennis van prompt engineering toepassen door [apps voor tekstgeneratie te bouwen](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->