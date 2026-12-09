# Fortgeschrittene Prompts erstellen

[![Fortgeschrittene Prompts erstellen](../../../translated_images/de/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Fassen wir einige Erkenntnisse aus dem vorherigen Kapitel zusammen:

> Prompt-_Engineering_ ist der Prozess, bei dem wir **das Modell durch nützlichere Anweisungen oder Kontext zu relevanteren Antworten führen**.

Beim Schreiben von Prompts gibt es außerdem zwei Schritte: den Prompt zu erstellen, indem relevanter Kontext bereitgestellt wird, und die _Optimierung_, also die schrittweise Verbesserung des Prompts.

An diesem Punkt haben wir ein grundlegendes Verständnis davon, wie man Prompts schreibt, aber wir müssen tiefer einsteigen. In diesem Kapitel wirst du verschiedene Prompts ausprobieren und verstehen lernen, warum ein Prompt besser ist als ein anderer. Du lernst, Prompts anhand einiger grundlegender Techniken zu erstellen, die auf jedes LLM angewendet werden können.

## Einführung

In diesem Kapitel behandeln wir folgende Themen:

- Erweitere dein Wissen über Prompt-Engineering, indem du verschiedene Techniken auf deine Prompts anwendest.
- Konfiguriere deine Prompts so, dass die Ausgabe variiert.

## Lernziele

Nach Abschluss dieser Lektion kannst du:

- Prompt-Engineering-Techniken anwenden, die das Ergebnis deiner Prompts verbessern.
- Prompts so formulieren, dass die Ergebnisse variieren oder deterministisch sind.

## Prompt-Engineering

Prompt-Engineering ist der Prozess, Prompts zu erstellen, die das gewünschte Ergebnis liefern. Prompt-Engineering umfasst mehr als nur das Schreiben eines Text-Prompts. Es ist keine Ingenieursdisziplin, sondern eher eine Reihe von Techniken, die du anwenden kannst, um das gewünschte Ergebnis zu erzielen.

### Ein Beispiel für einen Prompt

Sehen wir uns einen einfachen Prompt wie diesen an:

> Erstelle 10 Fragen zur Geografie.

In diesem Prompt wendest du tatsächlich eine Reihe verschiedener Prompt-Techniken an.

Sehen wir uns das genauer an.

- **Kontext**, du gibst an, dass es um „Geografie“ gehen soll.
- **Begrenzung der Ausgabe**, du möchtest höchstens 10 Fragen.

### Einschränkungen einfacher Prompts

Möglicherweise erhältst du das gewünschte Ergebnis, möglicherweise auch nicht. Du bekommst zwar deine Fragen, aber Geografie ist ein großes Thema, und aus folgenden Gründen bekommst du vielleicht nicht das, was du möchtest:

- **Großes Thema**, du weißt nicht, ob es um Länder, Hauptstädte, Flüsse und Ähnliches geht.
- **Format**, was, wenn du die Fragen in einem bestimmten Format haben möchtest?

Wie du siehst, gibt es beim Erstellen von Prompts vieles zu beachten.

Bisher haben wir ein einfaches Beispiel für einen Prompt gesehen, aber generative KI kann noch viel mehr und Menschen in den unterschiedlichsten Berufen und Branchen unterstützen. Sehen wir uns als Nächstes einige grundlegende Techniken an.

### Techniken für Prompts

Zunächst müssen wir verstehen, dass Prompting eine _emergente_ Eigenschaft eines LLM ist. Das bedeutet, dass es sich nicht um eine im Modell integrierte Funktion handelt, sondern vielmehr um etwas, das wir entdecken, während wir das Modell verwenden.

Es gibt einige grundlegende Techniken, mit denen wir Prompts für ein LLM formulieren können. Sehen wir sie uns an.

- **Zero-Shot-Prompting**, dies ist die grundlegendste Form des Promptings. Es handelt sich um einen einzelnen Prompt, der eine Antwort vom LLM ausschließlich auf Grundlage seiner Trainingsdaten anfordert.
- **Few-Shot-Prompting**, bei dieser Art des Promptings wird das LLM durch mindestens ein Beispiel angeleitet, an dem es sich beim Erstellen seiner Antwort orientieren kann.
- **Chain-of-Thought**, bei dieser Art des Promptings wird dem LLM erklärt, wie es ein Problem in einzelne Schritte aufteilen kann.
- **Generiertes Wissen**, um die Antwort auf einen Prompt zu verbessern, kannst du zusätzlich zu deinem Prompt generierte Fakten oder Wissen bereitstellen.
- **Vom Einfachen zum Komplexen**, ähnlich wie bei Chain-of-Thought geht es bei dieser Technik darum, ein Problem in eine Reihe von Schritten aufzuteilen und dann aufzufordern, diese Schritte der Reihe nach auszuführen.
- **Selbstverfeinerung**, bei dieser Technik wird die Ausgabe des LLM kritisiert und anschließend wird es aufgefordert, sie zu verbessern.
- **Mäeutisches Prompting**. Dabei möchtest du sicherstellen, dass die Antwort des LLM korrekt ist, und es auffordern, verschiedene Teile der Antwort zu erklären. Dies ist eine Form der Selbstverfeinerung.

### Zero-Shot-Prompting

Diese Art des Promptings ist sehr einfach und besteht aus einem einzelnen Prompt. Wahrscheinlich verwendest du diese Technik gerade, wenn du anfängst, dich mit LLMs vertraut zu machen. Hier ein Beispiel:

- Prompt: „Was ist Algebra?“
- Antwort: „Algebra ist ein Teilgebiet der Mathematik, das mathematische Symbole und die Regeln für den Umgang mit diesen Symbolen untersucht.“

### Few-Shot-Prompting

Diese Art des Promptings hilft dem Modell, indem sie zusammen mit der Anfrage einige Beispiele bereitstellt. Sie besteht aus einem einzelnen Prompt mit zusätzlichen aufgabenspezifischen Daten. Hier ein Beispiel:

- Prompt: „Schreibe ein Gedicht im Stil von Shakespeare. Hier sind einige Beispiele für Shakespeare-Sonette.:
  Sonett 18: ‚Soll ich dich einem Sommertag vergleichen? Du bist lieblich und milder noch...‘
  Sonett 116: ‚Lasst mich der Verbindung wahrer Geister kein Hindernis setzen. Liebe ist keine Liebe, die sich wandelt, wenn sie Wandel findet...‘
  Sonett 132: ‚Deine Augen lieb ich, und sie, die mit mir Mitleid haben, wissen, dass dein Herz mich mit Verachtung quält,...‘
  Schreibe nun ein Sonett über die Schönheit des Mondes.“
- Antwort: „Am Himmel strahlt der Mond ganz sanft und klar, in silbrigem Licht, das zarte Anmut schenkt,...“

Beispiele vermitteln dem LLM den Kontext, das Format oder den Stil der gewünschten Ausgabe. Sie helfen dem Modell, die konkrete Aufgabe zu verstehen und genauere und relevantere Antworten zu erzeugen.

### Chain-of-Thought

Chain-of-Thought ist eine sehr interessante Technik, bei der das LLM durch eine Reihe von Schritten geführt wird. Die Idee besteht darin, das LLM so anzuleiten, dass es versteht, wie etwas zu tun ist. Betrachte das folgende Beispiel mit und ohne Chain-of-Thought:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

Das LLM antwortet mit 5, was falsch ist. Die richtige Antwort ist 1 Apfel, gemäß der Rechnung (5 -3 -2 + 1 = 1).

Wie können wir dem LLM also beibringen, das richtig zu machen?

Versuchen wir es mit Chain-of-Thought. Chain-of-Thought anzuwenden bedeutet:

1. Dem LLM ein ähnliches Beispiel geben.
1. Die Rechnung und deren korrekte Durchführung zeigen.
1. Den ursprünglichen Prompt bereitstellen.

So geht es:

- Prompt: „Lisa hat 7 Äpfel, wirft 1 Apfel weg, gibt Bart 4 Äpfel, und Bart gibt einen zurück:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice hat 5 Äpfel, wirft 3 Äpfel weg, gibt Bob 2 und Bob gibt einen zurück. Wie viele Äpfel hat Alice?“
  Antwort: 1

Beachte, dass wir deutlich längere Prompts schreiben: mit einem weiteren Beispiel, einer Rechnung und anschließend dem ursprünglichen Prompt. So kommen wir auf die richtige Antwort 1.

Wie du siehst, ist Chain-of-Thought eine sehr leistungsstarke Technik.

### Generiertes Wissen

Wenn du einen Prompt erstellst, möchtest du dies oft mit den Daten deines eigenen Unternehmens tun. Ein Teil des Prompts soll aus dem Unternehmen stammen, der andere Teil soll der eigentliche Prompt sein, der dich interessiert.

Als Beispiel: So könnte dein Prompt aussehen, wenn du in der Versicherungsbranche tätig bist:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Oben siehst du, wie der Prompt mithilfe einer Vorlage erstellt wird. In der Vorlage gibt es mehrere Variablen, gekennzeichnet durch `{{variable}}`, die durch tatsächliche Werte aus einer Unternehmens-API ersetzt werden.

Hier ist ein Beispiel dafür, wie der Prompt aussehen könnte, nachdem die Variablen durch Inhalte aus deinem Unternehmen ersetzt wurden:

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

Wenn du diesen Prompt an ein LLM übergibst, erhältst du eine Antwort wie diese:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Wie du siehst, schlägt es auch eine Lebensversicherung vor, was es nicht tun sollte. Dieses Ergebnis zeigt, dass wir den Prompt optimieren müssen, indem wir ihn klarer formulieren, was er zulassen darf. Nach einigem _Ausprobieren_ kommen wir zu folgendem Prompt:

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

Beachte, wie das Hinzufügen von _Typ_ und _Kosten_ sowie die Verwendung des Schlüsselworts _einschränken_ dem LLM hilft, zu verstehen, was wir möchten.

Nun erhalten wir folgende Antwort:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Dieses Beispiel sollte zeigen, dass wir den Prompt in den meisten Fällen auch bei einer grundlegenden Technik wie _generiertem Wissen_ optimieren müssen, um das gewünschte Ergebnis zu erhalten.

### Vom Einfachen zum Komplexen

Die Idee beim Prompting vom Einfachen zum Komplexen besteht darin, ein größeres Problem in Teilprobleme aufzuteilen. So hilfst du dem LLM dabei, das größere Problem zu „bewältigen“. Ein gutes Beispiel wäre die Datenwissenschaft: Du kannst das LLM bitten, ein Problem folgendermaßen aufzuteilen:

> Prompt: Wie betreibt man Datenwissenschaft in 5 Schritten?

Dein KI-Assistent antwortet:

1. Daten sammeln
1. Daten bereinigen
1. Daten analysieren
1. Daten visualisieren
1. Daten präsentieren

### Selbstverfeinerung: Ergebnisse kritisch bewerten

Bei generativer KI und LLMs kannst du der Ausgabe nicht vertrauen. Du musst sie überprüfen. Schließlich präsentiert dir das LLM lediglich, was als Nächstes am wahrscheinlichsten gesagt wird, nicht, was richtig ist. Daher ist es sinnvoll, das LLM aufzufordern, sich selbst zu kritisieren. Das führt uns zur Technik der Selbstverfeinerung.

Sie funktioniert folgendermaßen:

1. Ein erster Prompt, der das LLM auffordert, ein Problem zu lösen
1. Das LLM antwortet
1. Du kritisierst die Antwort und bittest die KI, sie zu verbessern
1. Das LLM antwortet erneut und berücksichtigt diesmal die Kritik und schlägt Lösungen vor, die es erarbeitet hat

Du kannst diesen Vorgang beliebig oft wiederholen.

Hier ist ein Beispiel für die Anwendung dieser Technik:

> Prompt: „Erstelle eine Python-Web-API mit Routen für Produkte und Kunden“

KI-Antwort:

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

> Prompt: Schlage 3 Verbesserungen für den obigen Code vor

KI-Antwort:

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

Wie du siehst, verbessert die obige KI-Antwort den zuerst vorgeschlagenen Code, indem sie die erste Antwort kritisch bewertet.

### Mäeutisches Prompting

Mäeutisches Prompting ist eine Technik, die der Selbstverfeinerung ähnelt, bei der es aber eher darum geht, das LLM aufzufordern, sich selbst zu erklären. Ziel ist es, Unstimmigkeiten in der Ausgabe des LLM zu reduzieren und so sicherzustellen, dass es zur richtigen Antwort kommt. Der Ablauf ist:

1. Das LLM bitten, eine Frage zu beantworten
1. Das LLM bitten, jeden Teil der Antwort ausführlicher zu erklären.
1. Bei Unstimmigkeiten die widersprüchlichen Teile verwerfen.

Wiederhole die Schritte 2 und 3, bis du alle Teile durchgegangen bist und mit der Antwort zufrieden bist.

Hier ist ein Beispiel-Prompt:

> prompt: Wie kann ich in 5 Schritten einen Krisenplan erstellen, um eine Pandemie einzudämmen?
> LLM-Antwort:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Es wurden 5 Schritte identifiziert, aber können wir feststellen, ob sie korrekt sind? Bitten wir das LLM, jeden Schritt zu erklären:

> prompt: Erkläre den ersten Schritt ausführlicher. Welche Risiken birgt eine Pandemie im Detail?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

An diesem Punkt möchten wir sicherstellen, dass das LLM richtig liegt. Deshalb bitten wir es, das erste Risiko ausführlicher zu erklären, und hoffen, dass die Erklärung mit der obigen Antwort übereinstimmt:

> prompt: Was ist während einer Pandemie das größte Risiko und warum?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Was sind die beiden größten Risiken während einer Pandemie?

```text
The two biggest risks are loss of life and loss of business.
```

An diesem Punkt ist das LLM konsistent und nennt „Leben“ und „Geschäft“ als die beiden größten Risiken. Wir können nun mit dem nächsten Schritt fortfahren und uns recht sicher fühlen. Wir sollten dem LLM jedoch nicht blind vertrauen und die Ausgabe immer überprüfen.

## Variiere deine Ausgabe

LLMs sind von Natur aus nichtdeterministisch. Das bedeutet, dass du jedes Mal andere Ergebnisse erhältst, wenn du denselben Prompt ausführst. Probiere beispielsweise den folgenden Prompt aus:

> „Erstelle Code für eine Python-Web-API“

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

Wenn du denselben Prompt erneut ausführst, erhältst du eine etwas andere Antwort:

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

> Ist die variierende Ausgabe also ein Problem?

Das hängt davon ab, was du vorhast. Wenn du eine bestimmte Antwort möchtest, ist es ein Problem. Wenn eine variierende Ausgabe wie „Erstelle beliebige 3 Fragen zur Geografie“ für dich in Ordnung ist, ist es kein Problem.

### Temperatur verwenden, um deine Ausgabe zu variieren

Gut, wir haben also beschlossen, die Ausgabe einzuschränken, damit sie vorhersehbarer, also deterministischer wird. Wie machen wir das?

Die Temperatur ist ein Wert zwischen 0 und 1, wobei 0 am deterministischsten und 1 am stärksten variierend ist. Der Standardwert ist 0,7. Sehen wir uns an, was bei zwei Ausführungen desselben Prompts mit einer Temperatur von 0,1 passiert:

> „Erstelle Code für eine Python-Web-API“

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

Wenn du den Prompt erneut ausführst, erhältst du folgendes Ergebnis:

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

Zwischen diesen beiden Ausgaben gibt es nur einen winzigen Unterschied. Machen wir diesmal das Gegenteil und setzen die Temperatur auf 0,9:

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

und der zweite Versuch mit einem Temperaturwert von 0,9:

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

Wie du siehst, könnten die Ergebnisse kaum unterschiedlicher sein.

> Hinweis: Es gibt weitere Parameter, die du ändern kannst, um die Ausgabe zu variieren, etwa top-k, top-p, Wiederholungsstrafe, Längenstrafe und Diversitätsstrafe. Diese liegen jedoch außerhalb des Umfangs dieses Lehrplans.

## Bewährte Verfahren

Es gibt viele Methoden, die du anwenden kannst, um zu versuchen, das zu bekommen, was du möchtest. Wenn du immer häufiger Prompts verwendest, wirst du deinen eigenen Stil finden.

Zusätzlich zu den Techniken, die wir behandelt haben, gibt es einige bewährte Vorgehensweisen, die du beim Prompting eines LLM berücksichtigen solltest.

Hier sind einige bewährte Vorgehensweisen, die du berücksichtigen solltest:

- **Gib den Kontext an**. Der Kontext ist wichtig. Je mehr du angeben kannst, etwa den Fachbereich, das Thema usw., desto besser.
- Begrenze die Ausgabe. Wenn du eine bestimmte Anzahl von Elementen oder eine bestimmte Länge möchtest, gib dies an.
- **Gib sowohl das Was als auch das Wie an**. Denk daran, sowohl zu erwähnen, was du möchtest, als auch, wie du es haben möchtest, zum Beispiel: „Erstelle eine Python-Web-API mit den Routen products und customers und teile sie in 3 Dateien auf“.
- **Verwende Vorlagen**. Oft möchtest du deine Prompts mit Daten aus deinem Unternehmen anreichern. Verwende dazu Vorlagen. Vorlagen können Variablen enthalten, die du durch tatsächliche Daten ersetzt.
- **Achte auf korrekte Rechtschreibung**. LLMs liefern dir vielleicht eine richtige Antwort, aber wenn du korrekt schreibst, erhältst du eine bessere Antwort.

## Aufgabe

Installiere im Stammverzeichnis des Repositorys die Abhängigkeiten für die Flask-Aufgabe und die Referenzlösung.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Führe den Starter im Stammverzeichnis des Repositorys aus.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Hier ist Python-Code, der zeigt, wie man mit Flask eine einfache API erstellt:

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

Verwende einen KI-Assistenten wie GitHub Copilot oder ChatGPT und wende die „self-refine“-Technik an, um den Code zu verbessern.

## Lösung

Versuche bitte, die Aufgabe zu lösen, indem du geeignete Prompts zum Code hinzufügst.

> [!TIP]
> Formuliere einen Prompt, der das Modell auffordert, den Code zu verbessern. Es ist eine gute Idee, die Anzahl der Verbesserungen zu begrenzen. Du kannst auch darum bitten, den Code auf eine bestimmte Weise zu verbessern, zum Beispiel hinsichtlich Architektur, Leistung, Sicherheit usw.

[Lösung](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Nachdem du den Starter-Server angehalten hast, führe die Lösung mit derselben Python-Umgebung aus.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Wissensüberprüfung

Warum sollte ich Chain-of-Thought-Prompting verwenden? Zeige mir 1 richtige und 2 falsche Antworten.

1. Um dem LLM beizubringen, wie man ein Problem löst.
1. B, Um dem LLM beizubringen, Fehler im Code zu finden.
1. C, Um das LLM anzuweisen, verschiedene Lösungen zu entwickeln.

A: 1, denn bei Chain-of-Thought geht es darum, dem LLM zu zeigen, wie es ein Problem lösen kann, indem man ihm eine Reihe von Schritten sowie ähnliche Probleme und deren Lösungen vorgibt.

## 🚀 Herausforderung

Du hast gerade bei der Aufgabe die self-refine-Technik verwendet. Nimm ein beliebiges Programm, das du erstellt hast, und überlege, welche Verbesserungen du daran vornehmen möchtest. Wende nun die self-refine-Technik an, um die vorgeschlagenen Änderungen umzusetzen. Was hältst du vom Ergebnis: besser oder schlechter?

## Gute Arbeit! Setze dein Lernen fort

Nachdem du diese Lektion abgeschlossen hast, sieh dir unsere [Sammlung zu generativer KI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) an, um deine Kenntnisse über generative KI weiter auszubauen!

Weiter geht es mit Lektion 6, in der wir unser Wissen über Prompt Engineering anwenden, indem wir [Apps zur Textgenerierung erstellen](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->