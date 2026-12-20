# Erstellen fortgeschrittener Prompts

[![Erstellen fortgeschrittener Prompts](../../../translated_images/de/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Fassen wir einige Erkenntnisse aus dem vorherigen Kapitel zusammen:

> Prompt _Engineering_ ist der Prozess, durch den wir **das Modell zu relevanteren Antworten hinführen** indem wir nützlichere Anweisungen oder Kontext bereitstellen.

Es gibt außerdem zwei Schritte beim Verfassen von Prompts: die Erstellung des Prompts durch Bereitstellung relevanten Kontexts und die _Optimierung_, also die schrittweise Verbesserung des Prompts.

An diesem Punkt haben wir ein grundlegendes Verständnis dafür, wie man Prompts verfasst, aber wir müssen tiefer einsteigen. In diesem Kapitel wirst du verschiedene Prompts ausprobieren und verstehen lernen, warum ein Prompt besser ist als ein anderer. Du lernst, wie man Prompts anhand einiger grundlegender Techniken erstellt, die auf jedes LLM angewendet werden können.

## Einführung

In diesem Kapitel behandeln wir die folgenden Themen:

- Erweitere deine Kenntnisse im Prompt Engineering, indem du verschiedene Techniken auf deine Prompts anwendest.
- Konfiguriere deine Prompts so, dass die Ausgabe variiert.

## Lernziele

Nach Abschluss dieser Lektion kannst du:

- Prompt-Engineering-Techniken anwenden, die die Ergebnisse deiner Prompts verbessern.
- Prompts so formulieren, dass die Ausgaben variieren oder deterministisch sind.

## Prompt Engineering

Prompt Engineering ist der Prozess, Prompts zu erstellen, die das gewünschte Ergebnis liefern. Prompt Engineering umfasst mehr als nur das Verfassen eines Textprompts. Es ist keine Ingenieursdisziplin, sondern vielmehr eine Reihe von Techniken, die du anwenden kannst, um das gewünschte Ergebnis zu erzielen.

### Ein Beispiel für einen Prompt

Nehmen wir einen einfachen Prompt wie diesen:

> Erstelle 10 Fragen zur Geografie.

In diesem Prompt wendest du tatsächlich eine Reihe verschiedener Prompt-Techniken an.

Sehen wir uns das genauer an.

- **Kontext**, du gibst an, dass es um „Geografie“ gehen soll.
- **Begrenzung der Ausgabe**, du möchtest höchstens 10 Fragen.

### Einschränkungen einfacher Prompts

Möglicherweise erhältst du das gewünschte Ergebnis, möglicherweise auch nicht. Du erhältst zwar generierte Fragen, aber Geografie ist ein großes Thema, und aus den folgenden Gründen bekommst du eventuell nicht das, was du möchtest:

- **Großes Themengebiet**, du weißt nicht, ob es um Länder, Hauptstädte, Flüsse und Ähnliches geht.
- **Format**, Was wäre, wenn du die Fragen in einem bestimmten Format haben möchtest?

Wie du siehst, gibt es beim Erstellen von Prompts einiges zu bedenken.

Bislang haben wir ein einfaches Beispiel für einen Prompt gesehen, aber generative KI kann Menschen in unterschiedlichen Rollen und Branchen noch viel mehr helfen. Sehen wir uns als Nächstes einige grundlegende Techniken an.

### Techniken für Prompts

Zunächst müssen wir verstehen, dass Prompting eine _emergente_ Eigenschaft eines LLM ist. Das bedeutet, dass es sich nicht um eine im Modell integrierte Funktion handelt, sondern vielmehr um etwas, das wir bei der Nutzung des Modells entdecken.

Es gibt einige grundlegende Techniken, mit denen wir Prompts für ein LLM formulieren können. Sehen wir sie uns an.

- **Zero-Shot-Prompting**, Dies ist die einfachste Form des Promptings. Es handelt sich um einen einzelnen Prompt, der eine Antwort vom LLM anfordert, die ausschließlich auf dessen Trainingsdaten basiert.
- **Few-Shot-Prompting**, Bei dieser Art des Promptings wird das LLM durch mindestens ein Beispiel angeleitet, auf das es sich bei der Erstellung seiner Antwort stützen kann.
- **Chain of Thought**, Bei dieser Art des Promptings wird dem LLM erklärt, wie es ein Problem in einzelne Schritte zerlegen soll.
- **Generiertes Wissen**, Um die Antwort auf einen Prompt zu verbessern, kannst du zusätzlich zum Prompt generierte Fakten oder Wissen bereitstellen.
- **Vom Einfachen zum Komplexen**, Wie bei Chain of Thought geht es auch bei dieser Technik darum, ein Problem in mehrere Schritte zu zerlegen und das LLM anschließend aufzufordern, diese Schritte der Reihe nach auszuführen.
- **Selbstverfeinerung**, Bei dieser Technik wird die Ausgabe des LLM kritisiert und das LLM anschließend aufgefordert, sie zu verbessern.
- **Mäeutisches Prompting**. Hier möchtest du sicherstellen, dass die Antwort des LLM korrekt ist, und bittest es, verschiedene Teile der Antwort zu erläutern. Dies ist eine Form der Selbstverfeinerung.

### Zero-Shot-Prompting

Diese Art des Promptings ist sehr einfach und besteht aus einem einzigen Prompt. Wahrscheinlich verwendest du diese Technik gerade, während du dich mit LLMs vertraut machst. Hier ist ein Beispiel:

- Prompt: „Was ist Algebra?“
- Antwort: „Algebra ist ein Teilgebiet der Mathematik, das mathematische Symbole und die Regeln für den Umgang mit diesen Symbolen untersucht.“

### Few-Shot-Prompting

Diese Art des Promptings unterstützt das Modell, indem sie zusammen mit der Anfrage einige Beispiele bereitstellt. Sie besteht aus einem einzelnen Prompt mit zusätzlichen aufgabenspezifischen Daten. Hier ist ein Beispiel:

- Prompt: „Schreibe ein Gedicht im Stil von Shakespeare. Hier sind einige Beispiele für Shakespeare-Sonette:
  Sonett 18: ‚Soll ich dich einem Sommertag vergleichen? Du bist lieblicher und sanfter …‘
  Sonett 116: ‚Lasst mich der Verbindung wahrer Geister kein Hindernis entgegenstellen. Liebe ist nicht Liebe, die sich wandelt, wenn sie Wandel vorfindet …‘
  Sonett 132: ‚Deine Augen lieb ich, und sie, die mit mir fühlen, wissen, dass dein Herz mich mit Verachtung quält …‘
  Schreibe nun ein Sonett über die Schönheit des Mondes.“
- Antwort: „Am Himmel schimmert sanft der Mond, in silbernem Licht, das seine milde Anmut verbreitet …“

Beispiele vermitteln dem LLM den Kontext, das Format oder den Stil der gewünschten Ausgabe. Sie helfen dem Modell, die konkrete Aufgabe zu verstehen und genauere und relevantere Antworten zu generieren.

### Chain of Thought

Chain of Thought ist eine sehr interessante Technik, bei der das LLM durch eine Reihe von Schritten geführt wird. Dabei wird das LLM so angewiesen, dass es versteht, wie etwas zu tun ist. Betrachte das folgende Beispiel mit und ohne Chain of Thought:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

Das LLM antwortet mit 5, was falsch ist. Die richtige Antwort ist 1 Apfel, wie die Berechnung zeigt (5 -3 -2 + 1 = 1).

Wie können wir dem LLM also beibringen, dies richtig zu machen?

Versuchen wir es mit Chain of Thought. Chain of Thought anzuwenden bedeutet:

1. Gib dem LLM ein ähnliches Beispiel.
1. Zeige die Berechnung und erkläre, wie man sie richtig durchführt.
1. Stelle den ursprünglichen Prompt bereit.

So geht es:

- Prompt: „Lisa hat 7 Äpfel, wirft 1 Apfel weg, gibt Bart 4 Äpfel und Bart gibt einen zurück:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice hat 5 Äpfel, wirft 3 Äpfel weg, gibt Bob 2 und Bob gibt einen zurück. Wie viele Äpfel hat Alice?“
  Antwort: 1

Beachte, dass wir deutlich längere Prompts mit einem weiteren Beispiel, einer Berechnung und anschließend dem ursprünglichen Prompt verfassen und so zur richtigen Antwort 1 gelangen.

Wie du siehst, ist Chain of Thought eine sehr leistungsstarke Technik.

### Generiertes Wissen

Oft möchtest du beim Erstellen eines Prompts deine eigenen Unternehmensdaten verwenden. Ein Teil des Prompts soll aus dem Unternehmen stammen, der andere Teil soll der eigentliche Prompt sein, an dem du interessiert bist.

Hier ist ein Beispiel dafür, wie dein Prompt aussehen könnte, wenn du in der Versicherungsbranche tätig bist:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Oben siehst du, wie der Prompt mithilfe einer Vorlage erstellt wird. In der Vorlage gibt es mehrere Variablen, die durch `{{variable}}`gekennzeichnet sind und durch tatsächliche Werte aus einer Unternehmens-API ersetzt werden.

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

Wenn du diesen Prompt an ein LLM übermittelst, erhältst du eine Antwort wie diese:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Wie du siehst, wird auch eine Lebensversicherung vorgeschlagen, obwohl das nicht der Fall sein sollte. Dieses Ergebnis zeigt, dass wir den Prompt optimieren müssen, indem wir deutlicher machen, was zulässig ist. Nach einigen _Versuchen und Irrtümern_, gelangen wir zum folgenden Prompt:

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

Beachte, dass das Hinzufügen von _Typ_ und _Kosten_ sowie die Verwendung des Schlüsselworts _beschränken_ dem LLM helfen zu verstehen, was wir möchten.

Jetzt erhalten wir die folgende Antwort:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Dieses Beispiel sollte zeigen, dass wir selbst bei einer grundlegenden Technik wie _generiertem Wissen_, den Prompt in den meisten Fällen noch optimieren müssen, um das gewünschte Ergebnis zu erzielen.

### Vom Einfachen zum Komplexen

Beim Prompting vom Einfachen zum Komplexen geht es darum, ein größeres Problem in Teilprobleme zu zerlegen. So kannst du das LLM dabei anleiten, wie es das größere Problem „bewältigen“ soll. Ein gutes Beispiel dafür wäre die Datenwissenschaft, bei der du das LLM bitten kannst, ein Problem wie folgt aufzuteilen:

> Prompt: Wie betreibt man Datenwissenschaft in 5 Schritten?

Dein KI-Assistent antwortet dann mit:

1. Daten sammeln
1. Daten bereinigen
1. Daten analysieren
1. Daten visualisieren
1. Ergebnisse präsentieren

### Selbstverfeinerung: Ergebnisse kritisieren

Bei generativer KI und LLMs kannst du der Ausgabe nicht vertrauen. Du musst sie überprüfen. Schließlich präsentiert dir das LLM lediglich die nächstwahrscheinliche Aussage, nicht unbedingt die richtige. Daher ist es sinnvoll, das LLM aufzufordern, seine eigene Antwort zu kritisieren. Das führt uns zur Technik der Selbstverfeinerung.

Dabei gehst du folgendermaßen vor:

1. Erster Prompt, der das LLM auffordert, ein Problem zu lösen
1. Das LLM antwortet
1. Du kritisierst die Antwort und bittest die KI, sie zu verbessern
1. Das LLM antwortet erneut, berücksichtigt diesmal die Kritik und schlägt die von ihm erarbeiteten Lösungen vor

Du kannst diesen Vorgang beliebig oft wiederholen.

Hier ist ein Beispiel für diese Technik:

> Prompt: „Erstelle eine Python-Web-API mit den Routen products und customers“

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

Wie du siehst, verbessert die obige KI-Antwort den zuerst vorgeschlagenen Code, indem sie die erste Antwort kritisch überprüft.

### Mäeutisches Prompting

Mäeutisches Prompting ähnelt der Selbstverfeinerung, dreht sich aber stärker darum, das LLM aufzufordern, seine Antwort zu erklären. Ziel ist es, Widersprüche in der Ausgabe des LLM zu verringern und so sicherzustellen, dass es zur richtigen Antwort gelangt. Der Ablauf sieht folgendermaßen aus:

1. Bitte das LLM, eine Frage zu beantworten
1. Bitte das LLM, jeden Teil der Antwort ausführlicher zu erklären.
1. Wenn es Widersprüche gibt, verwirf die widersprüchlichen Teile.

Wiederhole die Schritte 2 und 3, bis du alle Teile durchgegangen bist und mit der Antwort zufrieden bist.

Hier ist ein Beispielprompt:

> Prompt: Wie kann ich in 5 Schritten einen Krisenplan zur Eindämmung einer Pandemie erstellen?
> Antwort des LLM:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Es wurden 5 Schritte ermittelt, aber können wir feststellen, ob sie korrekt sind? Bitten wir das LLM, jeden Schritt zu erklären:

> Prompt: Erkläre den ersten Schritt ausführlicher. Welche Risiken bestehen bei einer Pandemie genau?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

An diesem Punkt möchten wir sicherstellen, dass das LLM richtig liegt. Deshalb bitten wir es, das erste Risiko ausführlicher zu erklären, und hoffen, dass die Erklärung mit der obigen Antwort übereinstimmt:

> Prompt: Was ist bei einer Pandemie das größte Risiko und warum?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Was sind die beiden größten Risiken bei einer Pandemie?

```text
The two biggest risks are loss of life and loss of business.
```

An diesem Punkt ist das LLM schlüssig und nennt „Leben“ und „Geschäftsbetrieb“ als die beiden größten Risiken. Wir können nun mit dem nächsten Schritt fortfahren und uns ziemlich sicher fühlen. Dennoch sollten wir dem LLM nicht blind vertrauen, sondern die Ausgabe immer überprüfen.

## Variiere deine Ausgabe

LLMs sind von Natur aus nichtdeterministisch. Das bedeutet, dass du bei jeder Ausführung desselben Prompts unterschiedliche Ergebnisse erhältst. Probiere zum Beispiel den folgenden Prompt aus:

> „Generiere Code für eine Python-Web-API“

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

Wenn du denselben Prompt erneut ausführst, erhältst du eine leicht abweichende Antwort:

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

> Ist eine variierende Ausgabe also ein Problem?

Das hängt davon ab, was du erreichen möchtest. Wenn du eine bestimmte Antwort willst, ist es ein Problem. Wenn eine variierende Ausgabe für dich in Ordnung ist, etwa bei „Erstelle beliebige 3 Fragen zur Geografie“, ist es kein Problem.

### Temperatur verwenden, um die Ausgabe zu variieren

Okay, wir haben also entschieden, dass wir die Ausgabe einschränken und vorhersehbarer, also deterministischer, machen möchten. Wie machen wir das?

Die Temperatur ist ein Wert zwischen 0 und 1, wobei 0 am deterministischsten und 1 am variabelsten ist. Der Standardwert ist 0,7. Sehen wir uns an, was bei zwei Durchläufen desselben Prompts mit einer Temperatur von 0,1 passiert:

> „Generiere Code für eine Python-Web-API“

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

Bei einer erneuten Ausführung des Prompts erhalten wir dieses Ergebnis:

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

Wie du siehst, könnten die Ergebnisse unterschiedlicher kaum sein.

> Beachte, dass es weitere Parameter gibt, mit denen du die Ausgabe variieren kannst, etwa top-k, top-p, Repetition Penalty, Length Penalty und Diversity Penalty. Diese liegen jedoch außerhalb des Umfangs dieses Lehrplans.

## Bewährte Vorgehensweisen

Es gibt viele Methoden, die du anwenden kannst, um zu bekommen, was du möchtest. Wenn du immer häufiger Prompts verwendest, wirst du deinen eigenen Stil entwickeln.

Zusätzlich zu den Techniken, die wir behandelt haben, gibt es einige bewährte Vorgehensweisen, die du beim Prompting eines LLM berücksichtigen solltest.

Hier sind einige bewährte Vorgehensweisen:

- **Kontext angeben**. Der Kontext ist wichtig. Je mehr du angibst, etwa den Bereich, das Thema usw., desto besser.
- Begrenze die Ausgabe. Wenn du eine bestimmte Anzahl von Elementen oder eine bestimmte Länge möchtest, gib das an.
- **Sowohl das Was als auch das Wie angeben**. Denk daran, sowohl zu erwähnen, was du möchtest, als auch, wie du es haben möchtest, zum Beispiel: „Erstelle eine Web-API in Python mit den Routen products und customers und teile sie auf 3 Dateien auf.“
- **Vorlagen verwenden**. Oft möchtest du deine Prompts mit Daten aus deinem Unternehmen anreichern. Verwende dafür Vorlagen. Vorlagen können Variablen enthalten, die du durch tatsächliche Daten ersetzt.
- **Richtig schreiben**. LLMs können dir zwar eine richtige Antwort liefern, aber wenn du richtig schreibst, erhältst du eine bessere Antwort.

## Aufgabe

Installiere im Stammverzeichnis des Repositorys die Abhängigkeiten für die Flask-Aufgabe und die zugehörige Referenzlösung.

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

Versuche, die Aufgabe zu lösen, indem du dem Code passende Prompts hinzufügst.

> [!TIP]
> Formuliere einen Prompt, mit dem du um Verbesserungen bittest. Es ist eine gute Idee, die Anzahl der Verbesserungen zu begrenzen. Du kannst auch um Verbesserungen in einem bestimmten Bereich bitten, zum Beispiel bei Architektur, Leistung oder Sicherheit.

[Lösung](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Nachdem du den Starter-Server angehalten hast, führe die Lösung in derselben Python-Umgebung aus.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Wissensüberprüfung

Warum sollte ich Chain-of-Thought-Prompting verwenden? Zeige mir eine richtige und zwei falsche Antworten.

1. Um dem LLM beizubringen, wie es ein Problem lösen kann.
1. B: Um dem LLM beizubringen, Fehler im Code zu finden.
1. C: Um das LLM anzuweisen, verschiedene Lösungen zu entwickeln.

A: 1, denn bei Chain-of-Thought geht es darum, dem LLM zu zeigen, wie es ein Problem lösen kann, indem man ihm eine Reihe von Schritten sowie ähnliche Probleme und deren Lösungen vorgibt.

## 🚀 Herausforderung

Du hast gerade in der Aufgabe die self-refine-Technik verwendet. Nimm ein beliebiges Programm, das du erstellt hast, und überlege, welche Verbesserungen du daran vornehmen möchtest. Wende dann die self-refine-Technik an, um die vorgeschlagenen Änderungen umzusetzen. Was hältst du vom Ergebnis – ist es besser oder schlechter?

## Gute Arbeit! Lerne weiter

Nachdem du diese Lektion abgeschlossen hast, sieh dir unsere [Lernsammlung zu Generativer KI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) an, um deine Kenntnisse im Bereich der Generativen KI weiter auszubauen!

Mach weiter mit Lektion 6. Dort wenden wir unsere Kenntnisse im Prompt Engineering an, indem wir [Apps zur Textgenerierung erstellen](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->