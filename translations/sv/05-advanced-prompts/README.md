# Skapa avancerade promptar

[![Skapa avancerade promptar](../../../translated_images/sv/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Låt oss sammanfatta några lärdomar från föregående kapitel:

> Prompt _engineering_ är processen där vi **vägleder modellen mot mer relevanta svar** genom att tillhandahålla mer användbara instruktioner eller kontext.

Det finns också två steg när man skriver promptar: att konstruera prompten genom att tillhandahålla relevant kontext, och _optimering_, det vill säga hur man gradvis förbättrar prompten.

Vid det här laget har vi en grundläggande förståelse för hur man skriver promptar, men vi behöver gå djupare. I det här kapitlet går du från att testa olika promptar till att förstå varför en prompt är bättre än en annan. Du får lära dig att konstruera promptar med hjälp av några grundläggande tekniker som kan tillämpas på alla LLM:er.

## Introduktion

I det här kapitlet går vi igenom följande ämnen:

- Utöka dina kunskaper om prompt engineering genom att tillämpa olika tekniker på dina promptar.
- Konfigurera dina promptar för att variera resultatet.

## Lärandemål

När du har slutfört den här lektionen kommer du att kunna:

- Tillämpa prompt engineering-tekniker som förbättrar resultatet av dina promptar.
- Skapa promptar som ger varierade eller deterministiska resultat.

## Prompt engineering

Prompt engineering är processen att skapa promptar som ger önskat resultat. Prompt engineering handlar om mer än att bara skriva en textprompt. Prompt engineering är inte en ingenjörsdisciplin, utan snarare en uppsättning tekniker som du kan tillämpa för att få önskat resultat.

### Ett exempel på en prompt

Låt oss ta en grundläggande prompt som den här:

> Skapa 10 frågor om geografi.

I den här prompten tillämpar du faktiskt en uppsättning olika prompttekniker.

Låt oss bryta ner det här.

- **Kontext**, du anger att det ska handla om ”geografi”.
- **Begränsa resultatet**, du vill ha högst 10 frågor.

### Begränsningar med enkla promptar

Du kanske får det önskade resultatet, eller så får du det inte. Du får dina frågor, men geografi är ett stort ämne och du kanske inte får det du vill ha av följande skäl:

- **Stort ämne**, du vet inte om frågorna kommer att handla om länder, huvudstäder, floder och så vidare.
- **Format**, tänk om du ville att frågorna skulle formateras på ett visst sätt?

Som du ser finns det mycket att tänka på när man skapar promptar.

Hittills har vi sett ett enkelt exempel på en prompt, men generativ AI kan göra mycket mer för att hjälpa människor i en mängd olika roller och branscher. Låt oss utforska några grundläggande tekniker.

### Tekniker för att skapa promptar

Först behöver vi förstå att promptning är en _emergent_ egenskap hos en LLM, vilket innebär att det inte är en funktion som är inbyggd i modellen, utan snarare något vi upptäcker när vi använder modellen.

Det finns några grundläggande tekniker som vi kan använda för att prompta en LLM. Låt oss utforska dem.

- **Nollskottspromptning**, detta är den mest grundläggande formen av promptning. Det är en enda prompt som ber LLM:en om ett svar baserat enbart på dess träningsdata.
- **Fåskottspromptning**, den här typen av promptning vägleder LLM:en genom att tillhandahålla ett eller flera exempel som den kan använda för att skapa sitt svar.
- **Tankekedja**, den här typen av promptning talar om för LLM:en hur den ska bryta ner ett problem i steg.
- **Genererad kunskap**, för att förbättra svaret på en prompt kan du lägga till genererade fakta eller kunskap i prompten.
- **Från enklast till svårast**, precis som tankekedja handlar den här tekniken om att bryta ner ett problem i en serie steg och sedan be modellen utföra stegen i ordning.
- **Självförfining**, den här tekniken går ut på att kritisera LLM:ens resultat och sedan be den förbättra det.
- **Maieutisk promptning**. Här vill du säkerställa att LLM:ens svar är korrekt och ber den förklara olika delar av svaret. Det här är en form av självförfining.

### Nollskottspromptning

Den här typen av promptning är mycket enkel och består av en enda prompt. Det är förmodligen den teknik du använder när du börjar lära dig om LLM:er. Här är ett exempel:

- Prompt: ”Vad är algebra?”
- Svar: ”Algebra är en gren av matematiken som studerar matematiska symboler och reglerna för att manipulera dessa symboler.”

### Fåskottspromptning

Den här typen av promptning hjälper modellen genom att tillhandahålla några exempel tillsammans med begäran. Den består av en enda prompt med ytterligare uppgiftsspecifika data. Här är ett exempel:

- Prompt: ”Skriv en dikt i Shakespeares stil. Här är några exempel på Shakespeares sonetter.:
  Sonett 18: ’Ska jag jämföra dig med en sommardag? Du är ljuvare och mildare...’
  Sonett 116: ’Låt mig ej sätta hinder för två sanna sinnens förening. Kärlek är ej kärlek som ändras när förändringen skymtar...’
  Sonett 132: ’Dina ögon älskar jag, och de, som ömkar mig, vet att ditt hjärta plågar mig med förakt,...’
  Skriv nu en sonett om månens skönhet.”
- Svar: ”På himlen lyser månen stilla, i silverljus som sprider sin milda glans,...”

Exemplen ger LLM:en kontexten, formatet eller stilen för det önskade resultatet. De hjälper modellen att förstå den specifika uppgiften och generera mer träffsäkra och relevanta svar.

### Tankekedja

Tankekedja är en mycket intressant teknik eftersom den går ut på att leda LLM:en genom en serie steg. Tanken är att instruera LLM:en på ett sätt som gör att den förstår hur den ska utföra något. Tänk på följande exempel, med och utan tankekedja:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM:en svarar 5, vilket är fel. Det rätta svaret är 1 äpple, enligt beräkningen (5 -3 -2 + 1 = 1).

Så hur kan vi lära LLM:en att göra det här korrekt?

Låt oss prova tankekedja. Att tillämpa tankekedja innebär att:

1. Ge LLM:en ett liknande exempel.
1. Visa beräkningen och hur den ska utföras korrekt.
1. Ge modellen den ursprungliga prompten.

Så här gör du:

- Prompt: ”Lisa har 7 äpplen, kastar 1 äpple, ger 4 äpplen till Bart och Bart ger tillbaka ett:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice har 5 äpplen, kastar 3 äpplen, ger 2 till Bob och Bob ger tillbaka ett. Hur många äpplen har Alice?”
  Svar: 1

Lägg märke till hur vi skriver betydligt längre promptar med ett annat exempel, en beräkning och sedan den ursprungliga prompten, och hur vi kommer fram till det korrekta svaret 1.

Som du ser är tankekedja en mycket kraftfull teknik.

### Genererad kunskap

När du skapar en prompt vill du ofta använda data från ditt eget företag. Du vill att en del av prompten ska komma från företaget och att den andra delen ska vara den faktiska prompten du är intresserad av.

Som exempel kan din prompt se ut så här om du arbetar inom försäkringsbranschen:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Ovan ser du hur prompten konstrueras med hjälp av en mall. I mallen finns ett antal variabler, som betecknas med `{{variable}}`, och som kommer att ersättas med faktiska värden från ett företags API.

Här är ett exempel på hur prompten kan se ut när variablerna har ersatts med innehåll från ditt företag:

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

Om du kör den här prompten genom en LLM får du ett svar som detta:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Som du ser föreslår den även en livförsäkring, vilket den inte borde göra. Det här resultatet visar att vi behöver optimera prompten genom att göra det tydligare vad den får föreslå. Efter lite _prövande och experimenterande_ kommer vi fram till följande prompt:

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

Lägg märke till hur tillägget av _typ_ och _kostnad_, och användningen av nyckelordet _begränsa_, hjälper LLM:en att förstå vad vi vill ha.

Nu får vi följande svar:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Syftet med det här exemplet var att visa att även om vi använder en grundläggande teknik som _genererad kunskap_, behöver vi ändå i de flesta fall optimera prompten för att få önskat resultat.

### Från enklast till svårast

Tanken med promptning från enklast till svårast är att bryta ner ett större problem i delproblem. På så sätt hjälper du till att vägleda LLM:en i hur den ska ”besegra” det större problemet. Ett bra exempel kan vara datavetenskap, där du kan be LLM:en dela upp ett problem så här:

> Prompt: Hur utför man datavetenskap i 5 steg?

AI-assistenten kan då svara:

1. Samla in data
1. Rensa data
1. Analysera data
1. Skapa diagram av data
1. Presentera data

### Självförfining: kritisera resultaten

Du kan inte lita på resultatet från generativa AI-system och LLM:er. Du måste kontrollera det. När allt kommer omkring presenterar LLM:en bara det som sannolikt kommer härnäst, inte det som är korrekt. Därför är det en bra idé att be LLM:en kritisera sig själv, vilket leder oss till tekniken självförfining.

Så här fungerar det: du följer dessa steg:

1. Inledande prompt där du ber LLM:en lösa ett problem
1. LLM:en svarar
1. Du kritiserar svaret och ber AI:n förbättra det
1. LLM:en svarar igen, den här gången med hänsyn till kritiken och föreslår lösningar som den har kommit fram till

Du kan upprepa den här processen så många gånger du vill.

Här är ett exempel på hur du använder den här tekniken:

> Prompt: ”Skapa ett Python Web API med routar för produkter och kunder”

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

> Prompt: föreslå 3 förbättringar av koden ovan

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

Som du ser förbättrar AI-svaret ovan den först föreslagna koden tack vare att det första svaret kritiserades.

### Maieutisk promptning

Maieutisk promptning är en teknik som liknar självförfining, men den handlar mer om att be LLM:en förklara sig själv. Målet är att minska motsägelser i LLM:ens resultat och på så sätt säkerställa att den kommer fram till rätt svar. Arbetsflödet är följande:

1. Be LLM:en svara på en fråga
1. Be LLM:en förklara varje del av svaret mer ingående.
1. Om det finns motsägelser ska du ta bort de delar som motsäger varandra.

Upprepa steg 2 och 3 tills du har gått igenom alla delar och är nöjd med svaret.

Här är ett exempel på en prompt:

> prompt: Hur kan jag skapa en krisplan för att begränsa en pandemi i 5 steg?
> LLM-svar:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Den har identifierat 5 steg, men kan vi avgöra om de är korrekta? Låt oss be LLM:en förklara varje steg:

> prompt: Förklara det första steget mer ingående. Vilka är riskerna med en pandemi?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

Nu vill vi säkerställa att LLM:en har rätt, så vi ber den förklara den första risken mer ingående och hoppas att förklaringen stämmer överens med svaret ovan:

> prompt: Vilken är den största risken vid en pandemi och varför?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Vilka är de två största riskerna vid en pandemi?

```text
The two biggest risks are loss of life and loss of business.
```

Nu är LLM:en konsekvent och nämner ”liv” och ”verksamhet” som de två största riskerna. Vi kan nu gå vidare till nästa steg med ganska gott självförtroende. Vi bör dock inte lita blint på LLM:en, utan alltid kontrollera resultatet.

## Variera resultatet

LLM:er är till sin natur icke-deterministiska, vilket innebär att du får olika resultat varje gång du kör samma prompt. Prova till exempel följande prompt:

> ”Skapa kod för ett Python Web API”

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

Om du kör samma prompt igen får du ett något annorlunda svar:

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

> Är varierande resultat ett problem?

Det beror på vad du försöker göra. Om du vill ha ett specifikt svar är det ett problem. Om du är nöjd med ett varierande resultat, till exempel ”Skapa 3 valfria frågor om geografi”, är det inget problem.

### Använd temperatur för att variera resultatet

Okej, vi har alltså bestämt oss för att begränsa resultatet så att det blir mer förutsägbart, det vill säga mer deterministiskt. Hur gör vi det?

Temperatur är ett värde mellan 0 och 1, där 0 är mest deterministiskt och 1 ger störst variation. Standardvärdet är 0.7. Låt oss se vad som händer när vi kör samma prompt två gånger med temperaturen inställd på 0.1:

> ”Skapa kod för ett Python Web API”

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

När vi kör prompten igen får vi följande resultat:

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

Det är bara en liten skillnad mellan de här två resultaten. Låt oss göra tvärtom den här gången och ställa in temperaturen på 0.9:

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

och det andra försöket med 0.9 som temperaturvärde:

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

Som du ser kunde resultaten knappast vara mer olika.

> Observera att det finns fler parametrar du kan ändra för att variera resultatet, till exempel top-k, top-p, repetitionsstraff, längdstraff och mångfaldsstraff, men dessa ligger utanför den här läroplanens omfattning.

## Goda metoder

Det finns många metoder du kan använda för att försöka få det du vill ha. Du kommer att hitta din egen stil ju mer du använder prompting.

Utöver teknikerna vi har gått igenom finns det några goda metoder att tänka på när du promptar en LLM.

Här är några goda metoder att tänka på:

- **Ange kontext**. Kontexten spelar roll. Ju mer du kan ange, till exempel område, ämne och så vidare, desto bättre.
- Begränsa utdata. Om du vill ha ett visst antal objekt eller en viss längd ska du ange det.
- **Ange både vad och hur**. Kom ihåg att nämna både vad du vill ha och hur du vill ha det, till exempel ”Skapa ett Python-webb-API med routningar för produkter och kunder, och dela upp det i 3 filer”.
- **Använd mallar**. Ofta vill du berika dina promptar med data från ditt företag. Använd mallar för att göra det. Mallar kan ha variabler som du ersätter med faktiska data.
- **Stava rätt**. LLM:er kan ge dig ett korrekt svar, men om du stavar rätt får du ett bättre svar.

## Uppgift

Installera beroendena för Flask-uppgiften och referenslösningen från repositoryts rot.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Kör startkoden från repositoryts rot.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Här är Python-kod som visar hur man bygger ett enkelt API med Flask:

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

Använd en AI-assistent som GitHub Copilot eller ChatGPT och tillämpa tekniken ”self-refine” för att förbättra koden.

## Lösning

Försök lösa uppgiften genom att lägga till lämpliga promptar i koden.

> [!TIP]
> Formulera en prompt där du ber den att förbättra koden. Det är en bra idé att begränsa antalet förbättringar. Du kan också be den att förbättra den på ett visst sätt, till exempel när det gäller arkitektur, prestanda, säkerhet och så vidare.

[Lösning](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

När du har stoppat startservern kör du lösningen med samma Python-miljö.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Kunskapstest

Varför skulle jag använda chain-of-thought-prompting? Visa mig 1 korrekt svar och 2 felaktiga svar.

1. För att lära LLM:en hur man löser ett problem.
1. B, För att lära LLM:en att hitta fel i kod.
1. C, För att instruera LLM:en att ta fram olika lösningar.

A: 1, eftersom chain-of-thought handlar om att visa LLM:en hur man löser ett problem genom att ge den en serie steg samt liknande problem och hur de löstes.

## 🚀 Utmaning

Du använde just self-refine-tekniken i uppgiften. Ta ett valfritt program som du har byggt och fundera på vilka förbättringar du skulle vilja göra. Använd nu self-refine-tekniken för att genomföra de föreslagna ändringarna. Vad tyckte du om resultatet, blev det bättre eller sämre?

## Bra jobbat! Fortsätt lära dig

När du har slutfört den här lektionen kan du ta en titt på vår [samling med lärresurser om generativ AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) för att fortsätta fördjupa dina kunskaper om generativ AI!

Gå vidare till lektion 6, där vi tillämpar våra kunskaper om promptteknik genom att [bygga appar för textgenerering](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->