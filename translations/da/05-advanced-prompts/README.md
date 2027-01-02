# Oprettelse af avancerede prompts

[![Oprettelse af avancerede prompts](../../../translated_images/da/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Lad os opsummere nogle af de ting, vi lærte i det foregående kapitel:

> Prompt _engineering_ er den proces, hvor vi **vejleder modellen mod mere relevante svar** ved at give mere nyttige instruktioner eller mere kontekst.

Der er også to trin i arbejdet med prompts: at udforme prompten ved at give relevant kontekst og _optimering_, af, hvordan prompten gradvist kan forbedres.

På dette tidspunkt har vi en grundlæggende forståelse af, hvordan man skriver prompts, men vi er nødt til at gå mere i dybden. I dette kapitel går du fra at afprøve forskellige prompts til at forstå, hvorfor én prompt er bedre end en anden. Du lærer at udforme prompts ved hjælp af nogle grundlæggende teknikker, der kan anvendes på alle LLM'er.

## Introduktion

I dette kapitel gennemgår vi følgende emner:

- Udvid din viden om prompt engineering ved at anvende forskellige teknikker på dine prompts.
- Konfigurer dine prompts, så outputtet varierer.

## Læringsmål

Når du har gennemført denne lektion, vil du kunne:

- Anvende prompt engineering-teknikker, der forbedrer resultatet af dine prompts.
- Bruge prompts, der enten giver varierede eller deterministiske resultater.

## Prompt engineering

Prompt engineering er processen med at skabe prompts, der giver det ønskede resultat. Prompt engineering handler om mere end blot at skrive en tekstprompt. Prompt engineering er ikke en ingeniørdisciplin, men snarere et sæt teknikker, som du kan anvende for at opnå det ønskede resultat.

### Et eksempel på en prompt

Lad os tage en grundlæggende prompt som denne:

> Generér 10 spørgsmål om geografi.

I denne prompt anvender du faktisk flere forskellige promptteknikker.

Lad os gennemgå den.

- **Kontekst**, du angiver, at den skal handle om "geografi".
- **Begrænsning af outputtet**, du ønsker højst 10 spørgsmål.

### Begrænsninger ved simple prompts

Du får måske det ønskede resultat, og måske gør du ikke. Du får genereret dine spørgsmål, men geografi er et stort emne, og du får måske ikke det, du ønsker, af følgende grunde:

- **Bredt emne**, du ved ikke, om spørgsmålene kommer til at handle om lande, hovedstæder, floder osv.
- **Format**, hvad nu, hvis du ønskede, at spørgsmålene skulle formateres på en bestemt måde?

Som du kan se, er der meget at tage højde for, når man opretter prompts.

Indtil videre har vi set et eksempel på en simpel prompt, men generativ AI kan meget mere og kan hjælpe mennesker i mange forskellige roller og brancher. Lad os derefter se på nogle grundlæggende teknikker.

### Teknikker til prompts

Først skal vi forstå, at prompting er en _emergent_ egenskab ved en LLM, hvilket betyder, at det ikke er en funktion, der er indbygget i modellen, men snarere noget, vi opdager, når vi bruger modellen.

Der er nogle grundlæggende teknikker, vi kan bruge til at lave prompts til en LLM. Lad os se nærmere på dem.

- **Zero-shot-prompting**, dette er den mest grundlæggende form for prompting. Det er en enkelt prompt, der beder om et svar fra LLM'en, udelukkende baseret på dens træningsdata.
- **Few-shot-prompting**, denne type prompting vejleder LLM'en ved at give et eller flere eksempler, som den kan bruge til at generere sit svar.
- **Tankekæde**, denne type prompting fortæller LLM'en, hvordan den skal dele et problem op i trin.
- **Genereret viden**, for at forbedre svaret på en prompt kan du også supplere prompten med genererede fakta eller viden.
- **Fra mindst til mest**, ligesom tankekæde handler denne teknik om at dele et problem op i en række trin og derefter bede om, at trinnene udføres i rækkefølge.
- **Selvforfining**, denne teknik handler om at kritisere LLM'ens output og derefter bede den om at forbedre det.
- **Majevtisk prompting**. Her vil du sikre dig, at LLM'ens svar er korrekt, og du beder den om at forklare forskellige dele af svaret. Dette er en form for selvforfining.

### Zero-shot-prompting

Denne type prompting er meget enkel og består af en enkelt prompt. Det er sandsynligvis den teknik, du bruger, når du begynder at lære om LLM'er. Her er et eksempel:

- Prompt: "Hvad er algebra?"
- Svar: "Algebra er en gren af matematikken, der beskæftiger sig med matematiske symboler og reglerne for at manipulere disse symboler."

### Few-shot-prompting

Denne type prompting hjælper modellen ved at give den nogle få eksempler sammen med anmodningen. Den består af en enkelt prompt med yderligere data, der er specifikke for opgaven. Her er et eksempel:

- Prompt: "Skriv et digt i Shakespeares stil. Her er nogle eksempler på Shakespeare-sonetter:
  Sonet 18: 'Skal jeg sammenligne dig med en sommerdag? Du er smukkere og mere mild...'
  Sonet 116: 'Lad mig ikke hindre ægte sjæles forening. Kærlighed er ikke kærlighed, hvis den ændrer sig, når forandring opstår...'
  Sonet 132: 'Dine øjne elsker jeg, og de, som føler med mig, ved, at dit hjerte piner mig med foragt,...'
  Skriv nu en sonet om månens skønhed."
- Svar: "På himlen skinner månen blidt, i sølvskær, der kaster sin milde ynde,..."

Eksempler giver LLM'en kontekst, format eller stil for det ønskede output. De hjælper modellen med at forstå den specifikke opgave og generere mere præcise og relevante svar.

### Tankekæde

Tankekæde er en meget interessant teknik, fordi den fører LLM'en gennem en række trin. Ideen er at instruere LLM'en på en måde, så den forstår, hvordan den skal gøre noget. Se følgende eksempel med og uden tankekæde:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM'en svarer 5, hvilket er forkert. Det korrekte svar er 1 æble, som beregningen viser (5 -3 -2 + 1 = 1).

Hvordan kan vi så lære LLM'en at gøre dette korrekt?

Lad os prøve tankekæde. At anvende tankekæde betyder, at man:

1. Giver LLM'en et lignende eksempel.
1. Viser beregningen og hvordan man regner det korrekt ud.
1. Angiver den oprindelige prompt.

Sådan gør du:

- Prompt: "Lisa har 7 æbler, smider 1 æble væk, giver 4 æbler til Bart, og Bart giver et tilbage:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice har 5 æbler, smider 3 æbler væk, giver 2 til Bob, og Bob giver et tilbage. Hvor mange æbler har Alice?"
  Svar: 1

Bemærk, hvordan vi skriver betydeligt længere prompts med et andet eksempel, en beregning og derefter den oprindelige prompt, og hvordan vi når frem til det korrekte svar, 1.

Som du kan se, er tankekæde en meget effektiv teknik.

### Genereret viden

Når du vil udforme en prompt, vil du ofte gerne gøre det ved hjælp af din egen virksomheds data. En del af prompten skal komme fra virksomheden, mens den anden del skal være den egentlige prompt, du er interesseret i.

Som eksempel kan din prompt se sådan ud, hvis du arbejder i forsikringsbranchen:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Ovenfor kan du se, hvordan prompten udformes ved hjælp af en skabelon. Skabelonen indeholder en række variabler, der angives med `{{variable}}`, og som erstattes med faktiske værdier fra en virksomheds-API.

Her er et eksempel på, hvordan prompten kunne se ud, når variablerne er blevet erstattet med indhold fra din virksomhed:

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

Når denne prompt køres gennem en LLM, får man et svar som dette:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Som du kan se, foreslår den også livsforsikring, hvilket den ikke burde. Dette resultat viser, at vi er nødt til at optimere prompten ved at gøre det tydeligere, hvad den må foreslå. Efter lidt _prøven og fejlen_, når vi frem til følgende prompt:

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

Bemærk, hvordan tilføjelsen af _type_ og _omkostninger_ samt brugen af nøgleordet _begræns_ hjælper LLM'en med at forstå, hvad vi ønsker.

Nu får vi følgende svar:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Formålet med dette eksempel var at vise, at selvom vi anvender en grundlæggende teknik som _genereret viden_, er vi i de fleste tilfælde stadig nødt til at optimere prompten for at opnå det ønskede resultat.

### Fra mindst til mest

Ideen med prompting fra mindst til mest er at dele et større problem op i delproblemer. På den måde hjælper du med at vejlede LLM'en i, hvordan den skal "overvinde" det større problem. Et godt eksempel kunne være datavidenskab, hvor du kan bede LLM'en om at dele et problem op på denne måde:

> Prompt: Hvordan udfører man datavidenskab i 5 trin?

Din AI-assistent svarer:

1. Indsaml data
1. Rens data
1. Analysér data
1. Visualisér data
1. Præsentér data

### Selvforfining: kritisér resultaterne

Du kan ikke stole på outputtet fra generativ AI og LLM'er. Du er nødt til at kontrollere det. Når alt kommer til alt, viser LLM'en dig blot det næste mest sandsynlige, den kan sige, ikke det korrekte svar. Derfor er det en god idé at bede LLM'en om at kritisere sig selv, hvilket fører os til teknikken selvforfining.

Den fungerer ved, at du følger disse trin:

1. Indledende prompt, der beder LLM'en om at løse et problem
1. LLM'en svarer
1. Du kritiserer svaret og beder AI'en om at forbedre det
1. LLM'en svarer igen, denne gang med overvejelser om kritikken og forslag til løsninger, den selv er kommet frem til

Du kan gentage denne proces så mange gange, du vil.

Her er et eksempel på brug af denne teknik:

> Prompt: "Opret en Python Web API med ruterne products og customers"

AI-svar:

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

> Prompt: Foreslå 3 forbedringer af koden ovenfor

AI-svar:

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

Som du kan se, forbedrer AI-svaret ovenfor den først foreslåede kode ved at kritisere det første svar.

### Majevtisk prompting

Majevtisk prompting er en teknik, der minder om selvforfining, men handler mere om at bede LLM'en om at forklare sig selv. Målet er at mindske uoverensstemmelser i LLM'ens output for at sikre, at den når frem til det korrekte svar. Arbejdsgangen er:

1. Bed LLM'en om at besvare et spørgsmål
1. Bed LLM'en om at forklare hver del af svaret mere indgående.
1. Hvis der er uoverensstemmelser, skal du se bort fra de dele, der ikke stemmer overens.

Gentag trin 2 og 3, indtil du har gennemgået alle delene og er tilfreds med svaret.

Her er et eksempel på en prompt:

> prompt: Hvordan kan jeg oprette en kriseplan til at afbøde en pandemi i 5 trin?
> LLM-svar:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Den har identificeret 5 trin, men kan vi afgøre, om det er korrekt? Lad os bede LLM'en om at forklare hvert trin:

> prompt: Forklar det første trin mere detaljeret. Hvilke risici er der ved en pandemi?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

På dette tidspunkt vil vi sikre os, at LLM'en har ret, så vi beder den om at forklare den første risiko mere detaljeret og håber, at det stemmer overens med svaret ovenfor:

> prompt: Hvilken risiko er størst under en pandemi, og hvorfor?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Hvad er de to største risici under en pandemi?

```text
The two biggest risks are loss of life and loss of business.
```

På dette tidspunkt er LLM'en konsekvent og nævner "liv" og "forretning" som de to største risici. Nu kan vi gå videre til næste trin med forholdsvis stor sikkerhed. Vi bør dog ikke stole blindt på LLM'en; vi bør altid kontrollere outputtet.

## Variér dit output

LLM'er er ikke-deterministiske af natur, hvilket betyder, at du får forskellige resultater, hver gang du kører den samme prompt. Prøv for eksempel følgende prompt:

> "Generér kode til en Python Web API"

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

Når den samme prompt køres igen, genereres et lidt anderledes svar:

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

> Er det så et problem, at outputtet varierer?

Det afhænger af, hvad du prøver at gøre. Hvis du ønsker et specifikt svar, er det et problem. Hvis du er tilfreds med et varieret output, som f.eks. "Generér 3 vilkårlige spørgsmål om geografi", er det ikke et problem.

### Brug temperatur til at variere dit output

Okay, vi har besluttet, at vi vil begrænse outputtet, så det bliver mere forudsigeligt, altså mere deterministisk. Hvordan gør vi det?

Temperatur er en værdi mellem 0 og 1, hvor 0 er mest deterministisk, og 1 giver mest variation. Standardværdien er 0,7. Lad os se, hvad der sker, når den samme prompt køres to gange med temperaturen sat til 0,1:

> "Generér kode til en Python Web API"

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

Når prompten køres igen, får vi dette resultat:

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

Der er kun en lille forskel mellem de to output. Lad os gøre det modsatte denne gang og sætte temperaturen til 0,9:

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

og det andet forsøg med temperaturværdien 0,9:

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

Som du kan se, kunne resultaterne næsten ikke være mere forskellige.

> Bemærk, at der er flere parametre, du kan ændre for at variere outputtet, f.eks. top-k, top-p, gentagelsesstraf, længdestraf og diversitetsstraf, men de ligger uden for dette læseplans område.

## God praksis

Der er mange metoder, du kan bruge for at forsøge at få det, du ønsker. Du finder din egen stil, efterhånden som du får mere og mere erfaring med prompting.

Ud over de teknikker, vi har gennemgået, er der nogle gode fremgangsmåder, du bør overveje, når du skriver prompts til en LLM.

Her er nogle gode fremgangsmåder, du bør overveje:

- **Angiv konteksten**. Konteksten er vigtig. Jo mere du kan specificere, f.eks. domæne og emne, desto bedre.
- Begræns outputtet. Hvis du ønsker et bestemt antal elementer eller en bestemt længde, skal du angive det.
- **Angiv både hvad og hvordan**. Husk at nævne både, hvad du ønsker, og hvordan du ønsker det. Du kan f.eks. skrive: "Opret en Python-web-API med ruterne products og customers, og opdel den i 3 filer".
- **Brug skabeloner**. Ofte vil du gerne berige dine prompts med data fra din virksomhed. Brug skabeloner til det. Skabeloner kan indeholde variabler, som du erstatter med faktiske data.
- **Stav korrekt**. LLM'er giver dig muligvis et korrekt svar, men hvis du staver korrekt, får du et bedre svar.

## Opgave

Installér afhængighederne til Flask-opgaven og referenceløsningen fra roden af repository'et.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Kør startappen fra roden af repository'et.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Her er Python-kode, der viser, hvordan man bygger en enkel API med Flask:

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

Brug en AI-assistent som GitHub Copilot eller ChatGPT, og anvend teknikken "self-refine" til at forbedre koden.

## Løsning

Prøv at løse opgaven ved at tilføje passende prompts til koden.

> [!TIP]
> Formulér en prompt, der beder den om at forbedre koden. Det er en god idé at begrænse antallet af forbedringer. Du kan også bede den om at forbedre den på en bestemt måde, f.eks. med hensyn til arkitektur, ydeevne eller sikkerhed.

[Løsning](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Når du har stoppet startserveren, skal du køre løsningen med det samme Python-miljø.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Test din viden

Hvorfor skulle jeg bruge chain-of-thought-prompting? Vis mig 1 korrekt svar og 2 forkerte svar.

1. For at lære LLM'en, hvordan den løser et problem.
1. B, For at lære LLM'en at finde fejl i kode.
1. C, For at instruere LLM'en i at udarbejde forskellige løsninger.

A: 1, fordi chain-of-thought handler om at vise LLM'en, hvordan den løser et problem, ved at give den en række trin samt lignende problemer og vise, hvordan de blev løst.

## 🚀 Udfordring

Du har netop brugt self-refine-teknikken i opgaven. Vælg et hvilket som helst program, du har bygget, og overvej, hvilke forbedringer du gerne vil foretage. Brug nu self-refine-teknikken til at gennemføre de foreslåede ændringer. Hvad synes du om resultatet – blev det bedre eller dårligere?

## Godt arbejde! Fortsæt din læring

Når du har gennemført denne lektion, kan du se nærmere på vores [samling af læringsmateriale om generativ AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) for at udvide din viden om generativ AI yderligere!

Gå videre til lektion 6, hvor vi anvender vores viden om prompt engineering ved at [bygge apps til tekstgenerering](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->