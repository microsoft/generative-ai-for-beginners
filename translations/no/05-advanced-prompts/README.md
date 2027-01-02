# Opprette avanserte prompter

[![Opprette avanserte prompter](../../../translated_images/no/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

La oss oppsummere noe av det vi lærte i forrige kapittel:

> Prompt _utforming_ er prosessen der vi **veileder modellen mot mer relevante svar** ved å gi mer nyttige instruksjoner eller mer kontekst.

Det er også to trinn når du skriver prompter: å sette sammen prompten ved å gi relevant kontekst, og _optimalisering_, av hvordan prompten gradvis kan forbedres.

Nå har vi en grunnleggende forståelse av hvordan vi skriver prompter, men vi må gå mer i dybden. I dette kapittelet går du fra å prøve ut ulike prompter til å forstå hvorfor én prompt er bedre enn en annen. Du lærer å sette sammen prompter ved hjelp av noen grunnleggende teknikker som kan brukes med alle LLM-er.

## Innledning

I dette kapittelet skal vi gå gjennom følgende emner:

- Utvid kunnskapen din om promptutforming ved å bruke ulike teknikker i promptene dine.
- Konfigurer promptene dine slik at resultatet varierer.

## Læringsmål

Når du har fullført denne leksjonen, skal du kunne:

- Bruke teknikker for promptutforming som forbedrer resultatet av promptene dine.
- Lage prompter som gir enten varierte eller deterministiske resultater.

## Promptutforming

Promptutforming er prosessen med å lage prompter som gir det ønskede resultatet. Promptutforming handler om mer enn bare å skrive en tekstprompt. Det er ikke en ingeniørdisiplin, men snarere et sett med teknikker du kan bruke for å oppnå ønsket resultat.

### Et eksempel på en prompt

La oss se på en enkel prompt som denne:

> Generer 10 spørsmål om geografi.

I denne prompten bruker du faktisk flere ulike promptteknikker.

La oss dele dette opp.

- **Kontekst**, du angir at den skal handle om «geografi».
- **Begrensning av resultatet**, du vil ha maksimalt 10 spørsmål.

### Begrensninger ved enkel prompting

Det er ikke sikkert at du får ønsket resultat. Du får generert spørsmål, men geografi er et stort tema, og det er ikke sikkert at resultatet blir slik du ønsker, av følgende grunner:

- **Stort tema**, du vet ikke om spørsmålene kommer til å handle om land, hovedsteder, elver og så videre.
- **Format**, hva om du ville at spørsmålene skulle formateres på en bestemt måte?

Som du ser, er det mye å ta hensyn til når du lager prompter.

Så langt har vi sett på et enkelt eksempel på en prompt, men generativ KI kan gjøre mye mer for å hjelpe mennesker i ulike roller og bransjer. La oss se nærmere på noen grunnleggende teknikker.

### Teknikker for prompting

Først må vi forstå at prompting er en _emergent_ egenskap ved en LLM. Det betyr at dette ikke er en funksjon som er innebygd i modellen, men noe vi oppdager når vi bruker modellen.

Det finnes noen grunnleggende teknikker vi kan bruke for å prompte en LLM. La oss utforske dem.

- **Zero-shot-prompting**, dette er den mest grunnleggende formen for prompting. Det er én enkelt prompt som ber LLM-en om et svar basert utelukkende på treningsdataene dens.
- **Few-shot-prompting**, denne typen prompting veileder LLM-en ved å gi ett eller flere eksempler som den kan støtte seg på når den genererer svaret.
- **Tankerekke**, denne typen prompting forteller LLM-en hvordan den skal dele opp et problem i trinn.
- **Generert kunnskap**, for å forbedre svaret på en prompt kan du i tillegg gi prompten genererte fakta eller kunnskap.
- **Fra minst til mest**, i likhet med tankerekke handler denne teknikken om å dele opp et problem i en serie trinn og deretter be om at trinnene utføres i riktig rekkefølge.
- **Selvforbedring**, denne teknikken handler om å kritisere resultatet fra LLM-en og deretter be den om å forbedre det.
- **Maieutisk prompting**. Her vil du sikre at svaret fra LLM-en er riktig, så du ber den forklare ulike deler av svaret. Dette er en form for selvforbedring.

### Zero-shot-prompting

Denne typen prompting er svært enkel og består av én enkelt prompt. Det er sannsynligvis denne teknikken du bruker når du begynner å lære om LLM-er. Her er et eksempel:

- Prompt: «Hva er algebra?»
- Svar: «Algebra er en gren av matematikken som studerer matematiske symboler og reglene for hvordan disse symbolene kan manipuleres.»

### Few-shot-prompting

Denne typen prompting hjelper modellen ved å gi den noen eksempler sammen med forespørselen. Den består av én enkelt prompt med ekstra, oppgavespesifikke data. Her er et eksempel:

- Prompt: «Skriv et dikt i Shakespeare-stil. Her er noen eksempler på Shakespeare-sonetter:
  Sonett 18: «Skal jeg sammenligne deg med en sommerdag? Du er vakrere og mer mild ...»
  Sonett 116: «La meg ikke hindre foreningen av sanne sinn. Kjærlighet er ikke kjærlighet dersom den endres når forandring oppstår ...»
  Sonett 132: «Jeg elsker dine øyne, og de, som har medynk med meg, vet at ditt hjerte piner meg med forakt, ...»
  Skriv nå en sonett om månens skjønnhet.»
- Svar: «På himmelen skinner månen mildt, i sølvglans som kaster sin blide nåde, ...»

Eksemplene gir LLM-en kontekst, format eller stil for det ønskede resultatet. De hjelper modellen med å forstå den spesifikke oppgaven og generere mer nøyaktige og relevante svar.

### Tankerekke

Tankerekke er en svært interessant teknikk, fordi den leder LLM-en gjennom en serie trinn. Ideen er å instruere LLM-en på en slik måte at den forstår hvordan den skal utføre noe. Se på følgende eksempel, med og uten tankerekke:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM-en svarer 5, noe som er feil. Det riktige svaret er 1 eple, basert på utregningen (5 -3 -2 + 1 = 1).

Hvordan kan vi lære LLM-en å gjøre dette riktig?

La oss prøve tankerekke. Det innebærer at vi:

1. Gir LLM-en et lignende eksempel.
1. Viser utregningen og hvordan den skal utføres riktig.
1. Gir den opprinnelige prompten.

Slik gjør du det:

- Prompt: «Lisa har 7 epler, kaster 1 eple, gir 4 epler til Bart, og Bart gir ett tilbake:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice har 5 epler, kaster 3 epler, gir 2 til Bob, og Bob gir ett tilbake. Hvor mange epler har Alice?»
  Svar: 1

Legg merke til at vi skriver betydelig lengre prompter med et nytt eksempel og en utregning, før vi gir den opprinnelige prompten, og at vi kommer fram til det riktige svaret, 1.

Som du ser, er tankerekke en svært kraftig teknikk.

### Generert kunnskap

Når du skal sette sammen en prompt, ønsker du ofte å bruke data fra ditt eget selskap. En del av prompten skal komme fra selskapet, mens den andre delen skal være selve prompten du er interessert i.

Her er et eksempel på hvordan prompten kan se ut hvis du jobber i forsikringsbransjen:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Ovenfor ser du hvordan prompten settes sammen ved hjelp av en mal. I malen finnes det flere variabler, angitt med `{{variable}}`, som erstattes med faktiske verdier fra et API hos selskapet.

Her er et eksempel på hvordan prompten kan se ut når variablene er erstattet med innhold fra selskapet ditt:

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

Når du sender denne prompten til en LLM, får du et svar som dette:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Som du ser, foreslår den også livsforsikring, noe den ikke burde gjøre. Dette viser at vi må optimalisere prompten ved å gjøre det tydeligere hva den kan inkludere. Etter litt _prøving og feiling_, kommer vi fram til følgende prompt:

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

Legg merke til at det å legge til _type_ og _kostnad_ og også bruke nøkkelordet _begrens_ hjelper LLM-en med å forstå hva vi ønsker.

Nå får vi følgende svar:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Hensikten med dette eksemplet var å vise at selv om vi bruker en grunnleggende teknikk som _generert kunnskap_, må vi likevel optimalisere prompten i de fleste tilfeller for å oppnå ønsket resultat.

### Fra minst til mest

Ideen bak prompting fra minst til mest er å dele opp et større problem i delproblemer. På den måten hjelper du LLM-en med å «overvinne» det større problemet. Et godt eksempel er datavitenskap, der du kan be LLM-en dele opp et problem slik:

> Prompt: Hvordan utfører man datavitenskap i 5 trinn?

AI-assistenten svarer:

1. Samle inn data
1. Rens data
1. Analyser data
1. Visualiser data
1. Presenter data

### Selvforbedring: kritiser resultatene

Med generativ KI og LLM-er kan du ikke stole blindt på resultatet. Du må kontrollere det. LLM-en viser deg tross alt bare hva som mest sannsynlig er det neste å si, ikke hva som er riktig. Derfor er det lurt å be LLM-en kritisere seg selv, noe som leder oss til teknikken selvforbedring.

Slik fungerer det: Følg disse trinnene:

1. Start med en prompt som ber LLM-en løse et problem
1. LLM-en svarer
1. Du kritiserer svaret og ber KI-en forbedre det
1. LLM-en svarer på nytt, denne gangen med utgangspunkt i kritikken og med forslag til løsninger den har kommet fram til

Du kan gjenta denne prosessen så mange ganger du vil.

Her er et eksempel på hvordan teknikken brukes:

> Prompt: «Opprett et Python Web API med rutene products og customers»

KI-svar:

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

> Prompt: foreslå 3 forbedringer av koden ovenfor

KI-svar:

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

Som du ser, forbedrer KI-svaret ovenfor den først foreslåtte koden ved å kritisere det første svaret.

### Maieutisk prompting

Maieutisk prompting ligner på selvforbedring, men handler mer om å be LLM-en forklare seg selv. Målet er å redusere inkonsekvenser i resultatet fra LLM-en, slik at den kommer fram til riktig svar. Følg denne arbeidsflyten:

1. Be LLM-en svare på et spørsmål
1. Be LLM-en forklare hver del av svaret grundigere.
1. Hvis det finnes inkonsekvenser, forkast delene som er inkonsekvente.

Gjenta trinn 2 og 3 til du har gått gjennom alle delene og er fornøyd med svaret.

Her er et eksempel på en prompt:

> prompt: Hvordan kan jeg lage en kriseplan for å begrense en pandemi i 5 trinn?
> LLM-svar:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Den har identifisert 5 trinn, men kan vi avgjøre om dette er riktig? La oss be LLM-en forklare hvert trinn:

> prompt: Forklar det første trinnet mer detaljert. Hva er risikoene ved en pandemi?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

Nå vil vi forsikre oss om at LLM-en har rett, så vi ber den forklare den første risikoen mer detaljert og håper at forklaringen stemmer overens med svaret ovenfor:

> prompt: Hva er den største risikoen ved en pandemi, og hvorfor?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Hva er de to største risikoene ved en pandemi?

```text
The two biggest risks are loss of life and loss of business.
```

Nå er LLM-en konsekvent og nevner «liv» og «virksomhet» som de to største risikoene. Vi kan nå gå videre til neste trinn med rimelig stor trygghet. Vi bør likevel ikke stole blindt på LLM-en; vi bør alltid kontrollere resultatet.

## Varier resultatet

LLM-er er ikke-deterministiske av natur, noe som betyr at du får ulike resultater hver gang du kjører den samme prompten. Prøv for eksempel følgende prompt:

> «Generer kode for et Python Web API»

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

Når du kjører den samme prompten igjen, får du et litt annerledes svar:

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

> Er det et problem at resultatet varierer?

Det kommer an på hva du prøver å gjøre. Hvis du vil ha et bestemt svar, er det et problem. Hvis du godtar et variert resultat, som «Generer 3 vilkårlige spørsmål om geografi», er det ikke et problem.

### Bruk temperatur til å variere resultatet

Greit, vi har bestemt oss for å begrense resultatet slik at det blir mer forutsigbart, altså mer deterministisk. Hvordan gjør vi det?

Temperatur er en verdi mellom 0 og 1, der 0 er mest deterministisk og 1 gir størst variasjon. Standardverdien er 0,7. La oss se hva som skjer når vi kjører den samme prompten to ganger med temperaturen satt til 0,1:

> «Generer kode for et Python Web API»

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

Når vi kjører prompten igjen, får vi dette resultatet:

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

Det er bare en ørliten forskjell mellom disse to resultatene. La oss gjøre det motsatte denne gangen og sette temperaturen til 0,9:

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

og det andre forsøket med temperaturverdien 0,9:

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

Som du ser, kunne resultatene knapt vært mer forskjellige.

> Merk at det finnes flere parametere du kan endre for å variere resultatet, som top-k, top-p, repetisjonsstraff, lengdestraff og mangfoldsstraff, men disse ligger utenfor omfanget av dette opplæringsmaterialet.

## God praksis

Det finnes mange metoder du kan bruke for å prøve å oppnå det du ønsker. Etter hvert som du bruker instruksjonsutforming mer og mer, finner du din egen stil.

I tillegg til teknikkene vi har gått gjennom, finnes det noen gode praksiser det er verdt å tenke på når du skriver instruksjoner til en LLM.

Her er noen gode praksiser du bør tenke på:

- **Angi kontekst**. Kontekst er viktig. Jo mer du kan spesifisere, for eksempel fagområde og emne, desto bedre.
- Begrens svaret. Hvis du ønsker et bestemt antall elementer eller en bestemt lengde, må du angi det.
- **Angi både hva og hvordan**. Husk å nevne både hva du ønsker, og hvordan du ønsker det. For eksempel: «Opprett et Python-Web-API med rutene products og customers, og del det inn i 3 filer.»
- **Bruk maler**. Ofte vil du berike instruksjonene dine med data fra bedriften din. Bruk maler til dette. Maler kan ha variabler som du erstatter med faktiske data.
- **Skriv riktig**. LLM-er kan gi deg et riktig svar, men hvis du skriver riktig, får du et bedre svar.

## Oppgave

Installer avhengighetene for Flask-oppgaven og referanseløsningen fra roten av repositoriet.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Kjør startprosjektet fra roten av repositoriet.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Her er Python-kode som viser hvordan du bygger et enkelt API med Flask:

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

Bruk en KI-assistent som GitHub Copilot eller ChatGPT, og bruk «self-refine»-teknikken til å forbedre koden.

## Løsning

Prøv å løse oppgaven ved å legge til passende instruksjoner i koden.

> [!TIP]
> Formuler en instruksjon der du ber den om å forbedre koden. Det er lurt å begrense antallet forbedringer. Du kan også be om forbedringer på en bestemt måte, for eksempel når det gjelder arkitektur, ytelse eller sikkerhet.

[Løsning](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Når du har stoppet startserveren, kjører du løsningen med det samme Python-miljøet.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Kunnskapstest

Hvorfor ville jeg brukt «chain-of-thought»-instruksjoner? Vis meg ett riktig svar og to uriktige svar.

1. For å lære LLM-en hvordan den løser et problem.
1. B: For å lære LLM-en å finne feil i kode.
1. C: For å instruere LLM-en til å komme opp med ulike løsninger.

A: 1, fordi «chain-of-thought» handler om å vise LLM-en hvordan den kan løse et problem ved å gi den en rekke trinn, samt lignende problemer og hvordan de ble løst.

## 🚀 Utfordring

Du brukte nettopp «self-refine»-teknikken i oppgaven. Ta et hvilket som helst program du har laget, og tenk over hvilke forbedringer du ønsker å gjøre. Bruk deretter «self-refine»-teknikken til å gjennomføre de foreslåtte endringene. Hva syntes du om resultatet – ble det bedre eller verre?

## Godt jobbet! Fortsett læringen

Når du har fullført denne leksjonen, kan du ta en titt på vår [læringssamling om generativ KI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) for å fortsette å utvikle kunnskapen din om generativ KI!

Gå videre til leksjon 6, der vi skal bruke kunnskapen vår om instruksjonsutforming ved å [bygge apper for tekstgenerering](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->